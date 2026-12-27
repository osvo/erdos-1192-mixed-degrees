"""Check all triples in four affine-line families. Repeated lines are included."""
from collections import Counter, defaultdict
from itertools import product, combinations_with_replacement


def projective(p):
    for v in product(range(p), repeat=3):
        if any(v) and next(a for a in v if a) == 1:
            yield v


def columns(p):
    out = []
    for h, v in enumerate(projective(p)):
        a = ((h+1) % p, (h*h+2) % p, (2*h+1) % p)
        out.append(tuple(tuple((c+t*x) % p for c, x in zip(a, v)) for t in range(p)))
    return out


def block(p, cosets):
    lifts = defaultdict(set)
    decompositions = {}
    yset = set()
    for x, y, z in product(*cosets):
        v = tuple(x[j]+y[j]+z[j] for j in range(3))
        yset.add(v)
        t = tuple(a % p for a in v)
        lifts[t].add(v[0])
        decompositions[t] = (x[0], y[0], z[0])
    n = p**3
    image = len(lifts)
    assert n % image == 0 and len(yset) <= min(n, 27*image)
    steps = sum((x+1, y, z) in yset for x, y, z in yset)
    directed = len(yset)+steps  # Twice the overlap with a uniform bit.
    assert steps <= len(yset) - len({(y,z) for _,y,z in yset})
    if image == n:
        a = decompositions[(0,0,0)]
        b = decompositions[(1,0,0)]
        displacement = [(y-x) % p for x,y in zip(a,b)]
        assert sum(displacement) % p == 1
        largest = max(min(u, p-u) for u in displacement)
        assert p*steps <= n*(p-largest)
        for t, v in decompositions.items():
            vt = decompositions[((t[0]+1) % p, t[1], t[2])]
            assert all((y-x) % p == d for x,y,d in zip(v,vt,displacement))
    else:
        assert image*p <= n
    hit = 0
    for a,b,c in product(range(p), repeat=3):
        u = lifts.get((a,b,c), set())
        w = lifts.get(((a+1) % p,b,c), set())
        if u or w:
            hit += 1+int(any(x+1 in w for x in u))
    assert directed <= 2*n and hit <= 2*image
    return n//image, hit, directed, len(yset)


def rows():
    for p in [2,3,5,7]:
        family = columns(p)
        totals = defaultdict(Counter)
        for indices in combinations_with_replacement(range(len(family)), 3):
            kernel, hit, directed, support = block(p, [family[j] for j in indices])
            c = totals[kernel]
            c['triples'] += 1
            c['max_prediction'] = max(c['max_prediction'], hit)
            c['max_overlap'] = max(c['max_overlap'], directed)
            c['full_lifts'] += int(support == p**3)
        for kernel, c in sorted(totals.items()):
            yield (p, len(family), kernel, c['triples'], c['full_lifts'],
                   c['max_prediction'], c['max_overlap'], 2*p**3)


if __name__ == "__main__":
    print("p,lines,kernel,triples,injective_integer,max_bit_hits,max_overlap,denominator")
    for row in rows():
        print(*row, sep=",", flush=True)
