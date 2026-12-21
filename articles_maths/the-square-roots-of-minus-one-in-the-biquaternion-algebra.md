# __The Square Roots of Minus One in the Biquaternion Algebra__

## Introduction

This article computes the square roots of the central value $-1$ in the biquaternion algebra: the elements $\tilde{Ζ}$ with $\tilde{Ζ}^2=-e_t$. The value $-1$ is the complex scalar $qe_t$ with $q=-1$, so this is one of the special fibres of the scalar line treated in *The Square Roots of a Nonzero Complex Scalar*.

The computation parallels that of *The Square Roots of One in the Biquaternion Algebra*, with two differences of sign. First, the scalar equation gives $\mathsf Z_t^2=-1$, so the scalar roots are $\pm i$ rather than $\pm1$. Second, the pure equation requires $(\vec{\mathsf Z},\vec{\mathsf Z})=1$ rather than $-1$. In real coordinates this says that the real part of the vector is longer than its imaginary part by one unit, while the two parts remain orthogonal. The vanishing of the imaginary part gives the real unit vectors; the remaining case is a four-real-parameter family. We also record the bijection with the roots of $+1$ given by multiplication by the central imaginary $i$.

The reduction is that of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*. The value $q=0$ is *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

## The Equation for Minus One

Write a candidate root as

$$
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z},\qquad
\vec{\mathsf Z}=\mathsf Z_x\vec e_x+\mathsf Z_y\vec e_y+\mathsf Z_z\vec e_z,
$$

with complex coefficients. Its square is

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t
+2\mathsf Z_t\vec{\mathsf Z},
$$

where $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$. Equating this to $-e_t$ gives

$$
2\mathsf Z_t\vec{\mathsf Z}=0,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=-1.
$$

Over $\mathbb{C}$, the vector equation holds exactly when $\mathsf Z_t=0$ or $\vec{\mathsf Z}=0$. Thus a root is either a complex scalar or a pure element.

## The Scalar Roots

If $\vec{\mathsf Z}=0$, the root is scalar, $\tilde{Ζ}=\mathsf Z_te_t$, and the scalar equation is

$$
\mathsf Z_t^2=-1.
$$

The two solutions are $\mathsf Z_t=\pm i$, giving the central scalars

$$
\tilde{Ζ}=+i,\qquad \tilde{Ζ}=-i.
$$

These are the only scalar roots of $-1$, and the only roots with non-zero scalar part.

## The Pure Equation

If $\mathsf Z_t=0$, the root is pure, $\tilde{Ζ}=\vec{\mathsf Z}$, and the scalar equation becomes

$$
-(\vec{\mathsf Z},\vec{\mathsf Z})=-1,
\quad\text{that is}\quad
(\vec{\mathsf Z},\vec{\mathsf Z})=1.
$$

Write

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

