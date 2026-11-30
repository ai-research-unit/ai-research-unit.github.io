# __The Holevo Bound and Accessible Information in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-holevo-bound-and-accessible-information-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Holevo quantity $\xi=S(\tilde Ϛ_\Psi^{\natural})-\sum_x p_xS(\tilde Ϛ_{\Psi,x})$ is the quantum mutual information between the source index and the quantum carrier, and no measurement can extract more classical information than it: $I_{\mathrm{acc}}\le\xi$.

**Symbols:** $\mathcal{E}=\{p_x,\tilde Ϛ_{\Psi,x}\}_{x\in\mathcal{X}}$ the ensemble with weights $p_x$ summing to $1$; $\tilde Ϛ_{\Psi,x}=\frac12(e_t+i\vec s_{\Psi,x})$ states with $\lvert\vec r_x\rvert\le1$; $\tilde Ϛ_\Psi^{\natural}=\sum_xp_x\tilde Ϛ_{\Psi,x}$ the average state with Bloch vector $\bar{\vec s_\Psi}=\sum_xp_x\vec r_x$; $\tilde{\mathcal E}_{\Psi,y}$ the POVM elements, Hermitian, non-negative, summing to $e_t$; $p(y|x)=2\mathrm{Sc}(\tilde Ϛ_{\Psi,x}\tilde{\mathcal E}_{\Psi,y})$ the Born-rule probabilities; $I(X:Y)$ the Shannon mutual information; $\xi$ the Holevo quantity; $\rho_{XQ}$ the classical-quantum state; $h(p)=-p\log p-(1-p)\log(1-p)$; $H(N)=h(\frac{1+\sqrt{1-4N}}{2})$; $c$ the overlap of two pure states; $r$ a Bloch radius.

## The Load-Bearing Ideas

### 1. Ensembles and measurements are both positive elements of $\mathbb{B}_\Psi$

The ensemble is a finite family with weights; the average state is the convex combination; a measurement is a POVM, a family of Hermitian elements $\tilde{\mathcal E}_{\Psi,y}\ge0$ summing to $e_t$; and the outcome probability is the Born rule $p(y|x)=2\mathrm{Sc}(\tilde Ϛ_{\Psi,x}\tilde{\mathcal E}_{\Psi,y})$. The accessible information is the mutual information maximised over all measurements, $I_{\mathrm{acc}}(\mathcal{E})=\max I(X:Y)$, the largest amount of classical information about the source any physical measurement can recover.

### 2. The Holevo quantity is non-negative, and for pure ensembles it is a norm function

$\xi=S(\tilde Ϛ_\Psi^{\natural})-\sum_xp_xS(\tilde Ϛ_{\Psi,x})\ge0$ by concavity of the entropy — the entropy of the average is at least the average of the entropies, so mixing cannot decrease information. For a pure-state ensemble each $S(\tilde Ϛ_{\Psi,x})=0$, so $\xi=S(\tilde Ϛ_\Psi^{\natural})=h(\frac{1+\lvert\bar{\vec s_\Psi}\rvert}{2})=H(\langle\tilde Ϛ_\Psi^{\natural}\rangle_{\natural})$, a function of the biquaternion norm of the average state alone.

### 3. The bound is data processing on a classical-quantum state

With a register $\{\lvert x\rangle\}$ and $\rho_{XQ}=\sum_xp_x\lvert x\rangle\langle x\rvert\otimes\tilde Ϛ_{\Psi,x}$, block diagonality gives $S(\rho_{XQ})=H(X)+\sum_xp_xS(\tilde Ϛ_{\Psi,x})$, $S(\rho_X)=H(X)$ and $S(\rho_Q)=S(\tilde Ϛ_\Psi^{\natural})$, hence $I(X:Q)=\xi$: the Holevo quantity is the mutual information before any measurement. A measurement is a channel onto the diagonal subalgebra, $\Xi(\tilde Ϛ_\Psi)=\sum_y2\mathrm{Sc}(\tilde M_{\mathrm{kraus},y}\tilde Ϛ_\Psi\tilde M_{\mathrm{kraus},y}^{*})\lvert y\rangle\langle y\rvert$; the data-processing inequality $I(X:Y)\le I(X:Q)$ then gives $I(X:Y)\le\xi$, and so $I_{\mathrm{acc}}\le\xi$ — the Holevo bound. Both steps are standard: Stinespring form for the first, the data-processing inequality for the second.

