# __The Category of Modules over the Reduced Biquaternion Algebra__

## Introduction

The reduced biquaternion algebra is the commutative complex algebra $\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$, written with the idempotent basis $\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r})$, $\Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r})$ and the coordinates $Q_\pm=Q_t\mp iQ_r$. A **module** over it is a complex vector space $M$ with a multiplication $\mathbb B_{\mathrm{red}}\times M\to M$ that is $\mathbb C$-bilinear, associative and unital. This article describes the whole category $\mathrm{Mod}(\mathbb B_{\mathrm{red}})$: its objects, its arrows, its simples, its projectives, its length, and the bimodule layer. The category is small in the technical sense that every object is determined by a pair of complex vector spaces, and the article proves the equivalence
$$
\mathrm{Mod}(\mathbb B_{\mathrm{red}})\simeq \mathrm{Vect}_{\mathbb C}\times\mathrm{Vect}_{\mathbb C}
$$
with the product category of complex vector spaces.

**The results.**
1. **The pair decomposition.** Every module is of the form $(V_+,V_-)$ with $V_\pm=\Pi_{\mathrm{id},\pm}M$; the action is $\breve Q\cdot(v_+,v_-)=(Q_+v_+,Q_-v_-)$.
2. **The identifications.** A module is equivalently a complex vector space $V$ with a decomposition $V=V_+\oplus V_-$, equivalently a pair of commuting idempotent endomorphisms; the pair of dimensions $(\dim V_+,\dim V_-)$ is the **signature of the module**.
3. **The simples.** There are exactly two isomorphism classes of simple modules: $S_+=( \mathbb C,0)$ and $S_-=(0,\mathbb C)$, each of complex dimension $1$.
4. **The regular module.** $\mathbb B_{\mathrm{red}}$ itself is $( \mathbb C,\mathbb C)=S_+\oplus S_-$: the two idempotent lines are the two simple direct summands, and the algebra is the product of the two lines.
5. **The ideals.** The ideals of the algebra are $0$, $\mathbb C\Pi_{\mathrm{id},++}$, $\mathbb C\Pi_{\mathrm{id},--}$, $\mathbb B_{\mathrm{red}}$; they form the four-element Boolean lattice. Every ideal is a direct summand; the algebra has no square-zero ideal and no nilpotent ideal.
6. **Submodules, quotients, sums.** Submodules of $(V_+,V_-)$ are the pairs $(W_+,W_-)$ of subspaces; quotients are $(V_+/W_+,V_-/W_-)$; the intersection and the sum are taken componentwise; the lattice of submodules is the product of the two subspace lattices.
7. **Hom and the equivalence.** $\operatorname{Hom}_A((V_+,V_-),(W_+,W_-))=\operatorname{Hom}(V_+,W_+)\times\operatorname{Hom}(V_-,W_-)$; the functor $M\mapsto(\Pi_+M,\Pi_-M)$ is an equivalence of categories with quasi-inverse $(V_+,V_-)\mapsto V_+\oplus V_-$.
8. **Semisimplicity.** Every module is a direct sum of simples, hence projective and injective; every short exact sequence splits; the global dimension is $0$.
9. **The length.** The length of $(V_+,V_-)$ is $\dim_{\mathbb C}V_++\dim_{\mathbb C}V_-$; a finite-length module is a finite-dimensional one, and $( \mathbb C,\mathbb C)$ has length $2$ with composition factors $S_+,S_-$.
10. **The bimodule layer.** A $\mathbb B_{\mathrm{red}}$-bimodule is a quadruple $(V_{++},V_{+-},V_{-+},V_{--})$ with the two idempotents acting on the two sides; the bimodule category is the category of $\mathbb C^{4}$-modules, and the regular bimodule is the sum of the four rank-one corners.
11. **The comparison with the matrix side.** In $\mathrm{Mod}(M_2(\mathbb C))$ there is a single simple module $\mathbb C^{2}$, the algebra is simple, and every module is a sum of copies of one simple; the reduced category has two simples of dimension $1$, and the multiplicity of the two is independent.

