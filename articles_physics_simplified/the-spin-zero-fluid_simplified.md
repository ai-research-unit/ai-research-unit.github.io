# __The Spin-Zero Fluid (simplified)__

----> <a href="../articles_physics/the-spin-zero-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On a central field the polar word collapses to a scale, an action and a sign, and the resulting pair of equations is the whole of a fluid — a continuity equation for the charge density and an energy equation that is the mass shell with the amplitude's curvature added — with no third equation and no equation of state.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$; $\rho_{\mathrm{num}}=\varrho^2$ the marker (proper) density; $S_{\tilde\Xi}=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ the action, modulo $h$; $\varepsilon=\pm1$ the branch; $\tilde P_\Phi=iEe_t+\vec p$ the four-momentum with $E=-\partial S_{\tilde\Xi}/\partial r_t^{\prime}$ and $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$; $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^2\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$ the quantum potential; $\tilde V_\Phi=\tilde P_\Phi/m$; $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ with $\gamma=E/m$; $\omega_{\imath\jmath}$ the vorticity 2-form.

## The Load-Bearing Ideas

### 1. The word collapses to three data

On a central field two factors of the complete polar word have nothing to carry — the boost needs a rapidity and an axis, the rotor an angle and an axis, and a central element supplies neither — so the word collapses to $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ with $\rho_{\mathrm{num}}=\varrho^2$, $S_{\tilde\Xi}=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ and $\varepsilon=\Xi_t/(\varrho e^{i\theta_{\mathrm{pha}}})=\pm1$. The sign is $\pm1$ because a central element has $B^2=0$, and the parent's identity $\varepsilon=\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)$ reads $1\cdot(\pm1)$: the boost is trivial and the rotor is the half turn of the phase — read off the element rather than chosen. Three data remain at each event and they are the fluid's: the scale is the marker density, the angle is the action, and the branch is the sign.

### 2. The amplitude equation is the mass shell with a curvature

Writing the momentum as the algebra does gives $E^2-|\vec p|^2=m^2+2m\digamma_{\mathrm{qnt}}$ with $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^2\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$: the only thing the amplitude does is shift the mass shell, and it shifts it by a curvature — the d'Alembertian of the amplitude over the amplitude, not a function of the density's value. A constant amplitude has $\Box_\Phi\varrho=0$ — a plane wave is one instance, a wave with a uniform envelope another — so $\digamma_{\mathrm{qnt}}=0$ and the shell is $\langle\tilde P_\Phi\rangle_\natural=-m^2$.

### 3. The transport equation is the continuity equation

With $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$, the scalar part of the divergence is $\frac{1}{m}[\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\nabla_\Phi S_{\tilde\Xi})-\frac{\partial}{\partial r_t^{\prime}}(\rho_{\mathrm{num}}\frac{\partial S_{\tilde\Xi}}{\partial r_t^{\prime}})]$, and the bracket is the transport equation; conservation and the imaginary part of the equation are the same equation, not two that agree.

### 4. The conserved density is the charge density, not the marker density

The current's temporal slot is the charge density and its spatial part the marker density times the velocity: $\tilde J_\Phi=ic\rho_{\mathrm{chg}}e_t+\rho_{\mathrm{num}}\frac{\vec p}{m}$ with $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$, $\gamma=E/m=\cosh\theta_{\mathrm{rap}}$ and $\vec v=\vec p/(m\gamma)=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. In physical time, with $\partial_{r_t^{\prime}}=\partial_t$, the transport equation is $\partial_t\rho_{\mathrm{chg}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{chg}}\vec v)=0$ — the conserved density is the charge density. The algebra is one line: $\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec p)=m\nabla\cdot(\rho_{\mathrm{chg}}\vec v)$ because $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ and $\rho_{\mathrm{num}}\gamma=\rho_{\mathrm{chg}}$. The marker density obeys a different equation, and the difference is time dilation: $\rho_{\mathrm{num}}$ is the density in the fluid's own frame, $\rho_{\mathrm{chg}}$ in the frame where the flow is measured. And the scalar field has no boost factor, so $\gamma$ is signed: on the negative sheet $E<0$, so $\gamma<0$ and the four-velocity is past-directed — the sign defect, not a pathology of notation.

