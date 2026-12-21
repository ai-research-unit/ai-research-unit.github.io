# __The Square Roots of a Nonzero Nilpotent: The Empty Fibre__

## Introduction

This article computes the fibre of the squaring map over a **non-zero nilpotent**: a biquaternion $\tilde Q$ with

$$
N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2=0,\qquad B^2=Q_x^2+Q_y^2+Q_z^2=0,\qquad \tilde Q\neq0.
$$

Such an element lies in $\Sigma_{00}\setminus\{0\}$, the non-regular non-radial stratum minus the origin. It is a non-zero zero divisor, its two eigenvalues are both zero, and its square is zero.

**The result.** The fibre is **empty**: a non-zero nilpotent has **no square root**.

$$
S^{-1}(\tilde Q)=\varnothing\qquad(\tilde Q\in\Sigma_{00}\setminus\{0\}).
$$

The origin is the unique point of $\Sigma_{00}$ with a non-empty fibre: $S^{-1}(0)=\Sigma_{00}$, the whole square-zero cone, treated in *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*. The non-zero nilpotents are the only elements of the algebra that have no square root.

**The mechanism.** The two invariants vanish, so both degenerations of the root quadratic occur at once: the quadratic is $4x^2=0$, with the only solution $x=0$. But a non-scalar radicand forces $\mathsf Z_t\neq0$, so the solution $x=0$ yields no root. The scalar equation and the vector equation are incompatible.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$, $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$, $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$.

## The Criterion for Nilpotence

**Proposition (the square-zero elements).** $\tilde Q^2=0$ if and only if $Q_t=0$ and $B^2=0$. Hence $\Sigma_{00}$ is exactly the set of square-zero elements, and $\Sigma_{00}\setminus\{0\}$ is the set of non-zero nilpotents.

**Proof.** From $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$ we get the two equations $Q_t^2-B^2=0$ and $2Q_t\vec Q=0$. If $Q_t\neq0$ the second gives $\vec Q=0$, and then the first gives $Q_t^2=0$, a contradiction. Hence $Q_t=0$, and then the first gives $B^2=0$; conversely $Q_t=0$ and $B^2=0$ give $\tilde Q^2=0$. ∎

## The Theorem

**Theorem (the fibre over a non-zero nilpotent is empty).** Let $\tilde Q\in\Sigma_{00}$ be non-zero. Then there is no $\tilde{Ζ}\in\mathbb{B}$ with $\tilde{Ζ}^2=\tilde Q$.

**Proof.** Suppose $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ satisfies $\tilde{Ζ}^2=\tilde Q$. Since $\tilde Q$ is non-zero and $Q_t=0$, $\vec Q\neq0$; the vector equation gives $2\mathsf Z_t\vec{\mathsf Z}=\vec Q$, so $\mathsf Z_t\neq0$ and $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$. The scalar equation $\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t=0$ becomes, after substitution,

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=0.
$$

With $x=\mathsf Z_t^2$, this is $4x^2-B^2=0$; and $B^2=0$, so $4x^2=0$ and $x=0$, against $\mathsf Z_t\neq0$. No root exists. ∎

**Alternative proof (square-zero obstruction).** If $\tilde Q=\tilde{Ζ}^2$ and $\tilde Q^2=0$, then $\tilde{Ζ}^4=0$. In the matrix model $\mathbb{B}\cong M_2(\mathbb{C})$, a $2\times2$ matrix with fourth power zero is nilpotent, and a nilpotent $2\times2$ matrix has square zero by Cayley--Hamilton; hence $\tilde{Ζ}^2=0$, that is $\tilde Q=0$, contrary to hypothesis. ∎

**Remarks.**

- The non-zero nilpotents are the only elements with an empty fibre; every other element is a square, as the image theorem of *The Squaring Map of the Biquaternion Algebra* states.
- The failure is not that the algebra lacks square roots, but that a square is never a non-zero nilpotent: the image of the squaring map avoids $\Sigma_{00}\setminus\{0\}$.
- In the potency vocabulary the non-zero nilpotents are the nilpotent stratum $\Sigma_{00}$ minus the origin; the origin is a nilpotent too and its fibre is the whole cone. The distinction between $0$ and the other nilpotents is exactly the difference between the only non-empty fibre over $\Sigma_{00}$ and the empty ones.

## An Example

Take $\tilde Q=\vec e_x+i\vec e_y$. Then $Q_t=0$ and

$$
B^2=1+i^2=0,\qquad N=0,
$$

with $\tilde Q\neq0$; and indeed

$$
(\vec e_x+i\vec e_y)^2=\vec e_x^2+i^2\vec e_y^2+i(\vec e_x\vec e_y+\vec e_y\vec e_x)=-1+1+0=0.
$$

So $\tilde Q$ is a non-zero nilpotent and has no square root. For comparison, the origin has the fibre $S^{-1}(0)=\Sigma_{00}$, which contains $\tilde Q$ and all its scalar multiples.

## Summary

- $\Sigma_{00}=\{\tilde Q:\tilde Q^2=0\}$ is the square-zero cone; its non-zero points are the nilpotents.
- For $\tilde Q\in\Sigma_{00}\setminus\{0\}$ the fibre $S^{-1}(\tilde Q)$ is empty.
- The one non-empty fibre over $\Sigma_{00}$ is $S^{-1}(0)=\Sigma_{00}$, treated in the roots-of-zero article.
- Equivalently, a square of an element of $\mathbb{B}$ is never a non-zero nilpotent; the image of $S$ is $\mathbb{B}\setminus(\Sigma_{00}\setminus\{0\})$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Non-zero nilpotent radicand |
| $N=Q_t^2+B^2$ | Quaternionic norm, zero |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square, zero |
| $\Sigma_{00}$ | Non-regular non-radial stratum, the square-zero cone |
| $\Sigma_{00}\setminus\{0\}$ | The non-zero nilpotents, the empty-fibre locus |

## Further Reading

- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the origin and the whole square-zero cone.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the stratum $\Sigma_{00}$ and its potency.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two cones and the two invariants.
