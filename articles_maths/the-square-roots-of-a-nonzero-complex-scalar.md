# __The Square Roots of a Nonzero Complex Scalar__

## Introduction

This article computes the square roots of a non-zero complex scalar of the biquaternion algebra. The scalars here are the elements $qe_t$ with $q\in\mathbb{C}$ and $q\neq0$; they form the scalar line $\vec Q=0$. The scalar line is the exceptional locus of the fibre classification: the non-scalar reduction of the general fibre article divides by the vector part of the radicand, and that division is impossible here.

The equation to solve is $\tilde{Ζ}^2=qe_t$. After writing a root in scalar and vector parts, the vector equation takes the form $2\mathsf Z_t\vec{\mathsf Z}=0$. Over the field $\mathbb{C}$ this factors the problem into two disjoint cases: either the vector part of the root is zero, or the scalar part is zero. The first case gives the two scalar square roots of $q$. The second gives a pure root whose vector square equals $-q$; that condition is one complex equation in six real coordinates, hence a four-real-parameter family. We then check that this family is non-empty and note that its elements lie in a different stratum from the scalar roots.

The general scalar-line fibre is assembled in *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the special values $q=+1$, $q=-1$ and $q=0$ have their own articles.

## The Scalar Line Equation

Let the radicand be

$$
\tilde Q=qe_t,\qquad q\in\mathbb{C}^{\times},
$$

and write a root as

$$
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}.
$$

The square formula gives

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Comparing scalar and vector parts with $qe_t$ gives

$$
2\mathsf Z_t\vec{\mathsf Z}=0,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=q.
$$

Because $\mathbb{C}$ is a field, the vector equation holds exactly when $\mathsf Z_t=0$ or $\vec{\mathsf Z}=0$. These two cases are disjoint and exhaustive.

## The Scalar Roots

In the first case $\vec{\mathsf Z}=0$, so $\tilde{Ζ}=\mathsf Z_te_t$ is again scalar. The scalar equation becomes

$$
\mathsf Z_t^2=q.
$$

Since $q\neq0$, this has the two distinct solutions $\mathsf Z_t=\pm\sqrt q$, and the corresponding roots are

$$
\tilde{Ζ}=\pm\sqrt q\,e_t.
$$

They lie on the scalar line. Both satisfy $N=(q)\neq0$ and $B^2=0$, so they belong to the scalar part $\Sigma_{10}\cap\{\vec Q=0\}$ of the regular non-radial stratum.

## The Pure Roots

In the second case $\mathsf Z_t=0$ and the root is pure: $\tilde{Ζ}=\vec{\mathsf Z}$. The scalar equation becomes

$$
-(\vec{\mathsf Z},\vec{\mathsf Z})=q,
\quad\text{or}\quad
(\vec{\mathsf Z},\vec{\mathsf Z})=-q.
$$

This is one complex equation in three complex unknown coordinates $\mathsf Z_x,\mathsf Z_y,\mathsf Z_z$. To count its real dimension, write

$$
\vec{\mathsf Z}=\vec\zeta+i\vec\zeta',
\qquad \vec\zeta,\vec\zeta'\in\mathbb{R}^3.
$$

Then

