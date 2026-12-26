"""Slow checks with no coordinate-sign reduction, and a direct convolution."""
import csv
import io
from collections import Counter
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path
import subprocess


def normalize(v, p):
    first = next(x for x in v if x % p)
    f = pow(first, -1, p)
    return tuple((x * f) % p for x in v)


def directions(p):
    h = isqrt(p)
    return {normalize(v, p)
            for v in product(range(-h, h + 1), repeat=4) if any(v)}


def bases(ell, p):
    for piv in combinations(range(4), ell):
        slots = [(i, j) for i in range(ell) for j in range(piv[i] + 1, 4)
                 if j not in piv]
        matrix = [[int(j == piv[i]) for j in range(4)] for i in range(ell)]
        for values in product(range(p), repeat=len(slots)):
            for (i, j), value in zip(slots, values):
                matrix[i][j] = value
            yield matrix


def check_histogram(path, p):
    S = directions(p)
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for t in range(3):
        ell = 4 - t
        coeff = [c for c in product(range(p), repeat=ell)
                 if any(c) and normalize(c, p) == c]
        hist = Counter()
        for matrix in bases(ell, p):
            k = 0
            for c in coeff:
                v = tuple(sum(c[i] * matrix[i][j] for i in range(ell)) % p
                          for j in range(4))
                k += normalize(v, p) in S
            hist[k] += 1
        table = {int(row["hits"]): int(row["subspaces"]) for row in rows
                 if int(row["rank"]) == t}
        assert hist == table, (p, t, hist, table)
    print(f"All histograms agree without sign reduction at a=2, p={p}.")


def check_energy(exe):
    p = 3
    S = directions(p)
    B = {tuple((u[i]*v[j]) % p for i in range(2) for j in range(4))
         for u in product(range(p), repeat=2) for v in S}
    assert len(B) == 1 + (p**2-1)*len(S)
    sums = Counter(tuple((x+y) % p for x,y in zip(b,c)) for b in B for c in B)
    energy = sum(n*n for n in sums.values())
    result = subprocess.run([str(exe), "2", "3"], text=True, check=True,
                            capture_output=True)
    moment = 0
    for row in csv.DictReader(io.StringIO(result.stdout)):
        t, k, n = (int(row[c]) for c in ("rank", "hits", "subspaces"))
        maps = prod(p**2-p**j for j in range(t))
        moment += n*maps*(p**2*k-len(S)+1)**4
    assert energy*p**8 == moment and energy == 3423681
    print(f"Direct pair convolution agrees with Fourier at a=2, p=3, E_2={energy}.")


def verify(exe, data):
    check_energy(exe)
    for p in (7, 11):
        check_histogram(Path(data) / f"kernel-2-{p}.csv", p)