### 4. The bounds on the quantity itself

$0\le\xi\le\min\{H(X),\log2\}$: the register entropy is at most $\log\lvert\mathcal{X}\rvert$ and the qubit's quantum entropy at most $\log\dim_{\mathbb{C}}S=\log2$. The lower bound is attained when the average state is pure, so the ensemble is trivial; the upper bound $\log2$ is the qubit's one-bit ceiling, attained by two orthogonal pure states with equal weights, whose average is $\frac12e_t$ with norm $\frac14e_t$ and which a projective measurement reads noiselessly, $p(y|x)=\delta_{xy}$, so $I_{\mathrm{acc}}=\xi=\log2$. For mixed ensembles $\xi$ is strictly less than the entropy of the average, because the individual entropies are subtracted: for $\tilde Ϛ_{\Psi,\pm}=\frac12(e_t\pm ir\vec u_z)$ with equal weights the average is $\frac12e_t$, so $\xi=\log2-h(\frac{1+r}{2})$, which vanishes at $r=0$ and reaches $\log2$ at $r=1$.

### 5. Non-orthogonal states: the bound is not saturated

For two pure states with equal weights and overlap $c=\lvert\langle\tilde\Xi_0\lvert\tilde\Xi_1\rangle\rvert$, the average has Bloch vector of length $c$, its norm is $\frac14(1-c^{2})e_t$, and $\xi=h(\frac{1+c}{2})$, while the square-root measurement — which coincides in value with the Helstrom minimum-error measurement — gives $I_{\mathrm{acc}}=\log2-h(\frac{1-\sqrt{1-c^{2}}}{2})$. Computed in natural logarithms, with ceiling $\log2=0.693147$:

| $c$ | $\xi$ | $I_{\mathrm{acc}}$ |
| --- | --- | --- |
| $0.0$ | $0.693147$ | $0.693147$ |
| $0.3$ | $0.647447$ | $0.583538$ |
| $0.6$ | $0.500402$ | $0.368064$ |
| $0.9$ | $0.198515$ | $0.098263$ |

The gap is the price of non-orthogonality: as the states become more alike both the ceiling and the accessible information fall, and the fraction of the ceiling actually accessible shrinks; at $c=0$ the bound is met, and as $c\to1$ both go to zero.

## What the Article Does Not Claim

The Holevo bound itself, its proof through data processing, the accessible information of two pure states, and the optimality of the square-root measurement are standard quantum information theory, imported; the biquaternion form transcribes the bound and does not re-derive it from the algebra. The Shannon entropy is classical information theory. Nothing depends on the interpretive hypothesis that $\mathbb{B}_\Psi$ is a physical sector: the transcription is exact for the operator algebra of a qubit. What is algebraic, or made precise, is the location of the ingredients: ensemble and measurement are families of positive elements paired by the Born rule, the average state's entropy is a biquaternion-norm function, the measurement is a channel onto a commutative subalgebra, and the bound is monotonicity of the quantum mutual information. In that reading $\xi$ measures how much of the average state's mixedness is classical — attributable to ensemble weights rather than individual states.

## Five-Sentence Summary

1. Ensembles and POVMs are positive elements of $\mathbb{B}_\Psi$, and the outcome probability is the Born rule.
2. The Holevo quantity is non-negative and, for pure ensembles, is the entropy of the average state, a biquaternion-norm function.
3. It equals the quantum mutual information of the classical-quantum state, so the bound follows from data processing.
4. It lies between $0$ and $\min\{H(X),\log2\}$, with $\log2$ attained by two orthogonal pure states.
5. For non-orthogonal states the bound is not saturated, and the numeric gap is the price of the overlap.

## One-Sentence Version

The Holevo bound in biquaternionic form says accessible information is at most the Holevo quantity, which is the quantum mutual information of the ensemble's classical-quantum state and a biquaternion-norm function for pure ensembles.

## What This Simplification Omits

- The Kraus-rank details of the measurement channel; the relative-entropy form of data processing; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; ensembles, POVMs and accessible information; the Holevo quantity with concavity and the pure-ensemble form; the classical-quantum identity and data-processing proof; the bounds and both example families; the full four-row table; and the algebraic-versus-imported ledger.
