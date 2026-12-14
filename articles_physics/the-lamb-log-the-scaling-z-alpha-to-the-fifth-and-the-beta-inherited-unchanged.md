# __The Lamb Log: $2\pi\alpha_u\log(m/\Delta E)$, the Scaling $(2\pi Z\alpha_u)^5$ and the Beta Inherited Unchanged__

----> <a href="../articles_physics_simplified/the-lamb-log-the-scaling-z-alpha-to-the-fifth-and-the-beta-inherited-unchanged_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.
## Introduction

**The question.** This is the *One-Loop Coefficient* slot of the non-relativistic corner, and its question is where
the Lamb shift's logarithm comes from. The previous article split the shift into three terms; this one asks why the
vertex term carries a large logarithm, what the logarithm's argument is, and what happens to the running charge's
coefficient when the reduction is made.

**The claim.** The Lamb shift scales as $(2\pi Z\alpha_u)^{5}m_e$ with a coefficient containing
$\ln(1/(2\pi\alpha_u)^{2})=9.84$, the logarithm of the electron mass over the atomic energy scale. The reduction inherits the
running charge's coefficient $b=\frac{2}{3\pi}\sum_fQ_f^{2}$ unchanged: it moves the logarithm's argument from
$m_e/\mu$ to $m_e/\Delta E$ and does not touch its slope.

**The answer.**

$$
\boxed{\;
\Delta E_{\mathrm{Lamb}}=C\,(2\pi Z\alpha_u)^{5}m_e\ln\frac{1}{(2\pi\alpha_u)^{2}},
\qquad
\ln\frac{1}{(2\pi\alpha_u)^{2}}=9.84,
\qquad
C\simeq0.042,
\qquad
\frac{\mathrm d(2\pi\alpha_u)}{\mathrm d\ln\mu}=b\,(2\pi\alpha_u)^{2},\ \ b=\frac{2}{3\pi}\sum_fQ_f^{2}
\;}
$$

**What this article is not.** It is not the three-term bookkeeping, which is the previous article's; it is not the
beta function's derivation, which belongs to the running article; and it is not the resummation of the logarithm,
which would be a different bookkeeping. It is the logarithm's origin, argument and coefficient.

**Standing.** The charge is $e$, the mass $m_e=1.6698\times10^{-17}$, and hydrogen has $Z=1$. The atomic energy scale is
$(2\pi Z\alpha_u)^{2}m_e=8.8880\times10^{-28}$, so the logarithm is $\ln(m_e/\Delta E)=\ln(1/(2\pi\alpha_u)^{2})=9.84$. The scale
$(2\pi Z\alpha_u)^{5}m_e$ is $1.3801\times10^{-34}$, and the observed $5.7011\times10^{-35}$ is $0.413$ of it.

## The One-Loop Coefficient

The logarithm is the trace of two scales in one diagram.

**The two scales.** The vertex diagram has a loop momentum that runs from the atomic scale to the electron mass. The
ultraviolet end is cut by the electron mass, because above it the electron is not a non-relativistic particle. The
infrared end is cut by the atomic scale, because below it the external electron's momentum is no longer small
compared with the loop momentum. The integral over the logarithm of the loop momentum therefore gives a large
logarithm of the ratio.

**The argument.** The ratio is $m_e/\Delta E$ with $\Delta E$ of order the atomic energy, and for hydrogen that is
$m_e/((2\pi\alpha_u)^{2}m_e)=1/(2\pi\alpha_u)^{2}$. The number is $9.84$, which is large: it is the largest logarithm in atomic
physics, and it is what makes the Lamb shift measurable while the fine structure is not a logarithm at all.

**The coefficient.** The one-loop calculation gives a rational number times $1/\pi$ in front of the logarithm. The
article quotes the combination that the measurement fixes, $C\simeq0.041$, and does not decompose it into its
rational part and its $1/\pi$: the decomposition is scheme-dependent at the level of the finite pieces, and the
product is not.

**The scaling.** The factor $(2\pi Z\alpha_u)^{5}$ is one power of $2\pi\alpha_u$ — the loop — times $(2\pi Z\alpha_u)^{4}$ — the
relativistic structure of the bound state. The $2\pi\alpha_u$ is the loop's; the $(2\pi Z\alpha_u)^{4}$ is the wavefunction's at
the origin, squared. The shift is therefore two orders in $2\pi\alpha_u$ below the fine structure, which is
$(2\pi Z\alpha_u)^{4}$, and one order in $2\pi\alpha_u$ below it times the logarithm.

