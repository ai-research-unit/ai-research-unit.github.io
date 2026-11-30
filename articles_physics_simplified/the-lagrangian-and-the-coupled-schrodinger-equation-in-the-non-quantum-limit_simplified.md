# __The Lagrangian and the Coupled Schrödinger Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-schrodinger-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Writing the coupled polar action and deleting the one term carrying a spatial derivative of the scale leaves the covariant classical action $S_{\mathrm{cl}}=\int\mathrm{d}t'\mathrm{d}^{3}x[-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}-\frac{hc}{8\pi^{2}\nu_m}\varrho^{2}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\vec A\rvert^{2}-\varrho^{2}V_{\mathrm{op}}+q\omicron_{\mathrm{pot}}\varrho^{2}]$, whose two variations are the covariant Hamilton–Jacobi equation and the covariant continuity equation — and, sharply, all three coupling pieces carry the same order, so there is no expansion in $q$.

**Symbols:** $\varrho$ the scale; $\theta_{\mathrm{pha}}$ the phase; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $\vec A$ the vector potential; $\omicron_{\mathrm{pot}}$ the scalar potential; $q$ the charge; $V_{\mathrm{op}}$ the operator potential; $\nu_m$ the mass frequency; $m$ the mass; $\epsilon$ the small parameter, a count of derivatives of the scale; $\varrho_{\mathrm{num}}=\varrho^{2}$ the density; $\vec v$ the transport velocity; $\Gamma$ the local phase function.

## The Load-Bearing Ideas

### 1. One deletion, five terms, one order-two block

The parent's central-field action has five terms in the article's letters, and the only one carrying a spatial derivative of the scale is of order two:

| Term | What it carries | Order in $\epsilon$ |
| --- | --- | --- |
| $-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}$ | scale squared, one time derivative of the phase | $0$ |
| $-\frac{hc}{8\pi^{2}\nu_m}\varrho^{2}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2}$ | scale squared, two spatial derivatives of the phase | $0$ |
| $-\frac{hq}{2\pi m}\varrho^{2}\vec A\cdot\vec\nabla_\Phi\theta_{\mathrm{pha}}$ | scale squared, one phase gradient and the potential | $0$ |
| $-\frac{q^{2}}{2m}\varrho^{2}\lvert\vec A\rvert^{2}$ | scale squared, the potential only | $0$ |
| $-\frac{hc}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ | two spatial derivatives of the scale | $2$ |
| $-\varrho^{2}V_{\mathrm{op}}-q\omicron_{\mathrm{pot}}\varrho^{2}$ | scale squared, no derivative | $0$ |

The three middle rows are the parent's one covariant term split into the free kinetic, paramagnetic and diamagnetic pieces, and every one of them is order zero. The parameter counts spatial derivatives of the scale, one power each: no coupling piece has one, so the coupling is leading, not corrective. Nothing else changes and no term is resealed; the truncated action is that of a charged, irrotational, pressureless fluid with density $\varrho^{2}$, velocity $\vec\pi/m=(\vec\nabla_\Phi S-q\vec A)/m$ and body force from the two potentials.

### 2. There is no expansion in $q$, and this is the article's warning

An expansion in $q$ would order the three pieces as $q^{0}$, $q^{1}$, $q^{2}$, a bookkeeping in the coupling rather than in the derivatives; the limit's parameter is the derivative count, so the expansion is not this limit and is not compatible with it. The consequence for the leading term: it is the full covariant kinetic energy $\lvert\vec\nabla_\Phi S-q\vec A\rvert^{2}/2m$, not the free one plus corrections; switching the potential on changes the leading equation's value and never its order. The deleted block is the same one the free theory deletes, $-\frac{hc}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\varrho\rvert^{2}$, and the connection does not touch it, since it carries no $\theta_{\mathrm{pha}}$ and no $\vec A$.

### 3. Varying the scale gives the covariant eikonal

