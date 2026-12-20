# __The Four Strata of the Reduced Biquaternion Algebra__

## Introduction

The reduced biquaternion algebra
$$
\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}
$$
carries two binary conditions. The reduced norm $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ is zero or nonzero, and the two eigenvalues $Q_{\mathrm{id},+}$ and $Q_{\mathrm{id},-}$ are equal or distinct. The conditions are independent, so they cut the algebra into four **strata**. In the idempotent coordinates $Q_{\mathrm{id},\pm}=Q_\mathrm{sc}\pm Q_\mathrm{vect}$, with $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+} +Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$, the strata are
$$
\Sigma_{11}=\{Q_{\mathrm{id},+}\neq0,\ Q_{\mathrm{id},-}\neq0,\ Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}\},\qquad
\Sigma_{01}=\{Q_{\mathrm{id},+}Q_{\mathrm{id},-}=0,\ Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}\},
$$
$$
\Sigma_{10}=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\neq0\},\qquad
\Sigma_{00}=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=0\}=\{0\}.
$$
The first index is the reduced norm ($1$ regular, $0$ degenerate), and the second is the spectrum ($1$ regular, $0$ degenerate). The article proves that all four are nonempty, describes each, computes its dimension and closure, and shows that no stratum has a defective stratum. The spectral criterion is *Spectral Regularity and Degeneracy in the Reduced Biquaternion Algebra*; the comparison of the conditions is *Relations between the Reduced Norm and Spectral Regularity and Degeneracy*.

**Notation.** The element is $\breve Q=Q_\mathrm{sc}+i\vec u_{\mathrm r}Q_\mathrm{vect}$ with $(i\vec u_{\mathrm r})^{2}=+1$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$ and $i^{2}=-1$; $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$; $Q_{\mathrm{id},\pm}=Q_\mathrm{sc}\pm Q_\mathrm{vect}$; and $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+} +Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$. The algebra, the unit criterion and the zero divisors are *Reduced Biquaternion Space*, *Norm and Invertibility in the Algebra of the Reduced Biquaternions* and *Zero Divisors of the Algebra of the Reduced Biquaternions*.

## The Definition and the Partition

**Definition (the strata).** For $i,j\in\{0,1\}$, the **stratum** $\Sigma_{ij}$ is the set of elements whose reduced norm is nonzero exactly when $i=1$ and whose eigenvalues are distinct exactly when $j=1$. Explicitly, the four strata are the four displays of the introduction.

**Theorem (the partition).** The strata form a partition:
$$
\mathbb{B}_{\mathrm{red}}=\Sigma_{11}\sqcup\Sigma_{01}\sqcup\Sigma_{10}\sqcup\Sigma_{00}.
$$

*Proof.* Each element has one truth value for each binary predicate, so it lies in exactly one of the four combinations; the sets are disjoint and exhaustive.

**Theorem (all four are nonempty).** Each stratum contains the element displayed in the table.

| stratum | $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ | element |
|---|---|---|
| $\Sigma_{11}$ | $(1,2)$ | $\tfrac32-\tfrac12 i\vec u_{\mathrm r}$ |
| $\Sigma_{01}$ | $(0,1)$ | $\Pi_{\mathrm{id},-}$ |
| $\Sigma_{10}$ | $(1,1)$ | $1$ |
| $\Sigma_{00}$ | $(0,0)$ | $0$ |

*Proof.* The element is recovered from $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ by $Q_\mathrm{sc}=\tfrac12(Q_{\mathrm{id},+}+Q_{\mathrm{id},-})$ and $Q_\mathrm{vect}=\tfrac12(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})$, and the two conditions are read from the definitions; the table displays the four witnesses.

## The stratum $\Sigma_{11}$: The Open Dense Set

**Theorem (the generic stratum).** The stratum $\Sigma_{11}$ is the complement of the union of the three complex lines
$$
Q_{\mathrm{id},+}=0,\qquad Q_{\mathrm{id},-}=0,\qquad Q_{\mathrm{id},+}=Q_{\mathrm{id},-}.
$$
It is open and dense, connected, of complex dimension two and real dimension four. Its elements are invertible with distinct eigenvalues; each has a unique two-term spectral decomposition and the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$.

*Proof.* The complement is open. The three lines are closed of real codimension two and empty interior, so the complement is dense and connected, the complement of a closed subset of real codimension at least two in a connected manifold being connected. The complex dimension is two because the algebra has complex dimension two and the removed set has complex dimension one. The elements are invertible because both idempotent coordinates are nonzero, and the eigenvalues are distinct by the second condition. The spectral decomposition and the eigenbasis are those of *Spectral Regularity and Degeneracy in the Reduced Biquaternion Algebra*, §*The Spectral Criterion* and §*The Eigenspaces*.

