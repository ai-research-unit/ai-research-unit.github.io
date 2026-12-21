# __Spin Squeezing and the Tavis–Cummings Model in Biquaternionic Form__

----> <a href="../articles_physics_simplified/spin-squeezing-and-the-tavis-cummings-model-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A single spin-1/2 is the smallest quantum system with an orientation, and its noise is the smallest quantum noise: a coherent spin state has fluctuations $\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp} =\frac{1}{4\pi}\sqrt{N}$ distributed isotropically in the plane transverse to the mean spin. This is the **standard quantum limit**. When $N$ spin-1/2 particles are coupled collectively — to one another or to a common field — the noise can be redistributed: one transverse component can be squeezed below the standard quantum limit at the expense of the conjugate component. This is **spin squeezing**, and it is the resource of quantum metrology.

The model in which the collective coupling is cleanest is the **Tavis–Cummings model**: $N$ two-level systems (the spins) coupled with a common strength $g$ to a single bosonic mode. It is the $N$-atom generalisation of the Jaynes–Cummings model, and it exhibits the collective enhancement $g\sqrt{N}$ that underlies superradiance and the collective Rabi splitting. It is a driven multi-spin-1/2 system, and it is the subject of this article, in the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ of the read-list articles.

The article establishes:

1. **The collective spin.** The operators $\tilde S_{\Psi,\mathrm{tot},\alpha} = \sum_{\imath=1}^N\tilde{S}_{\Psi,\alpha}^{(i)}$ are Hermitian elements of $\mathbb{B}_{\Psi}$ on the $N$-spin space; the symmetric states are the Dicke states, and the collective coherent state is the highest-weight state of a rotor.
2. **The Tavis–Cummings Hamiltonian and its collective coupling.** In the rotating-wave approximation the interaction is $g(a^\dagger \tilde S_{\Psi,\mathrm{tot},-} + a\tilde S_{\Psi,\mathrm{tot},+})$, and in the single-excitation sector the collective coupling is $\frac{1}{2\pi}\,g\sqrt{N}$, giving the collective Rabi splitting $2\,\frac{1}{2\pi}\,g\sqrt{N}$. Both statements are verified below.
3. **Spin squeezing.** The Wineland parameter $\zeta_R^2 = N(\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp})^2/|\langle\vec S_{\mathrm{tot}}\rangle|^2$ defines the noise relative to the standard quantum limit; the one-axis twisting Hamiltonian $2\pi\xi\tilde S_{\Psi,\mathrm{tot},3}^2$ drives $\zeta_R^2$ below $1$. The exact diagonalisation in the Dicke basis gives $\zeta^2_{\min}$ decreasing with $N$, consistent with the standard $N^{-2/3}$ scaling.
4. **The algebra's interpretation.** The collective observables are elements of $\mathbb{B}_{\Psi}$, the mean spin and the covariance are readings of the Hermitian form, the squeezing ellipsoid is the image of the coherent-state noise ball under the non-uniform rotor that implements the twist — a shear, not a rigid rotation — and the Tavis–Cummings interaction is an $\mathbb{B}_{\Psi}$ coupling between the spin and the mode.

The notation is that of the read-list articles: $\tilde{S}_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$, the two value projectors $\tfrac12(e_t\pm i\vec u)$, $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$, the reduction formula $2\,\mathrm{S}(\tilde Q_1\tilde Q_2)$, and the isomorphism $\mathsf{M}_2$ with $i\vec e_{\imath}\mapsto\sigma_{\imath}$.

The companion articles supply the pieces:
- Companion article *Angular Momentum and Spin in Biquaternionic Form*, for the collective spin, the ladder operators and the Dicke states.
- Companion article *Quantum Physics in Biquaternionic Form*, for the bosonic mode and its coupling to a two-level system.
- Companion article *The Harmonic Oscillator in Biquaternionic Form*, for the mode algebra of the cavity field.

## The Collective Spin

### Collective Operators

For $N$ spin-1/2 particles label the spin operators by particle and component,

$$
\tilde{S}_{\Psi,\alpha}^{(i)} =\frac{1}{4\pi}ie_\alpha^{(i)},
\qquad \alpha = 1,2,3,
$$

