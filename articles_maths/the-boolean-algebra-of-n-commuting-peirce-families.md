# __The Boolean Algebra of $n$ Commuting Peirce Families__

## Introduction

One Peirce family gives a diagonal record with $m$ atoms. Two or more commuting families give a finer joint record: their projections can be intersected, and the products are again projections. This article forms the joint family of $n$ commuting complete families, proves that the joint projections are complete and orthogonal, identifies the Boolean algebra of their subsets, and shows that the joint diagonal projection is the composition of the individual diagonal projections.

**Question.** Given $n$ complete orthogonal families in a finite-dimensional $\mathrm{C}^{*}$-algebra whose projections commute across families, what are the joint atoms, what is the joint diagonal subalgebra, what is the Boolean algebra of the record, and what is the joint projection?

**Answer.** Put
$$
R_{\varepsilon}:=\prod_{j=1}^{n}P^{(j)}_{\varepsilon_j},\qquad \varepsilon=(\varepsilon_1,\dots,\varepsilon_n)\in\{0,1\}^n,
$$
where $\{P^{(j)}_0,P^{(j)}_1\}$ is the $j$-th family. The nonzero $R_\varepsilon$ are pairwise orthogonal projections summing to $1$; there are at most $2^n$ of them. Their subsets form a Boolean algebra with $|E|$ atoms, where $E=\{\varepsilon:R_\varepsilon\ne0\}$, and $2^{|E|}$ projections. The joint diagonal subalgebra is
$$
D_{\mathrm{joint}}=\bigoplus_{\varepsilon\in E}R_\varepsilon AR_\varepsilon\subseteq D_j
$$
for every $j$, and the joint conditional expectation is
$$
E_{\mathrm{joint}}(a)=\sum_{\varepsilon\in E}R_\varepsilon aR_\varepsilon
=E_1E_2\cdots E_n(a)
$$
in any order.

## Commuting Families and Joint Atoms

**Definition.** Two complete orthogonal families $\{P_k\}$ and $\{Q_l\}$ **commute** when every projection of one commutes with every projection of the other:
$$
P_kQ_l=Q_lP_k\qquad\text{for all }k,l.
$$
For $n$ binary families $\{P^{(j)}_{0},P^{(j)}_{1}\}$, the family is **jointly commuting** when all projections from different families commute. The binary indexing is the instance of two-atom families (the declared axes); a general family $\{P^{(j)}_1,\dots,P^{(j)}_{m_j}\}$ gives the same proofs with $\varepsilon_j\in\{1,\dots,m_j\}$ and at most $\prod_jm_j$ atoms.

**Definition.** For $n$ jointly commuting binary families put
$$
R_{\varepsilon_1\cdots\varepsilon_n}:=P^{(1)}_{\varepsilon_1}\cdots P^{(n)}_{\varepsilon_n},
\qquad
\varepsilon_j\in\{0,1\}.
$$
Call these the **joint projections**.

**Theorem (the joint family).** The joint projections are projections; they satisfy
$$
R_\varepsilon^{2}=R_\varepsilon,\qquad
R_\varepsilon R_{\varepsilon'}=\delta_{\varepsilon\varepsilon'}R_\varepsilon,\qquad
\sum_{\varepsilon\in\{0,1\}^n}R_\varepsilon=1.
$$
Thus the nonzero $R_\varepsilon$ form a complete orthogonal family. Its size is $|E|\le2^n$, where $E=\{\varepsilon:R_\varepsilon\ne0\}$.

*Proof.* The projections commute, so their product is a projection; idempotence follows from $R_\varepsilon^{2}=\prod_j(P^{(j)}_{\varepsilon_j})^2=R_\varepsilon$. If $\varepsilon\ne\varepsilon'$, they differ in some coordinate $j$, where $P^{(j)}_0P^{(j)}_1=0$, so the product is zero. Completeness is the expansion
$$
\sum_{\varepsilon}R_\varepsilon
=\prod_{j=1}^{n}\Big(P^{(j)}_0+P^{(j)}_1\Big)
=\prod_{j=1}^{n}1=1.
$$
∎

