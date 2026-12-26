from itertools import combinations, product
from fractions import Fraction

def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a&16:a^=19
    return r

def pw(a,n):
    r=1
    while n:
        if n&1:r=mul(r,a)
        a=mul(a,a);n>>=1
    return r

def div(a,b):
    assert b
    return mul(a,pw(b,14))

def pp(a):return(a,a^1)
def pm(a,b):return(mul(a[0],b[0]),mul(a[1],b[1]))
def col(a,b,c):return mul(a[0]^b[0],a[1]^c[1])==mul(a[0]^c[0],a[1]^b[1])
triple_count=0; col_count=0; stab_count=0
for abc in combinations(range(2,16),3):
    singles=list(map(pp,abc));S=set(singles+[pm(singles[i],singles[j]) for i,j in combinations(range(3),2)])
    assert len(S)==6
    for tri in combinations(S,3):
        if not col(*tri):continue
        col_count+=1
        x,y=tri[:2]
        det=mul(x[0],y[1])^mul(x[1],y[0]);assert det
        A=div(y[1]^x[1],det);B=div(x[0]^y[0],det);assert A and B
        assert {mul(A,z[0]) for z in tri}==set(abc),(abc,tri)
    for a,b in product(range(1,16),repeat=2):
        if (a,b)==(1,1):continue
        if {pm((a,b),x) for x in S}==S:
            stab_count+=1
            assert pw(a,3)==pw(b,3)==1 and len({a,b,1})==3
    triple_count+=1
for x,y,z in product(range(16),repeat=3):
    B=x^y^z;C=mul(x,y)^mul(x,z)^mul(y,z);D=mul(mul(x,y),z)
    u=mul(mul(x,x),y)^mul(mul(y,y),z)^mul(mul(z,z),x)
    v=mul(x,mul(y,y))^mul(y,mul(z,z))^mul(z,mul(x,x))
    H=pw(C,3)^mul(pw(B,3),D)^mul(D,D)
    assert u^v==D^mul(B,C)
    assert mul(u,v)==H
print({'field':'GF(16), polynomial x^4+x+1','distinct_type_triples':triple_count,'collinear_triples':col_count,'nonidentity_stabilizers':stab_count,'cubic_root_triples':4096,'status':'all assertions passed'})
print({'S6_derangement':str(Fraction(265,720)),'single_test_UUV':str(Fraction(1,3)+Fraction(1,4)+Fraction(1,48)),'lower_single':str(Fraction(1,3)+Fraction(1,4))})
# The cancellation identity is polynomial after multiplying by the nonzero
# brackets. Check independently with 2000 deterministic GF(16) samples.
import random
rng=random.Random(1192)
def summ(xs):
    r=0
    for x in xs:r^=x
    return r
for _ in range(2000):
    bs=rng.sample(range(16),4)
    ds={(i,j):rng.randrange(1,16) for i,j in combinations(range(4),2)}
    ts=[rng.randrange(1,16) for i in range(4)]
    E={(i,j):mul(ds[i,j],mul(ts[i],ts[j])) for i,j in ds}
    D=summ(E.values())
    A=summ(div(E[i,j],bs[i]^bs[j]) for i,j in E)
    C=summ(mul(div(E[i,j],bs[i]^bs[j]),mul(bs[i],bs[j])) for i,j in E)
    R=summ(mul(div(E[i,j],bs[i]^bs[j]),bs[j]) for i,j in E)
    N=mul(A,C)^mul(R,R)^mul(R,D)
    P01=mul(bs[0]^bs[1],bs[2]^bs[3]);P02=mul(bs[0]^bs[2],bs[1]^bs[3]);P03=mul(bs[0]^bs[3],bs[1]^bs[2])
    rho=mul(mul(ds[0,1],ds[2,3]),div(P02,P01))^mul(mul(ds[0,2],ds[1,3]),div(P01,P02))^mul(mul(ds[0,3],ds[1,2]),div(P01,P03))
    corner=mul(E[0,1],E[1,2]^E[1,3])^mul(E[0,2]^E[1,2],E[2,3])^mul(rho,mul(mul(ts[0],ts[1]),mul(ts[2],ts[3])))
    assert N==corner,(bs,ds,ts,N,corner)
print({'mixed_corner_identity_samples':2000,'seed':1192,'status':'all assertions passed'})
