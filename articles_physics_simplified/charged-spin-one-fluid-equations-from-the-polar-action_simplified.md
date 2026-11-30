# __The Charged Spin-One Fluid from the Polar Action: Compressibility, Covariant Vorticity and Three Currents (simplified)__

----> <a href="../articles_physics/charged-spin-one-fluid-equations-from-the-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Every change the coupling makes to the vector fluid is a statement about which terms of the action the connection reaches: it reaches the derivative term and not the algebraic mass term, so the pressure survives unchanged while the vorticity becomes covariant and the fluid becomes compressible, and the four extra parameters of the polar word carry one conserved density — the phase's — and not two.

**Symbols:** $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the polar word with $\varrho>0$ the scale, $\theta_{\mathrm{pha}}$ the phase, $\tilde U$ the boost, $\tilde u$ the rotor; $S[\tilde A]=\int\mathrm{d}^{4}r[\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)-\frac12 4\pi^{2}\nu_m^{2}\langle\tilde A\rangle_\natural]$ the action, $\tilde F$ the field strength, $\tilde F_{\mathrm{gco}}$ its covariant form, $\langle\cdot\rangle_\natural$ the Minkowski square; $\tilde\nabla_\Phi$ the gradient, $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$ the covariant one, $ϙ$ the charge, $h$ the action quantum; $\nu_m=\frac{mc}{h}$ with $m$ the mass, $c$ the speed of light; $r$ the scale in the field strength, $\Omega$ the direction's derivative term, $\mathrm{d}r\wedge u$ the scale gradient, $u$ the velocity; $\varepsilon_\imath$ the metric signs, $J_{\mathrm{chg}}$ the phase's conjugate current; $\epsilon$ energy density, $p$ pressure.

## The Load-Bearing Ideas

### 1. The connection reaches one term only

The action is the free Proca action with the ordinary gradient replaced by the covariant one in the derivative term and nowhere else, $S[\tilde A]=\int\mathrm{d}^{4}r[\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)-\frac12 4\pi^{2}\nu_m^{2}\langle\tilde A\rangle_\natural]$, and the replacement is the whole of the coupling. The mass term is algebraic and contains no derivative, so there is no gradient for the connection to enter — that single fact is the source of half the article's findings. The field term changes in kind and not only in letters: with ordinary gradients the field strength is $r\Omega+\mathrm{d}r\wedge u$, a term in the direction's derivative plus a term in the scale's, while the covariant field strength gains a third term bilinear in the potential and the field. The kinetic term is a sigma-model term, the parameters being coordinates on an eight-dimensional target with the chart's metric, and its role in the fluid reading is to supply the inertia.

### 2. The phase's equation is charge conservation

Varying $\theta_{\mathrm{pha}}$, which appears in the derivative term through the covariant gradient and in the mass term's invariant, gives $\sum_\imath\varepsilon_\imath\partial_\imath J_{\mathrm{chg},\imath}=0$ for the phase's conjugate current. The charge current is therefore conserved for every $m$, including zero, which is the fluid article's statement with the action route's reason. The phase's current is not the number current: the number current's divergence is the Lorenz condition, and at this rung the Lorenz condition is covariant while the number current is not conserved. The phase is the chart's symmetry direction, and that is what makes it a fluid variable — a fluid's charge is a conserved density, a conserved density is a shift symmetry's Noether charge, and the phase's shift is exactly that symmetry.

### 3. The scalar part is the constraint, and the constraint is compressible

The scalar part of the field equation forces $\operatorname{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)=0$, the covariant Lorenz condition, exact and blind to the frame — one equation on eight parameters. The ordinary divergence does not vanish, and using the constraint its value is $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\pi iϙ}{h}\langle\tilde A\rangle_\natural=-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$: the field's ordinary divergence is the field's own complex norm, and the fluid's expansion is its amplitude. The free fluid was incompressible because the divergence of its velocity vanished identically; here the expansion is a source, so the constraint is compressible. The objection that a fluid whose expansion is its own amplitude has no equation of state does not stand: the expansion being the amplitude is the statement that the volume element is tied to the density.

