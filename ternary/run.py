"""Reproduce the fourth supplement using Python 3.10+ and C++17."""
import csv
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from pencil_search import reduce_system

HERE = Path(__file__).resolve().parent


def check(name, cmd):
    expected = (HERE / (name + ".csv")).read_text(encoding="ascii")
    result = subprocess.run(cmd, capture_output=True, check=True, text=True).stdout
    if result.splitlines() != expected.splitlines():
        raise RuntimeError(f"{name} differs from the recorded data")
    print(result.strip())
    return list(csv.DictReader(result.splitlines()))


def run():
    if not __debug__:
        raise RuntimeError("Run without the -O flag to keep assertions active")
    rows = reduce_system()
    assert rows == [
        ["1","0","0","0","4/3","-1/3"],
        ["0","1","0","0","-8/15","-7/15"],
        ["0","0","1","0","4/5","1/5"],
        ["0","0","0","1","-1/3","-2/3"]]
    print("Exact pencil search reproduced the four independent equations.")
    data = check("pencil", [sys.executable, str(HERE / "pencil.py")])
    assert len(data)==3
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / ("full.exe" if os.name=="nt" else "full")
        subprocess.run([os.getenv("CXX", "g++"), "-std=c++17", "-O3", "-Wall",
                        "-Wextra", str(HERE / "full.cpp"), "-o", str(exe)],
                       check=True)
        table = check("full", [str(exe)])
        assert len(table)==18
    print("All 21 rows match.")


if __name__ == "__main__":
    run()
