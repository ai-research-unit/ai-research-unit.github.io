# __The Non-Regular Radial Stratum in the Material Sector: Scaled Idempotent Elements__

## Introduction

The non-regular radial stratum of the material sector is the material null cone with its apex removed:

$$
\Sigma_{01}\cap\mathbb{B}_{\Phi}
=\left\{i q'_t e_t+\vec q\ :\ q'_t{}^2=\lvert\vec q\rvert^2,\ \vec q\neq0\right\}
=\mathcal N_\Phi,
$$

the punctured double cone $q'_t{}^2=\lvert\vec q\rvert^2$. It has real dimension $3$, two sheets $q'_t>0$ and $q'_t<0$, and real dimension two in the direction sphere: its link at the apex is a two-sphere. The norm vanishes on the cone, $N=0$, so the cell is signless: it is neither positive regular nor negative regular, and the sign that separates its two sheets is the sign of the coordinate $q'_t$. Its characteristic polynomial is $\zeta(\zeta-2iq'_t)$ with the eigenvalues $2iq'_t$ and $0$, and the element is a scaled idempotent: with $\vec n=\vec q/q'_t\in S^2$,

$$
\tilde Q=2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n),\qquad
\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}.
$$

The shape $\tilde\Pi_{\mathrm{id},--}(\vec n)$ is Hermitian: it lies in the informational sector, and the material sector contains no non-zero idempotent. The material cell is the imaginary multiple of the rank-one projectors of the informational sector.

This article defines the cell, proves its sheet structure and its normal form, computes its spectrum and potency, states the absent sign, determines its boundary, the congruence action and the squaring map, and gives the passage by $J$ and the limits. It is the mathematics introduction to the physics article [The Non-Regular Radial Stratum in the Material Sector: Massless in Motion](../articles_physics/the-non-regular-radial-stratum-in-the-material-sector-massless-in-motion.html). The sector lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html), the overview of the four cells is [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html), and the stratum over the whole algebra is [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html) |
| the potency assignment and the rescaling scalar | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the sector and its forms | [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) |
| the null cone and the topology | [The Squaring Map, the Level Sets of $N$ and the Topology of the Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the idempotents and the rank-one projectors | [The Two Idempotents of a Root of One](the-two-idempotents-of-a-root-of-one.html) |
| the congruence group and the orbits | [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$. On the material sector $\mathbb B_\Phi=\{iq'_te_t+\vec q\}$ the predicates are $N=-q'_t{}^2+\lvert\vec q\rvert^2$ and $B^2=\lvert\vec q\rvert^2$; the physics series writes the coordinates $p_0,\vec p$. The stratum $\Sigma_{01}=\{N=0,\ B^2\neq0\}$ is the null cone minus the origin:

$$
\Sigma_{01}\cap\mathbb B_\Phi=\{\vec q\neq0,\ q'_t{}^2=\lvert\vec q\rvert^2\}=\mathcal N_\Phi .
$$

**Proposition (the cell is the punctured cone).** The cell is the cone $\{N=0\}$ with the origin removed; it has real dimension $3$ and exactly two connected components, the two sheets $\{q'_t=\lvert\vec q\rvert\}$ and $\{q'_t=-\lvert\vec q\rvert\}$, both non-empty and exchanged by the global sign $\tilde Q\mapsto-\tilde Q$.

*Proof.* The equation $q'_t{}^2=\lvert\vec q\rvert^2$ is homogeneous of degree two in $(q'_t,\vec q)$ and defines a cone; the origin is the only point where $\vec q=0$, and $B^2\neq0$ removes it. The set is three-dimensional: $q'_t=\pm\lvert\vec q\rvert$ with $\vec q\in\mathbb R^3\setminus\{0\}$ is two copies of $\mathbb R^3\setminus\{0\}$. Each sheet is connected: the map $(q'_t,\vec q)\mapsto(\lvert\vec q\rvert,\vec q/\lvert\vec q\rvert)$ is a homeomorphism of each sheet onto $\mathbb R_{>0}\times S^2$; the sheets meet only at the removed origin.

**Remark (the direction sphere).** On the cell the direction $\vec n=\vec q/q'_t$ is defined and satisfies $\lvert\vec n\rvert=1$: on the sheet $q'_t>0$ it is the direction $\vec q/\lvert\vec q\rvert$, and on the sheet $q'_t<0$ it is the opposite direction $-\vec q/\lvert\vec q\rvert$. The map $(q'_t,\vec n)\mapsto iq'_te_t+q'_t\vec n$ is a bijection from $(\mathbb R^\times\times S^2)$ onto the cell, and the sheets are the two signs of $q'_t$.

## The Spectrum and the Potency

**Proposition (characteristic polynomial).** For $\tilde Q=iq'_te_t+\vec q$ on the cell the characteristic polynomial is

$$
p_{\tilde Q}(\zeta)=\zeta\left(\zeta-2iq'_t\right),
$$

with the roots $\eta_+=2iq'_t$ and $\eta_-=0$. The roots are distinct and one of them is zero; the product is $N=0$ and the sum is $2iq'_t$.

*Proof.* The general roots are $i(q'_t\pm\lvert\vec q\rvert)$. On the sheet $q'_t>0$ one has $\lvert\vec q\rvert=q'_t$, so they are $i(q'_t\pm q'_t)$, giving $2iq'_t$ and $0$; on the sheet $q'_t<0$ one has $\lvert\vec q\rvert=-q'_t$, and the roots $i(q'_t\pm(-q'_t))$ are the same pair, $0$ and $2iq'_t$. The product is $N=0$.

**Theorem (normal form: scaled idempotent).** Every element of the cell is written, with $\vec n=\vec q/q'_t\in S^2$,

$$
\tilde Q=2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n),
$$

and $\tilde\Pi_{\mathrm{id},--}(\vec n)$ is a rank-one Hermitian idempotent with $\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$ and $\tilde\Pi_{\mathrm{id},--}\notin\{0,e_t\}$. The element is a scaled idempotent with coefficient $\alpha=2Q_t=2iq'_t$ and rescaling scalar $\alpha^{-1}=1/(2iq'_t)$.

