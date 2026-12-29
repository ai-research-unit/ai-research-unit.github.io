# __The Off-Diagonal Corners, the Centraliser and the Labelling Datum__

## Introduction

The Peirce decomposition splits $A$ into the diagonal subalgebra $D_P$ and the off-diagonal sum $K_P$. Two properties of the off-diagonal corners are not recorded in the corner dimension formula: every element of a corner $P_kAP_l$ with $k\ne l$ is square-zero, and the two-step product $A_{kl}A_{lk}$ lands in the diagonal corner $A_{kk}$. A third object is the centraliser of a projection: it is the diagonal algebra of the two-member family $\{P,1-P\}$. Finally, the labels of the family carry a discrete datum that the algebra does not fix: the permutation of equal-rank projections.

This article states these three general facts, with the rank-one criterion for the absence of nilpotents, and closes with a scope remark on the calculus of the diagonal.

**Question.** What is the product structure of the off-diagonal corners, what is the centraliser of a projection, and what exactly is the labelling datum of a chosen Peirce family?

**Answer.** For $k\ne l$ every $x\in P_kAP_l$ satisfies $x^{2}=0$, and $P_kAP_l\cdot P_lAP_k\subseteq P_kAP_k$. In $A=M_n(\mathbb C)$ a diagonal corner $P_kAP_k\cong M_{r_k}(\mathbb C)$ contains a nonzero square-zero element if and only if $r_k\ge2$; a nonzero Hermitian element is never square-zero. The centraliser of a projection $P$ is $PAP\oplus(1-P)A(1-P)$, the diagonal of the two-member family $\{P,1-P\}$. The labels of a family are ordered only up to the permutations $\prod_rS_{m_r}$ of equal-rank projections; when the family has two projections of equal rank, the residual datum is exactly one bit, the exchange of the two labels, and the algebra selects neither label.

## The Off-Diagonal Corners Are Square-Zero

Let $P_1,\dots,P_m$ be a chosen complete orthogonal family in a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$, and write $A_{kl}=P_kAP_l$.

**Theorem (square-zero off-diagonal corners).** For $k\ne l$:
1. every $x\in A_{kl}$ satisfies $x^{2}=0$;
2. $x^{*}\in A_{lk}$ and $x^{*}x\in A_{ll}$, $xx^{*}\in A_{kk}$;
3. $A_{kl}A_{lk}\subseteq A_{kk}$ and $A_{lk}A_{kl}\subseteq A_{ll}$;
4. $A_{kl}A_{mn}\subseteq\delta_{lm}A_{kn}$; in particular $A_{kl}A_{lm}\subseteq A_{km}$ and $A_{kl}A_{mn}=0$ for $m\ne l$.

*Proof.* Write $x=P_kaP_l$ and $y=P_kbP_l$. Then
$$
xy=P_k aP_lP_kbP_l=0
$$
because $P_lP_k=0$ for $l\ne k$; this proves (1). The star of $P_kaP_l$ is $P_la^{*}P_k\in A_{lk}$, and $x^{*}x=P_la^{*}P_kaP_l\in A_{ll}$, $xx^{*}=P_kaP_la^{*}P_k\in A_{kk}$; this is (2). For (3), take $x=P_kaP_l\in A_{kl}$ and $z=P_lbP_k\in A_{lk}$; then
$$
xz=P_kaP_lP_lbP_k=P_k\,a(P_lb)P_k\in A_{kk},
$$
and symmetrically $zx\in A_{ll}$. The rule (4) is the Peirce multiplication rule of [The Peirce Decomposition of a Finite-Dimensional C*-Algebra](the-peirce-decomposition-of-a-finite-dimensional-c-star-algebra.html). ∎

**Corollary (no Hermitian square-zero element).** If $x\in A$ satisfies $x^{2}=0$ and $x=x^{*}$, then $x=0$.

*Proof.* $x^{2}=xx^{*}$, and $\tau(xx^{*})>0$ for $x\ne0$ because the canonical positive trace is faithful; but $\tau(x^{2})=0$. Hence $x=0$. ∎

**Corollary (where nonzero square-zero elements live).** Let $A=M_n(\mathbb C)$ and suppose every projection is rank one. Then $A_{kk}=\mathbb C P_k$ contains no nonzero square-zero element, and $K_P=\bigoplus_{k\ne l}A_{kl}$ is exactly the set of elements whose image under $E_P$ is zero; a nonzero square-zero element of $A$ therefore lies entirely off the diagonal, that is, $x=\sum_{k\ne l}x_{kl}$, and conversely each $x\in A_{kl}$, $k\ne l$, is such an element.