**The warning.** The reduced category is **not** semisimple for the wrong reason: it is semisimple because it is a product of two fields, not because of any compactness or averaging argument. In a product algebra the two simple blocks are the two lines, and the two dimensions $(\dim V_+,\dim V_-)$ are the only invariants of an object.

**The boundaries.** The algebra, its basis and the multiplication: *Reduced Biquaternion Space*; the idempotents and the Peirce decomposition: *The Peirce Decomposition of the Reduced Biquaternion Algebra*, *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*; the ideals: *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*; the units: *The Group of Invertibles of the Algebra of the Reduced Biquaternions*; the algebra's own matrix model: *Reduced Biquaternion Objects and Their Matrix Correspondences*; the linear representations: *Introduction to Reduced Biquaternion Linear Representations*.

**Notation.** $\breve Q=Q_t+Q_r\vec u_{\mathrm r}=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$, $Q_\pm=Q_t\mp iQ_r$; $A=\mathbb B_{\mathrm{red}}$; $e_+=\Pi_{\mathrm{id},++}$, $e_-=\Pi_{\mathrm{id},--}$; $e_\pm^{2}=e_\pm$, $e_+e_-=0$, $e_++e_-=1$.

## Modules Are Pairs of Complex Vector Spaces

**Theorem (the decomposition).** Let $M$ be a module over $A$. Then
$$
M=e_+M\oplus e_-M,
$$
and the two summands are $A$-submodules on which $e_+$ and $e_-$ act as the identity and the zero map respectively: for $v\in e_+M$ one has $e_+v=v$, $e_-v=0$; for $v\in e_-M$ one has $e_-v=v$, $e_+v=0$.

*Proof.* The identity $1=e_++e_-$ gives $M=e_+M+e_-M$ for the image of an idempotent: $v=1\cdot v=e_+v+e_-v$. If $v\in e_+M\cap e_-M$, write $v=e_+w=e_-w'$; then $e_+v=e_+^{2}w=e_+w=v$ and $e_+v=e_+e_-w'=0$, so $v=0$: the sum is direct. For $v=e_+w$, $e_+v=e_+^{2}w=v$ and $e_-v=e_-e_+w=0$. The summands are $A$-submodules because $A$ is commutative and $e_\pm a\in Ae_\pm$, so $a\,e_\pm w=e_\pm(a w)\in e_\pm M$.

**Corollary (the coordinates).** For $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$ and $m=m_++m_-$ with $m_\pm\in e_\pm M$,
$$
\breve Q\cdot m=Q_+\,m_++Q_-\,m_-.
$$

*Proof.* $\breve Q\cdot m=(e_+\breve Q+e_-\breve Q)m=Q_+e_+m+Q_-e_-m$ because $e_\pm\breve Q=Q_\pm e_\pm$ (the identity of the Peirce decomposition: $e_\pm\breve Q=Q_\pm e_\pm$).

**Definition (the signature).** The **signature of the module** $M$ is the ordered pair $(\dim_{\mathbb C}e_+M,\dim_{\mathbb C}e_-M)$, possibly infinite.

**Proposition (the module is a pair).** The assignment $M\mapsto(e_+M,e_-M)$ is a bijection between the isomorphism classes of $A$-modules and the pairs $(V_+,V_-)$ of complex vector spaces, with the action $\breve Q\cdot(v_+,v_-)=(Q_+v_+,Q_-v_-)$.

*Proof.* Given $(V_+,V_-)$ the formula defines a module: $1\cdot(v_+,v_-)=(v_+,v_-)$ since $1_+=1_-=1$; $(\breve Q\breve P)_\pm=Q_\pm P_\pm$, so $(\breve Q\breve P)\cdot v=Q_+P_+v_++Q_-P_-v_-=\breve Q\cdot(\breve P\cdot v)$; the map is $\mathbb C$-bilinear. Conversely a module gives the pair by the theorem. The two constructions are inverse up to the canonical isomorphism $M\cong e_+M\oplus e_-M$ and the identity on pairs.

