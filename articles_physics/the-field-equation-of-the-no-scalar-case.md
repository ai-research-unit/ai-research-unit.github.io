# __The Field Equation of the No-Scalar Case: The Yang–Mills Equation With a Fermion Current and the Massless Dirac Equation__

----> <a
href="../articles_physics_simplified/the-field-equation-of-the-no-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What equations does the two-row action produce when it is varied?

**The answer.**

$$
\boxed{\;\sum_{\imath}D_{\imath}F_{a,\imath\jmath}
=g_{4}i\sum_{f}\bar\xi_{f}\,\vec e_{\jmath}t_{a}\xi_{f}\,\vec e_{\mathrm{spt}(\jmath)},
\qquad
\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\xi_{f}=0,
\qquad
\sum_{[\imath}D_{\jmath}F_{a,\kappa\lambda]}=0.\;}
$$

Two equations and an identity: the Yang–Mills equation with the fermion current as its only source, the
massless Dirac equation, and the Bianchi identity. There is no scalar equation, because there is no scalar.

**What the two equations share.** One coupling. The current's coefficient is $g_{4}$ and the covariant
derivative's is $g_{4}$, so the equation that says how matter sources the connection and the equation that says
how the connection moves the matter are the same number. That is what one coupling means at the level of the
equations, and it is the reason the case has a single Ward identity rather than a family of them.

**Position.** Fourth article of *Biquaternion Universe Primordial Model No-Scalar*. It states the equations and
the current and defers the variation itself to [the tree-level field-equations
article](../articles_physics/the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html),
the solutions to *The Solutions* and the identities to *The Gauge Identity, the Anomaly and the Axioms*.

## The Connection Equation

**The variation.** Varying $\mathcal L_{1}$ with respect to $A_{a,\jmath}$ gives $\sum_{\imath}D_{\imath} F_{a,\imath\jmath}$,
the covariant divergence of the curvature, with no scalar contribution because
$\mathcal L_{1}$ contains no scalar. Varying $\mathcal L_{2}$ gives the current: the fermion bilinear
$i\bar\xi\,\vec e_{\jmath}t_{a}\xi\,\vec e_{\mathrm{spt}(\jmath)}$, multiplied by $g_{4}$ from the vertex.

**The equation.**

$$
\sum_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}j_{a,\jmath},
\qquad
j_{a,\jmath}=i\sum_{f}\bar\xi_{f}\,\vec e_{\jmath}t_{a}\xi_{f}\,\vec e_{\mathrm{spt}(\jmath)}.
$$

The left side is the parent's: the same covariant divergence, the same fifteen components, the same eighty
brackets hidden inside the commutator $D_{\imath}F=\partial_{\imath}F+g_{4}[A_{\imath},F]$. The right side is
the case's: one current and no other term. In the parent the right side also carries the scalar's contribution,
$\sum_{b,c}f_{abc}\operatorname{tr}(\Xi^{\dagger}t_{b}\Xi t_{c})$ and the quartic's field-dependent pieces;
those are absent here, not zero.

**The nonlinearity.** The equation is nonlinear twice over. The curvature contains $A^{2}$, so the divergence
contains $A^{3}$; the covariant derivative contains $A$, so the divergence contains $AF$ and hence $A^{3}$ again.
The nonlinearity is the gauge field's own and is untouched by the deletion, which is why the case is not a free
theory and why its solutions include the instanton.

**The consistency.** Taking the covariant divergence of the equation gives zero on the left, because
$\sum_{\imath\jmath}D_{\imath}D_{\jmath}F_{\imath\jmath}=0$ by the Bianchi identity and the antisymmetry of
$F$. On the right it gives $\sum_{\jmath}D_{\jmath}j_{a,\jmath}=0$: the current is covariantly conserved by the
equation of motion. The conservation is not an assumption and not a separate equation; it is what the identity
forces.

## The Equation in the Vector Potential

**The expansion.** Substituting $F=\partial A-\partial A+g[A,A]$ into the connection equation gives