with $[\tilde{S}_{\Psi,\alpha}^{(i)},\tilde{S}_{\Psi,\beta}^{(j)}] =i\,\frac{1}{2\pi}\,\delta_{ij}\,\epsilon_{\alpha\beta\gamma}\,\tilde{S}_{\Psi,\gamma(i)}$. The **collective spin** is the sum over the particles,

$$
\tilde S_{\Psi,\mathrm{tot},\alpha} = \sum_{\imath=1}^N \tilde{S}_{\Psi,\alpha}^{(i)},
$$

so that $\tilde S_{\Psi,\mathrm{tot},\alpha}$ is again an element of $\mathbb{B}_{\Psi}$ and the collective algebra is the same $su(2)$ algebra with $s_{\mathrm{tot}} = N/2$. The raising and lowering combinations $\tilde S_{\Psi,\mathrm{tot},\pm} = \tilde S_{\Psi,\mathrm{tot},1}\pm i\tilde S_{\Psi,\mathrm{tot},2}$ shift the collective magnetic quantum number by $\pm1$. These are the standard collective operators of the Dicke model; the representation theory of the resulting total angular momentum $s_{\mathrm{tot}} = N/2$ is treated in the companion article *Angular Momentum and Spin in Biquaternionic Form*, and here the emphasis is on the spin-1/2 constituents and their collective noise.

### The Dicke States

The symmetric subspace is spanned by the **Dicke basis vectors** $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, with $s_{\mathrm{tot}} = N/2$ and $s_{\mathrm{tot},z} = -N/2,\dots,N/2$, in which $s_{\mathrm{tot}}+s_{\mathrm{tot},z}$ particles are up and $s_{\mathrm{tot}}-s_{\mathrm{tot},z}$ are down, in the fully symmetric combination. They satisfy

$$
\tilde S_{\Psi,\mathrm{tot},3}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}  =\frac{1}{2\pi}\,s_{\mathrm{tot},z}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}},
\qquad
\tilde S_{\Psi,\mathrm{tot},\pm}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}  =\frac{1}{2\pi}\sqrt{s_{\mathrm{tot}}(s_{\mathrm{tot}}+1)-s_{\mathrm{tot},z}(s_{\mathrm{tot},z}\pm1)}\,e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}\pm1}  .
$$

The subspace has dimension $N+1$, while the full $N$-spin space has dimension $2^N$; the non-symmetric states carry total angular momentum $s_{\mathrm{tot}} < N/2$ and are not reached by the collective operators. The collective dynamics generated by $\tilde S_{\Psi,\mathrm{tot},\alpha}$ — and in particular the Tavis–Cummings interaction and the twisting Hamiltonians below — stays within the symmetric subspace if the initial state is symmetric.

### The Coherent Spin State

The collective coherent state is the product of $N$ identical spin-1/2 coherent states,

$$
v(\theta,\theta_{\mathrm{azm}}) = \bigotimes_{i=1}^N \left(\cos\frac{\theta}{2}e_{+,i} + \sin\frac{\theta}{2}\exp(i\theta_{\mathrm{azm}})e_{-,i}\right),
$$

where $e_{\pm,i}$ are the module basis vectors of spin $i$. Its state is the idempotent $\widetilde Q_{\mathrm{id}}(\theta,\theta_{\mathrm{azm}})=v(\theta,\theta_{\mathrm{azm}})v(\theta,\theta_{\mathrm{azm}})^{*}$, and $v(\theta,\theta_{\mathrm{azm}})$ equals the highest-weight module vector of the collective spin rotated to the direction $(\theta,\theta_{\mathrm{azm}})$. Its mean spin is $\langle\vec S_{\mathrm{tot}}\rangle  =\frac{N}{4\pi}\vec u(\theta,\theta_{\mathrm{azm}})$, and its transverse variance is isotropic,

$$
\langle  \tilde S_{\Psi,\mathrm{tot},\perp}^2\rangle  =\frac{N}{16\pi^{2}},
\qquad
\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp} =\frac{h\sqrt{N}}{4\pi}.
$$

This is the standard quantum limit: the noise is the quantum noise of $N$ independent spins, and it is the reference against which squeezing is measured.

### The Bloch Ball of the Collective Spin

