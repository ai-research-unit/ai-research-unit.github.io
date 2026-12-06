# __Why There Is No Thomas Half: A Composite Corner Needs an Acceleration__

----> <a href="../articles_physics_simplified/why-there-is-no-thomas-half-a-composite-corner-needs-an-acceleration_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The non-relativistic corner is usually taken together with another corner — a slow boost and a
small rotation, a slow boost and a weak field — and the composite prints a $\tfrac12$ that neither corner alone
contains. The $\tfrac12$ is Thomas precession. Does the free layer have it?

**The claim.** The $\tfrac12$ of the composite corner is the non-commutativity of a boost with an acceleration. With
no force there is no acceleration, the two limits commute exactly, and the composite is the intersection of two
corners rather than a third object.

**The answer.**

$$
\boxed{\;[K_i,K_j]=-i\epsilon_{ijk}J_k\ \Longrightarrow\ \Omega_{\mathrm{Thomas}}
=\frac{1}{2c^{2}}\mathbf a\times\mathbf v;\qquad
\mathbf a=0\ \Longrightarrow\ \Omega_{\mathrm{Thomas}}=0.\;}
$$

**The four parts.** (1) The corner is $v/c\to0$; the coordinate is the carrier's speed, and the composite would need
a second coordinate to interleave with it. (2) The term it exploits is the boost generator's commutator; the term it
deletes is the Thomas term $\tfrac12\mathbf a\times\mathbf v/c^{2}$ of the spin's transport. (3) The number it
prints is $0$: the Thomas coefficient $\tfrac12$ multiplies an acceleration that is zero. (4) What it refuses is a
composite corner: with no acceleration there is no ordering to fix, and the two limits commute.

**Standing.** The trajectory is the force-free one of [the guidance
article](../articles_physics/the-force-free-trajectory-the-guidance-equation-with-no-connection.html); the spin's
transport is [the BMT article](../articles_physics/the-spin-that-does-not-precess-bmt-with-no-field.html)'s
equation; the composite corners of the display are counted at the end. The boost generators are $K_i$, the rotation
generators $J_k$.

## The Force on a Trajectory from the Guidance Equation

The trajectory is where the acceleration would live, and the guidance equation gives none.

**The equation.** The Lorentz force is $\mathrm dp^{\mu}/\mathrm d\tau=eF^{\mu\nu}u_\nu$. With $F=0$ the right-hand
side is zero, so $p^{\mu}$ is constant and the four-acceleration $a^{\mu}=\mathrm du^{\mu}/\mathrm d\tau$ vanishes
identically.

**What a non-zero acceleration does.** A carrier with $a\neq0$ is, at each instant, in a different inertial frame.
The frames are related by boosts, and the boosts do not commute: the composition of two non-collinear boosts is a
boost plus a rotation (the Wigner rotation). The Thomas precession is that rotation's rate.

**The commutator.** The Lorentz algebra has

$$
[K_i,K_j]=-i\epsilon_{ijk}J_k ,
$$

so two boosts close onto a rotation. The Baker–Campbell–Hausdorff expansion's second-order term is the rotation, and
its coefficient is $\tfrac12$ — the number the composite corner prints.

**The rate.** For a trajectory with acceleration $\mathbf a$ and velocity $\mathbf v$ the rotation's angular velocity
is

$$
\boldsymbol\Omega_{\mathrm{Thomas}}=\frac{1}{2c^{2}}\,\mathbf a\times\mathbf v ,
$$

and the factor $\tfrac12$ is the BCH coefficient. It is a purely kinematic effect: no field appears in the formula
beyond the one that produces $\mathbf a$.

**The free case.** With $\mathbf a=0$ the cross product is zero and the rotation is zero. The two boosts along a
straight line are collinear and commute exactly; the Wigner rotation angle between them is zero.

## The Solutions

The solutions show the commutator vanishing in the only way it can: by having nothing to commute.

**Collinear boosts.** Two boosts along the same direction compose by adding rapidities,

$$
\tanh(\theta_1+\theta_2)=\frac{\tanh\theta_1+\tanh\theta_2}{1+\tanh\theta_1\tanh\theta_2},
$$

and the composition is symmetric in the two. The order does not matter, and there is no rotation.

