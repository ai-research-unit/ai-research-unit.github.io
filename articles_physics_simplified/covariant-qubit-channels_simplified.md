# __Covariant Qubit Channels: The Mixture Family, Unitality and Choi Rank (simplified)__

----> <a href="../articles_physics/covariant-qubit-channels.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Covariance under conjugation by every unit rotor cuts the qubit channels down to the one-parameter mixture family $\mathcal E_{\imath}(\tilde Q)=(1-\digamma_{\mathrm{mix}})\tilde Q+\digamma_{\mathrm{mix}}\mathrm{Sc}(\tilde Q)e_t$, unitality gives that family its arrow of time, and the abandoning of multiplicativity is counted by the Choi rank, which for the mixture is $4$ for every $\digamma_{\mathrm{mix}}$ greater than $0$ up to $1$.

**Symbols:** $\tilde Q\in\mathbb{B}$ an algebra element with $\mathbb{B}\cong M_2(\mathbb{C})$, $\dim_\mathbb{C}\mathbb{B}=4$ and $\dim_\mathbb{R}\mathbb{B}=8$; $\mathbb{B}=\mathbb{B}_\Phi\oplus\mathbb{B}_\Psi$, each sector four real dimensions; $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state; $M$ a real $3\times3$ matrix and $\vec t\in\mathbb{R}^{3}$ the affine Bloch data; $\tilde\Upsilon_l$ Kraus operators; $\mathcal E$ a channel; $\digamma_{\mathrm{mix}}$ the mixture weight; $c=1-\digamma_{\mathrm{mix}}$; $r=\lvert\vec s_\Psi\rvert$ the Bloch radius; $N=\frac14(1-r^{2})$ the norm; $g$ a Kraus weight.

## The Load-Bearing Ideas

### 1. No channel is internal: simplicity is the reason

$\mathbb{B}$ is simple — its only two-sided ideals are $0$ and itself — so a nonzero algebra endomorphism is injective, and an injective endomorphism of a finite-dimensional algebra is an automorphism, hence inner and unitary conjugation; the chain is boxed as multiplicative $\Leftrightarrow$ Choi rank $1$ $\Leftrightarrow$ conjugation by a unit $\Leftrightarrow$ $N$ preserved. Verified on a random inner endomorphism $\mathcal E(\tilde Q)=\mathcal G\tilde Q\mathcal G^{-1}$ of unit determinant: multiplicativity to $5.0\times10^{-16}$, unitality to $2.6\times10^{-16}$. So a channel is exactly a map that has given up the product: irreversibility and non-multiplicativity are one statement, and it is not about size. A Lorentz boost is a congruence with a single factor preserving $N$, but it does not preserve $2\mathrm{Sc}$, so it is not a state map at all.

### 2. Covariance selects the mixture family

A channel acts affinely, $\vec s_\Psi\mapsto M\vec s_\Psi+\vec t$; requiring $\mathcal E(\tilde U\tilde Q\tilde U^{*})=\tilde U\mathcal E(\tilde Q)\tilde U^{*}$ for every unit rotor $\tilde U$ twirls the data, and averaging $RMR^{\mathsf T}$ over the rotation group gives $\frac13\operatorname{tr}(M)I$, so what survives is $\mathcal E_{\imath}(\tilde Q)=(1-\digamma_{\mathrm{mix}})\tilde Q+\digamma_{\mathrm{mix}}\mathrm{Sc}(\tilde Q)e_t$, i.e. $\vec s_\Psi\mapsto(1-\digamma_{\mathrm{mix}})\vec s_\Psi$ — the mixture with the centre at weight $\digamma_{\mathrm{mix}}$. It is covariant, trace-preserving and centre-fixing, and covariance holds to $3.3\times10^{-16}$ over three hundred random unitaries and states. Two conditions bound the affine data: trace preservation $\sum_l\tilde\Upsilon_l^{*}\tilde\Upsilon_l=e_t$ keeps a state a state, and unitality $\sum_l\tilde\Upsilon_l\tilde\Upsilon_l^{*}=e_t$ keeps the centre fixed; the second is not implied by the first — dephasing satisfies both, amplitude damping only the first.

### 3. Three boundaries, and the physical segment

With $c=1-\digamma_{\mathrm{mix}}$ the family is $\digamma_{\mathrm{map},c}(\tilde Ϛ)=c\tilde Ϛ+(1-c)\mathrm{Sc}(\tilde Ϛ)e_t$, whose Choi eigenvalues are $\frac{1+3c}{2}$ once and $\frac{1-c}{2}$ three times, and for a pure input the image's eigenvalues are $\frac12(1+c)$ and $\frac12(1-c)$.

| Condition | Range of $c$ | Range of $\digamma_{\mathrm{mix}}$ | What fails outside |
| --- | --- | --- | --- |
| complete positivity | $c\ge-\frac13$ | $\digamma_{\mathrm{mix}}\le\frac43$ | the Choi matrix has a negative eigenvalue |
| positivity, so states map to states | $-1\le c\le1$ | $0\le\digamma_{\mathrm{mix}}\le2$ | the image leaves the ball |
| a convex mixture of the state and the centre | $0\le c\le1$ | $0\le\digamma_{\mathrm{mix}}\le1$ | the map reflects the Bloch vector instead of shrinking it |

