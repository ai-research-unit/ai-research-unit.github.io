# __The Non-Regular Radial Stratum in the Informational Sector: Scaled Idempotent Elements__

## Introduction

The non-regular radial stratum of the informational sector is the punctured Hermitian cone:

$$
\Sigma_{01}\cap\mathbb{B}_{\Psi}
=\left\{q_t e_t+i\vec q'\ :\ q_t^2=\lvert\vec q'\rvert^2,\ \vec q'\neq0\right\}
=\{q_t(e_t+i\vec n):\ q_t\in\mathbb R^\times,\ \vec n\in S^2\}.
$$

It is the set on which the regularity predicate $N=q_t^2-\lvert\vec q'\rvert^2$ vanishes and the radiality predicate $B^2=-\lvert\vec q'\rvert^2$ does not: a cone of real dimension $3$ with two sheets $q_t>0$ and $q_t<0$, each homeomorphic to $\mathbb R_{>0}\times S^2$. The norm vanishes on the cone, $N=0$, so the cell is signless; the sign that separates the two sheets is the sign of $q_t$. The spectrum is $\{2q_t,0\}$: one root is zero and the element has rank one. The element is a scaled idempotent, $\tilde Q=2q_t\tilde\Pi_{\mathrm{id},+}(\vec n)$ with $\tilde\Pi_{\mathrm{id},+}(\vec n)=\frac12(e_t+i\vec n)$, and the shape lies in the sector. The sheet $q_t>0$ is the boundary of the positive cone minus the origin, and its trace-one section $q_t=\tfrac12$ is the sphere of pure states, the boundary and the extreme points of the state ball.

This article defines the cell, proves its sheet structure and its normal form, classifies the idempotents of the sector, computes the spectrum and the potency, states the absent sign, determines the boundary, the congruence action, the squaring map, the passage by $J$ and the limits. It is the mathematics introduction to the physics article [The Non-Regular Radial Stratum in the Informational Sector: Pure States](../articles_physics/the-non-regular-radial-stratum-in-the-informational-sector-pure-states.html). The informational lead is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), the sector article is [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), and the stratum over the whole algebra is [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html) |
| the potency assignment and the rescaling scalar | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the idempotents of the algebra | [The Two Idempotents of a Root of One](the-two-idempotents-of-a-root-of-one.html) |
| the states and the positive cone | [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) |
| the sector and its forms | [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$; the Hermitian conjugation is ${}^{*}$. The informational sector is $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$, with $N=q_t^2-\lvert\vec q'\rvert^2$ and $B^2=-\lvert\vec q'\rvert^2$; the physics series writes the coordinates $h_t,\vec h$. The stratum is $\Sigma_{01}=\{N=0,\ B^2\neq0\}$.

**Proposition (the cell is the punctured cone).** On $\mathbb B_\Psi$, $N=0$ with $B^2\neq0$ is the cone $q_t^2=\lvert\vec q'\rvert^2$ with the origin removed; it has real dimension $3$, and the two sheets $\{q_t=\lvert\vec q'\rvert\}$ and $\{q_t=-\lvert\vec q'\rvert\}$ are its two connected components.

*Proof.* $N=0$ is $q_t^2=\lvert\vec q'\rvert^2$; the origin is the only point with $\vec q'=0$, where $B^2=0$. On the cone $q_t=\pm\lvert\vec q'\rvert$ with $\vec q'\neq0$, giving the two displayed sheets; each is homeomorphic to $\mathbb R_{>0}\times S^2$ through $(q_t,\vec q')\mapsto(\lvert\vec q'\rvert,\vec q'/\lvert\vec q'\rvert)$. The sheets meet only at the removed origin, so the cell has dimension $3$.

## The Spectrum, the Potency and the Idempotents

**Proposition (roots).** For $\tilde Q=q_te_t+i\vec q'$ on the cell the characteristic polynomial is

$$
p_{\tilde Q}(\zeta)=\zeta\left(\zeta-2q_t\right),
$$

with the roots $\eta_+=2q_t$ and $\eta_-=0$. The roots are distinct, the product is $N=0$, and the element has rank one.

*Proof.* The roots are $q_t\pm\lvert\vec q'\rvert=q_t\pm q_t$, that is $2q_t$ and $0$; they are distinct because $q_t\neq0$. The zero root is simple, so the kernel is one-dimensional and the matrix has rank one.

**Theorem (normal form: scaled idempotent).** Every element of the cell is written, with $\vec n=\vec q'/q_t\in S^2$,

$$
\tilde Q=2q_t\,\tilde\Pi_{\mathrm{id},+}(\vec n),\qquad
\tilde\Pi_{\mathrm{id},+}(\vec n)=\tfrac12(e_t+i\vec n),
$$

and $\tilde\Pi_{\mathrm{id},+}(\vec n)$ is a rank-one Hermitian idempotent in the sector with $\tilde\Pi_{\mathrm{id},+}\notin\{0,e_t\}$. The element is a scaled idempotent with coefficient $\alpha=2Q_t=2q_t$ and rescaling scalar $\alpha^{-1}=1/(2q_t)$.

*Proof.* $\tilde\Pi_{\mathrm{id},+}(\vec n)^2=\frac14(e_t+2i\vec n+(i\vec n)^2)=\frac14(e_t+2i\vec n+e_t)=\tilde\Pi_{\mathrm{id},+}(\vec n)$ since $(i\vec n)^2=e_t$; it is Hermitian since $(i\vec n)^*=i\vec n$; its scalar part is $\frac12$. And $2q_t\cdot\frac12(e_t+i\vec n)=q_te_t+i q_t\vec n=\tilde Q$ with $\vec q'=q_t\vec n$. The coefficient is $\alpha=2Q_t$ by [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html).

**Theorem (the idempotents of the sector).** The idempotents of $\mathbb B_\Psi$ are exactly

$$
0,\qquad e_t,\qquad \tilde\Pi_{\mathrm{id},\pm}(\vec n)=\tfrac12(e_t\pm i\vec n)\quad(\vec n\in S^2).
$$

The non-trivial idempotents are the rank-one Hermitian projectors $\tilde\Pi_{\mathrm{id},\pm}(\vec n)$; the cell $\Sigma_{01}\cap\mathbb B_\Psi$ is the union of their non-zero real multiples.

*Proof.* Write $\tilde Q=q_te_t+i\vec q'$ and $\tilde Q^2-\tilde Q=0$: the two equations are $q_t^2+\lvert\vec q'\rvert^2=q_t$ and $2q_t\vec q'=\vec q'$. From the second, either $\vec q'=0$, and then $q_t^2=q_t$ gives $q_t=0$ or $1$, or $q_t=\frac12$, and then $\lvert\vec q'\rvert^2=\frac14$ gives $\vec q'=\frac12\vec n$ with $\vec n\in S^2$, that is $\tilde Q=\frac12(e_t+i\vec n)=\tilde\Pi_{\mathrm{id},+}(\vec n)$; the sign of $\vec n$ covers $\tilde\Pi_{\mathrm{id},-}$. The idempotents $0$ and $e_t$ have no $\vec q'\neq0$ and so are off the cell; the cell is carried by the rank-one projectors, each with the real coefficient $2q_t\neq0$.

**Remark (the sector and the shapes).** The identities $\tilde\Pi_{\mathrm{id},+}(\vec n)^*=\tilde\Pi_{\mathrm{id},+}(\vec n)$ and the list above show that the shapes of the informational scaled idempotents lie in $\mathbb B_\Psi$ and the cell is their real multiple: here the shape and the element are in the same sector, in contrast with the material sector, where no non-zero idempotent exists and the shapes lie in $\mathbb B_\Psi$.

## The Sign: Signless

**Theorem (the absent sign).** On the cell $N=0$ identically, so the cell is signless: it is neither positive regular nor negative regular. The cell is the boundary of the two sign regions of the sector; the sheet $q_t>0$ is the boundary of the positive cone $C$ minus the origin, and the sheet $q_t<0$ is the boundary of the negative cone $-C=\{q_t\le-\lvert\vec q'\rvert\}$ minus the origin. The sign that separates the two sheets is the sign of $q_t$, and it is not a sign of the norm.

*Proof.* $N$ vanishes on $\{q_t^2=\lvert\vec q'\rvert^2\}$. Every point of the cone is a limit of $N>0$ and of $N<0$ points. The positive cone $C=\{q_t\ge\lvert\vec q'\rvert\}$ has boundary $\{q_t=\lvert\vec q'\rvert\}\cup\{0\}$; the negative cone $\{q_t\le-\lvert\vec q'\rvert\}$ has boundary $\{q_t=-\lvert\vec q'\rvert\}\cup\{0\}$.

**Remark (the trace-one section of the cell).** The hyperplane $\{2\,\mathrm{Sc}=1\}=\{q_t=\tfrac12\}$ cuts the sheet $q_t>0$ in the set

$$
\left\{\tfrac12(e_t+i\vec n):\ \vec n\in S^2\right\},
$$

which is the sphere of pure states: the boundary of the state ball. On this section the coefficient is $2q_t=1$, so the element on the section is the rank-one Hermitian idempotent itself. The sheet $q_t<0$ does not meet the trace-one hyperplane, and the coefficient of every state on the pure sphere is $1$.

*Proof.* $q_t=\frac12$ on the sheet $q_t>0$ leaves $\vec q'=\frac12\vec n$; the state set is the ball $\{\lvert\vec q'\rvert\le\frac12\}$ and its boundary is the sphere; the coefficient $2q_t$ is $1$ there. On the negative sheet $q_t<0$ while the trace-one hyperplane requires $q_t=\frac12>0$.

## Boundary and Closure

**Proposition.** In $\mathbb B_\Psi$ the cell has empty interior in the sector, its closure is the closed cone, and its boundary is the whole closed cone:

$$
\partial\left(\Sigma_{01}\cap\mathbb B_\Psi\right)
=\overline{\Sigma_{01}\cap\mathbb B_\Psi}
=\Sigma_{01}\cap\mathbb B_\Psi\cup\{0\}=\{N=0\}.
$$

The origin is the only point of the boundary that is not in the cell; it is the common limit of both sheets.

*Proof.* The cell has dimension $3$ in the four-dimensional sector, so it has empty interior; $\{N=0\}$ is closed and contains the cell, so it contains the closure; no point with $N\neq0$ is in the closure; the origin is a limit of the cell.

**Remark (the two boundaries of a ball).** The boundary of the cell is the closed cone, which is the union of the two sheets and the origin. Within the trace-one section the boundary of the cell is the sphere of pure states; the origin is not in the trace-one section, and the state ball meets the cone only on its boundary sphere.

## The Congruence Group on the Cell

**Proposition (the cone is preserved).** For every $\tilde Q\in\mathbb B$, $N(\mathrm{Sd}_{\tilde Q}X)=\lvert N(\tilde Q)\rvert^2N(X)$; hence the congruence with invertible $\tilde Q$ carries the punctured cone $\{N=0\}$ onto itself and preserves the sector. The cell is preserved.

*Proof.* The norm identity; $\mathrm{Sd}_{\tilde Q}$ is bijective for $\tilde Q$ invertible, so non-zero elements stay non-zero.

**Theorem (the action on the cell).** Let $\tilde Q\in\mathbb B^\times$ and $X=2q_t\tilde\Pi_{\mathrm{id},+}(\vec n)$ on the cell. Then

$$
\mathrm{Sd}_{\tilde Q}(X)=2q_t\,\tilde Q\tilde\Pi_{\mathrm{id},+}(\vec n)\tilde Q^*
=2q_t\,c\,\tilde\Pi_{\mathrm{id},+}(\vec n')
$$

with $c>0$ and $\vec n'\in S^2$. Each sheet is preserved; the group acts transitively on each sheet; the orbits on the cell are the two sheets, and the orbit invariant is the sheet, that is the sign of $q_t$.

*Proof.* On a rank-one projector $\tilde\Pi=vv^*$ with unit $v$, $\tilde Q\tilde\Pi\tilde Q^*=(\tilde Qv)(\tilde Qv)^*=c\,v'v'^*$ with $c=\lvert\tilde Qv\rvert^2>0$ and $v'$ a unit vector; the product is a rank-one Hermitian projector $\tilde\Pi_{\mathrm{id},+}(\vec n')$ for a direction $\vec n'$. The positive factor $c$ leaves the sign of $q_t$ unchanged. The unitary subgroup acts as $\mathrm{SO}(3)$ on $S^2$, transitively; the dilations $\mathrm{Sd}_{\lambda e_t}$ multiply $X$ by $\lambda^2$, $\lambda>0$, and move the coefficient through all positive values; hence each sheet is one orbit.

**Remark (the positive cone).** On the sheet $q_t>0$ the cell is the boundary of the positive cone; on the trace-one section it is the sphere of pure states, and the unitary group acts on it transitively (rotations of the sphere). The invariance of the sheet is the statement that a congruence maps pure states to pure states and positive-sheet cone elements to positive-sheet cone elements.

## Squaring and the Passage to the Material Sector

**Proposition (the square).** For $\tilde Q=q_t(e_t+i\vec n)$ on the cell,

$$
\tilde Q^2=2q_t^2\left(e_t+i\vec n\right),
$$

which is on the sheet $q_t>0$ of the informational cone with coefficient $2q_t^2$ and the same direction $\vec n$. The map is two-to-one from the two sheets onto the positive sheet: the two points $q_t(e_t+i\vec n)$ and $-q_t(e_t+i\vec n)$ have the same square, and the map $q_t\mapsto2q_t^2$ is two-to-one on $\mathbb R^\times$.

*Proof.* $\tilde Q^2=(q_t^2+\lvert\vec q'\rvert^2)e_t+2iq_t\vec q'=2q_t^2e_t+2iq_t^2\vec n=2q_t^2(e_t+i\vec n)$, using $\vec q'=q_t\vec n$ and $\lvert\vec q'\rvert^2=q_t^2$.

**Proposition (the exchange).** The central $i$ sends the cell to the material null cone: $J(q_t(e_t+i\vec n))=iq_te_t-q_t\vec n$, with material coordinates $(q'_t,\vec q)=(q_t,-q_t\vec n)$. It preserves the sign of the coefficient $\pm$ and reverses the direction: the sheet $q_t>0$ goes to the material sheet $q'_t>0$ with direction $-\vec n$, and the sheet $q_t<0$ to the material sheet $q'_t<0$ with direction $-\vec n$. It satisfies $N\mapsto-N$ and $B^2\mapsto-B^2$.

*Proof.* The coordinate action; $\lvert\vec q\rvert=\lvert q_t\rvert$ gives the cone; the direction of the material vector is $\vec q/q'_t=-q_t\vec n/q_t=-\vec n$.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$ the stratum $\Sigma_{01}$ is the complex cone over the smooth conic with vertex the central line; the article [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html) proves its descriptions, geometry, parametrisation and products and lists the real slices. This article is its restriction to the Hermitian sector: a double cone of real dimension $3$ with two sheets, on which the shape is an idempotent of the same sector.

**The other sector.** In the material sector the cell is the same punctured double cone in the imaginary coordinates, signless; there the idempotent shapes lie in $\mathbb B_\Psi$ and the material elements are their imaginary multiples. The exchange $J$ swaps the two cells, preserves the sheet sign in the coordinate, and reverses the direction.

## Limits

The article is algebra and geometry on the real form $\mathbb B_\Psi$. It uses the state vocabulary of the informational lead — state, pure, mixed, maximally mixed, Bloch vector — and defines none of it beyond citing the lead. It does not name an energy, a mass, a momentum, a frequency, a time or a dynamics. The reading of the positive sheet as the pure states is the reading of the lead and of the physics article.

## Summary

The informational cell $\Sigma_{01}\cap\mathbb B_\Psi=\{q_t(e_t+i\vec n):q_t\neq0,\ \vec n\in S^2\}$ is the punctured Hermitian cone: real dimension $3$, two sheets, signless.

- $N=0$ throughout; the sheet $q_t>0$ is the boundary of the positive cone minus the origin, the sheet $q_t<0$ the boundary of the negative cone; the sign of $q_t$ splits the sheets and is not a sign of $N$.
- The characteristic polynomial is $\zeta(\zeta-2q_t)$; the element has rank one, and it is a scaled idempotent, $\tilde Q=2q_t\tilde\Pi_{\mathrm{id},+}(\vec n)$, with coefficient $2q_t$ and rescaling scalar $1/(2q_t)$. The idempotents of the sector are $0$, $e_t$ and the rank-one projectors $\tilde\Pi_{\mathrm{id},\pm}(\vec n)$.
- On the trace-one hyperplane the positive sheet is the sphere of pure states, the boundary of the state ball, where the coefficient is $1$; the negative sheet meets no state.
- The boundary is the whole closed cone; the congruence group preserves the cell and each sheet and acts transitively on each sheet; squaring gives $2q_t^2(e_t+i\vec n)$ on the positive sheet, two-to-one; $J$ sends the cell to the material null cone preserving the sheet sign and reversing the direction.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Psi$ | informational sector $\{q_te_t+i\vec q'\}$ |
| $\tilde Q=q_t(e_t+i\vec n)$ | an element of the cell; physics writes $h_t$ for $q_t$ |
| $N$ | $q_t^2-\lvert\vec q'\rvert^2$; zero on the cell |
| $B^2$ | $-\lvert\vec q'\rvert^2$ |
| $\tilde\Pi_{\mathrm{id},+}(\vec n)$ | $\frac12(e_t+i\vec n)$, rank-one Hermitian idempotent |
| $\eta_+,\eta_-$ | $2q_t,\ 0$ |
| $\alpha^{-1}$ | $1/(2q_t)$, the rescaling scalar |
| $2\,\mathrm{Sc}$ | $2q_t$; the trace-one hyperplane is $q_t=\tfrac12$ |
| $C$ | positive cone $\{q_t\ge\lvert\vec q'\rvert\}$ |
| $J=L_{ie_t}$ | $X\mapsto iX$; $N\mapsto-N$, $B^2\mapsto-B^2$ |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The informational lead: the states, the positive cone and the strata of the state space.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The sector article.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html). The same stratum over the whole algebra.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html). The two predicates and the partition.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The four potency classes and the rescaling scalar.
- [The Two Idempotents of a Root of One](the-two-idempotents-of-a-root-of-one.html). The idempotents of the algebra.
- [The Non-Regular Radial Stratum in the Informational Sector: Pure States](../articles_physics/the-non-regular-radial-stratum-in-the-informational-sector-pure-states.html). The physics reading of the positive sheet and the trace-one sphere.
