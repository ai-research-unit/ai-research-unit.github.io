# __The Square Roots of a Complex Scalar in the Biquaternion Algebra__
## Introduction

This article computes the square roots of a complex scalar $qe_t$ in the biquaternion algebra, and so classifies the fibre of the squaring map over the scalar line $\vec Q=0$. The scalar line is the exceptional locus of the fibre classification: the non-scalar reduction of *The Squaring Map and Its Fibres in the Biquaternion Algebra* divides by the vector part of the radicand, and that division is impossible here.

The equation $\tilde{Ζ}^2=qe_t$ splits into two disjoint cases: a root is either scalar or pure. The scalar case gives the two square roots of $q$. The pure case gives a four-real-parameter family satisfying $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$. For $q\neq0$ the fibre is therefore positive-dimensional and mixes two strata; at $q=0$ it becomes the whole square-zero cone.

The general calculation is followed by the three special values: $q=+1$ (§*The Case $q=+1$: Roots of One*), $q=-1$ (§*The Case $q=-1$: Roots of Minus One*) and $q=0$ (§*The Case $q=0$: Roots of Zero*).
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

At $q=0$ the scalar roots collapse to $0$ and the pure equation becomes the null-cone equation $(\vec{\mathsf Z},\vec{\mathsf Z})=0$. The union is the whole square-zero cone $\Sigma_{00}$, treated in §*The Case $q=0$: Roots of Zero* below.
## The Case $q=+1$: Roots of One

Set $q=1$ in §§*The Scalar-Line Equation* and *The Pure Roots*. A root is either scalar, giving the two trivial roots, or pure with $(\vec{\mathsf Z},\vec{\mathsf Z})=-1$; the pure case splits into the purely imaginary and non-Hermitian families below.

### The Trivial Roots

If $\vec{\mathsf Z}=0$, the root is scalar, $\tilde{Ζ}=\mathsf Z_te_t$, and the scalar equation becomes

$$
\mathsf Z_t^2=1.
$$

Hence $\mathsf Z_t=\pm1$, giving the two roots

$$
\tilde{Ζ}=+e_t,\qquad \tilde{Ζ}=-e_t.
$$

They are the only roots of $+1$ in the centre, and the only roots with non-vanishing scalar part. They will be called the trivial roots.

### The Purely Imaginary Roots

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

### The Non-Hermitian Roots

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

#### The Hyperbolic Normal Form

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

### Verification and Count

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

### The Relation to the Idempotents

For a non-trivial root $\tilde{Ζ}$ of $+1$, the two elements

$$
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\frac{e_t+\tilde{Ζ}}{2},
\qquad
\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\frac{e_t-\tilde{Ζ}}{2}
$$

are idempotents of $\mathbb{B}$; they are complete and orthogonal, and the root is their difference. Conversely every idempotent of $\mathbb{B}$ is of this form for exactly one non-trivial root of $+1$. The correspondence, its inverse $\tilde Q_{\mathrm{id}}\mapsto 2\tilde Q_{\mathrm{id}}-e_t$, and the classification of the idempotents are the subject of *The Two Idempotents of a Root of One*.

### Invertibility and Closure

Every root of $+1$ is invertible, because $\tilde{Ζ}^2=e_t$ reads $\tilde{Ζ}\tilde{Ζ}=e_t$; the inverse is $\tilde{Ζ}$ itself. In particular no root is a zero divisor.

Nevertheless the roots do not form a group: they are not closed under multiplication. For example, $i\vec e_x$ and $i\vec e_y$ are roots of $+1$, since $(i\vec e_x)^2=(i\vec e_y)^2=e_t$, but

$$
(i\vec e_x)(i\vec e_y)=i^2\vec e_x\vec e_y=-\vec e_z,
$$

and $(-\vec e_z)^2=\vec e_z^2=-e_t\neq e_t$. The product is invertible but is not a square root of $+1$.

The roots of $+1$ and the idempotents of the biquaternion algebra are also disjoint. If an element $\tilde{Ζ}$ were both a root of $+1$ and an idempotent, then $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}^2=\tilde{Ζ}$ would give $\tilde{Ζ}=e_t$. The scalar $e_t$ satisfies $p^2=p$ but is excluded from the biquaternion idempotent class, just as $0$ is; so no idempotent is a root of $+1$.

### The Matrix Reading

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

### The Non-Hermitian Roots at $q=-1$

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
## The Case $q=0$: Roots of Zero

Set $q=0$ in §*The Scalar-Line Equation*. A root is either scalar, hence the origin, or pure with $(\vec{\mathsf Z},\vec{\mathsf Z})=0$.

### The Scalar Case: the Origin

