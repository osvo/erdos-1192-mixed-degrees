"""Regenerate the finite checks using C++17 and the Python standard library."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import csv
import os
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SEED = 926015
HIST = [(4, p, 1) for p in (5, 11, 19, 29, 41, 59, 89)] + [
    (4, 41, 2), (4, 59, 2), (6, 3, 1), (6, 7, 1), (6, 11, 1),
    (6, 13, 1), (6, 17, 1), (6, 19, 1)]
ALL = [(4, p, 1) for p in (11, 19, 29, 41, 59, 89)] + [(4, 41, 2)]
SAMPLE = [(6, p, 1) for p in (101, 251, 503, 727, 1451)]


def shifts(d, p, h):
    for label, a in (("center", (0,)*d), ("axis", (min(8*h, p//2),)+(0,)*(d-1)),
                     ("mixed", tuple((j**3*31+j*17+8) % p for j in range(d)))):
        yield (d, p, h, label), a


def denominator(a, p, h):
    return min(max(q, *(min(x*q % p, -x*q % p)/h for x in a))
               for q in range(1, p+1))


def directions(d, p, h, a):
    result = set()
    for z in product(range(-h, h+1), repeat=d):
        v = tuple((x+y) % p for x, y in zip(a, z))
        if any(v):
            c = pow(next(x for x in v if x), -1, p)
            result.add(tuple(c*x % p for x in v))
    return sorted(result)


def run(exe, mode, key, shift, *extra, stdin=None):
    d, p, h, _ = key
    command = [str(exe), mode, *map(str, (d, p, h, *shift, *extra))]
    data = subprocess.check_output(command, input=stdin, text=True).splitlines()
    return int(data[0]), [list(map(int, row.split())) for row in data[1:]]


def cone(s, p):
    return {tuple(c*x % p for x in v) for v in s for c in range(p)}


def brute(s, d, p):
    base = cone(s, p)
    sums = Counter({(0,)*d: 1})
    for _ in range(d//2):
        nxt = Counter()
        for x, count in sums.items():
            for y in base:
                nxt[tuple((i+j) % p for i, j in zip(x, y))] += count
        sums = nxt
    return sums


def validate_membership(exe):
    # Restrict to a short prefix so that negative and positive answers occur.
    for d, p, h, length in ((4, 11, 1, 8), (6, 7, 1, 9)):
        key, a = list(shifts(d, p, h))[-1]
        s = directions(d, p, h, a)[:length]
        counts = brute(s, d, p)
        assert 0 < len(counts) < p**d
        reps = [(0,)*d] + [(0,)*j + (1,) + tail for j in range(d)
                           for tail in product(range(p), repeat=d-j-1)]
        inp = "".join(" ".join(map(str, x))+"\n" for x in reps)
        size, ans = run(exe, "query", key, a, length, stdin=inp)
        assert size == length
        assert ans == [[int(x in counts)] for x in reps]
        assert len(counts) == 1+(p-1)*(sum(v[0] for v in ans)-1)
        print(f"Direct {d//2}-fold sums and quotient test agree on {len(reps)} "
              f"representatives including zero (d={d}, p={p}, lines={length}).", flush=True)


def energies(exe):
    summary = [("d", "p", "H", "shift", "L", "lines", "size", "energy",
                "R", "max_intersection")]
    histograms = [("d", "p", "H", "shift", "hits", "normals")]
    for d, p, h in HIST:
        for key, a in shifts(d, p, h):
            s, rows = run(exe, "hist", key, a)
            assert s == len(directions(d, p, h, a))
            assert sum(n for k, n in rows) == (p**d-1)//(p-1)
            assert sum(k*n for k, n in rows) == s*(p**(d-1)-1)//(p-1)
            assert sum(k*(k-1)*n for k, n in rows) == s*(s-1)*(p**(d-2)-1)//(p-1)
            size = (p-1)*s+1
            total = size**d+(p-1)*sum(n*(p*k-s+1)**d for k, n in rows)
            energy, rem = divmod(total, p**d)
            assert not rem
            if (d, p) in ((4, 5), (6, 3)):
                result = brute(directions(d, p, h, a), d, p)
                assert energy == sum(x*x for x in result.values())
            ratio = Fraction(total, size**d)
            summary.append((*key, f"{denominator(a,p,h):g}", s, size, energy,
                            f"{float(ratio):.9f}", max(k for k, n in rows)))
            histograms.extend((*key, k, n) for k, n in rows)
        print(f"All hyperplanes checked for d={d}, p={p}, H={h}.", flush=True)
    return {"energy.csv": summary, "histograms.csv": histograms}


def coverage(exe):
    result = [("d", "p", "H", "shift", "L", "lines", "method", "trials",
               "misses", "first_miss")]
    for mode, params in (("all", ALL), ("sample", SAMPLE)):
        for d, p, h in params:
            for key, a in shifts(d, p, h):
                extra = (256, SEED) if mode == "sample" else ()
                s, rows = run(exe, mode, key, a, *extra)
                assert s == len(directions(d, p, h, a))
                [(n, missing, *witness)] = rows
                assert n == (256 if extra else (p**d-1)//(p-1))
                assert 0 <= missing <= n and bool(missing) == any(witness)
                if missing and d == 4:
                    # Direct independent rank test for the published example.
                    assert not pair_contains(witness, directions(d, p, h, a), p)
                result.append((*key, f"{denominator(a,p,h):g}", s, mode, n, missing,
                               " ".join(map(str, witness)) if missing else ""))
            print(f"{mode} coverage checked for d={d}, p={p}, H={h}.", flush=True)
    return {"coverage.csv": result}


def pair_contains(x, s, p):
    # Solve for the coefficients from a nonsingular pair of rows.
    for i, u in enumerate(s):
        for v in s[i+1:]:
            j, k = next((j, k) for j in range(4) for k in range(j+1, 4)
                        if (u[j]*v[k]-u[k]*v[j]) % p)
            inv = pow(u[j]*v[k]-u[k]*v[j], -1, p)
            c = (x[j]*v[k]-x[k]*v[j])*inv % p
            t = (u[j]*x[k]-u[k]*x[j])*inv % p
            if all((c*y+t*z-w) % p == 0 for y, z, w in zip(u, v, x)):
                return True
    return False


def main(write):
    with tempfile.TemporaryDirectory() as name:
        temp = Path(name)
        exe = temp/("hits.exe" if os.name == "nt" else "hits")
        subprocess.run([os.environ.get("CXX", "g++"), "-std=c++17", "-O3", "-Wall",
                        "-Wextra", str(ROOT/"hits.cpp"), "-o", str(exe)], check=True)
        validate_membership(exe)
        tables = energies(exe)
        tables.update(coverage(exe))
        from sweep import sweep
        tables.update(sweep(temp, exe, run))
        if write:
            (ROOT/"data").mkdir(exist_ok=True)
        for filename, table in tables.items():
            path = temp/filename
            with path.open("w", newline="", encoding="ascii") as f:
                csv.writer(f, lineterminator="\n").writerows(table)
            target = ROOT/"data"/filename
            if write:
                target.write_bytes(path.read_bytes())
            if target.read_text(encoding="ascii") != path.read_text(encoding="ascii"):
                raise ValueError(f"Count mismatch in {filename}")
    print("Verified 45 energy rows, 21 coverage rows, 15 samples and four full shift tables.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace reference CSV files")
    main(parser.parse_args().write)
