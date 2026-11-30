# __The Lagrangian and the Charged Spin-One Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-charged-spin-one-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Coupling the Proca Lagrangian to an external connection rebuilds the derivative term and leaves the mass term untouched — $\mathcal L_{\mathrm{gco}}=-\frac14 F_{\mathrm{gco}*}F_{\mathrm{gco}}-\frac{4\pi^{2}\nu_m^{2}}{2}|A|^{2}$ with $F_{\mathrm{gco},\imath\jmath}=D_\imath A_\jmath-D_\jmath A_\imath$ — and the consequence is that the Lorenz condition ceases to be continuity: written with the ordinary divergence it acquires an imaginary, phase-carrying source, so the free rung's cleanest result is lost while three of the mass term's four statements survive.

**Symbols:** $A_\imath$ the complex potential components; $D_\imath=\partial_\imath+\frac{2\pi iϙ}{h}A_{\mathrm{ext},\imath}$ the gauge-covariant derivative with charge $ϙ$, external connection $A_{\mathrm{ext},\imath}$, action quantum $h$; $F_{\mathrm{gco},\imath\jmath}$ the covariant field strength; $\nu_m=\frac{mc}{h}$ with mass $m$, $c$ the speed of light; $|A|^{2}$ the invariant magnitude; $r$ the density (magnitude) and $u$ the direction, with $A=ru$; $\Omega_{\imath\jmath}=D_\imath u_\jmath-D_\jmath u_\imath$ the covariant vorticity, $\Omega^{\perp}$ its projection with $\mathsf P_{\imath\jmath}$ the projector; $\theta_{\mathrm{pha}}$ the phase, $\theta_{\mathrm{rpd}}$ the rapidity, $\varrho$ the scale; $\digamma_{\mathrm{cph}}=\exp(\frac{2\pi iϙ\Gamma}{h})$ the local phase factor; $\rho_{\mathrm{chg}}$ the charge density, $\vec v$ the mechanical velocity, $\hat n_{\mathrm{rot}}$ the rotor axis; $\epsilon$ the energy density and $p$ the pressure.

## The Load-Bearing Ideas

### 1. The coupling reaches the derivative term only

The free Lagrangian $-\frac14\sum F^{*}_{\imath\jmath}F_{\imath\jmath}-\frac{4\pi^{2}\nu_m^{2}}{2}|A|^{2}$ becomes $\mathcal L_{\mathrm{gco}}=-\frac14 F_{\mathrm{gco}*,\imath\jmath}F_{\mathrm{gco},\imath\jmath}-\frac{4\pi^{2}\nu_m^{2}}{2}|A|^{2}$ with $F_{\mathrm{gco},\imath\jmath}=D_\imath A_\jmath-D_\jmath A_\imath$. The mass block is algebraic: $|A|^{2}$ carries no derivative, so no substitution reaches it — the connection lives in $D$ and there is no $D$ there. That single placement is the article's structural point: the coupling is in the derivative term and not the algebraic one, and everything below follows from it.

### 2. The decomposition survives with one word changed

Writing $A_\imath$ as a magnitude and a direction, $F_{\mathrm{gco}}=r\,\Omega+\mathrm{d}r\wedge u$ with $\Omega_{\imath\jmath}=D_\imath u_\jmath-D_\jmath u_\imath$, the identity behind the split being algebraic: $F(D)(ru)=r(Du)+\mathrm{d}r\wedge u$ for every connection. At the free rung $\omega=\mathrm{d}u$; here $\Omega=Du$, so the vorticity carries the connection and the fluid's rotation is no longer a property of the direction alone. The covariant vorticity of the congruence is the projected curl, $\Omega^{\perp}_{\imath\jmath}=\sum_{\alpha,\beta}\mathsf P_{\imath\alpha}\mathsf P_{\jmath\beta}\Omega_{\alpha\beta}$, its transversality being the projection's and not the curl's.

### 3. The Lorenz condition ceases to be continuity

Taking the covariant divergence of the field equation, $\sum_\jmath\varepsilon_\jmath D_\jmath F_{\mathrm{gco},\jmath\imath}=4\pi^{2}\nu_m^{2}A_\imath$, the antisymmetry of $F$ kills the double covariant derivative and leaves $0=4\pi^{2}\nu_m^{2}\sum_\imath\varepsilon_\imath D_\imath A_\imath$, so the condition is $\sum_\imath\varepsilon_\imath D_\imath A_\imath=0$ — exactly the free form with $\partial\to D$. Written with the ordinary divergence it has a source: $\sum_\imath\varepsilon_\imath\partial_\imath A_\imath=-\frac{2\pi iϙ}{h}\sum_\imath\varepsilon_\imath A_{\mathrm{ext},\imath}A_\imath$, whose right-hand side is not zero, is imaginary and carries the carrier's phase. In the element reading the divergence is $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\pi iϙ}{h}r^{2}e^{2i\theta_{\mathrm{pha}}}$: imaginary and proportional to $r^{2}$. That is the precise sense in which the condition ceases to be continuity — the left side is the divergence of the field and would be a conservation statement, the right side says the flow cannot satisfy it alone. The compressibility's origin is now visible and it is not the mass's, and the count of equations is unchanged in structure: four components, four equations, one of them a consequence of the others through an identity.

