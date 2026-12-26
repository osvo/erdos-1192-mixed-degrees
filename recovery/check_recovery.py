"""Finite checks for the affine recovery note. Run with Python 3.10 or newer."""

from collections import Counter
from itertools import permutations, product
from random import Random


def tables(q):
    """Return addition, subtraction and multiplication for primes or F_4."""
    k = range(q)
    if q == 4:
        # a + b*T is encoded by a+2*b, with T^2=T+1.
        add = [[a ^ b for b in k] for a in k]

        def mul4(x, y):
            a, b = x % 2, x // 2
            c, d = y % 2, y // 2
            return (a*c ^ b*d) + 2*(a*d ^ b*c ^ b*d)

        mul = [[mul4(a, b) for b in k] for a in k]
    else:
        assert q in (2, 3, 5, 7, 11)
        add = [[(a + b) % q for b in k] for a in k]
        mul = [[(a * b) % q for b in k] for a in k]
    sub = [[add[b].index(a) for b in k] for a in k]
    for a, b, c in product(k, repeat=3):
        assert mul[a][add[b][c]] == add[mul[a][b]][mul[a][c]]
        assert mul[a][mul[b][c]] == mul[mul[a][b]][c]
        assert add[a][add[b][c]] == add[add[a][b]][c]
    for a in range(1, q):
        assert sorted(mul[a]) == list(k)
    return add, sub, mul


def check_cubes(q, r, trials=1500):
    """Expand both third differences on the eight vertices directly."""
    rand = Random(87021 + q*100 + r)
    add, sub, mul = tables(q)
    indices = range(r)
    pairs = list(permutations(indices, 2))

    def rand_table():
        return [rand.randrange(q) for _ in range(q)]

    f = {ij: rand_table() for ij in pairs}
    g = [rand_table() for _ in indices]
    slopes = [rand.randrange(1, q) for _ in indices]

    def L(i, x):
        return mul[slopes[i]][x]

    def H(t):
        s = 0
        for i in indices:
            s = add[s][g[i][t[i]]]
        for j, i in pairs:
            s = sub[s][mul[L(i, t[i])][f[j, i][t[j]]]]
        return s

    def diff(t, *directions):
        if not directions:
            return H(t)
        # Sparse directions contain (coordinate, field element) pairs.
        moved = list(t)
        for a, b in directions[0]:
            moved[a] = add[moved[a]][b]
        return sub[diff(moved, *directions[1:])][diff(t, *directions[1:])]

    for _ in range(trials):
        t = [rand.randrange(q) for _ in indices]
        i, j, ell = rand.sample(indices, 3)
        x, y, u = [rand.randrange(q) for _ in range(3)]

        def D(a, b, h, k):
            row, start = f[a, b], t[a]
            left = add[row[add[add[start][h]][k]]][row[start]]
            right = add[row[add[start][h]]][row[add[start][k]]]
            return sub[left][right]

        base = t.copy()
        base[j] = add[t[j]][add[x][y]]
        first = [(i, x), (j, sub[0][x])]
        val = diff(base, first, [(i, y), (j, sub[0][y])], [(ell, u)])
        vec = add[D(i, ell, x, y)][D(j, ell, x, y)]
        assert val == sub[0][mul[L(ell, u)][vec]]
        base[j] = add[t[j]][x]
        val = diff(base, first, [(i, y), (ell, sub[0][y])], [(j, u)])
        term1 = mul[L(i, y)][D(j, i, x, u)]
        term2 = mul[L(j, u)][D(i, j, x, y)]
        term3 = mul[L(ell, y)][D(j, ell, x, u)]
        assert val == sub[sub[term1][term2]][term3]
    return 2*trials