**Corollary (the module is a decomposition of one space).** An $A$-module is equivalent to a complex vector space $V$ together with an idempotent endomorphism $p$ (set $V_+=pV$, $V_-=(1-p)V$); the algebra acts by $a\mapsto a_+p+a_-(1-p)$.

*Proof.* Given $(V_+,V_-)$, set $V=V_+\oplus V_-$ and let $p$ be the projection on the first summand; given $(V,p)$, set $V_+=pV$, $V_-=(1-p)V$.

## The Simple Modules

**Definition (simple).** A module $S\neq0$ is **simple** if its only submodules are $0$ and $S$.

**Theorem (the classification of the simples).** A module $(V_+,V_-)$ is simple if and only if it is $(\mathbb C,0)$ or $(0,\mathbb C)$; these two modules are not isomorphic, and the simple modules are exactly
$$
S_+=( \mathbb C,0),\qquad S_-=(0,\mathbb C),
$$
both of complex dimension $1$.

*Proof.* The submodules of $(V_+,V_-)$ are the pairs $(W_+,W_-)$ with $W_\pm\subset V_\pm$ (this is the content of the theorem on submodules below, used in the elementary direction: any subspace of $V_+$ with $V_-\supset\{0\}$ exactly gives a submodule). The pair $(V_+,V_-)$ has a submodule other than $0$ and itself iff one of the two components has a proper nonzero subspace or the other component is nonzero: that is, iff $\dim V_++\dim V_-\ge 2$. Hence the simple modules are exactly those with $\dim V_++\dim V_-=1$. The two cases are the two listed modules; they are non-isomorphic because the idempotents act differently: on $S_+$ the idempotent $e_+$ acts as the identity, on $S_-$ as zero.

**Theorem (every module is a sum of simples).** Every module $M$ is a direct sum of copies of $S_+$ and copies of $S_-$:
$$
M\cong S_+^{(\dim V_+)}\oplus S_-^{(\dim V_-)}.
$$

*Proof.* Choose bases $(u_i)$ of $V_+$ and $(w_j)$ of $V_-$; the modules $\mathbb C u_i$ with the action of $S_+$ and $\mathbb C w_j$ with the action of $S_-$ are submodules isomorphic to $S_+$ and $S_-$, and $M$ is their direct sum by the definition of the sum in pairs.

**Corollary (the simples are the two characters of dimension one).** The simple modules are precisely the two algebra homomorphisms $A\to\mathbb C$, $\breve Q\mapsto Q_\pm$: the simple modules of complex dimension one are the characters, and there are exactly two.

*Proof.* A one-dimensional module is a homomorphism $A\to\operatorname{End}_{\mathbb C}(\mathbb C)=\mathbb C$; an algebra homomorphism sends $1$ to $1$ and the idempotents to idempotents of $\mathbb C$: $e_+\mapsto\epsilon_+\in\{0,1\}$, $e_-\mapsto1-\epsilon_+$. Two choices give the two characters.

## The Regular Module and the Ideals

**Theorem (the regular module).** As a module over itself, $A$ is the direct sum $Ae_+\oplus Ae_-$ of two simple modules; the left multiplication is the regular action, the module $A$ has signature $(1,1)$, and its length is $2$.

*Proof.* $A=e_+A\oplus e_-A$ by the theorem of decomposition; $e_\pm A=\mathbb C e_\pm$ is the complex line spanned by the idempotent, of dimension $1$, and the action on it is the character $\breve Q\mapsto Q_\pm$: so $e_\pm A\cong S_\pm$. The signature $(1,1)$ and the length $2$ follow.

