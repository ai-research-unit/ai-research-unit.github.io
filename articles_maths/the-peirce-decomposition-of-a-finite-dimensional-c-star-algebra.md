# __The Peirce Decomposition of a Finite-Dimensional C*-Algebra__

## Introduction

A complete family of orthogonal projections cuts a finite-dimensional $\mathrm{C}^{*}$-algebra into blocks. For $A=M_n(\mathbb C)$ and a family of $n$ rank-one projections the blocks are the $n^{2}$ matrix-unit lines. For a general family, and for a direct sum of matrix blocks, the blocks are rectangular Hom spaces and their dimensions are the products of the ranks of the projections. This article states the decomposition, proves the dimension formula, and identifies the diagonal subalgebra that the series calls the reduced layer.

**Question.** Given a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ and a chosen complete orthogonal family $\{P_k\}$, what is the decomposition of $A$ into the corners $P_kAP_l$, and what are their dimensions?

**Answer.** $A=\bigoplus_{k,l}P_kAP_l$. Writing $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ and $r_{k,i}=\operatorname{rank}(z_iP_k)$, the corner $P_kAP_l$ has complex dimension $\sum_i r_{k,i}r_{l,i}$, and the diagonal corner $P_kAP_k$ is isomorphic to $\bigoplus_iM_{r_{k,i}}(\mathbb C)$. The diagonal sum $D_P=\bigoplus_kP_kAP_k$ is the reduced layer of [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html).

**The family is data.** The algebra alone carries no preferred complete family. A family is a choice of orthogonal decomposition of the unit; different families give different decompositions of the same algebra. The matrix case is developed in [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html) and [The Peirce Decomposition and the Corner Recursion of $M_n(\mathbb{C})$](the-peirce-decomposition-and-the-corner-recursion-of-mnc.html); this article is the finite-dimensional common form.

## The Family and the Corners

**Definition.** A **complete orthogonal family** in $A$ is a finite family $P_1,\dots,P_m$ of nonzero elements with
$$
P_k^{*}=P_k,\qquad P_k^{2}=P_k,\qquad P_kP_l=0\ (k\ne l),\qquad \sum_{k=1}^{m}P_k=1.
$$
The **Peirce corner** at $(k,l)$ is
$$
A_{kl}:=P_kAP_l=\{P_kXP_l:X\in A\}.
$$

**Theorem (Peirce decomposition).** For every complete orthogonal family,
$$
A=\bigoplus_{k,l=1}^{m}A_{kl}.
$$

*Proof.* For every $X\in A$,
$$
X=\Big(\sum_kP_k\Big)X\Big(\sum_lP_l\Big)=\sum_{k,l}P_kXP_l,
$$
so the corners span. If $\sum_{k,l}X_{kl}=0$ with $X_{kl}\in A_{kl}$, multiply on the left by $P_p$ and on the right by $P_q$: since $P_pP_k=\delta_{pk}P_p$ and $P_lP_q=\delta_{lq}P_l$, only the term $X_{pq}$ survives, so $X_{pq}=0$. The sum is direct. ∎

**Theorem (multiplication).** For all $k,l,m,n$,
$$
A_{kl}A_{mn}\subseteq\delta_{lm}A_{kn}.
$$
If $A=M_n(\mathbb C)$ and all the projections are nonzero, the inclusion is an equality when $l=m$:
$$
A_{kl}A_{ln}=A_{kn}.
$$

*Proof.* An element of $A_{kl}$ has the form $P_kXP_l$ and an element of $A_{mn}$ the form $P_mYP_n$; their product is $P_kX(P_lP_m)YP_n$, which vanishes for $l\ne m$ and lies in $A_{kn}$ for $l=m$. For the equality in the matrix case, choose nonzero maps in the corners and compose: every linear map $V_n\to V_k$ is a composition of a map $V_n\to V_l$ and a map $V_l\to V_k$ because the spaces are nonzero. ∎

