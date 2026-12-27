"""Optimize both lift sections on two binary blocks. Heights may couple the blocks."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q

# In the first F2^2 block the directions are (1,1) and (0,1).
# In the second block they are (0,1) and (1,1). Observe the first coordinate.
bits = tuple(product(range(2),repeat=2))


def draw(section, color, x):
    h = section[x]
    a, b = divmod(x, 2)
    return (a if color == 0 else 0) - 2*(h//2), (b if color == 1 else 0) - 2*(h%2)


def section_data(color):
    for choices in product(range(4), repeat=4):
        values = [draw(choices, color, x) for x in range(4)]
        local = all(values[2*a+b][0] == values[2*a][0] and
                    values[2*a+b][1] == values[b][1] for a, b in bits)
        yield values, local


def inputs():
    for a,b,c,d in product(range(2),repeat=4):
        # The target is ((a,b),(c,d)). Add the incoming pair (i,j).
        yield [(2*(a^i)+(d^c^j), 2*(b^a^i)+(c^j), i,j) for i,j in bits]


def solve():
    all_inputs = list(inputs())
    assert len(set((x,y) for group in all_inputs for x,y,i,j in group if not i+j)) == 16
    totals = Counter()
    sections_b = list(section_data(1))
    for a, locala in section_data(0):
        for b, localb in sections_b:
            num = 0
            sq = 0
            for group in all_inputs:
                values = [(a[x][0]+b[y][0]-i, a[x][1]+b[y][1]-j) for x,y,i,j in group]
                frequencies = Counter(values)
                num += max(frequencies.values())
                sq += sum(k*k for k in frequencies.values())
            assert Q(num,64)**2 <= Q(sq,256)
            totals[int(locala and localb),num] += 1
    assert sum(totals.values()) == 65536
    assert sum(n for (p,_),n in totals.items() if p) == 256
    print("product_sections,hits,tests,section_pairs")
    for (p,num),n in sorted(totals.items()):
        print(p,num,64,n,sep=",")


if __name__ == "__main__":
    solve()
