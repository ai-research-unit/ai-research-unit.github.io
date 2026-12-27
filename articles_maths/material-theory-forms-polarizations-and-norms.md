# __The Forms, the Polarizations and the Norms in the Material Sector__

## Introduction

The biquaternion algebra carries four forms, and on the material slice the four restrict to two quadratics and their signs: the Euclidean form $H$, the plain form $P=-H$, the quaternionic form $N$, and the Krein form $\mathrm{Kr}=-N$. This article states the restriction rule, the polarizations, the Gram matrices and inertias, the N-null sets, the identities that recover the coordinates $q'_{1t}$ and $\vec q_1$ from $H$ and $N$, and the contrast between the multiplicative indefinite form $N$ and the non-multiplicative definite form $H$. It closes with the invariance groups and the comparison with the informational slice.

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

On $\mathbb{B}$ the four forms are, for $\tilde Q_1,\tilde Q_2\in\mathbb{B}$,
$$
H(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*}),\qquad
P(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2),\qquad
N(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2),\qquad
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*}),
$$
with quadratic values $H(\tilde Q)=H(\tilde Q,\tilde Q)$ and so on. On the material slice $\tilde Q_1=iq'_{1t}e_t+\vec q_1$, $\tilde Q_2=iq'_{2t}e_t+\vec q_2$, they restrict by the rule

| form | value on $\mathbb{B}_\Phi$ | restriction |
|---|---|---|
| $H$ | $q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2$ | $H$ |
| $P$ | $-q'_{1t}q'_{2t}-\vec q_1\cdot\vec q_2$ | $-H$ |
| $N$ | $-q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2$ | $N$ |
| $\mathrm{Kr}$ | $q'_{1t}q'_{2t}-\vec q_1\cdot\vec q_2$ | $-N$ |

In particular $P=-H$ and $\mathrm{Kr}=-N$ as quadratic forms on the slice, so the four forms collapse to the two quadratics $H$ and $N$. Their quadratic values are
$$
H(\tilde Q_1)=q'_{1t}{}^2+|\vec q_1|^2,\qquad N(\tilde Q_1)=-q'_{1t}{}^2+|\vec q_1|^2 .
$$
No form beyond these two and their signs is used anywhere in the series.

## The Polarizations

The polarizations above are the symmetric bilinear forms of the four quadratics. On the slice the two independent ones are
$$
H(\tilde Q_1,\tilde Q_2)=q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2,\qquad
N(\tilde Q_1,\tilde Q_2)=-q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2,
$$
and $P=-H$, $\mathrm{Kr}=-N$. The first is positive definite and the second has inertia $(3,1)$; neither is alternating. The alternating part of the plain product on the slice is $\vec q_1\times\vec q_2$, and its commutator is $2\vec q_1\times\vec q_2$ of article 1; it is not a scalar-valued form but a vector-valued bracket.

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
| $H$ | $q'_{1t}{}^2+\lvert\vec q_1\rvert^2$ | $(4,0)$ | $\{0\}$ |
| $P=-H$ | $-q'_{1t}{}^2-\lvert\vec q_1\rvert^2$ | $(0,4)$ | $\{0\}$ |
| $N$ | $-q'_{1t}{}^2+\lvert\vec q_1\rvert^2$ | $(3,1)$ | the N-null cone |
| $\mathrm{Kr}=-N$ | $q'_{1t}{}^2-\lvert\vec q_1\rvert^2$ | $(1,3)$ | the N-null cone |

The negative direction of $N$ is the imaginary scalar line $i\mathbb{R}e_t$; the three positive directions are the vector block $B_1=\mathbb{R}^3$.

## The N-Null Sets

The null set of $H$ and of $P$ is the origin alone, since $H$ is positive definite. The N-null set of $N$ and of $\mathrm{Kr}$ is the material N-null cone
$$
\mathcal{N}_\Phi=\{\tilde Q_1\in\mathbb{B}_\Phi\setminus\{0\}:N(\tilde Q_1)=0\}=\{iq'_{1t}e_t+\vec q_1:q'_{1t}{}^2=|\vec q_1|^2\},
$$
the punctured part of a double cone of real dimension three with apex at the origin. The common zero set of all four forms on the slice is the origin.

## Recovering the Coordinates

The two quadratics recover $q'_{1t}{}^2$ and $|\vec q_1|^2$ separately:
$$
H+N=2|\vec q_1|^2,\qquad H-N=2q'_{1t}{}^2 .
$$
Equivalently $q'_{1t}{}^2=(H-N)/2$ and $|\vec q_1|^2=(H+N)/2$, with $H\ge|N|$ and $H\ge0$. For the plain form,
$$
P+N=-2q'_{1t}{}^2=2(\mathrm{Sc}\,\tilde Q_1)^2,
$$
since $\mathrm{Sc}\,\tilde Q_1=iq'_{1t}$. The pair $(H,N)$ therefore separates the time and space magnitudes; recovering the point itself needs in addition the direction of $\vec q_1$ and the sign of $q'_{1t}$.

