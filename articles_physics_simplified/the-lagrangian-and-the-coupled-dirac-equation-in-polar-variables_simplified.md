# __The Lagrangian and the Coupled Dirac Equation in Polar Variables (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-dirac-equation-in-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the eight-parameter word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into the coupled Dirac action makes the kinetic term the phase's term and nothing else — $-\frac{h}{2\pi}c\rho_{\mathrm{num}}\partial_{r_t^{\prime}}\theta_{\mathrm{pha}}$ with $\rho_{\mathrm{num}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ — so seven of the eight conjugate momenta vanish or are fixed functions, only $\varrho$ and $\theta_{\mathrm{pha}}$ evolve, and the remaining six parameters are constraints; but whether the constrained system's solutions are the coupled pair's is not established.

**Symbols:** $\varrho>0$ the scale, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ the phase, $\theta_{\mathrm{rpd}}\ge0$ the rapidity, $\theta_{\mathrm{axr}}\in[0,2\pi]$ the rotor angle, $\hat u_{\mathrm b}$ and $\vec u_{\mathrm r}$ the two axes — eight parameters for the eight real components; $\tilde U_{\Psi,\mathrm b}$ the boost, $\tilde u_{\mathrm r}$ the rotor; $\rho_{\mathrm{num}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ the number density, $V$ the potential's scalar part in the frame; $h$ the action quantum, $c$ the speed of light, $m$ the mass, $h$ the action quantum; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$ the covariant gradient, $ϙ$ the charge, $A_\imath^{\,t}$ and $A_\imath^{\,k}$ the temporal and spatial slots of the component's potential; $\nu_m=\frac{mc}{h}$; $\pi_p$ the momentum conjugate to the parameter $p$; $S$ the action, $\mathcal L$ its integrand.

## The Load-Bearing Ideas

### 1. The action in the chart: the kinetic term is the phase's

The word is a bijection onto the N-regular set, with $\varrho>0$, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$, $\theta_{\mathrm{rpd}}\ge0$, $\theta_{\mathrm{axr}}\in[0,2\pi]$; the endpoint $2\pi$ is needed because at $\theta_{\mathrm{axr}}=2\pi$ the rotor is $-e_t$, so without it the word misses every element whose rotor factor is $-e_t$, the negative real axis. The kinetic term becomes $-\frac{h}{2\pi}c\int\mathrm{d}^{4}\varrho\,\rho_{\mathrm{num}}\partial_{r_t^{\prime}}\theta_{\mathrm{pha}}$ plus a boundary term, and the coefficient is $\cosh\theta_{\mathrm{rpd}}$ and not one. The rotor contributes nothing to the kinetic term, since its bracket is a real vector and its only partner in the scalar part is the Hermitian boost bracket. The potential adds one algebraic term and no derivative, because $\tilde A_\Phi$ is central per component and passes through $\tilde\Xi^{-1}$: $\tilde\Xi^{-1}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=\tilde\Xi^{-1}\tilde\nabla_\Phi\tilde\Xi+\frac{2\pi iϙ}{h}\tilde A_\Phi$, so the term is $-\rho_{\mathrm{num}}V$ with $V$ independent of $\varrho$ and $\theta_{\mathrm{pha}}$. The whole action is $S=\int\mathrm{d}^{4}\varrho[-\frac{h}{2\pi}c\rho_{\mathrm{num}}\partial_{r_t^{\prime}}\theta_{\mathrm{pha}}-\rho_{\mathrm{num}}V-mc^{2}\varrho^{2}+\text{gradient terms}]$, and only the first term carries a velocity; the coefficient contains the rapidity, so the action is not linear in the velocities in the naive sense.

### 2. The four brackets, and the coupling reaches two of them

| bracket | type | the coupling's share | what it carries |
| --- | --- | --- | --- |
| scale | real central scalar | none | continuity |
| phase | central imaginary | temporal slot | guidance |
| boost | Hermitian | spatial slots | velocity transport |
| rotor | real vector | none | spin transport |

The four brackets are the decomposition of the logarithmic derivative, $\tilde\Xi^{-1}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi=\frac12\partial_\imath\ln\rho_{\mathrm{num}}+i(\partial_\imath\theta_{\mathrm{pha}}+\frac{2\piϙ}{h}A_\imath^{\,t})+\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_\imath\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}+\frac{2\pi iϙ}{h}A_\imath^{\,k}\vec e_\imath+\tilde u_{\mathrm r}^{-1}\partial_\imath\tilde u_{\mathrm r}$, and the coupling acts on two of them — the two that are the momentum and the velocity. The table says in advance which quantities the potential can shift and which it must leave alone: the density is untouched, the phase and the boost are not; but it does not say what the resulting motion is.

### 3. The constraint structure is fixed by one fact

