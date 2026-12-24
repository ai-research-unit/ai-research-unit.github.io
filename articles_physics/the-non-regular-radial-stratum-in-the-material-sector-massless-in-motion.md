# __The Non-Regular Radial Stratum in the Material Sector: Massless in Motion__

----> <a href="../articles_physics_simplified/the-non-regular-radial-stratum-in-the-material-sector-massless-in-motion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The cell $\Sigma_{01}$ on the material slice is defined by $N=0$ and $B^{2}\neq0$. Since $N=-p_0^{2}+\lvert\vec p\rvert^{2}$ and $B^{2}=\lvert\vec p\rvert^{2}$, the two conditions are

$$
p_0^{2}=\lvert\vec p\rvert^{2},\qquad \vec p\neq0.
$$

So the cell is the light cone with its apex removed:

$$
\Sigma_{01}\cap\mathbb{B}_{\Phi}
=\left\{i p_0e_t+\vec p\ :\ \vec p\neq0,\ p_0^{2}=\lvert\vec p\rvert^{2}\right\}.
$$

It has real dimension three: one parameter for the energy and two for the direction. Equivalently, with a real unit vector $\vec n$ and $p_0\neq0$,

$$
\tilde P_{\Phi}=i p_0\left(e_t-i\vec n\right),\qquad \lvert\vec n\rvert=1.
$$

The spectrum is $\{2ip_0,0\}$, and the element is $\tilde P_{\Phi}=2ip_0\,\tilde Q_{\mathrm{id}}$ with

$$
\tilde Q_{\mathrm{id}}=\tfrac12\left(e_t-i\vec n\right).
$$

The idempotent is Hermitian and lies in the informational sector, not in the material one. The material element is a scaled copy of it with imaginary scale $2ip_0$. This is the material face of the scaled-idempotent stratum.

**The physical name is the light ray.** A null four-momentum has $E=\lvert\vec p\rvert$; its data are the energy and the direction. A *ray* usually means the fixed direction with variable energy, which is one-dimensional inside this three-dimensional cell. The cell itself is the whole light cone minus the apex, and the name *light ray* is a reading of its one-dimensional subfamily.

