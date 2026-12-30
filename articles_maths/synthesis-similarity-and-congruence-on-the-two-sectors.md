# __Similarity, Congruence and the Orbits on the Two Sectors__

## Introduction

Two group actions on the biquaternion algebra are often mentioned together: the $*$-unitary similarity $\tilde Q_1\mapsto \tilde U\tilde Q_1\tilde U^{*}$ with $\tilde U\tilde U^{*}=e_t$, and the unit-norm congruence $\tilde Q_1\mapsto \tilde Q\tilde Q_1\tilde Q^{*}$ with $\lvert N(\tilde Q)\rvert=1$. This article compares them: their groups, the functions each preserves, their intersection and their different behavior on the two sectors.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the congruence group and orbits | [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html) |
| norms and unitary conventions | [Norm and Unitary Conventions](norm-and-unitary-conventions.html) |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the norm and its multiplicativity | [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |

## The Two Actions

**$*$-unitary similarity.** For $\tilde U\in\mathbb{B}$ with $\tilde U\tilde U^{*}=e_t$, put

$$
\mathrm{Ad}_{\tilde U}(\tilde Q_1)=\tilde U\tilde Q_1\tilde U^{*}.
$$

Since $\tilde U^{*}=\tilde U^{-1}$, this is a similarity and a $*$-automorphism. It maps each sector to itself, preserves the spectrum, and fixes $2\,\mathrm{Sc}\,\tilde Q_1$ and $N(\tilde Q_1)$ as proved in the invariants article.

**Unit-norm congruence.** For $\tilde Q\in\mathbb{B}$ with $\lvert N(\tilde Q)\rvert=1$, put

$$
\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^{*}.
$$

For every $\tilde Q\in\mathbb{B}$ and $\tilde Q_1\in\mathbb{B}$,

$$
(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))^{*}=\tilde Q\tilde Q_1^{*}\tilde Q^{*}.
$$

On $\tilde Q_1\in\mathbb{B}_\Phi$ this equals $-\tilde Q\tilde Q_1\tilde Q^{*}$, so $\mathrm{Sd}_{\tilde Q}$ preserves $\mathbb{B}_\Phi$; on $\tilde Q_1\in\mathbb{B}_\Psi$ it equals $\tilde Q\tilde Q_1\tilde Q^{*}$, so it preserves $\mathbb{B}_\Psi$. The norm transforms by

$$
N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=N(\tilde Q)N(\tilde Q_1)N(\tilde Q^{*})=\lvert N(\tilde Q)\rvert^2N(\tilde Q_1).
$$

Thus $N$ is preserved exactly for $\lvert N(\tilde Q)\rvert=1$. The group $G=\{\tilde Q:\lvert N(\tilde Q)\rvert=1\}$ contains the central scalars $\exp(i\theta)e_t$, which act trivially; on $\mathbb{B}_\Phi$ its effective action is the proper orthochronous orthogonal action of the quadratic $N$, and on $\mathbb{B}_\Psi$ it is the corresponding congruence action preserving $N$, not $H$.

## The Intersection

The two actions coincide exactly when $\tilde U^{*}=\tilde U^{-1}$:

$$
\mathrm{Ad}_{\tilde U}(\tilde Q_1)=\tilde U\tilde Q_1\tilde U^{*}=\tilde U\tilde Q_1\tilde U^{-1}=\mathrm{Sd}_{\tilde U}(\tilde Q_1).
$$

If $\tilde U\tilde U^{*}=e_t$, then $\lvert N(\tilde U)\rvert=1$, so the $*$-unitary similarities form a subgroup of the unit-norm congruences. Conversely, a unit-norm $\tilde Q$ satisfies $\tilde Q^{*}=\tilde Q^{-1}$ exactly when $\tilde Q^{*}\tilde Q=e_t$, so the intersection is the $*$-unitary group.

## Which Functions Each Preserves

The following table records the functions fixed by each action:

| function | $\mathrm{Ad}_{\tilde U}$, $\tilde U\tilde U^{*}=e_t$ | $\mathrm{Sd}_{\tilde Q}$, $\lvert N(\tilde Q)\rvert=1$ |
|---|---|---|
| star ${}^{*}$ | yes | yes |
| $2\,\mathrm{Sc}$ | yes | in general no |
| $N$ | yes | yes |
| $H$ | yes | in general no |
| $\mathrm{Kr}$ | yes | yes |
| spectrum | yes | in general no |
| $P$ | yes | no in general (yes iff $\tilde Q^{*}=\tilde Q^{-1}$) |