**Non-collinear boosts.** Two boosts of rapidities $\theta_1,\theta_2$ whose directions meet at an angle $\phi$
compose to a boost plus a rotation about the axis $\vec u_{n,1}\times\vec u_{n,2}$: the axis is perpendicular to both boost
directions, so the rotation is a rotation of the spatial frame and not a further boost. The angle is zero if and only
if $\phi=0$ or $\theta_1=0$ or $\theta_2=0$; a collinear pair and a single boost are the two ways to have no
rotation.

For small rapidities the angle has the closed form

$$
\Omega\approx\tfrac12\,\theta_1\theta_2\sin\phi ,
$$

which is the composite corner's $\tfrac12$ at leading order in the rapidities. The general angle has no polynomial
form, and the article needs only the two statements above: the axis, and the coefficient.

**The free trajectory.** Its rapidity is constant, so one of $\theta_1,\theta_2$ is zero at every step and $\Omega$
is zero. The trajectory samples one frame, not a sequence of frames.

**The order of limits.** The composite corner is the statement that $v/c\to0$ and the second limit do not commute.
Here the second limit — whatever it is — acts on a trajectory with no acceleration, so it commutes with the first
exactly. The composite degenerates to the intersection.

## The Density and the Action from the Force

The density is where the acceleration's absence is decided, and it is decided by the absence of a force term.

**The rows.** The free density has no row that couples a carrier to a background: no $e\bar\psi\gamma_\mu\psi A_\mu$,
no Yukawa, no quartic. The Euler–Lagrange equation for a carrier is therefore the free equation, and its solution is
a straight line.

**The acceleration.** A straight line has $\mathbf a=0$ in every inertial frame. The Thomas term needs $\mathbf a$,
so it is zero by the equation of motion and not by a cancellation.

**The spin's equation.** The BMT equation's $g/2-1$ structure multiplies the acceleration through the term
$u^{\mu}S^{\nu\lambda}F_{\nu\lambda}$, and both factors vanish. The Thomas structure is the one that survives when
the magnetic term is subtracted, and here there is nothing to subtract from.

**What the density would need.** A force term — any term that makes the trajectory curve. The ray deleted all
fifty-three vertices, and every one of them was a candidate. That is why the absence is structural and not
numerical: there is no term left that could produce the acceleration.

## Neighbouring Objects

The neighbouring objects are the composite corners of the other categories, and the count is the article's
arithmetic.

**The display.** The Standard Model counts seven corners on six coordinates; the excess of one is a composite.
Electrodynamics counts five on four; the excess is one. The strong sector counts six on five; the excess is one.
Every coordinate-based category has one more corner than coordinates, and the extra one is the Thomas-type
composite.

**This layer.** Four corners on four coordinates. The excess is zero. The price of the arithmetic is that the layer
cannot exhibit the order-dependence every coordinate-based category uses to justify its extra corner.

**The reason.** The order-dependence needs two limits that do not commute, and non-commuting limits need a
trajectory that changes frame. A straight trajectory does not. So the composite is not "small" here; it is
degenerate, and a degenerate composite is an intersection.

**The bookkeeping.**

| category | corners | coordinates | excess |
|---|---|---|---|
| Standard Model | $7$ | $6$ | $1$ |
| electrodynamics | $5$ | $4$ | $1$ |
| strong sector | $6$ | $5$ | $1$ |
| this layer | $4$ | $4$ | $0$ |

The last row is the article's result, and it is a counting result rather than an approximation.

## Origin of the Model

The composite corner's origin is the Baker–Campbell–Hausdorff series, and the series' first commutator is the number
the corner is named for.

**The BCH series.** Two exponentials compose by

$$
e^{A}e^{B}=\exp\!\left(A+B+\tfrac12[A,B]+\tfrac1{12}[A,[A,B]]-\tfrac1{12}[B,[A,B]]+\cdots\right),
$$

and the corner's $\tfrac12$ is the coefficient of the first commutator. Everything the composite corner says is a
statement about that commutator: it is nonzero, it is of the same order as the terms it corrects, and it is what makes
the two limits not commute.