### 4. What the mass term still does

| free statement | status after coupling |
| --- | --- |
| removes the field's own shift freedom $A_\imath\mapsto A_\imath+\partial_\imath\Gamma$ | unchanged: $\lvert A\rvert^{2}$ is not invariant at $\nu_m\neq0$ |
| supplies the condition | unchanged: the derivation uses the mass coefficient; at $\nu_m=0$ the identity $\partial\partial F=0$ says nothing about $A$ |
| fixes the stiffness | unchanged: energy density and pressure are equal, $\epsilon=p=\frac{4\pi^{2}\nu_m^{2}}{2}r^{2}$, so the fluid is stiff at both rungs |
| makes the condition a conservation law | lost: the source is there whether or not the mass is |

The coupling also does not break the external local symmetry: under $A\mapsto\digamma_{\mathrm{cph}}A$ with $A_{\mathrm{ext},\imath}\mapsto A_{\mathrm{ext},\imath}-\partial_\imath\Gamma$, both terms are invariant — the derivative term because $D$ is, the algebraic term because $|\digamma_{\mathrm{cph}}|^{2}=1$.

### 5. The doubling costs something

The free carrier has four real parameters and the charged one eight, and the action says which term sees which: the derivative term sees the phase, the mass term the scale. The density and the direction are therefore not enough to describe the carrier — a genuine difference from the other charged articles, where the carrier is one complex number and the fluid's variables exhaust it. What the extra four parameters mean beyond their location is open; whether they can be read as a second fluid with its own density and phase is not settled. The consequence for the fluid reading is a boundary: the free incompressibility is revealed as the mass's gift, and the charged constraint is something the flow cannot satisfy alone.

### 6. Three currents, and the constraint touches one

The charge current is $q\rho_{\mathrm{chg}}$ and $q\rho_{\mathrm{chg}}\vec v$ with the mechanical velocity; the spin current is the rotor's momentum, $-\frac{h}{2\pi}c\,\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,\hat n_{\mathrm{rot}}$, transported by the flow; the stress is the translation current of the chart's Lagrangian. The Lorenz condition is the scalar part of the connection's equation, so it constrains the charge current's divergence and not the spin's; the spin current is conserved by the rotor's equation alone, and the mass term does not break that conservation — it changes what the spin means, by making the longitudinal polarisation physical. The charge is $q\rho_{\mathrm{chg}}$ with $\rho_{\mathrm{chg}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}>0$, so its sign is $q$'s, while the spin's sign is negative, the frame's; the two signs are independent, which is why the article keeps the currents separate. In the fluid reading the constraint says that the fluid's velocity has no component along the direction the mass singles out, and the charge is frame-independent under coupling because the connection enters the phase's bracket and the scale's and not the frame's. No new equation appears: every fluid equation is the element article's.

## Five-Sentence Summary

1. The coupling substitutes the covariant derivative in the derivative term and cannot touch the algebraic mass term, so the decomposition $F_{\mathrm{gco}}=r\Omega+\mathrm{d}r\wedge u$ survives with a covariant vorticity.
2. The Lorenz condition still follows from the field equation, but with the ordinary divergence it carries an imaginary phase-carrying source, so continuity is lost.
3. Three of the mass term's four free statements survive — shift-breaking, supplying the condition, fixing the stiffness at $\epsilon=p=\frac{4\pi^{2}\nu_m^{2}}{2}r^{2}$ — and the fourth, that the condition is a conservation law, does not.
4. The carrier doubles from four to eight real parameters, the extra freedom staying outside the fluid reading.
5. Charge, spin and stress are the three currents, with independent signs, and only the charge current's divergence feels the constraint.

## One-Sentence Version

In the charged spin-one fluid the connection enters only the derivative term, so the covariant vorticity survives, the Lorenz condition becomes a constraint with an imaginary phase-carrying source rather than a continuity equation, and the mass term keeps three of its four free-rung statements.

## What This Simplification Omits

- The conventions section, the detailed projected-curl algebra, the layer ledger of all eight charged articles, the open question in full, and the notation table.

Kept: the claim; the symbol list; the coupling's location with both Lagrangian forms; the decomposition identity and the covariant vorticity; the divergence derivation with the ordinary-divergence source, the element-reading value and the equation count; the four-statement table with the stiffness value and the external symmetry check; the eight-against-four count and the fluid boundary; and the three currents with their signs and the constraint's incidence.