*Proof.* $\tilde\Pi_{\mathrm{id},--}(\vec n)^2=\frac14(e_t-2i\vec n+(i\vec n)^2)=\frac14(e_t-2i\vec n+e_t)=\tilde\Pi_{\mathrm{id},--}(\vec n)$, since $(i\vec n)^2=e_t$ for $\lvert\vec n\rvert=1$; it is Hermitian because $(i\vec n)^*=i\vec n$, and its scalar part is $\frac12\neq1,0$, so it is neither $0$ nor $e_t$. Moreover $2iq'_t\cdot\frac12(e_t-i\vec n)=iq'_te_t+q'_t\vec n=\tilde Q$ with $\vec q=q'_t\vec n$. The coefficient identity $\alpha=2Q_t$ is the corollary of *The Potencies of the Four Strata*: the scalar part of $\alpha\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}$ of scalar part $\frac12$ is $\alpha/2$.

**Corollary (rank one).** The element has rank one: the zero root of the characteristic polynomial is simple, and the matrix of the element in the two-dimensional matrix model has rank one.

**Proposition (no non-zero idempotent in the material sector).** If $X\in\mathbb B_\Phi$ and $X^2=X$, then $X=0$. Hence the shapes of the material scaled idempotents are not elements of the sector: the material cell is the imaginary multiple of the rank-one Hermitian projectors of the informational sector.

*Proof.* $X^2=X$ and $X^*=-X$ give $X^2=(X^2)^*=X^*=-X$, so $X=-X$ and $X=0$.

**Remark (the shape and the sector).** On the material cell the shape is $\tilde\Pi_{\mathrm{id},--}(\vec n)\in\mathbb B_\Psi$; the cell itself carries the factor $2iq'_t$, an imaginary number, and therefore lies in $\mathbb B_\Phi$. The material element and its shape are in different sectors; the idempotent equation is stated over the whole algebra and not in the sector.

