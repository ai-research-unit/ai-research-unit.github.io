# __The Square Roots of One and the Idempotents of the Biquaternion Algebra__

## Introduction

This article computes the square roots of the central value $+1$ in the biquaternion algebra, the elements $\tilde{Ζ}$ with $\tilde{Ζ}^2=e_t$, and relates them to the idempotents through the halving map. The value $+1$ is the complex scalar $qe_t$ with $q=1$, so this is one special fibre of the scalar line treated in *The Square Roots of a Complex Scalar in the Biquaternion Algebra*. It is also the value connected to the idempotents of the biquaternion algebra by $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$.

The method is the scalar–vector split of the square. The vector equation forces a root either to be a complex scalar or to be pure. The scalar case gives the two trivial roots $\pm e_t$. In the pure case the scalar equation becomes a single complex quadratic condition on the vector part. Separating its real and imaginary parts gives two real equations: the real and imaginary parts of the vector must be orthogonal, and the imaginary part must be longer than the real part by exactly one unit. The vanishing of the real part gives the purely imaginary roots, a two-sphere. The non-vanishing real part gives a four-real-parameter family, which can be written in a hyperbolic normal form.

We then verify the roots, record that they are invertible but not closed under multiplication, read them in the $2\times2$ matrix model as reflections, and relate the non-trivial roots to the idempotents of the biquaternion algebra by the halving map. The special value $-1$ is in *The Square Roots of a Complex Scalar in the Biquaternion Algebra*; the value $0$ is in *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

## Setting Up the Equation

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

where $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$. Equating this to $e_t$ gives the pair

$$
2\mathsf Z_t\vec{\mathsf Z}=0,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=1.
$$

Over $\mathbb{C}$, the vector equation holds exactly when $\mathsf Z_t=0$ or $\vec{\mathsf Z}=0$. These two cases are disjoint and exhaustive: either the root is scalar, or it is pure.

## The Trivial Roots

If $\vec{\mathsf Z}=0$, the root is scalar, $\tilde{Ζ}=\mathsf Z_te_t$, and the scalar equation becomes

$$
\mathsf Z_t^2=1.
$$

Hence $\mathsf Z_t=\pm1$, giving the two roots

$$
\tilde{Ζ}=+e_t,\qquad \tilde{Ζ}=-e_t.
$$

They are the only roots of $+1$ in the centre, and the only roots with non-vanishing scalar part. They will be called the trivial roots.

## The Pure Equation

Now suppose $\mathsf Z_t=0$. Then $\tilde{Ζ}=\vec{\mathsf Z}$ is pure and the scalar equation is

$$
-(\vec{\mathsf Z},\vec{\mathsf Z})=1,
\quad\text{that is}\quad
(\vec{\mathsf Z},\vec{\mathsf Z})=-1.
$$

Write the complex vector part as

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

