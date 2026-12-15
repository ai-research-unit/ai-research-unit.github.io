# __Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy__

## Introduction

A **channel** is the algebraic object that carries one biquaternion state to another while preserving positivity and trace. In the finite-dimensional algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ the structure theorem is complete: every channel has a Kraus representation, a Choi matrix of finite rank, and a Stinespring dilation. The rank of the Kraus representation separates the reversible channels from the non-unitary ones.

The state, entropy and relative-entropy conventions are those of *Biquaternion Information Theory: States, Entropy and Relative Entropy*. In particular $2\,\mathrm{Sc}$ is the matrix trace, the identity is $e_t$, and every pair of states is written in the Hermitian slice $\mathbb B_\Psi$.

## Definition and First Consequences

**Definition.** A **biquaternion channel** is a linear map
$$
\mathcal E:\mathbb B\longrightarrow\mathbb B
$$
such that

1. $\mathcal E$ maps $\mathbb B_\Psi$ into $\mathbb B_\Psi$, and extends complex-linearly to $\mathbb B$;
2. $\mathcal E$ is completely positive: for every $m\ge1$, $\mathcal E\otimes\mathrm{id}_{M_m(\mathbb C)}$ maps positive elements of $\mathbb B\otimes M_m(\mathbb C)$ to positive elements;
3. $\mathcal E$ is trace preserving:
$$
2\,\mathrm{Sc}\bigl(\mathcal E(\tilde Q)\bigr)=2\,\mathrm{Sc}(\tilde Q)
\qquad(\tilde Q\in\mathbb B).
$$

**Proposition.** A channel sends states to states. Moreover,
$$
\mathcal E(e_t)=e_t
$$
is the **unital** condition, and a channel need not be unital.

*Proof.* Positivity gives $\mathcal E(\tilde\rho)\ge0$, and trace preservation gives $2\mathrm{Sc}\,\mathcal E(\tilde\rho)=2\mathrm{Sc}\,\tilde\rho=1$.

## Kraus Representation and the Choi Matrix

**Theorem (Kraus).** Every channel $\mathcal E$ has a finite representation
$$
\mathcal E(\tilde Q)=\sum_{l=1}^{r}M_l\tilde QM_l^*,
\qquad
\sum_{l=1}^{r}M_l^*M_l=e_t,
$$
with $M_l\in\mathbb B$. The least number $r$ of nonzero terms is the **Kraus rank**. The representation is unique up to a unitary change of the list $\{M_l\}$.

*Proof sketch.* Define the Choi element in the operator space $\mathbb B\otimes_{\mathbb C}\mathbb B^{\mathrm{opp}}\cong\operatorname{End}_{\mathbb C}(\mathbb B)$,
$$
J(\mathcal E)=\sum_{a,b=0}^{1}\mathcal E(E_{ab})\otimes E_{ab}^{\mathrm{opp}}\in\mathbb B\otimes_{\mathbb C}\mathbb B^{\mathrm{opp}},
$$
where $E_{ab}$ is a matrix-unit basis in the declared matrix display of $\mathbb B\cong M_2(\mathbb C)$. Complete positivity is equivalent to $J(\mathcal E)\ge0$. A spectral resolution into mutually orthogonal rank-one Hermitian idempotents, $J(\mathcal E)=\sum_l\lambda_l\tilde P_l$, assembles the corresponding rank-one terms into the Kraus elements $M_l\in\mathbb B$. Trace preservation is the row-sum condition $\sum_l M_l^*M_l=e_t$. The converse is immediate because $\tilde Q\mapsto\sum_lM_l\tilde QM_l^*$ is a sum of conjugations and hence completely positive.

**Proposition (Choi rank).** The Kraus rank equals $\operatorname{rank}J(\mathcal E)$. Consequently it is an invariant of the map and does not depend on the Kraus presentation.

### Stinespring Dilation

