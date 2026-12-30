# __The Sign of the Norm on the Two Sectors__

## Introduction

The two sectors $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$ and $\mathbb B_\Phi=\{iq'_te_t+\vec q\}$ carry the same predicates, $N$ and $B^2$, with different signatures, and the sign of $N$ on the N-regular elements is the one feature of the four strata that the sector partition sees differently on the two sides. On $\mathbb B_\Psi$ the norm has inertia $(1,3)$ and on $\mathbb B_\Phi$ it has inertia $(3,1)$; the positive N-regular region of the informational sector has two components and its negative N-regular region is connected, while in the material sector the positive N-regular region is connected and the negative N-regular region has two sheets. The exchange $J=L_{ie_t}$ reverses the sign of $N$ and of $B^2$, so it swaps the two signs of $N$ while carrying every cell to the cell of the same indices in the other sector.

This article collects the sign statements that the sector articles proved separately: the two inertias and the sign rule of $J$; the refined partition into five cells and eight connected components; the sign-pure cells, which are exactly the two N-regular non-radial cells; the positive cone, which exists on the informational sector only; the squaring map, which loses the sign; and the exchange of the positive cone, which is not a cone in the material sector. The four strata are proved in [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html); the comparison of the two sectors without the sign is [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html); the parent lead is [The Two Sectors and Informational-Material Relations on Biquaternions](the-two-sectors-and-informational-material-relations-on-biquaternions.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two predicates and the four strata | [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the sign split of the cell on the material side | [The N-Regular Radial Stratum in the Material Sector: Apotent Elements](the-n-regular-radial-stratum-in-the-material-sector-apotent-elements.html) |
| the sign split of the cell on the informational side | [The N-Regular Radial Stratum in the Informational Sector: Apotent Elements](the-n-regular-radial-stratum-in-the-informational-sector-apotent-elements.html) |
| the negative regular scalar line of the material sector | [The N-Regular Non-Radial Stratum in the Material Sector: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-in-the-material-sector-scaled-unipotent-elements.html) |
| the positive cone and the idempotents of the informational sector | [The N-Null Radial Stratum in the Informational Sector: Scaled Idempotent Elements](the-n-null-radial-stratum-in-the-informational-sector-scaled-idempotent-elements.html) |
| the apex and the complex nilpotent cone | [The N-Null Non-Radial Stratum in the Material Sector: Nilpotent Elements](the-n-null-non-radial-stratum-in-the-material-sector-nilpotent-elements.html) |

## The Two Sectors and the Norm

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$; the Hermitian conjugation is ${}^{*}$. The sectors are

$$
\mathbb B_\Psi=\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\},\qquad
\mathbb B_\Phi=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\},
$$

complementary real four-dimensional subspaces, $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$.

**Theorem (the two inertias).** On $\mathbb B_\Psi$,

$$
N=q_t^2-\lvert\vec q'\rvert^2,\qquad B^2=-\lvert\vec q'\rvert^2,\qquad H=q_t^2+\lvert\vec q'\rvert^2,
$$

and the inertia of $N$ is $(1,3)$: one positive square and three negative squares. On $\mathbb B_\Phi$,

$$
N=-q'_t{}^2+\lvert\vec q\rvert^2,\qquad B^2=\lvert\vec q\rvert^2,\qquad H=q'_t{}^2+\lvert\vec q\rvert^2,
$$

and the inertia of $N$ is $(3,1)$. The form $H$ is positive definite on both sectors, and the identities $H+N=2q_t^2$, $H-N=2\lvert\vec q'\rvert^2$ on one side and $H+N=2\lvert\vec q\rvert^2$, $H-N=2q'_t{}^2$ on the other recover the coordinates.

*Proof.* $Q_t=q_t$ and $B^2=-\lvert\vec q'\rvert^2$ on $\mathbb B_\Psi$, since $Q_k=iq'_k$ and $Q_k^2=-q'_k{}^2$; $Q_t=iq'_t$ and $B^2=\lvert\vec q\rvert^2$ on $\mathbb B_\Phi$, since $Q_k=q_k$ real. The norms $N=Q_t^2+B^2$ are the displayed quadratic forms, of inertias $(1,3)$ and $(3,1)$; $H=q_t^2+\lvert\vec q'\rvert^2$ and $q'_t{}^2+\lvert\vec q\rvert^2$ are positive definite.

**Corollary (the one barrier).** $N$ is not zero on either sector away from the cone, and the two sectors are complementary: their intersection is $\{0\}$. $H$ is the same positive form on the two sectors for the exchange.

*Proof.* $\mathbb B_\Psi\cap\mathbb B_\Phi=\{0\}$ because the two are the fixed and anti-fixed spaces of the involution ${}^{*}$. $H$ as displayed is $q_t^2+\lvert\vec q'\rvert^2$ on one and $q'_t{}^2+\lvert\vec q\rvert^2$ on the other.

## The Exchange and the Sign Rule

**Theorem (the sign rule).** The exchange $J=L_{ie_t}$ is the central $i$ acting on the left: it sends $\mathbb B_\Psi$ onto $\mathbb B_\Phi$ and back, and on coordinates

$$
J(q_te_t+i\vec q')=iq_te_t-\vec q',\qquad J(iq'_te_t+\vec q)=-q'_te_t+i\vec q.
$$

It satisfies

$$
N(JX)=-N(X),\qquad B^2(JX)=-B^2(X),\qquad H(JX)=H(X),
$$

and therefore it preserves each of the four strata (both predicates are defined by the vanishing of $N$ and $B^2$), preserves the sign-free cells $\Sigma_{01}$ and $\Sigma_{00}$, and swaps the signs of $N$ on the regular cells.

*Proof.* The coordinate actions above. For $X=q_te_t+i\vec q'$ the image is $JX=iq_te_t-\vec q'$, so $N(JX)=-q_t^2+\lvert\vec q'\rvert^2=-(q_t^2-\lvert\vec q'\rvert^2)=-N(X)$, $B^2(JX)=\lvert\vec q'\rvert^2=-(-\lvert\vec q'\rvert^2)=-B^2(X)$, and $H(JX)=q_t^2+\lvert\vec q'\rvert^2=H(X)$. The same three identities hold with the two sectors interchanged.

**Corollary (the two component patterns).** The cell $\Sigma_{11}\cap\mathbb B_\Psi$ has the components $\{q_t>\lvert\vec q'\rvert\}$, $\{q_t<-\lvert\vec q'\rvert\}$ (positive regular) and $\{\lvert q_t\rvert<\lvert\vec q'\rvert\}$ (negative regular, connected). The cell $\Sigma_{11}\cap\mathbb B_\Phi$ has the components $\{q'_t>\lvert\vec q\rvert\}$, $\{q'_t<-\lvert\vec q\rvert\}$ (negative regular) and $\{\lvert q'_t\rvert<\lvert\vec q\rvert\}$ (positive regular, connected). The exchange $J$ carries the two positive definite components of the informational cell onto the two negative regular sheets of the material cell, and the negative regular component onto the positive regular component.

*Proof.* The components are proved in [The N-Regular Radial Stratum in the Informational Sector: Apotent Elements](the-n-regular-radial-stratum-in-the-informational-sector-apotent-elements.html) and [The N-Regular Radial Stratum in the Material Sector: Apotent Elements](the-n-regular-radial-stratum-in-the-material-sector-apotent-elements.html). Under $J$ the coordinates transform as $(q_t,\vec q')\mapsto(q'_t,\vec q)=(q_t,-\vec q')$: the scalar coordinate is preserved and the vector part is reversed. The sign of $N$ is reversed by the sign rule; the two positive definite components of the information cell, where $q_t$ has either sign and $\lvert q_t\rvert>\lvert\vec q'\rvert$, therefore land on the sets with $\lvert q'_t\rvert>\lvert\vec q\rvert$ and the same sign of $q'_t=q_t$, which are the two negative regular sheets of the material cell; the negative regular component, where $\lvert q_t\rvert<\lvert\vec q'\rvert$, lands on $\{\lvert q'_t\rvert<\lvert\vec q\rvert\}$.

## The Refined Partition

**Definition.** The **refined partition** of each sector is the partition by the three predicates $N>0$, $N<0$, $N=0$, $B^2\neq0$, $B^2=0$: the four strata with the N-regular radial stratum split by the sign of $N$ into its positive and negative parts. It has five cells: the positive N-regular radial $\Sigma_{11}^{+}$, the negative N-regular radial $\Sigma_{11}^{-}$, the N-regular non-radial $\Sigma_{10}$, the N-null radial $\Sigma_{01}$ and the N-null non-radial $\Sigma_{00}$.

**Theorem (the two partitions).** The two sectors have the refined partitions

| cell | condition | $\mathbb B_\Psi$ | $\mathbb B_\Phi$ |
|---|---|---|---|
| $\Sigma_{11}^{+}$ | $N>0,\ B^2\neq0$ | 2 components: $q_t>\lvert\vec q'\rvert$ and $q_t<-\lvert\vec q'\rvert$ | 1 component: $\lvert q'_t\rvert<\lvert\vec q\rvert$ |
| $\Sigma_{11}^{-}$ | $N<0,\ B^2\neq0$ | 1 component: $\lvert q_t\rvert<\lvert\vec q'\rvert$ | 2 components: $q'_t>\lvert\vec q\rvert$ and $q'_t<-\lvert\vec q\rvert$ |
| $\Sigma_{10}$ | $N\neq0,\ B^2=0$ | 2 components: $q_t>0$ and $q_t<0$, $N>0$ | 2 components: $q'_t>0$ and $q'_t<0$, $N<0$ |
| $\Sigma_{01}$ | $N=0,\ B^2\neq0$ | 2 sheets: $q_t>0$ and $q_t<0$ | 2 sheets: $q'_t>0$ and $q'_t<0$ |
| $\Sigma_{00}$ | $N=0,\ B^2=0$ | 1 point: $\{0\}$ | 1 point: $\{0\}$ |

Each sector has eight connected components, five cells and eight components $2+1+2+2+1=8$; the two sectors have the same number, with the two-component and one-component rows interchanged between the signs.

*Proof.* The cells are the strata of the earlier articles; the component counts are the theorems of [The N-Regular Radial Stratum in the Informational Sector: Apotent Elements](the-n-regular-radial-stratum-in-the-informational-sector-apotent-elements.html), [The N-Regular Non-Radial Stratum in the Informational Sector: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-in-the-informational-sector-scaled-unipotent-elements.html), [The N-Null Radial Stratum in the Informational Sector: Scaled Idempotent Elements](the-n-null-radial-stratum-in-the-informational-sector-scaled-idempotent-elements.html) and their material counterparts; the sums give eight in both sectors.

**Remark (the sign of the cell and the sign of a component).** Counting components is not counting signs: the two sheets of $\Sigma_{01}$ and the two half-lines of $\Sigma_{10}$ are separated by the sign of the coordinate ($q_t$ or $q'_t$), not by a sign of $N$, and $\Sigma_{00}$ has no sign at all.

## The Sign-Pure Cells

**Theorem (the sign-pure cells).** The cells of the refined partition on which $N$ has a constant non-zero sign throughout are exactly the two cells of the N-regular non-radial stratum:

- $\Sigma_{10}\cap\mathbb B_\Psi=\{q_te_t:q_t\neq0\}$ has $N=q_t^2>0$ throughout: it is **positive regular**;
- $\Sigma_{10}\cap\mathbb B_\Phi=\{iq'_te_t:q'_t\neq0\}$ has $N=-q'_t{}^2<0$ throughout: it is **negative regular**.

No other cell is sign-pure: $\Sigma_{11}^{+}$ and $\Sigma_{11}^{-}$ are sign-pure by definition and exchanged by $J$, the cone $\Sigma_{01}$ has $N=0$, and the point $\Sigma_{00}$ has $N=0$.

*Proof.* On both scalar lines $B^2=0$, and the value of $N$ is $q_t^2$ on the real line and $-q'_t{}^2$ on the imaginary line. For $\Sigma_{11}^{\pm}$ the sign-purity is the defining condition. For $\Sigma_{01}$ and $\Sigma_{00}$ the norm vanishes.

**Remarks.** The cell name *N-regular non-radial* and the sign name *positive regular* are two different labels: a cell can be sign-pure, as the two scalar lines are, and a sign-pure cell is not a cell of fixed sign for the coordinate, since $q_t$ and $q'_t$ change sign between the two components. The two N-regular radial cells are sign-split: each has components of both signs unless one of the sign cells is empty, and neither is; the cone and the apex are signless.

## The Positive Cone on One Sector Only

**Theorem (the positive cone).** On $\mathbb B_\Psi$ the positive cone is

$$
C=\{\tilde Q\in\mathbb B_\Psi:\tilde Q\ge0\}=\{\tilde Q\bullet\tilde Q:\tilde Q\in\mathbb B_\Psi\}
=\{q_te_t+i\vec q':\ q_t\ge\lvert\vec q'\rvert\},
$$

the Lorentz cone of the form $N$; its interior lies in the positive N-regular region, and its apex, its interior and its boundary are

$$
C^\circ=\{q_t>\lvert\vec q'\rvert\}\ (\text{the positive definite component of }\Sigma_{11}^{+}),\qquad
\partial C=\{q_t=\lvert\vec q'\rvert,\ q_t>0\}\cup\{0\}\ (\text{the positive sheet of }\Sigma_{01}\text{ and the apex}).
$$

On $\mathbb B_\Phi$ there is no positive cone: $C\cap\mathbb B_\Phi=\{0\}$, since $\mathbb B_\Psi\cap\mathbb B_\Phi=\{0\}$ and $C\subset\mathbb B_\Psi$.

*Proof.* The cone is the Lorentz cone of $N$ as in [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) and [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). Its interior is $q_t>\lvert\vec q'\rvert$ and its boundary is $\{q_t=\lvert\vec q'\rvert\}$ together with $0$; $q_t=\lvert\vec q'\rvert>0$ is the positive sheet of $\Sigma_{01}$. For the second statement, $C\subset\mathbb B_\Psi$ and the sectors meet in $\{0\}$.

**Remark (the order and the sign).** The positive cone is an object of the informational sector alone because the order of the algebra is defined on $\mathbb B_\Psi$; the cone does not carry over to $\mathbb B_\Phi$. The sign of $N$ on the material sector is not an order: the region $N>0$ of $\mathbb B_\Phi$ is the spacelike region $\{\lvert q'_t\rvert<\lvert\vec q\rvert\}$, not the positive cone of the sector.

## Squaring and the Sign

**Theorem (the sign is lost under squaring).** For every N-regular element $X$ of either sector with scalar part non-zero, $X^2$ lies in the positive regular part of the informational sector; for scalar part zero the square lies on the scalar line, on the half-line $q_t>0$ for $X\in\mathbb B_\Psi$ and on the half-line $q_t<0$ for $X\in\mathbb B_\Phi$:

$$
N(X^2)=N(X)^2>0.
$$

Consequently no negative N-regular element of either sector is the square of an N-regular element, and the squaring of a negative N-regular element is N-regular.

*Proof.* $N$ is multiplicative and $N(X^2)=N(X)^2\ge0$, with equality only at $N=0$; for regular $X$ it is $>0$. The squares are displayed in the sector articles: on $\mathbb B_\Psi$ the square is $(q_t^2+\lvert\vec q'\rvert^2)e_t+2iq_t\vec q'\in\mathbb B_\Psi$, positive regular when $q_t\neq0$ and on the half-line $q_t>0$ when $q_t=0$; on $\mathbb B_\Phi$ the square is $-(q'_t{}^2+\lvert\vec q\rvert^2)e_t+2iq'_t\vec q\in\mathbb B_\Psi$, positive regular when $q'_t\neq0$ and on the half-line $q_t<0$ when $q'_t=0$.

**Corollary (the image of the material cell).** The squaring of the material negative regular sheet $\{q'_t>\lvert\vec q\rvert\}$ and the sheet $\{q'_t<-\lvert\vec q\rvert\}$ both land in the component $\{q_t<-\lvert\vec q'\rvert\}$ of the positive regular informational cell; the squaring of the material positive regular component lands there too; the map is onto that component together with its scalar-line boundary.

*Proof.* $q_t=-(q'_t{}^2+\lvert\vec q\rvert^2)<0$ and $q_t^2-\lvert\vec q'\rvert^2=N^2>0$ give $q_t<-\lvert\vec q'\rvert$; the converse is the calculation of the material article.

## The Exchange of the Cone

**Theorem (the image of the positive cone).** The exchange sends the positive cone onto the future cone of the material sector:

$$
J(C)=\{iq'_te_t+\vec q:\ q'_t\ge\lvert\vec q\rvert,\ q'_t\ge0\},
$$

a set with $N\le0$: its interior is $\{q'_t>\lvert\vec q\rvert\}$, the negative regular sheet $q'_t>0$ of $\mathbb B_\Phi$, and its boundary is the sheet $q'_t>0$ of the material N-null cone together with the origin. Nothing of $J(C)$ lies in $N>0$. The set $J(C)$ is not a cone in the sense of the positive cone: $\mathbb B_\Phi$ contains no non-zero idempotent and no positive cone, and $C\cap\mathbb B_\Phi=\{0\}$.

*Proof.* $J(q_te_t+i\vec q')=iq_te_t-\vec q'$; writing $q'_t=q_t$, $\vec q=-\vec q'$, the condition $q_t\ge\lvert\vec q'\rvert$ becomes $q'_t\ge\lvert\vec q\rvert$ with $q'_t\ge0$. Then $N=-q'_t{}^2+\lvert\vec q\rvert^2\le0$. The interior is the negative regular sheet; the boundary is the material N-null cone sheet and the origin. No non-zero idempotent exists in $\mathbb B_\Phi$ (proved in [The N-Null Radial Stratum in the Material Sector: Scaled Idempotent Elements](the-n-null-radial-stratum-in-the-material-sector-scaled-idempotent-elements.html)).

## Limits

The article is algebra and geometry on the two real forms and their exchange. The word *positive* is used in two senses that the article keeps apart: *positive regular* is the sign of the norm $N$, an algebraic condition on the sector, and the *positive cone* is the Lorentz cone and the order of the informational sector (and of the state set of the informational lead). No physical reading is attached to either sign: no mass, energy, momentum or time occurs in the statements.

## Summary

- The norm has inertia $(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$; $H$ is positive definite on both; $N=Q_t^2+B^2$ with $B^2=-\lvert\vec q'\rvert^2$ on one side and $B^2=\lvert\vec q\rvert^2$ on the other.
- The exchange $J$ satisfies $N\mapsto-N$, $B^2\mapsto-B^2$, $H\mapsto H$: it preserves the four strata and the sign-free cells, and swaps the signs of $N$. It carries the two positive regular informational components to the two negative regular material sheets.
- The refined partition has five cells and eight components in each sector, $2+1+2+2+1$; the positive N-regular region is two-sheeted on $\mathbb B_\Psi$ and connected on $\mathbb B_\Phi$, and the negative N-regular region the other way round.
- The sign-pure cells are the two N-regular non-radial cells: $\Sigma_{10}\cap\mathbb B_\Psi$ is positive regular throughout, $\Sigma_{10}\cap\mathbb B_\Phi$ negative regular throughout; the cone and the apex are signless, and the N-regular radial cells are sign-split.
- The positive cone $C=\{q_t\ge\lvert\vec q'\rvert\}$ exists on $\mathbb B_\Psi$ only; its interior is the positive definite component of $\Sigma_{11}^{+}$, its boundary is the positive sheet of $\Sigma_{01}$ with the apex, and $C\cap\mathbb B_\Phi=\{0\}$.
- Squaring gives $N(X^2)=N(X)^2>0$: no negative N-regular element is the square of an N-regular element; $J(C)$ is the future cone of the material sector with $N\le0$, not a cone, and its interior is the negative regular sheet $q'_t>0$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Psi$, $\mathbb B_\Phi$ | informational and material sectors |
| $N$, $B^2$, $H$ | the three quadratic forms; $N=Q_t^2+B^2$ |
| $J=L_{ie_t}$ | the exchange $X\mapsto iX$ |
| $\Sigma_{11}^{\pm}$ | the N-regular radial stratum split by $N>0$ and $N<0$ |
| $\Sigma_{10}$, $\Sigma_{01}$, $\Sigma_{00}$ | N-regular non-radial, N-null radial, N-null non-radial |
| $C$ | positive cone $\{q_t\ge\lvert\vec q'\rvert\}\subset\mathbb B_\Psi$ |
| $C^\circ$ | $\{q_t>\lvert\vec q'\rvert\}$ |

## Further Reading

- [The Two Sectors and Informational-Material Relations on Biquaternions](the-two-sectors-and-informational-material-relations-on-biquaternions.html). The parent lead of the comparison series.
- [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html). The forms, their inertias and their conventions on the two sectors.
- [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html). The two N-null cones and the squaring map.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html). The two predicates and the partition.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The states and the positive cone of the informational sector.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The positive cone and the order on the informational side.
- [The Sign of the Norm on the Two Sectors](the-sign-of-the-norm-on-the-two-sectors.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
