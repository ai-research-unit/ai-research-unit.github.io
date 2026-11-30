# __The Coupled Schrödinger Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-coupled-schrodinger-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In every slot the connection is a central-imaginary number — $-\frac{2\pi iq}{h}\omicron_{\mathrm{pot}}$ in time and $+\frac{2\pi iq}{h}A_\imath$ in space — so it joins the phase bracket and nothing else: the scale, the boost and the rotor are untouched, the coupled flow is the free flow with $h_t\mapsto h_t-q\omicron_{\mathrm{pot}}$ and $\vec h_\Psi\mapsto\vec h_\Psi-q\vec A$, and the chart acquires exactly one redundant direction.

**Symbols:** $\varrho>0$ the scale; $\theta_{\mathrm{pha}}$ the phase, in a half-open interval of length $\pi$; $\theta_{\mathrm{rpd}}\ge0$ the rapidity; $\theta_{\mathrm{axr}}\in[0,2\pi]$ the rotor's angle; $\vec u_b$, $\vec u_r$ its unit axes; $\tilde U_{\Psi,b}=\exp(i\theta_{\mathrm{rpd}}\vec u_b)$; $\mathcal A_t=\tilde\Xi^{-1}\partial_{t'}\tilde\Xi$, $\mathcal A_\imath=\tilde\Xi^{-1}\partial_\imath\tilde\Xi$ the logarithmic derivatives; $D_t$, $D_\imath$ the covariant ones; $q$ the coupling; $\omicron_{\mathrm{pot}}$ and $\vec A$ the potentials; $\vec\pi$ the kinetic momentum; $\mathcal E$ the kinetic energy; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $Q$ the quantum potential; $\digamma_{\mathrm{flx}}$ the magnetic flux; $n$ the winding.

## The Load-Bearing Ideas

### 1. The connection joins one bracket, by type

