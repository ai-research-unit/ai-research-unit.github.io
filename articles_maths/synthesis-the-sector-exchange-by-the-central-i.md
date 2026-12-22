# __The Sector Exchange by the Central \(i\)__

## Introduction

Multiplication by the central imaginary $i$ is the simplest map that moves between the two sectors. This article states its properties, the coordinate dictionary it induces and its action on the scalar part and the four forms.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two sectors and their bases | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the algebra and the central imaginary | [The Plain Bilinear Product](the-plain-bilinear-product.html) |
| the four forms and their halves | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the forms and conventions | [Product and Form Conventions](product-and-form-conventions.html) |

## The Map and Its Square

Let $J(X)=iX$, equivalently $J=L_{ie_t}$. Since $i$ is central and $i^2=-1$,

$$
J(\mathbb{B}_\Phi)=\mathbb{B}_\Psi,\qquad
J(\mathbb{B}_\Psi)=\mathbb{B}_\Phi,\qquad
J^2=-\mathrm{id}.
$$

Thus $J$ is an invertible real-linear (indeed complex-linear) map with $J^{-1}=-J$. It is multiplication by the central element $ie_t$, so $J(XY)=J(X)Y=XJ(Y)$; it is not an algebra automorphism: $J(X)J(Y)=-XY$ and $J(e_t)=ie_t\ne e_t$. It is a complex-linear automorphism of the underlying space.

For the star, using $\bar{i}=-i$ and ${}^{*}=\bar{\cdot}\circ{}^{\natural}$,

$$
(JX)^{*}=(iX)^{*}=-iX^{*}=-J(X^{*}).
$$

Hence $J$ exchanges the fixed and anti-fixed spaces of ${}^{*}$: if $X^{*}=X$, then $(JX)^{*}=-JX$; if $X^{*}=-X$, then $(JX)^{*}=JX$.

## The Coordinate Dictionary

Write $X=ip_0e_t+\vec p\in\mathbb{B}_\Phi$, with $p_0\in\mathbb{R}$ and $\vec p\in\mathbb{R}^3$. Then

$$
J(X)=i(ip_0e_t+\vec p)=-p_0e_t+i\vec p\in\mathbb{B}_\Psi,
$$

so the coordinate dictionary is

$$
(p_0,\vec p)\longmapsto (t,\vec s)=(-p_0,\vec p).
$$

Conversely, for $X=t e_t+i\vec s\in\mathbb{B}_\Psi$,

$$
J(X)=it e_t-\vec s\in\mathbb{B}_\Phi,
$$

which sends $(t,\vec s)$ to $(p_0,\vec p)=(t,-\vec s)$ in the convention $X=ip_0e_t+\vec p$.

## Action on the Scalar Part and the Forms

The scalar part is real-linear. From $J(X)=-p_0e_t+i\vec p$,

$$
\mathrm{Sc}(JX)=-p_0,
\qquad
2\,\mathrm{Sc}(JX)=-2p_0.
$$

For the four quadratic values, with $P=H$ on $\mathbb{B}_\Psi$ and $P=-H$ on $\mathbb{B}_\Phi$, and with $N$ the quaternionic norm:

$$
H(JX)=H(X),\qquad
\mathrm{Kr}(JX)=\mathrm{Kr}(X),\qquad
P(JX)=-P(X),\qquad
N(JX)=-N(X).
$$

The signs come from the central factor: $H$ and $\mathrm{Kr}$ are insensitive to it, while $P$ and $N$ are quadratic in a complex-linear slot and change sign under $i^2=-1$. The map $J$ preserves the null sets of $N$ and of $\mathrm{Kr}$; on the sectors, where $P$ and $N$ are real, it interchanges their positive and negative values.

On the polarizations the same computation gives, for $X_1,X_2\in\mathbb{B}$,

$$
H(JX_1,JX_2)=H(X_1,X_2),\quad
\mathrm{Kr}(JX_1,JX_2)=\mathrm{Kr}(X_1,X_2),
$$
$$
P(JX_1,JX_2)=-P(X_1,X_2),\quad
N(JX_1,JX_2)=-N(X_1,X_2).
$$

## The Exchange on the Centre

On the centre $\mathbb{B}_C=\mathbb{R}e_t\oplus\mathbb{R}ie_t$, write $z=t+i p_0$ with $t,p_0\in\mathbb{R}$. The map $J$ is multiplication by $i$ on this plane, hence the quarter turn $z\mapsto iz$; its fourth power is the identity and its square is the antipodal map.

## Limits

The article treats the exchange as an algebraic map of the two sectors. It introduces no physical time, energy or frame, and no probability interpretation.

## Summary

The map $J=L_{ie_t}$ satisfies $J(\mathbb{B}_\Phi)=\mathbb{B}_\Psi$, $J(\mathbb{B}_\Psi)=\mathbb{B}_\Phi$, $J^2=-\mathrm{id}$ and $(JX)^{*}=-J(X^{*})$. In coordinates it sends $(p_0,\vec p)$ to $(t,\vec s)=(-p_0,\vec p)$. On the four forms it preserves $H$ and $\mathrm{Kr}$ and negates $P$ and $N$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $J$ | multiplication by $i$ |
| $\mathbb{B}_\Psi,\mathbb{B}_\Phi$ | the two sectors |
| $P,N,H,\mathrm{Kr}$ | the four forms |
| $(t,\vec s)$, $(p_0,\vec p)$ | coordinates on $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$ |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two sectors and the star.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four forms.
- [The Plain Bilinear Product](the-plain-bilinear-product.html). The algebra and the central imaginary.