def check_collisions(q):
    """Exhaust V=k^2, K=0 x k, with a known quadratic graph and an arbitrary one."""
    k = range(q)
    add, sub, mul = tables(q)
    V = range(q*q)
    K = k  # In the encoding (a,b) -> qa+b.
    plus = [[q*add[x//q][y//q]+add[x%q][y%q] for y in V] for x in V]
    minus = [[q*sub[x//q][y//q]+sub[x%q][y%q] for y in V] for x in V]
    scale = [[q*mul[s][x//q]+mul[s][x%q] for x in V] for s in k]
    quad = []
    for a, b in product(k, repeat=2):
        z = add[mul[a][a]][b]
        quad.append(q*z + add[z][a])
    rng = Random(5000+q)
    arbitrary = [rng.randrange(q*q) for _ in V]

    def second(F, x, h, w):
        diagonal = plus[F[plus[plus[x][h]][w]]][F[x]]
        cross = plus[F[plus[x][h]]][F[plus[x][w]]]
        return minus[diagonal][cross]

    count = coincidences = 0
    for scalar, x, h, t, u, v in product(k, V, range(q, q*q), V, K, K):
        a = plus[scale[scalar][h]][u]
        b = plus[scale[scalar][t]][v]
        X1, X2, X3 = plus[plus[x][h]][b], plus[x][t], plus[x][a]
        Y1, Y2, Y3 = plus[plus[x][t]][a], plus[x][h], plus[x][b]
        assert plus[plus[X1][X2]][X3] == plus[plus[Y1][Y2]][Y3]
        for F in (quad, arbitrary):
            lhs = plus[plus[F[X1]][F[X2]]][F[X3]]
            rhs = plus[plus[F[Y1]][F[Y2]]][F[Y3]]
            assert minus[lhs][rhs] == minus[second(F, x, h, b)][second(F, x, t, a)]
            if F is quad:
                assert lhs == rhs
            else:
                coincidences += int(lhs == rhs)
        hh = minus[X1][Y3]
        tt = minus[Y1][X3]
        xx = minus[X2][tt]
        # Recover the scalar by division on V/K rather than storing all pairs.
        ss = mul[hh//q].index(minus[X3][xx]//q)
        uu = minus[minus[X3][xx]][scale[ss][hh]]
        vv = minus[minus[Y3][xx]][scale[ss][tt]]
        assert (hh, tt, xx, ss, uu, vv) == (h, t, x, scalar, u, v)
        count += 1
    assert count == q**8*(q-1)
    return count, coincidences


def sum_distribution(p, pieces):
    """Convolve point lists without using the expected formulas."""
    counts = {tuple(0 for _ in pieces[0][0]): 1}
    for piece in pieces:
        new = Counter()
        for point, m in counts.items():
            for term in piece:
                new[tuple((x+y) % p for x, y in zip(point, term))] += m
        counts = new
    assert sum(counts.values()) == p**(2*len(pieces))
    return counts


def example(p, r, low):
    assert p > r
    pieces = []
    C = [(1, 0), (0, 1), (-1, -1)]
    for i in range(r):
        points = []
        for x, u in product(range(p), repeat=2):
            y = [0]*r
            y[i] = u
            if r == 3 and not low:
                y[(i+1) % 3], y[(i+2) % 3] = x*x, -x*x
                z = [C[i][h]*x**3 + (C[(i+1) % 3][h]-C[(i+2) % 3][h])*x*u
                     for h in range(2)]
            else:
                for d, j in enumerate((j for j in range(r) if j != i), 2):
                    y[j] = x**d
                if low:
                    z = [u*x**d for d in range(1, r)]
                else:
                    z = [x*int(h == i) for h in range(r-1)]
            points.append(tuple(a % p for a in [x, *y, *z]))
        assert len(set(points)) == p*p
        pieces.append(points)
    # A second energy count uses input multisets and the predicted free ranks.
    permutations_per_multiset = Counter(tuple(sorted(xs)) for xs in product(range(p), repeat=r))
    expected = 0
    for multiset, orders in permutations_per_multiset.items():
        d = len(set(multiset))
        rank = d if low else (min(2, d) if r == 3 else 1)
        expected += orders**2 * p**(2*r-rank)
    for piece in pieces:
        actual = sum(m*m for m in sum_distribution(p, [piece]*r).values())
        assert actual == expected
    if low:
        return expected, None
    counts = sum_distribution(p, pieces)
    if r >= 4:
        assert len(counts) == p**(2*r)
        assert set(counts.values()) == {1}
        return expected, len(counts)
    # Compare all mixed counts with the affine formula on the sum fibers.
    formulas = Counter()
    for t in product(range(p), repeat=3):
        s = sum(t) % p
        for Y in product(range(p), repeat=3):
            z = []
            for h in range(2):
                value = sum(t[i]*(s*s*C[i][h]+(C[(i+1) % 3][h]-C[(i+2) % 3][h])*Y[i])
                            for i in range(3))
                z.append(value % p)
            formulas[(s, *Y, *z)] += 1
    assert formulas == counts
    sizes = Counter(key[:4] for key in counts)
    full = sum(n == p*p for n in sizes.values())
    assert full >= (p-2)*p**3
    return expected, full


def line_test(q):
    """Exhaust all nonempty T and verify the count for T + scalar*T."""
    add, _, mul = tables(q)
    for mask in range(1, 2**q):
        T = [x for x in range(q) if mask >> x & 1]
        total = bad = 0
        for s in range(q):
            counts = Counter(add[x][mul[s][y]] for x, y in product(T, repeat=2))
            total += sum(c*c for c in counts.values())
            bad += 2*len(counts) <= q
        n = len(T)
        assert total == q*n*n + n**3*(n-1)
        assert bad*n*n <= q*q
    return 2**q-1


def digit_checks():
    """Use proper subsets of the ternary example with a shift in each color."""
    p, n, r = 5, 6, 3
    X = p**n
    shifts = [(i, 0, i, 0, i+1, 1) for i in range(r)]
    C = [(1, 0), (0, 1), (-1, -1)]
    pieces = []
    for i in range(r):
        pts = []
        for x, u in product(range(p), repeat=2):
            if x == u:
                continue
            y = [0]*r
            y[i] = u
            y[(i+1) % r], y[(i+2) % r] = x*x, -x*x
            z = [C[i][h]*x**3 + (C[(i+1) % 3][h]-C[(i+2) % 3][h])*x*u
                 for h in range(2)]
            pts.append(tuple(a % p for a in [x, *y, *z]))
        pieces.append(pts)

    def value(t):
        return sum(a*p**j for j, a in enumerate(t))

    def shift(b, xi):
        return tuple((a+c) % p for a, c in zip(b, xi))

    def unshift(d, carry):
        return tuple((a-c-sum(xi[j] for xi in shifts)) % p
                     for j, (a, c) in enumerate(zip(d, carry)))

    targets = 0
    checked = 0
    energies = []
    for i, piece in enumerate(pieces):
        ds = [shift(b, shifts[i]) for b in piece]
        integers = [value(t) for t in ds]
        sums = Counter(sum(t) for t in product(integers, repeat=r))
        digit_sums = Counter(tuple(sum(t) % p for t in zip(*rows))
                             for rows in product(ds, repeat=r))
        e_int = sum(m*m for m in sums.values())
        e_digit = sum(m*m for m in digit_sums.values())
        assert e_digit <= (2*r-1)**n * e_int
        energies.append((e_int, e_digit))
    for rows in product(*pieces):
        ds = [shift(b, xi) for b, xi in zip(rows, shifts)]
        m = sum(map(value, ds))
        if m >= X:
            continue
        targets += 1
        carry = [0]
        digits = []
        for column in zip(*ds):
            out, digit = divmod(sum(column)+carry[-1], p)
            digits.append(digit)
            carry.append(out)
        assert value(digits) == m and carry.pop() == 0
        actual = unshift(digits, carry)
        assert tuple(sum(t) % p for t in zip(*rows)) == actual
        for guess in product(range(r), repeat=2):
            wrong = carry[:-2] + list(guess)
            requested = unshift(digits, wrong)
            assert actual[:4] == requested[:4]
            omega = tuple((u-v) % p for u, v in zip(carry[-2:], guess))
            assert shift(actual[-2:], omega) == requested[-2:]
            checked += 1
    assert targets and checked == 9*targets
    print(f"integer tuples={targets} carry comparisons={checked} energies={energies}")


def main():
    if not __debug__:
        raise RuntimeError("Do not disable assertions.")
    fields = (2, 3, 4, 5, 7, 11)
    print("Nonempty line subsets:", sum(line_test(q) for q in fields))
    print("Third differences:", sum(check_cubes(q, r) for q in fields for r in (3, 4, 6)))
    for q in (2, 3, 4, 5):
        count, arbitrary = check_collisions(q)
        print(f"q={q} recovered tuples={count} arbitrary graph coincidences={arbitrary}")
    for p, r in ((5, 3), (7, 3), (5, 4)):
        sharp, covered = example(p, r, False)
        low, _ = example(p, r, True)
        label = "invertible fibers" if r == 3 else "unique mixed targets"
        print(f"p={p} r={r} sharp energy={sharp} low energy={low} {label}={covered}")
    digit_checks()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
