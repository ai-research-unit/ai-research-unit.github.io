# __The Corner's Error Bar Is Its Best Measurement: $a_e=\alpha/2\pi$ at $99.85\%$__

----> <a href="../articles_physics_simplified/the-corner-s-error-bar-is-its-best-measurement-a-e-equals-alpha-over-two-pi_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *The One-Loop Coefficient* sub-slot of the classical limit, corner 1. At the corner the
loop is deleted, so a quantity that vanishes at tree level vanishes entirely, and the first neglected term is the
whole of the observable. The anomalous magnetic moment of the electron is such a quantity. What does the corner's
error bar mean when the error bar is the measurement, and how much of the answer does one loop supply?

**The claim.** The first neglected term of the loop corner for a charged lepton is
$a_e=\alpha/2\pi=1.1614\times10^{-3}$, against a measured $1.159652\times10^{-3}$. The measured value is $99.85\%$ of
the one-loop term: one loop overshoots by $0.15\%$, and the two-loop term is almost exactly the overshoot. The
remainder is known to a relative $10^{-7}$ or better, so the corner whose discarded piece no row of the density can
show has the most precisely measured discarded piece in physics.

**The answer.**

$$
\boxed{\;
a_e=\frac{\alpha}{2\pi}=1.1614\times10^{-3},
\qquad
a_e^{\mathrm{meas}}=1.159652\times10^{-3},
\qquad
\frac{a_e^{\mathrm{meas}}}{\alpha/2\pi}=0.9985,
\qquad
a_e^{\mathrm{meas}}-\frac{\alpha}{2\pi}=-1.76\times10^{-6}
\;}
$$

**What this article is not.** It is not a calculation of the anomaly beyond one loop, and it does not derive the
two-loop coefficient. It is not a claim that the one-loop term is exact; it is $0.15\%$ too large, and the article
says by how much and why. It is not the electrodynamic article on the one-loop coefficient, which computes the vertex
and the vacuum polarisation; this article reads the corner's budget off the answer.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The relevant
parameter is $\alpha(0)=0.00729735257$, so $\alpha/\pi=2.3228\times10^{-3}$ and $\alpha/2\pi=1.1614\times10^{-3}$.
The measured value is the CODATA electron anomaly, $1.159652\times10^{-3}$. The corner deletes the loop and no row;
the anomaly is a loop-induced piece, which
[the loop-induced-pieces article](../articles_physics/the-loop-induced-pieces-the-tree-level-census-omits.html)
places outside the forty-nine.

## The Corner Whose Remainder Is the Answer

The anomalous moment is the one observable for which the corner's discarded piece is the entire signal.

**At the corner.** At $\varepsilon_{\mathrm{cls}}=0$ the electron's gyromagnetic ratio is $g=2$ and the anomaly
$a_e=(g-2)/2$ is zero. The tree-level density prints $g=2$ because the Dirac equation prints it; no row of the
forty-nine carries a Pauli term. The corner is therefore not approximately right about $a_e$; it is exactly zero,
and the whole measured number is the first term beyond it.

**The first term.** One loop corrects the vertex, and the correction is the Pauli form factor at zero momentum. The
result is the oldest finite number in quantum field theory,

$$
a_e^{(1)}=\frac{\alpha}{2\pi}=1.1614\times10^{-3}.
$$

Nothing in the density's row list is corrected to get it. The loop is a correction to a vertex the rows do carry, and
the anomalous moment is the finite part that the counterterms do not remove.

**Why this is the corner's error bar.** For most observables the corner's remainder is a small correction on top of
a tree value. Here the tree value is zero, so the remainder is $100\%$ of the answer. The corner's error bar and the
observable coincide, which is why the article's title calls the error bar the measurement: the thing the corner
throws away is the thing the experiment measures.

**The precise sense of "best".** The measurement is precise to about $10^{-12}$ relative. The one-loop term is known
to the precision of $\alpha$, which is $1.3\times10^{-10}$ relative. The comparison of the two is therefore a
comparison at the tenth decimal place, and the deficit from one loop, $1.5\times10^{-3}$ relative, is measured with
seven digits to spare.

## The Number and the Series

The series is a power series in $\alpha/\pi$, and the first four terms are known in closed form.

**The expansion.** With $t=\alpha/\pi=2.3228\times10^{-3}$,

$$
a_e=\frac{t}{2}-0.328478965\,t^{2}+1.181241456\,t^{3}-1.9144\,t^{4}+7.79\,t^{5}+\cdots
$$

The coefficients are the computed ones: the one-, two-, three-, four- and five-loop results, with the five-loop
coefficient the most recent and the least precisely known. The series is not asymptotic in any practical sense
here, because $t$ is small and the coefficients grow slowly.

**The terms.** The table prints each term and the running total.

