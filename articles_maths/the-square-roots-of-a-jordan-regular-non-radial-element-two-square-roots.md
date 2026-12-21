# __The Square Roots of a Jordan Regular Non-Radial Element: Two Square Roots__

## Introduction

This article computes the fibre of the squaring map over a **regular non-radial** element of Jordan type: a non-scalar biquaternion $\tilde Q$ with

$$
N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2\neq0,\qquad B^2=Q_x^2+Q_y^2+Q_z^2=0,\qquad \vec Q\neq0.
$$

This is the stratum $\Sigma_{10}^{\mathrm J}$ of *Introduction to the Four Strata of Regularity and Radiality*. Its elements are invertible, have coincident eigenvalues, and are not scalars: they are the scaled unipotent shape with $(N\neq0,B^2=0)$ and a minimal polynomial with a repeated root.

**The result.** The fibre has **two** elements, one opposite pair:

$$
\boxed{\;\tilde{Ζ}=\pm\Bigl(\sqrt{Q_t}\,e_t+\frac{\vec Q}{2\sqrt{Q_t}}\Bigr)\;}
$$

with $Q_t\neq0$ and $\sqrt{Q_t}$ either square root of $Q_t$. The pair lies in $\Sigma_{10}^{\mathrm J}$.

The mechanism is the loss of the solution $x=0$ of the root quadratic. Since the radicand is non-scalar, the reduction forces $\mathsf Z_t\neq0$; the root quadratic $4x^2-4Q_tx-B^2=0$ degenerates to $4x(x-Q_t)=0$, and only $x=Q_t$ contributes.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$, $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$, $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$, $x=\mathsf Z_t^2$.

## The Theorem

**Theorem (two roots, Jordan type).** Let $\tilde Q=Q_te_t+\vec Q$ be non-scalar with $N\neq0$ and $B^2=0$. Then $Q_t\neq0$, the equation $\tilde{Ζ}^2=\tilde Q$ has exactly two roots, namely

$$
\tilde{Ζ}=\pm\Bigl(\sqrt{Q_t}\,e_t+\frac{\vec Q}{2\sqrt{Q_t}}\Bigr),
$$

and they are an opposite pair.

**Proof.** As in the non-scalar reduction, $\vec Q\neq0$ forces $\mathsf Z_t\neq0$ and $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$, and the scalar equation becomes $4x^2-4Q_tx-B^2=0$ with $x=\mathsf Z_t^2$. Here $B^2=0$, so the quadratic is

$$
4x^2-4Q_tx=4x(x-Q_t)=0,
$$

with solutions $x=0$ and $x=Q_t$. The solution $x=0$ is excluded because $\mathsf Z_t\neq0$. It remains to check $Q_t\neq0$: from $N=Q_t^2+B^2$ and $B^2=0$ we get $Q_t^2=N\neq0$, so $Q_t\neq0$ and $x=Q_t$ is admissible. It contributes the two scalar parts $\mathsf Z_t=\pm\sqrt{Q_t}$ and the two opposite roots $\pm\bigl(\sqrt{Q_t}\,e_t+\vec Q/(2\sqrt{Q_t})\bigr)$. Each squares to $\tilde Q$ by construction, and there are no others because every root must come from a solution $x$. ∎

**Proposition (the roots stay in $\Sigma_{10}^{\mathrm J}$).** Both roots are regular non-radial and non-scalar.

**Proof.** $N(\tilde{Ζ})^2=N(\tilde Q)\neq0$ gives $N(\tilde{Ζ})\neq0$. From $B^2(\tilde Q)=4\mathsf Z_t^2B^2(\tilde{Ζ})$ with $B^2(\tilde Q)=0$ and $\mathsf Z_t\neq0$, we get $B^2(\tilde{Ζ})=0$; the vector part of the root is $\vec Q/(2\mathsf Z_t)\neq0$, so the root is non-scalar. ∎

## Why There Are Two and Not Four

The discriminant of the root quadratic is $16N$, which is non-zero here: the two solutions $x=0$ and $x=Q_t$ are distinct. But one of them is $x=0$, and for a non-scalar radicand the map $\tilde{Ζ}\mapsto x=\mathsf Z_t^2$ has no root at $x=0$: the vector equation $2\mathsf Z_t\vec{\mathsf Z}=\vec Q$ can never hold when $\mathsf Z_t=0$ and $\vec Q\neq0$. The coincidence of the two eigenvalues of $\tilde Q$ is therefore registered not as a double solution of the root quadratic but as a solution at $x=0$. This is the constant–discriminant duality in action: $B^2=0$ is the discriminant of the characteristic quadratic and the constant term of the root quadratic.

## A Worked Example

Take $\tilde Q=e_t+\vec e_x+i\vec e_y$. Then $Q_t=1$ and $\vec Q=\vec e_x+i\vec e_y$, so

$$
B^2=1+i^2=0,\qquad N=Q_t^2+B^2=1\neq0,
$$

and $\vec Q\neq0$; hence $\tilde Q\in\Sigma_{10}^{\mathrm J}$. The root quadratic is $4x^2-4x=4x(x-1)$, with the admissible solution $x=1$ and the excluded solution $x=0$. The two roots are

$$
\tilde{Ζ}=\pm\Bigl(e_t+\frac{\vec e_x+i\vec e_y}{2}\Bigr).
$$

Indeed, writing $\vec v=(\vec e_x+i\vec e_y)/2$, we have $\vec v^2=0$ and $(e_t+\vec v)^2=e_t+2\vec v=e_t+\vec e_x+i\vec e_y=\tilde Q$.

## Summary

Over $\Sigma_{10}^{\mathrm J}$ the squaring map has a two-element fibre. For a non-scalar $\tilde Q$ with $N\neq0$ and $B^2=0$:

- $Q_t^2=N\neq0$, so $Q_t\neq0$;
- the root quadratic $4x^2-4Q_tx=4x(x-Q_t)$ has the admissible solution $x=Q_t$ and the excluded solution $x=0$;
- the roots are the opposite pair $\pm\bigl(\sqrt{Q_t}\,e_t+\vec Q/(2\sqrt{Q_t})\bigr)$, regular non-radial and non-scalar.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Regular non-radial Jordan radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, non-zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, zero |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $x=Q_t$ | The admissible solution of the root quadratic |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table and the stratum stability.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the stratum $\Sigma_{10}$ and its scalar and Jordan parts.
- [The Two Quadratics of the Squaring Map of the Biquaternion Algebra](the-two-quadratics-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic and the constant–discriminant exchange.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the scalar part $\Sigma_{10}^{\mathrm s}$ of the same stratum.
