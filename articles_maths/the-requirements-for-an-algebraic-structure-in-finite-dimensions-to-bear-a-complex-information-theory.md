# __The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory__

## Introduction

This article belongs to [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html) and answers the classification question of the finite-dimensional cases: which finite-dimensional algebraic structures can carry the full complex information theory — states, effects, POVMs, channels, registers, entropy, relative entropy, protocols and the asymptotic tensor-power layer — and which cannot? The answer is not a property of a scalar field. It is a property of a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with a positive involution whose Hermitian sector
$$
A^{+}=\{a\in A:a^{*}=a\}
$$
has a pointed positive cone, an order unit and a real spectral resolution, and which contains a matrix block $M_n(\mathbb C)$ with $n\ge2$.

The article lists the requirements, records what each one supplies, classifies the finite-dimensional cases and identifies the minimal ones. The minimal complex case is
$$
A=M_2(\mathbb C),
$$
the operator algebra of a single qubit, whose informational sector is $\mathrm{Herm}_2(\mathbb C)$; in this corpus it is realized as the biquaternion algebra
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),
$$
whose sector is developed in [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The minimal real-type algebra with a Hermitian sector of dimension greater than one is $M_2(\mathbb R)$ with the transpose (reversal) involution, whose sector is $\mathrm{Sym}_2(\mathbb R)$ of real dimension $3$; with the symplectic involution the same algebra is the split-quaternion algebra and its sector is the scalar line.

The article is about the **finite-dimensional algebraic** wing, not about classical Shannon/asymptotic information theory. The classical wing lives on finite alphabets, probability spaces and commutative algebras of functions; it needs no matrix block, no noncommutativity and no matrix amplification. The two wings are separated in [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html) and in [Classical Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html).

## What “Complex Information Theory” Means Here

“Complex information theory” in this article means the finite-dimensional algebraic information theory with **complex scalars**, as opposed to:

- the classical Shannon/asymptotic theory of the other wing, which is commutative;
- the real-type finite-dimensional variants, whose blocks are $M_n(\mathbb R)$ or $M_n(\mathbb C)$ viewed as a real algebra;
- the quaternionic variants, whose blocks are $M_n(\mathbb H)$.

The word “complex” is therefore a statement about the scalar field and the phase structure, not about the size of the problem. The complex theory has the Bloch sphere and relative phases; the real-type theory has real projective pure states and is weaker; the quaternionic theory has a less clean tensor-composition theory.

Three layers must be kept apart throughout:

1. the **operator algebra** $A$: its elements act on a module, carry products and admit matrix amplifications; in the matrix case $A=M_n(\mathbb C)=\operatorname{End}(\mathbb C^{n})$;
2. the **informational sector** $A^{+}$: the real vector space of Hermitian elements, with its positive cone, order unit and spectral resolution;
3. the **state space** $\mathcal S(A)=\{\rho\in A^{+}:\rho\ge0,\ \tau(\rho)=1\}$: a convex subset of $A^{+}$, not the algebra $A$ itself.

For $A=M_2(\mathbb C)$ these are: the operator algebra of one qubit; the real space $\mathrm{Herm}_2(\mathbb C)$ spanned by $I,\sigma_x,\sigma_y,\sigma_z$; and the Bloch ball $\{\rho=\tfrac12(I+\mathbf r\cdot\boldsymbol\sigma):\|\mathbf r\|\le1\}$ inside it. The Hilbert space $\mathbb C^2$ is the fundamental carrier module of $A$, not the state space and not the algebra.

## Standing Setting

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra, equivalently a finite-dimensional semisimple complex $*$-algebra with a positive involution $a\mapsto a^{*}$. By the finite-dimensional Wedderburn–Artin theorem
$$
A\cong\bigoplus_{i=1}^{r}M_{n_i}(\mathbb C),
$$
with the conjugate-transpose involution in each block. Write
$$
A^{+}=\{a\in A:a^{*}=a\},\qquad
A^{-}=\{a\in A:a^{*}=-a\},
\qquad
C_+=\Bigl\{\sum_j a_j^{*}a_j:a_j\in A\Bigr\}\subset A^{+}.
$$
The **informational sector** is $A^{+}$; the **anti-fixed (material) sector** is $A^{-}$; the **positive cone** is $C_+$. Fix a faithful positive trace $\tau:A\to\mathbb C$ with $\tau(ab)=\tau(ba)$, $\tau(a^{*}a)>0$ for $a\ne0$ and $\tau$ real-valued on $A^{+}$. The algebraic positivity results are in [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html), [Hermitian Elements and the Order Unit](hermitian-elements-and-the-order-unit.html), [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html) and [States and Positive Functionals on an Involutive Algebra](states-and-positive-functionals-on-an-involutive-algebra.html).

## The Requirements

### R1. Finite-dimensional unital complex $*$-algebra with positive involution

$A$ is a finite-dimensional unital associative algebra over $\mathbb C$ with an involution $*$ satisfying $(ab)^{*}=b^{*}a^{*}$ and $(\lambda a)^{*}=\bar\lambda\,a^{*}$. Positivity of the involution means $a^{*}a\ge0$ in the cone generated by the $a^{*}a$; for a finite-dimensional $\mathrm{C}^{*}$-algebra this is automatic. Finite-dimensionality supplies completeness, the closedness of the cone, the compactness of the state space, the trace and the finite tensor powers.

*Proof.* A finite-dimensional unital complex $\mathrm{C}^{*}$-algebra is semisimple, so Wedderburn–Artin decomposes it into matrix blocks $M_{n_i}(\mathbb C)$; each block carries the conjugate-transpose involution, for which $a^{*}a$ is positive semidefinite in every block. Hence $a^{*}a$ belongs to the positive cone $C_+$ of the $*$-algebra, and positivity is automatic. Finite dimension also makes the blockwise PSD cone closed and the trace-one slice compact. $\square$

**Failure if absent.** $\mathbb N$ has no additive inverses and no $\tfrac12$; $\mathbb Q$ is a field with only the identity automorphism, so its involution gives $A^{-}=0$ and no Hermitian decomposition; neither is a complex $\mathrm{C}^{*}$-algebra.

### R2. Nontrivial Hermitian decomposition

Every element splits uniquely as
$$
a=a^{+}+a^{-},\qquad
a^{+}=\frac12(a+a^{*})\in A^{+},\quad
a^{-}=\frac12(a-a^{*})\in A^{-}.
$$
Thus $A=A^{+}\oplus A^{-}$ as real vector spaces and
$$
\dim_{\mathbb R}A^{+}=\dim_{\mathbb C}A.
$$
This decomposition is the source of the distinction between the informational and the material sectors. The anti-fixed space $A^{-}$ of the same involution is the material sector; it carries none of the positive content of $A^{+}$; see [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html).

*Proof.* For $a\in A$, $\sigma(a^{+})=a^{+}$ and $\sigma(a^{-})=-a^{-}$, so the two summands lie in the sectors; their sum is $a$ by direct expansion. If $a\in A^{+}\cap A^{-}$ then $a=-a$, and since $2$ is invertible in $\mathbb C$, $a=0$; hence the sum is direct. In each matrix block, the real vector space of Hermitian matrices has real dimension $n_i^{2}$, equal to the complex dimension of $M_{n_i}(\mathbb C)$; summing over blocks gives $\dim_{\mathbb R}A^{+}=\dim_{\mathbb C}A$. $\square$

**Failure if absent.** For a scalar algebra such as $\mathbb R$ or $\mathbb C$ with an involution whose fixed space is one-dimensional, the sector collapses to the scalars; there is no room for a two-level carrier.

### R3. Positive cone, order unit and order

The positive cone $C_+=\{\sum_j a_j^{*}a_j\}$ is a closed pointed convex cone in $A^{+}$ with $C_+\cap(-C_+)=\{0\}$, and $1=1^{*}1\in C_+$ is an order unit: for every $h\in A^{+}$ there is $\lambda>0$ with $-\lambda1\le h\le\lambda1$. Write $a\ge0$ for $a\in C_+$ and $a\le b$ for $b-a\in C_+$.

The cone lies in $A^{+}$, not in $A^{-}$: $C_+\cap A^{-}=\{0\}$, and for $x\in A^{-}$ one has $x^{2}\in-C_+$. The order therefore lives on the informational side; the material sector has no positive cone and no idempotents.

*Proof.* In each matrix block, $a^{*}a$ is positive semidefinite; conversely a positive semidefinite Hermitian matrix is a square, hence a sum of such products, so $C_+$ is the blockwise PSD cone. It is convex, closed, and pointed: if $X$ and $-X$ are PSD, all eigenvalues of $X$ are both non-negative and non-positive, hence zero. The identity $1=1^{*}1$ lies in $C_+$, and the spectral theorem gives $h=\sum_k\lambda_ke_k$ with $e_k\ge0$; for $\lambda=\max|\lambda_k|$, $\lambda1\pm h=\sum(\lambda\pm\lambda_k)e_k\in C_+$, so $-\lambda1\le h\le\lambda1$. Since $C_+\subseteq A^{+}$ and $A^{+}\cap A^{-}=\{0\}$, $C_+\cap A^{-}=\{0\}$. For $x\in A^{-}$, $x^{*}=-x$, so $x^{2}=-x^{*}x\in-C_+$. A material idempotent $e\in A^{-}$ satisfies $\sigma(e^{2})=e^{2}$, hence $e^{2}\in A^{+}\cap A^{-}=\{0\}$, so $e=0$. $\square$

**Failure if absent.** Without an order unit and a pointed cone there are no normalized states, no probabilities and no order relation between effects.

### R4. Euclidean Jordan structure and real spectral resolution

The associative product does not preserve $A^{+}$, but the symmetrised product
$$
x\bullet y=\frac12(xy+yx)
$$
does. With this product $A^{+}$ is a finite-dimensional Euclidean Jordan algebra (a JB-algebra). The finite-dimensional spectral theorem states that every $h\in A^{+}$ has a resolution
$$
h=\sum_k\lambda_k e_k
$$
with pairwise orthogonal projections $e_k\in A^{+}$, $\sum_k e_k=1$ and real eigenvalues $\lambda_k$. Consequently the functional calculus $f(h)=\sum_k f(\lambda_k)e_k$ is defined for every continuous real $f$, and in particular $\log h$ is defined for $h>0$.

*Proof.* For $x,y\in A^{+}$, $\sigma(xy+yx)=yx+xy$, so the symmetrised product preserves $A^{+}$; commutativity is immediate, the Jordan identity is the expansion of associativity, and the trace form $\tau(xy)$ is positive definite because $\tau(x^{2})>0$ for $x\ne0$ in $A^{+}$. Thus $A^{+}$ is a Euclidean Jordan algebra. In each matrix block, diagonalising the Hermitian matrix by a unitary gives the spectral resolution with rank-one projections in $A^{+}$ and real eigenvalues; merging equal eigenvalues gives pairwise orthogonal projections with $\sum e_k=1$. The functional calculus is defined by the displayed sum and is an algebra homomorphism because $e_ie_j=\delta_{ij}e_j$. $\square$

**Failure if absent.** Without the spectral resolution there are no events, no projections, no pure states and no definition of $\log$ or of entropy.

### R5. Faithful positive trace and state space

The trace is a linear functional $\tau:A\to\mathbb C$ with $\tau(ab)=\tau(ba)$, $\tau(a^{*}a)>0$ for $a\ne0$, and $\tau$ real-valued on $A^{+}$. A **state** is an element
$$
\rho\in A^{+},\qquad \rho\ge0,\qquad \tau(\rho)=1;
$$
equivalently, a normalized positive linear functional $\omega_\rho(a)=\tau(\rho a)$. The state space $\mathcal S(A)$ is a closed convex compact subset of the affine hyperplane $\{\tau(\rho)=1\}$ in $A^{+}$. The **entropy** is
$$
S(\rho)=-\tau(\rho\log\rho),\qquad 0\log0=0,
$$
and the **Umegaki relative entropy** of states $\rho,\sigma$ is
$$
D(\rho\|\sigma)=\tau\bigl(\rho(\log\rho-\log\sigma)\bigr)\ge0.
$$
The trace also gives the probability rule for a POVM $(E_i)$: $p_i=\tau(\rho E_i)$.

*Proof.* A positive linear functional $\omega$ on $A^{+}$ with $\omega(1)=1$ extends to a positive complex-linear functional on $A$ and is represented, by Riesz for the inner product $\tau(a^{*}b)$, by a unique $\rho\in A$ with $\omega(a)=\tau(\rho a)$; positivity forces $\rho\ge0$ and $\omega(1)=1$ gives $\tau(\rho)=1$. Conversely every such $\rho$ defines a state by this formula. The slice $\{\rho\in C_+:\tau(\rho)=1\}$ is convex, closed (the trace-one hyperplane meets the closed cone in a closed subset) and bounded (its eigenvalues are non-negative and sum to one), hence compact in finite dimension. For a POVM, $E_i\ge0$ and $\sum_iE_i=1$, so $p_i=\tau(\rho E_i)\ge0$ and $\sum_i p_i=\tau(\rho)=1$. The eigenvalues of $\rho$ lie in $[0,1]$, so $\log\rho$ is defined with $0\log0=0$, and $S(\rho)=-\tau(\rho\log\rho)$ is finite. $\square$

**Failure if absent.** Without a faithful trace there is no normalization of states, no entropy, no relative entropy and no probability rule.

### R6. Nontrivial projections: a matrix block of size at least two

The algebra must contain a matrix block $M_n(\mathbb C)$ with $n\ge2$. Equivalently, $A$ has projections that do not commute with one another. In a block of size $n\ge2$ there are minimal (rank-one) projections, nontrivial effects $0<E<1$, nontrivial POVMs and pure states that are normalized minimal projections.

*Proof.* If a block is $M_n(\mathbb C)$ with $n\ge2$, the matrix units $E_{11}$ and $E_{12}$ satisfy $E_{11}E_{12}=E_{12}$ while $E_{12}E_{11}=0$, so the rank-one projections $E_{11}$ and $\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ do not commute. Conversely, if all blocks are $M_1(\mathbb C)$, then $A\cong\mathbb C^r$ is commutative, so every pair of projections commutes. The rank-one projections in a block $M_n(\mathbb C)$ are the minimal projections, and $E_{11}$ is a nontrivial effect strictly between $0$ and $1$; the corresponding POVM is nontrivial. $\square$

**Failure if absent.** If all blocks have size one, $A\cong\mathbb C^{r}$ is commutative: every projection is a coordinate projection and all projections commute. The theory is classical finite probability on $r$ outcomes, not the complex theory. The quaternion algebra $\mathbb H=M_1(\mathbb H)$ has only the idempotents $0$ and $1$; its information theory is trivial.

### R7. Noncommutativity

$A$ must be noncommutative; equivalently, at least one block has size $n\ge2$. Noncommutativity supplies noncommuting Hermitian elements, non-Boolean projection lattices, interference, entanglement of registers, the Holevo bound and discord, and the no-cloning and no-deleting obstructions.

*Proof.* By Wedderburn–Artin, $A$ is a direct sum of matrix blocks. It is commutative exactly when every block has size $1$, that is $A\cong\mathbb C^r$. If some block has size $n\ge2$, then $E_{11}$ and $E_{12}+E_{21}$ are Hermitian elements of that block with $[E_{11},E_{12}+E_{21}]=E_{12}-E_{21}\ne0$; the noncommuting elements lift to $A$ and give a non-Boolean projection lattice. $\square$

**Failure if absent.** A finite-dimensional commutative $\mathrm{C}^{*}$-algebra is $A\cong\mathbb C^{r}$; its sector is $\mathbb R^{r}$, and the theory is the classical finite-probability theory. There is no entanglement and no noncommuting measurement pair.

### R8. Complex scalars

The scalar field is $\mathbb C$, not $\mathbb R$ and not $\mathbb H$. Complex scalars supply the relative phases, the complex projective pure-state geometry and the Bloch sphere in the minimal case. They also supply the complex-linear channel theory and the tensor closure below.

**Failure if absent.** Over $\mathbb R$, the smallest real-type algebra with a nontrivial sector is $M_2(\mathbb R)$ with sector $\mathrm{Sym}_2(\mathbb R)$; pure states form a real projective space (a circle at $n=2$), the full state space is a disc at $n=2$, there is no complex phase in the same sense, and the effect lattice is smaller. Over $\mathbb H$, the quaternionic blocks $M_n(\mathbb H)$ give a quaternionic theory whose tensor composition is less clean. Both are legitimate variants, but neither is the complex theory.

### R9. Matrix amplifications and complete positivity

For every $k\ge1$ the matrix amplification $M_k(A)$ exists as a finite-dimensional $\mathrm{C}^{*}$-algebra (with blocks $M_{k n_i}(\mathbb C)$). A **channel** is a completely positive trace-preserving map $\mathcal E:A\to B$: its amplification $\operatorname{id}_{M_k(A)}\otimes\mathcal E$ is positive for all $k$. Equivalently $\mathcal E$ has a finite Kraus form
$$
\mathcal E(a)=\sum_\alpha K_\alpha aK_\alpha^{*},
\qquad
\sum_\alpha K_\alpha^{*}K_\alpha=1,
$$
and a Choi matrix whose rank is the Choi rank; the Stinespring dilation is the isometric dilation of $\mathcal E$. The general theory is in [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html) and [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html).

*Proof.* For $A=\bigoplus_iM_{n_i}(\mathbb C)$, the matrix amplification is obtained blockwise: $M_k(A)\cong\bigoplus_iM_k(M_{n_i}(\mathbb C))\cong\bigoplus_iM_{kn_i}(\mathbb C)$, and the involution is entrywise conjugate transpose on the outer matrix. A finite-dimensional positive map $\mathcal E$ is completely positive exactly when its Choi matrix is positive semidefinite; spectral decomposition of the Choi matrix produces vectors $K_\alpha$ such that $\mathcal E(a)=\sum_\alpha K_\alpha aK_\alpha^{*}$. Trace preservation is the identity $\tau(\mathcal E(a))=\tau(a)$, which in Kraus form is $\sum_\alpha K_\alpha^{*}K_\alpha=1$. The Stinespring construction is obtained by letting the $K_\alpha$ be the columns of an isometry into a direct sum of copies of the target space. $\square$

**Failure if absent.** Without matrix amplifications there is no definition of complete positivity and therefore no channel theory; positivity of the map on $A$ alone is not enough.

### R10. Tensor closure

The complex tensor product of two finite-dimensional $\mathrm{C}^{*}$-algebras is again a finite-dimensional $\mathrm{C}^{*}$-algebra:
$$
A\otimes_{\mathbb C}B\cong\bigoplus_{i,j}M_{n_i m_j}(\mathbb C),
\qquad
M_n(\mathbb C)\otimes_{\mathbb C}M_m(\mathbb C)\cong M_{nm}(\mathbb C).
$$
For the Hermitian slices of complex finite-dimensional $\mathrm{C}^{*}$-algebras,
$$
(A\otimes_{\mathbb C}B)^{+}=A^{+}\otimes_{\mathbb R}B^{+}
$$
as real vector spaces. In the real-type case the sign bookkeeping is different:
$$
(A\otimes_{\mathbb R}B)^{+}
=(A^{+}\otimes_{\mathbb R}B^{+})\oplus(A^{-}\otimes_{\mathbb R}B^{-}),
$$
because the involution of the real tensor product multiplies the two signs.

*Proof.* The tensor product of the matrix blocks is
$$
\left(\bigoplus_iM_{n_i}(\mathbb C)\right)\otimes_{\mathbb C}\left(\bigoplus_jM_{m_j}(\mathbb C)\right)
\cong\bigoplus_{i,j}M_{n_i}(\mathbb C)\otimes_{\mathbb C}M_{m_j}(\mathbb C)
\cong\bigoplus_{i,j}M_{n_im_j}(\mathbb C),
$$
using the standard isomorphism $M_n(\mathbb C)\otimes_{\mathbb C}M_m(\mathbb C)\cong M_{nm}(\mathbb C)$ in which matrix units multiply by the Kronecker rule. The involution is the tensor product of the two conjugate-transpose involutions. The Hermitian elements of the complex tensor product are spanned over $\mathbb R$ by the $a\otimes b$ with $a\in A^{+}$ and $b\in B^{+}$; this space has real dimension $\dim_{\mathbb C}A\dim_{\mathbb C}B=\dim_{\mathbb R}(A\otimes_{\mathbb C}B)^{+}$, so $(A\otimes_{\mathbb C}B)^{+}=A^{+}\otimes_{\mathbb R}B^{+}$.

In the real-type case the involution of a simple tensor multiplies signs: $(a\otimes b)^{*}=(\epsilon a)\otimes(\eta b)=\epsilon\eta(a\otimes b)$ for $a\in A^{\pm}$, $b\in B^{\pm}$; the fixed space is therefore the sum of the terms with $\epsilon\eta=1$, namely $A^{+}\otimes_{\mathbb R}B^{+}\oplus A^{-}\otimes_{\mathbb R}B^{-}$, and the two summands are independent by the sector decomposition. $\square$

**Failure if absent.** Without tensor closure there are no registers, no subsystems, no partial trace, no tensor powers and no asymptotic rates or capacities. The theory would stop at a single system. The register theory is [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html).

### A summary of the requirements

| requirement | what it supplies | failure if absent |
|---|---|---|
| R1 finite-dimensional unital complex $*$-algebra with positive involution | spectral theorem, trace, compactness, finite tensor powers | no algebraic carrier at all |
| R2 Hermitian decomposition | the sectors $A^{+}$ and $A^{-}$ | no informational sector |
| R3 positive cone and order unit | order, positivity, normalized states | no probabilities or order |
| R4 Euclidean Jordan and spectral resolution | projections, events, functional calculus, $\log$ | no pure states or entropy |
| R5 faithful positive trace | state normalization, $S$, $D$, probability rule | no entropy or relative entropy |
| R6 a matrix block $M_n(\mathbb C)$, $n\ge2$ | nontrivial projections, effects, POVMs | only classical finite probability |
| R7 noncommutativity | noncommuting observables, entanglement, discord, no-cloning | only a commutative classical theory |
| R8 complex scalars | phases, Bloch sphere, complex channel theory | weaker real-type or quaternionic theory |
| R9 matrix amplifications and complete positivity | channels, Kraus/Choi/Stinespring | no channel theory |
| R10 tensor closure | registers, tensor powers, asymptotics | a single-system theory only |

### The minimal data and the convenient ambient

The ten requirements are stated for a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra because that is the simplest class closed under matrix amplification and tensor product; not all of them need the full multiplicative algebra.

- **States, effects, POVMs and entropy** use only the Hermitian part $A^{+}$ with its order, order unit, Jordan product and spectral resolution. An **operator system** $S\subseteq M_n(\mathbb C)$ (a unital self-adjoint subspace, or abstractly a matrix-ordered $*$-vector space with order unit) with its matrix levels $M_k(S)$ already carries positive unital functionals (the states), effects $0\le E\le 1_S$, POVMs and, with a fixed trace and Jordan structure, the entropy.
- **Channels** use the matrix amplifications $M_k(A)$ and the condition that each amplification be positive. Complete positivity is a condition on the matrix order of the levels $M_k(S)$, not on multiplicativity of the algebra.

The finite-dimensional $\mathrm{C}^{*}$-algebra is the convenient ambient package: it supplies $A^{+}$ and every matrix level $M_k(A)$ in one object, it has the Wedderburn–Artin classification, and it is closed under the complex tensor product. The minimal data are the operator system with its matrix levels; the finite-dimensional $\mathrm{C}^{*}$-algebra is the ambient class in which all ten requirements are stated and classified. The division of labour matches the corpus: the positive-cone articles are phrased for an algebra with involution, while the channel articles use the matrix amplifications.

## Classification and Minimality

### The complex classification

By Wedderburn–Artin every finite-dimensional unital complex $\mathrm{C}^{*}$-algebra is
$$
A\cong\bigoplus_{i=1}^{r}M_{n_i}(\mathbb C),
\qquad
A^{+}\cong\bigoplus_{i=1}^{r}\mathrm{Herm}_{n_i}(\mathbb C).
$$
The quantum layer is present exactly when some $n_i\ge2$:

- If all $n_i=1$, then $A\cong\mathbb C^{r}$ is commutative, $A^{+}\cong\mathbb R^{r}$, and the theory is classical finite probability on $r$ outcomes. It is the algebraic shadow of the classical wing of Part V, not the complex theory.
- If some $n_i\ge2$, then $A$ contains noncommuting Hermitian elements, nontrivial projections, nontrivial POVMs, pure states with a projective geometry and entanglement. This is the complex theory.

The smallest noncommutative complex block is $M_2(\mathbb C)$. Its complex dimension is $4$, its real dimension is $8$, and its sector $\mathrm{Herm}_2(\mathbb C)$ has real dimension $4$. Among finite-dimensional unital complex $\mathrm{C}^{*}$-algebras with a block of size $n\ge2$, the complex dimension is at least $4$, with equality only at $M_2(\mathbb C)$; a single block of size $n=1$ gives $\mathbb C$, which is commutative and has sector $\mathbb R$ of real dimension $1$. Hence:

> **Minimal complex case.** Every finite-dimensional complex $\mathrm{C}^{*}$-algebra carrying the complex information theory has complex dimension at least $4$. The unique minimal case is $A=M_2(\mathbb C)$, the operator algebra of one qubit, with $A^{+}=\mathrm{Herm}_2(\mathbb C)$.

### The real-type and quaternionic variants

A finite-dimensional unital real $\mathrm{C}^{*}$-algebra has simple blocks $M_n(\mathbb R)$, $M_n(\mathbb C)$ (viewed as a real algebra) or $M_n(\mathbb H)$, with the transpose, conjugate-transpose or quaternionic conjugate-transpose involution.

- $M_1(\mathbb R)=\mathbb R$ has sector $\mathbb R$, dimension $1$, trivial.
- $M_1(\mathbb C)=\mathbb C$ viewed as a real algebra has, with conjugation, sector $\mathbb R$, dimension $1$, trivial.
- $M_1(\mathbb H)=\mathbb H$ with quaternion conjugation has sector $\mathbb R$, dimension $1$, trivial; $\mathbb H$ is a division algebra and its only idempotents are $0,1$.
- $M_2(\mathbb R)$ has sector $\mathrm{Sym}_2(\mathbb R)$, real dimension $3$, with nontrivial rank-one projections $vv^{\mathsf T}$ and a real quantum layer.
- $M_n(\mathbb H)$ has sector $\mathrm{Herm}_n(\mathbb H)$ of real dimension $n(2n-1)$, nontrivial for $n\ge2$; the smallest is $M_2(\mathbb H)$ of real dimension $16$.

Therefore:

> **Minimal real-type case.** Among the real-type algebras, the smallest one with a Hermitian sector of dimension greater than one is $M_2(\mathbb R)$ with the transpose (reversal) involution, the positive involution in the matrix model. Its sector $\mathrm{Sym}_2(\mathbb R)$ has real dimension $3$. With the symplectic involution the same algebra is the split-quaternion algebra and its sector is the scalar line.

Complexification of the quaternionic blocks gives
$$
M_n(\mathbb H)\otimes_{\mathbb R}\mathbb C\cong M_{2n}(\mathbb C);
$$
for $n=1$ this is $\mathbb H\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)$. Thus the quaternion algebra $\mathbb H$ is not itself the carrier of the complex theory, but its complexification is the minimal complex algebra. The passage
$$
\mathbb H^{+}\oplus i\mathbb H^{-}
=\mathbb R\oplus i\operatorname{Im}\mathbb H
\cong\mathrm{Herm}_2(\mathbb C)
$$
is the exact route: the scalar part of $\mathbb H$ gives the trace direction, the three imaginary units give the three Bloch-vector directions after multiplication by the central $i$, and the complexification produces $M_2(\mathbb C)$.