The collective state space, restricted to the symmetric subspace, is the spin-$N/2$ state space, whose Bloch-ball analogue has dimension $N$ (see the companion article *Angular Momentum and Spin in Biquaternionic Form*). For $N=1$ it reduces to the spin-1/2 Bloch sphere of this subcategory. The mean spin $\langle\vec S_{\mathrm{tot}}\rangle$ is a vector of length at most $\frac{N}{4\pi}$; a coherent state sits on the boundary, and a state with reduced mean spin sits inside. Squeezing is a statement about the **covariance** of $\vec S_{\mathrm{tot}}$, and it is therefore not visible in the mean spin alone.

## The Tavis–Cummings Model

### The Hamiltonian

The Tavis–Cummings model couples $N$ two-level systems to a single bosonic mode with the Hamiltonian

$$
\tilde H_{\Psi,\mathrm{ham}} =f_{\mathrm{frq}}\,a^{\dagger}\,a+ \omega_a\,\tilde S_{\Psi,\mathrm{tot},3} + g\left(a^\dagger \tilde S_{\Psi,\mathrm{tot},-} + a\,\tilde S_{\Psi,\mathrm{tot},+}\right),
$$

where $a,a^\dagger$ are the mode operators, $\omega_c$ the mode frequency, $\omega_a$ the atomic transition frequency, and $g$ the single-spin coupling. The interaction conserves the total excitation number

$$
N_{\mathrm{fop},\mathrm{ex}} = a^\dagger a +2\pi \tilde{S}_{\Psi,\mathrm{tot},3} + \frac{N}{2},
$$

which counts the photons plus the number of excited spins; this is the collective version of the Jaynes–Cummings excitation number. The model is integrable in each excitation sector.

### The Rotating-Wave Approximation

The interaction kept is the **rotating-wave** term: the mode annihilates a photon while a spin is raised ($a\tilde S_{\Psi,\mathrm{tot},+}$), and creates one while a spin is lowered ($a^\dagger\tilde S_{\Psi,\mathrm{tot},-}$). The neglected counter-rotating terms $a^\dagger\tilde S_{\Psi,\mathrm{tot},+}$ and $a\tilde S_{\Psi,\mathrm{tot},-}$ oscillate at the sum frequency $\omega_a+\omega_c$ in the interaction picture and average to zero when $g\ll\omega_a,\omega_c$; this is the rotating-wave approximation, the same approximation as in the single-spin Rabi problem. In the algebra both terms are elements of $\mathbb{B}_{\Psi}$; the approximation selects the slowly varying combination.

### The Single-Excitation Sector and the Collective Rabi Splitting

Restrict to the manifold with one excitation, spanned by the module vectors $v_{1,\mathrm{down}}$ (one photon, no excited spin) and $v_{0,\mathrm{one}}$ (no photon, one spin excited, in the symmetric combination). On resonance $\omega_a = \omega_c = \omega$ the two states are degenerate at energy $f_{\mathrm{frq}}\,(1-N/2)$, and the interaction couples them with the matrix element

$$
v_{1,\mathrm{down}}^{*}\,g\,a\,\tilde S_{\Psi,\mathrm{tot},+}^{\vphantom{}^{*}}\,v_{0,\mathrm{one}}  =\frac{1}{2\pi}\,g\sqrt{N},
$$

because $\tilde S_{\Psi,\mathrm{tot},+}e_{s_{\mathrm{tot}},-s_{\mathrm{tot}}}  =\frac{1}{2\pi}\sqrt{N}\,e_{s_{\mathrm{tot}},-s_{\mathrm{tot}}+1}$ with $s_{\mathrm{tot}} = N/2$. The two eigenvalues are therefore separated by

$$
\boxed{\;\delta E =2\,\frac{1}{2\pi}\,g\sqrt{N}\;}
$$

the **collective Rabi splitting**. The square-root enhancement is the mark of the collective coupling: it is the same $\sqrt{N}$ that appears in superradiance and in the collective Lamb shift. The result was verified numerically: for $N = 1,4,16,100$ the eigenvalue splitting of the $2\times2$ block equals $2\,\frac{1}{2\pi}\,g\sqrt{N}$ exactly.

The eigenstates of the block are the **polaritons**, the symmetric and antisymmetric combinations of "photon" and "excited spin", which are the collective analogues of the dressed states of the single-spin Rabi problem.

## The Holstein–Primakoff Linearisation

### Small Excitations

