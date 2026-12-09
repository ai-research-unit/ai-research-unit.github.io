# __The Gauge Identity, the Anomaly and the Axioms of the Massless-Scalar Case: The Scale Anomaly and the Dilaton__

----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Every promotion owes two statements about its symmetries: which identity the measure must satisfy,
and which anomaly it has. The parent answers with the BRST complex and a cancelled gauge anomaly plus a scale
anomaly with a classical piece. What are the answers when both scalar masses are gone?

**The answer.**

$$
\boxed{\;\text{the gauge identity and the gauge anomaly are the parent's, character for character};\ \text{the classical trace vanishes identically on all sixteen directions};\ \text{so the scale anomaly is the whole trace, and the dilaton is the mode it acts on.}\;}
$$

**The three statements.** First, the BRST complex, the fifteen ghosts, the Slavnov–Taylor identities and the
cancellation of the gauge anomaly are unchanged, because no field, no generator and no representation moved: a
mass coefficient is not a gauge charge. Second, the classical stress tensor's trace is $4V-\sum\varphi\partial V/\partial\varphi$,
and for a homogeneous quartic potential that is zero *identically* — not only on a hyperplane, as in the sibling,
but on every one of the sixteen directions. Third, the one-loop trace is therefore the whole trace: the anomaly has
nothing to correct, and the mode it acts on is the radial one, the dilaton.

**What is sharper here than in the sibling case.** The massless-traceless case had a classical trace $2\mu_{s}s^{2}$
off its hyperplane, so its "classical invariance" was a statement about a surface and its anomaly a statement about
a correction. Here the classical trace is zero everywhere, so the invariance is exact in the full sixteen-dimensional
space and the anomaly is the entire content of the trace. That is the strictest form of "the scale is anomalous"
the corpus can state.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, tree level for the identities and one loop for the
anomaly. The BRST procedure is cited, not re-derived; the gauge-anomaly coefficient is the parent's and is not
recomputed.

**Position.** The symmetry article of *Biquaternion Universe Primordial Model Massless-Scalar*. It states the
inherited identities, the exact classical trace, the anomalous one-loop trace and the axioms; it hands the
computation of the anomaly's coefficient to the coefficient article.

## The Gauge Identity

**The complex.** The gauge fixing $-\tfrac{1}{2\zeta}\operatorname{tr}(\partial A)^{2}$, the ghost pair with its
kinetic term and its $Ac\bar c$ vertex, and the BRST transformations

$$
sA_{\mu}=D_{\mu}c,
\qquad
sc=\tfrac{i}{2}g_{4}\{c,c\},
\qquad
s\bar c=\frac{1}{\zeta}\partial^{\mu}A_{\mu},
\qquad
s\Xi=i[c,\Xi]
$$

are the parent's. None of the four refers to $\mu_{\Xi}$ or to $\mu_{s}$: the transformations are statements about
the gauge orbit and the adjoint action, and a mass coefficient is neither.

**The nilpotency.** $s^{2}=0$ follows from the Jacobi identity of $\mathfrak{su}(4)$ and from the gauge algebra; the
case changes no structure constant. The physical subspace is the cohomology at ghost number zero, and it is the
parent's.

**The identities.** The Slavnov–Taylor identities and the Ward identities of the longitudinal part of the connection
follow from the complex and from the invariance of the measure. The consequence the case needs is the one the
parent uses: the longitudinal part of the connection's self-energy is transverse-consistent, so the
three-polarisation count in the one-loop coefficient is legitimate. That count is what the coefficient article
uses, and it is unchanged.

**Why the case cannot break them.** A Ward identity is a statement about a symmetry of the action. The deletion
removes $\mathrm{SU}(4)$-invariant monomials — $\mu_{\Xi}\operatorname{tr}\Xi^{2}$ and
$\mu_{s}(\operatorname{tr}\Xi)^{2}$ are both invariant — so the symmetry is intact and so are its identities. A case
that broke the gauge symmetry, fixed a background or truncated non-invariantly would have to re-derive them; this
one does not.

**The measure.** $\mathcal D\Xi\,\mathcal DA\,\mathcal D\bar\xi\,\mathcal D\xi$ with the gauge-fixing and ghost
determinants is the parent's measure; the scalar's Gaussian measure is $e^{-(\partial\Xi)^{2}}$, with no mass term
to include. So the only change in the measure is the absence of two Gaussian factors' mass parameters, which is a
change of propagator and not of the integration domain.

## The Gauge Anomaly

**The statement.** The triangle anomaly cancels because the fermion content is one quartet and its conjugate:

$$
\sum_{\text{Weyl}}A(R)=\operatorname{tr}\bigl(T^{a}\{T^{b},T^{c}\}\bigr)\Big|_{\mathbf4}
-\operatorname{tr}\bigl(T^{a}\{T^{b},T^{c}\}\bigr)\Big|_{\bar{\mathbf4}}=0 .
$$

This is the parent's cancellation inherited character for character: the fermion content did not move, and a scalar
mass coefficient cannot enter a triangle of fermions.

**What carries over with it.** The angle $\theta_{4}$ is physical in the parent's sense, its coefficient is quantised
by the parent's argument, and the $\theta$ term's non-renormalisation is the parent's. None of these statements
sees a scalar mass.

**The mixed and gravitational anomalies.** The mixed gauge–gravitational anomaly and the $\mathrm{SU}(4)^{3}$
anomaly are the parent's; a scalar contributes to neither, and the case adds no fermion. A reader checking the
case's consistency should verify exactly the negative statement: no anomaly coefficient moved, because no field
was removed or added.

**What would have changed it.** A change in the fermion content, a chiral rotation with nonzero anomaly
coefficient, or a case that deleted a fermion. The five-quartic model's $\lambda_{5}$, which is the term that
decides whether the vacuum stays traceless, is not such a change: it is a scalar coupling and enters no triangle.

## The Scale Anomaly

**The classical trace, computed once.** For a four-dimensional theory with a potential, on a constant background,

$$
T^{\mu}_{\ \mu}=4V-\sum_{\imath}\varphi_{i}\frac{\partial V}{\partial\varphi_{i}}.
$$

For a potential homogeneous of degree four in the fields, Euler's theorem gives
$\sum_{\imath}\varphi_{i}\partial V/\partial\varphi_{i}=4V$ term by term, so the trace vanishes. The case's potential is
$\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}+\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}+\lambda_{4}(\operatorname{tr}\Xi)^{4}$,
every
monomial of degree four, so