The action is first order in eight parameters, one of which has its velocity in the action, and that single fact fixes everything: $\pi_\varrho=0$, $\pi_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi}c\rho_{\mathrm{num}}$, and $\pi_{\theta_{\mathrm{rpd}}}=\pi_{\theta_{\mathrm{axr}}}=\pi_{u_{\mathrm b}}=\pi_{u_{\mathrm r}}=0$. Seven of the eight momenta vanish or are fixed functions of the coordinates, and even the one genuine momentum is not independent. Two equations carry a time derivative — those of $\varrho$ and $\theta_{\mathrm{pha}}$ — giving $-\frac{h}{2\pi}c\cosh\theta_{\mathrm{rpd}}\partial_{r_t^{\prime}}\theta_{\mathrm{pha}}-V-mc^{2}=0$, the guidance equation with potential and mass added, and $\partial_{r_t^{\prime}}(\varrho^{2}\cosh\theta_{\mathrm{rpd}})=0$, the continuity equation with density $\rho_{\mathrm{num}}$. The other six give $\frac{\partial}{\partial p}(\rho_{\mathrm{num}}V)=0$ for $p\in\{\theta_{\mathrm{rpd}},\vec u_{\mathrm b},\theta_{\mathrm{axr}},\vec u_{\mathrm r}\}$ — six equations on six parameters, since the two axes are unit vectors counted with their own conditions — and they are primary constraints, following from the momenta's vanishing rather than from the equations of motion. No Lagrange multipliers are needed for the unit conditions, which is where the polar parameterisation earns its place; but no multipliers is not no constraints. The count is $1+1+2+2=6$ and $8-6=2$: the scale and phase brackets are the field's, the boost and rotor brackets the frame's, and the partition of the eight parameters into two evolutions and six constraints is the partition of the four brackets. What the brackets do not give is the algebra: whether the six are first class or second class is undetermined, and the Dirac brackets are not computed.

### 4. What is claimed and what is not

The equivalence is formal and follows from the bijection: a variation $\delta\tilde\Xi$ corresponds to one and only one variation of the eight parameters. What does not follow is that the flow generated by the constrained system reproduces the coupled pair's flow, so whether the constrained system's solutions are the coupled pair's solutions is not established here. There is a conjecture — that a conserved current which is the one the field's own parameters define is the current the constrained flow generates — and it is a conjecture because any conserved current can be presented as the current of some symmetry; what would settle it is the Dirac brackets of the six constraints computed with the four-bracket structure, and the verification that the resulting flow reconstructs the field. Everything about the action, the brackets and the constraint count stands without the conjecture. The word's phase current is not the current the element action produces: because the action depends on $\theta_{\mathrm{pha}}$ only through its derivative, the phase is cyclic and its conjugate momentum is conserved, and that is a different object from the element article's unit-inserted pairing. The operator setting adds gradient terms, the quantum potential's in the spin-half-fluid form, whose scalar counterpart is Madelung's variational principle and whose spin case is the Takabayasi–Bohm–Holland fluid with its own transport law, and the article does not show that this action reduces to the standard one in every case.

## Five-Sentence Summary

1. In the eight-parameter word the kinetic term collapses to the phase's term with coefficient $\frac{h}{2\pi}c\varrho^{2}\cosh\theta_{\mathrm{rpd}}$, and the potential adds an algebraic term independent of $\varrho$ and $\theta_{\mathrm{pha}}$.
2. The logarithmic derivative splits into four brackets — scale, phase, boost, rotor — and the coupling reaches only the phase and boost brackets, that is, the momentum and the velocity.
3. Seven of the eight momenta vanish or are fixed, so only $\varrho$ and $\theta_{\mathrm{pha}}$ evolve while the other six parameters obey $\partial_p(\rho_{\mathrm{num}}V)=0$ as primary constraints, without Lagrange multipliers.
4. The constraint count $1+1+2+2=6$ with $8-6=2$ mirrors the split between the field's two brackets and the frame's two, but the brackets do not determine whether the constraints are first or second class.
5. The equivalence of the two functionals is formal from the bijection, the equivalence of their flows is only conjectured, and the word's phase current differs from the element action's current.

## One-Sentence Version

Substituting the polar word into the coupled Dirac action reduces the kinetic term to the phase's term, splits the logarithmic derivative into four brackets of which the coupling reaches only the momentum and velocity ones, and leaves two evolving parameters with six primary constraints — a formal equivalence whose flow-level equivalence remains a conjecture.

## What This Simplification Omits

- The conventions section, the mass-term computation in the chart, the pairing and selection-rule remarks, the operator setting's details, the open questions and the notation table.

Kept: the claim; the symbol list; the action in the chart with the endpoint's role, the vanishing rotor contribution and the algebraic potential; the four-bracket table with the logarithmic-derivative display and its limit; the momenta and the two evolution equations with the six constraint equations and the count; and the claimed/not-claimed division with the conjecture and the phase-current contrast.
