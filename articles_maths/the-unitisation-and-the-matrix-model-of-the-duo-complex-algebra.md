# __The Unitisation and the Matrix Model of the Duo-Complex Algebra__

## Introduction

The duo-complex algebra $\mathcal{D}$ has no unit. Adjoining one produces a three-dimensional unital algebra, the lower triangular matrix algebra $T_2(\mathbb{C})$. Independently, $\mathcal{D}$ is isomorphic to the subalgebra of $M_2(\mathbb{C})$ of matrices whose second column is zero. This article writes both models, the regular representation and the change between them.

## The Unitisation

**Adjoining a unit gives the lower triangular $2\times2$ matrices.**

**Definition.** The **unitisation** of $\mathcal{D}$ is the vector space $\mathcal{D}\oplus\mathbb{C}$ with unit $1$ and the multiplication
$$
(Q+\lambda 1)(R+\mu 1)=QR+\mu Q+\lambda R+\lambda\mu\, 1.
$$

**Theorem (the triangular form).** The unitisation of $\mathcal{D}$ is isomorphic to the algebra of lower triangular matrices
$$
T_2(\mathbb{C})=\left\{\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}:\rho,\sigma,\tau\in\mathbb{C}\right\},
$$
by
$$
\Pi_{\mathrm{id}}\longmapsto\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
\Pi_{\mathrm{nil}}\longmapsto\begin{pmatrix}0&0\\1&0\end{pmatrix},\qquad
1\longmapsto\begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

*Proof.* The three matrices are linearly independent and satisfy the relations of $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}},1$; the lower triangular matrices have dimension three, so the span is all of $T_2(\mathbb{C})$. ∎

**The upper triangular form.** Swapping the two matrix coordinates conjugates $T_2(\mathbb{C})$ into the usual upper triangular matrices; the swap is the matrix $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and $M\mapsto SMS^{-1}$. The lower triangular convention is the one that keeps $\Pi_{\mathrm{nil}}=E_{21}$ in companion position.

**The elements of the unitisation.** An element is written
$$
Q+\lambda 1,\qquad Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}},
$$
and in the triangular model it is the matrix
$$
\begin{pmatrix}Q_{\mathrm{id}}+\lambda&0\\ Q_{\mathrm{nil}}&\lambda\end{pmatrix}.
$$

## The Group of Units of the Unitisation

**An element of $T_2(\mathbb{C})$ is invertible if and only if its two diagonal entries are nonzero.**

**Proposition.** The matrix $\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}$ is invertible if and only if $\rho\neq0$ and $\tau\neq0$, with inverse
$$
\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}^{-1}
=\begin{pmatrix}\rho^{-1}&0\\ -\rho^{-1}\sigma\tau^{-1}&\tau^{-1}\end{pmatrix}.
$$

*Proof.* The determinant is $\rho\tau$; the displayed matrix multiplies to the identity. ∎

**The group of units** is therefore
$$
T_2(\mathbb{C})^{\times}=\left\{\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}:\rho,\tau\in\mathbb{C}^{\times},\ \sigma\in\mathbb{C}\right\},
$$
a three-complex-dimensional solvable Lie group, the Borel subgroup of $\mathrm{GL}_2(\mathbb{C})$ for the lower triangular convention. Its Lie algebra is $T_2(\mathbb{C})$ itself, with the commutator bracket. The exponential and the Lie group structure are *The Exponential and Lie Group Structure of the Duo-Complex Algebra*.

## The Matrix Model

**The algebra itself is the column algebra in $M_2(\mathbb{C})$.**

**Theorem (the matrix model).** The map
$$
Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}
\longmapsto
\begin{pmatrix}Q_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}&0\end{pmatrix}
$$
is an injective algebra homomorphism from $\mathcal{D}$ onto the subalgebra of $M_2(\mathbb{C})$ of matrices whose second column is zero (equivalently, whose only possibly nonzero column is the first).

*Proof.* The two matrices
$$
\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
\begin{pmatrix}0&0\\1&0\end{pmatrix}
$$
satisfy the defining relations of $\Pi_{\mathrm{id}}$ and $\Pi_{\mathrm{nil}}$, and they are linearly independent; the product of two matrices of the displayed shape is
$$
\begin{pmatrix}Q_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}&0\end{pmatrix}
\begin{pmatrix}R_{\mathrm{id}}&0\\ R_{\mathrm{nil}}&0\end{pmatrix}
=\begin{pmatrix}Q_{\mathrm{id}}R_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}R_{\mathrm{id}}&0\end{pmatrix},
$$
which agrees with the product formula. ∎

