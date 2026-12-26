"""Compare all fifth-supplement experiments with the stored rows."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def check(name, command):
    output = subprocess.run(command, capture_output=True, check=True,
                            text=True).stdout.splitlines()
    expected = (HERE / (name + ".csv")).read_text(encoding="ascii").splitlines()
    if output != expected:
        raise RuntimeError(f"Unexpected output for {name}")
    print(f"{name} reproduced {len(output)-1} data rows")
    print(output[-1])


def run():
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        raise RuntimeError("Keep Python assertions enabled")
    for name in ("fourier", "labels"):
        check(name,[sys.executable,"-B",str(HERE / (name+".py"))])
    subprocess.run([sys.executable,"-B",str(HERE / "small_groups.py")],check=True)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / ("coverage.exe" if os.name=="nt" else "coverage")
        subprocess.run([os.getenv("CXX", "g++"), "-std=c++17", "-O3", "-Wall",
                        "-Wextra", str(HERE / "coverage.cpp"), "-o", str(exe)],
                       check=True)
        check("coverage",[str(exe)])


if __name__ == "__main__":
    run()