$$
(\vec{\mathsf Z},\vec{\mathsf Z})
=(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')
+2i(\vec\zeta,\vec\zeta').
$$

Separating real and imaginary parts turns $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$ into

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-\operatorname{Re}q,
\qquad
(\vec\zeta,\vec\zeta')=-\tfrac12\operatorname{Im}q.
$$

These are two real equations in six real unknowns, so the pure roots form a four-real-parameter family. The family is non-empty for every $q\neq0$: taking $\vec{\mathsf Z}=\sqrt{-q}\,\vec e_x$ gives

$$
(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2=(-q\ \text{up to sign})=-q.
$$

Here $\sqrt{-q}$ denotes either square root of $-q$; both choices work.

The pure roots have

$$
N(\tilde{Ζ})=B^2(\tilde{Ζ})=(\vec{\mathsf Z},\vec{\mathsf Z})=-q\neq0,
$$

so they are regular and radial, and they are non-scalar because their vector part is non-zero. They lie in $\Sigma_{11}$. Thus the fibre over the scalar $qe_t$ mixes the strata $\Sigma_{10}\cap\{\vec Q=0\}$ and $\Sigma_{11}$.

## The Scalar Line Is Exceptional

The scalar line differs from the non-scalar strata in three ways.

First, the non-scalar reduction fails. In that reduction the vector equation is divided by $\vec Q$ to obtain $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. Here $\vec Q=0$, and the vector equation instead factorises into the scalar and pure cases.

Second, a non-zero scalar has a positive-dimensional fibre. The scalar roots are two points, but the pure roots form a four-real-parameter family. Every non-scalar fibre is finite.

Third, the fibre leaves the stratum of the radicand. The radicand $qe_t$ lies in $\Sigma_{10}\cap\{\vec Q=0\}$, but the pure roots lie in $\Sigma_{11}$, and the scalar roots stay in $\Sigma_{10}\cap\{\vec Q=0\}$. This is the only locus in the classification where a root does not remain in the stratum of its square.

The special values are treated separately: $q=+1$ in *The Square Roots of One in the Biquaternion Algebra*, $q=-1$ in *The Square Roots of Minus One in the Biquaternion Algebra*, and $q=0$ in *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*. At $q=0$ the scalar roots collapse to $0$, and the pure equation becomes the null-cone equation $(\vec{\mathsf Z},\vec{\mathsf Z})=0$.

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

The pure family is determined by $(\vec{\mathsf Z},\vec{\mathsf Z})=1-i$, that is

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,
\qquad
(\vec\zeta,\vec\zeta')=\tfrac12.
$$

**A real scalar.** Let $\tilde Q=2e_t$. The scalar roots are $\pm\sqrt2\,e_t$, and the pure family satisfies $(\vec{\mathsf Z},\vec{\mathsf Z})=-2$. It contains, for instance, $\vec{\mathsf Z}=\sqrt2\,\vec e_x$, since

$$
(\sqrt2\,\vec e_x)^2=-2e_t.
$$

Thus both the scalar and the pure pieces square to $2e_t$.

## Summary

For $q\in\mathbb{C}^{\times}$, the square roots of $qe_t$ are

$$
S^{-1}(qe_t)=\{\pm\sqrt q\,e_t\}\ \cup\ \{\vec{\mathsf Z}:(\vec{\mathsf Z},\vec{\mathsf Z})=-q\}.
$$

- The scalar roots are two points in $\Sigma_{10}\cap\{\vec Q=0\}$.
- The pure roots form a four-real-parameter family in $\Sigma_{11}$; the family is non-empty for every $q\neq0$.
- The scalar line is the only locus where the roots of an element do not stay in its stratum, and the only locus where a fibre is positive-dimensional.
- At $q=0$ the description degenerates to the origin and the pure null cone, which together are the whole square-zero cone $\Sigma_{00}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=qe_t$ | Non-zero complex scalar radicand |
| $q\in\mathbb{C}^{\times}$ | The scalar coefficient |
| $\pm\sqrt q\,e_t$ | The two scalar square roots |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | A pure square root, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$ |
| $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$ | The complex square of the vector part |
| $\Sigma_{10}\cap\{\vec Q=0\}$ | The scalar part of the regular non-radial stratum |
| $\Sigma_{11}$ | The regular radial stratum |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the scalar-line table and the comparison with the non-scalar fibres.
- [The Square Roots of One in the Biquaternion Algebra](the-square-roots-of-one-in-the-biquaternion-algebra.html), for $q=+1$.
- [The Square Roots of Minus One in the Biquaternion Algebra](the-square-roots-of-minus-one-in-the-biquaternion-algebra.html), for $q=-1$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for $q=0$.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its discriminant.
