# __The Null Cones, the Idempotents and the Squaring Map__

## Introduction

The two sectors meet at their null cones. The central $i$ carries one cone to the other, and the squaring map carries the whole material sector into the Hermitian sector. This article relates the material null cone to the rank-one Hermitian idempotents and compares the image of the squaring map with the informational null cone and positive cone.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the topology of the zero-divisor cone | [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html) |
| the carriers and the zero-divisor cone | [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html) |
| the four strata | [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html) |
| the squaring map and its fibres | [The Squaring Map and the Level Sets of $N$ in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the characteristic quadratic | [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html) |
| the four forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |

## The Null Cones

On $\mathbb{B}_\Psi$ the null set of $N$ is

$$
\mathcal{N}_\Psi=\{Q\in\mathbb{B}_\Psi:Q\ne0,\ N(Q)=0\}=\{t e_t+i\vec s:t\ne0,\ t^2=\lvert\vec s\rvert^2\},
$$

the punctured two-sheeted light cone. On $\mathbb{B}_\Phi$ the corresponding set is

$$
\mathcal{N}_\Phi=\{X\in\mathbb{B}_\Phi:X\ne0,\ N(X)=0\}=\{ip_0e_t+\vec p:p_0\ne0,\ p_0^2=\lvert\vec p\rvert^2\},
$$

the material null cone. Both are punctured two-sheeted cones of real dimension three; their closures add the origin as apex.

## The Material Cone and the Rank-One Idempotents

Let $X\in\mathcal{N}_\Phi$, so $p_0\ne0$ and $p_0=\pm\lvert\vec p\rvert$. Put $\vec n=\vec p/p_0\in S^2$, and define

$$
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12\bigl(e_t-i\vec n\bigr).
$$

Since $(i\vec n)^2=e_t$, this element is a Hermitian idempotent of rank one. For $p_0\ne0$,

$$
X=2ip_0\,\tilde\Pi_{\mathrm{id},--}(\vec n)
=ip_0e_t+p_0\vec n.
$$

Thus

$$
\mathcal{N}_\Phi=\{2ip_0\,\tilde\Pi_{\mathrm{id},--}(\vec n):p_0\in\mathbb{R}^{\times},\ \vec n\in S^2\},
$$

with the parametrisation bijective (the coordinate $p_0$ is recovered from the $e_t$-coefficient and $\vec n$ from $\vec p/p_0$); the two sheets are $p_0>0$ and $p_0<0$. Under the central $i$,

$$
J(X)=iX=-2p_0\,\tilde\Pi_{\mathrm{id},--}(\vec n),
$$

which is a real multiple of a rank-one Hermitian idempotent. This is the precise sense in which the central $i$ carries the material null cone onto the cone over the rank-one idempotents in $\mathbb{B}_\Psi$.

## The Squaring Map

For $X=ip_0e_t+\vec p\in\mathbb{B}_\Phi$,

$$
X^2=-(p_0^2+\lvert\vec p\rvert^2)e_t+2ip_0\vec p\in\mathbb{B}_\Psi.
$$

Hence the squaring map $X\mapsto X^2$ sends $\mathbb{B}_\Phi$ into $\mathbb{B}_\Psi$. The norm is multiplicative:

$$
N(X^2)=N(X)^2.
$$

The image of the squaring map is the cone

$$
\mathbb{B}_\Phi^2=\{S=-ae_t+i\vec b\in\mathbb{B}_\Psi:a\ge0,\ \lvert\vec b\rvert\le a\}
=\{S\in\mathbb{B}_\Psi:t\le0,\ N(S)\ge0\}.
$$

This is the negative of the positive cone $C=\{t\ge\lvert\vec s\rvert\}$ of $\mathbb{B}_\Psi$; its boundary is the past sheet $\{t\le0,\ N=0\}$ of the null cone, and its apex is $0$.

## Fibres and the Singular Set

For $S=-ae_t+i\vec b$ in the image:

- if $\vec b\ne0$, the fibre over $S$ consists of the solutions of $p_0^2$ of $z^2-az+\tfrac14\lvert\vec b\rvert^2=0$ with the two signs of $p_0$ and $\vec p=\vec b/(2p_0)$; it has four points for $\lvert\vec b\rvert<a$ and two points for $\lvert\vec b\rvert=a$;
- if $\vec b=0$ and $a>0$, the fibre is the sphere $\lvert\vec p\rvert=\sqrt a$ together with the two points $\pm\sqrt a\,ie_t$;
- the fibre of $0$ is $\{0\}$.

At $X\in\mathbb{B}_\Phi$ the differential of $X\mapsto X^2$ is $d(X^2)_X(H)=XH+HX$. In the real coordinates $(p_0,p_x,p_y,p_z)$ on the source and $(a,b_x,b_y,b_z)$ on the target, its determinant is

$$
\det d(X^2)_X=-16\,N(X)\,p_0^2.
$$

Hence the critical set is the union of the null cone and the vector carrier $\mathfrak{k}=\{p_0=0\}=\mathbb{R}^3$. Off this set the squaring map is a local diffeomorphism onto its image; on the null cone and the carrier it drops rank. The image cone is the negative component of $\{N\ge0\}$ in $\mathbb{B}_\Psi$, and the positive cone $C$ is the other component; their boundaries are the two opposite sheets of the null cone, and the cones meet only at $0$.

## The Two Maps Compared

The two maps between the sectors have different algebraic characters:

| map | degree | action on $N$ | image |
|---|---|---|---|
| $J(X)=iX$ | linear | $N(JX)=-N(X)$ | all of $\mathbb{B}_\Psi$ |
| $X\mapsto X^2$ | quadratic | $N(X^2)=N(X)^2$ | the negative Lorentz cone $-\!C$ |

The linear exchange reverses the sign of the norm and is invertible; the squaring map preserves the sign of the squared norm and is not invertible, with branching on the null cone and the vector carrier. Both maps carry the material null cone into the informational null cone.

## Limits

The article treats the null cones, idempotents and squaring map as algebraic sets and maps. It uses no physical light cone, no dynamics, no state and no probability interpretation.

## Summary

The material null cone is exactly the set $\{2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n):p_0\in\mathbb{R}^{\times},\ \vec n\in S^2\}$ of imaginary multiples of rank-one Hermitian idempotents. The squaring map sends $\mathbb{B}_\Phi$ onto the negative Lorentz cone $\{t\le0,\ N\ge0\}$ in $\mathbb{B}_\Psi$, with $N(X^2)=N(X)^2$; its critical set is the union of the null cone and the vector carrier. The central $i$ gives a linear invertible exchange with $N(JX)=-N(X)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal{N}_\Psi,\mathcal{N}_\Phi$ | the two null cones |
| $\tilde\Pi_{\mathrm{id},--}(\vec n)$ | $\tfrac12(e_t-i\vec n)$, rank-one Hermitian idempotent |
| $\mathfrak{k}$ | the vector carrier $\{p_0=0\}$ |
| $C$ | the positive cone $\{t\ge\lvert\vec s\rvert\}$ in $\mathbb{B}_\Psi$ |

## Further Reading

- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The cone parametrization and annihilators.
- [The Squaring Map and the Level Sets of $N$ in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The image, fibres and differential.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html). The topology of the ambient cone.
- [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html). The strata and the idempotent identity.
