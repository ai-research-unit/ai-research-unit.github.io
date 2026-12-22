# __The Peirce Carrier as an Algebra__

## Introduction

Let $A$ be a unital associative algebra over $\mathbb{C}$, let $Q_{\mathrm{id}}\in A$ be an idempotent, and put $Q_{\mathrm{id}}'=1_A-Q_{\mathrm{id}}$. The **Peirce carrier** is the corner
$$
C(Q_{\mathrm{id}})=AQ_{\mathrm{id}}.
$$
This article proves that $C(Q_{\mathrm{id}})$ is a nonunital associative algebra with right identity $Q_{\mathrm{id}}$ and decomposes into its diagonal corner and its companion corner, and it identifies the duo-complex algebra $\mathcal{D}$ with the carrier of a primitive idempotent of $M_2(\mathbb{C})\cong\mathbb{B}$.

## The Carrier and Its Decomposition

**The carrier is closed under multiplication and has a right identity; the two summands are the diagonal corner and the companion corner.**

**Proposition (closure).** The subspace $AQ_{\mathrm{id}}$ is closed under multiplication and has right identity $Q_{\mathrm{id}}$:
$$
(aQ_{\mathrm{id}})(bQ_{\mathrm{id}})=a(Q_{\mathrm{id}}b)Q_{\mathrm{id}}\in AQ_{\mathrm{id}},
\qquad
(aQ_{\mathrm{id}})Q_{\mathrm{id}}=aQ_{\mathrm{id}}.
$$

*Proof.* Both identities are associativity and $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$. ∎

**Theorem (the Peirce decomposition).** Every element of $C(Q_{\mathrm{id}})$ is written uniquely as
$$
x=Q_{\mathrm{id}}aQ_{\mathrm{id}}+Q_{\mathrm{id}}'aQ_{\mathrm{id}},
\qquad a\in A,
$$
and therefore
$$
C(Q_{\mathrm{id}})=AQ_{\mathrm{id}}
=Q_{\mathrm{id}}AQ_{\mathrm{id}}\oplus Q_{\mathrm{id}}'AQ_{\mathrm{id}}.
$$

*Proof.* Write $a=Q_{\mathrm{id}}a+Q_{\mathrm{id}}'a$, using $Q_{\mathrm{id}}+Q_{\mathrm{id}}'=1_A$; multiply on the right by $Q_{\mathrm{id}}$ to obtain $aQ_{\mathrm{id}}=Q_{\mathrm{id}}aQ_{\mathrm{id}}+Q_{\mathrm{id}}'aQ_{\mathrm{id}}$. The two summands lie in the images of the left multiplications by $Q_{\mathrm{id}}Q_{\mathrm{id}}=Q_{\mathrm{id}}$ and $Q_{\mathrm{id}}'Q_{\mathrm{id}}=0$, respectively; both are in $AQ_{\mathrm{id}}$ and the decomposition is an eigen-decomposition under left multiplication by $Q_{\mathrm{id}}$, with eigenvalues $1$ and $0$. Hence it is direct. ∎

