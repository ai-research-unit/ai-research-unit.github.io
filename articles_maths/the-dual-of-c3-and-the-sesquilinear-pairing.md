# __The Dual of $\mathbb{C}^{3}$ and the Sesquilinear Pairing__

## Introduction

This article treats the dual of the complex three-dimensional space, the natural pairing between the space and its dual, the conjugate dual, the identification of the space with its dual through the Hermitian form, and the transpose and adjoint of an operator.

The space and the basis are *The Complex Three-Dimensional Space*; the operator $J$ is *The Complex Structure $J$ on $\mathbb{C}^{3}$*; the general sesquilinear forms are *The Sesquilinear Forms on $\mathbb{C}^{3}$*; the operators are *The Endomorphisms of $\mathbb{C}^{3}$*. The general theory of the dual and the conjugate dual is *The Dual Space*, *The Conjugate Dual* and *Semilinear Maps*.

## The Dual Space

**The dual of $\mathbb{C}^{3}$ is the space of complex-linear forms on it; it has complex dimension $3$ and real dimension $6$.**

**Definition.** The **dual space** is
$$
V^{*}=\operatorname{Hom}_{\mathbb{C}}(V,\mathbb{C}),\qquad V=\mathbb{C}^{3}.
$$
The **dual basis** $\ell^{1},\ell^{2},\ell^{3}$ is defined by
$$
\ell^{j}(Q)=Q_j,\qquad \ell^{j}(e_k)=\delta^{j}_{k}.
$$
Every element of $V^{*}$ is $\sum_j \ell_j\ell^{j}$ with $\ell_j\in\mathbb{C}$.

**Proposition (dimension and basis).** $\dim_{\mathbb{C}}V^{*}=3$ and $\dim_{\mathbb{R}}V^{*}=6$; the dual basis is a complex basis and $\ell^{j},i\ell^{j}$ is a real basis.

*Proof.* A linear form is determined by its values on a basis, with arbitrary complex values, so the dual basis is a basis of $V^{*}$; the real dimension doubles as for $V$.

**Definition.** The **natural pairing** is
$$
\langle\cdot,\cdot\rangle:V^{*}\times V\longrightarrow\mathbb{C},\qquad \langle\ell,Q\rangle=\ell(Q).
$$
It is bilinear over $\mathbb{C}$ and nondegenerate in each slot: a form vanishing on all vectors is zero, and a vector annihilated by all forms is zero.

**Proposition (the annihilator).** For a subspace $W\subset V$, the annihilator $W^{\circ}=\{\ell:\ell(W)=0\}$ has dimension $3-\dim W$, and $(W^{\circ})^{\circ}=W$ under $V^{**}=V$.

*Proof.* This is the dimension formula of *The Subspaces of $\mathbb{C}^{3}$*.

## The Conjugate Dual and the Sesquilinear Pairing

**A sesquilinear pairing pairs the space with its conjugate dual, or equivalently with the dual through a conjugate-linear identification.**

**Definition.** The **conjugate vector space** $\overline{V}$ is the same abelian group with the scalar multiplication $\lambda\cdot_{\overline{\mathbb{C}}}Q=\bar\lambda Q$. The **conjugate dual** is
$$
\overline{V}^{*}=\operatorname{Hom}_{\mathbb{C}}(\overline{V},\mathbb{C})=\{\text{conjugate-linear forms }V\to\mathbb{C}\}.
$$

**Proposition (the identification with the dual).** The map $\overline{V}\to V$, $Q\mapsto\bar Q$, is conjugate-linear and identifies $\overline{V}$ with $V$; consequently a conjugate-linear form $\eta$ on $V$ is $\eta=\ell\circ\bar{\cdot}$ for a unique $\ell\in V^{*}$. In basis terms,
$$
\eta(Q)=\sum_j \ell_j\overline{Q_j}.
$$

*Proof.* The conjugation $\overline{Q}$ conjugates the coordinates and is additive and conjugate-linear. Composing a complex-linear form with the conjugation gives a conjugate-linear form, and every conjugate-linear form arises so.

**Definition.** A **sesquilinear form** on $V$ is a map $S:V\times V\to\mathbb{C}$ linear in the first slot and conjugate-linear in the second:
$$
S(\lambda Q_1+\mu Q_2,R)=\lambda S(Q_1,R)+\mu S(Q_2,R),\qquad S(Q,\lambda R_1+\mu R_2)=\bar\lambda S(Q,R_1)+\bar\mu S(Q,R_2).
$$
Its **Gram matrix** is $G_{jk}=S(e_j,e_k)$, and
$$
S(Q,R)=\sum_{j,k}Q_j G_{jk}\overline{R_k}=Q^{\mathsf T}G\bar R.
$$

