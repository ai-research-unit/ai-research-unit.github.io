# __The Normaliser of a Chosen Peirce Family__

## Introduction

A chosen Peirce family cuts $A$ into corners and singles out the diagonal subalgebra $D_P$. The unitaries that carry this diagonal subalgebra to itself are its **normaliser**. In the matrix algebra they are exactly the unitaries that permute the chosen projections, together with the internal unitaries of each corner. For a direct sum of matrix blocks the permutation may be different in each block.

**Question.** Which unitaries $U$ satisfy $UD_PU^{*}=D_P$, and what is the structure of the group they form?

**Answer.** For $A=M_n(\mathbb C)$ and a complete orthogonal family $\{P_k\}$ of ranks $r_k$, a unitary normalises $D_P$ exactly when it permutes the projections:
$$
UD_PU^{*}=D_P
\iff
\exists\pi\in S_m\ \text{with}\ r_{\pi(k)}=r_k\ \text{and}\ UP_kU^{*}=P_{\pi(k)}.
$$
The normaliser is $(\prod_kU(r_k))\rtimes(\prod_rS_{m_r})$, where $m_r$ is the number of projections of rank $r$. For a rank-one family it is the monomial group $T^m\rtimes S_m$. For $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ the normaliser is the product over blocks of the normalisers of the block families; a unitary may permute the block components differently in different blocks.

## The Normaliser

**Definition.** A unitary of $A$ is an element $U\in A$ with $U^{*}U=UU^{*}=1$. The **normaliser** of the diagonal subalgebra $D_P$ is
$$
N(D_P):=\{U\in A:U\text{ unitary},\ UD_PU^{*}=D_P\}.
$$
It is a subgroup of the unitary group of $A$ containing the unitaries of $D_P$ and the centre.

**The simple matrix case.** Let $A=M_n(\mathbb C)$ and let $P_1,\dots,P_m$ be a complete orthogonal family, with $r_k=\operatorname{rank}P_k$. Put
$$
D_P=\bigoplus_{k=1}^{m}P_kM_n(\mathbb C)P_k\cong\bigoplus_{k=1}^{m}M_{r_k}(\mathbb C).
$$

**Lemma (the centre of the diagonal).** The centre of $D_P$ is
$$
Z(D_P)=\bigoplus_{k=1}^{m}\mathbb CP_k=\operatorname{span}\{P_1,\dots,P_m\}.
$$
The $P_k$ are the minimal central projections of $D_P$.

*Proof.* For each $k$, $P_kM_n(\mathbb C)P_k\cong M_{r_k}(\mathbb C)$ has centre $\mathbb CP_k$; the centre of a direct sum is the direct sum of the centres. The minimal central projections of $D_P$ are therefore the $P_k$. ∎

**Theorem (the normaliser permutes the projections).** For $A=M_n(\mathbb C)$,
$$
N(D_P)=\{U\text{ unitary}:\ \exists\pi\in S_m,\ \forall k,\ UP_kU^{*}=P_{\pi(k)}\}.
$$
The permutation necessarily preserves ranks, $r_{\pi(k)}=r_k$.

*Proof.* If $UP_kU^{*}=P_{\pi(k)}$ for all $k$, then
$$
UD_PU^{*}=\bigoplus_kUP_kM_n(\mathbb C)P_kU^{*}
=\bigoplus_kP_{\pi(k)}M_n(\mathbb C)P_{\pi(k)}=D_P,
$$
so $U$ lies in the normaliser. Conversely, conjugation by a unitary is a $*$-automorphism, so it maps $Z(D_P)$ onto $Z(UD_PU^{*})=Z(D_P)$. It therefore permutes the minimal central projections of $D_P$, which are the $P_k$ by the lemma. Denote the permutation by $\pi$. Ranks are preserved by conjugation, so $r_{\pi(k)}=r_k$. ∎

