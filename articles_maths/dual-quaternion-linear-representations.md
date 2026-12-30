# __Dual-Quaternion Linear Representations__

## Introduction

The dual quaternion algebra acts on itself on the left and on the right, giving two faithful linear representations by $8\times8$ real matrices. This article describes them, their ranks and their reductions modulo the radical.

## The Regular Representations

**Definition.** For $p\in\mathbb{C}_{\mathrm{dln}}\mathbb{H}$,
$$
L_p(q)=pq,\qquad R_p(q)=qp,
$$
the **left** and **right regular representations** as $\mathbb{R}$-linear endomorphisms of the eight-dimensional space.

**Proposition.** $L$ and $R$ are injective algebra homomorphisms
$$
L:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to\operatorname{End}_{\mathbb{R}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H}),\qquad
R:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to\operatorname{End}_{\mathbb{R}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H})^{\mathrm{op}}.
$$
Each has rank $8$ over $\mathbb{R}$.

*Proof.* $L_pL_q=L_{pq}$ and $R_pR_q=R_{qp}$; injectivity because $L_p(1)=p$ and $R_p(1)=p$; the rank is the dimension of the domain, eight.

**Proposition (the block form).** With the decomposition $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}\oplus\varepsilon\mathbb{H}$,
$$
L_{p_0+\varepsilon p_1}=\begin{pmatrix}L_{p_0}&0\\L_{p_1}&L_{p_0}\end{pmatrix},
\qquad
R_{p_0+\varepsilon p_1}=\begin{pmatrix}R_{p_0}&0\\R_{p_1}&R_{p_0}\end{pmatrix}.
$$

*Proof.* Apply the product formula to $(q_0,q_1)$: the primary part is $p_0q_0$ and the dual part $p_1q_0+p_0q_1$; in blocks this is the displayed matrix.

**Proposition (the intertwiner).** The left and right representations commute:
$$
L_pR_q=R_qL_p\qquad\text{for all }p,q.
$$

*Proof.* Both sides map $r$ to $prq$.

## Reduction and Irreducibility

**Proposition.** Modulo the radical, $L$ and $R$ reduce to the left and right regular representations of $\mathbb{H}$ on itself. As real representations, $\mathbb{H}$ is irreducible of dimension four and the left regular representation of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is a nonsplit extension of two copies of the quaternion representation.

*Proof.* The quotient map $q_0+\varepsilon q_1\mapsto q_0$ intertwines the representations; the block matrix is upper triangular with diagonal blocks $L_{p_0}$; the extension is nonsplit because a section would give an algebra homomorphism into the radical as in *Dual Quaternions as a Vector Space over $\mathbb{R}$*.

## Summary

The left and right regular representations are injective algebra homomorphisms into the $8\times8$ real matrices, given in block form by $\begin{pmatrix}L_{p_0}&0\\L_{p_1}&L_{p_0}\end{pmatrix}$ and its right counterpart. They commute and reduce modulo the radical to the regular representations of $\mathbb{H}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $L_p$, $R_p$ | Left and right multiplication |
| $L_{p_0}$ | Quaternion left regular block |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