**Theorem.** Let $\mathcal E$ be a channel with Kraus rank $r$. There is an isometry
$$
V:S\longrightarrow S\otimes\mathbb C^r
$$
such that
$$
\mathcal E(\tilde Q)=\operatorname{tr}_{\mathbb C^r}\bigl(V\tilde QV^*\bigr)
\qquad(\tilde Q\in\mathbb B).
$$
In operator-algebra form, $\mathcal E$ is the compression of the embedding $\tilde Q\mapsto V\tilde QV^*$ into $\mathbb B\otimes M_r(\mathbb C)\cong M_{2r}(\mathbb C)$. The environment dimension $r$ is minimal. A second biquaternion factor $\mathbb B\otimes\mathbb B$ corresponds to environment dimension $2$ and dilates only those channels whose Choi rank is at most two.

*Proof.* Let $(f_a)$ be a basis of the module $S$ and $(g_l)$ an orthonormal ancilla basis, and set $Vf_a=\sum_l M_lf_a\otimes g_l$. Then
$$
V^*V=\sum_{k,l}M_k^*M_l\,\langle g_k,g_l\rangle=\sum_lM_l^*M_l=e_t,
$$
so $V$ is an isometry. Tracing the environment gives $\sum_lM_l\tilde QM_l^*=\mathcal E(\tilde Q)$. Minimality follows from the equality of $r$ with $\operatorname{rank}J(\mathcal E)$.

## The Reversible–Irreversible Dichotomy

**Theorem.** The following are equivalent:

1. $\mathcal E$ has Kraus rank one;
2. $\mathcal E(\tilde Q)=U\tilde QU^*$ for a $*$-unitary $U\in\mathbb B$;
3. $\mathcal E$ is a $*$-automorphism of $\mathbb B$;
4. $\mathcal E$ preserves purity, spectrum and entropy for every state.

*Proof.* If the Kraus rank is one, $\mathcal E(\tilde Q)=M\tilde QM^*$ and trace preservation gives $M^*M=e_t$, hence $M$ is unitary. Conversely a conjugation by a unitary has Kraus rank one. In $\mathbb B\cong M_2(\mathbb C)$ every $*$-automorphism is inner, so (2) and (3) are equivalent. The spectral statement (4) follows from the unitary conjugation, and conversely a channel that preserves all spectra must preserve the pure boundary and hence be an isometry on states, forcing a unitary conjugation.

**Terminology.** A channel of Kraus rank one is **reversible** or **unitary**. A channel of Kraus rank at least two is **non-unitary**. It is important not to confuse non-unitarity with linear non-invertibility: the depolarizing channel with a small parameter is an invertible linear map on the finite-dimensional vector space $\mathbb B$, but its linear inverse is not positive and is not a channel. Reversibility means invertibility by another CPTP map, not merely by a linear map.

**Proposition (no inverse unless unitary).** If $\mathcal E$ has Kraus rank at least two, there is no channel $\mathcal F$ with $\mathcal F\circ\mathcal E=\mathcal E\circ\mathcal F=\mathrm{id}$.

*Proof.* A composition of channels has Kraus rank at most the product of the ranks, and the identity has rank one. If both $\mathcal E$ and its inverse were channels with ranks $r,s$ and $rs=1$, then $r=s=1$, so $\mathcal E$ is unitary.

**Proposition (entropy and purity).** A non-unitary channel need not decrease purity or increase entropy on every individual state; the robust monotone is the relative entropy of *Biquaternion Information Theory*, which is nonincreasing under every channel. If a channel is unital, the von Neumann entropy is nondecreasing on every state. For non-unital channels the entropy can move in either direction.

*Proof.* The relative-entropy statement is the data-processing theorem of the lead article. For unital channels, $S(\mathcal E(\tilde\rho))\ge S(\tilde\rho)$ follows from the data-processing inequality applied to $\tilde\rho$ and the maximally mixed state, since $S(\tilde\rho\|e_t/2)=\ln2-S(\tilde\rho)$. For non-unital channels the reset example below increases the entropy at one state and decreases it at another.

