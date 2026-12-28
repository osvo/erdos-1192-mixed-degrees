# Mixed degrees in weighted sums of quadratic moment graphs

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Read the manuscript (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Research record](RESEARCH.md) · [Reproducible checks](checks/)

This is a **partial result** on [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).
The question asks for an additive basis of every order with a linear bound on
the second moment of its representation function. The case of unrestricted
bases of order three remains open.

## Query and circuit bounds for recovering one summand

[Digit queries and constant-depth circuits for recovering a summand](digitcost/digitcost.pdf)
proves a lower bound of $k^c$ digit reads per output position on average
and a size lower bound of $\exp(k^c)$ for fixed-depth AND/OR circuits
with negations. These hold under a linear square-mean bound for a decoder
recovering one summand with at most $k^{1-\varepsilon}$ errors on a
positive fraction of $k$-bit targets, with $\varepsilon>0$ fixed.
The [proof and exact checks](digitcost/) also treat finite Sidon sets.

## Uniform projections over prime fields

[Uniform projections of sparse multisets](projections/projections.pdf)
bounds the fraction of Fourier zeros by $O_{m,r,K}(p^{-1/3})$ for $mp$
points of energy at most $Kp^r$, with $r\ge3$ and fixed $m,r,K$.
The estimate is independent of the dimension. An exactly constant
convolution of such multisets needs at least order $p^{1/3}$ factors.
The [proof and code](projections/) use a geometric estimate for parallel
chords and include a search over 1,894 monomial graphs. Nonconstant
representation counts are allowed in the Erdős problem.

## Local recovery for arbitrary integer sets

[Local recovery of summands and carries](normality/normality.pdf)
gives sharp limiting accuracies for guessing a digit of a summand
or the actual outgoing carry from a bounded number of adaptive reads
of target digits per position. The bound assumes only a linear second
moment. For three summands the carry threshold is $2/3$ in every base.
With bounded shared information, exact local recovery of a summand
on a positive proportion of $k$-digit targets requires
$\Omega(\log k)$ reads per output digit in the worst case.
The [proof and experiments](normality/) also treat growing depth and
advice chosen from the whole representation.

## Carry prediction in affine digit sets

[Predicting carries in sums of affine digit sets](carries/carries.pdf)
bounds the chance of fixing outgoing carries at $k$ blocks before
learning $k$ independent incoming bits. Under the stated energy,
multiplicity and fiber size bounds, the normalized chance is at most
$C_0 e^{-ck}$ even with lifts that couple the blocks. The [proof and
code](carries/) also treat standard digits with fixed labels and show
why multiplying one-block success probabilities fails.

## Ternary products of unrelated projective lines

[Sharp simultaneous gaps for signed products of three projective lines](singer/singer.pdf)
gives the least common missed fraction up to a vanishing relative error
for $m\le c\log q$ tests in the units of a four-dimensional finite
étale algebra modulo scalars. The optimal base is $53/144$ for arbitrary
signs and $1/2$ when both signs occur in every test. For $q=2^e\ge256$,
in the quartic field, the [proof and checks](singer/) give the exact
minimum of $e+1$ tests for products of two lines divided by a third
at a fixed discriminant with invariant $h\ne1$. The exceptional class
cannot cover. This construction uses an increasing number of tests.

## Projective boxes for every order $r\ge 2$

[Additive energy of lines through shifted integer boxes](boxes/boxes.pdf)
determines how the energy of the cone over a cube depends on rational
approximations to its center. For general rectangular boxes in dimension
$d=2r$ of volume comparable to $p$, some center gives bounded normalized
energy exactly when the shortest side is at least of logarithmic order
and the longest is $O(p^{1/(d-1)})$. The [proof and experiments](boxes/)
include a sharp bound for mixtures and a count of all centers in four
small examples. The energy bound ensures positive proportional coverage.
The stronger coverage requirement for an integer basis remains open.

## Matrix bases for every order $r\ge 2$

[Sharp additive energy for bases of matrices of bounded rank](matrix/matrix.pdf)
determines the optimal leading term for sets in one rank locus.
It is attained by bases at the critical size. The [proof and code](matrix/)
also quantify the number of affine images needed to avoid this penalty.
For independent random copies, the paper gives a Poisson law for missing
sums at the covering threshold and computes the limiting normalized
energy for a suitable choice of template. At critical size the random
model still leaves a positive proportion uncovered.

## Supplements for all orders $r\ge 3$

[Affine recovery in mixed sums forces large pure energy](recovery/recovery.pdf)
studies a different construction with arbitrary functions and finite fields
of any characteristic. Its [proof and checks](recovery/) address affine
rules for recovering the summands.

[Missing mixed sums from lines with algebraic directions](directions/directions.pdf)
removes the restriction on how representations are found, assuming
algebraic concentration of the first coordinates and slopes of lines.
The [proof and checks](directions/) include an integer version that handles
carries. This note bounds the size of one mixed sum. Other choices of
summands could fill its gaps.

