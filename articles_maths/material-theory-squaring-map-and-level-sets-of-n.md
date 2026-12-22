# __The Squaring Map and the Level Sets of $N$ in the Material Sector__

## Introduction

The squaring map $\tilde Q\mapsto \tilde Q^2$ sends the material slice into the informational slice, and the quaternionic norm $N$ is multiplicative, so the image and the level sets can be computed exactly. This article gives the square of a material element, the image cone in $\mathbb{B}_\Psi$, the fibres, the differential and the singular set of the squaring map, the level sets of $N$ (the two-sheeted hyperboloids, the cone and the one-sheeted hyperboloid), and the pair $(H,N)$ as the two invariants of a material element.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the biquaternion quadratic map and its Julia sets | [The Biquaternion Quadratic Map and Its Julia Sets](the-biquaternion-quadratic-map-and-its-julia-sets.html) |
| the zero divisors and the singular Julia sets | [The Zero Divisors and the Singular Julia Sets](the-zero-divisors-and-the-singular-julia-sets.html) |
| the four forms and their inertias | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the strata of regularity and radiality | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |

## The Square of a Material Element

For $\tilde Q=iq'_te_t+\vec q\in\mathbb{B}_\Phi$, with $q'_t\in\mathbb{R}$ and $\vec q\in\mathbb{R}^3$,
$$
\tilde Q^2=-(q'_t{}^2+|\vec q|^2)e_t+2iq'_t\vec q .
$$
The scalar part is real and non-positive, $-\mathrm{H}(\tilde Q)$, and the vector part is purely imaginary, $2iq'_t\vec q$. Hence
$$
\tilde Q^2\in\mathbb{B}_\Psi,
$$
with informational coordinates $q_t=-(q'_t{}^2+|\vec q|^2)\le0$ and $\vec q'=2q'_t\vec q$. The identity
$$
N(\tilde Q^2)=N(\tilde Q)^2
$$
is multiplicativity of $N$; in coordinates it reads
$$
\bigl(q'_t{}^2+|\vec q|^2\bigr)^2-4q'_t{}^2|\vec q|^2=\bigl(q'_t{}^2-|\vec q|^2\bigr)^2 .
$$
In particular the scalar part of $\tilde Q^2$ vanishes only at $\tilde Q=0$, and $\tilde Q^2=0$ only at $\tilde Q=0$.

## The Image in the Informational Sector

Write a point of $\mathbb{B}_\Psi$ as $\tilde Q_\Psi=q_te_t+i\vec q'$ with $q_t\in\mathbb{R}$ and $\vec q'\in\mathbb{R}^3$. It is a square of a material element exactly when there are $q'_t,\vec q$ with
$$
-q_t=q'_t{}^2+|\vec q|^2,\qquad \vec q'=2q'_t\vec q .
$$
The first equation forces $q_t\le0$, and then $q_t^2-|\vec q'|^2=(q'_t{}^2-|\vec q|^2)^2\ge0$. Conversely, if $q_t<0$ and $|\vec q'|\le -q_t$, the numbers $q'_t{}^2$ and $|\vec q|^2$ are the two roots of
$$
z^2+q_tz+\tfrac14|\vec q'|^2=0,
$$
which are real and non-negative, and $\vec q'=2q'_t\vec q$ fixes the directions. Hence the image of the squaring map is the closed cone
$$
\mathbb{B}_\Phi^2=\{\tilde Q_\Psi\in\mathbb{B}_\Psi:q_t\le0,\ |\vec q'|\le -q_t\}=\{\tilde Q_\Psi\in\mathbb{B}_\Psi:q_t\le0,\ N(\tilde Q_\Psi)\ge0\},
$$
of real dimension four, with boundary the half-cone $\{q_t\le0,\ N(\tilde Q_\Psi)=0\}$ through the apex.

## The Fibres

For $\tilde Q_\Psi=q_te_t+i\vec q'$ in the image:

- If $\vec q'\neq0$: then $q'_t\neq0$, and $q'_t{}^2$ is a non-negative root of $4z^2+4q_tz+|\vec q'|^2=0$; each root gives the two signs of $q'_t$ with $\vec q=\vec q'/(2q'_t)$. For $|\vec q'|<-q_t$ there are two distinct positive roots and the fibre has four points; for $|\vec q'|=-q_t$ the two roots coincide and the fibre has two points.
- If $\vec q'=0$: the equation $q'_t\vec q=0$ gives either $q'_t=0$, $|\vec q|^2=-q_t$, which is the sphere of radius $\sqrt{-q_t}$ in $B_1=\mathbb{R}^3$, or $\vec q=0$, $q'_t{}^2=-q_t$, which gives the two points $\pm\sqrt{-q_t}\,ie_t$. So the fibre over $q_te_t$ ($q_t<0$) is a two-sphere together with two points.
- If $q_t=0$: the fibre of $0$ is $\{0\}$.

The fibres are the level sets of the pair $(H,N)$ together with the direction data, and the branching along the boundary cone and along the scalar line is where the strata of article 4 meet.

## The Differential and the Singular Set

At $\tilde Q\in\mathbb{B}_\Phi$ the differential of the squaring map is
$$
d(\tilde Q^2)_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1+\tilde Q_1\tilde Q,\qquad \tilde Q_1\in\mathbb{B}_\Phi .
$$
In the real coordinates $(q'_t,q_x,q_y,q_z)$ its determinant is
$$
\det d(\tilde Q^2)_{\tilde Q}=-16\,N(\tilde Q)\,q'_t{}^2 .
$$
Hence the critical set is
$$
\operatorname{Crit}(\tilde Q^2)=\mathcal{N}_\Phi\cup\mathfrak{k},\qquad \mathfrak{k}=\{\tilde Q=iq'_te_t+\vec q:q'_t=0\}=\mathbb{R}^3,
$$
the union of the null cone and the vector carrier $\mathfrak{k}$. Off this set the squaring map is a local diffeomorphism onto its image; on the carrier the differential drops rank because the derivative of $2iq'_t\vec q$ in the $\vec q$-directions vanishes at $q'_t=0$; on the cone it drops rank because the two roots of the quadratic above coincide.

## The Level Sets of $N$

The quadratic $N(\tilde Q)=-q'_t{}^2+|\vec q|^2$ has the following level sets in $\mathbb{B}_\Phi$:

| level | equation | geometry |
|---|---|---|
| $N=-m^2$, $m>0$ | $q'_t{}^2-\lvert\vec q\rvert^2=m^2$ | two-sheeted hyperboloid, $q'_t=\pm\sqrt{m^2+\lvert\vec q\rvert^2}$ |
| $N=0$ | $q'_t{}^2=\lvert\vec q\rvert^2$ | the double cone $\mathcal{N}_\Phi\cup\{0\}$ |
| $N=s^2$, $s>0$ | $\lvert\vec q\rvert^2-q'_t{}^2=s^2$ | one-sheeted hyperboloid, $\lvert\vec q\rvert=\sqrt{s^2+q'_t{}^2}$ |

The level sets of $H$ are the three-spheres $q'_t{}^2+|\vec q|^2=r^2$ in $\mathbb{R}^4$, centred at the origin. The pair $(H,N)$ is recovered from the coordinates by $H=q'_t{}^2+|\vec q|^2$ and $N=-q'_t{}^2+|\vec q|^2$; conversely
$$
q'_t{}^2=\frac{H-N}{2},\qquad |\vec q|^2=\frac{H+N}{2},
$$
so on the regular radial stratum with $q'_t\neq0$ the level sets of $(H,N)$ are two copies of the two-sphere of fixed $|\vec q|$, one for each sign of $q'_t$; the map $(q'_t,\vec q)\mapsto(H,N,\vec n,\operatorname{sgn}q'_t)$, with $\vec n=\vec q/|\vec q|$, is a diffeomorphism from each half $q'_t>0$ and $q'_t<0$ of the regular radial stratum onto its image, and $q'_t=0$ is a single two-sphere over $H=N>0$.

## Limits

The article treats the squaring map and the level sets as algebraic objects of the material slice. It does not iterate the map (the quadratic-map dynamics belongs to the Julia-set articles cited above), it does not use the physical reading of the hyperboloids, and it does not use a state or an entropy. The statement that the image of the squaring map is a cone in $\mathbb{B}_\Psi$ is a statement about the two slices; it is not a claim about a positive cone in $\mathbb{B}_\Phi$, of which there is none.

## Summary

For $\tilde Q=iq'_te_t+\vec q$, $\tilde Q^2=-(q'_t{}^2+|\vec q|^2)e_t+2iq'_t\vec q$ lies in $\mathbb{B}_\Psi$, and $N(\tilde Q^2)=N(\tilde Q)^2$. The image of the squaring map is the cone $\{\tilde Q_\Psi\in\mathbb{B}_\Psi:q_t\le0,\ N(\tilde Q_\Psi)\ge0\}$. The differential has determinant $-16N(\tilde Q)q'_t{}^2$, so the critical set is the null cone together with the vector carrier. The level sets of $N$ are the two-sheeted hyperboloids ($N<0$), the double cone ($N=0$) and the one-sheeted hyperboloid ($N>0$), and $H,N$ recover $q'_t{}^2$ and $|\vec q|^2$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde Q=iq'_te_t+\vec q$ | material element |
| $\tilde Q^2=q_te_t+i\vec q'$ | its square in $\mathbb{B}_\Psi$, with $q_t=-(q'_t{}^2+|\vec q|^2)$ and $\vec q'=2q'_t\vec q$ |
| $\mathfrak{k}$ | the vector carrier $\{q'_t=0\}=\mathbb{R}^3$ |
| $\mathcal{N}_\Phi$ | the null cone $\{N=0\}\setminus\{0\}$ |
| $(H,N)$ | the two invariants $q'_t{}^2+\lvert\vec q\rvert^2$ and $-q'_t{}^2+\lvert\vec q\rvert^2$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Biquaternion Quadratic Map and Its Julia Sets](the-biquaternion-quadratic-map-and-its-julia-sets.html). The quadratic map on the algebra.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). The norm and its level sets.
- [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html). The forms and the identities $H\pm N$.
- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The carrier $\mathfrak{k}$ and the cone.
