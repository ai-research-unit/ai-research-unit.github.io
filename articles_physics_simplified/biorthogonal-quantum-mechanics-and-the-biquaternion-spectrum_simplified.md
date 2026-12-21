# __Biorthogonal Quantum Mechanics and the Biquaternion Spectrum (simplified)__

----> <a href="../articles_physics/biorthogonal-quantum-mechanics-and-the-biquaternion-spectrum.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For $B\ne0$ a biquaternion has distinct eigenvalues $\eta_\pm=Q_t\pm iB$ and a spectral decomposition whose idempotents need not be Hermitian — so the right and left eigenvectors form two dual bases rather than one orthonormal basis, the Petermann factor $\kappa=2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}^{*}\tilde\Pi_{\mathrm{id},++}),\quad \kappa=2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}^{*}\tilde\Pi_{\mathrm{id},--})$ measures the failure and equals one exactly for a normal element, and the Born rule is the orthogonal case of a biorthogonal probability rule.

**Symbols:** $A=\mathsf M_2(\tilde Q)$ the $2\times2$ matrix model of $\tilde Q=Q_te_t+\vec Q$; $B$ with $B^{2}=(\vec Q,\vec Q)$ and eigenvalues $\eta_\pm=Q_t\pm iB$; $r_\pm$ right and $\ell_\pm$ left eigenvectors with $\ell_\pm^{\dagger}r_\pm=1$, $\ell_+^{\dagger}r_-=0$; $P_\pm=r_\pm\ell_\pm^{\dagger}$ the spectral (Riesz) projectors; $\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+\vec Z),\quad \tilde\Pi_{\mathrm{id},--}=\frac12(e_t-\vec Z)$ the biquaternion idempotents with $\vec Z=-i\vec Q/B$; $\kappa$ the Petermann factor; $\rho=\vec Q/B$; $\lVert\rho\rVert^{2}=\sum_{\imath}\lvert\rho_{\imath}\rvert^{2}$; $\lVert\vec Q\rVert^{2}=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$; $\digamma_{\mathrm{ifm}}=\ell_+\ell_+^{\dagger}+\ell_-\ell_-^{\dagger}$ the metric; $c_\pm=\ell_\pm^{\dagger}\tilde\Xi$ the expansion coefficients; $p_\pm$ the weights.

## The Load-Bearing Ideas

### 1. Two eigenbases, dual and not orthonormal

The spectral projectors are $P_\pm=r_\pm\ell_\pm^{\dagger}$ with $P_\pm^{2}=P_\pm$, $P_+P_-=0$, $P_++P_-=I_2$ and $A=\eta_+P_++\eta_-P_-$, and they are exactly the matrix images of the biquaternion eigenprojections, $P_+=\mathsf M_2(\tilde\Pi_{\mathrm{id},++}),\quad P_-=\mathsf M_2(\tilde\Pi_{\mathrm{id},--})$. The biquaternion relations $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ are the same statement as biorthogonality and completeness. The dual family is $P_\pm^{\dagger}$, i.e. $\tilde\Pi_{\mathrm{id},++}^{*},\quad \tilde\Pi_{\mathrm{id},--}^{*}$: when $P_\pm=P_\pm^{\dagger}$ the dual family is the family itself and the two bases coincide, and when it is not, the dual is a second, different family.

### 2. Orthogonal as idempotents, non-orthogonal in Hilbert space