**The joint Peirce family.** When some $R_\varepsilon=0$, delete those labels: the nonzero $R_\varepsilon$ are the joint Peirce family. Its elements need not be rank one; a joint projection may have a matrix corner.

**The Boolean algebra of the record.** Let $E$ be the set of the nonzero joint projections, of size $m=|E|\le2^n$. The linear span
$$
\mathcal B:=\operatorname{span}\{R_\varepsilon:\varepsilon\in E\}
$$
is a commutative $*$-subalgebra isomorphic to $\mathbb C^m$: the $R_\varepsilon$ are $m$ pairwise orthogonal nonzero projections summing to $1$. Its projections are the finite sums
$$
Q_S:=\sum_{\varepsilon\in S}R_\varepsilon,\qquad S\subseteq E,
$$
and the map $S\mapsto Q_S$ satisfies
$$
Q_SQ_T=Q_{S\cap T},\qquad Q_S+Q_{E\setminus S}=1,\qquad Q_S^{2}=Q_S.
$$
There are $2^m$ such sums, with $Q_{\varnothing}=0$ and $Q_E=1$. Thus the projections of $\mathcal B$ form the Boolean algebra of subsets of the $m$ atoms, and the record of the commuting families is a classical probability space on $E$.

**The diagonal subalgebra versus the Boolean algebra.** The Boolean algebra $\mathcal B=\operatorname{span}\{R_\varepsilon\}$ is the algebra of the *record*. The reduced layer of the joint family is larger when the corners are not one-dimensional:
$$
D_{\mathrm{joint}}=\bigoplus_{\varepsilon\in E}R_\varepsilon AR_\varepsilon\supseteq\mathcal B,
$$
with equality exactly when every $R_\varepsilon AR_\varepsilon$ is one-dimensional (the rank-one joint case). The record algebra $\mathcal B$ is contained in the centre of $D_{\mathrm{joint}}$; when a corner $R_\varepsilon AR_\varepsilon$ is a full matrix algebra its centre adds the block components inside that corner.

## The Joint Diagonal and the Composition of Projections

**Theorem (the joint diagonal is contained in each individual diagonal).** For each $j$,
$$
D_{\mathrm{joint}}=\bigoplus_{\varepsilon\in E}R_\varepsilon AR_\varepsilon
\subseteq D_j=\bigoplus_{\varepsilon_j\in\{0,1\}}P^{(j)}_{\varepsilon_j}AP^{(j)}_{\varepsilon_j}.
$$

*Proof.* Since the families commute, $R_\varepsilon=R_\varepsilon P^{(j)}_{\varepsilon_j}=P^{(j)}_{\varepsilon_j}R_\varepsilon$, so $R_\varepsilon\le P^{(j)}_{\varepsilon_j}$. Hence
$$
R_\varepsilon AR_\varepsilon\subseteq P^{(j)}_{\varepsilon_j}AP^{(j)}_{\varepsilon_j}.
$$
Summing over $\varepsilon$ and grouping by the $j$-th coordinate gives the inclusion. ∎

**Theorem (the joint projection is the composition).** For the individual diagonal projections $E_j(a)=\sum_{\varepsilon_j}P^{(j)}_{\varepsilon_j}aP^{(j)}_{\varepsilon_j}$ and the joint projection $E_{\mathrm{joint}}(a)=\sum_{\varepsilon\in\{0,1\}^n}R_\varepsilon aR_\varepsilon$,
$$
E_{\mathrm{joint}}=E_1E_2\cdots E_n=E_{\pi(1)}E_{\pi(2)}\cdots E_{\pi(n)}
$$
for every permutation $\pi$ of the $n$ families; the compositions commute.

