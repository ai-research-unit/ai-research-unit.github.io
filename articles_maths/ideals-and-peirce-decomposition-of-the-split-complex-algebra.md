# __Ideals and Peirce Decomposition of the Split-Complex Algebra__

## Introduction

This article studies the ideals and the Peirce decomposition of the split-complex algebra $\mathbb{C}_{\mathrm{spl}}$. It follows *Square Roots of One and the Idempotents of the Split-Complex Algebra*, which supplied the two idempotents, and *Zero Divisors of the Split-Complex Algebra*, which supplied the two null lines; the ideals are the two lines, and the Peirce decomposition is the projection onto them.

The algebra is commutative and two-dimensional, and the ideal theory is the simplest nontrivial one of the family: there are exactly four ideals, $0$, the two minimal ideals $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$, and $\mathbb{C}_{\mathrm{spl}}$; the lattice is the four-element Boolean lattice; the algebra is Artinian, semisimple, reduced and of module length two; and it is **not simple**, because the two minimal ideals are proper. The Peirce decomposition with respect to the standard idempotent $\Pi_{\mathrm{id},++}$ collapses to the direct sum of the two minimal ideals, the two off-diagonal components vanishing because the idempotents are central and orthogonal.

**The results.** The ideals of $\mathbb{C}_{\mathrm{spl}}$ are exactly

$$
0,\qquad \mathbb{R}\Pi_{\mathrm{id},++},\qquad \mathbb{R}\Pi_{\mathrm{id},--},\qquad \mathbb{C}_{\mathrm{spl}},
$$

the two middle ones being minimal, maximal and isomorphic to $\mathbb{R}$. The algebra is the direct product $\mathbb{C}_{\mathrm{spl}}\cong\mathbb{R}\Pi_{\mathrm{id},++}\times\mathbb{R}\Pi_{\mathrm{id},--}\cong\mathbb{R}\times\mathbb{R}$, hence semisimple and not simple; it is Artinian and Noetherian, of length two, with zero Jacobson radical, zero nilradical and zero prime radical. For an idempotent $Q_{\mathrm{id}}$ with complement $Q_{\mathrm{id}}'=1-Q_{\mathrm{id}}$ the Peirce decomposition is

$$
\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl},++}\oplus\mathbb{C}_{\mathrm{spl},+-}\oplus\mathbb{C}_{\mathrm{spl},-+}\oplus\mathbb{C}_{\mathrm{spl},--},\qquad
\mathbb{C}_{\mathrm{spl},\sigma\tau}=\Pi_{\mathrm{id},\sigma\sigma}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},\tau\tau},
$$

with $\Pi_{\mathrm{id},++}=Q_{\mathrm{id}}$ and $\Pi_{\mathrm{id},--}=Q_{\mathrm{id}}'$; the multiplication table is $\mathbb{C}_{\mathrm{spl},\sigma\tau}\mathbb{C}_{\mathrm{spl},\mu\nu}\subseteq\delta_{\tau\mu}\mathbb{C}_{\mathrm{spl},\sigma\nu}$. For $Q_{\mathrm{id}}=\Pi_{\mathrm{id},++}$ the two off-diagonal components vanish and the decomposition is $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},++}\oplus\mathbb{R}\Pi_{\mathrm{id},--}$; the two idempotents are the diagonal matrix units of the decomposition, and the conjugation swaps the two components. The lattice of ideals is Boolean, and the radical is zero.

| Question | Answer |
|---|---|
| Two-sided ideals | $0,\mathbb{R}\Pi_{\mathrm{id},++},\mathbb{R}\Pi_{\mathrm{id},--},\mathbb{C}_{\mathrm{spl}}$ |
| Minimal and maximal ideals | $\mathbb{R}\Pi_{\mathrm{id},++},\mathbb{R}\Pi_{\mathrm{id},--}$ |
| Simple? | no |
| Semisimple? | yes, $J(\mathbb{C}_{\mathrm{spl}})=0$ |
| Module length | $2$ |
| Idempotents | $0,1,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ |
| Peirce decomposition | $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},++}\oplus\mathbb{R}\Pi_{\mathrm{id},--}$ |
| Ideal lattice | the four-element Boolean lattice |

**Boundaries.** The algebra is *Split-Complex Algebra*; the idempotents and the halving map are *Square Roots of One and the Idempotents of the Split-Complex Algebra*; the zero divisors are *Zero Divisors of the Split-Complex Algebra*; the annihilators are *Annihilators of the Split-Complex Algebra*; the norm, the criterion of invertibility and the group of invertibles are *Norm and Invertibility in the General Split-Complex Algebra*; and the general theory of the Peirce decomposition, with the orthogonal, complete and primitive families, is *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, §*The Idempotent, the Hermitian Idempotent and the Peirce Decomposition*.

**Conventions.** The algebra is $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}[j]$, $j^{2}=+1$, with basis $1,j$, general element $Q=q+jq'$, conjugate $\bar Q=q-jq'$, idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\ \Pi_{\mathrm{id},--}=\tfrac12(1-j)$, and idempotent coordinates $Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$ with $Q_{\pm}=q\pm q'$. The base is the field $\mathbb{R}$; the algebra is commutative, so no distinction between left, right and two-sided ideals arises for the ambient ring. The **standard pair** is $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$, with $\Pi_{\mathrm{id},--}=1-\Pi_{\mathrm{id},++}$.

## Ideals in an Algebra

**An ideal of the commutative algebra is an additive subgroup closed under multiplication by every element; the left, the right and the two-sided notions coincide, and the ideals of $\mathbb{C}_{\mathrm{spl}}$ are the additive subgroups stable under the two coordinate projections.**

**Definition.** A subset $I\subseteq\mathbb{C}_{\mathrm{spl}}$ is an **ideal** when

$$
I\text{ is an additive subgroup},\qquad B\in I\Longrightarrow QB\in I\text{ and }BQ\in I.
$$

Since $\mathbb{C}_{\mathrm{spl}}$ is commutative, the two closure conditions coincide, and every ideal is two-sided; there is no separate theory of left and right ideals. The ideals $0$ and $\mathbb{C}_{\mathrm{spl}}$ are the **trivial** ideals; an ideal is **proper** when it is neither, **maximal** when it is proper and contained in no larger proper ideal, and **minimal** when it is nonzero and contains no smaller nonzero ideal.

