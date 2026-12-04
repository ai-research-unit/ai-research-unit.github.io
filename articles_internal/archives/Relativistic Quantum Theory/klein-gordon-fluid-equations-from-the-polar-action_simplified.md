# __Klein–Gordon Fluid Equations from the Polar Action: Continuity, Mass Shell and the Frame's Transport (simplified)__

----> <a href="klein-gordon-fluid-equations-from-the-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Varying the eight-coordinate polar action gives the fluid's equations one for one: continuity is the phase's equation, the mass shell with the quantum potential is the scale's, the remaining six are the frame's transport, and no momentum vanishes because the action is second order.

**Symbols:** $\varrho>0$ the scale with $\rho_{\mathrm{num}}=\varrho^2$ the proper density; $\theta_{\mathrm{pha}}$ the phase with $S_{\tilde\Xi}=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $\theta_{\mathrm{rpd}}\ge0$ the rapidity with $\gamma=\cosh\theta_{\mathrm{rpd}}$; $\theta_{\mathrm{axr}}\in[0,2\pi]$ the rotor angle; $\mathcal A_\imath=\tilde\Xi^{-1}\partial_\imath\tilde\Xi$ the bracket; $G_{ab}$ the parameter metric; $\varepsilon_\imath$ the metric signs; $\tilde V_\Phi$ the four-velocity; $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$; $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$; $Q_{\mathrm{qnt}}=-\frac{h^2}{4\pi^2}\frac{\Box_\Phi\varrho}{2m\varrho}$.

## The Load-Bearing Ideas

### 1. The action and what each term can do

The functional is $S=\int d^4x\{\operatorname{Sc}[\tilde\Xi^*\tilde\Xi\,\mathcal A_\imath\mathcal A_\imath^*]-\operatorname{Sc}[\tilde\Xi^*\tilde\Xi]4\pi^2\nu_m^2\}$, summed over the four slots with the metric signs, and the split is decisive: the kinetic term is quadratic in the bracket, so it is second order in the parameters and supplies the metric, while the mass term is algebraic, supplying no metric and only a potential. Written in parameters the kinetic term is $\frac12\sum_{a,b}\varepsilon_a\varepsilon_bG_{ab}(q)\partial_\imath q_a\partial_\imath q_b$ with $G$ built from the frame, and the rapidity enters it twice. On the central class, $\theta_{\mathrm{rpd}}=0$ and $\tilde u_{\mathrm r}=\varepsilon e_t$, the metric collapses to $(1,\varrho^2)$ in scale and phase, the cross terms vanish, and the action is Madelung's with a mass, $\mathcal L=-\varrho^2(\sum_\imath\varepsilon_\imath\partial_\imath S_{\tilde\Xi}\partial_\imath S_{\tilde\Xi}+m^2c^2)-\frac{hc}{8\pi^2\nu_m}\sum_\imath\varepsilon_\imath(\partial_\imath\varrho)^2$, up to the corpus's normalization.

### 2. The phase's equation is continuity

The phase appears in the bracket and nowhere else, its bracket being the central imaginary part, so its Euler–Lagrange equation is a divergence: $\partial_\imath\frac{\partial\mathcal L}{\partial(\partial_\imath\theta_{\mathrm{pha}})}=0$ implies $\sum_\imath\varepsilon_\imath\partial_\imath(\rho_{\mathrm{num}}V_{\Phi,\imath})=0$, which is $\partial_\imath J_{\Phi,\imath}=0$ with $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$. This is continuity and not a conservation law with an extra name: the current is the density times the four-velocity, and the four-velocity is the phase gradient over the mass, so the equation says the divergence of that current vanishes. The general word adds nothing to this equation: the phase's bracket is one type, the coefficient is the frame density, and the frame appears only as a factor outside the divergence — a factor the divergence differentiates. The objection, that a conserved density which is not positive definite is not a fluid's density, is correct and is the relativistic rung's central defect: the charge density changes sign with the branch, because the energy does.

### 3. The scale's equation is the mass shell

The scale appears in the kinetic term through the weight and in the mass term algebraically, and its equation is a mass shell with a curvature term: $\sum_\imath\varepsilon_\imath V_{\Phi,\imath}V_{\Phi,\imath}=-c^2-\frac{2Q_{\mathrm{qnt}}}{m}$ with $Q_{\mathrm{qnt}}=-\frac{h^2}{4\pi^2}\frac{\Box_\Phi\varrho}{2m\varrho}$ on the central class. The derivation in one line: the gradient energy is quadratic in $\partial_\imath\varrho$, so its variation is a divergence of $\partial_\imath\varrho$, dividing by $\varrho$ turns the divergence into the logarithmic curvature, and the result is the mass shell with the quantum potential. What the general word adds, and it is the article's second result: the weight is $\varrho^2\cosh\theta_{\mathrm{rpd}}$, so varying $\varrho$ at fixed frame gives the mass shell multiplied by the frame factor — the rapidity's gradient enters the shell. The pressure comes from the mass term: algebraic, it contributes to the stress and not to the metric, along the flow, with its equation of state fixed by the coefficient.

### 4. The frame's equations, and where the pair closes

