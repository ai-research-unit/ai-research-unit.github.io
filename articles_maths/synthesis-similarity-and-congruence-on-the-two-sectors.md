# __Similarity and Congruence on the Two Sectors__

## Introduction

Two group actions on the biquaternion algebra are often mentioned together: the $*$-unitary similarity $X\mapsto UXU^{*}$ with $UU^{*}=e_t$, and the unit-norm congruence $X\mapsto QXQ^{*}$ with $\lvert N(Q)\rvert=1$. This article compares them: their groups, the functions each preserves, their intersection and their different behavior on the two sectors.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the congruence group and orbits | [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html) |
| norms and unitary conventions | [Norm and Unitary Conventions](norm-and-unitary-conventions.html) |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the norm and its multiplicativity | [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |

## The Two Actions

**$*$-unitary similarity.** For $U\in\mathbb{B}$ with $UU^{*}=e_t$, put

$$
\mathrm{Ad}_U(X)=UXU^{*}.
$$

Since $U^{*}=U^{-1}$, this is a similarity and a $*$-automorphism. It maps each sector to itself, preserves the spectrum, and fixes $2\,\mathrm{Sc}\,X$ and $N(X)$ as proved in the invariants article.

**Unit-norm congruence.** For $Q\in\mathbb{B}$ with $\lvert N(Q)\rvert=1$, put

$$
\mathrm{Sd}_Q(X)=QXQ^{*}.
$$

For every $Q\in\mathbb{B}$ and $X\in\mathbb{B}$,

$$
(\mathrm{Sd}_Q(X))^{*}=QX^{*}Q^{*}.
$$

On $X\in\mathbb{B}_\Phi$ this equals $-QXQ^{*}$, so $\mathrm{Sd}_Q$ preserves $\mathbb{B}_\Phi$; on $X\in\mathbb{B}_\Psi$ it equals $QXQ^{*}$, so it preserves $\mathbb{B}_\Psi$. The norm transforms by

$$
N(\mathrm{Sd}_Q(X))=N(Q)N(X)N(Q^{*})=\lvert N(Q)\rvert^2N(X).
$$

Thus $N$ is preserved exactly for $\lvert N(Q)\rvert=1$. The group $G=\{Q:\lvert N(Q)\rvert=1\}$ contains the central scalars $\exp(i\theta)e_t$, which act trivially; on $\mathbb{B}_\Phi$ its effective action is the proper orthochronous orthogonal action of the quadratic $N$, and on $\mathbb{B}_\Psi$ it is the corresponding congruence action preserving $N$, not $H$.

## The Intersection

The two actions coincide exactly when $U^{*}=U^{-1}$:

$$
\mathrm{Ad}_U(X)=UXU^{*}=UXU^{-1}=\mathrm{Sd}_U(X).
$$

If $UU^{*}=e_t$, then $\lvert N(U)\rvert=1$, so the $*$-unitary similarities form a subgroup of the unit-norm congruences. Conversely, a unit-norm $Q$ satisfies $Q^{*}=Q^{-1}$ exactly when $Q^{*}Q=e_t$, so the intersection is the $*$-unitary group.

## Which Functions Each Preserves

The following table records the functions fixed by each action:

| function | $\mathrm{Ad}_U$, $UU^{*}=e_t$ | $\mathrm{Sd}_Q$, $\lvert N(Q)\rvert=1$ |
|---|---|---|
| star ${}^{*}$ | yes | yes |
| $2\,\mathrm{Sc}$ | yes | in general no |
| $N$ | yes | yes |
| $H$ | yes | in general no |
| $\mathrm{Kr}$ | yes | yes |
| spectrum | yes | in general no |
| $P$ | yes | no in general (yes iff $Q^{*}=Q^{-1}$) |

The preservation of $\mathrm{Kr}$ by $\mathrm{Sd}_Q$ follows from the restriction rule: $\mathrm{Kr}=N$ on $\mathbb{B}_\Psi$ and $\mathrm{Kr}=-N$ on $\mathbb{B}_\Phi$, and $\mathrm{Sd}_Q$ preserves each sector and $N$. The entry for $P$: $\mathrm{Ad}_U$ is an algebra automorphism fixing $2\,\mathrm{Sc}$, so it preserves $P(X,Y)=\mathrm{Sc}(XY)$; for $\mathrm{Sd}_Q$,
$$
P(\mathrm{Sd}_Q X,\mathrm{Sd}_Q Y)=\mathrm{Sc}\bigl((Q^{*}Q)X(Q^{*}Q)Y\bigr),
$$
which equals $P(X,Y)$ for all $X,Y$ exactly when $Q^{*}Q=e_t$, that is when $Q$ is $*$-unitary. The table is the reason the two actions are not interchangeable. A congruence can move the scalar part, $H$ and the spectrum while preserving the norm; a $*$-unitary similarity fixes the scalar part, $H$, $\mathrm{Kr}$, $P$ and the spectrum.

## Orbits and Frames

On $\mathbb{B}_\Phi$, with $X=ip_0e_t+\vec p$ and $N(X)=-p_0^2+\lvert\vec p\rvert^2$, the congruence group $G$ leaves each level set of $N$ invariant. The non-zero orbits are the two sheets of the timelike hyperboloids, the one spacelike hyperboloid and the two non-zero null sheets; the origin is fixed. On $\mathbb{B}_\Psi$, the $*$-unitary similarities are unitary conjugations in the matrix image. They preserve the trace $2\,\mathrm{Sc}$, the norm and the spectrum. The larger congruence group with $\lvert N(Q)\rvert=1$ need not preserve the trace: it moves the scalar part.

## The Null-Parameter Degeneration

A congruence with $N(Q)\ne0$ is invertible. If $Q\ne0$ and $N(Q)=0$, write $Q=uv^{*}$ in the matrix image with column vectors $u,v$. Then
$$
\mathrm{Sd}_Q(X)=u(v^{*}Xv)u^{*}.
$$
As a complex-linear map $\mathrm{Sd}_Q$ has rank one, image the complex line $\mathbb{C}uu^{*}$ and kernel the complex hyperplane $\{X:v^{*}Xv=0\}$. On $\mathbb{B}_\Phi$ the scalar $v^{*}Xv$ is purely imaginary, so the image is the real line $i\mathbb{R}uu^{*}$. This degeneration is a property of the larger congruence family and not of the $*$-unitary subgroup, whose elements have $\lvert N(U)\rvert=1$.

## Limits

The article compares two algebraic group actions. It assumes no physical change of frame, no physical transformation group and no probability interpretation.

## Summary

The $*$-unitary similarity $\mathrm{Ad}_U$ with $UU^{*}=e_t$ is the subfamily of the unit-norm congruence $\mathrm{Sd}_Q$ with $\lvert N(Q)\rvert=1$ satisfying $U^{*}=U^{-1}$. Both preserve the star, the two sectors, $N$, and $\mathrm{Kr}$; $\mathrm{Ad}_U$ preserves $2\,\mathrm{Sc}$, $H$ and the spectrum in general, while $\mathrm{Sd}_Q$ need not. The congruence group has the non-zero orbits of the level sets of $N$ on $\mathbb{B}_\Phi$ and degenerates at non-zero null parameters.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathrm{Ad}_U$ | $X\mapsto UXU^{*}$ for $UU^{*}=e_t$ |
| $\mathrm{Sd}_Q$ | $X\mapsto QXQ^{*}$ for $\lvert N(Q)\rvert=1$ |
| $G$ | $\{Q\in\mathbb{B}:\lvert N(Q)\rvert=1\}$ |
| $N$ | quaternionic norm |

## Further Reading

- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The congruence action and its orbits.
- [Norm and Unitary Conventions](norm-and-unitary-conventions.html). $*$-unitary elements and norm conventions.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). Multiplicativity of $N$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The sectors preserved by both actions.