A **principal** ideal is one generated by a single element, written $(Q)=Q\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl}}Q$. The lattice of all ideals, ordered by inclusion, is $\mathrm{Id}(\mathbb{C}_{\mathrm{spl}})$, with meet $I\cap J$ and join $I+J$.

**Proposition (the coordinate reading).** An additive subgroup $I\subseteq\mathbb{C}_{\mathrm{spl}}$ is an ideal exactly when it is stable under multiplication by $\Pi_{\mathrm{id},++}$ and by $\Pi_{\mathrm{id},--}$.

**Proof.** If $I$ is an ideal, it is stable under multiplication by every element, in particular by the two idempotents. Conversely, if $I$ is stable under $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$ and $B\in I$, then

$$
QB=Q\Pi_{\mathrm{id},++}B+Q\Pi_{\mathrm{id},--}B=Q_+B+Q_-B\in I,
$$

because $B$ is stable under the two projections and $I$ is an additive subgroup. The same computation on the other side is identical, the algebra being commutative.

So an ideal is a subgroup that is a union of coordinate lines: it is determined by which of the two idempotent coordinates it allows to be nonzero.

## The Two-Sided Ideals

**The ideals of $\mathbb{C}_{\mathrm{spl}}$ are exactly $0$, $\mathbb{R}\Pi_{\mathrm{id},++}$, $\mathbb{R}\Pi_{\mathrm{id},--}$ and $\mathbb{C}_{\mathrm{spl}}$; the two middle ones are minimal, maximal and isomorphic to $\mathbb{R}$, and the algebra is not simple.**

**Theorem (the ideals).** The ideals of $\mathbb{C}_{\mathrm{spl}}$ are exactly

$$
\boxed{\;0,\qquad \mathbb{R}\Pi_{\mathrm{id},++}=\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++},\qquad \mathbb{R}\Pi_{\mathrm{id},--}=\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--},\qquad \mathbb{C}_{\mathrm{spl}}\;}.
$$

| Ideal | Generator | Dimension over $\mathbb{R}$ | Minimal | Maximal | Quotient |
|---|---|---|---|---|---|
| $0$ | none | $0$ | no | no | $\mathbb{C}_{\mathrm{spl}}$ |
| $\mathbb{R}\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},++}$ | $1$ | yes | yes | $\mathbb{R}\Pi_{\mathrm{id},--}\cong\mathbb{R}$ |
| $\mathbb{R}\Pi_{\mathrm{id},--}$ | $\Pi_{\mathrm{id},--}$ | $1$ | yes | yes | $\mathbb{R}\Pi_{\mathrm{id},++}\cong\mathbb{R}$ |
| $\mathbb{C}_{\mathrm{spl}}$ | $1$ | $2$ | no | no | $0$ |

**Proof.** Each of the three nontrivial sets is an ideal: $\mathbb{R}\Pi_{\mathrm{id},++}$ is closed under addition, and $Q(\lambda\Pi_{\mathrm{id},++})=\lambda Q\Pi_{\mathrm{id},++}=\lambda Q_+\Pi_{\mathrm{id},++}\in\mathbb{R}\Pi_{\mathrm{id},++}$ for every $Q$; the same argument gives $\mathbb{R}\Pi_{\mathrm{id},--}$; and $\mathbb{C}_{\mathrm{spl}}$ is trivially an ideal.

Conversely, let $I\neq0$ be an ideal and choose $Q\in I$ nonzero. If both idempotent coordinates of $Q$ are nonzero, then $Q$ is invertible by *Norm and Invertibility in the General Split-Complex Algebra*, so $1=Q^{-1}Q\in I$ and $I=\mathbb{C}_{\mathrm{spl}}$. Otherwise one coordinate of $Q$ vanishes, and $Q$ is a nonzero multiple of $\Pi_{\mathrm{id},++}$ or of $\Pi_{\mathrm{id},--}$ by the idempotent classification; say $Q=\lambda\Pi_{\mathrm{id},++}$ with $\lambda\neq0$, so that $\Pi_{\mathrm{id},++}=\lambda^{-1}Q\in I$. Now take any $B\in I$. If there is such a $B$ with $B_{-}\neq0$, then $B\Pi_{\mathrm{id},--}=B_{-}\Pi_{\mathrm{id},--}\in I$, so $\Pi_{\mathrm{id},--}=B_{-}^{-1}B\Pi_{\mathrm{id},--}\in I$, and then $1=\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}\in I$, giving $I=\mathbb{C}_{\mathrm{spl}}$. If on the other hand every $B\in I$ has $B_{-}=0$, then $I\subseteq\mathbb{R}\Pi_{\mathrm{id},++}$; since $I\neq0$ and $\Pi_{\mathrm{id},++}\in I$, we get $I=\mathbb{R}\Pi_{\mathrm{id},++}$. The case $Q=\lambda\Pi_{\mathrm{id},--}$ is the same with the roles of $+$ and $-$ exchanged and gives $I=\mathbb{R}\Pi_{\mathrm{id},--}$ or $I=\mathbb{C}_{\mathrm{spl}}$. So the list is complete.

**Corollary (failure of simplicity).** $\mathbb{C}_{\mathrm{spl}}$ is **not simple**: it has exactly two nontrivial proper ideals, both minimal and both maximal. The algebra is the direct product of the two fields

$$
\boxed{\;\mathbb{C}_{\mathrm{spl}}\cong\mathbb{R}\Pi_{\mathrm{id},++}\times\mathbb{R}\Pi_{\mathrm{id},--},\qquad \mathbb{R}\Pi_{\mathrm{id},++}\cong\mathbb{R},\quad \mathbb{R}\Pi_{\mathrm{id},--}\cong\mathbb{R}\;},
$$

and each of the two ideals is a field in its own right.

**The reason.** The algebra is commutative and generated by an element $j$ satisfying the reducible polynomial $x^{2}-1=(x-1)(x+1)$; the generator therefore has two distinct eigenvalues $+1$ and $-1$ already in the base field, and the algebra splits as the product of the corresponding eigencomponents. The split-complex algebra is the commutative, reducible, low-dimensional member of the family.

**Corollary (maximal ideals).** The maximal ideals of $\mathbb{C}_{\mathrm{spl}}$ are exactly $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$, and

