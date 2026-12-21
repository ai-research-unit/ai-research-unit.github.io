# __The Bell Inequality for Continuous Variables in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-bell-inequality-for-continuous-variables-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For continuous variables there is no single Tsirelson bound: on the two-mode squeezed vacuum with displaced-parity observables the CHSH combination violates $\lvert S\rvert\le2$ for every $r>0$ and tends to $S_{\max}=8\cdot3^{-9/8}=2.3244947809\ldots$, well below $2\sqrt2$ — while the biquaternion framework supplies nothing native to this case, since its algebra has no continuous spectrum.

**Symbols:** $a_{\mathrm{fop}}$, $a_{\mathrm{fop}}^{\dagger}$ annihilation and creation operators with $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=1$; $x=(a_{\mathrm{fop}}+a_{\mathrm{fop}}^{\dagger})/\sqrt2$ and $p=-i(a_{\mathrm{fop}}-a_{\mathrm{fop}}^{\dagger})/\sqrt2$ the quadratures with $[x,p]=i$; $\alpha=(x+ip)/\sqrt2$ the complex displacement with $\lvert\alpha\rvert^{2}=(x^{2}+p^{2})/2$; $D(\alpha)=\exp(\alpha a_{\mathrm{fop}}^{\dagger}-\bar\alpha a_{\mathrm{fop}})$ the displacement operator; $\vec u=a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}$ the number operator; $\mathsf{P}(\alpha)=D(\alpha)(-1)^{\vec u}D(\alpha)^{\dagger}$ the displaced parity; $W$ the Wigner function; $r$ the squeezing parameter; $\bar n=\sinh^{2}r$ the mean occupation; $E(\alpha,\beta)$ the correlation; $S$ the CHSH combination; $d$ the optimisation step with $d^{2}=\ln3/8$.

## The Load-Bearing Ideas

### 1. Two inequalities, not one

The discrete CHSH combination $S=E(\vec u_a,\vec u_b)-E(\vec u_a,\vec u_{b_2})+E(\vec u_{a_2},\vec u_b)+E(\vec u_{a_2},\vec u_{b_2})$ satisfies $\lvert S\rvert\le2$ in every local hidden-variable model when the spectra lie in $\{\pm1\}$, and its quantum maximum over all states and all $\pm1$ observables is Tsirelson's $2\sqrt2$. For continuous variables two things change at once: the observables are no longer pinned to $\{\pm1\}$, so the combination needs a normalisation and the replacing inequality is a different one — Braunstein and Caves adapted the Bell form; and the number of outcomes matters, since a continuous outcome binned into $d$ values obeys a $d$-outcome inequality whose bounds depend on $d$. Also the achievable maximum depends on the state and on the available observable family. Hence: for continuous variables there is no single Tsirelson bound; the boundary depends on the measured observables, on the number of outcomes, and on the state.

### 2. The arena: quadratures, displaced parity, and the squeezed state

With the given normalisation the vacuum has $\langle x^{2}\rangle=\langle p^{2}\rangle=\frac12$, and a coherent state has $\langle x\rangle=\sqrt2\mathrm{Re}\,\alpha$, $\langle p\rangle=\sqrt2\mathrm{Im}\,\alpha$. The displaced parity $\mathsf{P}(\alpha)$ is Hermitian, $*$-unitary and has eigenvalues exactly $\pm1$ because $(-1)^{\vec u}$ does and $D(\alpha)$ is $*$-unitary; it is the standard continuous-variable pseudo-spin — a genuinely continuous family of observables with dichotomic outcomes — and its expectation is a fixed multiple of the Wigner function, $\langle\mathsf{P}(\alpha)\rangle=\pi W(\alpha)$, the factor being $\pi$ and not $\pi/2$. The two-mode squeezed vacuum is $\lvert r\rangle=\mathrm{sech}\,r\sum_{n=0}^{\infty}(\tanh r)^{n}\lvert n\rangle_1\lvert n\rangle_2$, with thermal reduction $p_n=\cosh^{-2}r(\tanh^{2}r)^{n}$ and mean occupation $\bar n=\sinh^{2}r$; the quiet combinations are the difference of positions and the sum of momenta, $\mathrm{Var}(x_1-x_2)=\mathrm{Var}(p_1+p_2)=\exp(-2r)$ while $\mathrm{Var}(x_1+x_2)=\mathrm{Var}(p_1-p_2)=\exp(2r)$ — the EPR structure, positions agreeing and momenta opposing.

