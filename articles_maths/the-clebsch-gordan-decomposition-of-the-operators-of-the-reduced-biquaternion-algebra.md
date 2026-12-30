# __The Clebsch–Gordan Decomposition of the Operators of the Reduced Biquaternion Algebra__

## Introduction

The reduced biquaternion algebra is $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$; as a two-dimensional complex vector space it carries the natural module $W=\mathbb C^{2}$ of $\mathrm{SL}_2(\mathbb C)$, and its operator space is $V=\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)=W\otimes W^{*}$. The Lie algebra $\mathfrak{sl}_2(\mathbb C)$ acts on $V$ by the adjoint action $\operatorname{ad}_P(F)=[P,F]$ (see *The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)*). This article is the **Clebsch–Gordan decomposition** of that module: the values of the spin of the operator space of the reduced biquaternion algebra, at the first level ($V$) and at the operator level ($\operatorname{End}(V)=M_4(\mathbb C)$).

**The results.**
1. **The fundamental identity.** $V=W\otimes W^{*}\cong V_{0}\oplus V_{1}$ as a complex $\mathfrak{sl}_2$-module, where $V_{j}$ denotes the irreducible module of dimension $2j+1$ and highest weight $2j$: the scalar line $V_0=\mathbb C\cdot\mathrm I$ and the traceless triplet $V_1=\mathfrak{sl}_2$.
2. **The invariant tensors.** $\mathrm I=\sum_\sigma e_\sigma\otimes e_\sigma^{*}$ is the invariant of $W\otimes W^{*}$; the trace $\operatorname{tr}\colon V\to\mathbb C$ is the projection onto $V_0$, and $F\mapsto F-\tfrac12(\operatorname{tr}F)\mathrm I$ is the projection onto $V_1$; both are $\mathfrak{sl}_2$-equivariant.
3. **The weights.** In a Cartan basis $H=\operatorname{diag}(1,-1)$ of $\mathfrak{sl}_2$: the weights of $V_0$ are $\{0\}$; of $V_1$ are $\{1,0,-1\}$; of $V$ are $\{1,0,0,-1\}$; the multiplicity of $0$ is $2$.
4. **The tensor products of the fundamental representation.** $W\otimes W=V_1\oplus V_0$ (the symmetric square $V_1$ of dimension $3$, the antisymmetric square $V_0$ the invariant $e_+\wedge e_-$); $W\otimes W^{*}\cong\operatorname{End}(W)=V_0\oplus V_1$.
5. **The trace form on each summand.** The Hermitian trace form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ is orthogonal for the splitting $V=V_0\oplus V_1$; the Casimir acts on $V_{j}$ by $j(j+1)$, hence by $0$ on $\mathbb C\mathrm I$ and by $2$ on $\mathfrak{sl}_2$; the Casimir of $V$ is $-\operatorname{tr}(X^{2})$ on $V_1$.
6. **The operator level.** $\operatorname{End}(V)=V\otimes V^{*}=(V_0\oplus V_1)\otimes(V_0\oplus V_1)$ splits as
$$
\operatorname{End}(V)\cong V_0^{\oplus2}\oplus V_1^{\oplus3}\oplus V_2,
\qquad 2\cdot1+3\cdot3+1\cdot5=16 :
$$
two scalar carriers, three triplets and one quintuplet; the spin content up to $j=2$.
7. **The four tensor slots.** The decomposition is grouped in the four tensor slots $V_0\otimes V_0=V_0$, $V_0\otimes V_1=V_1$, $V_1\otimes V_0=V_1$, $V_1\otimes V_1=V_0\oplus V_1\oplus V_2$: **four carriers** of the spin content of the operator space, of dimensions $1,3,3,9$.
8. **The Clebsch–Gordan multiplicities.** The general rule $\dim\operatorname{Hom}(V_a\otimes V_b,V_c)=1$ for $|a-b|\le c\le a+b$ and $a+b+c\in\mathbb Z$; the six irreducible summands of $\operatorname{End}(V)$ occur exactly once each, except the triplet $V_1$ which occurs three times (once per slot $V_0\otimes V_1$, $V_1\otimes V_0$, $V_1\otimes V_1$).
9. **The explicit equivariant operators.** The invariants of the adjoint action on $\operatorname{End}(V)$ span two lines: $\mathrm{id}_V$ and the rank-one operator $F\mapsto\operatorname{tr}(F)\,\mathrm I$; the derivations $\operatorname{ad}_P$ ($P\in\mathfrak{sl}_2$) span one copy of $V_1$; the symmetric compositions of derivations span the spin-$2$ module $V_2$.
10. **The comparison.** $V$ has the two spins $j=0,1$; $\operatorname{End}(V)$ (dimension $16=4^{2}$) has the spins $j=0,1,2$ with multiplicities $2,3,1$; at the next level $\operatorname{End}(\operatorname{End}(V))$ (dimension $256$) the highest spin is $j=4$ and the trivial module occurs with multiplicity $\sum_a m_a^{2}=2^{2}+3^{2}+1^{2}=14$.

