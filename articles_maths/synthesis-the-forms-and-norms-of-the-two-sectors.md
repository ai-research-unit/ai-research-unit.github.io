# __The Forms and Norms of the Two Sectors Compared__

## Introduction

The four forms of the biquaternion algebra restrict differently to the Hermitian and anti-Hermitian sectors. This article collects the restriction table, the signs and the inertias, and compares the N-null sets and the positive cone.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the four products and forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the table of algebraic norms | [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html) |
| forms and conventions | [Product and Form Conventions](product-and-form-conventions.html) |
| norms and unitary conventions | [Norm and Unitary Conventions](norm-and-unitary-conventions.html) |
| the material restrictions | [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html) |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |

## The Four Forms

On $\mathbb{B}$, for $\tilde Q_1,\tilde Q_2\in\mathbb{B}$, the four forms are

$$
H(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*}),\qquad
P(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2),
$$
$$
N(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2),\qquad
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*}),
$$

with quadratic values $H(\tilde Q)=H(\tilde Q,\tilde Q)$ and similarly for the others. The names are the Hermitian, plain, quaternionic and Krein forms.

## Restrictions to the Two Sectors

Write $\tilde Q_1=q_te_t+i\vec q'\in\mathbb{B}_\Psi$ and $\tilde Q_2=iq'_te_t+\vec q\in\mathbb{B}_\Phi$, with real $q_t,q'_t$ and real three-vectors $\vec q',\vec q$. The restrictions of the quadratic values are:

| form | on $\mathbb{B}_\Psi$ | on $\mathbb{B}_\Phi$ |
|---|---|---|
| $P$ | $q_t^2+\lvert\vec q'\rvert^2$ | $-q'_t{}^2-\lvert\vec q\rvert^2$ |
| $N$ | $q_t^2-\lvert\vec q'\rvert^2$ | $-q'_t{}^2+\lvert\vec q\rvert^2$ |
| $H$ | $q_t^2+\lvert\vec q'\rvert^2$ | $q'_t{}^2+\lvert\vec q\rvert^2$ |
| $\mathrm{Kr}$ | $q_t^2-\lvert\vec q'\rvert^2$ | $q'_t{}^2-\lvert\vec q\rvert^2$ |

Equivalently,

$$
\text{on }\mathbb{B}_\Psi:\quad P=H,\quad N=\mathrm{Kr},
\qquad
\text{on }\mathbb{B}_\Phi:\quad P=-H,\quad \mathrm{Kr}=-N.
$$

Thus on each sector the four forms collapse to two independent quadratics and their signs.

## The Polarizations

On $\mathbb{B}_\Psi$, for $\tilde Q_1=q_{1t}e_t+i\vec q'_1$, $\tilde Q_2=q_{2t}e_t+i\vec q'_2$,

$$
H(\tilde Q_1,\tilde Q_2)=P(\tilde Q_1,\tilde Q_2)=q_{1t}q_{2t}+\vec q'_1\cdot\vec q'_2,
$$
$$
N(\tilde Q_1,\tilde Q_2)=\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=q_{1t}q_{2t}-\vec q'_1\cdot\vec q'_2.
$$

On $\mathbb{B}_\Phi$, for $\tilde Q_1=iq'_{1t}e_t+\vec q_1$, $\tilde Q_2=iq'_{2t}e_t+\vec q_2$,

$$
H(\tilde Q_1,\tilde Q_2)=q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2,\qquad
P(\tilde Q_1,\tilde Q_2)=-H(\tilde Q_1,\tilde Q_2),
$$
$$
N(\tilde Q_1,\tilde Q_2)=-q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2,\qquad
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=-N(\tilde Q_1,\tilde Q_2).
$$

## Inertias and N-Null Sets

The inertias on the two sectors are:

| form | on $\mathbb{B}_\Psi$ | on $\mathbb{B}_\Phi$ |
|---|---|---|
| $H$ | $(4,0)$ | $(4,0)$ |
| $P$ | $(4,0)$ | $(0,4)$ |
| $N$ | $(1,3)$ | $(3,1)$ |
| $\mathrm{Kr}$ | $(1,3)$ | $(1,3)$ |

