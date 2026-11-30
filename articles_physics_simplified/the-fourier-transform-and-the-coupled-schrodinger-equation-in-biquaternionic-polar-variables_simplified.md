# __The Fourier Transform and the Coupled Schrödinger Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-coupled-schrodinger-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The transform multiplies by the central unit $e^{-i\theta_{\mathrm{pwp}}}$ and the local transformation multiplies by the central unit $\digamma_{\mathrm{cph}}$, so the two commute and the transform is covariant in one line — while the central connection occupies exactly one of the word's four brackets, adding a real number to the phase's rate and nothing else.

**Symbols:** $\omega$ the frequency; $f_{\mathrm{frq}}$ with $hf_{\mathrm{frq}}$ the energy; $\vec\nu_\Phi$ the wave vector; $q$ the coupling; $\omicron_{\mathrm{pot}}$ and $\vec A$ the potentials; $\Gamma$ the local angle; $\digamma_{\mathrm{cph}}=e^{2\pi iq\Gamma/h}$; $\theta_{\mathrm{pwp}}=\omega t'-2\pi\vec\nu_\Phi\cdot\vec r$; $\vec\pi=\frac{h}{2\pi}\nabla\theta_{\mathrm{pha}}-q\vec A$; $\mathcal E=-\frac{h}{2\pi}\partial_{t'}\theta_{\mathrm{pha}}+q\omicron_{\mathrm{pot}}$; $\tilde H_{\mathrm{gco},\Psi}=(h_t-q\omicron_{\mathrm{pot}})e_t+i(\vec h_\Psi-q\vec A)$; $\rho_{\mathrm{chg}}$ the charge density.

## The Load-Bearing Ideas

### 1. Both operations are central multiplications, so the transform is covariant

$\int\mathrm{d}t'\,e^{i\omega t'}(\digamma_{\mathrm{cph}}\tilde\Xi)=\digamma_{\mathrm{cph}}\int\mathrm{d}t'\,e^{i\omega t'}\tilde\Xi$: a locally transformed field has a locally transformed transform, with the same $\Gamma$ and the same unit, and no link variable and no Jacobian appear. The reason is the centrality and not the constancy of $\Gamma$. In the chart the same line reads: the kernel's word has $\theta_{\mathrm{pha}}=\theta_{\mathrm{pwp}}$ and nothing else, the group factor has $\theta_{\mathrm{pha}}=\frac{2\pi q\Gamma}{h}$ and nothing else, and two elements that each carry one coordinate commute because a central unit is a function of the phase alone.

### 2. The connection occupies one bracket and three are untouched