$$
\Box A_{a,\jmath}-\partial_{\jmath}\sum_{\imath}\partial_{\imath}A_{a,\imath}
+g_{4}\sum_{b,c}f_{abc}\Bigl(2A_{b,\imath}\partial_{\imath}A_{c,\jmath}
-A_{b,\imath}\partial_{\jmath}A_{c,\imath}+g_{4}A_{b,\imath}A_{c,\imath}A_{d,\jmath}\Bigr)
=g_{4}j_{a,\jmath},
$$

three terms of increasing power in $A$ and one source. The first two lines are the abelian wave operator
projected transverse; the rest is the self-interaction.

**The gauge choice.** In the de Donder gauge $\sum_{\imath}\partial_{\imath}A_{a,\imath}=0$ the second term
vanishes and the equation becomes a wave equation with a nonlinearity: hyperbolic, with the constraint
$\sum_{\imath}\partial_{\imath}A_{a,\imath}=0$ imposed on the initial data. The split is the standard one: a
hyperbolic evolution and an elliptic constraint, and the case's constraint is the Gauss law of *The Fluid
Equations*.

**The count of data.** Sixty components of $A$ and sixty conjugate momenta make a phase space of a hundred and
twenty. The first-class constraints are thirty — the fifteen Gauss laws and their fifteen conjugates — and each
removes a pair, so sixty phase-space dimensions survive: thirty configurations, two per generator. The count is
the spectrum's thirty, reached canonically, and the two readings agree.

**Why the non-abelian terms matter at all orders.** Each power of $A$ carries a factor of $g_{4}$ and a structure
constant, so the equation's nonlinearity is not a small correction but the whole of the self-interaction. A
solution that sets the commutator to zero is a solution of the abelian equation and not a generic one, which is
why the plane waves of *The Solutions* are exact only in the sense of the linearised problem on a trivial
background.

## The Current

**What the current is.** $j_{a,\jmath}=i\sum_{f}\bar\xi_{f}\,\vec e_{\jmath}t_{a}\xi_{f}\,\vec e_{\mathrm{spt}(\jmath)}$ is the fermion's
colour current in the adjoint. The fifteen components are the fifteen generators' read on the eight Weyl
fields; the sum over $f$ runs over the eight, and the sixteen states enter through the bilinear.

**What the current is not.** It is not the Noether current of a global symmetry of the gauge group — that
current is identically zero because the symmetry is local — and it is not the energy-momentum tensor. It is the
source of the connection's equation, and the covariant conservation is its only conservation law.

**The absence of a scalar current.** The parent's current has a scalar piece, because $\Xi$ carries the adjoint
index through its commutator with $t_{a}$ and its covariant derivative contributes. The case's current has no
such piece: the fifteen components are the fermion's alone, and the sum over $f$ is the whole of the sum.

**The current and the trajectory.** The current is what a trajectory rides, in the sense of *The Force on a
Trajectory*: the Wong equation's right side is built from $j$, and the trajectory's charge precesses in the
adjoint. The article states the current here and does not differentiate it.

## The Energy-Momentum's Conservation

**The tensor.** $\Theta_{\imath\jmath}=F_{a,\imath\kappa}F_{a,\jmath}^{\ \ \kappa}-\tfrac14g_{\imath\jmath} F_{a,\kappa\lambda}F_{a}^{\ \kappa\lambda}+\tfrac{i}{2}\bar\xi\,\vec e_{(\imath}\overleftrightarrow{D}_{\jmath)}\xi\,\vec e_{\mathrm{spt}(\jmath)}$, the gauge and fermion parts and no scalar part.

**The divergence.** $\sum_{\jmath}\partial_{\jmath}\Theta_{\imath\jmath}=0$ on shell: the gauge part's
divergence is the connection equation contracted with $F$, and the fermion part's is the Dirac equation
contracted with $\vec e_{(\imath}\overleftrightarrow{D}_{\jmath)}\vec e_{\mathrm{spt}(\jmath)}$. The two cancel because the current is the source of the first and the bilinear of the
second.

**The trace.** Vanishes at tree level: the gauge part's trace is $(1-\tfrac44)F^{2}=0$ in four dimensions, and
the massless fermion's is zero. At one loop the trace is the anomaly's, $\propto b_{0}F^{2}$, which is the
statement that the classical scale invariance is broken by the regulator and not by a mass.

