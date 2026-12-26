// Projective hyperplane counts and exact membership tests for r=2,3.
// The random stream is specified by the seed and rejection rule below.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <random>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Point = array<int,6>;
using U = uint64_t;

static int p, d;
static vector<int> inv;
static int residue(int x){ x%=p; return x<0 ? x+p : x; }

static int pivot(const Point& a){
    for(int i=0;i<d;++i) if(a[i]) return i;
    return -1;
}

static void normalize(Point& a, int h){
    const int t=inv[a[h]];
    for(int j=0;j<d;++j) a[j]=a[j]*t%p;
}

static vector<Point> directions(const Point& H, const Point& shift){
    set<Point> seen;
    U length=1;
    for(int i=0;i<d;++i) length*=2*H[i]+1;
    for(U id=0;id<length;++id){
        U t=id;
        Point a{};
        for(int i=0;i<d;++i){
            a[i]=residue(shift[i]+int(t%(2*H[i]+1))-H[i]);
            t/=2*H[i]+1;
        }
        const int h=pivot(a);
        if(h<0) continue;
        normalize(a,h);
        seen.insert(a);
    }
    return {seen.begin(),seen.end()};
}

template<class F> static void projective(F visit){
    U n=1;
    for(int i=d-1;i>=0;--i,n*=p){
        for(U t=0;t<n;++t){
            U v=t;
            Point x{};
            x[i]=1;
            for(int j=i+1;j<d;++j){x[j]=v%p; v/=p;}
            visit(x);
        }
    }
}

static vector<U> histogram(const vector<Point>& S){
    vector<U> counts(S.size()+1);
    projective([&](const Point& x){
        int hits=0;
        for(const Point& a:S){
            int value=0;
            for(int i=0;i<d;++i) value+=x[i]*a[i];
            hits+=value%p==0;
        }
        ++counts[hits];
    });
    return counts;
}

struct Index {
    size_t mask=0;
    vector<U> key;
    vector<int> value;
    vector<unsigned> tag;
    unsigned epoch=0;

    explicit Index(size_t s){
        size_t cap=16;
        while(cap<4*s) cap*=2;
        mask=cap-1;
        key.resize(cap); value.resize(cap); tag.resize(cap);
    }
    void clear(){
        if(++epoch==0) {fill(tag.begin(),tag.end(),0); ++epoch;}
    }
    // True if the same key has previously occurred with a different value.
    bool collision(U k,int v){
        U h=k;
        h^=h>>30; h*=UINT64_C(0xbf58476d1ce4e5b9);
        h^=h>>27; h*=UINT64_C(0x94d049bb133111eb);
        size_t i=(h^(h>>31))&mask;
        while(tag[i]==epoch){
            if(key[i]==k) return value[i]!=v;
            i=(i+1)&mask;
        }
        key[i]=k; value[i]=v; tag[i]=epoch;
        return false;
    }
};

struct Membership {
    const vector<Point>& S;
    vector<Point> reduced;
    Index index;
    explicit Membership(const vector<Point>& dirs)
        :S(dirs),reduced(S.size()),index(S.size()){}

    bool operator()(Point x){
        const int h=pivot(x);
        if(h<0) return true;
        normalize(x,h);
        // In the basis starting with x, store its coefficient in position h.
        for(size_t i=0;i<S.size();++i){
            Point b=S[i];
            const int t=b[h];
            int first=-1;
            for(int j=0;j<d;++j) if(j!=h){
                b[j]=residue(b[j]-t*x[j]);
                if(first<0 && b[j]) first=j;
            }
            if(first<0) return true; // one summand
            normalize(b,first);
            reduced[i]=b;
        }
        // For d=4 simply work modulo x. In dimension 6, additionally
        // quotient by the first direction of a prospective triple.
        const size_t passes=(d==4?1:S.size());
        for(size_t i=0;i<passes;++i){
            index.clear();
            Point a{};
            int k=-1;
            if(d==6){
                a=reduced[i];
                for(int j=0;j<d;++j) if(j!=h && a[j]) {k=j;break;}
                assert(k>=0 && a[k]==1);
            }
            for(size_t l=(d==4?0:i+1);l<S.size();++l){
                Point b=reduced[l];
                if(d==6){
                    const int t=b[k];
                    for(int j=0;j<d;++j) b[j]=residue(b[j]-t*a[j]);
                }
                int first=-1;
                for(int j=0;j<d;++j)
                    if(j!=h && j!=k && b[j]) {first=j;break;}
                if(first<0){
                    // Nonzero x coefficient gives a pair spanning x.
                    if(b[h]) return true;
                    continue;
                }
                const int t=inv[b[first]];
                U key=0;
                for(int j=0;j<d;++j) if(j!=h && j!=k)
                    key=key*p+(b[j]*t%p);
                if(index.collision(key,b[h]*t%p)) return true;
            }
        }
        return false;
    }
};

