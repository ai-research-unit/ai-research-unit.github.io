# __The N-Regular Non-Radial Stratum in the Material Sector: Scaled Unipotent Elements__

## Introduction

The N-regular non-radial stratum of the material sector is the punctured imaginary scalar line

$$
\Sigma_{10}\cap\mathbb{B}_{\Phi}
=\left\{i q'_t e_t+\vec q\ :\ \vec q=0,\ q'_t\neq0\right\}
=\{i q'_t e_t:\ q'_t\in\mathbb{R}^{\times}\}.
$$

It is the set on which the radiality predicate $B^2=\lvert\vec q\rvert^2$ vanishes and the N-regularity predicate $N=-q'_t{}^2$ does not: a line of real dimension one with two components, the half-lines $q'_t>0$ and $q'_t<0$. The norm is $N=-q'_t{}^2<0$ everywhere on the cell, so the cell is negative N-regular throughout; the sign that separates its two components is the sign of the coordinate $q'_t$, not a sign of $N$. The element is central and semisimple with the double eigenvalue $iq'_t$, and it is scaled unipotent: $iq'_te_t=(iq'_t)e_t$, with the rescaling scalar $1/(iq'_t)$ and the shape $e_t$, the identity of the algebra, which is unipotent and lies in the informational sector.

This article defines the cell, proves that it is the line minus its origin, computes its spectrum, potency and inverse, states the absent sign, determines its boundary, the action of the congruence group on it, the squaring map, the passage by $J$ and the limits. It is the mathematics introduction to the physics article [The N-Regular Non-Radial Stratum in the Material Sector: Mass at Rest](../articles_physics/the-n-regular-non-radial-stratum-in-the-material-sector-mass-at-rest.html). The sector lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html), the overview of the four cells is [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html), and the stratum over the whole algebra is [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html) |
| the potency assignment and the rescaling scalar | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the sector and its forms | [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) |
| the congruence group and the orbits | [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html) |
| the squaring map and the level sets of $N$ | [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$; the Hermitian conjugation is ${}^{*}$. The material sector is $\mathbb{B}_{\Phi}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\}$, with $N=-q'_t{}^2+\lvert\vec q\rvert^2$ and $B^2=\lvert\vec q\rvert^2$ on it. The physics series writes the same coordinates $p_0,\vec p$. The stratum is $\Sigma_{10}=\{N\neq0,\ B^2=0\}$, so