### 4. The pressure survives and the vorticity does not

The mass term is untouched, so the equation of state is the free one: the stiff $\epsilon=p=\frac12m^{2}\varrho^{2}$ came from the mass term's being a pure power of the modulus. The field term is covariantized, so the vorticity is not the free one: $F_{\mathrm{gco}}=r\Omega+\mathrm{d}r\wedge u+\frac{2\pi iϙ}{h}\operatorname{Vect}(\tilde A_\Phi^{\natural}\tilde A)$, and the third term is bilinear in the potential and the field, which is what makes the flow rotational where the free flow could not be. In the fluid's Euler equation the acceleration is the contraction of the covariant curl with the flow, so the force is no longer a density gradient alone. The equation of state's survival and the vorticity's change are compatible because they are statements about different terms — the pressure is the mass term's, the vorticity is the derivative term's.

### 5. The rotor is not a second fluid

The free word has four parameters and no room for an orientation; the coupled word has eight, the extra four being the phase and the rotor, and the corpus's open question is whether the extra four can be read as a second fluid. This article settles it against: a fluid is a conserved density and a flow, a conserved density is a shift symmetry's Noether charge, the phase's shift is a symmetry of the action including the mass term, and the rotor has no symmetry. Therefore the extra parameters carry one conserved density and not two: the phase's is the charge current, conserved for every mass, while the rotor's has no current because it has no symmetry. What the rotor does do is enter the mass term and the metric, so it changes the energy and the inertia and not the transport — the signature of a shape parameter rather than a fluid's degree of freedom.

### 6. Three currents, one conservation law

| current | what it is | conserved |
| --- | --- | --- |
| the response $m^{2}\tilde A$ | the field's own value, which the equation sets equal to the divergence of the field strength | no — a four-vector, not a current in the conservation sense |
| the direction $\tilde A/\varrho$ | the unit flow, the velocity | no — carries no charge, and its divergence is the expansion |
| the charge bilinear | the phase symmetry's Noether current | yes, for every $m$, and vanishing on the real slice |

Three currents and one conservation law is the rung's count, and it is what makes the charged vector fluid different in kind from the free one, which had one current and no charge.

## Five-Sentence Summary

1. The connection enters the action only through the derivative term, because the mass term is algebraic and has no gradient, and the field strength changes in kind by acquiring a bilinear term.
2. Varying the phase gives a charge current conserved for every mass including zero, while the number current is not conserved because its divergence is the Lorenz condition.
3. The scalar part forces the covariant Lorenz condition exactly, and the ordinary divergence equals $-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, so the expansion is the amplitude and the fluid is compressible.
4. The pressure stays stiff at $\epsilon=p=\frac12m^{2}\varrho^{2}$ because the mass term is untouched, while the vorticity becomes covariant through the bilinear term, so the flow can rotate where the free flow could not.
5. The four extra parameters give one conserved density, the phase's, and not two, since the rotor has no symmetry and changes energy and inertia rather than transport, leaving three currents and one conservation law.

## One-Sentence Version

Because the connection reaches the derivative term and not the mass term, the charged spin-one fluid keeps its stiff equation of state, acquires a covariant vorticity and an expansion equal to its amplitude, and gains exactly one new conserved density — the phase's — while the rotor remains a shape parameter.

## What This Simplification Omits

- The conventions section, the sigma-model metric's detail, the objection's full rebuttal, the open questions, and the notation table.

Kept: the claim; the symbol list; the action with the mass term's obstruction and the field strength's three terms; the phase variation with the two currents' contrast; the compressibility with both divergences and the equation-of-state objection; the pressure and the covariant vorticity with the Euler remark; the rotor argument with its warrant; and the three-row current table.
