# __The Path Integral and the Dirac Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-dirac-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Read in the complete polar word, the companion's worldline integrand is degenerate — every path has scale one, no boost, and a rotor that is only a sign — while the kernel that the sum of paths produces carries all four factors: its scale is the van Vleck determinant, its angle is the classical action plus a Maslov constant in position space but only the label $0$ or $\pi/2$ in momentum space, its rotor is the spin transport composed with the mass reversal, and its boost is the classical frame reversed — and the word does not compose, so the polar form is a reading of the kernel, not a composition law.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the word, with $\varrho$ the scale, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ the angle, $\tilde U_{\Psi,\mathrm b}$ the boost of rapidity $\theta_{\mathrm{rpd}}$ and axis $\vec u_{\mathrm b}$, $\tilde u_{\mathrm r}$ the rotor of angle $\theta_{\mathrm{axr}}$ and axis $\vec u_{\mathrm r}$; $\theta_{\mathrm{act}}=2\pi S[x,\tilde\Xi]/h$ the action angle; $\mathcal S_L=\frac{\tilde\Upsilon_\Phi-2\pi i\nu_m}{4\pi^2\nu_m^2+\langle\tilde\Upsilon_\Phi\rangle_\natural}$ and $\mathcal S_R$ its $\natural$-conjugate, with $\tilde\Upsilon_\Phi=\tilde P_\Phi/h=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ and $\langle\tilde\Upsilon_\Phi\rangle_\natural=N/(h^2/4\pi^2)$; $\mathrm{Sc}$ the coefficient of $e_t$; $A_{\mathrm{wkb}}$ the van Vleck determinant; $D$ the transport element; $d$ the number of integrated directions; $T$ the proper time.

## The Load-Bearing Ideas

### 1. The weight of one path is central and of scale one

The integrand carries $we_t=e^{i\theta_{\mathrm{act}}}e_t$, central because both factors are, and $*$-unitary because $w^{*}=1/w$. For real $\theta_{\mathrm{act}}=\theta_{\mathrm{pha}}+\pi n$ with $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ and $n\in\mathbb Z$, its word is $\varrho=1$, $\tilde U_{\Psi,\mathrm b}=e_t$, $\tilde u_{\mathrm r}=(-1)^ne_t$: the quaternionic norm of a central phase is $e^{2i\theta_{\mathrm{act}}}$ and its principal root $e^{i\theta_{\mathrm{pha}}}$ has modulus one, the star square $ww^{*}=e_t$ forces the boost to be $e_t$, and the rotor absorbs the sign.

The reduction is not a formality: an action whose angle exceeds a quarter turn in magnitude does not enter the angle, and the excess becomes a sign in the rotor.

Where the eight parameters sit:

| parameter | in the weight $e^{2\pi iS/h}e_t$ | in the spin factor $\mathcal F[x]$ | in the prefactor |
|---|---|---|---|
| scale $\varrho$ | $1$ on every path | the factor's own scale | $A_{\mathrm{wkb}}$, the fluctuation determinant |
| angle $\theta_{\mathrm{pha}}$ | $\frac{2\pi S}{h}$ reduced modulo $\pi$ | the factor's own angle | the Maslov constant |
| rapidity $\theta_{\mathrm{rpd}}$, axis $\vec u_{\mathrm b}$ | $0$, and no axis | absent | the classical frame |
| rotor angle $\theta_{\mathrm{axr}}$, axis $\vec u_{\mathrm r}$ | $0$ or $2\pi$, and no axis | the factor's own rotor | the transport rotor |

The table is about placement, not values: the scale sits in the measure, the rotor in the spin factor, the phase in the weight. A path has no boost, because the worldline's tangent is a four-velocity of $\mathbb B_\Phi$. The kernel's amplitude is therefore a property of the measure and not of the integrand.

### 2. The kernel's word in momentum space

The denominator of $\mathcal S_L$ is central and real off the mass shell, so it multiplies the scale, shifts the angle and does nothing else; the numerator carries the frame, with $\langle\tilde\Upsilon_\Phi-i\nu_m\rangle_\natural=|\vec\nu_\Phi|^2-(\nu_t^{\prime}-\nu_m)^2$, indefinite — positive far above the mass shell and negative just below it.

The kernel's angle, half the argument of a real number, is therefore one of two values and not a dynamical phase: $0$ or $\pi/2$, fixed by the sign of the numerator's norm times the sign of the denominator — in momentum space the free Dirac kernel carries no action phase, its angle is a label of a region and not a time. The rest of the word: scale $||\vec\nu_\Phi|^2-(\nu_t^{\prime}-\nu_m)^2|^{1/2}/|\nu_m^2+\langle\tilde\Upsilon_\Phi\rangle_\natural|$; the frame's rapidity with the axis reversed; and a rotor non-trivial in $100$ of $100$ samples, fixed by the mass reversal composed with the frame.

