"""Exact integral weights and best adaptive queries in a finite prefix."""
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from itertools import product
import csv
import sys


def solve(r, q, length, max_depth):
    b = q ** length
    total = factorial(r) * b ** r

    def cdf(t):
        return sum((-1)**j * comb(r, j) * max(0, t-j*b)**r for j in range(r+1))

    def integral(c, lo, hi):
        return cdf(c*b + hi) - cdf(c*b + lo)

    weights = {}
    for word in product(range(q), repeat=length):
        t = sum(x*q**i for i, x in enumerate(reversed(word)))
        weights[word] = tuple(integral(c, t, t+1) for c in range(r))
        assert sum(weights[word]) * b == total

    def children(word, index):
        return [word[:index] + (d,) + word[index+1:] for d in range(q)]

    @lru_cache(None)
    def vector(word):
        if -1 not in word:
            return weights[word]
        return tuple(map(sum, zip(*(vector(w) for w in children(word, word.index(-1))))))

    @lru_cache(None)
    def best(word, depth):
        if not depth:
            return max(vector(word))
        return max(sum(best(w, depth-1) for w in children(word, i))
                   for i, value in enumerate(word) if value == -1)

    start = (-1,)*length
    for depth in range(max_depth+1):
        optimum = best(start, depth)
        prefix = q**depth
        cut = (prefix//2)*(b//prefix)
        if r % 2:
            rule = integral(r//2, 0, b)
        else:
            rule = integral(r//2, 0, cut) + integral(r//2-1, cut, b)
        assert optimum == rule
        yield [r, q, length, depth, str(Fraction(optimum, total))]


def main():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["r","base","allowed_positions","depth","optimum"])
    for r in range(2, 7):
        for q, length, max_depth in [(2, 7, 4), (3, 6, 4), (4, 5, 3),
                                     (5, 5, 3), (6, 4, 3)]:
            out.writerows(solve(r, q, length, max_depth))


if __name__ == "__main__":
    main()
