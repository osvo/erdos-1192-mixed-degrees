# Uniform projections of sparse multisets

[Read the five-page note](projections.pdf)

For a fixed positive integer $m$, let $A$ be a multiset of $mp$ points over the
prime field $\mathbb F_p$. In dimension at least three, if no affine plane has
more than $p/16$ occurrences, the fraction of all forms taking each value
exactly $m$ times is

$$ O_m(p^{-1/3}+L/p), $$

where $L$ is the greatest mass on a line. The implicit constant is independent
of the ambient dimension. This quantifies an obstruction to mixed sums of
constant multiplicity. The general covering problem stays open.

## Reproduction

Use Python 3.9 or later with assertions enabled. No third-party packages are
required. From this directory run

```sh
python run.py
latexmk -pdf -halt-on-error projections.tex
```

The first command recomputes all three CSV tables and fails on any difference.
The optional flag `--write` regenerates the tables.
Each form count in the CSV files uses one representative per projective class.
Multiply the good count by $(p-1)/p^3$ to get the probability over all forms.

- `examples.csv` compares a twisted cubic, a two-axis example and a cubic
  with doubled weights. The program computes the variance in two ways.
- `chord_checks.csv` compares cubic chords and chords between two parabolas
  with one exceptional direction.
- `monomials.csv` records an exhaustive search over 1,894 exponent pairs
  across eight primes, of which 959 pass both filters in the note.
  Ties go to the first pair in lexicographic order.

[Chen's positive-density theorem and plane inequality](https://hexagonmath.org/pdf/2612.04926v1)
provide context for the proof. The computations illustrate the argument.
They do not prove its asymptotic assertion.