$$
\mathbb{C}_{\mathrm{spl}}/\mathbb{R}\Pi_{\mathrm{id},++}\cong\mathbb{R}\Pi_{\mathrm{id},--}\cong\mathbb{R},\qquad
\mathbb{C}_{\mathrm{spl}}/\mathbb{R}\Pi_{\mathrm{id},--}\cong\mathbb{R}\Pi_{\mathrm{id},++}\cong\mathbb{R}.
$$

**Proof.** A maximal ideal is a proper ideal not contained in a larger proper ideal; the only proper nonzero ideals are the two lines, and neither contains the other. The quotient by one line is the other, by the direct-product decomposition.

## Artinian, Semisimple, and Length Two

**The algebra is Artinian and Noetherian, semisimple, reduced, and of module length two; it is the product of two copies of the field $\mathbb{R}$.**

| Property | Result |
|---|---|
| Artinian | yes, the dimension is finite |
| Noetherian | yes, the dimension is finite |
| Semisimple | yes, $J(\mathbb{C}_{\mathrm{spl}})=0$ |
| Simple | no |
| Length as a module over itself | $2$ |
| Simple modules | two, $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$ |
| Radical | $0$ |
| Reduced | yes, no nonzero nilpotent |

Since $\mathbb{C}_{\mathrm{spl}}$ is finite-dimensional over the field $\mathbb{R}$, it is **Artinian** as a ring: every descending chain of ideals stabilises. It is also **Noetherian** for the same reason.

**Proposition (semisimplicity).** $\mathbb{C}_{\mathrm{spl}}$ is **semisimple** in the sense of having zero Jacobson radical, and it is the product of the two simple algebras $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$.

**Proof.** The Jacobson radical of a product of fields is zero, since a field has no nonzero nilpotent elements and its only maximal ideal is $0$; and $\mathbb{C}_{\mathrm{spl}}\cong\mathbb{R}\times\mathbb{R}$ via the idempotent decomposition.

**Proposition (length).** As a module over itself, $\mathbb{C}_{\mathrm{spl}}$ has **length two**, with composition series

$$
0\subset\mathbb{R}\Pi_{\mathrm{id},++}\subset\mathbb{C}_{\mathrm{spl}},\qquad
\mathbb{R}\Pi_{\mathrm{id},++}\cong\mathbb{R},\qquad
\mathbb{C}_{\mathrm{spl}}/\mathbb{R}\Pi_{\mathrm{id},++}\cong\mathbb{R}\Pi_{\mathrm{id},--}\cong\mathbb{R}.
$$

**Proof.** The inclusion is proper at each step, $\mathbb{R}\Pi_{\mathrm{id},++}$ is simple as a module because it is a field summand, and the quotient $\mathbb{C}_{\mathrm{spl}}/\mathbb{R}\Pi_{\mathrm{id},++}$ is isomorphic to $\mathbb{R}\Pi_{\mathrm{id},--}$ through $Q\mapsto Q\Pi_{\mathrm{id},--}$, again simple. No shorter or longer chain is possible because the dimension is $2$ and every nonzero proper ideal is one-dimensional.

**Proposition (the simple modules).** Up to isomorphism there are exactly two simple modules over $\mathbb{C}_{\mathrm{spl}}$, the two lines $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$, and every module is a direct sum of copies of them.

**Proof.** A simple module is a quotient of the regular module by a maximal left ideal; the maximal ideals are the two lines, and the quotients are the other line. The algebra is semisimple, so every module is a direct sum of simples.

## Idempotents and Orthogonal Idempotents

**The idempotents of $\mathbb{C}_{\mathrm{spl}}$ are $0,1,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$; the standard pair is orthogonal, complete, central and primitive, and it is the pair that carries the Peirce decomposition.**

**Definition.** An element $e\in\mathbb{C}_{\mathrm{spl}}$ is an **idempotent** when $e^{2}=e$. Two idempotents $e,f$ are **orthogonal** when $ef=fe=0$; a family is **pairwise orthogonal** when its members are pairwise orthogonal and **complete** when in addition their sum is $1$; a nonzero idempotent is **primitive** when it is not the sum of two nonzero orthogonal idempotents.

**Proposition (the four solutions of the idempotent equation).** The solutions of the idempotent equation of $\mathbb{C}_{\mathrm{spl}}$ are exactly $0,1,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$; the potency idempotents are the two nontrivial ones. The pair $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ is orthogonal and complete, and each member is primitive and central.

**Proof.** The classification is *Square Roots of One and the Idempotents of the Split-Complex Algebra*, §*The Classification of the Idempotents*. The identities $\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++}$, $\Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--}$, $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ and $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$ are direct computations. Centrality is commutativity. Primitivity follows from $\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}=\mathbb{R}\Pi_{\mathrm{id},++}\cong\mathbb{R}$, a field, and the same for $\Pi_{\mathrm{id},--}$.

| Idempotent | Form | Complement | Central | Primitive | Matrix model |
|---|---|---|---|---|---|
| $0$ | $0$ | $1$ | yes | no | $\operatorname{diag}(0,0)$ |
| $1$ | $1$ | $0$ | yes | no | $\mathrm I_{2}$ |
| $\Pi_{\mathrm{id},++}$ | $\tfrac12(1+j)$ | $\Pi_{\mathrm{id},--}$ | yes | yes | $\operatorname{diag}(1,0)$ |
| $\Pi_{\mathrm{id},--}$ | $\tfrac12(1-j)$ | $\Pi_{\mathrm{id},++}$ | yes | yes | $\operatorname{diag}(0,1)$ |

**Proposition (the matrix units).** In the idempotent basis $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$ the standard idempotents are the two diagonal matrix units

$$
\Pi_{\mathrm{id},++}=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
\Pi_{\mathrm{id},--}=\begin{pmatrix}0&0\\0&1\end{pmatrix},
$$

acting on the column $\begin{pmatrix}Q_+\\Q_-\end{pmatrix}$ of idempotent coordinates, and they satisfy the matrix-unit relations

$$
\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--},\quad \Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=\Pi_{\mathrm{id},--}\Pi_{\mathrm{id},++}=0,\quad \Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=I.
$$

Because $\mathbb{C}_{\mathrm{spl}}$ is commutative, the two off-diagonal units $E_{12}$ and $E_{21}$ are absent, and the algebra is not a full matrix algebra.