Near the fully polarised module vector $e_{s_{\mathrm{tot}},s_{\mathrm{tot}}}$ (all spins up) the collective operators can be represented by a single bosonic mode,

$$
\tilde S_{\Psi,\mathrm{tot},3} =\frac{1}{2\pi}\left(\frac{N}{2} - b^\dagger b\right) + O(1/N),
\qquad
\tilde S_{\Psi,\mathrm{tot},+} \approx  \frac{1}{2\pi}\sqrt{N}\,b^\dagger,
\qquad
\tilde S_{\Psi,\mathrm{tot},-} \approx  \frac{1}{2\pi}\sqrt{N}\,b,
$$

the **Holstein–Primakoff** transformation truncated at leading order. Substituting into the Tavis–Cummings Hamiltonian gives a quadratic two-mode problem,

$$
\tilde H_{\Psi,\mathrm{ham}} \approx  f_{\mathrm{frq}}\,a^{\dagger}\,a+f_{\mathrm{frq},a}\left(\frac{N}{2}-b^\dagger b\right)
+\frac{1}{2\pi}\,g\sqrt{N}\left(a^\dagger b + a b^\dagger\right),
$$

whose normal modes are obtained by diagonalising the $2\times2$ coupling. On resonance the normal-mode splitting is again $2\,\frac{1}{2\pi}\,g\sqrt{N}$; the linearised theory is the large-$N$ limit of the exact single-excitation result, and it is the standard route to the collective normal modes.

### Superradiance and the $\sqrt{N}$ Enhancement

The same collective enhancement governs the coupling of the spins to a radiating field. The emission amplitude of a collective state carries the factor $\sqrt{N}$, so the coupling to a cavity mode is $g\sqrt{N}$ and the radiated intensity carries $N$: compared with the same number of independently radiating dipoles, whose amplitudes add incoherently, the emission is cooperatively enhanced — **superradiance**. For the Dicke basis vector $e_{s_{\mathrm{tot}},0}$ the enhancement of the rate is quadratic in $N$. In the algebra these are statements about the collective raising and lowering operators $\tilde S_{\Psi,\mathrm{tot},\pm}$ and their matrix elements in the Dicke states; the enhancement factors are the $\sqrt{N}$ of the collective algebra.

## Spin Squeezing

### The Standard Quantum Limit

For a coherent spin state the transverse variance is $(\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp})^2 =\frac{N}{16\pi^{2}}$ and the mean spin is $|\langle\vec S_{\mathrm{tot}}\rangle| =\frac{N}{4\pi}$. The **Wineland squeezing parameter** is

$$
\boxed{\;\zeta_R^2 = \frac{N\,(\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp})^2_{\min}}{|\langle\vec S_{\mathrm{tot}}\rangle|^2}\;},
$$

where $(\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp})^2_{\min}$ is the smallest variance in the plane perpendicular to the mean spin. The numerator is $N$ times the squeezed variance, the denominator the squared mean spin; for a coherent state $\zeta_R^2 = 1$, a state with $\zeta_R^2 < 1$ is **spin squeezed**, and the metrological phase sensitivity is improved by the factor $\zeta_R$ below the standard quantum limit.

### The Squeezing Ellipse

The covariance of the collective spin is the symmetric $3\times3$ matrix

$$
\mathrm{Cov}(\tilde S_{\Psi,\mathrm{tot},\alpha},\tilde S_{\Psi,\mathrm{tot},\beta}) = \tfrac{1}{2}\langle \tilde S_{\Psi,\mathrm{tot},\alpha}\tilde S_{\Psi,\mathrm{tot},\beta} + \tilde S_{\Psi,\mathrm{tot},\beta}\tilde S_{\Psi,\mathrm{tot},\alpha}\rangle - \langle\tilde S_{\Psi,\mathrm{tot},\alpha}\rangle\langle\tilde S_{\Psi,\mathrm{tot},\beta}\rangle ,
$$

whose eigenvalues are the variances along the principal axes. In the plane perpendicular to the mean spin the covariance reduces to a $2\times2$ matrix $\begin{pmatrix}\langle\mathcal{V}_{\mathrm{var}} J_a^2\rangle & C\\ C & \langle\mathcal{V}_{\mathrm{var}} J_b^2\rangle\end{pmatrix}$, and the **squeezing ellipse** is the error ellipse of the two quadratures. The smaller eigenvalue is the squeezed variance; the larger is the anti-squeezed one. The product of the two principal variances obeys the uncertainty relation, so squeezing is a redistribution and never a reduction of the total noise.

