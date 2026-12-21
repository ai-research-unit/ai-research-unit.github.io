# __Magnetic Resonance and Rabi Oscillations in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/magnetic-resonance-and-rabi-oscillations-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A driven spin-$\frac12$ reduces to one Hermitian element and one frequency: after conjugation by the Larmor rotor at the drive frequency the effective Hamiltonian is $\tilde H_{\Psi,\mathrm{ham},R}=-\frac{1}{4\pi}i(\omega_1\vec e_x+\mathcal G_{\mathrm{gap}}\vec e_z)=-\frac{\Omega}{4\pi}i\vec u_R$ with generalized Rabi frequency $\Omega=\sqrt{\omega_1^{2}+\mathcal G_{\mathrm{gap}}^{2}}$, so resonance is the vanishing of the longitudinal component and the transition probability is $P_\downarrow=\frac{\omega_1^{2}}{\omega_1^{2}+\mathcal G_{\mathrm{gap}}^{2}}\sin^{2}(\frac{\Omega r'_t}{2})$.

**Symbols:** $\vec B(r'_t)=B_0\vec u_z+B_1(\cos(\omega r'_t)\vec u_x-\sin(\omega r'_t)\vec u_y)$ the field; $\gamma$ the gyromagnetic ratio; $\omega_0=\gamma B_0$ the Larmor frequency; $\omega_1=\gamma B_1$ the Rabi frequency; $\mathcal G_{\mathrm{gap}}=\omega_0-\omega$ the detuning; $\Omega$ the generalized Rabi frequency; $r'_t$ the time; $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_k$; $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t- i\vec u)$; $\tilde u_{\mathrm r}=\exp(-\frac{\omega r'_t}{2}\vec e_z)$ the rotating-frame rotor; $\vec s_\Psi$ the Bloch vector; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The Hamiltonian and the Larmor rotor

The Hamiltonian is $\tilde H_{\Psi,\mathrm{ham}}(r'_t)=-\frac{f_{\mathrm{frq},0}}{2}i\vec e_z-\frac{f_{\mathrm{frq},1}}{2}(i\vec e_x\cos(\omega r'_t)-i\vec e_y\sin(\omega r'_t))$, a Hermitian element with time-dependent real coefficients; the $-\vec u_y$ sense is chosen so the transverse drive corotates with the Larmor precession. With $B_1=0$ the propagator is the rotor $\tilde u_0(r'_t)=\exp(-\frac{\omega_0r'_t}{2}\vec e_z)=\cos\frac{\omega_0r'_t}{2}e_t-\sin\frac{\omega_0r'_t}{2}\vec e_z\in\mathbb B_H$, a unit real quaternion acting by conjugation; the generator of the physical rotation is the real quaternion $\vec e_z$, not the central imaginary. For the full drive the propagator is the time-ordered exponential $\tilde U(r'_t)=\mathcal T\exp(-2\pi i\int_0^{r'_t}\tilde H_{\Psi,\mathrm{ham}}(\tau)d\tau)$, a limit of products of $*$-unitary factors and hence $*$-unitary.

### 2. The rotating frame is a rotor, and the effective Hamiltonian is static

Defining $\tilde\Xi_R=\tilde u_{\mathrm r}^{*}\tilde\Xi$ with $\tilde u_{\mathrm r}=\exp(-\frac{\omega r'_t}{2}\vec e_z)$ — the Larmor rotor taken at the drive frequency — the Schrödinger equation becomes one with $\tilde H_{\Psi,\mathrm{ham},R}=\tilde u_{\mathrm r}^{*}\tilde H_{\Psi,\mathrm{ham}}\tilde u_{\mathrm r}-i\frac{1}{2\pi}\,\tilde u_{\mathrm r}^{*}\partial/\partial r'_t\tilde u_{\mathrm r}$, the second term being the fictitious term of the time-dependent frame. The longitudinal term commutes with the rotor and is unchanged; the transverse combination rotates to a fixed direction, $\tilde u_{\mathrm r}^{*}(i\vec e_x\cos(\omega r'_t)-i\vec e_y\sin(\omega r'_t))\tilde u_{\mathrm r}=i\vec e_x$; the fictitious term is $+\frac{f_{\mathrm{frq}}}{2}i\vec e_z$. Adding them gives the boxed $\tilde H_{\Psi,\mathrm{ham},R}=-\frac{1}{4\pi}[(\omega_0-\omega)i\vec e_z+\omega_1i\vec e_x]$, time independent, equal to $-\frac{\Omega}{4\pi}i\vec u_R$ with $\vec u_R=\frac{\omega_1\vec e_x+\mathcal G_{\mathrm{gap}}\vec e_z}{\Omega}$ and $\Omega=\sqrt{\omega_1^{2}+\mathcal G_{\mathrm{gap}}^{2}}$; the whole driven problem is now one real unit vector and one frequency.

### 3. Resonance, and the Rabi formula

Resonance is $\omega=\omega_0$, i.e. $\mathcal G_{\mathrm{gap}}=0$: then $\tilde H_{\Psi,\mathrm{ham},R}=-\frac{f_{\mathrm{frq},1}}{2}i\vec e_x$, purely transverse, $\vec u_R=\vec e_x$, and the effective precession is about the $x$-axis at $\omega_1$ — the two eigenstates are equally populated by the drive. Starting from $\tilde\Pi_{\mathrm{id},++}(\vec u_z)$ the rotating-frame state evolves by the rotor $\tilde u_H(r'_t)=\exp(-\frac{\Omega r'_t}{2}\vec u_R)=\cos\frac{\Omega r'_t}{2}e_t-\sin\frac{\Omega r'_t}{2}\frac{\omega_1\vec e_x+\mathcal G_{\mathrm{gap}}\vec e_z}{\Omega}$, since the generator squared is $-\frac14\Omega^{2}e_t$ and it lies in $\mathbb B_H$. The lower-state probability is the boxed $P_\downarrow(r'_t)=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},--}(\vec u_z)\tilde\varpi_\Psi(r'_t))=\frac{\omega_1^{2}}{\omega_1^{2}+\mathcal G_{\mathrm{gap}}^{2}}\sin^{2}(\frac{\sqrt{\omega_1^{2}+\mathcal G_{\mathrm{gap}}^{2}}}{2}r'_t)$, which on resonance is $\sin^{2}(\frac{\omega_1r'_t}{2})$. In the rotating frame the evolution is a rotation about the fixed axis $\vec u_R$, while the laboratory measurement axis $\vec u_z$ is itself carried by $\tilde u_{\mathrm r}$.

### 4. The rotating-wave approximation and the distinguished pulses

A practical experiment uses the linearly polarised field $2B_1\cos(\omega r'_t)\vec u_x$, the sum of the corotating component used above and a counter-rotating component $B_1(\cos(\omega r'_t)\vec u_x+\sin(\omega r'_t)\vec u_y)$; the corotating component is static in the rotating frame, and the rotating-wave approximation drops the counter-rotating one. The approximation is thus a physical statement about which rotor the drive tracks, not an algebraic necessity: because the drive is a Hermitian element with explicit time dependence, no privileged counter-rotating terms arise. At resonance $\Omega=\omega_1$, and $r'_t=\frac{\pi }{\omega_1}$ gives $P_\downarrow=\sin^{2}\frac{\pi}{2}=1$ (a $\pi$-pulse, inverting the spin), while $r'_t=\frac{\pi }{2\omega_1}$ gives $P_\downarrow=\sin^{2}\frac{\pi}{4}=\frac12$ (a $\pi/2$-pulse, preparing the equal superposition).

### 5. The Bloch picture: one equation, three regimes

With $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ the Schrödinger equation becomes $d\vec s_\Psi/dr'_t=\vec\omega_{\mathrm{eff}}\times\vec s_\Psi$ with $\vec\omega_{\mathrm{eff}}=(-\omega_1,0,-\mathcal G_{\mathrm{gap}})$, a rigid rotation about the fixed axis $-\vec u_R$ at rate $\Omega$. Resonance: the axis is $x$, the Bloch vector rotates in the $yz$-plane, and a spin along $+z$ reaches $-z$ after a half-period — the $\pi$-pulse. Large detuning $\lvert\mathcal G_{\mathrm{gap}}\rvert\gg\omega_1$: the axis is close to $-z$, the cone is narrow, and the spin executes small oscillations of amplitude $\sim\omega_1/\lvert\mathcal G_{\mathrm{gap}}\rvert$ — the dispersive regime. Exact antiresonance is not a special point for a circular drive; it is special only for a linear one, where the counter-rotating component becomes corotating. Not claimed: the reformulation reproduces the standard predictions exactly; $\omega_0$ and $\omega_1$ contain $\gamma$ and the field amplitudes, which are external data, and dissipation lies outside the $*$-unitary framework.

## Five-Sentence Summary

1. The drive is a pair of Hermitian elements with time-dependent real coefficients, and with no transverse field the propagator is the Larmor rotor.
2. Conjugation by the rotor at the drive frequency yields the static effective Hamiltonian $-\frac{1}{4\pi}i(\omega_1\vec e_x+\mathcal G_{\mathrm{gap}}\vec e_z)$.
3. Its spectral gap is the generalized Rabi frequency $\Omega=\sqrt{\omega_1^{2}+\mathcal G_{\mathrm{gap}}^{2}}$, and resonance is the vanishing longitudinal component.
4. The transition probability is $\frac{\omega_1^{2}}{\omega_1^{2}+\mathcal G_{\mathrm{gap}}^{2}}\sin^{2}(\frac{\Omega r'_t}{2})$, giving $1$ and $\frac12$ at the $\pi$ and $\pi/2$ pulse durations.
5. The Bloch vector obeys $d\vec s_\Psi/dr'_t=\vec\omega_{\mathrm{eff}}\times\vec s_\Psi$, with resonance, dispersive and antiresonance regimes distinguished by the rotation axis.

## One-Sentence Version

Magnetic resonance is rotor conjugation to a frame where the effective Hamiltonian is a single Hermitian element whose spectral gap drives the Rabi oscillation.

## What This Simplification Omits

- The introduction's advance list; the open questions; the full does/does-not inventory; the notation table and further reading; the derivation of the Bloch equation from the Hermitian form.

Kept: the claim; the symbol list; the Hamiltonian and rotor; the rotating-frame transformation and effective Hamiltonian; resonance and the Rabi formula; the RWA with pulses; and the Bloch equation with its three regimes.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