**Remark (generic but not closed under multiplication).** The complement of $\Sigma_{11}$ is a finite union of complex lines, so $\Sigma_{11}$ is the generic stratum. It is not closed under multiplication: the factors $\tfrac32-\tfrac12 i\vec u_{\mathrm r}$ and $\tfrac32+\tfrac12 i\vec u_{\mathrm r}$ lie in $\Sigma_{11}$, and their product is the scalar $2$, which lies in $\Sigma_{10}$.

## The stratum $\Sigma_{01}$: The Two Punctured Hyperplanes

**Theorem (the zero divisors).** The stratum $\Sigma_{01}$ is the union of the two punctured hyperplanes
$$
\Sigma_{01}=\mathbb{C}^{\times}\Pi_{\mathrm{id},+}\cup\mathbb{C}^{\times}\Pi_{\mathrm{id},-},
\qquad
\mathbb{C}^{\times}\Pi_{\mathrm{id},+}=\{Q_{\mathrm{id},-}=0,\ Q_{\mathrm{id},+}\neq0\},
\quad
\mathbb{C}^{\times}\Pi_{\mathrm{id},-}=\{Q_{\mathrm{id},+}=0,\ Q_{\mathrm{id},-}\neq0\}.
$$
Each is a complex line minus the origin, of complex dimension one and real dimension two; the two components are disjoint, so the stratum has two connected components. Its elements are zero divisors with distinct eigenvalues $\{0,\lambda\}$, $\lambda\neq0$; each has a unique two-term spectral decomposition with one zero eigenvalue. Its closure is
$$
\overline{\Sigma_{01}}=\{Q_{\mathrm{id},+}Q_{\mathrm{id},-}=0\}=\mathbb{C}\Pi_{\mathrm{id},+}\cup\mathbb{C}\Pi_{\mathrm{id},-},
$$
the union of the two full lines, which contains the origin $\Sigma_{00}$.

*Proof.* The product $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ vanishes only when one factor vanishes. The condition $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$ excludes the origin, so exactly one factor is zero and the other is nonzero. If $Q_{\mathrm{id},-}=0$, then $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}$ with $Q_{\mathrm{id},+}\neq0$, which is $\mathbb{C}^{\times}\Pi_{\mathrm{id},+}$; if $Q_{\mathrm{id},+}=0$, then $\breve Q=Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$ with $Q_{\mathrm{id},-}\neq0$, which is $\mathbb{C}^{\times}\Pi_{\mathrm{id},-}$. The two lines meet only at the origin, which is excluded, so the components are disjoint. Each punctured line is homeomorphic to $\mathbb{C}^{\times}$ and is connected. The spectral decomposition is that of *Relations between the Reduced Norm and Spectral Regularity and Degeneracy*, §*The Zero Divisors Are Spectrally Regular*. The closure adds the origin to each line.

## The stratum $\Sigma_{10}$: The Punctured Central Line

**Theorem (the scalar units).** The stratum $\Sigma_{10}$ is the punctured scalar line
$$
\Sigma_{10}=\mathbb{C}^{\times}\cdot1=\{Q_\mathrm{sc}\neq0,\ Q_\mathrm{vect}=0\},
$$
of complex dimension one and real dimension two, and it is connected. Its elements are invertible with the repeated eigenvalue $Q_\mathrm{sc}$; the minimal polynomial is $X-Q_\mathrm{sc}$; the spectral decomposition is the one-term writing $Q_\mathrm{sc}1$; the eigenspace is all of $\mathbb{B}_{\mathrm{red}}$; and every element is semisimple, not defective. Its closure is the full scalar line
$$
\overline{\Sigma_{10}}=\mathbb{C}\cdot1=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\},
$$
which contains the origin $\Sigma_{00}$.

*Proof.* The conditions $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$ and $Q_{\mathrm{id},+}\neq0$ give $Q_\mathrm{sc}=Q_{\mathrm{id},+}\neq0$ and $Q_\mathrm{vect}=0$. Conversely, a nonzero scalar has $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=Q_\mathrm{sc}\neq0$. The reduced norm is $Q_\mathrm{sc}^{2}\neq0$, so the element is invertible. The spectrum is the singleton $\{Q_\mathrm{sc}\}$, the characteristic polynomial is $(X-Q_\mathrm{sc})^{2}$, and the minimal polynomial is $X-Q_\mathrm{sc}$, which is squarefree. The eigenspace is the whole algebra because $\breve Q=Q_\mathrm{sc}1$ acts as the scalar $Q_\mathrm{sc}$. The closure is the full line, the origin included.

**Remark (no Jordan part).** In the biquaternion algebra $\Sigma_{10}$ splits into a scalar line and a Jordan part; here the repeated eigenvalue forces the element to be scalar, so the Jordan part is empty.

