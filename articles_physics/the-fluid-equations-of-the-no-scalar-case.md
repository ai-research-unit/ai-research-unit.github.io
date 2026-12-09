# __The Fluid Equations of the No-Scalar Case: Fifteen Vorticities, a Fermion Current and No Condensate__

----> <a
href="../articles_physics_simplified/the-fluid-equations-of-the-no-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The parent's action reads as one fluid: fifteen vorticity potentials, a four-component
condensate whose frame is the velocity, and one covariant continuity. What is that fluid when the condensate is
absent and the fermion current is the only source?

**Two notations, fixed once.** $\vec E_{a}$ is the electric field of the fifteen connections,
$E_{a,\imath}=F_{a,\imath t}$, and $\partial\!\cdot\!X_{a}\equiv\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}X_{a,\imath}$
is the weighted divergence of the parent's conventions, with $D_{\imath}$ in place of $\partial_{\imath}$ when it
carries a $D$. Nothing else is notation the parent does not already fix.

**The answer.**

$$
\boxed{\;\text{the source-only fluid: fifteen vorticities, a fermion current }j_{a,\imath},\
\text{and no condensate chart at all.}\;}
$$

The case's fluid is the parent's with one object removed and one object promoted: the sixteen-component condensate
leaves with the scalar rows, and the fermion current becomes the fluid's only source. The vorticities are the
gauge fields' and they are self-transporting, because $g_{4}\neq0$; what is missing is the second fluid the
condensate supplied.

**Position.** Sixteenth article of *Biquaternion Universe Primordial Model No-Scalar*. It states the reduction and
the source-only continuity and defers the derivation to [the $\mathrm{SU}(4)$ fluid
article](../articles_physics/su4-fluid-equations-from-the-primordial-action.html).

## What the Condensate Was

**The parent's second object.** The scalar's sixteen components gave a four-component condensate — a density and
a frame — and the frame was the fluid's velocity. The vorticity potentials and the condensate were the parent's
two objects, coupled through the frame derivative.

**The case's absence.** No $\Xi$, so no frame derivative, no condensate velocity and no second chart. The sixteen
are absent, not frozen: there is no field whose gradient could be a velocity.

**What survives.** The connection's fifteen vorticities, the fermion current, and the gauge field's own
self-interaction. The fluid is one-species and the second species is gone.

**Why it is not the no-force case.** The no-force case has the condensate and loses the self-interaction; this
case has the self-interaction and loses the condensate. The two leaves are complementary in the fluid chart as they
are in the action.

## The Fifteen Vorticities

**The definition.** One vorticity potential per generator, fifteen in all, read from the connection as the
parent's $\mathrm{SU}(4)$ fluid article reads them.

**The transport.** Self-transporting and nonlinear, because $g_{4}\neq0$: the vorticity is advected by its own
field and stirred by the commutator.

**The source.** The fermion current, and nothing else: no condensate current to add, no frame derivative to
subtract.

**The count.** Fifteen, not one: the non-abelian vorticity is a fifteen-vector and each component has its own
equation.

## The Fermion Current

**The object.** $j_{a,\imath}=i\bar\xi\,\vec e_{\imath}\,T_{a}\,\xi\,\vec e_{\mathrm{spt}(\imath)}$, the Noether current of the fermion row, in the
adjoint because the fermions are in the fundamental and the current carries one generator.

**The role.** It is the fluid's only source: the Gauss law's right-hand side and the vorticity equation's
forcing.

**What it is not.** It is not a charge density in the fluid's frame: there is no frame, because there is no
condensate to define one. The current is a source and not a chart.

**The conservation.** Covariantly conserved,
$\sum_{\imath}D_{\imath}j_{a,\imath}=0$, with the covariant derivative the fluid's own. The ordinary divergence
does not vanish, and the failure is the connection's.

## The Gauss Law, Written Out

**The equation.** In the parent's notation the sourced Gauss law is

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}E_{a,\imath}=g_{4}j_{a,t},
\qquad a=1,\dots,15,
$$

fifteen equations, one per generator, with the covariant divergence carrying the commutator
$g_{4}\sum_{b,c}f_{abc}A_{b,\imath}E_{c,\imath}$. The right-hand side is the fermion current's timelike
component; there is no scalar term because there is no scalar charge.

**The constraint's status.** The equation is a constraint and not an evolution equation: it fixes $E$'s
longitudinal part in terms of the sources at each time. The case's fluid therefore has fifteen constraints and
forty-five evolution equations — three per generator — and the count is the parent's with the scalar's equations
removed.

