# __The Forms, the Polarizations and the Norms in the Material Sector__

## Introduction

The biquaternion algebra carries four forms, and on the material slice the four restrict to two quadratics and their signs: the Euclidean form $H$, the plain form $P=-H$, the quaternionic form $N$, and the Krein form $\mathrm{Kr}=-N$. This article states the restriction rule, the polarizations, the Gram matrices and inertias, the null sets, the identities that recover the coordinates $p_0$ and $\vec p$ from $H$ and $N$, and the contrast between the multiplicative indefinite form $N$ and the non-multiplicative definite form $H$. It closes with the invariance groups and the comparison with the informational slice.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the four products, their forms and their halves | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the table of the four algebraic norms | [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html) |
| norms and invertibility | [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html) |
| the plain bilinear product and its symmetric form | [The Plain Bilinear Product](the-plain-bilinear-product.html) |
| the Lorentzian metric on $\mathbb{R}^{3,1}$ | [The Lorentzian Metric on $\mathbb{R}^{3,1}$](the-lorentzian-metric-on-r31.html) |

## The Four Forms and the Restriction Rule

On $\mathbb{B}$ the four forms are, for $Q_1,Q_2\in\mathbb{B}$,
$$
H(Q_1,Q_2)=\mathrm{Sc}(Q_1Q_2^{*}),\qquad
P(Q_1,Q_2)=\mathrm{Sc}(Q_1Q_2),\qquad
N(Q_1,Q_2)=\mathrm{Sc}(Q_1^{\natural}Q_2),\qquad
\mathrm{Kr}(Q_1,Q_2)=\mathrm{Sc}(Q_1^{\natural}Q_2^{*}),
$$
with quadratic values $H(Q)=H(Q,Q)$ and so on. On the material slice $X=ip_0e_t+\vec p$, $Y=iq_0e_t+\vec q$, they restrict by the rule

| form | value on $\mathbb{B}_\Phi$ | restriction |
|---|---|---|
| $H$ | $p_0q_0+\vec p\cdot\vec q$ | $H$ |
| $P$ | $-p_0q_0-\vec p\cdot\vec q$ | $-H$ |
| $N$ | $-p_0q_0+\vec p\cdot\vec q$ | $N$ |
| $\mathrm{Kr}$ | $p_0q_0-\vec p\cdot\vec q$ | $-N$ |

In particular $P=-H$ and $\mathrm{Kr}=-N$ as quadratic forms on the slice, so the four forms collapse to the two quadratics $H$ and $N$. Their quadratic values are
$$
H(X)=p_0^2+|\vec p|^2,\qquad N(X)=-p_0^2+|\vec p|^2 .
$$
No form beyond these two and their signs is used anywhere in the series.

## The Polarizations

The polarizations above are the symmetric bilinear forms of the four quadratics. On the slice the two independent ones are
$$
H(X,Y)=p_0q_0+\vec p\cdot\vec q,\qquad
N(X,Y)=-p_0q_0+\vec p\cdot\vec q,
$$
and $P=-H$, $\mathrm{Kr}=-N$. The first is positive definite and the second has inertia $(3,1)$; neither is alternating. The alternating part of the plain product on the slice is $\vec p\times\vec q$, and its commutator is $2\vec p\times\vec q$ of article 1; it is not a scalar-valued form but a vector-valued bracket.

## The Gram Matrices and the Inertias

In the real basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ the Gram matrices are diagonal:
$$
H=\operatorname{diag}(1,1,1,1),\qquad
P=\operatorname{diag}(-1,-1,-1,-1),\qquad
N=\operatorname{diag}(-1,1,1,1),\qquad
\mathrm{Kr}=\operatorname{diag}(1,-1,-1,-1).
$$
Hence the inertias are

| form | value | inertia | null set |
|---|---|---|---|
| $H$ | $p_0^2+\lvert\vec p\rvert^2$ | $(4,0)$ | $\{0\}$ |
| $P=-H$ | $-p_0^2-\lvert\vec p\rvert^2$ | $(0,4)$ | $\{0\}$ |
| $N$ | $-p_0^2+\lvert\vec p\rvert^2$ | $(3,1)$ | the null cone |
| $\mathrm{Kr}=-N$ | $p_0^2-\lvert\vec p\rvert^2$ | $(1,3)$ | the null cone |

The negative direction of $N$ is the imaginary scalar line $i\mathbb{R}e_t$; the three positive directions are the vector block $B_1=\mathbb{R}^3$.

## The Null Sets

The null set of $H$ and of $P$ is the origin alone, since $H$ is positive definite. The null set of $N$ and of $\mathrm{Kr}$ is the material null cone
$$
\mathcal{N}_\Phi=\{X\in\mathbb{B}_\Phi\setminus\{0\}:N(X)=0\}=\{ip_0e_t+\vec p:p_0^2=|\vec p|^2\},
$$
the punctured part of a double cone of real dimension three with apex at the origin. The common zero set of all four forms on the slice is the origin.

## Recovering the Coordinates