**The matrices of the basis elements.** In the matrix model,
$$
\Pi_{\mathrm{id}}=E_{11},\qquad \Pi_{\mathrm{nil}}=E_{21},
$$
where $E_{jk}$ is the matrix unit. The right identity $\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$ is
$$
\begin{pmatrix}1&0\\ \lambda&0\end{pmatrix}.
$$

## The Regular Representation

**Left multiplication by $Q$ is a rank-one matrix in the Peirce basis.**

**Theorem (the left regular representation).** In the basis $(\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}})$, the left multiplication $L_Q:R\mapsto QR$ has the matrix
$$
L_Q=\begin{pmatrix}Q_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}&0\end{pmatrix},
$$
and the right multiplication $R_Q:R\mapsto RQ$ has the matrix
$$
R_Q=\begin{pmatrix}Q_{\mathrm{id}}&0\\0&Q_{\mathrm{id}}\end{pmatrix}=Q_{\mathrm{id}}I_2.
$$

*Proof.* The left multiplication is $L_Q(R)=R_{\mathrm{id}}Q$, so $L_Q(\Pi_{\mathrm{id}})=Q$ and $L_Q(\Pi_{\mathrm{nil}})=0$; the columns are $(Q_{\mathrm{id}},Q_{\mathrm{nil}})$ and $(0,0)$. The right multiplication is $R_Q(R)=RQ=Q_{\mathrm{id}}R$, hence the scalar matrix. ∎

**The two representations agree with the matrix model.** The matrix of $L_Q$ is precisely the matrix assigned to $Q$ in the matrix model; the right regular representation is the scalar action of the character $\chi(Q)=Q_{\mathrm{id}}$.

## The Trace and the Determinant of the Left Multiplication

**The left multiplication is rank one; its trace is $Q_{\mathrm{id}}$ and its determinant is zero.**

**Proposition.** For every $Q\in\mathcal{D}$,
$$
\operatorname{tr}L_Q=Q_{\mathrm{id}},\qquad
\det L_Q=0,\qquad
\operatorname{rank}L_Q=\begin{cases}1,&Q\neq0,\\0,&Q=0.\end{cases}
$$
The characteristic polynomial of $L_Q$ is $t(t-Q_{\mathrm{id}})$.

*Proof.* The matrix of $L_Q$ is upper triangular with diagonal $Q_{\mathrm{id}},0$; the rank is one for $Q\neq0$ because the first column is $Q$ and the second is zero. ∎

## Summary

The unitisation of the duo-complex algebra is the lower triangular matrix algebra $T_2(\mathbb{C})$, into which $\mathcal{D}$ embeds as the matrices with only the first column nonzero. The basis is $\Pi_{\mathrm{id}}\leftrightarrow E_{11}$ and $\Pi_{\mathrm{nil}}\leftrightarrow E_{21}$, and an element $Q+\lambda1$ is the matrix $\begin{pmatrix}Q_{\mathrm{id}}+\lambda&0\\ Q_{\mathrm{nil}}&\lambda\end{pmatrix}$. The group of units of the unitisation is the Borel subgroup of lower triangular invertible matrices, of complex dimension three. The left regular representation is $L_Q=\begin{pmatrix}Q_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}&0\end{pmatrix}$, the right regular representation is $R_Q=Q_{\mathrm{id}}I_2$, and $\operatorname{tr}L_Q=Q_{\mathrm{id}}$, $\det L_Q=0$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $T_2(\mathbb{C})$ | the unitisation, the lower triangular $2\times2$ matrices |
| $\Pi_{\mathrm{id}}=E_{11}$, $\Pi_{\mathrm{nil}}=E_{21}$ | the basis in the matrix model |
| $Q+\lambda1\mapsto\begin{pmatrix}Q_{\mathrm{id}}+\lambda&0\\ Q_{\mathrm{nil}}&\lambda\end{pmatrix}$ | the element in the unitisation |
| $T_2(\mathbb{C})^{\times}$ | the group of units, $\rho,\tau\in\mathbb{C}^{\times}$ |
| $L_Q=\begin{pmatrix}Q_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}&0\end{pmatrix}$ | the left regular representation |
| $R_Q=Q_{\mathrm{id}}I_2$ | the right regular representation |
| $\operatorname{tr}L_Q=Q_{\mathrm{id}}$, $\det L_Q=0$ | the invariants of the left multiplication |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html), for the carrier construction.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the left and right multiplications.
- [The $M_2(\mathbb{R})$ Triangular Representation](m2r-triangular-representation.html), for the triangular matrix algebra of the sibling category.
- [The Exponential and Lie Group Structure of the Duo-Complex Algebra](duo-complex-exponential-and-lie-group-structure.html), for the group of units and the exponential.
