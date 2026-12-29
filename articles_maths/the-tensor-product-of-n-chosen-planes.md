# __The Tensor Product of $n$ Chosen Planes__

## Introduction

Several axes, one in each of $n$ copies of the biquaternion algebra, give the tensor product of their planes: a commutative algebra $\mathbb{C}^{2^{n}}$ inside $\mathbb{B}^{\otimes n}\cong M_{2^{n}}(\mathbb{C})$,
with $2^{n}$ atoms, a torus normaliser $\mathbb{T}^{2^{n}}\rtimes S_{2^{n}}$ and the parameter set $(\mathbb{RP}^{2})^{n}$. This article states that construction, proves the injectivity of
the parameter, and records the caution that the tensor planes are a small family among the maximal abelian $*$-subalgebras of $M_{2^{n}}(\mathbb{C})$.

**Question.** What is the tensor product of $n$ planes of chosen axes, what are its atoms, its normaliser and its parameters, and how many maximal abelian $*$-subalgebras of
$M_{2^{n}}(\mathbb{C})$ are there compared with it?

**Answer.** For axes $\vec u_{1},\dots,\vec u_{n}$, $\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}}\cong\mathbb{C}^{2^{n}}$ with the $2^{n}$ atoms
$\tilde\Pi_{\mathrm{id},\varsigma_{1}}^{(1)}\otimes\cdots\otimes\tilde\Pi_{\mathrm{id},\varsigma_{n}}^{(n)}$, $\varsigma_{i}\in\{+,-\}$; its normaliser in $U(2^{n})$ is $\mathbb{T}^{2^{n}}\rtimes S_{2^{n}}$; the
parameters are the $(\mathbb{RP}^{2})^{n}$ and the tuple of axes is determined by the subspace; the maximal abelian $*$-subalgebras of $M_{2^{n}}(\mathbb{C})$ form
$U(2^{n})/(T^{2^{n}}\rtimes S_{2^{n}})$, of real dimension $4^{n}-2^{n}$, against the real dimension $2n$ of the tensor family.

## The Tensor Product

**Conventions.** $\mathbb{B}^{\otimes n}\cong M_{2^{n}}(\mathbb{C})$ by $\mathbb{B}\cong M_{2}(\mathbb{C})$; in the copy $i$ the axis is $\vec u_{i}$ and the involution, projectors and plane are
$S_{i}=i\vec u_{i}$, $\tilde\Pi_{\mathrm{id},\pm}^{(i)}=\tfrac12(e_t\pm S_i)$, $\mathbb{A}_{\vec u_{i}}=\mathbb{C}e_t\oplus\mathbb{C}S_{i}$. The superscript $^{(i)}$ names the copy.

**Definition.** The **tensor plane** of the axes $(\vec u_{1},\dots,\vec u_{n})$ is
$$
\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}}
:=\operatorname{span}\{\tilde X_{1}\otimes\cdots\otimes\tilde X_{n}:\ \tilde X_{i}\in\mathbb{A}_{\vec u_{i}}\}\subset\mathbb{B}^{\otimes n}.
$$

**Theorem (the algebra).** The tensor plane is a commutative $*$-subalgebra of $\mathbb{B}^{\otimes n}$ and
$$
\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}}\cong\mathbb{C}^{2^{n}},
$$
with the atoms
$$
\tilde\Pi_{\vec u,\varsigma}=\tilde\Pi_{\mathrm{id},\varsigma_{1}}^{(1)}\otimes\cdots\otimes\tilde\Pi_{\mathrm{id},\varsigma_{n}}^{(n)},\qquad \varsigma=(\varsigma_{1},\dots,\varsigma_{n})\in\{+,-\}^{n},
$$
which are Hermitian, idempotent, orthogonal, complete and of trace one; every element is $\sum_{\varsigma}Q_{\varsigma}\tilde\Pi_{\vec u,\varsigma}$, and multiplication is componentwise in the
$2^{n}$ coordinates.
*Proof.* A tensor product of commutative algebras is commutative; of $*$-algebras with the tensor star is a $*$-algebra; and the $2^{n}$ products of the factor atoms are the idempotents of the
product, being orthogonal and complete since the factor pairs are. The products $\tilde\Pi_{\mathrm{id},\varsigma}^{(i)}\otimes\cdots$ are idempotents (products of idempotents), Hermitian, with
mutually orthogonal pairs because some factor has opposite signs; their sum is the tensor product of the two completeness relations. Every element of the tensor plane is a combination of
the products, which are linearly independent because the factorization is the tensor product of the factor bases.

**The tensor plane is a context of the tensor algebra.** The commutant of a tensor product of subalgebras is the tensor product of the commutants; a maximal commutative subalgebra of a
factor equals its own commutant, so
$$
\{\text{commutant of }\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}}\}=\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}},
$$
that is, the tensor plane is a maximal commutative subalgebra of $\mathbb{B}^{\otimes n}$.

## The Parameters

