# __The Charged Schrödinger Fluid from the Polar Action: The Connection Shifts the Potential and Not the Continuity (simplified)__

----> <a href="../articles_physics/charged-schrodinger-fluid-equations-from-the-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connection reaches the phase bracket and no other, so continuity survives with the mechanical momentum in place of the canonical one, Madelung's quantum potential is unchanged letter for letter, and the vorticity identity is prior to the wave equation rather than a consequence of it.

**Symbols:** $ϙ$ the coupling with $q=-ϙ$; $\tilde A_\Phi=i\omicron_{\mathrm{pot}}e_t+\vec A$ the connection, $\omicron_{\mathrm{pot}}$ and $\vec A$ real; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iϙ\tilde A_\Phi$; $D_{t'}=\partial_{t'}-2\pi iϙ\omicron_{\mathrm{pot}}$; $D_\imath=\partial_\imath+2\pi iϙA_\imath$; $\vec\pi=\vec p-q\vec A$ the mechanical momentum; $\mathcal E=E-q\omicron_{\mathrm{pot}}$, the same charge in both slots; $\mathcal A_{\mathrm{gco},\imath}=\tilde\Xi^{-1}D_\imath\tilde\Xi$; $\varrho$ the scale with $\rho_{\mathrm{num}}=\varrho^{2}$; $\theta_{\mathrm{pha}}$ the phase, $S_{\tilde\Xi}=\frac{1}{2\pi}\theta_{\mathrm{pha}}$; $\theta_{\mathrm{rpd}}$ the rapidity; $\vec u_{\mathrm b}$ the boost axis; $V_{\mathrm{gco}}$ the shifted potential; $Q=-\frac{1}{4\pi^{2}}\Delta_\Phi\varrho/(2m\varrho)$.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. The connection is central and has one place to go

The action is $S=\int\mathrm{d}t'\mathrm{d}^{3}x\,\mathrm{Sc}[\frac{i}{4\pi}(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi)-\frac{1}{8\pi^{2}\nu_m}\sum_\imath(D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi)+ϙ\omicron_{\mathrm{pot}}\tilde\Xi^{*}\tilde\Xi]$. Because $\mathcal A_{\mathrm{gco},\imath}=\mathcal A_\imath+2\pi iϙA_\imath$ and the addition is a central imaginary number, the four-type bracket has exactly one place for it: it joins the phase rate and reaches neither the scale, nor the boost, nor the rotor. In the constant setting the whole coupling is one substitution in the potential, $V_{\mathrm{gco}}=(h_t-ϙ\omicron_{\mathrm{pot}})\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}((\vec h_\Psi-q\vec A)\cdot\vec u_{\mathrm{b}})$.

### 2. The phase's equation is covariant continuity with the mechanical velocity

