# __The Antilinear Maps on $\mathbb{C}^{3}$__

## Introduction

This article treats the $\mathbb{C}$-antilinear operators on the complex three-dimensional space: the condition $TJ=-JT$, the representation $T=SJ$ with $S$ complex-linear, the real dimension of the space of antilinear maps, the decomposition of the real endomorphism algebra, the composition rules, and the conjugate dual.

The space and the element are *The Complex Three-Dimensional Space*; the operator $J$ is *The Complex Structure $J$ on $\mathbb{C}^{3}$*; the complex-linear operators are *The Endomorphisms of $\mathbb{C}^{3}$*. The general theory of semilinear maps is *Semilinear Maps*; the conjugate dual is recalled in *The Dual of $\mathbb{C}^{3}$ and the Sesquilinear Pairing*.

**The central statement is the splitting of the real endomorphism algebra.** Every real-linear operator is uniquely a sum of a complex-linear and an antilinear operator:
$$
\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})=\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^{3},\mathbb{C}^{3}),
$$
with each summand of real dimension $18$.

## Definition and the Criterion

**An antilinear operator is additive and satisfies $T(\lambda Q)=\bar\lambda T(Q)$; equivalently it anticommutes with $J$.**

**Definition.** Let $V=\mathbb{C}^{3}$. A map $T:V\to V$ is **$\mathbb{C}$-antilinear** when it is additive and
$$
T(\lambda Q)=\bar\lambda\,T(Q)\qquad\text{for all }\lambda\in\mathbb{C},\ Q\in V.
$$
Every antilinear map is $\mathbb{R}$-linear.

**Proposition (the commutation criterion).** A real-linear map $T$ is antilinear if and only if
$$
TJ=-JT.
$$

*Proof.* Antilinearity applied to $\lambda=i$ gives $T(iQ)=-iT(Q)$, that is $TJ=-JT$. Conversely, if $TJ=-JT$, then for $\lambda=a+ib$,
$$
T(\lambda Q)=T(aQ+ibQ)=aT(Q)+bT(iQ)=aT(Q)-ibT(Q)=\bar\lambda T(Q),
$$
using real-linearity.

**Proposition (the representation $SJ$).** Every antilinear $T$ is uniquely
$$
T=S\circ J,\qquad S\in\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3}).
$$

*Proof.* Put $S=-TJ$. Since $J$ and $T$ are real-linear, $S$ is real-linear; and $SJ=-TJJ=T$, while $S$ commutes with $J$:
$$
JS=-JTJ=(-TJ)J=SJ,
$$
using $TJ=-JT$ and $J^2=-I$. Thus $S$ is complex-linear and $T=SJ$. Uniqueness: $SJ=0$ implies $S=0$.

**Remark (the coordinate form).** In the standard basis, the general antilinear map is
$$
T(Q)=M\overline{Q},\qquad M\in\mathsf{M}_3(\mathbb{C}),\qquad \overline{Q}=(\overline{Q_1},\overline{Q_2},\overline{Q_3}).
$$
The matrix $M$ is the matrix of the complex-linear operator $S$ in $T=S\circ\bar{\cdot}$, where $\bar{\cdot}$ is the coordinate conjugation; after identifying $\bar{\cdot}$ with a real-linear involution, $M$ runs over all complex matrices.

## The Space of Antilinear Maps

**The antilinear maps form a real subspace of real dimension $18$ inside $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})\cong\mathsf{M}_6(\mathbb{R})$, of real dimension $36$.**

**Theorem (dimension and splitting).** Let $\operatorname{Hom}_{\bar{\mathbb{C}}}(V,V)$ be the set of antilinear maps. Then
$$
\dim_{\mathbb{R}}\operatorname{Hom}_{\bar{\mathbb{C}}}(V,V)=18,
\qquad
\operatorname{End}_{\mathbb{R}}(V)=\operatorname{End}_{\mathbb{C}}(V)\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(V,V),
\qquad
36=18+18.
$$

*Proof.* The map $S\mapsto SJ$ is a real-linear bijection from $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\cong\mathsf{M}_3(\mathbb{C})$ onto the antilinear maps: it is injective by uniqueness of $S$ and surjective by the representation proposition, and it respects real-linear combinations. Since $\mathsf{M}_3(\mathbb{C})$ has real dimension $2\cdot9=18$, so does $\operatorname{Hom}_{\bar{\mathbb{C}}}$. Every real-linear $T$ splits uniquely as
$$
T=\tfrac12(T-JTJ)+\tfrac12(T+JTJ)=T_++T_-,
$$
with $T_+$ complex-linear and $T_-$ antilinear; hence the direct sum.

