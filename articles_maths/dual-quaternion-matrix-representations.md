# __Dual-Quaternion Matrix Representations__

## Introduction

The dual quaternion algebra embeds in the real $8\times8$ matrices and in the $4\times4$ matrices over the dual numbers. This article gives the matrices, the trace and determinant, and the comparison with the matrix algebra of the biquaternions.

## The $8\times8$ Real Matrices

**Theorem.** The map $q\mapsto L_q$ is an injective $\mathbb{R}$-algebra homomorphism
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}\hookrightarrow M_8(\mathbb{R}),
\qquad
L_{q_0+\varepsilon q_1}=\begin{pmatrix}L_{q_0}&0\\L_{q_1}&L_{q_0}\end{pmatrix},
$$
where $L_{q_0}\in M_4(\mathbb{R})$ is the quaternion left-regular matrix.

*Proof.* This is the block form of *Dual-Quaternion Linear Representations*; injectivity follows from $L_q(1)=q$.

**Proposition (trace and determinant).** For $L_q$,
$$
\operatorname{tr}(L_q)=2\operatorname{tr}(L_{q_0})=4\operatorname{Sc}(q_0),\qquad
\det(L_q)=\det(L_{q_0})^2=\langle q_0\rangle^2.
$$

*Proof.* The block matrix is upper triangular with two diagonal blocks $L_{q_0}$; the quaternion left regular matrix has trace $4\operatorname{Sc}(q_0)$ and determinant $\langle q_0\rangle$.

**Corollary.** $L_q$ is invertible iff $q_0\neq0$, and then $\det(L_q)>0$.

## The $4\times4$ Matrices over $\mathbb{C}_{\mathrm{dln}}$

**Theorem.** The same construction over $\mathbb{C}_{\mathrm{dln}}$ gives an embedding
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}\hookrightarrow M_4(\mathbb{C}_{\mathrm{dln}}),
$$
the image consisting of the matrices of the quaternion left regular form with entries in $\mathbb{C}_{\mathrm{dln}}$.

*Proof.* The basis $(1,e_1,e_2,e_3)$ is free over $\mathbb{C}_{\mathrm{dln}}$; the left multiplication by $q$ is $\mathbb{C}_{\mathrm{dln}}$-linear of rank four.

## Comparison with the Biquaternions

**Proposition.** The biquaternion algebra $\mathbb{B}$ is isomorphic to $M_2(\mathbb{C})$, a simple algebra of real dimension eight with a faithful $2\times2$ complex representation. The dual quaternion algebra is not simple: its radical $\varepsilon\mathbb{H}$ is a nonzero two-sided ideal, and it has no irreducible representation of complex dimension two; its irreducible real representation is the four-dimensional quaternion representation of the quotient $\mathbb{H}$.

*Proof.* The quotient of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ by its radical is $\mathbb{H}$, whose irreducible real module is $\mathbb{H}$ of dimension four; a simple module annihilated by the radical is a module over $\mathbb{H}$. The biquaternion isomorphism is the standard one $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$.

## Summary

The left regular representation embeds $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ in $M_8(\mathbb{R})$ as $\begin{pmatrix}L_{q_0}&0\\L_{q_1}&L_{q_0}\end{pmatrix}$ and in $M_4(\mathbb{C}_{\mathrm{dln}})$; the trace is $4\operatorname{Sc}(q_0)$ and the determinant is $\langle q_0\rangle^2$. Unlike the biquaternion algebra $M_2(\mathbb{C})$, the dual quaternion algebra is local and its only irreducible real module is the four-dimensional quaternion module of the quotient.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $L_{q_0}\in M_4(\mathbb{R})$ | Quaternion left regular block |
| $\operatorname{tr}(L_q)=4\operatorname{Sc}(q_0)$ | Trace |
| $\det(L_q)=\langle q_0\rangle^2$ | Determinant |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
