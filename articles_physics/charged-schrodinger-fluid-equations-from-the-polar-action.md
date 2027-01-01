# __The Charged Schrödinger Fluid from the Polar Action: The Connection Shifts the Potential and Not the Continuity__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/charged-schrodinger-fluid-equations-from-the-polar-action_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The equation-first route** makes three claims from the couple equation: the vorticity becomes the magnetic field, the acceleration law gains the Lorentz force, and the momentum splits into a canonical and a kinetic half. The Lagrangian and the Coupled Schrödinger Equation in Polar Variables writes the same action in the same word and reports that the connection enters the potential and nothing else.

This article varies that action and reads the fluid equations off the variations. The result is narrow and exact: the connection reaches the phase bracket and no other, so continuity survives with the mechanical momentum in place of the canonical one, and the quantum potential does not move. The vorticity identity follows from the chart, not from the equation, because the velocity is a shifted gradient and the curl of a gradient is a curvature.

**The sharp claim.** Under the equation route the vorticity identity is a consequence of the wave equation: one takes the curl of the velocity and uses the equation to eliminate the time derivative. Under the action route the identity is prior to the equation. The phase's conjugate momentum is fixed by the action's coefficient, the velocity is that momentum over the mass, and its curl is the curl of a gradient plus the curl of the connection. The first vanishes identically and the second is the field strength. No equation is used, and the identity therefore holds for every configuration in the chart, not only on solutions.

That is the difference the two routes make at this rung, and it is a difference in status and not in content.

What the coupling does not do. It does not touch the scale's gradient energy, so Madelung's quantum potential is unchanged. It does not touch the single vanishing momentum, so the constraint structure is unchanged. And it enters the potential and the flow and nothing else, so the pair keeps its form. The polar companion states each of these, and this article reads each of them as a statement about the fluid.

**Position in the block.** This is the variational companion of the equation-first *The Charged Schrödinger Fluid* and the coupled member of the pair whose free member is [Schrödinger Fluid Equations from the Polar Action](schrodinger-fluid-equations-from-the-polar-action.html). Its action is the polar companion's and its word is the free article's.

## Conventions

The conventions are the free polar companion's, restated for the coupled article. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $i$ central; $^{*}$ Hermitian and $^{\natural}$ quaternionic conjugation; $\mathrm{Sc}$ the coefficient of $e_t$; the pairing $\mathrm{Sc}(\cdot^{*}\cdot)$. The word is $\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}$, the free field's, with $\rho=\varrho^{2}$ the density; the proper and charge densities coincide.

The connection. $\tilde A_\Phi=i\omicron_{\mathrm{pot}}e_t+\vec A$ with $\omicron_{\mathrm{pot}}$ and $\vec A$ real, the coupling is $q$ with $q=-q$, and the covariant derivative is

$$
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i\,q\tilde A_\Phi,
\qquad
D_{t'}=\partial_{t'}-2\pi i\,q\omicron_{\mathrm{pot}},
\qquad
D_{\imath}=\partial_{\imath}+2\pi i\,qA_{\imath}.
$$

The mechanical momentum is $\vec\pi=\vec p-q\vec A$ and the mechanical energy is $\mathcal E=E-q\omicron_{\mathrm{pot}}$, the same charge $q=-q$ in both slots, so that both are invariant under the gauge map. The local transformation is $\digamma_{\mathrm{cph}}=\exp(2\pi iq\Gamma)$ with $\Gamma$ real, and $\tilde A_\Phi\mapsto\tilde A_\Phi-\partial\Gamma$.

The two settings. In the **constant setting** the connection's coefficients are constants and its only slot is the energy; in the **operator setting** it sits in the spatial derivatives as well. The fluid equations need the second, and §*The Action in the Word* states it. Where a closed form is quoted from the polar companion, the setting is named.

## The Action in the Word

The action. The polar companion's functional is