## The Peirce Decomposition

**For an idempotent $Q_{\mathrm{id}}$ with complement $Q_{\mathrm{id}}'=1-Q_{\mathrm{id}}$ the Peirce spaces $Q_{\mathrm{id}}\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}$, $Q_{\mathrm{id}}\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'$, $Q_{\mathrm{id}}'\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}$ and $Q_{\mathrm{id}}'\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'$ are defined and multiply by the matrix-unit rule; in the commutative algebra $\mathbb{C}_{\mathrm{spl}}$ the two off-diagonal spaces coincide as sets and vanish for every idempotent, so the decomposition is the direct sum of the two diagonal ideals.**

### One Idempotent

Let $Q_{\mathrm{id}}$ be an idempotent of $\mathbb{C}_{\mathrm{spl}}$ and write $Q_{\mathrm{id}}'=1-Q_{\mathrm{id}}$ for its complement. The sign $+$ names $Q_{\mathrm{id}}$ and the sign $-$ names $Q_{\mathrm{id}}'$. Every element expands as

$$
Q=Q_{\mathrm{id}} QQ_{\mathrm{id}}+Q_{\mathrm{id}} QQ_{\mathrm{id}}'+Q_{\mathrm{id}}'QQ_{\mathrm{id}}+Q_{\mathrm{id}}'QQ_{\mathrm{id}}',
$$

so the algebra splits into the four **Peirce spaces**

$$
\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl},++}\oplus\mathbb{C}_{\mathrm{spl},+-}\oplus\mathbb{C}_{\mathrm{spl},-+}\oplus\mathbb{C}_{\mathrm{spl},--},
\qquad
\mathbb{C}_{\mathrm{spl},\sigma\tau}=\Pi_{\mathrm{id},\sigma\sigma}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},\tau\tau},
$$

with $\Pi_{\mathrm{id},++}=Q_{\mathrm{id}}$ and $\Pi_{\mathrm{id},--}=Q_{\mathrm{id}}'$. This is the **Peirce decomposition** of $\mathbb{C}_{\mathrm{spl}}$ with respect to $Q_{\mathrm{id}}$. It refines the two-term decomposition $\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}\oplus\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'$: the summand $\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}$ is $\mathbb{C}_{\mathrm{spl},++}\oplus\mathbb{C}_{\mathrm{spl},-+}$ and the summand $\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'$ is $\mathbb{C}_{\mathrm{spl},+-}\oplus\mathbb{C}_{\mathrm{spl},--}$.

**Proposition (the Peirce multiplication).** For $\sigma,\tau,\mu,\nu\in\{+,-\}$,

$$
\boxed{\;\mathbb{C}_{\mathrm{spl},\sigma\tau}\mathbb{C}_{\mathrm{spl},\mu\nu}\subseteq\delta_{\tau\mu}\mathbb{C}_{\mathrm{spl},\sigma\nu}\;}.
$$

**Proof.** An element of $\mathbb{C}_{\mathrm{spl},\sigma\tau}$ is $\Pi_{\mathrm{id},\sigma\sigma} Q\Pi_{\mathrm{id},\tau\tau}$ and an element of $\mathbb{C}_{\mathrm{spl},\mu\nu}$ is $\Pi_{\mathrm{id},\mu\mu} B\Pi_{\mathrm{id},\nu\nu}$. The product is $\Pi_{\mathrm{id},\sigma\sigma} Q\Pi_{\mathrm{id},\tau\tau}\Pi_{\mathrm{id},\mu\mu} B\Pi_{\mathrm{id},\nu\nu}$; the middle factor is $\Pi_{\mathrm{id},\tau\tau}\Pi_{\mathrm{id},\mu\mu}=\delta_{\tau\mu}\Pi_{\mathrm{id},\tau\tau}$, because the two idempotents are orthogonal and complete. The result is $\delta_{\tau\mu}\Pi_{\mathrm{id},\sigma\sigma}(Q\Pi_{\mathrm{id},\tau\tau} B)\Pi_{\mathrm{id},\nu\nu}\in\delta_{\tau\mu}\mathbb{C}_{\mathrm{spl},\sigma\nu}$.

**Corollary (the two-term decomposition).** The subspaces $\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}=\mathbb{C}_{\mathrm{spl},++}\oplus\mathbb{C}_{\mathrm{spl},-+}$ and $\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'=\mathbb{C}_{\mathrm{spl},+-}\oplus\mathbb{C}_{\mathrm{spl},--}$ are ideals, and $\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}\oplus\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'$ is a direct product decomposition; in the commutative algebra $\mathbb{C}_{\mathrm{spl}}$ every idempotent is central, so the two ideals are two-sided.

### A Complete Orthogonal Family

For a finite complete orthogonal family $\Pi_{n,11},\dots,\Pi_{n,nn}$ of central idempotents, the same construction gives

$$
\mathbb{C}_{\mathrm{spl}}=\bigoplus_{i,j=1}^{n}\Pi_{n,ii}\mathbb{C}_{\mathrm{spl}}\Pi_{n,jj},
\qquad
(\Pi_{n,ii}\mathbb{C}_{\mathrm{spl}}\Pi_{n,jj})(\Pi_{n,kk}\mathbb{C}_{\mathrm{spl}}\Pi_{n,ll})\subseteq\delta_{jk}\,\Pi_{n,ii}\mathbb{C}_{\mathrm{spl}}\Pi_{n,ll},
$$

and the off-diagonal components vanish, because $\Pi_{n,ii}\Pi_{n,jj}=0$ for $i\neq j$. The algebra is then the direct sum of the $n$ ideals $\Pi_{n,ii}\mathbb{C}_{\mathrm{spl}}\Pi_{n,ii}$, and the Peirce decomposition is the direct product decomposition. In $\mathbb{C}_{\mathrm{spl}}$ the only nontrivial complete orthogonal family is $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$, with $n=2$.

### The Split-Complex Case

**The four Peirce spaces are the two idempotent lines and two zero spaces.**

Take $Q_{\mathrm{id}}=\Pi_{\mathrm{id},++}$ and $Q_{\mathrm{id}}'=\Pi_{\mathrm{id},--}$, the standard pair. Then

