# __The Lagrangian and Quantum Electrodynamics (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-quantum-electrodynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Quantum electrodynamics' classical content is exhausted by three objects — one action, which is the Dirac action with one derivative replaced by the covariant one plus the Maxwell term; one current, which is the connection's conjugate; and one constant $q$, which appears three times with the same value — and the rest of the name is a quantisation this article does not perform.

**Symbols:** $\tilde\Xi_R,\tilde\Xi_L$ the two chiral parts of the Dirac field in $\mathbb B$; $\tilde\Xi^{*}$ conjugation, $\natural$ conjugation, $\operatorname{Sc}$ scalar part, $\operatorname{Re}$ real part; $\tilde\nabla_\Phi$ the gradient, $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iq}{h}\tilde A_\Phi$ the covariant one, $q$ the electron's charge with $q=-e<0$, $h$ the action quantum; $\tilde A_\Phi$ the central connection, $\tilde F=c\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the field strength, $\epsilon$ the normalisation; $\nu_m=\frac{mc}{h}$ the mass frequency with $m$ the mass, $c$ the speed of light; $\vec v$ the fixed spin direction the mass bilinear needs; $\tilde J_\Phi=ic\rho_{\mathrm{chg}}e_t+\vec J$ the current with $\rho_{\mathrm{chg}}$ the charge density, $Z$ the source's normalisation, $\tilde j_\Phi$ the source; $\Lambda$ the gauge function, $\theta_{\mathrm{rpd}}$ the rapidity, $\varrho$ the scale.

## The Load-Bearing Ideas

### 1. One action, three terms, no new constant

The functional is $S=\int\mathrm{d}^{4}r\{\operatorname{Sc}[\tilde\Xi_R^{*}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi_L]+\operatorname{Sc}[\tilde\Xi_L^{*}(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\Xi_R]-2\pi\nu_m\operatorname{Sc}[\tilde\Xi_R^{*}\tilde\Xi_L+\tilde\Xi_L^{*}\tilde\Xi_R]i\vec v+\frac{\epsilon}{2}\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)\}$: the Dirac kinetic term split into its two parts, the mass bilinear needing the fixed spin direction $\vec v$ that the Dirac companion derives, and the Maxwell term. The coupling is not a choice, because localizing the phase shifts the kinetic terms by a term in $\partial\Lambda$ that the connection absorbs; and the field term is the Maxwell one because the photon is the Maxwell field — the same $\tilde F$, the same normalisation $\epsilon$, the same sign fixed in the Proca companion. Absent, term by term: no fixing term, no ghost term, no counterterm, no Pauli term $\bar\Xi[\gamma_\imath,\gamma_\jmath]F_{\imath\jmath}\Xi$, no Euler–Heisenberg term — the first three belonging to quantisation and the last two to higher-order corrections.

### 2. Three variations give two equations and one identity

Varying the two parts of the Dirac field gives the coupled pair $\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$ and $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ with their conjugates, and varying the connection gives $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$. The consistency identity comes from applying $(\tilde\nabla_\Phi)^{\natural}$ and taking $\operatorname{Sc}$: the left side vanishes identically, so the source must satisfy $(\tilde\nabla_\Phi)^{\natural}\tilde j_\Phi=0$, which holds whether or not the equations are solved. That is the precise sense in which the action forbids an arbitrary source: the source may not be chosen, because its divergence is already spoken for. The variation does not give the commutation relations, the operator ordering, the vacuum or the vertex — those are not consequences of varying an action.

### 3. One identity and one Gauss law

The four equations of the connection come from the four slots, and the temporal one carries no second time derivative of $\tilde A_{\Phi,t}$, so it is a Gauss law rather than a propagation equation. The constraint is first class, since the density is invariant under the local shift $\tilde A_\Phi\mapsto\tilde A_\Phi-\frac{h}{2\pi q}\partial\Lambda$, and the count of degrees follows from that. The section does not claim the constraint determines the potential, and does not claim the matter is unconstrained: the matter equations carry the connection and the connection's equation carries the matter.

### 4. The same $q$ appears three times

| where $q$ appears | what it does |
| --- | --- |
| the covariant derivative $\partial+\frac{2\pi iq}{h}A$ | sets the strength of the coupling |
| the phase shift $A\mapsto A-\frac{h}{2\pi q}\partial\Lambda$ | sets the normalisation of the gauge transformation |
| the current, $J^{t}=q\rho_{\mathrm{chg}}$ with $\rho_{\mathrm{chg}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ | sets the charge, $Q=\int\mathrm{d}^{3}r J^{t}$ |

Three appearances and one constant, and the claim forbids a second coupling constant, an arbitrary axial admixture, or a contact term between the two fields: each would break one of the three appearances of $q$. The current is the source because the connection multiplies it in the action, so the connection's variation returns the current while the matter equation's phase symmetry conserves the same bilinear.

### 5. Three currents, one conservation, one sign

There are three currents and only one of them is conserved when the mass is present: the vector current $J_\imath=q\bar\Xi\gamma_\imath\Xi$, with $J_t=q\rho_{\mathrm{chg}}$ and $\vec J=q\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,\vec u$, is conserved, while the mass term breaks the axial current and leaves the vector one alone. That asymmetry is the classical shadow of the axial-anomaly discussion elsewhere in the corpus. The sign is fixed once, $q=-e$ for the electron, while the density $\rho_{\mathrm{chg}}$ is positive: so the electron's $J^{t}$ is negative and the positron's positive, and the sign of the charge is the sign of $q$ and not of the density. The stress has temporal component $\frac12(\epsilon\vec E^{2}+\vec B^{2}/\mu)$ plus the Dirac field's energy, and the two add without a cross term in the constant setting because the field's energy is quadratic in the connection while the matter's is linear.

### 6. What the assembly adds

It adds the assembly itself: one functional whose variation is the whole classical theory, with the three appearances of one constant visible in one place. It relabels everything else — the two equations are the parents', the current is the parents', the stress is the parents' — so there is no new solution, no new prediction and no new constant. A quantisation would add a Fock space, the canonical commutators of the field and its conjugate, the photon's two polarisations as modes rather than as a count, and the vertex, and this family does not.

## Five-Sentence Summary

1. One functional with three terms — the split Dirac kinetic term, the mass bilinear, and the Maxwell term — has the coupled Dirac pair and the inhomogeneous Maxwell equation as its Euler–Lagrange equations.
2. The variation also gives an identity, the vanishing divergence of the source, which holds independently of the equations and forbids an arbitrary source.
3. The temporal slot is a first-class Gauss law, and the constraint follows from the local shift's invariance of the density.
4. The single constant $q$ appears in the covariant derivative, in the phase shift and in the current, so no second coupling, axial admixture or contact term is permitted.
5. The vector current is conserved while the mass breaks the axial one, the sign of the charge is the sign of $q$, and everything beyond the assembly is relabelled from the parents rather than added.

## One-Sentence Version

The classical content of quantum electrodynamics is one action whose variation gives the coupled Dirac and inhomogeneous Maxwell equations plus a source-divergence identity, with one current and one constant appearing three times — and no quantisation.

## What This Simplification Omits

- The conventions section, the boundary-term discussion, the field-strength normalisation detail, the open questions and the notation table.

Kept: the claim; the symbol list; the action with all three terms and the absent-term list; the variation with both equations and the identity; the Gauss law and first-class statement with its two disclaimers; the three-appearances table and the forbidden additions; the three currents with the sign and the stress addition; and the adds/relabels division.
