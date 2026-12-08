# __The Force on a Trajectory in the No-Scalar Case: The Two Wong Terms and No Scalar Force__

----> <a
href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-no-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What force does the case exert on a trajectory, and how does the trajectory's charge move?

**The answer.**

$$
\boxed{\;\frac{\mathrm d p_{\imath}}{\mathrm d s}=g_{4}\sum_{a}Q_{a}(s)F_{a,\imath\jmath}\dot r^{\jmath},
\qquad
\frac{\mathrm d Q_{a}}{\mathrm d s}=-g_{4}\sum_{b,c}f_{abc}\dot r^{\jmath}A_{b,\jmath}Q_{c}.\;}
$$

Two Wong terms: the Lorentz-like term that changes the momentum and the precession term that changes the charge.
There is no third term, because there is no scalar force.

**What a "force law" is here.** A trajectory is a curve $r^{\jmath}(s)$ with a charge vector $Q_{a}(s)$ in the
adjoint, and the two equations say how the pair evolves in a prescribed connection. The first is the
generalisation of the Lorentz force to a non-Abelian charge; the second says that the charge is parallel-
transported along the curve, so that a charge that starts colour-aligned does not stay aligned.

**Why the case has exactly two terms.** In the parent the trajectory also feels the scalar: a term
$\propto\operatorname{tr}(Q\Xi)$ and a term from the potential's gradient, and the charge's precession has a
scalar contribution through the covariant derivative of $\Xi$. The case has no $\Xi$, so both are absent, and
what remains is the gauge force alone.

**Position.** Sixth article of *Biquaternion Universe Primordial Model No-Scalar*. It states the two terms and
defers the derivation to [the primordial force law
article](../articles_physics/the-primordial-force-law-and-the-two-wong-terms.html), the fermion classification
to *The Fields and Admissible Terms* and the fluid reading to *From the Element to the Fluid Equations*.

## The First Term

**The Lorentz term.**

$$
\frac{\mathrm d p_{\imath}}{\mathrm d s}=g_{4}\sum_{a}Q_{a}(s)F_{a,\imath\jmath}\dot r^{\jmath}.
$$

It has the same shape as the Abelian Lorentz force, with the charge promoted to a vector in the adjoint and the
field strength promoted to a matrix in the adjoint. The contraction $\sum_{a}Q_{a}F_{a,\imath\jmath}$ is the
colour-electric and colour-magnetic field the trajectory sees, projected on its own charge.

**What it conserves.** The gauge-invariant norm $\sum_{a}Q_{a}Q_{a}$ is conserved by the pair of equations, and
the momentum's change is orthogonal to the four-velocity in the massless limit. Nothing else is conserved: there
is no scalar charge to conserve, and no potential energy to trade with.

**What it does not have.** No mass term, because the trajectory is a probe and its mass is a parameter of the
probe and not of the case; no scalar coupling, because there is no scalar; and no gradient term, because there
is no potential.

## The Second Term

**The precession.**

$$
\frac{\mathrm d Q_{a}}{\mathrm d s}=-g_{4}\sum_{b,c}f_{abc}\dot r^{\jmath}A_{b,\jmath}Q_{c}.
$$

It is the parallel transport of the charge in the adjoint: $Q$ is a vector in the fifteen-dimensional space and
the connection moves it, exactly as $D_{\imath}$ moves a matter field. The eighty nonzero brackets are the whole
of the term.

**Why it is not optional.** Without it the pair of equations would not be gauge-covariant: a gauge
transformation would rotate $Q$ at one point and not at the next, and the Lorentz term would not transform as a
vector. The precession is what makes the charge a section of a bundle rather than a list of numbers.

**What it implies.** A charge that is initially in one colour direction will, on a generic curve, populate all
fifteen. That is the non-Abelian statement that colour is not a set of conserved charges but a rotating frame.

## What the Case Does Not Have

**No scalar force.** The parent's trajectory feels $\partial V/\partial\Xi^{\dagger}$ and the scalar's
contribution to the charge's precession. The case has neither, because the potential's gradient is absent and
the scalar's covariant derivative is absent.

**No mass-dependent term.** The trajectory's mass is the probe's, and the case has no Higgs mechanism to give it
one. In the parent a trajectory crossing a scalar background could change its mass; here there is no background
to cross.

