# __The Free Particle and Wave Packets in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-free-particle-and-wave-packets-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The free Hamiltonian is $H=\frac{p^{2}}{2m}e_t$, a multiple of the identity and therefore central, so the free biquaternionic particle is scalar wave mechanics on the state module: the evolution is a central phase, the module factor is frozen, and every standard free result — dispersion, continuity, Gaussian spreading, Fresnel propagator — goes through unchanged.

**Symbols:** $\tilde p=-i\frac{1}{2\pi}\vec\nabla_\Phi$ the Hermitian momentum; $p$ its modulus; $m$ the mass; $\nu_\Phi$ the wave number; $\nu_m$ the mass frequency; $\omega$ the angular frequency; $f_{\mathrm{frq}}$ with $f_{\mathrm{frq}}$ the energy; $\theta_{\mathrm{pwp}}=2\pi\vec\nu_\Phi\cdot\vec r-\omega r'_t$ the plane-wave angle; $\xi$ the constant spinor; $\rho=2\mathrm{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)$ the density; $\langle\tilde\Xi\rangle_\natural=\tilde\Xi\tilde\Xi^{\natural}$ the biquaternion norm; $s_0$ the initial density width; $\tau$ the spreading time.

## The Load-Bearing Ideas

### 1. Centrality is the single structural fact

$\tilde p=\sum_{\imath}\vec e_{\imath} p_{\imath}$ with $p_{\imath}=-i\frac{1}{2\pi}\partial/\partial R_{\imath}$ is Hermitian, and its quaternion square is $\tilde p^{2}=-\sum_{\imath} p_{\imath}^{2}e_t=-p^{2}e_t$, the cross terms cancelling by antisymmetry of $\epsilon_{j\imath l}$ against the symmetric $p_jp_{\imath}$. Hence $H=\frac{p^{2}}{2m}e_t\in\mathbb{R}e_t\subset\mathbb{B}_\Psi$ is central: it commutes with every element, its exponential is a central $*$-unitary, and the free evolution acts on the state module as a scalar. Two features of the plane wave are consequences and not assumptions: the energy does not depend on $\xi$, so the two components are degenerate, and the phase is central, so it multiplies both components equally and generates no relative phase. The free particle is therefore scalar wave mechanics with a two-component kinematic doubling, not a spin.

### 2. Plane waves and the dispersion

With $\tilde\Xi_{\vec\jmath_\Phi}=\xi\exp(-i\theta_{\mathrm{pwp}})$ and constant $\xi$, the equation is satisfied for every $\xi$ provided $f_{\mathrm{frq}}=\frac{4\pi^{2}\nu_\Phi^{2}}{8\pi^{2}m}$, equivalently $\omega(2\pi\vec\nu_\Phi)=\frac{4\pi^{2}\nu_\Phi^{2}}{4\pi\nu_m}$. The momentum acts by left multiplication, $\tilde p\tilde\Xi_{\vec\jmath_\Phi}=h\vec\nu_\Phi\tilde\Xi_{\vec\jmath_\Phi}$ and $\tilde p\tilde p^{\natural}\tilde\Xi_{\vec\jmath_\Phi}=\frac{1}{4\pi^{2}}\nu_\Phi^{2}\tilde\Xi_{\vec\jmath_\Phi}$, so the two spinor components share one eigenvalue, because $h\vec\nu_\Phi$ is a real quaternion. The phase velocity is $v_{\mathrm{ph}}=\frac{\omega}{2\pi\nu_\Phi}=\frac{2\pi\nu_\Phi}{4\pi\nu_m}$ and the group velocity, the packet's and the classical velocity, is $\vec v_g=\frac{\partial\omega}{\partial2\pi\vec\nu_\Phi}=\frac{2\pi\vec\nu_\Phi}{\nu_m}=\frac{\vec p}{m}$. The wave four-vector $\tilde\Upsilon_\Phi=i\omega e_t+2\pi\vec\nu_\Phi$ lives in the material sector and its biquaternion norm is $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\omega^{2}+4\pi^{2}\nu_\Phi^{2}=4\pi^{2}\nu_\Phi^{2}(1-\frac{4\pi^{2}\nu_\Phi^{2}}{4\cdot4\pi^{2}\nu_m^{2}})$, spacelike for every $\nu_\Phi<2\nu_m$: the non-relativistic free particle never sits on the light cone, and it touches the N-null cone only at $\nu_\Phi=2\nu_m$, the relativistic limit.

### 3. Two norms, kept apart

| Norm | Definition | Behaviour on the states |
| --- | --- | --- |
| probability density | $\rho=2\mathrm{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)$ | real, positive definite |
| biquaternion norm | $\langle\tilde\Xi\rangle_\natural=\tilde\Xi\tilde\Xi^{\natural}$ | zero on the module |

