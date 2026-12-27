"""Exact checks for Uniform projections of sparse multisets.

Run python run.py to compare with the CSV files, python run.py --write to
regenerate them. Only the Python standard library is required.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import csv
import io
import sys


def forms(p):
    """One representative of each projective class of nonzero forms."""
    for i in range(p):
        for j in range(p):
            yield 1, i, j
    for j in range(p):
        yield 0, 1, j
    yield 0, 0, 1


def direction(u, v, p):
    vec = tuple((a-b) % p for a, b in zip(u, v))
    pivot = next((i for i in vec if i), 0)
    if not pivot:
        return None
    inv = pow(pivot, -1, p)
    return tuple((i*inv) % p for i in vec)


def energy3(points, p):
    """Count ordered triples by their multinomial coefficients."""
    sums = Counter()
    for i, j, k in combinations_with_replacement(range(len(points)), 3):
        a, b, c = points[i], points[j], points[k]
        value = ((a[0]+b[0]+c[0]) % p, (a[1]+b[1]+c[1]) % p,
                 (a[2]+b[2]+c[2]) % p)
        sums[value] += 1 if i == k else 3 if i == j or j == k else 6
    assert sum(sums.values()) == len(points)**3
    return sum(count*count for count in sums.values())


def scan(points, p, verify=False):
    """All hyperplanes, all good forms and the variance identity in the proof."""
    assert len(points) % p == 0
    m = len(points)//p
    good = h = first = second = 0
    for a, b, c in forms(p):
        hist = [0]*p
        for x, y, z in points:
            hist[(a*x+b*y+c*z) % p] += 1
        peak = max(hist)
        h = max(h, peak)
        good += peak == m
        if verify:
            same = sum(n*(n-1) for n in hist)
            first += (p-1)*same
            second += (p-1)*same**2
    if verify:
        # Include the zero form. Pairs with coincident endpoints have zero variance.
        n = len(points)
        first += n*(n-1)
        second += (n*(n-1))**2
        weights = Counter(direction(x, y, p) for i, x in enumerate(points)
                          for j, y in enumerate(points) if i != j)
        coincident = weights.pop(None, 0)
        assert first == coincident*p**3 + sum(weights.values())*p**2
        assert p**3*second-first**2 == (p-1)*p**4*sum(w*w for w in weights.values())
    return good, h


def line_mass(points, p):
    counts = Counter(points)
    answer = 0
    for x in counts:
        line = Counter()
        for y, w in counts.items():
            if x != y:
                line[direction(x, y, p)] += w
        answer = max(answer, counts[x]+max(line.values(), default=0))
    return answer


def graph(p, a, b):
    return [(t, pow(t, a, p), pow(t, b, p)) for t in range(p)]


def examples():
    yield "p", "example", "m", "forms", "good", "line", "plane", "E3"
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 43, 53, 61):
        cubic = graph(p, 2, 3)
        squares = {t*t % p for t in range(1, p)}
        axes = [(t, 0, 0) for t in squares] + [(0, t, 0) for t in squares] + [(0, 0, 0)]
        for name, points in (("cubic", cubic), ("axes", axes), ("double", cubic*2)):
            g, h = scan(points, p, verify=True)
            l = line_mass(points, p)
            e = energy3(points, p)
            if name == "cubic":
                assert (l, h, e) == (2, 3, 6*p**3-9*p**2+4*p)
                single = g
            if name == "double":
                assert (g, l, h, e) == (single, 4, 6, 64*(6*p**3-9*p**2+4*p))
            if name == "axes":
                assert g == p*(p-1)//2 and h == p and l == (p+1)//2
            yield p, name, len(points)//p, p*p+p+1, g, l, h, e


def chord_checks():
    yield "p", "cross_pairs", "directions", "exceptional_weight", "other_max", "cubic_chord_max"
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 43, 53, 61, 101):
        c = [(x, x*x % p, 0) for x in range(p)]
        d = [(x, 0, x*x % p) for x in range(p)]
        cross = Counter(direction(x, y, p) for x in c for y in d if x != y)
        exceptional = cross.pop((0, 1, p-1))
        assert exceptional == p-1 and max(cross.values()) == 2
        assert sum(cross.values())+exceptional == p*p-1
        cubic = graph(p, 2, 3)
        same = Counter(direction(x, y, p) for x in cubic for y in cubic if x != y)
        assert len(same) == p*(p-1)//2 and set(same.values()) == {2}
        yield p, p*p-1, 1+len(cross), exceptional, max(cross.values()), max(same.values())


def monomials():
    """Exhaustive only in this parameter range, with both stated filters."""
    yield "p", "tested", "retained", "good_max", "first_a", "first_b", "line", "plane", "E3"
    for p in (11, 13, 17, 19, 23, 29, 31, 37):
        tested = retained = 0
        best = None
        for a, b in combinations(range(2, p), 2):
            tested += 1
            points = graph(p, a, b)
            g, h = scan(points, p)
            if 2*h > p:
                continue
            e = energy3(points, p)
            if e > 10*p**3:
                continue
            retained += 1
            if best is None or g > best[0]:
                best = g, a, b, line_mass(points, p), h, e
        assert tested == (p-2)*(p-3)//2 and best is not None
        yield p, tested, retained, *best


def check(name, rows, write):
    buff = io.StringIO()
    csv.writer(buff, lineterminator="\n").writerows(rows)
    expected = buff.getvalue()
    dest = Path(__file__).with_name(name+".csv")
    if write:
        dest.write_bytes(expected.encode("ascii"))
    if dest.read_text(encoding="ascii") != expected:
        raise ValueError("Mismatch in " + str(dest))
    print(f"{name}: {len(expected.splitlines())-1} rows verified")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write"]):
        raise SystemExit("Usage: python run.py [--write]")
    for dataset in (examples, chord_checks, monomials):
        check(dataset.__name__, dataset(), len(sys.argv) > 1)