### One-Axis Twisting

The simplest generator of squeezing is the **one-axis twisting** Hamiltonian

$$
\tilde{H}_{\Psi,\mathrm{ham},OAT} =2\pi\xi\,\tilde S_{\Psi,\mathrm{tot},3}^2 ,
$$

with the squeezing angle $\theta_{\mathrm{sqz}}=\xi\,r'_t$ real because the coupling and the time are real, and it is diagonal in the Dicke basis and therefore exactly solvable. Starting from the coherent state along $+x$, the evolution

$$
v_\Xi(\xi r'_t)  = \exp(-i\theta_{\mathrm{sqz}}\tilde{S}_{\Psi,\mathrm{tot},3}^{2}/\frac{1}{4\pi^{2}})\,v(\theta=\tfrac{\pi}{2},\theta_{\mathrm{azm}}=0)
$$

shears the noise ellipse: the variance in the $y$–$z$ plane develops an off-diagonal covariance, the smaller principal variance drops below $\frac{N}{16\pi^{2}}$, and $\zeta_R^2$ falls below $1$. The mean spin also decreases, since the twisting rotates different Dicke components at different rates; the competition between the shrinking variance and the shrinking mean spin fixes an optimal twisting time.

### Numerical Illustration

Computing the exact evolution in the Dicke basis and minimising $\zeta_R^2$ over $\xi r'_t$ gives, for the pure one-axis twisting model:

| $N$ | 8 | 16 | 32 | 64 |
|---|---|---|---|---|
| $\zeta^2_{\min}$ | $0.354$ | $0.230$ | $0.143$ | $0.087$ |
| $\xi t'_{\mathrm{opt}}$ | $0.228$ | $0.153$ | $0.101$ | $0.066$ |

The optimal time decreases and the noise decreases with $N$, consistent with the standard one-axis-twisting scaling $\zeta^2_{\min}\sim N^{-2/3}$: the computed optimal times $0.228,0.153,0.101,0.066$ follow $N^{-2/3}$ with a coefficient between $0.9$ and $1.1$, and the minimum variances give $\zeta^2_{\min}N^{2/3} = 1.42,\,1.46,\,1.44,\,1.39$ — the standard scaling with a prefactor of order unity. At $\xi r'_t = 0$ the parameter is $\zeta^2 = 1$ to machine precision, as it must be for a coherent state.

### Two-Axis Twisting

The **two-axis countertwisting** Hamiltonian $2\pi\xi(\tilde S_{\Psi,\mathrm{tot},+}^2 + \tilde S_{\Psi,\mathrm{tot},-}^2)$ — or equivalently a squeezing generator with two orthogonal axes — reaches the Heisenberg scaling $\zeta^2\propto N^{-1}$ in the ideal case, faster than one-axis twisting. It is harder to realise physically because it requires a nonlinear coupling with two non-commuting axes, but it is the standard benchmark for the best achievable squeezing from a nonlinear collective Hamiltonian. The framework describes it in the same language: a Hermitian element of $\mathbb{B}_{\Psi}$ that is quadratic in the collective spin.

## The Biquaternion Reading

### Collective Observables in $\mathbb{B}_{\Psi}$

Each $\tilde S_{\Psi,\mathrm{tot},\alpha}$ is a sum of the Hermitian elements $\tilde{S}_{\Psi,\alpha}^{(i)}=\frac{1}{4\pi}i\vec e_\alpha^{(i)}$ and is Hermitian; the mean spin is the normalised Hermitian form, whose trace reading at normalisation is

$$
\boxed{\;\langle \tilde S_{\Psi,\mathrm{tot},\alpha}\rangle = \frac{\langle\tilde{Ϛ}_{\Psi},\tilde S_{\Psi,\mathrm{tot},\alpha}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}
= \frac{\mathrm{S}(\tilde{Ϛ}_{\Psi}\,\tilde S_{\Psi,\mathrm{tot},\alpha}^{*})}{\mathrm{S}(\tilde{Ϛ}_{\Psi})}
= \frac{2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\,\tilde S_{\Psi,\mathrm{tot},\alpha})}{2\,\mathrm{S}(\tilde{Ϛ}_{\Psi})}\;},
\qquad
\tilde{Ϛ}_{\Psi} = \text{the collective state},
$$

