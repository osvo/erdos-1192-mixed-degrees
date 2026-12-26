// Exhaustive enumeration for the mixed example in the paper.
// Compile with g++ -std=c++17 -O3 coverage.cpp -o coverage.
// Optional --slices prints the 23 masks in each of 129 designated fibers.
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Point = std::array<int, 6>;
constexpr int p = 23;
constexpr int low_count = p * p * p * p * p;
constexpr int count = low_count * p;

int mod(int x) { return (x % p + p) % p; }
int cube(int x) { return x * x * x; }

std::vector<Point> graph(int test, int i) {
    const int scale = test == 0 ? 1 : 5;
    const int w = test < 2 ? scale * (i == 2 ? -2 : 1) : 1;
    std::vector<Point> points;
    for (int x = 0; x < p; ++x) {
        for (int y = 0; y < p; ++y) {
            int v;
            if (test < 2) v = w * cube(x + y) + (i + 1) * y * y + x;
            else if (i == 0) v = (x + y) * cube(x + y) + cube(y);
            else if (i == 1) v = cube(x) + y;
            else v = cube(x - 2 * y) + x * y;
            points.push_back({mod(w*x), mod(w*y), mod(w*x*x),
                              mod(w*x*y), mod(w*y*y), mod(v)});
        }
    }
    return points;
}

int main(int argc, char** argv) {
    const bool slices = argc == 2 && std::string(argv[1]) == "--slices";
    if (argc != 1 && !slices) return 2;
    std::vector<std::uint8_t> mask(count, 0);
    for (int test = 0; test < 3; ++test) {
        const auto A = graph(test, 0), B = graph(test, 1), C = graph(test, 2);
        for (const auto& a : A) for (const auto& b : B) {
            Point ab{};
            for (int j = 0; j < 6; ++j) ab[j] = (a[j] + b[j]) % p;
            for (const auto& c : C) {
                int index = 0;
                for (int j = 0; j < 6; ++j)
                    index = index * p + (ab[j] + c[j]) % p;
                mask[index] |= static_cast<std::uint8_t>(1 << test);
            }
        }
    }
    if (slices) {
        for (int i = -1; i < 128; ++i) {
            const int low = i < 0 ? 0 : (i * 81919 + 401) % low_count;
            std::cout << low;
            for (int v = 0; v < p; ++v) std::cout << ' ' << int(mask[p*low + v]);
            std::cout << '\n';
        }
        return 0;
    }
    std::array<int, 8> hist{};
    for (const auto x : mask) ++hist[x];
    std::cout << "p=" << p << "  total=" << count
              << "  ordered triples per test=" << count << '\n';
    for (int i = 0; i < 8; ++i)
        std::cout << "mask " << i << ": " << hist[i] << '\n';
    std::cout << "omitted by all three: " << hist[0] << '\n';
}
