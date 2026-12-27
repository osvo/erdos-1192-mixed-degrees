"""Independent finite audit of the local standard-digit overlap claims.

Exhausts affine subspaces in F_p^d for small p,d and two summands, then
samples deterministic triples. Uses exact integer counts only.
"""
from itertools import combinations, product
from fractions import Fraction
import random


def add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))


def subspaces(points, p):
    zero = (0,) * len(points[0])
    seen = {frozenset((zero,))}
    for size in range(1, len(points) + 1):
        for generators in combinations(points[1:], size):
            span = {zero}
            for g in generators:
                span = {add(x, tuple(c * y for y in g), p)
                        for x in span for c in range(p)}
            seen.add(frozenset(span))
            if len(span) == len(points):
                break
        if size >= len(points[0]):
            break
    return sorted(seen, key=lambda s: (len(s), sorted(s)))


def affine_sets(points, p):
    result = []
    for subgroup in subspaces(points, p):
        seen = set()
        for shift in points:
            coset = frozenset(add(x, shift, p) for x in subgroup)
            if coset not in seen:
                result.append((subgroup, coset))
                seen.add(coset)
    return result


def audit(blocks, p, d, r, rng):
    points = list(product(range(p), repeat=d))
    affine = affine_sets(points, p)
    all_cases = product(affine, repeat=r) if r == 2 else (
        tuple(rng.choice(affine) for _ in range(r)) for _ in range(10000))
    count = 0
    nontrivial = 0
    large = 0
    e = (1,) + (0,) * (d - 1)
    for case in all_cases:
        groups, cosets = zip(*case)
        N = 1
        for U in groups:
            N *= len(U)
        residue_sums = {tuple(sum(coords) % p for coords in zip(*tup))
                        for tup in product(*groups)}
        kernel = N // len(residue_sums)
        regular = kernel == 1 and len(residue_sums) == len(points)
        Y = {tuple(sum(coords) for coords in zip(*tup))
             for tup in product(*cosets)}
        D2 = len(Y) + sum(
            tuple(y[j] + e[j] for j in range(d)) in Y for y in Y)
        assert D2 <= 2 * N
        if kernel > 1:
            nontrivial += 1
            # Every e-parallel fiber loses at least one point.
            assert D2 * (r * (p - 1) + 1) <= (2 * (r * (p - 1) + 1) - 1) * N
        if regular:
            dec = next(tup for tup in product(*groups)
                       if tuple(sum(coords) % p for coords in zip(*tup)) == e)
            theta = max(Fraction(min(z[0], p-z[0]), p) for z in dec)
            if theta:
                large += 1
                assert Fraction(D2, 2 * N) <= 1 - theta / 2
        count += 1
    blocks.append((p, d, r, len(affine), count, nontrivial, large))


if __name__ == "__main__":
    rng = random.Random(195)
    rows = []
    for p, d, r in [(2, 1, 2), (3, 1, 2), (5, 1, 2),
                    (2, 2, 2), (3, 2, 2), (2, 2, 3), (3, 2, 3)]:
        audit(rows, p, d, r, rng)
    print("p d r affine cases kernel_nontrivial regular_large")
    for row in rows:
        print(*row)
