# __The Square Roots of a Nonzero Nilpotent: The Empty Fibre__

## Introduction

This article computes the square roots of a non-zero nilpotent of the biquaternion algebra. A nilpotent here means an element whose square is zero; a non-zero nilpotent is therefore a non-zero element in the stratum $\Sigma_{00}$. It is a zero divisor, both of its eigenvalues are zero, and it is not invertible.

The question is whether such an element can itself be a square. We first record the shape of the nilpotents, using the square formula, and then attempt to solve $\tilde{Ζ}^2=\tilde Q$ when $\tilde Q$ is one of them. The same reduction as in the non-scalar case will force the scalar part of a root to be non-zero and at the same time force that square to be zero. The two requirements are incompatible, so no root exists. Thus the fibre over every non-zero nilpotent is empty. The origin is the only point of $\Sigma_{00}$ with a non-empty fibre: its fibre is the whole square-zero cone, treated in *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

The stratum itself is described in *The Non-Regular Non-Radial Stratum: Nilpotent Elements*; the reduction is that of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

## The Shape of a Nilpotent

Let

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z.
$$

Its square is

$$
\tilde Q^2=\bigl(Q_t^2-(\vec Q,\vec Q)\bigr)e_t+2Q_t\vec Q,
$$

where $(\vec Q,\vec Q)=B^2$. For this square to vanish, the scalar and vector parts must vanish separately:

$$
Q_t^2-B^2=0,\qquad 2Q_t\vec Q=0.
$$

If $Q_t$ were non-zero, the second equation would force $\vec Q=0$, and then the first would give $Q_t^2=0$, a contradiction. Hence $Q_t=0$. The first equation then gives $B^2=0$. Conversely, $Q_t=0$ and $B^2=0$ certainly make both components vanish. Thus

$$
\tilde Q^2=0\quad\Longleftrightarrow\quad Q_t=0\ \text{and}\ B^2=0.
$$

A non-zero nilpotent therefore has $Q_t=0$, $\vec Q\neq0$, and $(\vec Q,\vec Q)=0$: it is a pure element whose vector part is isotropic. In particular the two invariants are both zero, so $\tilde Q\in\Sigma_{00}$, and for a non-zero nilpotent we are in $\Sigma_{00}\setminus\{0\}$.

## Attempting a Square Root

Suppose now that $\tilde Q$ is a non-zero nilpotent and that there is a root

$$
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}
\quad\text{with}\quad
\tilde{Ζ}^2=\tilde Q.
$$

The square of the root is

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Equating scalar and vector parts with $\tilde Q$ gives

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t.
$$

Here $Q_t=0$ and $\vec Q\neq0$. The vector equation forces $\mathsf Z_t\neq0$, and then determines

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Substituting into the scalar equation with $Q_t=0$ gives

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=0.
$$

Since $B^2=0$, this reduces to $\mathsf Z_t^2=0$. Over the field $\mathbb{C}$ this forces $\mathsf Z_t=0$, contradicting $\mathsf Z_t\neq0$. Hence no root exists.

Equivalently, in the language of the root quadratic, the substitution $x=\mathsf Z_t^2$ gives

$$
4x^2-B^2=0.
$$

With $B^2=0$ this is $4x^2=0$, whose only solution is $x=0$. An admissible solution must satisfy $x\neq0$, because the reduction divides by $\mathsf Z_t$. Thus the only solution of the quadratic is excluded, and the fibre is empty.

## An Alternative Obstruction

There is also a direct argument from powers. Suppose $\tilde Q=\tilde{Ζ}^2$ with $\tilde Q^2=0$. Then $\tilde{Ζ}^4=0$. In the matrix model $\mathbb{B}\cong M_2(\mathbb{C})$, a $2\times2$ matrix whose fourth power is zero is nilpotent; by Cayley–Hamilton a nilpotent $2\times2$ matrix has square zero. Hence $\tilde{Ζ}^2=0$, that is $\tilde Q=0$, contrary to the hypothesis that $\tilde Q$ is non-zero. This proves the same emptiness without using the scalar–vector reduction.

## An Example

Take

$$
\tilde Q=\vec e_x+i\vec e_y.
$$

Then $Q_t=0$ and

$$
B^2=1+i^2=0,\qquad N=Q_t^2+B^2=0,
$$

while $\tilde Q\neq0$. Indeed,

$$
(\vec e_x+i\vec e_y)^2
=\vec e_x^2+i^2\vec e_y^2+i(\vec e_x\vec e_y+\vec e_y\vec e_x)
=-1+1+0=0.
$$

So $\tilde Q$ is a non-zero nilpotent and has no square root. The origin, by contrast, has the whole square-zero cone as its fibre; that cone contains $\tilde Q$ and every complex multiple of it.

## The Position in the Fibre Classification

The non-zero nilpotents are the only elements of $\mathbb{B}$ with empty fibre. Every element outside $\Sigma_{00}\setminus\{0\}$ is a square: the four finite cases and the scalar line exhaust the image. Equivalently, the image of the squaring map is

$$
\mathbb{B}\setminus(\Sigma_{00}\setminus\{0\}).
$$

This does not mean that the algebra lacks square roots in some general sense; it means that a square of an element of $\mathbb{B}$ is never a non-zero nilpotent. The obstruction is structural: the square-free part of a square is constrained by the root quadratic.

## Summary

A non-zero nilpotent $\tilde Q$ satisfies $Q_t=0$, $\vec Q\neq0$ and $B^2=(\vec Q,\vec Q)=0$, so $N=0$ and $\tilde Q\in\Sigma_{00}\setminus\{0\}$. The equation $\tilde{Ζ}^2=\tilde Q$ has no solution:

- the vector equation forces $\mathsf Z_t\neq0$;
- the scalar equation reduces to $\mathsf Z_t^2=0$, because $Q_t=0$ and $B^2=0$;
- this contradicts $\mathsf Z_t\neq0$.

The only point of $\Sigma_{00}$ with a non-empty fibre is $0$, whose fibre is the whole nilpotent cone $\Sigma_{00}$. Thus the non-zero nilpotents form the empty-fibre locus of the squaring map.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Non-zero nilpotent radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, zero |
| $\Sigma_{00}$ | Non-regular non-radial stratum, the square-zero cone |
| $\Sigma_{00}\setminus\{0\}$ | The non-zero nilpotents, the empty-fibre locus |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A hypothetical square root |

## Further Reading

- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the origin and the whole square-zero cone.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the stratum $\Sigma_{00}$ and its potency.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two cones and the two invariants.