## The Sign: Signless

**Theorem (the cell is signless).** On the cell $N=0$ identically. The cell is neither positive regular nor negative regular: it is the common boundary of $\{N>0\}$ and $\{N<0\}$ in the sector, and the two sign regions approach every point of the cell. The sign that separates the two components of the cell is the sign of $q'_t$; it is not a sign of the norm.

*Proof.* $N=i q'_t$ times the roots: $N=\eta_+\eta_-=0$. Every point of the cone is a limit of points with $N>0$ (perturb $\vec q$ outward) and of points with $N<0$ (perturb $\vec q$ inward, keeping $\vec q\neq0$). The two components are $\{q'_t>0\}$ and $\{q'_t<0\}$, on both of which $N=0$.

**Remark (the two cones).** Over $\mathbb B$ the stratum $\Sigma_{01}=\{N=0,\ B^2\neq0\}$ is the cone over the non-degenerate conic $\{B^2=0\}\subset\mathbb P^2$ of the projective space of the vector part, with vertex the central line; it is connected of complex dimension $3$. The material sector meets it in a double cone of real dimension $3$ with two sheets, and the separation into two sheets is again a property of the real form.

## Boundary and Closure

**Proposition.** In $\mathbb B_\Phi$ the cell has empty interior in the sector, its closure is the closed cone, and its boundary is the whole closed cone:

$$
\partial\left(\Sigma_{01}\cap\mathbb B_\Phi\right)
=\overline{\Sigma_{01}\cap\mathbb B_\Phi}
=\Sigma_{01}\cap\mathbb B_\Phi\cup\{0\}=\{N=0\}.
$$

The origin is the apex, the common limit of both sheets and the only point of the boundary that is not in the cell.

*Proof.* The cell has dimension $3$ in the four-dimensional sector, so it has empty interior: every neighbourhood of a point of the cell meets points with $N\neq0$. The set $\{N=0\}$ is closed and contains the cell, so it contains the closure; every point with $N\neq0$ has a neighbourhood on which $N\neq0$, so no such point is in the closure. The origin is a limit of $iq'_te_t+\vec q$ on the cone as $q'_t\to0$.

**Remark (the closed cone).** Adding the origin gives $\{N=0\}$, the closed double cone, which is the union of the cell and the apex; the apex belongs to $\Sigma_{00}$.

## The Congruence Group on the Cell

**Proposition (the cone is preserved).** For every $\tilde Q\in\mathbb B$ and $X\in\mathbb B$ with $N(X)=0$, $N(\mathrm{Sd}_{\tilde Q}X)=\lvert N(\tilde Q)\rvert^2N(X)=0$. For $\tilde Q$ invertible the map $X\mapsto \mathrm{Sd}_{\tilde Q}X$ is a bijection of $\mathbb B$, so it carries the punctured cone onto itself. The cell $\Sigma_{01}\cap\mathbb B_\Phi$ is therefore preserved by the congruence group.

*Proof.* The norm identity gives $N(\mathrm{Sd}_{\tilde Q}X)=0$; a non-zero $X$ has non-zero $\mathrm{Sd}_{\tilde Q}X$ because $\mathrm{Sd}_{\tilde Q}$ is invertible when $\tilde Q$ is.

**Theorem (the action on the cell).** Let $\tilde Q\in\mathbb B^\times$ and $X=2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$ on the cell. Then

$$
\mathrm{Sd}_{\tilde Q}(X)=2iq'_t\,(\tilde Q\tilde\Pi_{\mathrm{id},--}(\vec n)\tilde Q^*)
=2iq'_t\,c\,\tilde\Pi_{\mathrm{id},--}(\vec n'),
$$

with $c>0$ and $\vec n'\in S^2$. Each sheet of the cell is preserved, and the group acts transitively on each sheet; the orbits on the cell are exactly the two sheets.