### 5. The Euler equation, the vorticity, and no equation of state

A fluid's acceleration law is the gradient of its energy equation: differentiating the mass shell in space gives $E\partial_jE-p_{\imath}\partial_jp_{\imath}=m\partial_j\digamma_{\mathrm{qnt}}$, which reduces to $\mathrm{d}\vec p/\mathrm{d}t=-\gamma^{-1}\vec\nabla_\Phi \digamma_{\mathrm{qnt}}$ — the acceleration is minus a gradient per unit mass, with no remainder, and the potential it names is $\digamma_{\mathrm{acc}}=\digamma_{\mathrm{qnt}}/m$.

The velocity is a gradient, so the vorticity 2-form $\omega_{\imath\jmath}=\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}$ with $v_{\Phi,\imath}=\frac{1}{m}\partial_{\imath} S_{\tilde\Xi}$ vanishes identically off the nodes, because partial derivatives commute. The circulation of the momentum is quantised only by a node: for a loop linking no nodal line, $\oint\vec p\cdot d\vec l=\oint\nabla S_{\tilde\Xi}\cdot d\vec l=0$ because $S_{\tilde\Xi}$ is single-valued. The curl of the three-velocity is not the vorticity: since $\vec v=\vec p/(m\gamma)$ and $\vec p$ is a gradient, $\vec\nabla_\Phi\times\vec v=\vec\nabla_\Phi(\frac{1}{m\gamma})\times\vec p$, which need not vanish — the reason is that $\vec v$ is not the spatial part of a four-vector, $\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ is. The scalar fluid is irrotational in the covariant sense, always, off the nodes; the spinor fluid is not.

There is no equation of state: a fluid has one when its pressure is a function of its density at the same event, and here the reason there is none is the curvature in $\digamma_{\mathrm{qnt}}$, which depends on the gradients of the density and not on the density alone. The quantum term looks like a pressure — the non-relativistic name is "quantum pressure" — but the name is a name. The class has a name too: a fluid whose stress depends on the density's gradients is a Korteweg fluid, and a Korteweg fluid has no equation of state. What exists is a stress and not a pressure: the quantum force has the divergence form $\partial_{\imath}\sigma_{j\imath}$. The reader's check is the order of the derivatives: a barotropic pressure makes the force density $-p^{\prime}(\rho_{\mathrm{num}})\vec\nabla_\Phi\rho_{\mathrm{num}}$, first order in the density's gradient, while the force density here is $\rho_{\mathrm{num}}\gamma^{-1}\vec\nabla_\Phi \digamma_{\mathrm{qnt}}$ and $\digamma_{\mathrm{qnt}}$ already carries two derivatives of $\ln\rho_{\mathrm{num}}$, so the force is third order — and no function of the density's value can turn two derivatives into none. A thermal fluid at a point has an equation of state because its state is a density operator with a temperature; this fluid has no temperature and no state.

### 6. The criterion, the two sheets, and the ledger

The reverse map's criterion has four items, and the scalar fluid meets all four read on four-vectors and three read in a frame: the velocity is a gradient for $\tilde V_\Phi$ but for $\vec v$ only up to $\gamma$; the flow is irrotational identically off the nodes; every force is a gradient covariantly with $\digamma_{\mathrm{acc}}=\digamma_{\mathrm{qnt}}/m$; and the potential is a function of the density degenerately, $V=0$. The force item is exact in four-vector form, one line of the mass shell: $\sum_{\jmath} p_{\jmath}\partial_{\jmath} p_{\imath}=-m\partial_{\imath} \digamma_{\mathrm{qnt}}$ implies $\sum_{\jmath} V_{\jmath}\partial_{\jmath} V_{\imath}=-\partial_{\imath}\frac{\digamma_{\mathrm{qnt}}}{m}$ and $\sum_{\jmath} V_{\jmath} V_{\jmath}=-1-\frac{2\digamma_{\mathrm{qnt}}}{m}$; the normalisation is invertible only where the quantum potential vanishes. The two frame failures carry $\gamma$ for one reason: $\vec v$ is not the spatial part of a four-vector, $\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ is.