**The warning.** The Clebsch–Gordan decomposition refers to the adjoint action of $\mathfrak{sl}_2(\mathbb C)$ on the operator space, not to a product structure: $V_0\oplus V_1$ is a **module** splitting, and the algebra structure of $V$ is a different decomposition (the idempotents $e_\pm$ of $A$ give the diagonal frame).

**The boundaries.** The operator space: *The Endomorphisms of the Reduced Biquaternion Algebra*; the derivations and the adjoint action: *The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)*; the orbits: *The Adjoint Action, the Orbits and the Flag Variety of the Reduced Operator Space*; the structures: *Classification of the Structures of the Operators of the Reduced Biquaternion Algebra*; the tensor products: *Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts*.

**Notation.** $A=\mathbb B_{\mathrm{red}}$; $W=\mathbb C^{2}$; $V=\operatorname{End}(A)=M_2(\mathbb C)$; $V_j$ the irreducible $\mathfrak{sl}_2$-module of dimension $2j+1$ and highest weight $2j$; $H=\operatorname{diag}(1,-1)$; $\operatorname{ad}_P(F)=[P,F]$; $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$; $\Omega$ the Casimir element.

## The Module Structure of the Operator Space

**Definition (the module $V_{j}$).** For $j\in\tfrac12\mathbb Z_{\ge0}$, $V_{j}$ is the irreducible complex $\mathfrak{sl}_2$-module of highest weight $2j$; $\dim V_{j}=2j+1$; the weights of $V_j$ are $2j,2j-2,\dots,-2j$ (the integer normalization: the highest weight of $V_1$ is $2$ and its weights are $2,0,-2$ in the standard convention, here written $1,0,-1$ in the "spin" normalization where $H$ has eigenvalues equal to the weights).

**Theorem (the operator space is $V_0\oplus V_1$).** As a complex $\mathfrak{sl}_2$-module, $V=\mathbb C\mathrm I\oplus\mathfrak{sl}_2=V_0\oplus V_1$: the scalars are the trivial module (dimension $1$) and the traceless matrices form the adjoint module (dimension $3$).

*Proof.* $\operatorname{ad}_P$ preserves the trace ($\operatorname{tr}[P,F]=0$) and the scalars ($[P,\mathrm I]=0$); $\mathfrak{sl}_2$ is the adjoint representation of $\mathfrak{sl}_2$, irreducible; the sum is direct and equals $V$ because $\dim\mathbb C\mathrm I+\dim\mathfrak{sl}_2=1+3=4$.

**Theorem (the weights of the operator space).** With $H=\operatorname{diag}(1,-1)$ acting by $\operatorname{ad}_H$: $\operatorname{ad}_H(E_{+-})=2E_{+-}$, $\operatorname{ad}_H(E_{-+})=-2E_{-+}$, $\operatorname{ad}_H(\mathrm I)=\operatorname{ad}_H(H)=0$; the weights of $V$ are $2,0,0,-2$ (multiplicity $2$ at $0$).

*Proof.* $[H,E_{+-}]=\operatorname{diag}(1,-1)E_{+-}-E_{+-}\operatorname{diag}(1,-1)=(1-(-1))E_{+-}=2E_{+-}$; the same for $E_{-+}$ with the opposite sign; $H$ commutes with itself and with $\mathrm I$.

**Theorem (the invariants of the $W\otimes W^{*}$ picture).** $V=W\otimes W^{*}$; the invariant tensor $\mathrm I=\sum_{\sigma}e_\sigma\otimes e_\sigma^{*}$ spans the $V_0$-summand; the contraction of $W\otimes W^{*}$ is the trace.