**The two readings of the power.** For hydrogen, $Z=1$ and $(2\pi Z\alpha_u)^{5}=(2\pi\alpha_u)^{5}$; the same shift is often
written $2\pi\alpha_u(2\pi Z\alpha_u)^{4}m_e$, which coincides at $Z=1$. For a general nucleus the two bookkeepings differ by
one power of $Z$: $(2\pi Z\alpha_u)^{5}=Z^{5}(2\pi\alpha_u)^{5}$ against $2\pi\alpha_u(2\pi Z\alpha_u)^{4}=Z^{4}(2\pi\alpha_u)^{5}$. The article uses
$(2\pi Z\alpha_u)^{5}$ and states the coincidence, because the corpus's other hydrogen articles use the second form.

## The Regulator and the Subtraction

The logarithm's coefficient is the same one the running charge carries, and the reduction's only effect is on the
argument.

**The running charge.** The charge's beta function is $\beta(2\pi\alpha_u)=b(2\pi\alpha_u)^{2}$ with $b=\frac{2}{3\pi}\sum_fQ_f^{2}$,
so $\mathrm d(2\pi\alpha_u)/\mathrm d\ln\mu=b(2\pi\alpha_u)^{2}$. At the electron mass the number is
$\frac{2}{3\pi}(2\pi\alpha_u)^{2}=1.13\times10^{-5}$.

**The vertex's logarithm.** The vertex correction's ultraviolet logarithm is $2\alpha_u\ln(m_e/\mu)$, and its
coefficient is tied by the Ward identity to the wavefunction renormalisation, whose $\mu$-dependence is the same $b$
in the sense that the charge that appears in the vertex is the running charge. The statement is the standard one:
the coefficient of the leading logarithm in a one-loop vertex is the beta function's coefficient, up to the
normalisation that the logarithm's argument carries.

**What the reduction changes.** It changes the argument: the ultraviolet log of the relativistic theory is
$\ln(m_e/\mu)$ with $\mu$ the renormalisation scale, and the non-relativistic corner's log is $\ln(m_e/\Delta E)$ with
$\Delta E$ the atomic scale. It does not change the slope: differentiating either with respect to its own scale gives
the same coefficient.

**What the reduction does not change.** It does not change $b$, it does not change the number of species that
contribute, and it does not change the sign. The running is the same running; the corner has merely evaluated it
between two different scales.

**The check.** The measured $5.7011\times10^{-35}$ over the scale $1.3801\times10^{-34}$ is $0.413$, and $0.413/9.84=0.042$ is the
coefficient. If the logarithm were absent, the coefficient would have to be $0.413$, which is ten times larger
than any rational number times $1/\pi$ the calculation produces. The logarithm is therefore not a decoration: it is
the factor that makes the shift's coefficient small enough to be a one-loop effect.

## The Chain

The chain from the Lagrangian to the number has four links, and the logarithm enters at the second.

**The Lagrangian.** The fixed density, with the electron's mass and charge.

**The matching.** At $m_e$, the two-component theory's coefficients are fixed. The vertex's logarithm appears here
as the coefficient's $\ln(m_e/\mu)$.

**The bound state.** The Coulomb problem is solved with the coefficients, and the level shifts are the expectation
values of the Darwin and spin–orbit operators. The atomic scale $\Delta E$ enters as the scale of the wavefunction.

**The number.** The product of the coefficient and the expectation value gives the shift. The logarithm's argument is
the ratio of the matching scale to the atomic scale, and the chain's content is that this ratio is the only large
number in the problem.

**The chain's one subtlety.** If the logarithm is large, the leading-logarithm approximation is the first term of a
series in $2\pi\alpha_u\ln(1/(2\pi\alpha_u))$, and the series' terms are not very small: $2\pi\alpha_u\ln(1/(2\pi\alpha_u))=0.036$. The
next-to-leading logarithm is therefore a five per cent correction, which is the origin of the $9.1649\times10^{-37}$ remainder in
the three-term bookkeeping. The article states the series and does not resum it.

## The Applications

The logarithm is applied as the explanation of three facts.

**Why the Lamb shift is measurable.** A one-loop effect with a large logarithm is $10^{2}$ times larger than a
one-loop effect without one, which is why the Lamb shift is a $10^{-34}$ effect while a generic one-loop atomic
correction would be two orders of magnitude smaller.

**Why the fine structure is not.** The fine structure's $(2\pi Z\alpha_u)^{4}$ has no logarithm: the Dirac equation sums the
relativistic structure exactly, and the logarithm appears only when the loop's two scales are separated. That is why
the fine structure is a $5.3911\times10^{-34}$ effect and the Lamb shift a $5.3911\times10^{-35}$ effect, and why the ratio of the two is
$1/(2\pi\alpha_u\ln(1/(2\pi\alpha_u)))$.

