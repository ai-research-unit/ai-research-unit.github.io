# __Matching Is One Computation Read Twice: Why the Tower Adds No Parameter__

----> <a href="../articles_physics_simplified/matching-is-one-computation-read-twice-why-the-tower-adds-no-parameter_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *The Chain* sub-slot of the cut. The tower adds one operator at dimension five and
fifty-nine at dimension six. Does it add parameters with them?

**The claim.** Each coefficient of the tower is a function of the nineteen evaluated at the matching scale, so the
count is nineteen at dimension four and nineteen at every order above it. That is the difference between a corner
and a case in one line: a case deletes a row and moves the count, while a corner adds terms whose coefficients are
already determined.

**The answer.**

$$
\boxed{\;
\#\{\text{parameters}\}=19\ \text{at dim }4,\ \text{at dim }6,\ \text{at every order};
\qquad
c_i=c_i(p_1,\dots,p_{19};\Lambda)
\;}
$$

**What this article is not.** It is not a matching computation; the corpus performs those in the integrating-out
articles. It is not a claim that the coefficients are easy to compute; they are hard and determined. It is not a
claim that $\Lambda$ is a parameter of the display; it is the cut's scale, not a nineteenth-plus-one.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The tower's
counts are one at dimension five and fifty-nine at dimension six. The matching scale is $\Lambda$; the coefficients
are functions of the nineteen and of $\Lambda$.

## Two Computations or One

Matching looks like two computations: one in the full theory, one in the effective theory. It is one.

**The full theory.** Compute an amplitude — a Green's function, a cross section, a decay rate — in the theory above
the threshold, to some order in the couplings and in $E/\Lambda$.

**The effective theory.** Compute the same amplitude in the theory below the threshold, as a sum over local
operators with coefficients.

**The matching.** Choose the coefficients so the two amplitudes agree at the threshold, order by order in
$E/\Lambda$. The coefficients are the difference between the two computations.

**Why it is one computation.** The two amplitudes are the same physical object evaluated in two descriptions. The
matching is the statement that they agree; it is not a second physical input.

## The Coefficients Are Functions

The tower's coefficients are not free numbers. Each is a function of the nineteen.

**The form.** $c_i=c_i(p_1,\dots,p_{19};\Lambda)$. The parameters are the nineteen of the density; the scale is the
matching scale; the function is fixed by the matching.

**The dimension-five example.** The Weinberg coefficient is $c_5\sim y_\nu^{2}/\Lambda$ in a seesaw, or
$1/\Lambda$ with the coupling absorbed. In either form it is built from the density's couplings and the scale.

**The dimension-six example.** The four-fermion coefficient that produces the Fermi constant is
$c_6\sim g^{2}/m_W^{2}$. It is a function of $g$ and $m_W$, both of which are among the nineteen.

**The general statement.** Every coefficient of the tower is a function of the nineteen and of $\Lambda$. None is an
independent input.

## The Count at Every Order

The parameter count is the article's one-line result.

| order | operators | parameters | independent inputs |
|---|---|---|---|
| dimension $4$ | $49$ | $19$ | $19$ |
| dimension $5$ | $1$ | $19$ | $19$ |
| dimension $6$ | $59$ | $19$ | $19$ |
| dimension $8$ | more | $19$ | $19$ |

**The reading.** The middle column is the number of parameters of the density. The right column is the number of
independent inputs. They are the same at every order, because the coefficients are functions.

**The caveat.** The count assumes the matching is exact and no new symmetry appears. If the matching introduces a
new coupling — a threshold correction with a new interaction — the count would move. In the corpus's matching the
count does not move.

**What does move.** $\Lambda$ is a new symbol, but it is not a parameter of the display. It sets the size of the
coefficients, and it is the cut's own scale.

## What the Matching Computes: One Example

The W-exchange is the corpus's clearest matching, and it shows the coefficients falling out of one expansion.

**The full amplitude.** At low momentum the $W$ propagator is $1/(q^{2}-m_W^{2})$, and the exchange amplitude is
$g^{2}/(q^{2}-m_W^{2})$.

**The expansion.** For $q^{2}\ll m_W^{2}$,

$$
\frac{g^{2}}{q^{2}-m_W^{2}}=-\frac{g^{2}}{m_W^{2}}-\frac{g^{2}q^{2}}{m_W^{4}}-\cdots
$$