The eigendirections are orthogonal as idempotents, $P_+P_-=0$, but not in the Hilbert space: $\operatorname{tr}(P_+^{\dagger}P_-)\ne0$ in general, which in the algebra is $2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}^{*}\tilde\Pi_{\mathrm{id},--})$, vanishing exactly when the idempotents are Hermitian, i.e. when $\tilde Q$ is normal. The size of the failure is the shared Petermann factor $\kappa=\operatorname{tr}(P_+^{\dagger}P_+)=2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}^{*}\tilde\Pi_{\mathrm{id},++}),\quad \kappa=\operatorname{tr}(P_-^{\dagger}P_-)=2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}^{*}\tilde\Pi_{\mathrm{id},--})$, which for a rank-one projector $P=r\ell^{\dagger}/(\ell^{\dagger}r)$ is $\kappa=(r^{\dagger}r)(\ell^{\dagger}\ell)/\lvert\ell^{\dagger}r\rvert^{2}\ge1$ by Cauchy–Schwarz, with equality exactly when $r$ and $\ell$ are proportional.

| Quantity | Normal element | Non-normal element |
| --- | --- | --- |
| eigenbases | $r_\pm\propto\ell_\pm$ | two distinct dual bases |
| projectors | $P_\pm=P_\pm^{\dagger}$ | $P_\pm\ne P_\pm^{\dagger}$ |
| cross inner product $\operatorname{tr}(P_+^{\dagger}P_-)$ | $0$ | nonzero in general |
| Petermann factor $\kappa$ | $1$ | $>1$ |
| spectral theorem | orthogonal | biorthogonal |
| Born rule | available | replaced by the biorthogonal rule |

### 3. The Petermann factor is the norm deficit

With $\rho=\vec Q/B$, $\kappa_+=\kappa_-=\frac{1+\lVert\rho\rVert^{2}}{2}=1+\frac{\lVert\rho\rVert^{2}-1}{2}$, so the excess factor is half the norm deficit $\lVert\rho\rVert^{2}-1$ of the flow. In coordinates, $\kappa=(\lVert\vec Q\rVert^{2}+\lvert B^{2}\rvert)/(2\lvert B^{2}\rvert)$ and $\kappa-1=(\lVert\vec Q\rVert^{2}-\lvert B^{2}\rvert)/(2\lvert B^{2}\rvert)$, so $\kappa\ge1$ is the triangle inequality $\lvert\sum_{\imath} Q_{\imath}^{2}\rvert\le\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$, with equality exactly when the $Q_{\imath}^{2}$ share one argument. The cross term is the same number, $2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}^{*}\tilde\Pi_{\mathrm{id},--})=\frac12(1-\lVert\rho\rVert^{2})=1-\kappa$, so the Gram form in the pairing $\langle X,Y\rangle=2\mathrm{Sc}(X^{*}Y)$ has $\kappa$ on the diagonal and $1-\kappa$ off it. Near the cone, with $\lVert\vec Q\rVert^{2}$ fixed and $\lvert B^{2}\rvert\to0$, $\kappa\sim\lVert\vec Q\rVert^{2}/(2\lvert B^{2}\rvert)$: the divergence is at the rate $1/\lvert B^{2}\rvert$, not merely "divergent".

### 4. The biorthogonal probability rule, and its price

Expanding $\tilde\Xi=c_+r_++c_-r_-$ with $c_\pm=\ell_\pm^{\dagger}\tilde\Xi$, the coefficient is the left pairing, not the orthogonal projection; the norm is taken with $\digamma_{\mathrm{ifm}}=\ell_+\ell_+^{\dagger}+\ell_-\ell_-^{\dagger}$, giving $\langle\tilde\Xi,\digamma_{\mathrm{ifm}}\tilde\Xi\rangle=\lvert c_+\rvert^{2}+\lvert c_-\rvert^{2}$, and the boxed weights are $p_\pm=\lvert c_\pm\rvert^{2}/(\lvert c_+\rvert^{2}+\lvert c_-\rvert^{2})=\lvert\ell_\pm^{\dagger}\tilde\Xi\rvert^{2}/\langle\tilde\Xi,\digamma_{\mathrm{ifm}}\tilde\Xi\rangle$, positive and summing to one for every $\tilde\Xi$. The price: $\digamma_{\mathrm{ifm}}$ depends on the element, because the left eigenvectors do, so two observables define two different inner products on the same space and a state has no element-independent norm. The density matrix is the contrast class: a Hermitian, positive, trace-one state is normal, its eigenprojections are Hermitian, $\digamma_{\mathrm{ifm}}=I$, and $p_+=\operatorname{tr}(\rho_{\mathrm{st}}P_+)=2\mathrm{Sc}(\tilde Ϛ_\Psi\tilde\Pi_{\mathrm{id},++}),\quad p_-=\operatorname{tr}(\rho_{\mathrm{st}}P_-)=2\mathrm{Sc}(\tilde Ϛ_\Psi\tilde\Pi_{\mathrm{id},--})$ with $\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}^{*},\quad \tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}^{*}$ — the Born rule is the orthogonal case of the biorthogonal rule, and normality, not spectral decomposition alone, is what gives a probability. At an exceptional point ($B=0$, $\vec Q\ne0$) both eigenbases coalesce, the metric degenerates and the rule has no limit.

