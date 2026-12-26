"""Ordered triples with equal vector sums, integer sums or exact digit sums."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


class Field:
    def __init__(self, p, e):
        assert (p, e) in ((5, 1), (7, 1), (3, 2))
        self.p, self.e = p, e
        self.q = p**e
        self.k = range(self.q)

        def times(a, b):
            # For e=2 use T^2=-1 over F_3. Encode a+bT by a+p*b.
            x, y = a % p, a // p
            z, w = b % p, b // p
            return (x*z-y*w) % p + p*((x*w+y*z) % p)

        self.add = [[(x % p+y % p) % p+p*((x//p+y//p) % p) for y in self.k]
                    for x in self.k]
        self.sub = [[self.add[y].index(x) for y in self.k] for x in self.k]
        self.mul = [[times(x, y) for y in self.k] for x in self.k]
        assert all(sorted(self.mul[x]) == list(self.k) for x in range(1, self.q))
        for x, y, z in product(self.k, repeat=3):
            assert self.mul[x][self.add[y][z]] == self.add[self.mul[x][y]][self.mul[x][z]]
            assert self.mul[x][self.mul[y][z]] == self.mul[self.mul[x][y]][z]

    def total(self, terms):
        v = 0
        for t in terms:
            v = self.add[v][t]
        return v


def span_of_directions(field):
    """Compute the k-rank of the joint directions for equality of first sums."""
    k, add, sub, mul = field.k, field.add, field.sub, field.mul
    groups = defaultdict(list)
    for t in product(k, repeat=3):
        groups[field.total(t)].append(t)
    pivots = {}
    for ts in groups.values():
        for t, u in product(ts, repeat=2):
            dx = [sub[b][a] for a, b in zip(t, u)]
            dy = [sub[mul[b][b]][mul[a][a]] for a, b in zip(t, u)]
            c = [sub[mul[dx[i]][dy[j]]][mul[dx[j]][dy[i]]]
                 for i, j in ((1, 2), (2, 0), (0, 1))]
            if not any(c):
                continue
            row = c + [mul[z][d] for arg in (t, u)
                       for a, z in zip(arg, c) for d in (a, mul[a][a])]
            for i in (0, 1):
                assert field.total(row[3+i:9:2]) == field.total(row[9+i:15:2])
            for j in range(len(row)):
                value = row[j]
                if not value:
                    continue
                if j not in pivots:
                    inverse = mul[value].index(1)
                    pivots[j] = [mul[inverse][v] for v in row]
                    break
                row = [sub[v][mul[value][b]] for v, b in zip(row, pivots[j])]
    assert len(pivots) == 13
    return len(pivots)


def digit_test(p, e):
    field = Field(p, e)
    k, add, mul = field.k, field.add, field.mul
    rng = Random(3700+p*10+e)
    n = 6*e
    # Composition of invertible elementary maps over the prime field.
    steps = [(*rng.sample(range(n), 2), rng.randrange(1, p)) for _ in range(6*n)]
    shifts = [[rng.randrange(p) for _ in range(n)] for _ in range(3)]

    def transform(point, color):
        d = [(x//p**j) % p for x in point for j in range(e)]
        for to, src, factor in steps:
            d[to] = (d[to]+factor*d[src]) % p
        return tuple((x+y) % p for x, y in zip(d, shifts[color]))

    pieces = []
    for i in range(3):
        points = []
        for a in k:
            offset = [rng.choice(k) for _ in range(3)]
            g = [rng.choice(k) for _ in range(2)]
            for u in k:
                y = offset.copy()
                y[i] = u
                z = [add[g[0]][mul[u][a]], add[g[1]][mul[u][mul[a][a]]]]
                points.append(transform([a, *y, *z], i))
        assert len(set(points)) == field.q**2
        pieces.append(points)

    def value(d, base):
        return sum(a*base**j for j, a in enumerate(d))

    exact, vector, integer = Counter(), Counter(), Counter()
    # Base 3p-2 is larger than the largest possible sum in a digit.
    no_carry = 3*p-2
    for a, b, c in product(*pieces):
        digits = tuple(x+y+z for x, y, z in zip(a, b, c))
        exact[value(digits, no_carry)] += 1
        vector[value([x % p for x in digits], p)] += 1
        integer[value(digits, p)] += 1
    M = field.q**6
    assert sum(exact.values()) == sum(vector.values()) == sum(integer.values()) == M
    assert len(exact) >= max(len(integer), len(vector))
    # Distinct packed sums have no digit carries in the auxiliary radix.
    merged_vector, merged_integer = Counter(), Counter()
    for encoding, m in exact.items():
        digits = [(encoding//no_carry**j) % no_carry for j in range(n)]
        merged_vector[value([x % p for x in digits], p)] += m
        merged_integer[value(digits, p)] += m
    assert merged_vector == vector and merged_integer == integer

    def repeated(dist):
        return sum(m for m in dist.values() if m >= 2)

    assert 0 < repeated(exact) <= min(repeated(vector), repeated(integer))
    assert repeated(exact) <= 2*(M-len(integer))
    rank = span_of_directions(field)
    print(f"{p},{e},{rank},{M},{repeated(vector)},{repeated(integer)},"
          f"{repeated(exact)},{len(integer)},{len(exact)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable assertions.")
    print("p,e,rank,inputs,repeated_vector,repeated_integer,repeated_exact,integer_image,exact_image")
    for args in ((5, 1), (7, 1), (3, 2)):
        digit_test(*args)
