# __The Lagrangian and the Schrödinger Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-schrodinger-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The non-quantum limit is the parent's central-field action with the one term carrying a spatial derivative of the scale deleted — $S_{\mathrm{cl}}=\int\mathrm{d}t'\mathrm{d}^{3}x[-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}-\frac{hc}{8\pi^{2}\nu_m}\varrho^{2}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2}-\varrho^{2}V_{\mathrm{op}}]$ — and the two variations of what is left are the eikonal, which is the parent's equation with the quantum potential set to zero, and the transport equation, which is identical to the parent's term for term.

**Symbols:** $\varrho$ the scale (amplitude); $\theta_{\mathrm{pha}}$ the phase; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the action variable; $V_{\mathrm{op}}$ the operator-setting scalar potential; $m$ the mass; $\nu_m$ the mass frequency; $\vec\nabla_\Phi$ the biquaternionic gradient; $\Delta_\Phi$ its Laplacian; $\epsilon$ the small parameter; $\nu_\Phi=\lvert\vec p\rvert/h$ the phase's wave number; $L$ the scale's length; $\rho_{\mathrm{num}}=\varrho^{2}$ the number density.

## The Load-Bearing Ideas

### 1. The limit is one deletion, and the orders count derivatives of the scale

The parent's central-field action has four terms, and each is one of the word's factors squared multiplied by zero, one or two derivatives; only one term carries a derivative of the scale, and it is of order two:

| Term | What it carries | Order in $\epsilon$ |
| --- | --- | --- |
| $-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}$ | scale squared, one time derivative of the phase | $0$ |
| $-\frac{hc}{8\pi^{2}\nu_m}\varrho^{2}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2}$ | scale squared, two spatial derivatives of the phase | $0$ |
| $-\frac{hc}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ | two spatial derivatives of the scale | $2$ |
| $-\varrho^{2}V_{\mathrm{op}}$ | scale squared, no derivative | $0$ |

The parameter counts derivatives of the scale, one power each: in the phase a spatial derivative brings down $\nu_\Phi=\lvert\vec p\rvert/h$, the large number, in the scale $L^{-1}$, the small one, and their ratio is $\epsilon=1/(2\pi\nu_\Phi L)$. There is no term of order one and none of order three; the deletion is a subtraction, and its order is a property of the term and not of any solution. Nothing is moved between orders by a redefinition, and the action is first order in time because the phase's rate term carries no power of $\epsilon$.

### 2. Varying the scale gives the eikonal, with the amplitude as a Lagrange multiplier

No term of $L_{\mathrm{cl}}$ carries a derivative of $\varrho$, so $\partial L_{\mathrm{cl}}/\partial(\partial_\imath\varrho)=0$ and the Euler–Lagrange equation is algebraic: $-2\varrho(\frac{h}{2\pi}\dot\theta_{\mathrm{pha}}+\frac{hc}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2}+V_{\mathrm{op}})=0$, that is, away from the node $\varrho=0$, $\frac{h}{2\pi}\dot\theta_{\mathrm{pha}}+\frac{hc}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2}+V_{\mathrm{op}}=0$. This is the Hamilton–Jacobi equation with $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; keeping the deleted term instead adds $\frac{hc}{(2\pi)^{2}\nu_m}\Delta_\Phi\varrho$, the parent's quantum-potential equation with $Q=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi\varrho/(2m\varrho)$, and the two differ by exactly the deleted term. So the eikonal says the amplitude is a Lagrange multiplier: it has no momentum on the truncated action and its variation returns the constraint.

### 3. Varying the phase gives the transport, unchanged term for term