**Proposition (composition rules).** For $S_1,S_2$ complex-linear and $T_1,T_2$ antilinear:
- $S_1T_1$ and $T_1S_1$ are antilinear;
- $T_1T_2$ is complex-linear;
- in matrices, if $T_1(Q)=M_1\bar Q$ and $T_2(Q)=M_2\bar Q$, then $(T_1T_2)(Q)=M_1\bar M_2\,Q$.

*Proof.* The signs of $J$ add under composition: $S_1(T_1J)=S_1(-JT_1)=-J(S_1T_1)$, $(T_1S_1)J=T_1(JS_1)=T_1(-S_1J)=-(T_1S_1)J$, and $(T_1T_2)J=T_1(-JT_2)=JT_1T_2$. The matrix formula is direct: $M_1\overline{M_2\bar Q}=M_1\bar M_2Q$.

**Remark (the antilinear maps are a real subspace, not an algebra).** The set of antilinear maps is not closed under scalar multiplication by complex numbers: multiplying an antilinear map by $\bar\lambda$ instead of $\lambda$ preserves the class. It is a complex vector space only under the twisted scalar action $(\lambda\cdot T)(Q)=\bar\lambda T(Q)$.

## The Conjugate Dual

**The antilinear maps $V\to\mathbb{C}$ are the conjugate dual $\overline{V}^{*}$, of complex dimension $3$ and real dimension $6$.**

**Proposition (the conjugate dual).** A conjugate-linear form $\eta:V\to\mathbb{C}$ is $\eta=\ell\circ\bar{\cdot}$ with $\ell\in V^{*}$ unique; the antilinear functionals form a complex vector space $\overline{V}^{*}$ of complex dimension $3$ under the twisted scalar multiplication $(\lambda\cdot\eta)(Q)=\bar\lambda\eta(Q)$.

*Proof.* The map $\eta\mapsto\eta\circ J$ is complex-linear from $\overline{V}^{*}$ to $V^{*}$ and is bijective by the same argument as above; hence the dimension is $3$ over $\mathbb{C}$.

**Proposition (the sesquilinear pairing).** The sesquilinear forms on $V$ are the complex-bilinear maps $V\times\overline{V}\to\mathbb{C}$; in coordinates $S(Q,R)=Q^{\mathsf T}G\bar R$ with $G\in\mathsf{M}_3(\mathbb{C})$, and this gives an identification
$$
\operatorname{Sesq}(V)\cong V^{*}\otimes\overline{V}^{*},
\qquad \dim_{\mathbb{C}}=9.
$$

*Proof.* A sesquilinear form is linear in the first slot for every fixed second argument, hence a family of conjugate-linear forms in the second argument; the matrix of coefficients $G_{jk}$ gives the displayed formula and the tensor identification.

## Summary

- A real-linear $T$ is antilinear iff $TJ=-JT$; every antilinear $T$ is uniquely $T=SJ$ with $S$ complex-linear.
- The antilinear maps form a real space of dimension $18$; in matrix form $T(Q)=M\bar Q$.
- $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})=\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(\mathbb{C}^{3},\mathbb{C}^{3})$, of real dimensions $36=18+18$.
- The antilinear functionals form the conjugate dual $\overline{V}^{*}$, of complex dimension $3$; the sesquilinear forms form $V^{*}\otimes\overline{V}^{*}$, of complex dimension $9$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $T(\lambda Q)=\bar\lambda T(Q)$ | the antilinear law |
| $TJ=-JT$ | the commutation criterion for antilinearity |
| $T=SJ$ | the representation by a complex-linear operator |
| $\operatorname{Hom}_{\bar{\mathbb{C}}}(V,V)$ | the antilinear operators |
| $\overline{V}^{*}$ | the conjugate dual, $\{\text{conjugate-linear }V\to\mathbb{C}\}$ |

## Further Reading

- [The Complex Structure $J$ on $\mathbb{C}^{3}$](the-complex-structure-j-on-c3.html), for the commutation criterion.
- [The Endomorphisms of $\mathbb{C}^{3}$](the-endomorphisms-of-c3.html), for the complex-linear operators.
- [The Dual of $\mathbb{C}^{3}$ and the Sesquilinear Pairing](the-dual-of-c3-and-the-sesquilinear-pairing.html), for the conjugate dual and the sesquilinear forms.
