# __The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra__

## Introduction

**The object.** Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra. By the Wedderburn–Artin theorem
$$
A\cong\bigoplus_{i} M_{n_i}(\mathbb C).
$$
A **Peirce family** is a finite family $P_1,\dots,P_m$ of nonzero pairwise orthogonal projections with
$$
P_k^{*}=P_k,\qquad P_k^{2}=P_k,\qquad P_kP_l=\delta_{kl}P_k,\qquad \sum_{k=1}^{m}P_k=1.
$$
The family is *chosen*: the algebra supplies none. It cuts every element of $A$ into the corners $P_kAP_l$, and the diagonal corners assemble into a commutative-or-matrix layer.

**The scope sentence.** *Reduced = the diagonal subalgebra of a chosen Peirce family.* In this subcategory the word *reduced* names
$$
D_P:=\bigoplus_{k=1}^{m}P_kAP_k
$$
and nothing else. It does not mean a reduced $\mathrm{C}^{*}$-algebra, a reduced density matrix, or reducedness of the positive cone. In the rank-one case $D_P$ is commutative; for a general family it is a direct sum of matrix corners.

**Why this layer.** The diagonal corners hold the record that a sharp measurement by the family reads: the projection onto $D_P$ deletes the off-diagonal corners, its image carries the weights of the family, its normaliser records the unitaries that keep the family, and several commuting families generate a Boolean record. The layer is therefore the finite-dimensional general form of the reduced biquaternion section [The Reduced Informational Theory on Biquaternions: A Declared Axis and Its Diagonal Layer](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html).

**Question.** Given $(A,\{P_k\})$, what is the diagonal subalgebra $D_P$, what is the projection onto it, which unitaries keep it, what happens for several commuting families, and how many families are there?

**Answer.** The corner decomposition is $A=\bigoplus_{k,l}P_kAP_l$ (article 2). The diagonal $D_P=\bigoplus_kP_kAP_k$ is a unital $*$-subalgebra; it is commutative exactly when every block component of every $P_k$ has rank at most one. The map
$$
E_P(a)=\sum_k P_k a P_k
$$
is the trace-preserving conditional expectation onto $D_P$ (article 3). Its normaliser consists of the unitaries that permute the block components of the family together with the internal unitaries of the corners (article 4). For $n$ commuting two-member families the joint atoms are $2^{n}$ projections at most and their subsets form a Boolean algebra (article 5). The families themselves form partial flag manifolds; for $A=M_n(\mathbb C)$ the rank-one families have real dimension $n^{2}-n$, and at $n=2$ the space is $\mathbb{RP}^{2}$ (article 6).

## The Data and the Layer

**Definition.** A **complete orthogonal family** in $A$ is a family $P_1,\dots,P_m$ of nonzero elements with
$$
P_k^{*}=P_k,\qquad P_k^{2}=P_k,\qquad P_kP_l=0\ (k\ne l),\qquad \sum_kP_k=1.
$$
A **Peirce family** is a complete orthogonal family together with its labelling; the word records that the family is the datum from which the Peirce corners are built. The order of the labels is not part of the geometry.

**Theorem (the diagonal subalgebra).** Let $D_P=\bigoplus_{k=1}^{m}P_kAP_k$. Then $D_P$ is a unital $*$-subalgebra of $A$ with unit $1$.

*Proof.* Each $P_kAP_k$ is a $*$-subalgebra with unit $P_k$: it is closed under the product because $P_kaP_k\cdot P_kbP_k=P_k(ab)P_k$, under the star because $(P_kaP_k)^{*}=P_ka^{*}P_k$, and $P_k$ is its identity. The sum is direct because $P_kP_l=0$ for $k\ne l$, and the unit is $\sum_kP_k=1$. ∎

**The diagonal is the fixed part of the projection.** In article 3 the map $E_P(a)=\sum_kP_kaP_k$ is proved to be an idempotent channel with image exactly $D_P$ and to fix $D_P$ pointwise. Thus $D_P$ is not merely a subalgebra: it is the range of a canonical conditional expectation attached to the chosen family.

**Commutativity.** Write $z_i$ for the minimal central projections of $A$, so $z_iA\cong M_{n_i}(\mathbb C)$, and put $P_{k,i}=z_iP_k$. Let $r_{k,i}=\operatorname{rank}(P_{k,i})\in\{0,\dots,n_i\}$; then $\sum_k r_{k,i}=n_i$.

**Proposition (when the layer is commutative).** $D_P$ is commutative if and only if $r_{k,i}\le1$ for every $k$ and $i$. In that case
$$
D_P\cong\mathbb C^{\sum_i n_i}.
$$
For $A=M_n(\mathbb C)$ the condition is $\operatorname{rank}P_k=1$ for every $k$, and then $m=n$ and $D_P\cong\mathbb C^{n}$.

*Proof.* $P_kAP_k\cong\bigoplus_i P_{k,i}M_{n_i}(\mathbb C)P_{k,i}\cong\bigoplus_iM_{r_{k,i}}(\mathbb C)$; a full matrix algebra $M_r(\mathbb C)$ is commutative exactly when $r\le1$. The number of one-dimensional summands is $\sum_{k,i:\,r_{k,i}=1}1=\sum_i n_i$. In the simple case $n_i=n$ and completeness forces $m=n$. ∎

**The rank-one case is the matrix-unit case.** When $A=M_n(\mathbb C)$ and every $P_k$ has rank one, each corner $P_kAP_l$ is a complex line and $D_P$ is the diagonal algebra $\mathbb C^{n}$ of a chosen orthonormal decomposition. This is the non-canonical diagonal of [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html) and [The Peirce Decomposition and the Corner Recursion of $M_n(\mathbb{C})$](the-peirce-decomposition-and-the-corner-recursion-of-mnc.html).

