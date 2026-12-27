# __The N-Regular Non-Radial Stratum in the Informational Sector: Scaled Unipotent Elements__

## Introduction

The N-regular non-radial stratum of the informational sector is the real scalar line with its origin removed:

$$
\Sigma_{10}\cap\mathbb{B}_{\Psi}
=\left\{q_t e_t+i\vec q'\ :\ \vec q'=0,\ q_t\neq0\right\}
=\{q_te_t:\ q_t\in\mathbb R^\times\}.
$$

It is the set on which the radiality predicate $B^2=-\lvert\vec q'\rvert^2$ vanishes and the N-regularity predicate $N=q_t^2$ does not: a line of real dimension one with two components, the half-lines $q_t>0$ and $q_t<0$. The norm is $N=q_t^2>0$ everywhere on the cell, so the cell is positive N-regular throughout; the sign that separates its two components is the sign of the coordinate $q_t$, not a sign of $N$. The element is central and semisimple with the double eigenvalue $q_t$, and it is scaled unipotent: $q_te_t=q_t\,e_t$, with rescaling scalar $1/q_t$ and shape the identity $e_t$, which is unipotent and lies in this sector. On the trace-one hyperplane $q_t=\tfrac12$ the cell contributes the single point $\tfrac12e_t$, the maximally mixed state, the centre of the state set.

