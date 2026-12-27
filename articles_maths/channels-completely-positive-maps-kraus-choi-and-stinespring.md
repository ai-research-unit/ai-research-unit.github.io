# __Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation__

## Introduction

Let $A,B$ be finite-dimensional unital complex $\mathrm{C}^{*}$-algebras with canonical positive traces $\tau_A,\tau_B$. A **channel** is a completely positive trace-preserving map $A\to B$. This article states the definition, the Kraus representation, the Choi matrix and its rank, the Stinespring dilation and the reversible–irreversible dichotomy. The completely positive maps and their positivity are [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html); the biquaternion instance is [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html).

## Definition and First Consequences

**Definition.** A linear map $\mathcal E:A\to B$ is **positive** if $\mathcal E(A^{+})\subset B^{+}$, and **completely positive** if for every $k\ge1$ the map
$$
\mathcal E\otimes\operatorname{id}_{M_k(\mathbb C)}:A\otimes M_k(\mathbb C)\to B\otimes M_k(\mathbb C)
$$
is positive. A channel is a completely positive map with
$$
\tau_B\circ\mathcal E=\tau_A.
$$

**Proposition.** A channel sends states to states.

*Proof.* If $\rho\in A^{+}$ and $\tau_A(\rho)=1$, then $\mathcal E(\rho)\ge0$ by positivity and $\tau_B(\mathcal E(\rho))=\tau_A(\rho)=1$.

**Definition.** A channel is **unital** if $\mathcal E(1_A)=1_B$, and **trace preserving** if $\tau_B\circ\mathcal E=\tau_A$. The two conditions are independent: a channel is trace preserving by definition, and it is unital exactly when its adjoint is trace preserving.

## Kraus Representation and the Choi Matrix

**Theorem (Kraus).** Let $A=M_n(\mathbb C)$, $B=M_m(\mathbb C)$ and let $\mathcal E:A\to B$ be completely positive. Then there are finitely many matrices $K_\alpha\in M_{m\times n}(\mathbb C)$ with
$$
\mathcal E(a)=\sum_{\alpha=1}^{r}K_\alpha aK_\alpha^{*}.
$$
The map is trace preserving if and only if $\sum_\alpha K_\alpha^{*}K_\alpha=1_n$; it is unital if and only if $\sum_\alpha K_\alpha K_\alpha^{*}=1_m$.

*Proof.* This is Choi's theorem; for a completely positive map the Choi matrix is positive and admits a decomposition in rank-one operators, whose factors give the $K_\alpha$. The trace conditions follow by expanding $\operatorname{tr}(\mathcal E(a))$.

**Definition.** Let $v_1,\dots,v_n$ be the standard basis vectors of $\mathbb C^n$. The **Choi matrix** of $\mathcal E:M_n(\mathbb C)\to M_m(\mathbb C)$ is
$$
J(\mathcal E)=(\mathcal E\otimes\operatorname{id}_{M_n})(ww^{*})\in M_n(\mathbb C)\otimes M_m(\mathbb C),
\qquad
w=\sum_{j=1}^{n}v_j\otimes v_j.
$$
The **Choi rank** is $\operatorname{rank}J(\mathcal E)$; it equals the minimal number of Kraus operators.

**Proposition (Choi rank is intrinsic).** $\operatorname{rank}J(\mathcal E)$ does not depend on the Kraus presentation and equals the minimal number of Kraus operators.

*Proof.* $J(\mathcal E)=\sum_\alpha \operatorname{vec}(K_\alpha)\operatorname{vec}(K_\alpha)^{*}$; the rank of the sum of the rank-one terms equals the dimension of the span of the $\operatorname{vec}(K_\alpha)$, which is the minimal Kraus length.

**Proposition (Stinespring dilation).** Let $A=M_n(\mathbb C)$, $B=M_m(\mathbb C)$ and let $\mathcal E$ be completely positive with Kraus length $r$. There are a Hilbert space $K=\mathbb C^{m}\otimes\mathbb C^{r}$, a unital $*$-homomorphism $\pi(a)=a\otimes1_r$ and an isometry $V:\mathbb C^{n}\to K$ such that
$$
\mathcal E(a)=V^{*}\pi(a)V.
$$
Equivalently, $\mathcal E(a)=V^{*}(a\otimes1_r)V$ under the identification $M_m(\mathbb C)\otimes M_r(\mathbb C)\cong M_{mr}(\mathbb C)$.

