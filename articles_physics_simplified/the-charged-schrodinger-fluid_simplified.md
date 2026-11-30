# __The Charged Schrödinger Fluid: The Vorticity Is the Magnetic Field (simplified)__

----> <a href="../articles_physics/the-charged-schrodinger-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupling does three things and no more: it joins the phase bracket only, so the density, the quantum potential and the stress are untouched; it turns the vorticity from zero into the field, $\vec\nabla_\Phi\times\vec v=\frac{\varkappa}{m}\vec B$ exactly, with no normalisation caveat and with the electric field never entering it; and it adds the Lorentz force $-\varkappa(\vec E+\vec v\times\vec B)$ to the acceleration law, whose vorticity has no dynamics of its own because its rate is Faraday's law $\partial_{t^{\prime}}\vec\omega=-\frac{\varkappa}{m}\vec\nabla_\Phi\times\vec E$, with no velocity in the statement.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ the central field with scale $\varrho$, phase $\theta_{\mathrm{pha}}$, branch $\varepsilon=\pm1$; $\rho_{\mathrm{num}}=\varrho^{2}$ the density, $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the action; $\varkappa$ the coupling, minus the electric charge $q$, $h$ the action quantum; the connection $\tilde A_\Phi=i(\omicron_{\mathrm{pot}}/c)e_t+\vec A$ with $\omicron_{\mathrm{pot}}$ the scalar potential and $\vec A$ the vector potential, $\vec B=\vec\nabla_\Phi\times\vec A$, $\vec E=-\vec\nabla_\Phi\omicron_{\mathrm{pot}}-\partial_{t^{\prime}}\vec A$; $\vec p_{\mathrm{can}}=\vec\nabla_\Phi S$ the canonical momentum, $\vec\pi=\vec\nabla_\Phi S-q\vec A$ the kinetic momentum, $\mathcal E$ the kinetic energy, $\vec v=\vec\pi/m$ the velocity with $m$ the mass, $\vec j=\rho_{\mathrm{num}}\vec v$ the current; $Q$ the quantum potential, $\sigma_{Q,ij}$ the quantum stress; $\vec\omega$ the vorticity, $\digamma_{\mathrm{flx}}=\oint\vec A\cdot\mathrm d\vec l$ the flux, $n$ the winding, $t^{\prime}$ the time; $\nu_m=\frac{mc}{h}$, $c$ the speed of light, $\gamma$ the time dilation factor; $\Gamma$ the gauge function, $h_t$ the free Hamiltonian functional.

## The Load-Bearing Ideas

### 1. The connection joins the phase bracket, by type

The covariant logarithmic derivative is $\tilde\Xi^{-1}D_{t^{\prime}}\tilde\Xi=\partial_{t^{\prime}}\ln\varrho+i(\partial_{t^{\prime}}\theta_{\mathrm{pha}}-\frac{2\pi\varkappa}{h}\omicron_{\mathrm{pot}})$ and $\tilde\Xi^{-1}D_\imath\tilde\Xi=\partial_\imath\ln\varrho+i(\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi\varkappa}{h}A_\imath)$, the addition being a central imaginary number with one place to go. So the scale and the density are invariant before any calculation, and the two invariant combinations are the kinetic momentum $\vec\pi=\vec\nabla_\Phi S-q\vec A$ and the kinetic energy $\mathcal E=-\frac{h}{2\pi}\partial_{t^{\prime}}\theta_{\mathrm{pha}}+\varkappa\omicron_{\mathrm{pot}}$. The coupling adds no fourth datum and one redundancy: the phase is translated by an arbitrary function and the potentials shift against it.

### 2. The pair is the free pair on two invariants

The substitution is the free one with the kinetic momentum in place of the gradient: $\frac{\partial S}{\partial t^{\prime}}+\frac{\lvert\nabla S-q\vec A\rvert^{2}}{2m}-\varkappa\omicron_{\mathrm{pot}}+Q=0$ and $\frac{\partial\rho_{\mathrm{num}}}{\partial t^{\prime}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\frac{\vec\nabla_\Phi S-q\vec A}{m})=0$, with $Q$ exactly the free article's. It is not the free pair with a force added: the magnetic term sits in the kinetic term and in the velocity, so it changes the kinematics as well as the acceleration. There are two momenta and one velocity — $\vec p_{\mathrm{can}}$ a gradient, $\vec\pi$ a gradient plus a potential, $\vec v=\vec\pi/m$ — and two proportional currents, so there is one conservation law.