If $\vec{\mathsf Z}=0$, then $\tilde{Ζ}=\mathsf Z_te_t$ and the scalar equation is

$$
\mathsf Z_t^2=0.
$$

Since $\mathbb{C}$ is a field, $\mathsf Z_t=0$. The only scalar root of zero is therefore the origin:

$$
\tilde{Ζ}=0.
$$

### The Pure Case: the Null Cone

If $\mathsf Z_t=0$, then $\tilde{Ζ}=\vec{\mathsf Z}$ is pure and the scalar equation is

$$
(\vec{\mathsf Z},\vec{\mathsf Z})=0,
\quad\text{that is}\quad
\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2=0.
$$

This is one complex quadratic equation in three complex coordinates, so its complex solution set has complex dimension two. To see its real dimension, write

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

The single complex equation is therefore the pair of real equations

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=0,
\qquad
(\vec\zeta,\vec\zeta')=0.
$$

These say that the two real vectors have equal lengths and are orthogonal. Two real equations in six real variables leave four real parameters, so the solution set is a four-real-parameter cone. Its non-zero elements are the pure elements whose vector part is isotropic.

Collecting the two cases, the roots of zero are the origin together with this null cone:

$$
S^{-1}(0)=\{0\}\ \cup\
\{\vec{\mathsf Z}:\vec{\mathsf Z}\cdot\vec{\mathsf Z}=0\}.
$$

Conversely, both parts are roots: the origin squares to zero, and a pure element with $(\vec{\mathsf Z},\vec{\mathsf Z})=0$ has square $-(\vec{\mathsf Z},\vec{\mathsf Z})e_t=0$. The reduction above shows that there are no others.

### The Non-Zero Roots

The non-zero roots of zero are exactly the non-zero nilpotents of the algebra. The calculation above gives the square-zero criterion

$$
\tilde Q^2=0
\quad\Longleftrightarrow\quad
Q_t=0\ \text{and}\ (\vec Q,\vec Q)=0.
$$

Its non-zero solutions form the cone $\Sigma_{00}\setminus\{0\}$. Each is a zero divisor, since a square-zero element annihilates itself and cannot be invertible; the stratum itself is treated in *The Non-Regular Non-Radial Stratum: Nilpotent Elements*.

For a non-zero $\tilde Q$ in this cone, the equation $\tilde{Ζ}^2=\tilde Q$ has no solution, by *The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra*. The origin is therefore the unique point of $\Sigma_{00}$ whose fibre is non-empty, and its fibre is the whole cone.

### A Worked Example

Take

$$
\tilde{Ζ}=\vec e_x+i\vec e_y.
$$

Then $(\vec e_x+i\vec e_y)^2=\vec e_x^2+i^2\vec e_y^2+i(\vec e_x\vec e_y+\vec e_y\vec e_x)=-1+1+0=0$. In real coordinates, $\vec\zeta=\vec e_x$ and $\vec\zeta'=\vec e_y$; these are orthogonal and of equal length, as the two real equations require. The element is a non-zero nilpotent, and every complex multiple of it is again a nilpotent.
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
- For $q=+1$ the roots are the trivial roots $\pm e_t$, the purely imaginary roots $\pm i\vec u$ with $\vec u$ a real unit vector, and the non-Hermitian roots with the hyperbolic normal form $\sinh t\,\vec e_3+i\cosh t\,\vec e_2$; every root is invertible, with inverse itself, but the roots are not closed under multiplication.
- For $q=-1$ the roots split into the two central scalars $\pm i$, the real-vector roots $\pm\vec u$ with $(\vec u,\vec u)=1$, and the non-Hermitian roots satisfying $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1$, $(\vec\zeta,\vec\zeta')=0$, $\vec\zeta'\neq0$.
- At $q=0$ the fibre is the whole square-zero cone $\Sigma_{00}$, the origin together with the pure null cone.
- Multiplication by $i$ is a bijection from the roots of $+1$ onto the roots of $-1$.
- For $q\neq0$ the scalar line is the only locus where a fibre is positive-dimensional and where roots do not stay in the stratum of their square.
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
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | A pure root, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$ |
## Further Reading

- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the square formula, the master fibre table, the four non-scalar fibres and the comparison with the scalar line.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its discriminant.
- [The Two Idempotents of a Root of One](the-two-idempotents-of-a-root-of-one.html), for the idempotents and the halving map.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce decomposition attached to a root of $+1$.
- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the basis carried by a root.
- S. J. Sangwine, "Biquaternion (complexified quaternion) roots of $-1$", *Advances in Applied Clifford Algebras* **16** (2006) 63–68, for the central case.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic properties of the biquaternions.