**No fifth force.** There is no scalar-mediated force between two trajectories, because there is no scalar to
mediate it. The case's force is the gauge force and nothing else, which is the statement that the case's
macroscopic limit is a gauge plasma and not a scalar–tensor theory.

## What a Probe Is, and What It Is Not

**The test object.** A trajectory is a prescribed curve with a prescribed charge, evolved in a connection the
trajectory does not modify. The connection is the case's solution, and the trajectory is a probe: no back-
reaction, no radiation, no self-force.

**Why the case needs the notion.** Because the case's own fields are all massless, there is no particle in the
action to follow. The probe is the classical limit of a quantum colour charge, and the limit is the Wong pair.
The article states the limit and does not derive the quantum charge.

**The masslessness's consequence.** A massless probe follows a null curve, and the parameter $s$ is an affine
one. The force's first term then has $\dot r^{2}=0$, so the momentum's change is orthogonal to the curve and the
trajectory stays null: the case's force does no work on a null probe. That is a statement about the masslessness
and not about the gauge group.

**What the probe is not.** It is not a solution of the case's field equations, not a soliton, and not a particle
of the spectrum. The spectrum's states are the plane waves of *The Solutions*; the probe is a device for reading
the force law, and the two objects belong to different articles.

## The Invariants of the Charge

**The quadratic Casimir.** $\sum_{a}Q_{a}Q_{a}$ is conserved: differentiating and using the precession gives
$2g_{4}\sum_{a,b,c}f_{abc}Q_{a}Q_{c}\dot r^{\jmath}A_{b,\jmath}=0$, because $f_{abc}$ is antisymmetric while
$Q_{a}Q_{c}$ is symmetric.

**The cubic invariant.** For $\mathrm{SU}(4)$ the ring of invariant polynomials has a cubic generator,
$d_{abc}Q_{a}Q_{b}Q_{c}$ with $d_{abc}=\operatorname{tr}(t_{a}\{t_{b},t_{c}\})$, and it too is conserved, for the
same reason: the precession is an adjoint rotation and every invariant of the orbit is fixed.

**Why the invariants matter.** They are the labels of the trajectory's colour state, and their constancy is the
statement that the precession rotates the charge without changing which orbit it lives on. A charge in the
maximal torus stays on the maximal torus's orbit; a charge with a generic direction stays generic.

**What is not conserved.** The individual components $Q_{a}$: they precess, and the precession is the article's
second term. The contrast is the whole content of *colour is not a set of conserved charges*.

## Two Backgrounds, Solved

**A constant abelian-like background.** Take $A_{a,\imath}$ constant and commuting, so the commutator vanishes.
The precession's right-hand side is zero and $Q$ is constant; the trajectory is the Lorentz force's with a fixed
charge vector. The case's non-abelian content is invisible in this background, which is why it is the wrong
example for the precession and the right one for the Lorentz term.

**A plane wave.** Take $A_{a,\imath}=\varepsilon_{a,\imath}f(k\!\cdot\!r)$ with $k^{2}=0$ and $k\!\cdot\! \varepsilon_{a}=0$.
The transport's generator is $\dot r^{\jmath}A_{b,\jmath}$, and on a null trajectory parallel
to $k$ the contraction $k^{\jmath}A_{b,\jmath}$ vanishes in the light-cone gauge. The charge is then constant
along the curve, and the trajectory is the classical null geodesic of the wave. The example is the case's
cleanest exact solution of the pair, and it is the one the eikonal approximation uses.

**What the two backgrounds teach.** The precession needs a field that varies along the curve and has a component
the curve can feel; the plane wave's transversality removes both conditions at once. The case's charge transport
is therefore a statement about generic backgrounds and not about all of them.

## The Quantum Charge and the Classical Limit

**The correspondence.** The Wong pair is the classical limit of a quantum colour charge: $Q_{a}$ is the
expectation of the generator in a coherent state, and the precession is the Heisenberg equation's classical
shadow. The case inherits the correspondence unchanged, because the fermion representation did not move.

**What the limit drops.** Spin, the anomalous moment, and the interference between colour orientations. The case
has no Yukawa coupling to generate an anomalous moment, so the dropped terms are the Standard Model's and not the
case's.