*Proof.* $\dim(W\otimes W^{*})=4$; $\mathrm I$ is invariant since $[\operatorname{ad}_P,\mathrm I]=0$; the contraction of an endomorphism is its trace.

**Theorem (the two projections).** The maps
$$
\pi_0(F)=\tfrac12(\operatorname{tr}F)\,\mathrm I,\qquad \pi_1(F)=F-\tfrac12(\operatorname{tr}F)\,\mathrm I
$$
are $\mathfrak{sl}_2$-equivariant projections with $\pi_0\pi_1=0$, $\pi_0+\pi_1=\mathrm{id}$; $\pi_0(V)=\mathbb C\mathrm I$, $\pi_1(V)=\mathfrak{sl}_2$.

*Proof.* $\operatorname{tr}$ is invariant under $\operatorname{ad}_P$: $\operatorname{tr}[P,F]=0$, so $\pi_0$ commutes with $\operatorname{ad}_P$; $\pi_1=\mathrm{id}-\pi_0$ as well; $\operatorname{tr}\pi_1(F)=0$; $\operatorname{tr}\pi_1(F)=\operatorname{tr}F-\operatorname{tr}(\tfrac12\operatorname{tr}F\,\mathrm I)=0$.

## The Tensor Products of the Fundamental Module

**Theorem ($W\otimes W=V_1\oplus V_0$).** For the fundamental module $W=\mathbb C^{2}$: $W\otimes W=\operatorname{Sym}^{2}W\oplus\Lambda^{2}W=V_1\oplus V_0$, of dimensions $3+1$; the highest weight vector of $V_1$ is $e_+\otimes e_+$ and the invariant of $V_0$ is $e_+\otimes e_- - e_-\otimes e_+$.

*Proof.* $\dim W\otimes W=4$; the symmetric square has dimension $3$ and is the spin-$1$ module (the highest weight $2$ vector $e_+\otimes e_+$ generates it); the antisymmetric square has dimension $1$ and is invariant: $\mathfrak{sl}_2$ acts trivially on $\Lambda^{2}W$.

**Theorem ($W\otimes W^{*}=V_0\oplus V_1$).** $W\otimes W^{*}=\operatorname{End}(W)$ splits as the scalars plus the traceless matrices: $W\otimes W^{*}=V_0\oplus V_1$.

*Proof.* The identification $W\otimes W^{*}\cong\operatorname{End}(W)$ is $\mathfrak{gl}_2$-equivariant under the conjugation action; the trace splitting of the previous section.

**Corollary (the Clebsch–Gordan multiplicity rule).** For irreducible $\mathfrak{sl}_2$-modules: $V_a\otimes V_b=\bigoplus_{c=|a-b|}^{a+b}V_c$ (with $a,b,c\in\tfrac12\mathbb Z$ and $a+b+c\in\mathbb Z$); the multiplicities are $0$ or $1$; hence $\operatorname{Hom}(V_a\otimes V_b,V_c)$ is $\mathbb C$ when $|a-b|\le c\le a+b$ and $0$ otherwise.

*Proof.* The classical Clebsch–Gordan rule for $\mathfrak{sl}_2$ (the character identity $\chi_a\chi_b=\sum_c\chi_c$); the dimension check: $\sum_{c=|a-b|}^{a+b}(2c+1)=(2a+1)(2b+1)$.

## The Trace Form and the Casimir

**Theorem (the orthogonality of the splitting).** For $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$: $\langle\mathbb C\mathrm I,\mathfrak{sl}_2\rangle=0$; hence the splitting $V=V_0\oplus V_1$ is orthogonal, and $V_0\perp V_1$ for the bilinear form $\operatorname{tr}(XY)$ too.

*Proof.* $\langle \mathrm I,F\rangle=\operatorname{tr}(F)=0$ for $F$ traceless; $\operatorname{tr}(F)=0$ for $F$ traceless for the bilinear form as well.

**Theorem (the Casimir eigenvalues).** The Casimir element $\Omega=\tfrac12 H^{2}+E_{+-}E_{-+}+E_{-+}E_{+-}$ is central in $U(\mathfrak{sl}_2)$ and acts on the irreducible module $V_j$ by the scalar $2j(j+1)$: on $V_0$ by $0$ and on $V_1$ by $4$; on $V_2$ by $12$.

