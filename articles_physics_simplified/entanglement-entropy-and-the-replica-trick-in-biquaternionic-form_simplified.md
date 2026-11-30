# __Entanglement Entropy and the Replica Trick in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/entanglement-entropy-and-the-replica-trick-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the biquaternion framework the replica trick is exact rather than a trick: the replica moments are the explicit power sums $Z_n=2\operatorname{Sc}\rho_A^{n}=\sum_i\eta_i^{n}$ of the reduced state's eigenvalues, the entropy is their derivative $S_A=-\frac{d}{dn}\log Z_n\big|_{n=1}$, and the field-theoretic $n$-sheeted cover is replaced by the tensor power $\mathbb B^{\otimes n}$ with its cyclic shift, $Z_n=2^{n}\operatorname{Sc}[(\rho_{AB})^{\otimes n}\mathsf C_n]$.

**Symbols:** $\rho_{AB}$ a state of $\mathcal H_A\otimes\mathcal H_B$; $\rho_A=2\operatorname{Sc}_B\rho_{AB}$ the reduced state, with $\operatorname{Sc}_B(a\otimes b)=a\operatorname{Sc}(b)$; $\eta_i$ the eigenvalues of $\rho_A$; $S_A=-2\operatorname{Sc}(\rho_A\log\rho_A)$ the entanglement entropy; $Z_n=2\operatorname{Sc}\rho_A^{n}$ the replica moments; $S_n=\frac{1}{1-n}\log Z_n$ the Rényi entropies; $\mathsf C_n$ the cyclic shift $A_1\to A_2\to\cdots\to A_n\to A_1$ with the $B_i$ fixed; $\mathbb F_{AA_{\mathrm r}}$ the swap on two copies of $A$; $\vec r_A$ the Bloch vector of a single-mode reduced state, $r_A=\lvert\vec r_A\rvert$; $h(p)$ the binary entropy; $\theta$ the state parameter.

## The Load-Bearing Ideas

### 1. The definitions, and the entropy as the $n\to1$ limit

The reduced state is $\rho_A=2\operatorname{Sc}_B\rho_{AB}$ and the entanglement entropy is its von Neumann entropy, $S_A=-2\operatorname{Sc}(\rho_A\log\rho_A)$; it vanishes exactly when $\rho_{AB}$ is a product across the bipartition, is symmetric ($S_A=S_B$ for pure $\rho_{AB}$) and is basis-independent. The Rényi entropies are $S_n=\frac{1}{1-n}\log(2\operatorname{Sc}\rho_A^{n})=\frac{1}{1-n}\log Z_n$ with replica moments $Z_n=2\operatorname{Sc}\rho_A^{n}$; $Z_1=1$, $Z_2=2\operatorname{Sc}\rho_A^{2}$ is the purity with $1/Z_2$ the participation ratio, and the Rényi entropies are non-increasing in $n$, with $S_n\to\log\operatorname{rank}\rho_A$ as $n\to0$. Writing $Z_n=\sum_i\eta_i^{n}$, L'Hôpital gives $\lim_{n\to1}S_n=-\frac{dZ_n/dn|_{n=1}}{1}=-\sum_i\eta_i\log\eta_i=S_A$ using $\frac{dZ_n}{dn}|_{n=1}=\sum_i\eta_i\log\eta_i$, so $S_A=\lim_{n\to1}S_n=-\frac{d}{dn}\log Z_n|_{n=1}$, a derivation using only that the spectrum is finite and hence holding verbatim here.

### 2. The trick: an entire function in finite dimension, a geometry in the tensor power

In a field theory the reduced density matrix of a region does not exist but the moments do, as partition functions on an $n$-sheeted cover with $A$ as branch locus, and $S_n=\frac{1}{1-n}\log\frac{Z_n}{Z_1^{n}}$ removes the non-universal volume term. In finite dimension the continuation is immediate because $Z_n=\sum_i\eta_i^{n}$ is an entire function of $n$ for integer $n\ge1$; the single-mode eigenvalues are $\frac12(1\pm r_A)$, and the closed form $S_A=-\frac12\log\frac{1-r_A^{2}}{4}-r_A\operatorname{artanh}(r_A)$ is a second route to the same number. The replica structure of the tensor power: the $n$ replicas are the factors of $\mathbb B^{\otimes n}$, the shift is the cyclic permutation of the $A$ factors alone with the $B_i$ fixed, and $Z_n=2^{n}\operatorname{Sc}[(\rho_{AB})^{\otimes n}\mathsf C_n]$ — the sheets are the replicas, the branch locus is the $A$ factor, and the cyclic joining is the cyclic permutation. For $n=2$ the shift is the swap and $Z_2=2\operatorname{Sc}\rho_A^{2}=4\operatorname{Sc}[(\rho_{AB}\otimes\rho_{A_{\mathrm r}B_{\mathrm r}})\mathbb F_{AA_{\mathrm r}}]$, checked on the two-qubit state at $\theta=0.4$, where both sides equal $0.7427001194$, agreeing with $\cos^{4}\theta+\sin^{4}\theta$ to twelve digits.

### 3. Schmidt decomposition and the entanglement spectrum