## The stratum $\Sigma_{00}$: The Origin

**Theorem (the doubly degenerate point).** The stratum $\Sigma_{00}$ is the singleton $\{0\}$, of complex dimension zero, and it is closed. It is the only element in both zero sets. Its spectrum is $\{0\}$, its characteristic polynomial is $X^{2}$, its minimal polynomial is $X$, its eigenspace is all of $\mathbb{B}_{\mathrm{red}}$, and its spectral decomposition is the one-term writing $0=0\cdot1$. It is the only nilpotent of the algebra, and it lies in the closure of every other stratum.

*Proof.* The conditions $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=0$ give $Q_\mathrm{sc}=0$ and $Q_\mathrm{vect}=0$, hence $\breve Q=0$; conversely $0$ satisfies both. The spectrum, the polynomials and the eigenspace are the scalar formulas at $Q_\mathrm{sc}=0$. If $\breve N^{k}=0$, then $N_+^{k}=0$ and $N_-^{k}=0$ in the field $\mathbb{C}$, so $N_+=N_-=0$; hence $0$ is the only nilpotent. The origin lies in the closure of $\Sigma_{11}$ because $\Sigma_{11}$ is dense, and in the closures of $\Sigma_{01}$ and $\Sigma_{10}$ by the two closure theorems.

## Dimensions and Closures

**Theorem (the dimensions).** The dimensions and descriptions are collected in the table; the first dimension is complex and the second is real.

| stratum | condition | description | dimension |
|---|---|---|---|
| $\Sigma_{11}$ | $Q_{\mathrm{id},+}\neq0,\ Q_{\mathrm{id},-}\neq0,\ Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$ | open dense set, units with distinct eigenvalues | $2$ complex, $4$ real |
| $\Sigma_{01}$ | $Q_{\mathrm{id},+}Q_{\mathrm{id},-}=0,\ Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$ | two punctured hyperplanes, zero divisors with distinct eigenvalues | $1$ complex, $2$ real |
| $\Sigma_{10}$ | $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\neq0$ | punctured central line, scalar units | $1$ complex, $2$ real |
| $\Sigma_{00}$ | $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=0$ | the origin | $0$ complex, $0$ real |

**Theorem (the closures).** The closures are
$$
\overline{\Sigma_{11}}=\mathbb{B}_{\mathrm{red}},\qquad
\overline{\Sigma_{01}}=\Sigma_{01}\cup\Sigma_{00},\qquad
\overline{\Sigma_{10}}=\Sigma_{10}\cup\Sigma_{00},\qquad
\overline{\Sigma_{00}}=\Sigma_{00}.
$$

*Proof.* The complement of $\Sigma_{11}$ is the union of the three complex lines, a closed set with empty interior, so $\Sigma_{11}$ is dense and its closure is the whole algebra. The closure of a punctured complex line is the full line, which adds the origin; the closure of a union is the union of the closures. The origin is closed.

**Corollary (a stratification by strata).** Each closure is a union of strata, so the partition satisfies the frontier condition of a stratification. The stratum $\Sigma_{11}$ is open and dense; the strata $\Sigma_{01}$ and $\Sigma_{10}$ are locally closed; the stratum $\Sigma_{00}$ is closed. The closures of the two mixed strata meet at the origin.

*Proof.* The closure statements are the theorem. $\Sigma_{11}$ is open; $\Sigma_{01}=\{Q_{\mathrm{id},+}Q_{\mathrm{id},-}=0\}\cap\{Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}\}$ and $\Sigma_{10}=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\}\cap\{Q_{\mathrm{id},+}\neq0\}$ are locally closed; $\Sigma_{00}$ is closed. The frontier condition is the statement that each closure is a union of strata.

## The Absence of a Defective Stratum

**Theorem (no defective element).** Every element of every stratum is semisimple. There is no stratum, and no subset of a stratum, on which an element is defective.

*Proof.* On $\Sigma_{11}$ and $\Sigma_{01}$ the two eigenvalues are distinct, so the minimal polynomial is the product of two distinct linear factors, hence squarefree. On $\Sigma_{10}$ the element is scalar and the minimal polynomial is linear. On $\Sigma_{00}$ the element is zero and the minimal polynomial is $X$. In every case the minimal polynomial is squarefree, so the element is semisimple. A defective element would have a minimal polynomial with a repeated root, and none occurs.

**Remark (the comparison with the biquaternion algebra).** In the biquaternion algebra the minimal polynomial refines the strata into six strata: $\Sigma_{10}$ splits into a scalar line and a Jordan part, and $\Sigma_{00}$ into the origin and the nonzero nilpotents. Those parts are empty here because $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$ is reduced, while $M_2(\mathbb{C})$ is not: a nonzero nilpotent matrix exists in the matrix algebra, and no nonzero nilpotent exists in a product of fields.