*Proof.* In the rank-one case $P_kAP_k\cong\mathbb C$ is a field, so $y^{2}=0$ forces $y=0$ there. The inclusion $K_P\subseteq\ker E_P$ is the kernel statement of [The Diagonal Projection as a Conditional Expectation](the-diagonal-projection-as-a-conditional-expectation.html), and both sides have the same dimension, so they coincide. Each corner element with $k\ne l$ is square-zero by the theorem. ∎

**Remark (a diagonal corner can contain square-zero elements).** If $r_k=\operatorname{rank}P_k\ge2$, then $P_kAP_k\cong M_{r_k}(\mathbb C)$ contains nonzero square-zero matrices (for $r_k=2$, the matrix unit $E_{12}$ has square zero). Thus when a projection has rank at least two the diagonal corner is a full matrix algebra with its own nilpotents, and the diagonal is not commutative. The rank-one condition is what makes the diagonal commutative and the off-diagonal the only source of square-zero elements.

**Remark (the off-diagonal sum is a bimodule, not an ideal).** By the theorem and article 2, $K_P=\bigoplus_{k\ne l}A_{kl}$ is a $D_P$-bimodule: $D_PK_P\subseteq K_P$ and $K_PD_P\subseteq K_P$. It is not a two-sided ideal in general, because $A_{kl}A_{lk}\subseteq A_{kk}\subseteq D_P$; multiplying an off-diagonal element by another returns to the diagonal.

## The Centraliser of a Projection

**Definition.** For $P\in A$, the **centraliser** of $P$ is
$$
C(P):=\{a\in A:aP=Pa\}.
$$

**Theorem (the centraliser is the diagonal of the two-member family).** Let $P$ be a projection and $Q=1-P$. Then
$$
C(P)=PAP\oplus QAQ=D_{\{P,Q\}}.
$$

*Proof.* The family $\{P,Q\}$ is a complete orthogonal family, so $A=PAP\oplus PAQ\oplus QAP\oplus QAQ$. Write $a=a_{PP}+a_{PQ}+a_{QP}+a_{QQ}$ in these corners. Then
$$
aP=(a_{PP}+a_{PQ}+a_{QP}+a_{QQ})P=a_{PP}+a_{QP},
\qquad
Pa=P(a_{PP}+a_{PQ}+a_{QP}+a_{QQ})=a_{PP}+a_{PQ},
$$
using $a_{PQ}P=P(a)Q P=0$ and similarly for the other corners. Hence $aP=Pa$ if and only if $a_{PQ}=a_{QP}=0$, that is, if and only if $a\in PAP\oplus QAQ$. ∎

**Corollary (the centraliser in the matrix case).** For $A=M_n(\mathbb C)$ with $\operatorname{rank}P=1$ and $Q=1-P$, $C(P)=PAP\oplus QAQ\cong\mathbb C\oplus M_{n-1}(\mathbb C)$, and $C(P)$ is a maximal abelian $*$-subalgebra if and only if $P$ and $Q$ both have rank one, that is $n=2$.

*Proof.* The centraliser is the diagonal of $\{P,Q\}$ by the theorem; by the commutativity criterion of article 2 it is abelian exactly when $\operatorname{rank}P\le1$ and $\operatorname{rank}Q\le1$. With $n=2$ both ranks are one, so the centraliser is $\mathbb C^{2}$; for $n\ge3$ one of the two ranks is at least two, and $C(P)$ is not abelian. ∎

**The spectral family and the converse of maximal abelian.** A self-adjoint element $H\in A$ with distinct eigenvalues has the spectral projections $\{P_k\}$ as its Peirce family; then $C(H)=D_P$. In the simple case $A=M_n(\mathbb C)$ and simple spectrum, each $P_k$ has rank one, so $C(H)=D_P\cong\mathbb C^{n}$ is a maximal abelian $*$-subalgebra; this is the converse direction of the rank-one criterion of [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html), where maximal abelian $*$-subalgebras were proved to be exactly the rank-one diagonals.

## The Labelling Datum

**The order of the labels.** A Peirce family is an unordered set with a labelling $k\mapsto P_k$. The geometry of the decomposition depends only on the unordered family. The labels enter only in the notation $A_{kl}$ and in the weights $p_k=\tau(P_k\rho)$.

**The residual datum.** By the classification of article 6, a family with $m_r$ projections of rank $r$ has labelling freedom $\prod_rS_{m_r}$: projections of the same rank are permuted among themselves without changing the geometry, and projections of different ranks are distinguished by their ranks. The group $\prod_rS_{m_r}$ is the permutation part of the normaliser of article 4.

**The one-bit case.** If the family has two projections of equal rank, $r_1=r_2$, then $S_{2}$ has two elements: the identity and the exchange. The algebra selects neither. The *labelling datum* is therefore
$$
\text{one bit: the choice of which of the two equal-rank projections is called } P_1,
$$
and the exchange is implemented by a unitary of the normaliser (the permutation part of article 4). In the biquaternion case $A=\mathbb B\cong M_2(\mathbb C)$ with the two rank-one projections of a declared axis, the exchange is the reversal of the two corners up to a phase; it is one bit and nothing more.

