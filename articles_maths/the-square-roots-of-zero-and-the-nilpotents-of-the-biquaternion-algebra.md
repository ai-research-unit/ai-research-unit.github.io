# __The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra__

## Introduction

This article computes the square roots of the origin in the biquaternion algebra: the elements $\tilde{Ζ}$ whose square is zero. Since the square is the plain algebra product, the question is the first nontrivial special value of the squaring map, namely the fibre over $0$.

The calculation has a simple shape. Writing a root in scalar and vector parts splits $\tilde{Ζ}^2=0$ into a vector equation and a scalar equation. The vector equation says that the product of the scalar part with the vector part is zero, so either the root is a scalar or it is pure. In the scalar case the scalar equation forces the root to be zero. In the pure case it requires the complex square of the vector part to vanish, which is one complex equation in three complex unknowns. Its solution set is a cone of complex dimension two, or real dimension four, and its non-zero elements are exactly the nilpotents of the algebra.

The article records the square-zero criterion, derives the null cone in real coordinates, and identifies the non-zero roots with the non-zero nilpotents. The fibre over $0$ is the whole cone $\Sigma_{00}$; every other point of $\Sigma_{00}$ has empty fibre, as shown in *The Square Roots of a Nonzero Nilpotent: The Empty Fibre*. The squaring map itself is *The Squaring Map of the Biquaternion Algebra*, and the stratum is *The Non-Regular Non-Radial Stratum: Nilpotent Elements*.

## The Equation for a Root of Zero

Let a candidate square root be

$$
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z},\qquad
\vec{\mathsf Z}=\mathsf Z_x\vec e_x+\mathsf Z_y\vec e_y+\mathsf Z_z\vec e_z,
$$

with complex coefficients. In the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ the square is

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t
+2\mathsf Z_t\vec{\mathsf Z},
\qquad
(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2.
$$

Setting this equal to $0$ and comparing scalar and vector parts gives

$$
2\mathsf Z_t\vec{\mathsf Z}=0,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=0.
$$

Over the field $\mathbb{C}$, the vector equation holds exactly when $\mathsf Z_t=0$ or $\vec{\mathsf Z}=0$. These two cases are disjoint and exhaustive.

## The Scalar Case: the Origin

If $\vec{\mathsf Z}=0$, then $\tilde{Ζ}=\mathsf Z_te_t$ and the scalar equation is

$$
\mathsf Z_t^2=0.
$$

Since $\mathbb{C}$ is a field, $\mathsf Z_t=0$. The only scalar root of zero is therefore the origin:

$$
\tilde{Ζ}=0.
$$

## The Pure Case: the Null Cone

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

## The Nilpotents

The non-zero roots of zero are exactly the nilpotents of the algebra. Indeed, the calculation just made shows that a pure element has square zero exactly when its vector part is isotropic, and the scalar case gives only $0$. Thus

$$
\tilde Q^2=0
\quad\Longleftrightarrow\quad
Q_t=0\ \text{and}\ (\vec Q,\vec Q)=0.
$$

This is the square-zero criterion for the biquaternion algebra. Equivalently, the stratum $\Sigma_{00}$ is the square-zero cone; its non-zero points are the non-zero nilpotents.

A non-zero nilpotent is a zero divisor: it annihilates itself, and a square-zero element cannot be invertible. It is not an idempotent in the biquaternion terminology, where an idempotent is a non-trivial solution of $p^2=p$ with $p\notin\{0,e_t\}$; the element $0$ satisfies $p^2=p$ but is excluded from that class, just as $e_t$ is. The idempotents of the biquaternion algebra are treated in *The Idempotents of the Biquaternion Algebra*.

Every nilpotent has index two in the sense that $\tilde Q^2=0$ already holds; hence $\tilde Q^3=0$ exactly when $\tilde Q^2=0$. The non-zero nilpotents are also the empty-fibre locus of the squaring map as radicands: for $\tilde Q\in\Sigma_{00}\setminus\{0\}$ the equation $\tilde{Ζ}^2=\tilde Q$ has no solution, by *The Square Roots of a Nonzero Nilpotent: The Empty Fibre*. Thus the origin is the unique point of $\Sigma_{00}$ whose fibre is non-empty, and its fibre is the whole cone.

## A Worked Example

Take

$$
\tilde{Ζ}=\vec e_x+i\vec e_y.
$$

Then $(\vec e_x+i\vec e_y)^2=\vec e_x^2+i^2\vec e_y^2+i(\vec e_x\vec e_y+\vec e_y\vec e_x)=-1+1+0=0$. In real coordinates, $\vec\zeta=\vec e_x$ and $\vec\zeta'=\vec e_y$; these are orthogonal and of equal length, as the two real equations require. The element is a non-zero nilpotent, and every complex multiple of it is again a nilpotent.

## Summary

The square roots of $0$ in $\mathbb{B}$ are the origin together with the pure null cone:

$$
\tilde{Ζ}=\vec{\mathsf Z},\qquad
(\vec{\mathsf Z},\vec{\mathsf Z})=0.
$$

Writing $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ with real $\vec\zeta,\vec\zeta'$, the condition is

$$
(\vec\zeta,\vec\zeta)=(\vec\zeta',\vec\zeta'),
\qquad
(\vec\zeta,\vec\zeta')=0.
$$

The non-zero roots are exactly the nilpotents, the non-zero square-zero elements. They form a four-real-parameter cone, are zero divisors, and have index two. The origin is the only nilpotent whose square-root fibre is non-empty; every non-zero nilpotent has empty fibre.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of zero |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | Its vector part, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$ |
| $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$ | Complex vector square |
| $\Sigma_{00}$ | The square-zero cone, non-regular and non-radial |
| $S^{-1}(0)$ | The fibre of the squaring map over $0$, equal to $\Sigma_{00}$ |

## Further Reading

- [The Square Roots of One in the Biquaternion Algebra](the-square-roots-of-one-in-the-biquaternion-algebra.html), for the fibre over $+1$.
- [The Square Roots of Minus One in the Biquaternion Algebra](the-square-roots-of-minus-one-in-the-biquaternion-algebra.html), for the fibre over $-1$.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the scalar-line fibre of which $q=0$ is one value.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the non-zero nilpotents as radicands.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the stratum as a class.
- [The Idempotents of the Biquaternion Algebra](the-idempotents-of-the-biquaternion-algebra.html), for the non-trivial solutions of $p^2=p$.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the quadratic of the square-root equation.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic.
