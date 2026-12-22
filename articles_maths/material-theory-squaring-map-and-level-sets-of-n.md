# __The Squaring Map and the Level Sets of $N$ in the Material Sector__

## Introduction

The squaring map $X\mapsto X^2$ sends the material slice into the informational slice, and the quaternionic norm $N$ is multiplicative, so the image and the level sets can be computed exactly. This article gives the square of a material element, the image cone in $\mathbb{B}_\Psi$, the fibres, the differential and the singular set of the squaring map, the level sets of $N$ (the two-sheeted hyperboloids, the cone and the one-sheeted hyperboloid), and the pair $(H,N)$ as the two invariants of a material element.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the biquaternion quadratic map and its Julia sets | [The Biquaternion Quadratic Map and Its Julia Sets](the-biquaternion-quadratic-map-and-its-julia-sets.html) |
| the zero divisors and the singular Julia sets | [The Zero Divisors and the Singular Julia Sets](the-zero-divisors-and-the-singular-julia-sets.html) |
| the four forms and their inertias | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the strata of regularity and radiality | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |

## The Square of a Material Element

For $X=ip_0e_t+\vec p\in\mathbb{B}_\Phi$, with $p_0\in\mathbb{R}$ and $\vec p\in\mathbb{R}^3$,
$$
X^2=-(p_0^2+|\vec p|^2)e_t+2ip_0\vec p .
$$
The scalar part is real and non-positive, $-\mathrm{H}(X)$, and the vector part is purely imaginary, $2ip_0\vec p$. Hence
$$
X^2\in\mathbb{B}_\Psi,
$$
with informational coordinates $t=-(p_0^2+|\vec p|^2)\le0$ and $\vec s=2p_0\vec p$. The identity
$$
N(X^2)=N(X)^2
$$
is multiplicativity of $N$; in coordinates it reads
$$
\bigl(p_0^2+|\vec p|^2\bigr)^2-4p_0^2|\vec p|^2=\bigl(p_0^2-|\vec p|^2\bigr)^2 .
$$
In particular the scalar part of $X^2$ vanishes only at $X=0$, and $X^2=0$ only at $X=0$.

## The Image in the Informational Sector

Write a point of $\mathbb{B}_\Psi$ as $S=-ae_t+i\vec b$ with $a\in\mathbb{R}$ and $\vec b\in\mathbb{R}^3$. It is a square of a material element exactly when there are $p_0,\vec p$ with
$$
a=p_0^2+|\vec p|^2,\qquad \vec b=2p_0\vec p .
$$
The first equation forces $a\ge0$, and then $a^2-|\vec b|^2=(p_0^2-|\vec p|^2)^2\ge0$. Conversely, if $a>0$ and $|\vec b|\le a$, the numbers $p_0^2$ and $|\vec p|^2$ are the two roots of
$$
z^2-az+\tfrac14|\vec b|^2=0,
$$
which are real and non-negative, and $\vec b=2p_0\vec p$ fixes the directions. Hence the image of the squaring map is the closed cone
$$
\mathbb{B}_\Phi^2=\{S=-ae_t+i\vec b\in\mathbb{B}_\Psi:a\ge0,\ |\vec b|\le a\}=\{S\in\mathbb{B}_\Psi:t\le0,\ N(S)\ge0\},
$$
of real dimension four, with boundary the half-cone $\{t\le0,\ N(S)=0\}$ through the apex.

## The Fibres

For $S=-ae_t+i\vec b$ in the image:

- If $\vec b\neq0$: then $p_0\neq0$, and $p_0^2$ is a non-negative root of $4z^2-4az+|\vec b|^2=0$; each root gives the two signs of $p_0$ with $\vec p=\vec b/(2p_0)$. For $|\vec b|<a$ there are two distinct positive roots and the fibre has four points; for $|\vec b|=a$ the two roots coincide and the fibre has two points.
- If $\vec b=0$: the equation $p_0\vec p=0$ gives either $p_0=0$, $|\vec p|^2=a$, which is the sphere of radius $\sqrt a$ in $B_1=\mathbb{R}^3$, or $\vec p=0$, $p_0^2=a$, which gives the two points $\pm\sqrt a\,ie_t$. So the fibre over $-ae_t$ ($a>0$) is a two-sphere together with two points.
- If $a=0$: the fibre of $0$ is $\{0\}$.

The fibres are the level sets of the pair $(H,N)$ together with the direction data, and the branching along the boundary cone and along the scalar line is where the strata of article 4 meet.

## The Differential and the Singular Set