**Theorem (the structure of the normaliser).** With $m_r=\#\{k:r_k=r\}$,
$$
N(D_P)\cong\Big(\prod_{k=1}^{m}U(r_k)\Big)\rtimes\Big(\prod_{r\ge1}S_{m_r}\Big).
$$
The normal subgroup $\prod_kU(r_k)$ consists of the unitaries that fix every $P_k$; the quotient acts by permuting the projections of equal rank.

*Proof.* Let $N_0=\{U\in N(D_P):UP_kU^{*}=P_k\ \forall k\}$. Such a unitary preserves every corner $P_kM_nP_k$, and is block diagonal with blocks $U_k\in U(P_kM_nP_k)\cong U(r_k)$; conversely every such block-diagonal unitary fixes the $P_k$. Hence $N_0\cong\prod_kU(r_k)$. The quotient $N(D_P)/N_0$ maps injectively to the permutations of $\{P_k\}$ preserving ranks; it is surjective because the projections of equal rank are unitarily equivalent and a unitary can be chosen on each isotypic summand. The group of rank-preserving permutations is $\prod_rS_{m_r}$. ∎

**Corollary (the rank-one case).** If all $P_k$ have rank one, then $D_P\cong\mathbb C^m$ and
$$
N(D_P)\cong T^m\rtimes S_m,
$$
where $T^m=\{(\lambda_1,\dots,\lambda_m):|\lambda_k|=1\}$ is the torus of phases. The torus acts trivially on $D_P$ by conjugation; the quotient $S_m$ permutes the $m$ atoms.

*Proof.* In this case $U(r_k)=U(1)=T$ and the rank-preserving permutation group is $S_m$. Each $\lambda_kP_k$ commutes with $P_k$ and hence conjugates $D_P$ trivially. ∎

**The labelling datum.** The permutation factor $\prod_rS_{m_r}$ is the residual freedom in naming the equal-rank projections; at two equal-rank projections it is one bit, the exchange. See [The Off-Diagonal Corners, the Centraliser and the Labelling Datum](the-off-diagonal-corners-the-centraliser-and-the-labelling-datum.html).

**Remark (gauge and permutation).** The rank-one normaliser separates two operations: the phase torus rescales the idempotents (a gauge), and $S_m$ permutes them (a relabelling). Only the permutation changes the labelling of the atoms; the torus leaves the diagonal algebra pointwise fixed.

## The Block General Case

Now let
$$
A=\bigoplus_{i=1}^{s}M_{n_i}(\mathbb C)
$$
with minimal central projections $z_i$, and let $P_1,\dots,P_m$ be a complete orthogonal family. Write $P_{k,i}=z_iP_k$ and let $r_{k,i}=\operatorname{rank}P_{k,i}$. Put
$$
D_i:=\bigoplus_{k=1}^{m}P_{k,i}M_{n_i}(\mathbb C)P_{k,i}\subseteq M_{n_i}(\mathbb C),
\qquad
D_P=\bigoplus_{i=1}^{s}D_i.
$$

**Theorem (blockwise normaliser).** A unitary $U=(U_1,\dots,U_s)$ lies in $N(D_P)$ if and only if, for every block $i$, there is a permutation $\pi_i$ of the nonzero block components $\{P_{k,i}:r_{k,i}>0\}$ such that
$$
U_iP_{k,i}U_i^{*}=P_{\pi_i(k),i}\qquad\text{for all }k,
$$
with the ranks preserved: $r_{\pi_i(k),i}=r_{k,i}$. Equivalently,
$$
N(D_P)=\prod_{i=1}^{s}N(D_i),
\qquad
N(D_i)\cong\Big(\prod_{k:r_{k,i}>0}U(r_{k,i})\Big)\rtimes\Big(\prod_{r\ge1}S_{m_{r,i}}\Big),
$$
where $m_{r,i}=\#\{k:r_{k,i}=r>0\}$.

