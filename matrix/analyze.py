"""Audit exact kernel histograms and compute Fourier moments with Python integers."""
import csv
from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRS = [(2, p) for p in (7,11,13,17,19,23,29,31)] + [(3,7)]


def gaussian(n, k, p):
    if k<0 or k>n:
        return 0
    a = prod(p**n-p**j for j in range(k))
    b = prod(p**k-p**j for j in range(k))
    q, rem = divmod(a,b)
    assert not rem
    return q


def analyze(a, p):
    d = 2*a
    with (HERE / "data" / f"kernel-{a}-{p}.csv").open(newline="") as f:
        rows = [list(map(int, row)) for row in list(csv.reader(f))[1:]]
    s = rows[0][2]
    B = 1 + (p**a-1)*s
    g = p**(a*d)
    moments = Counter()
    total = first = second = 0
    for t in range(a+1):
        hist = Counter()
        for aa, pp, ss, tt, k, count in rows:
            assert (a,p,s)==(aa,pp,ss) and 0<=tt<=a and 1<=k<=s and count>0
            if t==tt:
                assert k not in hist
                hist[k]=count
        assert sum(hist.values()) == gaussian(d,t,p)
        assert sum(k*n for k,n in hist.items()) == s*gaussian(d-1,t,p)
        assert sum(k*(k-1)*n for k,n in hist.items()) == s*(s-1)*gaussian(d-2,t,p)
        factor = prod(p**a-p**j for j in range(t))
        for k,n in hist.items():
            v = p**a*k - s + 1
            total += n*factor
            first += n*factor*v
            second += n*factor*v**2
            moments[t] += n*factor*v**d
    assert total==g and first==g and second==B*g
    e, rem = divmod(sum(moments.values()),g)
    assert rem==0
    norm=Fraction(e*g,B**d)
    scale=(1+a%2)*p**(a*a//4)
    tstar={a//2,(a+1)//2}
    share=Fraction(sum(moments[t] for t in tstar),sum(moments.values()))
    return (a,p,s,B,min(hist),hist[1],e,
            f"{float(norm/scale):.8f}", f"{float(share):.8f}")


def main():
    print("a,p,directions,cone_size,min_hits_at_full_rank,single_hits_at_full_rank,"
          "energy,ratio_to_main_term,portion_at_maximizers")
    for a,p in PAIRS:
        print(*analyze(a,p),sep=",")


if __name__=="__main__":
    main()