### 5. The readings

The right modes are the physical modes and the left modes their duals, as for an effective non-Hermitian Hamiltonian of an open system; the Petermann factor is excess noise, $\kappa>1$ meaning more spontaneous emission than an orthogonal mode of the same linewidth, with $\kappa=1$ the orthogonal case; the metric is an element-dependent inner product, tied to the observable rather than fixed once for the whole theory; the density matrix is the contrast class; and the exceptional point is the degenerate limit in which the two right vectors and the two left vectors coalesce, $\kappa$ diverges, and the rule loses its basis.

## What the Article Does Not Claim

The biquaternion supplies the spectral decomposition and the projectors, not the metric: $\digamma_{\mathrm{ifm}}=\ell_+\ell_+^{\dagger}+\ell_-\ell_-^{\dagger}$ is the standard choice, but a choice. The eigenvalues are central, so the left and right eigenvalue problems coincide; the biorthogonal structure is a statement about eigenvectors, and the non-commutative problem is a different one. A conserved probability needs a real spectrum: with complex eigenvalues the $\digamma_{\mathrm{ifm}}$-norm of an evolving state grows or decays and the weights are not conserved — the rule gives positive weights at one instant only. The Born rule is not derived: the article shows it is the normal case of a biorthogonal rule, does not derive the rule from the algebra, and does not claim a non-normal element is observable. And it supplies no dynamics, no arrow of time and no preferred metric: it is a spectral reading, not a quantum theory of open systems. The spectrum, eigenprojections and normality criterion are the companion articles' results.

## Five-Sentence Summary

1. For $B\ne0$ the spectral projectors are Riesz projectors whose biquaternion images need not be Hermitian.
2. The right and left eigenvectors therefore form two dual bases, orthogonal as idempotents but not in the Hilbert space.
3. The Petermann factor $\kappa\ge1$ measures that failure and equals $1+\frac{\lVert\rho\rVert^{2}-1}{2}$, half the norm deficit.
4. The biorthogonal rule $p_\pm=\lvert\ell_\pm^{\dagger}\tilde\Xi\rvert^{2}/\langle\tilde\Xi,\digamma_{\mathrm{ifm}}\tilde\Xi\rangle$ holds at a price: an element-dependent metric.
5. The density matrix, being normal, reduces the rule to the Born rule, and at an exceptional point even that fails.

## One-Sentence Version

A non-normal biquaternion forces two dual eigenbases, a Petermann factor above one that equals half the norm deficit plus one, and a biorthogonal probability rule whose orthogonal case is the Born rule.

## What This Simplification Omits

- The source table of prerequisite results; the proof of the Petermann proposition; the Gram-form eigenvalues; the notation table and further reading.

Kept: the claim; the symbol list; the two eigenbases and the dual family; the cross inner product and the general $\kappa$ bound; the six-row normal/non-normal table; the norm-deficit identities with the near-cone rate; the biorthogonal rule, its price, the density-matrix contrast and the exceptional-point boundary; the readings; all disclaimers.