$$
\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}=\mathbb{R}\Pi_{\mathrm{id},++},\qquad
\Pi_{\mathrm{id},--}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}=\mathbb{R}\Pi_{\mathrm{id},--},\qquad
\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}=0,\qquad
\Pi_{\mathrm{id},--}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}=0.
$$

The two **off-diagonal** Peirce spaces vanish, because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ annihilates every product alternating between the two idempotents, and the decomposition collapses to

$$
\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl},++}\oplus\mathbb{C}_{\mathrm{spl},--}=\mathbb{R}\Pi_{\mathrm{id},++}\oplus\mathbb{R}\Pi_{\mathrm{id},--},
$$

of total dimension $1+1+0+0=2$. The four spaces are collected in the table.

| Corner | Definition | Basis | Dimension over $\mathbb{R}$ | Matrix unit |
|---|---|---|---|---|
| $\mathbb{C}_{\mathrm{spl},++}$ | $\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},++}$ | $1$ | $E_{11}$ |
| $\mathbb{C}_{\mathrm{spl},+-}$ | $\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}$ | none | $0$ | $0$ |
| $\mathbb{C}_{\mathrm{spl},-+}$ | $\Pi_{\mathrm{id},--}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}$ | none | $0$ | $0$ |
| $\mathbb{C}_{\mathrm{spl},--}$ | $\Pi_{\mathrm{id},--}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}$ | $\Pi_{\mathrm{id},--}$ | $1$ | $E_{22}$ |

With respect to the idempotent $0$ or $1$ the Peirce decomposition is trivial: for $Q_{\mathrm{id}}=1$ the only nonzero component is the whole algebra, and for $Q_{\mathrm{id}}=0$ it is the zero ideal.

### From One Idempotent to Its Complement

**The decomposition depends on the unordered pair of complementary idempotents, not on which member carries the sign $+$.**

The idempotent $Q_{\mathrm{id}}'=1-Q_{\mathrm{id}}$ gives the same decomposition with the two signs exchanged:

$$
Q_{\mathrm{id}}'\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'=\mathbb{C}_{\mathrm{spl},--},\quad Q_{\mathrm{id}}'\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}=\mathbb{C}_{\mathrm{spl},-+},\quad Q_{\mathrm{id}}\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}'=\mathbb{C}_{\mathrm{spl},+-},\quad Q_{\mathrm{id}}\mathbb{C}_{\mathrm{spl}}Q_{\mathrm{id}}=\mathbb{C}_{\mathrm{spl},++}.
$$

The two ordered readings differ by the swap $+\leftrightarrow-$. For the standard pair the two readings are the same up to the exchange of $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$.

### The Peirce Table

**The four Peirce spaces multiply by the matrix-unit rule; here only the two diagonal products survive.**

The entry in row $S$ and column $T$ is the space containing the products of an element of $S$ with an element of $T$:

| $\cdot$ | $\mathbb{C}_{\mathrm{spl},++}$ | $\mathbb{C}_{\mathrm{spl},+-}$ | $\mathbb{C}_{\mathrm{spl},-+}$ | $\mathbb{C}_{\mathrm{spl},--}$ |
|---|---|---|---|---|
| $\mathbb{C}_{\mathrm{spl},++}$ | $\mathbb{C}_{\mathrm{spl},++}$ | $0$ | $0$ | $0$ |
| $\mathbb{C}_{\mathrm{spl},+-}$ | $0$ | $0$ | $0$ | $0$ |
| $\mathbb{C}_{\mathrm{spl},-+}$ | $0$ | $0$ | $0$ | $0$ |
| $\mathbb{C}_{\mathrm{spl},--}$ | $0$ | $0$ | $0$ | $\mathbb{C}_{\mathrm{spl},--}$ |

For the standard pair only the two diagonal entries survive: $\mathbb{C}_{\mathrm{spl},++}\mathbb{C}_{\mathrm{spl},++}\subseteq\mathbb{C}_{\mathrm{spl},++}$ and $\mathbb{C}_{\mathrm{spl},--}\mathbb{C}_{\mathrm{spl},--}\subseteq\mathbb{C}_{\mathrm{spl},--}$, all other products zero. The table is the specialisation of the rule $\delta_{\tau\mu}$ to the vanishing off-diagonal spaces.

### The Peirce Coordinates

**In the Peirce coordinates an element is a pair of real numbers, and the multiplication is componentwise.**

Every element has the unique Peirce decomposition

$$
Q=Q_{++}+Q_{+-}+Q_{-+}+Q_{--},\qquad Q_{\sigma\tau}=\Pi_{\mathrm{id},\sigma\sigma} Q\Pi_{\mathrm{id},\tau\tau}.
$$

The four coordinates are the projections onto the four spaces, and they satisfy the multiplication rule of the Peirce table. For the standard pair,

$$
Q_{++}=Q_{++}\Pi_{\mathrm{id},++},\qquad Q_{--}=Q_{--}\Pi_{\mathrm{id},--},\qquad Q_{+-}=Q_{-+}=0,
$$

so the Peirce coordinates are the idempotent coordinates, and the algebra is diagonal in the Peirce basis.

### The Decomposition as a Grading

**The splitting $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},++}\oplus\mathbb{R}\Pi_{\mathrm{id},--}$ is an algebra decomposition, and it is equivalent to the $\mathbb{Z}_{2}$-grading whose even part is the real line and whose odd part is the split imaginary line.**

**Definition.** A $\mathbb{Z}_{2}$-**grading** of an algebra is a direct sum $\mathcal A=\mathcal A_{0}\oplus\mathcal A_{1}$ of subspaces with $\mathcal A_{\epsilon}\mathcal A_{\delta}\subseteq\mathcal A_{\epsilon+\delta}$ for the sum modulo $2$.

**Theorem.** With

$$
\mathcal A_{0}=\mathbb{R}\cdot 1,\qquad \mathcal A_{1}=\mathbb{R}\cdot j,
$$

the algebra is $\mathbb{Z}_{2}$-graded: $1\cdot1=1$, $1\cdot j=j$ and $j\cdot j=1$ put the even part in itself, the even part times the odd part in the odd part, and the odd part times itself in the even part.

**Proof.** The multiplication table of the basis $1,j$ is $1\cdot1=1$, $1\cdot j=j\cdot1=j$, $j\cdot j=1$, which is exactly the grading condition; the two spaces are independent and span $\mathbb{C}_{\mathrm{spl}}$ over $\mathbb{R}$.

