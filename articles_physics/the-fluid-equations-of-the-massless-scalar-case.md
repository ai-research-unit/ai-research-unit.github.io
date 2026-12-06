# __The Fluid Equations of the Massless-Scalar Case: Sixteen Massless Directions and the Dilaton__

----> <a href="../articles_physics_simplified/the-fluid-equations-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Read the field as a fluid — a polar chart of densities, a frame, vorticities, a continuity
identity. What is the fluid when all sixteen directions are flat and there is no mass parameter to set a scale of
stiffness?

**The answer.**

$$
\boxed{\;\text{fifteen vorticities and the chart are untouched};\ \text{all sixteen densities lose their linear term};\ \text{the radial Euler equation is purely quartic, so the fluid has no stiffness of its own and cannot choose its density.}\;}
$$

**The three statements.** First, the chart $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ and the fifteen
vorticities contain no coefficient at all, so the case inherits them whole — including the continuity identity,
which is an identity because the chart quotients the phases. Second, where the sibling had one gapped density (the
trace) and three flat ones per direction, here all sixteen are flat: every density's restoring force is a cubic
polynomial and the small-amplitude frequency vanishes with the amplitude. Third, the radial Euler equation loses
its only linear term and becomes quartic, so the fluid's pressure is $\propto\rho^{4}$ at tree level, vanishes with
the density, and supplies no scale at which the fluid is stiff — the chart's way of saying the amplitude is the
loop's.

**What is sharper here than in the sibling case.** The sibling's fluid had a massive spectator: one density
oscillated at $2\sqrt{\mu_{s}}$ and could be integrated out, leaving a fifteen-component fluid with a source. Here
there is no spectator, so the fluid is sixteen-dimensional and degenerate, and the one-loop potential is the only
thing that can give it a stiffness. The EOS's change from quartic to massive is the condensate's formation, and the
fluid article is where that is visible as an equation rather than as a spectrum.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, classical fluid plus the one-loop mass insertion
stated as a modification. The polar chart is cited, not re-derived.

**Position.** The fluid article of *Biquaternion Universe Primordial Model Massless-Scalar*. It states the chart,
the lost linear terms, the densities, the dilaton and the one-loop insertion; it does not re-derive the chart and
does not compute the EOS's numbers, which are the thermodynamics article's.

## The Chart

$$
\Xi=U_{\mathrm{frm}}\,P\,U_{\mathrm{frm}}^{\dagger},
\qquad
P=\operatorname{diag}(\rho_{1},\dots,\rho_{4}),
\qquad
U_{\mathrm{frm}}\in\mathrm{SU}(4)/\mathrm{U}(1)^{3},
$$

with twelve frame parameters and four densities. The chart is the polar decomposition of a Hermitian matrix and is
independent of every coefficient; the case inherits it whole.

**The four densities.** Their gradient equations come from the diagonal part of the matrix equation. In the parent
each carries $\mu_{\Xi}$ through $-\mu_{\Xi}\Xi$; here that term is absent:

$$
\partial_{\imath}\partial^{\imath}\rho_{k}+\frac{\partial V}{\partial\rho_{k}}=0,
\qquad
\frac{\partial V}{\partial\rho_{k}}\Big|_{\mu_{\Xi}=0}=\text{a quartic polynomial in the }\rho\text{'s}.
$$

**The fifteen vorticities.**

$$
\Omega_{\imath,kl}=\frac{\bigl[U_{\mathrm{frm}}^{\dagger}D_{\imath}\Xi\,U_{\mathrm{frm}}\bigr]_{kl}}{\rho_{l}-\rho_{k}},
\qquad k\neq l,
$$

a decomposition of the covariant derivative containing no coefficient. Fifteen of them, as in the parent, and the
case's deletions do not touch a single one.

**Continuity.** It remains an identity and not an equation, because the chart quotients the four phases. The case
inherits the identity and the reason for it.

**The one structural difference.** The chart's degeneracy structure is the parent's, but the *labels* are not: the
four densities are on an equal footing at tree level here, because the potential is symmetric under the full
$\mathrm{SU}(4)$ and there is no mass term to distinguish the trace combination. A reader of the parent's chart who
looks for the privileged diagonal direction will not find it; it appears at one loop, when the Hessian at
$\phi_{*}\mathsf U_{\mathrm{dir}}_{*}$ distinguishes directions.

## What Loses Its Linear Term, All Sixteen Times

**The densities' restoring force.** In the parent $-\mu_{\Xi}\rho_{k}$ gives each density a linear restoring force
about the origin and hence $\omega^{2}\sim\mu_{\Xi}$ at small amplitude. At $\mu_{\Xi}=0$ the force is a cubic
polynomial and the frequency is amplitude-dependent:

$$
\omega^{2}\sim\lambda\,\rho^{2}\quad\text{instead of}\quad \mu_{\Xi}+\lambda\rho^{2}.
$$

**The count of flat densities.** All four per direction, and there are four directions in the diagonal chart, so
sixteen — but the counting is better done in the canonical basis: the sixteen real components, each with a
potential whose expansion about zero begins at cubic order. So the fluid's small oscillations about the symmetric
point are quartic in all sixteen directions, and the linear-response regime of the parent does not exist here.

**Why the trace is not a spectator.** In the sibling one combination of the densities — the trace — kept $4\mu_{s}$
and oscillated at $2\sqrt{\mu_{s}}$ at zero amplitude. Here the trace combination has no such term either: the
potential $\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ is cubic in the fields, so it contributes
a cubic force and not a linear one. The trace direction is distinguished by its *coupling* and not by its mass,
which is the fluid statement of the identity article's "the classical trace vanishes everywhere".

**Why this matters for a condensate.** A fluid whose pressure supports it against collapse is a fluid with a
stiffness, i.e. with a scale. Here the sixteen's pressure is $p\propto\rho^{4}$, vanishes with the density, and
supplies no scale at which the fluid is stiff. So the fluid cannot choose its own density, which is the chart's
way of saying the amplitude is the loop's.

## The Chart's Two Limits

**Small amplitude.** Quartic in all sixteen directions. Any perturbative treatment of the fluid must expand in
$\rho$, not about a mass, and the expansion's parameter is $\lambda\rho^{2}/\mu^{2}$ rather than $\mu_{\Xi}/\mu^{2}$.

**Large amplitude.** The quartics dominate and the case's fluid and the parent's converge: at $\rho\gg\mu_{\Xi}$ the
mass term is negligible against the quartic. So the case's fluid differs from the parent's in the infrared of the
field amplitude and not in the ultraviolet.

**On an edge of the bounded cone.** The flat manifold there — the rank-one orbit on the negative edge, the
even-split orbit on the positive one — is a set of stationary configurations: every point has zero gradient, so the
fluid can sit anywhere on it at tree level. The vorticities along the orbit are nonzero only if the frame is
*chosen* to vary; a uniform configuration has all fifteen zero and is stationary. That is the fluid picture of the
flat direction, and here it is not one edge but the whole cone's interior as well, because every amplitude is
stationary.

**The limit that is not a limit.** $\mu_{\Xi}\to0$ is not how the case is reached: the case has no term, and the
fluid's equations are not the parent's with a small parameter. The two agree numerically at large amplitude and
differ in what they claim, exactly as the particular-cases article's point-not-limit rule says.

## The Densities in the Polar Chart

**The chart.** Writing $\Xi=\phi\mathsf U_{\mathrm{dir}}$ with $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}=1$, the four densities of the fluid
description are the amplitude $\phi$, the energy density, the momentum density along the orbit, and the adjoint
charge $\rho_{a}$ of the $\mathrm{SU}(4)$ current:

$$
\varepsilon_{\mathrm{den}}=\tfrac12\dot\phi^{2}+\tfrac12\phi^{2}\operatorname{tr}\dot{\mathsf U_{\mathrm{dir}}}^{2}+V(\phi\mathsf U_{\mathrm{dir}}),
\qquad
p=\tfrac12\dot\phi^{2}+\tfrac12\phi^{2}\operatorname{tr}\dot{\mathsf U_{\mathrm{dir}}}^{2}-V,
$$

$$
\rho_{a}=\phi^{2}\operatorname{tr}\bigl(\mathsf U_{\mathrm{dir}}[t_{a},\dot{\mathsf U_{\mathrm{dir}}}]\bigr).
$$

