"""Rebuild and compare the finite checks in the third supplement."""
import csv
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def check(name, tmp):
    exe = Path(tmp) / (name + (".exe" if os.name == "nt" else ""))
    subprocess.run([os.getenv("CXX", "g++"), "-std=c++17", "-O3", "-Wall",
                    "-Wextra", str(HERE / (name + ".cpp")), "-o", str(exe)],
                   check=True)
    result = subprocess.run([str(exe)], capture_output=True, check=True,
                            text=True).stdout
    reference = (HERE / (name + ".csv")).read_text(encoding="ascii")
    if result.splitlines() != reference.splitlines():
        raise RuntimeError(f"Unexpected output for {name}")
    rows = list(csv.DictReader(result.splitlines()))
    print(f"{name} reproduced {len(rows)} rows")
    if name == "pair_cover":
        for p in (5, 7, 11, 13):
            current = [row for row in rows if int(row["p"]) == p]
            assert len(current) == 36
            print(p, min(int(row["miss_first"]) for row in current),
                  min(int(row["min_common"]) for row in current))
    else:
        print(result.strip())


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("pair_cover", "examples"):
            check(name, tmp)
