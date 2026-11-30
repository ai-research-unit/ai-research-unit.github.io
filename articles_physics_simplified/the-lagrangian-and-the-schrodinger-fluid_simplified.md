# __The Lagrangian and the Schrödinger Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-schrodinger-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the fluid variables the Schrödinger fluid's Lagrangian is $\mathcal L_{\mathrm{fl}}=-\rho_{\mathrm{num}}(\partial_{t^{\prime}}S+\frac{(\vec\nabla_\Phi S)^{2}}{2m}+V)-\frac{hc}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$, four terms and no quantum potential; varying the phase gives continuity, varying the amplitude gives the quantum Hamilton–Jacobi equation whose gradient is the acceleration law, the velocity is a definition and not an independent field, and the quantum potential is exactly the functional derivative $\delta\mathcal E_{\mathrm{grad}}/\delta\rho_{\mathrm{num}}=Q$ — a chemical potential, not a potential.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with $e_t=1$, $\vec e_\imath^{2}=-e_t$, $i$ central, $\operatorname{Sc}$ the coefficient of $e_t$; $\tilde\Xi=\varrho e^{i\theta_\varepsilon}e_t$ the word, $\varrho$ the amplitude, $\theta_{\mathrm{pha}}$ the phase, $\rho_{\mathrm{num}}=\varrho^{2}$ the density; $S$ the phase's action variable, $\vec v=\vec\nabla_\Phi S/m$ the velocity, $m$ the mass; $V$ the external potential; $h$ the action quantum, $c$ the speed of light, $\nu_m=\frac{mc}{h}$ the mass wave number; $\mathcal E_{\mathrm{grad}}$ the density-gradient energy; $Q=-\frac{h^{2}}{4\pi^{2}}\frac{\Delta_\Phi\varrho}{2m\varrho}$ the quantum potential; $\sigma_{Q,ij}$ the quantum stress; $\vec\digamma_{\mathrm{lgr}}$ the Lagrange multiplier; $\xi_{\mathrm{pot}},\eta_{\mathrm{pot}}$ the Clebsch potentials; $\Delta_\Phi,\Box_\Phi$ the Laplacian and d'Alembertian; $\mathrm D/\mathrm Dt=\partial_{t^{\prime}}+\vec v\cdot\nabla$ the material derivative; $\vec j_{\mathrm m}$ the mass current.

## The Load-Bearing Ideas

### 1. The action has four terms and no quantum potential

The bilinears of the element action reduce to $\operatorname{Re}\operatorname{Sc}[i\tilde\Xi^{*}\partial_{t^{\prime}}\tilde\Xi]=-\rho_{\mathrm{num}}\partial_{t^{\prime}}\theta_{\mathrm{pha}}$, $\operatorname{Re}\operatorname{Sc}[\partial_j\tilde\Xi^{*}\partial_j\tilde\Xi]=(\partial_j\varrho)^{2}+\varrho^{2}(\partial_j\theta_{\mathrm{pha}})^{2}$ and $\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)=\rho_{\mathrm{num}}$, and multiplying by $\frac{h}{2\pi}$ gives the boxed Lagrangian. The scale contributes $\pm i\varrho\dot\varrho$ to the kinetic term, which is imaginary and drops out of the real part, so the density carries no inertia at this rung. The four terms are the phase term, the kinetic energy of the flow, the external potential's energy and the energy stored in the density's gradient; the last is the only term that survives when the phase is constant, and its coefficient is $\frac{h^{2}}{4\pi^{2}}/2m$ per unit of $(\vec\nabla_\Phi\varrho)^{2}$, fixed by the mass and by nothing else. What is absent is informative: there is no term in $\dot\varrho$ and no term in $\vec\nabla_\Phi\theta$ outside the square, no barotropic pressure, and no quantum potential — the quantum potential is produced by the variation and is not in the density.

### 2. The velocity is not canonical

No time derivative of $\vec v$ appears, so its conjugate momentum vanishes identically on every configuration — the fluid form of the four vanishing momenta of the polar action. Promoting $\vec v$ to an independent field with a multiplier, $\mathcal L_{\mathrm{fl}}=\rho_{\mathrm{num}}(-\partial_{t^{\prime}}S-\frac{m\vec v^{2}}{2}-V)-\frac{hc}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}+\vec\digamma_{\mathrm{lgr}}\cdot(\vec v-\vec\nabla_\Phi S/m)$, makes the constraint the chart's, carrying no physics, and at the rungs above the velocity's place is taken by the rapidity whose momentum also vanishes identically. A rotational fluid needs two more fields and cannot be written with $\vec v$ alone: if the flow is not a gradient the velocity must be represented with the pair $(\xi_{\mathrm{pot}},\eta_{\mathrm{pot}})$.

### 3. The two variations