*Proof.* For $n=2$,
$$
E_1E_2(a)=\sum_{\varepsilon_1,\varepsilon_2}P^{(1)}_{\varepsilon_1}P^{(2)}_{\varepsilon_2}
aP^{(2)}_{\varepsilon_2}P^{(1)}_{\varepsilon_1}
=\sum_{\varepsilon_1,\varepsilon_2}R_{\varepsilon_1\varepsilon_2}aR_{\varepsilon_1\varepsilon_2}=E_{\mathrm{joint}}(a),
$$
using $P^{(2)}_{\varepsilon_2}P^{(1)}_{\varepsilon_1}=R_{\varepsilon_1\varepsilon_2}=P^{(1)}_{\varepsilon_1}P^{(2)}_{\varepsilon_2}$ and $R^2=R$. Induction on $n$ gives the general case; the order does not matter because the factors commute. ∎

**Corollary (the joint projection is a conditional expectation).** $E_{\mathrm{joint}}$ is the trace-preserving conditional expectation onto $D_{\mathrm{joint}}$; it fixes $D_{\mathrm{joint}}$ and has kernel the off-diagonal sum relative to the joint family.

*Proof.* It is a composition of conditional expectations; more directly it is the diagonal projection of the joint Peirce family of the theorem above, so article 3 applies. ∎

## The States and the Joint Weights

**Definition.** For a state $\rho\in\mathcal S(A)$ the **joint weight** of the atom $R_\varepsilon$ is
$$
p_\varepsilon:=\tau(R_\varepsilon\rho)=\tau(R_\varepsilon\rho R_\varepsilon),\qquad \varepsilon\in E.
$$

**Theorem (the joint simplex).** The joint weights satisfy $p_\varepsilon\ge0$ and $\sum_{\varepsilon\in E}p_\varepsilon=1$. The joint diagonal state is
$$
E_{\mathrm{joint}}(\rho)=\sum_{\varepsilon\in E}R_\varepsilon\rho R_\varepsilon
=\sum_{\varepsilon:\,p_\varepsilon>0}p_\varepsilon\,\rho_\varepsilon,
\qquad
\rho_\varepsilon:=\frac{R_\varepsilon\rho R_\varepsilon}{p_\varepsilon},
$$
with $\rho_\varepsilon$ a state supported in the corner $R_\varepsilon AR_\varepsilon$.

*Proof.* This is article 3 applied to the joint family, or directly: positivity and completeness of the atoms give $p_\varepsilon\ge0$ and $\sum p_\varepsilon=\tau((\sum R_\varepsilon)\rho)=1$; each $\rho_\varepsilon$ is positive of trace one. ∎

**The Boolean probabilities.** For a subset $S\subseteq E$ put $Q_S=\sum_{\varepsilon\in S}R_\varepsilon$; then
$$
\tau(Q_S\rho)=\sum_{\varepsilon\in S}p_\varepsilon.
$$
Thus the record of the commuting families is a finitely additive probability on the Boolean algebra $2^E$. The joint projection sends the state to the diagonal state with the same joint weights; it discards the coherence between different atoms.

**What is not a probability simplex in the whole layer.** The joint weights describe the states of the Boolean algebra $\mathcal B\cong\mathbb C^m$; the states of the larger diagonal $D_{\mathrm{joint}}$ also carry the internal matrix state of each corner. The simplex statement is for the record algebra, not for arbitrary non-rank-one corners.

## Two Families That Do Not Commute

If two Peirce families do not commute, the products $R_{11}=P_1Q_1$ need not be projections and the joint family is not defined. The algebra generated by the two families can be strictly larger than either diagonal.

**Example ($A=M_2(\mathbb C)$).** Let $\{P_0,P_1\}$ and $\{Q_0,Q_1\}$ be two rank-one Peirce families. They commute if and only if they are the same family (possibly with the two labels exchanged): if $P_0Q_0$ is a projection, the line of $Q_0$ is either the line of $P_0$ or its orthogonal complement, and completeness then determines the other line. If they are not the same family, the four lines have nonzero pairwise overlaps and the $*$-algebra generated by the two diagonals is all of $M_2(\mathbb C)$.

