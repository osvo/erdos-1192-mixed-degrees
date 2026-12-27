"""Reproduce all table rows for the two decision-tree calculations."""
from pathlib import Path
from subprocess import check_output
import sys


def replay(name, count):
    root = Path(__file__).resolve().parent
    actual = check_output([sys.executable, "-B", str(root / (name + ".py"))],
                          cwd=root, text=True).splitlines()
    reference = (root / (name + ".csv")).read_text(encoding="utf-8").splitlines()
    assert len(actual) == count+1 and actual == reference, name
    print(name, count, "rows agree", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    replay("benchmark", 110)
    replay("trees", 30)
