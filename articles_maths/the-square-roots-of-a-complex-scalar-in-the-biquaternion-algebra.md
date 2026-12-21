# __The Square Roots of a Complex Scalar in the Biquaternion Algebra__

## Introduction

This article computes the square roots of a complex scalar $qe_t$ of the biquaternion algebra. The scalars form the line $\vec Q=0$, and this line is the exceptional locus of the fibre classification: the non-scalar reduction of *The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra* divides by the vector part of the radicand, and that division is impossible here.

The equation $\tilde{Ζ}^2=qe_t$ splits into two disjoint cases: a root is either scalar or pure. The scalar case gives the two square roots of $q$. The pure case gives a four-real-parameter family satisfying $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$. For $q\neq0$ the fibre is therefore positive-dimensional and mixes two strata; at $q=0$ it becomes the whole square-zero cone.

The general scalar-line fibre is *The Square Roots of a Nonzero Complex Scalar*'s subject, and the special values are treated here: $q=-1$ is worked out in full, with its bijection with the roots of $+1$. The value $q=+1$ is *The Square Roots of One and the Idempotents of the Biquaternion Algebra*, and $q=0$ is *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

## The Scalar-Line Equation

Let the radicand be

$$
\tilde Q=qe_t,\qquad q\in\mathbb{C},
$$

and write a candidate root as $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$. The square formula gives

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Equating scalar and vector parts with $qe_t$ gives

$$
2\mathsf Z_t\vec{\mathsf Z}=0,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=q.
$$

Because $\mathbb{C}$ is a field, the vector equation holds exactly when $\mathsf Z_t=0$ or $\vec{\mathsf Z}=0$. These two cases are disjoint and exhaustive: a root is either scalar or pure.

## The Scalar Roots

If $\vec{\mathsf Z}=0$, then $\tilde{Ζ}=\mathsf Z_te_t$ and the scalar equation is $\mathsf Z_t^2=q$.

For $q\neq0$ this has the two distinct solutions $\mathsf Z_t=\pm\sqrt q$, giving the scalar roots

$$
\tilde{Ζ}=\pm\sqrt q\,e_t.
$$

They lie on the scalar line. Both have $N=q^2\neq0$ and $B^2=0$, so they belong to the scalar part $\Sigma_{10}\cap\{\vec Q=0\}$ of the regular non-radial stratum.

For $q=0$ the only scalar root is the origin.

## The Pure Roots

If $\mathsf Z_t=0$, then $\tilde{Ζ}=\vec{\mathsf Z}$ is pure and the scalar equation becomes

$$
-(\vec{\mathsf Z},\vec{\mathsf Z})=q,
\quad\text{or}\quad
(\vec{\mathsf Z},\vec{\mathsf Z})=-q.
$$

This is one complex equation in three complex coordinates. Write

$$
\vec{\mathsf Z}=\vec\zeta+i\vec\zeta',
\qquad \vec\zeta,\vec\zeta'\in\mathbb{R}^3.
$$

Then