The preservation of $\mathrm{Kr}$ by $\mathrm{Sd}_{\tilde Q}$ follows from the restriction rule: $\mathrm{Kr}=N$ on $\mathbb{B}_\Psi$ and $\mathrm{Kr}=-N$ on $\mathbb{B}_\Phi$, and $\mathrm{Sd}_{\tilde Q}$ preserves each sector and $N$. The entry for $P$: $\mathrm{Ad}_{\tilde U}$ is an algebra automorphism fixing $2\,\mathrm{Sc}$, so it preserves $P(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$; for $\mathrm{Sd}_{\tilde Q}$,
$$
P(\mathrm{Sd}_{\tilde Q} \tilde Q_1,\mathrm{Sd}_{\tilde Q} \tilde Q_2)=\mathrm{Sc}\bigl((\tilde Q^{*}\tilde Q)\tilde Q_1(\tilde Q^{*}\tilde Q)\tilde Q_2\bigr),
$$
which equals $P(\tilde Q_1,\tilde Q_2)$ for all $\tilde Q_1,\tilde Q_2$ exactly when $\tilde Q^{*}\tilde Q=e_t$, that is when $\tilde Q$ is $*$-unitary. The table is the reason the two actions are not interchangeable. A congruence can move the scalar part, $H$ and the spectrum while preserving the norm; a $*$-unitary similarity fixes the scalar part, $H$, $\mathrm{Kr}$, $P$ and the spectrum.

## Orbits and Frames

On $\mathbb{B}_\Phi$, with $\tilde Q_1=iq'_te_t+\vec q$ and $N(\tilde Q_1)=-q'_t{}^2+\lvert\vec q\rvert^2$, the congruence group $G$ leaves each level set of $N$ invariant. The non-zero orbits are the two sheets of the timelike hyperboloids, the one spacelike hyperboloid and the two non-zero null sheets; the origin is fixed. On $\mathbb{B}_\Psi$, the $*$-unitary similarities are unitary conjugations in the matrix image. They preserve the trace $2\,\mathrm{Sc}$, the norm and the spectrum. The larger congruence group with $\lvert N(\tilde Q)\rvert=1$ need not preserve the trace: it moves the scalar part.

## The Null-Parameter Degeneration

A congruence with $N(\tilde Q)\ne0$ is invertible. If $\tilde Q\ne0$ and $N(\tilde Q)=0$, write $\tilde Q=uv^{*}$ in the matrix image with column vectors $u,v$. Then
$$
\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=u(v^{*}\tilde Q_1v)u^{*}.
$$
As a complex-linear map $\mathrm{Sd}_{\tilde Q}$ has rank one, image the complex line $\mathbb{C}uu^{*}$ and kernel the complex hyperplane $\{\tilde Q_1:v^{*}\tilde Q_1v=0\}$. On $\mathbb{B}_\Phi$ the scalar $v^{*}\tilde Q_1v$ is purely imaginary, so the image is the real line $i\mathbb{R}uu^{*}$. This degeneration is a property of the larger congruence family and not of the $*$-unitary subgroup, whose elements have $\lvert N(\tilde U)\rvert=1$.

## Limits

The article compares two algebraic group actions. It assumes no physical change of frame, no physical transformation group and no probability interpretation.

## Summary

The $*$-unitary similarity $\mathrm{Ad}_{\tilde U}$ with $\tilde U\tilde U^{*}=e_t$ is the subfamily of the unit-norm congruence $\mathrm{Sd}_{\tilde Q}$ with $\lvert N(\tilde Q)\rvert=1$ satisfying $\tilde U^{*}=\tilde U^{-1}$. Both preserve the star, the two sectors, $N$, and $\mathrm{Kr}$; $\mathrm{Ad}_{\tilde U}$ preserves $2\,\mathrm{Sc}$, $H$ and the spectrum in general, while $\mathrm{Sd}_{\tilde Q}$ need not. The congruence group has the non-zero orbits of the level sets of $N$ on $\mathbb{B}_\Phi$ and degenerates at non-zero null parameters.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathrm{Ad}_{\tilde U}$ | $\tilde Q_1\mapsto \tilde U\tilde Q_1\tilde U^{*}$ for $\tilde U\tilde U^{*}=e_t$ |
| $\mathrm{Sd}_{\tilde Q}$ | $\tilde Q_1\mapsto \tilde Q\tilde Q_1\tilde Q^{*}$ for $\lvert N(\tilde Q)\rvert=1$ |
| $G$ | $\{\tilde Q\in\mathbb{B}:\lvert N(\tilde Q)\rvert=1\}$ |
| $N$ | quaternionic norm |

## Further Reading

- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The congruence action and its orbits.
- [Norm and Unitary Conventions](norm-and-unitary-conventions.html). $*$-unitary elements and norm conventions.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). Multiplicativity of $N$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The sectors preserved by both actions.
- [Similarity and Congruence on the Two Sectors](similarity-and-congruence-on-the-two-sectors.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
