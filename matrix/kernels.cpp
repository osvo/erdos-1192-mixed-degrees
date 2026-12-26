// Enumerate subspaces by reduced row echelon form. No external libraries.
// Usage: ./kernels a p       (a = 2 or 3, p odd prime, see README)
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using u64 = uint64_t;
using Vec = array<int,6>;
int a, D, p, H, l, sizeV;
int radix[7], invs[256];
u64 deficient;
int cap;
Vec piv, freecol, vect[6];
vector<unsigned char> inS;
vector<pair<int,int>> slots;
vector<Vec> coeff;
vector<u64> hist;
int direction_count;
u64 orbit_count;

void short_box(int j, int id, bool nonzero) {
    if (j==D) {
        if(!nonzero) return;
        Vec v{};
        for(int i=0;i<D;i++) v[i]=id/radix[i]%p;
        int i=0; while(v[i]==0) ++i;
        int key=0;
        for(int k=0;k<D;k++) key+=radix[k]*(v[k]*invs[v[i]]%p);
        if(!inS[key]) { inS[key]=1; ++direction_count; }
        return;
    }
    for(int x=-H;x<=H;x++)
        short_box(j+1,id+(x+p)%p*radix[j],nonzero||x!=0);
}

void projective(int j, bool nonzero, Vec &v) {
    if(j==l) {
        if(nonzero) coeff.push_back(v);
        return;
    }
    for(int x=0;x<=(nonzero?p-1:1);x++) {
        v[j]=x; projective(j+1,nonzero||x!=0,v);
    }
}

// Test three further images only on deficient spaces. Each test matrix
// is invertible by construction. We use the preimage of S under that matrix.
constexpr int extra=3;
int trans[extra][6][6];
u64 remaining[extra]{};
void transforms() {
    mt19937 gen(1192);
    for(auto &M:trans) {
        for(int i=0;i<D;i++)M[i][i]=1;
        for(int k=0;k<100;k++) {
            int i=gen()%D;
            int j=(i+1+gen()%(D-1))%D;
            int c=1+gen()%(p-1);
            for(int z=0;z<D;z++)M[i][z]=(M[i][z]+c*M[j][z])%p;
        }
    }
}

bool marked(const Vec &v,int j) {
    if(j<0)return inS[inner_product(v.begin(),v.begin()+D,radix,0)];
    int f=0,id=0;
    for(int i=0;i<D;i++) {
        int x=inner_product(v.begin(),v.begin()+D,trans[j][i],0)%p;
        if(!f && x) f=invs[x];
        id+=(x*f%p)*radix[i];
    }
    assert(f);
    return inS[id];
}
void check_more(Vec component,int signs) {
    int roots=0;
    for(int j=0;j<D;j++)if(component[j]==j)roots|=1<<j;
    int count=0;
    for(int mask=0;mask<(1<<D);mask++) {
        if(mask&roots)continue;
        ++count;
        Vec basis[6]{};
        int rank=0;
        for(int z=-1;z<extra;z++) {
            for(Vec c:coeff) {
                Vec u{};
                for(int i=0;i<l;i++)u[piv[i]]=c[i];
                for(int t=0;t<D-l;t++) {
                    int j=freecol[t];
                    for(int i=0;i<l;i++)u[j]+=c[i]*vect[i][j];
                    u[j]%=p;
                }
                // All pivot signs are restored as well. Renormalize.
                int lead=0;
                for(int j=0;j<D;j++){
                    if(mask>>j&1)u[j]=(p-u[j])%p;
                    if(!lead && u[j])lead=invs[u[j]];
                    u[j]=u[j]*lead%p;
                }
                if(!marked(u,z))continue;
                for(int j=0;j<l;j++) if(c[j]){
                    if(!basis[j][j]){
                        const int f=invs[c[j]];
                        for(int k=j;k<l;k++)basis[j][k]=c[k]*f%p;
                        rank++;
                        break;
                    }
                    const int f=c[j];
                    for(int k=j;k<l;k++)c[k]=(c[k]+(p-f)*basis[j][k])%p;
                }
                if(rank==l)break;
            }
            if(z<0)assert(rank<l);
            if(rank==l)break;
            if(z>=0)remaining[z]++;
        }
    }
    assert(count==(1<<signs));
}

