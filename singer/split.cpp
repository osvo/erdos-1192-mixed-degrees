/* Count actual products in the split model, on every target.
   Sizes in this driver are primes or powers of two. */
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Triple=array<int,3>;
struct Model{
    int q,m,n;
    bool binary;
    vector<int> lg,ex;
    int sub(int a,int b)const{return binary ? (a^b) : (a-b+q)%q;}
    int mult(int a,int b,int P)const{
        if(!binary)return a*b%q;
        int v=0;
        while(b){if(b&1)v^=a; a*=2;if(a>=q)a^=P;b>>=1;}
        return v;
    }
    Model(int order):q(order),m(q-1),n(m*m*m),binary(q%2==0),lg(q),ex(m){
        for(int z=2;;z++){
            int gen=binary?2:z,poly=binary?(q+1+2*(z-2)):0;
            assert(binary ? poly<2*q : gen<q);
            fill(lg.begin(),lg.end(),-1);
            int v=1,k=0;
            for(;k<m&&v&&lg[v]<0;k++){
                lg[v]=k;ex[k]=v;
                v=mult(v,gen,poly);
            }
            if(k==m&&v==1)break;
        }
    }
    vector<Triple> line(int a)const{
        vector<Triple> out;
        for(int x=2;x<q;x++)if(x!=a)
            out.push_back({lg[sub(x,a)],lg[x],lg[sub(x,1)]});
        assert(int(out.size())==q-3);return out;
    }
    Triple add(Triple x,Triple y)const{
        for(int j=0;j<3;j++){x[j]+=y[j];if(x[j]>=m)x[j]-=m;}return x;
    }
    int id(Triple x)const{return (x[0]*m+x[1])*m+x[2];}
    void run(int b,int c,bool invert)const{
        auto X=line(2),Y=line(b),Z=line(c);
        if(invert)for(auto& z:Z)for(int& t:z)t=(m-t)%m;
        vector<uint8_t> mults(n);
        for(auto x:X)for(auto y:Y){
            auto s=add(x,y);for(auto z:Z)++mults[id(add(s,z))];
        }
        array<long long,7> hist{};
        long long pairs=0,three=0,tuples=0;
        const Triple s={1,2,3},t={3,1,5};
        for(int j=0;j<n;j++){
            int d=mults[j];assert(d<=6);
            hist[d]++;tuples+=d;
            if(d)continue;
            Triple x={j/(m*m),(j/m)%m,j%m};
            if(!mults[id(add(x,s))]){
                ++pairs;
                if(!mults[id(add(x,t))])++three;
            }
        }
        assert(tuples==1LL*(q-3)*(q-3)*(q-3));
        cout<<q<<','<<n<<",2,"<<b<<','<<c<<','<<(invert?-1:1);
        for(auto a:hist)cout<<','<<a;
        cout<<','<<pairs<<','<<three<<'\n';
    }
};
int main(){
    cout<<"q,order,a,b,c,last_sign,r0,r1,r2,r3,r4,r5,r6,miss_two,miss_three\n";
    for(int q:{11,16,19,31,32,53,64,97,127,128,151,191,211,251,256,257}){
        Model model(q);
        model.run(2,2,false);model.run(2,3,false);
        model.run(3,4,false);model.run(3,4,true);
    }
}