**What the scalar would have added.** A term $\partial_{\imath}\Xi\,\partial_{\jmath}\Xi$ and a potential's
$g_{\imath\jmath}V$; the second would have made the trace nonzero at tree level whenever $V\neq0$, and the
parent's trace is therefore not zero even classically. The case's tree-level tracelessness is the deletion's,
and it is the cleanest classical statement the case has.

## The Symmetries of the Equation

**Gauge.** Local $\mathrm{SU}(4)$: the equation is covariant, and the current transforms in the adjoint. The
symmetry is the parent's and is not broken by the deletion; there is no expectation value to break it.

**Poincaré.** The equation is Lorentz invariant and translation invariant; the metric is the unit one and the
indices are all low, so the invariance is the axioms'.

**Scale.** Invariant at tree level: $A\to\lambda A$ with $r\to r/\lambda$ leaves the equation unchanged because
$g_{4}$ is dimensionless and there is no mass. The invariance is exact classically and anomalous at one loop,
with the coefficient $b_{0}=12$.

**Discrete.** $C$, $P$ and $T$ are separately conserved, because the content is vector-like: four Dirac fields
transform among themselves under each, and no Yukawa coupling breaks any of the three. The axial
$\mathrm{U}(1)_{A}$ is the only classical symmetry that the quantum theory breaks, and it is broken by the
measure.

**What the symmetry list buys.** It is the case's selection rules: a process that would violate $C$, $P$ or $T$
has zero amplitude, and a process that would violate the axial charge has an amplitude proportional to the
anomaly. The list is short, exact and the parent's.

## The Fermion Equation

**The equation.**

$$
\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\xi_{f}=0 .
$$

It is the massless Dirac equation in the corpus's convention: the $\varepsilon$-weighted frame-basis-operator contraction, the
covariant derivative with $t_{a}$ on the fundamental, and no mass term. The masslessness is a value and not a
protection: the mass structure exists and its coefficient is the declared zero.

**Linearity.** For a fixed connection the equation is linear in $\xi_{f}$, and the eight fields do not mix: the
only thing that couples them is the connection, which is a background for the equation and a dynamical field for
the system. There is no Yukawa matrix to mix the copies, because there is no scalar.

**The conjugate.** The equation for $\bar\xi_{f}$ is the conjugate equation with $-t_{a}^{*}$ in the derivative;
the two are not independent, and the fermion's eight fields are four Dirac fields, each pair closing under
conjugation.

**The chiral structure.** Each Weyl field has a definite chirality and the massless equation preserves it; the
two chiralities are coupled only by the mass term, which is zero. So the fermion's chirality is a good quantum
number of the equation, and the axial symmetry of the phase is the statement of that.

## The Bianchi Identity

**The identity.**

$$
\sum_{[\imath}D_{\jmath}F_{a,\kappa\lambda]}=0 .
$$

It is the Jacobi identity of the covariant derivative, written on the curvature: $[D,D]F=0$ in the appropriate
antisymmetrisation. It contains no matter and no coupling beyond the one inside $D$.

**Why it is unchanged.** The identity follows from the curvature's definition, $F=[D,D]$, and not from the
content. Deleting the scalar deletes no term in $[D,D]$ and changes no structure constant, so the identity is
the parent's, character for character. The same is true of the algebraic Bianchi identity
$\sum_{[\imath}F_{\jmath\kappa]}=0$, which is a statement about the potential.

**What it is for.** It gives the conservation of the current (above), it makes the curvature's degrees of freedom
count correctly — fifteen potentials minus fifteen Gauss laws — and it is the reason the equation's left side is
identically divergenceless. The article states it and uses it once.

## What Is Absent

**The scalar equation.** The parent's third equation,
$\sum_{\imath}D_{\imath}D_{\imath}\Xi+\partial V/\partial\Xi^{\dagger}=\mathcal Y$, is absent. Not zero: the
field it is written in does not exist. Its source $\mathcal Y$ — the Yukawa bilinear — is absent with it, and
the potential's gradient is absent with it.

**The scalar's contribution to the connection equation.** The parent's current has the scalar's piece; the case's
does not. The difference is not a small term to be estimated: it is a whole class of terms, and it is the reason
the case's equation is the standard Yang–Mills equation rather than a sourced one with two sources.