## Multiplicativity of $N$ and Definiteness of $H$

The form $N$ is multiplicative, $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, and its zero set is exactly the set of non-invertible elements: $\tilde Q_1$ is invertible in $\mathbb{B}$ if and only if $N(\tilde Q_1)\neq0$. The form $H$ is positive definite, $H(\tilde Q_1)=0$ only at $\tilde Q_1=0$, but it is not multiplicative: for $\tilde Q_1=ie_t+\vec e_x$,
$$
H(\tilde Q_1)=2,\qquad H(\tilde Q_1)^2=4,\qquad \tilde Q_1^2=-2e_t+2i\vec e_x,\qquad H(\tilde Q_1^2)=8\neq4 .
$$
So the definite form and the multiplicative form are distinct, and neither can replace the other: $H$ controls size, $N$ controls invertibility and the cone.

## Invariance

For the congruence $\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^*$ one has $N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=|N(\tilde Q)|^2N(\tilde Q_1)$, because $N$ is multiplicative and $N(\tilde Q^*)=\overline{N(\tilde Q)}$. Hence $N$ is preserved exactly when $|N(\tilde Q)|=1$, and on a real slice this is $N(\tilde Q)=\pm1$. The subgroup $\tilde Q^*\tilde Q=e_t$ preserves $H$: with $\tilde Q^*=\tilde Q^{-1}$,
$$
H(\tilde Q\tilde Q_1\tilde Q^*)=\mathrm{Sc}(\tilde Q\tilde Q_1\tilde Q^*\tilde Q\tilde Q_1^*\tilde Q^*)=\mathrm{Sc}(\tilde Q\tilde Q_1\tilde Q_1^*\tilde Q^*)=\mathrm{Sc}(\tilde Q_1\tilde Q_1^*)=H(\tilde Q_1).
$$
The two groups differ: $G$ preserves $N$, while the unitary subgroup $\tilde U$ preserves $H$ and, being contained in $G$, also preserves $N$.

## Comparison with the Informational Slice

On $\mathbb{B}_\Psi=\{q_te_t+i\vec q'\}$ the same four forms restrict as $H=P=q_t^2+|\vec q'|^2$ and $N=\mathrm{Kr}=q_t^2-|\vec q'|^2$. The contrasts are:

| slice | forms that collapse | definite forms | indefinite forms |
|---|---|---|---|
| $\mathbb{B}_\Phi$ | $P=-H$, $\mathrm{Kr}=-N$ | $H$ $(4,0)$ | $N$ $(3,1)$, $\mathrm{Kr}$ $(1,3)$ |
| $\mathbb{B}_\Psi$ | $P=H$, $\mathrm{Kr}=N$ | $P=H$ $(4,0)$ | $N$ $(1,3)$ |

On the informational slice the unit sphere of the definite form and the null cone of the indefinite form are both meaningful; on the material slice only the indefinite form has a non-trivial zero set.

## Limits

The article is about the four forms restricted to $\mathbb{B}_\Phi$; it defines no positive cone on the slice (there is none of the required kind) and no order, and it does not use a state or an entropy. The Lorentzian reading of $N$ belongs to [The Lorentzian Metric on $\mathbb{R}^{3,1}$](the-lorentzian-metric-on-r31.html) and is not used as a hypothesis here. The Krein form is used only as the fourth form of the algebra, with its value $-N$ on the slice; no Krein-space theory is assumed.

## Summary

On the material slice the four forms collapse to $H(\tilde Q)=q'_{1t}{}^2+|\vec q_1|^2$ with inertia $(4,0)$, $P=-H$ with inertia $(0,4)$, $N(\tilde Q)=-q'_{1t}{}^2+|\vec q_1|^2$ with inertia $(3,1)$ and $\mathrm{Kr}=-N$ with inertia $(1,3)$. The identities $H+N=2|\vec q_1|^2$ and $H-N=2q'_{1t}{}^2$ recover the coordinates squared. $N$ is multiplicative and defines the N-null cone and invertibility; $H$ is positive definite and not multiplicative. The congruence preserves $N$ when $|N(\tilde Q)|=1$ and the unitary subgroup preserves $H$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $H,P,N,\mathrm{Kr}$ | $\mathrm{Sc}(\tilde Q_1\tilde Q_2^*)$, $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^*)$ |
| $\lvert\vec q_1\rvert^2$ | $q_{1x}^2+q_{1y}^2+q_{1z}^2$ |
| $\mathcal{N}_\Phi$ | $\{\tilde Q_1\in\mathbb{B}_\Phi\setminus\{0\}:N(\tilde Q_1)=0\}$ |
| $\mathrm{Sd}_{\tilde Q}$ | $\tilde Q_1\mapsto\tilde Q\tilde Q_1\tilde Q^*$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four forms on the algebra.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The norm table.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). The zero-divisor cone and its level sets.
- [The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html). The slice and its blocks.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html). The strata cut out by $N$.
