# Sharp additive energy for bases of matrices of bounded rank

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Read the manuscript](matrix.pdf) · [Main LaTeX file](matrix.tex) · [Theorems](statements.tex) · [Data](data/) · [Project](../README.md)

This is a partial result on [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).
The finite construction studied here cannot answer the unrestricted
integer question by itself.

## The sharp bound for one rank locus

Fix $r\ge 2$ and $b\ge 1$. Set $a=rb$, $G=M_{a,2a}(\mathbb F_p)$,
$H=|G|$, $N=H^{1/r}$, $J=\lfloor a^2/4\rfloor$ and $c_a=1$ for
even $a$ or $2$ for odd $a$. Let $p$ tend to infinity through primes.
The energy $E_r(A)$ counts pairs of ordered $r$-tuples with equal sums.

Every nonempty subset $A$ of the matrices of rank at most $b$ satisfies

$$
  \mathcal R_r(A)=\frac{H E_r(A)}{|A|^{2r}}\ge(c_a-o(1))p^J .
$$

There exist **bases** with $rA=G$, $|A|\asymp N$ and the same
asymptotic leading term. At $r=3,b=1$, for example, the factor is
asymptotic to $2p^2$. The proof of the lower bound averages over
matrix ranks nearest $a/2$. The basis uses short integer vectors.
An estimate over rational subspaces controls the high incidence
moment of the exceptional kernels.

## What several affine images can do

Call an arbitrary invertible affine image of the rank locus a chart.
A set of size at least a fixed positive multiple of $N$ with energy
$O(H)$ needs $\Omega(p^{J/(2r-1)})$ charts, even to contain a fixed
positive fraction of its elements. The same restriction applies to
the ordinary base-$p$ digits of a hypothetical integer basis.

This power suffices for covering any fixed fraction below one with
$O(N)$ elements and $O(H)$ energy. More precisely, use
$m\sim Kp^{J/(2r-1)}$ independent uniform affine copies of a suitable
$s$-point set, and write $\lambda=(ms)^r/(r!H)$. When $\lambda$
is bounded below by a positive constant and is $O(\log H)$,

$$
 \mathcal R_r(A)=1+\frac{c_a}{K^{2r-1}}+\frac1\lambda+o_{\mathbb P}(1).
$$

At a fixed positive limiting intensity the missed fraction tends
to $e^{-\lambda}$ in the sense of vanishing difference in probability.
If $\lambda-\log H\to v$, the number of missed targets converges in
law to Poisson of mean $e^{-v}$. The covering law holds for every
shape of the template under the hypotheses of Section 6. The energy
formula uses the particular thinned template of Section 7.

At size asymptotic to $(r!H\log H)^{1/r}$ there are full bases attaining
the deterministic lower bound on the normalized energy up to $o(1)$.
Their unnormalized energy has order $H(\log H)^2$. The threshold for
independent random copies leaves open what coordinated choices can do.

## Proof guide

| Source | Content |
| --- | --- |
| [orbits.tex](orbits.tex) | Character average on each rank orbit and the lower bound |
| [lattices.tex](lattices.tex) | Short lifts, counting by height and modular identifications |
| [cones.tex](cones.tex) | Good and exceptional kernels, spanning all subspaces, sums of cones |
| [partition.tex](partition.tex) | Additive penalty, integrality of representation counts, integer digits |
| [avoidance.tex](avoidance.tex) | Joint avoidance, coverage window and empirical Poisson counts |
| [energy.tex](energy.tex) | Thinning, lower-order Fourier moments and concentration |
| [experiments.tex](experiments.tex) | Exact counts and sampled experiments |

## Reproduction

From this directory use Python 3.10 or newer with the standard library,
a C++17 compiler and, to build the PDF, TeX Live.

~~~sh
python3 run.py
latexmk -pdf matrix.tex
~~~

The [runner](run.py) compiles the programs in a temporary directory
and compares all twelve CSV files line by line with the archived data.
Set **CXX** to a compatible compiler executable if needed. Assertions
must be enabled. The optional flag **--write** replaces the CSV files.
The default leaves the reference data alone.

* [kernels.cpp](kernels.cpp) enumerates the subspaces by reduced row
  echelon form. In each pivot pattern it quotients by coordinate signs,
  fixing the signs on a spanning forest of nonzero entries. Nonforest
  entries are unrestricted. The orbit size is two to the number of
  forest edges. A sign change preserves the box. When an intersection
  fails to span, the program restores every sign choice modulo the
  component stabilizers before testing three further images.
* [analyze.py](analyze.py) checks Gaussian counts, both incidence
  moments, the first Fourier moment and Parseval. It computes
  [energy.csv](data/energy.csv) with arbitrary-precision integers.
  Only the two displayed ratios are rounded. The spanning counts are
  in [coverage.csv](data/coverage.csv).
* [small.py](small.py) repeats two enumerations without sign reduction
  and checks the energy by direct pair convolution in a third case.
* [window.cpp](window.cpp) runs 4,096 seeded trials with a line triple
  or a triangle in the plane over the field of 251 elements. It visits
  every unordered index tuple with repetition, storing the exact
  number of missing sums in each trial before aggregation in
  [window.csv](data/window.csv). The simulations illustrate Section 6
  independently of the rank-constrained energy construction.

OpenAI Codex (GPT-6) developed the mathematics, text and code. See the
[research record](../RESEARCH.md) for the scope and limitations of the
AI reviews. No human peer review or formal verification is claimed.
