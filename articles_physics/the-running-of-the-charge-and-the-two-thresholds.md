# __The Running of the Charge and the Two Thresholds__

----> <a href="../articles_physics_simplified/the-running-of-the-charge-and-the-two-thresholds_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The one-loop coefficient is $b=\tfrac53$, the sum of the fermion's $\tfrac43$ and the scalar's $\tfrac13$, with **two thresholds** and a **three-tread staircase**. The coefficient is positive, so the charge grows with energy and the model is not asymptotically free.

**Why the coefficient is $\tfrac53$.** Because it is the residue of the vacuum polarisation's divergence (5.1), and that residue is $-\tfrac53$ with the sign conventions fixed below. The two carriers add, the scalar at one quarter weight, and the sum is the input.

**Why the running is worth an article.** Because it is the model's only *quantitative prediction with a scale*, and because the two thresholds make it a staircase rather than a line. The staircase is the model's distinctive feature: a theory with one species and one scalar has two places where the slope changes, and the changes are computable.

**What the article does not do.** It does not compute the two-loop coefficient, and it does not fit the model to data. It derives the one-loop running, states the thresholds, and gives the consequences.

**Standing.** The vacuum polarisation of 5.1, the counterterms of 6.1, and the $\overline{\mathrm{MS}}$ scheme.

## The Beta Function

**The definition.**

$$
\beta(q)\equiv\mu\frac{\mathrm{d}q}{\mathrm{d}\mu}=-b\,\frac{q^{3}}{16\pi^{2}}+O(q^{5}),
$$

with $\mu$ the renormalisation scale and $b$ the one-loop coefficient.

**Why the sign is negative and $b$ is positive.** The definition absorbs the sign; the statement "the charge grows with energy" is $b>0$. A reader who wants the physical statement reads it off $b$'s sign, and the article states both to avoid the double negative.

**Why the coefficient is twice the residue.** The beta function's residue is twice the vacuum polarisation's, because the coupling's counterterm is the photon's wavefunction's square root (6.1's identity). The factor of two is the same factor that 6.1's identity carries, and the two articles' arithmetic must agree.

**Why only the transverse part contributes.** Because the longitudinal part is zero (5.1). So the residue is the transverse coefficient $-\tfrac53$, and the beta function's $b$ is $\tfrac53$ in the convention below.

## The Coefficient, from 5.1

**The chain.**

$$
\Pi^{\mu\nu}=\frac{q^{2}}{2\pi^{2}}\bigl(k^{\mu}k^{\nu}-k^{2}g^{\mu\nu}\bigr)\Bigl(-\frac53\Bigr)\ln\frac{\Lambda^{2}}{m^{2}}
\;\Longrightarrow\;
\delta Z_A=\frac{5}{3}\frac{q^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}
\;\Longrightarrow\;
b=\frac53 .
$$

**Why the sign flips twice.** The divergence's coefficient is negative; the counterterm's is its negative; the beta function's is twice the counterterm's with the definition's sign. Two flips, one net, and the result is positive.

**Why the reader should not trust a sign without the definition.** Because the beta function's sign is a convention and the physical statement is $b>0$. The article's arithmetic is a check on the convention, and the check is the $\tfrac53$'s agreement with the sum of the two carriers' contributions.

**Why the coefficient is scheme-independent at one loop.** Because the one-loop coefficient is the residue, and the residue is fixed by the divergence. The scheme changes the finite parts and not the residue, so $b$ is the same in every mass-independent scheme. That is why $b$ is a prediction and not a convention.

## The Thresholds

**The two.** $4m_{1/2}^{2}$ and $4m_0^{2}$, the pair-production thresholds of the two carriers.

**The behaviour below the first.** Both carriers are heavy compared with $\mu$, both are integrated out, and the running is that of a theory with no matter — $b=0$. The charge is constant.

**The behaviour between.** The lighter carrier is active, the heavier is not. If $m_{1/2}<m_0$, the fermion is active and $b=\tfrac43$; the scalar contributes nothing until $\mu$ passes $4m_0^2$.

