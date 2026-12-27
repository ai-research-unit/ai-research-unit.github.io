# __The Fourier Transform and Plancherel in the Material Sector__

## Introduction

On the material slice the coordinates $(q'_t,\vec q)$ are four real variables, the Euclidean positive form is $H(\tilde Q)=q'_t{}^2+|\vec q|^2$, and the characteristic set of the wave operator is the N-null cone of $N$. The scalar Fourier transform of a biquaternion-valued function is an ordinary four-dimensional Fourier transform coefficient by coefficient, and Plancherel holds for the positive form; but a multiplier by a biquaternion symbol is not invertible on the degenerate set $\{N(S(\zeta))=0\}$, and inversion there needs the Peirce idempotents rather than a scalar reciprocal. This article states the transform, the Plancherel theorem, the symbol calculus, the degenerate set and the two halves of the algebra, and the inversion on the degenerate set.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the Fourier transform and the symbol | [The Fourier Transform and the Symbol of a Differential Operator](the-fourier-transform-and-the-symbol-of-a-differential-operator.html) |
| the Plancherel theorem | [The Plancherel Theorem](the-plancherel-theorem.html) |
| Fourier inversion on the degenerate set | [Biquaternion Fourier Inversion on the Degenerate Set: Peirce Coordinates and the Exponential](biquaternion-fourier-inversion-on-the-degenerate-set.html) |
| poles, tails and the degenerate set | [Inversion of the Biquaternion Fourier Transform: Poles, Tails and the Degenerate Set](inversion-of-the-biquaternion-fourier-transform-poles-tails-and-the-degenerate-set.html) |
| the three kernel placements | [The Three Kernel Placements of the Biquaternion Fourier Transform](three-kernel-placements-of-the-biquaternion-fourier-transform.html) |

## The Transform on the Material Slice

Identify the material slice with $\mathbb{R}^4$ by $\tilde Q=i q'_t e_t+\vec q\mapsto(q'_t,\vec q)$, and put $\zeta=(\zeta_t,\vec\zeta)\in\mathbb{R}^4$ for the dual variables. For an integrable biquaternion-valued function $f$ on the slice define
$$
\hat f(\zeta)=\int_{\mathbb{R}^4}e^{-2\pi i(\zeta_t q'_t-\vec\zeta\cdot\vec q)}f(q'_t,\vec q)\,dq'_t\,d^3q ,
$$
with the scalar kernel. Since the kernel is scalar it is central, so the left, right and two-sided placements coincide; there is no placement ambiguity. The inversion is
$$
f(\tilde Q)=\int_{\mathbb{R}^4}e^{2\pi i(\zeta_t q'_t-\vec\zeta\cdot\vec q)}\hat f(\zeta)\,d\zeta_t\,d^3\zeta
$$
on functions for which the right-hand side converges.

## Plancherel for the Positive Form

The positive form of the slice,
$$
H(\tilde Q)=q'_t{}^2+|\vec q|^2=|Q_t|^2+|Q_x|^2+|Q_y|^2+|Q_z|^2,
$$
is the Euclidean modulus of the coefficient vector. With respect to it the scalar-kernel transform is an isometry:
$$
\int_{\mathbb{R}^4}H(f)\,dq'_t\,d^3q=\int_{\mathbb{R}^4}H(\hat f)\,d\zeta_t\,d^3\zeta,
$$
and in bilinear form
$$
\int_{\mathbb{R}^4}H(f,g)=\int_{\mathbb{R}^4}H(\hat f,\hat g).
$$
This is Plancherel's theorem coefficient by coefficient, the positive form being the same on the value and on the transform side. The algebraic norm $N$ is not a positive form and does not enter the Plancherel identity; it enters through the symbol below.

## Symbols and the Degenerate Set

For a constant-coefficient operator $P(D)$ with biquaternion coefficients, the left placement of the kernel gives $\widehat{Pf}=S_P(\zeta)\,\hat f(\zeta)$, where $S_P(\zeta)$ is the symbol. Since multiplication by $S$ on the left is the real-linear map $L_S:\tilde Q\mapsto S\tilde Q$ of $\mathbb{R}^8$, the multiplier is invertible at $\zeta$ exactly when $S(\zeta)$ is invertible as an element, which holds exactly when $N(S(\zeta))\neq0$. The **degenerate set** is
$$
Z=\{\zeta\in\mathbb{R}^4:N(S_P(\zeta))=0\},
$$
and
$$
\operatorname{rank}L_S=
\begin{cases}
8, & N(S)\neq0,\\
4, & N(S)=0,\ S\neq0,\\
0, & S=0 .
\end{cases}
$$
For the wave operator $P=\Box_\Phi$ the symbol is $\zeta_t^2-|\vec\zeta|^2$ times $e_t$, and
$$
Z=\{(\zeta_t,\vec\zeta):\zeta_t^2-|\vec\zeta|^2=0\},
$$
the characteristic cone of article 7, which on the material slice is the N-null cone of $N$ in the frequency variables. At $\zeta\in Z$ with $S(\zeta)\neq0$ the equation $S(\zeta)\hat f(\zeta)=\hat g(\zeta)$ has solutions only when $\hat g(\zeta)$ lies in the four-dimensional image of $L_S$, and the solution is determined only modulo the four-dimensional kernel; Plancherel in the naive form $S^{-1}$ cannot be applied at those frequencies.

## The Two Halves of the Degenerate Set

For a non-zero element $\sigma$ with $N(\sigma)=0$ exactly one of the following holds:
- $\sigma_t\neq0$ and $\sigma=2\sigma_t\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}$ a non-zero idempotent of $\mathbb{B}$;
- $\sigma_t=0$ and $\sigma^2=0$.

For the wave symbol $S(\zeta)=e_t(\zeta_t^2-|\vec\zeta|^2)$ the symbol vanishes identically on $Z$, and the multiplier is the zero map there. For the first-order gradient symbol $\tilde K=\zeta_te_t-i\vec\zeta$, a non-zero point of the cone has scalar part $\zeta_t$, and $\zeta_t=0$ forces $\vec\zeta=0$; so every non-zero null gradient symbol has $\zeta_t\neq0$ and is of idempotent type, the frequency-space form of the same statement for the Hermitian slice $\mathbb{B}_\Psi$, which meets only the idempotent-type stratum of the zero-divisor cone.

## Inversion on the Degenerate Set

At $\sigma\neq0$ with $N(\sigma)=0$ the left multiplication has rank four, and its Moore–Penrose inverse exists and is left multiplication by an element built from the idempotent; $\sigma\sigma^+$ is the orthogonal projection onto $\operatorname{im}L_\sigma$ and $\sigma^+\sigma$ the orthogonal projection onto $\ker L_\sigma^\perp$. In the square-zero case $L_\sigma^2=0$ and the Drazin inverse vanishes; in the idempotent case the Drazin inverse is left multiplication by the idempotent divided by the scalar. In one frequency variable the reciprocal $\sigma^{-1}$ has no ordinary value on $Z$, but the kernel of the reciprocal has an element-valued residue expansion at a simple null point; in two or more variables the singular set has real codimension two and no such element-valued expansion exists. The Peirce coordinates $\tilde\Pi_{\mathrm{id},\pm\pm}$ are the frame in which these statements are written.

The Plancherel theorem on the degenerate set is therefore not the identity for the algebraic inverse, which does not exist there; it is the identity for the positive form with the orthogonal projection replacing the inverse.

## Limits

The transform is the scalar-kernel Fourier transform on the material slice; quaternion-kernel transforms need the three-placement analysis and are not used here. Plancherel is stated for the positive form $H$; the algebraic norm $N$ is used only to locate the degenerate set and to phrase the rank drop. The inversion statements on the degenerate set are quoted from the Peirce-coordinate article; no new inversion theory is built. No physical field equation is imposed.

## Summary

On the material slice the scalar Fourier transform is coefficientwise and is an isometry for the positive form $H(\tilde Q)=q'_t{}^2+|\vec q|^2$. A biquaternion symbol $S(\zeta)$ is invertible exactly when $N(S(\zeta))\neq0$; its degenerate set is $Z=\{N(S)=0\}$, which for the wave operator is the characteristic cone. On $Z$ the rank of left multiplication drops from $8$ to $4$ for a non-zero symbol, the equation is solvable only on the image, and inversion uses the Moore–Penrose or Drazin element of the Peirce frame rather than a scalar reciprocal. Every non-zero null gradient symbol is of idempotent type.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\hat f(\zeta)$ | scalar-kernel Fourier transform on $(q'_t,\vec q)$ |
| $H(\tilde Q)$ | positive form $q'_t{}^2+\lvert\vec q\rvert^2$ |
| $S_P(\zeta)$ | symbol, left placement |
| $Z$ | $\{N(S_P(\zeta))=0\}$, the degenerate set |
| $\sigma^+,\sigma^D$ | Moore–Penrose and Drazin inverses of $L_\sigma$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Fourier Transform and the Symbol of a Differential Operator](the-fourier-transform-and-the-symbol-of-a-differential-operator.html). The symbol, the determinant and the rank values.
- [The Plancherel Theorem](the-plancherel-theorem.html). Plancherel for the positive form.
- [Biquaternion Fourier Inversion on the Degenerate Set: Peirce Coordinates and the Exponential](biquaternion-fourier-inversion-on-the-degenerate-set.html). Inversion inside the algebra.
- [Inversion of the Biquaternion Fourier Transform: Poles, Tails and the Degenerate Set](inversion-of-the-biquaternion-fourier-transform-poles-tails-and-the-degenerate-set.html). Residues and codimension.