static int draw(mt19937_64& rng){
    const U threshold=(U(0)-U(p))%p;
    U t;
    do{ t=rng(); }while(t<threshold);
    return t%p;
}

int main(int argc,char** argv){
    if(argc<7) throw invalid_argument("usage: hits mode d p H shift[0] ... shift[d-1] [N seed]");
    string mode=argv[1];
    d=stoi(argv[2]); p=stoi(argv[3]);
    if((d!=4 && d!=6) || p<3 || p>16000 || argc<5+d)
        throw invalid_argument("bad parameters");
    Point H{};
    string lengths=argv[4];
    if(lengths.find(',')==string::npos) H.fill(stoi(lengths));
    else{
        replace(lengths.begin(),lengths.end(),',',' ');
        istringstream in(lengths);
        for(int j=0;j<d;++j)
            if(!(in>>H[j])) throw invalid_argument("short shape list");
        string extra;
        if(in>>extra) throw invalid_argument("long shape list");
    }
    for(int j=0;j<d;++j) if(H[j]<0 || H[j]>5) throw invalid_argument("bad half length");
    for(int i=2;i*i<=p;++i) if(p%i==0) throw invalid_argument("p must be prime");
    inv.assign(p,0); inv[1]=1;
    for(int x=2;x<p;++x) inv[x]=p-(p/x)*inv[p%x]%p;
    Point shift{};
    for(int j=0;j<d;++j) shift[j]=residue(stoi(argv[5+j]));
    vector<Point> S=directions(H,shift);
    if(S.empty()) throw invalid_argument("empty set of directions");
    if(mode=="query" && argc==d+6){
        const size_t n=stoul(argv[d+5]);
        if(!n || n>S.size()) throw invalid_argument("bad prefix length");
        S.resize(n);
    }
    cout<<S.size()<<'\n';
    if(mode=="hist"){
        if(p>199) throw invalid_argument("histogram range exceeded");
        auto bins=histogram(S);
        for(size_t i=0;i<bins.size();++i) if(bins[i]) cout<<i<<' '<<bins[i]<<'\n';
        return 0;
    }
    Membership test(S);
    U tests=0,miss=0;
    Point example{};
    auto visit=[&](const Point& x){
        ++tests;
        if(!test(x)){ if(!miss) example=x; ++miss; }
    };
    if(mode=="all"){
        if(p>199) throw invalid_argument("enumeration range exceeded");
        projective(visit);
    }else if(mode=="sample"){
        if(argc!=d+7) throw invalid_argument("supply number of trials and seed");
        U count=stoull(argv[d+5]); mt19937_64 rng(stoull(argv[d+6]));
        while(tests<count){
            Point x{};
            for(int i=0;i<d;++i) x[i]=draw(rng);
            if(pivot(x)>=0) visit(x);
        }
    }else if(mode=="query"){
        Point x{};
        while(cin>>x[0]){
            for(int i=1;i<d;++i) if(!(cin>>x[i])) throw invalid_argument("short input");
            for(int i=0;i<d;++i) x[i]=residue(x[i]);
            cout<<int(test(x))<<'\n';
        }
        return 0;
    }else throw invalid_argument("unknown mode");
    cout<<tests<<' '<<miss;
    for(int j=0;j<d;++j) cout<<' '<<example[j];
    cout<<'\n';
}