$$
T^{\mu}_{\ \mu}\Big|_{\text{classical}}=0
\quad\text{for every }\Xi,
$$

including $\Xi=0$, including every direction, including the trace direction.

**The comparison with the sibling, in one line.** The sibling's trace was $2\mu_{s}s^{2}$ off its hyperplane and
zero on it; the parent's was $2\mu_{\Xi}\operatorname{tr}\Xi_{0}^{2}+2\mu_{s}s^{2}$ everywhere. The case's is zero
everywhere. So the case's classical theory is scale invariant in the *strict* sense, and the invariance is not a
property of a surface.

**What this buys.** The three statements that follow are exact, not approximate:

- **No classical dilatation current's divergence.** The current $j^{\mu}_{D}=T^{\mu\nu}x_{\nu}$ is conserved
  classically, and its charge generates dilatations on the classical solution space.
- **The amplitude is a modulus.** A classical solution's amplitude can be changed by a dilatation without changing
  the energy, which is the field-theoretic form of the flat direction.
- **The direction is not a dilatation.** $\mathsf U_{\mathrm{dir}}$ is not scaled by a dilatation, so the classical symmetry acts on
  $\phi$ and not on the shape. The shape's degeneracy is a separate, non-symmetry accident — the tuning the
  neighbouring-objects article insists on.

