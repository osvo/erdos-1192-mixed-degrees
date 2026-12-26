"""Finite checks of the adjustments used in cubics/groups.tex."""
from itertools import permutations, product

perms3=list(permutations(range(3)))
perms4=list(permutations(range(4)))

def parity(p): return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2

def wreath_action(p,f): return tuple(2*p[i]+(b^f[p[i]]) for i in range(3) for b in range(2))

def deranges(p): return all(i!=j for i,j in enumerate(p))

V=[f for f in product(range(2),repeat=3) if sum(f)%2==0]
checked=0
for p in perms3:
    if parity(p)!=1: continue
    for f in product(range(2),repeat=3):
        choices=[v for v in V if deranges(wreath_action(p,tuple(a^b for a,b in zip(f,v))))]
        assert len(choices)==2
        checked+=1
print('Paired block transpositions: 2 deranging even-flip adjustments in each of',checked,'cases')

# S4 acts on its three partitions into two unordered pairs.
parts=[frozenset((frozenset(a),frozenset(set(range(4))-set(a)))) for a in ((0,1),(0,2),(0,3))]
def quotient(p):
    return tuple(parts.index(frozenset(frozenset(p[i] for i in pair) for pair in partition)) for partition in parts)
for q in perms3:
    fiber=[p for p in perms4 if quotient(p)==q]
    assert len(fiber)==4
    n=sum(deranges(p) for p in fiber)
    if q==(0,1,2): assert n==3
    elif parity(q): assert n==2
    else: assert n==0
print('Natural S4: quotient identity has 3 derangements; each transposition has 2; rotations have 0')

# All surjective subspaces of F3^2: either full or a line with both entries nonzero.
spaces=[list(product(range(3),repeat=2)),[(x,x) for x in range(3)],[(x,(-x)%3) for x in range(3)]]
for W in spaces:
    for a,b in product(range(3),repeat=2):
        assert any((a+x)%3 and (b+y)%3 for x,y in W)
print('Two linked cubic rotations: simultaneous nonidentity choices exist for every affine shift')
