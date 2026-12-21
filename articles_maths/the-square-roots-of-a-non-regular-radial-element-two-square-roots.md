# __The Square Roots of a Non-Regular Radial Element: Two Square Roots__

## Introduction

This article computes the square roots of a non-regular radial element: a non-scalar biquaternion whose quaternionic norm vanishes while its vector square does not. In the notation of the four strata, the element lies in $\Sigma_{01}$, so it is a zero divisor. Radial means that its two eigenvalues are distinct; non-regular means that their product vanishes. Exactly one eigenvalue is zero, and the element is non-scalar.

The calculation follows the same reduction as the generic case. The vector equation still fixes the vector part of a root in terms of its scalar part, and the scalar equation still becomes a quadratic in the square of that scalar part. What changes is that the discriminant of this quadratic vanishes. The two candidate values of the squared scalar part coincide. We must check that the common value is not zero, because the reduction requires a non-zero scalar part. That check uses the non-vanishing of the vector square. Once it is done, the common value gives one pair of opposite roots.

The reduction and the root quadratic are those of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the stratum $\Sigma_{01}$ is described in *The Non-Regular Radial Stratum: Scaled Idempotent Elements*.

## Setting Up the Equation

Write the radicand and a candidate root as

$$
\tilde Q=Q_te_t+\vec Q,\qquad
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}.
$$

The square formula gives

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Comparing with $\tilde Q=Q_te_t+\vec Q$ produces the system

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t.
$$

The radicand is non-scalar, so $\vec Q\neq0$. The vector equation then forces $\mathsf Z_t\neq0$, and gives

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Substitution into the scalar equation yields

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=Q_t,
$$

where $B^2=(\vec Q,\vec Q)$. Putting $x=\mathsf Z_t^2$, we obtain the root quadratic

$$
4x^2-4Q_tx-B^2=0.
$$

Its discriminant is $16N$, with $N=Q_t^2+B^2$. In the stratum $\Sigma_{01}$ we have $N=0$, so the discriminant vanishes.

## The Repeated Solution

A quadratic with vanishing discriminant has a repeated solution, equal to minus the linear coefficient divided by twice the leading coefficient. Here that gives

$$
x=-\frac{-4Q_t}{2\cdot4}=\frac{Q_t}{2}.
$$

The two solutions of the quadratic have therefore coalesced at $x=Q_t/2$. We need to know that this value is non-zero, since the reduction divides by $\mathsf Z_t$ and only non-zero $x=\mathsf Z_t^2$ can contribute a root.

From $N=Q_t^2+B^2$ and $N=0$ we get

$$
Q_t^2=-B^2.
$$

The vector square $B^2$ is non-zero in this stratum, so $Q_t^2\neq0$ and hence $Q_t\neq0$. Therefore

$$
x=\frac{Q_t}{2}\neq0.
$$

The repeated solution is admissible.

## The Two Roots

Choose a square root $\mathsf Z_t$ of $Q_t/2$. There are exactly two choices, opposite to one another:

$$
\mathsf Z_t=\pm\sqrt{\frac{Q_t}{2}}.
$$

For either choice, the vector part is fixed:

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Thus the two roots are

$$
\tilde{Ζ}=\pm\left(\sqrt{\frac{Q_t}{2}}\,e_t
+\frac{\vec Q}{2\sqrt{Q_t/2}}\right).
$$

They are opposite because the two choices of $\mathsf Z_t$ are opposite. To check that they square to $\tilde Q$, take the scalar part of the square:

$$
\left(\sqrt{\frac{Q_t}{2}}\right)^2
-\left(\frac{\vec Q}{2\sqrt{Q_t/2}},\frac{\vec Q}{2\sqrt{Q_t/2}}\right)
=\frac{Q_t}{2}-\frac{B^2}{4(Q_t/2)}.
$$

The equation $4(Q_t/2)^2-4Q_t(Q_t/2)-B^2=0$ has been used to choose $x=Q_t/2$, and it is equivalent to the displayed scalar part being $Q_t$. The vector part of the square is $\vec Q$ by construction. Hence both displayed elements are roots. No other root exists, because every root must arise from the root quadratic, whose only solution is $Q_t/2$.

The count is as follows.

| Quantity | Value in $\Sigma_{01}$ |
|---|---|
| Solutions of the root quadratic | one double solution |
| Is it non-zero? | yes, $Q_t/2$ with $Q_t^2=-B^2\neq0$ |
| Roots per solution | two, opposite |
| Total roots | two |

## The Roots Stay in $\Sigma_{01}$

Let $\tilde{Ζ}$ be one of the two roots. Since $\tilde{Ζ}^2=\tilde Q$, multiplicativity of the norm gives

$$
N(\tilde Q)=N(\tilde{Ζ}^2)=N(\tilde{Ζ})^2.
$$

Because $N(\tilde Q)=0$, we have $N(\tilde{Ζ})=0$: the root is non-regular.

The vector part of $\tilde Q$ is $2\mathsf Z_t\vec{\mathsf Z}$, so

$$
B^2(\tilde Q)=4\mathsf Z_t^2 B^2(\tilde{Ζ}).
$$

Here $B^2(\tilde Q)\neq0$ and $\mathsf Z_t\neq0$, so $B^2(\tilde{Ζ})\neq0$: the root is radial. Finally, the vector part of the root is $\vec Q/(2\mathsf Z_t)\neq0$, because $\vec Q\neq0$. The roots are therefore non-scalar and lie in $\Sigma_{01}$.

## A Worked Example

Take

$$
\tilde Q=e_t+i\vec e_x.
$$

Then $Q_t=1$ and $B^2=i^2=-1$, so

$$
N=Q_t^2+B^2=1-1=0,\qquad B^2=-1\neq0.
$$

Thus $\tilde Q\in\Sigma_{01}$. The root quadratic is

$$
4x^2-4x+1=(2x-1)^2,
$$

with the double solution $x=1/2$, which is non-zero. The two roots are

$$
\tilde{Ζ}=\pm\frac{1}{\sqrt2}\bigl(e_t+i\vec e_x\bigr).
$$

Indeed,

$$
\bigl(e_t+i\vec e_x\bigr)^2
=e_t+2i\vec e_x+i^2\vec e_x^2
=e_t+2i\vec e_x+e_t
=2\bigl(e_t+i\vec e_x\bigr),
$$

so dividing by $\sqrt2$ and squaring returns $e_t+i\vec e_x$.

## Summary

For a non-scalar element with $N=0$ and $B^2\neq0$:

- the vector equation forces $\mathsf Z_t\neq0$, and the scalar equation gives the root quadratic $4x^2-4Q_tx-B^2=0$ in $x=\mathsf Z_t^2$;
- the discriminant $16N$ vanishes, so the quadratic has the repeated solution $x=Q_t/2$;
- from $Q_t^2=-B^2\neq0$, the repeated solution is non-zero and admissible;
- it yields the opposite pair $\pm\bigl(\sqrt{Q_t/2}\,e_t+\vec Q/(2\sqrt{Q_t/2})\bigr)$;
- both roots lie in $\Sigma_{01}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Non-regular radial non-scalar radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, non-zero |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $x=Q_t/2$ | The double admissible solution |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table and the stratum stability.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the stratum $\Sigma_{01}$ itself.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic and the double solution.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its coefficients.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the adjacent stratum $\Sigma_{00}$, where both invariants vanish.
