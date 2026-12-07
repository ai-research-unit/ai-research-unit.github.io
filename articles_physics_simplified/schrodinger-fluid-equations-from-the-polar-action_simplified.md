# __Schrödinger Fluid Equations from the Polar Action: Continuity and Guidance as Two Euler–Lagrange Equations (simplified)__

----> <a href="../articles_physics/schrodinger-fluid-equations-from-the-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Varying the polar action of the Schrödinger field in the eight parameters of the word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ gives the fluid equations as coordinates' Euler–Lagrange equations: $\theta_{\mathrm{pha}}$'s equation is continuity for the phase momentum, which is the charge density $\varrho^{2}\cosh\theta_{\mathrm{rpd}}$, and $\varrho$'s equation is the guidance equation with the quantum potential.

**Symbols:** $\varrho>0$ the scale, $\rho_{\mathrm{num}}=\varrho^{2}$ the proper density; $-\frac{\pi}{2}<\theta_{\mathrm{pha}}\le\frac{\pi}{2}$ the central phase with $S_{\tilde\Xi}=\frac{1}{2\pi}\theta_{\mathrm{pha}}$; $\theta_{\mathrm{rpd}}\ge0$ the boost rapidity with $\gamma=\cosh\theta_{\mathrm{rpd}}$; $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ the charge density; $\vec u_{\mathrm b}$, $\vec u_{\mathrm r}$ unit vectors; $\theta_{\mathrm{axr}}\in[0,2\pi]$ the rotor angle; $\vec\Omega$ the rotor's angular velocity; $V=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}(\vec h_\Psi\cdot\vec u_{\mathrm b})$ the polar potential; $Q=-\frac{1}{4\pi^{2}}\Delta_\Phi\varrho/(2m\varrho)$ the quantum potential; $\mathcal A_\imath=\tilde\Xi^{-1}\partial_\imath\tilde\Xi$; $\nu_m=mc$.

## The Load-Bearing Ideas

### 1. The action, in two settings

In the constant setting the action is $S[\tilde\Xi,\tilde\Xi^{*}]=\int\mathrm{d}t'\,\mathrm{Sc}[\frac{i}{4\pi}(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi)-\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi]$; in the operator setting the Hamiltonian term is replaced by the gradient term with zero connection, $\int\mathrm{d}t'\mathrm{d}^{3}x\,\mathrm{Sc}[\frac{i}{4\pi}(\cdots)-\frac{c}{8\pi^{2}\nu_m}\sum_\imath(\partial_\imath\tilde\Xi)^{*}(\partial_\imath\tilde\Xi)]$. Because the word is invertible, every derivative is the field times the logarithmic derivative $\mathcal A_\imath=\tilde\Xi^{-1}\partial_\imath\tilde\Xi$, which is the sum of four objects — a real central scale rate, a central imaginary phase rate, a Hermitian boost connection, and a real-vector rotor connection — the four types of the algebra.

### 2. Two cases of the substitution

On the central class, $\theta_{\mathrm{rpd}}=0$ and $\tilde u_{\mathrm r}=\varepsilon e_t$, so the word has three parameters and the kinetic term is $-\frac{1}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}$; the action becomes Madelung's $\mathcal L_{\mathrm{fl}}=-\rho_{\mathrm{num}}(\partial_{t'}S_{\tilde\Xi}+\frac{(\vec\nabla_\Phi S_{\tilde\Xi})^{2}}{2m}+V)-\frac{c}{8\pi^{2}\nu_m}(\vec\nabla_\Phi\varrho)^{2}$, which is cited, not re-derived. On the general word all four factors appear: $L=-\frac{1}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}+\frac{1}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}(\vec\Omega\cdot\vec u_{\mathrm b})-\varrho^{2}V$, and the cross term is the part the central class cannot show.

### 3. The fluid Lagrangian, and what its gradient term is

