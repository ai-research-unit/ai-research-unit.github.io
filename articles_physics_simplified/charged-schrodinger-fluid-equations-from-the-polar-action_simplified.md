# __The Charged Schrödinger Fluid from the Polar Action: The Connection Shifts the Potential and Not the Continuity (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics/charged-schrodinger-fluid-equations-from-the-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The connection reaches the phase bracket and no other, so continuity survives with the mechanical momentum in place of the canonical one, Madelung's quantum potential is unchanged letter for letter, and the vorticity identity is prior to the wave equation rather than a consequence of it.

**Symbols:** $q$ the coupling with $q=-q$; $\tilde A_\Phi=i\omicron_{\mathrm{pot}}e_t+\vec A$ the connection, $\omicron_{\mathrm{pot}}$ and $\vec A$ real; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$; $D_{t'}=\partial_{t'}-2\pi iq\omicron_{\mathrm{pot}}$; $D_{\imath}=\partial_{\imath}+2\pi iqA_{\imath}$; $\vec\pi=\vec p-q\vec A$ the mechanical momentum; $\mathcal E=E-q\omicron_{\mathrm{pot}}$, the same charge in both slots; $\mathcal A_{\mathrm{gco},\imath}=\Xi^{-1}D_{\imath}\Xi$; $\varrho$ the scale with $\rho=\varrho^{2}$ the density; $\theta_{\mathrm{pha}}$ the phase, $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$; $V_{\mathrm{gco}}=V+q\,\omicron_{\mathrm{pot}}$ the shifted potential energy; $\digamma_{\mathrm{qnt}}=-\frac{1}{4\pi^{2}}\Delta_\Phi\varrho/(2m\varrho)$.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. The connection is central and has one place to go