**Theorem (the ideals).** The ideals of $A$ are exactly
$$
0,\qquad \mathbb C e_+,\qquad \mathbb C e_-,\qquad A=\mathbb C e_+\oplus\mathbb C e_-,
$$
and they form a lattice isomorphic to the Boolean lattice of the four subsets of $\{+,-\}$.

*Proof.* Let $I$ be an ideal and $\breve Q=Q_+e_++Q_-e_-\in I$. Multiply by $e_+$: $e_+\breve Q=Q_+e_+\in I$. So inside $I$ one finds $Q_+e_+$ for every spot where the coordinate $Q_+\neq0$; if $I$ contains an element with $Q_+\neq0$ then $e_+\in I$ (divide by $Q_+$) and hence $\mathbb C e_+\subset I$. Likewise for $e_-$. Thus $I$ is the sum of the subset of the two lines $\{ \mathbb C e_+,\mathbb C e_-\}$ corresponding to nonzero coordinates appearing in $I$: four possibilities, the four listed.

**Corollary (the lattice).** The lattice of ideals is distributive, has four elements, and is complemented: $0$ is the bottom, $A$ the top, the two lines are the atoms and the coatoms at once. The algebra is the direct sum of its two minimal ideals, and each minimal ideal is generated by an idempotent.

*Proof.* The meet of the two lines is $0$ (the coordinates cannot both be nonzero), their join is $A$; there are no other ideals by the theorem. Each line is generated by its idempotent, $e_\pm A=\mathbb C e_\pm$.

## Submodules, Quotients, Sums

**Theorem (submodules).** The submodules of the module $(V_+,V_-)$ are exactly the pairs $(W_+,W_-)$ of complex subspaces $W_\pm\subset V_\pm$. The submodule lattice is the product of the two subspace lattices, with componentwise intersection, sum, $0=(0,0)$ and top $(V_+,V_-)$.

*Proof.* A submodule is a subset stable under the two characters; it splits as the two intersections with the two summands by the decomposition theorem; conversely a pair of subspaces is stable. The lattice operations are componentwise because the action is componentwise.

**Corollary (quotients).** For a submodule $(W_+,W_-)\subset(V_+,V_-)$ the quotient is $(V_+/W_+,V_-/W_-)$, and the short exact sequence splits: $(V_+,V_-)\cong(W_+,W_-)\oplus((V_+/W_+),(V_-/W_-))$.

*Proof.* The quotient module is defined by the universal property and the decomposition of the quotient $V_+/W_+\oplus V_-/W_-$ gives the stated pair; a splitting is given by choosing complements of $W_\pm$ in $V_\pm$ (the axiom of choice in the infinite-dimensional case).

**Theorem (the product of modules).** For a family $(M_i)_{i\in I}$ with $M_i=(V_{i+},V_{i-})$, the direct product and the direct sum are
$$
\prod_i M_i=\Bigl(\prod_i V_{i+},\prod_i V_{i-}\Bigr),\qquad \bigoplus_i M_i=\Bigl(\bigoplus_i V_{i+},\bigoplus_i V_{i-}\Bigr).
$$

*Proof.* The two characters act coordinatewise, and a submodule of a product is a subproduct of submodules by the submodule theorem; the sum is the subset of families with finite support in each of the two coordinates.

**Proposition (the Hom).** For two modules $(V_+,V_-)$ and $(W_+,W_-)$,
$$
\operatorname{Hom}_A\bigl((V_+,V_-),(W_+,W_-)\bigr)=\operatorname{Hom}_{\mathbb C}(V_+,W_+)\times\operatorname{Hom}_{\mathbb C}(V_-,W_-),
$$
a complex vector space of dimension $\dim V_+\dim W_++\dim V_-\dim W_-$ in the finite-dimensional case; and $\operatorname{End}_A(V_+,V_-)=\operatorname{End}_{\mathbb C}(V_+)\times\operatorname{End}_{\mathbb C}(V_-)$.

