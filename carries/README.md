# Predicting carries in sums of affine digit sets

[Manuscript (9 pages)](carries.pdf) · [Source](carries.tex) · [Problem 1192](https://erdosproblemaday.com/problem/1192)

Can one fix outgoing carries at many levels before learning the
incoming bits? In a model of labeled cosets the optimal normalized
success probability decays exponentially in the number of blocks.
The predictor can see the whole target and the labels. The choice of
summands can depend on all the bits. Digits in different blocks of a
summand may depend on one another.

Theorem 1 assumes bounded lift heights in units of each modulus,
a bound on the product of the encoding multiplicity and the
normalized energy, and two size conditions on the label fibers.
See [the finite model](setting.tex) for the quantifiers. Theorem 8
and Corollary 9 treat [standard integer digits](integer.tex) and count
all digit sums that survive independent shifts while keeping the labels
and the other digit sums fixed. An arbitrary additive basis need not
have this property. The unrestricted existence question remains open.

For two coupled binary blocks the exact optimum is 40 successes in
64 trials, versus 36 with separate sections. This is why multiplying
the one-block optima would give a false bound. The [argument](binary.tex)
also explains the relation to the two simultaneous CHSH equations.

## Reproduce

Use Python 3.10 or later, with assertions enabled and no external packages.

    python -B run.py

The script compares all rows in the three CSV files and runs the
independent local check. The four programs can also be run separately.

- `blocks.py` enumerates 38,504 triples of affine lines in the specified
  families over the prime fields of orders 2, 3, 5 and 7.
- `lifts.py` examines 65,536 pairs of lift sections in the binary example.
- `duality.py` checks weighted character sums for four pairs of composite moduli.
- `check_local.py` examines 666 pairs of affine subspaces exhaustively in
  small spaces, followed by 20,000 triples with a fixed seed.

The computations illustrate the estimates. The proofs do not depend on them.
For a TeX Live installation with the indicated font packages, run

    latexmk -pdf -norc -interaction=nonstopmode -halt-on-error carries.tex

The manuscript records AI involvement and the scope of review.
