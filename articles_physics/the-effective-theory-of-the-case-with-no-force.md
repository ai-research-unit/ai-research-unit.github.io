# __The Effective Theory of the Case With No Force: The Legendre Transform and the Yukawa Determinant__

----> <a href="../articles_physics_simplified/the-effective-theory-of-the-case-with-no-force_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The chain leaves one integral with a determinant in it. What is the effective action of that integral, and which term of the parent's does the value delete?

**The answer.**

$$
\boxed{\;\Gamma[\Xi]=\int\mathcal L_{\Xi}+\frac{1}{64\pi^{2}}\Bigl(9\lambda_{1}^{2}-\tfrac14 y^{4}\Bigr)\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}+\dots,\qquad\text{the gauge term absent.}\;}
$$

**Two statements.** The deletion is clean: the gauge contribution to the one-loop potential was a separate term whose coefficient is the coupling, so at the value it is not small but gone, and the scalar and fermion terms stand unchanged. And the survival is significant: the sign flip at $y=2.449\sqrt{\lambda_{1}}$ is a statement about the Yukawa, so it survives the value untouched, and with the gauge term's negative pull removed the flip's position is the case's own.

**The scope.** Above $M_{\mathrm{VR}}$, at $g_{4}=0$, 1PI, in the derivative expansion. The parent's construction is [the scalar-matrix potential article](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html)'s; this article states the case's instance and the one deletion.

**Position.** The effective-theory stage of *Biquaternion Universe Particle Primordial Model Force-Free*, after the coefficient. It closes the quantum half of the category, and the two articles that follow it are the identity shelf and the fluid.

## The 1PI Set and Its Normalisation

**What is transformed.** The generating functional of connected correlators, Legendre-transformed in the scalar source, gives the 1PI effective action $\Gamma[\Xi]$. The fermions have been integrated out exactly and are in $\Gamma$ as the determinant; the connections have been integrated out to a constant and are not in $\Gamma$ at all.

**The normalisation.** The trace's factor is $\operatorname{tr}\mathbb{1}=4$ for the matrix indices, and the sixteen real components count as sixteen real scalars in the loop measure. This is the factor the parent's article warns about: a reader who uses eight complex components or forgets the trace's four gets a coefficient wrong by a factor of three or four, and the article's number $0.0570\lambda_{1}^{2}$ is the check.

**What the normalisation is not.** It is not a convention that can be chosen freely: it is fixed by the content, and the content is the parent's. The case changes no component count, so the normalisation is unchanged.

## The One-Loop Potential, Term by Term

| sector | contribution | coefficient | at the value |
| --- | --- | --- | --- |
| the sixteen scalars | $+9\lambda_{1}^{2}\rho^{4}\ln(\rho^{2}/\mu^{2})/16\pi^{2}$ | $+0.0570\lambda_{1}^{2}$ | present |
| the four Dirac fermions | $-\tfrac14 y^{4}\rho^{4}\ln(\rho^{2}/\mu^{2})/16\pi^{2}$ | $-\tfrac{1}{64\pi^{2}}y^{4}$ | present |
| the fifteen connections | negative, of order $g_{4}^{4}$ | $\propto g_{4}^{4}$ | absent |

**The gauge term is absent for the right reason.** Its coefficient is a quartic in the coupling times a group factor, and at $g_{4}=0$ it is zero. This is not "the gauge loop is small"; there is no gauge loop in $\Gamma$, because the gauge Gaussian was a constant and contributed nothing field-dependent to begin with. The two statements agree, and the agreement is a consistency check the article states rather than exploits.

**The two surviving terms are the parent's.** $0.0570\lambda_{1}^{2}$ is the exactly diagonalised Hessian of the sixteen-component matrix on the identity background — fifteen traceless modes and one trace, all at $\tfrac32\lambda_{1}\rho^{2}$ when the second quartic vanishes. The fermion term's coefficient is the one the eight Weyl fields produce as four Dirac fields.

**The combination.** $\mathcal C=\tfrac{1}{16\pi^{2}}\bigl(9\lambda_{1}^{2}-\tfrac14y^{4}\bigr)$. It is positive for $y^{4}<36\lambda_{1}^{2}$, and the threshold $y=2.449\sqrt{\lambda_{1}}$ is the sign flip's position.

## The Hessian Behind $0.0570$

**The general coefficient.** For the sixteen-component matrix on the two-quartic slice — $\mu_{s}=\lambda_{3}=\lambda_{4}=0$, which is what makes the identity background stationary — the exactly diagonalised Hessian at $\lambda_{2}\ne0$ gives

