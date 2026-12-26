import random
from check_mixed import mul,pw,div,br
from check_exact_params import conjugates,ordinary,P,q

def data(triple):
    U,V,Z=triple
    a,b,c=[div(P(R,0,3),P(R,0,2)) for R in triple]
    h=mul(mul(a,b),c)
    d={(i,j):mul(mul(br(U,i,j),br(V,i,j)),br(Z,i,j)) for i in range(4) for j in range(i+1,4)}
    scale=pw(div(1,mul(d[0,2],d[1,3])),2)
    return h,a^b^c^h,{ij:mul(scale,v) for ij,v in d.items()},scale

def character(triple,t):
    U,V,Z=triple
    A=B=C=0
    for i in range(4):
        for j in range(i+1,4):
            v=mul(mul(br(V,i,j),br(Z,i,j)),mul(t[i],t[j]))
            A^=v
            B^=mul(v,br(U,i,j))
            C^=mul(v,mul(U[i][1],U[j][1]))
    assert pw(A,q)==A and pw(B,q)==B and pw(C,q)==C
    if B==0: return 0
    z=div(mul(A,C),mul(B,B))
    trace=z^pw(z,2)
    assert trace in (0,1)
    return trace

def align(triple,old_d,new_d):
    r={ij:div(old_d[ij],new_d[ij]) for ij in old_d}
    s0=pw(div(mul(r[0,1],r[0,2]),r[1,2]),128)
    s=[s0]+[div(r[0,j],s0) for j in range(1,4)]
    for (i,j),v in r.items(): assert mul(s[i],s[j])==v
    for i in range(4): assert pw(s[i],q)==s[(i+1)%4]
    U,V,Z=triple
    return U,V,[(mul(s[i],u),mul(s[i],v)) for i,(u,v) in enumerate(Z)]

if __name__=='__main__':
    rng=random.Random(21826)
    univ=[conjugates(x) for x in range(1,256)]
    univ=[x for x in univ if ordinary(x)]
    buckets={}
    for _ in range(300):
        tr=tuple(rng.choices(univ,k=3)); h,rho,d,scale=data(tr)
        buckets.setdefault(h,[]).append((tr,rho,d))
    checks=0
    for bucket in buckets.values():
        if len(bucket)<2: continue
        for _ in range(20):
            (tr0,rho0,d0),(tr1,rho1,d1)=rng.sample(bucket,2)
            tr1=align(tr1,d0,d1)
            t=conjugates(rng.choice(range(1,256)))
            t=[v for _,v in t]
            D=0
            for (i,j),v in d0.items(): D^=mul(v,mul(t[i],t[j]))
            if D==0: continue
            N=1
            for x in t:N=mul(N,x)
            lam=rho0^rho1
            assert pw(lam,q)==lam
            rhs=div(mul(lam,N),mul(D,D))
            rhs=rhs^pw(rhs,2)
            lhs=character(tr0,t)^character(tr1,t)
            assert lhs==rhs,(tr0,tr1,t,lhs,rhs)
            checks+=1
    print('arithmetic trace-change checks passed:',checks)
