// Compare two maps with a shared critical image and a cubic map with its translates.
// Compile with g++ -O3 -std=c++17 -Wall -Wextra examples.cpp -o examples
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using Count = std::int64_t;

void check(int p) {
    const int m = p*p*p;
    auto residue = [p](int x){int y = x%p; return y<0 ? y+p : y;};
    auto index = [p,residue](int s,int a,int b){
        return (residue(s)*p+residue(a))*p+residue(b);
    };
    Count differ = 0, square = 0, one = 0, two = 0, three = 0;
    Count maximum = 0;
    for(int u=0;u<p;++u) for(int v=0;v<p;++v) for(int w=0;w<p;++w) {
        std::vector<int> plus(m), minus(m), cubic(m);
        for(int x=0;x<p;++x) for(int y=0;y<p;++y) for(int z=0;z<p;++z) {
            int s = x+y+z, t = u*x*x+v*y*y+w*z*z;
            ++plus[index(s,u*x-v*y+w*z,t)];
            ++minus[index(s,-u*x+v*y+w*z,t)];
            ++cubic[index(s,u*x+v*y+w*z,t+x*x*x)];
        }
        bool lineA = u && v == p-u && w == u;
        bool lineB = u && v == p-u && w == p-u;
        for(int s=0;s<p;++s) for(int a=0;a<p;++a) for(int b=0;b<p;++b) {
            int t = index(s,a,b);
            int delta = plus[t]-minus[t];
            int expected = 0;
            if(lineA) expected = residue(u*s-a)==0 ? p-1 : -1;
            if(lineB) expected = residue(-u*s-a)==0 ? 1-p : 1;
            assert(delta == expected);
            differ += delta!=0;
            square += delta*delta;
            if(v!=w) {
                assert(cubic[t]<=3);
                if (cubic[t]>maximum) maximum=cubic[t];
            }
            if(cubic[t]) continue;
            ++one;
            if(cubic[index(s,a,b-1)]) continue;
            ++two;
            if(cubic[index(s,a,b-2)]) continue;
            ++three;
        }
    }
    assert(differ==2LL*m*(p-1));
    assert(square==2LL*m*(p-1)*(p-1));
    assert(maximum==3);
    std::cout<<p<<','<<Count(m)*m<<','<<differ<<','<<square<<','
             <<one<<','<<two<<','<<three<<'\n';
}
int main(){
    std::cout<<"p,group,different_counts,sum_squared_differences,"
                "cubic_one_absent,cubic_two_absent,cubic_three_absent\n";
    for(int p:{5,7,11,13,17,19,23}) check(p);
}
