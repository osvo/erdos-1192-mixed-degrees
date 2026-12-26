"""Rebuild every histogram, coverage count and energy in a temporary directory."""
import argparse
import csv
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from analyze import HERE, PAIRS
from small import verify


def read_lines(path):
    return path.read_text(encoding="ascii").splitlines()


def reproduce(temp, write):
    exe = temp / ("kernels.exe" if os.name == "nt" else "kernels")
    subprocess.run([os.environ.get("CXX", "g++"), "-std=c++17", "-O3",
                    "-Wall", "-Wextra", str(HERE / "kernels.cpp"), "-o", str(exe)],
                   check=True)
    data = temp / "data"
    data.mkdir()
    coverage = [("a", "p", "subspaces", "after_one", "after_two",
                 "after_three", "after_four")]
    for a, p in PAIRS:
        result = subprocess.run([str(exe), str(a), str(p)], check=True,
                                text=True, capture_output=True)
        out = data / f"kernel-{a}-{p}.csv"
        out.write_text(result.stdout, encoding="ascii")
        log = result.stderr.splitlines()
        label, aa, pp, *missing = log[-1].split()
        assert (label, int(aa), int(pp)) == ("deficient", a, p)
        missing = list(map(int, missing))
        assert len(missing) == 4 and missing == sorted(missing, reverse=True)
        hist = list(csv.DictReader(result.stdout.splitlines()))
        counts = {int(row["hits"]): int(row["subspaces"]) for row in hist
                  if int(row["rank"]) == a}
        low = sum(n for k, n in counts.items() if k < a)
        high = sum(n for k, n in counts.items() if k <= (p**(a-1)-1)//(p-1))
        assert low <= missing[0] <= high and missing[-1] >= 0
        coverage.append((a, p, sum(counts.values()), *missing))
        print(f"a={a}, p={p}, deficient counts {missing}", flush=True)

    with (data / "coverage.csv").open("w", encoding="ascii", newline="") as out:
        csv.writer(out, lineterminator="\n").writerows(coverage)
    # Running a copy ensures analyze.py reads the new histograms.
    script = temp / "analyze.py"
    script.write_bytes((HERE / "analyze.py").read_bytes())
    energies = subprocess.check_output([sys.executable, str(script)], text=True)
    (data / "energy.csv").write_text(energies, encoding="ascii")
    verify(exe, data)
    window = temp / ("window.exe" if os.name == "nt" else "window")
    subprocess.run([os.environ.get("CXX", "g++"), "-std=c++17", "-O3",
                    "-Wall", "-Wextra", str(HERE / "window.cpp"), "-o", str(window)],
                   check=True)
    trials = subprocess.check_output([str(window)], text=True)
    (data / "window.csv").write_text(trials, encoding="ascii")
    target = HERE / "data"
    if write:
        target.mkdir(exist_ok=True)
        for file in sorted(data.glob("*.csv")):
            (target / file.name).write_bytes(file.read_bytes())
    for file in sorted(data.glob("*.csv")):
        if read_lines(file) != read_lines(target / file.name):
            raise RuntimeError(f"Mismatch in {file.name}")
    print(f"Checked {len(PAIRS)+3} files. All counts and displayed ratios agree.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true",
                        help="replace the reference CSVs with newly computed ones")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as name:
        reproduce(Path(name), args.write)
