# __The Lagrangian and the Coupled Schrödinger Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-schrodinger-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Adding the electromagnetic connection to the free action means two replacements — every spatial derivative becomes $D_\imath=\partial_\imath+\frac{2\pi iq}{h}A_\imath$ and one term $q\omicron_{\mathrm{pot}}\tilde\Xi^{*}\tilde\Xi$ is added — and the result is a real action whose variation returns the coupled Schrödinger equation, whose local phase transformation leaves it invariant exactly with no boundary term, and whose current is the same object whether read as Noether charge or as the connection's derivative.

**Symbols:** $\tilde\Xi$ the field and $\tilde\Xi^{*}$ its star; $D_\imath$ the covariant derivative; $A_\imath$ the vector potential components; $\tilde A_\Phi=i(\omicron_{\mathrm{pot}}/c)e_t+\vec A$ the connection; $\omicron_{\mathrm{pot}}$ the electric scalar potential; $q$ the charge; $n=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ the density; $m$ the mass; $\nu_m$ the mass frequency; $\Gamma$ the local phase function; $\digamma_{\mathrm{cph}}=\exp(\frac{2\pi iq\Gamma}{h})$ the central unit; $\tilde H_{\mathrm{gco},\Psi}$ the gauged Hamiltonian; $j_\imath$ the particle current.

## The Load-Bearing Ideas

### 1. The coupled action is real, term by term

The kinetic term $K=\frac{ih}{4\pi}(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi)$ is Hermitian, $K^{*}=K$: the two terms are conjugates up to sign, the difference of a number and its conjugate is imaginary, and the factor $i$ turns it real. The gradient term is a sum of four moduli, $\mathrm{Sc}((D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi))=\sum_{\imath=0}^{3}\lvert(D_\imath\tilde\Xi)_\imath\rvert^{2}\ge0$ — the one place where coupling changes the sign structure and not merely the letters. The potential term is Hermitian because $q\omicron_{\mathrm{pot}}$ is a real scalar, so each of the three terms is real on its own: no term needs another to cancel an imaginary part, a stronger statement than mere reality. The action uses the pairing $\mathrm{Sc}(\cdot^{*}\cdot)$ because the Hamiltonian is Hermitian for that pairing; the gradient term may equally be written as an operator sandwich with $D_\imath^{\dagger}=-D_\imath$, the two forms differing by a total divergence.

### 2. The variation returns the equation, and the connection enters in two places

Varying $\tilde\Xi^{*}$ and integrating by parts gives $\frac{\delta S}{\delta\tilde\Xi^{*}}=i\frac{h}{2\pi}\partial_{t'}\tilde\Xi+\frac{hc}{8\pi^{2}\nu_m}\sum_\imath D_\imath^{2}\tilde\Xi+q\omicron_{\mathrm{pot}}\tilde\Xi=i\frac{h}{2\pi}\partial_{t'}\tilde\Xi-\frac{1}{2m}\sum_\imath(-i\frac{h}{2\pi}D_\imath)^{2}\tilde\Xi+q\omicron_{\mathrm{pot}}\tilde\Xi$, whose vanishing is the companion's equation with $\vec\pi_\imath=-i\frac{h}{2\pi}D_\imath$ the mechanical momentum. The action carries the connection in one place and the equation in two — the kinetic operator and the potential — one substitution seen from two sides. This is eight real equations, not one: $\delta\tilde\Xi^{*}$ ranges over the eight real components and $\mathrm{Sc}$ is non-degenerate; the conjugate variation gives the conjugate residual, so no second equation appears. Not produced: no Maxwell equation — the connection is a fixed background, and varying it would give the inhomogeneous Maxwell equation with the current as source.

### 3. Local invariance is exact, with no boundary term

Under $\tilde\Xi\mapsto\digamma_{\mathrm{cph}}\tilde\Xi$, $\vec A\mapsto\vec A-\vec\nabla_\Phi\Gamma$, $\omicron_{\mathrm{pot}}\mapsto\omicron_{\mathrm{pot}}+\partial_{t'}\Gamma$, the gradient term is invariant by covariance, since $\digamma_{\mathrm{cph}}$ is a central unit. With $\vartheta=\frac{2\pi q\Gamma}{h}$ the kinetic term gains $\Delta K=\frac{ih}{4\pi}\cdot2i\,\partial_{t'}\vartheta\,\tilde\Xi^{*}\tilde\Xi=-\frac{h}{2\pi}\partial_{t'}\vartheta\,\tilde\Xi^{*}\tilde\Xi=-q\,\partial_{t'}\Gamma\,\tilde\Xi^{*}\tilde\Xi$, i.e. $-q\,\partial_{t'}\Gamma\,n$ after $\mathrm{Sc}$. The potential term gains exactly $+q\,\partial_{t'}\Gamma\,n$: the two gains are equal and opposite and the action is invariant exactly. Not claimed: the invariance says nothing about the operator setting's domains or about large phase functions with nonzero winding.

