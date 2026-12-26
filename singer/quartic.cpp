/* Exact check of the common-discriminant construction. No search hashes.
   The power table is solely a way to multiply and index a finite field. */
#include "quartic.hpp"
#include <set>
#include <stdexcept>
using Line = array<int,4>;
using Edges = array<array<int,4>,4>;
struct Entry {int i,j,k,s;};

struct TestField: Field {
    int q,n,e;
    vector<vector<int>> L;
    vector<Edges> bracket;
    vector<int> param;
    TestField(int size):Field(size), q(size), n((Q-1)/(q-1)), e(0), L(lines(q)) {
        while((1<<e)<q)++e;
        for(auto& line:L) {
            Line t=conj(ex[line[1]]);
            Edges b{};
            for(int i=0;i<4;i++)for(int j=0;j<4;j++)b[i][j]=t[i]^t[j];
            bracket.push_back(b);
            int a=divi(prod(b[0][3],b[1][2]),prod(b[0][2],b[1][3]));
            assert((pw(a,q)^a)==1);
            param.push_back(a);
        }
        assert(int(set<int>(param.begin(),param.end()).size())==q);
    }
    int prod(int a,int b) const {
        if(!a||!b)return 0;
        int k=log[a]+log[b];
        return ex[k>=Q-1?k-(Q-1):k];
    }
    int divi(int a,int b) const {
        assert(b);
        if(!a)return 0;
        int k=log[a]-log[b];
        return ex[k<0?k+Q-1:k];
    }
    int root(int a) const {
        int k=log[a];assert(k>=0);
        return ex[(k+(k%2)*(Q-1))/2];
    }
    int bit(int a) const{
        int z=0;
        for(int i=0;i<e;i++){z^=a;a=prod(a,a);}
        assert(z==0||z==1);
        return z;
    }
    Line conj(int a) const {
        Line t{};assert(a);
        for(int i=0;i<4;i++){t[i]=a;a=ex[1LL*log[a]*q%(Q-1)];}
        return t;
    }
    Edges form(Entry t) const {
        Edges d{};
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
            int a=-1,b=-1;
            for(int l=0;l<4;l++)if(l!=i&&l!=j){if(a<0)a=l;else b=l;}
            d[i][j]=prod(prod(bracket[t.i][i][j],bracket[t.j][i][j]),bracket[t.k][a][b]);
        }
        int norm=root(prod(d[0][2],d[1][3]));
        assert(pw(norm,q)==norm);
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)d[i][j]=divi(d[i][j],norm);
        return d;
    }
    int shift(Edges src,Edges dest) const {
        auto r=[&](int i,int j){return divi(dest[i][j],src[i][j]);};
        int s=root(divi(prod(r(0,1),r(0,2)),r(1,2)));
        auto c=conj(s);
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)assert(prod(c[i],c[j])==r(i,j));
        return log[s]%n;
    }
    vector<Entry> basis(vector<Entry> const& v) const{
        vector<int> pivot(32);
        vector<Entry> out{v.at(0)};
        for(auto t:v){
            int a=t.s^v[0].s;
            for(int j=30;j>=0;j--)if((a>>j)&1){
                if(pivot[j])a^=pivot[j];
                else{pivot[j]=a;out.push_back(t);break;}
            }
        }
        return out;
    }
    void verify(string mode,int h,vector<Entry> const& picks) const {
        auto common=form(picks[0]);
        vector<int> levels(n);
        int singular=0;
        map<int,int> value;
        for(int x=0;x<n;x++){
            auto t=conj(ex[(Q-1-x)%(Q-1)]);
            int norm=1,D=0;
            for(int i=0;i<4;i++){
                norm=prod(norm,t[i]);
                for(int j=i+1;j<4;j++)D^=prod(common[i][j],prod(t[i],t[j]));
            }
            if(!D){singular++;continue;}
            levels[x]=divi(norm,prod(D,D));value[levels[x]]++;
        }
        vector<int> words(n),base(n),count(n);
        int mask=0;
        for(auto t:picks){
            int b=shift(form(t),common);
            fill(count.begin(),count.end(),0);
            for(int i:L[t.i])for(int j:L[t.j])for(int k:L[t.k]){
                int x=(i+j+n-k+b)%n;
                count[x]++;
            }
            mask=2*mask+1;
            for(int x=0;x<n;x++){
                int omit=count[x]==0;
                if(mask==1)base[x]=omit;
                if(!levels[x])assert(!omit);
                else{
                    assert(count[x]==0||count[x]==2);
                    assert((omit^base[x])==bit(prod(levels[x],t.s^picks[0].s)));
                }
                words[x]=2*words[x]+omit;
            }
        }
        map<int,array<int,2>> classes;
        set<int> patterns;
        int gaps=0;
        for(int x=0;x<n;x++)if(levels[x]){
            classes[levels[x]][base[x]]++;
            patterns.insert(words[x]);
            gaps+=(words[x]==mask);
        }
        int smallest=n;
        for(auto a:classes)smallest=min({smallest,a.second[0],a.second[1]});
        if(int(picks.size())==e+1)assert(gaps==0);
        if(smallest>0&&int(value.size())==q-1){
            if(int(picks.size())<=e)assert(gaps>0);
            else assert(int(patterns.size())==2*q-2);
        }
        cout<<q<<','<<n<<','<<P<<','<<mode<<','<<h<<','<<picks.size()<<','
            <<singular<<','<<value.size()<<','<<smallest<<','<<patterns.size()<<','<<gaps<<'\n';
    }
    void run() const{
        map<int,vector<Entry>> classes;
        for(int i=0;i<q;i++)for(int j=i;j<q;j++)for(int k=j;k<q;k++){
            int a=param[i],b=param[j],c=param[k];
            classes[prod(prod(a,b),c)].push_back({i,j,k,a^b^c});
        }
        for(int mode=0;mode<2;mode++){
            vector<Entry> best;int besth=0;
            for(auto& [h,cls]:classes){
                if(mode&&(pw(h,q)!=h||h==1))continue;
                auto b=basis(cls);
                if(b.size()>best.size()){best=b;besth=h;}
            }
            if(best.empty())continue;
            verify(mode?"base":"any",besth,best);
            if(int(best.size())==e+1){
                best.pop_back();
                verify(mode?"base-minus":"any-minus",besth,best);
            }
        }
    }
};
int main(){
    cout<<"q,order,polynomial,selection,h,tests,zero_form,levels,min_half_level,patterns,omissions\n";
    for(int q:{4,8,16,32,64})TestField(q).run();
}
