# Simultaneous gaps for polynomial sums with independent line directions

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Research note](joint.pdf) · [LaTeX source](joint.tex) · [Checks](run.py) · [Research record](../RESEARCH.md)

For $r\ge 3$, consider polynomial maps over $\mathbb F_q$ of the form

$$
(t,Y)\mapsto \left(a+\sum_i t_i,\ Y,\ H(t)+\sum_i (LY)_i P_i(t_i)\right)
$$

where $t,Y$ have $r$ entries, $L$ is invertible, $H,P_i$ have degree
at most $D$ and each $P_i$ affinely spans the final $r-1$ coordinates.
The parameters and bases may vary within a list. Assume the characteristic
exceeds $(D+1)^{2r}$ and the field is sufficiently large.

For $m\le c_{D,r}\log q$ maps the fraction of targets outside all the
images is at least $(1-O_{D,r}(q^{-1/8}))3^{-m}$. Theorem 1 gives a
more precise expression involving derangement probabilities. The base
three is sharp for ternary maps of degree bound at least three.
Corollary 7 treats integer digits and carries.

The maps arise from taking one point on each of $r$ polynomial families of
lines with independent middle directions. These tests can miss a common
target even when the full union of the sets has additional representations.
This is a partial result for [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).

## Guide to the proof

* [Critical points](critical.tex) gives the generic fold and proves
  double transitivity by counting the possible ranks of a collision matrix.
* [Poles](infinity.tex) uses target derivatives to exclude other sheets
  at infinity, isolating one transposition at each new branch divisor.
* [Matching](matching.tex) handles coincident critical images using
  mixed derivatives in the normal coordinates and a Fourier estimate.
  The last example attains the order of the mean-square error.
* [Counting](counting.tex) marks entire lists of roots and counts all
  prescribed Frobenius actions. It also gives the sharp cubic example.
* [Applications](applications.tex) describes the digit transfer and the
  finite comparisons. Sources are in [references.tex](references.tex).

## Reproduction

With a C++17 compiler, Python 3.10 or later and TeX Live, run in this folder

~~~sh
python3 run.py
latexmk -pdf joint.tex
~~~

The runner builds both programs in a temporary directory and checks every
row against the recorded data. It uses **g++** by default. Set **CXX** to
another compatible compiler if necessary. Allow about 400 MB of memory.

[Pair coverage](pair_cover.cpp) enumerates eight assignments of powers to
the two off-diagonal slots for each of three families. Bit $i$ interchanges
the powers in family $i$, numbered from zero. The [144 rows](pair_cover.csv)
give the minimum common omission count for each unordered pair, including
identical pairs, over all translations of the second image. One minimizing
shift appears in the last six columns. An exact finite transform is used,
with a direct check of the minimum's location and the zero shift.

[Examples](examples.cpp) checks the exact formula for unequal counts in
Section 4 on all targets at seven primes. It also counts common omissions
for the cubic map of Section 5 with successive last-coordinate translations
starting at zero. See the [seven rows](examples.csv). All the primes
tested here are below the theorem's characteristic threshold. The proofs are
independent of these tests.

OpenAI Codex (GPT-6) developed the mathematical argument, manuscript
and code. Two AI reviewers examined the proof. No formal verification
or independent human review is claimed.
