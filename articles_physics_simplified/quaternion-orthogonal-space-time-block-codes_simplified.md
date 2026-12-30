# __Quaternion Orthogonal Space-Time Block Codes (simplified)__

----> <a href="../articles_physics/quaternion-orthogonal-space-time-block-codes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The complex Alamouti $A=\begin{pmatrix}z_1&z_2\\-z_2^*&z_1^*\end{pmatrix}$ is orthogonal because $[z_1,z_2]=0$; with quaternion symbols the same matrix has the commutator in the off-diagonal entry, $AA^*=\begin{pmatrix}|q_1|^2+|q_2|^2&[q_1,q_2]\\-[q_1,q_2]&|q_1|^2+|q_2|^2\end{pmatrix}$, so a rate-one quaternion design with non-commuting symbols is impossible; orthogonality survives component-wise (the size-4 real design).

**Symbols:** $z_i$, $q_i$ the complex and quaternion symbols; $A$ the $2\times2$ code matrix; $^*$ the conjugate; $[q_1,q_2]=q_1q_2-q_2q_1$; $|q|^2=qq^*$.

## The Load-Bearing Ideas

### 1. The complex identity

$AA^\dagger=\begin{pmatrix}|z_1|^2+|z_2|^2&z_1z_2^*-z_2z_1^*\\z_2z_1^*-z_1z_2^*&|z_1|^2+|z_2|^2\end{pmatrix}=(|z_1|^2+|z_2|^2)I$: the off-diagonal is zero by commutativity.

### 2. The quaternion defect

$AA^*=\begin{pmatrix}|q_1|^2+|q_2|^2&[q_1,q_2]\\-[q_1,q_2]&|q_1|^2+|q_2|^2\end{pmatrix}$: orthogonal iff $q_1q_2=q_2q_1$.

Worked: $q_1=1+2i$, $q_2=3+j$: $q_1q_2=3+6i+j+2k$, $q_2q_1=3+6i+j-2k$, commutator $4k$; $|q_1|^2=5$, $|q_2|^2=10$; $AA^*=\begin{pmatrix}15&4k\\-4k&15\end{pmatrix}$, eigenvalues $11$ and $19$, condition number $1.727$; the leakage is $27\%$ of the diagonal.

### 3. When orthogonality survives

The size-4 real design $\begin{pmatrix}a&b&c&d\\-b&a&-d&c\\-c&d&a&-b\\-d&-c&b&a\end{pmatrix}$ is orthogonal for real entries and applies component-wise to the four quaternion components: a realified design of rate one per four reals. A quaternion symbol is four reals (a dual-polarised pair): the gain is packing, not rate.

### 4. The arithmetic and the guard

Orthogonal decode $A^*r$: $16$ real multiplications per quaternion symbol, no matrix inverse; zero-forcing adds the norm and the division by the determinant $15^2-4^2=209$. $\mathbb H$ is a division algebra: the only guard is $|q_1|^2+|q_2|^2\neq0$. A reduced-biquaternion carrier is commutative (so orthogonal) but has zero divisors: the reduced-norm guard is required.

## What the Article Does Not Claim

It does not claim a quaternion rate gain over the complex case (four reals are two complex symbols). It does not claim the $2\times2$ quaternion design is orthogonal. It does not claim the design is new: the real OOD is classical.

## Five-Sentence Summary

1. The complex Alamouti is orthogonal because complex numbers commute.
2. With quaternion symbols the off-diagonal entry is the commutator $[q_1,q_2]$, so orthogonality holds iff the symbols commute.
3. For $q_1=1+2i$, $q_2=3+j$: commutator $4k$, diagonal $15$, eigenvalues $11$ and $19$, condition number $1.727$.
4. Orthogonality survives in the realified size-4 design; the quaternion symbol is a dual-polarised pair and buys packing, not rate.
5. The orthogonal decode is $16$ real multiplications, the zero-forcing adds the division by $209$, and the reduced-algebra guard is the reduced norm.

## One-Sentence Version

The quaternion 2×2 Alamouti fails orthogonality by the commutator $[q_1,q_2]$ (worked: $4k$ against a diagonal $15$, condition number $1.727$), so rate-one quaternion orthogonal designs with non-commuting symbols do not exist; the realified size-4 design survives, and the quaternion symbol buys packing (a dual-polarised pair), not rate.

## What This Simplification Omits

- The proofs of the defect and of the component-wise design; the notation table; the further reading; the discussion of the hardware meaning of the symbol.

Kept: the claim; the symbols; the identity and the defect with the numbers; the survival condition; the arithmetic; the guard.
