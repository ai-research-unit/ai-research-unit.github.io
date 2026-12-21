# __The Square Roots of a Non-Scalar Regular Radial Element: Four Square Roots__

## Introduction

This article computes the fibre of the squaring map over a **regular radial** element: a biquaternion $\tilde Q$ with

$$
N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2\neq0,\qquad B^2=Q_x^2+Q_y^2+Q_z^2\neq0,
$$

and with non-vanishing vector part $\vec Q\neq0$, so that $\tilde Q$ lies in the generic part of $\Sigma_{11}$. Since $Q_t^2+B^2\neq0$ and $B^2\neq0$, the element is invertible, and it is not a scalar; the fibre is finite and has the generic cardinality.

**The result.** The fibre has **four** elements, in two opposite pairs:

$$
\tilde{Ζ}=\pm\Bigl(\sqrt{x_+}\,e_t+\frac{\vec Q}{2\sqrt{x_+}}\Bigr),\qquad
\tilde{Ζ}=\pm\Bigl(\sqrt{x_-}\,e_t+\frac{\vec Q}{2\sqrt{x_-}}\Bigr),\qquad
x_\pm=\frac{Q_t\pm\sqrt N}{2},
$$

with $x_+\neq x_-$ and $x_+,x_-\neq0$. The four roots lie in $\Sigma_{11}$.

The method is the non-scalar reduction of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*: for $\vec Q\neq0$ the vector equation is $2\mathsf Z_t\vec{\mathsf Z}=\vec Q$, so a root is $\tilde{Ζ}=\mathsf Z_te_t+\vec Q/(2\mathsf Z_t)$ with $x=\mathsf Z_t^2$ solving the root quadratic $4x^2-4Q_tx-B^2=0$.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$, $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$, $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$, and $x=\mathsf Z_t^2$.

## The Theorem

**Theorem (four roots).** Let $\tilde Q=Q_te_t+\vec Q$ be non-scalar with $N\neq0$ and $B^2\neq0$. Then the equation $\tilde{Ζ}^2=\tilde Q$ has exactly four roots, namely

$$
\boxed{\;
\tilde{Ζ}=\pm\Bigl(\sqrt{x_+}\,e_t+\frac{\vec Q}{2\sqrt{x_+}}\Bigr),\qquad
\tilde{Ζ}=\pm\Bigl(\sqrt{x_-}\,e_t+\frac{\vec Q}{2\sqrt{x_-}}\Bigr),\qquad
x_\pm=\frac{Q_t\pm\sqrt N}{2}
\;}
$$

with $\sqrt N$ either square root of $N$, and $x_+$, $x_-$ the two distinct non-zero solutions of the root quadratic $4x^2-4Q_tx-B^2=0$.

**Proof.** Suppose $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ is a root. The vector equation $2\mathsf Z_t\vec{\mathsf Z}=\vec Q$ and $\vec Q\neq0$ give $\mathsf Z_t\neq0$ and $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. The scalar equation then gives

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=Q_t,
$$

which, in $x=\mathsf Z_t^2$, is $4x^2-4Q_tx-B^2=0$. The discriminant of this quadratic is $16N$, which is non-zero by hypothesis, so there are two distinct solutions; their product is $-B^2/4$, which is non-zero by hypothesis, so both are non-zero. Explicitly, $x_\pm=(Q_t\pm\sqrt N)/2$. Each non-zero solution $x$ gives two roots with $\mathsf Z_t=\pm\sqrt x$ and $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. These are the four displayed roots. Conversely, any one of them satisfies both the vector and the scalar equations by construction, so its square is $\tilde Q$. No other root exists, because every root must arise from a solution of the quadratic. ∎

**Proposition (the roots stay in $\Sigma_{11}$).** Each of the four roots is regular and radial.

**Proof.** For a root $\tilde{Ζ}$, multiplicativity of the quaternionic norm gives $N(\tilde{Ζ})^2=N(\tilde Q)\neq0$, so $N(\tilde{Ζ})\neq0$. The vector part of $\tilde Q$ is $2\mathsf Z_t\vec{\mathsf Z}$, so $B^2(\tilde Q)=4\mathsf Z_t^2B^2(\tilde{Ζ})$; since $\mathsf Z_t\neq0$ and $B^2(\tilde Q)\neq0$, also $B^2(\tilde{Ζ})\neq0$. ∎

