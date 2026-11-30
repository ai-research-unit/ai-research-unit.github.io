# __The Lagrangian and the Coupled Schrödinger Equation in Momentum Space (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-schrodinger-equation-in-momentum-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At fixed frequency the coupled action is the quadratic form of the coupled symbol $\sigma_{\mathrm{gco}}(\omega)=hf_{\mathrm{frq}}e_t-\tilde H_{\mathrm{gco},\Psi}$, the reality of that action is a term-by-term fact needing no cancellation, and the coupling is nothing but a translation: the symbol is a function of $\mathcal E=hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}$ and $\vec\pi=h\vec\nu_\Phi-q\vec A$ and of nothing else.

**Symbols:** $\tilde X$ the mode amplitude; $\omega$ the frequency; $f_{\mathrm{frq}}=\omega/2\pi$; $\vec\nu_\Phi$ the wave vector; $D_t=\partial_{t'}-\frac{2\pi iq\omicron_{\mathrm{pot}}}{h}$ and $D_\imath=\partial_\imath+\frac{2\pi iqA_\imath}{h}$ the covariant derivatives; $\sigma_{\mathrm{gco}}$ the coupled symbol; $\tilde H_{\mathrm{gco},\Psi}=(h_t-q\omicron_{\mathrm{pot}})e_t+i(\vec h_\Psi-q\vec A)$; $\mathcal E$ the shifted frequency invariant; $\vec\pi$ the mechanical momentum; $\Gamma$ the local phase function; $E$ the energy.

## The Load-Bearing Ideas

### 1. The fixed-frequency form is the coupled symbol

With $\tilde\Xi=e^{-i\omega t'}\tilde X$ and a constant connection, the density is $\mathrm{Sc}[\tilde X^{*}(hf_{\mathrm{frq}}e_t+q\omicron_{\mathrm{pot}}e_t-\tilde H_\Psi)\tilde X]=\langle\tilde X,\sigma_{\mathrm{gco}}(\omega)\tilde X\rangle$, because the spatial derivatives vanish on a constant amplitude and the covariant time derivative becomes a number. With a plane wave $\tilde\Xi=e^{-i\omega t'+2\pi i\vec\nu_\Phi\cdot\vec r}\tilde X_0$ instead, $(D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi)=(\nu_{\Phi,k}+\frac{qA_\imath}{h})^{2}\mathrm{Sc}(\tilde X_0^{*}\tilde X_0)$, so the form's value is the symbol times the mode's norm. Stationarity gives $\sigma_{\mathrm{gco}}\tilde X=0$, the companion's frequency-space equation, and on a solution the form is zero — the homogeneous quadratic form's property, not a statement about the energy. The substitution does not assume a constant connection; a varying connection makes the density a function of position and leaves only a reduction in time.

### 2. Reality is term by term, which is stronger than the free case

The antisymmetrised covariant kinetic density is real exactly when the root is anti-Hermitian, the covariant derivative's connection part being central and therefore unable to change the term's type. The gradient term is a sum of four moduli, $\mathrm{Sc}((D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi))=\sum_\imath\lvert(D_\imath\tilde\Xi)_\imath\rvert^{2}$, real and non-negative — a norm, and its positivity is what makes the kinetic energy positive. The potential term is real because $\omicron_{\mathrm{pot}}$ is, and it is the only term whose sign is not fixed. Each term is real on its own, so no cancellation is needed; a complex action would require a non-Hermitian coefficient or a complex $q$, and the licence excludes both. The local transformation cannot change the gradient term, since $\lvert D_\imath\tilde\Xi\rvert$ is unchanged under multiplication by an invertible element, which is why the covariance is exact and not up to a total derivative. What the section does not do: it does not compare the action's reality with the spectrum's.

### 3. The variation has no boundary term, and the symbol is the kernel

The mode form is quadratic in the amplitude with no derivative of it, so $\delta Q=\mathrm{Sc}[\delta X^{*}\mathcal S(\omega,2\pi\vec\nu_\Phi)X]$ with no integration by parts, no surface term and no boundary condition — a boundary term appears only when a derivative is varied, and the transform has replaced every derivative by a multiplier. Vanishing for every $\delta X^{*}$ forces $\mathcal S(\omega,2\pi\vec\nu_\Phi)X=0$ by the positivity argument: choose $\delta X^{*}$ equal to the bracket and the scalar part becomes a sum of squared moduli. So the fixed-frequency action's stationarity and the symbol equation are the same statement, exactly. The pole of the resolvent is the zero of the symbol; the shift $\omega\to\omega-q\omicron_{\mathrm{pot}}$, $\vec\nu_\Phi\to\vec\nu_\Phi-q\vec A$ moves the zero and does not deform it, and the pole stays simple because the symbol is first order in the frequency. Not claimed: that a zero is a bound state, or that the spectrum is bounded below — a zero of the form is a propagation condition and nothing more.

### 4. The Legendre transform is trivial and blind to the coupling

$\partial\sigma_{\mathrm{gco}}/\partial\omega=\frac{h}{2\pi}$ independent of $\omicron_{\mathrm{pot}}$, of $\vec A$ and of the Hamiltonian: the connection shifts the arguments and never the slope, because it does not depend on the frequency; with $2\pi\nu_t'=\omega/c$ the same slope reads $\frac{h}{2\pi}c$. $\frac{h}{2\pi}\neq0$, so the Legendre map is invertible and the variational problem has no constraint and no multiplier — the connection enters the density as a number, not as a Lagrange multiplier. $\partial^{2}\sigma_{\mathrm{gco}}/\partial\omega\partial\nu_{\Phi,k}=0$: frequency and wave vector are separated in the symbol, and that flatness is the constant-coefficient class's mark. The slope does not see $\vec\pi$: the mechanical momentum is a Noether momentum here and not a Legendre conjugate, the two notions coinciding only in a second-order theory.

### 5. Local invariance of the symbol, the translated symbol, and the energy

Under $\tilde\Xi\mapsto e^{\frac{2\pi iq\Gamma}{h}}\tilde\Xi$ with $\omicron_{\mathrm{pot}}\mapsto\omicron_{\mathrm{pot}}+\partial_{t'}\Gamma$ and $\vec A\mapsto\vec A-\vec\nabla_\Phi\Gamma$, a mode's phase moves as $\omega\mapsto\omega-\frac{q}{h}\partial_{t'}\Gamma$ and $2\pi\vec\nu_\Phi\mapsto2\pi\vec\nu_\Phi+\frac{q}{h}\vec\nabla_\Phi\Gamma$, and the four shifts cancel in $\sigma_{\mathrm{gco}}$ — verified over one hundred draws with constant $\Gamma$ to $8.9\times10^{-16}$.

| Invariant | Definition | What the symbol depends on |
| --- | --- | --- |
| $\mathcal E$ | $hf_{\mathrm{frq}}+q\omicron_{\mathrm{pot}}$ | the temporal slot |
| $\vec\pi$ | $h\vec\nu_\Phi-q\vec A$ | the spatial slots |

The two signs differ and must differ: the symbol's frequency shift is $+\frac{2\pi q\omicron_{\mathrm{pot}}}{h}$ while the mode's shift under a local transformation is $-\frac{2\pi q\partial_{t'}\Gamma}{h}$, because $\omicron_{\mathrm{pot}}$ and $\Gamma$ carry opposite signs. The coupled symbol is the free symbol at the shifted potential, $\sigma_{\mathrm{gco}}(\omega)=\sigma(\omega;\tilde H_\Psi-q\tilde A)$, and the shift cannot change the symbol's reality because $q\tilde A$ is real and adding a real element to a Hermitian one leaves it Hermitian. The energy is $E=-\langle\tilde X,\sigma_{\mathrm{gco}}(0)\tilde X\rangle$, which for a unit mode is $E=\frac{1}{2m}\lvert h\vec\nu_\Phi-q\vec A\rvert^{2}-q\omicron_{\mathrm{pot}}$, verified over one hundred draws with zero residual: bounded below exactly when the potential is, the bound being the parent's. The charge per mode is $\mathcal Q(\vec\nu_\Phi)=\frac{h}{2\pi}\mathrm{Sc}[X^{*}(\vec\nu_\Phi)X(\vec\nu_\Phi)]$ up to the parent's normalisation, Parseval's identity and nothing else; $E=0$ on a zero-frequency solution is a normalisation and not a physical claim.

## Five-Sentence Summary

1. The fixed-frequency coupled action is the quadratic form of the symbol $hf_{\mathrm{frq}}e_t-\tilde H_{\mathrm{gco},\Psi}$.
2. Its reality holds term by term, so a real connection and a Hermitian coefficient cannot produce a complex action.
3. The variation produces no boundary term and returns the symbol equation exactly.
4. The Legendre slope is $\frac{h}{2\pi}$ whatever the coupling, and frequency and wave vector stay separated.
5. The four local shifts cancel in the symbol, which therefore depends only on $\mathcal E$ and $\vec\pi$, with the energy its negative at zero frequency.

## One-Sentence Version

The coupled symbol is the free symbol with its arguments translated by the connection, invariant under the local shifts, with slope untouched and energy equal to minus its zero-frequency value.

## What This Simplification Omits

- The conventions and constant-coefficient licence; the zero-pole discussion beyond the identity; the operator-setting limits; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the fixed-frequency forms; the three reality checks; the variation without boundary term; the Legendre slope and mixed derivative; the local cancellation with its tolerance; the invariant table; and the energy and charge.