*Proof.* On the Hermitian rank-one projector $\tilde\Pi=vv^*$ with $\lvert v\rvert=1$ one has $\tilde Q\tilde\Pi\tilde Q^*=(\tilde Qv)(\tilde Qv)^*=c\,v'v'^*$ with $c=\lvert\tilde Qv\rvert^2>0$ and $v'=\tilde Qv/\lvert\tilde Qv\rvert$, a unit vector; the rank-one Hermitian projector is $\tilde\Pi_{\mathrm{id},--}(\vec n')$ for the corresponding direction $\vec n'$. The factor $c>0$ leaves the sign of the coefficient $2iq'_t$ unchanged, so each sheet is preserved. Transitivity: the unitary subgroup acts on $\vec n$ through $\mathrm{SO}(3)$, transitively on $S^2$, and the dilations $\mathrm{Sd}_{\lambda e_t}$ multiply the coefficient by $\lambda^2$, $\lambda>0$, so any two positive values of $q'_t$ and any two directions are matched. Both operations preserve the sheet, so the two sheets are the two orbits.

**Remark (the invariant).** On the cell the invariant of the congruence group is the sheet, that is the sign of $q'_t$; the size $\lvert q'_t\rvert$ and the direction $\vec n$ are moved transitively. The norm vanishes throughout, so it gives no invariant.

## Squaring and the Passage to the Informational Sector

**Proposition (the square).** For $\tilde Q=iq'_te_t+\vec q\in\Sigma_{01}\cap\mathbb B_\Phi$,

$$
\tilde Q^2=-2q'_t{}^2e_t+2iq'_te_t\vec q
=-2q'_t{}^2\left(e_t-i\vec n\right),
$$

with $\vec n=\vec q/q'_t$. The square lies on the sheet $q_t<0$ of the informational null cone, and the map is two-to-one from the two sheets of the material cell onto that sheet: $\tilde Q$ and its negative $\tilde Q$ on the opposite sheet have the same square.

