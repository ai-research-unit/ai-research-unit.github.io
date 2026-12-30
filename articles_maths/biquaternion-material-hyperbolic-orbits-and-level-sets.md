# __Biquaternion Material: Hyperbolic Orbits and the Level Sets of $N$__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

On the material slice $\mathbb B_{\Phi}$ of the biquaternion algebra the boost congruence is an explicit hyperbolic rotation. This article computes its orbits, the level sets of the norm
$$
N(iq'_te_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2},
$$
and the geometry of the null cone. The level sets are hyperboloids, not spheres; there is no positive cone, no state and no Gibbs weight on $\mathbb B_{\Phi}$.

**Conventions.** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with basis $e_t=1,e_x,e_y,e_z$, central $i$, $i^{2}=-1$, and $(\lambda\otimes q)^{*}=\overline\lambda\otimes\bar q$. The material slice is
$$
\mathbb B_{\Phi}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^{3}\}.
$$
For a unit vector $\vec u\in\mathbb R^{3}$ the boost rotor is
$$
g_\theta=\exp(\theta i\vec u/2)=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,\qquad g_\theta^{*}=g_\theta,\quad N(g_\theta)=1.
$$

## The Boost Congruence

Write $x=iq'_te_t+q_\parallel\vec u+\vec q_\perp$ with $\vec q_\perp\cdot\vec u=0$. Since $\vec u^{2}=-e_t$ and $\vec u$ anticommutes with $\vec q_\perp$ (in the quaternion part),
$$
q_\parallel\vec u\,\vec u=q_\parallel\vec u^{2}=-q_\parallel e_t,
\qquad
\vec q_\perp\vec u+\vec u\vec q_\perp=0.
$$
A direct expansion of $C_{g_\theta}(x)=g_\theta x g_\theta$ using $g_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u$ and
$$
i e_t\,\vec u=i\vec u,\qquad (i\vec u)^{2}=i^{2}\vec u^{2}=(-1)(-e_t)=e_t
$$
gives
$$
q'_t\longmapsto q'_t\cosh\theta-q_\parallel\sinh\theta,\qquad
q_\parallel\longmapsto q_\parallel\cosh\theta-q'_t\sinh\theta,\qquad
\vec q_\perp\longmapsto\vec q_\perp .
$$
(Equivalently one checks the cross terms with $\vec q_\perp$ cancel because $\vec u$ anticommutes with $\vec q_\perp$.) This is the Lorentz boost in the $(\vec u)$-direction in the $(q'_t,q_\parallel)$-plane, with rapidity $\theta$.

**Invariance of $N$.** The two displayed coordinates transform by a hyperbolic rotation of determinant $\cosh^{2}\theta-\sinh^{2}\theta=1$, and $\vec q_\perp$ is fixed, so
$$
N(C_{g_\theta}x)=-q_t'^{2}+\lvert\vec q\rvert^{2}=N(x).
$$
This is the special case of $N(C_gx)=\lvert N(g)\rvert^{2}N(x)$ for $g=g_\theta\in G_N$.

**Scalar and parallel combinations.** Put $q'_\pm=q'_t\pm q_\parallel$. Then
$$
q'_+\longmapsto e^{-\theta}q'_+,\qquad q'_-\longmapsto e^{+\theta}q'_-,
$$
(with the sign convention of the displayed rotation). Thus the orbit in the $(q'_t,q_\parallel)$-plane is a branch of a hyperbola, with the null rays $q'_t=\pm q_\parallel$ as its asymptotic boundary.

## The Level Sets of $N$

The level sets of $N$ on $\mathbb B_{\Phi}\cong\mathbb R^{4}$ are classified by the sign of $N$:

- **$N=-m^{2}<0$ (timelike):** $q_t'^{2}-\lvert\vec q\rvert^{2}=m^{2}>0$, a two-sheeted hyperboloid with sheets $q'_t>0$ and $q'_t<0$. The boost is proper and orthochronous, so the sign of $q'_t$ is preserved on the timelike set: each sheet is invariant. The origin is not on this level.
- **$N=0$:** the null cone $q_t'=\pm\lvert\vec q\rvert$, a double cone with vertex at the origin; it separates the timelike and spacelike regions and is preserved by every boost.
- **$N=+\rho^{2}>0$ (spacelike):** $q_t'^{2}-\lvert\vec q\rvert^{2}=-\rho^{2}<0$, a one-sheeted hyperboloid; it is connected and unbounded.

The origin $N=0$ is the only point where the level set is a point. The null cone is not a smooth manifold at the origin; away from the origin its two nappes are smooth.

**Strata and radial elements.** The radial elements of $\mathbb B_{\Phi}$ are those whose square is a scalar multiple of $e_t$; in this slice they are the line $i\mathbb R e_t$ (where $x^{2}=-q_t'^{2}e_t$). The complement consists of non-radial elements, and the sign of $N$ partitions it into the timelike and spacelike cells with their null boundary. The level sets are invariant under the boost because $N$ is invariant.

**No compact level set.** On $\mathbb B_{\Phi}$ the level sets of $N$ are hyperboloids and are non-compact (except the origin). In particular there is no sphere of fixed positive norm and no compact sphere carrying a positive cone; the signature $(3,1)$ is the algebraic expression of this non-compactness.

## Orbits and Stabilisers

Fix $x=iq'_te_t+q_\parallel\vec u+\vec q_\perp$ with $\vec q_\perp\neq0$. The boost moves $(q'_t,q_\parallel)$ on the hyperbola
$$
q_t'^{2}-q_\parallel^{2}=\text{const}=-N+\lvert\vec q_\perp\rvert^{2},
$$
and fixes $\vec q_\perp$. Hence the orbit lies in the affine plane $\vec q_\perp=\text{const}$ and is a one-dimensional hyperbola (or a ray on the null cone). Its parameter is the rapidity $\theta\in\mathbb R$; the orbit is non-compact and has no period. If $q_\perp=0$ the orbit lies in the two-dimensional plane $\operatorname{span}\{ie_t,\vec u\}\subset\mathbb B_{\Phi}$; on a timelike sheet it is one branch of the hyperbola, on a spacelike level it is one branch of the complementary hyperbola, and on the null cone it lies in a null ray.

**Stabiliser.** For $\theta\neq0$ the boost matrix on $(q'_t,q_\parallel)$ has eigenvalues $e^{\pm\theta}$, neither equal to $1$. Its fixed set is therefore the plane $q'_t=q_\parallel=0$, that is, the perpendicular subspace $\{\vec q_\perp\}$. Thus a non-zero material element with $q'_t=q_\parallel=0$ and $\vec q_\perp\neq0$ is fixed by the boost subgroup, while a generic element with $(q'_t,q_\parallel)\neq(0,0)$ has trivial stabiliser under the boost subgroup. Other congruence subgroups (rotations around $\vec u$, parabolic elements) may have larger stabilisers.

## Comparison with the Bloch Ball

In the informational sector $\mathbb B_{\Psi}$ a density matrix is $\rho=\frac12(e_t+i\vec s)$ with $\lvert\vec s\rvert\le1$; the Bloch ball is compact. The same boost rotor acts on the Bloch ball by a projective Möbius transformation, with the boundary sphere $\lvert\vec s\rvert=1$ preserved. On the material slice the level sets of $N$ are non-compact hyperboloids; there is no Bloch ball, no positive cone and no normalisation. The hyperbolic orbit is the material counterpart of the boost action on the Bloch ball, not a state space.

## Boundary

No state, positive cone, Gibbs state, entropy or KMS condition is defined on $\mathbb B_{\Phi}$. The hyperboloids and the null cone are level sets of $N$; they are not energy surfaces of a state and carry no temperature.

## Summary

The boost congruence $C_{g_\theta}$ with $g_\theta=\exp(\theta i\vec u/2)$ acts on $\mathbb B_{\Phi}$ by $q'_t\mapsto q'_t\cosh\theta-q_\parallel\sinh\theta$, $q_\parallel\mapsto q_\parallel\cosh\theta-q'_t\sinh\theta$, $\vec q_\perp\mapsto\vec q_\perp$, preserving $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$. The combinations $q'_t\pm q_\parallel$ scale as $e^{\mp\theta}$; the orbits are hyperbolas with the null cone as asymptotic boundary and have no period. The level sets of $N$ are two-sheeted hyperboloids ($N<0$), the null double cone ($N=0$) and one-sheeted hyperboloids ($N>0$); all are non-compact. The boost subgroup fixes the perpendicular plane $q'_t=q_\parallel=0$ pointwise and acts freely on its complement. No positive cone, state or Gibbs weight is present.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $x=iq'_te_t+q_\parallel\vec u+\vec q_\perp$ | material element decomposed along boost axis |
| $g_\theta=\exp(\theta i\vec u/2)$ | boost rotor |
| $q'_t\mapsto q'_t\cosh\theta-q_\parallel\sinh\theta$ | boost action |
| $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ | invariant norm, signature $(3,1)$ |
| $q'_t\pm q_\parallel$ | null-ray combinations scaling as $e^{\mp\theta}$ |
| $N<0$, $N=0$, $N>0$ | two-sheeted, null, one-sheeted level sets |

## Further Reading

- [Biquaternion Material: The Congruence Group and Generator Classes](biquaternion-material-congruence-group-and-generator-classes.html). The group and the hyperbolic generator.
- [Biquaternion Material: Rapidity and the Thermal Parameter](biquaternion-material-rapidity-and-the-thermal-parameter.html). The orbit parameter and the informational displacement.
- [The Hyperbolic Congruence Orbit on the Material Sector](the-hyperbolic-congruence-orbit-on-the-material-sector.html). The general version.
- [Biquaternion Material: The Signature Obstruction to a Thermal Circle](biquaternion-material-signature-obstruction-to-a-thermal-circle.html). The signature and the absence of a cone.
- [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html). The null cone parametrisation.