The physical segment is the last row, and it is forced rather than chosen: a mixture with weight in $[0,1]$ is the only reading under which $\digamma_{\mathrm{mix}}$ is a probability. None of the three is approximate; all follow from the two eigenvalue formulas. The semigroup law is inherited, $\mathcal E_{k_1}\circ\mathcal E_{k_2}=\mathcal E_{k_1+k_2-k_1k_2}$.

### 4. Unitality is the arrow of time

For a unital channel the Bloch radius cannot grow, so $r'=\lvert M\vec s_\Psi+\vec t\rvert\le r$ implies $N'\ge N$, purity non-increasing and entropy non-decreasing; verified over four hundred random unital channels, each an average of Haar conjugations, with the largest change in radius $r'-r=-1.8\times10^{-4}$ and never positive. The centre is the only state every unital channel fixes: fixed by each conjugation and hence by every average, to $1.6\times10^{-16}$ over two hundred draws. The sign of the escape is the physics: a non-unital channel can lower $N$, which is refrigeration rather than failure — damping with Kraus weight $g=0.447$ takes $r$ from $0.2000$ to $0.8400$ and $N$ from $0.240000$ to $0.073600$.

### 5. Unitality and the direction of the scale

The arrow of item 4 is bought with unitality, and the renormalization group does not pay that price: a shell step is a partial reduction followed by a unitary, hence trace preserving and **not** unital, because the reduction multiplies the identity by the discarded dimension. So the arrow does not point along the scale, and entropy is not monotone as the cutoff is lowered in either direction. What survives is relative entropy, by the data-processing inequality, which holds for every channel and costs only the naming of a reference state. The identification is worth recording because the corpus's vocabulary invites the wrong inference — toward the infrared is a forgetting, a forgetting loses information, so entropy should rise — every clause true and the inference failing at exactly one point, unitality.

### 6. The staircase of Choi ranks, and the two ceilings

The Choi rank is the minimal number of Kraus operators and, by Stinespring, the minimal environment dimension in a dilation.

| Channel | Choi rank | Minimal dilated algebra | Real dimension |
| --- | --- | --- | --- |
| unitary conjugation | $1$ | $\mathbb{B}\cong M_2(\mathbb{C})$ | $8$ |
| dephasing, damping | $2$ | $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ | $32$ |
| mixture, depolarising | $4$ | $M_2(\mathbb{C})\otimes M_4(\mathbb{C})\cong M_8(\mathbb{C})$ | $128$ |

The rank does not interpolate: at $\digamma_{\mathrm{mix}}=0$ the channel is the identity and the rank is $1$, while for every $\digamma_{\mathrm{mix}}$ greater than $0$ up to $1$ the rank is $4$. So the selected channel sits one rung above everything the corpus has dilated: $\mathbb{B}\otimes\mathbb{B}$ covers the rank-$\le2$ channels — dephasing and damping and the one-qubit environment they need. Two ceilings must be kept apart: the fixed ceiling, where a unital family's contraction stops at the centre, and the dimensional ceiling, the Stinespring staircase in which rank $k$ needs an environment of dimension $k$; a channel that stopped nowhere would have rank $1$ and be a rotation.

## What the Article Does Not Claim

The value of $\digamma_{\mathrm{mix}}$ is not derived, and neither is the identity of the bath: covariance, complete positivity and the mixture reading force the shape of the family, not which member a given physical situation realises, nor the temperature at which the bath sits. The classification of qubit channels is imported whole and not improved; the article adds which sub-family survives the algebraic requirements, and at what rank. Irreversibility is never internal — this is a theorem, since a completely positive multiplicative map is a $*$-homomorphism, hence inner, hence unitary conjugation, hence rank $1$.

## Five-Sentence Summary

1. Simplicity of $\mathbb{B}$ makes every multiplicative channel inner, so no channel with an environment lives inside the algebra.
2. Covariance under all unit rotors collapses the affine data to the mixture family with one weight.
3. Complete positivity, positivity and the mixture reading cut three different ranges of that weight, the last being the physical one.
4. Unitality gives the arrow: radius cannot grow, purity cannot rise, and only the centre is universally fixed — and the arrow does not point along the scale, because a Wilsonian step is a non-unital reduction and only relative entropy survives there.
5. Choi rank jumps from $1$ to $4$ and never interpolates, so the mixture needs a larger dilation than dephasing or damping.

## One-Sentence Version

Covariance leaves only the mixture family, unitality makes it contract, and its Choi rank of $4$ is the price the algebra pays for irreversibility.

## What This Simplification Omits

- The discussion of "admission" as a non-goal; the detailed twirl computation; the comparison of the two ceilings with the compact-sector article; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; simplicity and the verified identities; the covariance twirl and the family; the three-boundary table with all ranges; the arrow of time with all four verifications and the damping numbers; the scope of that arrow and the relative entropy that replaces it along the scale; the rank table with dimensions and the non-interpolation; the two ceilings; all disclaimers.