*Proof.* $\Omega$ is central in $U(\mathfrak{sl}_2)$ (it commutes with $H$, $E$ and $F$ by the relations $[H,E]=2E$, $[H,F]=-2F$, $[E,F]=H$), hence acts by a scalar on each irreducible module $V_j$. Evaluating on the highest-weight vector of $V_j$ (of weight $2j$) gives $\tfrac12(2j)^{2}+2j=2j^{2}+2j=2j(j+1)$; in particular $0$ on $V_0$, $4$ on $V_1$, $12$ on $V_2$.
**Corollary (the operator normalisation).** On $\operatorname{End}(V)$ the adjoint action of $\Omega$ is the operator $\operatorname{ad}_\Omega$ acting by $0$ on the two copies of $V_0$, by $4$ on the three copies of $V_1$ and by $12$ on the copy of $V_2$.
**Corollary (the Casimir distinguishes the summands).** The two summands of $V$ are the eigenspaces of the Casimir with eigenvalues $0$ and $2$; hence the decomposition $V=V_0\oplus V_1$ is canonical (defined by the invariant data alone).

*Proof.* $V_1$ is an irreducible module of spin $1$ so the Casimir acts by a scalar on it, distinct from the scalar on the trivial module; the two eigenvalues are different.

## The Operator Level

**Theorem (the decomposition of $\operatorname{End}(V)$).** As a complex $\mathfrak{sl}_2$-module,
$$
\operatorname{End}(V)=V\otimes V^{*}\cong(V_0\oplus V_1)\otimes(V_0\oplus V_1)
=V_0^{\oplus2}\oplus V_1^{\oplus3}\oplus V_2,
$$
of dimension $2\cdot1+3\cdot3+1\cdot5=16$; the irreducible summands are the trivial module (twice), the adjoint (three times) and the spin-$2$ module (once).

*Proof.* $(V_0\oplus V_1)^{\otimes2}=V_0\otimes V_0\oplus V_0\otimes V_1\oplus V_1\otimes V_0\oplus V_1\otimes V_1$; each slot: $V_0\otimes V_0=V_0$; $V_0\otimes V_1=V_1$; $V_1\otimes V_0=V_1$; $V_1\otimes V_1=V_0\oplus V_1\oplus V_2$ by the Clebsch–Gordan rule; summing gives $V_0^{2}\oplus V_1^{3}\oplus V_2$.

**Corollary (the four tensor slots).** The four tensor slots $V_0\otimes V_0$, $V_0\otimes V_1$, $V_1\otimes V_0$, $V_1\otimes V_1$ have dimensions $1,3,3,9$; the spin content of the operator space is read in four carriers, the last of which carries the three spins $0,1,2$.

*Proof.* The dimensions $1\cdot1$, $1\cdot3$, $3\cdot1$, $3\cdot3$; the slot $V_1\otimes V_1$ decomposes as $V_0\oplus V_1\oplus V_2$.

**Theorem (the explicit operators of the summands).** In $\operatorname{End}(V)$:
- the operator $\mathrm{id}_V$ and the operator $F\mapsto\operatorname{tr}(F)\,\mathrm I$ span the two copies of $V_0$;
- the operators $L_P\colon F\mapsto PF$ and $R_P\colon F\mapsto FP$ with $P$ traceless: each family spans a copy of $V_1$, and $\operatorname{ad}_P=L_P-R_P$ is the diagonal combination;
- the remaining operators $F\mapsto\operatorname{tr}(F)G+\operatorname{tr}(GF)\mathrm I$ with $G$ traceless span the spin-$2$ module $V_2$ (the "quadrupole" operators).

*Proof.* The operators $\operatorname{id}_V$ and $F\mapsto\operatorname{tr}(F)\mathrm I$ are invariant (commute with every $\operatorname{ad}_P$); the maps $P\otimes Q\mapsto(F\mapsto PFQ)$ give $V_1\otimes V_1=V_0\oplus V_1\oplus V_2$, in which the $V_0$ is $F\mapsto\operatorname{tr}(F)\mathrm I$, the $V_1$ is $\operatorname{ad}$, and the $V_2$ is the symmetric traceless part: the "quadrupole" operators.

**Corollary (the operator algebra as a module).** $\operatorname{End}(V)$ contains the subalgebra $\operatorname{ad}(\mathfrak{sl}_2)\cong\mathfrak{sl}_2$ (the derivations) and the invariant line $\mathbb C\mathrm{id}$; the spin-$2$ module is the complement of the trace data and the derivations inside the spin-$2$ slot; the module decomposition is not an algebra decomposition (the commutator of two quadrupoles has a component in $\mathfrak{sl}_2$).