The single complex equation $(\vec{\mathsf Z},\vec{\mathsf Z})=-1$ is therefore the pair of real equations

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-1,
\qquad
(\vec\zeta,\vec\zeta')=0.
$$

The second says that the two real vectors are orthogonal; the first says that the square of the imaginary part exceeds the square of the real part by $1$. We split according to whether $\vec\zeta$ vanishes.

## The Purely Imaginary Roots

If $\vec\zeta=0$, then $\vec{\mathsf Z}=i\vec\zeta'$ with $\vec\zeta'$ real. The first real equation becomes

$$
-(\vec\zeta',\vec\zeta')=-1,
\quad\text{so}\quad
(\vec\zeta',\vec\zeta')=1.
$$

Thus the vector part is $i\vec u$, where $\vec u$ is a real unit vector. Since $i$ is central and $\vec u^2=-(\vec u,\vec u)e_t=-e_t$, one checks directly that

$$
(i\vec u)^2=i^2\vec u^2=(-1)(-e_t)=e_t.
$$

The roots in this case are

$$
\tilde{Ζ}=\pm i\vec u,\qquad
\vec u\in\mathbb{R}^3,\quad (\vec u,\vec u)=1.
$$

They form a two-real-parameter family, the unit sphere in the three-dimensional real space of vectors $i\vec u$. Each is Hermitian for the involution ${}^{*}$ of the algebra, since $(i\vec u)^{*}=i\vec u$ for real $\vec u$.

## The Non-Hermitian Roots

If $\vec\zeta\neq0$, the two real equations remain

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-1,
\qquad
(\vec\zeta,\vec\zeta')=0.
$$

The first can be rewritten as

$$
(\vec\zeta',\vec\zeta')=(\vec\zeta,\vec\zeta)+1.
$$

In particular $\vec\zeta'\neq0$: if it were zero, the right side would be positive while the left side would be zero. Thus both real vectors are non-zero, they are orthogonal, and the imaginary one is longer. Six real coordinates subject to two real equations give a four-real-parameter family. Its elements are the roots

$$
\tilde{Ζ}=\vec\zeta+i\vec\zeta',
\qquad
\vec\zeta\neq0,\quad
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-1,\quad
(\vec\zeta,\vec\zeta')=0.
$$

They are not fixed by the involution ${}^{*}$, because a pure element $\vec\zeta+i\vec\zeta'$ has star $-\vec\zeta+i\vec\zeta'$, which differs from it when $\vec\zeta\neq0$. Hence they are called the non-Hermitian roots.

### The Hyperbolic Normal Form

Let $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$ be a non-Hermitian root. Put

$$
r=|\vec\zeta|,\qquad s=|\vec\zeta'|,\qquad
\vec e_3=\frac{\vec\zeta}{r},\qquad
\vec e_2=\frac{\vec\zeta'}{s},
$$

and let $\vec e_1=\vec e_2\times\vec e_3$. The orthogonality condition makes $\vec e_2,\vec e_3$ orthonormal, and $\vec e_1$ completes a right-handed frame. The length relation is

$$
s^2-r^2=1.
$$

Because $r>0$, there is a unique $t>0$ with $r=\sinh t$; then $s=\cosh t$. Thus

$$
\tilde{Ζ}=\sinh t\,\vec e_3+i\cosh t\,\vec e_2.
$$

Conversely, every element of this form with $t>0$ and orthonormal $\vec e_2,\vec e_3$ satisfies the two real equations, so it is a non-Hermitian root. The parameters are the rapidity $t>0$ and the directed orthonormal pair $(\vec e_2,\vec e_3)$; their total is one real parameter plus three angular parameters, namely four. As $t\to0$, the real part tends to zero and the root tends to the purely imaginary root $i\vec e_2$; the non-Hermitian family is the hyperbolic interior whose boundary is the two-sphere of purely imaginary roots.

## Verification and Count

Each of the three families consists of roots of $+1$.

For the trivial roots, $(\pm e_t)^2=e_t$. For a purely imaginary root $i\vec u$ with $(\vec u,\vec u)=1$, the computation above gives $(i\vec u)^2=e_t$. For a non-Hermitian root $\vec\zeta+i\vec\zeta'$, expand the square:

$$
(\vec\zeta+i\vec\zeta')^2
=\vec\zeta^2-(\vec\zeta')^2
+i(\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta).
$$

The pure products satisfy

$$
\vec\zeta^2=-(\vec\zeta,\vec\zeta)e_t,\qquad
(\vec\zeta')^2=-(\vec\zeta',\vec\zeta')e_t,
$$

and the mixed product is

$$
\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta
=-2(\vec\zeta,\vec\zeta')e_t,
$$

which vanishes by the orthogonality condition. Thus the square is

$$
-\bigl((\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')\bigr)e_t
=-(-1)e_t=e_t,
$$

by the length relation. Conversely, the reduction shows that every root is either a scalar root, hence $\pm e_t$, or a pure root satisfying $(\vec{\mathsf Z},\vec{\mathsf Z})=-1$. Within the pure case, the split by whether $\vec\zeta$ vanishes is exhaustive, so the three families are all the roots.

| Family | Form | Real parameters |
|---|---|---|
| Trivial | $\tilde{Ζ}=\pm e_t$ | none, two points |
| Purely imaginary | $\tilde{Ζ}=\pm i\vec u$, with $\vec u$ real and $(\vec u,\vec u)=1$ | two |
| Non-Hermitian | $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$, with $\vec\zeta\neq0$ and the two real equations | four |

## The Fixed-Square Equation and the Idempotents

The equation $\tilde Q^2=\tilde Q$ has the two scalar solutions $0$ and $e_t$ and the non-trivial solutions

$$
\tilde Q=\frac12(e_t+\vec u),\qquad \vec u\in\mathbb{C}^3,\quad (\vec u,\vec u)=-1,
$$

as *The Squaring Map and Its Fibres in the Biquaternion Algebra* derives. These are the non-trivial idempotents of the biquaternion algebra. They are exactly the images under the halving map of the non-trivial roots of $+1$, as the next section shows. The full classification of the idempotents is *The Idempotents of the Biquaternion Algebra*.

## Invertibility and Closure

Every root of $+1$ is invertible, because $\tilde{Ζ}^2=e_t$ reads $\tilde{Ζ}\tilde{Ζ}=e_t$; the inverse is $\tilde{Ζ}$ itself. In particular no root is a zero divisor.

Nevertheless the roots do not form a group: they are not closed under multiplication. For example, $i\vec e_x$ and $i\vec e_y$ are roots of $+1$, since $(i\vec e_x)^2=(i\vec e_y)^2=e_t$, but

$$
(i\vec e_x)(i\vec e_y)=i^2\vec e_x\vec e_y=-\vec e_z,
$$

and $(-\vec e_z)^2=\vec e_z^2=-e_t\neq e_t$. The product is invertible but is not a square root of $+1$.

The roots of $+1$ and the idempotents of the biquaternion algebra are also disjoint. If an element $\tilde{Ζ}$ were both a root of $+1$ and an idempotent, then $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}^2=\tilde{Ζ}$ would give $\tilde{Ζ}=e_t$. The scalar $e_t$ satisfies $p^2=p$ but is excluded from the biquaternion idempotent class, just as $0$ is; so no idempotent is a root of $+1$.

## The Matrix Reading

In the matrix model

$$
\mathsf M_2(\tilde Q)=Q_t\mathrm I_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr),
$$

a non-trivial root of $+1$ has scalar part zero, so its matrix has trace zero. Its determinant is the quaternionic norm

$$
\det\mathsf M_2(\tilde{Ζ})=N(\tilde{Ζ})=\mathsf Z_t^2+(\vec{\mathsf Z},\vec{\mathsf Z})=0-1=-1.
$$

A $2\times2$ matrix with trace $0$ and determinant $-1$ has characteristic polynomial $\lambda^2-1$, so its eigenvalues are $+1$ and $-1$; by Cayley–Hamilton its square is $\mathrm I_2$. Thus a non-trivial root of $+1$ is an involution of the matrix algebra.

At a purely imaginary root the matrix is Hermitian and unitary, so the two eigenlines are orthogonal. At a non-Hermitian root the matrix is neither Hermitian nor unitary, and the eigenlines are not orthogonal; it is diagonalised by a hyperbolic rather than a unitary conjugation. The trivial roots $\pm e_t$ map to the scalar matrices $\pm\mathrm I_2$.

## The Halving Map and the Idempotents

The non-trivial roots of $+1$ are in bijection with the idempotents of the biquaternion algebra through the halving map

$$
H(\tilde{Ζ})=\frac{e_t+\tilde{Ζ}}{2},
\qquad
H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t.
$$

Indeed, if $\tilde{Ζ}^2=e_t$, then

$$
\left(\frac{e_t+\tilde{Ζ}}{2}\right)^2
=\frac{e_t+2\tilde{Ζ}+e_t}{4}
=\frac{e_t+\tilde{Ζ}}{2},
$$

and if $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$, then

$$
(2\tilde Q_{\mathrm{id}}-e_t)^2
=4\tilde Q_{\mathrm{id}}^2-4\tilde Q_{\mathrm{id}}+e_t=e_t.
$$

The map sends $e_t$ and $-e_t$ to $e_t$ and $0$, which are excluded from the idempotent class. Hence it is a bijection between the non-trivial roots of $+1$ and the idempotents in the biquaternion sense. The two idempotents attached to a root are

$$
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\frac{e_t+\tilde{Ζ}}{2},
\qquad
\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\frac{e_t-\tilde{Ζ}}{2},
$$

and they form a complete orthogonal pair; the root is their difference. The family structure of the idempotents is therefore the family structure of the non-trivial roots of $+1$ read through $H$. The details are in *The Idempotents of the Biquaternion Algebra*.

## Summary

The roots of $+1$ in $\mathbb{B}$ are exactly the following three families:

1. the trivial roots $\pm e_t$;
2. the purely imaginary roots $\pm i\vec u$, where $\vec u$ is real and $(\vec u,\vec u)=1$, a two-real-parameter family;
3. the non-Hermitian roots $\vec\zeta+i\vec\zeta'$, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$, $\vec\zeta\neq0$, $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-1$ and $(\vec\zeta,\vec\zeta')=0$, a four-real-parameter family, equivalently the hyperbolic normal form $\sinh t\,\vec e_3+i\cosh t\,\vec e_2$.

All roots except $\pm e_t$ are pure. Every root is invertible, with inverse itself, but the roots are not closed under multiplication and do not form a group. Under the halving map the non-trivial roots correspond to the idempotents of the biquaternion algebra.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | The quaternion basis, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | The central scalar imaginary, $i^2=-1$ |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A root of $+1$, $\tilde{Ζ}^2=e_t$ |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | Its vector part, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$ |
| $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$ | Complex vector square |
| $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ | The halving map to the idempotents |

## Further Reading

- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the general scalar-line fibre and for $q=-1$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the roots of $0$ and the nilpotent cone.
- [The Idempotents of the Biquaternion Algebra](the-idempotents-of-the-biquaternion-algebra.html), for the idempotents and their classification.
- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the fixed-square equation and the master fibre table.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce decomposition attached to a root of $+1$.
- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the basis carried by a root.
- S. J. Sangwine, "Biquaternion (complexified quaternion) roots of $-1$", *Advances in Applied Clifford Algebras* **16** (2006) 63–68, for the central case.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic properties of the biquaternions.