This article defines the cell, proves that it is the line minus its origin, computes the spectrum, potency and inverse, states the absent sign, determines its boundary, the action of the adjoint group on it, the squaring map, the passage by $J$ and the limits. It is the mathematics introduction to the physics article [The N-Regular Non-Radial Stratum in the Informational Sector: The Maximally Mixed State](../articles_physics/the-n-regular-non-radial-stratum-in-the-informational-sector-the-maximally-mixed-state.html). The informational lead is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), the sector article is [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), and the stratum over the whole algebra is [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html) |
| the potency assignment and the rescaling scalar | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the states and the maximally mixed state | [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) |
| the sector and the positive cone | [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$; the Hermitian conjugation is ${}^{*}$. The informational sector is $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$, with $N=q_t^2-\lvert\vec q'\rvert^2$ and $B^2=-\lvert\vec q'\rvert^2$ on it. The physics series writes the coordinates $h_t,\vec h$. The stratum is $\Sigma_{10}=\{N\neq0,\ B^2=0\}$, so

$$
\Sigma_{10}\cap\mathbb B_\Psi=\{q_te_t:q_t\in\mathbb R^\times\}.
$$

**Proposition (the cell is the punctured real line).** On the informational sector $B^2=-\lvert\vec q'\rvert^2$ vanishes only when $\vec q'=0$; the cell is the real scalar line $\mathbb R e_t$ with the origin removed, of real dimension $1$, with the two components $\{q_t>0\}$ and $\{q_t<0\}$.

*Proof.* $B^2=-\lvert\vec q'\rvert^2\le0$ with equality exactly at $\vec q'=0$; then $N=q_t^2\neq0$ is $q_t\neq0$.

## The Spectrum and the Potency

**Proposition (characteristic polynomial).** For $\tilde Q=q_te_t$ the characteristic polynomial is

$$
p_{\tilde Q}(\zeta)=(\zeta-q_t)^2=\zeta^2-2q_t\zeta+q_t^2,
$$

with the double root $\eta_+=\eta_-=q_t$; the discriminant $-4B^2=4\lvert\vec q'\rvert^2$ vanishes identically on the cell. The element is central and semisimple, with the minimal polynomial $\zeta-q_t$.

*Proof.* $Q_t=q_t$, $N=q_t^2$; $(\zeta-q_t)^2$ is the characteristic polynomial, and $\tilde Q-q_te_t=0$ is the linear minimal polynomial.

**Proposition (inverse).** On the cell

$$
\tilde Q^{-1}=\frac{1}{q_t}e_t,
$$

which again lies on the cell, on the same side of the origin.

*Proof.* $q_te_t\cdot q_t{}^{-1}e_t=e_t$; and $\tilde Q^{\natural}=\tilde Q$, $N(\tilde Q)=q_t^2$, so $\tilde Q^{\natural}/N= e_t/q_t$.

**Theorem (potency: scaled unipotent).** Every element of the cell is scaled unipotent, with coefficient $\alpha=Q_t=q_t$ and rescaling scalar $\alpha^{-1}=1/q_t$, and shape the identity $e_t$:

$$
q_te_t=q_t\,e_t,\qquad e_t-e_t=0 .
$$

The shape $e_t$ lies in the informational sector; the element is not nilpotent and is not a multiple of a non-trivial idempotent.

*Proof.* $e_t$ is the identity, so $e_t-e_t=0$ is the unipotent equation of *The Potencies of the Four Strata* and $q_te_t=q_t e_t$ with $\alpha=q_t$. The spectrum $\{q_t,q_t\}$ is neither $\{0,0\}$ nor $\{1,0\}$. It is a non-zero multiple of the idempotent $e_t$ at coefficient $1/q_t$, and the qualifier *non-trivial* of the idempotent shape removes $e_t$ from the scaled idempotent class, where the identity is counted in the scaled unipotent class.

**Remark (no defective face in the sector).** Over $\mathbb B$ the stratum $\Sigma_{10}$ has the scalar line and the defective part with a single Jordan block; on the informational sector $B^2=-\lvert\vec q'\rvert^2$ vanishes only at $\vec q'=0$, so the defective part does not meet the sector and the cell is the scalar line of the complex stratum. The material sector sees the same line, imaginary and negative N-regular; this sector sees it real and positive N-regular.

## The Sign: Positive N-Regular Only

**Theorem (the sign of the cell).** The cell is sign-pure: for every element $N=q_t^2>0$. The cell is entirely **positive N-regular**, and it contains no negative N-regular element. The sign of $q_t$ separates the two half-lines; it is the sign of the coordinate and not the sign of the norm, and the two signs of $q_t$ occur with the same sign of $N$.

*Proof.* $N(q_te_t)=q_t^2>0$ for $q_t\neq0$.

**Remark (the trace-one section).** The hyperplane $\{2\,\mathrm{Sc}=1\}=\{q_t=\tfrac12\}$ meets the cell in the single point $\tfrac12e_t$. This point is the maximally mixed state: its two eigenvalues are equal, both $\tfrac12$, and its vector part vanishes, so its Bloch vector is zero. Its norm is $N(\tfrac12e_t)=\tfrac14$, it lies in the interior of the positive cone, and it is the centre of the state ball $\{\lvert\vec q'\rvert\le\tfrac12\}$ at $q_t=\tfrac12$. The whole cell is the line through that centre; only the point $\tfrac12e_t$ has trace one, and the identity $e_t$ itself has trace $2$ and is not a state.

*Proof.* $2\,\mathrm{Sc}(q_te_t)=2q_t=1$ gives $q_t=\frac12$. The state set on the trace-one hyperplane is the closed ball; $\tfrac12e_t$ is its centre, where $q_t>\lvert\vec q'\rvert$ with $\vec q'=0$.

**Remark (the sign is not a sign at the algebra).** On $\mathbb B$ the value of $N$ on the complex scalar line is $Q_t^2$, which takes every non-zero complex value; the split into positive N-regular and negative N-regular is a property of the real form. The exchange $J$ sends $q_te_t$ to $iq_te_t$, on the material scalar line, where $N=-q_t^2<0$: positive N-regular becomes negative N-regular.

## Boundary and Closure

**Proposition.** In $\mathbb B_\Psi$ the cell has empty interior in the sector, its closure is the real scalar line, and its boundary is the whole line:

$$
\partial\left(\Sigma_{10}\cap\mathbb B_\Psi\right)
=\overline{\Sigma_{10}\cap\mathbb B_\Psi}
=\mathbb R e_t=\Sigma_{10}\cap\mathbb B_\Psi\cup\{0\}.
$$

The origin is the only point of the boundary not in the cell, and it is the common limit of the two half-lines.

*Proof.* The line has dimension $1$ in the four-dimensional sector, so it has empty interior: every neighbourhood of a point of the cell meets points with $\vec q'\neq0$. The line is closed and contains the cell; no point with $\vec q'\neq0$ is a limit of the cell; the origin is a limit of $q_te_t$ as $q_t\to0$.

## The Adjoint Group on the Cell

**Proposition.** For a unitary $U$, $\mathrm{Ad}_U(q_te_t)=Uq_te_tU^*=q_tUU^*=q_te_t$: the unitary group fixes the cell pointwise. For $\tilde Q\in G_1=\{\lvert N(\tilde Q)\rvert=1\}$, the orbit of $q_te_t$ is the level sheet $\{\tilde Q\tilde Q^*q_t\}$: the element $\tilde Q\tilde Q^*$ ranges over the positive definite Hermitian elements of determinant $1$, so the orbit is the positive definite sheet at fixed $N$ and fixed sign of $q_t$. The cell itself is not an orbit.

*Proof.* $UU^*=e_t$ for unitary $U$. For $\tilde Q\in G_1$, $q_t\tilde Q\tilde Q^*$ is Hermitian, has $N=q_t^2\lvert N(\tilde Q)\rvert^2=q_t^2$, and is positive definite when $q_t>0$; conversely every positive definite Hermitian element of determinant $q_t^2$ is $q_t\tilde Q\tilde Q^*$ by its polar decomposition. The cell is intersection of the level set of $N$ with $\vec q'=0$; the congruence moves $\vec q'$ off zero.

## Squaring and the Passage to the Material Sector

**Proposition (the square).** For $\tilde Q=q_te_t$ on the cell,

$$
\tilde Q^2=q_t^2e_t,\qquad N(\tilde Q^2)=q_t^4>0 .
$$

The square is an element of $\Sigma_{10}\cap\mathbb B_\Psi$ on the half-line $q_t>0$, and the map $q_t\mapsto q_t^2$ is two-to-one from the cell onto that half-line, with the preimages $q_t$ and $-q_t$.

*Proof.* $(q_te_t)^2=q_t^2e_t$; the coordinate $q_t^2>0$ and the vector part vanish.

**Proposition (the exchange).** The central $i$ sends the cell to the material scalar line: $J(q_te_t)=iq_te_t$, with material coordinates $(q'_t,\vec q)=(q_t,0)$; it satisfies $N(J\tilde Q)=-N(\tilde Q)$ and $B^2(J\tilde Q)=-B^2(\tilde Q)$, so it sends the positive N-regular line to the negative N-regular material line and preserves the sign of the coordinate $q_t=q'_t$.

*Proof.* $i(q_te_t)=iq_te_t$; $N(iq_te_t)=-q_t^2<0$; $B^2(iq_te_t)=0$.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$, $\Sigma_{10}=\{N\neq0,\ B^2=0\}$ is the scaled-unipotent stratum of [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html): the scalar line and the defective part, with the rescaling scalar single-valued on the line. This article is its restriction to the Hermitian sector: the defective part drops out and the cell is the real scalar line.

**The other sector.** In $\mathbb B_\Phi$ the cell is the imaginary scalar line $\{iq'_te_t\}$, negative N-regular throughout; the exchange $J$ carries the positive N-regular real line to the negative N-regular imaginary line. On the trace-one section the two sectors contribute different points: $\tfrac12e_t$ here, not a material element there.

## Limits

The article is algebra and the positive cone on the real form $\mathbb B_\Psi$. It uses the state vocabulary of the informational lead — state, mixed, maximally mixed, Bloch vector — and defines none of it beyond citing the lead. It does not name an energy, a mass, a momentum, a frequency, a time or a dynamics. The reading of the trace-one point as the maximally mixed state is the reading of the lead and of the physics article; the reading of the line as a rest frame belongs to the material side and not here.

## Summary

The informational cell $\Sigma_{10}\cap\mathbb B_\Psi=\{q_te_t:q_t\neq0\}$ is the punctured real scalar line: dimension $1$, two half-lines, sign-pure positive N-regular.

- $B^2=-\lvert\vec q'\rvert^2$ vanishes only at $\vec q'=0$; the characteristic polynomial is $(\zeta-q_t)^2$ with the double root $q_t$; the element is central and semisimple, with inverse $q_t{}^{-1}e_t$ in the cell.
- The element is scaled unipotent, $q_te_t=q_t e_t$, with coefficient $q_t$ and rescaling scalar $1/q_t$; the shape $e_t$ is in the sector and is removed from the scaled idempotent class by the word *non-trivial*.
- The sign section is an absence: $N=q_t^2>0$ everywhere; the sign of $q_t$ splits the two components and is not the sign of $N$. On the trace-one hyperplane the cell contributes the point $\tfrac12e_t$, the maximally mixed state and the centre of the state ball.
- The boundary is the real scalar line, the origin being the only point not in the cell; the unitary group fixes the cell pointwise and the $G_1$-orbit of a cell element is the positive definite level sheet; squaring gives $q_t^2e_t$ on the half-line $q_t>0$, two-to-one; $J$ sends the cell to the negative N-regular imaginary line of the material sector.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Psi$ | informational sector $\{q_te_t+i\vec q'\}$ |
| $\tilde Q=q_te_t$ | an element of the cell; physics writes $h_t$ for $q_t$ |
| $N$ | $q_t^2$ on the cell |
| $B^2$ | $-\lvert\vec q'\rvert^2$ on the sector; zero on the cell |
| $\eta_+=\eta_-$ | $q_t$ |
| $\alpha^{-1}$ | $1/q_t$, the rescaling scalar; shape $e_t$ |
| $2\,\mathrm{Sc}$ | $2q_t$; the trace-one hyperplane is $q_t=\tfrac12$ |
| $J=L_{ie_t}$ | $X\mapsto iX$; $N\mapsto-N$ |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The informational lead: the states, the positive cone and the strata of the state space.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The sector article.
- [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html). The same stratum over the whole algebra.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html). The two predicates and the partition.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The four potency classes and the rescaling scalar.
- [The N-Regular Non-Radial Stratum in the Informational Sector: The Maximally Mixed State](../articles_physics/the-n-regular-non-radial-stratum-in-the-informational-sector-the-maximally-mixed-state.html). The physics reading of the trace-one point.