**The compatibility.** Taking the covariant divergence of the Gauss law and using the current's conservation gives
an identity, not a new equation: the constraint is preserved by the evolution because the current is conserved
covariantly. The check is the fluid's version of the Ward identity, and it holds for the same reason.

**What the scalar would have added.** A scalar charge density, $\rho_{\Xi}=\bar\Xi\,T_{a}\Xi$-like, on the
right-hand side, and one more conserved current. The case's Gauss law has one source term where the parent's had
two, and the second's absence is the deletion read as a constraint.

## The Vorticity's Transport Equation

**The object.** The vorticity is the curl of the connection, $\omega_{a,\imath}=\epsilon_{\imath\jmath k} \partial_{\jmath}A_{a,k}$,
one three-vector per generator: forty-five components in all, fifteen vorticities.

**The equation's shape.** Taking the curl of the Yang–Mills equation gives

$$
D_{t}\omega_{a}=\omega_{a}\!\cdot\!\nabla v_{a}+\text{(commutator)}\;+\;\nabla\times(g_{4}j_{a}),
$$

with $v$ the connection's own velocity reading and the commutator the non-abelian stirring. The three terms are
the parent's three: advection, stretching and the source's curl.

**What is missing.** The baroclinic term. In the parent it came from the condensate's frame, $\nabla\rho\times \nabla p$
with $\rho$ the condensate density; the case has no condensate density, so the term is absent. The
fluid is barotropic by construction and not by assumption.

**Why the stirring does not freeze the vorticity in.** In an ideal barotropic fluid the vorticity is frozen into
the fluid. Here the commutator term breaks the frozen-in statement: the vorticity is advected by the connection's
velocity and simultaneously rotated in the adjoint by the connection itself. The case is as far from a
Helmholtz fluid as the parent is, and for the same reason — the non-abelian term — with the scalar's contribution
removed.

## Why There Are No Clebsch Variables

**The parent's pair.** The Clebsch representation writes a velocity as $\nabla\xi_{\mathrm{pot}}+\alpha\nabla\beta$, and the
parent's fluid admits it because its vorticity is a curl of a potential and the potential's gradient is the
frame.

**The case's obstruction.** Two obstructions, either sufficient. First, the vorticity is a fifteen-vector and a
Clebsch pair is a scalar pair; the non-abelian index has no scalar partner. Second, the frame was the
condensate's, and the case has no condensate: there is no density whose gradient could supply the $\nabla\beta$.

**The contrast with the no-force case.** There, $g_{4}=0$ and each of the fifteen abelian vorticities is the curl
of an abelian potential, so fifteen independent Clebsch pairs exist. The two leaves differ by exactly the term
that makes the non-abelian vorticity non-integrable, and the fluid chart shows it before any amplitude does.

**What the article claims instead.** Not a decomposition but a count: fifteen vorticities, forty-five components,
three transport equations each, one source, and no scalar chart. The fluid is described by its fields and not by
potentials.

## The Energy Flux

**The fifteen Poynting vectors.** Each generator has its own, $S_{a,\imath}=\epsilon_{\imath\jmath k}E_{a,\jmath} B_{a,k}$,
and the total flux is their sum. With no scalar there is no scalar contribution to the stress tensor at
tree level, so the flux is the gauge and fermion parts and nothing else.

**The fermion's part.** The Dirac stress tensor, $\tfrac{i}{2}\bar\xi\gamma_{(\imath} \overleftrightarrow{D}_{\jmath)}\xi$,
traceless at tree level because the fermion is massless. Its tracelessness is
the fluid's tree-level radiation equation of state read locally.

**The conservation.** $\partial_{\imath}T^{\imath\jmath}=0$ holds on shell and is the fluid's energy continuity;
at one loop the trace is the anomaly's, with $b_{0}=12$, and the conservation survives because the anomaly is a
total derivative's coefficient and not a source.

**What the flux is not.** It is not a heat flux: there is no temperature gradient in the fluid's equations. The
temperature of *The Thermodynamics* is a boundary condition on the state and not a field in the fluid.

## The Continuity

**The covariant statement.**

$$
\sum_{\imath}D_{\imath}j_{a,\imath}=0,
\qquad
\sum_{\imath}\varepsilon_{\imath}D_{\imath}E_{a,\imath}=g_{4}j_{a,t}.
$$