Six coordinates remain and their equations are the frame's: the rapidity's equation and the two boost-axis equations are the transport of the frame along the flow, the rotor's are the transport of the orientation, and on the central class the frame is frozen and the equations are identities. The count is eight coordinates, eight equations, all second order, no vanishing momentum — the action is regular in form, and the regularity of the Hessian is a property of the metric and not a theorem about the reduced system. The pair closes as a pair of equations for $\varrho$ and $\theta_{\mathrm{pha}}$ only where the frame is frozen; where it is not, the mass shell contains the rapidity's gradient and the pair does not close. The objection that a fluid whose equations do not close is not a fluid is answered by the shell: on the mass shell the rapidity is the flow's Lorentz factor — $\cosh\theta_{\mathrm{rpd}}=E/(mc^2)$ — and the frame's transport becomes a statement about the flow.

### 5. No constraints, because the action is second order

The action is second order, so no momentum vanishes identically and there is no primary constraint, unlike the first-order rungs where six momenta vanish. Why the order decides: a first-order action carries one rate per coordinate at most, and a coordinate whose rate is absent has zero momentum and an equation that is a constraint; a second-order action carries a rate squared, so the momentum is not identically zero. What the fluid gains from the absence: no Dirac bracket, no reduced phase space, no constraint surface — the fluid's two equations are the field's, the frame's six are the field's, and the count is eight and eight.

### 6. The coupling is a shift, and it reaches exactly two brackets

Replacing $\mathcal A$ by $\mathcal A+2\pi iϙA/h$ **expands into three pieces**: the free kinetic term, the interaction, and a **quadratic term** that "current times potential" omits — and the quadratic term is what makes the action locally invariant *and* the stress gauge-invariant. The substitution is a **shift and not a factor** (the connection is central; the weight cannot see a central addition), so the Hessian is unmoved and **the coupling cannot create a constraint**. It reaches the **scale's** bracket in the temporal slot (real addition) and the **phase's** in the three spatial ones (imaginary), and the boost's and rotor's nowhere.

**What the shift leaves alone is the whole kinematics**, stated from the same substitution in [The Lagrangian and the Charged Spin–Zero Fluid](../../../articles_physics_simplified/criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination_simplified.html): continuity with the mechanical current, the shell with $\pi$ for $p$, and the quantum potential untouched because it varies $|\nabla\varrho|^{2}$. **The type argument explains all three at once** — a central addition can move the phase and the scale and nothing else. **The Lorentz force is not a term**: it is what the mechanical momentum does when the coupled shell is differentiated. **No spin**, because the addition is central — one type says it. And the one redundancy *is* the charge: the phase's momentum is both the Noether charge and the source of the connection's equation.

### 7. The Noether currents, and the ledger

Translation gives the stress, computed as the chart's energy–momentum, its two pieces the frame's sigma-model term and the mass term, with the metric's cross terms making it differ from the canonical one; phase shift gives the charge current, and that current is continuity's — the phase's equation is the conservation of the phase's momentum, and the phase's momentum is the current. There is no spin current: the rotor's momentum is not zero, since the action is second order and every coordinate is canonical, but the rotor is not a spin direction — at the scalar rung it rotates the field's value and carries no angular momentum.

The ledger: the route adds the exact statement that the pair closes only where the frame is frozen and that the frame carries the rapidity's gradient into the mass shell, the on-shell identification $\cosh\theta_{\mathrm{rpd}}=E/(mc^2)$, and the relabelling of "the mass shell is a constraint" — under the equation route the shell is a condition imposed on the velocity, under the action route it is the variation of the scale, and its status as an equation of motion is what the action route changes. It adds no new equation and no new solution: the pair is the relativistic Madelung pair, and the frame's explicit equations in the operator setting are stated structurally but not printed.

## Five-Sentence Summary

1. The action's kinetic term supplies the metric and its mass term only a potential, so the eight coordinates carry eight second-order equations.
2. The phase's variation is the divergence of the density times the four-velocity, which is continuity.
3. The scale's variation is the mass shell with the quantum potential, multiplied by the frame factor once the frame is not frozen.
4. The remaining six equations are the frame's transport, so the pair closes only where the frame is frozen and the rapidity becomes the flow's Lorentz factor on shell.
5. Because the action is second order no momentum vanishes, so the fluid has no constraints, and its Noether currents are stress, charge and no spin.

## One-Sentence Version

Varying the eight-coordinate polar action yields continuity from the phase and the mass shell with the quantum potential from the scale, leaving six frame equations and no constraints, so the pair closes only where the frame is frozen.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the explicit frame gradients in the operator setting.

Kept: the claim; the symbol list; the functional with both terms' roles and the parameter-metric form; the central-class collapse with the Madelung Lagrangian; the phase equation with the continuity reading, the general-word remark and the negative-density objection; the scale equation with $Q_{\mathrm{qnt}}$, the one-line derivation, the frame factor and the pressure; the frame's six equations with the closure condition and the on-shell identification; the eight-and-eight count and the Hessian remark; the no-constraint argument with the first-order contrast and what the fluid gains; the Noether currents including the no-spin statement; and the ledger of what is added, not added, and relabelled.
