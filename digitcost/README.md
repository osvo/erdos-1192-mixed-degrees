# Digit queries and constant-depth circuits for recovering a summand

[Manuscript (six pages)](digitcost.pdf) · [LaTeX](digitcost.tex) · [Exact checks](check.py) · [Erdős 1192](https://erdosproblemaday.com/problem/1192)

Let $A$ have ordered representation counts of bounded square mean for
sums of a fixed number of terms. A decoder sees a $k$-bit target and
tries to output **one summand of any valid representation**. We allow
the representation most favourable to that output. For a fixed
$0<\varepsilon\le1$, suppose at most $k^{1-\varepsilon}$ bits are
wrong on a fixed positive fraction of targets. For all sufficiently
large $k$ the following bounds hold for some $c>0$.

* Separate adaptive decision trees must read at least $k^c$ input bits
  per output bit on average on those targets. Theorem 1 also allows a
  separately charged common preprocessing step.
* A shared Boolean circuit of fixed depth with unbounded fan-in AND and
  OR gates and negations must have at least $\exp(k^c)$ gates.

The finite inequalities apply in particular to finding either member
of a pair from its sum in a Sidon set of size comparable to the square
root of the ambient interval length. They allow arbitrary injective
recodings of the first summand into a word of the same length.

The argument bounds changes in the Fourier transforms of measures of
differences between inputs which receive the same label. A sequence of
random samples of the answer refines those labels. For circuits we use
[Tal's Theorem 1](https://doi.org/10.4230/LIPIcs.CCC.2017.15) and pass
from Walsh characters to Fourier coefficients on the cyclic group.

**Scope.** The result restricts efficient decoders. It leaves open the
existence of additive bases of bounded square mean in all orders.
The [earlier local result](../normality/) addresses a fixed advantage,
including carries, with a weaker query lower bound.

## Reproduction

From this folder, use Python 3.10 or later and a TeX installation
including the newtx and sourcesanspro fonts.

```sh
python -I -B check.py
latexmk -pdf -halt-on-error digitcost.tex
```

The standard-library script compares both CSV files with recomputations.
The optional flag `--write` regenerates the tables. All arithmetic is exact.

* [Variation and predictions](variation.csv) covers 255 nonempty subsets
  of the three-dimensional binary vector space, all six orders on the
  coordinates, and orders of addition 2, 3, and 4. The program enumerates
  label switches, tests the maximum over disjoint frequency regions, and
  compares 42,840 optimal prediction counts with the spectral bound. For
  predictions the remaining positions use the translate by binary 101.
* [Cylinders](cylinders.csv) compares direct sums of roots of unity
  with products over free digit intervals and signed expansions of Walsh
  characters on the cyclic groups of orders 2, 4, 8, 16, 32 and 64.
  At modulus $N$ the program reduces the coefficients using $z^{N/2}=-1$.

The checks illustrate finite identities in the proof. They do not
establish the asymptotic bounds. Four independent AI reviews covered
the candidate and the extended manuscript. The treatment of the query
cap was revised and rechecked. External human review and formal
verification have not been claimed.
