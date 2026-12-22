# __The Forms and Norms of the Two Sectors Compared__

## Introduction

The four forms of the biquaternion algebra restrict differently to the Hermitian and anti-Hermitian sectors. This article collects the restriction table, the signs and the inertias, and compares the null sets and the positive cone.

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

On $\mathbb{B}$, for $Q_1,Q_2\in\mathbb{B}$, the four forms are

$$
H(Q_1,Q_2)=\mathrm{Sc}(Q_1Q_2^{*}),\qquad
P(Q_1,Q_2)=\mathrm{Sc}(Q_1Q_2),
$$
$$
N(Q_1,Q_2)=\mathrm{Sc}(Q_1^{\natural}Q_2),\qquad
\mathrm{Kr}(Q_1,Q_2)=\mathrm{Sc}(Q_1^{\natural}Q_2^{*}),
$$

with quadratic values $H(Q)=H(Q,Q)$ and similarly for the others. The names are the Hermitian, plain, quaternionic and Krein forms.

## Restrictions to the Two Sectors

Write $X=t e_t+i\vec s\in\mathbb{B}_\Psi$ and $Y=ip_0e_t+\vec p\in\mathbb{B}_\Phi$, with real $t,p_0$ and real three-vectors $\vec s,\vec p$. The restrictions of the quadratic values are:

| form | on $\mathbb{B}_\Psi$ | on $\mathbb{B}_\Phi$ |
|---|---|---|
| $P$ | $t^2+\lvert\vec s\rvert^2$ | $-p_0^2-\lvert\vec p\rvert^2$ |
| $N$ | $t^2-\lvert\vec s\rvert^2$ | $-p_0^2+\lvert\vec p\rvert^2$ |
| $H$ | $t^2+\lvert\vec s\rvert^2$ | $p_0^2+\lvert\vec p\rvert^2$ |
| $\mathrm{Kr}$ | $t^2-\lvert\vec s\rvert^2$ | $p_0^2-\lvert\vec p\rvert^2$ |

Equivalently,

$$
\text{on }\mathbb{B}_\Psi:\quad P=H,\quad N=\mathrm{Kr},
\qquad
\text{on }\mathbb{B}_\Phi:\quad P=-H,\quad \mathrm{Kr}=-N.
$$

Thus on each sector the four forms collapse to two independent quadratics and their signs.

## The Polarizations

On $\mathbb{B}_\Psi$, for $X_1=t_1e_t+i\vec s_1$, $X_2=t_2e_t+i\vec s_2$,

$$
H(X_1,X_2)=P(X_1,X_2)=t_1t_2+\vec s_1\cdot\vec s_2,
$$
$$
N(X_1,X_2)=\mathrm{Kr}(X_1,X_2)=t_1t_2-\vec s_1\cdot\vec s_2.
$$

On $\mathbb{B}_\Phi$, for $Y_1=ip_{01}e_t+\vec p_1$, $Y_2=ip_{02}e_t+\vec p_2$,

$$
H(Y_1,Y_2)=p_{01}p_{02}+\vec p_1\cdot\vec p_2,\qquad
P(Y_1,Y_2)=-H(Y_1,Y_2),
$$
$$
N(Y_1,Y_2)=-p_{01}p_{02}+\vec p_1\cdot\vec p_2,\qquad
\mathrm{Kr}(Y_1,Y_2)=-N(Y_1,Y_2).
$$

## Inertias and Null Sets

The inertias on the two sectors are:

| form | on $\mathbb{B}_\Psi$ | on $\mathbb{B}_\Phi$ |
|---|---|---|
| $H$ | $(4,0)$ | $(4,0)$ |
| $P$ | $(4,0)$ | $(0,4)$ |
| $N$ | $(1,3)$ | $(3,1)$ |
| $\mathrm{Kr}$ | $(1,3)$ | $(1,3)$ |

The definite form $H$ has null set $\{0\}$ on both sectors. On $\mathbb{B}_\Psi$ the null set of $N$ (and of $\mathrm{Kr}$) is the light cone $\{t^2=\lvert\vec s\rvert^2\}$. On $\mathbb{B}_\Phi$ the null set of $N$ (and of $\mathrm{Kr}$) is the material null cone $\{p_0^2=\lvert\vec p\rvert^2\}$. Both null sets contain the origin and have two non-zero sheets; the central $i$ maps one null set onto the other. The common zero set of all four forms is $\{0\}$ on both sectors.

## The Positive Cone

On $\mathbb{B}_\Psi$ the positive cone of the Jordan structure is

$$
C=\{t e_t+i\vec s:t\ge\lvert\vec s\rvert\},
$$

with boundary the forward sheet $\{t=\lvert\vec s\rvert\}$ and apex the origin. On $\mathbb{B}_\Phi$ there is no analogous positive cone: $N$ has inertia $(3,1)$, and the square of an anti-Hermitian element lies in $\mathbb{B}_\Psi$, so no cone of squares stays in $\mathbb{B}_\Phi$.

## Limits

The article compares the restrictions of the forms and their null sets. It does not use a physical metric, physical light cone, energy, mass or probability interpretation.

## Summary

On $\mathbb{B}_\Psi$, $P=H$ and $N=\mathrm{Kr}$; on $\mathbb{B}_\Phi$, $P=-H$ and $\mathrm{Kr}=-N$. The definite form is $H$ on both sectors. The indefinite form is $N$ with inertia $(1,3)$ on $\mathbb{B}_\Psi$ and $(3,1)$ on $\mathbb{B}_\Phi$. The null cones are $\{t^2=\lvert\vec s\rvert^2\}$ and $\{p_0^2=\lvert\vec p\rvert^2\}$; only $\mathbb{B}_\Psi$ has the positive cone $C=\{t\ge\lvert\vec s\rvert\}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $P,N,H,\mathrm{Kr}$ | the plain, quaternionic, Hermitian and Krein forms |
| $(t,\vec s)$ | coordinates on $\mathbb{B}_\Psi$ |
| $(p_0,\vec p)$ | coordinates on $\mathbb{B}_\Phi$ |
| $C$ | the positive cone in $\mathbb{B}_\Psi$ |

## Further Reading

- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The definitions and Gram matrices of the forms.
- [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html). The material restriction table.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two sectors.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The four norms and their relations.
