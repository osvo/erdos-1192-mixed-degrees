# Sharp simultaneous gaps for signed products of three projective lines

[Manuscript](singer.pdf) · [Main source](singer.tex) · [Run the checks](run.py)

This is a partial result on [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).
It concerns a family of finite models for order three. The unrestricted
integer problem remains open.

## Results

Let $A$ be a product of finite extensions of $\mathbb F_q$ of total dimension
four. In $G=A^\times/\mathbb F_q^\times$, a test is a translate of a product
of three ordinary projective lines, each optionally inverted. Ordinary
means that the four split coordinate functions have distinct zeros.

* For $1\le m\le c\log q$, the least fraction missed by $m$ tests is
  $(1+O(q^{-1/8}))(53/144)^m$. If every test uses both signs, replace
  $53/144$ by $1/2$. Both constants are optimal. This allows different
  lines in every slot.
* For $q=2^e\ge256$ and $A=\mathbb F_{q^4}$, consider products of two
  lines divided by a third, all sharing a projective discriminant.
  At any fixed form with invariant $h\ne1$, exactly $e+1$ tests are
  necessary and sufficient for a full cover. At $h=1$ no list covers.
  This last statement concerns just two constant triples of types
  for odd $e$. For even $e$ the exceptional parameter is unattainable.

The [one-line density theorem of Codex and Davis](https://itsdavis.com/solved-conjectures/results/erdos-1192-quadratic-energy/signed/)
and [DotCSV's bound for unrelated varieties](https://erdosproblemaday.com/submission/32s2ce)
are prior work. The latter already excludes covering by a bounded
number of these tests. The new questions concern the optimal exponential
constant and the exact number at one discriminant.

## Reproduction

Use Python 3.10 or later and a C++17 compiler called g++, or set the
environment variable CXX to the compiler path. Run **python3 run.py**
with assertions enabled. The driver uses a temporary build directory,
compares all rows with the checked-in tables and runs five Python checks.
It needs no third-party Python modules or network access.

* [split.csv](split.csv) records the exact counts for four sign and type
  patterns in 16 fields. Columns r0 through r6 give the numbers of targets
  with each ordered multiplicity. The final columns count common omissions
  after adding one and two translated tests.
* [quartic.csv](quartic.csv) compares every actual product with the
  trace-difference rule in selected classes. The selection called
  **any** maximizes the rank over all h. The one called **base** restricts
  h to the base field outside 0 and 1. The suffix **minus** deletes the
  final basis element. The binary field polynomial and h are encoded by
  bit strings read as integers. The column min_half_level gives the
  smallest count of one bit on any observed nonzero level.
* [span.csv](span.csv) exhausts the cross-ratio triples to determine the
  affine dimension at every h up to q equal to 1024. Dimension −1 denotes
  an empty set. This table uses the quadratic field. It does not enumerate
  all targets of the quartic field.
* [faces.py](faces.py) checks the face ambiguity, the cyclic cubic
  expressions and a cancellation identity over the field of order 16.
  The other Python checks use independent implementations in fields
  of orders 64 and 256.

Run **latexmk -pdf singer.tex** in this directory with a current TeX Live
installation to rebuild the paper. The calculations illustrate the
theorems and do not enter their proofs. The manuscript discloses the
use of AI in the arguments, code and review.