The Euler–Lagrange equation $D_{t'}\frac{\partial\mathcal L}{\partial(D_{t'}\theta_{\mathrm{pha}})}+\sum_\imath D_\imath\frac{\partial\mathcal L}{\partial(D_\imath\theta_{\mathrm{pha}})}=0$ gives, on the central class, $\partial_{t'}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0$ with $\vec v=\frac{\vec\nabla_\Phi S_{\tilde\Xi}-q\vec A}{m}=\frac{\vec\pi}{m}$. Three warrants: continuity survives the coupling, because the connection enters the phase's coefficients and the equation is a divergence of those coefficients, so the coupling cannot destroy it. The velocity is the mechanical momentum, not the canonical one, because the phase's gradient appears only in the combination $\vec\nabla_\Phi\theta_{\mathrm{pha}}+2\piϙ\vec A$. And the equation is chargeless: nothing in it refers to $ϙ$ except through $\vec v$, and $\vec v$ is what the flow is — a reader expecting a source term in continuity will not find one.

### 3. The scale's equation keeps Madelung's quantum potential, and guidance is bent

Varying $\varrho$ gives $\mathcal E+\frac{\vec\pi^{2}}{2m}+V+Q=0$ with $Q=-\frac{1}{4\pi^{2}}\frac{\Delta_\Phi\varrho}{2m\varrho}$, Madelung's letter for letter. $Q$ is charge-blind because its dependent part comes from the scale's gradient energy $\frac{1}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$, which the central connection does not touch; the objection that a covariant derivative on $\varrho e^{i\theta}$ produces a $\varrho\vec A$ term is correct, and that is the quadratic term of the action, not part of $Q$. The coupling does bend the guidance: the flow is the mechanical momentum over the mass, the mechanical momentum is the canonical one minus $q\vec A$, so the coupling bends the flow and leaves the potential and the quantum potential as they were.

### 4. The frame is untouched, and the vorticity reads the connection

The four vanishing momenta are the free article's four, because the phase coefficient they are read from is untouched; the frame's equations keep the free form with $V$ replaced by $V_{\mathrm{gco}}$. The one genuinely new derivation: the velocity is a shifted gradient, so $\vec\nabla_\Phi\times\vec v=-\frac{q}{m}\vec\nabla_\Phi\times\vec A=\frac{\varkappa}{m}\vec B$ with $\varkappa=-q$, because the curl of a gradient vanishes identically. This is not a consequence of the wave equation: it uses the definition of the velocity, which the action fixes through the coefficient of the phase's gradient. And it does not give the vorticity's rate: $\partial_{t'}\vec\omega=-\frac{\varkappa}{m}\vec\nabla\times\vec E$ is Faraday's law, needing the connection to be a field obeying Maxwell's equations, whereas the action here treats the connection as external.

### 5. The vorticity is the field, and it has no dynamics of its own

$\vec\omega=\varkappa\vec B/m$ has three consequences, all constraints. **The fluid cannot rotate where the field is zero**, so rotation is a response and not a degree of freedom. **$\vec\omega$ is a curl, so $\vec\nabla\cdot\vec B=0$ follows kinematically** — the chart cannot carry a monopole, and that is a statement about the velocity, not about Maxwell. And with Maxwell the rate is Faraday's law, $\partial_t\vec\omega=-(\varkappa/m)\vec\nabla\times\vec E$, **containing no velocity**: the Helmholtz transport, stretching and tilting have no independent content, so what looks like missing vortex dynamics is the field's own law read on a derived quantity.

### 6. Circulation: quantised always, flux-shifted

$\oint\vec v\cdot\mathrm d\vec l=(hn+\varkappa\digamma_{\mathrm{flx}})/m$. The **canonical** circulation is $hn$ **always**; the **kinetic** one is a multiple of $h/m$ only where the flux vanishes on a spanning surface. **The flux shifts the circulation and does not quantise it.** The argument needs only one single-valued phase — no weak field, no slow flow, no condensate — which is why a single particle and a superfluid share it. **Aharonov–Bohm and the fluxoid are one identity read twice**: local invisibility, loop visibility.

### 7. The rank ladder: what the flow can hold

Rank is the count of what the flow can hold: Euler $0$, Schrödinger $0$, **charged Schrödinger $2$** (a curl's worth), Klein–Gordon $0$, **charged Klein–Gordon $4$ iff $\vec E\cdot\vec B\neq0$** (the whole two-form). Two independent arrows: **adding charge** turns a zero into the field's curl, **adding second order** turns a three-vector into a two-form and lets the electric half in. Neither implies the other, and the table shows all four combinations except the last.

### 8. The constraint count gains one redundancy, and it is the charge

Four momenta still vanish identically and the Hessian is degenerate in four directions, but a fifth direction appears — the phase: the local transformation translates $\theta_{\mathrm{pha}}$ and leaves the other seven parameters alone, so field and connection together are unchanged along it. The momentum conjugate to that redundant direction is $-\frac{1}{2\pi}\rho_{\mathrm{chg}}$, and the charge is the source the connection's own equation needs: the redundant direction of the chart is the charge. Honestly counted: the free system has four constraints and no redundancy, the coupled system four constraints and one redundancy, the difference being one, the phase, where the connection sits. Noether: the phase shift gives the charge current $\tilde J_\Phi=\rho_{\mathrm{num}}\vec\pi/m$ on the central class; translation gives the stress, changed in two ways by the coupling; and there is no spin current, since the rotor's momentum vanishes and the coupling cannot change a zero.

## What the Article Does Not Claim

No new equation: the four fluid equations — continuity, guidance, vorticity and the frame's transport — are the free article's, with covariant letters, and the polar companion's closure argument is repeated, not extended. The connection is external throughout; whether varying the functional with respect to $\tilde A_\Phi$ reproduces the Maxwell equation with the phase current as source is left open, as is whether the operator-setting frame gradients acquire a connection term of their own — the type argument says they cannot, since the connection is central. What is added is status, not content: the vorticity identity is an identity of the chart rather than a theorem about solutions, and the quantum potential is charge-blind because the connection is central.

## Five-Sentence Summary

1. The connection is a central imaginary addition with one place to go, the phase rate.
2. Continuity survives with the mechanical momentum as the velocity and no charge source term.
3. The quantum potential is unchanged, while the guidance flow is bent by the mechanical momentum.
4. The frame is untouched, and the vorticity is the magnetic field by the vanishing of a curl of a gradient.
5. The coupled chart gains one redundancy, the phase, whose conjugate momentum is the charge.

## One-Sentence Version

Charged Schrödinger fluid equations from the polar action are the free ones with the mechanical momentum, the shifted potential, a charge-blind quantum potential, and a vorticity identity that precedes the equation.

## What This Simplification Omits

- The conventions restatement; the full slot-by-slot bracket computation; the metrical remarks; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the action and the central addition; covariant continuity with its three warrants; the scale equation and charge-blindness with the objection; the vorticity derivation and its limits; the constraint count, the charge, the Noether statement and the no-spin statement.