On a box of side $L$ the normalised plane waves are $N_\Xi\exp(i\theta_{\mathrm{pwp}})\xi$ with $N_\Xi^{2}=\frac{1}{L^{3}}$ and $2\mathrm{Sc}(\xi^{\dagger}\xi)=1$, so the boxed density integrates to one; in the continuum $\int\mathrm{d}^{3}r\,2\mathrm{Sc}(\tilde\Xi_{\vec\jmath_\Phi}^{\dagger}\tilde\Xi_{\vec\jmath_2})=\delta^{(3)}(\vec\nu_\Phi-\vec\nu_2)$. For every nonzero module element the biquaternion norm vanishes, $\langle\tilde\Xi\rangle_\natural=0$. So the zero-divisor cone carries the states while the positive Hermitian form carries the probabilities. This is not a defect of the states but the algebraic statement that the algebra is not a division algebra.

### 4. Wave packets: a scalar envelope times a frozen spinor

Superposition holds because the equation is linear over $\mathbb{C}$ with central coefficients: $\tilde\Xi=\int\mathrm{d}^{3}\nu_\Phi\,\tilde\Xi_0(2\pi\vec\nu_\Phi)\exp(i\theta_{\mathrm{pwp}})$, and the evolution multiplies by $\exp(-i\omega r'_t)$ without touching the module element. If the initial condition factorises as $\tilde\Xi(0)=\Xi_0\,\xi$, then $\tilde\Xi(r'_t)=\Xi(r'_t)\xi$ for all times with $\Xi$ solving the scalar free Schrödinger equation: the module factor is frozen. The current is $J_{\imath}=\frac{1}{2\pi im}\mathrm{Sc}(\tilde\Xi^{\dagger}\partial_{\imath}\tilde\Xi-(\partial_{\imath}\tilde\Xi)^{\dagger}\tilde\Xi)$ with $\partial_{t'}\rho+\vec\nabla_\Phi\cdot\vec J=0$; for a plane wave $\vec J=\rho\vec v_g$, and for a general packet only where it is locally monochromatic. The Gaussian packet with $s_0$ the density width evolves exactly to width $s(r'_t)=s_0\sqrt{1+(\frac{r'_t}{2s_0^{2}2\pi\nu_m})^{2}}$ about a centre moving at $v_0$, spreading negligibly for $r'_t\ll\tau$ and linearly for $r'_t\gg\tau$ with $\tau=2s_0^{2}2\pi\nu_m$. The closed forms were checked against direct momentum-space quadrature to relative errors below $10^{-13}$, and the analytic density against the Gaussian to below $6\times10^{-16}$ at $r'_t=0$, $1.4$ and $2.7$ with $s_0=0.5$. Stationary phase gives $\vec r=\vec v_gr'_t$: the packet centre moves uniformly at the classical velocity.

### 5. The free propagator is central and composes

$G_{\mathrm{prop},0}=\int\mathrm{d}^{3}\nu_\Phi\exp(i\theta_{\mathrm{fre}})$ with $\theta_{\mathrm{fre}}=2\pi\vec\nu_\Phi\cdot\vec r-\frac{\nu_\Phi^{2}r'_t}{4\pi m}$ evaluates by the Fresnel integral to $(\frac{2\pi\nu_m}{2\pi ir'_t})^{3/2}\exp(\frac{im\lvert\vec r\rvert^{2}}{2r'_t/(2\pi)})$, a complex scalar times $e_t$: central, its phase the classical action divided by $\frac{1}{2\pi}$. It is a semigroup in time, by the Gaussian convolution $\int\mathrm{d}y\exp(A(x-y)^{2})\exp(By^{2})=\sqrt{\frac{-\pi}{A+B}}\exp(\frac{AB}{A+B}x^{2})$, verified numerically on a two-packet superposition to a relative error of order $10^{-14}$. Because it is central it commutes with every biquaternion, so it acts on the body of the field and multiplies the module by a scalar. The evolution operator $\tilde Q=\exp(-i\theta_{\mathrm{evo}})\,e_t$ is a central $*$-unitary, $\tilde U\tilde U^{*}=e_t$, but not a unit-norm rotor: the Lorentz rotor satisfies $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$, a different condition.

## Five-Sentence Summary

1. The free Hamiltonian is a scalar multiple of the identity, so the free evolution is central and the module factor is frozen.
2. Plane waves obey $f_{\mathrm{frq}}=\frac{4\pi^{2}\nu_\Phi^{2}}{8\pi^{2}m}$ with degenerate components and a spacelike wave four-vector below $2\nu_m$.
3. The probability density comes from the Hermitian form while the biquaternion norm vanishes on the states.
4. The Gaussian packet spreads exactly with time $\tau$ and its centre follows the classical velocity.
5. The propagator is a central Fresnel kernel that composes as a semigroup and is a $*$-unitary but not a unit-norm rotor.

## One-Sentence Version

The free biquaternionic particle is scalar wave mechanics because its Hamiltonian is central, and all the standard free results survive with the spinor frozen.

## What This Simplification Omits

- The derivation of the equation from the momentum operator; the box normalisation's algebra; the full stationary-phase argument; the discussion of what the form adds and the open questions on local complex structure, non-central free dynamics, second quantisation and the relativistic limit; the notation table and further reading.

Kept: the claim; the symbol list; the centrality argument; the dispersion and the two velocities with the wave four-vector's norm; the two-norm table; the packet with its width, spreading time and the $10^{-13}$ and $6\times10^{-16}$ checks; and the propagator with its $10^{-14}$ composition check.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis the packet's spinor factor is read against, and the projection read is the spin weight of the packet.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
