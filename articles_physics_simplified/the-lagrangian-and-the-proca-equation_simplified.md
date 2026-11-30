# __The Lagrangian and the Proca Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-proca-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Proca equation $\tilde\nabla_\Phi\tilde F=4\pi^2\nu_m^2\tilde A_\Phi$ is the Euler–Lagrange equation of $S[\tilde A_\Phi]=\int d^4r\,[\frac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\frac12 4\pi^2\nu_m^2\langle\tilde A_\Phi\rangle_{\natural}]$, and what the variational reading adds is interpretation rather than new physics: the Lorenz condition follows from the equation instead of being imposed, one degree of freedom is removed, and the only conserved currents are energy–momentum and angular momentum, because the carrier has no central phase.

**Symbols:** $\tilde A_\Phi\in\mathbb{B}_\Phi$ the anti-Hermitian potential with scalar potential $a_t^{\prime}$ and vector part $\vec A$; $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the pure-vector field strength; $\Box_\Phi$ the d'Alembertian; $\nu_m=mc/h$ the mass wave number; $\mathrm{Sc}$ the scalar part; $\mathrm{Re}$ the real part; $\natural$ the quaternion conjugate; $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the scalar divergence; $\Gamma$ a real scalar shift parameter.

## The Load-Bearing Ideas

### 1. One action, one variation, four real equations

Varying $\tilde A_\Phi$ over the four real components of the material sector and integrating by parts gives $\delta S=\int d^4r\,\mathrm{Re}\,\mathrm{Sc}[\delta\tilde A_\Phi^{\natural}(\tilde\nabla_\Phi\tilde F-4\pi^2\nu_m^2\tilde A_\Phi)]$, with the boundary term discarded.

The bracket vanishes as an element, not merely in its scalar part, because the pairing $\mathrm{Re}\,\mathrm{Sc}(\delta\tilde A_\Phi^{\natural}X)$ is non-degenerate on the material sector; hence the Proca equation, which is four real equations, one per component — eight components of $\mathbb{B}$ would give eight, and the sector's four give four.

The normalisation is fixed by two requirements and nothing else: the field term is the Maxwell Lagrangian density $\frac12(\epsilon\vec E^2-\vec B^2/\mu)$, and the mass term's sign is the one that makes the energy positive. The integration by parts is legitimate because $\tilde F$ is the antisymmetric part of the conjugate gradient, whose symmetric part is the scalar $S$; the antisymmetry is what the boundary term leaves behind.

### 2. The Lorenz condition is a consequence, and the mass is the obstruction

Apply the conjugate gradient to the equation and take the scalar part: the field term vanishes identically for a pure-vector $\tilde F$, leaving $4\pi^2\nu_m^2S=0$, hence $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=\frac{\partial a_t^{\prime}}{\partial r_t^{\prime}}+\vec\nabla_\Phi\cdot\vec A=0$ — the Lorenz condition, derived rather than imposed.

The interpretation: under the shift $\tilde A_\Phi\to\tilde A_\Phi+(\tilde\nabla_\Phi)\Gamma$, the field strength is unchanged but $\langle\tilde A_\Phi+(\tilde\nabla_\Phi)\Gamma\rangle_{\natural}=\langle\tilde A_\Phi\rangle_{\natural}+2\mathrm{Re}\,\mathrm{Sc}(\tilde A_\Phi^{\natural}(\tilde\nabla_\Phi)\Gamma)+\langle(\tilde\nabla_\Phi)\Gamma\rangle_{\natural}$, and neither extra term vanishes for a general $\Gamma$. So the action has no local symmetry and the equation inherits a longitudinal part; the Lorenz condition says that part is absent on shell.

In the massless theory $S=0$ can be reached from any potential by a local transformation, so it is a choice of representative; here no local transformation exists, so $S=0$ is a property of the solution. The mass term is the obstruction to local invariance.

### 3. The constraint removes one degree of freedom