**Proposition (mixed-unitary channels).** A convex mixture of unitary channels is a channel, called **mixed-unitary**. Not every channel is of this form. In dimension two the general channel may have non-unitary extremal Kraus maps.

## Unital Maps, Non-Unital Maps and Conditional Expectations

A **conditional expectation** onto a subalgebra $N\subseteq\mathbb B$ is a channel $E_N$ satisfying
$$
E_N(\tilde Q)=\tilde Q\quad(\tilde Q\in N),\qquad E_N(e_t)=e_t,\qquad E_N(E_N(\tilde Q))=E_N(\tilde Q).
$$
It is unital and idempotent.

**Example (pinching).** Let $P\in\mathbb B_\Psi$ be a projection and $Q=e_t-P$. Then
$$
\Delta_P(\tilde Q)=P\tilde QP+Q\tilde QQ
$$
is the **pinching** onto $\{P,Q\}$. It is the conditional expectation onto the commutative algebra $\mathbb C P\oplus\mathbb C Q$, a channel of Kraus rank at most two, and it is unital. For a rank-one $P$ in the Peirce basis it is the dephasing channel in the direction of $P$.

**Example (reset channel).** Fix a rank-one Hermitian idempotent $P_0$. Put
$$
\mathcal R_{P_0}(\tilde Q)=P_0\,2\,\mathrm{Sc}(\tilde Q).
$$
Let $P_1$ be an orthogonal rank-one Hermitian idempotent and let $U_{01}\in P_0\mathbb B P_1$ be a corner unit with $U_{01}U_{01}^*=P_0$ and $U_{01}^*U_{01}=P_1$. The Kraus operators are
$$
M_0=P_0,\qquad M_1=U_{01},
$$
so $\mathcal R_{P_0}$ is a channel of rank two. It satisfies $\mathcal R_{P_0}(e_t)=P_0\ne e_t$ and is therefore **non-unital**. It sends every state to the pure state $P_0$, decreasing entropy to zero.

## Standard Examples and Their Choi Ranks

### Depolarizing Channel

For $0\le t\le1$ define
$$
\mathcal D_t(\tilde\rho)=t\,\tilde\rho+(1-t)\frac{e_t}{2}.
$$
In the oriented frame, put $H_0=e_t$ and $H_k=i\vec e_k$ for $k=1,2,3$; these four Hermitian elements are mutually orthogonal, $H_k^2=e_t$, and their $2$-by-$2$ matrix images are the corresponding orthogonal matrices. The channel has the Kraus form
$$
\mathcal D_t(\tilde Q)=\sum_{j=0}^{3}p_j H_j\tilde QH_j,
\qquad
p_0=\frac{1+3t}{4},\quad p_1=p_2=p_3=\frac{1-t}{4}.
$$
The identity follows by expanding $\tilde Q$ in this orthogonal frame and using $2\,\mathrm{Sc}(\tilde Q)$ for the trace-preserving normalisation.

**Choi computation.** In the declared matrix display, let $P_\Omega$ be the rank-one Hermitian idempotent corresponding to the normalised maximally correlated vector of the display, and let $I_4$ be the identity of the operator space. The unnormalised Choi element of $\mathcal D_t$ is
$$
J_0=2t\,P_\Omega+\frac{1-t}{2}I_{4}.
$$
On the one-dimensional range of $P_\Omega$ its eigenvalue is $2t+(1-t)/2=(1+3t)/2$, and on the three-dimensional orthogonal complement the eigenvalue is $(1-t)/2$. Thus the eigenvalues of $J_0$ are
$$
\lambda_{\mathrm{even}}=\frac{1+3t}{2}\quad\text{(once)},\qquad
\lambda_{\mathrm{odd}}=\frac{1-t}{2}\quad\text{(three times)}.
$$
For $t=1$ the rank is one and $\mathcal D_1=\mathrm{id}$ is unitary. For $0\le t<1$ all four eigenvalues are positive, so the Kraus rank is four. At $t=1/2$ the eigenvalues are $5/4$ and $1/4$ (three times), all positive.

