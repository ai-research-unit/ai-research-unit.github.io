# __Schrödinger Fluid Equations from the Polar Action: Continuity and Guidance as Two Euler–Lagrange Equations (simplified)__

----> <a href="../articles_physics/schrodinger-fluid-equations-from-the-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. With $h=1$, $\hbar=1/(2\pi)$ and $\nu_m=m$.

**Claim.** The polar action of the scalar Schrödinger field has two coordinates, the scale $\varrho$ and the phase $\theta_{\mathrm{pha}}$. Varying the phase gives continuity and varying the scale gives the guidance equation, each as one coordinate's Euler–Lagrange equation and not as a combination of components. The conserved object is the density $\rho=\varrho^{2}$, and the quantum potential is the functional derivative of the gradient energy.

**Symbols:** $\varrho>0$ the scale, $\rho=\varrho^{2}$ the density; $\theta_{\mathrm{pha}}$ the phase with $S=\theta_{\mathrm{pha}}/(2\pi)$; $\vec v=\vec\nabla_\Phi S/m$ the flow; $V(\vec r)$ the real potential; $\digamma_{\mathrm{qnt}}=-\Delta_\Phi\varrho/(8\pi^{2}m\varrho)$ the quantum potential; $\mathcal E_{\mathrm{gr}}$ the gradient energy; $\mathcal L_{\mathrm{fl}}$ the fluid Lagrangian; $m$ the mass.

## The Load-Bearing Ideas

### 1. Two routes to one pair, and what the action route adds

The equation route writes $i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$, substitutes the polar form, and separates real and imaginary parts by hand. The action route writes the functional, varies it in each coordinate, and reads the equations off. **Both give Madelung's pair, and the agreement is not the point: the assignment is.** The equation route leaves the reader to decide which combination is continuity; the action route names each equation by the coordinate it came from.

### 2. The action in the word, and the absence of a cross term

