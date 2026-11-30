# __The Lagrangian and the Spin-Zero Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-spin-zero-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin-zero fluid's action, $\mathcal{L}_{\mathrm{fl}}=-\frac{m\rho_{\mathrm{num}}}{2}[\sum_\imath V_{\Phi,\imath}V_{\Phi,\imath}+c^2]-\frac{hc}{8\pi^2\nu_m}\sum_\imath(\partial_\imath\varrho)^2$, has two terms and both are energies per proper volume, its two variations give continuity and the mass shell, the acceleration law is the shell's gradient rather than a third equation, and the gradient energy is indefinite at this rung because the operator is the d'Alembertian and not the Laplacian.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ the scalar field with $\varrho$ the amplitude and $\varepsilon=\pm1$ the branch sign; $\rho_{\mathrm{num}}=\varrho^2$; $S_{\tilde\Xi}=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $V_{\Phi,\imath}=\partial_\imath S_{\tilde\Xi}/m=\partial_\imath\theta_{\mathrm{pha}}/\nu_m$; $\rho_{\mathrm{fr}}=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=\varrho^2$ the frame density, the rapidity being trivial at this rung; $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$; $Q_{\mathrm{qnt}}=-\frac{h^2}{4\pi^2}\Box_\Phi\varrho/(2m\varrho)$ the quantum potential; $\nu_m=mc/h$; $\mathcal{L}_{\mathrm{fl}}$ the Lagrangian density.

## The Load-Bearing Ideas

### 1. The action: a dust term and a gradient energy

In the scalar case the bracket is $\mathcal{A}_\imath=\partial_\imath\ln\varrho+i\partial_\imath\theta_{\mathrm{pha}}$, and $\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\sum_\imath\varepsilon_\imath\mathcal{A}_\imath\mathcal{A}_\imath^{*})=\rho_{\mathrm{fr}}[(\partial_\imath\ln\varrho)^2+(\partial_\imath\theta_{\mathrm{pha}})^2]$, with the frame density equal to $\rho_{\mathrm{num}}$ at this rung.

The action is $\mathcal{L}_{\mathrm{fl}}=-\frac{m\rho_{\mathrm{num}}}{2}[\sum_\imath V_{\Phi,\imath}V_{\Phi,\imath}+c^2]-\frac{hc}{8\pi^2\nu_m}\sum_\imath(\partial_\imath\varrho)^2$: a dust term, which is the mass shell multiplied by a density, and a gradient energy. The dust term's bracket is the shell's left-hand side — the bracket is $\sum_\imath V_\imath V_\imath+c^2$, which the fluid article sets equal to $-2Q_{\mathrm{qnt}}/m$. The two terms are energies per proper volume, and the current is not: $\rho_{\mathrm{num}}$ is the proper density and the action is written against proper volume, while the current's temporal component is $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$.

### 2. Two variations, two equations, and the third as a gradient

Varying the phase gives continuity: since $\mathcal{L}_{\mathrm{fl}}$ depends on $S_{\tilde\Xi}$ only through $\sum_\imath V_\imath V_\imath$, $\partial_\imath(\partial\mathcal{L}_{\mathrm{fl}}/\partial(\partial_\imath S_{\tilde\Xi}))=0$ becomes $\partial_\imath(\rho_{\mathrm{num}}V_{\Phi,\imath})=0$, which is $\partial_\imath J_{\Phi,\imath}=0$ — the current being the Noether current of the global phase shift.

Varying the amplitude gives the mass shell with the quantum potential inside: the gradient term varies as $\delta\int-\frac{hc}{8\pi^2\nu_m}\sum_\imath(\partial_\imath\varrho)^2=+\frac{hc}{(2\pi)^2\nu_m}\int\Box_\Phi\varrho\,\delta\varrho$, and with $\delta\varrho=\delta\rho_{\mathrm{num}}/(2\varrho)$ the contribution per unit $\delta\rho_{\mathrm{num}}$ is $\frac{h^2\Box_\Phi\varrho}{8\pi^2m\varrho}=-Q_{\mathrm{qnt}}$; adding the dust term's $-\frac{m}{2}[\ldots]$ gives $\sum_\imath V_{\Phi,\imath}V_{\Phi,\imath}=-c^2-\frac{2Q_{\mathrm{qnt}}}{m}$, the fluid article's display, arrived at as an equation of motion.

The acceleration law is the gradient of the shell and not a third equation: differentiating in space with $\partial_jp_\imath=\partial_\imath p_j$ and $\partial_jE=-\partial_tp_j$ gives $\frac{d\vec p}{dt}=-\frac{1}{\gamma}\vec\nabla_\Phi Q_{\mathrm{qnt}}$ with $\frac{d}{dt}=\partial_t+\vec v\cdot\nabla$. The action's contribution is not the algebra but the status: the shell is what the variation produced, so the force law is the gradient of an equation of motion and not of a constraint.

### 3. The gradient energy is indefinite

The sign of the second term is not uniform, and the reason is the operator's: with the corpus's conventions the temporal component of a four-gradient carries an $i$, so $\sum_\imath(\partial_\imath\varrho)^2=\sum_j(\partial_j\varrho)^2-(\partial_{r_t^{\prime}}\varrho)^2$ — a difference and not a sum. So the gradient energy is bounded neither above nor below and the fluid has no positive-definite energy functional.

