# __Dual-Quaternion Geometry__

## Introduction

The geometry of the dual quaternion algebra is the geometry of the orbits and level sets of its unit group and of its invariant forms. This article describes the spheres and planes of the norm, the orbits of the unit group and the comparison with the quaternion and biquaternion geometries.

## Spheres and Planes

**Definition.** The **norm level set** of the dual number $s=s_0+\varepsilon s_1$ is
$$
\Sigma_s=\{q=q_0+\varepsilon q_1:\langle q\rangle=s\}.
$$

**Proposition.** The level set is
$$
\Sigma_s=\{q_0\in\mathbb{H}:|q_0|^2=s_0,\ 2B(q_0,q_1)=s_1\}.
$$
When $s_0>0$, the primary part lies on the sphere of radius $\sqrt{s_0}$ and the dual part satisfies one affine linear equation; $\Sigma_s$ is a fibre bundle over $S^3$ with fibre $\mathbb{R}^3$, hence diffeomorphic to $S^3\times\mathbb{R}^3$.

*Proof.* The norm formula $\langle q\rangle=\langle q_0\rangle+\varepsilon\,2B(q_0,q_1)$ gives the two equations. For each $q_0$ on the sphere, the affine hyperplane $B(q_0,q_1)=s_1/2$ is a translate of the three-dimensional orthogonal complement; the bundle is trivial by $q_1\mapsto q_1-\frac{s_1}{2}q_0/\langle q_0\rangle$.

**Corollary.** The spheres of the dual-number norm are not compact; the unit sphere $\Sigma_1$ is $\mathrm{UDQ}\cong S^3\times\mathbb{R}^3$; the level set with $s_0=0$ is empty unless $s_0=s_1=0$, and then it is the radical $\varepsilon\mathbb{H}$.

*Proof.* The fibre $\mathbb{R}^3$ is non-compact; when $s_0=0$, $|q_0|^2=0$ forces $q_0=0$, and then $2B(q_0,q_1)=0$ forces $s_1=0$.

**Definition.** A **dual plane** is an affine hyperplane of the form $B(a,q)=b$ for a fixed $a\in\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; the planes read through the unit group are the images of such hyperplanes under left and right multiplication.

*Proof.* The group of units acts on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ by left and right multiplication, sending affine hyperplanes to affine hyperplanes; the orbits of the planes under the action are the family of dual planes.

## Orbits of the Unit Group

**Proposition.** The group $\mathrm{UDQ}$ acts on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ by conjugation $q\mapsto uqu^{-1}=uqu^c$; the action preserves the norm $\langle q\rangle$ and sends the primary part to a quaternion conjugate.

*Proof.* $uqu^c$ has norm $\langle u\rangle\langle q\rangle\langle u^c\rangle=\langle q\rangle$; the primary part is $u_0q_0\bar u_0$.

**Proposition.** The orbits of the conjugation action on $\mathbb{H}$ are the spheres of fixed scalar part and vector norm; the conjugation orbits on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ are parametrised by the conjugacy invariants of the primary quaternion and the norm.

*Proof.* In $\mathbb{H}$, conjugacy preserves the scalar part and the norm, hence the vector length; conversely two quaternions with the same scalar and vector norm are conjugate by a unit quaternion.

**Proposition.** The action $q\mapsto u(1+\varepsilon p)u^\dagger$ on the points of $\mathbb{R}^3$ is transitive and the stabiliser of a point is the rotation group about it; the orbits of the unit group on the dual sphere are the rigid motions of the affine geometry.

*Proof.* The action is the rigid-motion action of *Dual-Quaternion Versors and the Rigid Motions*; translations move any point to any point and the rotation stabiliser is $SO(3)$.

## Invariant Forms

**Proposition.** The bilinear form
$$
\mathcal{B}(p,q)=B(p_0,q_0)+\varepsilon\bigl(B(p_1,q_0)+B(p_0,q_1)\bigr)
$$
and the Hermitian form $H(p,q)=\tfrac12(pq^c+qp^c)$ are invariant under the unit group in the sense that $\mathcal{B}(up,up)=\mathcal{B}(p,p)$ and $\mathcal{B}(up,uq)=\mathcal{B}(p,q)$ for $u\in\mathrm{UDQ}$; the scalar part of $H$ is positive semidefinite with kernel the radical.

*Proof.* The forms are the extensions of the quaternion inner product; multiplication by a unit quaternion is orthogonal for $B$, and the dual part transforms accordingly; the positivity statement is from *Forms on the Dual-Quaternion Algebra*.

## Comparison with the Quaternion and Biquaternion Geometries

**Proposition.** The unit quaternion geometry is the geometry of the compact sphere $S^3$ and the rotation group $SO(3)=S^3/\{\pm1\}$; the unit dual quaternion geometry is the geometry of the non-compact $S^3\times\mathbb{R}^3$ and the rigid-motion group $SE(3)$; the biquaternion geometry is the complex geometry of $M_2(\mathbb{C})$ with its complex quadric and Lorentzian real form.

*Proof.* The identifications are those of the preceding articles; the compactness, the type of the invariant form and the real dimension distinguish the three geometries: $S^3$ is compact Riemannian, $S^3\times\mathbb{R}^3$ is non-compact with a degenerate dual direction, and the biquaternion algebra is the complex matrix algebra with its complex bilinear form.

## Summary

The norm level sets are $S^3\times\mathbb{R}^3$ over $s_0>0$ and the radical over $s=0$; the unit group acts by conjugation preserving the norm and the primary conjugacy invariants, and transitively on points by rigid motions. The invariant forms are $\mathcal{B}$ and $H$; the geometry is the non-compact dual analogue of the quaternion sphere geometry and differs from the complex biquaternion geometry.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Sigma_s$ | Norm level set |
| $uqu^c$ | Conjugation action |
| $\mathcal{B}$, $H$ | Invariant forms |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
