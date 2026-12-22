# __The Annihilators of a Non-Regular Element__

## Introduction

For an element $x$ of a finite-dimensional real algebra $A$ with involution, the left and right annihilators are the kernels of the two multiplication maps and measure the failure of invertibility. This article defines them, proves their ideal properties and their relation with the involution, computes them for matrix algebras, and records the cases of the quaternion, biquaternion and split-biquaternion algebras; in the division and central simple cases the non-invertible elements are exactly the non-regular elements. The role of annihilators in the geometry of the zero-divisor cone is [The Carriers and the Zero-Divisor Cone](the-carriers-and-the-zero-divisor-cone.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $A$ is a finite-dimensional unital associative real algebra with involution $\sigma$ and algebra norm $N$. For $x\in A$,
$$
\operatorname{Ann}_L(x)=\{y\in A:yx=0\},\qquad
\operatorname{Ann}_R(x)=\{y\in A:xy=0\},\qquad
\operatorname{Ann}(x)=\operatorname{Ann}_L(x)\cap\operatorname{Ann}_R(x).
$$
The maps $L_x(y)=xy$ and $R_x(y)=yx$ are the left and right multiplication operators; $\operatorname{Ann}_R(x)=\ker L_x$ and $\operatorname{Ann}_L(x)=\ker R_x$.

## Ideal Properties

- $\operatorname{Ann}_L(x)$ is a **left ideal**: if $yx=0$ and $a\in A$, then $(ay)x=a(yx)=0$.
- $\operatorname{Ann}_R(x)$ is a **right ideal**: if $xy=0$ and $a\in A$, then $x(ya)=(xy)a=0$.
- $\operatorname{Ann}(x)$ is a subspace, but it need not be a left or right ideal.
- For an idempotent $e$, $\operatorname{Ann}_R(e)=(1-e)A$ and $\operatorname{Ann}_L(e)=A(1-e)$; these are the model annihilators of a direct-summand idempotent.

**Invertibility.** For finite-dimensional $A$, the following are equivalent: $x$ is invertible; $\operatorname{Ann}_R(x)=\{0\}$; $\operatorname{Ann}_L(x)=\{0\}$; $\dim\operatorname{Ann}_R(x)=0$; $\dim\operatorname{Ann}_L(x)=0$. Indeed $L_x$ is injective iff surjective, and $R_x$ likewise; a non-zero annihilator therefore means $x$ is a zero divisor on both sides. The null set of $N$ is contained in the set of elements with non-zero annihilator when $N$ is multiplicative, and equals it in the central simple and division cases.

## Dimensions

The rank-nullity theorem gives
$$
\dim\operatorname{Ann}_R(x)=\dim A-\operatorname{rank}L_x,\qquad
\dim\operatorname{Ann}_L(x)=\dim A-\operatorname{rank}R_x.
$$
For $x$ in a general finite-dimensional algebra, $\operatorname{rank}L_x=\operatorname{rank}R_x$ need not hold. The involution gives an isomorphism $\sigma:\operatorname{Ann}_L(x)\to\operatorname{Ann}_R(\sigma(x))$ and $\sigma:\operatorname{Ann}_R(x)\to\operatorname{Ann}_L(\sigma(x))$. In particular for $x\in A^{-}$ (so $\sigma(x)=-x$) the two annihilators are isomorphic and have equal dimensions; for $x\in A^{+}$ the same is true after replacing $x$ by $\sigma(x)=x$, again giving equal dimensions. Thus on both sectors of a symmetric algebra the left and right annihilator dimensions agree.

**Matrix algebra.** For $x\in M_n(F)$ of rank $r$, with $x$ equivalent to $\operatorname{diag}(I_r,0)$, one has
$$
\dim_F\operatorname{Ann}_R(x)=n(n-r),\qquad
\dim_F\operatorname{Ann}_L(x)=n(n-r),\qquad
\dim_F\operatorname{Ann}(x)=(n-r)^{2}.
$$
The two-sided annihilator consists of the matrices supported in the kernel and cokernel blocks: in the block form adapted to $x=\operatorname{diag}(I_r,0)$, the matrices in $\operatorname{Ann}(x)$ are $\begin{pmatrix}0&0\\0&D\end{pmatrix}$ with $D\in M_{n-r}(F)$.

## Examples

- **Quaternion algebra $\mathbb H$.** $N$ is positive definite, so the only non-regular element is $0$, and $\operatorname{Ann}_L(0)=\operatorname{Ann}_R(0)=\mathbb H$.
- **Matrix algebra $M_2(\mathbb R)$ and split quaternions.** For a non-zero singular matrix of rank $1$, $\dim\operatorname{Ann}_R=\dim\operatorname{Ann}_L=1$ and $\dim\operatorname{Ann}=1$. For the nilpotent $E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ and $y=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, one has $yE_{12}=\begin{pmatrix}0&a\\0&c\end{pmatrix}$, so $\operatorname{Ann}_L(E_{12})=\operatorname{span}\{E_{12},E_{22}\}$. Similarly $E_{12}y=\begin{pmatrix}c&d\\0&0\end{pmatrix}$, so $\operatorname{Ann}_R(E_{12})=\operatorname{span}\{E_{11},E_{12}\}$. The intersection is $\mathbb R E_{12}$.
- **Biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$.** Over $\mathbb C$ the algebra is $M_2(\mathbb C)$; a non-zero null element has complex rank $1$, so its complex annihilator dimensions are $2$ on each side and $1$ for the intersection, i.e. real dimensions $4$ and $2$. The material sector $\mathbb B_\Phi$ is the anti-Hermitian subspace; for $\tilde Q\in\mathbb B_\Phi$ with $N(\tilde Q)=0$ and $\tilde Q\neq0$, the involution $\sigma={}^{*}$ maps $\operatorname{Ann}_L(\tilde Q)$ isomorphically to $\operatorname{Ann}_R(\tilde Q)$.
- **Split-biquaternion algebra $\mathbb H\oplus\mathbb H$.** For $x=(x_+,x_-)$, left and right annihilators are computed componentwise:
$$
\operatorname{Ann}_L(x)=\{(y_+,y_-):y_+x_+=0,\ y_-x_-=0\},
$$
and similarly for the right. If $x_+\neq0$ and $x_-\neq0$ (both invertible in $\mathbb H$), $x$ is invertible and both annihilators are zero. If $x_+ =0$ and $x_-\neq0$, then $\operatorname{Ann}_L(x)=\{(y_+,y_-):y_+\cdot0=0,\ y_-x_-=0\}=\mathbb H\oplus\{0\}$, and the right annihilator is the same $\mathbb H\oplus\{0\}$ because $x_-y_-=0$ also forces $y_-=0$. Thus a zero divisor supported in one carrier has both annihilators equal to the complementary carrier.

## Relation to the Zero-Divisor Cone and the Singular Locus

The set $\mathcal Z=\{x:\operatorname{Ann}_R(x)\neq0\}$ is the zero-divisor cone. The generic point of $\mathcal Z$ (in the matrix algebra, rank $n-1$; in a biquaternion algebra, rank one) has minimal annihilator dimension; the singular points of $\mathcal Z$ are those where the annihilator dimension jumps, i.e. where the corank is at least two. Thus the rank strata are the strata of constant annihilator dimension, and the singular locus is the union of the strata where $\dim\operatorname{Ann}_R$ exceeds its minimal non-zero value. The involution maps the left and right annihilator strata to one another and preserves the dimensions on each sector.

## Summary

For a finite-dimensional unital algebra, $\operatorname{Ann}_L(x)$ is a left ideal, $\operatorname{Ann}_R(x)$ is a right ideal, and $x$ is invertible if and only if both annihilators vanish. Their dimensions are the nullities of $R_x$ and $L_x$. For $M_n(F)$ of rank $r$ they are $n(n-r)$ on each side and $(n-r)^{2}$ for the intersection. On either sector of an algebra with involution the two dimensions agree, by the isomorphism induced by $\sigma$. The generic non-regular matrix has one-dimensional annihilators; the singular locus of the zero-divisor cone is exactly the set where the annihilator dimension jumps. The quaternion, biquaternion and split-biquaternion instances give the division, central simple and product cases respectively.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\operatorname{Ann}_L(x)$ | left annihilator $\{y:yx=0\}$ |
| $\operatorname{Ann}_R(x)$ | right annihilator $\{y:xy=0\}$ |
| $\operatorname{Ann}(x)$ | two-sided annihilator |
| $L_x,R_x$ | left and right multiplication by $x$ |

## Further Reading

- [The Carriers and the Zero-Divisor Cone](the-carriers-and-the-zero-divisor-cone.html). The cone, its singular locus and rank strata.
- [The Strata on a Material Sector](the-strata-on-a-material-sector.html). Regularity and radiality.
- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The biquaternion instance.
- [The Split-Biquaternion Material Sector](the-split-biquaternion-material-sector.html). The product algebra instance.
