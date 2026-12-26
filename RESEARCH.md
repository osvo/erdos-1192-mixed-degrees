# Research record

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

## Next mathematical step

A proof against arbitrary order-three bases would need an additional reason
why low energy and coverage force concentration in a family susceptible to
an omission theorem. No such implication is proved. In the other direction,
one can look for finite near-coverings of small third energy outside the common
quadratic projection model, then check the error allowed in the integer
transfer. The immediate review targets for this manuscript are the disc
count in Lemma 3, the valuation argument in Lemma 5 and the compatibility
of the successive permutations in Proposition 7.

For the second model, the unresolved step is to control the image of
$R_Y$ with no assumption on the inverse. The comparison examples in
Section 6 have the desired energy bound. A specific next test is to vary
their power assignments and measure the omitted fraction of mixed sums.
Large nonlinear images would be consistent with the recovery theorem.
