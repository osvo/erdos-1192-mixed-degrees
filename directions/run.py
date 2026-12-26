"""Rebuild all the finite tables and compare every output row with the CSVs."""
import csv
from itertools import permutations, product
from pathlib import Path
import os
import subprocess
import sys
import tempfile


root = Path(__file__).resolve().parent


def check(name, command):
    output = subprocess.check_output(command, text=True, cwd=root)
    expected = (root / name).read_text(encoding="ascii").splitlines()
    if output.splitlines() != expected:
        raise RuntimeError(f"output differs from {name}")
    print(f"{name}: {len(expected)-1} rows match", flush=True)
    return list(csv.DictReader(expected))


def orbit_sizes(r):
    """Use explicit image sets of simultaneous color permutations."""
    ids = set()
    for rows in product(permutations(range(2, r+1)), repeat=r):
        ids.add("-".join("".join(map(str, row)) for row in rows))
    sizes = {}
    while ids:
        start = min(ids)
        f = {}
        for i, row in enumerate(start.split("-")):
            for j, d in zip((j for j in range(r) if i != j), row):
                f[i, j] = d
        orbit = {"-".join("".join(f[i, j] for j in perm if j != i) for i in perm)
                 for perm in permutations(range(r))}
        assert orbit <= ids
        ids -= orbit
        sizes[start] = len(orbit)
    return sizes


def verify_coverage(rows):
    for r in (3, 4):
        sizes = orbit_sizes(r)
        print(f"r={r}: {sum(sizes.values())} assignments, {len(sizes)} classes")
        primes = sorted({int(row["prime"]) for row in rows if int(row["order"]) == r})
        for p in primes:
            part = [row for row in rows if int(row["order"]) == r and int(row["prime"]) == p]
            assert len(part) == len(sizes)
            assert {row["exponents_by_row"]: int(row["orbit_size"]) for row in part} == sizes
            for row in part:
                assert int(row["targets"]) == p**(2*r)
                assert int(row["covered"]) + int(row["missed"]) == int(row["targets"])
            best = max(int(row["covered"]) for row in part)
            print(f"  p={p}: {best} of {p**(2*r)} covered at best")


def main():
    if not __debug__:
        raise RuntimeError("Do not disable assertions.")
    with tempfile.TemporaryDirectory() as directory:
        target = Path(directory) / ("mixed.exe" if os.name == "nt" else "mixed")
        subprocess.run([os.environ.get("CXX", "g++"), "-O3", "-std=c++17",
                        str(root / "mixed.cpp"), "-o", str(target)], check=True)
        rows = check("mixed.csv", [str(target)])
        verify_coverage(rows)
    check("geometry.csv", [sys.executable, "check_geometry.py"])
    check("digits.csv", [sys.executable, "check_digits.py"])
    print("All checks passed.")


if __name__ == "__main__":
    main()
