# __The Square Roots of a Non-Scalar Regular Radial Element: Four Square Roots__

## Introduction

This article computes the square roots of an element that is regular, radial and non-scalar. Regularity means that the quaternionic norm $N$ is non-zero; radiality means that the vector square $B^2$ is non-zero; non-scalar means that the vector part $\vec Q$ does not vanish. These three conditions place the radicand in the generic part of the stratum $\Sigma_{11}$, and they are the conditions under which the squaring map has its largest finite fibre.

The plan is to start from the equation $\tilde{Ζ}^2=\tilde Q$, split it into its scalar and vector parts, eliminate the vector part of the unknown root using the non-scalar hypothesis, and reduce the equation to a quadratic in the square of the scalar part. In the present stratum the two solutions of that quadratic are distinct and non-zero, and each gives two opposite roots. We then verify that the four roots found are distinct and that they remain in $\Sigma_{11}$.

The square formula and the reduction are those of *The Squaring Map of the Biquaternion Algebra* and *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*. The notation for strata is that of *Introduction to the Four Strata of Regularity and Radiality*.

## Setting Up the Root Equation

Let

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

and let a candidate square root be

$$
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z},\qquad
\vec{\mathsf Z}=\mathsf Z_x\vec e_x+\mathsf Z_y\vec e_y+\mathsf Z_z\vec e_z.
$$

All coefficients are complex. The square of $\tilde{Ζ}$ is

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z},
$$

where $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$. Since the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ separates scalar from vector parts, the equation $\tilde{Ζ}^2=\tilde Q$ is equivalent to

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t.
$$

The radicand is non-scalar, so $\vec Q\neq0$. The vector equation then forces $\mathsf Z_t\neq0$: otherwise its left side would be zero. Dividing by $2\mathsf Z_t$ gives

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Substituting into the scalar equation and writing $x=\mathsf Z_t^2$ produces the root quadratic

$$
4x^2-4Q_tx-B^2=0,
$$

where $B^2=(\vec Q,\vec Q)$. The calculations are those of the non-scalar reduction of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the discriminant of the quadratic is $16N$ and its constant term is $-B^2$.

## Solving the Quadratic

In the present stratum $N\neq0$, so the discriminant $16N$ is non-zero. The quadratic has two distinct solutions, given by the quadratic formula:

$$
x=\frac{4Q_t\pm\sqrt{16N}}{8}=\frac{Q_t\pm\sqrt N}{2}.
$$

Write these solutions as $x_+$ and $x_-$, the choice of the sign of $\sqrt N$ only naming them in the opposite order.

The product of the two solutions is the constant term divided by the leading coefficient:

$$
x_+x_-=-\frac{B^2}{4}.
$$

Since $B^2\neq0$, the product is non-zero, and therefore neither solution is zero. Thus the two solutions are distinct and admissible. For each of them, $\mathsf Z_t=\pm\sqrt{x}$ gives two values of the scalar part. With either value, the vector part is fixed by $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. Each $x$ therefore contributes the opposite pair

$$
\pm\left(\sqrt x\,e_t+\frac{\vec Q}{2\sqrt x}\right).
$$

The two values $x_+$ and $x_-$ are distinct, so the two pairs cannot coincide: the square of the scalar part recovers $x$ from any root, and distinct values of $x$ give distinct roots.

## The Four Roots

Combining the two solutions of the quadratic with the two signs gives four roots. With $x_\pm=(Q_t\pm\sqrt N)/2$, they are

$$
\tilde{Ζ}=\pm\left(\sqrt{x_+}\,e_t+\frac{\vec Q}{2\sqrt{x_+}}\right),
\qquad
\tilde{Ζ}=\pm\left(\sqrt{x_-}\,e_t+\frac{\vec Q}{2\sqrt{x_-}}\right).
$$

Each displayed element has scalar part $\sqrt{x_\pm}$ and vector part $\vec Q/(2\sqrt{x_\pm})$, so its square has scalar part

$$
(\sqrt{x_\pm})^2-\left(\frac{\vec Q}{2\sqrt{x_\pm}},\frac{\vec Q}{2\sqrt{x_\pm}}\right)
=x_\pm-\frac{B^2}{4x_\pm}
=Q_t,
$$

the last equality being exactly the equation $4x_\pm^2-4Q_tx_\pm-B^2=0$, and vector part

$$
2\sqrt{x_\pm}\frac{\vec Q}{2\sqrt{x_\pm}}=\vec Q.
$$

So each is indeed a square root of $\tilde Q$. Conversely, every root must arise from one of the two admissible values of $x$, and each value has exactly two scalar parts $\pm\sqrt x$; hence there are no others.

The count is summarised as follows.

