# __Quantum Discord and Correlations Beyond Entanglement in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/quantum-discord-and-correlations-beyond-entanglement-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In $\mathbb{B}\otimes\mathbb{B}$ there are separable states with positive quantum discord — for the Bell-diagonal family, parametrised by the three plain-form readings $c_j=4\mathrm{S}(\tilde Ϛ_{\Psi,AB}\tilde H_{\Psi,j}^{*})$, the state with $(c_1,c_2,c_3)=(0.4,0.35,0.2)$ is separable since $\sum_j\lvert c_j\rvert=0.95\le1$ yet has $D(A\lvert B)=0.2308$ bits — so entanglement is one kind of quantum correlation and discord a broader one.

**Symbols:** $\tilde Ϛ_{\Psi,AB}$ a two-qubit state with $\tilde Ϛ_{\Psi,AB}\ge0$ and $4\mathrm{S}(\tilde Ϛ_{\Psi,AB})=1$; reductions $\tilde Ϛ_{\Psi,A}=2\mathrm{S}_B\tilde Ϛ_{\Psi,AB}$ and $\tilde Ϛ_{\Psi,B}=2\mathrm{S}_A\tilde Ϛ_{\Psi,AB}$ via $2\mathrm{S}_2(a\otimes b)=a2\mathrm{S}(b)$; $S$ the von Neumann entropy; $I(A:B)$ the quantum mutual information; $J(A\lvert B)$ the classical mutual information extractable by a measurement on $B$; $D(A\lvert B)$ the discord; $\tilde\Pi_{\mathrm{id},\epsilon}$ the Bell idempotents with probabilities $p_\epsilon$; $\tilde H_{\Psi,j}=-\vec e_j\otimes\vec e_j$; $c_j$ the three readings; $\vec u$ a measurement direction on $B$; $h_2$ the binary entropy in bits; $S_1=-\vec e_x\otimes\vec e_x$, $S_3=-\vec e_z\otimes\vec e_z$ the stabilizer pair.

## The Load-Bearing Ideas

### 1. Mutual information and discord

$I(A:B)=S(\tilde Ϛ_{\Psi,A})+S(\tilde Ϛ_{\Psi,B})-S(\tilde Ϛ_{\Psi,AB})\ge0$ by subadditivity, symmetric and monotone under local operations, measuring total correlation and vanishing exactly for product states; the classical part is $J(A\lvert B)=S(\tilde Ϛ_{\Psi,A})-S(\tilde Ϛ_{\Psi,A\mid\{\tilde\Pi_{\mathrm{id},k}\}})$, the entropy of the post-measurement state of $A$ after a projective measurement on $B$, and the discord is $D(A\lvert B)=I(A:B)-\max_{\vec u}J(A\lvert B)_{\vec u}$. With $p_+=4\mathrm{S}[(e_t\otimes\tilde\Pi_{\mathrm{id},++})\tilde Ϛ_{\Psi,AB}],\quad p_-=4\mathrm{S}[(e_t\otimes\tilde\Pi_{\mathrm{id},--})\tilde Ϛ_{\Psi,AB}]$ and $\tilde Ϛ_{\Psi,A\mid+}=2\mathrm{S}_B[(e_t\otimes\tilde\Pi_{\mathrm{id},++})\tilde Ϛ_{\Psi,AB}(e_t\otimes\tilde\Pi_{\mathrm{id},++})]/p_+,\quad \tilde Ϛ_{\Psi,A\mid-}=2\mathrm{S}_B[(e_t\otimes\tilde\Pi_{\mathrm{id},--})\tilde Ϛ_{\Psi,AB}(e_t\otimes\tilde\Pi_{\mathrm{id},--})]/p_-$, discord is non-negative by the data-processing inequality; it vanishes exactly when some measurement on $B$ extracts all the mutual information. It is generally asymmetric, because the measurement is on one side only, $D(A\lvert B)\ne D(B\lvert A)$.

### 2. The Bell-diagonal family is controlled by three numbers

The states $\tilde Ϛ_{\Psi,AB}=\sum_\epsilon p_\epsilon\tilde\Pi_{\mathrm{id},\epsilon}$ with $p_\epsilon\ge0$, $\sum_\epsilon p_\epsilon=1$, are exactly those with correlation structure fixed by $c_j=4\mathrm{S}(\tilde Ϛ_{\Psi,AB}\tilde H_{\Psi,j})$, equivalently $\tilde Ϛ_{\Psi,AB}=\frac14(e_t\otimes e_t+\sum_{j=1}^{3}c_j(i\vec e_j)\otimes(i\vec e_j))$, with $p_\epsilon=\frac14(1-\sum_jc_j\epsilon_j)$ and $c_j=-\langle\epsilon_j\rangle$. Both marginals are maximally mixed, $\tilde Ϛ_{\Psi,A}=\tilde Ϛ_{\Psi,B}=\frac12e_t$ with entropy $1$ bit, because the scalar part of every $i\vec e_{\imath}$ vanishes; the eigenvalues are $\frac14(1-\sum_jc_j\epsilon_j)$, so $S(\tilde Ϛ_{\Psi,AB})=-\sum_\epsilon\frac14(1-\sum_jc_j\epsilon_j)\log_2\frac14(1-\sum_jc_j\epsilon_j)$ and $I(A:B)=2-S(\tilde Ϛ_{\Psi,AB})$ — the two-qubit analogue of the single-qubit statement that entropy is a function of the biquaternion norm. Separability: the state is separable if and only if $\sum_j\lvert c_j\rvert\le1$.

