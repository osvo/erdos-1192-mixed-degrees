"""Finite adversarial checks of the simultaneous permutation lemma.

A tuple is the array of images of labels. An adjacent pair (2i,2i+1)
represents roots related by negation. Only finite instances are tested.
"""
from itertools import permutations, product
from math import factorial


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def signed(pairs):
    for order in permutations(range(pairs)):
        for mask in range(1 << pairs):
            yield tuple(2 * order[i // 2] + ((i & 1) ^ ((mask >> (i // 2)) & 1))
                        for i in range(2 * pairs))


def compose(f, g):
    return tuple(f[i] for i in g)


def inverse(p):
    inv = [None] * len(p)
    for i, x in enumerate(p):
        inv[x] = i
    return tuple(inv)


def fourth_cycles(l):
    """Two orientations of the four-cycle supported on any two pairs."""
    for a in range(0, 2 * l, 2):
        for b in range(a + 2, 2 * l, 2):
            g = list(range(2 * l))
            g[a], g[b], g[a + 1], g[b + 1] = b, a + 1, b + 1, a
            yield tuple(g)
            yield inverse(g)


def generated(generators, n):
    group = {tuple(range(n))}
    queue = list(group)
    for elt in queue:
        for gen in generators:
            x = compose(gen, elt)
            if x not in group:
                queue.append(x)
                group.add(x)
    return group


def parity_test(p):
    order = [p[i] // 2 for i in range(0, len(p), 2)]
    flips = sum(p[::2]) % 2
    inversions = sum(a > b for i, a in enumerate(order) for b in order[i + 1:])
    return flips == inversions % 2


def avoids(p, groups):
    return all(groups[i] != groups[j] for i, j in enumerate(p))


def all_flips(d):
    groups = [i % 2 for i in range(2 * d)]
    tested = 0
    for p in signed(d):
        # For each target pair decide its own flip, after seeing the input.
        correct = list(range(2 * d))
        for x in p[::2]:
            if not x & 1:
                correct[x], correct[x + 1] = x + 1, x
        require(avoids(compose(correct, p), groups), "pair flip failed")
        tested += 1
    return tested


def odd(d):
    n = 2 * d - 1
    groups = [0] * (d - 1) + [1] * (d - 1) + [2]
    rotate = tuple((i + d - 1) % n for i in range(n))
    # All unions of cycles of the permutation at zero that include its
    # unique fixed letter. A block size must divide the full degree.
    for first, second in product((0, 1), repeat=2):
        size = 1 + (first + second) * (d - 1)
        require(size in (1, n) or n % size != 0, "possible proper block")
    tested = 0
    for p in permutations(range(n)):
        correct = compose(rotate, inverse(p))
        require(avoids(compose(correct, p), groups), "odd row collision")
        tested += 1
    return tested


def fourth(l):
    n = 2 * l
    group = generated(list(fourth_cycles(l)), n)
    require(len(group) == factorial(l) * 2 ** (l - 1), "wrong group order")
    groups = [i % 2 for i in range(n - 2)] + [2, 3]
    # Try every possible starting permutation. For l>=3 it suffices to
    # search two proposed outputs. Check membership in the computed group,
    # independently of the parity formula.
    if l >= 3:
        p0 = tuple(i ^ 1 for i in range(n))
        p1 = tuple(x ^ 2 if x < 4 else x for x in p0)
        require(avoids(p0, groups) and avoids(p1, groups), "bad output")
    tested = 0
    for p in signed(l):
        require((p in group) == parity_test(p), "parity characterization")
        if l == 2:
            ok = any(avoids(compose(s, p), groups) for s in group)
        else:
            ok = any(compose(target, inverse(p)) in group for target in (p0, p1))
        require(ok, "no supported correction")
        tested += 1
    return len(group), tested


def main():
    print("row 0, initial permutations:", sum(all_flips(d) for d in range(3, 7)))
    print("row 1, initial permutations:", sum(odd(d) for d in range(3, 6)))
    for l in range(2, 7):
        group, count = fourth(l)
        print(f"row 2, pairs={l}, group={group}, initial permutations={count}")


if __name__ == "__main__":
    main()