### 3. The correlator, and the sign that must be checked

From $\langle\mathsf{P}(\alpha)\rangle=\pi W_1(\alpha)$ and $\langle\mathsf{P}(\alpha)\otimes\mathsf{P}(\beta)\rangle=\pi^{2}W(\alpha,\beta)$ one obtains $E(\alpha,\beta)=\exp(-2\cosh(2r)(\lvert\alpha\rvert^{2}+\lvert\beta\rvert^{2})+4\sinh(2r)\mathrm{Re}(\alpha\beta))$. The exponent is $\mathrm{Re}(\alpha\beta)$, not $\mathrm{Re}(\alpha\bar\beta)$; the two agree when the displacements are real and at $r=0$, so the case that first suggests the formula cannot distinguish them — the sign was checked, not remembered. Two independent evaluations: from the Wigner function, whose marginals reproduce $p_n=\mathrm{sech}^{2}r\tanh^{2n}r$ and whose two-mode function is a normalised Gaussian; and from an explicit truncated Fock computation of $\langle n_{\mathrm{fock}}\rvert D(\alpha)\lvert n\rangle$ matrix elements, agreeing exactly to machine precision — residuals at the level of $10^{-16}$ for moderate truncation, growing only to $10^{-6}$ where the truncation is stressed.

### 4. The violation: threshold zero, and the value of the maximum

Because the parities have spectrum $\{\pm1\}$, the discrete classical proof applies unchanged, so $\lvert S\rvert\le2$ is genuine and tight here — it is the classical bound that holds, while the quantum boundary moves. For fixed $r$ the four complex displacements were optimised numerically (multi-start search then local refinement):

| $r$ | $S_{\max}$ | excess over $2$ |
| --- | --- | --- |
| $0$ | $2.0000$ | $0$ |
| $0.02$ | $2.0015$ | $0.0015$ |
| $0.05$ | $2.0082$ | $0.0082$ |
| $0.10$ | $2.0276$ | $0.0276$ |
| $0.20$ | $2.0796$ | $0.0796$ |
| $0.30$ | $2.1335$ | $0.1335$ |
| $0.50$ | $2.2199$ | $0.2199$ |
| $1.00$ | $2.3075$ | $0.3075$ |
| $2.00$ | $2.3242$ | $0.3242$ |
| $r\to\infty$ | $2.3245$ | $0.3245$ |

The violation is real and its threshold is zero: at $r=0$ the state is the vacuum, a product state, and $S_{\max}=2$ exactly, while for every $r>0$ tested — down to $r=0.01$, excess $3.8\times10^{-4}$ — the maximum exceeds $2$. The maximum is not $2\sqrt2$: as $r\to\infty$ it rises toward $2.3245$, well below $2\sqrt2\approx2.8284$. In the ideal EPR limit the correlator becomes $E\to\exp(-\lvert\vec w-\vec z\rvert^{2})$ in rescaled real two-vectors, and along $\alpha_1=d$, $\alpha_2=-d$, $\beta_1=0$, $\beta_2=-2d$ with $d^{2}=\ln3/8$ one gets $S=3\exp(-d^{2})-\exp(-9d^{2})$, hence the exact value $S_{\mathrm{epr},\max}=8\cdot3^{-9/8}=2.3244947809\ldots$; the one-dimensional optimisation along that line is elementary and the full numerical search agrees with it and does not exceed it.