Three consequences: the quantum potential changes sign, since with an indefinite $\Box_\Phi$ a density varying in time contributes with the opposite sign to one varying in space; the action cannot see the sign $\varepsilon$, because $\varepsilon$ does not appear in it; and the functional has no ground state — which is not a defect of the fluid reading but the reason the relativistic object of this block is a field and not a particle. At the rung below the form is definite, the Schrödinger fluid's gradient energy being $\frac{hc}{8\pi^2\nu_m}\int(\vec\nabla_\Phi\varrho)^2$, a sum of squares; that difference is the whole difference between the two rungs.

### 4. There is no subsidiary condition

Two fields, two equations, nothing left over: the phase's variation gives continuity, the amplitude's the energy relation, and the acceleration law is the gradient of the second. The velocity's definition is what is mistaken for a constraint: it is a function of the phase's gradient and the potential, fixed by the fields rather than constrained alongside them — a definition carried into the action is not a constraint on the variation. The mass term adds a determination and not a constraint: it fixes the amplitude through the energy relation and leaves the phase's rate free, so two and two survives the coupling. What the section does not claim: not that the fluid equals the element form in canonical structure — the equivalence is the chart's, and the chart's velocity is what makes the counts agree.

### 5. A count, and why it matters

The count is exact: two real fields, $\varrho$ and $S_{\tilde\Xi}$, give two Euler–Lagrange equations, continuity and the shell, with no constraint surface to reduce; the hand check differentiates the shell $\sum_\imath V_\imath V_\imath=-c^2-2Q_{\mathrm{qnt}}/m$ and obtains $\frac{\partial\vec V}{\partial r_t^{\prime}}+(\vec V\cdot\vec\nabla_\Phi)\vec V=-\vec\nabla_\Phi(Q_{\mathrm{qnt}}/m)$, the acceleration law with the quantum potential as its only force beyond inertia — one differentiation, no new postulate. Why the count matters: a Lagrangian with two fields and two equations is not over-determined, and a fluid whose acceleration follows from its shell is a fluid with no independent pressure.

### 6. The stress, and the ledger

Invariance under translations gives the canonical tensor $T_{\imath\jmath}=(\partial_\jmath S_{\tilde\Xi})\frac{\partial\mathcal{L}_{\mathrm{fl}}}{\partial(\partial_\imath S_{\tilde\Xi})}+(\partial_\jmath\varrho)\frac{\partial\mathcal{L}_{\mathrm{fl}}}{\partial(\partial_\imath\varrho)}-\delta_{\imath\jmath}\mathcal{L}_{\mathrm{fl}}$, splitting into the dust's part, with $\partial\mathcal{L}_{\mathrm{fl}}/\partial(\partial_\imath S_{\tilde\Xi})=-\rho_{\mathrm{num}}V_{\Phi,\imath}$ giving $-m\rho_{\mathrm{num}}V_{\Phi,\jmath}V_{\Phi,\imath}$, and the gradient's — which is the fluid article's stress up to an improvement, and the action supplies the reason its identity holds.

It also explains the asymmetry between the rungs: at the first-order rung the stress has no flux and no energy density separate from the fluid, because the action has one time derivative, so there is nothing to project away.

The ledger. Adds: the mass shell as an equation of motion rather than a constraint, with the correct status of the acceleration law; the absence of an equation of state as the absence of a term; and the identification of $\rho_{\mathrm{num}}$ as the density. Does not add: no new equation — continuity and the shell are the pair, and the boxed law their gradient — no new solution, no closure because nothing is open at this rung, and no thermodynamics, because the action's energy is mechanical. The second ledger, for the full element: it adds the two-sided pressure, longitudinal and transverse components differing because the frame distinguishes a preferred direction at each point, and the second-order formulation as a fluid statement — the medium carries a stress and not only a flow. It adds no new equation and no new solution; it inherits the uncharged character, the local invariance of the scale and the nodal exception, and it inherits worse the frame's determination, which is reconstructed from the element and not fixed by a potential.

## Five-Sentence Summary

1. The fluid action is a dust term plus a gradient energy, both energies per proper volume, written against the proper density rather than the current's charge density.
2. Varying the phase gives continuity and varying the amplitude gives the mass shell with the quantum potential inside it, so the acceleration law is the shell's gradient.
3. Because the operator is the d'Alembertian the gradient energy is a difference of squares, hence indefinite, so the quantum potential changes sign and the functional has no ground state.
4. There is no subsidiary condition: the velocity is a definition, the mass term is a determination, and the count is two fields and two equations.
5. The translation current is the fluid's stress up to an improvement, and the principle adds status and identifications but no new equation or solution.

## One-Sentence Version

The spin-zero fluid's action has two terms, gives continuity and the mass shell as its two equations, makes the acceleration law their gradient, and has an indefinite gradient energy because it is built on the d'Alembertian.

## What This Simplification Omits

- The open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the bracket computation and the frame-density equality; the full action display; the dust-bracket/shell identification; the proper-volume versus charge-density distinction; both variations with the explicit gradient-term variation and the $-Q_{\mathrm{qnt}}$ contribution; the shell display; the acceleration law with $\gamma$; the status remark; the operator-sign computation with the temporal $i$; the three consequences including $\varepsilon$'s absence and the no-ground-state reading; the Schrödinger rung comparison; the no-subsidiary-condition argument with the velocity definition, the mass term and the not-canonical caveat; the count with the hand check and the acceleration display; why the count matters; the canonical stress with its dust part and the first-order-rung asymmetry; and both ledgers, including the two-sided pressure, the stress-versus-flow statement, and the frame-determination loss.