| order | coefficient | value | running total | share of measured |
|---|---|---|---|---|
| one loop | $1/2$ | $1.16141\times10^{-3}$ | $1.16141\times10^{-3}$ | $1.00152$ |
| two loop | $-0.328479$ | $-1.7724\times10^{-6}$ | $1.15964\times10^{-3}$ | $0.99999$ |
| three loop | $1.181241$ | $1.480\times10^{-8}$ | $1.159652\times10^{-3}$ | $1.00000$ |
| four loop | $-1.9144$ | $-5.57\times10^{-11}$ | $1.159652\times10^{-3}$ | $1.00000$ |

The second row is the whole story: the two-loop term is $-1.77\times10^{-6}$, and the deficit of the one-loop term
is $+1.76\times10^{-6}$. The agreement is not a coincidence of arithmetic; it is the statement that the series is
converging at the rate $t$ predicts.

**Why the overshoot has a sign.** The one-loop term is positive and the two-loop term is negative, so one loop is
too large. The alternation is not universal, but for this observable the first two coefficients have opposite signs,
and the magnitude of the second is $0.657$ times the first in units of $t$. That ratio is what makes the one-loop
term $100.15\%$ of the measurement, with the measurement $99.85\%$ of the term, rather than $99.99\%$.

**The remainder's remainder.** After four loops the truncation is below $10^{-13}$, which is smaller than the
measurement's uncertainty. The series has therefore been computed past the experimental precision, and the
comparison is limited by $\alpha$ and by the measurement, not by the number of loops retained.

**Why the series converges here.** The coefficients grow by a factor of about four per order, and $t$ is
$2.3\times10^{-3}$, so the ratio of consecutive terms is near $10^{-2}$. The smallest term would be reached only
around order $1/(4t)\approx100$, which is far beyond any computation. The series is therefore not asymptotic in any
practical sense for this observable: the first four terms are already below the measurement's precision, and there is
no optimal truncation to choose. That is the opposite of the strong sector's situation, where $\alpha_s/\pi$ is
$3.75\times10^{-2}$ and the coefficients grow, so the series is asymptotic and its smallest term sits at order ten or
so. The same corner, two sectors, two completely different series.


## Why No Row Shows It

The anomaly is real, finite and measured, and the display has no row for it.

**The operator is dimension five.** The Pauli term $\bar{\tilde{Ξ}}S^{\mu\nu}\tilde{Ξ} F_{\mu\nu}$ has dimension five. The
census stops at four, so the term is not in the eight lines. The loop produces it with a coefficient proportional to
$\alpha/2\pi$, and the coefficient is a function of the parameters, not a new parameter. This is the distinction
[the census-rule article](../articles_physics/the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field.html)
draws between a row and a loop-induced piece.

**What the corner deletes, precisely.** It deletes the loop, not the row. The row for the electron's coupling to the
photon is present at tree level, and it carries $g=2$ implicitly. The loop corrects that row's magnetic structure and
produces the dimension-five piece. So the corner's discarded object is a correction, and the correction is the
anomaly.

**Why the density cannot print the number.** To print $a_e$ the density would need the loop, and the loop is what
the corner sent to zero. The number is therefore a property of the *correction* and not of the content. That is why
[the one-loop coefficient article](../articles_physics/what-the-one-loop-coefficient-is-for-in-electrodynamics.html)
has to compute it and why no scan of the forty-nine rows can find it.

**The counterfactual.** A reader who wants the corner to be exact about $a_e$ must set $\alpha=0$. Then $a_e=0$ and
the prediction is exact and empty. The corner is exact about a world with no charge, and the measured anomaly is the
price of the charge the display carries.

**Why the coefficient is a pure number.** The vertex correction is finite after the charge is renormalised. The
divergence sits in the same form factor as the charge and is absorbed by $e$; the magnetic form factor at zero
momentum is untouched by it, because the Pauli term is not the term the charge counterterm multiplies. Gauge
invariance, in the form of the Ward identity, ties the divergent part to the charge and leaves the magnetic part
finite. The coefficient $\tfrac12$ is therefore a number with no scale in it and no subtraction ambiguity: it is the
same in every renormalisation scheme, which is why it can be compared with a measurement without a scheme label.

**The one number the corner cannot move.** At $\alpha\to0$ the anomaly vanishes, and at $\alpha$ finite the first
term is fixed. There is no corner in which $a_e$ takes any value between zero and $1.16\times10^{-3}$: the function is
a series in one variable, and the corner is its endpoint. That is why the measurement is described as a test of the
corner rather than of a parameter: the parameter is fixed, the series is fixed, and the only freedom is how many terms
are kept.


## What the Precision Measures

The comparison of $1.1614\times10^{-3}$ with $1.159652\times10^{-3}$ is a measurement of the corner's remainder, not
of the corner.