$$
\mathcal C=\frac{1}{64\pi^{2}}\Bigl[15\bigl(\tfrac32\lambda_{1}+2\lambda_{2}\bigr)^{2}+\bigl(\tfrac32\lambda_{1}+6\lambda_{2}\bigr)^{2}\Bigr],
$$

fifteen traceless modes in the first bracket and one trace mode in the second.

**At $\lambda_{2}=0$ it collapses to one number.** Every mode has mass $\tfrac32\lambda_{1}\rho^{2}$, so

$$
\mathcal C=\frac{1}{64\pi^{2}}\cdot 36\,\lambda_{1}^{2}=\frac{9\lambda_{1}^{2}}{16\pi^{2}}=0.0570\,\lambda_{1}^{2},
\qquad 36=16\cdot\tfrac94 .
$$

**Why the bracket is a sum of squares and not one square.** Because the two brackets are the two irreducible blocks of the Hessian — the traceless and the trace — and they coincide at $\lambda_{2}=0$ only because the second quartic is what splits them. A reader who writes $16\cdot(\tfrac32\lambda_{1})^{2}$ gets the same number and the wrong structure: the coefficient is a sum over *eigenvalues*, and the eigenvalue count is what the fifteen-and-one records.

**What the coefficient measures.** It is the fourth derivative of the one-loop term, that is the curvature of the potential's quantum correction at large field. Its sign is positive for $\lambda_{1}>0$, so the scalar loops steepen the potential; its size is what decides whether the loop overtakes the tree inside the expansion's domain.

**Its dependence on $\lambda_{2}$ is a statement about stability.** At $\lambda_{2}\ne0$ the two blocks separate and the coefficient grows with both quartics; the $\lambda_{2}=0$ slice is the bracket's minimum, not a typical point. The article presents the slice because it is the parent's exactly diagonalised answer and because the fermion threshold is expressed against it, and it flags that the general case is larger.

## The Doublet, Done the Same Way

The comparison is a check of method and not an import, so it is done by the same route.

| quantity | the doublet | the matrix, $\lambda_{2}=0$ |
| --- | --- | --- |
| real components | $4$ | $16$ |
| the background | $\tfrac{1}{\sqrt2}(0,\rho)$ | $\tfrac{\rho}{2}\mathbb 1$ |
| the tree quartic | $\tfrac{\lambda}{4}\rho^{4}$ | $\tfrac{\lambda_{1}}{4}\rho^{4}$ |
| $\sum m^{4}/\rho^{4}$ | $12\lambda^{2}$ | $36\lambda_{1}^{2}$ |
| the coefficient | $\dfrac{3\lambda^{2}}{16\pi^{2}}=0.0190\lambda^{2}$ | $\dfrac{9\lambda_{1}^{2}}{16\pi^{2}}=0.0570\lambda_{1}^{2}$ |
| the ratio | $1$ | $\mathbf 3$ |

**The ratio is three and not four.** Sixteen components against four would give four if the masses were equal; the matrix's modes are all at $\tfrac32\lambda_{1}\rho^{2}$ while the doublet's are $3\lambda\rho^{2}$ once and $\lambda\rho^{2}$ three times, so the doublet's heavy radial mode carries most of its $\sum m^{4}$ and the matrix's advantage in count is partly cancelled by its modes being lighter.

**Why the check is in this article.** Because the case's coefficient is the parent's and the parent's is the matrix's; the doublet's row shows that $0.0570$ is a property of *this content* and not a universal constant of scalar loops. A reader who wants to know what sixteen real components do that four do not has the answer in the ratio.

**The doublet's row is exact.** Its Hessian at $\tfrac{1}{\sqrt2}(0,\rho)$ has eigenvalues $3\lambda\rho^{2}$ and $\lambda\rho^{2}$ (thrice), so $\sum m^{4}=12\lambda^{2}\rho^{4}$ and the coefficient is $\tfrac{12}{64\pi^{2}}=\tfrac{3}{16\pi^{2}}$. No approximation enters the row.

## Where the Loop Overtakes the Tree

**The ratio and its zero.** With $V_{0}=\tfrac{\lambda_{1}}{4}\rho^{4}$ and $V_{1}$ the scalar one-loop term,

$$
\frac{V_{1}}{V_{0}}=\frac{9\lambda_{1}}{4\pi^{2}}\ln\frac{\rho^{2}}{\mu^{2}},
$$