**Theorem (the tuple is determined by the subspace).** If
$\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}}=\mathbb{A}_{\vec v_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec v_{n}}$, then $\vec v_{i}=\pm\vec u_{i}$ for every $i$: the map
$$
(\mathbb{RP}^{2})^{n}\longrightarrow\{\text{tensor planes}\}
$$
is injective, so the tensor family has real dimension $2n$.
*Proof.* Let $T=\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}}$; it is enough to recover the first factor. Claim:
$$
T\cap\bigl(\mathbb{B}\otimes\mathbb{C}e_t\otimes\cdots\otimes\mathbb{C}e_t\bigr)=\mathbb{A}_{\vec u_{1}}\otimes\mathbb{C}e_t\otimes\cdots\otimes\mathbb{C}e_t .
$$
An element of $T$ is $X=\sum_{\varepsilon}c_{\varepsilon}\,\tilde\Pi_{\vec u,\varepsilon}$ in the atom basis of the theorem above, and one computes
$X=\sum_{\varepsilon_{1}}\tilde\Pi_{\mathrm{id},\varepsilon_{1}}^{(1)}\otimes Y_{\varepsilon_{1}}$ with $Y_{\varepsilon_{1}}=\sum_{\varepsilon_{2},\dots,\varepsilon_{n}}c_{\varepsilon}\,\tilde\Pi_{\mathrm{id},\varepsilon_{2}}^{(2)}\otimes\cdots\otimes\tilde\Pi_{\mathrm{id},\varepsilon_{n}}^{(n)}$.
Since the first factors $\tilde\Pi_{\mathrm{id},+}^{(1)},\tilde\Pi_{\mathrm{id},-}^{(1)}$ are linearly independent, $X$ is of the form $x\otimes e_t\otimes\cdots\otimes e_t$ exactly when every $Y_{\varepsilon_{1}}$ is a
multiple of $e_t\otimes\cdots\otimes e_t=\sum_{\varepsilon_{2},\dots,\varepsilon_{n}}\tilde\Pi_{\mathrm{id},\varepsilon_{2}}^{(2)}\otimes\cdots\otimes\tilde\Pi_{\mathrm{id},\varepsilon_{n}}^{(n)}$, that is
exactly when $c_{\varepsilon}$ depends on $\varepsilon_{1}$ alone; and then $x=\sum_{\varepsilon_{1}}c_{\varepsilon_{1}}\tilde\Pi_{\mathrm{id},\varepsilon_{1}}^{(1)}\in\mathbb{A}_{\vec u_{1}}$. The claim follows. From the claim,
$\mathbb{A}_{\vec u_{1}}=\{x\in\mathbb{B}:\ x\otimes e_t\otimes\cdots\otimes e_t\in T\}$ is determined by $T$, so $\mathbb{A}_{\vec v_{1}}=\mathbb{A}_{\vec u_{1}}$, that is $\vec v_{1}=\pm\vec u_{1}$ by [The Space of
the Reductions](the-space-of-the-reductions.html); the same argument in each copy.

## The Normaliser

**Theorem (the normaliser).** For a tensor plane $\mathbb{A}$ of $n$ axes, the unitaries that keep it are
$$
N(\mathbb{A})=\mathbb{T}^{2^{n}}\rtimes S_{2^{n}},
$$
the torus of phases on the $2^{n}$ atoms and the permutation group of the atoms.
*Proof.* A maximal commutative *-subalgebra of $M_{2^{n}}(\mathbb{C})$ is a maximal torus of $U(2^{n})$: its elements are diagonalizable in the basis of the $2^{n}$ atoms and the algebra is
spanned by the atom projections. A unitary $U$ with $U\mathbb{A}U^{*}=\mathbb{A}$ permutes the atoms (they are the minimal projections of the algebra), hence lies in the torus times the
coset of the permutation; conversely both the torus and each permutation (which may be realised by a unitary permuting the atom basis) keep the algebra.

**For one copy the same statement reads $\mathbb{T}^{2}\rtimes S_{2}$**, which is [The Normaliser of a Chosen Plane](the-normaliser-of-a-chosen-plane.html).

**The labelling datum.** The atoms are a set of $2^{n}$ projections with no names; naming them is the same as choosing an identification of the tensor plane with $\mathbb{C}^{2^{n}}$, and any two
namings differ by an element of $S_{2^{n}}$. The algebra supplies the $2^{n}$ atoms but not their labelling; the same datum is the orientation bit at $n=1$.

**Two planes in one algebra generate the algebra.** If $\vec u\neq\pm\vec v$, the subalgebra of $\mathbb{B}$ generated by $\mathbb{A}_{\vec u}$ and $\mathbb{A}_{\vec v}$ is $\mathbb{B}$. It
contains $S_{\vec u}=i\vec u$ and $S_{\vec v}=i\vec v$, hence their product
$$
S_{\vec u}S_{\vec v}=(i\vec u)(i\vec v)=-\vec u\vec v=\vec u\cdot\vec v-\vec u\times\vec v :
$$
the span of $e_t$, $S_{\vec u}$, $S_{\vec v}$ and $S_{\vec u}S_{\vec v}$ is the span of $e_t$, $\vec u$, $\vec v$ and $\vec u\times\vec v$, four-dimensional because the axes are not parallel, that is all of $\mathbb{B}$. So the
tensor plane of $2^{n}$ axes is a tensor product over $n$ copies and is not the algebra generated by two planes in one copy.