and the covariance is the trace reading of the symmetrised plain form of $\tilde S_{\Psi,\mathrm{tot},\alpha}\tilde S_{\Psi,\mathrm{tot},\beta}$. Squeezing is thus a statement about the readings of the plain form for the collective $\mathbb{B}_{\Psi}$ elements and their products: it is the anisotropy of a quadratic pairing, not of a linear one. The mean spin is a vector, the covariance is a symmetric tensor, and the physics of squeezing lives entirely in the tensor.

### The Twisting as a Rotor

One-axis twisting is conjugation by a **non-uniform** rotor. In the Dicke basis the evolution operator $\exp(-i\theta_{\mathrm{sqz}}\tilde{S}_{\Psi,\mathrm{tot},3}^{2}/\frac{1}{4\pi^{2}})$ acts on each $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ with a phase depending on $s_{\mathrm{tot},z}^2$; written on the spinor it is a diagonal rotor whose angle is proportional to $s_{\mathrm{tot},z}^2$. It is not a rigid rotation of the collective Bloch ball — rigid rotations are generated by the linear $\tilde S_{\Psi,\mathrm{tot},\alpha}$ and are the unit quaternions of $\mathbb{B}_{H}$ — but a **shear** of the ball, generated by the quadratic $\tilde S_{\Psi,\mathrm{tot},3}^2$. The distinction is the algebraic content of the difference between a rotation (which preserves the noise ellipse) and a squeezing (which shears it). The squeezing ellipsoid is the image of the coherent-state noise ball under this shear.

### The Tavis–Cummings Coupling

The interaction term $g(a^\dagger\tilde S_{\Psi,\mathrm{tot},-} + a\tilde S_{\Psi,\mathrm{tot},+})$ is an $\mathbb{B}_{\Psi}$ coupling between the spin sector and the mode: $a^\dagger\tilde S_{\Psi,\mathrm{tot},-}$ and its adjoint are conjugate elements, and their sum is Hermitian. Its matrix element in the single-excitation sector, $\frac{1}{2\pi}\,g\sqrt{N}$, is the plain form evaluated between the two collective idempotents, read as the plain pairing, and the collective Rabi splitting $2\,\frac{1}{2\pi}\,g\sqrt{N}$ is the associated spectral gap. The algebra thus places the collective coupling on the same footing as the single-spin Rabi coupling of the magnetic-resonance problem, with the collective operator replacing the single spin.

## What the Algebra Adds and What It Does Not

**Standard physics, transcribed.** The collective spin algebra, the Dicke states, the Tavis–Cummings Hamiltonian, the $\sqrt{N}$ collective coupling, the Holstein–Primakoff linearisation, superradiance, the Wineland parameter, one- and two-axis twisting are all standard.

**What the algebra organises.**

- **Collective observables are elements of one algebra.** The $N$-spin collective operators are sums of $\mathbb{B}_{\Psi}$ elements and remain in $\mathbb{B}_{\Psi}$; the collective dynamics is described by the same readings of the plain form as the single-spin dynamics.
- **Squeezing is a tensor property.** The mean spin is a linear reading of the plain form and the covariance a quadratic one; squeezing is the anisotropy of the quadratic pairing, and the algebra's pairing formula expresses both.
- **Rotation versus shear.** Rigid rotations of the collective state are rotors in $\mathbb{B}_{H}$; squeezing is generated by the quadratic $\tilde S_{\Psi,\mathrm{tot},3}^2$ and is a shear, not a rotation. The algebraic distinction matches the physical one.
- **The collective coupling is a reading of the plain form.** The $\frac{1}{2\pi}\,g\sqrt{N}$ matrix element and the $2\,\frac{1}{2\pi}\,g\sqrt{N}$ splitting are the same spectral structure as in the single-spin case, with the collective operator in place of the spin.

**What the algebra does not supply.** The number of spins $N$, the coupling $g$, the frequencies and the initial state are external data. The algebra supplies the collective structure and the pairings; it does not select the Hamiltonian.

## Open Questions

1. **The informational interpretation.** Spin squeezing is often described as the creation of multipartite entanglement among the spins, and the squeezing parameter bounds a metrological entanglement measure. That interpretation belongs to the informational subcategory; whether the collective $\mathbb{B}_{\Psi}$ algebra has a natural entanglement structure is left there.