### Dephasing or Pinching Channel

Let $\widetilde\Pi_{\mathrm{id},+},\widetilde\Pi_{\mathrm{id},-}$ be the two orthogonal rank-one Hermitian idempotents of a Peirce basis and put
$$
\Delta(\tilde Q)=\widetilde\Pi_{\mathrm{id},+}\tilde Q\widetilde\Pi_{\mathrm{id},+} +\widetilde\Pi_{\mathrm{id},-}\tilde Q\widetilde\Pi_{\mathrm{id},-}.
$$
Its Kraus operators are $\widetilde\Pi_{\mathrm{id},+},\widetilde\Pi_{\mathrm{id},-}$, so its Kraus rank is two. It is unital and idempotent, and it is a conditional expectation. In Bloch coordinates it maps
$$
\frac12(e_t+i\vec r\cdot\mathbf e)\longmapsto
\frac12\bigl(e_t+i(\vec r\cdot\vec n)\,\vec n\cdot\mathbf e\bigr),
$$
where $\vec n$ is the direction of the Peirce basis: the transverse components are erased.

### Reset Channel

For $P_0$ as above, $\mathcal R_{P_0}$ has Kraus rank two and Choi eigenvalues $1$ and $1$ (its Kraus operators are two corner matrix units in a declared Peirce basis). It is non-unital and sends every state to $P_0$.

## Capacity: What the Channel Gives and What It Does Not

The **classical capacity** of a channel is the supremum of achievable classical transmission rates; the **Holevo quantity** is the upper bound for ensembles of states in the Hermitian slice; the **quantum capacity** concerns transmission of those states. These are three different quantities. This article uses the channel only to define the object and to state the entropy monotonicity. Precise coding asymptotics for the binary Peirce alphabet are in *Biquaternion Codes: Rate, Capacity and the Asymptotic Picture*, and the Holevo bound is in *Biquaternion Accessible Information: The Holevo Bound and Discord*. No general quantum capacity theorem is asserted here.

## Worked Summary

| channel | Kraus rank | unital? | Choi eigenvalues (unnormalised) |
| --- | ---: | --- | --- |
| unitary $U \tilde Q U^*$ | $1$ | yes | one eigenvalue $2$ |
| depolarizing $\mathcal D_t$, $0\le t<1$ | $4$ | yes | $(1+3t)/2$, $(1-t)/2$ three times |
| pinching $\Delta$ | $2$ | yes | $1,1,0,0$ |
| reset $\mathcal R_P$ | $2$ | no | $1,1,0,0$ |

All ranks follow from $\operatorname{rank}J(\mathcal E)$, and the trace-preservation identity $\sum_lM_l^*M_l=e_t$ is checked directly in each case.

## Further Reading

- [Biquaternion Information Theory: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). States, entropy and the data-processing inequality.
- [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html). The general CP-map theory behind Kraus and Choi.
- [The Conditional Expectation Operator](the-conditional-expectation-operator.html). Unital idempotent maps.
- [The Biquaternion Algebra as a JB-Algebra](the-biquaternion-algebra-as-a-jb-algebra.html). Positive cone and spectral normal form.
- [Quantum Channels and the Reversible/Irreversible Dichotomy](../articles_physics/quantum-channels-and-the-reversible-irreversible-dichotomy.html). The physical adaptation of the channel dichotomy.
- [Covariant Qubit Channels: The Mixture Family, Unitality and Choi Rank](../articles_physics/covariant-qubit-channels.html). The covariant family, its admissible segment and its Choi rank.
- [Decoherence as Idempotent Projection](../articles_physics/decoherence-as-idempotent-projection.html). Dephasing, loss of state idempotency and the partial-strength boundary.
