# __The Carriers and the Zero-Divisor Cone__

## Introduction

The zero divisors of an algebra with involution form a cone, and its geometry is organised by the carrier spaces of the algebra's decomposition and by the annihilators of an element. This article defines the carrier spaces, the zero-divisor cone, its relation to the null cone of the norm, the singular locus and the annihilator geometry, with the split-biquaternion and matrix instances. The detailed biquaternion carrier roster is [Material Theory: Carriers and the Zero-Divisor Cone](material-theory-carriers-and-the-zero-divisor-cone.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $A$ is a finite-dimensional unital associative real algebra, $N$ is its algebra norm, and $\sigma$ is an involution. For $x\in A$, the **left** and **right annihilators** are
$$
\operatorname{Ann}_L(x)=\{y\in A:yx=0\},\qquad
\operatorname{Ann}_R(x)=\{y\in A:xy=0\},
$$
and $\operatorname{Ann}(x)=\operatorname{Ann}_L(x)\cap\operatorname{Ann}_R(x)$. An element $x$ is a **left zero divisor** if $\operatorname{Ann}_R(x)\neq\{0\}$ (there is a non-zero $y$ with $xy=0$), and a **right zero divisor** if $\operatorname{Ann}_L(x)\neq\{0\}$; in a finite-dimensional unital algebra the two notions agree on non-units: $x$ is a zero divisor on one side if and only if it is not invertible, and then it is a zero divisor on both sides.

## The Zero-Divisor Cone

The **zero-divisor set** is
$$
\mathcal Z=\{x\in A:x\ \text{is not invertible}\}=\{x\in A:\operatorname{Ann}_R(x)\neq0\}.
$$
It is a cone: $\lambda\in\mathbb R^\times$ and $x\in\mathcal Z$ imply $\lambda x\in\mathcal Z$. It is closed and algebraic (the support of the determinant of $L_x$).

**Relation with the norm.** If $N$ is multiplicative and $N(x)\neq0$ implies $x$ invertible (the division and central simple cases, including $\mathbb H$, $M_n(\mathbb R)$, $M_n(\mathbb C)$ and the biquaternion algebra), then
$$
\mathcal Z=\{N=0\}=\mathcal N,
$$
the null cone of $N$. This is not a general theorem: in the split-biquaternion algebra $\mathbb C_{\mathrm{spl}}\otimes\mathbb H$, the norm $N$ is a split-complex quadratic form which is anisotropic (it vanishes only at $0$), yet the algebra is isomorphic to $\mathbb H\oplus\mathbb H$ and has non-trivial zero divisors, namely the elements supported in one of the two factors. There the zero-divisor cone is strictly larger than the norm null cone, and it must be computed from the algebra's idempotent decomposition rather than from $N$.

## The Carriers

When $A$ has a complete set of orthogonal idempotents $1=e_1+\dots+e_r$ (a decomposition into simple or indecomposable blocks), the **carrier spaces** are the Peirce subspaces
$$
A e_i,\qquad e_i A,\qquad e_i A e_j.
$$
The element $e_i$ is supported in the $i$-th carrier, and products between distinct carriers vanish: $e_i e_j=0$ for $i\neq j$. In the simple case ($\mathbb H$, $M_n(\mathbb R)$, the biquaternion algebra) there is a single carrier and the Peirce decomposition is trivial; in the split-biquaternion algebra the two orthogonal idempotents $e_{\pm}=\tfrac12(1\pm j)$ give the two carriers $\mathbb H e_+$ and $\mathbb H e_-$, and every element is a sum of one component in each carrier. A product of two elements from different carriers is zero, which is the source of the zero divisors.

In an algebra with a faithful module, a **carrier** also means the support of the representation: the smallest subspace or ideal on which the algebra acts faithfully. In the matrix algebra $M_n(\mathbb R)$ the carrier is the standard module $\mathbb R^n$, and the rank stratification of $\mathcal Z$ is the rank stratification of matrices.

## The Singular Locus

For the norm cone $\mathcal N=\{N=0\}$ in the non-degenerate case, the singular locus is the origin: the gradient of $N$ vanishes only at $0$ when $N$ is non-degenerate, so $\mathcal N\setminus\{0\}$ is smooth of dimension $m-1$. If $N$ is degenerate with radical $R$, the singular locus of $\mathcal N$ is $R$, and $\mathcal N/R$ has the smooth non-zero part in the quotient.

For the zero-divisor cone $\mathcal Z=\{N=0\}$ in a central simple matrix algebra $M_n(F)$, the rank stratification gives
$$
\mathcal Z=\bigcup_{r=0}^{n-1}\mathcal Z_r,\qquad
\mathcal Z_r=\{x:\operatorname{rank}x=r\},
$$
where $\mathcal Z_r$ is a smooth manifold of dimension $2nr-r^{2}$ over $F$ for $0<r<n$, and the singular locus of $\mathcal Z$ is the union of the lower rank strata; the cone is singular along the strata of corank at least two. The top stratum $\mathcal Z_{n-1}$ is smooth in the ambient space (it is the smooth part of the determinant hypersurface), and the apex $0$ is the most singular point.

## Annihilators and the Geometry of a Non-Regular Element

