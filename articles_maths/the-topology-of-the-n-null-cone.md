# __The Topology of the N-Null Cone__

## Introduction

Let $V=A^{-}$ be the material sector and $N$ a non-degenerate quadratic form of signature $(p,q)$. The N-null cone
$$
\mathcal N=\{x\in V:N(x)=0\}
$$
is a cone, singular at the origin, and its topology is determined by $p$ and $q$. This article computes the punctured cone, its link, its singular locus and the complement, and records the quaternion, biquaternion and matrix instances. The level sets and their equations are [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html); the orthogonal action is [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** Choose coordinates $x=(x_+,x_-)\in\mathbb R^{p}\oplus\mathbb R^{q}$ with
$$
N(x)=|x_+|^{2}-|x_-|^{2}.
$$
The **link** of the cone is the intersection with the ellipsoid $H=1$, equivalently $|x_+|^{2}+|x_-|^{2}=1$. The cone is invariant under $x\mapsto\lambda x$ for $\lambda>0$ and under $\lambda\in\mathbb R$; it is homogeneous under the dilation group.

## The Non-Zero Null Cone and its Link

Assume $p,q>0$. Then $N(x)=0$ with $x\neq0$ means $|x_+|=|x_-|=r>0$. Writing $x_+=r u$, $x_-=r v$ with $u\in S^{p-1}$, $v\in S^{q-1}$ gives a diffeomorphism
$$
\mathcal N\setminus\{0\}\ \cong\ S^{p-1}\times S^{q-1}\times(0,\infty).
$$
The **link** at the apex is
$$
\mathcal N\cap\{H^{-}=1\}\cong S^{p-1}\times S^{q-1}.
$$
Consequences:
- the punctured cone is connected if $p,q\ge2$; it has two components if exactly one of $p,q$ equals $1$; it has four components if $p=q=1$;
- the link has reduced cohomology $\widetilde H^{\,p-1}(S^{p-1}\times S^{q-1})\neq0$ and $\widetilde H^{\,q-1}\neq0$ (with the diagonal class in degree $p+q-2$), and no other reduced cohomology;
- the cone $\mathcal N$ is contractible, since it is star-shaped about $0$; the nontrivial topology sits in the punctured cone and the link.

If one of $p,q$ is zero, then $N$ is definite and $\mathcal N=\{0\}$; the punctured cone and the link are empty.

## The Singular Locus

For the non-degenerate form, $\nabla N(x)=2b(x,\cdot)$ vanishes only at $x=0$; hence
$$
\operatorname{Sing}\mathcal N=\{0\},\qquad
\mathcal N\setminus\{0\}\ \text{is a smooth manifold of dimension }m-1.
$$
More generally, if $N$ is degenerate with radical $R=\ker b$, then $N$ descends to a non-degenerate form $\bar N$ on $V/R$, and
$$
\mathcal N=\pi^{-1}(\bar{\mathcal N}),
$$
where $\pi:V\to V/R$. The singular locus of $\mathcal N$ is $R$ (including the case $R=V$, where $\mathcal N=V$ and every point is singular); the smooth part is the preimage of the smooth part of $\bar{\mathcal N}$.

## The Complement of the Null Cone

Assume $p,q>0$. The complement has two sign regions, $\{N>0\}$ and $\{N<0\}$.

- $\{N>0\}$: $x_+\in\mathbb R^{p}\setminus\{0\}$ with $|x_-|<|x_+|$. Its components are the components of $\mathbb R^{p}\setminus\{0\}$ (one if $p\ge2$, two if $p=1$), since the fibre over $x_+$ is an open ball in $\mathbb R^{q}$.
- $\{N<0\}$: $x_-\in\mathbb R^{q}\setminus\{0\}$ with $|x_+|<|x_-|$. Its components are the components of $\mathbb R^{q}\setminus\{0\}$ (one if $q\ge2$, two if $q=1$).

Hence the complement $V\setminus\mathcal N$ has:
- two components if $p,q\ge2$;
- three components if exactly one of $p,q$ equals $1$;
- four components if $p=q=1$.

For the Lorentzian signature $(3,1)$ relevant to the biquaternion material sector, the space-like region $\{N>0\}$ is connected and the time-like region $\{N<0\}$ has two components (future and past), so the complement has three components. The punctured N-null cone has two components, the two light-cone sheets, each of topology $S^{2}\times\mathbb R_{>0}\cong\mathbb R^{3}\setminus\{0\}$; adjoining the apex to each sheet gives two copies of $\mathbb R^{3}$ meeting at the origin.

## The Quaternion, Biquaternion and Matrix Instances

- **Quaternion algebra.** On $A^{-}=\operatorname{Im}\mathbb H$, $N$ is positive definite of signature $(3,0)$. The N-null cone is $\{0\}$.
- **Split quaternion algebra.** On $\mathfrak{sl}_2(\mathbb R)$, $N=\det$ has signature $(1,2)$ (one positive and two negative directions). The N-null cone is the cone of singular trace-zero matrices, with $p=1$, $q=2$: the punctured cone has two components and the link is $S^{0}\times S^{1}$, two circles; the complement has three components.
- **Biquaternion algebra.** On $\mathbb B_\Phi$, $N=-q'_t{}^2+|\vec q|^{2}$ has signature $(3,1)$. The N-null cone is the light cone $q'_t{}^2=|\vec q|^{2}$; its link is $S^{2}\times S^{0}$, two 2-spheres; the punctured cone has two components (future and past); the complement has three components (space-like, future time-like, past time-like).
- **Matrix algebra $M_2(\mathbb R)$.** On $A^{-}=\mathfrak{so}(2)$, $N=a^{2}$ is positive definite of signature $(1,0)$; the N-null cone is $\{0\}$.
- **Matrix algebra $M_n(\mathbb R)$ for $n\ge3$.** The determinant is not a quadratic form, so the topology of the zero-divisor cone is the rank stratification of [The Carriers and the Zero-Divisor Cone](the-carriers-and-the-zero-divisor-cone.html), not the quadratic cone described here; on $\mathfrak{so}(n)$ the determinant vanishes identically for odd $n$, and the radial condition is the discriminant.

## Summary

For a non-degenerate $N$ of signature $(p,q)$, the N-null cone is $\{0\}$ if $p=0$ or $q=0$; otherwise $\mathcal N\setminus\{0\}\cong S^{p-1}\times S^{q-1}\times\mathbb R_{>0}$, with link $S^{p-1}\times S^{q-1}$. The cone is smooth away from the origin and contractible. The complement has two, three or four components according as $p,q\ge2$, exactly one equals $1$, or $p=q=1$. For the Lorentzian case $(3,1)$, the punctured cone has two components with link two 2-spheres and the complement has three components. Degenerate forms add the radical as singular locus.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal N$ | N-null cone $\{N=0\}$ |
| $p,q$ | inertia of $N$ |
| $S^{p-1}\times S^{q-1}$ | link of the cone |
| $R$ | radical of a degenerate form |

## Further Reading

- [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html). The level sets and their equations.
- [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html). Transitivity on the cone and hyperboloids.
- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The Lorentzian instance.
- [The Carriers and the Zero-Divisor Cone](the-carriers-and-the-zero-divisor-cone.html). The non-quadratic matrix cone.
- [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The biquaternion detailed topology.