| Quantity | Value in the present stratum |
|---|---|
| Solutions of the root quadratic | two distinct, both non-zero |
| Scalar parts for each solution | two, opposite |
| Total roots | four |
| Structure | two opposite pairs |

The opposite-pair structure is a consequence of evenness of the squaring map: $(-\tilde{Ζ})^2=\tilde{Ζ}^2$ for every $\tilde{Ζ}$.

## The Roots Stay in the Stratum

A root of a non-scalar radicand lies in the same stratum as its square. For the norm, multiplicativity gives $N(\tilde{Ζ}^2)=N(\tilde{Ζ})^2$, so $N(\tilde Q)=N(\tilde{Ζ})^2$. Since $N(\tilde Q)\neq0$, also $N(\tilde{Ζ})\neq0$.

For the vector square, the vector part of $\tilde Q=\tilde{Ζ}^2$ is $2\mathsf Z_t\vec{\mathsf Z}$. A scalar factor multiplies the vector square by the square of the scalar, so

$$
B^2(\tilde Q)=4\mathsf Z_t^2 B^2(\tilde{Ζ}).
$$

Here $\mathsf Z_t\neq0$ and $B^2(\tilde Q)\neq0$, hence $B^2(\tilde{Ζ})\neq0$. Finally, the vector part of each root is $\vec Q/(2\mathsf Z_t)\neq0$, so each root is non-scalar. Thus all four roots lie in $\Sigma_{11}$.

## Worked Examples

**A pure vector radicand.** Take

$$
\tilde Q=-(2+i)\vec e_z.
$$

Then $Q_t=0$ and $\vec Q=-(2+i)\vec e_z$, so

$$
B^2=(2+i)^2=3+4i,\qquad N=Q_t^2+B^2=3+4i.
$$

Both are non-zero, and $\vec Q\neq0$, so $\tilde Q\in\Sigma_{11}$. Since $\sqrt{3+4i}=2+i$, the two solutions of the root quadratic are

$$
x_\pm=\frac{0\pm(2+i)}{2}=\pm\frac{2+i}{2}.
$$

Both are non-zero and distinct. Taking the square root of $x_+=(2+i)/2$, namely $1.0291+0.2429\,i$, and the corresponding vector part gives the pair

$$
\pm\bigl(1.0291+0.2429\,i\bigr)\bigl(e_t-\vec e_z\bigr),
$$

while $x_-=-(2+i)/2$ gives the pair

$$
\pm\bigl(0.2429-1.0291\,i\bigr)\bigl(e_t+\vec e_z\bigr).
$$

Squaring either element returns $-(2+i)\vec e_z$, and the four elements are distinct.

**A scalar-plus-vector radicand.** Take

$$
\tilde Q=e_t+\vec e_x.
$$

Then $Q_t=1$, $B^2=1$ and $N=2$, so $\tilde Q\in\Sigma_{11}$. The two solutions are

$$
x_\pm=\frac{1\pm\sqrt2}{2},
$$

both non-zero and distinct, and the four roots are

$$
\tilde{Ζ}=\pm\left(\sqrt{\frac{1+\sqrt2}{2}}\,e_t
+\frac{\vec e_x}{2\sqrt{(1+\sqrt2)/2}}\right),
$$

$$
\tilde{Ζ}=\pm\left(\sqrt{\frac{1-\sqrt2}{2}}\,e_t
+\frac{\vec e_x}{2\sqrt{(1-\sqrt2)/2}}\right).
$$

Their squares are $e_t+\vec e_x$.

## Summary

For a non-scalar regular radial element $\tilde Q$, meaning $\vec Q\neq0$, $N\neq0$ and $B^2\neq0$:

- the equation $\tilde{Ζ}^2=\tilde Q$ reduces to the root quadratic $4x^2-4Q_tx-B^2=0$ in $x=\mathsf Z_t^2$;
- its discriminant $16N$ is non-zero and its product of solutions $-B^2/4$ is non-zero, so it has two distinct non-zero solutions $x_\pm=(Q_t\pm\sqrt N)/2$;
- each solution gives the pair $\pm\bigl(\sqrt x\,e_t+\vec Q/(2\sqrt x)\bigr)$;
- the fibre therefore has four elements, and all four lie in $\Sigma_{11}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Regular radial non-scalar radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, non-zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, non-zero |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $x_\pm=\tfrac12(Q_t\pm\sqrt N)$ | The two solutions of the root quadratic |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table and the stratum stability.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its discriminant.
- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for the stratum $\Sigma_{11}$ itself.
- [Potency and Fibre Type in the Biquaternion Algebra](potency-and-fibre-type-in-the-biquaternion-algebra.html), for the match with the potency classification.