The covariant temporal bracket is $\frac{h}{2\pi}\partial_{t'}\theta_{\mathrm{pha}}\mapsto hf_{\mathrm{frq}}$ with the connection adding $q\omicron_{\mathrm{pot}}$: a real number added to a real number. The connection is central in every slot, so it cannot reach the scale's rate, the boost connection or the rotor connection: one addition and three zeros. That is the sharpest statement of what a central connection can do, and the frequency-space form of the symmetry group's translation of one coordinate. The spatial slots shift the wave vector and change the symbol's type no more than the temporal one does, so the connection's whole effect on the symbol is a shift. A sign check: the invariant $\mathcal E$ equals $hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}$ for a mode, so the symbol's frequency argument is the kinetic energy.

### 3. The symbol is a model of the bracket, exact only when the bracket is constant

$\partial_{t'}\theta_{\mathrm{pha}}$ is a function of $t'$, and its product with $\frac{h}{2\pi}$ is the field's local frequency; the symbol is that number read at one frequency. For a plane wave the bracket is constant, the symbol exists, and the equation reduces to the algebraic relation $hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}=\lvert h\vec\nu_\Phi-q\vec A\rvert^{2}/(2m)$; nothing is dropped. The varying case has no symbol: an invertible element whose phase is $\theta=\omega_0t'+\frac12\alpha t'^{2}$ has bracket $\omega_0+\alpha t'$, and its transform is not supported at one frequency — the spread on a grid of sixty-four points measures the removal and is not a correction to the model. So the model's domain is the constant bracket, which is the companion's licence of constant coefficients. It keeps the bracket's value and loses its trajectory: a symbol can say what the local frequency is, never how it varies.

### 4. The eigenvalue pair, with the two shifts

With $\tilde H_{\mathrm{gco},\Psi}=(h_t-q\omicron_{\mathrm{pot}})e_t+i(\vec h_\Psi-q\vec A)$ the eigenvalues are $h_t-q\omicron_{\mathrm{pot}}\pm\lvert\vec h_\Psi-q\vec A\rvert$, each twice: the scalar potential translates the pair and the vector potential changes its spacing. The two rates follow: the phase runs at $-(h_t-q\omicron_{\mathrm{pot}})\frac{2\pi}{h}$ and the rotor's angle at $\frac{2\pi\,2\lvert\vec h_\Psi-q\vec A\rvert}{h}$. The numbers: with $\lvert\vec h_\Psi\rvert=0.616441$ the free gap is $1.232882$; with $q\vec A=(0.35,0.25,0)$ it is $1.503329$; with $q\omicron_{\mathrm{pot}}=0.4$ alone it stays $1.232882$ and the phase's rate moves by $-0.400000$. Read invariantly the pair is $\mathcal E_0\pm\lvert\vec\pi_0\rvert$ for a mode, so it is a function of the two invariants — but it does not carry the rotor's axis, which the vector potential shifts: the gap is read and the axis is frame data.

### 5. The invariants are not functionals of the symbol

The symbol is one fixed function of $(\omega,\vec\nu_\Phi)$ once the connection and the mass are fixed, the same for every field; the invariants $\vec\pi$ and $\mathcal E$ are properties of the field at each point. The example: two modes with $\frac{h}{2\pi}k=1$ and $\frac{h}{2\pi}k=3$, a connection with $qA=0.5$, and two superpositions — weights $(0.9,0.1)$ give mean mechanical momentum $0.9\times1.5+0.1\times3.5=1.700$, weights $(0.5,0.5)$ give $2.500$. So the symbol cannot carry the invariants as functionals; it carries their values at one mode, that is the mode's label, and their integrals are the Noether charges. The transform diagonalises the charges and does not determine the invariants. With a constant background the dependence terminates by itself, $\sigma_{\mathrm{gco}}=\sigma_{\mathrm{free}}+\rho_{\mathrm{chg}}\omicron_{\mathrm{pot}}-\frac{1}{m}\rho_{\mathrm{chg}}2\pi\vec\nu_\Phi\cdot\vec A-\frac{\rho_{\mathrm{chg}}^{2}}{2m}\lvert\vec A\rvert^{2}$: linear in $\omicron_{\mathrm{pot}}$, linear and quadratic in $\vec A$, no higher term, so the "semiclassical" phase $-\frac{2\pi\mathcal E t'}{h}$ is exact and there is no small parameter.

## Five-Sentence Summary

1. The transform and the local transformation commute because both are central multiplications, which makes the transform covariant without a link variable.
2. The connection adds a real number to the phase's rate and leaves the other three brackets at zero.
3. The symbol is a faithful model of a constant bracket and has no existence for a varying one.
4. The eigenvalue pair is $h_t-q\omicron_{\mathrm{pot}}\pm\lvert\vec h_\Psi-q\vec A\rvert$, with the scalar potential translating and the vector potential widening.
5. The invariants are field data and not functionals of the symbol, whose background dependence terminates because the background is constant.

## One-Sentence Version

In the polar chart the coupled Fourier transform is one central multiplication, the connection touches one bracket, and the symbol is exact precisely when the bracket is constant.

## What This Simplification Omits

- The conventions' restatement of the slots; the sign conventions of the two potentials; the caution about $\vec\nu_\Phi$ versus mechanical momentum; the limits and open questions; the notation table and further reading.

Kept: the claim; the symbol list; the commutation with its chart reading; the one-bracket count; the model and its failing domain with the sixty-four-point grid; the eigenvalue pair with all three numerical values; and the invariants-versus-symbol example.
