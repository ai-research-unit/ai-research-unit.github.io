# __The Sesquilinear Forms on $\mathbb{C}^{3}$__

## Introduction

This article treats the general sesquilinear forms on the complex three-dimensional space: their linearity properties, their matrices, the Hermitian and skew-Hermitian forms, nondegeneracy, the standard Hermitian form, the unitary group, and the bijection between sesquilinear forms and complex-linear endomorphisms through the standard Hermitian form.

The space and the basis are *The Complex Three-Dimensional Space*; the dual and the conjugate dual are *The Dual of $\mathbb{C}^{3}$ and the Sesquilinear Pairing*; the coordinate Hermitian form is developed in *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*. The operators are *The Endomorphisms of $\mathbb{C}^{3}$*; the general theory is *Sesquilinear Forms* and *Hermitian Forms*.

**The dimensions are the first fact.** The sesquilinear forms form a complex vector space of complex dimension $9$ and real dimension $18$; the Hermitian forms form a real subspace of real dimension $9$; the skew-Hermitian forms are the second real subspace, of real dimension $9$. The standard Hermitian form $H$ identifies the space of endomorphisms $\mathsf{M}_3(\mathbb{C})$ with the space of sesquilinear forms by $A\mapsto S_A(Q,R)=H(AQ,R)$.

## General Sesquilinear Forms

**A sesquilinear form is linear in the first argument and conjugate-linear in the second; it is determined by a $3\times3$ complex matrix.**

**Definition.** Let $V=\mathbb{C}^{3}$. A **sesquilinear form** is a map $S:V\times V\to\mathbb{C}$ such that
$$
S(\lambda Q_1+\mu Q_2,R)=\lambda S(Q_1,R)+\mu S(Q_2,R),
$$
$$
S(Q,\lambda R_1+\mu R_2)=\bar\lambda S(Q,R_1)+\bar\mu S(Q,R_2).
$$
The **Gram matrix** of $S$ is the matrix $G_{jk}=S(e_j,e_k)$.

**Theorem (matrix representation).** For all $Q,R\in\mathbb{C}^{3}$,
$$
S(Q,R)=\sum_{j,k=1}^{3}Q_jG_{jk}\overline{R_k}=Q^{\mathsf T}G\bar R.
$$
The map $S\mapsto G$ is a bijection between sesquilinear forms and $\mathsf{M}_3(\mathbb{C})$; hence the space of sesquilinear forms has complex dimension $9$ and real dimension $18$.

*Proof.* Expanding $Q=\sum_jQ_je_j$, $R=\sum_kR_ke_k$ in the definition gives the displayed formula. Conversely every matrix $G$ defines a sesquilinear form by that formula, and the entries $G_{jk}$ are recovered as $S(e_j,e_k)$.

**Proposition (the action of $J$).** The complex structure acts on the arguments by $JQ=iQ$, $JR=iR$; a sesquilinear form satisfies
$$
S(JQ,R)=iS(Q,R),\qquad S(Q,JR)=-iS(Q,R),\qquad S(JQ,JR)=S(Q,R).
$$

*Proof.* This is the definition read on the scalar $i$: the first slot is complex-linear and the second is conjugate-linear.

## Hermitian and Skew-Hermitian Forms

**The Hermitian forms correspond to Hermitian matrices and form a real space of dimension $9$; the skew-Hermitian forms correspond to skew-Hermitian matrices and form another real space of dimension $9$.**

**Definition.** A sesquilinear form $S$ is **Hermitian** when
$$
S(Q,R)=\overline{S(R,Q)}\qquad\text{for all }Q,R,
$$
and **skew-Hermitian** when $S(Q,R)=-\overline{S(R,Q)}$.

**Proposition (the matrix criterion).** A sesquilinear form is Hermitian if and only if its Gram matrix satisfies $G=G^{\dagger}=\overline{G^{\mathsf T}}$; it is skew-Hermitian if and only if $G=-G^{\dagger}$.

