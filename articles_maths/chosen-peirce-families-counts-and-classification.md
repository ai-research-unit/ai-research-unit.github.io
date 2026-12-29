# __Chosen Peirce Families: Counts and Classification__

## Introduction

The algebra carries no canonical Peirce family, but it does carry a transitive group of unitaries acting on the families. The families with a fixed rank profile are a homogeneous space, and the rank profile is the complete invariant. This article states the classification for $A=M_n(\mathbb C)$ and for a direct sum $A\cong\bigoplus_iM_{n_i}(\mathbb C)$, computes the real dimensions of the spaces of families, and identifies the maximal rank-one case with the maximal abelian $*$-subalgebras.

**Question.** How many Peirce families are there, up to unitary conjugacy and up to relabelling, and what are the dimensions of their parameter spaces?

**Answer.** For $A=M_n(\mathbb C)$ a labelled complete family of orthogonal projections with ranks $r_1,\dots,r_m$ ($r_k\ge1$, $\sum_kr_k=n$) is the homogeneous space
$$
\mathcal F(r_1,\dots,r_m)\cong U(n)\big/\big(U(r_1)\times\cdots\times U(r_m)\big),
$$
of real dimension $n^{2}-\sum_kr_k^{2}$. The rank profile, up to permutation, is the complete $U(n)$-conjugacy invariant. For a direct sum $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ a family is a blockwise family, the parameter space is the product over the blocks, and its real dimension is $\sum_i(n_i^{2}-\sum_kr_{k,i}^{2})$. The rank-one families correspond to the maximal abelian $*$-subalgebras. In the simple case their space is $U(n)/(T^n\rtimes S_n)$, of real dimension $n^{2}-n$; at $n=2$ it is $\mathbb{RP}^{2}$.

## The Simple Matrix Case

Let $A=M_n(\mathbb C)$. A labelled complete orthogonal family $\{P_1,\dots,P_m\}$ has ranks $r_k=\operatorname{rank}P_k\ge1$ with $\sum_kr_k=n$. Let $V_k=\operatorname{im}P_k\subseteq\mathbb C^n$; then
$$
\mathbb C^n=V_1\oplus\cdots\oplus V_m,\qquad \dim V_k=r_k,
$$
and the family is exactly the unordered or labelled orthogonal decomposition into the subspaces $V_k$.

**Theorem (the homogeneous space).** For a fixed ordered rank profile $(r_1,\dots,r_m)$, the map
$$
U(n)\to\mathcal F(r_1,\dots,r_m),\qquad U\mapsto (UP_1^{(0)}U^{*},\dots,UP_m^{(0)}U^{*})
$$
from the standard decomposition is surjective, and its fibre at the standard family is the block-diagonal subgroup $U(r_1)\times\cdots\times U(r_m)$. Hence
$$
\mathcal F(r_1,\dots,r_m)\cong U(n)\big/\big(U(r_1)\times\cdots\times U(r_m)\big),
\qquad
\dim_{\mathbb R}\mathcal F=n^{2}-\sum_{k=1}^{m}r_k^{2}.
$$

*Proof.* $U(n)$ acts transitively on orthonormal decompositions of $\mathbb C^n$ with the given dimensions: map an orthonormal basis adapted to the standard decomposition to one adapted to the target. A unitary fixes the standard family exactly when it preserves every summand $V_k$, i.e. when it is block diagonal with blocks in $U(r_k)$; the stabiliser is therefore the product. The dimension of $U(n)$ is $n^{2}$ and that of $U(r)$ is $r^{2}$, giving the dimension formula. ∎

**Theorem (the rank profile is the invariant).** Two complete orthogonal families in $M_n(\mathbb C)$ are conjugate by a unitary if and only if they have the same multiset of ranks. Every permuted rank profile with the same multiset gives the same conjugacy class after relabelling the projections.

*Proof.* Conjugation preserves ranks, so the multiset of ranks is invariant. Conversely, two decompositions with the same multiset of ranks are carried to one another by a unitary: match summands of equal dimension and choose an orthonormal basis in each. Relabelling permutes the projections and leaves the multiset unchanged; the stabiliser of the standard family contains the permutations of equal-rank summands, so the quotient by relabelling is the symmetric group on each rank class. ∎

**Corollary (the unlabelled space).** For a rank profile with $m_r$ summands of rank $r$,
$$
\mathcal F_{\mathrm{unlabelled}}(r_1,\dots,r_m)
\cong
U(n)\Big/\Big(\prod_r U(r)^{m_r}\rtimes\prod_rS_{m_r}\Big),
$$
with the same real dimension $n^{2}-\sum_kr_k^{2}$. The permutation quotient is finite.

*Proof.* The labelling of equal-rank projections is not part of the geometric data; quotienting by the permutations of equal-rank summands gives the displayed space. ∎

## The Rank-One Case and the Maximal Abelian Subalgebras