## The Caution

**Theorem (the count).** The maximal abelian $*$-subalgebras of $M_{N}(\mathbb{C})$ form
$$
U(N)/(T^{N}\rtimes S_{N}),\qquad \dim_{\mathbb R}=N^{2}-N .
$$
For $N=2^{n}$ the dimension is $4^{n}-2^{n}$; the tensor planes form the $(\mathbb{RP}^{2})^{n}$, of real dimension $2n$.
*Proof.* A maximal abelian $*$-subalgebra of $M_N(\mathbb{C})$ is the diagonal subalgebra in some orthonormal basis; $U(N)$ acts transitively on the orthonormal bases, and the stabiliser of the diagonal
subalgebra is the diagonal torus extended by the permutations of the basis, $T^{N}\rtimes S_{N}$. This is the rank-one family of [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html),
whose space $U(p)/(U(r_1)\times\cdots\times U(r_m))$ at the rank profile $(1,\dots,1)$ ($p=N$, $m=N$) has real dimension $p^{2}-\sum_k r_k^{2}=N^{2}-N$. The tensor planes are the image of $(\mathbb{RP}^{2})^{n}$
from the injection above.

**The scope of the $\mathbb{CP}^{2}$ of [The Space of the Reductions](the-space-of-the-reductions.html).** There the contexts of $\mathbb B$ are $\mathbb{CP}^{2}$, the complex lines in the three-dimensional
traceless space, because in $M_2(\mathbb C)$ the centraliser of every non-scalar element is $\mathbb C e_t\oplus\mathbb C X$, two-dimensional and commutative. For $N\ge3$ that fails: the
diagonal algebra has dimension $N$ and is a maximal commutative subalgebra, not the span of the identity and one element, and the maximal commutative subalgebras of $M_N(\mathbb C)$ are a larger
and more varied family than a single projective space. The count of the corpus is the $*$-closed one above.

**At $n=1$ the two counts agree.** $U(2)/(T^{2}\rtimes S_{2})\cong\mathbb{RP}^{2}$: every maximal abelian $*$-subalgebra of $\mathbb B$ is the plane of a chosen axis.

**The numbers.** At $n=1$: $2^{2}-2=2$ against the tensor family $\mathbb{RP}^{2}$ of dimension $2$, the agreement above. At $n=2$: $4^{2}-2^{2}=12$ against the tensor family $(\mathbb{RP}^{2})^{2}$ of
real dimension $4$.

**The statement of the caution.** The tensor product of chosen planes is a small and injectively parametrised family inside the maximal abelian $*$-subalgebras of $M_{2^{n}}(\mathbb{C})$; "every
maximal abelian $*$-subalgebra is a tensor product of axis planes" is false for $n\ge2$, and the tensor planes must not be confounded with the maximal abelian $*$-subalgebras of the tensor algebra.

## Summary

- $\mathbb{A}_{\vec u_{1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{n}}\cong\mathbb{C}^{2^{n}}$ with $2^{n}$ atoms $\prod_{i}\tilde\Pi_{\mathrm{id},\varsigma_{i}}^{(i)}$; multiplication is componentwise.
- The parameter map $(\mathbb{RP}^{2})^{n}\to\{\text{tensor planes}\}$ is injective, real dimension $2n$.
- $N(\mathbb{A})=\mathbb{T}^{2^{n}}\rtimes S_{2^{n}}$; the labelling of the $2^{n}$ atoms is a datum of $S_{2^{n}}$.
- Two distinct axes in one copy generate $\mathbb{B}$: the tensor plane is a tensor product, not a generated algebra.
- The maximal abelian $*$-subalgebras of $M_{2^{n}}(\mathbb{C})$ form $U(2^{n})/(T^{2^{n}}\rtimes S_{2^{n}})$ (real dimension $4^{n}-2^{n}$) against the tensor family of real dimension $2n$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}^{\otimes n}$ | the $n$-fold tensor product, $\cong M_{2^{n}}(\mathbb{C})$ |
| $\tilde\Pi_{\vec u,\varsigma}$ | the $2^{n}$ atoms, $\varsigma\in\{+,-\}^{n}$ |
| $(\mathbb{RP}^{2})^{n}$ | the parameters, one axis per copy |
| $\mathbb{T}^{2^{n}}\rtimes S_{2^{n}}$ | the normaliser of a tensor plane |

## Further Reading

- [The Boolean Algebra of $n$ Commuting Peirce Families](the-boolean-algebra-of-n-commuting-peirce-families.html), the same $2^{n}$ atoms in the general Peirce theory.
- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html), the general normaliser.
- [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html), the counts of the maximal abelian families.
- [The Space of the Reductions](the-space-of-the-reductions.html), the $n=1$ case of the count.
- [The Normaliser of a Chosen Plane](the-normaliser-of-a-chosen-plane.html), the $n=1$ case of the normaliser.
