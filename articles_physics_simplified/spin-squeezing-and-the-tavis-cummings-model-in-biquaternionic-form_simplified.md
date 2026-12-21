# __Spin Squeezing and the Tavis–Cummings Model in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/spin-squeezing-and-the-tavis-cummings-model-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** $N$ two-level systems coupled with a common strength $g$ to one bosonic mode form a single collective spin $\tilde S_{\Psi,\mathrm{tot},\alpha}=\sum_i\tilde S^{(i)}_{\Psi,\alpha}$ of $s_{\mathrm{tot}}=N/2$, whose coupling carries $\sqrt N$ — the collective Rabi splitting is $\delta E=2\frac{1}{2\pi}g\sqrt N$ — and whose coherent-state noise $\sqrt N/4\pi$ is the standard quantum limit that one-axis twisting $2\pi\xi\tilde S^{2}_{\Psi,\mathrm{tot},3}$ pushes below, as measured by the Wineland parameter $\zeta_R^{2}=N(\mathcal V\mathrm{ar}\,\tilde S_{\Psi,\mathrm{tot},\perp})^{2}_{\min}/\lvert\langle\vec S_{\mathrm{tot}}\rangle\rvert^{2}$.

**Symbols:** $\tilde S^{(i)}_{\Psi,\alpha}=\frac{1}{4\pi}ie_\alpha^{(i)}$ the spin of particle $i$; $\tilde S_{\Psi,\mathrm{tot},\pm}$ the collective ladder operators; $s_{\mathrm{tot}}=N/2$ the collective spin; $\lvert s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle$ the Dicke states; $a,a^{\dagger}$ the mode operators; $f_{\mathrm{frq},c}$ the mode energy; $\omega_a$ the atomic frequency; $g$ the single-spin coupling; $N_{\mathrm{fop},\mathrm{exc}}$ the excitation number; $b,b^{\dagger}$ the Holstein–Primakoff boson; $\zeta_R^{2}$ the Wineland parameter; $\xi$ the twisting coupling; $r'_t$ the time; $\mathcal V\mathrm{ar}$ the variance.

## The Load-Bearing Ideas

### 1. The collective spin and its coherent-state noise

The collective operators $\tilde S_{\Psi,\mathrm{tot},\alpha}=\sum_{i=1}^{N}\tilde S^{(i)}_{\Psi,\alpha}$ are again Hermitian elements of $\mathbb B_\Psi$ obeying the same $\mathfrak{su}(2)$ algebra with $s_{\mathrm{tot}}=N/2$; the symmetric subspace is spanned by the Dicke states $\lvert s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle$ with $s_{\mathrm{tot},z}=-N/2,\dots,N/2$, of dimension $N+1$ inside the full $2^{N}$, and non-symmetric states ($s_{\mathrm{tot}}<N/2$) are unreachable by collective operators. The collective coherent state is the product of $N$ identical spin coherent states, with mean spin $\langle\vec S_{\mathrm{tot}}\rangle=\frac{N}{4\pi}\vec u(\theta,\theta_{\mathrm{azm}})$, transverse second moment $\langle\tilde S^{2}_{\Psi,\mathrm{tot},\perp}\rangle=\frac{N}{16\pi^{2}}$ and variance $\mathcal V\mathrm{ar}\,\tilde S_{\Psi,\mathrm{tot},\perp}=\frac{\sqrt N}{4\pi}$. That variance is the standard quantum limit: the noise of $N$ independent spins, the reference against which squeezing is measured.

### 2. The Tavis–Cummings Hamiltonian and the $\sqrt N$ splitting

$\tilde H_{\Psi,\mathrm{ham}}=f_{\mathrm{frq},c}a^{\dagger}a+\omega_a\tilde S_{\Psi,\mathrm{tot},3}+g(a^{\dagger}\tilde S_{\Psi,\mathrm{tot},-}+a\tilde S_{\Psi,\mathrm{tot},+})$, keeping only the rotating-wave terms (a photon annihilated with a spin raised, or created with a spin lowered); it conserves $N_{\mathrm{fop},\mathrm{exc}}=a^{\dagger}a+2\pi\tilde S_{\Psi,\mathrm{tot},3}+\frac{N}{2}$ and is integrable in each excitation sector. In the single-excitation sector, on resonance, the matrix element is $\langle1,\text{all down}\lvert ga\tilde S_{\Psi,\mathrm{tot},+}\rvert0,\text{one excited}\rangle=\frac{1}{2\pi}g\sqrt N$, since $\tilde S_{\Psi,\mathrm{tot},+}\lvert s_{\mathrm{tot}},-s_{\mathrm{tot}}\rangle=\frac{1}{2\pi}\sqrt N\lvert s_{\mathrm{tot}},-s_{\mathrm{tot}}+1\rangle$, so the eigenvalues are separated by $\delta E=2\frac{1}{2\pi}g\sqrt N$. This collective Rabi splitting was verified numerically: for $N=1,4,16,100$ the splitting of the $2\times2$ block equals $2\frac{1}{2\pi}g\sqrt N$ exactly. The eigenstates are the polaritons, symmetric and antisymmetric photon–spin combinations, the collective analogues of the dressed states.