## Summary

The reduced biquaternion algebra is partitioned into four strata by the reduced norm $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ and the eigenvalue difference $Q_{\mathrm{id},+}-Q_{\mathrm{id},-}$:
$$
\Sigma_{11}=\{Q_{\mathrm{id},+}\neq0,Q_{\mathrm{id},-}\neq0,Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}\},\quad
\Sigma_{01}=\{Q_{\mathrm{id},+}Q_{\mathrm{id},-}=0,Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}\},
$$
$$
\Sigma_{10}=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\neq0\},\quad
\Sigma_{00}=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=0\}=\{0\}.
$$
All four are nonempty.

The generic stratum $\Sigma_{11}$ is the complement of the three complex lines $Q_{\mathrm{id},+}=0$, $Q_{\mathrm{id},-}=0$ and $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$; it is open and dense, of complex dimension two, and consists of the invertibles with distinct eigenvalues. The stratum $\Sigma_{01}$ is the union of the two punctured hyperplanes $\mathbb{C}^{\times}\Pi_{\mathrm{id},+}$ and $\mathbb{C}^{\times}\Pi_{\mathrm{id},-}$, of complex dimension one, with two connected components; it consists of the zero divisors with distinct eigenvalues. The stratum $\Sigma_{10}$ is the connected punctured scalar line $\mathbb{C}^{\times}\cdot1$, of complex dimension one; the stratum $\Sigma_{00}$ is the origin.

The dimensions are $2,1,1,0$ over $\mathbb{C}$ and $4,2,2,0$ over $\mathbb{R}$. The closures are $\overline{\Sigma_{11}}=\mathbb{B}_{\mathrm{red}}$, $\overline{\Sigma_{01}}=\Sigma_{01}\cup\Sigma_{00}$, $\overline{\Sigma_{10}}=\Sigma_{10}\cup\Sigma_{00}$ and $\overline{\Sigma_{00}}=\Sigma_{00}$; the partition is a stratification.

No stratum has a defective stratum. Every element is semisimple: the minimal polynomial is a product of distinct linear factors on $\Sigma_{11}$ and $\Sigma_{01}$, linear on $\Sigma_{10}$, and $X$ at the origin. The repeated-eigenvalue stratum $\Sigma_{10}$ contains only scalars, and the only nilpotent is $0$. The defective cone and the Jordan parts of the biquaternion algebra are absent because $\mathbb{C}\times\mathbb{C}$ is reduced.

**The four names.** The idempotent name is carried by the two punctured hyperplanes $\mathbb{C}^{\times}\Pi_{\mathrm{id},+}$ and $\mathbb{C}^{\times}\Pi_{\mathrm{id},-}$, which are the scaled idempotents, and the nilpotent name only by the origin, the algebra being reduced; $\Sigma_{10}$ is the scaled unipotent line and $\Sigma_{11}$ is apotent. The tetrad is complete, with a trivial nilpotent member.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma_{11}$ | $Q_{\mathrm{id},+}\neq0$, $Q_{\mathrm{id},-}\neq0$, $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$: the open dense stratum |
| $\Sigma_{01}$ | $Q_{\mathrm{id},+}Q_{\mathrm{id},-}=0$, $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$: the two punctured hyperplanes |
| $\Sigma_{10}$ | $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\neq0$: the punctured scalar line |
| $\Sigma_{00}$ | $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=0$: the origin |
| $\nu_0$ | $1$ if $Q_{\mathrm{id},+}Q_{\mathrm{id},-}\neq0$, $0$ otherwise |
| $\sigma_0$ | $1$ if $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$, $0$ otherwise |
| $\mathbb{C}^{\times}\Pi_{\mathrm{id},\pm}$ | the two punctured idempotent lines |
| $\mathbb{C}^{\times}\cdot1$ | the punctured scalar line |

## Further Reading

- [Spectral Regularity and Degeneracy in the Reduced Biquaternion Algebra](spectral-regularity-and-degeneracy-in-the-reduced-biquaternion-algebra.html), for the spectral criterion, the eigenspaces and the scalar stratum.
- [Relations between the Reduced Norm and Spectral Regularity and Degeneracy](relations-between-the-reduced-norm-and-spectral-regularity-and-degeneracy.html), for the independence of the two conditions and the chain of invariants.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the reduced norm and the unit criterion.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the two punctured idempotent lines.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the defective cone and the Jordan strata that are absent here.
- [Relations between the N Norm and Spectral Regularity and Degeneracy](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html), for the non-commutative four strata and the refinement by the minimal polynomial.