*Proof.* A homomorphism $f$ must satisfy $f(\breve Q v)=\breve Q f(v)$ for all $\breve Q$; taking $\breve Q=e_\pm$ gives $f(e_\pm V_\pm)\subset e_\pm W_\pm$, so $f=f_+\oplus f_-$ with $f_\pm\in\operatorname{Hom}(V_\pm,W_\pm)$; conversely any such pair commutes with every $\breve Q$ because the action on each summand is the scalar multiplication by $Q_\pm$.

## The Equivalence of Categories

**Theorem (the equivalence).** The functor $F\colon\mathrm{Mod}(A)\to\mathrm{Vect}_{\mathbb C}\times\mathrm{Vect}_{\mathbb C}$, $M\mapsto(e_+M,e_-M)$, $f\mapsto(f|_{e_+M},f|_{e_-M})$, is an equivalence of categories, with quasi-inverse $G(V_+,V_-)=V_+\oplus V_-$ and the two characters as action.

*Proof.* $F$ is defined on arrows by the Hom proposition and is a functor because restriction is additive and preserves composition. $FG=\mathrm{id}$ the functor because $e_\pm(V_+\oplus V_-)=V_\pm$. $GF$ is naturally isomorphic to the identity: the natural transformation is the canonical map $e_+M\oplus e_-M\to M$, $(u,v)\mapsto u+v$, which is an isomorphism by the decomposition theorem and is natural because a module map is diagonal.

**Corollary (the categorical properties are read coordinatewise).** A sequence of modules is exact iff both component sequences are exact; a module is projective iff both components are projective complex vector spaces, hence iff both are free; a module is injective iff both components are injective; a module is of finite length iff it is finite-dimensional; a module is finitely generated iff both components are finite-dimensional.

*Proof.* The functor $F$ is an equivalence, so it preserves and reflects exact sequences; over a field every vector space is projective and injective (a basis gives a splitting for projections; every space embeds in a space with a retraction), hence every module is both; finite generation in each coordinate is finite dimension.

**Theorem (every module is projective and injective).** The algebra $A$ is semisimple, the global dimension is $0$, and every short exact sequence of $A$-modules splits.

*Proof.* Every module is a sum of simple modules by the theorem on modules, and the exact sequence splits by the splitting of quotients. The global dimension is the supremum of the projective dimensions, all $0$.

**Corollary (simplicity of the algebra in the categorical sense).** The algebra $A$ is the product of two simple algebras $\mathbb C$, hence semisimple, and its two simple modules are the two blocks; the centre is $\mathbb C\oplus\mathbb C=A$ itself.

*Proof.* $A=\mathbb C e_+\oplus\mathbb C e_-$ with the product in the two factors; the centre of a product of commutative algebras is the product.

## The Length and the Composition Factors

**Theorem (the length).** For a finite-dimensional module $(V_+,V_-)$ the length is $\dim V_++\dim V_-$, and the composition factors are $S_+$ repeated $\dim V_+$ times and $S_-$ repeated $\dim V_-$ times. In particular the regular module has the composition series $0\subset\mathbb C e_+\subset A$ with factors $S_+,S_-$.

*Proof.* Refine a direct sum decomposition into simples: any maximal chain of submodules adds one dimension at a time by the submodule theorem, so it has $\dim V_++\dim V_-$ steps; the Jordan–Hölder theorem makes the length independent of the chain. The series displayed for $A$ has the quotient $A/\mathbb C e_+\cong\mathbb C e_-\cong S_-$.

**Corollary (the length is not the dimension).** $\dim_{\mathbb C}(\mathbb C,\mathbb C)=2$ and length $2$; $\dim_{\mathbb C}(0,\mathbb C)=1$ and length $1$; the length of the module and the complex dimension coincide, and both are the sum of the two coordinates.

*Proof.* Both formulas give the sum of the dimensions of the two coordinates.

## The Bimodule Layer