On the mass shell $\tilde\Upsilon_\Phi=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$ and the numerator factors exactly: $\tilde\Upsilon_\Phi-i\nu_m=2\nu_m\sinh\frac{\theta_{\mathrm{rpd}}}{2}\tilde U_{\Psi,\mathrm b}^{-1}\vec u_{\mathrm b}$ with $\langle\tilde\Upsilon_\Phi-i\nu_m\rangle_\natural=4\nu_m^2\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}$, checked to $4\times10^{-15}$ over one hundred boosts. The scalar factor vanishes at rest, where $\tilde\Upsilon_\Phi-i\nu_m=0$ and the word of the numerator does not exist — the rest-frame singularity and not a defect of the reading.

The two bilinears each see half the word:

| bilinear | value | what it reads | what it cannot see |
|---|---|---|---|
| $\langle\mathcal S_L\rangle_\natural=\mathcal S_L\mathcal S_L^{\natural}$ | central, $\rho_{\mathrm{num}}e^{2i\theta_{\mathrm{pha}}}$ | the scale and twice the angle | the boost, the rotor |
| $2\,\mathrm{Sc}(\mathcal S_L^{*}\mathcal S_L)$ | real | the scale and the boost | the angle, the rotor |

Both are exact: right multiplication by a rotor leaves the quaternionic norm unchanged, because the norm multiplies, and leaves the Hermitian norm unchanged, because the scalar part is invariant under conjugation by a unit — the path-integral form of the parent's separation of frame and spin.

### 3. Where the word fails: the massless kernel

With $\nu_m=0$ the components are the two gradients applied to the scalar kernel $1/\langle\tilde R_\Phi\rangle_\natural$, using $\tilde\nabla_\Phi\frac{1}{\langle\tilde R_\Phi\rangle_\natural}=-2\frac{\tilde R_\Phi}{\langle\tilde R_\Phi\rangle_\natural^2}$ and its conjugate, checked by finite differences to $6\times10^{-6}$ over one hundred positions, so $\mathcal S_L\propto\frac{\tilde R_\Phi}{\langle\tilde R_\Phi\rangle_\natural^2}$ and $\mathcal S_R\propto\frac{\tilde R_\Phi^{\natural}}{\langle\tilde R_\Phi\rangle_\natural^2}$ up to the standard normalisation.

The first's norm is $\langle\tilde R_\Phi\rangle_\natural^{-3}$, so its scale is $|\langle\tilde R_\Phi\rangle_\natural|^{-3/2}$ and its angle is $0$ on a spacelike separation and $\pi/2$ on a timelike one. Its rotor is the frame of the separation, decided by the regime: a $\pi$ rotation about $\vec r/|\vec r|$ on a spacelike separation, checked to $2\times10^{-16}$ over one hundred displacements, and a sign on a timelike one. The singular locus of the massless kernel is the failure set of the word: $\langle\tilde R_\Phi\rangle_\natural=0$ is the light cone, the zero-divisor cone of $\mathbb B_\Phi$, where $N=0$ and the word does not exist. What the mass changes is the axis of the rotor, not its presence.

### 4. The semiclassical word

For small $\frac{h}{2\pi}$ the integral is dominated by the classical path and the Gaussian fluctuations give the van Vleck factor, which is the scale: $\mathcal S(x_f,x_i)\approx A_{\mathrm{wkb}}e^{2\pi iS_{\mathrm{cl}}/h}D$ with $A_{\mathrm{wkb}}=|\det\frac{\partial^2S_{\mathrm{cl}}}{\partial x_i\partial x_f}|^{1/2}$ — a positive number multiplying an element, and the scale of a product is the product of the scales.

The angle in position space is the classical action over $\frac{h}{2\pi}$ plus a constant: the stationary phase of the Fourier integral puts the momentum on the shell and parallel to the separation, so the exponent is $2\pi S_{\mathrm{cl}}/h$ with $S_{\mathrm{cl}}$ the free particle's action. The rotor's statement needs its scope fixed: in the free case the spin factor is the unit, so the transport is trivial, yet the exact free kernel's word has a non-trivial rotor — a $\pi$ rotation about the boost axis; what survives is the identification with a field, where the spin factor is not the unit, its classical value is a genuine transport, and the kernel's rotor is that transport composed with the fixed reversal. In one sentence: the interacting kernel's rotor is the transport composed with the mass reversal, the free kernel's rotor is the mass reversal alone, and the integrand's rotor is the transport alone.

The boost is the classical frame: for $\tilde\Upsilon_\Phi=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$ the word of $\mathcal S_L$ has rapidity $\theta_{\mathrm{rpd}}$ and the axis reversed, since a positive central scalar changes neither boost nor rotor; the check over one hundred boosts gives the frame's inverse to $3\times10^{-14}$. The reversal is not an accident of the sample and not a convention: it is the reversal the mass forces.