## The Chain

The subcategory follows one chain, printed once:
$$
\{P_k\}
\;\longmapsto\;
P_kAP_l
\;\longmapsto\;
D_P=\bigoplus_kP_kAP_k
\;\longmapsto\;
E_P
\;\longmapsto\;
\{p_k=\tau(P_k\rho)\}
\;\longmapsto\;
N(D_P)
\;\longmapsto\;
\text{j commuting families}.
$$

| step | object | article |
|---|---|---|
| structural | the Peirce corners $P_kAP_l$, their dimensions and multiplication | 2 |
| algebraic | the diagonal subalgebra $D_P$ and its commutativity criterion | 2 |
| informational | the conditional expectation $E_P$, its weights and its deletion | 3 |
| symmetry | the normaliser $N(D_P)$ | 4 |
| composition | the Boolean algebra of commuting families | 5 |
| classification | the space of chosen families and its counts | 6 |
| corners and labels | the square-zero off-diagonal corners, the centraliser of a projection, the labelling datum | 7 |

## Conventions

$A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra, $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ with the conjugate-transpose involution. The trace is the canonical positive trace $\tau$ of Part V, with $\tau(ab)=\tau(ba)$ and $\tau(a^{*}a)>0$ for $a\ne0$; in a matrix block $\tau$ is the matrix trace, in the biquaternion instance $\tau=2\,\mathrm{Sc}$. A state is $\rho\in A^{+}$ with $\tau(\rho)=1$. A projection is a self-adjoint idempotent. A unitary is $U\in A$ with $U^{*}U=UU^{*}=1$.

**Two different words.** The *Peirce family* is the chosen set of projections. The *reduced layer* is the diagonal subalgebra $D_P$, not the family itself. The *Peirce decomposition* is the decomposition of the whole algebra into all corners, diagonal and off-diagonal.

## What This Article Does Not Claim

- It does not claim that $A$ carries a canonical Peirce family. The family is data; different families give different cuts of the same algebra.
- It does not claim that $D_P$ is commutative. Commutativity is the rank-one condition of the proposition above.
- It does not claim that the corners are two-sided ideals. They are subspaces closed under the diagonal actions, and the off-diagonal corners are not ideals in general.
- It does not claim a dynamics, a measurement postulate, an interpretation or a field equation. The reduced layer is an algebra with an involution, a trace and a cone.
- It does not rebuild the matrix Peirce articles for $M_n(\mathbb C)$, $M_2(\mathbb C)$ and $M_4(\mathbb C)$; it states their common finite-dimensional form and cites them.

## Summary

- For a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ and a chosen complete orthogonal family $\{P_k\}$, the Peirce decomposition is $A=\bigoplus_{k,l}P_kAP_l$.
- The reduced layer is the diagonal subalgebra $D_P=\bigoplus_kP_kAP_k$; *reduced* means exactly this diagonal subalgebra of a chosen Peirce family.
- $D_P$ is a unital $*$-subalgebra; it is commutative exactly when every block component $P_{k,i}$ has rank at most one, and then $D_P\cong\mathbb C^{\sum_i n_i}$.
- For $A=M_n(\mathbb C)$ the rank-one families are the decompositions into $n$ orthogonal rank-one projections; $D_P\cong\mathbb C^n$ is a maximal abelian $*$-subalgebra.
- The layer carries a trace-preserving conditional expectation $E_P$ (article 3), a normaliser (article 4), a Boolean algebra for commuting families (article 5), a partial-flag classification (article 6) and the off-diagonal/centraliser/labelling facts (article 7).
- The algebra chooses no family; the family is declared data.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A$ | finite-dimensional unital complex $\mathrm{C}^{*}$-algebra |
| $z_i$ | minimal central projections, $z_iA\cong M_{n_i}(\mathbb C)$ |
| $P_k$ | a member of the chosen complete orthogonal family |
| $P_{k,i}=z_iP_k$ | its component in the $i$-th block |
| $r_{k,i}=\operatorname{rank}P_{k,i}$ | rank of the block component |
| $P_kAP_l$ | the Peirce corner from $l$ to $k$ |
| $D_P=\bigoplus_kP_kAP_k$ | the reduced layer, the diagonal subalgebra |
| $E_P(a)=\sum_kP_kaP_k$ | the diagonal projection, a conditional expectation |
| $\tau$ | the canonical positive trace |
| $\mathcal S(A)$ | the state set |
| $N(D_P)$ | the normaliser of $D_P$ |

## Further Reading

- [The Peirce Decomposition of a Finite-Dimensional C*-Algebra](the-peirce-decomposition-of-a-finite-dimensional-c-star-algebra.html). The corners, their dimensions and the multiplication rule.
- [The Diagonal Projection as a Conditional Expectation](the-diagonal-projection-as-a-conditional-expectation.html). The map $E_P$, its weights and what it deletes.
- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html). The unitaries that keep the family.
- [The Boolean Algebra of $n$ Commuting Peirce Families](the-boolean-algebra-of-n-commuting-peirce-families.html). The joint record of several commuting families.
- [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html). The partial flag manifolds and the biquaternion instance.
- [The Off-Diagonal Corners, the Centraliser and the Labelling Datum](the-off-diagonal-corners-the-centraliser-and-the-labelling-datum.html). Square-zero off-diagonal corners, the centraliser of a projection and the one-bit labelling datum.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html). The parent lead of the finite-dimensional wing.
- [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html). The channel and conditional-expectation setting.
- [The Reduced Informational Theory on Biquaternions: A Declared Axis and Its Diagonal Layer](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html). The $M_2(\mathbb C)$ real-form instance of this layer.
