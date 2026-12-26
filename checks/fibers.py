"""Cross-check slices from coverage.cpp by solving the low Gram equations.

Pass the text produced by coverage --slices on standard input, or use
--standalone to compute the same slices independently.
"""
from functools import lru_cache
from itertools import product
import sys

P = 23
WEIGHTS = ((1, 1, -2), (5, 5, -10), (1, 1, 1))


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def chi(value):
    return {0: 0, 1: 1, P-1: -1}[pow(value, (P - 1) // 2, P)]


@lru_cache(maxsize=None)
def scalar(w, s, t):
    """All triples with prescribed weighted first and second moments."""
    out = []
    for a, b in product(range(P), repeat=2):
        c = ((s - w[0]*a - w[1]*b) * pow(w[2], -1, P)) % P
        if (w[0]*a*a + w[1]*b*b + w[2]*c*c) % P == t:
            out.append((a, b, c))
    return out


def solve(low):
    sx, sy, xx, xy, yy = [(low // P**i) % P for i in range(4, -1, -1)]
    masks = [0] * P
    for bit, w in enumerate(WEIGHTS):
        triangles = 0
        for X, Y in product(scalar(w, sx, xx), scalar(w, sy, yy)):
            if sum(a*x*y for a, x, y in zip(w, X, Y)) % P != xy:
                continue
            triangles += 1
            if bit < 2:
                v = sum(wi*(x+y)**3 + i*y**2 + x
                        for i, (wi, x, y) in enumerate(zip(w, X, Y), start=1))
            else:
                v = ((X[0]+Y[0])**4 + Y[0]**3 + X[1]**3 + Y[1]
                     + (X[2]-2*Y[2])**3 + X[2]*Y[2])
            masks[v % P] |= 1 << bit
        s, det = sum(w), w[0]*w[1]*w[2]
        delta = s*(xx*yy-xy*xy) - sx*sx*yy + 2*sx*sy*xy - sy*sy*xx
        if delta % P:
            expected = 0 if chi(delta * det) < 0 else 2*(P - chi(-s * det))
            require(triangles == expected, f"triangle count at {low}, test {bit}")
    return masks


def main():
    require(chi(5) == -1, "expected nonsquare")
    samples = [0] + [(81919*i + 401) % P**5 for i in range(128)]
    compare = sys.argv[1:] != ["--standalone"]
    if compare:
        if sys.argv[1:]:
            raise SystemExit("usage: python fibers.py [--standalone]")
        rows = [list(map(int, line.split())) for line in sys.stdin if line.strip()]
        require([row[0] for row in rows] == samples, "unexpected sample indices")
    missing = 0
    for i, low in enumerate(samples):
        actual = solve(low)
        if compare:
            require(rows[i][1:] == actual, f"masks differ at {low}")
        missing += actual.count(0)
    print(f"Slices: {len(samples)}  targets: {len(samples)*P}  missing: {missing}")
    if compare:
        print("All masks agree with the direct enumeration.")


if __name__ == "__main__":
    main()
