# __The Lagrangian and the Coupled Proca Equation in Polar Variables (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-proca-equation-in-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the exact four-factor polar word $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\hat u_{\mathrm b})\tilde u_{\mathrm r}(\theta_{\mathrm{axr}},\hat u_{\mathrm r})$ into the coupled Proca action turns it into a quadratic form in the eight gradients with a field-dependent metric and a mass potential $\varrho^{2}R(\text{frame})$, the connection entering as a shift of the phase gradient alone — and because the word is a bijection onto one branch of the N-regular set, no Lagrange multipliers are needed, but the branch itself is an input and not an output.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$; $\tilde A$ the complex potential; $\varrho>0$ the scale (modulus); $\theta_{\mathrm{pha}}$ the central phase; $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\hat u_{\mathrm b})$ the boost factor with rapidity $\theta_{\mathrm{rpd}}$ and boost axis $\hat u_{\mathrm b}$; $\tilde u_{\mathrm r}(\theta_{\mathrm{axr}},\hat u_{\mathrm r})$ the rotor with rotor angle $\theta_{\mathrm{axr}}$ and rotor axis $\hat u_{\mathrm r}$; $\tilde F$ the field strength; $\operatorname{Sc}$ scalar part, $\natural$ quaternion conjugation, $*$ Hermitian conjugation; $\nu_m=\frac{mc}{h}$; $ϙ$ the charge, $A_\imath$ the connection components; $q=(q_1,\dots,q_8)$ the eight parameters, $G$ the chart's metric, $(G^{-1})_{ab}$ its inverse; $\mathcal L$ the Lagrangian density; $\digamma_{\mathrm{cph}}=\exp(i\vartheta_{\mathrm{cph}})$ a constant central unit; $\rho_{\mathrm{chg}}$ the charge density; $r_t^{\prime}$ the material time; $R(\text{frame})$ the frame function in the mass term.

## The Load-Bearing Ideas

### 1. The word is exact, so nothing is constrained

The substitution is a four-factor word with eight real parameters — scale, central phase, boost (rapidity plus axis) and rotor (angle plus axis) — and it is a bijection onto the N-regular set, so the eight parameters are coordinates on the carrier's units and the substitution loses nothing and adds no constraint. Hence no Lagrange multiplier is needed for the unit conditions: the frame is invertible by construction, $\tilde U\tilde U^{\natural}=1$ and $\tilde u\tilde u^{\natural}=1$ are not constraints on the eight parameters, and the phases and angles are coordinates rather than constrained variables. The Hessian with respect to the eight velocities is the metric $G$ and not a matrix with zero eigenvalues, since the action is second order in the material time.

### 2. The mass term becomes scale squared times a frame function

Substituting the word into the invariant length gives $\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})=\varrho^{2}R(\text{frame})$, with $R$ a function of the frame's angles alone: the central phase cancels between $\tilde A^{*}$ and $\tilde A^{\natural}$, the scalar and vector potentials have become the scale and the frame, and the mass term depends on them only through the invariant length. With the rotor trivial the function is one, $\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})=\varrho^{2}$ for every rapidity and boost axis, to $10^{-14}$ over random draws, because the boost is a Lorentz transformation and the invariant length is Lorentz invariant. With the rotor engaged the value departs from $\varrho^{2}$, and the departure separates two cases: axis parallel or antiparallel to the boost's gives one ratio, a general axis another. The consequence the article draws: because the mass term carries no derivative it cannot change the rank of the kinetic Hessian, and because it depends on the frame it is what makes the longitudinal direction massive.

### 3. The field term is a quadratic form with a field-dependent metric

In the chart $\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)=\frac12\sum_\imath(G^{-1})_{ab}(q)\partial_\imath q_a\partial_\imath q_b+(\text{terms linear in the gradients and in the connection})$, with $q$ the eight parameters and $G$ the metric built from the frame; the display is structural and $G$ is not written in full. The connection cannot change the metric: the covariant derivative adds one central scalar per slot to the logarithmic derivative, and a central scalar is a multiple of the identity in the frame's own basis, so the metric is untouched. The connection's only entry is a shift of one gradient in one coordinate, $\partial_\imath\theta_{\mathrm{pha}}\mapsto\partial_\imath\theta_{\mathrm{pha}}+\frac{2\piϙ}{h}A_\imath$, the other seven parameters' gradients being untouched — one substitution, in one slot, which is the chart's form of the classical $\vec p\mapsto\vec p+ϙ\vec A$.

### 4. Eight equations, and what they do and do not simplify

Eight parameters give eight second-order equations: the variation with respect to $\varrho$ gives a Klein–Gordon-type equation whose free form has a source quadratic in the frame's connection, and the coupling does not change its structure; the variation with respect to $\theta_{\mathrm{pha}}$ is the chart's version of the constraint, but an equation of motion for the phase rather than a constraint on parameters; and the variations with respect to rapidity, the two boost angles, the rotor angle and the two rotor angles are the frame's equations, the chart's version of the scalar-free part of the element equation. The parameter basis is not the bracket basis: the eight parameters are coordinates and the four brackets are types — scale real, phase central imaginary, boost Hermitian, rotor a real vector — and the Jacobian between them mixes the roles. What the chart does not do is turn the coupled Proca equation into a simpler system; it turns it into a system whose variables have physical names. The middle cross term $-\frac12S^{2}$, with $S$ the scalar part of the conjugate gradient, is the pairing that carries the constraint's content, and a multiplier for the Lorenz condition is not needed because the condition is the trace of the equation, a consequence and not something to impose.

