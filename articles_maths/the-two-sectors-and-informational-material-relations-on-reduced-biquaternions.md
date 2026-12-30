# __The Two Sectors and Informational-Material Relations on Reduced Biquaternions__

## Introduction

This is the lead of the **synthesis of the two sectors** of the reduced biquaternion algebra: the informational plane $A^{+}=\mathbb R\Pi_{\mathrm{id},++}\oplus\mathbb R\Pi_{\mathrm{id},--}$ (the fixed space of the bar) and the material plane $A^{-}=iA^{+}$. The article fixes the two objects, their relation to the involution, and the plan of the comparison.

**The results.**
1. **The two planes.** $A^{+}=\{\bar{\breve Q}=\breve Q\}=\{q_+\Pi_{++}+q_-\Pi_{--}:q_\pm\in\mathbb R\}$; $A^{-}=\{\bar{\breve Q}=-\breve Q\}=\{i x_+\Pi_{++}+i x_-\Pi_{--}\}$; both of real dimension $2$; $A=A^{+}\oplus A^{-}$.
2. **The involution.** The bar fixes $A^{+}$ and negates $A^{-}$; the star swaps the idempotents in both; the ts swaps and negates; the product is graded by the bar: $A^{+}A^{+}\subset A^{+}$, $A^{+}A^{-}\subset A^{-}$, $A^{-}A^{-}\subset A^{+}$ (the $\mathbb Z_2$ grading).
3. **The cone.** $C_+=\{q_\pm\ge0\}\subset A^{+}$; $A^{-}$ contains no non-zero cone point, no idempotent and no non-zero square; the two planes are not symmetric: one carries the order, the other does not.
4. **The forms.** On $A^{+}$: $E=\tfrac12(q_+^2+q_-^2)$ (positive definite) and $N=q_+q_-$ (indefinite); on $A^{-}$: $E=\tfrac12(x_+^2+x_-^2)$ and $N=-x_+x_-$; the isometry type of $E$ the same, of $N$ the same.
5. **The spectra.** On $A^{+}$ the minimal polynomial is split: the eigenvalues are the real coordinates ($q_\pm$); on $A^{-}$ the minimal polynomial is $t^2+\alpha$: the eigenvalues are purely imaginary.
6. **The null cones.** On $A^{+}$: the two coordinate rays $\{q_+=0\}$ and $\{q_-=0\}$ (the zero-divisor planes of the algebra in $A^{+}$ — the zero divisors are the planes in the whole algebra; the null cone in $A^{+}$ is their intersection); on $A^{-}$: the cross $\{x_+x_-=0\}$.
7. **The squaring.** $(A^{-})^2=-A^{+}_{+}$: the squaring maps the material plane onto the negative orthant of the informational plane; the inverse is the four-valued square root.
8. **The comparison table.** The dimension, the form signatures, the cone, the idempotents, the null cone, the squaring, the spectra: the same dimension, the same form types, opposite cones, opposite spectra.
9. **What transfers.** The linear-algebraic statements (the dimension, the form types, the congruence orbits, the derivative and the Fourier transform) transfer; the order-theoretic and spectral statements (the cone, the idempotents, the real spectrum) do not.
10. **The plan of the synthesis.** P62 the forms and the norms; P63 the spectrum; P64 the similarity and the congruence; P65 the null cones and the squaring; P66 the transfer table; P67 the sign of $N$.

**The warning.** The two sectors are two 2-planes of the same algebra, not "real and imaginary parts" of a complex plane: they are the eigenspaces of the bar; the names "informational" and "material" are the corpus's labels for the fixed and anti-fixed spaces.

**The boundaries.** The common object: *The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone*; the sectors and the exchange: *The Two Sectors and the Exchange on the Reduced Biquaternion Algebra*; the general theory: *Synthesis: The Two Sectors on an Algebra*.

**Notation.** $A^{\pm}$; $q_\pm$, $x_\pm$; $\bar{\cdot}$; the forms $E,N$.

## The Two Planes and the Involution

**Theorem (the decomposition).** $A=A^{+}\oplus A^{-}$; the projections $\tfrac12(\breve Q+\bar{\breve Q})$ and $\tfrac12(\breve Q-\bar{\breve Q})$; the dimensions $2+2$.

*Proof.* The bar's eigenspaces; the algebra $\mathbb C\oplus\mathbb C$.

**Theorem (the grading).** $A^{+}A^{+}\subset A^{+}$, $A^{+}A^{-}\subset A^{-}$, $A^{-}A^{-}\subset A^{+}$; the star maps each plane to itself and swaps the idempotents.

*Proof.* The coordinatewise multiplication and the bar's multiplicativity.

## The Comparison and the Plan

**Theorem (the cone asymmetry).** $C_+\subset A^{+}$; $C_+\cap A^{-}=\{0\}$; $A^{-}$ has no non-zero idempotent and no non-zero element of square zero.

*Proof.* $q_\pm\ge0$ and $x_\pm$ real; the square $\breve Q^2=-x_+^2\Pi_{++}-x_-^2\Pi_{--}$.

**Theorem (the squaring).** $s(A^{-})=-A^{+}_{+}=\{q_\pm\le0\}$; the fibres the four sign patterns.

*Proof.* *The Squaring Map, the Level Sets of N and the Topology of the Null Cone in the Material Sector*.

**Theorem (the spectra).** On $A^{+}$ the elements are diagonalizable with the real eigenvalues $q_\pm$; on $A^{-}$ the non-zero elements have the eigenvalues $\pm i|x_\pm|$: purely imaginary.

*Proof.* The multiplication by $\breve Q$ on $A$; the eigenvalues $Q_\pm=ix_\pm$ for the material element.

## Summary

| object | $A^{+}$ | $A^{-}$ |
|---|---|---|
| dimension | 2 | 2 |
| $E$ | $\frac12(q_+^2+q_-^2)$ | $\frac12(x_+^2+x_-^2)$ |
| $N$ | $q_+q_-$ | $-x_+x_-$ |
| cone | $C_+$ | $\{0\}$ |
| idempotents | two | none |
| spectrum | real | purely imaginary |
| null cone | the two rays | the cross |
| squaring | image of $A^{-}$: the negative orthant | $s(A^{-})=-A^{+}_{+}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A^{\pm}$ | the two sectors | this article |
| $E,N$ | the two quadratics | *The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone* |

## Further Reading

- [The Two Sectors and the Exchange on the Reduced Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-reduced-biquaternion-algebra.html), for the sectors.
- [The Forms and Norms of the Two Sectors of the Reduced Biquaternion Algebra](the-forms-and-norms-of-the-two-sectors-of-the-reduced-biquaternion-algebra.html), for the forms.
- [What Transfers Between the Two Theories and What Does Not](what-transfers-between-the-two-theories-and-what-does-not.html), for the transfer table.
