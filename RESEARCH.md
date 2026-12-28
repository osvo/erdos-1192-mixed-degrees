# Research record

## 28 December 2026. The cost of recovering a summand

The [new note](digitcost/digitcost.pdf) addresses recovery at high
accuracy for arbitrary sets of bounded normalized energy.
It proves a power lower bound on the mean number of digit queries
and an exponential-in-a-power lower bound on the size of fixed-depth
AND/OR circuits with negations. The circuit argument uses
[Tal, Theorem 1](https://doi.org/10.4230/LIPIcs.CCC.2017.15).
The earlier [cylinder estimate](normality/cylinders.tex) is reproved.

The attempt to delay some summand coordinates while recovering others
led to the use of refining partitions. Pointwise monotonicity of the
Fourier coefficients fails even on two points. Monotonicity of the
underlying difference measures instead bounds the total variation
measured by the sum of the r-th powers of the changes. The proof uses
disjoint sets of new frequencies and the same random order of answer
positions for all levels.

The original query argument and the full note received separate AI
reviews. The shared preprocessing allowance is included in the overall
truncation at five times the sampled length times one plus the mean
query budget. The objection about the remaining budget was rechecked.
The [finite checks](digitcost/) use integer arithmetic.

This result places no unconditional restriction on the availability
of a representation. For a construction one still needs to achieve
coverage and low energy together, allowing a global decoder.

## Status on 26 December 2026

The manuscript gives a partial result on [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).
The full existence problem is open. The [catalogue](https://github.com/teorth/erdosproblems)
and the tracker share status data. The reference for the question is
[Erdős, 1980, p. 99, question (10)](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=11).

For each integer $r\ge2$ one wants a set of nonnegative integers $A$ with
$f_{r,A}(n)>0$ for every sufficiently large $n$ and
$\sum_{n\le x} f_{r,A}(n)^2=O_r(x)$, counting ordered tuples with repetitions.
A separate basis may be chosen for each order. Finite exceptions can be filled as
explained in Section 1. [Ruzsa](https://doi.org/10.1007/BF01302934) settled order two.

## What changes here

[Hong, Section 16](https://hexagonmath.org/2612.07885v1) studies the determinant
obstruction and the energy of completed moment graphs. In dimension six a
quadratic projection fixes a square class, but opposite requirements on the
same determinant can cover both classes. In dimension nine the
[earlier note on varying weights](https://github.com/osvo/erdos-1192-multiscale-packings/blob/05cf1ebb4bc7db71b60215be54c6a03bc996732c/weights.tex)
requires sign compatibility at zero total weight or a restriction on the
maximum degree within each relevant affine group. The example in Section 8,
lifted with zero tags and offsets, fails both alternatives.

Here the three polynomial reductions are processed at different radii.
A continuous choice of extensions of valuations transports the labels.
The first task is to move every label out of its own group of roots above
zero, since corrections at smaller radii can permute roots within such a
group. The second is to keep higher-degree Laurent equations from interfering
with this operation. Lemma 5 excludes critical values at the problematic
radii. Lemma 3 handles cancellation under reduction of a rational map.
These steps feed Proposition 7 and then the point count in Lemma 8.

The nine-dimensional application uses the rigidity statement in
[the earlier note on families of lines](https://github.com/osvo/erdos-1192-multiscale-packings/blob/05cf1ebb4bc7db71b60215be54c6a03bc996732c/surfaces.tex).
The six-dimensional theorem has its own proof. The references in the
manuscript distinguish the established ingredients from the extensions.

## Approaches that did not suffice

* Complementary coordinate subspaces give mixed coverage but concentrate
  pure sums. The energy of a subgroup of size $q^a$ is $q^{5a}$ for three
  summands, above the desired $q^{3a}$.
* A determinant test by itself cannot exclude two opposite product
  characters at the same low translation.
* Taking the largest radius alone does not control smaller degrees.
  Correcting individual labels without controlling the groups above zero
  also fails to ensure that earlier exclusions survive.
* Avoiding critical values by counting only generic leading coefficients
  leaves open the case of a single summand of higher degree on a special
  direction. The one-variable argument near a stationary point in
  Lemma 5 addresses that case.

## Checks and limitations

Two AI readers reviewed the candidate independently. One examined the
valuation and permutation arguments. The other examined the entire proof,
the prior hypotheses and numerical claims. A reference to the rigidity
lemmas and the description of the parity correction were clarified. The
second reader reproduced the finite table and checked the changes. Neither
reported an unresolved mathematical objection. The review does not certify
priority or replace independent mathematical review.

[Reproduction instructions](README.md#reproducing-the-finite-checks) and
[recorded output](checks/EXPECTED.txt) cover the tests. The finite examples
are separate from the proof. The field size threshold is asymptotic.

## Separate investigation of affine recovery

The [supplement](recovery/recovery.pdf) tries a different construction.
In a mixed sum one free vector per color is eliminated using the middle
target coordinates. The remaining equations might be easy to invert on
many targets even when the individual sets have low energy. An initial
argument propagated exact or almost exact affinity, leaving open agreement
on a small fixed fraction of inputs. It required control on entire fibers.

The current argument uses a graph of affine rows, popular differences and
field lines to obtain affine coefficients on dense subsets. A partite
simplex removal argument supplies all the required local configurations.
Comparing third differences on those configurations gives a common
parallelogram condition for $r\ge4$. For $r=3$ the opposite signs in a
column allow two nonzero values. In the common-kernel case a scalar-indexed
family of pairs of triples instead gives a factor of $q$ in the energy.
The examples in Section 6 attain the exponents. The proof works in
arbitrary characteristic for sufficiently large $q$.

We also tested whether restricting each piece to an arbitrary subset
could remove all the counted collisions. Pruning rows of small multiplicity,
counting occupied orbits and requiring extra vertices in the removal
argument give the result for subsets. This makes the integer application
in Section 5 possible. In the carry calculation a successful guess can
differ from the actual carry vector. Its effect is a fixed translation of
the input to the affine map for each pair of carry vectors.

Two AI reviewers examined the positive-agreement argument, the examples
and the subsequent extension to subsets and integers. We clarified
uniqueness for the full graphs, distinguished the bijection on the entire
digit interval from its restriction to one carry class, and added the
related row-versus-column result of Chiesa, Manohar and Shinkar. Both
reviewers reproduced the [finite checks](recovery/EXPECTED.txt). No
mathematical objection was left unresolved in those reviews. No formal
verification, independent human review or general priority claim is made.

## Mixed sums without a restriction on recovery

The [second supplement](directions/directions.pdf) started with the
low-energy example in the first supplement. We varied the assignment
of the powers to the off-diagonal coordinates. The [exact counts](directions/mixed.csv)
leave substantial gaps in all the tested single mixed sums. For instance
the best assignment at order three and prime 31 misses 327,244,475 of
887,503,681 targets. These finite counts motivated an image bound.

An ordinary second-moment calculation did not suffice, since many
collisions can concentrate on a few targets. Instead, equal first sums of
two tuples of labels give lines of middle targets causing collisions.
Their directions are independent of the offsets. A determinant on the
variety of pairs with equal first sum bounds the multiplicity of the
directions. A finite-field Kakeya estimate then gives a positive fraction
of inputs with an alternative representation. The quantitative dependence
on the number of directions uses the order from Ellenberg, Oberlin and
Tao, with a direct random-image proof for the case used here.

A vector collision need not survive integer carries. We classify the
constant parts of the digits into short intervals and test the variable
parts along each collision line. The lifted directions span the expected
space, so a fixed finite list of character averages controls these tests.
This selects many collisions for which every digit sum agrees as an
integer. The argument includes arbitrary common additive changes of
coordinates and fixed extension degree.

Two AI reviewers examined the algebraic argument, the stronger Kakeya
bound, the integer extension and the quantifiers in Corollary 8. The
threshold in the corollary may depend on the integer set. The missing
fraction is uniform in the set. The degrees and characteristics in
Theorem 1 matter for the argument about ramified covers. Both the
geometric and integer tests were checked, and the full table of 138
mixed-sum counts was reproduced. Neither review found an unresolved
mathematical objection. These are informal AI reviews.

## Several polynomial sums at once

The [third supplement](joint/joint.pdf) tests many sums with independent
middle directions. The missing targets for the single-sum theorem need
not be the same for different choices. Exact correlations for [36 pairs
at each of four primes](joint/pair_cover.csv) showed that all relative
translations left gaps in those examples. The theorem treats arbitrary
polynomial offsets of bounded degree, in sufficiently large characteristic.

One obstruction to using a fold of the finite map is that some other
solutions may escape to infinity at the same target. An inverse derivative
identity rules this out, including for other maps with different bases.
A second issue occurs when two maps have identical critical image closures.
The middle bases then agree up to permutation and scaling. Matching
normal vectors gives translations depending on a Fourier frequency. The
exceptional frequencies cannot simply be dropped. The example at the end
of Section 4 attains mean-square discrepancy of order $1/q$.

The base three and the contact method have precedents for sums of curves
in [Hong](https://hexagonmath.org/2612.07885v1). The proof here includes
an arbitrary multivariate polynomial term and varying middle bases.
The use of complete lists of preimages is related to the
[submission by DotCSV](https://erdosproblemaday.com/submission/32s2ce).
We give the counting argument in full. No conclusion depends on an
external verdict on that submission.

Two AI reviewers checked the argument, including the low-rank strata,
the valuation numerator, double transitivity, matching, the estimates for
growing lists and the examples. We made the large-prime requirement in the
integer corollary explicit. A second execution reproduced the 144 rows of
pair counts and the seven rows for the [examples](joint/examples.csv).
The example attaining the order of the mean-square bound also received
a separate check. No mathematical objection remained open in these
informal reviews.

## Repeated colors and dependent directions

The [fourth supplement](ternary/ternary.pdf) treats full ternary
sumsets in a model with cubic projections and quadratic slopes.
Only rank-one tests require the three projected cubics to agree up to
translation. Rank two includes both repeated colors and triples of
distinct coplanar directions.

The initial approach used a sum and a product of two repeated labels.
It did not cover three distinct coplanar directions. The general
reduction uses the irreducible conic or cubic of labels obtained after
the first target coordinate and a middle quotient are fixed. This
leaves a family of lines in the final plane. A nonlinear envelope
gives a hyperplane-section problem. Parallel lines require changing
the role of the target coordinates. In a pencil the unique line
through a generic target is insufficient to produce a representation.
The two remaining labels must satisfy a square condition. The
[pencil comparison](ternary/pencils.tex) rules out opposite square
classes from coincident pairs of branch lines. The [explicit pencil](ternary/checks.tex)
was found by solving for cancellation of second differences.

The common omissions give the lower orders. The upper bounds use
three lists of translations of just one piece. The first two lists
give many distinct low discriminants, and random choices for the
third list cover the remaining targets. The same construction
attains the number, size and energy orders together.

Two AI readers separately examined the rank-two geometry and the
independence and counting arguments. We made explicit the nonzero
quadratic part and the comparison excluding zero coefficients in the
parallel case, and qualified the converse on cubic splitting outside
the exceptional set. The [full table](ternary/full.csv) and the
[pencil table](ternary/pencil.csv) were reproduced. An independent
sumset calculation over the field of five elements checked all
three examples. No objection remained open in the reviews.

## Changing the projected cubic for each slot

The [fifth supplement](cubics/cubics.pdf) drops the compatibility condition
for rank one. The main result concerns any list of sums of three affine
twisted cubics under possibly different surjective projections. The
[comparison with Hong](cubics/statement.tex) explains the range added and
the loss in the exponential bound. A stronger base in the earlier
restricted cases is still useful.

Matching contact values can conceal different ordered counts. The first
[Fourier example](cubics/checks.tex) gives a difference of one in absolute
value on exactly $2q^2$ targets in three dimensions. With an unordered
pair enlarged to its two moment coordinates, a different example has
identical counts. Comparing the transformed counts lets us discard
redundant tests for an omission bound with a controlled exceptional set.

When rational mean values of contacts are proportional modulo linear
forms, the curves reduce to linear perturbations of one moment curve.
An equal-weight pair admits a block action whose quotient can be read on
one unperturbed frame after a translation. The [permutation argument](cubics/groups.tex)
uses both the overlap of signs and the freedom in the derived subgroups.
It suffices to count one feasible ordering twist. The application to
lines uses that the higher-rank inertia actions fix any finite separable
extension over the low coordinates.

Two AI readers examined the contact geometry, the proof of the joint
permutation choice, the counting argument, the application and the
examples in separate assignments. The three data files were regenerated.
A separate implementation also recovered the four-curve coverage counts
at 5, 11, 31 and 41. No objection remained open in these reviews.

## Matrices of bounded rank

The [sixth supplement](matrix/) tests a different construction in every
order $r\ge2$. A matrix with $a=rb$ rows can be written as a sum of $r$
matrices of rank at most $b$. In $a$ by $2a$ matrices, frequencies of rank
nearest $a/2$ force the normalized energy of any nonempty subset of that
locus to be at least $(c_a-o(1))p^{\lfloor a^2/4\rfloor}$, where $c_a$ is
one or two according to parity. A basis of critical size attains the
leading term. The [orbit calculation](matrix/orbits.tex) uses the
classical framework of [Delsarte](https://doi.org/10.1016/0097-3165(78)90015-8)
and [Ravagnani](https://arxiv.org/abs/1410.1333).

Two initial shortcuts were insufficient. Finding one short lift in each
subspace does not ensure a spanning set. The incidence variance does not
by itself bound the required high moment. The proof uses independent
images and counts exceptional lattices by real height and rank of the
short reductions. The [spanning and moment estimates](matrix/cones.tex)
keep the leading constant.

For several images, sums from one piece carry negligible total mass
but can give a nonvanishing energy contribution. The [partition bound](matrix/partition.tex)
keeps this contribution in addition to the mixed term. A first
second-moment argument only supplied fixed-error coverage. The [avoidance
calculation](matrix/avoidance.tex) now gives the covering window for
arbitrary templates under independent uniform affine maps. The
[energy argument](matrix/energy.tex) selects a template by thinning.
The threshold concerns dependent groups of points within each copy.
For earlier threshold results with independent points see
[Godbole, Lim, Lyzinski and Triantafillou](https://arxiv.org/abs/1110.1745).

Two AI readers checked the one-chart argument. One of them saw the
other reader's conclusion before finishing that review. Their reports
on the stronger coverage and energy laws were prepared separately.
The manuscript now places the good-event indicator inside the conditional
moment, spells out the choice of independent directions in a quotient,
and proves convergence to the Poisson law by inclusion-exclusion.
Both readers checked the revised spanning bound and lattice projection.
The audit of the [finite checks](matrix/experiments.tex) included direct
convolution, independent small-field enumeration and a rebuild of the
seeded covering table. The largest enumeration was checked by identities
and a rerun of the same algorithm. The simulations show finite-size
deviations and play no role in the proof. No objection remains open
from these checks. Neither priority nor human peer review is certified.

## Seventh supplement on lines through boxes

The [seventh supplement](boxes/boxes.pdf) considers the lines of
$\mathbb F_p^{2r}$ represented by a shifted integer box of volume
comparable to $p$. The moment of their union is governed by the
incidence of directions with hyperplanes. We first considered the
centered cube. Its logarithmic loss is present even if one is allowed
to choose arbitrary probability weights. Moving the center before
drawing the lines can eliminate that loss. The proof identifies the
scale of simultaneous rational approximation that controls this change.

For unequal sides, short integral normals alone missed a source of
energy from parallel affine lines. A rank count with unequal bounds on
the rows of an integer matrix and a separate argument for the
exceptional modular ranks give the optimal order over centers.
The resulting criterion uses only the shortest and longest sides.
The paper also gives a sharp threshold for mixtures of affine images
to support bounded normalized energy at the required size.

Background on rank and height counts includes
[Katznelson](https://doi.org/10.2307/2160455),
[Wigman](https://arxiv.org/abs/math/0305066) and
[Kim](https://arxiv.org/abs/1908.01245). The estimates are proved in
the supplement. In the language of finite projective geometry, complete
coverage would mean that the directions form an $(r-1)$-saturating
set. A lower bound on the proportion of covered vectors does not imply
the power saving used in the [transfer argument](https://github.com/1337isnot1337/solved-conjectures/blob/98d50f2adf8efea92fd6b48e3e868e08827f21cc/research/erdos-1192-square-mean-bases/VECTOR-TRANSFERS.md).

Two AI readers examined the arguments without a supplied verdict.
Details clarified in review include the size hypothesis for an equivalence
about unnormalized energy, the treatment of a possible atom at zero,
the use of reduced bases after a change of coordinates, and the distinction
between the full difference lattice and the observed differences modulo
$p$. The [tables](boxes/data/) separate exhaustive counts and samples.
An independent calculation checked the four orbit-weighted summaries,
the 45 Fourier and incidence identities and the two examples of minimum
energy at $p=19$. The finite checks play no part in the proof.

## Signed products of three ordinary lines

The [eighth supplement](singer/) studies a class already covered by
[DotCSV's omission theorem](https://erdosproblemaday.com/submission/32s2ce).
[Codex and Davis](https://itsdavis.com/solved-conjectures/results/erdos-1192-quadratic-energy/signed/)
had obtained a density formula with one underlying type. The questions
here are the optimal exponential constant with unrelated lines and
the minimum at one discriminant. The cyclic experiments first found
full covers with five, six and seven tests at field sizes 16, 32 and 64.
Their numbers of regular patterns, 30, 62 and 126, suggested a family
of binary trace equations without the all-equal patterns.

After normalization, differences of membership bits are linear
functionals of the norm divided by the squared discriminant. At fixed
form the cross-ratio triples are controlled by a degree-three rational
function. The initial proof constructed a form by choosing its
invariant in the base field. Checking whether the form could instead
be prescribed led to the exception at invariant one and a proof for
every other form. The explicit thresholds use curves of genera at
most two and seven. The geometric argument for arbitrary tests separates
the branch surfaces of the degree-six maps using all four coordinate
faces. One face alone can have a nontrivial order-three symmetry.

Two AI readers examined the mathematical candidate without a supplied
verdict and checked the revised fixed-form argument. One traced the
branch and group arguments and the quantitative point estimate. The
other tested the mixed identities and descent independently, without
claiming a complete verification of the geometry and uniform estimate.
No concrete mathematical objection remained. The [finite checks](singer/run.py)
include 64 rows for the split torus, 14 for quartic fields and nine
for the parameter spaces. The general integer problem remains open.

## Carry prediction in affine digit sets, 27 December 2026

The [ninth supplement](carries/carries.pdf) studies a proposed repair
for solving the levels of a positional construction out of order.
A level solved early may later receive a bit from a lower level. Allow
the summands to change after the bits arrive but fix the outgoing
carries in advance. In the product-coset model of Theorem 1, the
normalized success probability decays exponentially. Theorem 8 gives
an overlap bound for all full sums of standard digits. Corollary 9
applies to integer representations that keep the labels and all other
digit sums fixed. None of these properties is required of a general basis.

The first attempt at a product bound failed. Coupling two binary
blocks raises the optimum from 36 to 40 successes in 64 trials.
The proof handles such coupling through a symmetric walk with an
entropy bound. Small nonzero displacements are counted by averaging
over units on the dual groups and applying the pure energy bounds.
Two AI readers examined the candidate independently. One also checked
the two-block example and the other supplied an independent local
test. No concrete mathematical objection remained. The [programs](carries/)
include exact counts over 38,504 triples and 65,536 pairs of sections,
four finite duality checks and 20,666 local tests.

## Local recovery for arbitrary summands, 27 December 2026

The [tenth supplement](normality/normality.pdf) requires only the
second moment bound for its integer consequences. It determines the
limiting scores of local decision trees on every large collection of
representations. No affine structure or family of labels is assumed.
For three summands the carry threshold is $2/3$. Guessing any one
summand digit has threshold $1/q$ in base $q$. Shared advice can depend
on the entire representation. For fixed advantage the product of
one plus the advice entropy and an exponential in the query depth
must be at least of order the number of positions.

Approximating the digit tests one by one gave an extra logarithmic
factor in the exponent. Instead one can bound the Fourier mass of a
whole cylinder at exponent $3/2$, then localize its large coefficients.
A second entropy estimate, using random orders of disjoint windows,
gives the exact depth-dependent threshold for carries even in odd bases.
Two independent AI readers checked the mathematical candidate. We
clarified the modulus in the Fourier recursion and the quantifiers for
queries, shared advice and exceptional sets. No mathematical objection
remained. The [checks](normality/run.py) reproduce 110 exact optima for
finite prefixes and 30 examples of sets with unique multiset sums.

## Uniform projections of sparse multisets, 27 December 2026

An exact tiling with factors of prime size is already restricted by
[Rédei's theorem](https://msp.org/pjm/1989/140-1/pjm-v140-n1-p04-p.pdf).
The qualitative approach based on many uniform projections and the
plane interpolation bound are covered by [Chen, Theorem A and
Proposition 2.1](https://hexagonmath.org/pdf/2612.04926v1). In
particular Chen's Theorem D addresses the Ball–Gács conjecture.

The [new note](projections/projections.pdf) treats densities that
can decrease with $p$. Project to three coordinates, use a plane equation
after generic projection to control the total degree of the curves carrying
most of the mass, and count directions between noncoplanar curves. Excluding
a bounded number of exceptional directions per degree product is necessary
even for parabolas. The variance estimate gives the exponent $1/3$.
Two independent AI reviews examined the proof. The 57 records of the
three tables were also recomputed independently. These checks provide
neither external peer review nor a claim of priority.

## Next mathematical step

The Fourier-zero estimate concerns exact uniformity. It does not control
how often all mixed counts vanish at the same target. The next question is
whether one can construct a power-saving exceptional set by using
nonconstant mixed counts with bounded mean square.

The decision-tree result leaves open recovery from all target digits.
A construction with coverage and small energy would have to distribute
information across the digits. Conversely, an impossibility argument
using local prediction would need a reason for coverage to force local
recovery of some feature with a fixed advantage. That implication is
not part of the result.

A proof against arbitrary order-three bases would need an additional reason
why low energy and coverage force concentration in a family susceptible to
an omission theorem. No such implication is proved. In the other direction,
one can look for finite near-coverings of small third energy outside the common
quadratic projection model, then check the error allowed in the integer
transfer. The immediate review targets for this manuscript are the disc
count in Lemma 3, the valuation argument in Lemma 5 and the compatibility
of the successive permutations in Proposition 7.

The fifth supplement addresses differing twisted cubics. A constructive
route still worth testing is to leave the common system of first, middle
and last coordinates entirely. One would need a family of finite sets
with small pure energy and a power saving on the number of missed
targets, or another way to transfer them to integer bases.

For matrices the random placements have a precise positive limiting
missed fraction at bounded intensity. A specific remaining question is
whether dependent placements can keep the mixed counts nearly uniform
at that size while spreading the exceptional frequencies of each
individual rank locus. No bound on the number of charts is part of
the original Erdős problem.
