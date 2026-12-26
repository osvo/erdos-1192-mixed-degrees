"""Exact checks of the zero-weight parametrization and its three reductions.

Run with Python 3.10+ (no packages). Polynomials in h are reconstructed
from values, including all the terms lost in the final reduction.
"""
from functools import lru_cache
from random import Random


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


@lru_cache(maxsize=None)
def interpolation_matrix(degree, p):
    """Columns are the Lagrange polynomials on 0,...,degree."""
    n = degree + 1
    columns = []
    for i in range(n):
        a = [1]
        denominator = 1
        for j in range(n):
            if j == i:
                continue
            denominator = denominator * (i - j) % p
            b = [0] * (len(a) + 1)
            for k, value in enumerate(a):
                b[k] = (b[k] - j * value) % p
                b[k + 1] = (b[k + 1] + value) % p
            a = b
        inv = pow(denominator, -1, p)
        columns.append([x * inv % p for x in a])
    return tuple(zip(*columns))


def coefficients(values, p):
    matrix = interpolation_matrix(len(values) - 1, p)
    return [sum(x * y for x, y in zip(row, values)) % p for row in matrix]


def dot(weights, x, y, p):
    return sum(w * a * b for w, a, b in zip(weights, x, y)) % p


def frame(p, rng):
    roots = {i * i % p: i for i in range(1, p)}
    while True:
        a, b = rng.randrange(1, p), rng.randrange(1, p)
        c = (-a - b) % p
        det = -a * b * c % p
        if det in roots:
            break
    weights = (a, b, c)
    inv = pow(roots[det], -1, p)
    A = (b * inv % p, -a * inv % p, 0)
    half = pow(2 * c, -1, p)
    B = (-half, -half, half)
    t = rng.randrange(p)
    B = tuple((x - t * y - t * t * pow(2, -1, p)) % p
              for x, y in zip(B, A))
    A = tuple((x + t) % p for x in A)
    vectors = ((1, 1, 1), A, B)
    gram = [[dot(weights, x, y, p) for y in vectors] for x in vectors]
    check(gram == [[0, 0, 1], [0, 1, 0], [1, 0, 0]], "invalid frame")
    return weights, A, B


def evaluate(form, pt, p):
    x, y = pt
    # The coefficient at position i multiplies x^(d-i) y^i.
    value, ypower = 0, 1
    for c in form:
        value = (x * value + c * ypower) % p
        ypower = ypower * y % p
    return value


def top_forms(weights, A, d, row, U, p, rng):
    def sample():
        return tuple(rng.randrange(p) for _ in range(d + 1))

    while True:
        if row == 0:
            forms = (sample(), sample(), sample())
        elif row == 1:
            f, g = sample(), sample()
            forms = (f, g, tuple((-x - y) % p for x, y in zip(f, g)))
        else:
            f = sample()
            forms = tuple(tuple(w * x % p for x in f) for w in weights)
        F = tuple(sum(cs) % p for cs in zip(*forms))
        G = tuple(sum(a * c for a, c in zip(A, cs)) % p for cs in zip(*forms))
        actual = 0 if any(F) else (1 if any(G) else 2)
        if actual != row:
            continue
        leading = F if row == 0 else (G if row == 1 else f)
        scalar = evaluate(leading, U, p)
        if scalar:
            return forms, scalar


def inputs(W, V, Z, A, B, t, h, p):
    """Return the numerator h X_i, setting the radial parameter to one."""
    half = pow(2, -1, p)
    return [
        tuple((z + t * v - t * t * w * half
               + h * a * (v - t * w) + h * h * b * w) % p
              for w, v, z in zip(W, V, Z))
        for a, b in zip(A, B)
    ]


def verify_gram(weights, A, B, W, V, Z, t, h, p):
    rows = inputs(W, V, Z, A, B, t, h, p)
    cols = list(zip(*rows))
    for i in range(2):
        s = dot(weights, (1, 1, 1), cols[i], p)
        check(s == h * h * W[i] % p, "linear moment mismatch")
        for j in range(i + 1):
            g = dot(weights, cols[i], cols[j], p)
            expected = h * h * (Z[i] * W[j] + W[i] * Z[j] + V[i] * V[j])
            check(g == expected % p, "quadratic moment mismatch")


def verify_row(weights, A, B, U, forms, scalar, d, row, p):
    W = tuple(-2 * x % p for x in U)
    V = (0, 0)
    grid = range(2 * d + 1)
    reduced = []
    for t in grid:
        values = []
        for h in grid:
            pts = inputs(W, V, U, A, B, t, h, p)
            values.append(sum(evaluate(f, X, p) for f, X in zip(forms, pts)) % p)
        coeff = coefficients(values, p)
        check(not any(coeff[:row]), "a lower h coefficient did not vanish")
        u = 1 + t * t
        predicted = (scalar * pow(u, d, p),
                     2 * d * scalar * t * pow(u, d - 1, p),
                     2 * d * scalar * pow(u, d - 2, p) * ((d - 2) * t * t - 1))
        check(coeff[row] == predicted[row] % p, "leading h coefficient mismatch")
        reduced.append(coeff[row])
    actual_degree = max(i for i, x in enumerate(coefficients(reduced, p)) if x)
    check(actual_degree == 2 * d - row, "incorrect t degree")
    return len(grid) ** 2


def main():
    rng = Random(11922612)
    count_gram = count_row = evals = 0
    for p in (19, 23, 29, 43, 59, 71, 97, 101):
        for d in range(3, min(12, (p - 7) // 4) + 1):
            for _ in range(3):
                weights, A, B = frame(p, rng)
                U = (rng.randrange(1, p), rng.randrange(1, p))
                W = tuple(-2 * x % p for x in U)
                Z = tuple(rng.randrange(p) for _ in range(2))
                V = tuple(rng.randrange(p) for _ in range(2))
                for sign in (1, -1):
                    vec = tuple(sign * v for v in V)
                    for _ in range(9):
                        verify_gram(weights, A, B, W, vec, Z,
                                    rng.randrange(p), rng.randrange(1, p), p)
                        count_gram += 1
                for row in range(3):
                    forms, scalar = top_forms(weights, A, d, row, U, p, rng)
                    evals += verify_row(weights, A, B, U, forms, scalar, d, row, p)
                    count_row += 1
    print(f"Gram checks: {count_gram}")
    print(f"Reduced polynomials: {count_row}  interpolation samples: {evals}")


if __name__ == "__main__":
    main()