The central splitting into the two idempotent lines and the $\mathbb{Z}_{2}$-grading into the scalar and $j$-lines are two presentations of the same algebra decomposition: the idempotent coordinates are the diagonalising coordinates of the grading.

### The Involutions on the Peirce Spaces

**The conjugation is the only nontrivial involution of $\mathbb{C}_{\mathrm{spl}}$; it exchanges the two standard idempotents, hence the two diagonal Peirce spaces, and it fixes the two off-diagonal spaces, both zero.**

The conjugation $\bar\cdot$ swaps the two standard idempotents,

$$
\overline{\Pi_{\mathrm{id},++}}=\Pi_{\mathrm{id},--},\qquad \overline{\Pi_{\mathrm{id},--}}=\Pi_{\mathrm{id},++},
$$

so it maps $\mathbb{C}_{\mathrm{spl},++}=\mathbb{R}\Pi_{\mathrm{id},++}$ to $\mathbb{C}_{\mathrm{spl},--}=\mathbb{R}\Pi_{\mathrm{id},--}$ and back, and it maps the off-diagonal spaces to themselves. The action is collected in the table.

| Involution | $\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},--}$ | $\mathbb{C}_{\mathrm{spl},++}$ | $\mathbb{C}_{\mathrm{spl},--}$ | $\mathbb{C}_{\mathrm{spl},+-}$ | $\mathbb{C}_{\mathrm{spl},-+}$ |
|---|---|---|---|---|---|---|
| bar $\bar{\cdot}$ | $\Pi_{\mathrm{id},--}$ | $\Pi_{\mathrm{id},++}$ | $\mathbb{C}_{\mathrm{spl},--}$ | $\mathbb{C}_{\mathrm{spl},++}$ | $0$ | $0$ |

The fixed subspace of the conjugation is the real line $\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}$, and the anti-fixed subspace is the split imaginary line $j\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}$; the conjugation does not preserve the ordered Peirce decomposition, it swaps its two components.

**Proposition.** The fixed algebra of the conjugation is $\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}$, and the anti-fixed subspace is $j\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}$; the conjugation exchanges the two minimal ideals.

**Proof.** $\bar Q=Q$ gives $q-jq'=q+jq'$, hence $q'=0$; $\bar Q=-Q$ gives $q=0$. The exchange of the ideals is $\overline{\Pi_{\mathrm{id},++}}=\Pi_{\mathrm{id},--}$.

## The Peirce Coordinates and the Matrix Model

**In the idempotent basis the Peirce decomposition is the diagonal decomposition of the regular matrix model; the two projectors are the diagonal matrix units, and the scalar coefficients of the Peirce coordinates are the two eigenvalues.**

The regular representation sends $Q$ to the matrix

$$
\mathsf{M}_2(Q)=\begin{pmatrix}q&q'\\q'&q\end{pmatrix},
$$

which is diagonal in the idempotent basis with eigenvalues $Q_+$ and $Q_-$, the scalar coefficients of the Peirce coordinates (*Comparison of Element Representations and Matrix Models*). The Peirce components are the two eigenspaces:

$$
\mathbb{C}_{\mathrm{spl},++}=\mathbb{R}\Pi_{\mathrm{id},++},\qquad \mathbb{C}_{\mathrm{spl},--}=\mathbb{R}\Pi_{\mathrm{id},--}.
$$

The projectors are

$$
P_{+}=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
P_{-}=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},
$$

with $P_{+}+P_{-}=I$ and $P_{+}P_{-}=0$. The off-diagonal Peirce components, which would be the off-diagonal matrix units, are absent: the model is a commutative subalgebra of $M_2(\mathbb{R})$, not the full matrix algebra. In particular, $E_{12}$ and $E_{21}$ are square-zero in $M_2(\mathbb{R})$, but no nonzero nilpotent matrix lies in the image: a diagonal matrix with square zero is zero. This is the matrix form of the reducedness of $\mathbb{C}_{\mathrm{spl}}$.

**The eigenbasis and the change of basis.** The idempotent basis $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ is an eigenbasis of $Q$: the columns of the matrix
$$
\mathsf{C}=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad \mathsf{C}^{-1}=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
$$
are the coordinate vectors of $\Pi_{\mathrm{id},++}=\tfrac12(1,1)$ and $\Pi_{\mathrm{id},--}=\tfrac12(1,-1)$ in the basis $(1,j)$, and they are eigenvectors of $\mathsf{M}_2(Q)$ with eigenvalues $Q_+=q+q'$ and $Q_-=q-q'$. The diagonalisation is
$$
\mathsf{C}^{-1}\mathsf{M}_2(Q)\mathsf{C}=\operatorname{diag}(Q_+,Q_-).
$$
The Peirce coordinates of $Q$ in the idempotent basis are therefore the eigenvalues, and the two spectral projectors $P_\pm$ are the matrices of the two Peirce components. This is the matrix form of the eigenbasis developed in *Eigenvalue Decomposition and Eigenbasis of a Split-Complex Number*, §*The Eigenbasis*. In the scalar case $q'=0$ the matrix is $\mathsf{M}_2(Q)=q\mathrm I_2$, every nonzero vector is an eigenvector, and every basis is an eigenbasis.

## The Decomposition into Minimal Ideals

**The algebra is the direct sum of its two minimal ideals, and the decomposition is the Peirce decomposition with respect to the standard idempotent.**

**Proposition.** The principal ideals

$$
\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}=\mathbb{R}\Pi_{\mathrm{id},++},\qquad \mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}=\mathbb{R}\Pi_{\mathrm{id},--}
$$

are the two nontrivial minimal ideals of $\mathbb{C}_{\mathrm{spl}}$, and

$$
\mathbb{C}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}\oplus\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}
$$

as a direct sum of ideals, the two summands being the two copies of $\mathbb{R}$.

**Proof.** Every $Q$ satisfies $Q=Q(\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--})=Q\Pi_{\mathrm{id},++}+Q\Pi_{\mathrm{id},--}$, so the two ideals span; their intersection is zero because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$: if $Q\Pi_{\mathrm{id},++}=B\Pi_{\mathrm{id},--}$ then multiplying by $\Pi_{\mathrm{id},++}$ gives $Q\Pi_{\mathrm{id},++}=0$. Each has real dimension $1$. For minimality, a nonzero ideal contained in $\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}$ contains some $\lambda\Pi_{\mathrm{id},++}$ with $\lambda\neq0$, hence contains $\Pi_{\mathrm{id},++}$ and equals $\mathbb{R}\Pi_{\mathrm{id},++}$; so each is minimal.