## Why the Minimal Case Is Not a Scalar Field

The scalar systems fail the requirements for structural reasons, not through a choice of conventions.

| system | structure | informational sector | verdict |
|---|---|---|---|
| $\mathbb N$ | semiring, no subtraction, no $\tfrac12$ | no involution decomposition | no |
| $\mathbb Q$ | field, only the identity automorphism | $A^{+}=\mathbb Q$, $A^{-}=0$ | no |
| $\mathbb R$ | field, identity involution | $A^{+}=\mathbb R$, $A^{-}=0$, dimension $1$ | no; trivial one-state sector |
| $\mathbb C$ | field, complex conjugation | $A^{+}=\mathbb R$, $A^{-}=i\mathbb R$, dimension $1$ | no; one-dimensional sector |
| $\mathbb H$ | division ring, quaternion conjugation | $A^{+}=\mathbb R$, $A^{-}=\operatorname{Im}\mathbb H$, dimension $1$ | no; trivial idempotents |
| $M_n(\mathbb R)$, $n\ge2$ | transpose | $\mathrm{Sym}_n(\mathbb R)$ | real-type theory, weaker |
| $M_n(\mathbb C)$, $n\ge2$ | conjugate transpose | $\mathrm{Herm}_n(\mathbb C)$ | full complex theory; smallest $n=2$ |
| $M_n(\mathbb H)$, $n\ge2$ | quaternionic conjugate transpose | $\mathrm{Herm}_n(\mathbb H)$ | quaternionic theory, weaker composition |
| $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ | conjugate transpose | $\mathrm{Herm}_2(\mathbb C)$ | minimal complex case; the qubit operator algebra |

