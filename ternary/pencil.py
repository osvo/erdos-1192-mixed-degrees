"""Exhaust the explicit pencil. No field arithmetic outside Python integers."""
from itertools import product


def points(p, second):
    sign = -1 if second else 1
    for x, u in product(range(p), repeat=2):
        a, b = (x**3, u) if second else (u, x**3)
        yield (x, a % p, b % p, sign*x*x % p, (u*x-x**4) % p,
               sign*(u*x*x-x**5) % p)


def counts(p):
    first, second = list(points(p, False)), list(points(p, True))
    result = [0]*(p**6)
    for x in first:
        for y in first:
            a, b, c, d, e, f = ((i+j) % p for i, j in zip(x, y))
            for v in second:
                h = (a+v[0]) % p
                h = p*h+(b+v[1]) % p
                h = p*h+(c+v[2]) % p
                h = p*h+(d+v[3]) % p
                h = p*h+(e+v[4]) % p
                h = p*h+(f+v[5]) % p
                result[h] += 1
    return result


def verify(p):
    mult = counts(p)
    assert sum(mult)==p**6
    inv2 = pow(2,-1,p)
    squares = {x*x % p for x in range(1,p)}
    generic, miss, hit, exceptional_hit = 0, 0, 0, 0
    for i, (s,u,w,r,z1,z2) in enumerate(product(range(p), repeat=6)):
        b = (s*s+r)*inv2 % p
        a = (z1-s*u+s*w-3*(s*s-b)**2) % p
        c = (z2-b*u+s*s*w-s**3*(s*s-b)) % p
        if a==0:
            assert not c or mult[i]==0
            exceptional_hit += mult[i]>0
            continue
        l = c*pow(a,-1,p) % p
        delta = (l*l-4*(s*l-b)) % p
        if not delta:
            exceptional_hit += mult[i]>0
            continue
        generic += 1
        if delta in squares:
            assert mult[i]==2
            hit += 1
        else:
            assert mult[i]==0
            miss += 1
    assert generic==p**4*(p-1)**2
    assert hit==miss==generic//2
    return p,p**6,generic,hit,miss,exceptional_hit,mult.count(0)


if __name__ == "__main__":
    print("p,group,regular,regular_hit,regular_miss,exceptional_hit,miss_all")
    for prime in (5, 7, 11):
        print(*verify(prime), sep=",", flush=True)
