def mul(a,b):
    c=0
    while b:
        if b&1: c^=a
        b>>=1; a<<=1
        if a&64: a^=0x43
    return c
def pw(a,n):
    z=1
    while n:
        if n&1:z=mul(z,a)
        a=mul(a,a);n>>=1
    return z
assert len({pw(2,j) for j in range(63)})==63
q=8
trace_one=[a for a in range(1,64) if pw(a,q)==(a^1)]
triples=[(a,b,c) for a in trace_one for b in trace_one for c in trace_one if mul(mul(a,b),c)==1]
assert len(trace_one)==q
print('trace-one parameters:',len(trace_one))
print('triples with h=1:',len(triples))
print('distinct unordered triples:',sorted({tuple(sorted(t)) for t in triples}))
print('s values:',sorted({a^b^c for a,b,c in triples}))