$$
S=\int\mathrm{d}t'\,\mathrm{d}^{3}x\;\mathrm{Sc}\Bigl[\frac{i}{4\pi}\bigl(\Xi^{*}\partial_{t'}\Xi-(\partial_{t'}\Xi^{*})\Xi\bigr)
-\frac{1}{8\pi^{2}\nu_m}\sum_{\imath\in\{x,y,z\}}\bigl(D_{\imath}\Xi\bigr)^{*}\bigl(D_{\imath}\Xi\bigr)
+q\omicron_{\mathrm{pot}}\,\Xi^{*}\Xi\Bigr],
$$

and the connection enters in two places, both of them covariant derivatives or algebraic.

The bracket, and the one place the connection can go. Because the word is invertible,

$$
\mathcal A_{\mathrm{gco},\imath}=\Xi^{-1}D_{\imath}\Xi=\mathcal A_{\imath}+2\pi i\,qA_{\imath},
$$

and the addition is a **central imaginary number**. The bracket is one complex number, and a central imaginary addition has one place to go: it joins the phase gradient and reaches neither the scale nor the amplitude. The polar companion's sentence is that the connection is a shift and not a factor, and here it is the statement that fixes everything below.

The consequence for the metric. The kinetic term is $\mathrm{Sc}(\Xi^{*}\Xi\,\mathcal A_{\mathrm{gco},\imath}(\mathcal A_{\mathrm{gco},\imath})^{*})$ summed over the slots with the metric signs. The weight $\Xi^{\star}\Xi=\varrho^{2}$ is the density, and the connection is central, so the shift cannot change the weight and cannot change the metric. What it changes is one term linear in $A$ and one quadratic. The quadratic term is what makes the action invariant, and it is the term a presentation writing the interaction as "current times potential" does not display.

The constant setting's closed form. When the coefficients are constants the whole coupling is one substitution in the potential,

$$
V_{\mathrm{gco}}=V+q\,\omicron_{\mathrm{pot}}=V-\varkappa\,\omicron_{\mathrm{pot}},
$$

the potential energy of the charge in the scalar potential entering with the sign the action's $+\varkappa\omicron_{\mathrm{pot}}\Xi^{\star}\Xi$ term gives it. Every other term of the Lagrangian is the free one letter for letter: the phase coefficient $-\frac{1}{2\pi}\varrho^{2}$ is untouched, and the one vanishing momentum stays vanishing.

## The Variation: The Phase Equation Is the Covariant Continuity

Varying $\theta_{\mathrm{pha}}$ is again the cleanest, and the coupling changes its coefficients and not its structure. The phase appears in the action only through its covariant rate and its covariant gradient, and the Euler–Lagrange equation is

$$
D_{t'}\frac{\partial\mathcal L}{\partial(D_{t'}\theta_{\mathrm{pha}})}
+\sum_{\imath}D_{\imath}\frac{\partial\mathcal L}{\partial(D_{\imath}\theta_{\mathrm{pha}})}=0 .
$$

The coefficients are $-\rho$ and $-\rho\vec\pi/m$, and the equation is