**The deficit as a measurement.** The difference is $1.76\times10^{-6}$, and its relative uncertainty is about
$10^{-7}$. That makes the deficit one of the most precisely known small numbers in physics: a $0.15\%$ effect
measured to one part in ten million. The corner's discarded piece is therefore not merely present; it is resolved.

**What the resolution tests.** It tests the two-loop coefficient, not the one-loop one. The one-loop term is fixed by
$\alpha$ and the Dirac equation; the two-loop term is a genuine calculation with a nontrivial coefficient. The
agreement of the series with the measurement at the $10^{-10}$ level is a test of the loop expansion's first two
orders, and it passes.

**What it does not test.** It does not test the strong sector, because the electron's anomaly has no coloured loop at
this precision; the hadronic contribution is smaller than the current uncertainty and is quoted separately. It does
not test the weak sector either, for the same reason. The corner's two remainders are not both exercised here: this
is the electromagnetic remainder alone.

**The lesson for a mixed budget.** The electron anomaly is the one place where the electromagnetic remainder can be
read without the strong one. That is why it is the best measurement of a loop remainder, and why
[the two-couplings article](../articles_physics/two-couplings-one-corner-alpha-s-over-pi-sets-every-mixed-budget.html)
has to use a different process to make its point.

**The hadronic piece at the current precision.** The electron's anomaly also receives a hadronic contribution of
about $1.7\times10^{-12}$ absolute, or $1.5\times10^{-9}$ relative. That is six orders below the two-loop term, but it
is now larger than the measurement's uncertainty, so it has to be included. It is computed from electron–positron
data through a dispersion relation, and its own uncertainty of a few per cent is one of the limiting theory errors on
$a_e$. The statement "the electron anomaly is purely electromagnetic" is therefore true of the loop structure at one
and two loops and false at the current precision: the strong sector enters at three loops, through a photon that
fluctuates into hadrons.


## The Refusal

The corner refuses the number, and the refusal has a precise shape.

**It refuses a tree-level anomaly.** There is no $g-2$ at the corner. Any calculation that stays at $\varepsilon_{\mathrm{cls}}=0$ gives
zero and is exactly right about a quantity that is not zero in nature.

**It refuses a density-level explanation.** No rearrangement of the forty-nine rows produces $\alpha/2\pi$. The
number is a property of the loop integral, and the loop integral is not a row.

**It refuses the claim that the remainder is unknown.** The opposite is true: the remainder is the best-known part
of the answer. This is the corner's paradox, and it is the article's one sentence: the piece the corner discards is
the piece the experiment measures most precisely.

**What remains.** The corner is still the right starting point. It gives $g=2$, it gives the Dirac equation, and it
gives the vertex the loop corrects. The anomaly is what the next order adds, and the next order is computable
because the corner left a renormalisable theory behind.

## What This Article Adds

The corpus prints $a_e=\alpha/2\pi$ in the electrodynamic articles and in
[the four-coefficients article](../articles_physics/four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term.html),
and it prints the two-loop term in the one-loop-coefficient article. What is not already there is the percentage
decomposition: the measured value is $99.85\%$ of the one-loop term, the deficit is $1.76\times10^{-6}$, and that
deficit is the two-loop term to three digits. The one thing this article adds is the statement that the corner's
error bar, read as a fraction of the one-loop term, is $0.15\%$ and is measured to one part in ten million.

## Notation

| symbol | meaning |
|---|---|
| $a_e$ | the electron's anomalous moment, $(g-2)/2$ |
| $t$ | the loop weight $\alpha/\pi=2.3228\times10^{-3}$ |
| $a_e^{(1)}$ | the one-loop term $\alpha/2\pi=1.1614\times10^{-3}$ |
| $a_e^{\mathrm{meas}}$ | the measured anomaly, $1.159652\times10^{-3}$ |
| $c_n$ | the $n$-loop coefficient in the expansion in $t$ |

## Further Reading

- [What the One-Loop Coefficient Is For in Electrodynamics](../articles_physics/what-the-one-loop-coefficient-is-for-in-electrodynamics.html). The computation this article reads.
- [Four Coefficients at the Electron Mass: $c_F$, $c_D$, $c_S$ and the Contact Term](../articles_physics/four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term.html). Where $c_F-1$ is the anomaly.
- [The Loop-Induced Pieces the Tree-Level Census Omits](../articles_physics/the-loop-induced-pieces-the-tree-level-census-omits.html). Why the Pauli term is not a row.
- [The Census Rule: Dimension Four, Residual Invariance and One Canonical Term Per Field](../articles_physics/the-census-rule-dimension-four-residual-invariance-and-one-canonical-term-per-field.html). The cut that excludes dimension five.