Two further points complete the table:

- **$\mathbb Q$ at the matrix level.** $M_n(\mathbb Q)$ does not repair the failure: a symmetric rational matrix need not have rational eigenvalues, so the spectral theorem already fails at $n=2$; the positive cone is not closed in the required sense, and entropy values are not rational.
- **$\mathbb C$ does not by itself give a qubit.** On $\mathbb C$ with conjugation, the sector is $\mathbb R$ and there is only one state. The qubit requires two levels and relative phase, which appear only at $M_2(\mathbb C)$.

## The Operator Algebra and the State Space in the Minimal Case

For $A=M_n(\mathbb C)$:

- the **carrier module** is $\mathbb C^{n}$; it is the fundamental irreducible module, realized as the minimal left ideal $A E_{11}\cong\mathbb C^{n}$ for a rank-one matrix unit $E_{11}$;
- the **operator algebra** is $\operatorname{End}(\mathbb C^{n})=M_n(\mathbb C)$;
- the **informational sector** is $A^{+}=\mathrm{Herm}_n(\mathbb C)$;
- the **state space** is $\mathcal S(A)=\{\rho\in\mathrm{Herm}_n(\mathbb C):\rho\ge0,\ \operatorname{tr}\rho=1\}$, the convex set of density matrices; pure states are rank-one projections $|\psi\rangle\langle\psi|$; effects are $0\le E\le1$; channels are completely positive trace-preserving maps; gates are unitary elements of $M_n(\mathbb C)$ modulo global phase.