**Why the proton radius matters.** The finite-size shift is proportional to $r_p^{2}$ and carries no logarithm, so
it competes with the Lamb shift's logarithm at the precision frontier. That competition is the proton-radius
problem's arithmetic.

**The one application the corner cannot make.** The resummation of the logarithms, which requires the
renormalisation-group improvement of the bound-state calculation. The corner computes the first logarithm and stops.

## The Effective Theory

**The two scales and the one ratio.** The loop's momenta run from the atomic scale $\Delta E$ up to the electron mass,
and the logarithm is the logarithm of that ratio. An effective theory below $m_e$ replaces the interval by a single
coefficient, and the coefficient's value is the logarithm, so the effective theory's content is the same logarithm
written as a matching condition.

**The inherited $\beta$.** The coefficient of the logarithm is the beta function's coefficient $b=2/(3\pi)$ for one
unit-charge species, and the effective theory does not recompute it: it inherits it from the matching at $m_e$. That
is the article's title's claim, and it is the reason the corner's numbers and the running charge's are the same
number seen at two scales.

**What the effective theory adds.** It separates the logarithm's two ends: the ultraviolet end is the matching, where
$2\pi\alpha_u$ is fixed at $m_e$, and the infrared end is the matrix element, where the atomic scale enters through the
wavefunction. Neither end alone produces the logarithm, and the separation is what makes the scaling $(2\pi Z\alpha_u)^{5}$
visible.

**What it does not add.** It adds no new coefficient, no new counterterm and no new scale. The logarithm that the
corner computes and the logarithm the effective theory matches are the same logarithm, and the equality is a check
rather than a coincidence.

**The theory's boundary.** Below the atomic scale the effective theory is a theory of the Coulomb field and the
nucleus, with the electron's loops frozen into coefficients. Its accuracy is set by the next omitted scale, which is
the atomic scale itself, and its expansion parameter is $2\pi\alpha_u$, not $v$.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to a sliding regulator.** If the cutoff is allowed to slide, the logarithm becomes a running
coupling evaluated at the atomic scale, and the answer is the same by the renormalisation group. The deformation is
the standard derivation and it makes the inherited $\beta$ explicit, which is why the article states the result in
both languages.

**The deformation to a different bound state.** Replacing hydrogen by a hydrogen-like ion multiplies $\Delta E$ by
$Z^{2}$ and the logarithm by $\ln(1/(2\pi Z\alpha_u))$, so the scaling becomes $(2\pi Z\alpha_u)^{5}$ with the $Z$'s counted
separately. The deformation tests the scaling and not the coefficient, and the two tests are independent.

**The branch not taken.** One could sum the leading logarithms to all orders, $2\pi\alpha_u\ln(1/(2\pi\alpha_u))$ becoming
$1/(1-b2\pi\alpha_u\ln)$, and the sum is the running coupling's. The branch is legitimate and it lies outside the
corner's order-by-order bookkeeping, which is why the article stops at one logarithm and says so.

**The neighbouring corner.** Corner 1 has the same logarithm with the opposite sign of interest: there the logarithm's
argument is the ratio of the measurement scale to the electron mass, and its growth with energy is the direction the
first article computes. The two corners share the coefficient $b$ and differ in which end of the logarithm they call
the measurement.

**The number of powers, counted twice.** $(2\pi Z\alpha_u)^{5}$ counts one power of $2\pi\alpha_u$ for the loop's vertex and four for
the Coulomb wavefunction's normalisation, $|\tilde{Ξ}(0)|^{2}\propto(2\pi Z\alpha_u)^{3}$ and one more for the electric field or
the energy's scale. The count is a bookkeeping device and it agrees with the direct reading of the diagrams, which is
the reason the scaling is quoted as a power of $2\pi Z\alpha_u$ and not as a power of $2\pi\alpha_u$ alone.

**The logarithm's argument, stated for hydrogen.** $m_e/\Delta E$ with $\Delta E$ of order the $2S$ binding,
$4.4440\times10^{-28}$, gives $\ln(1.6698\times10^{-17}/4.4440\times10^{-28})=\ln(3.76\times10^{4})=10.5$, and the logarithm of
$1/(2\pi\alpha_u)^{2}=9.84$ is the same number written with the binding's $(2\pi\alpha_u)^{2}$ explicit. The two forms differ by the
constant the binding's numerical coefficient carries, and the coefficient absorbs the difference.