The definite form $H$ has null set $\{0\}$ on both sectors. On $\mathbb{B}_\Psi$ the N-null set of $N$ (and of $\mathrm{Kr}$) is the light cone $\{q_t^2=\lvert\vec q'\rvert^2\}$. On $\mathbb{B}_\Phi$ the N-null set of $N$ (and of $\mathrm{Kr}$) is the material N-null cone $\{q'_t{}^2=\lvert\vec q\rvert^2\}$. Both null sets contain the origin and have two non-zero sheets; the central $i$ maps one N-null set onto the other. The common zero set of all four forms is $\{0\}$ on both sectors.

## Gram Matrices and the Whole-Algebra Table

In the adapted coordinates the Gram matrices are diagonal. On $\mathbb{B}_\Psi$ with basis $(e_t,ie_x,ie_y,ie_z)$ and coordinates $(q_t,q'_x,q'_y,q'_z)$,
$$
[H]=\operatorname{diag}(1,1,1,1),\qquad [P]=[H],\qquad [N]=[\mathrm{Kr}]=\operatorname{diag}(1,-1,-1,-1).
$$
On $\mathbb{B}_\Phi$ with basis $(ie_t,e_x,e_y,e_z)$ and coordinates $(q'_t,q_x,q_y,q_z)$,
$$
[H]=\operatorname{diag}(1,1,1,1),\qquad [P]=-[H],\qquad [N]=\operatorname{diag}(-1,1,1,1),\qquad [\mathrm{Kr}]=-[N].
$$
The signatures read off these matrices are $(4,0)$, $(4,0)$, $(1,3)$, $(1,3)$ on $\mathbb{B}_\Psi$ and $(4,0)$, $(0,4)$, $(3,1)$, $(1,3)$ on $\mathbb{B}_\Phi$, matching the inertia table above.

The whole algebra $\mathbb{B}$ has real dimension eight. On it the forms $P$ and $N$ are complex-valued; the real-valued forms are $H$ and $\mathrm{Kr}$. Writing $\tilde Q=\alpha+i\beta$ with $\alpha=q_te_t+\vec q$ and $\beta=q'_te_t+\vec q'$, the forms and the real parts of the complex-valued forms are
$$
H(\tilde Q)=|\alpha|^2+|\beta|^2,\qquad
\operatorname{Re}P(\tilde Q)=\operatorname{Sc}(\alpha^2)-\operatorname{Sc}(\beta^2),
$$
$$
\operatorname{Re}N(\tilde Q)=|\alpha|^2-|\beta|^2,\qquad
\mathrm{Kr}(\tilde Q)=q_t^2+q_t'^2-|\vec q|^2-|\vec q'|^2,
$$
or, in coordinates,
$$
H=q_t^2+|\vec q|^2+q_t'^2+|\vec q'|^2,
$$
$$
\operatorname{Re}P=q_t^2-|\vec q|^2-q_t'^2+|\vec q'|^2,\qquad
\operatorname{Re}N=q_t^2+|\vec q|^2-q_t'^2-|\vec q'|^2,
$$
$$
\mathrm{Kr}=q_t^2+q_t'^2-|\vec q|^2-|\vec q'|^2.
$$
Their whole-algebra inertias, read from these realified forms, are $(8,0)$, $(4,4)$, $(4,4)$ and $(2,6)$ respectively. The sector restrictions are recovered by putting $\beta$ or $\alpha$ to zero. On either sector the two identities
$$
H+N=2q_t^2,\quad H-N=2|\vec q'|^2\quad(\mathbb{B}_\Psi),
\qquad
H+N=2|\vec q|^2,\quad H-N=2q_t'^2\quad(\mathbb{B}_\Phi)
$$
recover the coordinates from the two independent forms, since the cross terms cancel by parity and the vector norms are the differences of squares. Hence the pair $(H,N)$ determines the two coordinate magnitudes $q_t^2$ and $\lvert\vec q'\rvert^2$ (or $q_t'^2$ and $\lvert\vec q\rvert^2$) on each sector; the same functions are the two independent invariants of the exchange in [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html).

## The Polarizations in the Adapted Bases

In the adapted bases the polarizations are the bilinear forms with the matrices above:
$$
H(\tilde Q_1,\tilde Q_2)=q_{1t}q_{2t}+\vec q'_1\cdot\vec q'_2\quad(\mathbb{B}_\Psi),\qquad
N(\tilde Q_1,\tilde Q_2)=q_{1t}q_{2t}-\vec q'_1\cdot\vec q'_2,
$$
$$
H(\tilde Q_1,\tilde Q_2)=q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2\quad(\mathbb{B}_\Phi),\qquad
N(\tilde Q_1,\tilde Q_2)=-q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2.
$$
The signs are the source of the opposite inertia of $N$ on the two sectors and of the sign rules of the exchange: the central $i$ acts as a complex unit, so $H(J\tilde Q_1,J\tilde Q_2)=H(\tilde Q_1,\tilde Q_2)$ while $N(J\tilde Q_1,J\tilde Q_2)=-N(\tilde Q_1,\tilde Q_2)$ on the full algebra. The quadratic statement is in [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html).

## The Positive Cone

On $\mathbb{B}_\Psi$ the positive cone of the Jordan structure is

$$
C=\{q_te_t+i\vec q':q_t\ge\lvert\vec q'\rvert\},
$$

with boundary the forward sheet $\{q_t=\lvert\vec q'\rvert\}$ and apex the origin. Equivalently, $C$ is the set where $N\ge0$ and $q_t\ge0$: the forward light cone of the quaternionic norm. Its dual cone with respect to the trace pairing is itself, and its interior is the set of positive-definite Hermitian matrices. The normalised states are the slice $2\,\mathrm{Sc}\,\tilde\rho=1$, that is $q_t=\tfrac12$, meeting $C$ in the Bloch ball $\{q_t=\tfrac12,\ \lvert\vec q'\rvert\le\tfrac12\}$; the boundary sphere is the set of rank-one positive matrices. The cone is a pointed closed convex cone with non-empty interior, and it contains no line because $H$ is positive definite. The square of an element of $\mathbb{B}_\Psi$ stays in $\mathbb{B}_\Psi$ and is positive; every element of $C$ has a positive semidefinite square root, the Jordan spectral theorem in the two-dimensional matrix model.

On $\mathbb{B}_\Phi$ there is no analogous positive cone: $N$ has inertia $(3,1)$, and the square of an anti-Hermitian element lies in $\mathbb{B}_\Psi$, so no cone of squares stays in $\mathbb{B}_\Phi$. The plain product of two elements of $\mathbb{B}_\Phi$ has scalar part $-H$, which is strictly negative on the non-zero elements, and its symmetric part has no ray on which the sign is uniformly non-negative; thus no pointed cone closed under the symmetrised product exists in $\mathbb{B}_\Phi$. What replaces it is the pair of null sets and the four strata of [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html), which are defined by the signs of $N$ and by the radiality predicate rather than by a positivity order.

A comparison of the two sectors is therefore a comparison of a cone with a signature. On $\mathbb{B}_\Psi$ the two quadratics are $H$ (positive definite) and $N$ (Lorentzian); on $\mathbb{B}_\Phi$ the two quadratics are $H$ (positive definite) and $N$ (Lorentzian with the opposite time direction). The common positive-definite form is the same $H$; what changes is the sign of the time-like coordinate and, consequently, the direction of the light cone and the absence of the cone of squares. This is the exact sense in which the material sector carries the same four forms but not the same order.

## Limits

The article compares the restrictions of the forms and their N-null sets. It does not use a physical metric, physical light cone, energy, mass or probability interpretation.

## Summary

On $\mathbb{B}_\Psi$, $P=H$ and $N=\mathrm{Kr}$; on $\mathbb{B}_\Phi$, $P=-H$ and $\mathrm{Kr}=-N$. The definite form is $H$ on both sectors. The indefinite form is $N$ with inertia $(1,3)$ on $\mathbb{B}_\Psi$ and $(3,1)$ on $\mathbb{B}_\Phi$. The N-null cones are $\{q_t^2=\lvert\vec q'\rvert^2\}$ and $\{q'_t{}^2=\lvert\vec q\rvert^2\}$; only $\mathbb{B}_\Psi$ has the positive cone $C=\{q_t\ge\lvert\vec q'\rvert\}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $P,N,H,\mathrm{Kr}$ | the plain, quaternionic, Hermitian and Krein forms |
| $(q_t,\vec q')$ | coordinates on $\mathbb{B}_\Psi$ |
| $(q'_t,\vec q)$ | coordinates on $\mathbb{B}_\Phi$ |
| $C$ | the positive cone in $\mathbb{B}_\Psi$ |

## Further Reading

- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The definitions and Gram matrices of the forms.
- [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html). The material restriction table.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two sectors.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The four norms and their relations.
- [The Forms and Norms of the Two Sectors of the Reduced Biquaternion Algebra](the-forms-and-norms-of-the-two-sectors-of-the-reduced-biquaternion-algebra.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
