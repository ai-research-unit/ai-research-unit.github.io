# __The Non-Regular Non-Radial Stratum in the Informational Sector: Nilpotent Elements__

## Introduction

The non-regular non-radial stratum of the informational sector is the origin alone:

$$
\Sigma_{00}\cap\mathbb{B}_{\Psi}=\{0\}.
$$

The two predicates are $N=q_t^2-\lvert\vec q'\rvert^2$ and $B^2=-\lvert\vec q'\rvert^2$ on $\mathbb{B}_{\Psi}=\{q_te_t+i\vec q'\}$, and their simultaneous vanishing forces $\vec q'=0$ and then $q_t=0$: the real vector part carries no complex-isotropic direction. The cell has dimension $0$, it is connected, it is signless ($N=0$), and its unique element is nilpotent with the double spectrum $\{0,0\}$, trace zero and every non-zero scalar as a rescaling scalar. The origin is the apex of the positive cone and is not a state: the state set is the trace-one section, which the origin does not meet. Over the whole algebra the stratum is the complex quadric cone $\{Q_t=0,\ Q_x^2+Q_y^2+Q_z^2=0\}$, an irreducible cone of complex dimension $2$ with a two-sphere of isotropic lines, and the informational sector meets it at its apex only.

This article defines the cell, proves that it is the singleton $\{0\}$, records the stratum over the whole algebra, computes the potency, the trace and the rescaling scalar, states the absent sign and the trace-one section, and gives the boundary, the congruence action, the squaring map, the passage by $J$ and the limits. It is the mathematics introduction to the physics article [The Non-Regular Non-Radial Stratum in the Informational Sector: The Zero Element](../articles_physics/the-non-regular-non-radial-stratum-in-the-informational-sector-the-zero-element.html). The informational lead is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), the sector article is [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), and the stratum over the whole algebra is [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html) |
| the potency assignment and the rescaling scalar | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the states, the trace and the purity | [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) |
| the sector and the positive cone | [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) |
| the non-regular elements and the zero divisors | [Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$; the Hermitian conjugation is ${}^{*}$. The informational sector is $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$, with $N=q_t^2-\lvert\vec q'\rvert^2$ and $B^2=-\lvert\vec q'\rvert^2$; the physics series writes the coordinates $h_t,\vec h$. The stratum is $\Sigma_{00}=\{N=0,\ B^2=0\}$.

**Theorem (the cell is the origin).** On $\mathbb B_\Psi$, $N=0$ and $B^2=0$ together hold at $0$ only:

$$
\Sigma_{00}\cap\mathbb B_\Psi=\{0\}.
$$

*Proof.* $B^2=-\lvert\vec q'\rvert^2=0$ with $\vec q'$ real forces $\vec q'=0$; then $N=q_t^2=0$ forces $q_t=0$. Conversely $0$ satisfies both equations.

**Corollary (dimension and sign).** The cell has dimension $0$ and one element; it is signless; it is the common apex of the other three cells of the sector.

*Proof.* A point has dimension $0$; $N(0)=0$ gives the absence of sign; the origin is a limit of each of the other three cells by their boundary propositions.

## The Stratum Over the Whole Algebra

**Theorem (the complex quadric cone).** Over $\mathbb B$,

$$
\Sigma_{00}=\{N=0,\ B^2=0\}=\{Q_t e_t+\vec Q:\ Q_t=0,\ Q_x^2+Q_y^2+Q_z^2=0\},
$$

the quadratic cone in $\{Q_t=0\}\cong\mathbb C^3$ with defining polynomial $Q_x^2+Q_y^2+Q_z^2$. It is irreducible, of complex dimension $2$ and real dimension $4$, with singular locus the apex $\{0\}$.

*Proof.* $N=Q_t^2+B^2$ and $B^2=0$ give $Q_t=0$, and conversely. The form $Q_x^2+Q_y^2+Q_z^2$ is non-degenerate of rank $3$ and irreducible in $\mathbb C[Q_x,Q_y,Q_z]$ (a product of two linear forms has rank at most $2$); hence the cone is irreducible. It is a hypersurface in $\mathbb C^3$, of complex dimension $2$ and real dimension $4$; its gradient vanishes at $0$ only.

**Theorem (the isotropic lines).** The complex lines contained in $\Sigma_{00}$ are exactly $\mathbb C(\vec u+i\vec u_\perp)$ with $\vec u,\vec u_\perp$ orthonormal; the set of them is the projectivised conic, a two-sphere; $\mathbb C(\vec e_x+i\vec e_y)$ and $\mathbb C(\vec e_x-i\vec e_y)$ are two members. The informational sector meets every line at $0$ only.

*Proof.* For $\vec v=\vec u+i\vec w$ one has $B^2(\vec v)=\lvert\vec u\rvert^2-\lvert\vec w\rvert^2+2i\,\vec u\cdot\vec w$, which vanishes exactly for $\lvert\vec u\rvert=\lvert\vec w\rvert$ and $\vec u\cdot\vec w=0$; the non-zero solutions are $\vec v=\lvert\vec u\rvert(\hat{\vec u}+i\vec u_\perp)$. The projectivised conic $\{Q_x^2+Q_y^2+Q_z^2=0\}\subset\mathbb P^2$ is isomorphic to $\mathbb{CP}^1$, a two-sphere. A vector of the informational sector has $\vec Q=i\vec q'$ with $\vec q'\in\mathbb R^3$, that is $\vec u=0$ and $\vec w=\vec q'$, which with $\lvert\vec u\rvert=\lvert\vec w\rvert$ forces $0$.

## The Spectrum, the Potency and the Rescaling Scalar

**Proposition (spectrum and trace).** The element $0$ has characteristic polynomial $\zeta^2$, spectrum $\{0,0\}$ and trace $2\,\mathrm{Sc}(0)=0$.

*Proof.* $Q_t=0$ and $N=0$ give $\zeta^2$.

**Theorem (potency: nilpotent).** $0$ is nilpotent ($0^2=0$), is not a multiple of a non-trivial idempotent nor a unipotent element, and every non-zero complex scalar is a rescaling scalar of $0$: $\alpha^{-1}\cdot0=0$ is nilpotent for every $\alpha^{-1}\in\mathbb C^\times$. The coefficient is absent.

*Proof.* $0^2=0$. For $\lambda\neq0$, $\lambda\cdot0=0$ fails $\tilde P^2=\tilde P$ with $\tilde P\notin\{0,e_t\}$ and fails $(u-e_t)^2=0$ at $u=0$. The rescaling scalar is many-valued: at $0$ every non-zero scalar gives the nilpotent shape.

**Remark (the overlap).** $0$ is nilpotent and idempotent at the level of the bare equations; the word *non-trivial* removes it (and $e_t$) from the idempotent shape and it is counted once, in $\Sigma_{00}$.

## The Sign and the Trace-One Section

**Theorem (the absent sign).** On the cell $N=0$; the cell is signless, neither positive regular nor negative regular. The origin is the common apex of the positive definite and negative definite components of the positive regular region and of the negative regular region.

*Proof.* $N(0)=0$; the origin is a limit of all three components.

**Theorem (the trace-one section and the state set).** The hyperplane $\{2\,\mathrm{Sc}=1\}=\{q_t=\tfrac12\}$ does not meet the cell; the origin is not a state. The origin is the apex of the positive cone $C=\{q_t\ge\lvert\vec q'\rvert\}$, which is the unique point at which the positive cone meets the cell. The state set is $\{q_te_t+i\vec q':q_t=\tfrac12,\ \lvert\vec q'\rvert\le\tfrac12\}$, the closed ball, of which $\tfrac12e_t$ is the centre and $\tfrac12(e_t+i\vec n)$ the boundary sphere; the origin is the apex of the cone, not a point of the ball.

*Proof.* $2\,\mathrm{Sc}(0)=0\neq1$; a state has $q_t=\frac12$ and $\lvert\vec q'\rvert\le\frac12$, by [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The positive cone meets $\{q_t=0\}$ only at $0$.

## Boundary and Closure

**Proposition.** The cell is closed in the sector and equals its own boundary:

$$
\partial\left(\Sigma_{00}\cap\mathbb B_\Psi\right)
=\overline{\Sigma_{00}\cap\mathbb B_\Psi}=\{0\}.
$$

Every neighbourhood of $0$ in the sector meets all four cells.

*Proof.* A singleton is closed and has empty interior. The origin is a limit of the other three cells.

## The Congruence Group, Squaring and the Exchange

**Proposition.** For every $\tilde Q\in\mathbb B$,

$$
\mathrm{Sd}_{\tilde Q}(0)=0,\qquad 0^2=0,\qquad J(0)=0 .
$$

The cell is fixed pointwise by the congruence group, by the squaring map and by the central $i$; its orbit is $\{0\}$. It is the only cell of the four common to the two sectors: $\Sigma_{00}\cap\mathbb B_\Phi=\Sigma_{00}\cap\mathbb B_\Psi=\{0\}$.

*Proof.* $\tilde Q\,0\,\tilde Q^*=0$, $0^2=0$, $i\cdot0=0$; the material cell is the same singleton, as proved in [The Non-Regular Non-Radial Stratum in the Material Sector: Nilpotent Elements](the-non-regular-non-radial-stratum-in-the-material-sector-nilpotent-elements.html).

**Remark (the zero-divisor cone).** The zero divisors are the non-zero elements with $N=0$, the cone $\{N=0\}\setminus\{0\}$ of complex dimension $3$; the nilpotent stratum $\Sigma_{00}$ is the subcone $\{N=0,\ B^2=0\}$ of it. The congruence at a non-zero zero divisor drops to rank one; at $0$ the operator is the zero map, and the orbit of $0$ is not a rank-one image but the point itself.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$ the stratum is the nilpotent stratum of [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html): the complex quadric cone of complex dimension $2$, irreducible, with a two-sphere of isotropic lines, and with the many-valued rescaling scalar. This article is its restriction to the Hermitian sector, where the cone is cut by the real form at its apex.

**The other sector.** In the material sector the cell is the same singleton; the material sector's real vector part $\vec q\in\mathbb R^3$ and the informational sector's imaginary vector part $i\vec q'$, $\vec q'\in\mathbb R^3$, both avoid all complex-isotropic lines of the cone. The apex is the single cell of the partition common to the two sectors.

## Limits

The article is algebra on the real form $\mathbb B_\Psi$ and the geometry of the complex stratum it restricts. It does not call $0$ a vacuum, a ground state, a zero energy or a no-state; the words *state*, *pure*, *mixed*, *maximally mixed* belong to the informational lead and the word *vacuum* to the physics article. The origin has trace zero, so it is not a normalised state, and it is the apex of the positive cone, not a point of the state ball.

## Summary

The informational cell $\Sigma_{00}\cap\mathbb B_\Psi=\{0\}$ is the origin alone: dimension $0$, signless, the common apex of the other three cells and the apex of the positive cone, not a state.

- $B^2=-\lvert\vec q'\rvert^2=0$ forces $\vec q'=0$ and then $N=q_t^2=0$ forces $q_t=0$; the cell is $\{0\}$, closed and equal to its own boundary.
- Over $\mathbb B$ the stratum is the complex quadric cone $\{Q_t=0,\ Q_x^2+Q_y^2+Q_z^2=0\}$: irreducible, complex dimension $2$, real dimension $4$, singular only at the apex, with isotropic lines $\mathbb C(\vec u+i\vec u_\perp)$ forming a two-sphere; the informational sector meets it at $0$ only.
- The spectrum is $\{0,0\}$, the trace is $0$, the element is nilpotent, the coefficient is absent and every non-zero scalar is a rescaling scalar.
- The cell is signless, fixed by every congruence and by $J$, equal to its own square, and it is the only cell common to the two sectors; the trace-one hyperplane misses it, so the origin is not a state.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Psi$ | informational sector $\{q_te_t+i\vec q'\}$ |
| $\tilde Q=q_te_t+i\vec q'$ | informational element; physics writes $h_t,\vec h$ |
| $N$ | $q_t^2-\lvert\vec q'\rvert^2$ |
| $B^2$ | $-\lvert\vec q'\rvert^2$ on the sector |
| $\Sigma_{00}$ | $\{N=0,\ B^2=0\}$ over $\mathbb B$; $\{0\}$ in the sector |
| $\mathbb C(\vec u+i\vec u_\perp)$ | an isotropic line of the complex stratum |
| $\alpha^{-1}$ | every non-zero scalar; the rescaling scalar of $0$ |
| $J=L_{ie_t}$ | $X\mapsto iX$, fixing $0$ |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The informational lead: the states, the positive cone and the strata of the state space.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The sector article.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html). The same stratum over the whole algebra.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The nilpotent shape, the overlap at $0$ and the many-valued rescaling scalar.
- [Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html). The zero-divisor cone and its subcone.
- [The Non-Regular Non-Radial Stratum in the Informational Sector: The Zero Element](../articles_physics/the-non-regular-non-radial-stratum-in-the-informational-sector-the-zero-element.html). The physics reading of the origin.
