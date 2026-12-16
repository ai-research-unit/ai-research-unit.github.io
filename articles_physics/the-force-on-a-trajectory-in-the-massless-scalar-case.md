# __The Force on a Trajectory in the Massless-Scalar Case: Both Wong Terms and a Scale-Free Scalar Force__

----> <a href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A trajectory carries a matrix-valued charge and moves in the connection and in the scalar. What
is the force on it when the scalar has no mass term at all?

**The answer.**

$$
\boxed{\;\text{both Wong terms survive}\ (g_{4}\neq0);\quad
m\frac{du_{\imath}}{d\tau}=g_{4}Q_{a}F_{\imath\jmath,a}u_{\jmath}-\partial_{\imath}V\big|_{\Xi(x)},
\quad \partial V=\partial V_{\text{quartic}}\ \text{only}.\;}
$$

**The three statements.** First, the two Wong terms are the parent's and neither moves: the precession
$dQ/d\tau=-ig_{4}[A_{\imath}u_{\imath},Q]$ and the Lorentz force built from $g_{4}$, $Q$ and $F_{\imath\jmath}$ contain no
scalar coefficient, and the eighty brackets that make the precession non-abelian are present. Second, the scalar
force is the gradient of the quartic alone, acting on all sixteen directions — there is no $-\mu_{\Xi}\Xi$ and no
$-\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$, so there is no linear restoring force and no length scale in the force.
Third, a massless trajectory can carry no scalar force at all while the potential is flat, and the force becomes
consistent only when the one-loop potential gives the trajectory a mass: the force and the scale appear together.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, in the guidance-equation picture. Classical
forces, with the one-loop mass named where it enters.

**Position.** The force article of *Biquaternion Universe Primordial Model Massless-Scalar*, a connector to *The
Primordial Force Law*. It does not re-derive the Wong system; it says which terms the case's two deletions touch,
and the answer is: only the scalar gradient.

## The Wong System

A trajectory carries $x_{\imath}(\tau)$, $u_{\imath}$ and a matrix charge $Q=Q_{a}t_{a}$:

$$
\frac{dx_{\imath}}{d\tau}=u_{\imath},\qquad
m\frac{du_{\imath}}{d\tau}=g_{4}Q_{a}F_{\imath\jmath,a}u_{\jmath}+f_{\text{scalar},\imath},\qquad
\frac{dQ}{d\tau}=-ig_{4}\bigl[A_{\imath}u_{\imath},Q\bigr].
$$

**What does not change.** Both displayed gauge terms are built from $g_{4}$, $A_{\imath}$, $F_{\imath\jmath}$ and $Q$. None
of those is a scalar coefficient, so neither term knows that $\mu_{\Xi}$ and $\mu_{s}$ are zero. The precession is
non-abelian because the group is $\mathrm{SU}(4)$ with fifteen generators, and that is as true here as in the
parent.

**The invariant.** The Wong equation is a unitary rotation of $Q$, so $Q_{a}Q_{a}$ is conserved along the
worldline. This is the check a reader should perform: the two terms are untouched *and* the Casimir they preserve
is untouched. A case that had broken the precession would have broken the conservation of the colour Casimir, and
that would show up as a non-conserved charge in every simulation.

**The four-potential's own equation.** Unchanged from the parent's rows $1$–$3$; the scalar enters it only through
the current of the scalar field, which is the case's sixteen-component current, not a massive one.

## The Mass the Trajectory Carries

$$
\mathbb M(\Xi)=y\Xi_{0}+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1,
\qquad
m_{i}=\xi\bigl(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr).
$$

**At $\Xi=0$ every $m_{i}$ vanishes.** A trajectory in the symmetric phase is massless. Its acceleration is
therefore purely a gauge acceleration, because a massless worldline's tangent is null and the Lorentz force is
orthogonal to it.

**The two masses, kept apart.** $m_{i}$ is the fermion's, built from the Yukawa numbers and the scalar's *value*.
The deleted $\mu_{\Xi}$ and $\mu_{s}$ were the scalar's, built from the potential. The case deletes the second and
keeps the first, so a trajectory can be massive while every scalar is massless — and at $\Xi=0$ both statements are
trivially true, which is exactly where a reader is most likely to conflate them.

**What makes the trajectory massive.** Only a displaced background: $m_{i}\neq0$ requires $\xi\mathsf U_{\mathrm{dir}}\neq0$. That
is the force-level version of "the condensate is the sole origin of the scale". A trajectory's inertia in this
phase is not a parameter of the theory; it is a function of where the condensate sits.

