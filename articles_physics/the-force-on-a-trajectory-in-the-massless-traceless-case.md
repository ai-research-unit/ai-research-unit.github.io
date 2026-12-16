# __The Force on a Trajectory in the Massless-Traceless Case: The Parent's Wong Terms and a Massless Traceless Block__

----> <a href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The guidance equation carries the fields a trajectory moves through, together with the
charges it carries. Which of them change when $\mu_{\Xi}=0$?

**The answer.**

$$
\boxed{\;\text{the two Wong terms are the parent's unchanged; the only change is the scalar's contribution, which loses its linear term and becomes purely quartic.}\;}
$$

**The three statements.** The connection sector is untouched, so both Wong terms — the Lorentz force with the
matrix-valued charge and the precession of the charge — keep the parent's form. The fermion mass matrix is the
parent's, evaluated at the case's background. The scalar's contribution to the force is $-\partial V/\partial\Xi$,
and at $\mu_{\Xi}=0$ that derivative has no term linear in $\Xi$: the force a fifteen exerts vanishes at the
origin and grows as $\xi^{3}$.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$, in the guidance picture and not in a quantised one.
The derivation of the Wong system is the parent's.

**Position.** A connector of *Biquaternion Universe Primordial Model Massless-Traceless*. It states the two
surviving Wong terms and the one changed contribution, and defers the derivation.

## The Wong System

A trajectory carries a position $x_{\imath}(\tau)$, a velocity $u_{\imath}$, and a matrix-valued charge $Q$ in the
fundamental. The parent's system is

$$
\frac{dQ}{d\tau}=-ig_{4}\bigl[A_{\imath}u_{\imath},Q\bigr],
\qquad
\frac{d}{d\tau}\bigl(mu_{\imath}\bigr)=g_{4}\operatorname{tr}\bigl(QF_{\imath\jmath}\bigr)u_{\jmath}
+\partial_{\imath}\bigl(\text{scalar contribution}\bigr),
$$

and the two displayed terms are the two Wong terms: the first is the precession of the charge in the
background connection, the second is the Lorentz force with that charge. Both are built from $g_{4}$, $A_{\imath}$
and $F_{\imath\jmath}$ and from no scalar coefficient, so neither changes at $\mu_{\Xi}=0$. The eighty brackets that
make the precession non-abelian are present because the group is $\mathrm{SU}(4)$ with fifteen generators.

**Why nothing changes here.** The deletion is in row $4$, the scalar's traceless mass. The connection's
equation, the curvature and the coupling are rows $1$–$3$ and are untouched. A trajectory's charge precesses
because the connection is non-abelian, and that is as true at $\mu_{\Xi}=0$ as at the parent.

## The Mass the Trajectory Carries

The trajectory's mass terms are the fermion's, and the fermion mass matrix is the parent's:

$$
\mathbb M(\Xi)=y\,\Xi_{0}+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
m_{i}=y\xi\lvert u_{i}\rvert+4y't\ \ \text{on}\ \Xi=t\mathbb 1+\xi\mathsf U_{\mathrm{dir}} .
$$

**At $\Xi=0$ every $m_{i}$ vanishes.** A trajectory in the symmetric phase is massless, and its acceleration is
therefore purely a gauge acceleration. This is the parent's statement at the symmetric point; the case inherits
it and does not weaken it, because neither Yukawa row moved.

**The mass is not the scalar's mass.** A reader may confuse the two. $m_{i}$ is the fermion's, built from $y$
and the scalar's value; $\mu_{\Xi}$ was the scalar's, built from the potential. The case deletes the second and
keeps the first, so a trajectory can be massive while the fifteen are massless — and at $\Xi=0$ both statements
are trivially true.

## The Scalar's Contribution

The scalar exerts a force through $-\partial V/\partial\Xi$, and the case's potential has no linear term:

$$
-\frac{\partial V}{\partial\Xi}\Big|_{\imath_{\Xi}=0}
=-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1
-2\lambda_{1}\Xi^{3}-2\lambda_{2}\operatorname{tr}(\Xi^{2})\Xi-\dots
$$

Three statements follow, and each is checkable:

- **At $\Xi=0$ the force vanishes.** Every term is at least linear in $\Xi$ with a coefficient that vanishes at
  the origin, so the symmetric configuration exerts no scalar force. In the parent the term $-\mu_{\Xi}\Xi$ was
  nonzero at every $\Xi\neq0$ and produced a restoring force towards the origin; the case has no such term.
- **The fifteen's force is cubic.** For a traceless background the leading term is $-2\lambda_{1}\Xi_{0}^{3}-2\lambda_{2}\operatorname{tr}(\Xi_{0}^{2})\Xi_{0}$,
  which is $O(\xi^{3})$: weak at small amplitude, and with no scale in it.
- **The trace's force is linear and massive.** The term $-\mu_{s}s\,\mathbb 1$ is a linear restoring force with
  range $1/(4\mu_{s})$, so the trace pulls a trajectory towards $s=0$ over that range and the fifteen do not.

**What this means for a condensate.** A trajectory that starts at rest at $\Xi=0$ stays there: the scalar force
is zero, and there is no classical instability. A trajectory displaced into a flat manifold stays there at tree
level, because the force vanishes along it. So the classical guidance picture has no preferred amplitude and no
preferred direction: exactly the statement the potential made, in the language of forces.

## The Wong Equations, Written Out