void accumulate_space(int signs,Vec component) {
    int k=0;
    ++orbit_count;
    Vec first{}, cross{};
    int rk=0;
    for(const Vec &c:coeff) {
        int id=0;
        // The first nonzero entry of c is 1, hence so is that of c*RREF.
        for(int i=0;i<l;i++) id+=c[i]*radix[piv[i]];
        for(int t=0;t<D-l;t++) {
            int j=freecol[t];
            int x=0;
            for(int i=0;i<l;i++) x+=c[i]*vect[i][j];
            id+=x%p*radix[j];
        }
        if(!inS[id]) continue;
        ++k;
        if(l==a && rk<a && k<=cap+1) {
            if(rk==0) {first=c;rk=1;}
            else if(a==2) {rk=2;} // Coefficients are normalized and distinct.
            else if(rk==1) {
                for(int i=0;i<3;i++)
                    cross[i]=(first[(i+1)%3]*c[(i+2)%3]-first[(i+2)%3]*c[(i+1)%3])%p;
                assert(cross[0]||cross[1]||cross[2]);
                rk=2;
            } else if((c[0]*cross[0]+c[1]*cross[1]+c[2]*cross[2])%p) rk=3;
        }
    }
    assert(k>0 && k<=direction_count);
    hist[k]+=u64(1)<<signs;
    if(l==a && rk<a) {
        assert(k<=cap);
        deficient+=u64(1)<<signs;
        check_more(component,signs);
    }
}

// In a fixed echelon chart, changing coordinate signs multiplies entry
// (i,j) by the product of the signs at piv[i] and j. As the nonzero entries
// are read, normalize one sign along each new spanning-forest edge.
// Nonforest entries take all values. InS is invariant under these changes.
void fill_slots(int index,Vec component,int signs) {
    if(index==int(slots.size())) { accumulate_space(signs,component); return; }
    auto [i,j]=slots[index];
    int u=component[piv[i]], v=component[j];
    int &x=vect[i][j];
    if(u==v) {
        for(x=0;x<p;x++) fill_slots(index+1,component,signs);
    } else {
        x=0;fill_slots(index+1,component,signs);
        for(int z=0;z<D;z++) if(component[z]==v) component[z]=u;
        for(x=1;x<=p/2;x++) fill_slots(index+1,component,signs+1);
    }
    x=0;
}

void echelon(int i,int next) {
    if (i<l) {
        for(int j=next;j<=D-l+i;j++) { piv[i]=j; echelon(i+1,j+1); }
        return;
    }
    slots.clear();
    int t=0;
    for(int j=0;j<D;j++) if(find(piv.begin(),piv.begin()+l,j)==piv.begin()+l) {
        freecol[t++]=j;
        for(int b=0;b<l&&piv[b]<j;b++)slots.push_back({b,j});
    }
    assert(t==D-l);
    Vec component{}; iota(component.begin(),component.end(),0);
    fill_slots(0,component,0);
}

int main(int argc,char**argv) {
    if(argc!=3) return 2;
    a=atoi(argv[1]); p=atoi(argv[2]); D=2*a;
    assert((a==2||a==3)&&p>=3&&p<256&&p%2);
    for(int i=2;i*i<=p;i++) assert(p%i);
    H=int(sqrt(p)); assert(H*H<p && (H+1)*(H+1)>p);
    radix[0]=1;
    for(int i=0;i<D;i++) {
        assert(1LL*radix[i]*p<=100000000);
        radix[i+1]=radix[i]*p;
    }
    sizeV=radix[D]; inS.assign(sizeV,0);
    for(int i=1;i<p;i++)for(int j=1;j<p;j++) if(i*j%p==1) invs[i]=j;
    cap=(radix[a-1]-1)/(p-1);
    short_box(0,0,false);
    transforms();
    cout<<"a,p,directions,rank,hits,subspaces\n";
    for(l=D;l>=a;l--) {
        coeff.clear(); hist.assign(direction_count+1,0); orbit_count=0;
        Vec v{};projective(0,false,v);
        assert(int(coeff.size())==(radix[l]-1)/(p-1));
        echelon(0,0);
        for(int k=0;k<=direction_count;k++) if(hist[k])
            cout<<a<<","<<p<<","<<direction_count<<","<<D-l<<","<<k<<","<<hist[k]<<'\n';
        cerr<<"a="<<a<<" p="<<p<<" t="<<D-l<<" orbits="<<orbit_count
            <<" subspaces="<<accumulate(hist.begin(),hist.end(),u64(0))<<"\n";
    }
    cerr<<"deficient "<<a<<" "<<p<<" "<<deficient;
    for(auto x:remaining)cerr<<" "<<x;
    cerr<<"\n";
}