$$
S[\Xi,\Xi^{\star}]=\int\mathrm{d}t'\,\mathrm{d}^{3}x\left[\frac{i}{4\pi}\left(\Xi^{\star}\partial_{t'}\Xi-(\partial_{t'}\Xi^{\star})\Xi\right)-\frac{1}{8\pi^{2}m}\sum_k(\partial_k\Xi)^{\star}(\partial_k\Xi)-V\,\Xi^{\star}\Xi\right].
$$

With $\Xi=\varrho e^{i\theta}$, $\theta=2\pi S$, the antisymmetrised kinetic term is $\frac{1}{2\pi}\varrho^{2}\dot\theta$, so

$$
\mathcal L_{\mathrm{fl}}=-\rho\left(\partial_{t'}S+\frac{(\vec\nabla_\Phi S)^{2}}{2m}+V\right)-\frac{1}{8\pi^{2}m}(\vec\nabla_\Phi\varrho)^{2},\qquad \rho=\varrho^{2}.
$$

**The element-valued writing had a boost's rapidity multiplying the phase's rate and a rotor's angular velocity beside it. Here the phase's rate is multiplied by $\varrho^{2}$ and nothing else.** A fluid with no internal degree of freedom has no cross term to transport, and the action says so before any equation is varied.

### 3. The gradient energy, and the quantum potential as its derivative

Because $\sum_k(\partial_k\varrho)^{2}=\frac{1}{4}\sum_k(\partial_k\rho)^{2}/\rho$, the last term is a functional of the density alone:

$$
\mathcal E_{\mathrm{gr}}[\rho]=\frac{1}{32\pi^{2}m}\int\frac{\sum_k(\partial_k\rho)^{2}}{\rho},
\qquad
\frac{\delta\mathcal E_{\mathrm{gr}}}{\delta\rho}=\digamma_{\mathrm{qnt}}=-\frac{\Delta_\Phi\varrho}{8\pi^{2}m\varrho}.
$$

Three readings follow. **$\digamma_{\mathrm{qnt}}$ is a chemical potential**, the cost of one more particle at fixed volume, computed from the medium and vanishing at uniform density; calling it a potential makes it look given from outside, and it is not. **The quantum stress is that functional's stress read as a pressure**, so the force is the divergence of a stress a gradient energy exerts on itself. **And the fluid is Korteweg, not Euler**, because its stress depends on density gradients, which is exactly what the fourth term supplies.

**The mass current cannot see $\digamma_{\mathrm{qnt}}$.** It is $\partial\mathcal L_{\mathrm{fl}}/\partial(\vec\nabla_\Phi S)=-\rho\vec\nabla_\Phi S/m$, and no term built from $\varrho$ alone can enter it. It would take a term mixing $\vec\nabla_\Phi S$ with $\varrho$, and the box has none. **Translation invariance sees both terms, so the quantum potential is a stress and not a flow.**

### 4. The phase's equation is continuity

The phase enters only through its rate and its gradient, so its Euler–Lagrange equation is a conservation law in the strict sense, and it is

$$
\partial_{t'}\rho+\vec\nabla_\Phi\cdot\left(\rho\vec v\right)=0,\qquad \vec v=\frac{\vec\nabla_\Phi S}{m}.
$$

**It is a coordinate's equation and not a construction**: the equation route obtains continuity by multiplying the wave equation by $\Xi^{\star}$ and subtracting its conjugate, whereas here nothing is constructed. **It closes on its own**, since it contains $\rho$ and $\vec v$ and no other object. **And the conserved object is the density**: in the element-valued writing it was the charge density $\varrho^{2}\cosh\theta_{\mathrm{rap}}$, and with a scalar field the Lorentz factor is $1$ and the two coincide.

### 5. The scale's equation is guidance

Varying $\varrho$ gives the quantum Hamilton–Jacobi equation,

$$
\partial_{t'}S+\frac{(\vec\nabla_\Phi S)^{2}}{2m}+V+\digamma_{\mathrm{qnt}}=0,\qquad \digamma_{\mathrm{qnt}}=-\frac{\Delta_\Phi\varrho}{8\pi^{2}m\varrho}.
$$

**The derivation is one line**: the gradient energy is quadratic in $\vec\nabla_\Phi\varrho$, so its variation produces a divergence, and the divergence divided by $\varrho$ is $\digamma_{\mathrm{qnt}}$. The objection that varying a density gives a density equation and no trajectory is answered by what the pair is: the guidance equation states that the flow is the phase gradient, and the density equation transports the density along it. **And the pair closes exactly here**, because the potential is a function of position alone, so no frame equation is needed to close it.

### 6. One vanishing momentum, and the viscosity bar that does not transfer

The action is first order in time, so $p_\varrho=\partial\mathcal L_{\mathrm{fl}}/\partial\dot\varrho=0$ identically while $p_{\theta}=-\rho/(2\pi)$. **One primary constraint, second class with the guidance equation.** The element-valued writing had four of eight momenta vanish, and the difference is the measure of how much of that structure belonged to the carrier.

**The second-order rung's parity argument does not apply here.** There the wave operator is second order and even in time with a real coefficient, so a first-order dissipative term cannot appear. Here the first-order term is the leading term, and taken literally the argument forbids the very term the equation is built from. **What survives is an anti-linear involution**, $\mathcal{T}:\Xi(r'_t)\mapsto\Xi^{\star}(-r'_t)$, under which the free equation's two terms have opposite parity and a term $\nu\Delta_\Phi\Xi$ has none. The fluid is inviscid, but the bar is in the complex structure and not in the order of the operator.

### 7. What the first-order equation no longer has

| second-order rung | this rung |
| --- | --- |
| a norm that bounds $\lvert\vec v\rvert<1$ and puts $\gamma$ in the inertia | no norm, no bound, no $\gamma$ |
| the temporal slot's sign gives two sheets, hence the antiparticle | one sheet; the density is a norm and cannot change sign |
| a dispersion constraint: the mass shell | none; the Hamilton–Jacobi equation constrains nothing |

Each is a property of the order of the equation and not of the correspondence. **A reader who carries the relativistic fluid's two sheets, its $\gamma$ or its mass shell into this chart will look for them and conclude the map failed.**

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The fluid pair and its flow line as beable are that reading; the continuity equation carries the density along the flow and the frequency statement is the empirical bridge the pair does not use.

## Five-Sentence Summary

1. The polar action has two coordinates, and each fluid equation is one coordinate's Euler–Lagrange equation rather than a combination of components.
2. The substitution gives Madelung's Lagrangian with no cross term, because a scalar field has no internal degree of freedom to transport.
3. Varying the phase gives continuity, whose conserved object is the density, the charge density having coincided with it.
4. Varying the scale gives the guidance equation with the quantum potential, which is the functional derivative of the gradient energy and hence a stress and not a flow.
5. One momentum vanishes rather than four, and the fluid is inviscid by an anti-linear involution rather than by a parity argument.

## One-Sentence Version

The scalar polar action's two coordinate equations are the fluid's continuity and guidance equations, with the density as the conserved object and the quantum potential as the derivative of a gradient energy.

## What This Simplification Omits

- The conventions restatement; the slot-by-slot check of the action's signs; the proof of the functional derivative; the fuller three readings of $\digamma_{\mathrm{qnt}}$; the chart-failure discussion at a node; the constraint algebra; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the two routes and the assignment; the action and its boxed Lagrangian; the gradient energy with $\digamma_{\mathrm{qnt}}$ as its derivative and the three readings; continuity with the density as the conserved object; guidance with its one-line derivation; the single vanishing momentum; the anti-linear involution replacing the parity bar; and the table of what the first-order equation does not have.