*Proof.* In $M_2(\mathbb C)$ a rank-one projection is the projection onto a line in $\mathbb C^2$. Choose a unit vector $u$ spanning the line of $P_0$ and a unit vector $v$ spanning the line of $Q_0$. If the two families are different, then $v$ is neither parallel nor orthogonal to $u$, so $\langle u,v\rangle\ne0$ and $v$ has a nonzero component orthogonal to $u$. Let $P_1=1-P_0$ and $Q_1=1-Q_0$. Then
$$
X:=P_0Q_0P_1=P_0Q_0(I-P_0)
$$
is nonzero: in the orthonormal basis $(u,e_2)$ with $e_2\perp u$ it is the matrix whose only possibly nonzero entry is the $(1,2)$ entry $\langle u,v\rangle\langle v,e_2\rangle\ne0$. Its adjoint is $X^{*}=P_1Q_0P_0$. The algebra generated by the two families contains $X$ and $X^{*}$; since $X$ is a nonzero multiple of the matrix unit $E_{12}$ and $X^{*}$ is the corresponding multiple of $E_{21}$, and since $P_0=E_{11}$ and $P_1=E_{22}$ are in the algebra, all four matrix units are in it. Hence the generated algebra is $M_2(\mathbb C)$. ∎

This is the finite-dimensional form of the biquaternion statement that two non-parallel axes generate the biquaternion algebra; see [The Boolean Algebra of $n$ Declared Axes](the-boolean-algebra-of-n-declared-axes.html).

## Summary

- For $n$ jointly commuting binary families, the joint projections $R_\varepsilon=\prod_jP^{(j)}_{\varepsilon_j}$ are pairwise orthogonal projections summing to $1$; at most $2^n$ are nonzero.
- The nonzero joint projections are the atoms of a Boolean algebra $\mathcal B\cong\mathbb C^m$, $m\le2^n$, with $2^m$ projections $Q_S$.
- The joint diagonal $D_{\mathrm{joint}}=\bigoplus_{\varepsilon}R_\varepsilon AR_\varepsilon$ is contained in every individual diagonal $D_j$.
- The joint projection $E_{\mathrm{joint}}$ is the composition $E_1\cdots E_n$ in any order and is the conditional expectation onto $D_{\mathrm{joint}}$.
- The joint weights $p_\varepsilon=\tau(R_\varepsilon\rho)$ sum to $1$ and give the Boolean probability on the atoms.
- Noncommuting families have no joint family; already in $M_2(\mathbb C)$ two distinct rank-one families generate the whole algebra.

## Summary of Notation

| symbol | meaning |
|---|---|
| $P^{(j)}_{\varepsilon}$ | the $\varepsilon$-th projection of the $j$-th family |
| $R_\varepsilon=\prod_jP^{(j)}_{\varepsilon_j}$ | a joint projection |
| $E=\{\varepsilon:R_\varepsilon\ne0\}$ | the set of joint atoms |
| $\mathcal B=\operatorname{span}\{R_\varepsilon\}$ | the Boolean algebra of the record |
| $D_{\mathrm{joint}}=\bigoplus_{\varepsilon}R_\varepsilon AR_\varepsilon$ | the joint diagonal subalgebra |
| $E_{\mathrm{joint}}$ | the joint conditional expectation |
| $p_\varepsilon=\tau(R_\varepsilon\rho)$ | the joint weight |
| $Q_S=\sum_{\varepsilon\in S}R_\varepsilon$ | a projection in the Boolean algebra |

## Further Reading

- [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html). The lead of the subcategory.
- [The Peirce Decomposition of a Finite-Dimensional C*-Algebra](the-peirce-decomposition-of-a-finite-dimensional-c-star-algebra.html). The single-family corners.
- [The Diagonal Projection as a Conditional Expectation](the-diagonal-projection-as-a-conditional-expectation.html). The single-family projection, weights and purity.
- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html). The unitaries that keep a family.
- [The Boolean Algebra of $n$ Declared Axes](the-boolean-algebra-of-n-declared-axes.html). The biquaternion $M_2(\mathbb C)$ instance.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The tensor-product register case.
