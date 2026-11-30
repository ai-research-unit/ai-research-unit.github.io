# __The Lagrangian and the Coupled Dirac Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-dirac-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One functional whose two gradients are replaced by covariant ones has the coupled Dirac pair as its two residuals, and the coupling is not postulated but forced: localizing the central phase breaks only the derivative term, and the covariant derivative is the unique abelian repair — while the conserved current is a pairing with an inserted unit and two fixed frame units, not the naive bilinear $i\tilde\Xi\tilde\Xi^{*}$, which is not conserved.

**Symbols:** $\tilde\Xi_L,\tilde\Xi_R$ the left and right chiral parts of the Dirac field, elements of $\mathbb B$; $\tilde\Xi^{*}$ conjugation, $\natural$ conjugation, $\operatorname{Re}\operatorname{Sc}$ the real scalar part; $\tilde\nabla_\Phi$ the gradient, $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{iϙ}{h}\tilde A_\Phi$ the covariant one with $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}=(\tilde\nabla_\Phi)^{\natural}+\frac{2\pi iϙ}{h}\tilde A_\Phi^{\natural}$, $ϙ$ the charge, $h$ the action quantum, $c$ the speed of light; $\tilde A_\Phi$ the connection, $\nu_m=\frac{mc}{h}$ the mass frequency, $m$ the mass; $r_L,r_R$ the residuals; $\digamma_{\mathrm{cph}}$ the central phase, $\Gamma$ its angle, $\Lambda$ the gauge function; $J^{t},J_\imath$ the current's components, $j_\imath$ its Gordon form, $e_\imath$ the inserted unit, $\vec e_x,\vec e_{\mathrm{spt}}$ the frame units; $T_{\imath\jmath}$ the stress, $\tilde F_{\jmath\imath}$ the field strength; $\varepsilon_\imath$ the metric signs.

## The Load-Bearing Ideas

### 1. The action is the free one with covariant gradients

The free action $S_0=\frac{hc}{4\pi}\int\mathrm{d}^{4}r\operatorname{Re}\operatorname{Sc}[\tilde\Xi_L^{*}\tilde\nabla_\Phi^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\nabla_\Phi\tilde\Xi_R-2\pi\nu_m(\tilde\Xi_L^{*}\tilde\Xi_R+\tilde\Xi_R^{*}\tilde\Xi_L)]$ becomes the coupled one with the two gradients replaced by the two covariant operators, the left part carrying $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}$ and the right part $\tilde\nabla_{\mathrm{gco},\Phi}$. The two kinetic terms carry different operators, which is the parent's arrangement: the left part sees $\tilde A_\Phi^{\natural}$ and the right part sees $\tilde A_\Phi$, so for a purely electric potential the two entries are equal and the two parts are pushed the same way, while for a purely magnetic one they are not. Reality holds because each kinetic term is self-adjoint for the Hermitian pairing, and the connection's contribution to reality is nil: a central complex number multiplying the field multiplies the pairing by its modulus squared in each term. The constant $\frac{h}{2\pi}c$ multiplies the whole functional, cancels in the variation, and appears once in the currents.

### 2. The variation gives two residuals and the pair

Varying both parts and taking the real part gives $\delta S=\frac{h}{2\pi}c\operatorname{Re}\int\mathrm{d}^{4}r[\operatorname{Sc}(\delta\tilde\Xi_L^{*}r_L)+\operatorname{Sc}(\delta\tilde\Xi_R^{*}r_R)]$ with $r_L=(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\Xi_L-2\pi\nu_m\tilde\Xi_R$ and $r_R=\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi_R-2\pi\nu_m\tilde\Xi_L$. Stationarity for every variation of compact support is $r_L=r_R=0$, which is the coupled pair, and the mass term is the only term coupling the two parts. Each residual has eight real components, so the pair is sixteen real equations on sixteen real unknowns, and the compatibility condition is $\left(\sum_\imath\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}+\frac{iϙ}{h}\tilde F-4\pi^{2}\nu_m^{2}\right)\tilde\Xi_R=0$: the coupling changes compatibility in exactly one place, the curvature, and nowhere else.

### 3. The coupling is derived, not postulated

The free part is invariant under a constant central phase; localizing that phase destroys the invariance, and the mass term is safe because $\tilde\Xi_L^{*}\tilde\Xi_R$ picks the central factor and its conjugate, canceling, while the kinetic term is not safe because the derivative acts on $\digamma_{\mathrm{cph}}$, leaving the nonzero term $\tilde\Xi_L^{*}(\tilde\nabla_\Phi^{\natural}\digamma_{\mathrm{cph}})\tilde\Xi_L$. So the obstruction is the derivative and only the derivative, and demanding invariance gives $\frac{2\pi iϙ}{h}(\tilde\Xi_L^{*}(\tilde\nabla_\Phi^{\natural}\Gamma)\tilde\Xi_L+\tilde\Xi_R^{*}(\tilde\nabla_\Phi\Gamma)\tilde\Xi_R)+\frac{2\pi iϙ}{h}(\tilde\Xi_L^{*}\delta\tilde A_\Phi^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}\delta\tilde A_\Phi\tilde\Xi_R)$, whose brackets cancel for every field exactly when $\delta\tilde A_\Phi=-\tilde\nabla_\Phi\Gamma$. That is what the equation alone could not settle: any operator could be written in place of the gradient, but only the functional's invariance selects this one; and the repair is unique within the abelian class and up to terms of higher order in the field strength, a term built from $\tilde F$ alone being invariant and not excludable.

### 4. Constraints and the orbit are different objects