### 3. The Euler equation is the Lorentz force, and the quantum force is charge-blind

With $\vec v=\vec\pi/m$, $\frac{\mathrm D\pi_i}{\mathrm Dt}=\frac{\partial\pi_i}{\partial t^{\prime}}+v_j\partial_j\pi_i=-\varkappa(\vec E+\vec v\times\vec B)_i-\partial_iQ$, and with $q=-\varkappa$ the right-hand side is $q(\vec E+\vec v\times\vec B)-\vec\nabla_\Phi Q$, the standard force. The quantum force is charge-blind: $\vec\nabla_\Phi Q$ carries $\varrho$ and its Laplacian and nothing else, so a charged and a neutral fluid with the same density have the same quantum force. The inertia is still $m$ with no factor of $\gamma$, because the flow variable is not normalised.

### 4. The vorticity is the field, with three consequences

$\vec\omega=\vec\nabla_\Phi\times\vec v=\frac{\varkappa}{m}\vec B$ while $\vec\nabla_\Phi\times\vec p_{\mathrm{can}}=0$: the canonical flow is irrotational and the kinetic flow is rotational exactly where the magnetic field is, and nowhere else. Consequence one: the fluid cannot rotate where the field is zero, so its rotation is a response and not a degree of freedom. Consequence two: the vorticity cannot carry a monopole, $\vec\nabla_\Phi\cdot\vec\omega=0$ identically. Consequence three: it has no dynamics of its own — $\partial_{t^{\prime}}\vec\omega=\frac{\varkappa}{m}\partial_{t^{\prime}}\vec B=-\frac{\varkappa}{m}\vec\nabla_\Phi\times\vec E$, which is Faraday's law and contains no velocity, so the Helmholtz transport, stretching and tilting has no independent content. The rank is two, and the electric field never enters, because a three-vector vorticity has no time-space components.

### 5. Circulation, and the ladder's ordering

Around a loop linking a nodal line, $\oint\vec v\cdot\mathrm d\vec l=\frac{hn+\varkappa\digamma_{\mathrm{flx}}}{m}$ with $n$ the winding, derived in one line from $\vec v=(\vec\nabla_\Phi S-q\vec A)/m$ and the single-valuedness of the phase: the flux shifts the circulation and does not quantise it, so the kinetic circulation is a multiple of $c/\nu_m$ exactly when $\varkappa\digamma_{\mathrm{flx}}$ is one too. The ladder orders the vorticity by equation order and by charge: zero for the Euler and free Schrödinger rungs, $\varkappa\vec B/m$ of rank two for this one, zero for the free Klein–Gordon, and $\mathrm dV=\frac{\varkappa}{m}F$ of rank four exactly where $\vec E\cdot\vec B\ne0$ for the charged Klein–Gordon. Two arrows run through the table: adding the charge turns a zero into the field's curl, and adding the second order turns a three-vector into a two-form. Not claimed: the density, quantum potential and stress are untouched and the stress still produces $-\rho_{\mathrm{num}}\partial_iQ$; no equation of state appears; and there is still one sheet, no sign and no antiparticle.

## Five-Sentence Summary

1. The connection is central imaginary in every slot, so it joins the phase bracket only, leaving the density and the scale invariant.
2. The pair is the free pair written on the kinetic momentum and kinetic energy, with the quantum potential unchanged.
3. The Euler equation becomes the Lorentz force plus the charge-blind quantum gradient, with inertia $m$ and no $\gamma$.
4. The vorticity is $\varkappa\vec B/m$ exactly, has rank two, cannot be a monopole, and its rate is Faraday's law with no velocity in it.
5. The circulation is $(hn+\varkappa\digamma_{\mathrm{flx}})/m$, so the flux shifts an already quantised winding rather than quantising it.

## One-Sentence Version

In the charged first-order rung the coupling enters only the phase, which turns the fluid's previously vanishing vorticity into the magnetic field itself — a quantity with no dynamics of its own, whose rate is Faraday's law — while the density, the quantum potential and the stress remain exactly the free fluid's.

## What This Simplification Omits

- The conventions restatement; the constant-setting rigid displacement; the ladder's interpretation as a count of what the flow can hold; the established-versus-interpretation section; the notation table and the further-reading list.

Kept: the claim; the symbol list; the phase-bracket typing; the pair on two invariants; the Lorentz force and charge-blind quantum force; the vorticity with its three consequences; and the circulation with the ladder's ordering and the not-claimed list.