## The Scalar's Contribution

**The gradient.** With
$V=\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}+\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}+\lambda_{4}(\operatorname{tr}\Xi)^{4}$,

$$
-\frac{\partial V}{\partial\Xi}
=-4\lambda_{1}\Xi^{3}-4\lambda_{2}\operatorname{tr}(\Xi^{2})\,\Xi
-2\lambda_{3}(\operatorname{tr}\Xi)\operatorname{tr}\Xi^{2}\,\mathbb 1
-2\lambda_{3}(\operatorname{tr}\Xi)^{2}\Xi
-4\lambda_{4}(\operatorname{tr}\Xi)^{3}\,\mathbb 1 .
$$

Every term is homogeneous of degree three in $\Xi$: the force is **cubic**, with no linear term and no constant.
The trace's terms are there — the two $\mathbb 1$ pieces and the $(\operatorname{tr}\Xi)^{2}\Xi$ piece — and they
are cubic like the rest. Nothing in the gradient distinguishes the trace direction from the other fifteen
except through the quartics' index structure.

**Three consequences, each checkable.**

- **At $\Xi=0$ the force vanishes identically.** Not "is small": every term is at least cubic. In the parent the
  term $-2\mu_{\Xi}\Xi$ was nonzero at every $\Xi\neq0$ and pulled the trajectory to the origin over a range
  $1/\sqrt{\mu_{\Xi}}$; the case has no such term.
- **Along a flat manifold the force vanishes at tree level.** If $\mathsf U_{\mathrm{dir}}$ minimises $f$, then $\partial V$
  vanishes along the whole ray $\xi\mathsf U_{\mathrm{dir}}$, so a trajectory displaced into the flat manifold stays there. The
  classical picture has no preferred amplitude and no preferred direction — the potential's statement, in the
  language of a single worldline.
- **The force has no scale in it.** $\partial V$ is a product of a quartic coupling and $\Xi^{3}$; there is no
  mass to set a length. The only length in the phase is the one the loop generates, and it enters the force only
  through $\xi_{*}$.

**Why the trace's force is not a restoring force.** In the massless-traceless sibling the trace had
$-\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$, a linear restoring force with range $1/(4\mu_{s})$. Here the trace's
force is cubic, so it vanishes at the origin and grows with amplitude — it is a confinement of large trace
excursions by the quartic, not a harmonic well.

**The consistency condition for a massless trajectory.** A massless worldline's force must be orthogonal to its
tangent. The gauge force is, identically. The scalar force is orthogonal only where $\partial V$ is orthogonal to
$u$, and at tree level the only place a massless trajectory can sit is where $\partial V=0$ — so the condition
holds trivially, but only because the trajectory is stuck in the flat manifold. **This is the sharpest statement
the force article can make:** a massless trajectory in this phase cannot be accelerated by the scalar, not because
the coupling is zero, but because the scalar's force is zero exactly where the trajectory's mass is zero.

**How the loop resolves it.** $V_{\mathrm{eff}}$ is not flat: it has a minimum at $\xi_{*}\mathsf U_{\mathrm{dir},*}$, the
trajectory there has mass $m_{i}\neq0$, and the scalar force at the minimum is zero with a nonzero curvature. So
the loop supplies both the mass that makes the force consistent and the curvature that makes it a restoring force
about the minimum. The two arrive together, as they must.

## The Wong Equations, Written Out

**The system, with the scalar force explicit.**

$$
\frac{dx_{\imath}}{d\tau}=u_{\imath},\qquad
m\frac{du_{\imath}}{d\tau}=g_{4}Q_{a}F_{\imath\jmath,a}u_{\jmath}-\partial_{\imath}V,\qquad
\frac{dQ}{d\tau}=-ig_{4}[A_{\imath}u_{\imath},Q],
$$

with $-\partial_{\imath}V$ evaluated on the worldline. For a static background the time component vanishes and
$\mathbf f=-\nabla V$, so the force is a gradient in the sixteen-dimensional target space projected onto the
worldline's position.

**The three regimes.**

| regime | $m$ | scalar force | what moves the trajectory |
| --- | --- | --- | --- |
| symmetric point, $\Xi=0$ | $0$ | $0$ | the gauge force only, and only if $F\neq0$ |
| displaced, tree level | $\xi$-dependent | cubic, tangent to the flat manifold | the gauge force; the scalar does not accelerate along the flat direction |
| at the one-loop minimum | $\xi_{*}h_{i}^{1/2}$-like | zero at the minimum, restoring about it | the gauge force and the curvature |