The two quadratics recover $p_0^2$ and $|\vec p|^2$ separately:
$$
H+N=2|\vec p|^2,\qquad H-N=2p_0^2 .
$$
Equivalently $p_0^2=(H-N)/2$ and $|\vec p|^2=(H+N)/2$, with $H\ge|N|$ and $H\ge0$. For the plain form,
$$
P+N=-2p_0^2=2(\mathrm{Sc}\,X)^2,
$$
since $\mathrm{Sc}\,X=ip_0$. The pair $(H,N)$ therefore separates the time and space magnitudes; recovering the point itself needs in addition the direction of $\vec p$ and the sign of $p_0$.

## Multiplicativity of $N$ and Definiteness of $H$

The form $N$ is multiplicative, $N(XY)=N(X)N(Y)$, and its zero set is exactly the set of non-invertible elements: $X$ is invertible in $\mathbb{B}$ if and only if $N(X)\neq0$. The form $H$ is positive definite, $H(X)=0$ only at $X=0$, but it is not multiplicative: for $X=ie_t+\vec e_x$,
$$
H(X)=2,\qquad H(X)^2=4,\qquad X^2=-2e_t+2i\vec e_x,\qquad H(X^2)=8\neq4 .
$$
So the definite form and the multiplicative form are distinct, and neither can replace the other: $H$ controls size, $N$ controls invertibility and the cone.

## Invariance

For the congruence $\mathrm{Sd}_Q(X)=QXQ^*$ one has $N(\mathrm{Sd}_Q(X))=|N(Q)|^2N(X)$, because $N$ is multiplicative and $N(Q^*)=\overline{N(Q)}$. Hence $N$ is preserved exactly when $|N(Q)|=1$, and on a real slice this is $N(Q)=\pm1$. The subgroup $Q^*Q=e_t$ preserves $H$: with $Q^*=Q^{-1}$,
$$
H(QXQ^*)=\mathrm{Sc}(QXQ^*QX^*Q^*)=\mathrm{Sc}(QXX^*Q^*)=\mathrm{Sc}(XX^*)=H(X).
$$
The two groups differ: $G$ preserves $N$, while the unitary subgroup $U$ preserves $H$ and, being contained in $G$, also preserves $N$.

## Comparison with the Informational Slice

On $\mathbb{B}_\Psi=\{te_t+i\vec s\}$ the same four forms restrict as $H=P=t^2+|\vec s|^2$ and $N=\mathrm{Kr}=t^2-|\vec s|^2$. The contrasts are:

| slice | forms that collapse | definite forms | indefinite forms |
|---|---|---|---|
| $\mathbb{B}_\Phi$ | $P=-H$, $\mathrm{Kr}=-N$ | $H$ $(4,0)$ | $N$ $(3,1)$, $\mathrm{Kr}$ $(1,3)$ |
| $\mathbb{B}_\Psi$ | $P=H$, $\mathrm{Kr}=N$ | $P=H$ $(4,0)$ | $N$ $(1,3)$ |

On the informational slice the unit sphere of the definite form and the null cone of the indefinite form are both meaningful; on the material slice only the indefinite form has a non-trivial zero set.

## Limits

The article is about the four forms restricted to $\mathbb{B}_\Phi$; it defines no positive cone on the slice (there is none of the required kind) and no order, and it does not use a state or an entropy. The Lorentzian reading of $N$ belongs to [The Lorentzian Metric on $\mathbb{R}^{3,1}$](the-lorentzian-metric-on-r31.html) and is not used as a hypothesis here. The Krein form is used only as the fourth form of the algebra, with its value $-N$ on the slice; no Krein-space theory is assumed.

## Summary

On the material slice the four forms collapse to $H(Q)=p_0^2+|\vec p|^2$ with inertia $(4,0)$, $P=-H$ with inertia $(0,4)$, $N(Q)=-p_0^2+|\vec p|^2$ with inertia $(3,1)$ and $\mathrm{Kr}=-N$ with inertia $(1,3)$. The identities $H+N=2|\vec p|^2$ and $H-N=2p_0^2$ recover the coordinates squared. $N$ is multiplicative and defines the null cone and invertibility; $H$ is positive definite and not multiplicative. The congruence preserves $N$ when $|N(Q)|=1$ and the unitary subgroup preserves $H$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $H,P,N,\mathrm{Kr}$ | $\mathrm{Sc}(Q_1Q_2^*)$, $\mathrm{Sc}(Q_1Q_2)$, $\mathrm{Sc}(Q_1^{\natural}Q_2)$, $\mathrm{Sc}(Q_1^{\natural}Q_2^*)$ |
| $\lvert\vec p\rvert^2$ | $p_x^2+p_y^2+p_z^2$ |
| $\mathcal{N}_\Phi$ | $\{X\in\mathbb{B}_\Phi\setminus\{0\}:N(X)=0\}$ |
| $\mathrm{Sd}_Q$ | $X\mapsto QXQ^*$ |

## Further Reading

- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four forms on the algebra.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The norm table.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). The zero-divisor cone and its level sets.
- [The Element, the Conjugations and the Lie Algebra in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html). The slice and its blocks.
- [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html). The strata cut out by $N$.