**Which commutator.** The two exponentials that fail to commute are a boost $K$ and a boost along a direction the
velocity has turned into. The turn is supplied by an acceleration, so the second generator is
$\dot K\propto a$. The commutator is then $[K,\dot K]$, and it is a rotation about $\vec u_v\times\mathbf a$.
With no force there is no acceleration, $\dot K=0$, the commutator vanishes, and the BCH series is $A+B$ exactly.

**The size.** For two small boosts of rapidities $\theta_1,\theta_2$ at angle $\phi$ the rotation angle is
$\Omega\approx\tfrac12\theta_1\theta_2\sin\phi$. At $\theta_1=\theta_2=0.1$ and $\phi=\pi/2$ this is
$\Omega=5.0\times10^{-3}$ rad $=0.29°$. The layer's value is zero, and the gap is the whole content of the missing
half.

**Why the count of corners is what it is.** Each coordinate of the display's six supplies one corner, and the
seventh is the composite of two of them — the one that exists only because the two limits do not commute. The layer's
four coordinates supply four corners and no composite, because the quantity that would make two of them fail to
commute, an acceleration, is absent from every trajectory. The arithmetic of the corner count is therefore the
arithmetic of the commutators, and the layer's commutator is zero.

**What the origin refuses.** A corner that is composite in name only. A composite corner must be built from two
limits that fail to commute; if they commute, the composite is one of the two and the count does not increase. The
layer's count is four on four for that reason and not for a reason of taste.

## Checks

1. The commutator. $[K_i,K_j]=-i\epsilon_{ijk}J_k$, so two non-collinear boosts close onto a rotation.
2. The Thomas rate. $\Omega=\tfrac12\mathbf a\times\mathbf v/c^{2}=0$ when $\mathbf a=0$.
3. The small-rapidity rotation. $\Omega\approx\tfrac12\theta_1\theta_2\sin\phi$, zero when either rapidity is zero.
4. The collinear case. Two boosts along one direction commute exactly; the composition is symmetric.
5. The counts. $7-6=1$, $5-4=1$, $6-5=1$, $4-4=0$.
6. The coefficient. The $\tfrac12$ is the BCH second-order coefficient, and $\tfrac12\times0=0$.

## Summary

Thomas precession is the Wigner rotation of a sequence of non-collinear boosts, and its rate is
$\tfrac12\mathbf a\times\mathbf v/c^{2}$. It needs an acceleration.

The free trajectory has no acceleration, so the two limits of any composite commute exactly, and the composite
degenerates to an intersection. The layer therefore counts four corners on four coordinates, with no excess.

That is why the article's title says there is no Thomas half: not because the half is small, but because the
acceleration it multiplies is absent.

## Summary of Notation

| symbol | meaning |
|---|---|
| $K_i$ | the boost generators |
| $J_k$ | the rotation generators |
| $\mathbf a$ | the acceleration, zero here |
| $\mathbf v$ | the velocity |
| $\Omega$ | the Wigner or Thomas rotation angle |
| $\theta$ | rapidity |
| $K$ | the boost generator |
| $\dot K$ | its rate of change, proportional to the acceleration |
| $[K,\dot K]$ | the commutator that is the rotation |

## Further Reading

- [Thomas Precession as a Biquaternion Rotor Effect](../articles_internal/archives/Standard Model Approximations/thomas-precession-as-a-biquaternion-rotor-effect.html). The same rotation in the biquaternion language.
- [The Spin That Does Not Precess: BMT With No Field](../articles_physics/the-spin-that-does-not-precess-bmt-with-no-field.html). The transport equation whose Thomas structure vanishes.
- [The Force-Free Trajectory: The Guidance Equation With No Connection](../articles_physics/the-force-free-trajectory-the-guidance-equation-with-no-connection.html). The straight line.
- [Four Corners on Four Coordinates: The Only Category Without a Composite](../articles_physics/four-corners-on-four-coordinates-the-only-category-without-a-composite.html). The count this article explains.
- [The Classical Spinning Particle: The Bargmann–Michel–Telegdi Equation in Biquaternionic Form](../articles_internal/archives/Standard Model Approximations/the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.html). The equation with the $\tfrac12$ in it.
- [The Wigner Rotation and the Information Content of a Boost](../articles_physics/the-wigner-rotation-and-the-information-content-of-a-boost-in-biquaternionic-form.html). The same commutator without the acceleration.
