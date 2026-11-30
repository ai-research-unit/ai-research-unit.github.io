# __Strong Subadditivity in the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/strong-subadditivity-in-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Strong subadditivity, $S(\rho_{ABC})+S(\rho_B)\le S(\rho_{AB})+S(\rho_{BC})$, is inherited unchanged in the biquaternion framework — the tensor powers $\mathbb B^{\otimes n}$ are matrix algebras with density-matrix states — and the framework makes its structure explicit, since the deficit is exactly the relative entropy $S(\tilde\varpi_{\Psi,ABC}\|\tilde Q_{ABC})$ built from the closed-form biquaternion logarithms, while the one limitation is that $\mathbb B^{\otimes n}=M_{2^{n}}(\mathbb C)$ is not contained in $\mathbb B$.

**Symbols:** $\rho_{ABC}$ a density matrix on $\mathcal H_A\otimes\mathcal H_B\otimes\mathcal H_C$, with marginals $\rho_{AB}=\operatorname{Tr}_C\rho_{ABC}$, $\rho_{BC}=\operatorname{Tr}_A\rho_{ABC}$, $\rho_B=\operatorname{Tr}_{AC}\rho_{ABC}$; $S(\rho)=-\operatorname{Tr}(\rho\log\rho)$, with $\log$ taken to base two and $\log2=0.693147$; $S(A\lvert B)=S(\rho_{AB})-S(\rho_B)$ the conditional entropy; $\tilde Q_{\mathrm{AB}},\tilde Q_{\mathrm{BC}},\tilde Q_{\mathrm B}$ the lifts of the marginals to the tripartite algebra; $\tilde Q_{ABC}$ the marginal-built positive operator; $\operatorname{Sc}$ the scalar part; $h(p)$ the binary entropy; $\theta$ the Markov-state parameter; $\Lambda$ a completely positive trace-preserving map.

## The Load-Bearing Ideas

### 1. The inequality and its equivalent forms

With $S(\rho)=-\operatorname{Tr}(\rho\log\rho)$, strong subadditivity is $S(\rho_{ABC})+S(\rho_B)\le S(\rho_{AB})+S(\rho_{BC})$, equivalently $S(A\lvert BC)\le S(A\lvert B)$: the conditional entropy is non-increasing as more conditioning is added, the two forms differing by a sign. It is stronger than ordinary subadditivity, it implies the Araki–Lieb triangle inequality $\lvert S(\rho_A)-S(\rho_B)\rvert\le S(\rho_{AB})$ and concavity, and it is equivalent to data processing — the monotonicity of relative entropy under every completely positive trace-preserving map — so it is not merely an entropy inequality but the statement that no physical process can make two states more distinguishable. It is sharp: no stronger inequality holds for all tripartite states, and the equality case is completely characterized as the quantum Markov property.

### 2. The derivation from monotonicity, with the deficit as a relative entropy

Lift the marginals to the tripartite algebra, $\tilde Q_{\mathrm{AB}}=\rho_{AB}\otimes\mathrm I_C$, $\tilde Q_{\mathrm{BC}}=\mathrm I_A\otimes\rho_{BC}$, $\tilde Q_{\mathrm B}=\mathrm I_A\otimes\rho_B\otimes\mathrm I_C$, and set $\tilde Q_{ABC}=\exp(\log\tilde Q_{\mathrm{AB}}+\log\tilde Q_{\mathrm{BC}}-\log\tilde Q_{\mathrm B})$; the three do not commute in general, since the first two share $B$, so the exponent is not the logarithm of their product. Using only that the $AB$ marginal of $\rho_{ABC}$ is $\rho_{AB}$ and that $\log\tilde Q_{\mathrm{AB}}$ acts trivially on $C$, each term is a marginal identity, $8\operatorname{Sc}[\tilde\varpi_{\Psi,ABC}\log\tilde Q_{\mathrm{AB}}]=\operatorname{Tr}_{AB}[\rho_{AB}\log\rho_{AB}]=-S(\rho_{AB})$, and likewise for the others. Hence $S(\tilde\varpi_{\Psi,ABC}\|\tilde Q_{ABC})=8\operatorname{Sc}[\tilde\varpi_{\Psi,ABC}\log\tilde\varpi_{\Psi,ABC}]-8\operatorname{Sc}[\tilde\varpi_{\Psi,ABC}\log\tilde Q_{ABC}]=-S(\rho_{ABC})+S(\rho_{AB})+S(\rho_{BC})-S(\rho_B)$, which is the deficit itself, so its positivity is strong subadditivity and the third form is equivalent rather than an independent route. The cleanest proof uses products for both reference states: partial trace is completely positive and trace-preserving, so $S(\rho_{ABC}\|\rho_{AB}\otimes\rho_C)\ge S(\rho_{BC}\|\rho_B\otimes\rho_C)$, and evaluating each side by the same marginal identities gives a difference equal to the deficit. The operator $\tilde Q_{ABC}$ is subnormalized rather than normalized, $8\operatorname{Sc}\tilde Q_{ABC}\le1$, with equality whenever the three marginal-built operators commute.

### 3. Three states, and the numbers

All entropies are computed by partial trace and given to six decimals:

| State | $S(\rho_{ABC})$ | $S(\rho_B)$ | $S(\rho_{AB})$ | $S(\rho_{BC})$ | Deficit |
| --- | --- | --- | --- | --- | --- |
| GHZ | $0$ | $0.693147$ | $0.693147$ | $0.693147$ | $0.693147$ |
| W | $0$ | $0.636514$ | $0.636514$ | $0.636514$ | $0.636514$ |
| Markov | $h$ | $h$ | $h$ | $h$ | $0$ |

For GHZ, pure with maximally mixed single marginals of entropy $\log2=0.693147$ and classically correlated pair marginals $\frac12(\lvert00\rangle\langle00\rvert+\lvert11\rangle\langle11\rvert)$ of entropy $\log2$, the inequality reads $0.693147\le1.386294$, strict by one full bit: the state is not a Markov chain. For W, pure with $\rho_A=\operatorname{diag}(\frac23,\frac13)$, $S=0.636514$, and pair marginal $\rho_{AB}=\frac13\lvert00\rangle\langle00\rvert+\frac13(\lvert01\rangle+\lvert10\rangle)(\langle01\rvert+\langle10\rvert)$ with eigenvalues $\frac23,\frac13,0$, the deficit is $h(1/3)=0.636514$, smaller than GHZ's because the W marginals carry strictly less entropy. For the Markov state $\rho_{ABC}=\rho_{AB}\otimes\lvert0\rangle\langle0\rvert_C$ with $\rho_{AB}=\cos^{2}\theta\lvert00\rangle\langle00\rvert+\sin^{2}\theta\lvert11\rangle\langle11\rvert$, $S(\rho_{ABC})=S(\rho_{AB})=h(\cos^{2}\theta)$ and $S(\rho_{BC})=S(\rho_B)=h(\cos^{2}\theta)$, so both sides equal $2h(\cos^{2}\theta)$ and the inequality is tight for every $\theta$: at $\theta=0.3$ that is $0.592643$ and at $\theta=0.7$ it is $1.357265$, with zero deficit in both cases. All rows were recomputed from the partial traces.

### 4. Equality is the Markov condition

Strong subadditivity is saturated for $\rho_{ABC}$ exactly when $\mathcal H_B$ decomposes as $\mathcal H_B=\bigoplus_k\mathcal H_{b_{k,L}}\otimes\mathcal H_{b_{k,R}}$ with $\rho_{ABC}=\bigoplus_k p_k\rho_{A b_{k,L}}\otimes\rho_{b_{k,R}C}$, $p_k\ge0$, $\sum_kp_k=1$: $B$ is a "bridge" whose left part carries the correlation to $A$ and whose right part carries it to $C$, with no correlation between $A$ and $C$ conditional on $B$. The Markov example is the special case of trivial decomposition with $C$ attached as a record; the inequality measures the failure of the chain condition.

### 5. The framework's limit, and the field extension

The tensor power $\mathbb B^{\otimes n}$ is not contained in $\mathbb B$: it is $M_{2^{n}}(\mathbb C)$ — sixteen at $n=2$ — so strong subadditivity is inherited by the framework's many-qubit states because they are density matrices, not because the inequality is a statement about $\mathbb B$ itself. In field theory the inheritance is more delicate in a standard way: for a regulator the inequality holds exactly, lattice or otherwise regularized theories having finite-dimensional local Hilbert spaces, hence for every state including the vacuum, and it controls the monotonicity of entanglement entropy under renormalization; the continuum limit is the delicate part, not the algebra. Not claimed: the inequality is standard and unchanged, and no prediction distinguishing the framework from standard quantum information theory is derived here; the framework's contribution is the transcription, the closed-form route through its biquaternion logarithms, and the explicit diagnosis of the tensor-power limitation.

## Five-Sentence Summary

1. Strong subadditivity is the fundamental tripartite entropy inequality, equivalent to monotonicity of relative entropy under completely positive trace-preserving maps.
2. The biquaternion framework derives it from its own relative entropy, with the deficit exactly $S(\tilde\varpi_{\Psi,ABC}\|\tilde Q_{ABC})$.
3. GHZ has deficit $\log2=0.693147$, W has $h(1/3)=0.636514$, and a Markov state has zero for every parameter.
4. Equality is the Hayden–Jozsa–Petz–Winter Markov condition, with $B$ a bridge between $A$ and $C$.
5. The inequality is inherited because the tensor powers are matrix algebras with density-matrix states, the limitation being that $\mathbb B^{\otimes n}$ is not contained in $\mathbb B$.

## One-Sentence Version

Strong subadditivity holds in the biquaternion framework exactly as it holds for any density matrices, and the framework adds the identification of its deficit with a biquaternion relative entropy, a set of explicit numbers for GHZ, W and a Markov state, and the observation that its tensor-power arena is $M_{2^{n}}(\mathbb C)$ rather than $\mathbb B$.

## What This Simplification Omits

- The introduction's three-part framing; the equivalent forms' full proofs; the details of the partial trace and reduced states in the tensor power; the field-theory discussion beyond a mention; the open-questions list; the notation table and further reading.

Kept: the claim; the symbol list; the inequality and its equivalent forms; the monotonicity derivation with the deficit identity; the exact table and its three states; the Markov equality condition; and the tensor-power limitation.
