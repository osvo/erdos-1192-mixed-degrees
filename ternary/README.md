# Full ternary sums of polynomial families of lines

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Manuscript](ternary.pdf) · [LaTeX](ternary.tex) · [Experiments](run.py) · [Research record](../RESEARCH.md)

The [previous supplement](../joint/joint.pdf) treats independent middle
directions within a sum. Here a union is tested with **all** choices of
three summands, including repetitions. The conclusion concerns a restricted
class in [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).

## Results

In $G=\mathbb F_q\oplus\mathbb F_q^3\oplus\mathbb F_q^2$ a piece is a
translate of

$$
\{(t, f(t)+ub, g(t)+uP(t)) : t,u\in\mathbb F_q\}.
$$

Assume $b\ne0$, bounded degrees, independent linear and quadratic
coefficients of the quadratic slope $P$, and an affine twisted cubic
$(t,f(t)\bmod b)$ with independent quadratic and cubic terms. For a
covering union, pieces with proportional middle vectors must use the same
projected cubic up to translation. This allows arbitrarily many distinct
directions, with any linear dependencies among them.

For sufficiently large characteristic and field size, the minimum number
of pieces, size and third additive energy of a covering union have orders

$$
(\log q)^{1/3},\qquad q^2(\log q)^{1/3},\qquad q^6(\log q)^2 .
$$

A single piece has energy of order $q^6$. A covering union in this model
cannot retain that energy scale. Theorem 1 is the simultaneous omission
bound. Theorem 2 gives the three sharp orders. Corollary 8 bounds the
fraction of an integer basis forced outside a list of such digit pieces.

## Proof map

| Source | Main step |
| --- | --- |
| [Statement](statement.tex) | Precise rank-one compatibility assumption and scope |
| [Curve sections](sections.tex) | Double transitivity and the envelope of a hyperplane section |
| [Rank two](ranktwo.tex) | Label curve, parallel case and varying directions |
| [Pencils](pencils.tex) | Reduction to a quadratic and comparison of square classes |
| [Independence](independence.tex) | Separation between ranks and successive isolation of the permutation factors |
| [Count](count.tex) | Descent and effective estimates with a growing number of lists |
| [Applications](applications.tex) | Matching upper bound, intersections, energy and integer carries |
| [Examples](checks.tex) | An actual pencil and exact full-union enumerations |

The main input from the [third supplement](../joint/) is its Lemmas 2–6.
The [references](references.tex) link to a fixed version.

## Reproduction

In this directory, with Python 3.10 or later, a C++17 compiler and TeX Live, run

~~~sh
python3 run.py
latexmk -pdf ternary.tex
~~~

The runner uses the standard library, builds in a temporary directory and
checks every output row. The default compiler is **g++**. Set **CXX** for
another compatible compiler. No random sampling is used.

* [full.cpp](full.cpp) computes the entire ternary sum of three pieces
  in each of three examples. The [18 rows](full.csv) give the number
  covered by each rank separately, the number missed after ranks one
  and two, and the number missed after all ten color patterns. The rank
  counts may overlap.
* [pencil_search.py](pencil_search.py) reconstructs the linear equations
  used to find a pencil. Its five unknowns multiply, in order, the terms
  $xyv^3,C_5,v^5,-lC_4,-lv^4$ of Section 8. The right side cancels
  $svC_3$. Setting the fifth coefficient to $-1$ gives $(1,-1,1,-1,-1)$.
  The manuscript proves the resulting identity directly.
* [pencil.py](pencil.py) compares every target and its ordered
  representation count with the quadratic condition in Section 8.
  The [three rows](pencil.csv) separate regular targets from the
  exceptional loci.

All experiments use small fields below the theorem's characteristic
threshold. They serve as checks of identities and examples. OpenAI
Codex (GPT-6) developed the mathematics, manuscript and code. Two AI
reviewers examined the proof. No human peer review, formal verification
or external acceptance is claimed.
