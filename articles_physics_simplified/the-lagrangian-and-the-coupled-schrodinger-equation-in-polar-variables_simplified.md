# __The Lagrangian and the Coupled Schrödinger Equation in Polar Variables (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-schrodinger-equation-in-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the polar chart the connection enters the potential and not the kinetic term: the coupled Lagrangian is the free one with $V$ replaced by $V_{\mathrm{gco}}=(h_t-q\omicron_{\mathrm{pot}})\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}((\vec h_\Psi-q\vec A)\cdot\vec u_{\mathrm b})$, every other term letter for letter, so the whole of minimal coupling is two replacements of numbers — and the chart acquires one redundant direction, $\theta_{\mathrm{pha}}$.

**Symbols:** $\varrho$ the amplitude; $\theta_{\mathrm{pha}}$ the phase; $\theta_{\mathrm{rpd}}$ the rapidity; $\vec u_{\mathrm b}$ the boost axis; $\vec\Omega$ the rotor's angular velocity, $\partial_{t'}\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{-1}=\frac12\vec\Omega$; $\vec A$ the vector potential; $\omicron_{\mathrm{pot}}$ the electric scalar potential; $q$ the charge; $N=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ the density; $a=\vec\Omega\cdot\vec u_{\mathrm b}$; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $Q=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi\varrho/2m\varrho$ the quantum potential; $\Gamma$ the local phase function.

## The Load-Bearing Ideas

### 1. In the constant setting the coupling is a shift of the potential and nothing else

The kinetic term is built from the field's own velocities, $\dot\theta_{\mathrm{pha}}$ and $\vec\Omega$, and the connection contributes no velocity, its coefficients being constants; so the only slots it can reach are the potential term and the Hamiltonian element. The result is $V_{\mathrm{gco}}=(h_t-q\omicron_{\mathrm{pot}})\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}((\vec h_\Psi-q\vec A)\cdot\vec u_{\mathrm b})$, and every other term of the Lagrangian is the free one letter for letter: the four vanishing momenta stay vanishing, the cross term $\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}(\vec\Omega\cdot\vec u_{\mathrm b})$ stays, and the phase momentum stays $-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}$. The momenta are $p_\varrho=0$, $p_{\theta_{\mathrm{rpd}}}=0$, $p_{\vec u_{\mathrm b}}=0$, $p_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}$, exactly as free, because the Lagrangian is first order and the other velocities enter only through $\vec\Omega$, which is conjugated to none of them.

### 2. The flow's rates are the free ones with shifted numbers

The Euler–Lagrange equations are the free ones with $V\to V_{\mathrm{gco}}$, and eliminating $a$ gives $\dot\theta_{\mathrm{pha}}=-\frac{2\pi(h_t-q\omicron_{\mathrm{pot}})}{h}$ and $\vec\Omega=\frac{2\pi\,2(\vec h_\Psi-q\vec A)}{h}$ — the free flow's two rates built from the shifted pair. Two pairs are in play:

| Pair | What it is | What the flow uses |
| --- | --- | --- |
| $(h_t,\vec h_\Psi)$ | the canonical pair | nothing |
| $(h_t-q\omicron_{\mathrm{pot}},\ \vec h_\Psi-q\vec A)$ | the kinetic pair | both rates |

The closure argument is the free one's and is a corollary, not a new proof: the eight residuals are the eight real components of the field equation in the parameter basis, and the word's Jacobian is invertible; the coupling cannot suspend that. One difference in shape: in the operator setting the residual is a differential operator at a point, so the parameter equations contain the gradient terms. Because the field is central, the rotor bracket has no partner in a central bilinear and drops out of the scalar part, which is why the coupled chart has the same count of vanishing momenta — a type fact, not an accident.

### 3. Local invariance covers the group and not the fixed background

Under $\tilde\Xi\mapsto e^{\frac{2\pi iq\Gamma}{h}}\tilde\Xi$ the parameters transform as $\varrho\mapsto\varrho$, $\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\Gamma$, and the other six unchanged, because the factor is central and commutes with every invertible element: seven parameters are inert and one is translated by a function. The kinetic term gains $-q\varrho^{2}\cosh\theta_{\mathrm{rpd}}\partial_{t'}\Gamma$ and the potential term gains $+q\varrho^{2}\cosh\theta_{\mathrm{rpd}}\partial_{t'}\Gamma$, which cancel exactly. With $\omicron_{\mathrm{pot}}$ held fixed, however, the two gains do not cancel and the action changes by a boundary term for a time-dependent $\Gamma$ — so the local transformation is not a symmetry of the fixed-background action; only the global one is. The momentum along the redundant direction is $p_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi}N$, invariant because $N$ is, so the translation moves the coordinate and not the state; the redundant direction is not one of the eight equations, since the field equation is invariant.

