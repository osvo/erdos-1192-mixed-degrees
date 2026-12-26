"""Check the sign and support bookkeeping for two proportional-mean frames.

Both frames are available with every nonzero scale. For a fixed total T all
offsets are aligned by retaining a single rational contact part B_0. The tests
below check the combinatorial classification, not the existence of the folds.
"""
from itertools import combinations_with_replacement, product
from collections import defaultdict, Counter


def verify(p,T):
    def absw(a):
        return min(a%p,(-a)%p)

    def pure(i,r):
        return ("one",i,absw(r)) if absw(r) else ("balanced",)

    def mix(i,r,s):
        assert absw(r) and absw(s)
        v=[absw(r),absw(s)]
        return ("two",*(v if i==0 else v[::-1]))

    def key(triple):
        return tuple(sorted((i,absw(a)) for i,a in triple))

    # Use actual scales. In a two-element class perform the allowed sign
    # comparison before classifying the action on ordered pairs.
    triples={}
    raw=0
    options=list(product((0,1),range(1,p)))
    for ia,jb in combinations_with_replacement(options,2):
        c=(T-ia[1]-jb[1])%p
        if c==0: continue
        for k in (0,1):
            if jb>(k,c): continue
            triple=(ia,jb,(k,c))
            raw+=1
            old=triples.get(key(triple))
            if old is None or len(set(triple))<len(set(old)):
                triples[key(triple)]=triple

    signs=defaultdict(list)
    flips=defaultdict(list)
    rotations=defaultdict(set)
    forced=defaultdict(set)
    large=set()
    counts=Counter()
    for mark,triple in triples.items():
        kinds=Counter(i for i,a in triple)
        f=max(kinds,key=kinds.get)
        mixed=len(kinds)>1
        duplicate=next((x for x in triple if triple.count(x)>1),None)
        if duplicate:
            i,a=duplicate
            c=(T-2*a)%p
            j=1-i if mixed else i
            label=pure(j,c)
            pair=mix(i,2*a,c) if mixed else pure(i,4*a-T)
            if c==(-a)%p:
                forced[pair].add(("quadratic",mark))
                counts["quadratic"]+=1
            elif c==(-2*a)%p:
                forced[label].add(("two-pair",j,absw(a)))
                counts["two-pair"]+=1
            else:
                rotations[label].add((j,a))
                if not mixed and c==a:
                    counts["root"]+=1
                else:
                    counts["three-pair"]+=1
                    flips[label].append(pair)
                    signs[frozenset([label])].append("three-pair")
            continue

        if mixed:
            a,b=[w for i,w in triple if i==f]
            c=next(w for i,w in triple if i!=f)
            support={mix(f,a-b,c)}
            if (a+b)%p:
                support.add(mix(f,a+b,c))
        else:
            support={pure(f,2*a-T) for i,a in triple if (T-a)%p}
        opp=sum((t[1]+u[1])%p==0 for t,u in
                ((triple[0],triple[1]),(triple[0],triple[2]),(triple[1],triple[2])))
        assert opp<2
        if T and opp==0:
            assert len(support)==(2 if mixed else 3)
            signset=frozenset(support)
            assert signset not in large
            large.add(signset)
            counts["six"]+=1
        else:
            signset=frozenset(support-{("balanced",)})
            assert signset
            signs[signset].append("natural")
            counts["four"]+=1
            if len(signset)==1:
                label=next(iter(signset))
                if not mixed:
                    assert ("balanced",) in support
                    forced[label].add(("exceptional",mark))
                    flips[label].append(("balanced",))
                else:
                    # At most one sign is prescribed for this support.
                    forced[label].add(("one-mixed-sign",))

    assert all(len(v)==1 for v in forced.values())
    for s, kinds in signs.items():
        if len(s)>1: assert kinds==["natural"]
        elif next(iter(s))[0]=="two":
            assert len(kinds)<=2 and all(kind=="natural" for kind in kinds)
        else:
            assert kinds.count("natural")<=1
    for label, data in flips.items():
        assert label not in data
        assert len(data)==len(set(data))
    assert all(len(forms)<=2 for forms in rotations.values())
    assert sum(counts.values())==len(triples)
    return (p,T,raw,len(triples),counts["quadratic"],counts["two-pair"],
            counts["root"],counts["three-pair"],counts["four"],counts["six"])


if __name__=="__main__":
    print("p,T,raw,retained,quadratic,two_pairs,three_roots,three_pairs,quartic,six")
    for p in (11,17,23,31,47,71,101,127):
        for T in (0,1):
            print(*verify(p,T),sep=",")