No term of $S_{\mathrm{cl}}$ carries a derivative of $\varrho$, so $-2\varrho(\frac{h}{2\pi}\dot\theta_{\mathrm{pha}}+\frac{hc}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\vec A\rvert^{2}+V_{\mathrm{op}}-q\omicron_{\mathrm{pot}})=0$, that is, away from $\varrho=0$, $\partial_{t'}S+\frac{\lvert\vec\nabla_\Phi S-q\vec A\rvert^{2}}{2m}+q\omicron_{\mathrm{pot}}+V_{\mathrm{op}}=0$. This is the covariant Hamilton–Jacobi equation, the companion's order zero; keeping the deleted term instead adds $\frac{hc}{(2\pi)^{2}\nu_m}\Delta_\Phi\varrho$, giving the parent's equation with $Q=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi\varrho/(2m\varrho)$, and the two differ by exactly the deleted term. The quantum potential carries no connection, because the deleted term is a function of the scale alone and the scale is invariant under the symmetry group.

### 4. Varying the phase gives the covariant transport, unchanged

$\frac{h}{2\pi}\partial_{t'}\varrho^{2}+\frac{c}{2\pi\nu_m}\vec\nabla_\Phi\cdot(\varrho^{2}(\vec\nabla_\Phi S-q\vec A))=0$, i.e. $\frac{\partial\varrho^{2}}{\partial t'}+\vec\nabla_\Phi\cdot(\varrho^{2}\frac{\vec\pi}{m})=0$: the covariant continuity equation, current the kinetic momentum over the mass. It is identical on the full action, because the deleted term contains neither $\theta_{\mathrm{pha}}$ nor $\vec A$, so both derivatives of the Lagrangian with respect to the phase are unchanged. The paramagnetic term is what puts $\vec A$ into the current: differentiating the covariant modulus with respect to $\vec\nabla_\Phi\theta_{\mathrm{pha}}$ returns the covariant gradient.

### 5. What the truncation preserves and what it costs

Two combinations are invariant under $\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\Gamma$, $\vec A\mapsto\vec A+\vec\nabla_\Phi\Gamma$, $\omicron_{\mathrm{pot}}\mapsto\omicron_{\mathrm{pot}}-\partial_{t'}\Gamma$: the covariant gradient $\vec\nabla_\Phi\theta_{\mathrm{pha}}-\frac{2\pi q}{h}\vec A$ and the rate $\frac{h}{2\pi}\dot\theta_{\mathrm{pha}}+q\omicron_{\mathrm{pot}}$. The action's first term shifts by $-q\varrho^{2}\dot\Gamma$ and its potential-energy term by $+q\varrho^{2}\dot\Gamma$, pointwise, so no boundary term appears; and because the deletion removes a term built from the scale alone, it removes an invariant, so deleting and making local commute. The cost: the deleted block carries two spatial derivatives and no time derivative, so its order is two and its size is the free theory's error, which the coupling does not change since the connection does not enter the density's gradient. The block is a spatial gradient and not a four-gradient, so the truncation singles out a frame: a small non-covariant term is still a loss. No bound and no convergence are claimed — the expansion is asymptotic — so the truncated equations hold to order $\epsilon^{2}$ for slowly varying densities, not in any norm of solutions; the density's dynamics does not survive, and a configuration whose density varies on the scale of the potential's curvature is outside the theory. The currents are the parent's with the density's correction dropped, $\rho=\varrho^{2}\cosh\theta_{\mathrm{rpd}}\to\varrho^{2}$, the charge unchanged because a gradient cannot change a charge.

## Five-Sentence Summary

1. The limit is again one deletion, of the order-two block carrying the scale's gradient.
2. All three coupling pieces are of order zero, so the coupling is leading and no expansion in $q$ exists.
3. Varying the scale gives the covariant Hamilton–Jacobi equation, the parent's with $Q$ set to zero.
4. Varying the phase gives the covariant continuity equation, identical on the full action.
5. The truncation is locally invariant but frame-dependent, with an asymptotic $\epsilon^{2}$ error and no claim of convergence.

## One-Sentence Version

The coupled non-quantum limit deletes the scale's gradient, keeps the coupling at leading order, and yields a covariant eikonal plus an unchanged covariant transport equation.

## What This Simplification Omits

- The conventions restatement and the sign convention $ϙ=-q$; the boundary-condition discussion; the companion's error table; the verification appendix; the notation table and further reading.

Kept: the claim; the symbol list; the six-row order table; the no-expansion-in-$q$ warning; the covariant eikonal and transport; and the invariance, frame-dependence and error qualifications.