**The massless regime.** On this cell $m^{2}=-N=0$. It is the only cell of the slice with zero mass. It has no rest frame: $p_0^{2}=\lvert\vec p\rvert^{2}$ and $B^{2}\neq0$ exclude $\vec p=0$, and no boost can carry a null momentum to the rest line because $N=0$ is preserved and the rest line has $N=-p_0^{2}<0$. *Massless regime* names this cell; it is not a name of any other cell.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the scaled-idempotent stratum on the material sector: the punctured material null cone, both sheets, the rank-one idempotents of the other sector | [The Non-Regular Radial Stratum in the Material Sector: Scaled Idempotent Elements](../articles_maths/the-non-regular-radial-stratum-in-the-material-sector-scaled-idempotent-elements.html) |
| the scaled-idempotent stratum: the cone, the idempotent and the scaling | [The Non-Regular Radial Stratum: Scaled Idempotent Elements](../articles_maths/the-non-regular-radial-stratum-scaled-idempotent-elements.html) |
| the definition of the two predicates and the four strata | [Introduction to the Four Strata of Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the restriction to the material slice and the dimension count | [The Two Indefinite Slices, Dimensions, Mass and Purity](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the idempotents and the Hermitian projectors | [Introduction to the Four Strata of Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the four-momentum chart and the null cone | [Four-Vectors and the Interval](four-vectors-and-the-interval.html) |

## The Cone and Its Coordinates

The two conditions are one real equation and one inequality. The equation $N=0$ is the light cone $\lvert\vec p\rvert=\lvert p_0\rvert$; the inequality $B^{2}\neq0$ removes the apex $\vec p=0$ together with $p_0=0$. The apex belongs to $\Sigma_{00}$, not to this cell.

The remaining parameters are $p_0\in\mathbb{R}^{\times}$ and the direction $\vec n\in S^{2}$. The cell has two connected components, $p_0>0$ and $p_0<0$, exchanged by the sign of the four-momentum. The future light cone is the component $p_0>0$, of real dimension three.

**A check.** One hundred random null momenta with non-zero momentum all had $N=0$ to machine precision and $B^{2}>0$. Nullness is one real equation on the material slice, not two, because $N$ is real on the slice.

## The Spectrum and the Idempotent

With $p_0^{2}=\lvert\vec p\rvert^{2}$ the characteristic polynomial has discriminant $-4\lvert\vec p\rvert^{2}$ and roots

$$
\eta_{\pm}=i\left(p_0\pm\lvert\vec p\rvert\right)=\{2ip_0,0\}.
$$

One eigenvalue vanishes and the other is twice the scalar part. The spectral projection onto the non-zero eigenvalue is

$$
\tilde Q_{\mathrm{id}}=\frac{\tilde P_{\Phi}}{2ip_0}
=\tfrac12\left(e_t-i\vec n\right),
$$

which is Hermitian and satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$. It lies in $\mathbb{B}_{\Psi}$, the informational sector. The material element is $2ip_0\tilde Q_{\mathrm{id}}$: the coefficient is imaginary and the idempotent is informational. The same idempotent is a pure state; here it is the shape attached to a lightlike momentum, not a state of the material slice.

## The Null Momentum and the Null Field

A null four-momentum is not a null field. The electromagnetic field $\tilde F=i\vec E-\vec B$ is a pure element of the complex algebra, and its nullness is $I_1+2iI_2=0$, which requires $\vec E^{2}=\vec B^{2}$ and $\vec E\cdot\vec B=0$. That is the nilpotent stratum $\Sigma_{00}$, of real dimension four, and the material slice meets it only at the origin. The light cone $\Sigma_{01}$ is the stratum of null momenta; the null field is a different cell. The two are connected by the algebra, not identified.

## The Sum of Two Null Momenta

Two future-directed null momenta sum to a massive momentum unless they are parallel:

$$
N(\tilde P_1+\tilde P_2)=-2E_1E_2\left(1-\cos\theta\right),
\qquad
m^{2}=2E_1E_2\left(1-\cos\theta\right).
$$

The result was checked over one hundred random pairs to $7.1\times10^{-15}$. Parallel rays sum to a null element on the same cell, equal-energy antiparallel rays sum to a scalar multiple of $e_t$, and every other pair sums to a point of $\Sigma_{11}$. The cell is not closed under addition, and its sums populate the open stratum.

## The Interpretations

### I.15.p — The Massless Regime Is This Cell Only

On $\Sigma_{01}$ the norm vanishes, so $m^{2}=-N=0$. No other cell has zero mass: $\Sigma_{11}$ has $N\neq0$, the rest line has $N=-p_0^{2}\neq0$, and the apex is not a momentum. The phrase *massless regime* is a reading of this cell, not the name of a stratum.

### I.15.q — A Null Momentum Is Energy and Direction

The cell has three real coordinates: the energy $p_0$ and the unit direction $\vec n$. The energy sets the scale, the direction sets the ray. The apex is excluded because it has no direction, and the cell is the light cone minus its apex.

### I.15.r — The Projector of a Light Ray Is Hermitian and Informational

The shape attached to a null momentum is $\tilde Q_{\mathrm{id}}=\tfrac12(e_t-i\vec n)$, a Hermitian idempotent in $\mathbb{B}_{\Psi}$. The material element is its scaled copy with imaginary scale $2ip_0$. The purity of the projector is an informational property; the momentum is material.

### I.15.s — A Light Ray Is One Line Inside the Cell

A fixed direction with variable energy is a one-dimensional subfamily of the three-dimensional cell. The name *light ray* reads that subfamily; the cell itself also contains every direction and both energy signs. The word *ray* does not name the whole dimension-three set.

## The Limits

The cell is not a radiation field: a null four-momentum is a momentum, and a null electromagnetic field lies in the nilpotent stratum at the origin of the material slice. The cell does not supply a frequency or a particle count; $p_0$ is a parameter. The future and past components are exchanged by the sign of $p_0$ and the cell does not select one.

## Summary

- $\Sigma_{01}\cap\mathbb{B}_{\Phi}=\{i p_0e_t+\vec p:\vec p\neq0,\ p_0^{2}=\lvert\vec p\rvert^{2}\}$, the light cone minus its apex, real dimension $3$.
- With $p_0\neq0$ and $\lvert\vec n\rvert=1$, the element is $i p_0(e_t-i\vec n)$; the spectrum is $\{2ip_0,0\}$.
- The idempotent $\tfrac12(e_t-i\vec n)$ is Hermitian and informational; the material element is a scaled copy with imaginary scale.
- The massless regime is this cell only: $m^{2}=-N=0$, and no boost reaches the rest line.
- A light ray is a one-dimensional subfamily of the three-dimensional cell.
- The sum of two null momenta is massive unless they are parallel.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{01}$ | the cell $N=0$, $B^{2}\neq0$ |
| $\vec n$ | a real unit vector, the direction |
| $p_0$ | the energy parameter, non-zero |
| $\tilde Q_{\mathrm{id}}=\tfrac12(e_t-i\vec n)$ | the Hermitian idempotent attached to the momentum |
| $\eta_{\pm}=\{2ip_0,0\}$ | the two eigenvalues |

## Further Reading

[Introduction to the Four Strata of Regularity and Radiality in the Material Sector](introduction-to-the-regular-and-radial-strata-in-the-material-sector.html) introduces the cell. [The Regular Radial Stratum in the Material Sector: Mass in Motion](the-regular-radial-stratum-in-the-material-sector-mass-in-motion.html) reads the neighbouring cell off the cone; [the apex](the-non-regular-non-radial-stratum-in-the-material-sector-the-vacuum.html) reads the origin. [The Non-Regular Radial Stratum in the Informational Sector: Pure States](the-non-regular-radial-stratum-in-the-informational-sector-pure-states.html) reads the same idempotents as states.
