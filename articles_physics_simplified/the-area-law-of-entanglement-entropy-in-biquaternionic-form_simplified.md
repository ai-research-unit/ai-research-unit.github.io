# __The Area Law of Entanglement Entropy in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-area-law-of-entanglement-entropy-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The area law is a locality statement — entanglement in a local state lives on the boundary, at most $\log$ of the bond dimension per cut bond — and the biquaternion framework realises it discretely and exactly: for a chain of qubit modes $S_A\le\lvert\partial A\rvert\log2$, attained by a product of nearest-neighbour Bell pairs whose entropy is precisely the number of cut pairs times $\log2$, while the field-theoretic divergence $\kappa\lvert\partial A\rvert/\epsilon^{d-1}$ is imported and not derived.

**Symbols:** $A$ a region with boundary $\partial A$ and complement $\bar A$; $S_A$ its entanglement entropy; $\epsilon$ a short-distance cutoff; $\kappa$ a non-universal coefficient; $d$ the spatial dimension; $q$ a site Hilbert-space dimension; $D$ circuit depth; $\xi$ bond dimension; $\mathbb B^{\otimes N}\cong M_{2^{N}}(\mathbb C)$ the chain algebra; $\lvert\partial A\rvert$ the number of bonds between $A$ and its complement; $\rho_A=\operatorname{Tr}_{\bar A}\rho$; $Z_n$ replica moments; $c$ the number of cut dimers; $G_N$ Newton's constant; $\gamma_A$ the minimal surface homologous to $A$.

## The Load-Bearing Ideas

### 1. The statement, and the contrast with a random state

For the ground state of a gapped local Hamiltonian in $d$ dimensions, $S_A=\kappa\lvert\partial A\rvert/\epsilon^{d-1}+c_{d-1}\lvert\partial A\rvert/\epsilon^{d-2}+\cdots+\text{(universal terms)}$: the leading term is proportional to the boundary area, so the entropy is not proportional to the volume, the degrees of freedom inside $A$ are not independently entangled, and the entanglement is carried by the boundary. The contrast is sharp: a state drawn uniformly from the Hilbert space of $n_A$ qubits has $S_A\simeq\min(n_A,n_B)\log2$ with high probability — a volume law — while a gapped ground state has $S_A=O(\lvert\partial A\rvert)$. The cases are standard: gapped $d=1$ gives $S_A=O(1)$, constant in the interval length (Hastings); gapless $d=1$ gives $S_A=\frac{c}{3}\log\frac{L}{\epsilon}$ with central charge $c$, the logarithmic violation (Holzhey–Larsen–Wilczek, Calabrese–Cardy); gapped $d\ge2$ has the leading area term plus a universal constant whose monotonicity is the $F$-theorem in two dimensions; gapless $d\ge2$ remains boundary-proportional where known, with logarithmic factors at special points. The coefficient $\kappa$ is non-universal for the leading term and universal for the finite terms; in holography it is fixed by Ryu–Takayanagi, $S_A=\operatorname{Area}(\gamma_A)/(4G_N)$.

### 2. The bond-cutting bound, and matrix-product states

For a chain of $N$ sites of dimension $q$, a state built from a product state by a finite-depth circuit of nearest-neighbour gates has $S_A\le\lvert\partial A\rvert\cdot D\cdot\log q$, so in one dimension $S_A\le2D\log q$ independent of the interval's length; the bound is sharp and it is why gapped ground states obey the law, being well approximated by such constructions by the Lieb–Robinson bound. Equivalently, a chain state of bond dimension $\xi$ has $S_A\le2\log\xi$ for an interval, saturated when the transfer matrices are injective: a bond of dimension $\xi$ carries at most $\log\xi$ nats and an interval's two boundaries at most $2\log\xi$.

### 3. The discrete law in the biquaternion chain

For $N$ modes in $\mathbb B^{\otimes N}\cong M_{2^{N}}(\mathbb C)$, each site carrying a qubit and each bond at most $\log2$ of entanglement, the discrete area law is $S_A\le\lvert\partial A\rvert\log2$ with $\lvert\partial A\rvert$ the number of cut bonds; a state whose entropy grows with the number of sites is the discrete volume law. The dimer state — a product of nearest-neighbour Bell pairs, $\rho=\lvert\Xi^{+}\rangle\langle\Xi^{+}\rvert_{(1,2)}\otimes\lvert\Xi^{+}\rangle\langle\Xi^{+}\rvert_{(3,4)}$ with $\lvert\Xi^{+}\rangle=\frac{1}{\sqrt2}(\lvert00\rangle+\lvert11\rangle)$ — attains the bound: uncorrelated dimers contribute nothing if wholly inside or outside a region and their full $\log2$ if cut. The reduced states were computed by explicit partial trace of the $16\times16$ density matrix:

| Region $A$ | sites | $\lvert\partial A\rvert$ | $S_A$ | $\lvert\partial A\rvert\log2$ |
| --- | --- | --- | --- | --- |
| $\{1\}$ | $1$ | $1$ | $0.693147$ | $0.693147$ |
| $\{2\}$ | $1$ | $2$ | $0.693147$ | $1.386294$ |
| $\{1,2\}$ | $2$ | $0$ | $0$ | $0$ |
| $\{1,4\}$ | $2$ | $2$ | $1.386294$ | $1.386294$ |
| $\{2,3\}$ | $2$ | $2$ | $1.386294$ | $1.386294$ |
| $\{1,2,3\}$ | $3$ | $1$ | $0.693147$ | $0.693147$ |

The single site $\{1\}$ has $\log2$, the region $\{1,2\}$ has zero because it contains a whole dimer, and $\{1,2,3\}$ again has $\log2$ because it cuts only the second dimer: in every row the entropy is fixed by the number of cut bonds, not by the number of sites. A random state of the same four sites would have $S_A\simeq\min(\lvert A\rvert,4-\lvert A\rvert)\log2$ — for $A=\{1,2\}$ that is $2\log2$ where the dimer gives $0$ — and the gap between the two is what the area law asserts.

### 4. Why the boundary appears: the rank bound and the flat spectrum

If correlations across each bond are carried by a single two-state ancilla, the biquaternion one-particle module, then $\operatorname{rank}\rho_A\le2^{\lvert\partial A\rvert}$, and since entropy never exceeds the logarithm of the rank, $S_A\le\log\operatorname{rank}\rho_A\le\lvert\partial A\rvert\log2$ — the boundary enters and the volume does not because only boundary bonds enter the rank bound; with a module of dimension $\xi$ the same argument gives $S_A\le\lvert\partial A\rvert\log\xi$. At the level of moments, a region cutting $c$ dimers has $\rho_A=\bigotimes_{k=1}^{c}\frac12\mathrm I_2=2^{-c}\mathrm I_{2^{c}}$, so $Z_n=2^{c}\cdot2^{-cn}=2^{c(1-n)}$ and $S_n=\frac{1}{1-n}\log2^{c(1-n)}=c\log2$: every Rényi entropy equals the number of cuts times $\log2$, the entanglement spectrum is completely flat, and the law holds at all orders, not merely at $n\to1$, checked at $c=1$ and $c=2$ for $n=2,3,5$. Not claimed: the framework is finite-dimensional, with no ultraviolet divergence and no geometry, so it cannot reproduce the coefficient $\kappa$ or the $1/\epsilon^{d-1}$ divergence; the universal subleading constants, the logarithmic violation in gapless systems and the Ryu–Takayanagi formula are imported field theory, transcribed as the completion of the finite statement rather than derived.

## Five-Sentence Summary

1. The area law says the entanglement entropy of a gapped local ground state scales with boundary area, not volume, against a random state's volume law $\min(n_A,n_B)\log2$.
2. Locality gives the bond-cutting bound $S_A\le\lvert\partial A\rvert D\log q$, and bond dimension $\xi$ gives $S_A\le2\log\xi$ for an interval.
3. In a biquaternion chain of qubit modes the exact discrete law is $S_A\le\lvert\partial A\rvert\log2$.
4. The dimer state attains it, with entropies $0.693147$ or $1.386294$ set by the number of cut bonds and zero for a whole dimer.
5. The rank bound $\operatorname{rank}\rho_A\le2^{\lvert\partial A\rvert}$ explains why the boundary appears, and the field coefficient is imported, not derived.

## One-Sentence Version

The area law is realised exactly and discretely in a biquaternion chain as $S_A\le\lvert\partial A\rvert\log2$, saturated by a dimer state whose every Rényi entropy is the number of cut bonds times $\log2$, while the divergent field coefficient remains imported.

## What This Simplification Omits

- The introduction's three-part framing; the field-theoretic section in full; the volume-law suppression and the strong-subadditivity relation; the established-versus-interpretation section; the open-questions list; the notation table and further reading.

Kept: the claim; the symbol list; the statement with gapped/gapless cases and the coefficient; the locality bounds; the discrete law, the dimer table and the random-state contrast; the rank bound and flat Rényi spectrum; and the imported-coefficient caveat.
