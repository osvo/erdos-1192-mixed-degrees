"""Run all checks and compare the output to the recorded results."""
from difflib import unified_diff
import os
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def execute(*args, data=None):
    result = run(args, check=True, input=data, capture_output=False,
                 stdout=-1, text=True, cwd=HERE)
    return result.stdout


def main():
    python = sys.executable
    compiler = os.environ.get("CXX", "g++")
    results = []
    with TemporaryDirectory(prefix="mixed-degrees-") as directory:
        binary = Path(directory) / ("coverage.exe" if os.name == "nt" else "coverage")
        execute(compiler, "-std=c++17", "-O3", "-Wall", "-Wextra",
                "coverage.cpp", "-o", str(binary))
        results.append(execute(python, "expansions.py"))
        results.append(execute(python, "permutations.py"))
        results.append(execute(str(binary)))
        rows = execute(str(binary), "--slices")
        results.append(execute(python, "fibers.py", data=rows))
    observed = "".join(results)
    expected = (HERE / "EXPECTED.txt").read_text(encoding="utf-8")
    if observed.splitlines() != expected.splitlines():
        diff = unified_diff(expected.splitlines(), observed.splitlines(),
                            fromfile="expected", tofile="observed", lineterm="")
        raise SystemExit("\n".join(diff))
    print(observed, end="")
    print("All recorded results reproduced.")


if __name__ == "__main__":
    main()