**What the limit keeps.** The adjoint index, the eighty brackets and the coupling. The three are the case's force
law's whole structure, and they are the same three the amplitudes use.

**The eikonal's use.** In the high-energy limit the scattering amplitude exponentiates a phase built from the
trajectory's charge transport along two nearly lightlike lines. The case's eikonal is therefore the Wong pair read
at small angles, and its colour factor is the Casimir of the exchanged representation — the same number as the
applications article's elastic table.

## The Covariant Conservation, Read on a Trajectory

**The current.** The trajectory's charge defines a current $j_{a,\jmath}(r)=\int\mathrm ds\;Q_{a}(s) \dot r_{\jmath}\delta^{4}(r-r(s))$,
and the two Wong equations are exactly the statement that this current is
covariantly conserved: $\sum_{\jmath}D_{\jmath}j_{a,\jmath}=0$.

**Why this is the same statement as the field equation's.** The field equation's consistency required
$\sum_{\jmath}D_{\jmath}j_{a,\jmath}=0$; the trajectory's equations are the characteristic equations of that
conservation law. So the force law and the field equation are two readings of one identity, and the case's
identity has no scalar term.

**What the reading buys.** It says that the force law is not an independent postulate: it is what the
conservation of the current means for a point charge. The article states it and does not re-derive it.

## What the Article Does Not Do

It does not derive the two terms from the action, which is [the primordial force law
article](../articles_physics/the-primordial-force-law-and-the-two-wong-terms.html)'s. It does not classify the
trajectories' charges, which is *The Fields and Admissible Terms*'s. It does not read the force as a fluid, which
is *From the Element to the Fluid Equations*'s. And it does not compute a scattering cross section, which is *The
Diagram and the Cross Section*'s.

## Checks

1. Two terms: the Lorentz term and the precession term; no third.
2. One coupling $g_{4}$ in both terms.
3. $\sum_{a}Q_{a}Q_{a}$ is conserved by the pair.
4. The precession is the adjoint parallel transport; the eighty brackets are its whole content.
5. No scalar force, no potential gradient, no mass-dependent term.
6. The trajectory's current is covariantly conserved, and the Wong equations are its characteristics.
7. A null probe stays null: the force does no work on it, because $\dot r^{2}=0$.
8. $\sum Q_{a}Q_{a}$ and $d_{abc}Q_{a}Q_{b}Q_{c}$ are conserved; the components $Q_{a}$ are not.
9. In light-cone gauge a plane wave transports no charge: $k^{\jmath}A_{b,\jmath}=0$.
7. The force law and the field equation are two readings of one identity.

## Summary

The case's force law is the pair of Wong equations: the Lorentz-like term that changes the momentum and the
precession term that parallel-transports the charge in the adjoint. One coupling sits in both, the charge's norm
is conserved, and the two equations are the characteristic equations of the current's covariant conservation.
There is no scalar force, no potential gradient and no mass-dependent term, because the case has no scalar: the
parent's two scalar terms are absent and not zeroed, and the case's force is the gauge force alone.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Q_{a}(s)$ | the trajectory's charge in the adjoint |
| $F_{a,\imath\jmath}\dot r^{\jmath}$ | the colour field projected on the charge |
| $f_{abc}$ | the structure constants, the precession's coefficients |
| $j_{a,\jmath}$ | the trajectory's current |
| $\sum_{\jmath}D_{\jmath}j_{a,\jmath}=0$ | the conservation the Wong equations express |

## Further Reading

- [The Primordial Force Law: Differentiating the Guidance Equation, and the Two Wong Terms](the-primordial-force-law-and-the-two-wong-terms.html). The derivation of the two terms.
- [The Force on a Trajectory in QCD: The Wong Equation and the Limit of the Probe](the-force-on-a-trajectory-in-qcd-the-wong-equation-and-the-limit-of-the-probe.html). The same two terms in QCD.
- [Classification of the Fermions in the Primordial Model: Eight Weyl Fields, Four Dirac Fermions, Closed Under $C$ and $CP$](classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html). What carries the charge.
- [The Fluid Equations of the No-Scalar Case: Fifteen Vorticities, a Fermion Current and No Condensate](the-fluid-equations-of-the-no-scalar-case.html). The same content read as a fluid.
