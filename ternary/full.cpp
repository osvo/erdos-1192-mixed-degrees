// Exact ternary sums. Build with g++ -O3 -std=c++17 -Wall -Wextra full.cpp -o full
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Point = std::array<int,6>;
using Piece = std::vector<Point>;

int mod(int x, int p) { return (x%p+p)%p; }
int add(int x, int y, int p) { int a=x+y; return a>=p ? a-p : a; }

Piece make_piece(int p, int color, int variant) {
    Piece points;
    for(int t=0; t<p; ++t) for(int u=0; u<p; ++u) {
        Point a={t,0,0,0,t*u,t*t*u};
        if (variant==0 || variant==2) {
            // The two other middle slots are written in increasing order.
            int first=color==0 ? 1 : 0, second=color==2 ? 1 : 2;
            if ((variant>>color)&1) std::swap(first,second);
            a[color+1]=u;
            a[first+1]=t*t;
            a[second+1]=t*t*t;
        } else {
            // Three distinct coplanar directions. Their unique relation is (1,1,1).
            assert(variant==8);
            if(color==0) { a[1]=u; a[2]=t*t*t; }
            if(color==1) { a[1]=t*t*t; a[2]=u; }
            if(color==2) { a[1]=t*t*t-u; a[2]=-u; }
            a[3]=t*t;
        }
        for (int& x:a) x=mod(x,p);
        points.push_back(a);
    }
    return points;
}

std::int64_t append(const Piece& a, const Piece& b, const Piece& c,
                    int p, unsigned char flag, std::vector<unsigned char>& mask) {
    std::int64_t hits=0;
    for(const Point& x:a) for(const Point& y:b) {
        Point t{};
        for(int i=0;i<6;++i) t[i]=add(x[i],y[i],p);
        for(const Point& z:c) {
            int index=0;
            for(int i=0;i<6;++i) index=index*p+add(t[i],z[i],p);
            auto& cell=mask[index];
            hits+=(cell&flag)==0;
            cell|=flag;
        }
    }
    return hits;
}

void run(int p,int variant) {
    int n=p*p*p*p*p*p;
    std::array<Piece,3> colors;
    for(int i=0;i<3;++i) colors[i]=make_piece(p,i,variant);
    std::vector<unsigned char> mask(n);
    std::array<std::int64_t,4> fresh{};
    int tests=0;
    for(int i=0;i<3;++i) for(int j=i;j<3;++j) for(int k=j;k<3;++k) {
        int distinct=1+(i!=j)+(j!=k);
        int r=variant==8 ? std::min(2,distinct) : distinct;
        fresh[r]+=append(colors[i],colors[j],colors[k],p,1u<<(r-1),mask);
        ++tests;
    }
    assert(tests==10);
    std::array<std::int64_t,4> hit{};
    std::int64_t missing=0, missing_low=0;
    for(unsigned char a:mask) {
        for(int r=1;r<=3;++r) hit[r]+=(a>>(r-1))&1;
        missing+=a==0;
        missing_low+=(a&3)==0;
    }
    assert(hit==fresh);
    std::cout<<p<<','<<variant<<','<<n<<','<<hit[1]<<','<<hit[2]<<','<<hit[3]
             <<','<<missing_low<<','<<missing<<'\n'<<std::flush;
}

int main() {
    std::cout<<"p,variant,group,rank1_hit,rank2_hit,rank3_hit,miss_rank1_and_2,miss_all\n";
    for(int p:{5,7,11,13,17,19}) for(int variant:{0,2,8}) run(p,variant);
}