At $X\in\mathbb{B}_\Phi$ the differential of the squaring map is
$$
d(X^2)_X(Y)=XY+YX,\qquad Y\in\mathbb{B}_\Phi .
$$
In the real coordinates $(p_0,p_x,p_y,p_z)$ its determinant is
$$
\det d(X^2)_X=-16\,N(X)\,p_0^2 .
$$
Hence the critical set is
$$
\operatorname{Crit}(X^2)=\mathcal{N}_\Phi\cup\mathfrak{k},\qquad \mathfrak{k}=\{X=ip_0e_t+\vec p:p_0=0\}=\mathbb{R}^3,
$$
the union of the null cone and the vector carrier $\mathfrak{k}$. Off this set the squaring map is a local diffeomorphism onto its image; on the carrier the differential drops rank because the derivative of $2ip_0\vec p$ in the $\vec p$-directions vanishes at $p_0=0$; on the cone it drops rank because the two roots of the quadratic above coincide.

## The Level Sets of $N$

The quadratic $N(X)=-p_0^2+|\vec p|^2$ has the following level sets in $\mathbb{B}_\Phi$:

| level | equation | geometry |
|---|---|---|
| $N=-m^2$, $m>0$ | $p_0^2-\lvert\vec p\rvert^2=m^2$ | two-sheeted hyperboloid, $p_0=\pm\sqrt{m^2+\lvert\vec p\rvert^2}$ |
| $N=0$ | $p_0^2=\lvert\vec p\rvert^2$ | the double cone $\mathcal{N}_\Phi\cup\{0\}$ |
| $N=s^2$, $s>0$ | $\lvert\vec p\rvert^2-p_0^2=s^2$ | one-sheeted hyperboloid, $\lvert\vec p\rvert=\sqrt{s^2+p_0^2}$ |

The level sets of $H$ are the three-spheres $p_0^2+|\vec p|^2=r^2$ in $\mathbb{R}^4$, centred at the origin. The pair $(H,N)$ is recovered from the coordinates by $H=p_0^2+|\vec p|^2$ and $N=-p_0^2+|\vec p|^2$; conversely
$$
p_0^2=\frac{H-N}{2},\qquad |\vec p|^2=\frac{H+N}{2},
$$
so on the regular radial stratum with $p_0\neq0$ the level sets of $(H,N)$ are two copies of the two-sphere of fixed $|\vec p|$, one for each sign of $p_0$; the map $(p_0,\vec p)\mapsto(H,N,\vec n,\operatorname{sgn}p_0)$, with $\vec n=\vec p/|\vec p|$, is a diffeomorphism from each half $p_0>0$ and $p_0<0$ of the regular radial stratum onto its image, and $p_0=0$ is a single two-sphere over $H=N>0$.

## Limits

The article treats the squaring map and the level sets as algebraic objects of the material slice. It does not iterate the map (the quadratic-map dynamics belongs to the Julia-set articles cited above), it does not use the physical reading of the hyperboloids, and it does not use a state or an entropy. The statement that the image of the squaring map is a cone in $\mathbb{B}_\Psi$ is a statement about the two slices; it is not a claim about a positive cone in $\mathbb{B}_\Phi$, of which there is none.

## Summary

For $X=ip_0e_t+\vec p$, $X^2=-(p_0^2+|\vec p|^2)e_t+2ip_0\vec p$ lies in $\mathbb{B}_\Psi$, and $N(X^2)=N(X)^2$. The image of the squaring map is the cone $\{S\in\mathbb{B}_\Psi:t\le0,\ N(S)\ge0\}$. The differential has determinant $-16N(X)p_0^2$, so the critical set is the null cone together with the vector carrier. The level sets of $N$ are the two-sheeted hyperboloids ($N<0$), the double cone ($N=0$) and the one-sheeted hyperboloid ($N>0$), and $H,N$ recover $p_0^2$ and $|\vec p|^2$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $X=ip_0e_t+\vec p$ | material element |
| $S=X^2=-ae_t+i\vec b$ | its square in $\mathbb{B}_\Psi$ |
| $\mathfrak{k}$ | the vector carrier $\{p_0=0\}=\mathbb{R}^3$ |
| $\mathcal{N}_\Phi$ | the null cone $\{N=0\}\setminus\{0\}$ |
| $(H,N)$ | the two invariants $p_0^2+\lvert\vec p\rvert^2$ and $-p_0^2+\lvert\vec p\rvert^2$ |

## Further Reading

- [The Biquaternion Quadratic Map and Its Julia Sets](the-biquaternion-quadratic-map-and-its-julia-sets.html). The quadratic map on the algebra.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). The norm and its level sets.
- [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html). The forms and the identities $H\pm N$.
- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The carrier $\mathfrak{k}$ and the cone.