*Proof.* $S(Q,R)=\overline{S(R,Q)}$ reads $Q^{\mathsf T}G\bar R=\overline{R^{\mathsf T}G\bar Q}=Q^{\mathsf T}G^{\dagger}\bar R$ for all $Q,R$, which is $G=G^{\dagger}$. For a Hermitian matrix, the diagonal entries are real and the entries above the diagonal are arbitrary complex, so the real dimension is $3+2\cdot3=9$. For skew-Hermitian matrices the diagonal entries are pure imaginary, again three real parameters, and the entries above the diagonal are arbitrary complex, so the real dimension is also $9$.

**Remark (the decomposition).** Every sesquilinear form is uniquely
$$
S=\tfrac12(S+S^{\dagger})+\tfrac12(S-S^{\dagger}),
$$
a Hermitian part plus a skew-Hermitian part; the two real spaces are complementary of real dimensions $9$ and $9$.

**Remark (the relation to the bilinear forms).** A bilinear complex form is linear in both slots; a sesquilinear form is linear in the first and conjugate-linear in the second. Neither class contains the other: a form that is linear in the second slot and sesquilinear in the first vanishes, since $S(Q,iR)=iS(Q,R)$ by bilinearity and $-iS(Q,R)$ by sesquilinearity.

## Nondegeneracy and the Standard Hermitian Form

**A sesquilinear form is nondegenerate when its Gram matrix is invertible; the standard Hermitian form has Gram matrix $I_3$ and defines the positive-definite Hermitian geometry of the space.**

**Definition.** A sesquilinear form $S$ is **nondegenerate** when $S(Q,R)=0$ for all $R$ implies $Q=0$.

**Proposition (nondegeneracy and the matrix).** $S$ is nondegenerate if and only if $G$ is invertible; the radical $\{Q:S(Q,R)=0\ \forall R\}$ is the kernel of the linear map with matrix $G^{\mathsf T}$.

*Proof.* The condition $S(Q,R)=0$ for all $R$ is $Q^{\mathsf T}G=0$, that is $G^{\mathsf T}Q=0$ in column form; this vanishes only for $Q=0$ exactly when $\det G\neq0$.

**Definition.** The **standard Hermitian form** is
$$
H(Q,R)=\sum_{j=1}^{3}Q_j\overline{R_j}=Q^{\mathsf T}\bar R,
\qquad G=I_3.
$$
It is Hermitian, positive definite: $H(Q,Q)=\sum_j\lvert Q_j\rvert^2>0$ for $Q\neq0$, hence nondegenerate. Its norm is $\lVert Q\rVert=H(Q,Q)^{1/2}$.

**Proposition (the Cauchy–Schwarz inequality).** For all $Q,R$,
$$
\lvert H(Q,R)\rvert^2\le H(Q,Q)\,H(R,R),
$$
with equality if and only if $Q$ and $R$ are linearly dependent over $\mathbb{C}$.

*Proof.* For $\lambda\in\mathbb{C}$ one has $H(Q+\lambda R,Q+\lambda R)\ge0$; taking $\lambda=-H(R,Q)/H(R,R)$ and multiplying by $H(R,R)$ gives the inequality; equality forces $Q+\lambda R=0$.

**Definition.** The **unitary group** of $H$ is
$$
\mathrm{U}(3)=\{U\in\mathsf{M}_3(\mathbb{C}):H(UQ,UR)=H(Q,R)\ \forall Q,R\}=\{U:U^{\dagger}U=I_3\}.
$$
It has real dimension $9$; the **special unitary group** $\mathrm{SU}(3)=\{U\in\mathrm{U}(3):\det U=1\}$ has real dimension $8$.

*Proof of the dimension.* The condition $U^{\dagger}U=I_3$ gives $9$ real equations on the $18$ real coordinates of $U$; the differential at the identity is the skew-Hermitian matrices, of real dimension $9$, so the group has real dimension $9$. The determinant on $\mathrm{U}(3)$ has values in the unit circle, of real dimension $1$, and its derivative at the identity is the trace on skew-Hermitian matrices, nonzero; hence $\mathrm{SU}(3)$ has real dimension $8$.

## The Bijection with the Endomorphisms