The two ideals are the two **minimal ideals** in the sense of the lattice of all ideals, and they are the images of the two idempotents. The quotient by one is the other, and the algebra is the product of the two. They are the two spinor spaces of *Eigenvalue Decomposition and Eigenbasis of a Split-Complex Number*, §*The Spinor Spaces*: each is a real line, and a spinor is a single real coefficient on one of them.

## The Lattice of Ideals

**The four ideals form the four-element Boolean lattice $\mathcal{P}(\{+,-\})$, with meet intersection and join sum.**

The four ideals of $\mathbb{C}_{\mathrm{spl}}$ are $0$, $\mathbb{R}\Pi_{\mathrm{id},++}$, $\mathbb{R}\Pi_{\mathrm{id},--}$, $\mathbb{C}_{\mathrm{spl}}$, with the inclusions

$$
0\subset\mathbb{R}\Pi_{\mathrm{id},++}\subset\mathbb{C}_{\mathrm{spl}},\qquad
0\subset\mathbb{R}\Pi_{\mathrm{id},--}\subset\mathbb{C}_{\mathrm{spl}},
$$

and no inclusion between $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$ (they are independent, and their intersection is $0$).

| Meet | Value | Join | Value |
|---|---|---|---|
| $\mathbb{R}\Pi_{\mathrm{id},++}\cap\mathbb{R}\Pi_{\mathrm{id},--}$ | $0$ | $\mathbb{R}\Pi_{\mathrm{id},++}+\mathbb{R}\Pi_{\mathrm{id},--}$ | $\mathbb{C}_{\mathrm{spl}}$ |
| $\mathbb{R}\Pi_{\mathrm{id},++}\cap\mathbb{C}_{\mathrm{spl}}$ | $\mathbb{R}\Pi_{\mathrm{id},++}$ | $\mathbb{R}\Pi_{\mathrm{id},++}+\mathbb{C}_{\mathrm{spl}}$ | $\mathbb{C}_{\mathrm{spl}}$ |
| $0\cap I$ | $0$ | $0+I$ | $I$ |

**Theorem.** The lattice $\mathrm{Id}(\mathbb{C}_{\mathrm{spl}})$ is a **Boolean lattice** with four elements, isomorphic to the power set of a two-point set:

$$
\mathrm{Id}(\mathbb{C}_{\mathrm{spl}})\cong\mathcal{P}(\{+,-\}),\qquad
0\leftrightarrow\varnothing,\quad
\mathbb{R}\Pi_{\mathrm{id},++}\leftrightarrow\{+\},\quad
\mathbb{R}\Pi_{\mathrm{id},--}\leftrightarrow\{-\},\quad
\mathbb{C}_{\mathrm{spl}}\leftrightarrow\{+,-\}.
$$

**Proof.** The map is the ideal generated by the indicator subset under the isomorphism $\mathbb{C}_{\mathrm{spl}}\cong\mathbb{R}\oplus\mathbb{R}$: the ideal of $\mathbb{R}\oplus\mathbb{R}$ generated by the indicator vector of a subset $S$ is the set of pairs supported on $S$, and these four sets are exactly the ideals. Under this identification the complement of the ideal associated with $S$ is the ideal associated with the complementary subset $S^{\mathrm{c}}$, meets are intersections and joins are unions, so the lattice is the power-set lattice $\mathcal{P}(\{+,-\})$, which is Boolean.

The lattice is finite, distributive and complemented. In $\mathbb{C}_{\mathrm{spl}}$ the left, right and two-sided ideals coincide, so there is a single finite lattice, and it is the Boolean one above.

## The Radical

**The Jacobson radical, the nilradical and the prime radical of $\mathbb{C}_{\mathrm{spl}}$ all vanish.**

**Proposition.** The nilradical is $0$, the Jacobson radical is $0$, and the prime radical is $0$.

| Radical | Value |
|---|---|
| Jacobson radical | $0$ |
| Nilradical | $0$ |
| Prime radical | $0$ |

**Proof.** The nilradical is the set of nilpotent elements. If $Q^{n}=0$, write $Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$; then $Q^{n}=Q_+^{n}\Pi_{\mathrm{id},++}+Q_-^{n}\Pi_{\mathrm{id},--}=0$, so $Q_+^{n}=0$ and $Q_-^{n}=0$ in $\mathbb{R}$, whence $Q_+=Q_-=0$ and $Q=0$. Hence the nilradical is $0$. The Jacobson radical of the product of fields $\mathbb{R}\times\mathbb{R}$ is zero, since the maximal ideals are the two coordinate ideals and their intersection is zero. The prime radical of a commutative ring is the intersection of the prime ideals, which is the nilradical, hence zero.

So $\mathbb{C}_{\mathrm{spl}}$ is **reduced** (no nonzero nilpotent) and **semiprime**. This is the opposite of the dual-number algebra $\mathbb{C}_{\mathrm{dln}}=\mathbb{R}[\varepsilon]/(\varepsilon^{2})$, whose maximal ideal is nonzero and nilpotent, and it is the reason $\mathbb{C}_{\mathrm{spl}}$ is much closer in behaviour to a product of fields than to a local ring.

## The Real Structure

**The conjugation is the nontrivial real structure of the algebra; its fixed subspace is the real line and its anti-fixed subspace the split imaginary line, and it exchanges the two minimal ideals.**

The algebra is defined over $\mathbb{R}$ and is already real; the **real structure** is the conjugation $\bar\cdot$, an involutive automorphism. Its fixed subspace is

$$
{\mathbb{C}_{\mathrm{spl}}}^{\bar\cdot}=\{Q:\bar Q=Q\}=\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}},
$$

the real line, and its anti-fixed subspace is

$$
{\mathbb{C}_{\mathrm{spl}}}^{-\bar\cdot}=\{Q:\bar Q=-Q\}=j\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}},
$$

the split imaginary line. The two are the eigenspaces of the conjugation with eigenvalues $+1$ and $-1$, and