$$
\partial_{t'}\rho+\vec\nabla_\Phi\cdot\bigl(\rho\vec v\bigr)=0,
\qquad
\vec v=\frac{\vec\nabla_\Phi S-q\vec A}{m}=\frac{\vec\pi}{m},
$$

which is the charged fluid's continuity equation. The form is the free one and the velocity is the mechanical one.

Three statements, and each is a warrant.

*The continuity equation survives the coupling.* The connection enters the phase's coefficients and the equation is a divergence of those coefficients, so the coupling cannot destroy it. This is exact and it is the reason the charged Schrödinger fluid keeps its density.

*The velocity is the mechanical momentum and not the canonical one.* The action decides this: the phase's gradient appears only in the combination $\vec\nabla_\Phi\theta_{\mathrm{pha}}+2\pi q\vec A$, so the conjugate momentum is the mechanical momentum. The split of the momentum into a canonical and a kinetic half, which the fluid article states, is therefore a statement about the chart's gradient basis and not a dynamical fact.

*The continuity equation is chargeless.* Nothing in it refers to $q$ except through $\vec v$, and $\vec v$ is what the flow is. A reader who expects the coupling to appear as a source term in continuity will not find one, and the reason is the type of the addition: a central scalar cannot source a real divergence.

## The Variation: The Scale Equation Keeps Madelung's Quantum Potential

Varying $\varrho$ gives the covariant Hamilton–Jacobi equation, and the article's sharpest statement is about what does **not** change.

$$
\partial_{t'}S+\frac{\vec\pi^{2}}{2m}+V+q\,\omicron_{\mathrm{pot}}+\digamma_{\mathrm{qnt}}=0,
\qquad
\digamma_{\mathrm{qnt}}=-\frac{1}{4\pi^{2}}\frac{\Delta_\Phi\varrho}{2m\varrho},
$$

with $\vec\pi=\vec\nabla_\Phi S-q\vec A$ the mechanical momentum and $V$ the potential. For a stationary state $S=-Et+\dots$ the line reads $\mathcal E=\vec\pi^{2}/2m+V+\digamma_{\mathrm{qnt}}$ with $\mathcal E=E-q\omicron_{\mathrm{pot}}$ the mechanical energy. $\digamma_{\mathrm{qnt}}$ is Madelung's, letter for letter.

Why the quantum potential is charge-blind. The gradient energy is $\frac{1}{8\pi^{2}\nu_m}\sum_{\imath}(D_{\imath}\Xi)^{*}(D_{\imath}\Xi)$, and its $\varrho$-dependent part is $\frac{1}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$ with no $A$ in it. The covariant derivative acts on the phase and on the scale separately, and the connection is central, so it cannot enter the scale's term. The quantum potential is the variation of a term the connection never sees.

**The objection.** A reader will object that a covariant derivative acting on $\varrho e^{i\theta}$ produces a term in $\varrho\vec A$ and therefore a coupling of the connection to the density. That is correct and it is the quadratic term of the action, not the gradient energy's $\varrho$-curvature. The two are different objects: the first is a term in $\varrho^{2}\lvert A\rvert^{2}$ and $\varrho^{2}\vec A\cdot\vec\nabla\theta$, which are the interaction; the second is $\lvert\vec\nabla\varrho\rvert^{2}$, which is the quantum potential's source. The connection reaches the first and not the second, and the quantum potential is the second.

What the coupling does to the guidance. It shifts the velocity. The guidance equation says the flow is the mechanical momentum over the mass, and the mechanical momentum is the canonical one minus $q\vec A$. So the coupling bends the flow and leaves the quantum force alone. The fluid article states this as "the quantum force stays charge-blind", and the action route states it as the type of the addition.

## The Pair Is Unchanged, and the Vorticity Reads the Connection

**The pair is untouched.** The one vanishing momentum is the free article's, because the phase coefficient it is read from is untouched. The two equations therefore have the free form with $V$ replaced by $V_{\mathrm{gco}}$, and there is no frame equation to carry.

The vorticity, and this is the article's one genuinely new derivation. The velocity is a shifted gradient, $\vec v=\vec\nabla_\Phi S/m-q\vec A/m$. Taking the curl,

$$
\vec\nabla_\Phi\times\vec v=-\frac{q}{m}\vec\nabla_\Phi\times\vec A=\frac{\varkappa}{m}\vec B,
\qquad
\varkappa=-q,
$$

because the curl of a gradient vanishes identically.

What the derivation is and what it is not. It is not a consequence of the wave equation. It uses the definition of the velocity, which the action fixes through the coefficient of the phase's gradient, and the identity $\vec\nabla\times\vec\nabla=0$. It therefore holds for every configuration in the chart and not only on solutions. Under the equation route the same identity is obtained after eliminating the time derivative with the equation, and the elimination is what makes it look dynamical. It is not.

What the derivation does not give. The vorticity's rate. $\partial_{t'}\vec\omega=-\frac{\varkappa}{m}\vec\nabla\times\vec E$ is Faraday's law, and it needs the connection to be a field obeying Maxwell's equations. The action here treats the connection as external and fixed, so the rate is not a statement of this functional. The fluid article states it and attributes it to the connection's own equation.

## The Vorticity Is the Field, and It Has No Dynamics of Its Own

**Three consequences follow from $\vec\omega=\varkappa\vec B/m$, and all three are constraints rather than predictions.**

**The fluid cannot rotate where the field is zero.** In a region with $\vec B=0$ the flow is irrotational. The fluid's rotation is therefore **not a degree of freedom but a response**: a classical fluid may carry vorticity into a field-free region and keep it, and this one may not. The vortex is not something the fluid has; it is something the field does to it.

**The vorticity cannot carry a monopole.** $\vec\omega$ is a curl by construction, so $\vec\nabla_\Phi\cdot\vec\omega=0$ identically; combined with the identity above it gives $\vec\nabla_\Phi\cdot\vec B=0$. **The chart cannot represent a magnetic monopole**, and the obstruction is kinematic — it comes from the definition of the velocity, not from Maxwell's equations. A monopole would need a velocity whose curl has a divergence, which a gradient-plus-potential velocity cannot supply.

**The vorticity has no dynamics of its own.** Once the connection is a field obeying Maxwell's equations, the rate is

$$
\frac{\partial\vec\omega}{\partial t'}=\frac{\varkappa}{m}\frac{\partial\vec B}{\partial t'}=-\frac{\varkappa}{m}\vec\nabla_\Phi\times\vec E ,
$$

which is **Faraday's law and contains no velocity**. The Helmholtz vorticity equation of a classical fluid — transport, stretching, tilting — has no independent content here. **What a classical fluid calls its vortex dynamics is the field's own equation read on a derived quantity**, and the derived quantity contributes no equation of its own.

**This is why the earlier disclaimer is a strength and not a gap.** The section above says the action cannot give the rate because it treats the connection as external. The consequence is stronger than "the rate is missing": **the rate is not the fluid's to have**. Hand the fluid a field and it hands back the field's own law on a quantity the fluid does not own.

## The Circulation: Quantised Always, Flux-Shifted

**Around a loop linking a nodal line**, with $\digamma_{\mathrm{flx}}=\oint\vec A\cdot\mathrm d\vec l=\int_\Sigma\vec B\cdot\mathrm d\vec S$,

$$
\oint\vec v\cdot\mathrm d\vec l=\frac{n+\varkappa\,\digamma_{\mathrm{flx}}}{m}.
$$

**The derivation is one line and needs nothing else**: $\vec v=(\vec\nabla_\Phi S-q\vec A)/m$; the phase is single valued on the field and $S$ is defined modulo $1$, so its gradient integrates to the winding number $n$; the potential integrates to the flux. With $\varkappa=-q$ this is $(n-q\digamma_{\mathrm{flx}})/m$.

**The logical content is an asymmetry.** The **canonical** circulation is quantised **always**: it is the integer $n$, whatever the field does. The **kinetic** circulation is a multiple of $1/m$ **only where the flux vanishes on a spanning surface**, and otherwise it takes the flux's value and is a multiple of nothing. So **the flux shifts the circulation and does not quantise it**, and the common statement that "circulation in a magnetic field is quantised" is true only of the canonical object or of a flux that happens to be an integer multiple of the unit.

**What the argument does not require.** Not a weak connection, not a slow flow, not a field-free region, and not a condensate. **The single-particle fluid's circulation is quantised for the same reason a superfluid's is**, and the reason is the single-valuedness of one phase — which is a statement about the field's topology and not about its dynamics.

**And the two textbook statements are one identity read twice.** The potential is invisible locally — the pair contains it only in $\vec\pi$ and $\mathcal E$, both invariant — and visible on a loop, where it integrates to the flux. **Aharonov–Bohm and the fluxoid are not two effects**; they are the local invisibility and the loop visibility of the same shift.

## The Rank Ladder: What the Flow Can Hold

**The ladder orders the fluid bands by the order of the equation and by the charge**, and the ordering quantity is the **rank** of the vorticity — the count of what the flow can hold.

| rung | velocity | vorticity | rank |
| --- | --- | --- | --- |
| Euler, $\varepsilon_{\mathrm{cls}}\to0$ | $\vec\nabla_\Phi\digamma_{\mathrm{vel}}$, a gradient | $0$ | $0$ |
| Schrödinger | $\vec\nabla_\Phi S/m$, a gradient | $0$ | $0$ |
| charged Schrödinger | $\vec\pi/m$, a gradient plus a potential | $\varkappa\vec B/m$ | $2$ |
| Klein–Gordon | $\tilde P_\Phi/m$, a gradient | $0$ | $0$ |
| charged Klein–Gordon | $\tilde P_{\mathrm{mech}}/m$, a four-vector whose norm the shell fixes | $\mathrm dV=(\varkappa/m)F$ | $4$ iff $\vec E\cdot\vec B\neq0$ |

**Two arrows run through the table, and they are independent.** Adding the **charge** turns a zero into the field's own curl: rung two to rung three. Adding the **second order of the equation** turns a three-vector into a two-form and lets the electric half in: rung three to rung five. A charged first-order fluid has a charge and rank two; a neutral second-order fluid has no charge and, because its velocity is a gradient, rank zero. **The two additions do not imply one another**, and the table is the proof: every combination except (charge, second order, rank four) is realised.

**Rank zero is one function's worth**, which is what a scalar phase carries. **Rank two is a curl's worth**, which is what a vector potential carries in three dimensions. **Rank four is the whole of an antisymmetric tensor**, and only a fluid whose velocity is a four-vector with the shell's norm can reach it. **A flow cannot hold more than its velocity has room for**, which is why the rank is a property of the order of the equation and not of the coupling.

## The Constraints and the Redundant Direction

**The constraint survives.** One momentum vanishes identically, $p_{\varrho}=\partial\mathcal L/\partial\dot\varrho=0$, the Hessian is degenerate in one direction, and the scale's equation is a constraint rather than an evolution. The coupling changes none of the count, because the phase coefficient it would have to change is not changed.

A second direction appears, and it is the phase. The local transformation translates $\theta_{\mathrm{pha}}$ and leaves the scale alone, so the coupled chart has a direction along which field and connection together are unchanged. The free chart has no such direction: its two parameters are both physical.

The two statements are one. The momentum conjugate to the redundant direction is $-\frac{1}{2\pi}\rho$, and the charge is the source the connection's own equation needs. So the redundant direction of the chart is the charge, and the Noether current of the phase shift is the current that sources the field. The action route displays this in one line; the equation route needs the equation and its conjugate.

**The count, honestly.** The free system has one constraint and no redundancy. The coupled system has one constraint and one redundancy. The difference is one, and it is the phase, and the phase is where the connection sits.

## The Noether Currents: Charge, Energy and No Spin

The phase shift gives the charge current, and it is the current continuity conserves, $\vec j=\rho\vec\pi/m$. It is conserved by the phase's equation, which is the statement that continuity and charge conservation are one equation and not two.

Translation gives the stress. The coupling changes it in two ways: the mechanical momentum replaces the canonical one in the dust term, and the quadratic term in $A$ contributes. The polar companion's remark that the quadratic term is what makes the action invariant is also the remark that it is what makes the stress gauge-invariant.

There is no spin current, and the reason is not a vanishing momentum but an absent coordinate: the field is a scalar, so no bilinear of it carries a direction and there is no spin density for the action to conserve. The charged Schrödinger fluid is a charged fluid without spin, and the reason is the field and not the coupling.

## What the Alternative Route Adds and What It Relabels

**Adds.** The status of the vorticity identity as an identity of the chart rather than a consequence of the equation. The exact statement that the quantum potential is charge-blind because the connection is central, which the equation route states as an observation about a formula and the action route states as a statement about a term. The location of the interaction in the quadratic term. And the identification of the chart's redundant direction with the charge.

**Does not add.** No new equation. The two fluid equations, continuity and guidance, are the fluid article's with covariant letters, and the vorticity identity is a third statement about the velocity's definition rather than a third equation. The free article's open item, the connection's back-reaction, is the one below.

**Relabels.** The phrase "the vorticity is the magnetic field". On the equation route it is a theorem about solutions. On the action route it is a statement about the velocity's definition, and the theorem about solutions is its corollary.

## Open Questions

**The connection's back-reaction.** The connection is external throughout. Whether the functional's variation with respect to $\tilde A_\Phi$ reproduces the Maxwell equation with the phase current as source is the polar companion's question, and the answer would close the loop between the two Noether currents.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The fluid pair and its flow line as beable are that reading; the continuity equation carries the density along the flow and the frequency statement is the empirical bridge the pair does not use. See [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Summary

The coupled polar action of the Schrödinger field varies into the charged fluid's equations. The connection is a central imaginary addition to the bracket, so it joins the phase and reaches nothing else: continuity survives with the mechanical momentum as the velocity, the quantum potential keeps Madelung's form, and the single vanishing momentum stays vanishing. The vorticity identity is obtained without the equation, because the velocity is a shifted gradient and the curl of a gradient is zero. The coupling adds one thing the free chart does not have, a redundant direction, and the direction is the phase, whose conjugate momentum is the charge. Nothing in the fluid's equations changes except the velocity, and that is the exact content of the polar companion's sentence that the connection is a shift and not a factor.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde A_\Phi=i\omicron_{\mathrm{pot}}e_t+\vec A$ | external connection, real components |
| $q$, $q=-q$ | coupling; $q$ the electric charge of the older convention |
| $D_{\imath}$, $D_{t'}$ | covariant derivatives |
| $\vec\pi=\vec p-q\vec A$ | mechanical momentum; the velocity is $\vec\pi/m$ |
| $\mathcal A_{\mathrm{gco},\imath}$ | $\Xi^{-1}D_{\imath}\Xi=\mathcal A_{\imath}+2\pi iqA_{\imath}$ |
| $V_{\mathrm{gco}}$ | shifted potential |
| $\varkappa=-q$ | coupling in the fluid's letters |
| $\vec\omega=\vec\nabla_\Phi\times\vec v$ | vorticity; equals $\varkappa\vec B/m$ identically |
| $\digamma_{\mathrm{cph}}$ | $\exp(2\pi iq\Gamma)$, the local phase transformation |
| $\digamma_{\mathrm{qnt}}$ | Madelung's quantum potential, charge-blind |

## Further Reading

- Erwin Madelung, "Quantentheorie in hydrodynamischer Form," *Zeitschrift für Physik* 40 (1927) 322–326, for the variational principle of the pair.
- Takehiko Takabayasi, "On the formulation of quantum mechanics associated with classical pictures," *Progress of Theoretical Physics* 8 (1952) 143–182, for the fluid reading of a charged scalar wave.
- Fritz London, "Superfluids" (Wiley, 1950), volume 1, for the identification of the vorticity of a charged condensate with the magnetic field.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), for the covariant Madelung pair and the charge-blindness of the quantum potential.