The four components carry three propagating modes: with $S=0$ the temporal component of the equation contains no second time derivative of $a_t^{\prime}$ — it states that $a_t^{\prime}$ is determined by $\vec\nabla_\Phi\cdot\vec A$ and its rate — so the equation and its divergence are one system with three degrees of freedom.

The hand check: put $\tilde A_\Phi=a_t^{\prime}e_t$ alone, spatially constant; then $\tilde F=0$ and the equation reads $\nu_m^2a_t^{\prime}e_t=0$, so $a_t^{\prime}=0$ — a purely temporal, constant potential is not a solution of the massive theory, though it is a pure gradient configuration.

### 4. No second current

The phase rotation is not a symmetry: for a complex field $\tilde\Xi\to e^{i\alpha}\tilde\Xi$ leaves the kinetic term invariant and produces the conserved density of the Schrödinger and Dirac articles, but for the Proca field it is not defined, because $e^{i\alpha}\tilde A_\Phi$ is not anti-Hermitian.

The would-be current $j_\imath\propto\mathrm{Im}(\tilde A^*\tilde F)$ is unavailable for the same reason, and the electromagnetic current of the interacting theory is not a Noether current of this action. What remains: the global symmetries are translations and Lorentz transformations, giving energy–momentum and angular momentum, and the stress tensor is symmetric, conserved on solutions, positive in energy, and traceless only where the field's trace vanishes, with trace exactly $-\nu_m^2\langle\tilde A_\Phi\rangle_{\natural}$.

### 5. What the principle adds and what it only relabels

Adds: one compact statement of the equation — one action, one variation, four real equations; the Lorenz condition as a consequence with its interpretation; the energy–momentum tensor in one derivation with its four properties and the exact trace; the exhaustion of the currents; and two exact-solution statements — the toroidal family, and the vanishing of the pure-gradient solutions.

Relabels: no new prediction (the equation, dispersion relation and polarizations are the parent's), no new physics (the action is the standard Proca action in the algebra's notation, its normalization fixed by the Maxwell density and by positivity, not by a new argument). The one genuinely new item is an exact non-plane-wave solution, the toroidal family, which the corpus did not have.

The distinction that matters: the variational principle is integral in form and local in content — a functional on the whole configuration whose extremum is a local differential equation — so it is equivalent to the equation and richer in what it delivers.

## Five-Sentence Summary

1. The Proca equation is the Euler–Lagrange equation of one action in element form, with normalisation fixed by the Maxwell density and by requiring positive energy.
2. Varying over the material sector's four real components gives four real equations, because the real-scalar pairing is non-degenerate on that sector.
3. The Lorenz condition is not imposed but follows from the equation, the mass term being exactly the obstruction to the local shift $\tilde A_\Phi\to\tilde A_\Phi+(\tilde\nabla_\Phi)\Gamma$.
4. That constraint removes one degree of freedom — $a_t^{\prime}$ is determined by the divergence of $\vec A$ — and the absence of a central phase leaves only energy–momentum and angular momentum as currents.
5. Nothing in the physics is new, the action being the standard Proca action in the algebra's letters; what is new is the compactness of the derivation, the exact trace $-\nu_m^2\langle\tilde A_\Phi\rangle_{\natural}$, and the toroidal family of exact solutions.

## One-Sentence Version

The Proca equation is the extremum of one action in the algebra, whose variational reading derives the Lorenz condition from the equation, removes one degree of freedom, and exhausts the currents at energy–momentum and angular momentum — adding interpretation and one exact solution, not new physics.

## What This Simplification Omits

- The conventions section, the step-by-step variation algebra and the proof that the bracket vanishes element-wise, the full Noether-current derivation with both multiplets, the aside on exact solutions including the toroidal family in detail, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the action and the variation with its boundary term; the non-degeneracy argument and the equation count; the two normalisation requirements; the antisymmetry remark; the divergence argument with the explicit $S$; the shift and its three terms; the choice-of-representative contrast; the degree-of-freedom count and the constant-temporal-potential hand check; the phase-rotation failure and the vanishing would-be current; the stress tensor's four properties with the exact trace; and the adds/relabels list including the toroidal family.
