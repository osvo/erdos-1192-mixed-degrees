"""Find homogeneous coefficients making the rank-two family a pencil."""
from fractions import Fraction as F
from itertools import product


def terms(s, b, l):
    # b=(s^2+R)/2, l=x+y, u=xy=s*l-b.
    u, v = s*l-b, s-l
    c3 = l**3-3*u*l
    c4 = l**4-4*u*l*l+2*u**2
    c5 = l**5-5*u*l**3+5*u*u*l
    return [u*v**3, c5, v**5, -l*c4, -l*v**4, -s*v*c3]


def rows():
    for s, b, t in product(range(6), repeat=3):
        a, c, d = [terms(s, b, t+i) for i in range(3)]
        yield [F(x-2*y+z) for x, y, z in zip(a, c, d)]


def reduce_system():
    basis = {}
    for row in rows():
        for k, pivot in sorted(basis.items()):
            row = [a-row[k]*b for a, b in zip(row, pivot)]
        if not any(row):
            continue
        k = next(i for i, x in enumerate(row) if x)
        row = [x/row[k] for x in row]
        for i, pivot in list(basis.items()):
            basis[i] = [a-pivot[k]*b for a, b in zip(pivot, row)]
        basis[k] = row
    return [list(map(str, row)) for _, row in sorted(basis.items())]


if __name__ == "__main__":
    for row in reduce_system():
        print(" ".join(row))