**The would-be Goldstone equation.** There is no equation for a phase direction, because there is no condensate
to expand around. The fermion bilinear's phase is not a field of the case; it is an order parameter of a phase
the case does not describe.

## The Four Families, Named and Not Solved

**What the parent's article establishes.** That the coupled system is exact in four families: connections at any
amplitude, the scalar alone, the fermions in a prescribed connection, and the coupled system never. The case
inherits the first and the third and loses the second, because there is no scalar to be alone.

**What survives in the case.** Connections at any amplitude: a pure-gauge configuration solves the equation with
$j=0$, and a self-dual configuration solves it with $j=0$ as well. Fermions in a prescribed connection: any
solution of the Dirac equation in a fixed background is exact for the fermion equation. The coupled system:
still never exact, because the current back-reacts.

**What the article does not do.** It does not solve the equations. The solutions are *The Solutions*'s subject,
and the four families' derivation is the parent's article's.

## What the Article Does Not Do

It does not derive the variation, which is [the tree-level field-equations
article](../articles_physics/the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html)'s.
It does not solve the equations, which is *The Solutions*'s. It does not prove the Ward identity, which is *The
Gauge Identity, the Anomaly and the Axioms*'s. And it does not discuss the guidance equation, which is *The
Force on a Trajectory*'s.

## Checks

1. The connection equation is sourced by the fermion current alone.
2. One coupling: $g_{4}$ multiplies both the current and the covariant derivative.
3. The current is fifteen-dimensional, $i\sum_{f}\bar\xi_{f}\,\vec e_{\jmath}t_{a}\xi_{f}\,\vec e_{\mathrm{spt}(\jmath)}$.
4. The left side is identically divergenceless by the Bianchi identity.
5. The current is covariantly conserved, $\sum_{\jmath}D_{\jmath}j_{a,\jmath}=0$, by the equation of motion.
6. The fermion equation is the massless Dirac equation; no mass term, no Yukawa mixing.
7. The Bianchi identity is the parent's, unchanged, because it is the curvature's definition.
8. The scalar equation is absent, not zero; its source and its potential's gradient are absent with it.
9. Connections at any amplitude and fermions in a prescribed background remain exact; the coupled system does
not.

## Summary

The case's field equations are the Yang–Mills equation with the fermion current as its only source, the massless
Dirac equation, and the Bianchi identity. One coupling ties the source to the covariant derivative, the current
is the fermion's alone, and the current's covariant conservation is forced by the identity rather than assumed.
The scalar equation is absent and not zeroed, and with it the scalar's contribution to the connection equation,
the Yukawa source and the potential's gradient. Of the parent's four exact families, two survive — connections
at any amplitude and fermions in a prescribed connection — and the coupled system remains the one that is never
exact.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $D_{\imath}F_{a,\imath\jmath}$ | the covariant divergence of the curvature |
| $j_{a,\jmath}$ | $i\sum_{f}\bar\xi_{f}\,\vec e_{\jmath}t_{a}\xi_{f}\,\vec e_{\mathrm{spt}(\jmath)}$, the fermion current |
| $\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}$ | the corpus's massless Dirac operator |
| $\sum_{[\imath}D_{\jmath}F_{\kappa\lambda]}$ | the Bianchi identity |
| $\mathcal Y$ | the parent's Yukawa source, absent here |

## Further Reading

- [The Tree-Level Field Equations Above $M_{\mathrm{VR}}$: One Sourced System and Four Families That Are Exact](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html). The variation and the four families.
- [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html). The connection equation's own article.
- [The Field Equations of the Standard Model: Yang–Mills, Dirac and Klein–Gordon on Its Own Fields](the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html). The same three equations in the Standard Model's setting.
- [The Fermion–Connection Pieces Above $M_{\mathrm{VR}}$: One Lorentz Structure, Two Blocks and One Untouched Index](the-fermion-connection-pieces-above-m-c-one-lorentz-structure-two-blocks-and-one-untouched-index.html). The current's structure.
- [The Solutions of the No-Scalar Case: Fifteen Plane Waves, Eight Weyl Fields and the Instanton](the-solutions-of-the-no-scalar-case.html). What the equations solve to.