*Proof.* $\tilde Q^2=-(q'_t{}^2+\lvert\vec q\rvert^2)e_t+2iq'_t\vec q=-2q'_t{}^2e_t+2iq'_t{}^2\vec n=-2q'_t{}^2(e_t-i\vec n)$, using $\lvert\vec q\rvert^2=q'_t{}^2$ and $\vec q=q'_t\vec n$. The informational coordinates read $q_t=-2q'_t{}^2<0$ and $\vec q'=2q'_t{}^2\vec n$, so the square is on the cone $q_t{}^2=\lvert\vec q'\rvert^2$ with $q_t<0$ and the direction $\vec n$. The two signs of $q'_t$ give the same square.

**Proposition (the exchange).** The central $i$ sends the cell to the informational null cone: $J(iq'_te_t+\vec q)=-q'_te_t+i\vec q$, with coordinates $(q_t,\vec q')=(-q'_t,\vec q)$. It carries the sheet $q'_t>0$ to the sheet $q_t<0$ with the direction $\vec n$, and the sheet $q'_t<0$ to the sheet $q_t>0$ with the direction $-\vec n$.

*Proof.* The coordinate action and $\lvert\vec q\rvert=\lvert q'_t\rvert$ give $q_t{}^2=\lvert\vec q'\rvert^2$; the direction is $\vec q'/\lvert\vec q'\rvert=\vec q/\lvert\vec q\rvert=\mathrm{sign}(q'_t)\vec n$, while the sheet of the image is the sign of $q_t=-q'_t$.

**Remark (no sign to preserve).** The cell is signless: it is the boundary of both sign regions in the material sector, and its image under $J$ is the boundary of both sign regions in the informational sector. The two sign regions of the informational sector contain the positive cone $C_+\subset\mathbb B_\Psi$; the material cell is not the boundary of a cone, because $\mathbb B_\Phi$ contains no cone: $C_+\cap\mathbb B_\Phi=\{0\}$.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$, $\Sigma_{01}=\{N=0,\ B^2\neq0\}$ is the scaled-idempotent stratum of [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html): the cone over the conic with vertex the central line, on which the rescaling scalar is single-valued, $\alpha^{-1}=1/(2Q_t)$, and the shape is a non-trivial idempotent. The article over $\mathbb B$ proves the seven descriptions, the geometry, the parametrisation and the products, and lists the real slices. This article is the restriction to the material sector: the cone's dimension drops to $3$, its complex connectedness is refined into two sheets, and the idempotent shapes lie in the other sector.

**The other sector.** In the informational sector the cell is $\Sigma_{01}\cap\mathbb B_\Psi=\{q_t(e_t+i\vec n):q_t\neq0,\ \vec n\in S^2\}$, the same punctured double cone with real coordinates: $\tilde Q=2q_t\tilde\Pi_{\mathrm{id},++}(\vec n)$ with $\tilde\Pi_{\mathrm{id},++}(\vec n)=\frac12(e_t+i\vec n)$. The exchange $J$ swaps the two cells, reverses the signs of $N$ and $B^2$ and reverses the sheet of each component.

## Limits

The article is algebra and geometry on the real form $\mathbb B_\Phi$. It does not attach a mass, an energy, a momentum, a frequency or a state to the cell; the cone is the zero set of the quadratic form $N$ and nothing more. The name *null cone* is the name of the closed set $\{N=0\}$; the reading of the sheet as the massless branch belongs to the physics article.

## Summary

The material cell $\Sigma_{01}\cap\mathbb B_\Phi=\mathcal N_\Phi=\{q'_t{}^2=\lvert\vec q\rvert^2,\ \vec q\neq0\}$ is the punctured double cone: real dimension $3$, two sheets, signless.

- $N=0$ throughout; the cell is the common boundary of the positive and negative regular regions; the sign of $q'_t$ splits the two sheets and is not a sign of $N$.
- The characteristic polynomial is $\zeta(\zeta-2iq'_t)$, with roots $2iq'_t$ and $0$; the element has rank one and is a scaled idempotent, $\tilde Q=2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$, with coefficient $2iq'_t$ and rescaling scalar $1/(2iq'_t)$; the shape is a rank-one Hermitian idempotent and lies in $\mathbb B_\Psi$, since $\mathbb B_\Phi$ contains no non-zero idempotent.
- The boundary is the origin and the closure is the closed cone; the congruence group preserves the cell, preserves each sheet, and its orbits are the two sheets; squaring gives $-2q'_t{}^2(e_t-i\vec n)$ on the sheet $q_t<0$ of the informational cone, two-to-one; $J$ sends the cell to the informational cone with $(q_t,\vec q')=(-q'_t,\vec q)$ and reverses the signs of $N$ and $B^2$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Phi$ | material sector $\{iq'_te_t+\vec q\}$ |
| $\tilde Q=iq'_te_t+\vec q$ | material element; physics writes $p_0,\vec p$ |
| $\mathcal N_\Phi$ | the material null cone $\{N=0,\ \vec q\neq0\}$ |
| $N$ | $-q'_t{}^2+\lvert\vec q\rvert^2$; zero on the cell |
| $\vec n$ | $\vec q/q'_t\in S^2$ |
| $\tilde\Pi_{\mathrm{id},--}(\vec n)$ | $\frac12(e_t-i\vec n)$, rank-one Hermitian idempotent |
| $\eta_+,\eta_-$ | $2iq'_t,\ 0$ |
| $\alpha^{-1}$ | $1/(2iq'_t)$, the rescaling scalar |
| $J=L_{ie_t}$ | $X\mapsto iX$; $(q'_t,\vec q)\mapsto(-q'_t,\vec q)$ |

## Further Reading

- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The sector lead.
- [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html). The overview of the four cells.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html). The same stratum over the whole algebra.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html). The two predicates and the partition.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The four potency classes and the rescaling scalar.
- [The Squaring Map, the Level Sets of $N$ and the Topology of the Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The cone, its link and its complement.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The group action on the cone.
- [The Non-Regular Radial Stratum in the Material Sector: Massless in Motion](../articles_physics/the-non-regular-radial-stratum-in-the-material-sector-massless-in-motion.html). The physics reading of the sheet.
