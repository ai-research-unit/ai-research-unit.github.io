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

Let $J(\tilde Q)=i\tilde Q$, equivalently $J=L_{ie_t}$. Since $i$ is central and $i^2=-1$,

$$
J(\mathbb{B}_\Phi)=\mathbb{B}_\Psi,\qquad
J(\mathbb{B}_\Psi)=\mathbb{B}_\Phi,\qquad
J^2=-\mathrm{id}.
$$

Thus $J$ is an invertible real-linear (indeed complex-linear) map with $J^{-1}=-J$. It is multiplication by the central element $ie_t$, so $J(\tilde Q_1\tilde Q_2)=J(\tilde Q_1)\tilde Q_2=\tilde Q_1J(\tilde Q_2)$; it is not an algebra automorphism: $J(\tilde Q_1)J(\tilde Q_2)=-\tilde Q_1\tilde Q_2$ and $J(e_t)=ie_t\ne e_t$. It is a complex-linear automorphism of the underlying space.

For the star, using $\bar{i}=-i$ and ${}^{*}=\bar{\cdot}\circ{}^{\natural}$,

$$
(J\tilde Q)^{*}=(i\tilde Q)^{*}=-i\tilde Q^{*}=-J(\tilde Q^{*}).
$$

Hence $J$ exchanges the fixed and anti-fixed spaces of ${}^{*}$: if $\tilde Q^{*}=\tilde Q$, then $(J\tilde Q)^{*}=-J\tilde Q$; if $\tilde Q^{*}=-\tilde Q$, then $(J\tilde Q)^{*}=J\tilde Q$.

## The Coordinate Dictionary

Write $\tilde Q=iq'_te_t+\vec q\in\mathbb{B}_\Phi$, with $q'_t\in\mathbb{R}$ and $\vec q\in\mathbb{R}^3$. Then

$$
J(\tilde Q)=i(iq'_te_t+\vec q)=-q'_te_t+i\vec q\in\mathbb{B}_\Psi,
$$

so the coordinate dictionary is

$$
(q'_t,\vec q)\longmapsto (q_t,\vec q')=(-q'_t,\vec q).
$$

Conversely, for $\tilde Q=q_te_t+i\vec q'\in\mathbb{B}_\Psi$,

$$
J(\tilde Q)=iq_te_t-\vec q'\in\mathbb{B}_\Phi,
$$

which sends $(q_t,\vec q')$ to $(q'_t,\vec q)=(q_t,-\vec q')$ in the convention $\tilde Q=iq'_te_t+\vec q$.

## Action on the Scalar Part and the Forms

The scalar part is real-linear. From $J(\tilde Q)=-q'_te_t+i\vec q$,

$$
\mathrm{Sc}(J\tilde Q)=-q'_t,
\qquad
2\,\mathrm{Sc}(J\tilde Q)=-2q'_t.
$$

For the four quadratic values, with $P=H$ on $\mathbb{B}_\Psi$ and $P=-H$ on $\mathbb{B}_\Phi$, and with $N$ the quaternionic norm:

$$
H(J\tilde Q)=H(\tilde Q),\qquad
\mathrm{Kr}(J\tilde Q)=\mathrm{Kr}(\tilde Q),\qquad
P(J\tilde Q)=-P(\tilde Q),\qquad
N(J\tilde Q)=-N(\tilde Q).
$$

The signs come from the central factor: $H$ and $\mathrm{Kr}$ are insensitive to it, while $P$ and $N$ are quadratic in a complex-linear slot and change sign under $i^2=-1$. The map $J$ preserves the null sets of $N$ and of $\mathrm{Kr}$; on the sectors, where $P$ and $N$ are real, it interchanges their positive and negative values.

On the polarizations the same computation gives, for $\tilde Q_1,\tilde Q_2\in\mathbb{B}$,

$$
H(J\tilde Q_1,J\tilde Q_2)=H(\tilde Q_1,\tilde Q_2),\quad
\mathrm{Kr}(J\tilde Q_1,J\tilde Q_2)=\mathrm{Kr}(\tilde Q_1,\tilde Q_2),
$$
$$
P(J\tilde Q_1,J\tilde Q_2)=-P(\tilde Q_1,\tilde Q_2),\quad
N(J\tilde Q_1,J\tilde Q_2)=-N(\tilde Q_1,\tilde Q_2).
$$

## The Exchange on the Centre

On the centre $\mathbb{B}_C=\mathbb{R}e_t\oplus\mathbb{R}ie_t$, write $z=q_t+i q'_t$ with $q_t,q'_t\in\mathbb{R}$. The map $J$ is multiplication by $i$ on this plane, hence the quarter turn $z\mapsto iz$; its fourth power is the identity and its square is the antipodal map.

## Limits

The article treats the exchange as an algebraic map of the two sectors. It introduces no physical time, energy or frame, and no probability interpretation.

## Summary

The map $J=L_{ie_t}$ satisfies $J(\mathbb{B}_\Phi)=\mathbb{B}_\Psi$, $J(\mathbb{B}_\Psi)=\mathbb{B}_\Phi$, $J^2=-\mathrm{id}$ and $(J\tilde Q)^{*}=-J(\tilde Q^{*})$. In coordinates it sends $(q'_t,\vec q)$ to $(q_t,\vec q')=(-q'_t,\vec q)$. On the four forms it preserves $H$ and $\mathrm{Kr}$ and negates $P$ and $N$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $J$ | multiplication by $i$ |
| $\mathbb{B}_\Psi,\mathbb{B}_\Phi$ | the two sectors |
| $P,N,H,\mathrm{Kr}$ | the four forms |
| $(q_t,\vec q')$, $(q'_t,\vec q)$ | coordinates on $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$ |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two sectors and the star.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four forms.
- [The Plain Bilinear Product](the-plain-bilinear-product.html). The algebra and the central imaginary.
