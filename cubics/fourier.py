"""Check two Fourier comparisons by direct enumeration in the target."""
from itertools import product


def ordinary(p, reverse):
    count = [0]*p**3
    sign = -1 if reverse else 1
    shift = (2*pow(3,-1,p) % p) if reverse else 0
    for x,y,z in product(range(p), repeat=3):
        s = (sign*(x-y)+2*z)%p
        u = (sign*(x*x-y*y)+2*z*z+shift)%p
        w = (sign*(x**3-y**3-y)+2*(z**3+2*z))%p
        count[(s*p+u)*p+w]+=1
    return count


def enlarged(p, reverse):
    # Y_d(t)=(t,t^2,t^3+d*t^2).
    # The paired surface is evaluated on its two power-sum coordinates.
    a, d, c = (2,1,-1) if reverse else (1,0,1)
    shift = (8*pow(9,-1,p) % p) if reverse else 0
    f, g = 3*pow(2*a,-1,p)%p, pow(2*a*a,-1,p)
    count = [0]*p**3
    for A,B,v in product(range(p), repeat=3):
        s=(A+c*v)%p
        u=(B+c*v*v+shift)%p
        w=(f*A*B-g*A**3+d*B+c*(v**3+2*v*v)+shift)%p
        count[(s*p+u)*p+w]+=1
    return count


def run(p):
    x,y = ordinary(p,False),ordinary(p,True)
    assert sum(x)==sum(y)==p**3
    error = [a-b for a,b in zip(x,y)]
    inv2, off = pow(2,-1,p), 2*pow(3,-1,p)%p
    for i,(s,u,w) in enumerate(product(range(p), repeat=3)):
        diff=(u-s*s*inv2)%p
        assert error[i]==int(diff==0)-int(diff==off)
    bad = sum(d!=0 for d in error)
    square = sum(d*d for d in error)
    assert bad==square==2*p*p
    a,b=enlarged(p,False),enlarged(p,True)
    assert sum(a)==sum(b)==p**3
    assert a==b
    return p,p**3,bad,square,sum(i!=j for i,j in zip(a,b))


if __name__=="__main__":
    print("p,targets,ordinary_unequal,sum_squared_difference,enlarged_unequal")
    for p in (5,7,11,13,17,19,23,29,31,41):
        print(*run(p),sep=",")