The action is $S=\int\mathrm{d}t'\mathrm{d}^{3}x\,\mathrm{Sc}[\frac{i}{4\pi}(\Xi^{*}\partial_{t'}\Xi-(\partial_{t'}\Xi^{*})\Xi)-\frac{1}{8\pi^{2}\nu_m}\sum_{\imath}(D_{\imath}\Xi)^{*}(D_{\imath}\Xi)+q\omicron_{\mathrm{pot}}\Xi^{*}\Xi]$. Because $\mathcal A_{\mathrm{gco},\imath}=\mathcal A_{\imath}+2\pi iqA_{\imath}$ and the addition is a central imaginary number, the one complex bracket has exactly one place for it: it joins the phase gradient and reaches neither the scale nor the amplitude. In the constant setting the whole coupling is one substitution in the potential energy, $V_{\mathrm{gco}}=V+q\omicron_{\mathrm{pot}}$.

### 2. The phase's equation is covariant continuity with the mechanical velocity

The Euler–Lagrange equation $D_{t'}\frac{\partial\mathcal L}{\partial(D_{t'}\theta_{\mathrm{pha}})}+\sum_{\imath} D_{\imath}\frac{\partial\mathcal L}{\partial(D_{\imath}\theta_{\mathrm{pha}})}=0$ gives $\partial_{t'}\rho+\vec\nabla_\Phi\cdot(\rho\vec v)=0$ with $\vec v=\frac{\vec\nabla_\Phi S-q\vec A}{m}=\frac{\vec\pi}{m}$. Three warrants: continuity survives the coupling, because the connection enters the phase's coefficients and the equation is a divergence of those coefficients, so the coupling cannot destroy it. The velocity is the mechanical momentum, not the canonical one, because the phase's gradient appears only in the combination $\vec\nabla_\Phi\theta_{\mathrm{pha}}+2\pi q\vec A$. And the equation is chargeless: nothing in it refers to $q$ except through $\vec v$, and $\vec v$ is what the flow is — a reader expecting a source term in continuity will not find one.

### 3. The scale's equation keeps Madelung's quantum potential, and guidance is bent

Varying $\varrho$ gives $\partial_{t'}S+\frac{\vec\pi^{2}}{2m}+V+q\,\omicron_{\mathrm{pot}}+\digamma_{\mathrm{qnt}}=0$ with $\digamma_{\mathrm{qnt}}=-\frac{1}{4\pi^{2}}\frac{\Delta_\Phi\varrho}{2m\varrho}$, Madelung's letter for letter; for a stationary state the mechanical energy is $\mathcal E=\vec\pi^{2}/2m+V+\digamma_{\mathrm{qnt}}$. $\digamma_{\mathrm{qnt}}$ is charge-blind because its $\varrho$-dependent part comes from the scale's gradient energy $\frac{1}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$, which the central connection does not touch; the objection that a covariant derivative on $\varrho e^{i\theta}$ produces a $\varrho\vec A$ term is correct, and that is the quadratic term of the action, not part of $\digamma_{\mathrm{qnt}}$. The coupling does bend the guidance: the flow is the mechanical momentum over the mass, the mechanical momentum is the canonical one minus $q\vec A$, so the coupling bends the flow and leaves the potential and the quantum potential as they were.

### 4. The pair is untouched, and the vorticity reads the connection

The one vanishing momentum is the free article's, because the phase coefficient it is read from is untouched; the pair keeps the free form with $V$ replaced by $V_{\mathrm{gco}}$, and there is no frame equation to carry. The one genuinely new derivation: the velocity is a shifted gradient, so $\vec\nabla_\Phi\times\vec v=-\frac{q}{m}\vec\nabla_\Phi\times\vec A=\frac{\varkappa}{m}\vec B$ with $\varkappa=-q$, because the curl of a gradient vanishes identically. This is not a consequence of the wave equation: it uses the definition of the velocity, which the action fixes through the coefficient of the phase's gradient. And it does not give the vorticity's rate: $\partial_{t'}\vec\omega=-\frac{\varkappa}{m}\vec\nabla\times\vec E$ is Faraday's law, needing the connection to be a field obeying Maxwell's equations, whereas the action here treats the connection as external.

### 5. The vorticity is the field, and it has no dynamics of its own

$\vec\omega=\varkappa\vec B/m$ has three consequences, all constraints. **The fluid cannot rotate where the field is zero**, so rotation is a response and not a degree of freedom. **$\vec\omega$ is a curl, so $\vec\nabla\cdot\vec B=0$ follows kinematically** — the chart cannot carry a monopole, and that is a statement about the velocity, not about Maxwell. And with Maxwell the rate is Faraday's law, $\partial_t\vec\omega=-(\varkappa/m)\vec\nabla\times\vec E$, **containing no velocity**: the Helmholtz transport, stretching and tilting have no independent content, so what looks like missing vortex dynamics is the field's own law read on a derived quantity.

### 6. Circulation: quantised always, flux-shifted

$\oint\vec v\cdot\mathrm d\vec l=(n+\varkappa\digamma_{\mathrm{flx}})/m$, with $S$ defined modulo $1$ so its gradient integrates to the winding number $n$ because $h=1$. The **canonical** circulation is the integer $n$ **always**; the **kinetic** one is a multiple of $1/m$ only where the flux vanishes on a spanning surface. **The flux shifts the circulation and does not quantise it.** The argument needs only one single-valued phase — no weak field, no slow flow, no condensate — which is why a single particle and a superfluid share it. **Aharonov–Bohm and the fluxoid are one identity read twice**: local invisibility, loop visibility.

### 7. The rank ladder: what the flow can hold

Rank is the count of what the flow can hold: Euler $0$, Schrödinger $0$, **charged Schrödinger $2$** (a curl's worth), Klein–Gordon $0$, **charged Klein–Gordon $4$ iff $\vec E\cdot\vec B\neq0$** (the whole two-form). Two independent arrows: **adding charge** turns a zero into the field's curl, **adding second order** turns a three-vector into a two-form and lets the electric half in. Neither implies the other, and the table shows all four combinations except the last.

### 8. The constraint count gains one redundancy, and it is the charge

One momentum still vanishes identically and the Hessian is degenerate in one direction, but a second direction appears: the phase. The local transformation translates $\theta_{\mathrm{pha}}$ and leaves the scale alone, so field and connection together are unchanged along it. The momentum conjugate to that redundant direction is $-\frac{1}{2\pi}\rho$, and the charge is the source the connection's own equation needs: the redundant direction of the chart is the charge. Honestly counted: the free system has one constraint and no redundancy, the coupled system one constraint and one redundancy, the difference being one, the phase, where the connection sits. Noether: the phase shift gives the charge current $\vec j=\rho\vec\pi/m$; translation gives the stress, changed in two ways by the coupling; and there is no spin current, not because a momentum vanishes but because the field is a scalar and no bilinear of it carries a direction.

## What the Article Does Not Claim

No new equation: continuity and guidance are the free article's with covariant letters, the vorticity identity is a statement about the velocity's definition rather than a third equation, and the polar companion's closure argument is repeated, not extended. The connection is external throughout; whether varying the functional with respect to $\tilde A_\Phi$ reproduces the Maxwell equation with the phase current as source is left open. What is added is status, not content: the vorticity identity is an identity of the chart rather than a theorem about solutions, and the quantum potential is charge-blind because the connection is central.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The fluid pair and its flow line as beable are that reading; the continuity equation carries the density along the flow and the frequency statement is the empirical bridge the pair does not use.

## Five-Sentence Summary

1. The connection is a central imaginary addition with one place to go, the phase rate.
2. Continuity survives with the mechanical momentum as the velocity and no charge source term.
3. The quantum potential is unchanged, while the guidance flow is bent by the mechanical momentum.
4. The pair is untouched, and the vorticity is the magnetic field by the vanishing of a curl of a gradient.
5. The coupled chart gains one redundancy, the phase, whose conjugate momentum is the charge.

## One-Sentence Version

Charged Schrödinger fluid equations from the polar action are the free ones with the mechanical momentum, the shifted potential, a charge-blind quantum potential, and a vorticity identity that precedes the equation.

## What This Simplification Omits

- The conventions restatement; the full slot-by-slot bracket computation; the metrical remarks; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the action and the central addition; covariant continuity with its three warrants; the scale equation and charge-blindness with the objection; the vorticity derivation and its limits; the constraint count, the charge, the Noether statement and the no-spin statement.