**The behaviour above both.** Both are active and $b=\tfrac53$. The staircase has three treads: $0$, $\tfrac43$, $\tfrac53$.

**Why the thresholds are at $4m^{2}$ and not $m^{2}$.** Because a pair must be produced, and the pair's invariant mass is at least twice the constituent's. The threshold is a kinematic statement and not a dynamical one.

**Why the treads are steps and not slopes.** In the exact one-loop running the transition is smooth, and the step is the leading approximation in which a heavy carrier's contribution is a theta function. The article states the step and notes the smoothness as a correction.

## The Staircase

**The picture.** A piecewise-linear function of $\ln\mu$, with slope $0$ below the first threshold, $\tfrac43$ (or $\tfrac13$) between the thresholds, and $\tfrac53$ above.

**Why the picture is the model's signature.** A one-species theory has a single tread; this model has three. The three are the two masses' and the empty theory's, and their arrangement is a prediction: the charge's running *knows* how many carriers are lighter than the scale.

**Why the staircase is testable in principle.** Because a measurement of the charge at several scales would show the slopes' changes, and the changes' positions would give the masses. The model's masses are the electron's and the scalar's, and the scalar's is unknown — so the staircase's second step is a prediction of a new threshold, and its absence or presence is the model's test.

**Why the staircase is not observed.** Because the scalar's mass is unknown and, if it is heavy, its threshold is beyond reach. The model's *observable* running is the fermion's tread, and the scalar's tread is a prediction about an unobserved scale. The article says so plainly.

## The Solution

**The integrated form.**

$$
q^{2}(\mu)=\frac{q^{2}(\mu_0)}{1-\dfrac{b\,q^{2}(\mu_0)}{8\pi^{2}}\ln\dfrac{\mu}{\mu_0}} .
$$

**Why the denominator and not an exponential.** Because the one-loop beta function is cubic in $q$, and the solution of $\mathrm{d}q/\mathrm{d}\ln\mu\propto q^{3}$ is a reciprocal. The exponential is the two-loop form's, and the article's leading order is the reciprocal.

**What the denominator does.** It grows with $\mu$, so $q^{2}(\mu)$ grows. At $\mu=\mu_0\exp(8\pi^{2}/(bq^{2}(\mu_0)))$ the denominator vanishes and the coupling diverges. That scale is the **Landau pole**, and 6.5 computes it.

**Why the Landau pole is the model's limit.** Because the reciprocal solution cannot be continued past it. The model is not asymptotically free, and the pole is the statement that the model is an effective theory below a scale. 6.5's article is the full statement; this article's solution is its source.

## The Comparison with QED

**The QED coefficient.** With one fermion, $b=\tfrac43$; with the scalar added, $b=\tfrac53$. The model's coefficient is 25 per cent larger than QED's.

**Why the comparison matters.** Because it is the model's only numerical difference from QED at one loop. The vacuum polarisation's coefficient, the beta function's, and the Euler–Heisenberg quarter are all the same $\tfrac53$-versus-$\tfrac43$ comparison, and the article records it once.

**What the comparison does not show.** It does not show that the model is "QED plus a scalar". The model *is* QED plus a scalar at the level of the functional, and the comparison is the statement that the addition is a coefficient and not a structure. 5.4's non-change table is the detailed version.

**Why the 25 per cent is not a prediction of new physics.** Because the scalar's existence is a parameter of the model, not a consequence. The model says "if there is a charged scalar of mass $m_0$, the running is 25 per cent faster", and the conditional is the honest form of the statement.

## The Solution, Written Out

**The differential equation.** $\mathrm{d}q/\mathrm{d}\ln\mu=-bq^{3}/(16\pi^{2})$, whose solution is the article's reciprocal form. The equation's cubic order is the one-loop beta function's, and the reciprocal is the solution's shape.

