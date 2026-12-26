// An independent calculation in dimension four. Identify shifts only
// under coordinate sign changes and permutations of equal side lengths.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using V = array<int,4>;
using I = int64_t;
int p;
V h{};
int inverse_[32];
vector<V> pts;
vector<vector<int>> normals;
vector<int> index_of;

int encode(V x){
    int lead=0;
    while(lead<4 && !x[lead]) ++lead;
    if(lead==4) return 0;
    int code=0, t=inverse_[x[lead]];
    for(int a:x) code=p*code+a*t%p;
    return code;
}

void setup(){
    for(int i=1;i<p;++i)
        for(int j=1;j<p;++j) if(i*j%p==1) inverse_[i]=j;
    index_of.assign(p*p*p*p,-1);
    for(int u=1;u<p*p*p*p;++u){
        V v{};
        int t=u;
        for(int i=3;i>=0;--i) {v[i]=t%p; t/=p;}
        const int k=encode(v);
        if(index_of[k]!=-1) continue;
        assert(k==u);
        index_of[k]=int(pts.size()); pts.push_back(v);
    }
    int n=int(pts.size());
    normals.resize(n);
    for(int i=0;i<n;++i) for(int j=0;j<n;++j){
        int dot=0;
        for(int k=0;k<4;++k) dot+=pts[i][k]*pts[j][k];
        if(dot%p==0) normals[i].push_back(j);
    }
    for(const auto& row:normals) assert(int(row.size())==p*p+p+1);
}

I fourth(I x){return x*x*x*x;}

void compute(const V& a){
    vector<int> S;
    vector<bool> hit(pts.size());
    int length=1;
    for(int b:h) length*=2*b+1;
    for(int id=0;id<length;++id){
        int t=id;
        V z{};
        for(int i=0;i<4;++i){
            z[i]=(p+a[i]+t%(2*h[i]+1)-h[i])%p;
            t/=2*h[i]+1;
        }
        int k=index_of[encode(z)];
        if(k>=0 && !hit[k]) {S.push_back(k);hit[k]=true;}
    }
    vector<int> counts(pts.size());
    for(int i:S) for(int j:normals[i]) ++counts[j];
    const int s=int(S.size()), size=1+s*(p-1);
    // Parameters here keep |B| below 6,000, so the Fourier total fits.
    if(size>=6000) throw overflow_error("outside table bounds");
    I total=fourth(size);
    for(int k:counts) total+=(p-1)*fourth(p*k-s+1);
    assert(total%fourth(p)==0);
    for(int u=0;u<s;++u) for(int v=0;v<u;++v) for(int t=1;t<p;++t){
        V w{};
        for(int j=0;j<4;++j) w[j]=(pts[S[u]][j]+t*pts[S[v]][j])%p;
        int k=index_of[encode(w)];
        assert(k>=0); hit[k]=true;
    }
    auto misses=count(hit.begin(),hit.end(),false);
    int orbit=1;
    const int fact[5]={1,1,2,6,24};
    for(int i=0;i<4;){
        int j=i;
        while(j<4 && h[j]==h[i]) ++j;
        orbit*=fact[j-i];
        for(int t=i;t<j;){
            int u=t+1;
            while(u<j && a[u]==a[t]) ++u;
            orbit/=fact[u-t]; t=u;
        }
        i=j;
    }
    for(int t:a) if(t!=0) orbit*=2;
    for(int t:a) cout<<t<<' ';
    cout<<orbit<<' '<<s<<' '<<total/fourth(p)<<' '<<misses<<'\n';
}

void enumerate(V& a,int j){
    if(j==4) {compute(a);return;}
    int low=j && h[j]==h[j-1] ? a[j-1] : 0;
    for(int t=low;t<=p/2;++t) {a[j]=t;enumerate(a,j+1);}
}

int main(int argc,char** argv){
    if(argc!=6) throw invalid_argument("sweep p h1 h2 h3 h4");
    p=stoi(argv[1]);
    for(int i=0;i<4;++i) h[i]=stoi(argv[2+i]);
    if(p<3 || p>19 || !is_sorted(h.begin(),h.end()) || h[0]<1 || h[3]>=p)
        throw invalid_argument("outside parameter range");
    for(int j=2;j*j<=p;++j) if(p%j==0) throw invalid_argument("prime required");
    setup(); V a{};enumerate(a,0);
}
