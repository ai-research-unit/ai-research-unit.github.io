# __The Lagrangian and the Coupled Proca Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-proca-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The deletion that fails in the free Proca action succeeds in the coupled one, because the complex carrier puts the oscillation in the phase and leaves the amplitude an envelope whose kinetic term is genuinely small: the amplitude block is order two while the phase bracket and the mass term are order zero, so the deletion is across two orders and is exact on constant envelopes.

**Symbols:** the action $S=\int d^{4}\varrho\{\frac12\sum_\imath\varepsilon_\imath(\partial_\imath\varrho)^{2}+\frac12\varrho^{2}\sum_\imath\varepsilon_\imath(\kappa_{\mathrm{kin},\imath})^{2}-\frac12 4\pi^{2}\nu_m^{2}\varrho^{2}\mathcal V+\text{(the frame's terms)}\}$, with $\varrho$ the amplitude, $\varepsilon_\imath$ the metric signs, $\kappa_{\mathrm{kin},\imath}=\partial_\imath\theta_{\mathrm{pha}}+\frac{2\pi q}{h}A_\imath$ the mechanical phase gradient, $\theta_{\mathrm{pha}}$ the phase, $q$ the charge, $A_\imath$ the potential, $\mathcal V$ the invariant length's frame factor, $\nu_m=mc/h$; the word $\tilde A=A_0e^{i(2\pi\vec\nu_\Phi\cdot\vec r-\omega r_t')}\tilde U$ with frame $\tilde U$; $\vec\pi=\frac{h}{2\pi}\vec\kappa$ the mechanical momentum, $\mathcal E$ the energy; $\rho_{\mathrm{ch}}$ the charge density, $\theta_{\mathrm{rpd}}$ the rapidity, $N$ the invariant.

## The Load-Bearing Ideas

### 1. Four blocks, and one deletion

| Block | Derivative count | Order |
| --- | --- | --- |
| $\frac12\sum_\imath\varepsilon_\imath(\partial_\imath\varrho)^{2}$ | two on the amplitude | $2$ |
| $\frac12\varrho^{2}\sum_\imath\varepsilon_\imath(\kappa_{\mathrm{kin},\imath})^{2}$ | two on the phase | $0$ |
| $-\frac12\nu_m^{2}\varrho^{2}\mathcal V$ | none, but depends on the frame | $0$ |
| the frame's terms | two on the frame's connections | $2$ |

One order-two block is deleted and one is kept: the amplitude's goes and the frame's stays, because the frame's connection is the velocity and the polarisation and its transport is the limit's order one — so the deletion is one block and not "the curvatures". The asymmetry is not a term count's to make: the amplitude is the envelope and its curvature is $\epsilon^{2}$ against the mass term, while the frame's curvature is the transport law's own content and removing it would remove the dynamics; the two curvatures are of the same order and their fates differ because of what they are.

### 2. The ledger against the free Proca action

| Action | Carrier | Deleted block | Ratio to kept blocks | Exact on |
| --- | --- | --- | --- | --- |
| free Proca | real | $\frac12(\partial\varrho)^{2}$ | order one | nothing |
| coupled Proca | complex | $\frac12(\partial\varrho)^{2}$ | $\epsilon^{2}$ | constant envelopes |

The same block, two verdicts, and the difference is the word's second factor: a complex word's phase absorbs the oscillation, so the amplitude's gradient is a slow gradient, while a real word has no phase and the amplitude's gradient is the oscillation itself. On a constant envelope the deleted term is identically zero, so the truncated action is not an approximation there but the same functional; the limit's error is exactly the envelope's curvature and nothing else, which is the strongest statement available in the family. For $\tilde A=A_0e^{i(2\pi\vec\nu_\Phi\cdot\vec r-\omega r_t')}\tilde U$ with constant $A_0$ and $\tilde U$ the amplitude's kinetic term vanishes identically, so the truncated action reproduces every constant-envelope solution exactly.

### 3. The three variations

Varying the phase gives the covariant transport, $\partial_{r_t'}(\rho_{\mathrm{num}}\mathcal E/c)+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\pi)=0$ with $\vec\pi=\frac{h}{2\pi}\vec\kappa$ — the continuity equation for the charge density and the mechanical current, exact in the pair and unchanged by the deletion, because the deleted block carries no phase. Varying the amplitude with the kinetic block deleted gives $\sum_\imath\varepsilon_\imath(\kappa_{\mathrm{kin},\imath})^{2}+4\pi^{2}\nu_m^{2}\mathcal V=0$, equivalent to $\frac{\mathcal E^{2}}{c^{2}}-\lvert\vec\pi\rvert^{2}=m^{2}c^{2}\mathcal V$ — the mass shell with the frame factor on the right; keeping the block would add $\Box_\Phi\varrho/\varrho$ to the right, which is the quantum potential and is order two. Varying the frame gives the polarisation's transport from the frame's own terms and from $\mathcal V$'s dependence on the six angles; the parent does not display the general invariant length in closed form in those angles, so that variation stays formal. Together: a constraint and two transports — the same three-plus-one structure as the free chart, now with the phase's bracket available and therefore with a genuine guidance equation.

### 4. The amplitude's equation is the constraint

Because the order-two amplitude block is deleted, no term of the truncated density carries a time derivative of $\varrho$, so its Euler–Lagrange equation is not a dynamical equation for the amplitude but a determination of it. That determination is the mass's statement: the only other place $\varrho$ appears is $-\frac12\nu_m^{2}\varrho^{2}\mathcal V$, which carries no derivative, so the amplitude is determined exactly where $\nu_m\ne0$; at $\nu_m=0$ the determination disappears. The two transports are untouched and the asymmetry is the limit's structure: the phase's and the frame's transports keep the terms the table marks and lose the deleted block's contribution, and both remain equations of motion. It is not a fixing condition: the mass term breaks the local invariance of the field the amplitude multiplies, so the constraint pairs with the inherited fixing condition rather than generating a transformation.

### 5. The coupling reaches the constraint, not the mass

Two brackets out of four, and the two are the ones that matter: the potential is central with a temporal and a spatial slot, so it enters the amplitude's covariant derivative and the frame's transport, and it does not enter the mass term. The Lorenz condition is covariantised, because it is the scalar part of a covariant divergence; the mass shell is not, because the mass term is unchanged; and the spin direction is not, because the connection cannot reach it. Set the connection to a pure gradient $\tilde A_\Phi=\partial\Lambda$: the covariant derivative shifts by a central element, the field strength is unchanged, and the constraint's scalar part is unchanged, because the extra term is central and drops out of the scalar part.

### 6. The charge exists once the potential is complex

The free Proca field has no phase symmetry; the coupled one does, because the potential is complex and the phase rotation is compensated by the connection, so the charge appears, with $\rho_{\mathrm{ch}}=q\varrho^{2}\cosh\theta_{\mathrm{rpd}}=qN$. The coupling creates it: in the free theory the phase is not a variable, in the coupled theory it is and the connection absorbs its gradient, so the Noether procedure returns the current the connection multiplies. As in every family of the corpus, the charge carries no mass and the energy carries the mass squared; the limit's contribution is that both survive with their signs intact.

## What the Article Does Not Claim

No closed mass term: the invariant length's dependence on the six angles is not displayed, so the frame's variation stays formal. No constraint algebra: the closure of the constraint structure is not examined. No derivation of the force: the Lorentz force is read from the shell's gradient and not from the action. No claim that the truncated theory describes a solution of the Proca equation whose envelope varies — that class is outside the limit. No error bound beyond the statement that the error is exactly the envelope's curvature; no distance, no rate. The word is defined for $\varrho>0$, the limit is a statement on the chart's domain, and the cone is $\varrho=0$.

## Five-Sentence Summary

1. The coupled Proca action orders its blocks by derivative count, with the amplitude's kinetic term at order two and the phase bracket and mass term at order zero.
2. The limit deletes the amplitude block and keeps the frame's, so the deletion is one block and not all curvatures.
3. The same deletion is order one in the free action but $\epsilon^{2}$ here, and it is exact on constant envelopes.
4. The variations give the covariant transport, the mass shell with the frame factor, and the frame's transport, with the amplitude's equation becoming a constraint.
5. The coupling covariantises the constraint and not the mass, and it creates the charge $\rho_{\mathrm{ch}}=qN$.

## One-Sentence Version

Because the complex carrier puts the oscillation in the phase, the coupled Proca action's amplitude kinetic term is two orders below its kept terms, so deleting it is controlled and exact on constant envelopes, whereas the same deletion in the free action is not.

## What This Simplification Omits

- The conventions section restating signs; the notation table and further reading; the verification notes beyond the constant-envelope identity.

Kept: the claim; the symbol list; the block table and the asymmetry argument; the free-versus-coupled ledger with both ratios; the constant-envelope exactness; all three variations and the mass-shell rewrite with the quantum-potential term; the constraint argument; the coupling's reach and the pure-gradient check; the charge formula; every non-claim.
