// Illustrate the covering law with two three-point templates in F_251^2.
// Each trial enumerates all unordered index tuples with repetitions.
// Duplicated points in different copies do not change the covered set.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using namespace std;

constexpr int p = 251, H = p*p, trials = 256;
struct Point { int x, y; };
mt19937 rng(1192);

int uniform_coordinate() {
    constexpr uint64_t range = uint64_t(1) << 32;
    constexpr uint64_t cut = range - range % p;
    uint64_t z;
    do { z = rng(); } while (z >= cut);
    return int(z % p);
}
Point point() { return {uniform_coordinate(), uniform_coordinate()}; }

int trial(int r, int m, bool triangle) {
    vector<Point> B;
    B.reserve(3*m);
    for (int i=0; i<m; ++i) {
        Point u, v;
        do {
            u = point();
            v = point();
        } while ((u.x*v.y - u.y*v.x) % p == 0);
        Point z = point();
        B.push_back(z);
        B.push_back({(z.x+u.x)%p, (z.y+u.y)%p});
        if (triangle) B.push_back({(z.x+v.x)%p, (z.y+v.y)%p});
        else B.push_back({(z.x+2*u.x)%p, (z.y+2*u.y)%p});
    }
    array<unsigned char,H> hit{};
    int n = int(B.size());
    for (int i=0; i<n; ++i) for (int j=i; j<n; ++j) {
        int x = B[i].x+B[j].x, y = B[i].y+B[j].y;
        if (r==2) hit[(x%p)*p+(y%p)] = 1;
        else for (int k=j; k<n; ++k)
            hit[((x+B[k].x)%p)*p+((y+B[k].y)%p)] = 1;
    }
    return count(hit.begin(),hit.end(),0);
}

int main() {
    cout << "p,r,template,m,n,trials,total_missing,second_factorial_sum,full_trials\n";
    for (int r: {2,3}) for (int m: (r==2 ? array<int,4>{118,375,394,412}
                                          : array<int,4>{24,52,54,56})) {
        for (bool triangle: {false, true}) {
            int64_t missing = 0, factorial = 0, full = 0;
            for (int i=0; i<trials; ++i) {
                int64_t u = trial(r,m,triangle);
                assert(0<=u && u<=H);
                missing += u;
                factorial += u*(u-1);
                full += (u==0);
            }
            cout << p << ',' << r << ',' << (triangle?"triangle":"line") << ','
                 << m << ',' << 3*m << ',' << trials << ',' << missing
                 << ',' << factorial << ',' << full << '\n';
        }
    }
}