**Theorem (rank-one families are the maximal abelian $*$-subalgebras).** For $A=M_n(\mathbb C)$, a complete orthogonal family is rank one if and only if its diagonal subalgebra $D_P$ is a maximal abelian $*$-subalgebra. The space of such families (unlabelled) is
$$
\mathcal M_n:=U(n)\big/\big(T^n\rtimes S_n\big),\qquad T^n=U(1)^n,
$$
of real dimension $n^{2}-n$. Every maximal abelian $*$-subalgebra of $M_n(\mathbb C)$ is of this form and all are $U(n)$-conjugate.

*Proof.* If all $P_k$ have rank one, then $m=n$ and $D_P\cong\mathbb C^n=\operatorname{span}\{P_1,\dots,P_n\}$. The commutant of $D_P$ in $M_n(\mathbb C)$ is $D_P$: an operator commuting with every $P_k$ preserves every line $\operatorname{im}P_k$ and is diagonal in the decomposition, hence lies in $D_P$. If some $P_k$ has rank $r\ge2$, the corner $P_kM_nP_k\cong M_r(\mathbb C)$ is noncommutative, so $D_P$ is not abelian. Conversely, a maximal abelian $*$-subalgebra $D$ of $M_n(\mathbb C)$ is a commutative finite-dimensional $\mathrm{C}^{*}$-algebra, hence $\mathbb C^m$; its minimal projections are $m$ nonzero orthogonal projections summing to $1$, with $\sum\operatorname{rank}=n$ and each rank at least one, so $m=n$ and every rank is one. The unitary orbit is transitive by the theorem above, and the stabiliser of the standard diagonal is $T^n\rtimes S_n$. ∎

**The dimensions.** For rank-one families,
$$
\dim_{\mathbb R}\mathcal M_n=U(n)\ \text{dimension }n^{2}\ \text{minus}\ T^n\rtimes S_n\ \text{dimension }n
=n^{2}-n.
$$
A short table:

| $n$ | rank-one family $U(n)/(T^n\rtimes S_n)$ | real dimension $n^2-n$ |
|---|---|---|
| $2$ | $\mathbb{RP}^{2}$ | $2$ |
| $3$ | $\mathcal M_3$ | $6$ |
| $4$ | $\mathcal M_4$ | $12$ |

**The case $n=2$.** $U(2)/(T^2\rtimes S_2)$ is the space of unordered pairs of orthogonal lines in $\mathbb C^2$. A line $L$ determines its orthogonal complement $L^\perp$; the pair is $\{L,L^\perp\}$, so the line and its complement give the same pair. In the Bloch-sphere picture the rank-one projections are $\tfrac12(1+\vec n\cdot\vec\sigma)$ with $\vec n\in S^2$; the complement is $-\vec n$, and the unordered pair is the class of $\vec n$ modulo sign. Thus
$$
\mathcal M_2\cong S^2/\{\pm1\}\cong\mathbb{RP}^{2}.
$$
This is the space of real axes of the biquaternion reduced section, where the axis is a real unit pure biquaternion modulo sign.

**The other rank profiles.** The profile with two parts $(r,n-r)$ has dimension
$$
n^{2}-r^{2}-(n-r)^{2}=2r(n-r).
$$
For $n=3$ the nontrivial profiles are $(1,1,1)$ of dimension $6$ and $(2,1)$ of dimension $4$. For $n=4$: $(1,1,1,1)$ dimension $12$; $(2,1,1)$ dimension $10$; $(2,2)$ dimension $8$; $(3,1)$ dimension $6$.

## The Direct Sum of Matrix Blocks

Now let $A\cong\bigoplus_{i=1}^{s}M_{n_i}(\mathbb C)$ with minimal central projections $z_i$. A complete orthogonal family $P_1,\dots,P_m$ decomposes into block components $P_{k,i}=z_iP_k$. In each block $i$, the nonzero $P_{k,i}$ form a complete orthogonal family; put
$$
r_{k,i}=\operatorname{rank}P_{k,i},\qquad \sum_{k=1}^{m}r_{k,i}=n_i.
$$
The **rank matrix** is the array $(r_{k,i})$.

**Theorem (blockwise classification).** For a fixed rank matrix and a labelling of the family,
$$
\mathcal F(r_{\bullet\bullet})
\cong
\prod_{i=1}^{s}\Big(U(n_i)\big/\prod_{k=1}^{m}U(r_{k,i})\Big),
$$
with the convention that $U(0)$ is trivial. Its real dimension is
$$
\dim_{\mathbb R}\mathcal F(r_{\bullet\bullet})
=\sum_{i=1}^{s}\Big(n_i^{2}-\sum_{k=1}^{m}r_{k,i}^{2}\Big).
$$
Two labelled families are $U(A)$-conjugate if and only if they have the same rank matrix; the unlabelled classification additionally quotients by permutations of labels that preserve the whole rank matrix.

*Proof.* The unitary group of $A$ is $\prod_iU(n_i)$ acting blockwise. In each block the simple-case theorem classifies the block family by its ranks $r_{k,i}$; the choices in different blocks are independent, and the family $P_k=\sum_iP_{k,i}$ is assembled from them. ∎