**Definition (the bimodule).** A **bimodule** over $A$ is a complex vector space $M$ with a left and a right action by $A$ that are both unital and associative and commute. The two-sided idempotents $e_+,e_-$ act on the left and on the right, and the **corners** are the four spaces
$$
M_{\sigma\tau}=e_\sigma M e_\tau,\qquad \sigma,\tau\in\{+,-\}.
$$

**Theorem (the four corners).**
$$
M=\bigoplus_{\sigma,\tau}M_{\sigma\tau},\qquad a\cdot m_{\sigma\tau}\cdot b=(a_\sigma b_\tau)\,m_{\sigma\tau},
$$
so a bimodule is the same thing as a quadruple $(M_{++},M_{+-},M_{-+},M_{--})$ of complex vector spaces, and $\mathrm{Bimod}(A)\simeq\mathrm{Mod}(\mathbb C^{4})$ as categories.

*Proof.* $1=e_++e_-$ on both sides gives $M=\bigoplus_{\sigma,\tau}e_\sigma Me_\tau$, with the four summands pairwise disjoint: an element of $M_{\sigma\tau}$ is characterised by $e_\sigma m=m$ and $m e_\tau=m$, and a different pair would force it to be $0$. On $M_{\sigma\tau}$ the left action of $\breve Q$ is multiplication by $Q_\sigma e_\sigma$ and the right by $P_\tau e_\tau$, so the formula is $Q_\sigma P_\tau m_{\sigma\tau}$: the action factors through the four characters of $A\otimes_{\mathbb C}A^{\mathrm{op}}\cong\mathbb C^{4}$, and the two actions commute because the scalars do.

**Corollary (the regular bimodule).** $A$ as a bimodule over itself is the sum of the two corners $A_{\sigma\sigma}=\mathbb C e_\sigma$ ($\sigma=\pm$) and the two off-diagonal corners $A_{+-}=A_{-+}=0$. The algebra is **not** the sum of four nonzero corners: the two off-diagonal corners vanish because $e_+e_-=0$ in $A$ itself.

*Proof.* Compute $e_\sigma A e_\tau=\mathbb C e_\sigma e_\tau$; for $\sigma\neq\tau$ the product of the idempotents vanishes; for $\sigma=\tau$ it is $\mathbb C e_\sigma$.

**Theorem (the relation between the two levels).** The category of left modules and the category of bimodules are not the same: a left module has two corners $e_\sigma M$, a bimodule has four, and the bimodule category is $\mathrm{Mod}(\mathbb C^{4})$. A left module, viewed as a bimodule with the trivial right action, has the two corners $M_{\sigma\sigma}=e_\sigma M$ and the two off-diagonal corners zero.

*Proof.* The left action of $A$ has the two characters, the two-sided action has the four products of characters; a left module is a special bimodule where the right action is absent.

## The Comparison with the Matrix Side

**Theorem (the two kinds of simple).** In $\mathrm{Mod}(M_2(\mathbb C))$ there is a single simple module of complex dimension $2$, $S=\mathbb C^{2}$, and every module is a direct sum of copies of $S$; in $\mathrm{Mod}(A)$ there are two simples of complex dimension $1$, $S_+$ and $S_-$, and the two multiplicities are independent. Both categories are semisimple with global dimension $0$.

*Proof.* $M_2(\mathbb C)$ is simple: its ideals are $0$ and the whole algebra (the matrix units generate it), so the only simple module is $\mathbb C^{2}$ and the Wedderburn theory gives the unique simple module; the reduced algebra is the product of two copies of $\mathbb C$, so its simples are the two one-dimensional ones, one per block. Semisimplicity: in the matrix case every module is $\operatorname{Hom}_{M_2}(M_2,V)$... equivalently a sum of copies of $\mathbb C^{2}$; in the reduced case the theorem above.

**Corollary (the invariants of an object).** On the matrix side the invariant of a finite module is a single integer, the multiplicity of $S$ (the complex dimension divided by $2$); on the reduced side the invariant is a pair of integers, the signature $(\dim V_+,\dim V_-)$. The reduced category therefore has strictly more isomorphism classes in every complex dimension.