**The diagonal sum.** Put
$$
D_P:=\bigoplus_{k=1}^{m}A_{kk}=\bigoplus_{k=1}^{m}P_kAP_k,
$$
the *reduced layer* in the sense fixed in [The Reduced Layer](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html).

**Proposition (the diagonal is a $*$-subalgebra).** $D_P$ is a unital $*$-subalgebra of $A$ with unit $1$.

*Proof.* Each $P_kAP_k$ is a $*$-subalgebra with unit $P_k$; the sum is direct because $P_kP_l=0$ for $k\ne l$; and $\sum_kP_k=1$ is its identity. ∎

## The Dimensions

Write the Wedderburn–Artin decomposition as
$$
A=\bigoplus_{i=1}^{s}M_{n_i}(\mathbb C),
$$
with minimal central projections $z_i$. For a projection $P$ put $P_i=z_iP$ and $r_i=\operatorname{rank}(P_i)$. For the family put
$$
P_{k,i}=z_iP_k,\qquad r_{k,i}=\operatorname{rank}(P_{k,i})\in\{0,1,\dots,n_i\}.
$$
For each block $i$, the $P_{k,i}$ are pairwise orthogonal projections in $M_{n_i}(\mathbb C)$ summing to $1$, so
$$
\sum_{k=1}^{m}r_{k,i}=n_i.
$$

**Theorem (the corner dimensions).** For every $k,l$,
$$
P_kAP_l\cong\bigoplus_{i=1}^{s}\operatorname{Hom}(V_{l,i},V_{k,i}),
\qquad
\dim_{\mathbb C}(P_kAP_l)=\sum_{i=1}^{s}r_{k,i}r_{l,i},
$$
where $V_{k,i}=\operatorname{im}P_{k,i}\subseteq\mathbb C^{n_i}$. In particular,
$$
P_kAP_k\cong\bigoplus_{i=1}^{s}M_{r_{k,i}}(\mathbb C),
\qquad
\dim_{\mathbb C}(P_kAP_k)=\sum_{i=1}^{s}r_{k,i}^{2},
$$
and
$$
\dim_{\mathbb C}D_P=\sum_{k=1}^{m}\sum_{i=1}^{s}r_{k,i}^{2}.
$$

*Proof.* In the $i$-th block, $P_{k,i}M_{n_i}(\mathbb C)P_{l,i}$ is the space of linear maps $\mathbb C^{n_i}\to\mathbb C^{n_i}$ of the form $P_{k,i}XP_{l,i}$; such a map factors through $V_{l,i}$ and has image in $V_{k,i}$, and every map $V_{l,i}\to V_{k,i}$ arises this way by extending it by zero to the orthogonal complements. Hence the block corner is $\operatorname{Hom}(V_{l,i},V_{k,i})$, of dimension $r_{k,i}r_{l,i}$. Taking the direct sum over $i$ gives the displayed formulas. For $k=l$ this is $\operatorname{End}(V_{k,i})\cong M_{r_{k,i}}(\mathbb C)$. ∎

**The matrix case.** If $A=M_n(\mathbb C)$ and $P_k$ has rank $r_k$, then
$$
\dim_{\mathbb C}A_{kl}=r_kr_l,\qquad P_kAP_k\cong M_{r_k}(\mathbb C).
$$
If every $P_k$ has rank one, then $m=n$ and each $A_{kl}$ is a complex line; the decomposition is the matrix-unit decomposition of [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html).

**Corollary (the diagonal is commutative exactly in the rank-one case).** $D_P$ is commutative if and only if $r_{k,i}\le1$ for all $k,i$; in that case
$$
D_P\cong\mathbb C^{\sum_i n_i}.
$$

*Proof.* The direct sum $\bigoplus_iM_{r_{k,i}}(\mathbb C)$ is commutative exactly when every $r_{k,i}\le1$. The number of one-dimensional summands is $\sum_{k,i:\,r_{k,i}=1}1=\sum_i n_i$ by $\sum_kr_{k,i}=n_i$. ∎