### 5. The two Maslov constants

A $d$-dimensional Fresnel integral gives $\int_{\mathbb R^d}\exp(-i\digamma_{\mathrm{prm}}\sum_\imath x_\imath^2)d^dx=(\frac{\pi}{i\digamma_{\mathrm{prm}}})^{d/2}$ with $\digamma_{\mathrm{prm}}=\frac{1}{4\frac{h}{2\pi}T}$, so each integrated direction contributes a quarter turn backwards and the constant is $\arg(i^{-d/2})=-d\pi/4$ — $-\pi/4$ in one dimension, checked numerically on a truncated interval, and $-1$ in four dimensions, the worldline's count. The count $d$ is the count of integrated directions, not the dimension of the algebra: the Dirac worldline is a curve in the four-dimensional material sector.

The rotor adds a second constant, and it is a sign: $\exp(\frac{\theta_{\mathrm{axr}}}{2}\vec u)$ is $-e_t$ at $\theta_{\mathrm{axr}}=2\pi$ and $+e_t$ at $4\pi$, so the units double cover the rotations and the lift fixes the sign. It is not a continuous phase and not a Berry phase: it is the sign of a lift, and the double cover alone fixes it.

### 6. The word does not compose

At a point two of the four factors compose: the quaternionic norm multiplies, $N(AB)=N(A)N(B)$, so scales multiply and angles add modulo $\pi$, checked over one hundred random pairs to $4\times10^{-14}$; the boost and the rotor do not multiply. At the composition of two kernels even the scale and the angle fail, because the composition is an integral over the intermediate point and the word of an integral is not the integral of the words — the angle of a sum of phases is the argument of the sum. What restores the law is stationary phase, and only at leading order: at small $\frac{h}{2\pi}$ the intermediate integral is dominated by the stationary point, the two actions add along the classical path, and the two van Vleck factors multiply.

What the polar reading adds: the weight's degeneracy, the kernel's four factors with the momentum-space angle fixed by the side of the shell, the on-shell numerator factorisation and its vanishing at rest, the massless rotor as the frame of the separation, the failure set at the zero-divisor cone, the two constants, and the transport statement with its scope. What it does not add: no second integral, no prediction, no measure, and no closure of the fermionic statistics.

## Five-Sentence Summary

1. Every path's weight is central with scale one, no boost, and a rotor equal to a sign, so the kernel's amplitude is a property of the measure.
2. In momentum space the kernel's angle is only $0$ or $\pi/2$, its scale is the numerator norm over the denominator, its boost is the frame's reversed, and its rotor is non-trivial in $100$ of $100$ samples.
3. On the shell the numerator factors as $2\nu_m\sinh(\theta_{\mathrm{rpd}}/2)\tilde U_{\Psi,\mathrm b}^{-1}\vec u_{\mathrm b}$ and vanishes at rest, and the massless kernel's word fails exactly on the light cone.
4. Semiclassically the scale is the van Vleck determinant, the angle is the action plus $-d\pi/4$, the rotor is the transport composed with the mass reversal, and the boost is the classical frame.
5. The word does not compose, so the polar form reads the kernel rather than supplying a composition law.

## One-Sentence Version

In polar variables the worldline weight degenerates to scale one with a sign rotor while the kernel's four factors encode the van Vleck scale, the action-or-label angle, the transport-and-reversal rotor and the reversed classical boost, and the word fails to compose.

## What This Simplification Omits

- The proofs of the propositions, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the weight's centrality and $*$-unitarity; the word of a central phase with $\varrho=1$, $\tilde U_{\Psi,\mathrm b}=e_t$ and $(-1)^n$; the quarter-turn reduction and the sign residue; the four-row parameter placement table with measure/spin-factor/prefactor; the no-boost statement; the momentum-space denominator and the indefinite numerator norm; the $0$-or-$\pi/2$ angle with both sign sources and the label-not-time reading; the scale, frame and $100$-of-$100$ rotor entries; the on-shell factorisation with $4\times10^{-15}$; the rest-frame vanishing; the two-bilinear table with both blindnesses and the rotor invariance; the massless gradient identity at $6\times10^{-6}$; the massless scale, angles $0$ and $\pi/2$, and rotor $\pi$ at $2\times10^{-16}$; the light cone as zero-divisor cone; the mass changing only the axis; the van Vleck scale and the four vanishing momenta count; the action angle at the saddle; the rotor scope with the free-case narrowing and the one-sentence version; the boost proposition at $3\times10^{-14}$ and the mass-forced reversal; the Fresnel constant $\arg(i^{-d/2})=-d\pi/4$ with $-\pi/4$ and $-1$; the $d$-versus-algebra distinction; the double-cover sign and its non-Berry status; $N(AB)=N(A)N(B)$ at $4\times10^{-14}$; the failure at kernel composition; the stationary-phase restoration; and the adds/does-not-add ledger.
