"""Reproduce the two enumerations, the character checks and the local audit."""
import csv
from pathlib import Path
from subprocess import check_output
import sys

base = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Keep Python assertions enabled.")


def replay(name):
    result = check_output([sys.executable, "-B", str(base / (name + ".py"))],
                          cwd=base, text=True).splitlines()
    if result != (base / (name + ".csv")).read_text(encoding="utf-8").splitlines():
        raise AssertionError("Output differs in " + name)
    print(name, len(result)-1, "rows agree", flush=True)
    return list(csv.DictReader(result))


def main():
    triples = replay("blocks")
    assert sum(int(r["triples"]) for r in triples) == 38504
    assert sum(int(r["injective_integer"]) for r in triples if r["kernel"]!="1") == 1
    pairs = replay("lifts")
    for product, expected in (("0",40),("1",36)):
        assert max(int(r["hits"]) for r in pairs if r["product_sections"]==product)==expected
    replay("duality")
    independent = check_output([sys.executable,"-B",str(base/"check_local.py")],
                               cwd=base, text=True).splitlines()
    assert [int(x.split()[4]) for x in independent[1:]] == [9,16,36,121,484,10000,10000]
    print("Local checks matched 20,666 cases.",flush=True)


if __name__=="__main__":
    main()
