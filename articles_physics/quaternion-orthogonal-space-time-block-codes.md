# __Quaternion Orthogonal Space-Time Block Codes__

----> <a href="../articles_physics_simplified/quaternion-orthogonal-space-time-block-codes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Alamouti code sends two complex symbols from two antennas in two slots through the matrix $\begin{pmatrix}z_1&z_2\\-z_2^*&z_1^*\end{pmatrix}$, and its orthogonality $AA^\dagger=(|z_1|^2+|z_2|^2)I$ follows from one identity: $z_1z_2^*-z_2z_1^*=0$, the commutativity of $\mathbb C$. Over the quaternions the same matrix with the quaternion conjugate fails by the commutator, and the size of the failure is computable.

This article verifies the complex Alamouti, computes the quaternion failure ($[q_1,q_2]$ in the off-diagonal entry), states when orthogonality survives (the real orthogonal design applied component-wise), and separates what the quaternion symbol means in hardware (two complex streams, i.e. a dual-polarised pair). The algebra is *Biquaternion Rotations and Lorentz Transformations* and *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*; the coding background is the literature in the further reading.

## The Complex Alamouti and Its Identity

**Proposition.** For $A=\begin{pmatrix}z_1&z_2\\-z_2^*&z_1^*\end{pmatrix}$ with $z_i\in\mathbb C$,

$$
AA^\dagger=\begin{pmatrix}|z_1|^2+|z_2|^2&z_1z_2^*-z_2z_1^*\\ z_2z_1^*-z_1z_2^*&|z_1|^2+|z_2|^2\end{pmatrix}=(|z_1|^2+|z_2|^2)I .
$$

*Proof.* The diagonal is the definition of the conjugate-transpose; the off-diagonal is a commutator of complex numbers, which vanishes.

## The Quaternion Failure

**Proposition (the defect).** Replacing $z_i$ by the quaternions $q_i$ and $^*$ by the quaternion conjugate, $A=\begin{pmatrix}q_1&q_2\\-q_2^*&q_1^*\end{pmatrix}$ satisfies

$$
AA^*=\begin{pmatrix}|q_1|^2+|q_2|^2&[q_1,q_2]\\ -[q_1,q_2]&|q_1|^2+|q_2|^2\end{pmatrix},\qquad [q_1,q_2]=q_1q_2-q_2q_1 ,
$$

where $|q|^2=q q^*$ is real. **The code is orthogonal exactly when the two symbols commute.**

*Proof.* Row 1 times row 2 conjugate: $q_1(-q_2)^*+q_2(q_1^*)^*=-q_1q_2+q_2q_1$. The conjugate of the commutator is $-\overline{[q_1,q_2]}$ only if the commutator is a pure imaginary quaternion, which it always is (the scalar parts of $q_1q_2$ and $q_2q_1$ are equal).

**The worked numbers.** $q_1=1+2i$, $q_2=3+j$: $q_1q_2=3+6i+j+2k$, $q_2q_1=3+6i+j-2k$, $[q_1,q_2]=4k$; $|q_1|^2=5$, $|q_2|^2=10$, so

$$
AA^*=\begin{pmatrix}15&4k\\-4k&15\end{pmatrix},\qquad \text{eigenvalues } 15\pm4=11,\;19,\qquad \text{condition number } \frac{19}{11}=1.727 .
$$

**The reading.** The failure is not small: the off-diagonal entry is $4$ against a diagonal $15$ ($27\%$), the singular values differ by $38\%$, and the linear decoder that assumes orthogonality sees the cross-stream interference $4k\,s_2$. **The defect scales with the area of the two symbols in the quaternion sphere: $[q_1,q_2]=2\,\mathrm{Im}(q_1q_2)$, the vector part of the product, which is bounded by $2|q_1||q_2|$.**

## When Orthogonality Survives

**Proposition (the component-wise design).** If the entries of $A$ are $\pm q_j$ or $\pm q_j^*$ with a fixed sign pattern independent of the symbols, orthogonality holds iff for every pair of rows the signs cancel in the **real** orthogonal design on the four components of each $q_j$: the size-4 real design

$$
\begin{pmatrix}a&b&c&d\\-b&a&-d&c\\-c&d&a&-b\\-d&-c&b&a\end{pmatrix}
$$

is orthogonal for real $a,b,c,d$; applied to the four components of a quaternion, it is a real orthogonal design of rate one in the four real dimensions the quaternion carries, and it is orthogonality of the **realified** code.

