# __The Fluid Equations of the Massless-Traceless Case: Four Densities Without a Mass Term__

----> <a href="../articles_physics_simplified/the-fluid-equations-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The scalar's fluid chart is four densities and twelve frame parameters, with fifteen
vorticities supplied by the off-diagonal guidance equation. Which of those equations carries $\mu_{\Xi}$, and
what happens to it at $\mu_{\Xi}=0$?

**The answer.**

$$
\boxed{\;\text{the four densities' gradient equations lose their only linear term: the fifteen directions become pressure-only, the oscillation frequency becomes amplitude-dependent, and the trace keeps its gap.}\;}
$$

**The three statements.** First, the chart itself is untouched: the decomposition
$\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$, the four densities, the twelve frame parameters and the fifteen
vorticities are the parent's, because the chart is a decomposition of the field and not of the potential. Second,
the densities' equations of motion lose the $\mu_{\Xi}$ term, so no density has a linear restoring force in the
traceless directions: the fluid is pressure-only there, and its oscillation frequency is set by the amplitude and
the quartics rather than by a mass. Third, the trace's combination keeps a linear term with a gap $4\mu_{s}$,
so one of the four densities is gapped and three are not.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, in the parent's chart. The chart is the
polar-action's, the guidance equation is the parent's fluid article's.

**Position.** The fluid stage of *Biquaternion Universe Primordial Model Massless-Traceless*. A connector: it
states which equations move and what the movement means.

## The Chart

$$
\Xi=U_{\mathrm{frm}}\,P\,U_{\mathrm{frm}}^{\dagger},
\qquad
P=\operatorname{diag}(\rho_{1},\dots,\rho_{4}),
\qquad
U_{\mathrm{frm}}\in\mathrm{SU}(4)/\mathrm{U}(1)^{3},
$$

with twelve frame parameters and four densities. The chart is the polar decomposition of a Hermitian matrix and
is independent of every coefficient; the case inherits it whole.

**The four densities.** Their gradient equations come from the diagonal part of the matrix equation. In the
parent each carries $\mu_{\Xi}$ through the term $-\mu_{\Xi}\Xi$; here that term is absent:

$$
\partial_{\imath}\partial^{\imath}\rho_{k}+\frac{\partial V}{\partial\rho_{k}}=0,
\qquad
\frac{\partial V}{\partial\rho_{k}}\Big|_{\mu_{\Xi}=0}=\text{(a quartic polynomial in the }\rho\text{'s)} .
$$

**The fifteen vorticities.** The off-diagonal part supplies

$$
\Omega_{\imath,kl}=\frac{\bigl[U_{\mathrm{frm}}^{\dagger}D_{\imath}\Xi\,U_{\mathrm{frm}}\bigr]_{kl}}{\rho_{l}-\rho_{k}},
\qquad k\neq l,
$$

which is a decomposition of the covariant derivative and contains no coefficient at all. Fifteen of them, as in
the parent, and the case's deletion does not touch a single one.

**Continuity.** It remains an identity and not an equation, because the chart quotients the four phases. The
case inherits the identity and the reason for it.

## What Loses Its Linear Term

**The densities' restoring force.** In the parent the term $-\mu_{\Xi}\rho_{k}$ gives each density a linear
restoring force about the origin and hence an oscillation frequency $\omega^{2}\sim\mu_{\Xi}$ at small amplitude.
At $\mu_{\Xi}=0$ the force is a cubic polynomial and the frequency is amplitude-dependent:

$$
\omega^{2}\sim\lambda\,\rho^{2}\ \ \text{instead of}\ \ \mu_{\Xi}+\lambda\rho^{2}.
$$

So the fluid's small oscillations about the symmetric point are not harmonic: they are quartic oscillations with
a frequency that vanishes with the amplitude. That is the fluid's version of "the Hessian vanishes on the
fifteen", and it is the same statement in a different chart.

**The trace's combination.** One linear combination of the four densities is the trace, and it keeps
$4\mu_{s}$. So one density is gapped: it oscillates at $\omega=2\sqrt{\mu_{s}}$ at zero amplitude, and the other
three do not oscillate at all in the small-amplitude limit. In the fluid language the phase has one massive
scalar mode and three massless ones per direction — fifteen massless in all.

**Why this matters for a condensate.** A fluid whose pressure supports it against collapse is a fluid with a
scale. At $\mu_{\Xi}=0$ the fifteen's pressure is $p=\rho^{4}f/3$-like and vanishes with the density; there is no
scale at which the fluid is "stiff". So the fluid cannot choose its own density, which is the chart's way of
saying that the amplitude is the loop's.

## The Chart's Two Limits

**Small amplitude.** Harmonic for the trace, quartic for the fifteen. The linear-response regime of the parent
becomes a nonlinear regime in fifteen directions, and any perturbative treatment of the fluid must expand in
$\rho$, not about a mass.

**Large amplitude.** The quartics dominate in both charts and the two cases converge: at $\rho\gg\mu_{s}$ the
parent's fluid and the case's are the same fluid, because the mass term is negligible against the quartic. So
the case's fluid differs from the parent's in the infrared of the field amplitude and not in the ultraviolet.

**On an edge of the bounded cone.** The flat manifold there — the rank-one orbit on the negative edge, the
even-split orbit on the positive one — is a set of stationary
configurations of the fluid: every point of it has zero gradient, so the fluid can sit anywhere on it at tree
level. The vorticities along the orbit are nonzero only if the frame is *chosen* to vary; a uniform
configuration has all fifteen zero and is stationary. That is the fluid picture of the flat direction.

## The Densities in the Polar Chart

**The chart.** Writing $\Xi=\phi\mathsf U_{\mathrm{dir}}$ with $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}=1$, the four densities of the fluid
description are the amplitude $\phi$, the energy density $\varepsilon_{\mathrm{den}}=\tfrac12\dot\Xi^{2}+V$, the momentum
density along the orbit, and the adjoint charge $\rho_{a}$ of the $\mathrm{SU}(4)$ current. In the chart they are

$$
\varepsilon_{\mathrm{den}}=\tfrac12\dot\phi^{2}+\tfrac12\phi^{2}\operatorname{tr}\dot{\mathsf U_{\mathrm{dir}}}^{2}+V(\phi\mathsf U_{\mathrm{dir}}),\qquad
p=\tfrac12\dot\phi^{2}+\tfrac12\phi^{2}\operatorname{tr}\dot{\mathsf U_{\mathrm{dir}}}^{2}-V,
$$

$$
\rho_{a}=\phi^{2}\operatorname{tr}\bigl(\mathsf U_{\mathrm{dir}}[t_{a},\dot{\mathsf U_{\mathrm{dir}}}]\bigr),
$$

so the amplitude and the direction carry separate kinetic energies and the charge is the direction's angular
momentum. The four equations of the article are the conservation of $\varepsilon_{\mathrm{den}}$, of the momentum, of $\rho_{a}$,
and the Euler equation for $\phi$; written in the chart they are the standard ones for a system with a
compact internal space and a radial coordinate.

**What $\mu_{\Xi}=0$ removes.** The Euler equation for $\phi$ has a term $\partial V/\partial\phi$ which in the
parent contains $2\mu_{\Xi}\phi$ — the only term *linear* in $\phi$. Its absence is the article's boxed claim:
the radial equation loses its linear term and becomes purely quartic, so $\phi=0$ is a solution for every
direction and every amplitude of the other fields. The oscillation frequency around $\phi=0$ is then not a
constant but a function of the amplitude, $\omega^{2}\propto\lambda\phi^{2}$ — the statement the next section
makes quantitative.

**The charge's equation is untouched.** $\dot\rho_{a}=0$ follows from the $\mathrm{SU}(4)$ invariance of the
potential, and no coefficient in it carries $\mu_{\Xi}$. So the case's fluid has the same conserved charges as
the parent's and a different radial dynamics; that split is the reason the article can state its result as one
sentence about one term.

## The Frequency at Small Amplitude

**The oscillation.** For a homogeneous configuration displaced along a direction $\mathsf U_{\mathrm{dir}}$ by a small amount,
the equation is $\ddot{\delta\phi}=-\tfrac12M(\mathsf U_{\mathrm{dir}})\phi^{2}\,\delta\phi$, with $M(\mathsf U_{\mathrm{dir}})$ the curvature of the
direction's potential, so

$$
\omega^{2}=\tfrac12M(\mathsf U_{\mathrm{dir}})\phi^{2}\quad\text{(small amplitude)},
$$

i.e. the frequency is proportional to the amplitude and not to a mass. The period therefore grows as $1/\phi$ —
the hallmark of a potential whose leading term is quartic.

**The identity value.** At $\mathsf U_{\mathrm{dir}}=\tfrac12\mathbb 1$ all sixteen modes have $\omega^{2}=\tfrac32\lambda_{1}\phi^{2}$:
the corpus's calibration number, the same one the coefficient article's $36\lambda_{1}^{2}$ is built from. At
$D$ the amplitude mode's curvature is a different number and depends on both $\lambda_{1}$ and $\lambda_{2}$, so
the frequency is direction-dependent even when the amplitude is not. On an edge the curvature vanishes and the
frequency with it: the "oscillation" is a drift along the flat manifold. The three cases are one formula and
three numbers, and they are what a lattice simulation of the case would measure.

**What replaces the frequency in the parent.** In the parent $\omega^{2}=\mu_{\Xi}+\tfrac12h\phi^{2}$, so the
frequency has a constant piece and the amplitude-dependent piece is a correction. The case is the limit in
which the constant piece is absent and the correction is the whole answer — which also means that the case's
frequency is small at small amplitude and the fluid is *stiff* only at large amplitude, the opposite of the
parent's behaviour near the origin.

## What the Article Does Not Do

It does not re-derive the chart or the guidance equation, which are the polar-action's and the parent's fluid
article's. It does not solve the density equations, which the adiabatic article does for the parent. It does not
treat the back-reaction on the metric, which is the minimal-coupling article's. And it does not claim that the
fifteen vorticities vanish: they are the parent's fifteen, and they are nonzero whenever the frame varies.

## Checks

1. The chart, the four densities, the twelve frame parameters and the fifteen vorticities are the parent's.
2. The densities' equations lose the $-\mu_{\Xi}\rho_{k}$ term and keep the quartic polynomial.
3. The fifteen vorticities contain no coefficient.
4. Continuity is an identity, because the phases are quotiented.
5. The trace's combination keeps $4\mu_{s}$; one density is gapped, three are not.
6. At small amplitude the fifteen's frequency is $\propto\rho$ and vanishes with the amplitude.
7. At large amplitude the case's fluid and the parent's coincide.

## Summary

The fluid chart of the case is the parent's, and the only equation that moves is the densities': their linear
term is gone, so the fifteen directions are pressure-only and their oscillations are quartic rather than
harmonic, while the trace's combination keeps its gap $4\mu_{s}$. The vorticities, the frame and the continuity
identity are untouched, and the case's fluid differs from the parent's in the small-amplitude regime and not in
the large one.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $U_{\mathrm{frm}}$, $P$ | the frame and the diagonal density matrix of the chart |
| $\rho_{k}$ | the four densities |
| $\Omega_{\imath,kl}$ | the fifteen vorticities |

## Further Reading

- [SU(4) Fluid Equations From the Primordial Action](su4-fluid-equations-from-the-primordial-action.html). The chart and the equations.
- [The Fluid Equations of the Traceless-Yukawa Case](the-fluid-equations-of-the-traceless-yukawa-case.html). The same chart, a different deletion.
- [The Adiabatic Fluid Above $M_{\mathrm{VR}}$](the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic.html). The large-amplitude limit.