$$
\mathbb{C}_{\mathrm{spl}}=\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}\oplus j\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}
$$

is the eigenspace decomposition. The conjugation exchanges the two minimal ideals, $\overline{\mathbb{R}\Pi_{\mathrm{id},++}}=\mathbb{R}\Pi_{\mathrm{id},--}$, and it maps the Peirce decomposition with respect to $\Pi_{\mathrm{id},++}$ to the one with respect to $\Pi_{\mathrm{id},--}$; the unordered Peirce decomposition is preserved. The real structure is the algebraic form of the split sign: the fixed line is the real axis, the anti-fixed line is the split imaginary axis, and the conjugation exchanges the two null lines.

## Summary

| Statement | Result |
|---|---|
| Algebra | $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}[j]$, $j^{2}=1$ |
| Two-sided ideals | $0,\ \mathbb{R}\Pi_{\mathrm{id},++},\ \mathbb{R}\Pi_{\mathrm{id},--},\ \mathbb{C}_{\mathrm{spl}}$ |
| Simple? | no |
| Semisimple? | yes, $J(\mathbb{C}_{\mathrm{spl}})=0$ |
| Length over itself | $2$ |
| Idempotents | $0,1,\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ |
| Peirce decomposition | $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},++}\oplus\mathbb{R}\Pi_{\mathrm{id},--}$ |
| Grading | $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\cdot1\oplus\mathbb{R}\cdot j$ |
| Jacobson radical | $0$ |

An ideal of the commutative algebra $\mathbb{C}_{\mathrm{spl}}$ is a two-sided ideal, and there are exactly four: $0$, the two minimal ones $\mathbb{R}\Pi_{\mathrm{id},++}$ and $\mathbb{R}\Pi_{\mathrm{id},--}$, and $\mathbb{C}_{\mathrm{spl}}$. The two minimal ideals are the summands of the direct product $\mathbb{C}_{\mathrm{spl}}\cong\mathbb{R}\times\mathbb{R}$, the maximal ideals are the same two, and the lattice of ideals is the four-element Boolean lattice of subsets of $\{+,-\}$. The algebra is Artinian, Noetherian, semisimple and reduced, of module length two, with zero Jacobson radical, zero nilradical and zero prime radical; it is not simple.

With respect to an idempotent $Q_{\mathrm{id}}$ and its complement $Q_{\mathrm{id}}'=1-Q_{\mathrm{id}}$, the Peirce decomposition splits $\mathbb{C}_{\mathrm{spl}}$ into the four spaces $\mathbb{C}_{\mathrm{spl},\sigma\tau}=\Pi_{\mathrm{id},\sigma\sigma}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},\tau\tau}$, with the multiplication table $\mathbb{C}_{\mathrm{spl},\sigma\tau}\mathbb{C}_{\mathrm{spl},\mu\nu}\subseteq\delta_{\tau\mu}\mathbb{C}_{\mathrm{spl},\sigma\nu}$; for the standard pair $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ the two off-diagonal spaces vanish and the decomposition collapses to $\mathbb{C}_{\mathrm{spl}}=\mathbb{R}\Pi_{\mathrm{id},++}\oplus\mathbb{R}\Pi_{\mathrm{id},--}$. The idempotents $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ are central, orthogonal, complete and primitive, and they are the diagonal matrix units of the decomposition; the conjugation swaps them and exchanges the two ideals. The Peirce coordinates are the idempotent coordinates and, in the regular matrix model, the two eigenvalues.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{spl}}$ | Split-complex algebra |
| $Q=q+jq'$ | General split-complex number |
| $\Pi_{\mathrm{id},++}=\tfrac12(1+j),\ \Pi_{\mathrm{id},--}=\tfrac12(1-j)$ | Standard idempotents |
| $I$, $(Q)=Q\mathbb{C}_{\mathrm{spl}}$ | Ideal, principal ideal |
| $\mathrm{Id}(\mathbb{C}_{\mathrm{spl}})$ | Lattice of ideals, Boolean of four elements |
| $\mathbb{R}\Pi_{\mathrm{id},++},\mathbb{R}\Pi_{\mathrm{id},--}$ | The two minimal and maximal proper ideals |
| $\mathbb{C}_{\mathrm{spl},++}=\Pi_{\mathrm{id},++}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},++}$ | Peirce space, $=\mathbb{R}\Pi_{\mathrm{id},++}$ |
| $\mathbb{C}_{\mathrm{spl},--}=\Pi_{\mathrm{id},--}\mathbb{C}_{\mathrm{spl}}\Pi_{\mathrm{id},--}$ | Peirce space, $=\mathbb{R}\Pi_{\mathrm{id},--}$ |
| $\mathbb{C}_{\mathrm{spl},+-},\mathbb{C}_{\mathrm{spl},-+}$ | Off-diagonal Peirce spaces, both $0$ |
| $Q_{\mathrm{id}}'=1-Q_{\mathrm{id}}$ | Complement of an idempotent |
| $\operatorname{rad}(\mathbb{C}_{\mathrm{spl}})$ | Jacobson radical, $=0$; nilradical and prime radical vanish |
| ${\mathbb{C}_{\mathrm{spl}}}^{\bar\cdot}=\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}$ | Fixed algebra of the conjugation |
| ${\mathbb{C}_{\mathrm{spl}}}^{-\bar\cdot}=j\mathbb{R}_{\mathbb{C}_{\mathrm{spl}}}$ | Anti-fixed subspace |

## Further Reading

- [Split-Complex Algebra](split-complex-algebra.html), for the product, its unit and the element theory of the algebra.
- [Square Roots of One and the Idempotents of the Split-Complex Algebra](square-roots-of-one-and-the-idempotents-of-the-split-complex-algebra.html), for the four solutions of the idempotent equation (two potency idempotents), the halving map and the projectors.
- [Zero Divisors of the Split-Complex Algebra](zero-divisors-of-the-split-complex-algebra.html), for the two minimal ideals as the two null lines.
- [Annihilators of the Split-Complex Algebra](annihilators-of-the-split-complex-algebra.html), for the annihilator of an ideal and the double annihilator.
- [The Specificities of the Split-Complex Algebra](the-specificities-of-the-split-complex-algebra.html), for semisimplicity, the failure of simplicity and the reduced property.