**Remark (the rank-one family).** For $A=M_n(\mathbb C)$ the rank-one family has $m=n$ projections and $D_P\cong\mathbb C^{n}$. It is a maximal abelian $*$-subalgebra: its commutant is itself. In this case the diagonal corners are the lines $\mathbb C P_k$, and the off-diagonal corners are the transition lines between the chosen lines.

**Remark (the off-diagonal corners are square-zero).** For $k\ne l$ every $x\in A_{kl}$ satisfies $x^{2}=0$ and $A_{kl}A_{lk}\subseteq A_{kk}$; the details and the centraliser criterion are in [The Off-Diagonal Corners, the Centraliser and the Labelling Datum](the-off-diagonal-corners-the-centraliser-and-the-labelling-datum.html).

**Remark (the off-diagonal corners are not ideals).** For $k\ne l$, $A_{kl}$ is a bimodule over the diagonal corners, not a two-sided ideal of $A$; multiplying an element of $A_{kl}$ by an element of $A_{lk}$ lands in $A_{kk}$. The decomposition is a decomposition of the vector space and of the module structure, not a direct-product decomposition of the algebra.

## The Algebra Chooses No Family

The decomposition depends on the family and not only on $A$. For $A=M_n(\mathbb C)$ the rank-one families are the orthonormal decompositions into $n$ lines; they form the homogeneous space of real dimension $n^{2}-n$ described in [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html). At $A=M_2(\mathbb C)$ the space is $\mathbb{RP}^{2}$, and the biquaternion axis $\vec u_{\mathrm r}\mapsto\vec u_{\mathrm r}$ is exactly the choice of one such family; see [The Reduced Informational Theory on Biquaternions](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html).

## Summary

- A Peirce family is a chosen complete orthogonal family $\{P_k\}$ in $A$.
- The Peirce decomposition is $A=\bigoplus_{k,l}P_kAP_l$, with corners $P_kAP_l$.
- For $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ and $r_{k,i}=\operatorname{rank}(z_iP_k)$, the corner $P_kAP_l$ has complex dimension $\sum_i r_{k,i}r_{l,i}$, and $P_kAP_k\cong\bigoplus_iM_{r_{k,i}}(\mathbb C)$.
- The reduced layer is $D_P=\bigoplus_kP_kAP_k$; it is commutative exactly when all $r_{k,i}\le1$, and then $D_P\cong\mathbb C^{\sum_i n_i}$.
- In the simple rank-one case $A=M_n(\mathbb C)$ the corners are lines and $D_P\cong\mathbb C^n$.
- The family is data; the algebra carries no canonical family.

## Summary of Notation

| symbol | meaning |
|---|---|
| $P_k$ | member of the complete orthogonal family |
| $A_{kl}=P_kAP_l$ | the Peirce corner |
| $D_P=\bigoplus_kP_kAP_k$ | the reduced layer |
| $z_i$ | minimal central projections of $A$ |
| $P_{k,i}=z_iP_k$ | block component of $P_k$ |
| $r_{k,i}=\operatorname{rank}P_{k,i}$ | rank of the block component |
| $V_{k,i}=\operatorname{im}P_{k,i}$ | the subspace selected in the $i$-th block |
| $M_{n_i}(\mathbb C)$ | the matrix blocks of $A$ |

## Further Reading

- [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html). The lead of the subcategory.
- [The Diagonal Projection as a Conditional Expectation](the-diagonal-projection-as-a-conditional-expectation.html). The projection onto the diagonal.
- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html). The unitaries that keep the corners.
- [The Boolean Algebra of $n$ Commuting Peirce Families](the-boolean-algebra-of-n-commuting-peirce-families.html). The joint record.
- [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html). The space of families.
- [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html). The rank-one matrix case.
- [The Peirce Decomposition and the Corner Recursion of $M_n(\mathbb{C})$](the-peirce-decomposition-and-the-corner-recursion-of-mnc.html). The corner recursion in the matrix algebra.
- [The Reduced Informational Theory on Biquaternions](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html). The $M_2(\mathbb C)$ instance.
