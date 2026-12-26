// Exact coverage for the low-energy examples in the affine recovery supplement.
// g++ -O3 -std=c++17 mixed.cpp -o mixed
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std;

using Count = int64_t;
Count power(Count a, int b) {
    Count result = 1;
    for (int i = 0; i < b; ++i) result *= a;
    return result;
}

template<int r> struct Trial {
    using Row = array<int,r>;
    using Matrix = array<Row,r>;
    using High = array<int,r-1>;
    int q;
    vector<array<int,r+1>> powers;
    vector<vector<High>> contribution;
    vector<unsigned char> hit;
    Matrix assignment{};
    Row x{};
    Count seen = 0;
    Count tuples = 0;
    map<Matrix,int> types;

    explicit Trial(int prime) : q(prime), powers(q), contribution(q,vector<High>(q)),
                                hit(power(q,2*r-1)) {
        assert(q > r);
        for (int a = 0; a < q; ++a) {
            powers[a][0] = 1;
            for (int d = 1; d <= r; ++d) powers[a][d] = powers[a][d-1]*a%q;
            for (int u = 0; u < q; ++u) for (int d = 0; d < r-1; ++d)
                contribution[a][u][d] = u*powers[a][d+1]%q;
        }
    }

    Matrix canonical() const {
        Row p{};
        for (int i=0; i<r; ++i) p[i]=i;
        Matrix best = assignment, b{};
        do {
            for (int i=0; i<r; ++i) for (int j=0; j<r; ++j)
                b[i][j] = assignment[p[i]][p[j]];
            best = min(best,b);
        } while(next_permutation(p.begin(),p.end()));
        return best;
    }

    void classify(int i) {
        if (i == r) { ++types[canonical()]; return; }
        High exponents{};
        for (int a=0; a<r-1; ++a) exponents[a]=a+2;
        do {
            int a=0;
            for (int j=0; j<r; ++j) if (i!=j) assignment[i][j]=exponents[a++];
            classify(i+1);
        } while(next_permutation(exponents.begin(),exponents.end()));
    }

    template<int i> void choose_free(const Row& offset, int block, High z) {
        if constexpr (i == r) {
            for (int d : z) block=block*q+d%q;
            seen += hit[block]==0;
            hit[block]=1;
            ++tuples;
        } else {
            int y=offset[i];
            for (int u=0; u<q; ++u) {
                High next=z;
                for (int d=0; d<r-1; ++d) next[d]+=contribution[x[i]][u][d];
                choose_free<i+1>(offset,block*q+y,next);
                if (++y==q) y=0;
            }
        }
    }

    void choose_parameters(int i,int residual) {
        if (i==r-1) {
            x[i]=residual;
            Row offset{};
            for(int j=0; j<r; ++j) {
                for(int h=0; h<r; ++h) if(h!=j)
                    offset[j]+=powers[x[h]][assignment[h][j]];
                offset[j]%=q;
            }
            choose_free<0>(offset,0,High{});
            return;
        }
        for(int a=0; a<q; ++a) {
            x[i]=a;
            choose_parameters(i+1,(residual+q-a)%q);
        }
    }

    void run() {
        classify(0);
        Count num_assignments=0, fact=1;
        for(int i=2; i<r; ++i) fact*=i;
        for(auto& entry:types) num_assignments+=entry.second;
        assert(num_assignments == power(fact,r));
        for(auto& entry:types) {
            assignment=entry.first;
            seen=tuples=0;
            for(int s=0; s<q; ++s) {
                fill(hit.begin(),hit.end(),0);
                choose_parameters(0,s);
            }
            assert(tuples==power(q,2*r));
            cout<<r<<','<<q<<',';
            for(int i=0; i<r; ++i) {
                if(i) cout<<'-';
                for(int j=0; j<r; ++j) if (i!=j) cout<<assignment[i][j];
            }
            cout<<','<<entry.second<<','<<seen<<','<<tuples<<','<<tuples-seen<<'\n';
        }
        cout.flush();
    }
};

int main() {
    cout<<"order,prime,exponents_by_row,orbit_size,covered,targets,missed\n";
    for(int p:{5,7,11,13,17,19,23,29,31}) Trial<3>(p).run();
    for(int p:{5,7}) Trial<4>(p).run();
}