**What the datum is not.** The labelling datum is not a state, not a weight and not a choice of dynamics. It is the residual discrete information in the naming of the projections after the geometry is fixed; it disappears from all statements that are symmetric in the projections.

## The Calculus of the Diagonal: A Scope Remark

The diagonal $D_P=\bigoplus_kP_kAP_k$ carries its own functional calculus: an element $d\in D_P$ is a tuple of corner blocks $d_k\in P_kAP_k$ (in the simple case $d_k\in M_{r_k}(\mathbb C)$), a function acts by the functional calculus in each corner, and for the rank-one case $D_P\cong\mathbb C^{m}$ a function is a function on the $m$ atoms, evaluated by $f(d)=\sum_kf(d_k)P_k$. The diagonal has no commutator of distinct atoms and, in the rank-one case, no nilpotent and no dual-number calculus: the two-idempotent and dual-number calculus of the biquaternion section belongs to the duo-complex carrier of that instance and not to this general layer. The general diagonal supplies the algebra of functions on the chosen atoms and nothing else; see [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html).

## What This Article Does Not Claim

- It does not claim that every square-zero element lies in an off-diagonal corner; a rank-$r$ diagonal corner with $r\ge2$ has its own square-zero elements.
- It does not claim that the off-diagonal sum is an ideal; the two-step product $A_{kl}A_{lk}$ lies in the diagonal corner.
- It does not claim that the centraliser of a projection is abelian; it is abelian exactly in the two-rank-one case.
- It does not claim that the labelling datum is observable or physical; it is the residual naming information of the family.

## Summary

- For $k\ne l$ every element of the off-diagonal corner $A_{kl}$ is square-zero ($x^{2}=0$), with $x^{*}\in A_{lk}$ and $A_{kl}A_{lk}\subseteq A_{kk}$.
- A diagonal corner $P_kAP_k$ contains a nonzero square-zero element exactly when $\operatorname{rank}P_k\ge2$; no nonzero Hermitian element is square-zero.
- In the rank-one case of $A=M_n(\mathbb C)$ the off-diagonal sum $K_P$ is exactly the kernel of the diagonal projection; every square-zero element lies entirely off the diagonal and every corner element $k\ne l$ is square-zero.
- The centraliser of a projection is $C(P)=PAP\oplus(1-P)A(1-P)$, the diagonal of the two-member family; it is abelian exactly when both diagonal corners are commutative, which in $A=M_n(\mathbb C)$ is $n=2$.
- A self-adjoint element with distinct eigenvalues has the spectral family as its Peirce family and the diagonal as its centraliser, the converse of the maximal-abelian criterion.
- The labelling datum is the permutation $\prod_rS_{m_r}$ of equal-rank projections; at two equal-rank projections it is one bit (the exchange), which the algebra does not select.
- The diagonal carries the blockwise (atomwise) functional calculus only; the dual-number calculus is instance-specific.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_{kl}=P_kAP_l$ | the Peirce corner |
| $K_P=\bigoplus_{k\ne l}A_{kl}$ | the off-diagonal sum, $\ker E_P$ in the rank-one case |
| $D_P=\bigoplus_kP_kAP_k$ | the diagonal subalgebra |
| $C(P)$ | the centraliser of a projection |
| $m_r$ | number of projections of rank $r$ |
| $\prod_rS_{m_r}$ | the permutation group of the labels of equal rank |
| $E_{12}$ | the square-zero matrix unit in $M_2(\mathbb C)$ |

## Further Reading

- [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html). The lead of the subcategory.
- [The Peirce Decomposition of a Finite-Dimensional C*-Algebra](the-peirce-decomposition-of-a-finite-dimensional-c-star-algebra.html). The corners, their dimensions and the multiplication rule.
- [The Diagonal Projection as a Conditional Expectation](the-diagonal-projection-as-a-conditional-expectation.html). The kernel and the deleted part.
- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html). The permutation part of the normaliser.
- [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html). The rank profile and the maximal abelian case.
- [The Nilpotent Pair and the Orientation Bit](the-nilpotent-pair-and-the-orientation-bit.html). The biquaternion $M_2(\mathbb C)$ instance of the off-diagonal nilpotents and the one-bit exchange.
- [The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html). The biquaternion instance of the centraliser.
- [The Calculus of a Declared Context: What the Layer Supplies and What It Does Not](the-calculus-of-a-declared-context-what-the-layer-supplies-and-what-it-does-not.html). The biquaternion instance of the diagonal calculus.
