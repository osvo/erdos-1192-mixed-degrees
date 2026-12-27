"""Optimize digit and carry prediction by binary trees of depths zero to two."""
import csv
from itertools import combinations_with_replacement
from math import comb, gcd, isqrt
import sys


def prime(n):
    return n >= 2 and all(n % b for b in range(2, isqrt(n) + 1))


def moment_set(r, t, scrambled):
    base = 1 << t
    p = (base - 1) // r + 1
    while not prime(p):
        p -= 1
    assert p > r and r*(p-1) < base
    modulus = base**r
    multiplier = (int("9e3779b97f4a7c15", 16) % modulus) if scrambled else 1
    assert gcd(multiplier, modulus) == 1
    a = [sum(pow(x, j+1, p) * base**j for j in range(r)) for x in range(p)]
    return p, sorted(multiplier*x % modulus for x in a)


def dataset(r, t, scrambled):
    k = r*t
    p, a = moment_set(r, t, scrambled)
    count = comb(p+r-1, r)
    length = (count + 7) // 8
    targets = [bytearray(length) for _ in range(k)]
    first = [bytearray(length) for _ in range(k)]
    carries = [[bytearray(length) for _ in range(r)] for j in range(k)]
    seen = set()
    for index, xs in enumerate(combinations_with_replacement(a, r)):
        z = sum(xs) % (1 << k)
        assert z not in seen
        seen.add(z)
        offset, bit = divmod(index, 8)
        flag = 1 << bit
        carry = 0
        for j in range(k):
            if (z >> j) & 1:
                targets[j][offset] |= flag
            if (xs[0] >> j) & 1:
                first[j][offset] |= flag
            s = carry + sum((x >> j) & 1 for x in xs)
            assert s % 2 == ((z >> j) & 1)
            carry = s // 2
            carries[j][carry][offset] |= flag
    assert len(seen) == count
    weights = lambda items: [int.from_bytes(a, "little") for a in items]
    return p, count, weights(targets), weights(first), list(map(weights, carries))


def constant(scores):
    return max(s.bit_count() for s in scores)


def one_probe(scores, tests):
    counts = [s.bit_count() for s in scores]
    best = max(counts)
    for mask in tests:
        left = [(s & mask).bit_count() for s in scores]
        best = max(best, max(left) + max(n - l for n, l in zip(counts, left)))
    return best


def optimum(scores, tests):
    depth_one = one_probe(scores, tests)
    depth_two = depth_one
    for mask in tests:
        yes = [s & mask for s in scores]
        no = [s ^ a for s, a in zip(scores, yes)]
        depth_two = max(depth_two, one_probe(yes, tests)+one_probe(no, tests))
    return [constant(scores), depth_one, depth_two]


def check(r, t, scrambled):
    p, count, targets, first, carries = dataset(r, t, scrambled)
    all_rows = (1 << count)-1
    digit_opt = [0, 0, 0]
    carry_opt = [0, 0, 0]
    fixed = 0
    for j, digit in enumerate(first):
        assert sum(carries[j]) == all_rows
        for totals, scores in ((digit_opt, [digit, all_rows ^ digit]),
                               (carry_opt, carries[j])):
            for d, value in enumerate(optimum(scores, targets)):
                totals[d] += value
        if r % 2:
            fixed += carries[j][r//2].bit_count()
        else:
            # For y<1/2 choose r/2. Otherwise choose r/2-1.
            fixed += (carries[j][r//2] & (all_rows ^ targets[j])).bit_count()
            fixed += (carries[j][r//2-1] & targets[j]).bit_count()
    assert fixed <= carry_opt[1 - r%2]
    return [r, t, p, int(scrambled), r*t, count, r*t*count, *digit_opt, *carry_opt, fixed]


def main():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("r t p scrambled k tuples trials digit0 digit1 digit2 carry0 carry1 carry2 fixed".split())
    for r, tlist in [(2, range(4, 11)), (3, range(4, 9)), (4, range(5, 8))]:
        for t in tlist:
            for scrambled in [False, True]:
                out.writerow(check(r, t, scrambled))
                sys.stdout.flush()


if __name__ == "__main__":
    main()
