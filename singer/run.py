"""Rebuild the three enumerations and replay the independent checks."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, check_output
import csv
import os
import sys

BASE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run Python with assertions enabled")


def compare(name, directory):
    exe = Path(directory) / (name + (".exe" if os.name == "nt" else ""))
    run([os.environ.get("CXX", "g++"), "-O3", "-std=c++17", "-Wall",
         "-Wextra", "-pedantic", str(BASE / (name + ".cpp")), "-o", str(exe)],
        cwd=BASE, check=True)
    out = check_output([str(exe)], cwd=BASE, text=True)
    if out.splitlines() != (BASE / (name + ".csv")).read_text().splitlines():
        raise AssertionError("Mismatched output for " + name)
    print(name, "matched", len(out.splitlines()) - 1, "rows", flush=True)
    return list(csv.DictReader(out.splitlines()))


def run_all():
    with TemporaryDirectory() as tmp:
        split = compare("split", tmp)
        for r in split:
            q = int(r["q"])
            hist = [int(r["r" + str(i)]) for i in range(7)]
            assert sum(hist) == (q-1)**3
            assert sum(i*n for i, n in enumerate(hist)) == (q-3)**3
            assert int(r["miss_three"]) <= int(r["miss_two"]) <= hist[0]
        quartic = compare("quartic", tmp)
        for r in quartic:
            q = int(r["q"])
            assert int(r["order"]) == (q+1)*(q*q+1)
            if r["selection"] == "any" and q >= 16:
                assert int(r["tests"]) == q.bit_length()
                assert int(r["patterns"]) == 2*q-2 and int(r["omissions"]) == 0
        spans = compare("span", tmp)
        for r in spans:
            q = int(r["q"])
            assert sum(int(r["other_" + key]) for key in ("absent", "short", "full")) == q*q-2
            if q >= 128:
                assert int(r["other_full"]) == q*q-2
    for name in ("faces", "check_mixed", "check_exact_params", "check_descent", "check_h1"):
        run([sys.executable, "-B", str(BASE / (name + ".py"))], cwd=BASE, check=True)
    print("All finite checks passed.")


if __name__ == "__main__":
    run_all()