For $x\in\mathcal Z$ the annihilators measure the deficiency:
- $\operatorname{Ann}_R(x)=\ker L_x$ is the kernel of left multiplication by $x$; its dimension is the nullity of $L_x$;
- $\operatorname{Ann}_L(x)=\ker R_x$ is the kernel of right multiplication;
- the rank-nullity theorem gives $\dim A-\operatorname{rank}L_x=\dim\operatorname{Ann}_R(x)$ and $\dim A-\operatorname{rank}R_x=\dim\operatorname{Ann}_L(x)$; in the matrix algebra both ranks equal $nr$ and both dimensions are $n(n-r)$; in a general finite-dimensional algebra the two ranks need not be equal.

The **carrier of the annihilator** is the subspace in which the kernel lies. For a rank-$r$ matrix $x\in M_n(F)$, with $x$ equivalent to $\operatorname{diag}(I_r,0)$, one has
$$
\dim_F\operatorname{Ann}_R(x)=n(n-r),\qquad
\dim_F\operatorname{Ann}_L(x)=n(n-r),\qquad
\dim_F\operatorname{Ann}(x)=(n-r)^{2}.
$$
Thus the two-sided annihilator is the space of matrices with support in the kernel and cokernel of $x$, of dimension $(n-r)^{2}$. The generic non-regular element has rank $n-1$ and one-dimensional kernels; the zero element has rank $0$ and annihilator all of $A$.

**The involution relation.** If $x\in A^{-}$ is non-regular and $y\in\operatorname{Ann}_L(x)$, so $yx=0$, then $\sigma(yx)=\sigma(x)\sigma(y)=(-x)\sigma(y)=0$, hence $x\sigma(y)=0$ and $\sigma(y)\in\operatorname{Ann}_R(x)$. Thus $\sigma$ maps the left annihilator of a material non-regular element into the right annihilator; when $\sigma$ is an involution and $x\in A^{-}$, this gives $\dim\operatorname{Ann}_L(x)=\dim\operatorname{Ann}_R(x)$ for material elements.

## Instances

- **Quaternion algebra.** $N$ is positive definite, so $\mathcal Z=\{0\}$ and the annihilator of $0$ is all of $\mathbb H$.
- **Split quaternions / $M_2(\mathbb R)$.** $\mathcal Z=\{N=\det=0\}$ is the rank-one cone in $M_2(\mathbb R)$, of dimension $3$ in the ambient dimension $4$; a non-zero rank-one matrix has a one-dimensional left and right annihilator, and two-sided annihilator of dimension $1$.
- **Biquaternion algebra.** $\mathbb B\cong M_2(\mathbb C)$ as a complex algebra, so the zero-divisor cone is the complex rank-one cone of complex dimension $3$ (real dimension $6$) in the real dimension $8$ algebra; on the material sector $\mathbb B_\Phi$ the non-regular elements are the null cone of $N$, and a non-zero null element has complex rank one with complex annihilator dimensions $2$ on each side and $1$ for the intersection. The biquaternion series uses the word carrier also in a representation-theoretic sense, with spin-$0$, spin-$\tfrac12$ and spin-$1$ carrier spaces; the material sector meets the spin-one carrier. This is not the Peirce decomposition, which is trivial for the simple biquaternion algebra.
- **Split-biquaternion algebra.** $N$ is anisotropic but the algebra is $\mathbb H\oplus\mathbb H$; the zero-divisor cone is the union of the two carrier spaces $\mathbb H e_+$ and $\mathbb H e_-$, each of dimension $4$, and an element supported in one carrier annihilates the other. Thus the zero-divisor cone is strictly larger than $\mathcal N=\{0\}$.

## Summary

The zero-divisor cone $\mathcal Z$ is the set of non-units of $A$; it is a closed cone. In the central simple and division cases with a multiplicative norm it coincides with the null cone $\mathcal N=\{N=0\}$; in the split-biquaternion algebra it is strictly larger, being the union of the two carriers of the decomposition $\mathbb H\oplus\mathbb H$. The carriers are the Peirce spaces of a complete set of orthogonal idempotents. The norm cone is smooth away from the origin in the non-degenerate case; the zero-divisor cone of $M_n$ is stratified by rank, with singular locus of corank at least two. The annihilators of a non-regular element have dimensions governed by rank-nullity; for rank-$r$ matrices they are $n(n-r)$ on each side and $(n-r)^{2}$ for the two-sided annihilator. For a material non-regular element, the involution maps the left annihilator into the right annihilator.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\operatorname{Ann}_L(x)$ | $\{y:yx=0\}$ |
| $\operatorname{Ann}_R(x)$ | $\{y:xy=0\}$ |
| $\mathcal Z$ | zero-divisor cone (non-units) |
| $\mathcal N$ | norm null cone $\{N=0\}$ |
| $A e_i,e_iA,e_iAe_j$ | carrier (Peirce) spaces |

## Further Reading

- [Material Theory: Carriers and the Zero-Divisor Cone](material-theory-carriers-and-the-zero-divisor-cone.html). The biquaternion carrier roster.
- [The Annihilators of a Non-Regular Element](the-annihilators-of-a-non-regular-element.html). Annihilator dimensions and ideals.
- [The Topology of the Null Cone](the-topology-of-the-null-cone.html). The norm cone and its link.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). Congruence orbits on the cone.
- [The Split-Biquaternion Material Sector](the-split-biquaternion-material-sector.html). The anisotropic norm with zero divisors.