which vanishes at $\rho=\mu$ and grows logarithmically above it.

**The crossover is at nine times the subtraction point.** Setting the ratio to one at $\lambda_{1}=1$ gives $\ln(\rho^{2}/\mu^{2})=4\pi^{2}/9=4.386$, so $\rho=8.96\,\mu$.

**What the number means.** Below $8.96\mu$ the tree term dominates and the one-loop term is a correction; above it the loop is the larger contribution and the expansion's counting has broken. That value is the domain's upper edge at $\lambda_{1}=1$, and the article states it because a reader who applies the potential at $\rho=100\mu$ is using a formula outside its counting.

**Why the crossover moves with $\lambda_{1}$.** The ratio is linear in $\lambda_{1}$, so a smaller quartic pushes the crossover out and a larger one brings it in. At $\lambda_{1}=0.1$ the ratio reaches one at $\ln(\rho^{2}/\mu^{2})=43.9$, that is $\rho\approx3\times10^{9}\mu$: the domain is enormous, and the statement is that a weakly coupled scalar's one-loop potential is a good approximation over an astronomical range.

**The fermion's effect on the crossover.** The fermion term enters with a minus sign, so the ratio becomes $\bigl(\tfrac{9\lambda_{1}}{4\pi^{2}}-\tfrac{y^{4}}{16\pi^{2}\lambda_{1}}\bigr)\ln(\rho^{2}/\mu^{2})$: a Yukawa above the threshold pushes the crossover out, and below it the bracket turns negative, which is the sign flip seen from the crossover's side.

## The Vacuum's Coefficient Is Not This One

**The warning, with its numbers.** Everything above is on the identity background $\tfrac{\rho}{2}\mathbb 1$, which is not the model's vacuum. The vacuum is $vD$ with $\mathrm{tr}D=0$ and needs $\lambda_{1}<0$, so the two backgrounds sit in different branches of $\lambda_{1}$.

**The size of the difference.** At $\lambda_{1}=-0.05$, $\lambda_{2}=0.1$, $\mu_{s}=0.5$ with $\mu_{\Xi}=1$, the vacuum's spectrum is $0^{6}\oplus(0.4)^{8}\oplus(3.4,5.0)$ in units of $v^{2}$, giving $\sum m^{4}/v^{4}=37.8$ and $\mathcal C=0.060$ — against $0.0570\lambda_{1}^{2}=1.4\times10^{-4}$ for the identity background at the same $\lambda_{1}$, a factor of some four hundred.

**Two and a half orders of magnitude, and a different formula.** The vacuum's coefficient is $\mathcal C=\tfrac{1}{4\pi^{2}}\bigl[145\lambda_{1}^{2}+168\lambda_{1}\lambda_{2}+144\lambda_{2}^{2}-16\lambda_{1}\mu_{s}/v^{2}+\mu_{s}^{2}/v^{4}\bigr]$, which mixes $\lambda_{2}$ and the scalar mass parameter in a way the $\lambda_{2}=0$ slice cannot show.

**Why the article still leads with $0.0570$.** Because it is the parent's headline number and the fermion threshold is expressed against it, and because the identity background is where the Hessian diagonalises in one line. The vacuum's number is stated in the same breath so that no reader carries the small one to the wrong background — the error the parent's own correction paragraph exists to prevent.

## The Sign Flip, and Why It Survives

**What the flip is.** For $y$ below the threshold the scalar loops dominate and the effective quartic stays positive; above it the fermion loop dominates and the potential can turn over at large field. It is not an instability of the vacuum — the vacuum is below $M_{\mathrm{VR}}$ — it is a statement about the shape of $\Gamma$ at large field.

**Why the value does not touch it.** The flip is a comparison between the scalar term and the fermion term. Neither contains $g_{4}$, so neither moves, and the threshold is the same as the parent's to the digit.

**What the value does touch.** In the parent the gauge term is a third, negative contribution that shifts the effective coefficient down and therefore shifts the flip toward smaller $y$. With it gone, the case's flip sits at exactly $y=2.449\sqrt{\lambda_{1}}$, and the parent's sits a little below — a quantitative difference the article states without computing, because the gauge term is absent rather than small.

**What the flip is not.** It is not a phase transition and not a statement that the vacuum is unstable. A reader who reads "sign flip" as "the model breaks" has moved a large-field statement to the wrong place.

## The Derivative Expansion and the Tower

