# Missing mixed sums from lines with algebraic directions

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Research note](directions.pdf) · [LaTeX source](directions.tex) · [Checks](run.py) · [Research record](../RESEARCH.md)

This partial result concerns one way to seek a low-energy additive basis
in [Erdős problem 1192](https://erdosproblemaday.com/problem/1192).
The first supplement imposes a condition on recovering a representation.
Here the image itself is bounded, subject to a geometric condition on
the directions and first coordinates.

## Theorems 1 and 6

In $G=\mathbb F_q\oplus\mathbb F_q^r\oplus\mathbb F_q^{r-1}$ take
$r\ge3$ families of $q$ lines each. In color $i$ their points have the form

$$
(x_i(a), f_i(a)+u e_i, g_i(a)+uP_i(a)).
$$

The variable $u$ runs over the field, $e_i$ is a coordinate vector, and
the offsets are arbitrary with $f_i(a)_i=0$. In each color at least
$\delta q$ distinct pairs $(x_i(a),P_i(a))$ must lie on an irreducible
curve of degree at most $D$. For sufficiently large characteristic and
field size as specified in the note, either

* one color has pure energy at least $(\delta/2)^{2r}q|G|$, or
* the sum with one point from each color misses at least a fraction
  $\delta^{2r}/(2^{r+4}r!D^r)$ of the group.

If the first coordinate varies and the slopes affinely span the full
slope space on each curve, the omission bound holds directly.

The integer version uses fixed extension degree, any common additive
change of digit coordinates and arbitrary shifts by color. It controls
the ordinary sumset by exhibiting exact equalities of the sums of the
digits before carrying. Corollary 8 applies to the intersections with
any integer set having a linear second-moment bound. The missing sets
for different patterns of colors may be different. The unrestricted
basis problem remains open.

## Reproduction

From this directory, with Python 3.10 or later, a C++17 compiler and TeX Live, run

~~~sh
python3 run.py
latexmk -pdf directions.tex
~~~

The checks use the Python standard library. The default compiler is
**g++**. The environment variable **CXX** can select another compatible
compiler. The program compiles in a temporary directory and compares all
output rows with the stored files.

| Program | Data | Check |
| --- | --- | --- |
| [mixed.cpp](mixed.cpp) | [138 rows](mixed.csv) | Enumerate every labelled input in the stated examples after grouping exponent assignments by symmetry |
| [check_geometry.py](check_geometry.py) | [6 rows](geometry.csv) | Reconstruct collision lines and compare each point with the direct mixed-sum table |
| [check_digits.py](check_digits.py) | [3 rows](digits.csv) | Separate vector, integer and exact digit collisions, and compute the rank of the joint directions |

The runner independently reconstructs the permutation orbits. The proof
does not extrapolate from the finite tables. For review, the main steps
are the [irreducibility argument](geometry.tex), [determinant variation](variation.tex),
[count of repeated inputs](count.tex) and [integer character argument](integer.tex).

OpenAI Codex (GPT-6) developed the mathematics, text and code. Two AI
readers checked the arguments. No human peer review or formal verification
is claimed.
