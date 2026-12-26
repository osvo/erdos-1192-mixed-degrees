import random
from check_mixed import mul,pw,div,br

q=4
def conjugates(theta):
    return [(1,pw(theta,q**i)) for i in range(4)]
def ordinary(rows):
    return len({v for _,v in rows})==4
def P(rows,i,j):
    l,h=sorted(set(range(4))-{i,j})
    return mul(br(rows,i,j),br(rows,l,h))
def field4(x): return pw(x,q)==x
def check(U,V,Z):
    a=div(P(U,0,3),P(U,0,2))
    b=div(P(V,0,3),P(V,0,2))
    c=div(P(Z,0,3),P(Z,0,2))
    assert pw(a,q)==(a^1) and pw(b,q)==(b^1) and pw(c,q)==(c^1)
    d={(i,j):mul(mul(br(U,i,j),br(V,i,j)),br(Z,i,j)) for i in range(4) for j in range(i+1,4)}
    opp=lambda i,j:mul(d[i,j],d[tuple(sorted(set(range(4))-{i,j}))])
    norm=opp(0,2)
    assert field4(norm)
    scale=pw(div(1,norm),2)  # square root in F4; squaring twice is identity.
    assert mul(scale,scale)==div(1,norm)
    d={ij:mul(scale,v) for ij,v in d.items()}
    opp=lambda i,j:mul(d[i,j],d[tuple(sorted(set(range(4))-{i,j}))])
    h=mul(mul(a,b),c)
    assert opp(0,2)==1 and opp(0,3)==h and opp(0,1)==pw(h,q)
    rho=mul(opp(0,1),div(P(U,0,2),P(U,0,1)))
    rho^=mul(opp(0,2),div(P(U,0,1),P(U,0,2)))
    rho^=mul(opp(0,3),div(P(U,0,1),P(U,0,3)))
    assert rho==a^b^c^h
    return h,rho

if __name__=='__main__':
    rng=random.Random(122981)
    universe=[conjugates(x) for x in range(1,256)]
    universe=[x for x in universe if ordinary(x)]
    results=[]
    for _ in range(10000): results.append(check(*rng.choices(universe,k=3)))
    print('10000 random cyclic F_256/F_4 parameter checks passed')
    print('distinct (h,rho) pairs:',len(set(results)))
