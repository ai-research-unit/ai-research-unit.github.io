# __The Square Roots of a Non-Regular Radial Element: Two Square Roots__

## Introduction

This article computes the fibre of the squaring map over a **non-regular radial** element: a biquaternion $\tilde Q$ with

$$
N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2=0,\qquad B^2=Q_x^2+Q_y^2+Q_z^2\neq0.
$$

Such an element is a non-zero zero divisor ($N=0$) and is radial ($B^2\neq0$), so it lies in $\Sigma_{01}$; its two eigenvalues are distinct and their product is zero, so exactly one eigenvalue is zero.

**The result.** The fibre has **two** elements, one opposite pair:

$$
\boxed{\;\tilde{Ζ}=\pm\Bigl(\sqrt{\tfrac{Q_t}{2}}\,e_t+\frac{\vec Q}{2\sqrt{Q_t/2}}\Bigr)\;}
$$

and the pair lies in $\Sigma_{01}$.

**The mechanism.** Here $N=0$, so the discriminant $16N$ of the root quadratic vanishes and the two solutions $x$ coincide. The coincidence is at $x=Q_t/2$, and $x\neq0$ because $Q_t^2=-B^2\neq0$. Hence exactly one admissible value $x$, contributing two opposite roots. This is the degeneration registered by the vanishing of the discriminant $N$ of the root quadratic (the constant term $N$ of the characteristic quadratic).

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$, $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$, $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$, $x=\mathsf Z_t^2$.

## The Theorem

**Theorem (two roots, non-regular radial).** Let $\tilde Q=Q_te_t+\vec Q$ be non-scalar with $N=0$ and $B^2\neq0$. Then $Q_t\neq0$, the equation $\tilde{Ζ}^2=\tilde Q$ has exactly two roots, and they are

$$
\tilde{Ζ}=\pm\Bigl(\sqrt{\tfrac{Q_t}{2}}\,e_t+\frac{\vec Q}{2\sqrt{Q_t/2}}\Bigr).
$$

**Proof.** The reduction gives $\mathsf Z_t\neq0$, $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$ and $4x^2-4Q_tx-B^2=0$, whose discriminant is $16N=0$. Hence the quadratic has a double solution, namely $x=Q_t/2$ (the sum of the solutions being $Q_t$). It is non-zero: from $N=Q_t^2+B^2$ and $N=0$ we get $Q_t^2=-B^2\neq0$. So $x=Q_t/2$ is the unique admissible solution, and it contributes the two scalar parts $\mathsf Z_t=\pm\sqrt{Q_t/2}$, hence the two opposite roots displayed. Both square to $\tilde Q$, and there are no others. ∎

**Proposition (the roots stay in $\Sigma_{01}$).** Both roots are non-regular, radial and non-scalar.

**Proof.** $N(\tilde{Ζ})^2=N(\tilde Q)=0$ gives $N(\tilde{Ζ})=0$. From $B^2(\tilde Q)=4\mathsf Z_t^2B^2(\tilde{Ζ})$ with $B^2(\tilde Q)\neq0$ and $\mathsf Z_t\neq0$, we get $B^2(\tilde{Ζ})\neq0$; the vector part $\vec Q/(2\mathsf Z_t)\neq0$, so the root is non-scalar. ∎

## A Worked Example

Take $\tilde Q=e_t+i\vec e_x$. Then $Q_t=1$ and $B^2=i^2=-1$, so

$$
N=Q_t^2+B^2=1-1=0,\qquad B^2=-1\neq0,
$$

and $\tilde Q\in\Sigma_{01}$. The root quadratic is $4x^2-4x+1=(2x-1)^2$, with the double solution $x=1/2$. The two roots are

$$
\tilde{Ζ}=\pm\frac{1}{\sqrt2}\bigl(e_t+i\vec e_x\bigr).
$$

Indeed,

$$
\bigl(e_t+i\vec e_x\bigr)^2=e_t+2i\vec e_x+i^2\vec e_x^2=e_t+2i\vec e_x+e_t=2\bigl(e_t+i\vec e_x\bigr),
$$

so dividing by $\sqrt2$ and squaring gives $e_t+i\vec e_x=\tilde Q$.

## Summary

Over $\Sigma_{01}$ the squaring map has a two-element fibre. For a non-scalar $\tilde Q$ with $N=0$ and $B^2\neq0$:

- the root quadratic has discriminant $16N=0$, hence the double solution $x=Q_t/2$;
- $Q_t^2=-B^2\neq0$, so $x=Q_t/2$ is non-zero and admissible;
- the roots are the opposite pair $\pm\bigl(\sqrt{Q_t/2}\,e_t+\vec Q/(2\sqrt{Q_t/2})\bigr)$, lying in $\Sigma_{01}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Non-regular radial radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, non-zero |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $x=Q_t/2$ | The double admissible solution |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table and the stratum stability.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the stratum $\Sigma_{01}$ itself.
- [The Two Quadratics of the Squaring Map of the Biquaternion Algebra](the-two-quadratics-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic and the constant–discriminant exchange.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the adjacent stratum $\Sigma_{00}$, where both invariants vanish.