**Remark (sesquilinear against bilinear).** A form that is linear in the second slot and sesquilinear in the first is zero: indeed $S(Q,iR)=-iS(Q,R)$ by sesquilinearity and $S(Q,iR)=iS(Q,R)$ by linearity, hence $S(Q,R)=0$. The sesquilinear pairing and the bilinear pairing are different structures on the same space.

## The Hermitian Identification and the Adjoint

**The standard Hermitian form identifies the space with its dual and with its conjugate dual; the adjoint is the transpose with respect to that identification.**

**Definition.** The **Hermitian identification** is
$$
\flat:V\longrightarrow V^{*},\qquad Q\longmapsto H(\cdot,Q),
$$
where $H(R,Q)=\sum_j R_j\overline{Q_j}$. In coordinates, $\flat(Q)=\sum_j\overline{Q_j}\,e^{j}$.

**Proposition (the identification is conjugate-linear and bijective).** The map $\flat$ is conjugate-linear, bijective, and satisfies $\flat(Q)(R)=H(R,Q)$; in coordinates the inverse sends $\ell=\sum\ell_j e^{j}$ to the vector with coordinates $Q_j=\overline{\ell_j}$.

*Proof.* For fixed $Q$ the expression $R\mapsto H(R,Q)$ is complex-linear in $R$, so $\flat(Q)\in V^{*}$. If $Q$ is multiplied by $\lambda$, then $H(R,\lambda Q)=\bar\lambda H(R,Q)$, so $\flat(\lambda Q)=\bar\lambda\flat(Q)$ and the map is conjugate-linear. Its matrix is the conjugate of the identity, hence it is bijective, and the inverse reads the coordinates as $Q_j=\overline{\ell_j}$.

**Definition.** Let $A:V\to V$ be complex-linear. The **transpose** $A^{\mathsf T}:V^{*}\to V^{*}$ is defined by $A^{\mathsf T}\ell=\ell\circ A$. The **adjoint** $A^{\dagger}:V\to V$ is defined by
$$
H(AQ,R)=H(Q,A^{\dagger}R)\qquad\text{for all }Q,R\in V.
$$

**Proposition (the matrix form).** In the standard complex basis, $A$ has a matrix $M$, the transpose has matrix $M^{\mathsf T}$, and the adjoint has matrix $M^{\dagger}=\overline{M^{\mathsf T}}$.

*Proof.* $\ell\circ A$ has matrix $M^{\mathsf T}\ell$; for the adjoint, writing $H(Q,R)=Q^{\mathsf T}\bar R$, the identity $(MQ)^{\mathsf T}\bar R=Q^{\mathsf T}\overline{M^{\dagger}R}$ gives $M^{\mathsf T}\bar R=\overline{M^{\dagger}}\,\bar R$ for all $R$, hence $M^{\dagger}=\overline{M^{\mathsf T}}$.

**Remark (the three identifications).** The space $V$ is identified with its dual $V^{*}$ through $H(\cdot,Q)$ by a conjugate-linear map, and with its conjugate dual through $H(Q,\cdot)$ by a complex-linear map; the transpose is the dual map, and the adjoint is the composite of the transpose with the Hermitian identification. In the presence of the bilinear form $B$ instead of $H$, the identification $Q\mapsto B(Q,\cdot)$ is complex-linear and the transpose becomes the $B$-adjoint $M^{\mathsf T}$.

## Summary

- $V^{*}$ has dimension $3$ over $\mathbb{C}$ and $6$ over $\mathbb{R}$; the dual basis is $\ell^{1},\ell^{2},\ell^{3}$.
- The annihilator satisfies $\dim W+\dim W^{\circ}=3$.
- The conjugate dual is the space of conjugate-linear forms; a sesquilinear form is linear in the first slot and conjugate-linear in the second, with Gram matrix $G$ and $S(Q,R)=Q^{\mathsf T}G\bar R$.
- The Hermitian form identifies $V$ with $V^{*}$; the adjoint of a matrix is $M^{\dagger}=\overline{M^{\mathsf T}}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\ell^{j}$ | dual basis, $\ell^{j}(Q)=Q_j$ |
| $\langle\ell,Q\rangle=\ell(Q)$ | the natural pairing |
| $\overline{V}^{*}$ | the conjugate dual |
| $G_{jk}=S(e_j,e_k)$ | the Gram matrix of a sesquilinear form |
| $A^{\dagger}=\overline{A^{\mathsf T}}$ | the adjoint |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Sesquilinear Forms on $\mathbb{C}^{3}$](the-sesquilinear-forms-on-c3.html), for the general theory of sesquilinear forms.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^{3}$](the-adjoint-and-the-spectral-theorem-on-c3.html), for the adjoint and the spectral theorem.
