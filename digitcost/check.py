"""Exact finite tests of the Fourier variation and sampling arguments.

Use python -I -B check.py with assertions enabled. Standard library only.
No numerical tolerances. None of the tests is a premise of the proof.
"""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Enable Python assertions')


def walsh(k):
    n = 1 << k
    return [[1 - 2 * ((h & x).bit_count() % 2)
             for x in range(n)] for h in range(n)]


def spectral_counts(signs, A, observed):
    # Return |A|^2 times lambda. Group the summands by the observed bits.
    cells = defaultdict(list)
    for x in A:
        cells[x & observed].append(x)
    return tuple(sum(sum(row[x] for x in cell) ** 2 for cell in cells.values())
                 for row in signs)


def convolution(A, count):
    out = {0: 1}
    for _ in range(count):
        nxt = Counter()
        for s, w in out.items():
            for x in A:
                nxt[s ^ x] += w
        out = nxt
    return out


def optimal(A, mask, noise, observed):
    # The actual distribution of the first label and the observed part of
    # the sum determines the best one-label-at-a-time prediction count.
    scores = defaultdict(Counter)
    for x in A:
        for s, w in noise.items():
            scores[(s ^ x) & observed][x & mask] += w
    return sum(max(row.values()) for row in scores.values())


def chain(order):
    mask = 0
    for bit in order:
        mask |= 1 << bit
        yield mask


def test_variation():
    k = 3
    n = 1 << k
    signs = walsh(k)
    rows = Counter()
    for code in range(1, 1 << n):
        A = tuple(x for x in range(n) if (code >> x) & 1)
        spectra = [spectral_counts(signs, A, a) for a in range(n)]
        u = spectra[0]
        for r in (2, 3, 4):
            # The remaining positions use this translate of A, so the
            # squared transforms equal u even though the tuples can differ.
            B = tuple(x ^ 5 for x in A)
            noise = convolution(B, r - 1)
            collision = sum(w * w for w in convolution(A, r).values())
            total = sum(v ** r for v in u)
            assert total == n * collision
            for perm in permutations(range(k)):
                labels = [spectra[a] for a in chain(perm)]
                labels.append((0,) * n)
                delta = [[abs(x-y) for x, y in zip(a, b)]
                         for a, b in zip(labels, labels[1:])]
                assert sum(z ** r for d in delta for z in d) <= total
                # Maximize the sum over disjoint frequency regions by
                # assigning each character to the level with largest change.
                assert sum(max(d[h] for d in delta)*u[h]**(r-1)
                           for h in range(n)) <= total
                if any(a[h] < b[h] for a, b in zip(labels, labels[1:])
                       for h in range(n)):
                    rows[r, 'rises'] += 1
                rows[r, 'chains'] += 1
            # For these predictions the exact spectrum consists of
            # characters supported on the observed bits of the sum.
            for a, b in product(range(1, n), range(n)):
                score = optimal(A, a, noise, b)
                cap = sum(spectra[a][h] * u[h] ** (r-1)
                          for h in range(n) if (h & b) == h)
                assert score ** 2 <= cap <= total
                rows[r, 'scores'] += 1
    out = ['r,chains,chains_with_rises,optimal_predictions']
    for r in (2, 3, 4):
        assert rows[r, 'chains'] == 255 * factorial(k)
        assert rows[r, 'rises'] > 0
        assert rows[r, 'scores'] == 255 * (n-1) * n
        out.append(','.join(map(str, [r, rows[r, 'chains'],
                                     rows[r, 'rises'], rows[r, 'scores']])))
    return out


def root_counts(n, h, counts):
    # Z[z]/(z^(n/2)+1), evaluated at a primitive n-th root.
    row = [0] * (n // 2)
    for x, mult in counts.items():
        sign, exponent = divmod(h*x % n, n//2)
        row[exponent] += (1-2*sign)*mult
    return row


def test_cyclic():
    result = ['bits,cylinder_frequencies,walsh_frequencies']
    for k in range(1, 7):
        n = 1 << k
        direct, transfer = 0, 0
        trans = [[[0]*(n//2) for _ in range(n)] for _ in range(n)]
        for digits in product((-1, 0, 1), repeat=k):
            fixed = sum((d >= 0) << i for i, d in enumerate(digits))
            bits = sum((d == 1) << i for i, d in enumerate(digits))
            box = {x: 1 for x in range(n) if x & fixed == bits}
            runs = []
            i = 0
            while i < k:
                j = i + 1
                if digits[i] == -1:
                    while j < k and digits[j] == -1:
                        j += 1
                    runs.append((i, j))
                i = j
            assert len(runs) <= fixed.bit_count()+1
            terms = {bits: 1}
            for lo, hi in runs:
                nxt = Counter()
                for x, w in terms.items():
                    for v in range(1 << (hi-lo)):
                        nxt[x + (v << lo)] += w
                terms = nxt
            for h in range(n):
                z = root_counts(n, h, box)
                assert z == root_counts(n, h, terms)
                s = 1-2*(bits.bit_count() % 2)
                for i, coeff in enumerate(z):
                    trans[fixed][h][i] += s*coeff
                direct += 1
        # Direct cyclic transforms of the signed Walsh characters.
        for mask, row in enumerate(walsh(k)):
            for h in range(n):
                assert root_counts(n, h, dict(enumerate(row))) == trans[mask][h]
                transfer += 1
        assert direct == 3**k * n and transfer == n*n
        result.append(f'{k},{direct},{transfer}')
    return result


def main():
    for filename, rows in [('variation.csv', test_variation()),
                           ('cylinders.csv', test_cyclic())]:
        print('\n'.join(rows))
        ref = Path(__file__).resolve().with_name(filename)
        if sys.argv[1:] == ['--write']:
            ref.write_text('\n'.join(rows)+'\n', encoding='ascii', newline='\n')
        assert ref.read_text(encoding='ascii').splitlines() == rows


if __name__ == '__main__':
    main()