**The tower is unchanged.** Above dimension four the derivative expansion of $\Gamma$ is the same series of higher-derivative operators as the parent's, with the gauge-field operators absent because there is no gauge field in $\Gamma$. The matter operators stand.

**The derivative cut is the premise.** The category's eleven-row truncation is the dimension-four cut, and it is not a corner read here: it is what makes the display eleven rows. The case inherits it unchanged, since setting a coupling to zero moves no dimension.

**What the tower is not.** It is not a prediction of new physics. It is the statement that $\Gamma$ is the classical density plus loops plus derivatives, and the derivative series is the rest of $\Gamma$ — the sentence that joins the model and its effective theory in the parent and joins them here too.

## The Boundary

**Exact as a case and empty as a truncation.** The case's effective-theory statement is exact in one sense — the gauge sector is done, not approximated — and empty in another: the case says nothing about $\Lambda$, nothing about a cutoff's physical meaning, and nothing about what lies beyond the derivative cut. That is the honest boundary, and it is the parent's.

**What the effective theory is for.** It is what the decay rate's loop corrections, the running of the quartic and the large-field shape of the potential are read from. Every one of those is a matter-sector statement, and the matter sector is exactly where the case's content lives.

**What it refuses.** It refuses to present the parent's coefficient as the case's computed quantity (the article states which terms stand and which is deleted, not a fresh Hessian), and it refuses to call the gauge sector "integrated out to nothing" (a constant is a normalisation, and the normalisation is needed for the mode count).

## Checks

1. $\Gamma$ contains the classical $\mathcal L_{\Xi}$, the scalar loop and the fermion loop, and no gauge loop.
2. The normalisation uses $\operatorname{tr}\mathbb{1}=4$ and sixteen real scalars.
3. The scalar coefficient is $0.0570\lambda_{1}^{2}$; the fermion coefficient is $-\tfrac14y^{4}/16\pi^{2}$.
4. The gauge term is absent because its coefficient is quartic in $g_{4}$.
5. The combination is positive for $y<2.449\sqrt{\lambda_{1}}$.
6. The flip is unchanged from the parent's, both terms containing no $g_{4}$.
7. With the gauge term gone, the case's flip sits at the threshold exactly.
8. The tower is unchanged; the derivative cut is the category's premise.
9. The case says nothing about $\Lambda$.
10. The parent's Hessian is quoted and its two blocks counted, not re-derived; the two-quartic slice is the condition under which the identity background is stationary.
11. The coefficient is a sum over eigenvalues, $36=15\cdot\tfrac94+1\cdot\tfrac94$, not $16\cdot(\tfrac32\lambda_{1})^{2}$ read as one block.
12. The doublet's row is exact and gives the ratio three, not four.
13. The loop overtakes the tree at $8.96\,\mu$ for $\lambda_{1}=1$, and the crossover moves with $\lambda_{1}$.
14. The identity background's coefficient is not the vacuum's: $0.060$ against $1.4\times10^{-4}$ at $\lambda_{1}=-0.05$, a factor of some four hundred.

## Summary

The effective theory of the case is the classical scalar action plus a two-term one-loop potential: the scalar's $+0.0570\lambda_{1}^{2}\rho^{4}\ln(\rho^{2}/\mu^{2})$ and the fermion's $-\tfrac14y^{4}\rho^{4}\ln(\rho^{2}/\mu^{2})/16\pi^{2}$, with the gauge term absent because its coefficient is quartic in a zero. The sign flip at $y=2.449\sqrt{\lambda_{1}}$ survives untouched, since neither surviving term contains the coupling; with the gauge term's negative pull removed, the flip sits exactly at the threshold. The tower above dimension four is unchanged and the derivative cut is the category's premise, not a corner. The statement is exact as a case and empty as a truncation, and the article says both.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Gamma[\Xi]$ | the 1PI effective action |
| $\rho$ | the radial scalar coordinate on the identity background |
| $\mu$ | the renormalisation scale |
| $\mathcal C$ | $\tfrac{1}{16\pi^{2}}(9\lambda_{1}^{2}-\tfrac14y^{4})$ |
| $y=2.449\sqrt{\lambda_{1}}$ | the sign flip's position |

## Further Reading

- [The One-Loop Effective Potential of the Scalar Matrix](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). The potential this article places.
- [The Effective Action of the Primordial Model](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html). The 1PI set and the derivative expansion.
- [The Chain of the Case With No Force](the-chain-of-the-case-with-no-force.html). The determinant that becomes the fermion term.
- [Biquaternion Universe Particle Primordial Model Force-Free](../physics.html). The category.