$$
\Sigma_{10}\cap\mathbb B_\Phi=\{\vec q=0,\ q'_t\neq0\}=\{iq'_te_t:q'_t\in\mathbb R^\times\}.
$$

**Proposition (the cell is the punctured line).** On the material sector $B^2=\lvert\vec q\rvert^2$ vanishes only when $\vec q=0$; the cell is the imaginary scalar line $i\mathbb R e_t$ with the origin removed, of real dimension $1$, with the two components $\{q'_t>0\}$ and $\{q'_t<0\}$.

*Proof.* $B^2=\lvert\vec q\rvert^2\ge0$ with equality exactly at $\vec q=0$. Then $N=-q'_t{}^2\neq0$ is $q'_t\neq0$. The line minus the origin is $\mathbb R^\times e_t$ times $i$, and its two connected components are the two signs of $q'_t$.

## The Spectrum and the Potency

**Proposition (the characteristic polynomial).** For $\tilde Q=iq'_te_t$ the characteristic polynomial is

$$
p_{\tilde Q}(\zeta)=(\zeta-iq'_t)^2=\zeta^2-2iq'_t\zeta-q'_t{}^2,
$$

with the double root $\eta_+={\eta}_-=iq'_t$; the discriminant $-4B^2$ vanishes identically on the cell. The element is central and semisimple, with the minimal polynomial $\zeta-iq'_t$, not $(\zeta-iq'_t)^2$.

*Proof.* $Q_t=iq'_t$, $N=-q'_t{}^2$, and the characteristic polynomial is $\zeta^2-2Q_t\zeta+N=(\zeta-iq'_t)^2$. Since $\tilde Q-iq'_te_t=0$, the minimal polynomial is linear, so the element is diagonalisable and central: it commutes with every element of $\mathbb B$.

**Proposition (inverse).** On the cell

$$
\tilde Q^{-1}=-\frac{i}{q'_t}e_t,
$$

which again lies on the cell, on the opposite half-line.

*Proof.* $(iq'_te_t)(-iq'_t{}^{-1}e_t)=e_t$, and $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$ with $\tilde Q^{\natural}=\tilde Q$ gives the same: $(iq'_te_t)/(-q'_t{}^2)=-i/q'_t\,e_t$.

**Theorem (potency: scaled unipotent).** Every element of the cell is scaled unipotent, with rescaling scalar $1/(iq'_t)$ and shape the identity $e_t$:

$$
iq'_te_t=(iq'_t)\,e_t,\qquad e_t^2=e_t,\qquad e_t-e_t=0 .
$$

Here $e_t$ is unipotent, $(e_t-e_t)^2=0$, and lies in $\mathbb B_\Psi$; the shape is not a point of the material sector. The element is not nilpotent, and it is a non-zero multiple of the identity, not of a non-trivial idempotent.

*Proof.* $e_t$ is the identity, so $e_t-e_t=0$ is the unipotent equation of *The Potencies of the Four Strata*, and $iq'_te_t=(iq'_t)e_t$ with the single non-zero rescaling scalar $\alpha^{-1}=1/(iq'_t)$. The spectrum $\{iq'_t,iq'_t\}$ is neither $\{0,0\}$ nor $\{1,0\}$, so the element is not nilpotent and not a multiple of a non-trivial idempotent. It is a non-zero multiple of the idempotent $e_t$ at the coefficient $-i/q'_t$, and the qualifier *non-trivial* of the idempotent shape is exactly what removes $e_t$ from the scaled idempotent class: the identity is counted where the sector puts it, in the scaled unipotent class.

**Remark (the shape is in the other sector).** $e_t$ satisfies $e_t^*=e_t$, so it lies in $\mathbb B_\Psi$ and not in $\mathbb B_\Phi$; the material sector carries no non-zero idempotent (proved in [The N-Null Radial Stratum in the Material Sector: Scaled Idempotent Elements](the-n-null-radial-stratum-in-the-material-sector-scaled-idempotent-elements.html)). The rescaling of a material element to its shape therefore crosses the sectors: a material scaled unipotent is an imaginary multiple of the identity of the informational sector.

**Remark (no defective face in the sector).** Over $\mathbb B$ the stratum $\Sigma_{10}$ has two parts: the scalar line $\{Q_te_t:Q_t\neq0\}$ and the defective part $\{Q_te_t+\vec Q_{\mathrm{nil}}:\ \vec Q_{\mathrm{nil}}\neq0,\ \vec Q_{\mathrm{nil}}^2=0\}$, a single Jordan block. On the material sector $B^2=\lvert\vec q\rvert^2$ vanishes only at $\vec q=0$, so the defective part does not meet the sector and the cell is exactly the scalar line of the complex stratum.

## The Sign: Negative N-Regular Only

**Theorem (the sign of the cell).** The cell is sign-pure: for every element $N=-q'_t{}^2<0$. The cell is entirely **negative N-regular**, and it contains no positive N-regular element. The sign of $q'_t$ separates the two half-lines of the cell; it is the sign of the coordinate and not the sign of the norm, and the two signs of $q'_t$ occur with the same sign of $N$.

*Proof.* $N(iq'_te_t)=-q'_t{}^2<0$ for $q'_t\neq0$. The two components are $\{q'_t>0\}$ and $\{q'_t<0\}$, each with $N<0$.

**Remark (the norm has no sign on the algebra).** On $\mathbb B$ the value of $N$ on the complex scalar line is $Q_t^2$, which takes every non-zero complex value; the sign is a property of the real material form. In the informational sector the scalar line is $\mathbb B_\Psi\cap\Sigma_{10}=\{q_te_t:q_t\neq0\}$, where $N=q_t^2>0$ on the whole line, positive N-regular only. The exchange $J$ sends $iq'_te_t$ to $-q'_te_t$, the opposite half-line of the $q_t$ line, and reverses the sign of $N$.

## Boundary and Closure

**Proposition.** In $\mathbb B_\Phi$ the cell has empty interior in the sector, its closure is the imaginary scalar line, and its boundary is the whole line:

$$
\partial\left(\Sigma_{10}\cap\mathbb B_\Phi\right)
=\overline{\Sigma_{10}\cap\mathbb B_\Phi}
=i\mathbb R e_t=\Sigma_{10}\cap\mathbb B_\Phi\cup\{0\}.
$$

The origin is the apex $\Sigma_{00}$ and the only point of the boundary that is not in the cell; it is the common limit of the two half-lines.

*Proof.* The line has dimension $1$ in the four-dimensional sector, so it has empty interior: every neighbourhood of a point of the cell meets points with $\vec q\neq0$. The line $i\mathbb R e_t$ is closed and contains the cell, so it contains the closure; no point with $\vec q\neq0$ is a limit point of the cell, since $\vec q$ is continuous and vanishes on the cell. The origin is a limit of $iq'_te_t$ as $q'_t\to0$.

**Remark (the apex is the limit of the two half-lines).** The two half-lines of the cell meet at $0$ in the closure only; the cell itself has the two components. The origin belongs to $\Sigma_{00}$, the only point where $N=0$ and $B^2=0$ together.

## The Congruence Group on the Cell

**Proposition (the congruence does not preserve the cell).** For $\tilde Q\in\mathbb B$,

$$
\mathrm{Sd}_{\tilde Q}(iq'_te_t)=\tilde Q(iq'_te_t)\tilde Q^*=iq'_t\,\tilde Q\tilde Q^*,
$$

which lies on the cell only when $\tilde Q\tilde Q^*$ is a real scalar. In particular:

- if $\tilde Q$ is unitary, $\tilde Q^*\tilde Q=e_t$ gives $\tilde Q\tilde Q^*=e_t$ and the line is fixed pointwise;
- for $\tilde Q\in G_1=\{\lvert N(\tilde Q)\rvert=1\}$, the element $\tilde Q\tilde Q^*$ is a positive definite Hermitian element of determinant $1$, and the orbit of $iq'_te_t$ is the whole timelike sheet at $N=-q'_t{}^2$ with the sign of $q'_t$: the sheet $\{q'_t>|\vec q|\}$ at $N=-q'_t{}^2$ for $q'_t>0$, and the sheet $\{q'_t<-|\vec q|\}$ for $q'_t<0$.

*Proof.* $\tilde Q\tilde Q^*$ is Hermitian: $(\tilde Q\tilde Q^*)^*=\tilde Q\tilde Q^*$. For $\tilde Q$ unitary it equals $e_t$. For $\tilde Q\in G_1$ the element $i\tilde Q\tilde Q^*$ lies in the material sector, has $N(i\tilde Q\tilde Q^*)=-N(\tilde Q\tilde Q^*)=-\lvert N(\tilde Q)\rvert^2=-1$, and $\tilde Q\tilde Q^*$ is positive definite in the matrix model, so $i\tilde Q\tilde Q^*$ has $q'_t>0$ and lies on the sheet $\{q'_t>\lvert\vec q\rvert\}$; conversely every point of that sheet with $N=-1$ is $i\tilde Q\tilde Q^*$ for a suitable $\tilde Q\in G_1$ (the polar decomposition of a positive definite element). Scaling by $q'_t$ gives the stated level sheet. For $q'_t<0$ the overall sign carries the orbit to the other sheet.

**Remark (what the congruence does preserve).** The congruence preserves the sector and the sign of $N$ up to the positive factor $\lvert N(\tilde Q)\rvert^2$; the orbit of a cell element under $G$ meets the cell again only in the same half-line, at the element itself for unitary $\tilde Q$, since $\tilde Q\tilde Q^*$ is positive and only positive multiples are reached. The cell is not an orbit; it is the intersection of the level sets of $B^2=0$ with the sector, and the congruence moves $B^2$ off zero.

## Squaring and the Passage to the Informational Sector

**Proposition (the square).** For $\tilde Q=iq'_te_t$ on the cell,

$$
\tilde Q^2=-q'_t{}^2e_t,\qquad N(\tilde Q^2)=q'_t{}^4>0 .
$$

The square is an element of $\Sigma_{10}\cap\mathbb B_\Psi$ on the half-line $q_t<0$ of the informational scalar line. The map $q'_t\mapsto-q'_t{}^2$ is two-to-one from the cell onto that half-line, with the two preimages $q'_t$ and $-q'_t$.

*Proof.* $(iq'_te_t)^2=-q'_t{}^2e_t$; its $q_t$ coordinate is $-q'_t{}^2<0$, its vector part zero, and $N(-q'_t{}^2e_t)=q'_t{}^4>0$. The values $q'_t$ and $-q'_t$ have the same square.

**Proposition (the exchange).** The central $i$ sends the cell to the informational scalar line: $J(iq'_te_t)=-q'_te_t$, with $q_t=-q'_t$; it satisfies $N\mapsto-N$ and $B^2\mapsto-B^2$, so it carries the two components $q'_t>0$ and $q'_t<0$ to the half-lines $q_t<0$ and $q_t>0$ of $\Sigma_{10}\cap\mathbb B_\Psi$, and negative N-regular to positive N-regular.

*Proof.* Direct from $i(iq'_te_t)=-q'_te_t$ and the sign rules $N(JX)=-N(X)$, $B^2(JX)=-B^2(X)$.

**Remark (the passage is not an identification of shapes).** The shape of an element of the material cell is $e_t\in\mathbb B_\Psi$: the shape is not carried by $J$ but is the image of the cell under $J$ itself, $J(iq'_te_t)=-q'_te_t$. The material cell is an imaginary line and the informational cell a real line; the two are exchanged by the central $i$, and the two shapes $e_t$ are one element.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$, $\Sigma_{10}=\{N\neq0,\ B^2=0\}$ is the scaled-unipotent stratum of [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html): it contains the scalar line and the defective part with a single Jordan block, and its elements are the non-zero scalar multiples of the unipotent elements. The article over $\mathbb B$ proves the seven descriptions, the geometry of the cone over the conic, the parametrisation, the products and the inverses, and lists the real slices. This article is its restriction to the material sector, where the defective part vanishes and the stratum is the scalar line alone.

**The other sector.** In $\mathbb B_\Psi$ the cell is the real scalar line $\{q_te_t:q_t\neq0\}$, positive N-regular throughout; the material cell is its imaginary counterpart, negative N-regular throughout. The exchange $J$ reverses the sign of $N$ and carries each half-line to a half-line.

## Limits

The article is algebra on the real form $\mathbb B_\Phi$. It does not name the coordinate $q'_t$ an energy, a mass or a time, and it does not attach a state or a positive cone to the cell. The fact that the cell is negative N-regular throughout is the sign of the quadratic form $N$ on the real line; the reading of the line as a rest frame belongs to the physics article.

## Summary

The material cell $\Sigma_{10}\cap\mathbb B_\Phi=\{iq'_te_t:q'_t\neq0\}$ is the punctured imaginary scalar line: dimension $1$, two half-lines, sign-pure negative N-regular.

- $B^2=\lvert\vec q\rvert^2$ vanishes only at $\vec q=0$, so the cell is the line minus the origin; the characteristic polynomial is $(\zeta-iq'_t)^2$ with the double root $iq'_t$; the element is central and semisimple, with inverse $-iq'_t{}^{-1}e_t$ in the cell.
- The element is scaled unipotent, $iq'_te_t=(iq'_t)e_t$, with rescaling scalar $1/(iq'_t)$ and shape $e_t\in\mathbb B_\Psi$; the defective part of the complex stratum does not meet the sector.
- The sign section is an absence: $N=-q'_t{}^2<0$ everywhere; the sign of $q'_t$ splits the two components and is not the sign of $N$.
- The boundary is the origin, the closure is the cell with the origin; the congruence fixes the line pointwise on the unitary subgroup and its $G_1$-orbit of a cell element is the level timelike sheet, not the cell; squaring gives $-q'_t{}^2e_t$ on the half-line $q_t<0$ of the informational scalar line, two-to-one; $J$ sends the cell to the informational scalar line and reverses the signs of $N$ and $B^2$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Phi$ | material sector $\{iq'_te_t+\vec q\}$ |
| $\tilde Q=iq'_te_t$ | an element of the cell; physics writes $p_0$ for $q'_t$ |
| $N$ | $-q'_t{}^2$ on the cell |
| $B^2$ | $\lvert\vec q\rvert^2$ on the sector; zero on the cell |
| $\eta_+=\eta_-$ | $iq'_t$ |
| $\alpha^{-1}$ | $1/(iq'_t)$, the rescaling scalar; shape $e_t$ |
| $\mathrm{Sd}_{\tilde Q}$ | $X\mapsto\tilde QX\tilde Q^*$ |
| $J=L_{ie_t}$ | $X\mapsto iX$; $N\mapsto-N$ |

## Further Reading

- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The sector lead.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html). The overview of the four cells.
- [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html). The same stratum over the whole algebra.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html). The two predicates and the partition.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The four potency classes and the rescaling scalar.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The group action on the sector.
- [The N-Regular Non-Radial Stratum in the Material Sector: Mass at Rest](../articles_physics/the-n-regular-non-radial-stratum-in-the-material-sector-mass-at-rest.html). The physics reading of the line.