### 4. In the operator setting: three coupling pieces, and the current as the connection's derivative

For the central field the Madelung action takes the two covariant replacements, the phase gradient becoming the kinetic momentum over $\frac{h}{2\pi}$ and the potential energy being added, and neither is optional: $S=\int\mathrm{d}t'\mathrm{d}^{3}x[-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}-\frac{hc}{8\pi^{2}\nu_m}(\lvert\vec\nabla_\Phi\varrho\rvert^{2}+\varrho^{2}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\vec A\rvert^{2})-\varrho^{2}V_{\mathrm{op}}+q\omicron_{\mathrm{pot}}\varrho^{2}]$. Expanding the middle term separates three pieces — the free kinetic term, the paramagnetic term $-\frac{hq}{2\pi m}\varrho^{2}\vec A\cdot\nabla\theta_{\mathrm{pha}}$, and the diamagnetic term $-\frac{q^{2}}{2m}\varrho^{2}A^{2}$ — one object read at three orders, the sign of the third making the energy bounded below. The variations give $\partial_{t'}\varrho^{2}+\vec\nabla_\Phi\cdot(\varrho^{2}\frac{\vec\nabla_\Phi S-q\vec A}{m})=0$ and $\partial_{t'}S+\frac{\lvert\vec\nabla_\Phi S-q\vec A\rvert^{2}}{2m}-q\omicron_{\mathrm{pot}}+Q=0$. The vector potential's conjugate is the current, $-\frac{\partial L}{\partial\vec A}=\frac{hc}{8\pi^{2}\nu_m}\varrho^{2}\cdot2(\vec\nabla_\Phi\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\vec A)\frac{2\pi q}{h}=q\frac{\varrho^{2}(h\nabla\theta_{\mathrm{pha}}-q\vec A)}{2\pi m}=q\vec j$, one line because the only $\vec A$-dependence is the modulus; the velocity's curl is $q\vec B/m$, unchanged in form. This setting has no vanishing momenta: the action is second order in space and first order in time, so both momenta are nontrivial.

### 5. The potential shift is the whole of the coupling, and the current is the potential's conjugate

The chart's statement of minimal coupling is two replacements and no new term, $h_t\mapsto h_t-q\omicron_{\mathrm{pot}}$ and $\vec h_\Psi\mapsto\vec h_\Psi-q\vec A$, because the derivative is first order and the connection central; a second-order derivative would produce a term quadratic in the connection and the shift would have to be checked against it, and here there is no such term. The reconstruction is the free chart's, since the word does not contain the connection; at $\varrho=0$ it fails as before, and the coupled potential depends on the frame, so the frame is reconstructed and then fixed by an extremum rather than evolved. The current is the potential's conjugate, $j^{t}=qN$ and $\vec j=qN\vec v$, the element article's covariant current in the chart's variables. Not claimed: no new prediction and no new solution; the polar Lagrangian is a substitution, not a new principle.

## Five-Sentence Summary

1. In the constant setting the connection cannot reach the kinetic term, so coupling is a shift of the potential only.
2. The four vanishing momenta and the cross term survive, and the flow's rates are the free ones with the shifted pair.
3. Only the phase is translated by the local transformation, and with a fixed background the two gains do not cancel.
4. In the operator setting the coupling splits into free, paramagnetic and diamagnetic pieces, and the current is minus the connection derivative of the Lagrangian.
5. The chart's minimal coupling is two replacements with no new term, and the current is $j^{t}=qN$, $\vec j=qN\vec v$.

## One-Sentence Version

In the polar chart minimal coupling is nothing but the shift $h_t\mapsto h_t-q\omicron_{\mathrm{pot}}$, $\vec h_\Psi\mapsto\vec h_\Psi-q\vec A$ inside the potential, with one redundant phase direction and the current as the potential's conjugate.

## What This Simplification Omits

- The conventions restatement; the element-form coupled action reproduced; the reconstruction's limits in detail; the four-bracket discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the potential shift and vanishing momenta; the shifted rates with the pair table; the translation of the parameters and the fixed-background failure; the operator-setting pieces and current; and the closing ledger.
