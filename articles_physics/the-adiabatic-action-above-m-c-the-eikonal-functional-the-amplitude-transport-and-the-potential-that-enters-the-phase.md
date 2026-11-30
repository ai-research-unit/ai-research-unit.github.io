# __The Adiabatic Action Above $M_{\mathrm{VR}}$: The Eikonal Functional, the Amplitude Transport and the Potential That Enters the Phase__

----> <a href="../articles_physics_simplified/the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The adiabatic corner](wkb-and-eikonal-above-m-c-the-adiabatic-corner-of-the-sixteen-scalars-and-the-helicity-that-does-not-precess.html) states its three products and its three refusals. **Which action is being approximated, and what does the approximation produce as a functional?**

**The answer, in one box.**

$$
\boxed{\;\mathcal{L}\bigl[A e^{2\pi iS/h}\bigr]\;\longrightarrow\;\underbrace{(\partial S)^{2}=\frac{V'(A)}{A}}_{\text{one equation for }S}\quad+\quad\underbrace{\partial\!\cdot\!\bigl(A^{2}\partial S\bigr)=0}_{\text{one equation for }A^{2}}\;}
$$

**The adiabatic corner replaces one field equation by two equations**, and the two are the real and imaginary parts of one substituted action. **The first is the eikonal equation**: the phase's gradient is the local mass shell, and the potential enters it because $V'(A)/A$ is an effective mass. **The second is the transport of the amplitude squared**, and it is the current's conservation written in the corner's variables.

**What the corner is, in one sentence.** A substitution — one fast phase, one slow amplitude — and a counting of gradient orders; **it is not a limit on the momentum and not a statement about any particular solution.** What it approximates is the action, and the error it makes is the amplitude's second derivative measured against the phase's.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, sixteen real scalars, sixteen Weyl fields, fifteen massless connections. **The article's three cases are the scalar's, the fermion's and the connection's**, and the last is where the corner is exact and empty at the same time.

**Position.** First article of this category: this one writes the action in the corner's variables, [the field equations](the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html) derive the corner's two equations from them, and [the fluid](the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic.html) reads them as a flow.

## The Ansatz, and the Two Orders It Produces

**One substitution, written on the scalar and then on the other two sectors.**

$$
\Xi(x)=A(x)\,e^{2\pi iS(x)/h},
\qquad
A=A^{\dagger},
\qquad
S\ \text{real},
$$

**with $A$ varying on a scale long compared with $1/|\partial S|$**, in the units of $\frac{h}{2\pi}$ that make $S$ the phase and $\partial_{\imath}S$ the momentum. **The corpus's corner writes the same object with $h$** — its ansatz is $|\mathbf p|^{-1/2}\exp(\frac{2\pi i}{h}\int\mathbf p\cdot d\mathbf x)$ — and the two are one convention, the phase being $2\pi S/h$: the displays below fold the constant into the units and carry no explicit factor, and the corner's phase shift carries $h$ because it is a number to be computed. The substitution is made inside the action and the orders of the gradient are collected; **the two orders that survive are the two equations of the box**, and the next order is the corner's error.

**The substitution is made one mode at a time, and that is a fact about this phase rather than about the method.** $\Xi$ is Hermitian and its frame is quotiented by the four diagonal phases, so the matrix has no phase coordinate; **what the corner approximates is each of the sixteen real modes separately**, which is [the corner](wkb-and-eikonal-above-m-c-the-adiabatic-corner-of-the-sixteen-scalars-and-the-helicity-that-does-not-precess.html)'s phrase *one scalar mode at a time*. **The complex form is then a bookkeeping device for a real mode's two quadratures**, the real solution being the real part, and the fast average over the phase is what makes the two orders of the box separate. **A reader who reads the substitution as a decomposition of $\Xi$ has read it as a chart, and this is not a chart.**

**The received letter, recorded once.** The literature writes this mode φ; this article writes $\Xi_{\mathrm{mdl}}$, the complex bookkeeping form of one real mode.

**The computation, for one real scalar with a potential, because the matrix case is the same computation sixteen times.**

$$
\mathcal{L}=\tfrac12(\partial\Xi_{\mathrm{mdl}})^{2}-V(\Xi_{\mathrm{mdl}}),
\qquad
\Xi_{\mathrm{mdl}}=A\,e^{2\pi iS/h}
\quad\Longrightarrow\quad
\tfrac12(\partial\Xi_{\mathrm{mdl}})^{2}=\tfrac12\Bigl[(\partial A)^{2}-A^{2}(\partial S)^{2}+2iA\,\partial A\!\cdot\!\partial S-iA^{2}\partial^{2}S\Bigr].
$$

**The term quadratic in $\partial S$ is the real part's leading piece and it is what produces the eikonal equation**; the terms linear in $\partial S$ give the transport equation and a total derivative; **the terms with no $\partial S$ at all are the amplitude's own kinetic energy and the potential.** The counting is the whole method: **the mass shell is quadratic in the gradient, the current is linear, and the back-reaction of the amplitude on itself is the zeroth order.**

**The exact rearrangement, which is the honest way to state the approximation.**

$$
(\partial S)^{2}=\frac{V'(A)}{A}+\frac{\partial^{2}A}{A},
\qquad
\partial\!\cdot\!\bigl(A^{2}\partial S\bigr)=0 .
$$

**The first equation is exact as an identity** once the field equation holds; **the corner is the statement that the second term is negligible**, i.e. that the amplitude's second derivative is small compared with $A$ on the scale $(\partial S)^{2}$. **So the corner's error is not an expansion in a coupling** and it is not the $\alpha_{4}/\pi$ of the loop cut: it is $\partial^{2}A/A$ against $V'(A)/A$, a statement about how fast the amplitude varies.

**The second equation is exact, not approximate, and this is worth separating.** $\partial\!\cdot\!(A^{2}\partial S)=0$ is the conservation of the current $A^{2}\partial S$ and follows from the phase's own redefinition; **it is the statement that the corner's amplitude is a density and its current is a flux**, and it holds to every order in the derivative expansion.

## The Eikonal Functional: The Phase Carries the Potential

**The first equation, read as Hamilton–Jacobi.**

$$
(\partial S)^{2}=m^{2}_{\mathrm{eff}}(A),
\qquad
m^{2}_{\mathrm{eff}}(A)=\frac{V'(A)}{A}.
$$

**For the six-term potential this is one line and it is the article's central formula**, because the potential is a polynomial and the division is exact:

$$
m^{2}_{\mathrm{eff}}(A)=\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}A^{2}+\cdots
$$

**on the trace direction**, where the ellipsis is the traceless block's own gradients and $\Lambda_{4}$ is the quartic combination of [the tree-level action](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html). **So the phase's local mass shell moves with the amplitude**, and the motion is the one a quartic supplies: the phase is faster where the field is larger.

**The three statements this produces, and each is the corner's.**

**The eikonal equation is a Hamilton–Jacobi equation, so the rays are the characteristics of a first-order equation and not trajectories of the field.** The ray velocity is $\partial S/|\partial S|$ in the massless case and $\partial S/\sqrt{(\partial S)^{2}}$ in general, **so the corner has rays and no worldlines**, which is the correct statement for a field whose "velocity" is internal.

**The potential enters the phase, and the entrance is additive along the ray.** For a background potential $V$ the accumulated phase is the corner's

$$
\chi=-\frac{2\pi}{h v}\int V\,dz,
$$

**with $v$ the velocity along the ray**; the $h$ is the one factor a normalisation cannot drop, since $\int V\,dz/v$ is an action and a phase is a number. **With the action measured in units of $\frac{h}{2\pi}$ the display reads $\chi=-\int V\,dz/v$**, and the additive form is the content. **A potential therefore does not bend the ray in this approximation; it shifts the phase**, and the bending is the next order.

**Above $M_{\mathrm{VR}}$ the potential is the scalar's own**, so the phase shift is the field's self-interaction, and it vanishes where the amplitude does. **Below $M_{\mathrm{VR}}$ the same formula would carry the condensate's potential**, which is why the corner is written above $M_{\mathrm{VR}}$ and not at a vacuum.

**The objection.** *An eikonal equation with $V'(A)/A$ is not linear, so there is no superposition of phases.* **Correct, and it is the corner's content rather than its defect**: the eikonal equation is the classical Hamilton–Jacobi equation of a nonlinear theory, its solutions do not superimpose, and the superposition principle returns only in the linearised corner where $V'(A)/A\to m^{2}$ is a constant.

## The Transport Equation Is Current Conservation

**The second equation, and its identity with a familiar statement.**

$$
\partial\!\cdot\!\bigl(A^{2}\partial S\bigr)=0
\qquad\Longleftrightarrow\qquad
\partial\!\cdot\!j=0,
\qquad
j^{\imath}=A^{2}\partial^{\imath}S .
$$

**The current of a complex scalar in the polar chart is exactly this object**, so the transport equation is not a new equation: it is the conservation law that the phase's redefinition makes available. **The corner therefore has one equation for the phase and one for the density, and the second is a conservation law rather than a dynamics** — which is why the corner's amplitude is a density in the fluid reading.

**For the matrix the same statement holds label by label, and the labels' currents do not mix at leading order.**

$$
\partial\!\cdot\!\bigl(\rho_{k}^{2}\,\partial S\bigr)=0,
\qquad k=1,\dots,4,
$$

**because the label kinetic term is diagonal in the chart at the vacuum**, the cross terms being weighted by $(\rho_{k}-\rho_{l})^{2}$. **So the corner's transport is four conservation laws and not one**, and they coincide only where the four labels coincide — which is the symmetric vacuum itself.

**The one-phase assumption is a choice and the article labels it.** The corner assumes one $S$ for the whole matrix, hence one phase and one frequency; **a general $\Xi$ has four label phases**, and the reduction from sixteen to two is a consequence of the assumption and not of the algebra. **A reader who wants sixteen phases has the parent's chart and not this article's**, and the difference is exactly the difference between a corner and a chart.

## The Gauge Sector: Exact, and Empty for the Same Reason

**The connection's eikonal is the transverse plane wave, and it is exact for a commuting wave.**

$$
A_{a,\imath}=\varepsilon_{\imath}\,e^{ik\cdot x}t_{a},
\qquad
k\!\cdot\!\varepsilon=0,
\qquad
k^{2}=0,
$$

**and this is exact at any amplitude when the wave lies along a single generator**, because then $[A_{\imath},A_{\jmath}]\propto[t_{a},t_{a}]=0$ and the curvature is the abelian one. **The same holds for a wave spanning the Cartan**, whose generators commute pairwise. **So "the gauge sector is a free wave and exact" is true and its truth has a condition**: exactness is the commutator's vanishing and not the coupling's.

**Where the wave spans non-commuting directions the corner is leading order only.** The exchange term $-g_{4}f_{abc}A_{b}X_{c}$ is quadratic in the amplitude and therefore of the same order as the zeroth-order terms, **so it is not a correction to the eikonal equation; it is a correction to the amplitude's equation.** That is why the corner's gauge sector is exact and empty: **what it can describe exactly is the commuting wave, and the commuting wave has no self-interaction to describe.**

**The count is the corner's and it is the phase's.** Two polarisations per label at $k^{2}=0$, thirty in all, and the corner preserves the count because it changes no kinematics. **What it drops is the amplitude's back-reaction**, which is where the thirty's interactions live.

## What the Corner Cannot Supply

**Four refusals, and each is the derivative expansion's.**

**No caustic.** At a caustic $\partial^{2}A/A$ is not small, the second-derivative term is comparable to the eikonal term, and the corner's two equations fail together. **The failure is the corner's, not the theory's**: the field equation still holds and the WKB parametrisation stops being useful.

**No interference between rays.** The corner propagates one phase along one ray; two rays meeting require the amplitude to be a sum, and a sum of two WKB solutions is not a WKB solution of the same form.

**No statement below $M_{\mathrm{VR}}$.** The corner's small parameter is the amplitude's variation, and at a condensate the amplitude is constant by definition, so the corner is exact there and trivial. **The interesting regime is the phase's, where the amplitude varies because the potential does.**

**No loop.** The gradient count in this article is not a loop count; **the corner is not a weak-coupling approximation**, which is why it composes with the loop cut instead of replacing it.

**The strongest objection.** *An approximation whose error is $\partial^{2}A/A$ is not quantified anywhere, so the corner is unverifiable.* **The reply is that the corner's error is a derivative count and not a number**: it is the ratio of the amplitude's scale to the phase's, and it is small exactly when the rays are well defined. **A corner is allowed to have a conditional error**, and this one's condition is stated.

## Checks

1. $\tfrac12(\partial\Xi_{\mathrm{mdl}})^{2}$ with $\Xi_{\mathrm{mdl}}=Ae^{2\pi iS/h}$ produces $-\tfrac12A^{2}(\partial S)^{2}$, so the leading real part is the eikonal term and the leading imaginary part is the transport.
2. $(\partial S)^{2}=V'(A)/A+\partial^{2}A/A$ is an identity once the field equation holds; the corner is the neglect of the second term.
3. $\partial\!\cdot\!(A^{2}\partial S)=0$ is the current's conservation and is exact.
4. On the trace direction $V'(A)/A=\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}A^{2}$, which is the coefficient multiplying $c$ in the trace-direction equation $\partial^{2}c+c[\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}c^{2}]=0$.
5. The label transport is four equations, coinciding only where the labels coincide.
6. For $A_{\imath}=\varepsilon_{\imath}e^{ik\cdot x}t_{a}$, $[A_{\imath},A_{\jmath}]=0$, so $F=\mathrm{d}A$ and the free equation is solved at any amplitude.
7. $k\!\cdot\!\varepsilon=0$ with $k^{2}=0$ gives two polarisations per label, $30$ in all.

## Summary

**The adiabatic corner is one substitution applied to the action, and it produces two equations**: an eikonal equation for the phase and a transport equation for the amplitude squared. **The first carries the potential as an effective mass**, which is why the phase shifts where the field is large; **the second is current conservation** and is exact.

**The corner's error is $\partial^{2}A/A$ and not $\alpha_{4}/\pi$**, so the corner and the loop cut are two different approximations that compose. **Its exact sector is the commuting wave**, exact for a reason that is the commutator's vanishing rather than the coupling's.

**What the corner cannot supply are the caustic, the interference, and the amplitude's back-reaction** — three failures of one expansion, and none of them a failure of the phase's equations.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A$, $S$ | the slow amplitude and the fast phase, $\Xi=Ae^{2\pi iS/h}$ |
| eikonal equation | $(\partial S)^{2}=V'(A)/A$, the local mass shell |
| transport equation | $\partial\!\cdot\!(A^{2}\partial S)=0$, the current's conservation |
| $\chi$ | the accumulated phase, $-(2\pi/hv)\int V\,dz$, which is $-\int V\,dz/v$ with the action in units of $\frac{h}{2\pi}$ |
| $\partial^{2}A/A$ | the corner's error, the quantum potential |
| commuting wave | a connection along one generator or the Cartan, where the exchange vanishes |

## Further Reading

- [WKB and Eikonal Above $M_{\mathrm{VR}}$](wkb-and-eikonal-above-m-c-the-adiabatic-corner-of-the-sixteen-scalars-and-the-helicity-that-does-not-precess.html). The corner's three products and three refusals.
- [The Adiabatic Field Equations Above $M_{\mathrm{VR}}$](the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html). The same content derived from the equations of motion.
- [The Adiabatic Fluid Above $M_{\mathrm{VR}}$](the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic.html). The corner read as a flow.
- [The Tree-Level Action Above $M_{\mathrm{VR}}$](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html). The potential's coefficients that enter $m^{2}_{\mathrm{eff}}$.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). $V'(A)/A$ and the trace direction.