*Proof.* The two classifications of the finite modules; for a fixed complex dimension $n$ the reduced side has $n+1$ isomorphism classes $( \mathbb C^{k},\mathbb C^{n-k})$... precisely the pairs $(\dim V_+,\dim V_-)$ with sum $n$, and the matrix side has one class.

**Remark (the two sides carry the same algebra of operators).** The algebra $\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)$ is the same at the two levels: the endomorphisms of the algebra $A$ as a complex space are the $2\times2$ complex matrices in the idempotent frame, and the left and right multiplications become the two diagonal operators on that frame. This is the content of *The Endomorphisms of the Reduced Biquaternion Algebra*, where the operator space is treated for itself.

## Summary

| object | value |
|---|---|
| module | a pair $(V_+,V_-)$, the action $\breve Q\cdot(v_+,v_-)=(Q_+v_+,Q_-v_-)$ |
| simples | $S_+=( \mathbb C,0)$, $S_-=(0,\mathbb C)$; two classes, dimension $1$ |
| regular module | $A=S_+\oplus S_-$, signature $(1,1)$, length $2$ |
| ideals | $0$, $\mathbb C e_+$, $\mathbb C e_-$, $A$; the four-element Boolean lattice |
| submodules | pairs of subspaces; lattice product |
| Hom | $\operatorname{Hom}(V_+,W_+)\times\operatorname{Hom}(V_-,W_-)$ |
| equivalence | $\mathrm{Mod}(A)\simeq\mathrm{Vect}_{\mathbb C}\times\mathrm{Vect}_{\mathbb C}$ |
| semisimplicity | yes; every module projective and injective; global dimension $0$ |
| length | $\dim V_++\dim V_-$; factors $S_\pm$ with multiplicities $\dim V_\pm$ |
| bimodule | quadruple $(V_{++},V_{+-},V_{-+},V_{--})$; $\mathrm{Bimod}(A)\simeq\mathrm{Mod}(\mathbb C^{4})$ |
| matrix side | one simple of dimension $2$; invariant the multiplicity; reduced side invariant the pair |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A=\mathbb B_{\mathrm{red}}$ | the reduced biquaternion algebra $\mathbb C\oplus\mathbb C$ | *Reduced Biquaternion Space* |
| $e_\pm=\Pi_{\mathrm{id},\pm}$ | the two idempotents $\tfrac12(1\pm i\vec u_{\mathrm r})$ | *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions* |
| $Q_\pm$ | the idempotent coordinates $Q_t\mp iQ_r$ | *The Peirce Decomposition of the Reduced Biquaternion Algebra* |
| $S_\pm=( \mathbb C,0),(0,\mathbb C)$ | the two simple modules | this article |
| $M_{\sigma\tau}=e_\sigma Me_\tau$ | the four corners of a bimodule | this article |

## Further Reading

- Frank W. Anderson and Kent R. Fuller, *Rings and Categories of Modules* (Springer, 1992), for modules, simple and projective modules, composition series and the Jordan–Hölder theorem.
- Charles A. Weibel, *An Introduction to Homological Algebra* (Cambridge University Press, 1994), for global dimension and semisimple rings.
- [Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions](ideals-and-peirce-decomposition-of-the-algebra-of-the-reduced-biquaternions.html), for the ideals and the Peirce decomposition in the algebra itself.
- [The Peirce Decomposition of the Reduced Biquaternion Algebra](the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html), for the identity $e_\pm\breve Q=Q_\pm e_\pm$ and the coordinates.
- [Introduction to Reduced Biquaternion Linear Representations](introduction-to-reduced-biquaternion-linear-representations.html), for the representations as algebra homomorphisms.
- [The Group of Invertibles of the Algebra of the Reduced Biquaternions](the-group-of-invertibles-of-the-algebra-of-the-reduced-biquaternions.html), for the units and the group of the algebra.