*Proof.* The derivation algebra is $\operatorname{ad}(\mathfrak{sl}_2)$ (see *The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)*); the module splitting $V_1\otimes V_1=V_0\oplus V_1\oplus V_2$ is not a splitting of associative algebras since $V_2\cdot V_2$ meets $V_1$.

**Theorem (the next level).** $\operatorname{End}(\operatorname{End}(V))$ has dimension $256=16^{2}$; its spin content is that of $(\operatorname{End}V)^{\otimes2}$: with $\operatorname{End}V=V_0^{2}\oplus V_1^{3}\oplus V_2$, the highest spin is $j=4$ and the multiplicities are those of the Clebsch–Gordan rule applied to $2V_0+3V_1+V_2$.

*Proof.* The operators on a module of dimension $n$ form an algebra of dimension $n^{2}=256$; the module $\operatorname{End}(\operatorname{End}V)=\operatorname{End}V\otimes(\operatorname{End}V)^{*}$ has the multiplicities given by the Clebsch–Gordan rule applied to $2V_0+3V_1+V_2$; the highest spin comes from $V_2\otimes V_2$, of highest weight $4$; the multiplicity of the trivial module is $\dim\operatorname{End}_{\mathfrak{sl}_2}(\operatorname{End}V)=\sum_a m_a^{2}=2^{2}+3^{2}+1^{2}=14$.

## Summary

| object | value |
|---|---|
| $V=W\otimes W^{*}$ | $V_0\oplus V_1$, dims $1+3$ |
| weights ($H=\operatorname{diag}(1,-1)$) | $2,0,0,-2$; on $V_1$: $2,0,-2$ |
| projections | $\pi_0=\tfrac12\operatorname{tr}\cdot\mathrm I$, $\pi_1=\mathrm{id}-\pi_0$ |
| Clebsch–Gordan | $V_a\otimes V_b=\bigoplus_{c=|a-b|}^{a+b}V_c$ |
| trace form | orthogonal splitting; Casimir eigenvalues $0$ on $V_0$, $4$ on $V_1$, $12$ on $V_2$ |
| $\operatorname{End}(V)$ | $V_0^{\oplus2}\oplus V_1^{\oplus3}\oplus V_2$, dim $2+9+5=16$ |
| four slots | $V_0\otimes V_0$, $V_0\otimes V_1$, $V_1\otimes V_0$, $V_1\otimes V_1$; dims $1,3,3,9$ |
| $\operatorname{End}(\operatorname{End}V)$ | dim $256$; spins up to $j=4$; $\dim\cdot^{V_0}=14$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $V_j$ | irreducible $\mathfrak{sl}_2$-module of dimension $2j+1$ | this article |
| $W$ | the fundamental module $\mathbb C^{2}$ | this article |
| $\pi_0,\pi_1$ | the trace projections | this article |
| $\Omega$ | the Casimir element | this article |
| $L_P$, $R_P$ | left and right multiplication operators | *End(B_red) as an Algebra: the Regular Representation* |

## Further Reading

- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for the Clebsch–Gordan rule and the decomposition of tensor products of $\mathfrak{sl}_2$-modules.
- Barry Simon, *Representations of Finite and Compact Groups* (AMS, 1996), for the spin content of endomorphism spaces.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $V=M_2(\mathbb C)$.
- [The Anti-Hermitian Derivations of the Operators of the Reduced Biquaternion Algebra as su(2)](the-anti-hermitian-derivations-of-the-operators-of-the-reduced-biquaternion-algebra-as-su-2.html), for $\mathfrak{sl}_2$, $\mathfrak{su}(2)$ and the Casimir.
- [The Adjoint Action, the Orbits and the Flag Variety of the Reduced Operator Space](the-adjoint-action-the-orbits-and-the-flag-variety-of-the-reduced-operator-space.html), for the adjoint orbits and the invariant map.
- [End(B_red) as an Algebra: the Regular Representation](end-b-red-as-an-algebra-the-regular-representation.html), for the left and right multiplication operators.
- [Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts](tensor-products-of-reduced-biquaternion-algebras-the-real-splitting-the-algebras-c-2n-and-the-subsystem-cuts.html), for the tensor algebras of the reduced biquaternions.