## The Count of the Roots

The root quadratic has two distinct non-zero solutions in this stratum; each gives the pair $\pm\tilde{Ζ}$, and the two pairs are distinct because the values $x_\pm=\mathsf Z_t^2$ differ. This gives the four roots as two values of $x$ times two signs. The opposite-pair structure is forced by the evenness of the squaring map, $(-\tilde{Ζ})^2=\tilde{Ζ}^2$.

The table collects the count.

| Quantity | Value in $\Sigma_{11}$ |
|---|---|
| Solutions of $r_{\tilde Q}$ | $2$ distinct, both non-zero |
| Square roots per solution | $2$ ($\mathsf Z_t=\pm\sqrt x$) |
| Total roots | $4$ |
| Type | two opposite pairs |

## Worked Examples

**A pure vector radicand.** Take $\tilde Q=-(2+i)\vec e_z$. Then $Q_t=0$, $\vec Q=-(2+i)\vec e_z$, so

$$
B^2=(2+i)^2=3+4i,\qquad N=Q_t^2+B^2=3+4i,
$$

both non-zero, and $\tilde Q\in\Sigma_{11}$. Since $\sqrt{3+4i}=2+i$, the two values of $x$ are

$$
x_\pm=\frac{0\pm(2+i)}{2}=\pm\frac{2+i}{2}.
$$

Both are non-zero and distinct. Taking $\sqrt{x_+}=\sqrt{(2+i)/2}=1.0291+0.2429\,i$ gives the pair

$$
\pm\bigl(1.0291+0.2429\,i\bigr)\bigl(e_t-\vec e_z\bigr),
$$

and taking $\sqrt{x_-}$ gives the pair

$$
\pm\bigl(0.2429-1.0291\,i\bigr)\bigl(e_t+\vec e_z\bigr).
$$

Squaring either pair returns $-(2+i)\vec e_z$; the four elements are distinct, and none is scalar. The second pair is the first multiplied by $-i$, with $e_t-\vec e_z$ exchanged for $e_t+\vec e_z$.

**A scalar-plus-vector radicand.** Take $\tilde Q=e_t+\vec e_x$. Then $Q_t=1$, $B^2=1$ and $N=2$, so $\tilde Q\in\Sigma_{11}$. Here $x_\pm=(1\pm\sqrt2)/2$, both non-zero and distinct, and the four roots are

$$
\tilde{Ζ}=\pm\Bigl(\sqrt{\tfrac{1+\sqrt2}{2}}\,e_t+\frac{\vec e_x}{2\sqrt{(1+\sqrt2)/2}}\Bigr),\qquad
\tilde{Ζ}=\pm\Bigl(\sqrt{\tfrac{1-\sqrt2}{2}}\,e_t+\frac{\vec e_x}{2\sqrt{(1-\sqrt2)/2}}\Bigr).
$$

Their squares are $e_t+\vec e_x$.

## Summary

Over $\Sigma_{11}$ the squaring map has a four-element fibre. For a non-scalar $\tilde Q$ with $N\neq0$ and $B^2\neq0$:

- the root quadratic $4x^2-4Q_tx-B^2=0$ has two distinct non-zero solutions $x_\pm=(Q_t\pm\sqrt N)/2$;
- each solution contributes the pair $\tilde{Ζ}=\pm\bigl(\sqrt x\,e_t+\vec Q/(2\sqrt x)\bigr)$;
- the four roots lie in $\Sigma_{11}$ and are two opposite pairs.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Regular radial non-scalar radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, non-zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, non-zero |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $x_\pm=\tfrac12(Q_t\pm\sqrt N)$ | The two solutions of the root quadratic |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table and the stratum stability.
- [The Two Quadratics of the Squaring Map of the Biquaternion Algebra](the-two-quadratics-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic and its duality with the characteristic quadratic.
- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for the stratum $\Sigma_{11}$ itself.
- [Potency and Fibre Type in the Biquaternion Algebra](potency-and-fibre-type-in-the-biquaternion-algebra.html), for the match with the potency classification.
