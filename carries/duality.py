"""Test the weighted character inequalities on two composite moduli."""
from itertools import product
from collections import Counter
from math import gcd, prod
from fractions import Fraction as Q


def run(first, second):
    moduli = (first, first, second, second)
    zero = (0,)*4
    group = list(product(*(range(p) for p in moduli)))
    m = len(group)

    def plus(x,y):
        return tuple((a+b) % p for a,b,p in zip(x,y,moduli))

    def minus(x,y):
        return tuple((a-b) % p for a,b,p in zip(x,y,moduli))

    def op(s,t,a,b):
        return (a, a*s % first, b, b*t % second)

    def orth(x,st):
        s,t = st
        return (x[0]+s*x[1]) % first == (x[2]+t*x[3]) % second == 0

    def unit_fraction(p):
        u = [k for k in range(p) if gcd(k,p) == 1]
        return Q(sum(4*min(k,p-k)<p for k in u),len(u))

    def envelope(p):
        return max(unit_fraction(d) for d in range(2,p+1) if not p % d)

    plan = [(0,1),(1,2),(2,3),(3,1),(0,0)]
    other = [(1,0),(2,1),(3,2),(0,3),(1,1)]
    energies = []
    tables = []
    sizes = []
    for color,scheme in enumerate([plan,other]):
        masses = []
        objects = []
        for label,(s,t) in enumerate(scheme):
            subgroup = [op(s,t,a,b) for a,b in product(range(first),range(second))]
            # Deliberately unequal fiber sizes and two objects with the same residue.
            n = 3 + 2*label + color
            chosen = subgroup[:n-1]+[zero]
            masses.append(n)
            objects.extend((label,u) for u in chosen)
        count = Counter((min(i,j),max(i,j),plus(x,y))
                        for i,x in objects for j,y in objects)
        energy = sum(v*v for v in count.values())
        table = {x:sum(n*n for n,st in zip(masses,scheme) if orth(x,st)) for x in group}
        assert sum(v*v for v in table.values()) <= m*energy
        energies.append(energy)
        tables.append(table)
        sizes.append(masses)
    # Compute the witnesses in two ways, first from the actual decompositions
    # and then from annihilators. The character of a block reads its first digit.
    target = (1,0,1,0)
    left = 0
    for i,a in enumerate(plan):
        for j,b in enumerate(other):
            if not (gcd(a[0]-b[0],first)==gcd(a[1]-b[1],second)==1):
                continue
            component = [0,0]
            for k,p in enumerate((first,second)):
                component[k] = (b[k]*pow(b[k]-a[k],-1,p)) % p
            if all(0<4*min(v,p-v)<p for v,p in zip(component,(first,second))):
                left += (sizes[0][i]*sizes[1][j])**2
                found = [x for x in group if orth(x,b) and orth(minus(target,x),a)]
                assert len(found)==1 and found[0][::2] == tuple(component)
    good = [x for x in group if 0 < 4*min(x[0],first-x[0]) < first
            and 0 < 4*min(x[2],second-x[2]) < second]
    witness_sum = sum(tables[0][minus(target,x)]*tables[1][x] for x in good)
    scale = envelope(first)*envelope(second)
    assert 0 < left <= witness_sum
    assert sum(tables[1][x]**2 for x in good) <= scale*sum(n*n for n in tables[1].values())
    assert witness_sum**2 <= scale*m*m*prod(energies)
    return first,second,m,*energies,left,witness_sum,str(scale)


if __name__ == "__main__":
    print("q1,q2,characters,E1,E2,tuple_weight,witness_weight,unit_bound")
    for u,v in [(6,10),(8,9),(9,10),(10,12)]:
        print(*run(u,v),sep=",")