### 3. Holstein–Primakoff linearisation and superradiance

Near the fully polarised state the collective operators become one boson: $\tilde S_{\Psi,\mathrm{tot},3}=\frac{1}{2\pi}(\frac N2-b^{\dagger}b)+O(1/N)$, $\tilde S_{\Psi,\mathrm{tot},+}\approx\frac{1}{2\pi}\sqrt N\,b^{\dagger}$, $\tilde S_{\Psi,\mathrm{tot},-}\approx\frac{1}{2\pi}\sqrt N\,b$, giving a quadratic two-mode Hamiltonian with coupling $\frac{1}{2\pi}g\sqrt N(a^{\dagger}b+ab^{\dagger})$ and the same normal-mode splitting $2\frac{1}{2\pi}g\sqrt N$ on resonance. The linearised theory is the large-$N$ limit of the exact single-excitation result. The same $\sqrt N$ governs superradiance: the emission amplitude of a collective state carries $\sqrt N$, so the cavity coupling is $g\sqrt N$ and the radiated intensity carries $N$.

### 4. Spin squeezing and the Wineland parameter

For a coherent state $(\mathcal V\mathrm{ar}\,\tilde S_{\Psi,\mathrm{tot},\perp})^{2}=\frac{N}{16\pi^{2}}$ and $\lvert\langle\vec S_{\mathrm{tot}}\rangle\rvert=\frac{N}{4\pi}$, and the Wineland parameter $\zeta_R^{2}=\frac{N(\mathcal V\mathrm{ar}\,\tilde S_{\Psi,\mathrm{tot},\perp})^{2}_{\min}}{\lvert\langle\vec S_{\mathrm{tot}}\rangle\rvert^{2}}$ equals $1$ for a coherent state and falls below $1$ for a squeezed one, the minimum being taken in the plane perpendicular to the mean spin. The covariance is the symmetric $3\times3$ matrix $\frac12\langle\tilde S_{\Psi,\mathrm{tot},\alpha}\tilde S_{\Psi,\mathrm{tot},\beta}+\tilde S_{\Psi,\mathrm{tot},\beta}\tilde S_{\Psi,\mathrm{tot},\alpha}\rangle$ whose eigenvalues are the principal variances; in the transverse plane it reduces to a $2\times2$ matrix whose off-diagonal entry is the shear. One-axis twisting $\tilde H_{\Psi,\mathrm{ham},OAT}=2\pi\xi\tilde S^{2}_{\Psi,\mathrm{tot},3}$, with squeezing angle $\theta_{\mathrm{sqz}}=\xi r'_t$, is diagonal in the Dicke basis and exactly solvable: it shears the noise ellipse, develops off-diagonal covariance in the $y$–$z$ plane, drops the smaller principal variance below $\frac{N}{16\pi^{2}}$ and $\zeta_R^{2}$ below $1$, while the mean spin also decreases. Exact minimisation over $\xi r'_t$:

| $N$ | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- |
| $\zeta^{2}_{\min}$ | $0.354$ | $0.230$ | $0.143$ | $0.087$ |
| $\xi t'_{\mathrm{opt}}$ | $0.228$ | $0.153$ | $0.101$ | $0.066$ |

The computed optimal times follow the standard scaling $\zeta^{2}_{\min}\sim N^{-2/3}$ with a coefficient between $0.9$ and $1.1$. Two-axis countertwisting $2\pi\xi(\tilde S^{2}_{\Psi,\mathrm{tot},+}+\tilde S^{2}_{\Psi,\mathrm{tot},-})$ reaches the Heisenberg scaling $\zeta^{2}\propto N^{-1}$ in the ideal case, faster than one-axis twisting. Not claimed: the optimal-control problem for squeezing is not addressed, and two-axis countertwisting reaches Heisenberg scaling only ideally.

## Five-Sentence Summary

1. $N$ spins sum to one collective spin of $s_{\mathrm{tot}}=N/2$ acting on the $N+1$ Dicke states, with coherent-state noise $\sqrt N/4\pi$.
2. The Tavis–Cummings interaction, with excitation number conserved, splits the single-excitation sector by $2\frac{1}{2\pi}g\sqrt N$, verified exactly for $N=1,4,16,100$.
3. Holstein–Primakoff linearisation reproduces the same splitting and exposes the $\sqrt N$ behind superradiance.
4. The Wineland parameter measures noise against the standard quantum limit, and one-axis twisting lowers it to $0.354,0.230,0.143,0.087$ for $N=8,16,32,64$.
5. Two-axis countertwisting reaches $\zeta^{2}\propto N^{-1}$ in the ideal case.

## One-Sentence Version

A collective spin of $N$ two-level systems couples to a mode with strength $g\sqrt N$, and the same collective algebra lets one-axis twisting shear its coherent-state noise below the standard quantum limit.

## What This Simplification Omits

- The introduction's advance list; the Bloch-ball discussion for the collective spin; the full biquaternion reading of observables, twisting as a rotor, and the coupling; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the collective spin and its noise; the Tavis–Cummings Hamiltonian and splitting with the numerical check; Holstein–Primakoff and superradiance; the Wineland parameter with the squeezing table and both scalings.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
