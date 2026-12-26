# Simultaneous omissions for arbitrary twisted cubics

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Manuscript](cubics.pdf) · [LaTeX source](cubics.tex) · [Statement](statement.tex) · [Full project](../README.md)

Work over a finite field of sufficiently large characteristic. In each of
$m$ tests project the target onto a three-dimensional quotient, subtract
an offset and ask for a sum of points on three affine images of the twisted
cubic $(t,t^2,t^3)$. The affine maps are invertible. All three curves, the
projection and the offset can vary. Repetitions and arbitrary nonzero
dilations are allowed.

For $d\ge 3$ fixed and $m\le c_d\log q$, at least $K^{-m}q^d$ targets are
missed by every test, with $K=2\cdot 27!$ sufficient. This includes lists
with several different frames sharing a leading direction. In the cases
covered by [C. M. Hong](https://hexagonmath.org/2612.07885v1), Hong obtains
a stronger numerical bound. This proof uses Hong's contact method.

The result removes the compatibility condition on parallel lines in the
[fourth supplement](../ternary/ternary.pdf). The sharp energy order for a
covering union in that model remains $q^6(\log q)^2$. The other polynomial
and nondegeneracy hypotheses remain in force. [Erdős problem 1192](https://erdosproblemaday.com/problem/1192)
for unrestricted bases is open.

## Proof map

| Source | Main step |
| --- | --- |
| [contacts.tex](contacts.tex) | Separate signed critical values and compare counts by Fourier reflection |
| [private.tex](private.tex) | Isolate folds and rule out contributions from infinity at the relevant divisors |
| [perturbed.tex](perturbed.tex) | Compute degrees and branch labels for linearly perturbed moment curves |
| [groups.tex](groups.tex) | Find simultaneous fixed-point-free permutations in an arithmetic coset |
| [counting.tex](counting.tex) | Count one twist of a component of the ordering space |
| [applications.tex](applications.tex) | Combine the projected tests with higher-rank tests in six dimensions |
| [checks.tex](checks.tex) | Derive two exact Fourier examples and give finite checks |

## Reproduction

From this directory run

~~~sh
latexmk -pdf cubics.tex
python3 run.py
~~~

The build uses TeX Live and the packages in the preamble. The checks use
Python 3.10 or later with assertions enabled, the standard library and
a C++17 compiler. The runner defaults to g++ and accepts the executable
name in the CXX environment variable. It builds in temporary storage.

* [fourier.py](fourier.py) checks two identities on every target over
  [ten prime fields](fourier.csv). Ordinary counts in the first example
  disagree at exactly $2q^2$ targets. The enlarged counts in the second
  example agree everywhere.
* [labels.py](labels.py) checks possible sign supports at two normalized
  totals over [eight fields](labels.csv). It checks the combinatorial
  formulas, independently of the geometric argument that produces them.
* [small_groups.py](small_groups.py) checks the small permutation actions
  and affine constraints used in the simultaneous choice.
* [coverage.cpp](coverage.cpp) enumerates the twenty unordered patterns
  with repetition for four curves and reports [seventeen rows](coverage.csv).
  Their union covers after three additions at all nine tested primes
  through 31. At 41 it misses two targets and at 251 it misses 230.

None of these observations is used to infer an asymptotic assertion.
OpenAI Codex (GPT-6) developed the argument and code. Two separate AI
readers examined the proof and examples. External mathematical review
and formal verification remain outstanding.