**The anomaly.** At one loop the trace is nonzero:

$$
T^{\mu}_{\ \mu}=\frac{\beta(g_{4})}{2g_{4}}\operatorname{tr}F_{\mu\nu}F^{\mu\nu}
+\sum_{\imath=1}^{4}\beta_{\lambda_{i}}\,\mathcal O_{\lambda_{i}}
+\gamma_{\Xi}\,\operatorname{tr}\bigl(\Xi D^{2}\Xi\bigr)+\dots
$$

with the beta functions of the coupling and of the four quartics and the scalar's anomalous dimension. Every term
on the right is a loop effect; every term is what generates the scale. $\beta_{g}\neq0$ gives the running,
$\beta_{\lambda}\neq0$ gives the quartic's drift, $\gamma_{\Xi}\neq0$ gives the wave function's.

**Why the case's version is the sharpest.** The integrated anomaly relates the trace to the beta functions, and the
same beta functions appear in the running of $\alpha_{4}$ and in the coefficient $A$. Since the classical trace
vanishes identically, the anomaly is the whole trace — there is no classical piece for it to correct, and a
computation that found a nonzero classical trace would have found a dimensionful parameter, of which the case has
none.

**The check.** The one-loop trace's coefficient must reproduce $\partial V_{\mathrm{eff}}/\partial\ln\mu$ at fixed
fields: differentiating $V_{\mathrm{eff}}=\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$ with respect to $\ln\mu$ gives
$-2A\phi^{4}$, and the anomaly's scalar term is $-2A\phi^{4}$ at the direction where $A$ is evaluated. So the
anomaly and the potential's scale dependence are one number, which is the article's consistency requirement.

## The Dilaton

**The identification.** The radial mode $\phi$ is the dilaton: it is the field the classical dilatation scales, its
potential is flat at tree level, and its mass is a loop effect. In the chart $\Xi=\phi\mathsf U_{\mathrm{dir}}$ it is the coordinate
along $\mathbb R_{+}$, and the fifteen $\mathsf U_{\mathrm{dir}}$ coordinates are the shape.

**What the anomaly does to it.** The anomaly gives the dilaton a potential, hence a mass of order
$\sqrt{A}\,\phi_{*}$, and a coupling to $F\tilde F$-like operators through the beta functions. The article states
the scaling and does not compute the coefficient: the mass is a curvature of the one-loop potential, and the
curvature is the effective-theory article's.

**What the dilaton is not.** It is not a Goldstone boson of a spontaneously broken exact symmetry: the symmetry is
anomalous, so the dilaton is a pseudo-Goldstone with a potential the anomaly supplies. It is not the Standard
Model's dilaton, which is a hypothetical extra scalar; it is the phase's own radial mode, present because the phase
has a sixteen-component scalar and no mass term. And it is not massless: the anomaly is precisely what makes it
massive, and a massless dilaton would require the anomaly to vanish, which it does not.

**The counting.** One dilaton (the amplitude), fifteen shape modes, thirty connection polarisations, sixteen
fermion states. The dilaton is one of the sixteen, not a seventeenth field; that is the promotion article's
statement in the symmetry language.

## The Axioms

The framework's axioms are unchanged and the case touches none of them:

- **The $i$ of the commutator.** The canonical commutation relation's $i$ is an axiom, not a derived object. The
  case's promotion uses it as the parent does.
- **The trace form.** $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ normalises every trace, including the
  $\operatorname{tr}\mathbb 1=4$ that makes the trace direction's quartic the largest.
- **The dimension.** Four, with one time. The scale invariance is a four-dimensional statement.
- **One coupling, one angle, no classical scale.** The parent's fourth item was a scale ($\mu_{s}$ or
  $\mu_{\Xi}$). The case has none: it has $g_{4}$, $\theta_{4}$, and a scale it generates. So the axioms supply
  three objects and the dynamics supplies the fourth, which is the cleanest statement of what the case is.