**The coefficient's size.** $2\alpha_u$ times $10.5$ is $7.8\times10^{-3}$, and the measured fraction of the natural
scale is $0.413$; the remainder is the non-logarithmic part of the same diagrams. The comparison is the article's
check, and it is the reason the logarithm is called large: without it the effect would be $2\alpha_u$ alone, smaller
than the measurement's precision by an order of magnitude.

## Checks

1. The scaling. $(2\pi Z\alpha_u)^{5}m_e=1.3801\times10^{-34}$.
2. The logarithm. $\ln(1/(2\pi\alpha_u)^{2})=9.84$.
3. The atomic scale. $(2\pi Z\alpha_u)^{2}m_e=8.8880\times10^{-28}$.
4. The coefficient. $C=5.7011\times10^{-35}/1.3801\times10^{-34}/9.84=0.042$.
5. The observed fraction. $5.7011/13.801=0.413$.
6. The beta coefficient. $b=2/(3\pi)=0.212$ for one species.
7. The beta at $m_e$. $b(2\pi\alpha_u)^{2}=1.13\times10^{-5}$.
8. The vertex's ultraviolet log. $2\alpha_u\ln(m_e/\mu)$.
9. The reduction's change. The argument, not the slope.
10. The hydrogen coincidence. $(2\pi Z\alpha_u)^{5}=(2\pi\alpha_u)^{5}$ at $Z=1$.
11. The general-$Z$ difference. $Z^{5}$ against $Z^{4}$, one power.
12. The series' parameter. $2\pi\alpha_u\ln(1/(2\pi\alpha_u))=0.036$.
13. The remainder's origin. The next-to-leading logarithm, $9.1649\times10^{-37}$, against $2\pi\alpha_u\ln(1/(2\pi\alpha_u))=0.036$.
14. The fine structure's absence of a log. Its ratio to the Lamb is $1/(2\pi\alpha_u\ln(1/(2\pi\alpha_u)))$.
15. The finite-size competitor. $r_p^{2}$ with no logarithm.

## Summary

The Lamb shift's logarithm is $\ln(m_e/\Delta E)=\ln(1/(2\pi\alpha_u)^{2})=9.84$, its scale is $(2\pi Z\alpha_u)^{5}m_e=1.3801\times10^{-34}$,
and its coefficient is $0.042$. The running charge's coefficient $b=\frac{2}{3\pi}\sum Q^{2}$ is inherited unchanged:
the reduction moves the logarithm's argument and not its slope.

| quantity | value |
|---|---|
| scaling | $(2\pi Z\alpha_u)^{5}m_e$ |
| logarithm | $\ln(1/(2\pi\alpha_u)^{2})=9.84$ |
| scale | $1.3801\times10^{-34}$ |
| coefficient | $0.042$ |
| observed fraction | $0.413$ |
| beta coefficient | $b=\frac{2}{3\pi}\sum Q^{2}$ |
| series parameter | $2\pi\alpha_u\ln(1/(2\pi\alpha_u))=0.036$ |

The logarithm is what makes a one-loop effect measurable; its size is what makes the next-to-leading logarithm a
five per cent correction; and its coefficient is the beta function's, inherited without change.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Delta E$ | the atomic energy scale, $(2\pi Z\alpha_u)^{2}m_e$ |
| $\ln(1/(2\pi\alpha_u)^{2})$ | $9.84$ |
| $C$ | the coefficient, $0.042$ |
| $b$ | $\frac{2}{3\pi}\sum_fQ_f^{2}$ |
| $\beta(2\pi\alpha_u)$ | $b(2\pi\alpha_u)^{2}$ |
| $\mu$ | the renormalisation scale |

## Further Reading

- [The Lamb Shift in Three Terms](the-lamb-shift-in-three-terms-uehling-minus-three-point-six-four-eight-seven-times-ten-to-the-minus-thirty-six-vertex-plus-one-point-three-seven-four-four-times-ten-to-the-minus-thirty-four-and-the-sign-of-the-total.html). The bookkeeping this logarithm decides.
- [The Running of the Charge](the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html). The beta coefficient in full.
- [The One-Loop Coefficient](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The vertex's logarithm.
- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html). The Ward identity that ties the coefficient.
- [The Proton Radius](the-proton-radius-a-length-the-corner-cannot-supply-and-the-precision-it-caps.html). The logarithm's competitor.
- [Three Orders of One Expansion](three-orders-of-one-expansion-darwin-spin-orbit-and-the-magnetic-moment.html). The orders the logarithm sits above.
