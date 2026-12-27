# Local recovery of summands and carries

[Manuscript (8 pages)](normality.pdf) · [LaTeX](normality.tex) ·
[Statement and integer application](statements.tex) · [Problem 1192](https://erdosproblemaday.com/problem/1192)

Assume a linear bound on the second moment of ordered representation
counts. For each of $m$ selected positions, let a separate decision
tree read up to $d$ base-$q$ digits of the target. Reads are adaptive
and can overlap arbitrarily between trees. Apart from
$O(N\exp(-c m C^{-d}))$ targets below $N=q^k$, **every representation**
has average accuracy at most the threshold plus any fixed positive
tolerance. The family of trees is fixed in advance.

- For one summand digit the threshold is $1/q$. For any $s<r$
  specified summand digits at the same position it is $q^{-s}$.
- For the carry out of a position in a sum of three integers it is
  $2/3$ for every base. Always guessing one attains this limit.
- For an even number of summands, the threshold depends on the query
  budget. [The exact formula and optimal rule](optimum.tex) include
  odd bases, where even several reads may leave a central cell unresolved.

The entropy estimate allows a shared message chosen from the whole
representation. For a fixed advantage on a positive fraction of
targets, bounded query depth per position requires linear message
entropy in $k$. Bounded message entropy requires depth at least of
order $\log k$. A global decoder with unrestricted access to all the
digits lies outside this model. The existence of the bases in the
question is open beyond order two.

## Proof

The [spectrum estimate](spectrum.tex) controls frequencies at separated
digit scales even after an arbitrary frequency shift from the target.
[Digit tests](cylinders.tex) admit Fourier approximations with norms
at most exponential in the query depth for fixed accuracy.
[Centering the score](transfer.tex) removes all diagonal frequencies
and reduces the problem to an explicit continuous experiment.
An entropy bound on overlapping windows justifies that comparison.

## Reproduction

From this directory with Python 3.10 or later, assertions enabled
and no third-party packages, run

    python -B run.py

- `benchmark.py` computes 110 optimal scores using integral weights
  and an exhaustive recursion over adaptive reads in finite prefixes.
- `trees.py` compares 30 sparse examples, before and after multiplication
  by a unit. It checks that the total determines the sorted tuple
  and optimizes trees of depths zero, one and two using integer counts.

The runner compares every row with the corresponding CSV file.
The examples illustrate the bounds and are independent of the proof.
To compile the note with TeX Live and the font packages in the preamble, run

    latexmk -norc -pdf -interaction=nonstopmode -halt-on-error normality.tex

The manuscript describes AI involvement and the scope of review.