The first is the current's conservation and the second is the sourced Gauss law; the two are one statement about
the fluid's source, read twice.

**The ordinary statement.** The ordinary divergence does not vanish, because the covariant one carries the
commutator. The case has no condensate whose charge could close ordinarily, so the failure is total: there is no
conserved ordinary charge anywhere in the fluid.

**The contrast with the no-force case.** There, $g_{4}=0$ and fifteen ordinary continuities appear. Here the
coupling is on and no ordinary continuity exists. The two leaves sit at opposite ends of the same equation.

**The weight.** $\varepsilon_{\imath}$ is the parent's, and the weighted divergence is the one the parent's fluid
uses; no convention moves because a field left.

## The Equation of State

**What it is.** The relation between the fluid's pressure and its energy density, read from the action's
translation invariance: at tree level the gauge–fermion fluid is radiation-like, $p=\epsilon/3$.

**Why it is the same as the parent's at tree level.** Because the parent's tree-level equation of state is also
radiation-like; the scalar's contribution is a separate term and its absence changes the count of degrees of
freedom, not the relation.

**What it is not.** It is not the case's thermodynamics, which is *The Thermodynamics*'s; the equation of state is
the fluid's closure and the thermodynamics is the bath's.

**The trace.** Vanishes at tree level and is the anomaly's at one loop, with the coefficient $b_{0}=12$; the
fluid's trace is the same object as the coefficient article's.

## What the Article Does Not Do

It does not derive the vorticity potentials, which is [the $\mathrm{SU}(4)$ fluid
article](../articles_physics/su4-fluid-equations-from-the-primordial-action.html)'s. It does not state the
thermodynamics, which is *The Thermodynamics*'s. It does not derive the fermion current's properties, which is
the parent's. And it does not claim a condensate, because there is none.

## Checks

1. Fifteen vorticities, self-transporting, nonlinear: $g_{4}\neq0$.
2. One source: the fermion current $j_{a,\imath}$; no condensate current.
3. Covariant continuity; no ordinary continuity.
4. Sourced Gauss law, $\sum\varepsilon_{\imath}D_{\imath}E_{a,\imath}=g_{4}j_{a,t}$.
5. Radiation-like equation of state at tree level; the trace is the anomaly's.
6. The no-force leaf is the complementary deletion: it keeps the condensate and loses the coupling.
7. Fifteen constraints, forty-five evolution equations; no scalar charge in the Gauss law.
8. No baroclinic term, no Clebsch pair, no frozen-in vorticity: the non-abelian term forbids all three.
9. Fifteen Poynting vectors; the Dirac stress tensor is traceless at tree level.

## Summary

The case's fluid is the parent's with the condensate removed and the fermion current promoted: fifteen
self-transporting vorticities, one source, one covariant continuity and one sourced Gauss law, and no ordinary
conservation anywhere. It is the simplest fluid in the primordial tree — one species, one source, one failure —
and it is the fluid that matches the QCD fluid's structure most closely, with $\mathrm{SU}(4)$ instead of
$\mathrm{SU}(3)$ and four Dirac fields instead of six flavours. The second chart the parent had is gone, and the
article's whole content is what a fluid is when only the gauge field and its source remain.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\vec E_{a}$ | the electric field of the fifteen connections |
| $\partial\!\cdot\!X_{a}$ | the weighted divergence |
| $j_{a,\imath}$ | the fermion current, the fluid's only source |
| $\sum D_{\imath}j_{a,\imath}=0$ | the covariant continuity |
| $g_{4}j_{a,t}$ | the Gauss law's source |

## Further Reading

- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action: Fifteen Vorticities, a Four-Component Condensate and One Covariant Continuity](su4-fluid-equations-from-the-primordial-action.html). The derivation.
- [The Fluid Equations of the Case With No Force: Fifteen Passive Vorticities, One Decoupled Frame and Fifteen Ordinary Continuities](the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.html). The complementary leaf.
- [The QCD Fluid: The Gluon, Quark and Condensate Charts and the Multi-Fluid Rule](the-qcd-fluid-the-gluon-quark-and-condensate-charts-and-the-multi-fluid-rule.html). The below-$\mathrm{VR}$ analogue.
- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html). The method.
- [The Thermodynamics of the No-Scalar Case: Forty-Six Degrees of Freedom, a Radiation Equation of State and a Trace That Is Purely Quantum](the-thermodynamics-of-the-no-scalar-case.html). The closure.
