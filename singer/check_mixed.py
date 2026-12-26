import random

# GF(2^8), modulus x^8+x^4+x^3+x+1.
def mul(a,b):
    c=0
    while b:
        if b&1: c^=a
        b>>=1; a<<=1
        if a&256: a^=0x11b
    return c
def pw(a,n):
    z=1
    while n:
        if n&1: z=mul(z,a)
        a=mul(a,a); n>>=1
    return z
def div(a,b): return mul(a,pw(b,254))
def br(rows,i,j): return mul(rows[i][0],rows[j][1])^mul(rows[j][0],rows[i][1])
def check(rng):
    rows=[]
    for slot in range(3):
        while True:
            x=[(1,rng.randrange(256)) for _ in range(4)]
            if len({r[1] for r in x})==4: break
        rows.append(x)
    U,V,Z=rows
    t=[rng.randrange(1,256) for _ in range(4)]
    edge=lambda i,j: mul(mul(mul(br(U,i,j),br(V,i,j)),br(Z,i,j)),mul(t[i],t[j]))
    E={(i,j):edge(i,j) for i in range(4) for j in range(i+1,4)}
    q={(i,j):mul(br(V,i,j),br(Z,i,j)) for i in range(4) for j in range(i+1,4)}
    A=C=D=R=0
    for (i,j),v in q.items():
        T=mul(v,mul(t[i],t[j]))
        A^=T; C^=mul(T,mul(U[i][1],U[j][1]))
        D^=mul(T,br(U,i,j))
        R^=div(mul(E[i,j],U[j][1]),br(U,i,j))
    N=mul(A,C)^mul(R,R)^mul(R,D)
    p=lambda i,j:mul(br(U,i,j),br(U,*sorted(set(range(4))-{i,j})))
    rho=mul(mul(E[0,1],E[2,3]),div(p(0,2),p(0,1)))
    rho^=mul(mul(E[0,2],E[1,3]),div(p(0,1),p(0,2)))
    rho^=mul(mul(E[0,3],E[1,2]),div(p(0,1),p(0,3)))
    corner=mul(E[0,1],E[1,2]^E[1,3])^mul(E[0,2]^E[1,2],E[2,3])^rho
    assert N==corner,(rows,t,N,corner)

if __name__=='__main__':
    rng=random.Random(813761)
    for _ in range(10000): check(rng)
    print('10000 random GF(256) mixed-cancellation checks passed')
