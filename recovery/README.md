# Affine recovery in mixed sums forces large pure energy

**Juan Camilo Osorio Oviedo · 26 December 2026**

[Read the supplement](recovery.pdf) · [Main LaTeX file](recovery.tex) · [Reproduce the checks](check_recovery.py)

This note gives a separate partial result on [Erdős problem 1192](https://erdosproblemaday.com/problem/1192). It does not assume the common quadratic projection used in the [first manuscript](../paper.pdf).

## The result

Take $V=\mathbb F_q^a$, $U=\mathbb F_q^b$, $W=\mathbb F_q^{(r-1)a}$ and
$G=V\oplus U^r\oplus W$ with $r\ge3$. Each color $i$ uses a graph
with points $(x,y,z)$, where $y_i=u$ is free, $y_j=f_{ij}(x)$ for
$j\ne i$ and $z=g_i(x)+P_i(x)u$. The functions are arbitrary and
$P_i(x)$ acts linearly on $u$. One can keep any subset $C_i$ of this
graph. The pure energy $E_r(C_i)$ counts pairs of ordered $r$-tuples
in $C_i$ with equal sum.

In a mixed sum with one term per color, the target $(s,Y,z)$ fixes
the sum $s$ of the $x$ parameters. Knowing those parameters and $Y$
determines every free vector. Suppose a bounded list of affine maps of
$z$, chosen separately for each $(s,Y)$, recovers valid parameters
on a fixed positive fraction of all targets as $q$ grows. Then

$$
\max_i E_r(C_i) \gg q^{\nu_r}|G|,\qquad
\nu_3=1,\quad \nu_r=r-1\quad (r\ge4).
$$

The constants are uniform in $a,b$ and the characteristic for sufficiently
large $q$. Examples attain both exponents. The theorem also controls
forward affine agreement. Corollary 6 rules out a bounded list of these
digit rules on a positive fraction of the integers at the required
second-moment scale. Unrestricted representations may use other methods.

## Reading and reproducing the argument

| File | Main point |
| --- | --- |
| [agreement.tex](agreement.tex) | Extract affine coefficients with bounds independent of dimension |
| [patterns.tex](patterns.tex) | Place all vertices needed for local identities in the agreement set |
| [collisions.tex](collisions.tex) | Convert the signs and symmetries into lower bounds for pure energy |
| [digits.tex](digits.tex) | Handle arbitrary subsets of the graphs and all possible carries |
| [examples.tex](examples.tex) | Check sharpness, the low-energy comparison and the numerical table |

From this directory, build with TeX Live and run the finite checks with
Python 3.10 or newer.

~~~sh
latexmk -pdf recovery.tex
python3 check_recovery.py
~~~

[Expected output](EXPECTED.txt) records all test counts. The Python
program needs only the standard library. It checks third differences
including in $\mathbb F_4$, reconstructs the variables in the ternary
collisions, compares convolution with multiset counts, and checks a digit
example on proper subsets. These finite tests do not prove the asymptotic
bounds. The review history and limitations are in the [research record](../RESEARCH.md).

OpenAI Codex (GPT-6) developed the mathematics, text and code. Two AI
readers reviewed the argument. No human peer review or formal verification
is claimed.