*Proof.* The unitary group of $A$ is $\prod_iU(n_i)$, and conjugation acts blockwise. Since $D_P=\bigoplus_iD_i$ with $D_i\subseteq M_{n_i}$, one has $UD_PU^{*}=D_P$ exactly when $U_iD_iU_i^{*}=D_i$ for every $i$. In the block $M_{n_i}$ the family $\{P_{k,i}:r_{k,i}>0\}$ is a complete orthogonal family; the simple-case theorem applies to it. ∎

**Remark (no single permutation).** In a direct sum the permutations $\pi_i$ may differ from block to block. For example, in $A=M_2(\mathbb C)\oplus M_2(\mathbb C)$ take $P_1=(E_{11},E_{11})$ and $P_2=(E_{22},E_{22})$. A unitary that swaps the two coordinate lines in the first block and fixes them in the second normalises $D_P$, but its conjugate of $P_1$ is $(E_{22},E_{11})$, which is neither $P_1$ nor $P_2$. Thus "the normaliser permutes the family" is a simple-block statement; in a direct sum it permutes the block components independently.

**The biquaternion instance.** For $A=\mathbb B\cong M_2(\mathbb C)$ and the rank-one family $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$ of a declared axis, the theorem gives
$$
N(D_P)\cong T^2\rtimes S_2,
$$
the torus of phases and the exchange of the two projectors; this is the normaliser computed in [The Normaliser: The Unitaries That Keep One Axis](the-normaliser-the-unitaries-that-keep-one-axis.html).

## What This Article Does Not Claim

- It does not claim that every unitary in the normaliser permutes the labelled family by one permutation in the non-simple case; the blockwise theorem is the precise statement.
- It does not claim that the normaliser preserves a state; it preserves the diagonal subalgebra, not a chosen state.
- It does not classify unitary orbits of families beyond the normaliser; the orbit of $D_P$ is the space of families in article 6.

## Summary

- For a chosen Peirce family, $N(D_P)=\{U\text{ unitary}:UD_PU^{*}=D_P\}$.
- In $A=M_n(\mathbb C)$ a unitary normalises $D_P$ exactly when it permutes the projections $P_k$, and it then preserves their ranks.
- $N(D_P)\cong(\prod_kU(r_k))\rtimes(\prod_rS_{m_r})$; the block-diagonal subgroup fixes every $P_k$, and the quotient permutes equal-rank projections.
- In the rank-one case $N(D_P)\cong T^m\rtimes S_m$: a phase torus and the permutations of the atoms.
- In $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ the normaliser is the product of the block normalisers, with independent permutations per block.
- The biquaternion instance is $T^2\rtimes S_2$ at $A=M_2(\mathbb C)$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $D_P=\bigoplus_kP_kAP_k$ | the reduced layer |
| $N(D_P)$ | the normaliser of $D_P$ |
| $P_k$ | member of the chosen family |
| $r_k=\operatorname{rank}P_k$ | rank in the simple matrix case |
| $m_r$ | number of projections of rank $r$ |
| $P_{k,i}=z_iP_k$ | block component |
| $r_{k,i}=\operatorname{rank}P_{k,i}$ | block rank |
| $T^m$ | torus of phases, $U(1)^m$ |
| $S_m$ | symmetric group on $m$ labels |

## Further Reading

- [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html). The lead of the subcategory.
- [The Peirce Decomposition of a Finite-Dimensional C*-Algebra](the-peirce-decomposition-of-a-finite-dimensional-c-star-algebra.html). The corners and their ranks.
- [The Diagonal Projection as a Conditional Expectation](the-diagonal-projection-as-a-conditional-expectation.html). The map onto the diagonal.
- [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html). The space of families and its dimension.
- [The Normaliser: The Unitaries That Keep One Axis](the-normaliser-the-unitaries-that-keep-one-axis.html). The biquaternion $M_2(\mathbb C)$ instance.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html). The centraliser at an arbitrary biquaternion element.
