# __Spin-Half Fluid Equations from the Dirac Polar Action: Vorticity as the Curl of the Frame's Gradient (simplified)__

----> <a href="../articles_physics/spin-half-fluid-equations-from-the-dirac-polar-action.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Varying the Dirac polar action with respect to the word's four coordinates forces the spin-half fluid's equations — the phase's equation is exact continuity for the charge density, the rotor's equation is the spin transport with the spin current a momentum and not a bilinear, the scale's equation is a constraint rather than an evolution because the action is first order — while the vorticity is not among the equations at all: it is the frame's Maurer–Cartan form read through the velocity, and the action's display of the frame's spatial gradient block is named and not computed.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the word, with $\varrho>0$ the scale, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ the angle, $\tilde U_{\Psi,\mathrm b}=\exp(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$ the boost with rapidity $\theta_{\mathrm{rpd}}\ge0$, $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$ the rotor with $\theta_{\mathrm{axr}}\in[0,2\pi]$; $\rho_{\mathrm{num}}=\varrho^2$ the proper density; $\gamma=\cosh\theta_{\mathrm{rpd}}$; $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ the charge density; $S_{\tilde\Xi}=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the action variable; $\vec\omega_{\mathrm r}$ the rotor's angular velocity and $\hat n_{\mathrm{rot}}$ its axis; $\nu_m=mc/h$; $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ the velocity; $\omega_{\imath\jmath}=\partial_\imath v_{\Phi,\jmath}-\partial_\jmath v_{\Phi,\imath}$ the vorticity.

## The Load-Bearing Ideas

### 1. The action is first order, and the momenta are the whole hinge

The polar companion's action, quoted and not re-derived: $S=\frac{hc}{4\pi}\int d^4\varrho\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\nabla_\Phi^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\nabla_\Phi\tilde\Xi_R-2\pi\nu_m(\tilde\Xi_L^{*}\tilde\Xi_R+\tilde\Xi_R^{*}\tilde\Xi_L)]$, with the gradient the only derivative.

The kinetic term in closed form is $L_{\mathrm{kin}}=\frac{h}{2\pi}c\varrho^2(\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$, and two features matter, neither present at the scalar rungs: $p_{\theta_{\mathrm{pha}}}=\frac{h}{2\pi}c\varrho^2\cosh\theta_{\mathrm{rpd}}=\frac{h}{2\pi}c\rho_{\mathrm{chg}}$, so the phase momentum is the charge density; and $p_{\theta_{\mathrm{axr}}}=-\frac{h}{2\pi}c\varrho^2\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}$, a vector and not zero, whereas at the scalar rungs the rotor's momentum vanishes.

Written on the frame's parts, the mass bilinear vanishes identically, because the two parts sit in complementary right ideals and $\mathrm{Sc}$ is cyclic; it returns only when the bilinear carries a fixed unit direction. That direction is a ninth object and not a coordinate of the word: the action route at this rung needs data the chart does not supply, and the article does not pretend otherwise.

### 2. The phase's equation is continuity, exactly

The phase appears only in the kinetic term and only linearly in its rate, so $\partial_\imath\frac{\partial L}{\partial(\partial_\imath\theta_{\mathrm{pha}})}=0$ gives $\partial_{r_t^{\prime}}\rho_{\mathrm{chg}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{chg}}\vec v)=0$, the spin-half fluid's continuity equation for the charge density.

Three statements: the conserved object is the charge density and the equation is exact, with no approximation, no weak-field step and no spin correction, the spin not entering continuity at all; the velocity is the frame's, $\vec v$ read from the boost as $ic\tilde U_{\Psi,\mathrm b}^{-2}$, a unit timelike element built from the frame alone, with the density cancelling out of it; and the equation is one coordinate's, and the coordinate is the phase — the equation route reaches the same statement by multiplying the Dirac equation by $\tilde\Xi^{*}$ and taking the scalar part.

### 3. The scale's equation is a constraint, and that is the rung's mark

The scale appears in the kinetic and mass terms as $\varrho^2$ and no rate of $\varrho$ appears anywhere, so its Euler–Lagrange equation is not an evolution equation but the algebraic relation $\frac{\partial L}{\partial\varrho}=0$ among $\dot\theta_{\mathrm{pha}}$, $\vec\omega_{\mathrm r}$, the frame's parameters and $\nu_m$.

This is the guidance equation and it is a constraint: at the scalar rungs the same statement is the mass shell and is an evolution equation because the action is second order, while here it is algebraic and fixes the velocity's norm. The four vanishing momenta — $p_\varrho=0$, $p_{\theta_{\mathrm{rpd}}}=0$, and the two conjugate to the boost axis — vanish identically on every configuration, and the four coordinates are the scale, the rapidity and the two angles of the boost axis. Why the count matters: a fluid whose velocity is a unit element fixed by a constraint has no independent acceleration law, the sharp difference from the scalar rungs, where the velocity is a gradient and its acceleration is an equation.

### 4. The rotor's equation is the spin transport, and the spin current is a momentum

