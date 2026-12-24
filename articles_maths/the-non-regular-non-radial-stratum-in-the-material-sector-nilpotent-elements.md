# __The Non-Regular Non-Radial Stratum in the Material Sector: Nilpotent Elements__

## Introduction

The non-regular non-radial stratum of the material sector is the origin alone:

$$
\Sigma_{00}\cap\mathbb{B}_{\Phi}=\{0\}.
$$

The two predicates are $N=-q'_t{}^2+\lvert\vec q\rvert^2$ and $B^2=\lvert\vec q\rvert^2$ on the material sector $\mathbb{B}_{\Phi}=\{iq'_te_t+\vec q\}$, and their simultaneous vanishing forces $\vec q=0$ and then $q'_t=0$: the real vector part carries no complex-isotropic direction. The cell has dimension $0$, it is connected, it is signless ($N=0$), and its unique element is nilpotent with the double spectrum $\{0,0\}$, trace zero and every non-zero scalar as a rescaling scalar. Over the whole algebra the stratum is not a point: it is the complex quadric cone $\{Q_t=0,\ Q_x^2+Q_y^2+Q_z^2=0\}$, an irreducible cone of complex dimension $2$ with a two-sphere's worth of isotropic lines, and the material sector meets it at its apex only.

This article defines the cell, proves that it is the singleton $\{0\}$, describes the stratum over the whole algebra, computes the potency, the trace and the rescaling scalar, states the absent sign, and records the boundary, the congruence action, the squaring map, the passage by $J$ and the limits. It is the mathematics introduction to the physics article [The Non-Regular Non-Radial Stratum in the Material Sector: The Vacuum](../articles_physics/the-non-regular-non-radial-stratum-in-the-material-sector-the-vacuum.html). The sector lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html), the overview of the four cells is [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html), and the stratum over the whole algebra is [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html) |
| the potency assignment and the rescaling scalar | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the non-regular elements and the nilpotent cone | [Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html) |
| the sector and its forms | [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) |
| the null cone and the squeezing of the cone | [The Squaring Map, the Level Sets of $N$ and the Topology of the Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the carrying and the annihilators | [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$. On the material sector $\mathbb B_\Phi=\{iq'_te_t+\vec q\}$ the predicates are $N=-q'_t{}^2+\lvert\vec q\rvert^2$ and $B^2=\lvert\vec q\rvert^2$; the physics series writes the coordinates $p_0,\vec p$. The stratum is $\Sigma_{00}=\{N=0,\ B^2=0\}$.

**Theorem (the cell is the origin).** On $\mathbb B_\Phi$, $N=0$ and $B^2=0$ together hold at $0$ only:

$$
\Sigma_{00}\cap\mathbb B_\Phi=\{0\}.
$$

*Proof.* $B^2=\lvert\vec q\rvert^2=0$ with $\vec q$ real forces $\vec q=0$; then $N=-q'_t{}^2=0$ forces $q'_t=0$. Conversely $0$ satisfies both equations.

**Corollary (the cell has no structure of dimension or sign).** The cell has dimension $0$ and one element. It is signless: $N(0)=0$, so it is neither positive regular nor negative regular. It is the apex of both the material null cone and the material regular radial region, and it is the only point at which the closure of every other cell of the sector is attached.

*Proof.* A point has dimension $0$; $N(0)=0$ gives the absence of sign. The closure of each of the other three cells contains the origin by the boundary propositions of [The Regular Radial Stratum in the Material Sector: Apotent Elements](the-regular-radial-stratum-in-the-material-sector-apotent-elements.html), [The Regular Non-Radial Stratum in the Material Sector: Scaled Unipotent Elements](the-regular-non-radial-stratum-in-the-material-sector-scaled-unipotent-elements.html) and [The Non-Regular Radial Stratum in the Material Sector: Scaled Idempotent Elements](the-non-regular-radial-stratum-in-the-material-sector-scaled-idempotent-elements.html).

## The Stratum Over the Whole Algebra

Over $\mathbb B$ the stratum is not a singleton, and its geometry is the one that the material sector collapses at the apex.

**Theorem (the complex quadric cone).** Over $\mathbb B$,

$$
\Sigma_{00}=\{N=0,\ B^2=0\}=\{Q_t e_t+\vec Q:\ Q_t=0,\ Q_x^2+Q_y^2+Q_z^2=0\}.
$$

It is the quadratic cone in the three-dimensional complex vector space $\{Q_t=0\}\cong\mathbb C^3$ with defining polynomial $Q_x^2+Q_y^2+Q_z^2$; it is irreducible, has complex dimension $2$ and real dimension $4$, and its singular locus is the apex $\{0\}$.

*Proof.* $N=Q_t^2+B^2$ and $B^2=0$ give $Q_t^2=0$, so $Q_t=0$; conversely $Q_t=0$, $B^2=0$ give $N=0$. The polynomial $Q_x^2+Q_y^2+Q_z^2$ is a non-degenerate quadratic form of rank $3$ over $\mathbb C$; it does not factor into two linear forms, since a product of two linear forms has rank at most $2$, so it is irreducible and the affine cone over the conic is irreducible. It is a hypersurface in $\mathbb C^3$, hence of complex dimension $2$ and real dimension $4$. The gradient $2(Q_x,Q_y,Q_z)$ vanishes at $Q=0$ only, and at a point of the cone with $Q\neq0$ the cone is a smooth surface; hence the singular locus is the apex.

**Theorem (the isotropic lines).** The complex lines contained in $\Sigma_{00}$ are exactly

$$
\mathbb C\left(\vec u+i\vec u_\perp\right),
\qquad \vec u\in S^2,\quad \vec u_\perp\in S^2,\quad \vec u\cdot\vec u_\perp=0,
$$

and the set of these lines is a complex conic, hence a two-sphere's worth of lines; two members are $\mathbb C(\vec e_x+i\vec e_y)$ and $\mathbb C(\vec e_x-i\vec e_y)$. The material sector meets every one of these lines at $0$ only, and hence $\Sigma_{00}\cap\mathbb B_\Phi=\{0\}$.

*Proof.* Write a vector of $\{Q_t=0\}\cong\mathbb C^3$ as $\vec v=\vec u+i\vec w$ with $\vec u,\vec w\in\mathbb R^3$. Then $B^2(\vec v)=\lvert\vec u\rvert^2-\lvert\vec w\rvert^2+2i\,\vec u\cdot\vec w$, so $B^2(\vec v)=0$ is $\lvert\vec u\rvert=\lvert\vec w\rvert$ and $\vec u\cdot\vec w=0$; when $\vec v\neq0$ this is $\vec w=\lvert\vec u\rvert\vec u_\perp$ with $\vec u_\perp$ a unit vector perpendicular to $\vec u$, and $\vec v=\lvert\vec u\rvert(\hat{\vec u}+i\vec u_\perp)$ with $\hat{\vec u}=\vec u/\lvert\vec u\rvert$. Multiples of $\vec e_x+i\vec e_y$ and of $\vec e_x-i\vec e_y$ are the cases $\vec u=\vec e_x$, $\vec u_\perp=\pm\vec e_y$. The lines through the origin of the cone are the projectivised conic $\{Q_x^2+Q_y^2+Q_z^2=0\}\subset\mathbb P^2$, which is isomorphic to $\mathbb{CP}^1$, a two-sphere. A real vector $\vec q\in\mathbb R^3$ is a real multiple of $\vec u+i\vec u_\perp$ only if $\vec u_\perp=0$, impossible for $\vec u+i\vec u_\perp\neq0$; hence the complex isotropic line meets the real vector space $\mathbb R^3$ only at $0$, and $\mathbb B_\Phi\cap\{Q_t=0\}=\mathbb R^3$ meets $\Sigma_{00}$ only at $0$.

**Remark (the parametrisation by the direction and the phase).** The line $\mathbb C(\vec u+i\vec u_\perp)$ depends only on the oriented orthonormal pair up to the circle of rotations of the plane it spans; the pair $(\vec u,\vec u_\perp)$ has three real parameters and the circle quotient leaves the two parameters of the sphere of lines. The lines are therefore a two-sphere's worth, while the cone is their union over the complex scalar: the cone is a cone over a two-sphere, and the two-sphere is its link at the apex.

## The Spectrum, the Potency and the Rescaling Scalar

**Proposition (spectrum and trace).** The only element of the cell is $\tilde Q=0$. Its characteristic polynomial is $\zeta^2$, its spectrum is the double zero $\{0,0\}$, and its trace is $2\,\mathrm{Sc}(0)=0$.

*Proof.* $\tilde Q=0$ has $Q_t=0$ and $N=0$, so its characteristic polynomial is $\zeta^2-2Q_t\zeta+N=\zeta^2$.

**Theorem (potency: nilpotent).** The element $0$ is nilpotent: $0^2=0$. It is not a multiple of a non-trivial idempotent nor of a unipotent element: no $\lambda\neq0$ makes $\lambda\cdot0$ idempotent or unipotent. Every non-zero complex scalar is a rescaling scalar of $0$, since $\alpha^{-1}\cdot0=0$ is nilpotent for every $\alpha^{-1}\in\mathbb C^\times$; the coefficient is absent.

*Proof.* $0$ is nilpotent by definition. For $\lambda\neq0$, $\lambda\cdot0=0$ fails both $\tilde P^2=\tilde P$ with $\tilde P\notin\{0,e_t\}$ and $(u-e_t)^2=0$, since $u-e_t=-e_t$ and $e_t^2=e_t\neq0$. The rescaling scalar is many-valued because the equation $\alpha^{-1}\tilde Q=\tilde Q_{\mathrm{nil}}$ holds for the element $0$ at every non-zero scalar, as recorded in [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html).

**Remark (the shape and the idempotent overlap).** $0$ is both nilpotent and idempotent at the level of the bare equations: $0^2=0$ and $0^2=0$. It is excluded from the scaled idempotent class by the word *non-trivial*, which removes $0$ and $e_t$ from the idempotent shape, and it is counted once, in $\Sigma_{00}$.

## The Sign: Signless

**Theorem (the absent sign).** On the cell $N=0$, so the cell is signless: it is neither positive regular nor negative regular. The origin is the common apex of the positive regular component and of the two negative regular sheets of the material sector; no sign is attached to it, and no coordinate sign splits it.

*Proof.* $N=0$ identically on the cell. The origin is a limit of all three components of the regular radial cell (the boundary statement there) and of both sheets of the cone.

**Remark (no sign on the algebra).** On $\mathbb B$ the value of $N$ at the nilpotent stratum is $0$; the stratum is the cone on which both $N$ and $B^2$ vanish, and the observation that $N=Q_t^2+B^2$ vanishes there is the statement that the two forms have their common zero set there. No sign is available at $0$ in either sector.

## Boundary and Closure

**Proposition.** The cell is closed in the sector: it is its own closure and its own boundary,

$$
\partial\left(\Sigma_{00}\cap\mathbb B_\Phi\right)=\overline{\Sigma_{00}\cap\mathbb B_\Phi}=\{0\}.
$$

Every neighbourhood of $0$ in the sector meets all four cells.

*Proof.* A singleton is closed; its interior is empty, so its boundary is itself. The origin is a limit of each of the other three cells by their boundary propositions.

## The Congruence Group on the Cell

**Proposition.** For every $\tilde Q\in\mathbb B$, $\mathrm{Sd}_{\tilde Q}(0)=0$. The cell is a fixed point of every congruence operator, and the group acts on it trivially; the orbit of $0$ is $\{0\}$. Moreover, $0$ is the common value $\mathrm{Sd}_{\tilde Q}(X)$ taken at a non-zero null parameter: the congruence off the zero-divisor cone is invertible, and at a non-zero null parameter $\tilde Q$ the operator $\mathrm{Sd}_{\tilde Q}$ drops to rank one, with the image line $iuu^*$ and the kernel hyperplane $v^*Xv=0$ for $\tilde Q=uv^*$.

*Proof.* $\tilde Q\,0\,\tilde Q^*=0$. The rank drop is recorded in [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html); the image line and the kernel hyperplane of the rank-one congruence are proved there.

**Remark (the zero-divisor cone).** The parameters $\tilde Q$ with $\tilde Q\tilde Q^{\natural}=0$ are the zero divisors of the algebra; they are the nonzero elements of the complex quadric cone $\{Q_t^2+B^2=0\}$, which is a cone of a different kind from $\Sigma_{00}$: the zero-divisor cone is $\{N=0\}$, of complex dimension $3$, and $\Sigma_{00}$ is the subcone $\{N=0,\ B^2=0\}$ of it.

## Squaring and the Passage to the Informational Sector

**Proposition (squaring and the exchange).** The square of $0$ is $0$, and the central $i$ fixes $0$:

$$
\tilde Q^2=0,\qquad \mathrm{Sd}_{\tilde Q}(0)=0,\qquad J(0)=0 .
$$

Hence $0$ is the fixed point of the squaring map and of the exchange, and it is in the closure of the image of every cell under squaring; the material cell and the informational cell are the same singleton, $\Sigma_{00}\cap\mathbb B_\Phi=\Sigma_{00}\cap\mathbb B_\Psi=\{0\}$.

*Proof.* $0^2=0$, $i\cdot0=0$. The informational cell is $\Sigma_{00}\cap\mathbb B_\Psi$; on $\mathbb B_\Psi=\{q_te_t+i\vec q'\}$ one has $B^2=-\lvert\vec q'\rvert^2$, so $B^2=0$ forces $\vec q'=0$ and then $N=q_t^2=0$ forces $q_t=0$.

**Remark (the common apex).** The cell is the only cell of the four common to the two sectors: the material cell is $\{0\}$ and the informational cell is $\{0\}$. For the regular radial, the regular non-radial and the non-regular radial cells, the two sectors have distinct cells exchanged by $J$; at the apex the exchange is the identity.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$, $\Sigma_{00}$ is the nilpotent stratum of [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html): the complex quadric cone $\{Q_t=0,\ B^2=0\}$ of complex dimension $2$ and real dimension $4$, irreducible, singular only at the apex, with a two-sphere of isotropic lines. It is the unique stratum on which the rescaling scalar is many-valued, and the unique on which two shapes overlap at an element.

**The other sector.** In the informational sector $\Sigma_{00}\cap\mathbb B_\Psi=\{0\}$ as well; the imaginary scalar coordinate of the material sector gives the same equation $q_t^2+\lvert\vec q'\rvert^2$ on the Hermitian side with the opposite signs of the squares, and the real vector part again carries no complex-isotropic direction. The stratum is the single common cell of the two sectors.

## Limits

The article is algebra on the real form $\mathbb B_\Phi$ and the geometry of the complex stratum it restricts. It does not call $0$ a vacuum, a vacuum state, a ground state or a zero momentum; the word *vacuum* belongs to the physics article and the words *state*, *mixed*, *pure* belong to the informational series. The zero element has trace zero and is not a normalised state ($2\,\mathrm{Sc}=1$), and it is not an element of the positive cone except as its apex.

## Summary

The material cell $\Sigma_{00}\cap\mathbb B_\Phi=\{0\}$ is the origin alone: dimension $0$, signless, the common apex of the other three cells.

- $B^2=\lvert\vec q\rvert^2=0$ forces $\vec q=0$ and then $N=-q'_t{}^2=0$ forces $q'_t=0$; the cell is the singleton $\{0\}$, closed, equal to its own boundary.
- Over $\mathbb B$ the stratum is the complex quadric cone $\{Q_t=0,\ Q_x^2+Q_y^2+Q_z^2=0\}$: irreducible, complex dimension $2$, real dimension $4$, singular only at the apex, with the isotropic lines $\mathbb C(\vec u+i\vec u_\perp)$ forming a two-sphere; the real vector part meets the cone at $0$ only.
- The spectrum is $\{0,0\}$, the trace is $0$, the element is nilpotent, the coefficient is absent and every non-zero scalar is a rescaling scalar.
- The cell is signless ($N=0$), fixed by every congruence and by $J$, is the square of itself, and is the only cell common to the two sectors.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Phi$ | material sector $\{iq'_te_t+\vec q\}$ |
| $\tilde Q=iq'_te_t+\vec q$ | material element; physics writes $p_0,\vec p$ |
| $N$ | $-q'_t{}^2+\lvert\vec q\rvert^2$ |
| $B^2$ | $\lvert\vec q\rvert^2$ on the sector |
| $\Sigma_{00}$ | $\{N=0,\ B^2=0\}$ over $\mathbb B$; $\{0\}$ in the sector |
| $\mathbb C(\vec u+i\vec u_\perp)$ | an isotropic line of the complex stratum |
| $\alpha^{-1}$ | every non-zero scalar; the rescaling scalar of $0$ |
| $J=L_{ie_t}$ | $X\mapsto iX$, fixing $0$ |

## Further Reading

- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The sector lead.
- [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html). The overview of the four cells.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html). The same stratum over the whole algebra.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The nilpotent shape, the overlap at $0$ and the many-valued rescaling scalar.
- [Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html). The non-regular elements and the nilpotent cone.
- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The zero-divisor cone and the rank-one congruences.
- [The Non-Regular Non-Radial Stratum in the Material Sector: The Vacuum](../articles_physics/the-non-regular-non-radial-stratum-in-the-material-sector-the-vacuum.html). The physics reading of the origin.