[Simultaneous gaps for polynomial sums with independent line directions](joint/joint.pdf)
counts the common gaps of up to $c\log q$ mixed sums when the offsets and
slopes are bounded-degree polynomials in large characteristic. The [proof
and checks](joint/) include a sharp mean-square estimate for maps with a
common critical image. This result requires independent middle directions
within each sum.

## All ternary choices in one union

[Full ternary sums of polynomial families of lines](ternary/ternary.pdf)
handles every pattern, including repeated summands and dependent middle
directions, subject to the cubic projection, quadratic slope and
compatibility conditions in the [statement](ternary/statement.tex).
The minimum third energy of a covering union in this model has order
$q^6(\log q)^2$. The [proof and checks](ternary/) include all ten
unordered patterns in three examples and a direct calculation for a
family of concurrent lines.

[Simultaneous omissions for arbitrary twisted cubics](cubics/cubics.pdf)
removes the compatibility condition just mentioned. The projected cubics
may differ even for parallel directions. Its [proof and checks](cubics/)
give a more general result on simultaneous omissions by triple sums of
arbitrary affine twisted cubics, with different projections allowed in
each test. The exponential bound here has a larger base than the one
available for compatible pieces.

The [original manuscript and its code](https://github.com/osvo/erdos-1192-mixed-degrees/tree/52332a783bb0ebb68472a2de7a6c0bee3228c83d)
remain available at their initial revision. The supplements do not
change the original PDF.

## Main result

Over $k=\mathbb F_q$ put

$$
 B(\lambda,f)=\{(\lambda X,\lambda XX^{\mathsf T},f(X)):X\in k^2\}\subset k^6,
$$

where the symmetric matrix contributes three entries. A test is a translate
of a sum of three such sets. Each weight is nonzero. For fixed $D\ge 3$,
characteristic $p>4D+6$ and sufficiently large $q$, any list of
$m\le c_D\log q$ tests with $3\le\deg f_i\le D$ misses at least
$q^6/K_D^m$ targets simultaneously. All translations, polynomials and weights
can vary. In fact a maximum degree of at least three in each triple suffices.

Theorem 10 gives the corresponding bound in nine dimensions for polynomial
families of lines. The hypotheses on signs and degrees in the
[previous weighted result](https://github.com/osvo/erdos-1192-multiscale-packings/blob/05cf1ebb4bc7db71b60215be54c6a03bc996732c/weights.tex)
are removed. Corollary 11 gives matching orders for the number of pieces,
size and third additive energy of a covering union. Corollary 12 gives an
explicit lower bound on the fraction of an integer ternary basis outside
these digit families.

## Checking the proof

| Source | What to check |
| --- | --- |
| [transport.tex](transport.tex) | Coherent choices of valuations and the treatment of cancellation in rational maps |
| [scales.tex](scales.tex) | Triangle parametrizations, the three reductions and separation of critical values |
| [assembly.tex](assembly.tex) | A single Frobenius lift that moves all generic preimages |
| [applications.tex](applications.tex) | Finite-field count, the nine-dimensional extension, integer digits and the example |
| [references.tex](references.tex) | Sources, including the specific earlier notes used for the nine-dimensional extension |

To build the PDF from the repository root, run **latexmk -pdf paper.tex**
with TeX Live and the font packages listed in the preamble. The check programs
are independent of the PDF build.

## Reproducing the finite checks

With Python 3.10 or later and a C++17 compiler on the path, run

~~~sh
python3 checks/run.py
~~~

This command compiles the C++ program in a temporary directory, runs the four
checks and compares the output with [EXPECTED.txt](checks/EXPECTED.txt).
The default compiler is **g++**. Set **CXX** to another compatible executable
if necessary. The program uses about 150 MB of memory. The Python scripts
use only the standard library.

* [expansions.py](checks/expansions.py) checks 2,862 Gram identities and
  interpolates 477 reduced polynomials over eight prime fields.
* [permutations.py](checks/permutations.py) tests all starting permutations
  in the specified small degrees and generates the groups for the last row
  from four-cycles.
* [coverage.cpp](checks/coverage.cpp) enumerates all ordered inputs to each
  of the three maps in Section 8 over $\mathbb F_{23}$. Of 148,035,889 targets,
  11,743,550 are absent from all three images.
* [fibers.py](checks/fibers.py) solves the first five equations independently
  and checks every membership mask on 129 selected fibers, including a
  singular fiber.

The finite calculations do not prove the asymptotic assertions. The proof
does not depend on them.

## Authorship and review

OpenAI Codex (GPT-6) developed the mathematical arguments, manuscript and
code. Two separate AI reviewers examined the arguments adversarially.
No human peer review, formal verification or external acceptance is claimed.