$-\rho_{\mathrm{num}}(\partial_{t'}S+(\vec\nabla S)^{2}/2m+V)-\frac{c}{8\pi^{2}\nu_m}(\vec\nabla\varrho)^{2}$: four terms, and **the gradient's coefficient is fixed by the mass alone**, so it is not a coupling one could switch off. **Two absences**: no term in $\dot\varrho$ (the density has no inertia) and none in $\vec\nabla\theta$ outside the square.

**The quantum potential is the functional derivative of the gradient energy**: with $\mathcal E_{\mathrm{gr}}[\rho_{\mathrm{num}}]=-\frac{c}{32\pi^{2}\nu_m}\int\sum(\partial_\imath\rho_{\mathrm{num}})^{2}/\rho_{\mathrm{num}}$, one integration by parts gives $\delta\mathcal E_{\mathrm{gr}}/\delta\rho_{\mathrm{num}}=Q$ where $Q=-\frac{1}{4\pi^{2}}\Delta\varrho/(2m\varrho)$. Three readings: $Q$ is a **chemical potential** (energy cost of one more particle at fixed volume, a property of the medium that vanishes at uniform density), **not a potential** given from outside; the **quantum stress is that functional's stress read as a pressure**; and the fluid is **Korteweg, not Euler**, because its stress depends on density gradients.

**And the mass current cannot see $Q$.** It is $\partial\mathcal L/\partial(\partial S)$, so no term in $\varrho$ alone can enter it, however large: it would take a term mixing $\partial S$ with $\varrho$, and the box has none. **Translation invariance sees both terms**, so the quantum potential is a stress and not a flow.

### 4. One functional in three charts, failing in the same place

The element, polar and fluid actions are **one functional in three coordinate systems**; each is kept for what it alone shows — the algebra's symmetry, the count of constraints, the medium's interpretation. And the word is a bijection onto the $N$-regular elements, not the algebra: at $\varrho=0$ the phase is undefined, so the **chart** fails while **the action does not**. Same set, two languages, no disagreement beyond where the description stops.

### 5. The phase's equation is continuity

Varying $\theta_{\mathrm{pha}}$ by the Euler–Lagrange equation $\partial_{t'}\frac{\partial\mathcal L}{\partial(\partial_{t'}\theta_{\mathrm{pha}})}+\sum_\imath\partial_\imath\frac{\partial\mathcal L}{\partial(\partial_\imath\theta_{\mathrm{pha}})}=0$ gives, on the central class, $\partial_{t'}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0$ with $\vec v=\frac{\vec\nabla_\Phi S_{\tilde\Xi}}{m}$. Three warrants: it is one coordinate's equation and not a combination — the equation route obtains continuity by multiplying the wave equation by $\tilde\Xi^{*}$ and subtracting, a construction, whereas here nothing is constructed. It does not use the frame's equations: it contains $\varrho$, $\theta_{\mathrm{rpd}}$ and $\vec u_{\mathrm b}$ only as coefficients, with no uncontracted derivative of them, so it is compatible with any frame. And the conserved object is not $\varrho^{2}$ on the general word: it is the phase momentum $-\frac{1}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}=-\frac{1}{2\pi}\rho_{\mathrm{chg}}$, the charge density; the two coincide only on the central class, up to normalisation. The coefficient of the phase's rate is $p_{\theta_{\mathrm{pha}}}=-\frac{1}{2\pi}\rho_{\mathrm{chg}}$.

### 6. The scale's equation is guidance

Varying $\varrho$ on the central class gives the quantum Hamilton–Jacobi equation $\partial_{t'}S_{\tilde\Xi}+\frac{(\vec\nabla_\Phi S_{\tilde\Xi})^{2}}{2m}+V+Q=0$ with $Q=-\frac{1}{4\pi^{2}}\frac{\Delta_\Phi\varrho}{2m\varrho}$. The derivation is one line and it is where $Q$ comes from: the gradient energy is quadratic in $\vec\nabla_\Phi\varrho$, so its variation produces a divergence. The objection — that varying a density gives a density equation and not a guidance equation, since it contains no trajectory — is answered by the fact that the guidance equation is a statement about the phase's gradient, which is the flow velocity, and the density equation fixes that gradient. On the general word the quantum potential keeps the Laplacian and the frame adds nothing to it; the frame enters the guidance only through $V$, and since $V$ depends on $\theta_{\mathrm{rpd}}$ and $\vec u_{\mathrm b}$, the pair does not close without the frame's equations.

### 7. Four frame coordinates are not transported

Of the eight coordinates only the phase's rate appears in the action, so the four frame momenta $p_\varrho$ and the frame's others vanish identically in the constant setting: a coordinate whose momentum vanishes is a coordinate the action does not transport. The fluid's density and phase are transported; the frame's orientation is not, so the frame is not a fluid variable, and the system has four primary constraints that are second class. This is a statement about the chart, not the field: a first-order action has one rate per coordinate at most, and the constraints are the price of writing the field's first-order form. The fluid does nothing with them, and that is the point — its two equations are the two coordinates whose momenta do not vanish. Contrast the rungs above: at the Klein–Gordon rung the action is second order, no momentum vanishes, and the count of equations equals the count of coordinates; at the spinor rung the action is first order again. Noether: translation invariance gives the stress, phase invariance gives the current — the charge being $-\frac{1}{2\pi}\rho_{\mathrm{chg}}$ — and there is no separate spin current, because the rotor's momentum vanishes, so the action supplies no conserved spin. The one frame statement the fluid uses: the flow's velocity is the boost's direction and the rapidity is the flow's Lorentz factor.

### 8. The viscosity bar does not transfer, but inviscidity survives

The spin-zero fluid bars viscosity *structurally*: $\Box_\Phi$ is second order and even in time with a real coefficient, so a first-order, reversal-odd dissipative term cannot exist.

**That argument has nothing to say here**, because first order in time is what this equation *is* — it is the reason the Hessian is degenerate and four momenta vanish. What survives is reversibility under the **anti-linear** involution $\mathcal{T}:\tilde\Xi(r'_t)\mapsto\tilde\Xi^{*}(-r'_t)$, which reverses time only by reversing the complex structure at the same time. A dissipative term is not invariant under it, so the fluid is inviscid — but the bar is in the complex structure, not in the order of the operator. "The algebra bars viscosity at every rung" would be false as stated; "this fluid is inviscid because its only reversible structure is anti-linear" is the correct, rung-local statement.

### 9. Three things the first-order equation no longer has

| second-order rung | this rung |
|---|---|
| $\tilde V\tilde V^{\natural}=-c^{2}-2Q/m$ bounds $\lvert\vec v\rvert<c$ and puts $\gamma$ in the inertia and the density | no norm, no bound, no $\gamma$; $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}$ |
| the temporal slot's sign gives two sheets, hence the antiparticle | one sheet; the density is a norm and cannot change sign |
| a dispersion constraint: the mass shell | none; the Hamilton–Jacobi equation constrains nothing |

Each is a property of the **order of the equation**, not of the correspondence. A reader who takes the relativistic fluid's two sheets, its $\gamma$ or its mass shell as features of the fluid-wave map will look for them here and conclude the map has failed.

## What the Article Does Not Claim

No new equation and no new solution: on the central class the pair is Madelung's, standard since 1927, and the article claims nothing there. The general word's frame equations are stated structurally, and their explicit gradients in the operator setting are not computed. The claim added is an identification, not a result: each fluid equation is a coordinate's equation rather than a combination of components, and the phase's conjugate momentum is the charge density and not the proper density — which the central class cannot show. And the polar decomposition is relabelled from a lens for reading one equation to a set of coordinates whose equations are the fluid's.

## Five-Sentence Summary

1. The polar action written in the eight parameters of the word has each derivative as a four-type logarithmic derivative.
2. On the central class it reduces to Madelung's Lagrangian; on the general word a boost cross term appears.
3. Varying the phase gives continuity, whose conserved density is the charge density, not the proper density.
4. Varying the scale gives the quantum Hamilton–Jacobi equation with Madelung's quantum potential, the frame entering only through $V$.
5. The four frame momenta vanish, so the frame is untransported and the fluid carries no spin.

## One-Sentence Version

The polar action's eight coordinate equations are the fluid equations, with continuity carrying the charge density and guidance carrying the quantum potential, and with no spin because the rotor is not transported.

## What This Simplification Omits

- The conventions restatement; the slot-by-slot operator-setting computation; the derivation of the vanishing momenta and the second-class algebra; the Noether tensor components; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; both settings of the action; the central-class and general-word Lagrangians; continuity with its three warrants; guidance with the objection and answer; the four vanishing momenta, the no-spin statement, the not-added qualifications, and the two rung-local statements — that the companion's parity bar on viscosity does not transfer while inviscidity survives as an anti-linear involution, and that the norm, the second sheet and the mass shell are what the second derivative was doing.