*Proof.* Each row-pair inner product is a sum of signed products; the real design's orthogonality is the statement that the signed sum is zero; the quaternion's components multiply through the real design independently.

**The reading.** In the quaternion carrier the gain is over the complex case is not a rate gain per complex dimension: a quaternion symbol is four real numbers, the same as two complex symbols, and the size-4 real design of rate one is the same rate. The gain is **packing**: one symbol carries the dual-polarised pair $(H,V)$ in one object, and the code's design problem reduces to the complex case plus the cross-polar leakage that the commutator measures. A quaternion design at rate one per quaternion symbol with orthogonality would need the commutator to vanish, which by the proposition requires the symbols to commute: **a rate-one quaternion description with non-commuting symbols is impossible, and the literature's "quaternion OODs" are realified component-wise designs.**

## The Arithmetic

The $2\times2$ complex Alamouti decode: the matched filter is $A^\dagger r$; the decode costs $2$ complex multiplications per symbol ($8$ real multiplications) plus the normalisation; the quaternion version, when orthogonal, has the same shape with the quaternion product ($16$ real multiplications). The general (non-orthogonal) case: the zero-forcing decoder inverts $AA^*$ (the $2\times2$ quaternion inverse, $16$ multiplications plus the norm and the inverse of the real determinant $15^2-4^2=209$). **The orthogonal decode is $16$ real multiplications per symbol with no matrix inverse; the zero-forcing decode is $16$ plus the norm and the division by $209$.**

## The Zero-Divisor Guard

The code matrix is decoded by $A^*$: the quaternion division algebra is a division algebra ($q\neq0$ invertible), so the decode's guard is only $|q_1|^2+|q_2|^2\neq0$. A reduced-biquaternion carrier would be commutative (so the Alamouti works with it, by the proposition) but has zero divisors: the matrix $A$ could be singular for nonzero symbols, at the idempotent lines, and the decode must test the reduced norm. **Commutativity makes the reduced carrier orthogonal; its zero divisors make the orthogonal decode unsafe without the guard.**

## What the Algebra Buys and What It Does Not

**The claims.** The complex Alamouti is orthogonal by commutativity; the quaternion 2×2 design fails by the commutator, $4k$ against a diagonal $15$ in the worked example (condition number $1.727$); orthogonality survives in the realified component-wise design of size 4; the quaternion carry is a packing of two complex streams, not a rate gain.

**The non-claims.** The quaternion symbol does not give a rate gain over the complex case: it is four reals. It does not make the 2×2 design orthogonal. It does not change the decode's noise statistics (the matched filter is unchanged when orthogonal). The design is not new: the real OOD is the classical construction.

## Summary

$AA^\dagger=(|z_1|^2+|z_2|^2)I$ for complex $z$ because $[z_1,z_2]=0$; for quaternions the same matrix gives $AA^*=\begin{pmatrix}|q_1|^2+|q_2|^2&[q_1,q_2]\\-[q_1,q_2]&|q_1|^2+|q_2|^2\end{pmatrix}$, and with $q_1=1+2i$, $q_2=3+j$ the commutator is $4k$, the diagonal $15$, the eigenvalues $11$ and $19$, the condition number $1.727$. Orthogonality survives in the realified component-wise size-4 design (rate one per four reals); the quaternion symbol is a dual-polarised pair and the gain is packing, not rate. The orthogonal decode is $16$ real multiplications; zero-forcing adds the norm and the division by $15^2-4^2=209$. The reduced algebra is commutative (so orthogonal) but has zero divisors: the guard is its reduced norm.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $z_i$, $q_i$ | The complex, resp. quaternion symbols |
| $A$ | The $2\times2$ code matrix |
| $^*$ | Complex conjugate, resp. quaternion conjugate |
| $[q_1,q_2]$ | The commutator $q_1q_2-q_2q_1$ |
| $A^\dagger$ | Conjugate transpose |
| $|q|^2=qq^*$ | The quaternion norm |

## Further Reading

- S. M. Alamouti, "A simple transmit diversity technique for wireless communications", *IEEE Journal on Selected Areas in Communications* **16** (1998) 1451–1458: the $2\times2$ orthogonal design.
- V. Tarokh, H. Jafarkhani and A. R. Calderbank, "Space-time block codes from orthogonal designs", *IEEE Transactions on Information Theory* **45** (1999) 1456–1467: the real and complex orthogonal designs and the rate limits.
- J. Seberry, K. Finlayson and the quaternion orthogonal design literature: the size limits over the quaternions.
- B. O. Shuval and the dual-polarised MIMO literature: the quaternion symbol as a polarised pair.
- *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