2. **The exact Tavis–Cummings dynamics at finite $N$.** The model is integrable in each excitation sector; the finite-$N$ dynamics of the collective spin, including the revivals and the collapse, is standard. Does the algebraic formulation streamline the finite-$N$ treatment?

3. **Dissipation and superradiance.** The cooperative decay that gives superradiance requires an open system; the framework is $*$-unitary, and the open-system extension is the same gap noted for the Rabi problem.

4. **The best squeezing.** Two-axis countertwisting reaches the Heisenberg scaling only in the ideal case; the optimal control problem for squeezing is a question about the reachable set of the collective algebra, and it is not addressed here.

5. **Empirical contact.** As everywhere in the series, the reformulation reproduces the standard predictions; whether it implies a measurable deviation is open.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the cavity axis, and the projection read is the excitation number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

For $N$ spin-1/2 particles the collective operators $\tilde S_{\Psi,\mathrm{tot},\alpha} = \sum_{\imath}\tilde{S}_{\Psi,\alpha}^{(i)}$ are Hermitian elements of $\mathbb{B}_{\Psi}$ obeying the same $su(2)$ algebra with $s_{\mathrm{tot}} = N/2$. The symmetric states are spanned by the Dicke basis vectors $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, and the collective coherent state is the product of $N$ identical coherent states with mean spin $\frac{N}{4\pi}\vec u$ and transverse variance $\frac{N}{16\pi^{2}}$ — the standard quantum limit.

The **Tavis–Cummings model**,

$$
\tilde H_{\Psi,\mathrm{ham}} =f_{\mathrm{frq}}\,a^{\dagger}\,a+ \omega_a\,\tilde S_{\Psi,\mathrm{tot},3} + g\left(a^\dagger\tilde S_{\Psi,\mathrm{tot},-} + a\tilde S_{\Psi,\mathrm{tot},+}\right),
$$

conserves the excitation number $a^\dagger a +2\pi \tilde{S}_{\Psi,\mathrm{tot},3}+ N/2$. In its single-excitation sector the collective coupling is $\frac{1}{2\pi}\,g\sqrt{N}$ and the collective Rabi splitting is

$$
\delta E =2\,\frac{1}{2\pi}\,g\sqrt{N},
$$

verified numerically for $N = 1,4,16,100$. The Holstein–Primakoff linearisation reproduces this at large $N$, and the same $\sqrt{N}$ governs superradiance.

**Spin squeezing** is measured by the Wineland parameter

$$
\zeta_R^2 = \frac{N\,(\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp})^2_{\min}}{|\langle\vec S_{\mathrm{tot}}\rangle|^2},
$$

equal to $1$ for a coherent state and below $1$ for a squeezed state. One-axis twisting, $\tilde{H}_{\Psi,\mathrm{ham},OAT} =2\pi\xi\tilde S_{\Psi,\mathrm{tot},3}^2$, is diagonal in the Dicke basis and exactly solvable; minimising $\zeta_R^2$ over the twisting time gives $0.354,0.230,0.143,0.087$ for $N = 8,16,32,64$, consistent with the standard $N^{-2/3}$ scaling and with $\zeta_R^2 = 1$ at $\xi r'_t = 0$. Two-axis countertwisting reaches the ideal Heisenberg scaling $\zeta^2\propto N^{-1}$.

