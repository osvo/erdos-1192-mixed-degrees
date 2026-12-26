"""Directly check collision lines and the isolated-fiber count over small fields."""
from collections import Counter, defaultdict
from itertools import product
from math import factorial
from random import Random


def det(cols):
    """The columns form a square matrix of order 1 through 4."""
    n = len(cols)
    if n == 1:
        return cols[0][0]
    if n == 2:
        (a, b), (c, d) = cols
        return a*d-b*c
    if n == 3:
        (a, b, c), (d, e, f), (g, h, i) = cols
        return a*(e*i-f*h)-d*(b*i-c*h)+g*(b*f-c*e)
    assert n == 4
    return sum((-1)**i * cols[i][0] *
               det([col[1:] for j, col in enumerate(cols) if i != j])
               for i in range(n))


def perform(p, r, power):
    """Use first coordinate a^power and slope (a,a^2,...,a^(r-1))."""
    rng = Random(p*100+r*10+power)
    k, colors, high = range(p), range(r), range(r-1)
    D = max(power, r-1)
    assert p > D
    slope = [[pow(a, j+1, p) for j in high] for a in k]
    f = [[[rng.randrange(p) if j != i else 0 for j in colors] for a in k]
         for i in colors]
    g = [[[rng.randrange(p) for j in high] for a in k] for _ in colors]
    w = {}
    for a in k:
        derivative = power * pow(a, power-1, p) % p
        if derivative:
            w[a] = [((j+1)*pow(a, j, p)*pow(derivative, -1, p)) % p for j in high]
    by_s = defaultdict(list)
    offset, const = {}, {}
    all_args = list(product(k, repeat=r))
    for t in all_args:
        by_s[sum(a**power for a in t) % p].append(t)
        offset[t] = [sum(f[i][a][j] for i, a in enumerate(t)) % p for j in colors]
        const[t] = [(sum(g[i][a][j]-offset[t][i]*slope[a][j]
                         for i, a in enumerate(t))) % p for j in high]

    def output(t, Y):
        return tuple((const[t][j]+sum(Y[i]*slope[a][j] for i, a in enumerate(t))) % p
                     for j in high)

    good = total_dirs = forced = actual = covered = most = 0
    for labels in by_s.values():
        # Build the mixed table directly with free variables u, before elimination.
        counts = Counter()
        for t in labels:
            for u in all_args:
                middle = tuple((offset[t][i]+u[i]) % p for i in colors)
                last = tuple(sum(g[i][a][j]+u[i]*slope[a][j]
                                 for i, a in enumerate(t)) % p for j in high)
                counts[middle, last] += 1
        covered += len(counts)
        actual += sum(m for m in counts.values() if m >= 2)
        for t in labels:
            lines = set()
            dirs = Counter()
            for b in labels:
                if any(a not in w for a in b):
                    continue
                A = [[(slope[b[i]][j]-slope[t[i]][j]) % p for j in high] for i in colors]
                c = [((-1)**i * det(A[:i]+A[i+1:])) % p for i in colors]
                if not any(c):
                    continue
                assert all(sum(c[i]*A[i][j] for i in colors) % p == 0 for j in high)
                J = det([[1]+[c[i]*v % p for v in w[b[i]]] for i in colors]) % p
                if not J:
                    continue
                good += 1
                skip = next(i for i in colors if c[i])
                unit = pow(c[skip], -1, p)
                direction = tuple(u*unit % p for u in c)
                dirs[direction] += 1
                # Set Y_skip to zero and use Cramer's rule for the other entries.
                rhs = [(const[t][j]-const[b][j]) % p for j in high]
                B = A[:skip]+A[skip+1:]
                inverse = pow(det(B), -1, p)
                start = [det(B[:j]+[rhs]+B[j+1:])*inverse % p for j in high]
                start.insert(skip, 0)
                for step in k:
                    Y = tuple((y+step*v) % p for y, v in zip(start, direction))
                    z = output(t, Y)
                    assert z == output(b, Y) and counts[Y, z] >= 2
                    lines.add(Y)
            total_dirs += len(dirs)
            most = max(most, max(dirs.values(), default=0))
            assert most <= D**r
            assert len(lines)*factorial(r)*2**(r+2) >= p*len(dirs)
            forced += len(lines)
    missed = p**(2*r)-covered
    assert good > 0 and 0 < forced <= actual <= 2*missed
    print(f"{r},{p},{power},{good},{total_dirs},{most},{forced},{actual},{missed}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable assertions.")
    print("r,p,x_power,good_pairs,directions_summed,max_fiber,forced,repeated,missed")
    for r, p in ((3, 5), (3, 7), (4, 5)):
        for power in (1, 2):
            perform(p, r, power)