The mass shell is two-sheeted and both sheets carry the same fluid.

| sheet | $E$ | $\rho_{\mathrm{chg}}$ | $\rho_{\mathrm{num}}$ | the four-velocity |
| --- | --- | --- | --- | --- |
| positive frequency | $>0$ | $>0$ | $>0$ | future-directed |
| negative frequency | $<0$ | $<0$ | $>0$ | past-directed |

The amplitude is positive on both sheets and the energy is not: the marker density is $\varrho^2$, which cannot be negative, so the sign comes from the temporal component of the four-velocity. The parent's two defects are one mechanism here, and the transport equation cannot tell the sheets apart: it is linear in $\partial S_{\tilde\Xi}/\partial r_t^{\prime}$ and invariant under $S_{\tilde\Xi}\to-S_{\tilde\Xi}$, and both rows satisfy it with the same amplitude.

The ledger: established are the collapse to three data, the pair exactly with no term dropped, the mass shell with $2m\digamma_{\mathrm{qnt}}$, the current and the identification of conservation with the transport equation, the Euler equation, the vanishing vorticity and the absence of an equation of state. Interpretation is that the pair is a fluid's equations rather than a rewriting with fluid words — the warrant being the count, the types of the factors and the non-relativistic limit. Not claimed: that the fluid's linear equation makes its data linear, since they obey the nonlinear system and the interference term is the measure; and not claimed that the barotropic condition is met. Among the three fluids of the block this is the only column that is a gradient flow, which single fact explains four rows of the comparison at once — zero vorticity, circulation fixed by one function's winding, a force that is a gradient, and a degenerately density-dependent potential.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The pair $(\rho_{\mathrm{chg}},\vec j)$ with $\rho_{P}=\lvert\rho_{\mathrm{chg}}\rvert$ and $\vec v=\vec j/\rho_{P}$, and the flow line of $\vec v$ as the beable, are that reading here; continuity carries $\rho_{P}$ along the flow and the reading is exact off the nodal set.

## Five-Sentence Summary

1. On a central field the word collapses to a scale, an action and a sign, the last being the phase's half turn read off the element.
2. The amplitude equation is the mass shell shifted by the quantum potential, a curvature rather than a function of the density's value.
3. The transport equation is continuity, whose conserved density is the charge density $\gamma\rho_{\mathrm{num}}$ and not the marker density.
4. The gradient of the energy equation is the acceleration law, the vorticity 2-form vanishes because the velocity is a gradient, and no equation of state exists because the stress depends on the density's gradients.
5. The two sheets differ only in the sign of the energy, and the fluid is irrotational in the covariant sense with no constraints and no third equation.

## One-Sentence Version

The spin-zero fluid is a continuity equation for the charge density and an energy equation that is the mass shell plus a quantum curvature, irrotational and with no equation of state.

## What This Simplification Omits

- The non-relativistic limit, the cosmological reading, the open questions, the summary, the notation table, the further reading, and the full three-fluid comparison table.

Kept: the claim; the symbol list; the collapse with the $\pm1$ branch and the parent's identity; the three data; the amplitude equation with the curvature reading and the constant-amplitude case; the transport equation's display; the current's two densities with the one-line algebra, the time-dilation reading and the signed $\gamma$; the Euler equation with $\digamma_{\mathrm{acc}}$; the vorticity's vanishing, the circulation, and the curl-versus-vorticity distinction with the spinor contrast; the no-equation-of-state argument with the Korteweg class, the stress, the derivative-order check and the thermal comparison; the criterion's four items with the force derivation and the invertibility remark; the two-sheet table with the sign mechanism and the transport's blindness; and the full established/interpretation/not-claimed ledger plus the gradient-flow remark.