**The two corners.** The first summand $Q_{\mathrm{id}}AQ_{\mathrm{id}}$ is a unital subalgebra with unit $Q_{\mathrm{id}}$, the **diagonal corner**. The second summand $Q_{\mathrm{id}}'AQ_{\mathrm{id}}$ is the **companion corner**. Its elements are killed on the left by $Q_{\mathrm{id}}$, fixed on the right by $Q_{\mathrm{id}}$, and its square is zero:
$$
Q_{\mathrm{id}}\bigl(Q_{\mathrm{id}}'AQ_{\mathrm{id}}\bigr)=0,\qquad
\bigl(Q_{\mathrm{id}}'AQ_{\mathrm{id}}\bigr)Q_{\mathrm{id}}=Q_{\mathrm{id}}'AQ_{\mathrm{id}},\qquad
\bigl(Q_{\mathrm{id}}'AQ_{\mathrm{id}}\bigr)^{2}=0.
$$

*Proof.* The three identities follow from $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$, $Q_{\mathrm{id}}Q_{\mathrm{id}}'=Q_{\mathrm{id}}'Q_{\mathrm{id}}=0$ and $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$. ∎

## The Right Identity and the Nonunital Structure

**The carrier has right identity $Q_{\mathrm{id}}$ and no left identity when the companion corner is nonzero.**

**Proposition.** The element $Q_{\mathrm{id}}$ is a right identity of $C(Q_{\mathrm{id}})$. An element $Q_{\mathrm{id}}+Q_{\mathrm{id}}'aQ_{\mathrm{id}}$ with $Q_{\mathrm{id}}'aQ_{\mathrm{id}}\neq0$ is never a left identity.

*Proof.* The right identity is the first identity of the preceding proposition. If $x\in C(Q_{\mathrm{id}})$ were a left identity, then $xQ_{\mathrm{id}}=Q_{\mathrm{id}}$; writing $x=Q_{\mathrm{id}}aQ_{\mathrm{id}}+Q_{\mathrm{id}}'aQ_{\mathrm{id}}$ gives $xQ_{\mathrm{id}}=x$, so $x=Q_{\mathrm{id}}$ would follow. But $Q_{\mathrm{id}}(Q_{\mathrm{id}}'AQ_{\mathrm{id}})=0$, so $Q_{\mathrm{id}}$ is not a left identity when the companion corner is nonzero. ∎

**Remark.** The right identity of the carrier is the idempotent itself. Adding a companion element to $Q_{\mathrm{id}}$ preserves the right identity: $(Q_{\mathrm{id}}+n)Q_{\mathrm{id}}=Q_{\mathrm{id}}+n$ for $n\in Q_{\mathrm{id}}'AQ_{\mathrm{id}}$. The right identities are not unique when the companion corner is nonzero.

## The Duo-Complex Algebra as a Carrier

**The duo-complex algebra is the carrier of a primitive idempotent of $M_2(\mathbb{C})$.**

Take $A=M_2(\mathbb{C})$ and
$$
Q_{\mathrm{id}}=E_{11}=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
Q_{\mathrm{id}}'=E_{22}=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$
The carrier $C(Q_{\mathrm{id}})=M_2(\mathbb{C})E_{11}$ consists of the matrices whose second column is zero, equivalently the matrices with only the first column possibly nonzero. Its basis is
$$
Q_{\mathrm{id}}=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
Q_{\mathrm{nil}}=\begin{pmatrix}0&0\\1&0\end{pmatrix}=E_{21}.
$$
The four relations of $\mathcal{D}$ follow by multiplying the two matrices:
$$
Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}},\qquad
Q_{\mathrm{id}}Q_{\mathrm{nil}}=0,\qquad
Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}},\qquad
Q_{\mathrm{nil}}^{2}=0.
$$
The diagonal corner $Q_{\mathrm{id}}AQ_{\mathrm{id}}$ is the one-dimensional line $\mathbb{C}Q_{\mathrm{id}}$; the companion corner $Q_{\mathrm{id}}'AQ_{\mathrm{id}}$ is the one-dimensional line $\mathbb{C}Q_{\mathrm{nil}}$. Hence
$$
C(Q_{\mathrm{id}})=\mathbb{C}Q_{\mathrm{id}}\oplus\mathbb{C}Q_{\mathrm{nil}}=\mathcal{D}.
$$

**The biquaternion realization.** The algebra $\mathbb{B}=M_2(\mathbb{C})$ is the biquaternion algebra. With the axis idempotent $\tilde\Pi_{\mathrm{id},++}$ and the companion nilpotent $\vec\Pi_{\mathrm{nil},-+}\in\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, the carrier $C(\tilde\Pi_{\mathrm{id},++})$ satisfies the same four relations:
$$
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0,\qquad
\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+},\qquad
\vec\Pi_{\mathrm{nil},-+}^{2}=0.
$$
The opposite chirality $\tilde\Pi_{\mathrm{id},--},\vec\Pi_{\mathrm{nil},+-}$ gives the same abstract algebra.

**The spinor reading.** The space $C(\tilde\Pi_{\mathrm{id},++})$ is a minimal left ideal of $\mathbb{B}$ when the idempotent is primitive, and it is simultaneously a nonunital associative algebra. The Peirce coordinates $(Q_+,Q_-)$ are the coordinates on this carrier; the matrix model is *The Unitisation and the Matrix Model of the Duo-Complex Algebra*.

## Summary

For a unital associative algebra $A$ and an idempotent $Q_{\mathrm{id}}$, the Peirce carrier $C(Q_{\mathrm{id}})=AQ_{\mathrm{id}}$ is an associative algebra with right identity $Q_{\mathrm{id}}$ and the decomposition
$$
C(Q_{\mathrm{id}})=Q_{\mathrm{id}}AQ_{\mathrm{id}}\oplus Q'_{\mathrm{id}}AQ_{\mathrm{id}},
$$
where the diagonal corner is unital and the companion corner squares to zero and is killed on the left by $Q_{\mathrm{id}}$. For $A=M_2(\mathbb{C})$ and $Q_{\mathrm{id}}=E_{11}$, the carrier is the two-dimensional algebra of matrices with only the first column nonzero, with basis $Q_{\mathrm{id}}=E_{11}$ and $Q_{\mathrm{nil}}=E_{21}$, and it is exactly the duo-complex algebra.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Q_{\mathrm{id}},Q_{\mathrm{id}}'$ | complementary idempotents, $Q_{\mathrm{id}}'=1_A-Q_{\mathrm{id}}$ |
| $C(Q_{\mathrm{id}})=AQ_{\mathrm{id}}$ | the Peirce carrier |
| $Q_{\mathrm{id}}AQ_{\mathrm{id}}$ | the diagonal corner, unital with unit $Q_{\mathrm{id}}$ |
| $Q_{\mathrm{id}}'AQ_{\mathrm{id}}$ | the companion corner, square zero |
| $Q_{\mathrm{nil}}=E_{21}$ | the companion nilpotent in the matrix realization |
| $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}$ | the biquaternion idempotent and companion nilpotent |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html), for the matrix model and the unitisation.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the ideal lattice of the carrier.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the algebra $\mathbb{B}\cong M_2(\mathbb{C})$ whose carrier this is.