$$
(\vec{\mathsf Z},\vec{\mathsf Z})
=(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')
+2i(\vec\zeta,\vec\zeta'),
$$

so the equation is the pair of real equations

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-\operatorname{Re}q,
\qquad
(\vec\zeta,\vec\zeta')=-\tfrac12\operatorname{Im}q.
$$

Two real equations in six real unknowns leave four real parameters. The family is non-empty for every $q\in\mathbb{C}$: taking $\vec{\mathsf Z}=\sqrt{-q}\,\vec e_x$ gives $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$, with either square root of $-q$.

For $q\neq0$ the pure roots have

$$
N(\tilde{Ζ})=B^2(\tilde{Ζ})=(\vec{\mathsf Z},\vec{\mathsf Z})=-q\neq0,
$$

and their vector part is non-zero, so they are non-scalar and lie in $\Sigma_{11}$. They are disjoint from the scalar roots, which have vector part zero.

## The Scalar Line Is Exceptional

The scalar line differs from the non-scalar strata in three ways.

First, the non-scalar reduction fails. That reduction divides by $\vec Q$ to obtain $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$; here $\vec Q=0$, and the vector equation factorises instead.

Second, for $q\neq0$ the fibre is positive-dimensional: two scalar points together with a four-real-parameter pure family. Every non-scalar fibre is finite.

Third, the fibre leaves the stratum of the radicand. The radicand $qe_t$ lies in $\Sigma_{10}\cap\{\vec Q=0\}$, the scalar roots stay there, and the pure roots lie in $\Sigma_{11}$. This is the only locus in the classification where a root does not remain in the stratum of its square.

At $q=0$ the scalar roots collapse to $0$ and the pure equation becomes the null-cone equation $(\vec{\mathsf Z},\vec{\mathsf Z})=0$. The union is the whole square-zero cone $\Sigma_{00}$, treated in *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

## The Case $q=-1$: Roots of Minus One

Let $\tilde{Ζ}^2=-e_t$. The scalar roots are $\pm i$. For the pure roots the equation is

$$
(\vec{\mathsf Z},\vec{\mathsf Z})=1,
$$

or, in real coordinates,

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,
\qquad
(\vec\zeta,\vec\zeta')=0.
$$

The two real vectors are orthogonal, and the real one is longer by one unit. We split according to whether $\vec\zeta'$ vanishes.

### The Real-Vector Roots

If $\vec\zeta'=0$, then $\vec{\mathsf Z}=\vec\zeta$ is a real vector and $(\vec\zeta,\vec\zeta)=1$. Hence the root is a real unit vector,

$$
\tilde{Ζ}=\pm\vec u,\qquad \vec u\in\mathbb{R}^3,\quad (\vec u,\vec u)=1.
$$

Since $\vec u^2=-(\vec u,\vec u)e_t=-e_t$, these are roots. They form a two-real-parameter family, the unit sphere in the real vector space.

### The Non-Hermitian Roots

If $\vec\zeta'\neq0$, the two equations remain. The first forces $\vec\zeta\neq0$, because $(\vec\zeta,\vec\zeta)=1+(\vec\zeta',\vec\zeta')>0$. Six real coordinates subject to two real equations give a four-real-parameter family,

$$
\tilde{Ζ}=\vec\zeta+i\vec\zeta',
\qquad
\vec\zeta'\neq0,\quad
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,\quad
(\vec\zeta,\vec\zeta')=0.
$$

They are not fixed by the involution ${}^{*}$: the star of $\vec\zeta+i\vec\zeta'$ is $-\vec\zeta+i\vec\zeta'$, which differs from it because $\vec\zeta\neq0$. Hence they are called the non-Hermitian roots.

The square of any pure root satisfying $(\vec{\mathsf Z},\vec{\mathsf Z})=1$ is

$$
(\vec\zeta+i\vec\zeta')^2
=\vec\zeta^2-(\vec\zeta')^2
+i(\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta).
$$

The mixed part is $-2(\vec\zeta,\vec\zeta')e_t$, which vanishes by orthogonality, and the scalar part is $-\bigl((\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')\bigr)e_t=-e_t$.

| Family | Form | Real parameters |
|---|---|---|
| Central | $\tilde{Ζ}=\pm i$ | none, two points |
| Real-vector | $\tilde{Ζ}=\pm\vec u$, $\vec u$ real, $(\vec u,\vec u)=1$ | two |
| Non-Hermitian | $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$, $\vec\zeta'\neq0$, two real equations | four |

**Example.** The element $\sqrt2\,\vec e_x+i\vec e_y$ is a root of $-1$: with $\vec\zeta=\sqrt2\,\vec e_x$ and $\vec\zeta'=\vec e_y$, the vectors are orthogonal and $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=2-1=1$.

Unlike the roots of $+1$, the non-trivial roots of $-1$ are not carried to idempotents by the halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$: if $\tilde{Ζ}^2=-e_t$, then $\bigl(\tfrac12(e_t+\tilde{Ζ})\bigr)^2=\tfrac12\tilde{Ζ}$, which is not $\tfrac12(e_t+\tilde{Ζ})$.

## The Bijection with the Roots of One

Multiplication by the central imaginary $i$ takes roots of $+1$ to roots of $-1$. If $\tilde{Ζ}^2=e_t$, then

$$
(i\tilde{Ζ})^2=i^2\tilde{Ζ}^2=-\tilde{Ζ}^2=-e_t,
$$

because $i$ is central and $i^2=-1$. The inverse map is multiplication by $-i$, so multiplication by $i$ is a bijection from the roots of $+1$ onto the roots of $-1$.

It sends the three families of roots of $+1$ to the three families above:

- the trivial roots $\pm e_t$ go to the central roots $\pm i$;
- the purely imaginary roots $\pm i\vec u$ go to the real-vector roots $\mp\vec u$;
- the non-Hermitian roots $\vec\zeta+i\vec\zeta'$ go to $-\vec\zeta'+i\vec\zeta$.

The argument uses a central scalar of square $-1$, which can be moved through a product without conjugation. In a sesquilinear product, where the second slot is conjugated, multiplication by a scalar does not commute with the product in the same way, and the argument does not transfer unchanged.

## Worked Examples

**A complex coefficient.** Let $q=-1+i$, so $\tilde Q=(-1+i)e_t$. The scalar roots are $\pm\sqrt{-1+i}\,e_t$. Since

$$
\sqrt{-1+i}
=\sqrt{\frac{\sqrt2-1}{2}}+i\sqrt{\frac{\sqrt2+1}{2}},
$$

the isolated roots are

$$
\tilde{Ζ}=\pm\left(\sqrt{\frac{\sqrt2-1}{2}}
+i\sqrt{\frac{\sqrt2+1}{2}}\right)e_t.
$$

The pure family satisfies $(\vec{\mathsf Z},\vec{\mathsf Z})=1-i$, that is

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,
\qquad
(\vec\zeta,\vec\zeta')=\tfrac12.
$$

**A real scalar.** Let $\tilde Q=2e_t$. The scalar roots are $\pm\sqrt2\,e_t$, and the pure family satisfies $(\vec{\mathsf Z},\vec{\mathsf Z})=-2$. It contains $\vec{\mathsf Z}=i\sqrt2\,\vec e_x$, since $(\vec{\mathsf Z},\vec{\mathsf Z})=-2$ and $\vec{\mathsf Z}^2=2e_t$. Thus both the scalar and the pure pieces square to $2e_t$.

## Summary

For $q\in\mathbb{C}$, the square roots of $qe_t$ are

$$
S^{-1}(qe_t)=\{\pm\sqrt q\,e_t\}\ \cup\ \{\vec{\mathsf Z}:(\vec{\mathsf Z},\vec{\mathsf Z})=-q\},
$$

with the scalar set read as $\{0\}$ when $q=0$.

- For $q\neq0$ the scalar roots are two points in $\Sigma_{10}\cap\{\vec Q=0\}$.
- The pure roots form a four-real-parameter family in $\Sigma_{11}$; the family is non-empty for every $q$.
- For $q\neq0$ the scalar line is the only locus where a fibre is positive-dimensional and where roots do not stay in the stratum of their square.
- At $q=0$ the fibre is the whole square-zero cone $\Sigma_{00}$, the origin together with the pure null cone.
- For $q=-1$ the roots split into the two central scalars $\pm i$, the real-vector roots $\pm\vec u$ with $(\vec u,\vec u)=1$, and the non-Hermitian roots satisfying $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1$, $(\vec\zeta,\vec\zeta')=0$, $\vec\zeta'\neq0$.
- Multiplication by $i$ is a bijection from the roots of $+1$ onto the roots of $-1$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=qe_t$ | Scalar radicand, $q\in\mathbb{C}$ |
| $\pm\sqrt q\,e_t$ | The two scalar roots for $q\neq0$ |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | A pure root, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$ |
| $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$ | Complex vector square |
| $\Sigma_{10}\cap\{\vec Q=0\}$ | The scalar part of the regular non-radial stratum |
| $\Sigma_{11}$ | The regular radial stratum |
| $S^{-1}(qe_t)$ | The fibre of the squaring map over $qe_t$ |

## Further Reading

- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the scalar-line table and the comparison with the non-scalar fibres.
- [The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra](the-non-scalar-fibres-of-the-squaring-map-in-the-biquaternion-algebra.html), for the fibres where the reduction divides by $\vec Q$.
- [The Square Roots of One and the Idempotents of the Biquaternion Algebra](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the case $q=+1$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the case $q=0$.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its discriminant.
- [The Idempotents of the Biquaternion Algebra](the-idempotents-of-the-biquaternion-algebra.html), for the idempotents and the halving map.
- S. J. Sangwine, "Biquaternion (complexified quaternion) roots of $-1$", *Advances in Applied Clifford Algebras* **16** (2006) 63–68, for the central case.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic properties of the biquaternions.