**The standard Hermitian form identifies the space of complex-linear endomorphisms with the space of sesquilinear forms; Hermitian operators correspond to Hermitian forms and skew-Hermitian operators to skew-Hermitian forms.**

**Theorem (the bijection).** For each complex-linear $A$, define
$$
S_A(Q,R)=H(AQ,R).
$$
The map $A\mapsto S_A$ is an isomorphism of real vector spaces
$$
\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\xrightarrow{\ \sim\ }\operatorname{Sesq}(\mathbb{C}^{3}),
\qquad 18=\dim_{\mathbb{R}}\operatorname{Sesq}(\mathbb{C}^{3}),
$$
and the Gram matrix of $S_A$ is $G=A^{\mathsf T}$ (where $A$ is the matrix of $A$ in the standard basis).

*Proof.* The map is real-linear and injective: if $H(AQ,R)=0$ for all $Q,R$, then $AQ=0$ for all $Q$, so $A=0$. Both spaces have real dimension $18$, so it is surjective. The matrix statement is $S_A(Q,R)=(AQ)^{\mathsf T}\bar R=Q^{\mathsf T}A^{\mathsf T}\bar R$, so $G_{jk}=S_A(e_j,e_k)=A_{kj}$.

**Corollary (Hermitian and skew-Hermitian).** $S_A$ is Hermitian if and only if $A$ is Hermitian ($A^{\dagger}=A$); $S_A$ is skew-Hermitian if and only if $A$ is skew-Hermitian ($A^{\dagger}=-A$); $S_A$ is nondegenerate if and only if $A$ is invertible.

*Proof.* The Gram matrix of $S_A$ is $G=A^{\mathsf T}$, and $G^{\dagger}=\overline{G^{\mathsf T}}=\bar A$. The condition $G=G^{\dagger}$ is therefore $A^{\mathsf T}=\bar A$, that is $A=A^{\dagger}$; the condition $G=-G^{\dagger}$ is $A^{\mathsf T}=-\bar A$, that is $A=-A^{\dagger}$. Nondegeneracy is $\det G=\det A\neq0$.

**Remark (the other slot).** The same form $H$ gives a second bijection by $A\mapsto S'_A(Q,R)=H(Q,AR)$; the two bijections differ by the transpose and are used according to the convention for linearity in the second slot. With the convention of this category (linear in the first slot, conjugate-linear in the second), the first bijection is the one used.

## Summary

- The sesquilinear forms form a complex space of dimension $9$ and real dimension $18$, with $S(Q,R)=Q^{\mathsf T}G\bar R$.
- The Hermitian forms correspond to $G=G^{\dagger}$ and form a real space of dimension $9$; the skew-Hermitian forms correspond to $G=-G^{\dagger}$ and form another real space of dimension $9$.
- The standard Hermitian form $H(Q,R)=\sum_j Q_j\bar R_j$ is positive definite with Gram matrix $I_3$; its isometry group is $\mathrm{U}(3)$ of real dimension $9$, with $\mathrm{SU}(3)$ of real dimension $8$.
- $A\mapsto S_A(Q,R)=H(AQ,R)$ identifies $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})$ with the sesquilinear forms, carrying Hermitian operators to Hermitian forms.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S(Q,R)=Q^{\mathsf T}G\bar R$ | a sesquilinear form and its Gram matrix |
| $G^{\dagger}=\bar G^{\mathsf T}$ | the conjugate transpose |
| $G=G^{\dagger}$ | the Hermitian condition on the matrix |
| $H(Q,R)=\sum_j Q_j\bar R_j$ | the standard Hermitian form |
| $S_A(Q,R)=H(AQ,R)$ | the form associated with the operator $A$ |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Dual of $\mathbb{C}^{3}$ and the Sesquilinear Pairing](the-dual-of-c3-and-the-sesquilinear-pairing.html), for the conjugate dual and the sesquilinear pairing.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^{3}$](the-adjoint-and-the-spectral-theorem-on-c3.html), for the adjoint and the spectral theorem.
- [The Classical Groups of $\mathbb{C}^{3}$](the-classical-groups-of-c3.html), for the unitary and orthogonal groups.