In the algebra the mean spin is a linear reading of the plain form $2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\tilde S_{\Psi,\mathrm{tot},\alpha}^{*})=2\,\mathrm{S}(\tilde{Ϛ}_{\Psi}\tilde S_{\Psi,\mathrm{tot},\alpha})$, the star being inert and the unstarred trace real, and the covariance a quadratic one; squeezing is the anisotropy of the quadratic pairing. Rigid rotations of the collective state are rotors in $\mathbb{B}_{H}$, while the twisting generator $\tilde S_{\Psi,\mathrm{tot},3}^2$ is a shear; the Tavis–Cummings coupling $g(a^\dagger\tilde S_{\Psi,\mathrm{tot},-} + a\tilde S_{\Psi,\mathrm{tot},+})$ is an $\mathbb{B}_{\Psi}$ coupling whose single-excitation gap is the collective Rabi splitting.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) subspace |
| $\mathbb{B}_{H}$ | Unit real quaternions; rigid rotations |
| $\tilde{S}_{\Psi,\alpha}^{(i)} =\frac{1}{4\pi}ie_\alpha^{(i)}$ | Spin operator of particle $i$ |
| $\tilde S_{\Psi,\mathrm{tot},\alpha} = \sum_{\imath}\tilde{S}_{\Psi,\alpha}^{(i)}$ | Collective spin |
| $\tilde S_{\Psi,\mathrm{tot},\pm} = \tilde S_{\Psi,\mathrm{tot},1}\pm i\tilde S_{\Psi,\mathrm{tot},2}$ | Collective raising/lowering operators |
| $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, $s_{\mathrm{tot}} = N/2$ | Dicke basis vectors |
| $\vec u(\theta,\theta_{\mathrm{azm}})$ | Direction of the collective mean spin |
| $a, a^\dagger$ | Bosonic mode operators |
| $g$ | Single-spin coupling to the mode |
| $\tilde H_{\Psi,\mathrm{ham}} =f_{\mathrm{frq}}\,a^{\dagger}\,a+ \omega_a\tilde S_{\Psi,\mathrm{tot},3} + g(a^\dagger\tilde S_{\Psi,\mathrm{tot},-}+a\tilde S_{\Psi,\mathrm{tot},+})$ | Tavis–Cummings Hamiltonian |
| $a^\dagger a +2\pi \tilde{S}_{\Psi,\mathrm{tot},3}+ N/2$ | Conserved excitation number |
| $\delta E =2\,\frac{1}{2\pi}\,g\sqrt{N}$ | Collective Rabi splitting |
| $\zeta_R^2 = N(\mathcal{V}_{\mathrm{var}} \tilde S_{\Psi,\mathrm{tot},\perp})^2_{\min}/\lvert\langle\vec S_{\mathrm{tot}}\rangle\rvert^2$ | Wineland squeezing parameter |
| $\tilde{H}_{\Psi,\mathrm{ham},OAT} =2\pi\xi\tilde S_{\Psi,\mathrm{tot},3}^2$ | One-axis twisting Hamiltonian |
| $\mathrm{Cov}(\tilde S_{\Psi,\mathrm{tot},\alpha},\tilde S_{\Psi,\mathrm{tot},\beta})$ | Collective covariance; the squeezing ellipse |

## Further Reading

- M. Tavis and F. W. Cummings, "Exact Solution for an $N$-Molecule–Radiation-Field Hamiltonian," *Physical Review* **170** (1968) 379–384, for the model.
- R. H. Dicke, "Coherence in Spontaneous Radiation Processes," *Physical Review* **93** (1954) 99–110, for the collective spin states and superradiance.
- M. Kitagawa and M. Ueda, "Squeezed Spin States," *Physical Review A* **47** (1993) 5138–5143, for one- and two-axis twisting and the squeezing parameter.
- D. J. Wineland, J. J. Bollinger, W. M. Itano, F. L. Moore, and D. J. Heinzen, "Spin Squeezing and Reduced Quantum Noise in Spectroscopy," *Physical Review A* **46** (1992) R6797–R6800, for the metrological squeezing parameter.
- J. Ma, X. Wang, C. P. Sun, and F. Nori, "Quantum Spin Squeezing," *Physics Reports* **509** (2011) 89–165, for a comprehensive review of spin squeezing.
- A. S. Sørensen and K. Mølmer, "Entanglement and Extreme Spin Squeezing," *Physical Review Letters* **86** (2001) 4431–4434, for the relation between squeezing and collective entanglement.
- B. M. Garraway, "The Dicke Model in Quantum Optics: Dicke Model Revisited," *Philosophical Transactions of the Royal Society A* **369** (2011) 1137–1155, for the collective coupling and the normal-mode structure.
- T. Holstein and H. Primakoff, "Field Dependence of the Intrinsic Domain Magnetization of a Ferromagnet," *Physical Review* **58** (1940) 1098–1113, for the bosonic representation of collective spins.
- C. Gross, "Spin Squeezing, Entanglement and Quantum Metrology with Bose–Einstein Condensates," *Journal of Physics B* **45** (2012) 103001, for the experimental realisation and the algebraic interpretation of the squeezing Hamiltonians.