*Proof.* Let $e_1,\dots,e_n$ be the standard basis of $\mathbb C^n$ and $u_1,\dots,u_r$ those of $\mathbb C^r$, and put $Ve_j=\sum_\alpha K_\alpha e_j\otimes u_\alpha$. Then $V^{*}V=\sum_\alpha K_\alpha^{*}K_\alpha=1$ when the map is trace preserving, and $V^{*}(a\otimes1_r)V=\sum_\alpha K_\alpha a K_\alpha^{*}$.

For a general finite-dimensional $\mathrm{C}^{*}$-algebra the statement is blockwise; for a map between different blocks the dilation uses a representation of $A$ on a Hilbert space carrying the trace.

## The Reversible–Irreversible Dichotomy

**Theorem.** A channel $\mathcal E:A\to A$ is invertible by a channel if and only if it is a $*$-automorphism. For a simple matrix algebra $A=M_n(\mathbb C)$, this means
$$
\mathcal E(a)=UaU^{*}
$$
with $U$ unitary. For a direct sum, a $*$-automorphism is a permutation of isometric blocks composed with a unitary conjugation in each block.

*Proof.* If $\mathcal E$ is a $*$-automorphism then $\mathcal E^{-1}$ is a $*$-automorphism and hence a channel. Conversely, if $\mathcal E$ has a CPTP inverse, both $\mathcal E$ and its inverse preserve pure states and hence map rank-one projections bijectively onto rank-one projections; a linear map of a finite-dimensional $\mathrm{C}^{*}$-algebra that realises such a bijection is a $*$-automorphism (Choi's theorem on positive maps). The description of the automorphism on a direct sum follows from the uniqueness of the minimal ideals.

**Proposition (no inverse unless an automorphism).** If a channel on a simple matrix algebra has Kraus rank at least two, there is no channel $\mathcal F$ with $\mathcal F\circ\mathcal E=\mathcal E\circ\mathcal F=\operatorname{id}$.

*Proof.* A rank-one Kraus form $\mathcal E(a)=KaK^{*}$ with $K^{*}K=1$ in square dimension forces $K$ to be unitary, hence $\mathcal E$ is an automorphism.

**Proposition (monotonicity).** Every channel satisfies $D(\mathcal E\rho\|\mathcal E\sigma)\le D(\rho\|\sigma)$; a unital channel satisfies $S(\mathcal E\rho)\ge S(\rho)$.

*Proof.* This is the data-processing inequality, from [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html).

**Definition.** A convex combination of unitary conjugations is a **mixed-unitary** channel. Not every channel is mixed-unitary; the Choi rank is a measure of the non-unitary part of the map.

## Standard Examples

**Depolarizing.** On $A=M_n(\mathbb C)$ with its trace,
$$
\mathcal E_p(a)=p\,a+(1-p)\frac{\operatorname{tr}(a)}{n}\,1,\qquad 0\le p\le1,
$$
is a unital channel; its Choi rank is $1$ when $p\in\{0,1\}$ and $n^{2}$ for $0<p<1$ (the case $p=1$ is the identity channel).

**Pinching.** For a complete family of orthogonal projections $\{P_i\}$ with $\sum_iP_i=1$,
$$
\mathcal E(a)=\sum_iP_i a P_i
$$
is a unital channel with $\mathcal E^{2}=\mathcal E$; it is a conditional expectation onto the diagonal subalgebra.

**Reset.** For a fixed state $\sigma$ of $B$ and the trace $\tau$, the map
$$
\mathcal E(a)=\tau(a)\,\sigma
$$
is a channel (it is trace preserving and completely positive) with Kraus rank one and image the line spanned by $\sigma$.

**Conditional expectation.** A unital idempotent channel $\mathcal E:A\to A$ is a conditional expectation: its image is a $*$-subalgebra of $A$ and $\mathcal E$ fixes that subalgebra pointwise.

## Summary

A channel is a completely positive trace-preserving map between finite-dimensional $\mathrm{C}^{*}$-algebras. Every completely positive map on matrix algebras has a Kraus form $\mathcal E(a)=\sum_\alpha K_\alpha aK_\alpha^{*}$; the minimal length is the Choi rank, the rank of the Choi matrix. The Stinespring dilation realises the map as the compression of a $*$-homomorphism. A channel is invertible by a channel exactly when it is a unitary conjugation; otherwise it is irreversible. Depolarizing, pinching, reset and conditional expectations are the standard examples.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal E$ | channel, a CPTP map |
| $K_\alpha$ | Kraus operators |
| $r$ | Choi rank, minimal Kraus length |
| $J(\mathcal E)$ | Choi matrix |
| $V$ | Stinespring isometry |
| $\tau_A,\tau_B$ | canonical positive traces |

## Further Reading

- [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html). The completely positive maps.
- [Operator Algebras](operator-algebras.html). The operator-algebraic background.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html). The instance.