A first-order action has constrained momenta: the conjugate momentum of each part is a bilinear of the other part, not a rate, so the momenta do not determine the velocities and no Legendre transform to a Hamiltonian follows directly. The local central phase $\tilde\Xi_{R,L}\mapsto e^{i\Lambda}\tilde\Xi_{R,L}$ with $\tilde A_\Phi\mapsto\tilde A_\Phi-(\frac{h}{2\piϙ})\partial\Lambda$ is an exact symmetry of the action, and it is the orbit rather than a constraint that the article reads.

### 5. The current is a pairing, and the naive bilinear fails

The Noether computation with the connection held fixed gives $J^{t}=\operatorname{Re}\operatorname{Sc}[\tilde\Xi_L^{*}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\Xi_R]$ and $J_\imath=\operatorname{Re}\operatorname{Sc}[i(\tilde\Xi_R^{*}\vec e_\imath\tilde\Xi_R-\tilde\Xi_L^{*}\vec e_\imath\tilde\Xi_L)]$, with $\sum_\imath\partial_\imath J_\imath=0$ on solutions: the time component is a sum over the parts and the spatial component a difference, and the difference is not an error. Three writings are one object — the display, the polar reading $J_t=\varrho\cosh\theta_{\mathrm{rpd}}$, $J_\imath=\varrho\sinh\theta_{\mathrm{rpd}}u_{\mathrm b,k}$, and the Gordon pairing $j_\imath=\operatorname{Sc}(\tilde\Xi^{*}i(ie_\imath\tilde\Xi\vec e_{\mathrm{spt}(\imath)})\vec e_x)$ — the first two agreeing by the polar article's evaluation and the first and third by a slot-by-slot evaluation on a general element. The tempting candidate $\tilde J_{\Phi,\mathrm{sp}}=i\tilde\Xi\tilde\Xi^{*}$ is an element of $\mathbb B$, invariant because the two phases cancel, with the density as its scalar part, but it is not conserved: evaluated on an exact solution that is a superposition of two plane waves, so the cross terms do not vanish by symmetry, its divergence is nonzero. The reason in one sentence: the product carries the two parts with the same sign and the conserved current carries them with opposite signs. The repair is a pairing with one unit $e_\imath$ inserted between the fields and one fixed frame unit on the right, $\vec e_x$ mapping one value sector to the other — and what the algebra does not supply is the choice of those two frame units.

### 6. Stress, and the two settings

| setting | $\tilde A_\Phi$ | equation | propagator |
| --- | --- | --- | --- |
| constant | a fixed element of $\mathbb B_\Phi$ with constant coefficients | algebraic in momentum space, linear with constant coefficients | a finite product of exponentials, computable by squaring |
| operator | a function of position or an operator | covariant components do not commute | no finite product of exponentials |

In the constant setting the solutions are $\tilde\Xi=\exp(-i\frac{2\piϙ}{h}\tilde A_\Phi\cdot R)\tilde\Xi_{\mathrm{free}}$, the stationary points are the same set and the action's value on a solution is the free value, because a constant potential is pure gauge. The one statement that crosses is negative: a constant potential opens no gap, and that says nothing about a non-constant one. The translations give $T_{\imath\jmath}=\sum_p\operatorname{Re}\operatorname{Sc}[\tilde\Xi_p^{*}s_\imath e_\imath\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde\Xi_p]-\delta_{\imath\jmath}\mathcal L$ with the covariant gradient in the current; when the connection depends on position, $\sum_\imath\partial_\imath T_{\imath\jmath}=\frac{ϙ}{2}\operatorname{Re}\operatorname{Sc}[\sum_\imath\tilde F_{\jmath\imath}j_\imath]$, the Lorentz force density, so the matter stress alone is not conserved in a background and the field's own stress takes up the difference. There is no spin current here: the spin of this field is the rotor's and is not a Noether current of the element action. The principle adds the derivation, the one current from one symmetry with its three writings, the sharp failure of the naive bilinear, and the covariant stress; it relabels nothing into a prediction — the equation, its solutions and the action are the standard ones.

## Five-Sentence Summary

1. The coupled action is the free one with covariant gradients in both kinetic terms, and its variation gives two residuals whose vanishing is the coupled Dirac pair, sixteen real equations on sixteen unknowns.
2. The compatibility condition is the covariant wave equation with a curvature term, so the coupling changes compatibility only through the curvature.
3. Localizing the central phase breaks only the derivative term, and the unique abelian repair is the covariant derivative with $\delta\tilde A_\Phi=-\tilde\nabla_\Phi\Gamma$, which the equation alone could not have selected.
4. The conserved current has a sum over the parts in its time component and a difference in its space components, agrees with the polar and Gordon writings, while the invariant bilinear $i\tilde\Xi\tilde\Xi^{*}$ fails conservation because it gives both parts the same sign.
5. The stress tensor carries the covariant gradient and its divergence in a background equals the Lorentz force density, and the constant setting's closed form and no-gap statement do not transfer to the operator setting.

## One-Sentence Version

The coupled Dirac equation follows from one functional by variation, the coupling is the unique abelian repair forced by localizing the central phase, and the conserved current is a unit-inserted pairing with frame units the algebra does not choose — unlike the invariant bilinear, which is not conserved.

## What This Simplification Omits

- The conventions section, the reality proof, the loop phase and flux discussion, the coefficient bookkeeping in the variation, the open questions and the notation table.

Kept: the claim; the symbol list; the action with the two operators and the reality remark; the variation with both residuals, the count and the compatibility equation; the forcing argument with the mass term's safety and the uniqueness statement; the constraints-versus-orbit distinction; the current with all three writings and the failure mechanism plus the residual gap; and the two-setting table with the stress and Lorentz-force result.
