// Two translates of ternary mixed images, every orientation and relative shift.
// g++ -O3 -std=c++17 -Wall -Wextra pair_cover.cpp -o pair_cover
// The transform is over F_mod. The modulus exceeds the complete group size,
// so that every output coefficient is the actual integer intersection count.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>
using namespace std;
using Digits = array<int,6>;
using Set = vector<int>;
using I = int64_t;
int p, N, mod, root;

bool is_prime(int x){
    for(int d=2; d*d<=x; ++d) if(x%d==0)return false;
    return x>=2;
}
int pow_mod(I base,int e){
    I result=1;
    while(e){if(e%2)result=result*base%mod; base=base*base%mod; e/=2;}
    return int(result);
}
void select_ring(int prime){
    p=prime;
    N=1;
    for(int j=0;j<6;++j)N*=p;
    mod=N+1;
    while(!is_prime(mod))mod+=p;
    assert((mod-1)%p==0 && mod>N && I(mod)*mod < INT64_MAX/p);
    root=1;
    for(int b=2;root==1;++b)root=pow_mod(b,(mod-1)/p);
    assert(root!=1 && pow_mod(root,p)==1);
}
Digits digits(int t){
    Digits d{};
    for(int j=0;j<6;++j){d[j]=t%p;t/=p;}
    return d;
}
int encode(const Digits& a){
    int t=0;
    for(int j=5;j>=0;--j)t=p*t+(a[j]%p);
    return t;
}
Set complement(int mask){
    // A bit swaps the two powers attached to that color.
    Set absent(N,1);
    for(int in=0;in<N;++in){
        auto d=digits(in);
        Digits out{};
        for(int i=0;i<3;++i){
            int a=d[i], u=d[i+3], bit=(mask>>i)&1;
            out[0]+=a;
            out[1+i]+=u;
            out[4]+=a*u;
            out[5]+=a*a*u;
            int j0=i==0?1:0, j1=i==2?1:2;
            if(bit)swap(j0,j1);
            out[1+j0]+=a*a;
            out[1+j1]+=a*a*a;
        }
        absent[encode(out)]=0;
    }
    return absent;
}
void transform(Set& x,bool inverse){
    array<array<int,13>,13> w{};
    for(int j=0;j<p;++j)for(int k=0;k<p;++k)
        w[j][k]=pow_mod(root,(inverse?p-j:j)*k%p);
    for(int stride=1;stride<N;stride*=p)
        for(int start=0;start<N;start+=p*stride)
            for(int offset=0;offset<stride;++offset){
                array<int,13> temp{};
                for(int j=0;j<p;++j)temp[j]=x[start+offset+j*stride];
                for(int j=0;j<p;++j){
                    I s=0;
                    for(int k=0;k<p;++k)s+=I(temp[k])*w[j][k];
                    x[start+offset+j*stride]=int(s%mod);
                }
            }
    if(inverse){
        int factor=pow_mod(N,mod-2);
        for(auto& a:x)a=int(I(a)*factor%mod);
    }
}
int direct(const Set& left,const Set& right,int step){
    const Digits y=digits(step);
    int result=0;
    for(int i=0;i<N;++i)if(left[i]){
        auto a=digits(i);
        for(int j=0;j<6;++j)a[j]+=p-y[j];
        result+=right[encode(a)];
    }
    return result;
}
void run(int prime){
    select_ring(prime);
    vector<Set> absent, freq;
    Set inverse_index(N);
    for(int t=0;t<N;++t) {
        auto x=digits(t);
        for(auto& d:x)d=p-d;
        inverse_index[t]=encode(x);
    }
    for(int a=0;a<8;++a){
        absent.push_back(complement(a));
        freq.push_back(absent.back());
        transform(freq.back(),false);
    }
    for(int i=0;i<8;++i)for(int j=i;j<8;++j){
        Set h(N);
        for(int t=0;t<N;++t)
            h[t]=int(I(freq[i][t])*freq[j][inverse_index[t]]%mod);
        transform(h,true);
        int idx=int(min_element(h.begin(),h.end())-h.begin());
        int ni=accumulate(absent[i].begin(),absent[i].end(),0);
        int nj=accumulate(absent[j].begin(),absent[j].end(),0);
        assert(accumulate(h.begin(),h.end(),I(0))==I(ni)*nj);
        assert(*max_element(h.begin(),h.end())<=min(ni,nj));
        assert(direct(absent[i],absent[j],idx)==h[idx]);
        assert(direct(absent[i],absent[j],0)==h[0]);
        cout<<p<<','<<mod<<','<<i<<','<<j<<','<<N<<','<<ni<<','<<nj<<','<<h[idx];
        for(int d:digits(idx))cout<<','<<d;
        cout<<'\n';
    }
    cout.flush();
}
int main(){
    cout<<"p,mod,first,second,group,miss_first,miss_second,min_common,s,y1,y2,y3,z1,z2\n";
    for(int prime:{5,7,11,13})run(prime);
}