For $n=2$ this is the qubit: $\mathbb C^2$ is the Hilbert space of pure-state representatives (unit vectors modulo phase), $M_2(\mathbb C)$ is the full operator algebra, and the state space is the Bloch ball inside $\mathrm{Herm}_2(\mathbb C)$, with the Bloch sphere as its boundary. The algebra $M_2(\mathbb C)$ is **not** the state space; the Hilbert space $\mathbb C^2$ is **not** the operator algebra; the state space is the convex subset of $\mathrm{Herm}_2(\mathbb C)$ cut out by positivity and trace one. The biquaternion instance of these identifications is in [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html).

## Summary

A finite-dimensional algebraic structure bears the complex information theory of the finite-dimensional wing precisely when it is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ whose informational sector $A^{+}$ has a positive cone, an order unit, a real spectral resolution and a faithful positive trace, whose algebra is noncommutative and contains a matrix block $M_n(\mathbb C)$ with $n\ge2$, and whose matrix amplifications and complex tensor products remain in the same class. The minimal complex case is $A=M_2(\mathbb C)$ (complex dimension $4$, sector $\mathrm{Herm}_2(\mathbb C)$ of real dimension $4$), the operator algebra of one qubit; the biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$ is this minimal case. The minimal real-type algebra with a nontrivial sector is $M_2(\mathbb R)$ with sector $\mathrm{Sym}_2(\mathbb R)$ (real dimension $3$). The scalar systems $\mathbb N,\mathbb Q,\mathbb R,\mathbb C,\mathbb H$ do not carry the theory; the quaternion algebra becomes $M_2(\mathbb C)$ only after complexification.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A$ | finite-dimensional unital complex $\mathrm{C}^{*}$-algebra |
| $A^{+}$ | informational sector, the Hermitian elements |
| $A^{-}$ | anti-fixed sector |
| $C_+$ | positive cone $C_+=\{\sum_j a_j^{*}a_j\}$ |
| $\tau$ | faithful positive trace |
| $\rho$ | state: $\rho\in A^{+}$, $\rho\ge0$, $\tau(\rho)=1$ |
| $\mathcal S(A)$ | state space of $A$ |
| $S(\rho)$ | von Neumann entropy $-\tau(\rho\log\rho)$ |
| $D(\rho\|\sigma)$ | Umegaki relative entropy |
| $M_n(\mathbb C)$ | $n\times n$ complex matrices |
| $\mathrm{Herm}_n(\mathbb C)$ | Hermitian $n\times n$ complex matrices |
| $\mathrm{Sym}_n(\mathbb R)$ | real symmetric $n\times n$ matrices |

## Further Reading

- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). Definition of $A^{+}$, the decomposition, the cone, the order unit and the spectral resolution.
- [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html). States, purity and extremal points.
- [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). Effects, POVMs and Naimark dilation.
- [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html). Channels and complete positivity.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). Tensor closure and registers.
- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). Entropy, relative entropy and data processing.
- [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html). The parent lead and the two wings.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html). The lead of the finite-dimensional wing.
- [Classical Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html). The classical wing, for contrast.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The minimal complex instance at $\mathbb B\cong M_2(\mathbb C)$.
- [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html). The verification of the requirements at $\mathbb B$ and the proof that $M_2(\mathbb C)$ is the minimal complex case.
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The matrix-algebra instances.
- [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html) and [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The real algebras that complexify to the biquaternion algebra.