Varying $\theta_{\mathrm{axr}}$ and the rotor's axis, with the momenta the three-vector $-\frac{h}{2\pi}c\varrho^2\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}$, gives $\partial_{t^{\prime}}(-\frac{h}{2\pi}c\varrho^2\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}})=\frac{\partial L}{\partial\theta_{\mathrm{axr}}}$, and on the flow the left side is the spin current's rate.

This is what the action route adds: the spin current is $\partial L/\partial\dot\theta_{\mathrm{axr}}$, a derivative and not a bilinear, whereas the equation route writes it as $\tilde\Xi^{*}$ times a generator times $\tilde\Xi$. The factor $\sinh\theta_{\mathrm{rpd}}$ is the rung's signature: the spin momentum is proportional to the boost, so it vanishes in the rest frame however fast the rotor turns — a fluid at rest has no spin current and a boosted one has one. What the rotor's equation is not: it is not a precession equation with a torque — the torque appears when the mass term's direction is varied and when the connection is coupled, while the free action's rotor equation is a conservation law with no source.

### 5. The vorticity is an identity of the chart

The velocity $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ is a unit timelike element, and the square of a unit element is not a gradient: it has three parameters, and differentiating gives products of the frame element with its logarithmic derivative $\tilde U_{\Psi,\mathrm b}^{-1}\partial_\imath\tilde U_{\Psi,\mathrm b}$. So the vorticity $\omega_{\imath\jmath}=\partial_\imath v_{\Phi,\jmath}-\partial_\jmath v_{\Phi,\imath}$ is the frame's Maurer–Cartan form read through the velocity.

Three things it is not: it is not the spin — the spin direction is the rotor's image of the axis, the vorticity the curl of the velocity, and the two are independent parameters tied only by the field equation; it is not the magnetic field, the Gordon term being a magnetisation current; and it has no independent dynamics, being built from a Maurer–Cartan form, which is flat by construction. What the action route contributes here is the statement that the frame's gradient is an object the action must contain, since the operator-setting kinetic term is quadratic in $\tilde\Xi^{-1}\partial_\imath\tilde\Xi$; what it does not contribute is the display of that block.

### 6. The Noether currents and what the route adds

| shift | current | equation |
|---|---|---|
| phase | charge current | continuity |
| rotor | spin current, the rotor's momentum | spin transport |
| translation | stress, whose antisymmetric part a dust lacks | owned by the spin-half energy–momentum article |

The phase and rotor shifts are independent, and their two currents are the fluid's two conserved densities — the structural statement the spin-half rung adds to the scalar rungs, since a scalar fluid has one.

What the alternative route adds: the spin current as a momentum rather than a bilinear, with the Noether argument that makes it conserved; the statement that the guidance equation is a constraint at this rung, and why — first order; and the identification of the vorticity's source in the frame. What it does not add: no new equation and no new solution — the polar companion's momentum table is its premise and the spin-half fluid article's vorticity section is its conclusion, and the explicit frame gradient block is named and not computed. What it relabels: "the spin is the rotor" — on the equation route the spin is what the bilinear with the generator measures, on the action route it is the momentum conjugate to the rotor's angle, and the bilinear is the same object written in the field. Open: the frame's gradient block, without which the vorticity statement is about the chart's identity and not about the functional; and the mass direction's variation, which is not an equation of the eight-coordinate system, and whose status as constraint, gauge direction, or a demand that the value decomposition be fixed before the action is written is open in the corpus.

## Five-Sentence Summary

1. The polar action is first order and its kinetic term makes the phase momentum the charge density and the rotor's momentum a non-zero vector.
2. Varying the phase gives exact continuity for the charge density, with the velocity read from the boost and no spin entering.
3. Varying the scale gives a constraint, not an evolution, with four momenta vanishing identically and no independent acceleration law.
4. Varying the rotor gives the spin transport with the spin current a momentum that vanishes at rest and carries no torque in the free case.
5. The vorticity is the frame's Maurer–Cartan form read through the velocity, not the spin, not the magnetic field, and with no independent dynamics.

## One-Sentence Version

The Dirac polar action's variations force continuity, a constraint and the spin transport with the spin current as a momentum, while the vorticity remains a chart identity of the frame's gradient that the action names but does not compute.

## What This Simplification Omits

- The detailed restatement of conventions, the derivation of the kinetic term, the proof details of the mass bilinear's vanishing, the notation table and the further reading.

Kept: the claim; the symbol list with all ranges and densities; the quoted action and kinetic term; both momenta with the scalar-rung contrast; the ninth mass direction as non-coordinate data; the continuity equation with all three statements including exactness and the frame velocity; the scale equation as $\partial L/\partial\varrho=0$ with the second-order scalar contrast, the four vanishing momenta and the no-acceleration consequence; the rotor equation with its left side, the momentum-not-bilinear point, the $\sinh\theta_{\mathrm{rpd}}$ signature and the no-torque qualification; the velocity, its three parameters, the logarithmic derivative and the Maurer–Cartan reading; the three things the vorticity is not; what the route contributes and what it does not; the three Noether shifts with the antisymmetric stress remark; the adds/does-not-add/relabels ledger; and both open questions.