**The middle row is the case's own.** In the parent a displaced trajectory felt a linear pull and oscillated about
the origin with frequency $\sqrt{2\mu_{\Xi}}$; here it coasts. That is not a defect of the guidance picture: it is
the same statement as the tree potential's flatness, and it is why the case's classical dynamics cannot pick a
condensate.

## The Scalar Force, at Leading Order and Beyond

**At leading order.** $\partial V$ is cubic and has no scale. Rescaling $\Xi\to\kappa\Xi$ multiplies the force by
$\kappa^{3}$ and the acceleration by $\kappa^{3}/m$, so a small-amplitude trajectory is very weakly accelerated
and a large-amplitude one strongly — the opposite of a harmonic well, and a signature that the potential is
purely quartic.

**At one loop.** The effective potential adds $\xi^{4}A\ln(\xi^{2}/\mu^{2})$, whose gradient is
$4\xi^{3}A[\ln(\xi^{2}/\mu^{2})+\tfrac12]$ along the radial direction; the force is still cubic in $\xi$ but
now carries a logarithm, and the logarithm is what produces a zero at $\xi_{*}$. The transverse force is the
gradient of $A(\mathsf U_{\mathrm{dir}})$ and $c(\mathsf U_{\mathrm{dir}})$ and requires the derivatives of the coefficient, which the effective-theory
article does not compute.

**What is not claimed.** No trajectory is integrated, no orbit is computed, and no statement is made about the
stability of a worldline in the broken phase beyond the curvature's sign. The dilaton's own mode and the
trajectory's coupling to it are not computed here.

## What the Article Does Not Do

It does not re-derive the Wong system, which is the parent's force article's. It does not compute the one-loop
force, only its form. It does not integrate a trajectory or claim a bound state. It does not introduce a new Wong
term: the case's force is the parent's with both scalar mass terms removed, and with the quartic gradient acting on
all sixteen components rather than on fifteen.

## Checks

1. Both Wong terms contain no scalar coefficient, so neither moves.
2. $Q_{a}Q_{a}$ is conserved, because the precession is a unitary rotation of $Q$.
3. $\partial V$ is homogeneous of degree three: no linear term, no constant, no scale.
4. At $\Xi=0$ the scalar force vanishes identically, not approximately.
5. Along a flat ray the force vanishes, so the tree-level dynamics has no preferred amplitude or direction.
6. The trace's force is cubic, not the sibling's linear $-\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$.
7. A massless trajectory's scalar force is orthogonal to $u$ only where $\partial V=0$, which is where its mass is
   zero — so the tree-level consistency is the flatness.
8. At the one-loop minimum the mass and the restoring curvature arrive together.

## Five-Sentence Summary

1. Both Wong terms survive unchanged, because they are built from $g_{4}$, $A_{\imath}$, $F_{\imath\jmath}$ and $Q$ and from
   no scalar coefficient.
2. The scalar force is the quartic gradient alone, homogeneous of degree three, with no linear term and no scale.
3. At $\Xi=0$ it vanishes identically; along a flat ray it vanishes, so the classical dynamics picks neither
   amplitude nor direction.
4. The trace's force is cubic like the rest — not the sibling's linear harmonic force — because there is no
   $\mu_{s}$ anywhere.
5. A massless trajectory can carry no scalar force at tree level, and the loop supplies the mass and the restoring
   curvature together.

## One-Sentence Version

The parent's two Wong terms unchanged, and a cubic scale-free quartic gradient on all sixteen directions that
vanishes exactly where the trajectory is massless.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Q=Q_{a}t_{a}$ | the matrix-valued charge of the trajectory |
| $u_{\imath}$, $\tau$ | worldline tangent and parameter |
| $f_{\text{scalar},\imath}$ | $-\partial_{\imath}V$ on the worldline |
| $m_{i}$ | the trajectory's fermion mass, $\xi(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}})$ |

## Further Reading

- [The Primordial Force Law: Differentiating the Guidance Equation, and the Two Wong Terms](the-primordial-force-law-and-the-two-wong-terms.html). The parent's derivation.
- [The Field Equation of the Massless-Scalar Case](the-field-equation-of-the-massless-scalar-case.html). The equation differentiated here.
- [The Solutions of the Massless-Scalar Case](the-solutions-of-the-massless-scalar-case.html). The flat manifold the trajectory coasts in.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). Where the mass and the curvature come from.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