Since $\mathcal L_{\mathrm{fl}}$ depends on $S$ only through $\partial_{t^{\prime}}S$ and $\vec\nabla_\Phi S$, the phase gives continuity $\partial_{t^{\prime}}\rho_{\mathrm{num}}+\sum_j\partial_j(\rho_{\mathrm{num}}v_j)=0$ with $\vec v=\vec\nabla_\Phi S/m$; the current $\vec j=\rho_{\mathrm{num}}\vec v$ is both the canonical one and the Noether current of the phase shift. Varying the amplitude — in $\varrho$ and not in $\rho_{\mathrm{num}}$, because $\varrho$ is the coordinate — gives $\delta\int-\frac{hc}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}=\frac{hc}{(2\pi)^{2}\nu_m}\int\Delta_\Phi\varrho\delta\varrho$ and, dividing by $2\varrho$, the quantum Hamilton–Jacobi equation $\partial_{t^{\prime}}S+\frac{(\vec\nabla_\Phi S)^{2}}{2m}+V+Q=0$. That is one equation and not two: its gradient is the acceleration law $\frac{\mathrm D\vec v}{\mathrm Dt}=-\frac{1}{m}\vec\nabla_\Phi(V+Q)$, because $\vec\nabla_\Phi(\vec\nabla_\Phi S)^{2}/2m=(\vec v\cdot\nabla)\vec v$ when the vorticity vanishes. Two real fields and two real equations, with the velocity a function of the phase; the action has no constraint and needs no multiplier, unlike the spin-one fluid whose unit condition is a genuine relation among independent variables.

### 4. The quantum potential is a functional derivative

Writing the gradient energy as $\mathcal E_{\mathrm{grad}}[\rho_{\mathrm{num}}]=\frac{hc}{32\pi^{2}\nu_m}\int\frac{(\vec\nabla_\Phi\rho_{\mathrm{num}})^{2}}{\rho_{\mathrm{num}}}=\frac{hc}{8\pi^{2}\nu_m}\int(\vec\nabla_\Phi\varrho)^{2}$, the two forms being equal by the chain rule $\vec\nabla_\Phi\rho_{\mathrm{num}}=2\varrho\nabla\varrho$, its variation is $\delta\mathcal E_{\mathrm{grad}}=-\frac{hc}{8\pi^{2}\nu_m}\int\delta\rho_{\mathrm{num}}\frac{\Delta_\Phi\varrho}{\varrho}=\int\delta\rho_{\mathrm{num}}Q$, so $\frac{\delta\mathcal E_{\mathrm{grad}}}{\delta\rho_{\mathrm{num}}}=Q$. Hence the quantum potential is not a potential but the chemical potential of a density-gradient energy — the change in the fluid's energy when a particle is added at fixed volume — the quantum stress is the same object read as a pressure through $\partial_j\sigma_{Q,ij}=-\rho_{\mathrm{num}}\partial_iQ$, and the fluid is of Korteweg type rather than Euler type. The sign is that of a pressure: $Q$ is positive at the centre of a localised packet and falls as the density falls, so $\vec\nabla_\Phi Q$ points inward there.

### 5. The currents, and what the quantum potential touches

The phase rotation is a symmetry and its current is the mass current $\rho_{\mathrm{num}}=\varrho^{2}$, $\vec j_{\mathrm m}=\rho_{\mathrm{num}}\vec v$, conserved by the continuity equation; translation invariance gives the energy–momentum, and there the quantum potential appears. The split is forced because the quantum potential is a functional derivative of a term depending on $\varrho$ and not on $S$, while the mass current is the derivative of the action with respect to the phase. The density is positive and the current flows with the phase's gradient, so the mass current's sign is the orientation of $S$; there is no charge here and therefore no sign convention to fix. The energy is not the mass shell's value but the Legendre transform of the boxed Lagrangian, and the two differ by the quantum potential. Not claimed: no new equation, since the Euler–Lagrange equations are the block's two and the third is their gradient; no new solution, the flow being the block's flow; and no closure, the reading being a reading of the same content and not a different theory. The chart fails at $\varrho=0$, where the phase is undefined.

## Five-Sentence Summary

1. The fluid Lagrangian has four terms — phase, flow kinetic energy, external potential, density-gradient energy — and no quantum potential.
2. The velocity is not canonical, its conjugate momentum vanishing identically, so the multiplier version's constraint is the chart's.
3. The phase's variation gives continuity and the amplitude's gives the quantum Hamilton–Jacobi equation, whose gradient is the acceleration law.
4. The quantum potential is the functional derivative of the density-gradient energy, a chemical potential, whose quantum stress is a Korteweg-type pressure.
5. The mass current is the phase symmetry's Noether current, the energy differs from the shell's value by the quantum potential, and the chart fails only at $\varrho=0$.

## One-Sentence Version

The Schrödinger fluid's action holds four terms and no quantum potential, because the quantum potential is what the density-gradient term becomes when the amplitude is varied — a chemical potential of the density's gradient, not a potential.

## What This Simplification Omits

- The comparison of the same functional across the element, limit and fluid charts, the discussion of the nodal set and the direction of the map, the frame remarks, the notation table and the further-reading list.

Kept: the claim; the symbol list; the four-term Lagrangian with its absences; the non-canonical velocity with its multiplier form and vortex fields; both variations with the acceleration law; the functional-derivative proof with its chain rule and the pressure reading; and the currents with the not-claimed list.
