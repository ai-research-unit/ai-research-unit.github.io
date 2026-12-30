# __The N-Null Cones, the Idempotents and the Squaring Map__

## Introduction

The two sectors meet at their N-null cones. The central $i$ carries one cone to the other, and the squaring map carries the whole material sector into the Hermitian sector. This article relates the material N-null cone to the rank-one Hermitian idempotents and compares the image of the squaring map with the informational N-null cone and positive cone.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the topology of the zero-divisor cone | [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html) |
| the carriers and the zero-divisor cone | [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html) |
| the four strata | [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html) |
| the squaring map and its fibres | [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the characteristic quadratic | [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html) |
| the four forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |

## The N-Null Cones

On $\mathbb{B}_\Psi$ the N-null set of $N$ is

$$
\mathcal{N}_\Psi=\{\tilde Q\in\mathbb{B}_\Psi:\tilde Q\ne0,\ N(\tilde Q)=0\}=\{q_te_t+i\vec q':q_t\ne0,\ q_t^2=\lvert\vec q'\rvert^2\},
$$

the punctured two-sheeted light cone. On $\mathbb{B}_\Phi$ the corresponding set is

$$
\mathcal{N}_\Phi=\{\tilde Q_1\in\mathbb{B}_\Phi:\tilde Q_1\ne0,\ N(\tilde Q_1)=0\}=\{iq'_te_t+\vec q:q'_t\ne0,\ q'_t{}^2=\lvert\vec q\rvert^2\},
$$

the material N-null cone. Both are punctured two-sheeted cones of real dimension three; their closures add the origin as apex.

## The Material Cone and the Rank-One Idempotents

Let $\tilde Q_1\in\mathcal{N}_\Phi$, so $q'_t\ne0$ and $q'_t=\pm\lvert\vec q\rvert$. Put $\vec n=\vec q/q'_t\in S^2$, and define

$$
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12\bigl(e_t-i\vec n\bigr).
$$

Since $(i\vec n)^2=e_t$, this element is a Hermitian idempotent of rank one. For $q'_t\ne0$,

$$
\tilde Q_1=2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n)
=iq'_te_t+q'_t\vec n.
$$

Thus

$$
\mathcal{N}_\Phi=\{2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n):q'_t\in\mathbb{R}^{\times},\ \vec n\in S^2\},
$$

with the parametrisation bijective (the coordinate $q'_t$ is recovered from the $e_t$-coefficient and $\vec n$ from $\vec q/q'_t$); the two sheets are $q'_t>0$ and $q'_t<0$. Under the central $i$,

$$
J(\tilde Q_1)=i\tilde Q_1=-2q'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n),
$$

which is a real multiple of a rank-one Hermitian idempotent. This is the precise sense in which the central $i$ carries the material N-null cone onto the cone over the rank-one idempotents in $\mathbb{B}_\Psi$.

## The Squaring Map

For $\tilde Q_1=iq'_te_t+\vec q\in\mathbb{B}_\Phi$,

$$
\tilde Q_1^2=-(q'_t{}^2+\lvert\vec q\rvert^2)e_t+2iq'_t\vec q\in\mathbb{B}_\Psi.
$$

Hence the squaring map $\tilde Q_1\mapsto \tilde Q_1^2$ sends $\mathbb{B}_\Phi$ into $\mathbb{B}_\Psi$. The norm is multiplicative:

$$
N(\tilde Q_1^2)=N(\tilde Q_1)^2.
$$

The image of the squaring map is the cone

$$
\mathbb{B}_\Phi^2=\{S=-ae_t+i\vec b\in\mathbb{B}_\Psi:a\ge0,\ \lvert\vec b\rvert\le a\}
=\{S\in\mathbb{B}_\Psi:q_t\le0,\ N(S)\ge0\}.
$$

This is the negative of the positive cone $C=\{q_t\ge\lvert\vec q'\rvert\}$ of $\mathbb{B}_\Psi$; its boundary is the past sheet $\{q_t\le0,\ N=0\}$ of the N-null cone, and its apex is $0$.

## The Informational Cone and the Same Idempotents

The informational N-null cone has the parallel description
$$
\mathcal{N}_\Psi=\{2q_t\,\tilde\Pi(\vec n):q_t\in\mathbb{R}^{\times},\ \vec n\in S^2\},
\qquad
\tilde\Pi(\vec n)=\tfrac12(e_t+i\vec n),
$$
where $\tilde\Pi(\vec n)$ is the rank-one Hermitian idempotent of the opposite orientation. Indeed $2q_t\tilde\Pi(\vec n)=q_te_t+iq_t\vec n$, which is a Hermitian element with $q_t^2=|\vec q'|^2$. The two parametrisations are exchanged by the central $i$:
$$
i\bigl(2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)\bigr)
=2(-q'_t)\tilde\Pi(-\vec n)
=-2q'_t\tilde\Pi_{\mathrm{id},--}(\vec n),
$$
a real multiple of a rank-one idempotent, while the squaring map sends $2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$ to zero. Thus the material N-null cone consists of imaginary nonzero multiples of rank-one Hermitian idempotents, and the informational N-null cone consists of real nonzero multiples of the same idempotents.

## All Rank-One Idempotents

Every rank-one Hermitian idempotent of $\mathbb B_\Psi$ has the form $\tilde\Pi(\vec n)=\tfrac12(e_t+i\vec n)$ with $\vec n\in S^2$ (up to the orientation sign, which is the choice of $\vec n\mapsto-\vec n$). In the matrix model $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$ these are exactly the rank-one orthogonal projectors: an idempotent $P=P^2=P^{*}$ has trace $0,1$ or $2$; trace $2$ gives $P=e_t$, trace $0$ gives $P=0$, and trace $1$ means $2\,\mathrm{Sc}(P)=1$, so the scalar part is $1/2$, and $\det(P)=0$ means $N(P)=1/4-|\vec p|^2=0$, hence $|\vec p|=1/2$. Writing $\vec n=2\vec p$ gives $|\vec n|=1$ and $P=\tfrac12(e_t+i\vec n)$. The converse is a direct square: $(e_t+i\vec n)^2=e_t+2i\vec n+(i\vec n)^2=2(e_t+i\vec n)$ since $(i\vec n)^2=-e_t$ for $|\vec n|=1$. Thus the rank-one idempotents form a two-sphere, and the cone over it is the N-null cone.

This also explains the two sheets. The parameter $q'_t$ in the material parametrisation is the coefficient of $ie_t$; the sign of $q'_t$ selects the sheet. The map $\vec n\mapsto-\vec n$ exchanges the two orientations of the rank-one idempotent but does not change $q'_t$; the two signs of $q'_t$ exchange the two components of the punctured cone. The closure adds only the apex, since the map $(q'_t,\vec n)\mapsto 2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$ extends continuously to $q'_t=0$ with value $0$.

## The Topology of the Two Cones

Each punctured N-null cone is homeomorphic to $\mathbb R^{\times}\times S^2$, hence has two connected components, each homotopy equivalent to $S^2$. The closure in the ambient four-dimensional space adds the apex and is homeomorphic to the cone $(C(S^2)\sqcup C(S^2))/(\text{two apexes identified})$, the double cone. The complement has three components: the positive cone, the negative cone and the exterior region of the indefinite form; in the material sector the corresponding regions are the two sign components of $N$ and the cone exterior. The topology of the ambient zero-divisor cone is in [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html), and the slice meets only the idempotent-type part, not the pure-nilpotent part of the ambient cone.

## Fibres and the Singular Set

For $S=-ae_t+i\vec b$ in the image:

- if $\vec b\ne0$, the fibre over $S$ consists of the solutions of $q'_t{}^2$ of $z^2-az+\tfrac14\lvert\vec b\rvert^2=0$ with the two signs of $q'_t$ and $\vec q=\vec b/(2q'_t)$; it has four points for $\lvert\vec b\rvert<a$ and two points for $\lvert\vec b\rvert=a$;
- if $\vec b=0$ and $a>0$, the fibre is the sphere $\lvert\vec q\rvert=\sqrt a$ together with the two points $\pm\sqrt a\,ie_t$;
- the fibre of $0$ is $\{0\}$.

At $\tilde Q_1\in\mathbb{B}_\Phi$ the differential of $\tilde Q_1\mapsto \tilde Q_1^2$ is $d(\tilde Q_1^2)_{\tilde Q_1}(H)=\tilde Q_1H+H\tilde Q_1$. In the real coordinates $(q'_t,p_x,p_y,p_z)$ on the source and $(a,b_x,b_y,b_z)$ on the target, its determinant is

$$
\det d(\tilde Q_1^2)_{\tilde Q_1}=-16\,N(\tilde Q_1)\,q'_t{}^2.
$$

In the target coordinates $(q_t,\vec q')=(-a,\vec b)$ of the image the determinant is $+16\,N(\tilde Q_1)\,q'_t{}^2$.

Hence the critical set is the union of the N-null cone and the vector carrier $\mathfrak{k}=\{q'_t=0\}=\mathbb{R}^3$. Off this set the squaring map is a local diffeomorphism onto its image; on the N-null cone and the carrier it drops rank. The image cone is the negative component of $\{N\ge0\}$ in $\mathbb{B}_\Psi$, and the positive cone $C$ is the other component; their boundaries are the two opposite sheets of the N-null cone, and the cones meet only at $0$.

## The Two Maps Compared

The two maps between the sectors have different algebraic characters:

| map | degree | action on $N$ | image |
|---|---|---|---|
| $J(\tilde Q_1)=i\tilde Q_1$ | linear | $N(J\tilde Q_1)=-N(\tilde Q_1)$ | all of $\mathbb{B}_\Psi$ |
| $\tilde Q_1\mapsto \tilde Q_1^2$ | quadratic | $N(\tilde Q_1^2)=N(\tilde Q_1)^2$ | the negative Lorentz cone $-\!C$ |

The linear exchange reverses the sign of the norm and is invertible; the squaring map preserves the sign of the squared norm and is not invertible, with branching on the N-null cone and the vector carrier. Both maps carry the material N-null cone into the informational N-null cone.

## Limits

The article treats the N-null cones, idempotents and squaring map as algebraic sets and maps. It uses no physical light cone, no dynamics, no state and no probability interpretation.

## Summary

The material N-null cone is exactly the set $\{2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n):q'_t\in\mathbb{R}^{\times},\ \vec n\in S^2\}$ of imaginary multiples of rank-one Hermitian idempotents. The squaring map sends $\mathbb{B}_\Phi$ onto the negative Lorentz cone $\{q_t\le0,\ N\ge0\}$ in $\mathbb{B}_\Psi$, with $N(\tilde Q_1^2)=N(\tilde Q_1)^2$; its critical set is the union of the N-null cone and the vector carrier. The central $i$ gives a linear invertible exchange with $N(J\tilde Q_1)=-N(\tilde Q_1)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal{N}_\Psi,\mathcal{N}_\Phi$ | the two N-null cones |
| $\tilde\Pi_{\mathrm{id},--}(\vec n)$ | $\tfrac12(e_t-i\vec n)$, rank-one Hermitian idempotent |
| $\mathfrak{k}$ | the vector carrier $\{q'_t=0\}$ |
| $C$ | the positive cone $\{q_t\ge\lvert\vec q'\rvert\}$ in $\mathbb{B}_\Psi$ |

## Further Reading

- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The cone parametrization and annihilators.
- [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The image, fibres and differential.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html). The topology of the ambient cone.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html). The strata and the idempotent identity.
- [The N-Null Cones, the Idempotents and the Squaring Map on the Two Sectors](the-n-null-cones-the-idempotents-and-the-squaring-map-on-the-two-sectors.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