### 5. Translation of one coordinate, and the sign of the mass

| element-form object | chart form |
| --- | --- |
| $\operatorname{Sc}(\tilde A^{*}\tilde A^{\natural})$ | $\varrho^{2}R(\text{frame})$, equal to $\varrho^{2}$ with the rotor trivial |
| $\frac12\operatorname{Re}\operatorname{Sc}(\tilde F\tilde F)$ | $\frac12(G^{-1})_{ab}\partial_\imath q_a\partial_\imath q_b$ plus linear terms |
| connection $\frac{iϙ}{h}\tilde A_\Phi$ | $\partial_\imath\theta_{\mathrm{pha}}\mapsto\partial_\imath\theta_{\mathrm{pha}}+\frac{2\piϙ}{h}A_\imath$, one slot only |
| constant phase rotation | $\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}+\vartheta_{\mathrm{cph}}$, exact to $10^{-16}$, other seven parameters fixed |
| charge current temporal slot | $\rho_{\mathrm{chg}}=\partial\mathcal L/\partial(\partial_{r_t^{\prime}}\theta_{\mathrm{pha}})=\operatorname{Sc}(\tilde A^{*}i\tilde\nabla_{\mathrm{gco},\Phi,t}\tilde A)$ |
| stress tensor temporal slot | Hamiltonian density: the metric's quadratic form in the velocities plus the mass potential |

The local transformation is the translation of one coordinate: a constant central unit multiplies the word exactly, $\digamma_{\mathrm{cph}}\tilde A=\varrho e^{i(\theta_{\mathrm{pha}}+\vartheta_{\mathrm{cph}})}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, to $10^{-16}$; the action depends on the phase only through its gradient, so a constant translation leaves it invariant and a local one is compensated by the connection's shift. The range caveat: a finite translation may carry $\theta_{\mathrm{pha}}$ outside $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$, where the word's first factor is no longer in normal form — the field is unaffected and the chart is.

### 6. The branch is an input, and the currents

The word can be inverted on a branch, the two norms giving $\varrho$ and the angles, but the branch is an input and not an output: the two branches differ by the sign of the algebraic mass term, $+\frac12\nu_m^{2}\varrho^{2}$ on the timelike one and $-\frac12\nu_m^{2}\varrho^{2}$ on the other. The domain has limits: $\varrho>0$ excludes the zero element, so a field reaching $\varrho=0$ leaves the chart — for the Proca field a boundary, since the mass shell's two branches meet only through the origin; the rotor's angle must be closed at $2\pi$ or the word misses every element whose rotor factor is $-e_t$; and the phase ranges over a half-open interval of length $\pi$, because the element and its negative are identified. The hand check: set the frame to the identity, so $\theta_{\mathrm{rpd}}=0$ and $\vec A=0$; the Hessian vanishes, the chart degenerates and the pure-scale configuration has no kinetic term at all, while the mass term is still $\varrho^{2}$ — so the frame is what supplies the kinetics the mass term cannot. The currents: the charge is the momentum conjugate to the phase, the chart's cleanest statement, its spatial slots the conjugate momenta to the phase's gradients forming a divergence-free object, and the stress tensor's temporal slot the Hamiltonian density; no spin current exists, because the frame's rotor is an internal rotation and not a spin density.

## Five-Sentence Summary

1. The exact four-factor polar word makes the eight parameters coordinates, so the unit conditions need no multipliers and the kinetic Hessian is the metric.
2. The mass term becomes $\varrho^{2}R(\text{frame})$, equal to $\varrho^{2}$ with a trivial rotor to $10^{-14}$, and it makes the longitudinal direction massive without touching the kinetic rank.
3. The field term is a quadratic form in the eight gradients with a frame-built metric that the central connection cannot alter, the connection shifting only the phase gradient.
4. The eight second-order equations are the modulus, phase and frame equations, the phase equation being an equation of motion rather than a constraint, and the local phase transformation is a translation of one coordinate to $10^{-16}$.
5. The branch and the domain limits are inputs, the pure-scale configuration loses its kinetic term, the charge is the momentum conjugate to the phase, and there is no spin current.

## One-Sentence Version

In polar variables the coupled Proca action becomes a quadratic form in eight gradients with a frame-dependent metric, a frame-dependent mass function and a single shifted phase gradient, with no multipliers needed and the choice of branch left as an input.

## What This Simplification Omits

- The full conventions section, the explicit construction of the metric $G$, the component-level bracket analysis, the open questions list, and the notation table.

Kept: the claim; the symbol list; the bijection and the no-multiplier argument with the Hessian statement; the mass term's frame function, its $\varrho^{2}$ limit to $10^{-14}$ and its two consequences; the quadratic field term, the metric's immunity to the connection, and the single-slot shift; the eight equations and the parameter-versus-bracket distinction; the comparison table of chart forms with the $10^{-16}$ phase translation and the range caveat; the branch sign, the three domain limits, the degenerate hand check, and both currents.
