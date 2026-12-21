# __The Square Roots of a Scaled Unipotent Non-Radial Element: Two Square Roots__

## Introduction

This article computes the square roots of a scaled unipotent non-radial element. Such an element is non-scalar, has non-zero quaternionic norm, and has vector square zero. It therefore lies in the non-scalar part $\Sigma_{10}\cap\{\vec Q\neq0\}$ of the regular non-radial stratum: it is invertible, its two eigenvalues coincide, and its minimal polynomial has a repeated root.

The computation again begins with the scalar–vector split of $\tilde{Ζ}^2=\tilde Q$. The vector equation determines the vector part of a root from its scalar part, and the scalar equation becomes the root quadratic in the square of that scalar part. Here the constant term of that quadratic vanishes, because it is $-B^2$. One solution is therefore $x=0$. That solution cannot come from a root, because the vector equation forces $\mathsf Z_t\neq0$ for a non-scalar radicand. The other solution is $x=Q_t$, and the non-vanishing of the norm makes it non-zero. One admissible value of $x$ gives one opposite pair.

The notation and the reduction are those of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the stratum is described in *The Regular Non-Radial Stratum: Scaled Unipotent Elements*.

## Setting Up the Equation

Write

$$
\tilde Q=Q_te_t+\vec Q,\qquad
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}.
$$

The square of the unknown root is

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Equating scalar and vector parts with those of $\tilde Q$ gives

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t.
$$

Because the radicand is non-scalar, $\vec Q\neq0$. The vector equation forces $\mathsf Z_t\neq0$ and then gives

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Substituting into the scalar equation produces

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=Q_t,
$$

where $B^2=(\vec Q,\vec Q)$. With $x=\mathsf Z_t^2$, this is the root quadratic

$$
4x^2-4Q_tx-B^2=0.
$$

In the present stratum $B^2=0$, so the quadratic factors as

$$
4x(x-Q_t)=0.
$$

## The Two Candidate Values and the Lost One

The two solutions of the factored quadratic are $x=0$ and $x=Q_t$.

The solution $x=0$ is not admissible. Indeed, $x=\mathsf Z_t^2=0$ would give $\mathsf Z_t=0$, whereas the vector equation $2\mathsf Z_t\vec{\mathsf Z}=\vec Q$ with $\vec Q\neq0$ requires $\mathsf Z_t\neq0$.

The second solution is admissible if $Q_t\neq0$. From the definition of the norm and from $B^2=0$ we have

$$
N=Q_t^2+B^2=Q_t^2.
$$

Since $N\neq0$ in this stratum, $Q_t^2\neq0$ and hence $Q_t\neq0$. Thus $x=Q_t$ is non-zero and contributes roots.

## The Two Roots

Choose a square root $\mathsf Z_t$ of $Q_t$: there are two possibilities, opposite to one another. The vector part is then $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. The two roots are therefore

$$
\tilde{Ζ}=\pm\left(\sqrt{Q_t}\,e_t+\frac{\vec Q}{2\sqrt{Q_t}}\right).
$$

To verify them, take the scalar part of the square:

$$
(\sqrt{Q_t})^2-\frac{B^2}{4Q_t}=Q_t-0=Q_t,
$$

because $B^2=0$, and the vector part is $2\sqrt{Q_t}\,\vec Q/(2\sqrt{Q_t})=\vec Q$. Hence both elements square to $\tilde Q$. Every root must arise from an admissible solution of the root quadratic; the only admissible solution is $Q_t$, and it gives exactly the two signs, so there are no others.

The count is as follows.

| Quantity | Value in $\Sigma_{10}\cap\{\vec Q\neq0\}$ |
|---|---|
| Solutions of the root quadratic | $x=0$ and $x=Q_t$ |
| Admissible solutions | $x=Q_t$ only, and $Q_t\neq0$ |
| Roots per admissible solution | two, opposite |
| Total roots | two |

## Why There Are Two and Not Four

The discriminant of the root quadratic is $16N$, which is non-zero here, so the two solutions $0$ and $Q_t$ are distinct. A naive count might therefore suggest four roots. The obstruction is that the reduction parameter $x$ is the square of the scalar part of the root, and the value $x=0$ cannot occur when the radicand is non-scalar. The degeneracy of the eigenvalues of $\tilde Q$ is registered not by a repeated solution of the root quadratic, but by the presence of the solution $x=0$.

This is the constant–discriminant exchange described in *Potency and Fibre Type in the Biquaternion Algebra*: the invariant $B^2$ is the discriminant of the characteristic quadratic of $\tilde Q$ and the constant term of the root quadratic. The vanishing of the eigenvalue discriminant therefore appears as the vanishing of the constant term of the root quadratic, not as the vanishing of its discriminant.

## The Roots Stay in $\Sigma_{10}\cap\{\vec Q\neq0\}$

For a root $\tilde{Ζ}$, multiplicativity of the norm gives

$$
N(\tilde Q)=N(\tilde{Ζ}^2)=N(\tilde{Ζ})^2.
$$

Since $N(\tilde Q)\neq0$, we get $N(\tilde{Ζ})\neq0$: the root is regular.

The vector part of $\tilde Q$ is $2\mathsf Z_t\vec{\mathsf Z}$, so

$$
B^2(\tilde Q)=4\mathsf Z_t^2 B^2(\tilde{Ζ}).
$$

Here $B^2(\tilde Q)=0$ and $\mathsf Z_t\neq0$, so $B^2(\tilde{Ζ})=0$: the root is non-radial. Its vector part is $\vec Q/(2\mathsf Z_t)\neq0$, so it is non-scalar. Hence both roots lie in $\Sigma_{10}\cap\{\vec Q\neq0\}$.

## A Worked Example

Take

$$
\tilde Q=e_t+\vec e_x+i\vec e_y.
$$

Then $Q_t=1$ and $\vec Q=\vec e_x+i\vec e_y$, so

$$
B^2=1+i^2=0,\qquad N=Q_t^2+B^2=1\neq0,
$$

and $\vec Q\neq0$. Thus $\tilde Q\in\Sigma_{10}\cap\{\vec Q\neq0\}$. The root quadratic is

$$
4x^2-4x=4x(x-1),
$$

with admissible solution $x=1$ and excluded solution $x=0$. The two roots are

$$
\tilde{Ζ}=\pm\left(e_t+\frac{\vec e_x+i\vec e_y}{2}\right).
$$

Indeed, writing $\vec v=(\vec e_x+i\vec e_y)/2$, we have $\vec v^2=0$ and

$$
(e_t+\vec v)^2=e_t+2\vec v=e_t+\vec e_x+i\vec e_y=\tilde Q.
$$

## Summary

For a non-scalar element with $N\neq0$ and $B^2=0$:

- the root quadratic is $4x(x-Q_t)=0$;
- the solution $x=0$ is excluded because the non-scalar reduction forces $\mathsf Z_t\neq0$;
- from $N=Q_t^2\neq0$, the remaining solution $x=Q_t$ is non-zero and admissible;
- it gives the opposite pair $\pm\bigl(\sqrt{Q_t}\,e_t+\vec Q/(2\sqrt{Q_t})\bigr)$;
- both roots lie in $\Sigma_{10}\cap\{\vec Q\neq0\}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Regular non-radial Jordan radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, non-zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, zero |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $x=Q_t$ | The admissible solution of the root quadratic |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table and the stratum stability.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the stratum $\Sigma_{10}$ and its scalar and non-scalar parts.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic and the lost $x=0$.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its coefficients.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the scalar part $\Sigma_{10}\cap\{\vec Q=0\}$ of the same stratum.
