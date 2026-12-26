"""Enumerate every shift in four configurations, reduced by box symmetries."""
from fractions import Fraction
from math import prod
from pathlib import Path
import os
import subprocess

HERE = Path(__file__).resolve().parent
CASES = [(19, 1, 1, 1, 1), (11, 1, 1, 1, 3), (13, 1, 1, 2, 2),
         (17, 1, 1, 1, 2)]


def sweep(temp, hits, run):
    exe = temp/("sweep.exe" if os.name == "nt" else "sweep")
    subprocess.run([os.environ.get("CXX", "g++"), "-std=c++17", "-O3", "-Wall",
                    "-Wextra", str(HERE/"sweep.cpp"), "-o", str(exe)], check=True)
    results = [("p", "H", "center", "orbit", "lines", "energy", "R", "misses")]
    summary = [("p", "H", "classes", "centers", "full_centers", "R_centered",
                "R_mean", "R_min", "one_minimizer", "misses_at_minimizer",
                "R_min_full", "one_minimizer_full")]
    for p, *h in CASES:
        text = subprocess.check_output([str(exe), str(p), *map(str, h)], text=True)
        entries = []
        H = " ".join(map(str, h))
        assert prod(2*t+1 for t in h)*(p-1)+1 < 6000
        for row in text.splitlines():
            *a, orbit, lines, energy, miss = map(int, row.split())
            size = 1+lines*(p-1)
            R = Fraction(energy*p**4, size**4)
            assert R >= 1 and len(a) == 4 and orbit > 0
            assert 0 <= miss <= (p**4-1)//(p-1)-lines
            A = " ".join(map(str, a))
            results.append((p, H, A, orbit, lines, energy, f"{float(R):.9f}", miss))
            entries.append((R, a, miss, orbit, lines, energy))
        assert sum(t[3] for t in entries) == p**4
        full = [t for t in entries if t[2] == 0]
        assert full
        avg = sum(t[0]*t[3] for t in entries)/p**4
        complete = sum(t[3] for t in full)
        low, best = min(entries), min(full)
        assert entries[0][1] == [0]*4
        summary.append((p, H, len(entries), p**4, complete, f"{float(entries[0][0]):.9f}",
                        f"{float(avg):.9f}", f"{float(low[0]):.9f}", " ".join(map(str, low[1])),
                        low[2], f"{float(best[0]):.9f}", " ".join(map(str, best[1]))))
        shape = ",".join(map(str, h))
        for R, a, miss, orbit, lines, energy in [entries[0], low, best, *entries[10::49]]:
            count, [test] = run(hits, "all", (4, p, shape, "test"), a)
            assert count == lines and test[1] == miss
            count, bins = run(hits, "hist", (4, p, shape, "test"), a)
            total = (1+count*(p-1))**4+(p-1)*sum(n*(p*k-count+1)**4 for k, n in bins)
            assert count == lines and total == energy*p**4
        print(p, H, len(entries), complete, f"out of {p**4} centers cover", flush=True)
    return {"shifts.csv": results, "summary.csv": summary}