**The first term.** The constant term is the dimension-six Fermi coefficient, $G_F/\sqrt2=g^{2}/(8m_W^{2})$. With
$g=0.65$ and $m_W=80.4$ GeV, it gives $G_F=1.166\times10^{-5}$ GeV$^{-2}$.

**The second term.** The $q^{2}/m_W^{4}$ term is a dimension-eight coefficient. It is not an independent number; it
is the same $g$ and $m_W$ in the next term of the same expansion.

**The lesson.** One computation — the expansion of one propagator — produces every coefficient of the tower. That is
what "read twice" means: the full amplitude and the tower are the same function written two ways.

**In practice.** The statement that the fifty-nine coefficients are determined is a statement about the theory, not about present
knowledge, and the difference should be stated.

**What is determined.** Each coefficient is a function of the nineteen and of $\Lambda$. In principle, measuring the
nineteen fixes all fifty-nine.

**What is measured.** In practice only a handful of dimension-six coefficients are measured: the four-fermion
coefficients of the weak interactions, some dipole moments, and the parameters of the Higgs couplings. The rest are
determined and untested.

**Why the difference matters.** A determined coefficient can still be unknown in practice. The article's claim is
about the counting, not about the measurements.

**The flavour complication.** With three generations the fifty-nine become hundreds, and most are functions of the
same nineteen plus the mixing parameters. The counting statement survives; the bookkeeping grows.

**The honest summary.** Nineteen inputs at every order, fifty-nine functions at dimension six, a handful measured. The
count is exact; the knowledge is partial.

## Corner Versus Case

The distinction is one line, and the article should state it as plainly as the corpus does.

**A case.** Set a parameter to a special value — a Yukawa to zero, a mass to infinity. A row is deleted, the count
moves from nineteen to eighteen, and the theory is a different theory. That is a case.

**A corner.** Take a limit in a parameter or a scale — $m\to0$, $E/\Lambda\to0$. No row is deleted, the count stays
at nineteen, and the added terms have determined coefficients. That is a corner.

**The tower's status.** The tower is a corner: adding dimension-six operators adds terms, not parameters. The
display's nineteen are the inputs at every order.

**Why the distinction matters.** A case changes the theory's content; a corner changes the theory's description. The
tower is a change of description, and the count says so.

## The Refusal

The corner refuses three identifications.

**It refuses "each operator is a parameter".** An operator with a determined coefficient is not a parameter. The
fifty-nine are functions, not inputs.

**It refuses "the tower adds nineteen-plus-one".** $\Lambda$ is the cut's scale, not a twentieth parameter. It sets
the coefficients' size and is not fitted.

**It refuses "matching is a second theory".** Matching is one computation read in two descriptions. The two
amplitudes are the same object.

**What remains.** Nineteen parameters at dimension four and nineteen at every order, with coefficients that are
functions of the nineteen and of $\Lambda$. That is the tower's accounting.

## What This Article Adds

The corpus performs matchings in the integrating-out articles and counts the nineteen in the content article. What
is not already there is the one-line statement that the count is nineteen at every order because each coefficient is
a function of the nineteen, and the resulting distinction between a corner, which adds determined terms, and a case,
which deletes a row and moves the count. The one thing this article adds is that accounting and that distinction.

## Notation

| symbol | meaning |
|---|---|
| $c_i$ | the coefficient of the $i$-th tower operator |
| $p_1,\dots,p_{19}$ | the density's parameters |
| $\Lambda$ | the matching scale |
| $E$ | the external energy |

## Further Reading

- [Fifty-Nine and One: What the Cut Removes and What It Cannot Bound](../articles_physics/fifty-nine-and-one-what-the-cut-removes-and-what-it-cannot-bound.html). The operators whose coefficients this article counts.
- [Integrating Out, Matching, and the Dictionary From One Member of the Family to Another](../articles_physics/integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html). The matching computation itself.
- [Fermi's Constant: The Dimension-Six Coefficient That Became a Parameter](../articles_physics/fermi-s-constant-the-dimension-six-coefficient-that-became-a-parameter.html). The one coefficient that looks like a parameter.
- [The Standard Model Content: Quantum Numbers and the Nineteen Parameters](../articles_physics/the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html). The nineteen the coefficients are functions of.