The amplitude and the direction carry separate kinetic energies, and the charge is the direction's angular
momentum. The four equations are the conservation of $\varepsilon_{\mathrm{den}}$, of the momentum, of $\rho_{a}$, and the Euler
equation for $\phi$.

**What is removed.** The Euler equation for $\phi$ contains $\partial V/\partial\phi$, which in the parent has the
linear term $2\mu_{\Xi}\phi$. Its absence is the article's boxed claim: the radial equation loses its linear term
and becomes purely quartic, so $\phi=0$ is a solution for every direction and every amplitude of the other fields.

**The radial equation, written.** With $V=\phi^{4}f(\mathsf U_{\mathrm{dir}})$ at tree level and the kinetic term
$\tfrac12\dot\phi^{2}+\tfrac12\phi^{2}\operatorname{tr}\dot{\mathsf U_{\mathrm{dir}}}^{2}$,

$$
\ddot\phi-\phi\operatorname{tr}\dot{\mathsf U_{\mathrm{dir}}}^{2}+4f(\mathsf U_{\mathrm{dir}})\phi^{3}=0
$$

on a homogeneous background, and the last term is the whole force: cubic in $\phi$, with no linear piece. The middle
term is the centrifugal one — the shape's rotation pulls the amplitude outward — and it is why a spinning
configuration's amplitude does not sit where a static one's does. With the shape at rest the equation is
$\ddot\phi=-4f\phi^{3}$, whose solutions are not harmonic.

**The charge's equation is untouched.** $\dot\rho_{a}=0$ follows from the $\mathrm{SU}(4)$ invariance of the
potential, and no coefficient in it carries a mass. So the case's fluid has the same conserved charges as the
parent's and a different radial dynamics — the reason the result can be stated as one sentence about one term.

**The dilaton.** The radial coordinate $\phi$ is the dilaton of the identity article, and its equation is the one
just written. At one loop the term $4f\phi^{3}$ becomes $4\phi^{3}(f+A\ln(\phi^{2}/\mu^{2})+A/2)$, whose zero is
the minimum and whose slope there is the dilaton's mass squared. So the fluid's radial equation and the
transmutation article's stationary point are the same equation.

## The Frequency at Small Amplitude

**The oscillator's frequency.** Linearising the radial equation about a small amplitude $\phi_{0}$ in a fixed
direction, the restoring term is $12f\phi_{0}^{2}$, so

$$
\omega^{2}=12f(\mathsf U_{\mathrm{dir}})\,\phi_{0}^{2},
$$

which vanishes with the amplitude: there is no frequency at zero amplitude, and the "oscillation" about $\Xi=0$ is
not an oscillation at all but a coast. That is the fluid's version of "the Hessian vanishes on the sixteen".

**The approach to $\Xi=0$.** A trajectory released at rest at $\phi_{0}$ reaches $\phi=0$ in a finite time
$\propto1/\sqrt{f}\phi_{0}$, because the force is cubic and the equation is $\ddot\phi\propto-\phi^{3}$ — the
Euler-elastica time, not a sine. A reader expecting exponential approach has used the parent's linear term.

**The one-loop frequency.** At the minimum the curvature is $8A\phi_{*}^{2}$ in the radial direction and
$2h_{i}\phi_{*}^{2}$ in the shape directions, so the fluid has one dilaton frequency $\sqrt{8A}\,\phi_{*}$ and
fifteen shape frequencies $\sqrt{2h_{i}}\,\phi_{*}$. The ratios are the coefficients', and the common factor is the
transmuted scale.

## The One-Loop Insertion

**What it adds.** The effective potential's quadratic term in the fluctuation is an effective mass
$m_{i}^{2}=h_{i}^{\mathrm{eff}}\phi^{2}$, so the fluid's pressure acquires a term that is not quartic:

$$
p=\tfrac12\dot\phi^{2}+\tfrac12\phi^{2}\operatorname{tr}\dot{\mathsf U_{\mathrm{dir}}}^{2}-V_{0}-V_{1},
\qquad
V_{1}=\phi^{4}\bigl[A\ln(\phi^{2}/\mu^{2})+B\bigr],
$$