Equating this to $1$ gives the pair of real equations

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,
\qquad
(\vec\zeta,\vec\zeta')=0.
$$

The second says that the two real vectors are orthogonal; the first says that the square of the real part exceeds the square of the imaginary part by $1$. We split according to whether $\vec\zeta'$ vanishes.

## The Real-Vector Roots

If $\vec\zeta'=0$, then $\vec{\mathsf Z}=\vec\zeta$ is real. The first equation becomes

$$
(\vec\zeta,\vec\zeta)=1,
$$

so the pure root is a real unit vector. Since $\vec u^2=-(\vec u,\vec u)e_t=-e_t$ for real $\vec u$, such an element squares to $-e_t$. The roots in this case are

$$
\tilde{Ζ}=\pm\vec u,
\qquad \vec u\in\mathbb{R}^3,\quad (\vec u,\vec u)=1.
$$

They form a two-real-parameter family, the unit sphere in the real vector space.

## The Non-Hermitian Roots

If $\vec\zeta'\neq0$, the equations remain

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,
\qquad
(\vec\zeta,\vec\zeta')=0.
$$

The first forces $\vec\zeta\neq0$ automatically, because $(\vec\zeta,\vec\zeta)=1+(\vec\zeta',\vec\zeta')>0$. Thus both real vectors are non-zero and orthogonal, and the real one is longer. Six real coordinates subject to two real equations give a four-real-parameter family. Its elements are

$$
\tilde{Ζ}=\vec\zeta+i\vec\zeta',
\qquad
\vec\zeta'\neq0,\quad
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,\quad
(\vec\zeta,\vec\zeta')=0.
$$

They are not fixed by the involution ${}^{*}$: the star of $\vec\zeta+i\vec\zeta'$ is $-\vec\zeta+i\vec\zeta'$, which differs from it because $\vec\zeta\neq0$. These are therefore called the non-Hermitian roots of $-1$.

The three pure cases together solve $(\vec{\mathsf Z},\vec{\mathsf Z})=1$. Conversely, every pure element satisfying that complex equation is one of them: writing it in real coordinates shows that the condition is exactly the pair of real equations, and separating the cases $\vec\zeta'=0$ and $\vec\zeta'\neq0$ is exhaustive.

## Verification and Count

For the central roots, $(\pm i)^2=-1$. For a real unit vector $\vec u$, $(\pm\vec u)^2=\vec u^2=-e_t$. For a non-Hermitian root, expand:

$$
(\vec\zeta+i\vec\zeta')^2
=\vec\zeta^2-(\vec\zeta')^2
+i(\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta).
$$

The mixed term is $-2(\vec\zeta,\vec\zeta')e_t$, which vanishes by orthogonality, and the remaining scalar part is

$$
-\bigl((\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')\bigr)e_t=-e_t.
$$

Hence every displayed element is a square root of $-1$. The reduction shows that the scalar and pure cases exhaust the roots, and within the pure case the split by $\vec\zeta'$ is exhaustive.

| Family | Form | Real parameters |
|---|---|---|
| Central | $\tilde{Ζ}=\pm i$ | none, two points |
| Real-vector | $\tilde{Ζ}=\pm\vec u$, with $\vec u$ real and $(\vec u,\vec u)=1$ | two |
| Non-Hermitian | $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$, with $\vec\zeta'\neq0$ and the two real equations | four |

## The Bijection with the Roots of One

Multiplication by the central imaginary $i$ takes roots of $+1$ to roots of $-1$. Indeed, if $\tilde{Ζ}^2=e_t$, then

$$
(i\tilde{Ζ})^2=i^2\tilde{Ζ}^2=-\tilde{Ζ}^2=-e_t,
$$

because $i$ is central and $i^2=-1$. The inverse map is multiplication by $-i$ (equivalently by $i$ up to sign), so multiplication by $i$ is a bijection.

It maps the three families of roots of $+1$ to the three families above:

- the trivial roots $\pm e_t$ go to the central roots $\pm i$;
- the purely imaginary roots $\pm i\vec u$ go to the real-vector roots $\mp\vec u$;
- the non-Hermitian roots $\vec\zeta+i\vec\zeta'$ go to $-\vec\zeta'+i\vec\zeta$.

This mechanism uses a central scalar of square $-1$ which can be moved through a product without conjugation. In a sesquilinear product, where the second slot is conjugated, multiplication by a scalar does not commute with the product in the same way, so the argument does not transfer unchanged.

## A Worked Example

A central root is $\tilde{Ζ}=i$, since $i^2=-1$. A real-vector root is $\tilde{Ζ}=\vec e_x$, since $\vec e_x^2=-e_t$ and $(\vec e_x,\vec e_x)=1$.

A genuine complex root is

$$
\tilde{Ζ}=\sqrt2\,\vec e_x+i\vec e_y.
$$

Here $\vec\zeta=\sqrt2\,\vec e_x$ and $\vec\zeta'=\vec e_y$; the vectors are orthogonal and

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=2-1=1.
$$

Hence

$$
\tilde{Ζ}^2=-1\,e_t=-e_t.
$$

Unlike the roots of $+1$, the non-trivial roots of $-1$ are not carried to idempotents by the halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$: if $\tilde{Ζ}^2=-e_t$, then

$$
\bigl(\tfrac12(e_t+\tilde{Ζ})\bigr)^2
=\tfrac14(e_t+2\tilde{Ζ}-e_t)
=\tfrac12\tilde{Ζ},
$$

which is not $\tfrac12(e_t+\tilde{Ζ})$. The halving map is specific to the roots of $+1$.

## Summary

The roots of $-1$ in $\mathbb{B}$ are the following three families:

- the two central scalars $\pm i$;
- the real-vector roots $\pm\vec u$, where $\vec u$ is real and $(\vec u,\vec u)=1$, a two-real-parameter family;
- the non-Hermitian roots $\vec\zeta+i\vec\zeta'$, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$, $\vec\zeta'\neq0$, $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1$ and $(\vec\zeta,\vec\zeta')=0$, a four-real-parameter family.

All non-scalar roots are pure. Multiplication by the central imaginary $i$ is a bijection from the roots of $+1$ onto the roots of $-1$, and it sends the three families of $+1$ to the three families above.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | The quaternion basis, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | The central scalar imaginary, $i^2=-1$ |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A root of $-1$, $\tilde{Ζ}^2=-e_t$ |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | Its vector part, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$ |
| $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$ | Complex vector square |
| $\mathsf M_2(\tilde Q)$ | The $2\times2$ matrix model |

## Further Reading

- [The Square Roots of One in the Biquaternion Algebra](the-square-roots-of-one-in-the-biquaternion-algebra.html), for the roots of $+e_t$ and the halving map.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the roots of $0$ and the nilpotent cone.
- [The Idempotents of the Biquaternion Algebra](the-idempotents-of-the-biquaternion-algebra.html), for the idempotents.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the general scalar-line fibre of which $q=-1$ is one value.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- S. J. Sangwine, "Biquaternion (complexified quaternion) roots of $-1$", *Advances in Applied Clifford Algebras* **16** (2006) 63–68, for the central case.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic properties of the biquaternions.