Every pure bipartite state can be written $\lvert\tilde\Xi\rangle=\sum_i\sqrt{\eta_i}\lvert a_i\rangle\otimes\lvert b_i\rangle$ with orthonormal sets and $\eta_i\ge0$, $\sum_i\eta_i=1$, whereupon $\rho_A=\sum_i\eta_i\lvert a_i\rangle\langle a_i\rvert$ and $\rho_B=\sum_i\eta_i\lvert b_i\rangle\langle b_i\rvert$: the two reductions share a spectrum, hence $S_A=S_B$ and the same moments $Z_n$. The entanglement spectrum is $\{-\log\eta_i\}$, the spectrum of the reduced state's modular Hamiltonian; a product state has one coefficient equal to one and the rest zero.

### 4. A worked two-qubit example, with numbers

For $\lvert\tilde\Xi_\theta\rangle=\cos\theta\lvert00\rangle+\sin\theta\lvert11\rangle$, tracing out $B$ gives $\rho_A=\cos^{2}\theta\lvert0\rangle\langle0\rvert+\sin^{2}\theta\lvert1\rangle\langle1\rvert=\frac12(e_t+i\cos(2\theta)\vec e_z)$, a Bloch-ball state with $\vec r_A=\cos(2\theta)\vec u_z$, $r_A=\lvert\cos2\theta\rvert$ and $\eta_\pm=\cos^{2}\theta,\sin^{2}\theta$; the purity is $Z_2=\cos^{4}\theta+\sin^{4}\theta$ and the entropy is $S_A=h(\cos^{2}\theta)$. The closed form with $r_A=\lvert\cos2\theta\rvert$ equals the binary entropy as an identity, checked numerically: at $\theta=0.2$ both give $0.1662545197$, at $\theta=0.4$ both give $0.4255547593$, at $\theta=\pi/4$ both give $\log2=0.6931471806$. The moments are $Z_n=\cos^{2n}\theta+\sin^{2n}\theta$ and $S_n=\frac{1}{1-n}\log(\cos^{2n}\theta+\sin^{2n}\theta)$:

| $\theta$ | $Z_2$ | $S_1$ | $S_2$ | $S_3$ | $S_5$ | $S_\infty$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0.2$ | $0.9241767$ | $0.1662545$ | $0.0788520$ | $0.0603696$ | $0.0503369$ | $0.0402695$ |
| $0.4$ | $0.7427001$ | $0.4255548$ | $0.2974629$ | $0.2438393$ | $0.2055269$ | $0.1644580$ |
| $\pi/4$ | $0.5000000$ | $0.6931472$ | $0.6931472$ | $0.6931472$ | $0.6931472$ | $0.6931472$ |

The three regimes show: near the product state ($\theta=0.2$, $r_A=0.921$) the entropies are small and strongly ordered by $n$; at maximal entanglement ($\theta=\pi/4$, $r_A=0$) all Rényi entropies equal $\log2$, as they must for a maximally mixed reduction; $\theta=0.4$ interpolates. A second example, the W state reduced to two qubits, is $\rho_{AB}=\frac13\lvert00\rangle\langle00\rvert+\frac13(\lvert01\rangle+\lvert10\rangle)(\langle01\rvert+\langle10\rvert)$, rank two with eigenvalues $\frac23,\frac13,0,0$; hence $Z_n=(\frac23)^{n}+(\frac13)^{n}$, $Z_2=\frac59=0.555556$, $Z_3=\frac13=0.333333$, and $S_1=h(1/3)=0.636514$, $S_2=0.587787$, $S_3=0.549306$, $S_5=0.499138$, $S_\infty=-\log(2/3)=0.405465$. Not claimed: the definitions, ordering, limits and the field-theoretic cover are imported standard results; the framework supplies the exact finite-dimensional evaluation, and the interpretation of the cyclic shift as the replica geometry is an interpretation, the algebra doing no new physics.

## Five-Sentence Summary

1. Entanglement entropy is the von Neumann entropy of the reduced state, and the Rényi entropies are its one-parameter family with the entropy as the $n\to1$ limit.
2. The replica moments are explicit power sums of the reduced spectrum, so the continuation is immediate in finite dimension.
3. The replica geometry is the tensor power with its cyclic shift, $Z_n=2^{n}\operatorname{Sc}[(\rho_{AB})^{\otimes n}\mathsf C_n]$.
4. The Schmidt decomposition gives both reductions the same spectrum and hence the same entropy and moments.
5. The two-qubit example matches the closed form to twelve digits, with all Rényi entropies equal to $\log2=0.6931471806$ at maximal entanglement.

## One-Sentence Version

The replica trick in biquaternion form is the exact statement that $Z_n$ is a power sum and the entropy its logarithmic derivative at $n=1$, with the $n$-sheeted cover realised as the tensor power acted on by a cyclic shift.

## What This Simplification Omits

- The introduction's framing; the detailed field-theoretic cover; the general higher-$n$ shift statement; the established-versus-interpretation section in full; the open-questions list; the notation table and further reading.

Kept: the claim; the symbol list; the definitions and the L'Hôpital derivation; the finite-dimensional and tensor-power replicas with the swap check; the Schmidt decomposition and entanglement spectrum; and the worked examples with their tables.
