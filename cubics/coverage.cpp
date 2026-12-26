// Direct enumeration of all triples from several unions of twisted cubics.
#include <array>
#include <cassert>
#include <iostream>
#include <vector>

using Vec=std::array<int,3>;
using Curve=std::vector<Vec>;

int mod(int a,int p){return (a%p+p)%p;}
int add(int a,int b,int p){return a+b>=p ? a+b-p : a+b;}
Curve make(int a, int c, int p){
    Curve points;
    for(int x=0;x<p;++x)
        points.push_back({mod(a*x,p),mod(a*x*x,p),mod(a*(x*x*x+c*x),p)});
    return points;
}

void run(int p){
    const int size=p*p*p;
    // Slot 0 = X0, 1 = -X0, 2 = X1, 3 = 2X1.
    std::array<Curve,4> C={make(1,0,p),make(-1,0,p),make(1,1,p),make(2,1,p)};
    std::vector<unsigned char> covered(size);
    int triples=0;
    for(int i=0;i<4;++i) for(int j=i;j<4;++j) for(int k=j;k<4;++k) {
        ++triples;
        int flag=4;
        if(k<=2) flag|=1;
        if(i!=1 && j!=1 && k!=1) flag|=2;
        for(auto x:C[i])for(auto y:C[j]){
            const int u=add(x[0],y[0],p), v=add(x[1],y[1],p), w=add(x[2],y[2],p);
            for(auto z:C[k]){
                int ix=(add(u,z[0],p)*p+add(v,z[1],p))*p+add(w,z[2],p);
                covered[ix]|=flag;
            }
        }
    }
    assert(triples==20);
    std::array<int,3> missing{};
    for(auto x:covered){
        assert(!x || (x&4));
        for(int bit=0;bit<3;++bit)missing[bit]+=!(x&(1<<bit));
    }
    std::cout<<p<<','<<size<<','<<missing[0]<<','<<missing[1]<<','<<missing[2]<<'\n'<<std::flush;
}
int main(){
    std::cout<<"p,group,miss_A,miss_B,miss_union\n";
    for(int p:{5,7,11,13,17,19,23,29,31,41,53,71,101,131,173,211,251})run(p);
}