$\frac{h}{2\pi}\partial_{t'}\varrho^{2}+\frac{hc}{(2\pi)^{2}\nu_m}\vec\nabla_\Phi\cdot(\varrho^{2}\vec\nabla_\Phi\theta_{\mathrm{pha}})=0$, i.e. $\frac{\partial\varrho^{2}}{\partial t'}+\vec\nabla_\Phi\cdot(\varrho^{2}\frac{\vec\nabla_\Phi S}{m})=0$: a conservation law for the density $\varrho^{2}$ carried by the velocity $\vec\nabla_\Phi S/m$. This equation is identical on the full action, term for term, and that is the article's sharpest statement: the deleted term carries no $\theta_{\mathrm{pha}}$, so $\partial L/\partial\theta_{\mathrm{pha}}$ and $\partial L/\partial(\partial_\imath\theta_{\mathrm{pha}})$ are untouched. The truncated theory is therefore an irrotational pressureless fluid, velocity a gradient, body force $-\vec\nabla_\Phi V_{\mathrm{op}}$; the deleted term is the only one that would give it pressure. A constant shift of the phase leaves the action invariant, a position-dependent shift does not.

### 4. The truncation adds a constraint, and the constraint is the truncation's marker

Deleting the order-two block removes the scale's rate, so the truncated Hamiltonian relates the amplitude to the phase's gradient and the potential at each instant — the Hamilton–Jacobi relation the limit exists to produce: $\frac{1}{2m}\langle\vec\nabla_\Phi S\rangle_{\natural}=E-V_{\mathrm{op}}$ for a stationary state, using $\langle\vec\nabla_\Phi S\rangle_{\natural}=\lvert\vec\nabla_\Phi S\rvert^{2}$. Restoring the quantum potential restores the scale's rate and the equation becomes an evolution equation again, so the presence of the constraint is the exact marker of the truncation. It is not a fixing condition, since the invariance here is global, and not a Gauss law, since no connection equation is varied.

### 5. What the truncation costs

The deleted term $(\nabla\varrho)^{2}/(2m\varrho)$ carries two spatial derivatives and no time derivative, with coefficient $\frac{h^{2}}{4\pi^{2}}/2m$, so the error is second order in the parameter; the block contains no phase and no potential, so the eikonal survives exactly and the velocity equation survives only to order $\epsilon^{2}$ — the asymmetry is the whole cost. No bound and no rate are claimed: the expansion is asymptotic and the article does not claim convergence, so "second order" is a statement about the term's size for slowly varying densities, not about the distance between solutions. The deleted block is a spatial gradient, so it distinguishes the slicing: the eikonal-plus-transport system is not Lorentz covariant and cannot be made so by a choice of variables — a loss, not a technicality. Where the density vanishes the quantum potential diverges, so the truncated theory's own equations fail there; and the currents are the parent's with the density's correction dropped, $\rho=\varrho^{2}\cosh\theta_{\mathrm{rpd}}\to\varrho^{2}$, the charge being unchanged because a gradient cannot change a charge. What is not new: that the semiclassical limit of a wave equation is a truncation of its action, that the leading action is the Hamilton–Jacobi action, and that the transport is its phase variation are standard.

## Five-Sentence Summary

1. The limit deletes the only term carrying a derivative of the scale, an order-two block, and keeps three terms unchanged.
2. Orders count derivatives of the scale, with $\epsilon=1/(2\pi\nu_\Phi L)$ and no term of order one.
3. Varying the scale gives the eikonal, the amplitude acting as a Lagrange multiplier of the constraint.
4. Varying the phase gives the transport equation, identical to the parent's term for term.
5. The cost is an $\epsilon^{2}$ velocity correction, an exact eikonal, loss of Lorentz covariance, and failure at nodes.

## One-Sentence Version

The non-quantum limit is the subtraction of the scale's kinetic term, which leaves the eikonal exact, the transport untouched, and the velocity right only to second order.

## What This Simplification Omits

- The conventions restatement; the derivation of the order count; the coupled-family interaction; the truncation's boundary conditions; the verification appendix; the notation table and further reading.

Kept: the claim; the symbol list; the four-term order table with $\epsilon$; the eikonal with the quantum-potential comparison; the exact transport; the added constraint; and the priced error with all qualifications.