**The system.** A coloured trajectory $x_{\imath}(\tau)$ with charge $Q=Q_{a}t_{a}$ obeys

$$
\frac{dx_{\imath}}{d\tau}=u_{\imath},\qquad
m\frac{du_{\imath}}{d\tau}=g_{4}Q_{a}F_{\imath\jmath,a}u_{\jmath}+f_{\text{scalar},\imath},\qquad
\frac{dQ}{d\tau}=-ig_{4}[A_{\imath}u_{\imath},Q],
$$

the third equation being the Wong equation proper: the charge precesses in the connection along the worldline.
The first two terms are the parent's and neither contains $\mu_{\Xi}$; the scalar force $f_{\text{scalar}}$ is the
only place the deletion shows.

**The scalar force.** For a scalar potential $V(\Xi)$ the force on a trajectory coupled through $\Xi$ is
$f_{\text{scalar},\imath}=-\partial_{\imath}V$ evaluated on the worldline, and for a static background
$f_{0}=0$, $\mathbf f=-\nabla V$. In the parent $\nabla V$ contains $2\mu_{\Xi}\Xi$ plus the quartic gradient; in
the case only the quartic gradient remains. So the case's trajectories are the parent's with the linear
restoring force removed — the same statement as the fluid article's, in the language of a single particle.

**The invariant.** $Q_{a}Q_{a}$ is conserved along the trajectory because the Wong equation is a unitary
rotation of $Q$, so the Casimir of the trajectory's representation is a constant of the motion. The case does
not change that: the precession is a gauge effect and the deletion is a scalar effect. A reader checking the
article's boxed claim should verify precisely this — the two Wong terms are untouched *and* the invariant they
preserve is untouched.

## The Scalar Force, at Leading Order and Beyond

**Leading order.** For a slowly moving trajectory in a background $\Xi=\xi\mathsf U_{\mathrm{dir}}$, the force is
$\mathbf f=-\partial_{\mathbf x}V=-4\xi^{3}f(\mathsf U_{\mathrm{dir}})\nabla\xi$ plus a term along the orbit. In the case
$f(\mathsf U_{\mathrm{dir}})$ can vanish — on the edges — and then the force vanishes identically at every amplitude: the
trajectory is free. That is the particle-level statement of the flat manifold, and it is the sharpest test of
whether a configuration really sits on an edge.

**The orbit force.** The component of the force along the orbit is $-4\xi^{4}\partial_{\mathsf U_{\mathrm{dir}}}\det\mathsf U_{\mathrm{dir}}$-type,
i.e. it pushes the direction toward the determinant's extremum selected by $\operatorname{sign}\lambda_{1}$. So a
trajectory in a background feels two forces of different orders in $\xi$: a radial one at order $\xi^{3}$ and
an orbit one at order $\xi^{4}$. The ratio is $1/\xi$, which is why the direction is "slow" compared with the
amplitude and why the effective-theory article can treat the two as separate steps.

**Beyond leading order.** The loop adds a force $\propto A\xi^{3}\ln$, which is the same order as the tree's
radial force when $\ln\sim1/\lambda$ — the case's usual competition, now acting on a trajectory. The article
states the leading force and defers the resummed one to the effective theory, which is where the logarithm is
organised.

## What the Article Does Not Do

It does not re-derive the Wong system, which is the parent's. It does not compute a trajectory, which is the
force-free case's and the QCD case's. It does not treat the back-reaction of the trajectory on the scalar, which
is the fluid articles' business below. And it does not claim that the scalar force is absent: it is absent at
the origin and cubic elsewhere, which is a different statement.

## Checks

1. The two Wong terms are built from $g_{4}$, $A_{\imath}$, $F_{\imath\jmath}$ and $Q$, and none of those changes.
2. The eighty brackets, and therefore the precession, are present.
3. The fermion mass matrix is $y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1$ and vanishes at $\Xi=0$.
4. The scalar force $-\partial V/\partial\Xi$ has no term linear in $\Xi$ alone.
5. The fifteen's force is $O(\xi^{3})$; the trace's is linear with range $1/(4\mu_{s})$.
6. A trajectory at $\Xi=0$ at rest stays at rest, and a trajectory on a flat manifold feels no force along it.

## Summary

The case leaves the guidance equation's gauge structure exactly as the parent wrote it: the two Wong terms, the
precession and the Lorentz force, are built from the connection and survive untouched. What changes is the
scalar's contribution, which loses its linear term: at the origin it vanishes, on the fifteen it is cubic, and
on the trace it is a linear restoring force of range $1/(4\mu_{s})$. The classical picture therefore has neither
a preferred direction nor a preferred amplitude, which is the potential's statement seen from a trajectory.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Q$ | the matrix-valued charge in the fundamental |
| $\tau$, $u_{\imath}$ | proper time and four-velocity of the trajectory |
| $m_{i}$ | the fermion mass eigenvalues $y\xi\lvert u_{i}\rvert+4y't$ |

## Further Reading

- [The Primordial Force Law and the Two Wong Terms](the-primordial-force-law-and-the-two-wong-terms.html). The system.
- [The Force on a Trajectory in the Traceless-Yukawa Case](the-force-on-a-trajectory-in-the-traceless-yukawa-case.html). The same equation, one deletion over.
- [The Solutions of the Massless-Traceless Case](the-solutions-of-the-massless-traceless-case.html). The flat manifolds the force does not push off.