### 5. Three tiers, and what the framework does and does not supply

The bounds sit in tiers: classical CHSH $2$ (local, $\pm1$ parity outcomes); the state- and family-dependent quantum boundary for this state, rising from $2$ toward $8\cdot3^{-9/8}\approx2.3245$; Tsirelson $2\sqrt2\approx2.8284$ (any state, dichotomic observables); and the no-signaling algebraic bound $4$ (each $E\in[-1,1]$). The framework's discrete result transfers: the CHSH combination for two qubits is the Born pairing with $\mathcal S=(i\vec u_a)\otimes(i\vec u_b)-(i\vec u_a)\otimes(i\vec u_{b_2})+(i\vec u_{a_2})\otimes(i\vec u_b)+(i\vec u_{a_2})\otimes(i\vec u_{b_2})$, whose square is $\mathcal S^{2}=4(e_t\otimes e_t+(\vec u_a\times\vec u_{a_2})\otimes(\vec u_b\times\vec u_{b_2}))$, giving $2\sqrt2$ through the spectrum of its image in $M_4(\mathbb{C})$ — but that is the least informative tier. The gap is structural and has two faces: the algebra cannot hold the mode, since a quadrature has continuous spectrum and every element of $\mathbb{B}\cong M_2(\mathbb{C})$ has a finite spectrum of at most two values; and it cannot hold the state or the arena, since the squeezed vacuum lives on $\ell^{2}(\mathbb{N})^{\otimes2}$ and is not an element of $\mathbb{B}$. So the framework supplies no natural handle on the continuous-spectrum case: it can name the bound for dichotomic observables, it cannot represent the observables or the state.

## What the Article Does Not Claim

It does not claim $2\sqrt2$ is the continuous-variable boundary; that value survives only as the ceiling of the dichotomic class. It does not claim $2.3244947809\ldots$ is universal: it is the boundary of one observable family on one state, and different families give different boundaries. It does not claim the numerical search proves optimality beyond its scope; the ideal-EPR line is optimised exactly and the search over all four displacements agrees and does not exceed it. And it does not claim a biquaternionic derivation of the continuous-variable result; the framework's contribution is absent here, by the finite-spectrum obstruction.

## Five-Sentence Summary

1. The discrete CHSH bound $2$ and Tsirelson's $2\sqrt2$ do not carry over to continuous variables, where the boundary depends on observables, outcome number and state.
2. On the two-mode squeezed vacuum with displaced-parity observables the correlator is $E=\exp(-2\cosh2r(\lvert\alpha\rvert^{2}+\lvert\beta\rvert^{2})+4\sinh2r\,\mathrm{Re}(\alpha\beta))$, with $\mathrm{Re}(\alpha\beta)$ checked twice.
3. The violation has zero threshold and rises from $2.0000$ at $r=0$ toward $2.3245$.
4. In the ideal EPR limit the exact maximum is $8\cdot3^{-9/8}=2.3244947809\ldots$, far below $2\sqrt2\approx2.8284$.
5. The biquaternion framework gives only the dichotomic ceiling, because no element of $\mathbb{B}$ can carry a continuous spectrum.

## One-Sentence Version

For continuous variables the CHSH boundary is state- and observable-dependent, reaching $8\cdot3^{-9/8}=2.3244947809\ldots$ on the two-mode squeezed vacuum with displaced parity, a case the biquaternion algebra cannot natively represent.

## What This Simplification Omits

- The full parity–Wigner derivation of the single-mode factor $\pi$; the Fock-space truncation details; the requirements a genuinely biquaternionic continuous-variable problem would need; the notation table and further reading.

Kept: the claim; the symbol list; the two-inequality contrast; the arena, squeezed-state variances and Wigner functions; the correlator and both sign checks with their residuals; the classical bound, the full optimisation table, the zero threshold and the exact EPR maximum; the four tiers, the transferable discrete result and the two faces of the gap; all four disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the two analysers, and the projection read is the correlation.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