**The rank-one-in-each-block case.** If $r_{k,i}\in\{0,1\}$ for all $k,i$, then $D_P$ is a maximal abelian $*$-subalgebra, and
$$
D_P\cong\mathbb C^{\sum_i n_i},\qquad
\dim_{\mathbb R}\mathcal F=\sum_i(n_i^{2}-n_i).
$$
For a fixed rank matrix the labelled space is the product over blocks of the block spaces, of real dimension $\sum_i(n_i^{2}-n_i)$; the unlabelled space is a finite quotient of it. The algebra has a maximal family of this kind as soon as a maximal family of rank-one projections is chosen in each block.

**A rank-one block family is still one family.** A family may have a member $P_k$ with rank one in several blocks at once; the rank matrix records this, and the blockwise classification counts the independent choices in the blocks. For example $A=\mathbb C\oplus\mathbb C$ ($n_1=n_2=1$) has only the trivial family $P_1=1$ with rank matrix $(1,1)$; the algebra is commutative and its reduced layer is itself.

## The Biquaternion Instance and the Count of Semisimple Families

At the biquaternion algebra $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ the rank-one family has profile $(1,1)$; the space is $\mathcal M_2\cong\mathbb{RP}^{2}$, the declared axis modulo sign. This is the parameter space of the axis family of [The Reduced Informational Theory on Biquaternions](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html).

**Remark (why the biquaternion count also mentions a four-real-dimensional family).** In $M_2(\mathbb C)$ a maximal commutative subalgebra need not be a $*$-subalgebra. The algebras $\mathbb C[v]=\mathbb C\cdot1\oplus\mathbb C\cdot v$ generated by a complex line $[v]$ in the three-dimensional complex space of pure biquaternions with $v^{2}\ne0$ form a family of semisimple maximal commutative subalgebras of real dimension $4$ (an open subset of $\mathbb{CP}^{2}$). The $*$-closed ones among them are exactly the lines generated by real pure elements, which form the subfamily $\mathbb{RP}^{2}$ of real dimension $2$. The Peirce diagonals of this article are the $*$-closed ones; the scope sentence *reduced = the diagonal subalgebra of a chosen Peirce family* selects the $\mathbb{RP}^{2}$ subfamily.

## What This Article Does Not Claim

- It does not claim that the algebra has a canonical family; the classification describes the space of choices, not a distinguished point.
- It does not claim that all families are conjugate; the rank matrix is the invariant, and different rank profiles give different orbits.
- It does not treat the action of the normaliser beyond the quotient by relabelling; the normaliser is article 4.
- It does not count non-$*$-closed commutative subalgebras except in the remark above; the Peirce diagonals are the $*$-closed ones.

## Summary

- For $A=M_n(\mathbb C)$ a labelled complete family of ranks $(r_1,\dots,r_m)$ is the homogeneous space $U(n)/(U(r_1)\times\cdots\times U(r_m))$, of real dimension $n^{2}-\sum_kr_k^{2}$.
- The rank profile, up to permutation, is the complete $U(n)$-conjugacy invariant.
- The rank-one families correspond to the maximal abelian $*$-subalgebras; their space is $U(n)/(T^n\rtimes S_n)$, of real dimension $n^{2}-n$.
- At $n=2$ this space is $\mathbb{RP}^{2}$; it is the biquaternion axis family.
- For $A\cong\bigoplus_iM_{n_i}(\mathbb C)$ the classification is blockwise, the parameter space is the product of the block spaces, and the dimension is $\sum_i(n_i^{2}-\sum_kr_{k,i}^{2})$.
- The rank matrix is the invariant; a maximal abelian family in each block has dimension $\sum_i(n_i^{2}-n_i)$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $r_k=\operatorname{rank}P_k$ | rank of a projection in the simple case |
| $(r_1,\dots,r_m)$ | rank profile |
| $\mathcal F(r_1,\dots,r_m)$ | space of labelled families |
| $U(n)/(U(r_1)\times\cdots\times U(r_m))$ | the homogeneous space |
| $T^n=U(1)^n$ | diagonal torus |
| $\mathcal M_n=U(n)/(T^n\rtimes S_n)$ | rank-one families, maximal abelian $*$-subalgebras |
| $r_{k,i}=\operatorname{rank}(z_iP_k)$ | rank matrix entry |
| $n^{2}-\sum_kr_k^{2}$ | real dimension in the simple case |

## Further Reading

- [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html). The lead of the subcategory.
- [The Peirce Decomposition of a Finite-Dimensional C*-Algebra](the-peirce-decomposition-of-a-finite-dimensional-c-star-algebra.html). The corners and their dimensions.
- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html). The stabiliser of the family.
- [The Diagonal Projection as a Conditional Expectation](the-diagonal-projection-as-a-conditional-expectation.html). The projection onto the diagonal.
- [The Boolean Algebra of $n$ Commuting Peirce Families](the-boolean-algebra-of-n-commuting-peirce-families.html). Several families at once.
- [The Reduced Informational Theory on Biquaternions](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html). The $M_2(\mathbb C)$ instance and the four-dimensional semisimple family.
- [The Peirce Decomposition in $n$ Dimensions](the-peirce-decomposition-in-n-dimensions.html). The matrix rank-one decomposition.