The covariant logarithmic derivatives are $\mathcal A_{\mathrm{gco},t}=\mathcal A_t-\frac{2\pi iq}{h}\omicron_{\mathrm{pot}}$ and $\mathcal A_{\mathrm{gco},\imath}=\mathcal A_\imath+\frac{2\pi iq}{h}A_\imath$, and in each slot the addition is a scalar multiple of the identity, so it commutes with the field and needs no ordering decision. The four brackets of the free article are four algebraic types — real scalar, central imaginary, Hermitian, real vector — and the connection's addition is central imaginary in every slot, so it joins the phase bracket and cannot reach the scale, the boost or the rotor. For a central field, $\mathcal A_{\mathrm{gco},\imath}=\partial_\imath\ln\varrho+i(\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi q}{h}A_\imath)$ and $\mathcal A_{\mathrm{gco},t}=\partial_{t'}\ln\varrho+i(\partial_{t'}\theta_{\mathrm{pha}}-\frac{2\pi q}{h}\omicron_{\mathrm{pot}})$: the scale gradient is untouched and the phase gradients are translated. Multiplying by $\frac{h}{2\pi}$ gives the two invariants $\vec\pi=\frac{h}{2\pi}\nabla\theta_{\mathrm{pha}}-q\vec A$ and $\mathcal E=-\frac{h}{2\pi}\partial_{t'}\theta_{\mathrm{pha}}+q\omicron_{\mathrm{pot}}$, the kinetic momentum and the kinetic energy, each invariant term by term. For a general element the connection adds to the central-imaginary bracket's sum and cannot tell the phase rate from the boost's contribution apart.

### 2. The constant setting: two numbers and an axis shift

With constant $\tilde H_\Psi$ and constant connection the equation is the free one with $\tilde H_{\mathrm{gco},\Psi}=(h_t-q\omicron_{\mathrm{pot}})e_t+i(\vec h_\Psi-q\vec A)$, Hermitian and of the same form, with two real numbers changed — that is the whole of minimal coupling in a setting with no derivatives. The flow follows with letters changed: $\varrho$ and $\theta_{\mathrm{rpd}}$ stay constant; the phase advances at $\partial_{t'}\theta_{\mathrm{pha}}=-\frac{2\pi(h_t-q\omicron_{\mathrm{pot}})}{h}$, so a constant potential translates the frequency and does nothing else; every carried direction precesses at $\lvert\vec\Omega\rvert=\frac{2\pi\,2\lvert\vec h_\Psi-q\vec A\rvert}{h}$, so a constant vector potential translates the axis and changes the rate; and the density $n=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ and the charge density $qn$ are constant. The unshifted $\vec h_\Psi$ is the canonical momentum, the shifted one the kinetic momentum, the vector appearing in the precession rate. What the shift cannot do: change the rapidity, change the density's relation to $\varrho$, change the rotor's type, or turn a real-vector bracket into another type.

### 3. The operator setting: the covariant Madelung pair, with the quantum potential unchanged

For the central field the word collapses to scale, phase and sign, and the operator is $\hat H_{\mathrm{gco}}=\frac{\tilde{\vec\pi}^{2}}{2m}-q\omicron_{\mathrm{pot}}+\hat V$ with $\tilde{\vec\pi}=-i\frac{h}{2\pi}\nabla-q\vec A$. Varying the phase gives $\partial_{t'}\varrho^{2}+\vec\nabla_\Phi\cdot(\varrho^{2}\frac{\vec\nabla_\Phi S-q\vec A}{m})=0$, the free continuity equation with the kinetic momentum in place of the gradient; the real part gives $\partial_{t'}S+\frac{\lvert\vec\nabla_\Phi S-q\vec A\rvert^{2}}{2m}-q\omicron_{\mathrm{pot}}+Q=0$ with $Q=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Delta_\Phi\varrho}{\varrho}$ — the quantum potential unchanged, because it is built from the scale alone. The three changes from the free pair are the kinetic momentum in the kinetic term, the potential energy, and nothing else; $\mathcal E=-\frac{h}{2\pi}\partial_{t'}\theta_{\mathrm{pha}}+q\omicron_{\mathrm{pot}}$ is the kinetic energy and is invariant. The vorticity is $\vec\nabla_\Phi\times\vec v=\frac{q}{m}\vec B$, since the curl of a gradient vanishes: the canonical flow is irrotational exactly, the kinetic flow rotational exactly where the magnetic field is, and nowhere else.

### 4. The local transformation translates one coordinate

With $\digamma_{\mathrm{cph}}=\exp(\frac{2\pi iq\Gamma}{h})$ the field becomes $\digamma_{\mathrm{cph}}\tilde\Xi$, and because the unit is central it commutes with every invertible element, so $\varrho$, $\theta_{\mathrm{rpd}}$, $\tilde U_{\Psi,b}$ and $u_r$ are unchanged while $\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\Gamma$. Seven of the eight parameters are inert and one is translated by a function of the point: the symmetry group is a translation of one coordinate, and that is the polar form of the statement that it is the centre's $\mathrm U(1)$. The coupled chart therefore has one redundant direction, which the free chart did not have — a line of parameters, one for each $\Gamma$, along which the field and the connection together are unchanged; the rate statement remains invariant when read correctly, because $h_t$ is a property of the free element.

### 5. Flux and circulation

Let $\vec B=0$ in a region that is not simply connected and the field central there: the phase is single valued, so its gradient integrates to $hn$ around a loop with winding $n$, and the kinetic circulation is $\oint\vec v\cdot\mathrm{d}\vec l=\frac{hn+q\digamma_{\mathrm{flx}}}{m}$ with $\digamma_{\mathrm{flx}}=\oint\vec A\cdot\mathrm{d}\vec l=\int_\Sigma\vec B\cdot\mathrm{d}\vec S$. With $q$ the negative of the electric charge this is $\frac{hn-q\digamma_{\mathrm{flx}}}{m}$: the standard statement that a magnetic flux shifts every circulation quantum. The statement belongs to the operator setting, where a gradient exists; in the constant setting there is no loop and the vector potential acts as the shift of the rotor's axis. It does not need a weak connection, a slow field, or a field-free region — only $\vec B=0$ on $\Sigma$; where $\vec B\ne0$ the circulation is not quantized. Not claimed: no new solution and no new constant of motion — the frozen scale, frozen rapidity, phase rate and gap survive with shifted numbers and are not multiplied by the coupling.

## Five-Sentence Summary

1. The connection is central imaginary in every slot, so it joins the phase bracket and touches no other type.
2. In the constant setting the coupling shifts two numbers and the precession axis, and freezes nothing new.
3. In the operator setting the covariant Madelung pair appears with the quantum potential unchanged, and the kinetic flow is rotational exactly at the magnetic field.
4. The local transformation translates only the phase, giving the coupled chart one redundant direction.
5. Around a loop with no magnetic field the circulation is $\frac{hn+q\digamma_{\mathrm{flx}}}{m}$, shifted by the enclosed flux.

## One-Sentence Version

In the polar chart the connection is one central-imaginary addition to the phase bracket, so the coupled flow is the free flow with shifted numbers and one redundant direction.

## What This Simplification Omits

- The conventions; the comparison with the coupled Klein–Gordon spelling of the temporal slot; the sign check in full; the discussion of the two limits of the word; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the type argument with the two invariants; the constant-setting flow; the operator-setting pair, kinetic energy and vorticity; the local transformation's count; and the circulation formula with its conditions.