**The axiom the case stresses.** Scale invariance is *not* an axiom of the framework; it is a property of one
potential. The case's articles therefore never say "the framework is conformal": they say this potential is
homogeneous and the loop breaks the homogeneity. That distinction is the one the axioms section exists to keep.

## What the Article Does Not Do

It does not re-derive BRST, the Slavnov–Taylor identities or the ghost measure. It does not recompute the gauge
anomaly coefficient and does not claim a new one. It does not compute the dilaton's mass or its couplings. It does
not claim the full conformal group: the case has dilatations classically, and special conformal transformations
only if the improvement term is right, which the article does not establish. It does not use the broken phase's
identities, which belong below $M_{\mathrm{VR}}$.

## Checks

1. The four BRST transformations contain neither $\mu_{\Xi}$ nor $\mu_{s}$; nilpotency is the parent's.
2. The fifteen ghosts and the gauge-anomaly cancellation are the parent's, because no field moved.
3. $4V-\sum\varphi\partial V/\partial\varphi=0$ identically for a quartic potential: the classical trace vanishes on
   all sixteen directions.
4. The sibling's classical trace was $2\mu_{s}s^{2}$ off its hyperplane; the case's is zero everywhere.
5. The one-loop trace is the whole trace, and its scalar term $-2A\phi^{4}$ equals
   $\partial V_{\mathrm{eff}}/\partial\ln\mu$.
6. The dilaton is the radial mode of the sixteen, not an extra field, and it is massive because the anomaly is
   nonzero.
7. The axioms supply one coupling, one angle and no scale; the scale is dynamical.
8. Scale invariance is a property of the potential, not an axiom of the framework.

## Five-Sentence Summary

1. The BRST complex, the fifteen ghosts, the Slavnov–Taylor identities and the gauge-anomaly cancellation are the
   parent's, because a mass coefficient is not a gauge charge.
2. The classical trace $4V-\sum\varphi\partial V/\partial\varphi$ vanishes identically for a homogeneous quartic, so
   the case's classical scale invariance holds on all sixteen directions.
3. The sibling's invariance was a surface statement and the parent's trace had mass terms; the case's is exact
   everywhere, which makes the one-loop trace the whole trace.
4. The anomaly is the sum of the gauge, quartic and wave-function beta functions, and its scalar term equals the
   potential's scale dependence.
5. The dilaton is the radial mode, massive because the anomaly is nonzero, and the axioms supply one coupling, one
   angle and no scale.

## One-Sentence Version

Inherited gauge identities, an identically vanishing classical trace, an anomaly that is the whole trace, and a
dilaton whose mass is the anomaly's.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $T^{\mu}_{\ \mu}$ | the stress tensor's trace |
| $\beta_{g}$, $\beta_{\lambda_{i}}$, $\gamma_{\Xi}$ | the beta functions and the scalar's anomalous dimension |
| $\phi$, $\mathsf U_{\mathrm{dir}}$ | the dilaton and the fifteen shape coordinates |

## Further Reading

- [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html). The complex, inherited.
- [Anomalies and Anomaly Cancellation: Four Conditions Become None](anomalies-and-anomaly-cancellation.html). The gauge anomaly.
- [The Conformal Anomaly in Biquaternionic Form](the-conformal-anomaly-in-biquaternionic-form.html). The trace anomaly.
- [Conformal Invariance and the Massless Limit in Biquaternionic Form](conformal-invariance-and-the-massless-limit-in-biquaternionic-form.html). The classical symmetry.
- [The $\mathrm{SU}(4)$ Instanton: A Matrix Transcription Outside the Algebra](the-su4-instanton-a-matrix-transcription-outside-the-algebra.html). $\theta_{4}$ and its quantisation.
- [The One-Loop Coefficient of the Massless-Scalar Case](the-one-loop-coefficient-of-the-massless-scalar-case.html). The beta functions' sum.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