**The integration constant.** The solution is fixed by one measurement, $q(\mu_0)$, and the measurement is the model's charge at a reference scale. The constant's arbitrariness is the renormalisation condition's, and the running's shape is the prediction.

**The thresholds' treatment.** In the leading approximation each carrier's contribution is a theta function at $4m^{2}$, and the exact running replaces it with a smooth function. The article uses the leading form, and the smoothness is a correction.

**The staircase's construction.** Below the first threshold $b=0$; between the thresholds $b$ is the lighter carrier's; above both, $b=\tfrac53$. The construction is piecewise, and the pieces' junctions are the thresholds.

**The Landau pole's position.** From the solution's denominator, $\mu_L$ is where the logarithm equals $8\pi^{2}/(bq^{2})$. The position is the running's endpoint, and 6.5 is its article.

**The check against 5.1.** The coefficient's sign and magnitude are 5.1's residue's twice, and the check is the factor of two's consistency with 6.1's identity. The check is arithmetic, and the arithmetic is the article's spine.

## The Reader's Objections

**"Why does the charge grow rather than shrink?"** Because $b>0$, which is the statement that the vacuum polarisation screens in the Uehling sense: the effective charge is larger at short distances. The sign is the loop's, and the article's convention makes the statement explicit.

**"Why two thresholds rather than one?"** Because the model has two matter carriers with independent masses. A one-carrier theory has one threshold, and the second is the model's addition.

**"Is the staircase observable?"** Only if both thresholds are below the reachable scales. The fermion's is; the scalar's is not, unless the scalar is light. The article states the conditional.

**"Why is the coefficient scheme-independent?"** Because it is the divergence's residue, and the residue is scheme-independent at one loop. The finite parts are scheme-dependent, and the coefficient is not.

**"What does the 25 per cent difference from QED mean?"** That the scalar adds a quarter to the fermion's contribution. The addition is the model's distinctive number, and it is the same quarter as 5.1's and 6.3's.

## The Effective Charge at Collider Scales

**The definition.** $\alpha(\mu)$ is the coupling that, inserted at tree level, reproduces the one-loop result at scale $\mu$. It is a bookkeeping device, and its scale dependence is the running.

**The measurement.** Two measurements at different scales determine the coefficient. The model's prediction is the coefficient $\tfrac53$, and a fit to two points tests it.

**The extrapolation.** Between the thresholds the effective charge follows the staircase, so an extrapolation that ignores a threshold misses the tread. The model's prediction is the tread's position, conditional on the scalar's mass.

**The comparison with QED.** Below the scalar's threshold the model and QED are indistinguishable at one loop, because the scalar is inactive. Above it they differ by the tread.

**The scheme's role.** The effective charge is scheme-dependent beyond one loop; the coefficient is not. The article's prediction is the coefficient, and the finite parts are conventions.

**The reading.** A measurement of the running at three scales would over-determine the two thresholds. That is the model's sharpest test, and it is a test the model would probably fail — which is what makes it a test.

## Summary

The one-loop coefficient is $\tfrac53=\tfrac43+\tfrac13$, with two thresholds and a three-tread staircase. The charge grows with energy, the reciprocal solution diverges at the Landau pole, and the coefficient is 25 per cent larger than QED's. The staircase is the model's signature, and its second step is a prediction about an unobserved scalar threshold.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\beta(q)$ | the beta function |
| $b$ | the one-loop coefficient, $\tfrac53$ |
| $\mu$ | the renormalisation scale |
| $4m^{2}$ | a pair threshold |
| $\mu_L$ | the Landau pole's scale |

## Further Reading

- *Vacuum Polarisation for One Abelian Charge*, the residue the coefficient comes from.
- *The Counterterm Inventory: Seven, One Identity, and One Protected Zero*, the identity that fixes the factor of two.
- *What Renormalisation Does Not Fix: the Branch and the Cutoff*, the Landau pole's full statement.
- *The Scalar Loop: What a Second Matter Carrier Adds to the Photon*, the fourth of the quarter.