### 4. The energy, and the Lorentz force

In the constant setting $E=\mathrm{Sc}(\tilde\Xi^{*}\tilde H_{\mathrm{gco},\Psi}\tilde\Xi)$ with $\tilde H_{\mathrm{gco},\Psi}=(h_t-q\omicron_{\mathrm{pot}})e_t+i(\vec h_\Psi-q\vec A)$, conserved because that element commutes with itself; in the operator setting $e=\frac{hc}{8\pi^{2}\nu_m}\sum_\imath\mathrm{Sc}((D_\imath\tilde\Xi)^{*}(D_\imath\tilde\Xi))-q\omicron_{\mathrm{pot}}n$, conserved for a time-independent connection. The first term of $e$ is positive and the second has the sign of $-q\omicron_{\mathrm{pot}}$, so the energy is bounded below whenever $q\omicron_{\mathrm{pot}}$ is bounded above — the diamagnetic statement. The local energy flux is not printed, though $\partial_{t'}e+\vec\nabla_\Phi\cdot\vec s=0$ holds with a flux carrying a term in the potential's gradient. The structural consequence is stated and not performed: $\partial_{t'}\mathcal P_\imath+\sum_\zeta\partial_\zeta T_{\zeta k}=-\rho_{\mathrm{chg}}(\vec E+\vec v\times\vec B)_\imath$ with $\mathcal P_\imath=\frac{h}{2\pi}\operatorname{Im}\mathrm{Sc}(\tilde\Xi^{*}D_\imath\tilde\Xi)=mj_\imath$, $\rho_{\mathrm{chg}}=qn$, $\vec E=-\vec\nabla_\Phi\omicron_{\mathrm{pot}}-\partial_{t'}\vec A$ and $\vec B=\vec\nabla_\Phi\times\vec A$ — the standard Schrödinger identity, requiring the stress tensor's improvement term.

### 5. The current has two definitions, and they agree

The global phase symmetry gives $j_\imath=\frac{h}{4\pi mi}\mathrm{Sc}(\tilde\Xi^{*}D_\imath\tilde\Xi-(D_\imath\tilde\Xi)^{*}\tilde\Xi)$ with temporal component $n$, the free article's current with every derivative covariant, the connection's terms cancelling in pairs. A shorter route identifies it as minus the Lagrangian's derivative with respect to the connection: $-\frac{\partial L}{\partial A_\imath}=\frac{hc}{8\pi^{2}\nu_m}\cdot2\operatorname{Re}\sum_\imath\frac{2\pi iq}{h}\overline{(D_\imath\tilde\Xi)_\imath}\tilde\Xi_\imath=-\frac{hq}{2\pi m}\operatorname{Im}\mathrm{Sc}((D_\imath\tilde\Xi)^{*}\tilde\Xi)=qj_\imath$, using $\operatorname{Re}(iZ)=-\operatorname{Im}Z$. So the current of this article and the source of the Maxwell equation are the same object, without a separate computation; $j_\imath$ is the particle current and $qj_\imath$ the charge current. Not claimed: the action is not new — it is the standard action of a non-relativistic charged scalar field in the algebra's letters — and there is no new prediction, no new solution, and no second current.

## Five-Sentence Summary

1. Minimal coupling is two replacements in the free action, and each of the three terms is real on its own.
2. The variation returns the coupled equation in eight real components, with the connection appearing in the kinetic operator and the potential.
3. The local phase transformation changes the kinetic and potential terms by equal and opposite amounts, so the action is invariant exactly.
4. The energy carries the gauged Hamiltonian and the covariant gradient, and the Lorentz-force identity is stated rather than performed.
5. The current is both the Noether charge of the global phase and minus the connection derivative of the Lagrangian.

## One-Sentence Version

Coupling the free action to a connection keeps it real and locally invariant, and makes the current simultaneously the Noether charge and the source of the field equation.

## What This Simplification Omits

- The conventions restatement; the derivation of the phase gains in full; the open questions; the stress-tensor improvement discussion; the notation table and further reading.

Kept: the claim; the symbol list; the three reality checks; the variation with the eight-equation count; the exact local invariance with both gains; the two settings' energies; the Lorentz-force statement with its caveat; and the double definition of the current.