### 3. Discord of the family in closed form

A measurement of the coordinate $i\vec e_j$ on $B$ has equal outcomes $\frac12$ and leaves $A$ in $\tilde Ϛ_{\Psi,A\mid\pm}=\frac12(e_t\pm c_ji\vec e_j)$, whose eigenvalues $\frac12(1\pm c_j)$ give conditional entropy $h_2(\frac{1+\lvert c_j\rvert}{2})$; minimizing over the three coordinates gives $J(A\lvert B)=1-\min_jh_2(\frac{1+\lvert c_j\rvert}{2})$ and $D(A\lvert B)=1-S(\tilde Ϛ_{\Psi,AB})+\min_jh_2(\frac{1+\lvert c_j\rvert}{2})$. That the minimum over all projective measurements is attained on a coordinate axis is standard (Luo) and is cited; the values were in addition checked against the explicit $4\times4$ state.

| $(c_1,c_2,c_3)$ | $\sum_j\lvert c_j\rvert$ | $S(\tilde Ϛ_{\Psi,AB})$ | $I(A:B)$ | $J(A\lvert B)$ | $D(A\lvert B)$ |
| --- | --- | --- | --- | --- | --- |
| $(0.3,\ 0,\ 0)$ | $0.30$ | $1.9341$ | $0.0659$ | $0.0659$ | $0.0000$ |
| $(0.5,\ 0.3,\ 0.1)$ | $0.90$ | $1.6689$ | $0.3311$ | $0.1887$ | $0.1424$ |
| $(0.4,\ 0.35,\ 0.2)$ | $0.95$ | $1.6504$ | $0.3496$ | $0.1187$ | $0.2308$ |
| $(0.6,\ 0.5,\ 0.4)$ | $1.50$ | $1.5823$ | $0.4177$ | $0.2781$ | $0.1397$ |

The first row is separable with exactly zero discord: it is a quantum–classical state, since $\frac14(I+c_1X\otimes X)$ with $X=\sigma_x$ is diagonal after a measurement of $X$ on $B$, so the measurement extracts the entire mutual information.

### 4. The separable example by hand

For $(c_1,c_2,c_3)=(0.4,0.35,0.2)$ the four eigenvalues are $\frac14(1-0.4\epsilon_1-0.35\epsilon_2-0.2\epsilon_3)=0.2875$, $0.3125$, $0.3875$, $0.0125$, summing to one, so $S(\tilde Ϛ_{\Psi,AB})=1.6504$ bits; the marginals give $S=1$ each and $I(A:B)=1+1-1.6504=0.3496$ bits. The conditional entropies are $h_2(0.7)=0.8813$, $h_2(0.675)=0.9097$, $h_2(0.6)=0.9710$, smallest at the largest coefficient $\lvert c_1\rvert=0.4$, giving $J(A\lvert B)=1-0.8813=0.1187$ and $D(A\lvert B)=0.3496-0.1187=0.2308$ bits. The state is separable because $0.4+0.35+0.2=0.95\le1$, yet the discord is positive; every figure was checked against the explicit $4\times4$ state.

### 5. What the framework adds

It writes the mutual information and the discord entirely in terms of the reduction over one factor, the plain form and entropies of elements of $\mathbb{B}_\Psi^{\otimes2}$; it identifies the Bell-diagonal family with the convex hull of the Bell idempotents and parametrises it by the three readings; it gives entropy and mutual information as functions of the triple; and it exhibits and verifies a separable state with positive discord. The physical meaning: a separable state can still be quantumly correlated, in that no measurement on one subsystem leaves the other in a state consistent with the correlations actually present.

## What the Article Does Not Claim

It does not compute the discord for general two-qubit states; the Bell-diagonal restriction is what makes the computation tractable and the pairing parametrisation exact. It does not prove Luo's result that the optimal measurement is along a coordinate axis; that is cited as standard. It does not resolve the interpretation of discord, nor claim discord is a resource in every operational sense. It does not extend the biquaternion-norm interpretation to two qubits generally: the biquaternion norm of a two-qubit state is not a single number, and only the Bell-diagonal family is controlled by three readings of the plain form. And it predicts nothing beyond standard quantum information theory; the discord values are the standard ones.

## Five-Sentence Summary

1. Discord is the mutual information minus what a measurement on one side can extract, non-negative and generally asymmetric.
2. The Bell-diagonal family is fixed by three readings $c_j$, with maximally mixed marginals and entropy a function of the triple.
3. Minimising the conditional entropy over coordinate measurements gives $J$ and $D$ in closed form.
4. For $(0.4,0.35,0.2)$ the state is separable by $\sum_j\lvert c_j\rvert=0.95\le1$ and yet has discord $0.2308$ bits.
5. So discord is a broader quantum correlation than entanglement, verified numerically in the algebra.

## One-Sentence Version

Bell-diagonal states show discord $0.2308$ bits on a state that is separable by the criterion $\sum_j\lvert c_j\rvert\le1$, so quantum correlation outruns entanglement.

## What This Simplification Omits

- The stabilizer derivation of the eigenvalues; the open questions on a two-qubit biquaternion norm and the tetrahedron geometry; the notation table and further reading.

Kept: the claim; the symbol list; mutual information and discord definitions with the post-measurement formulas; the family, its parametrisation, marginals, entropy and separability criterion; the closed-form discord; the four-state table with all values; the hand computation with every number; the framework's contributions; all five disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
