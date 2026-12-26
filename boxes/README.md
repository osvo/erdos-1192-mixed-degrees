# Additive energy of lines through shifted integer boxes

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Manuscript](boxes.pdf) · [LaTeX source](boxes.tex) · [Reproduction script](run.py) · [All tables](data/)

This is a partial result for [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).
Fix $d=2r\ge4$ and a prime $p$. A box has integer half lengths
$H_1\le\cdots\le H_d$ with $\prod_i H_i\asymp p$. Its center is
$\alpha\in\mathbb F_p^d$. Take every line through zero represented by
a nonzero point of this box, reduced modulo $p$, and let $B_\alpha$
be the union. It has size comparable to $p^2$. Each vector in
$rB_\alpha$ belongs to the span of at most $r$ chosen directions.

## Energy and the choice of center

Write $\mathcal R(A)=p^d E_r(A)/|A|^d$ for the normalized number
of ordered pairs of equal $r$-sums. For a cube of half length $H$,

$$
\mathcal R(B_\alpha)\asymp
1+\frac{\log p}{L(\alpha)},\qquad
L(\alpha)=\min_{1\le q\le p}\max\left(q,\max_i\frac{\|q\alpha_i\|_p}{H}\right),
$$

where the norm is distance to zero modulo $p$. The lower bound
holds for every nonempty subset and even for probability weights.
One explicit choice with bounded normalized energy is the center
$(H\lceil\log p\rceil,0,\ldots,0)$.

For unequal sides, a choice of centers with
$E_r(B_\alpha)=O(p^d)$ exists precisely when $H_1\gg\log p$
and $H_d\ll p^{1/(d-1)}$. Theorem 1 also gives the orders for the
average center and the zero center. Theorem 8 quantifies how many
affine images suffice for bounded normalized energy at the target
size, and gives a restriction on the digits of any integer basis
with linear second moment. Theorem 9 considers projecting a larger
dimensional cube. These conclusions guarantee a positive fraction
of sums in the bounded-energy constructions. They leave the required
coverage for the original question open.

## Proof guide

| File | Argument |
| --- | --- |
| [statements.tex](statements.tex) | Exact quantities, assumptions and relation to the integer problem |
| [lattices.tex](lattices.tex) | Size, lattice bases and short integral normals |
| [lower.tex](lower.tex) | Projections, parallel integer lines and approximations to the center |
| [rows.tex](rows.tex) | Rectangular matrices of fixed rank with different row bounds |
| [incidence.tex](incidence.tex) | Real and modular ranks, average center and nonzero cosets |
| [centers.tex](centers.tex) | Uniform upper estimate and centered lower bound |
| [projections.tex](projections.tex) | Mixtures, integer digits and random linear projections |
| [experiments.tex](experiments.tex) | Exact enumerations and sampled tests |

## Reproduction

From this directory use Python 3.10 or later with assertions enabled,
a C++17 compiler and, for the manuscript, TeX Live.

~~~sh
python3 run.py
latexmk -pdf boxes.tex
~~~

The script compiles both C++ programs in a temporary directory. It
compares every row of all five CSV files to fresh calculations. The
default compiler is **g++**, with **CXX** as an optional override.
Only **python3 run.py --write** replaces the reference tables.

- [hits.cpp](hits.cpp) counts all projective normals and tests coverage
  by eliminating the target and, for order three, one direction. The
  [Python program](run.py) checks the first two incidence moments,
  compares small energies and coverage with direct convolution, and
  computes exact energies from [histograms](data/histograms.csv).
  See [energy.csv](data/energy.csv) and [coverage.csv](data/coverage.csv).
  The latter uses **all** for exhaustive projective targets and
  **sample** for 256 nonzero vectors generated with the indicated
  rejection rule and seed 926015. The first missed vector is recorded
  when there is one. The three centers in this test are zero, a shift
  of $\min(8H,\lfloor p/2\rfloor)$ along the first axis, and
  $\alpha_j=31j^3+17j+8$ modulo $p$ for $j=0,\ldots,d-1$.
- [sweep.cpp](sweep.cpp) counts the hyperplanes through each line and
  constructs spans of pairs directly in dimension four. It examines
  all centers for each of four shapes up to sign and equal-side
  permutation symmetries. [sweep.py](sweep.py) restores orbit sizes
  and compares normalized energies as exact fractions. It cross-checks
  selected centers for every shape with the other C++ program. See [all shift classes](data/shifts.csv)
  and the [summary](data/summary.csv). At $p=19$, 4,128 of 130,321
  centers give a complete cover for the cube of half length one.
  A minimum-energy center misses 27 projective targets.

The experiment does not establish an asymptotic covering statement.
The [research record](../RESEARCH.md) describes the use of AI and
the scope of review.