and the radial equation gains the logarithm's derivative, $4A\phi^{3}(\ln+1/2)$. That is a *cubic* modification, not
a linear one: the one-loop potential is still homogeneous of degree four up to the logarithm, so the fluid remains
stiffness-free except through the logarithm's scale.

**Why this is the right way to say it.** The fluid does not acquire a mass term from the loop; it acquires a
preferred amplitude and, about that amplitude, a curvature. The distinction is the same as in the identity
article: the loop breaks the dilatation, it does not add a mass parameter to the action. A fluid article that
inserted "$+\mu^{2}\phi^{2}$" would have written the parent's term, which is the one thing the case does not have.

**What the insertion does to the EOS.** At tree level $p=\rho/3$ only in the radiation sense of a homogeneous
oscillating scalar; for a condensate at rest $p=-V$ and $w=-1$. The one-loop potential's negative value at the
minimum makes the condensate's $w$ slightly above $-1$, by an amount $O(A)$. The thermodynamics article carries the
numbers; here the point is that the fluid's EOS is a function of the amplitude and the amplitude is the loop's.

## What the Article Does Not Do

It does not re-derive the polar chart or the vorticity decomposition. It does not solve the radial equation, which
is not integrable in closed form for a general direction; it states the small- and large-amplitude limits. It does
not compute the EOS's numbers or the entropy, which are the thermodynamics article's. It does not treat
inhomogeneous configurations, where the gradient terms make the fluid's vorticity dynamics nontrivial.

## Checks

1. The chart and the fifteen vorticities contain no coefficient; continuity is an identity.
2. At $\mu_{\Xi}=0$ every density's force is a cubic polynomial and $\omega^{2}=12f\phi_{0}^{2}$ vanishes with the
   amplitude.
3. The trace combination has no $4\mu_{s}$ either; the trace direction is distinguished by its coupling, not its
   mass.
4. The radial equation's force term is $4f\phi^{3}$, cubic, with no linear piece.
5. $\dot\rho_{a}=0$ is untouched by the deletions.
6. The one-loop insertion is a cubic modification plus the logarithm, not a mass term.
7. At the minimum: one dilaton frequency $\sqrt{8A}\,\phi_{*}$ and fifteen $\sqrt{2h_{i}}\,\phi_{*}$.

## Five-Sentence Summary

1. The polar chart, the fifteen vorticities and the continuity identity are inherited whole, because they contain
   no coefficient.
2. All sixteen densities lose their linear term, so the small-amplitude frequency is $\omega^{2}=12f\phi_{0}^{2}$ and
   vanishes with the amplitude.
3. The radial Euler equation becomes purely quartic, so the fluid's pressure vanishes with the density and supplies
   no stiffness: it cannot choose its own density.
4. The conserved adjoint charges are untouched; the dilaton is the radial coordinate and its equation is the
   transmutation article's stationary condition.
5. The one-loop potential inserts a cubic modification and a logarithm, not a mass term, and at the minimum the
   fluid has one dilaton and fifteen shape frequencies, all proportional to $\phi_{*}$.

## One-Sentence Version

Sixteen flat densities, fifteen inherited vorticities, a purely quartic radial equation and a dilaton whose
frequency exists only because the loop made one.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\rho_{k}$ | the four diagonal densities |
| $\Omega_{\imath,kl}$ | the fifteen vorticities |
| $\phi$, $\mathsf U_{\mathrm{dir}}$ | the dilaton and the shape |
| $f(\mathsf U_{\mathrm{dir}})$ | the tree potential's shape function, $V_{0}=\phi^{4}f$ |

## Further Reading

- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action: Fifteen Vorticities, a Four-Component Condensate and One Covariant Continuity](su4-fluid-equations-from-the-primordial-action.html). The chart.
- [The Thermodynamics of the Massless-Scalar Case](the-thermodynamics-of-the-massless-scalar-case.html). The EOS and the count.
- [The Gauge Identity, the Anomaly and the Axioms of the Massless-Scalar Case](the-gauge-identity-the-anomaly-and-the-axioms-of-the-massless-scalar-case.html). The dilaton.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). The amplitude and the spectrum.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
