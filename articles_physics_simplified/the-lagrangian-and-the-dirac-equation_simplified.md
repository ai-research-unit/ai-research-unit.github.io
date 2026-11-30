# __The Lagrangian and the Dirac Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-dirac-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Dirac equation's pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$ is the Euler–Lagrange equation of one action whose kinetic terms are diagonal in the two parts and whose mass term is the only off-diagonal coupling, and its structural consequence is that the two-sided form of the same equation — the mass acting on the right — has no action of its own.

**Symbols:** $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ one element of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$, $\vec e_\imath^2=-e_t$, $i$ central; $\mathrm{Sc}$ the coefficient of $e_t$; $*$ Hermitian conjugation; $\natural$ quaternion conjugation; $\nu_m=mc/h$; $\alpha,\beta$ central phase angles; $r_L,r_R$ the two residuals; $\mathcal{L}$ the Lagrangian density; $s_\imath$ the sign of the spatial derivative; $\vec v$ a fixed unit spatial direction.

A convention used throughout: $\tilde\Xi_L$ and $\tilde\Xi_R$ are not parts of definite value. A part of definite value is an element of a right ideal, and left multiplication by $\tilde\nabla_\Phi$ preserves the value, so the two sides of the equation could not agree.

## The Load-Bearing Ideas

### 1. The action, and why the real part is not a truncation

$S=\frac{hc}{4\pi}\int d^4\varrho\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\nabla_\Phi^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\nabla_\Phi\tilde\Xi_R-2\pi\nu_m(\tilde\Xi_L^{*}\tilde\Xi_R+\tilde\Xi_R^{*}\tilde\Xi_L)]$.

The two kinetic terms are diagonal in the parts and differ only in the sign of the spatial derivative — the left part carries $\tilde\nabla_\Phi^{\natural}$, the right part $\tilde\nabla_\Phi$ — and both reduce to $-i\partial_{r_t^{\prime}}$ in the homogeneous case. The mass term is the only term that couples the parts: a kinetic term couples a part to itself, a mass term couples one part to the other, which is why the massless theory has two independent symmetries and the massive theory one.

Both gradients are self-adjoint for the Hermitian pairing: the temporal term is $e_t\partial_{R_t}=-i\partial_{r_t^{\prime}}$, left multiplication by an imaginary unit is antisymmetric for $\mathrm{Sc}(\cdot^{*}\cdot)$, and $\partial_{r_t^{\prime}}$ is anti-Hermitian, so the two signs cancel and $\int\mathrm{Sc}[\tilde\Xi^{*}\tilde\nabla_\Phi\tilde\Xi]=\int\mathrm{Sc}[\tilde\Xi^{*}\tilde\nabla_\Phi^{\natural}\tilde\Xi]$ up to a boundary term, each side real up to one. The $i$ inside the material time is the whole mechanism: it makes the temporal term self-adjoint without disturbing the spatial ones. Hence the imaginary part of the bracket is a total divergence, the real part carries the whole content, and nothing is lost by writing $\mathrm{Re}$.

The constant $\frac{h}{2\pi}c$ multiplies the whole action and cancels in the variation, so residuals do not carry it while the currents carry one power of it.

### 2. The two settings: massless has two phases, massive has one

At $\nu_m=0$ the action has two independent phase symmetries, $\tilde\Xi_L\mapsto e^{i\alpha}\tilde\Xi_L$ and $\tilde\Xi_R\mapsto e^{i\beta}\tilde\Xi_R$ with independent central angles: the sum $\alpha=\beta$ is the electric phase, the difference the chiral phase. For $\nu_m\neq0$ the mass term carries $\tilde\Xi_L^{*}\tilde\Xi_R$ and its conjugate, both invariant under the sum and neither under the difference, so the chiral current is the difference of the two part-currents and is conserved exactly when $\nu_m=0$. The caution: the chiral symmetry is a symmetry of the two-part functional, and whether it is a symmetry of the parent's equation read as a single equation is the same question as whether the split is canonical.

### 3. The variation gives the pair, and the count is eight and not sixteen

Varying both parts and taking the real part gives $\delta S=\frac{h}{2\pi}c\,\mathrm{Re}\int d^4\varrho[\mathrm{Sc}(\delta\tilde\Xi_L^{*}r_L)+\mathrm{Sc}(\delta\tilde\Xi_R^{*}r_R)]$ with $r_L=(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L-2\pi\nu_m\tilde\Xi_R$ and $r_R=\tilde\nabla_\Phi\tilde\Xi_R-2\pi\nu_m\tilde\Xi_L$.

Each residual is an element of $\mathbb{B}$ with eight real components, so the pair is sixteen real equations on sixteen real unknowns — the parent's count, and not an overdetermined system. The pairing $\mathrm{Re}\,\mathrm{Sc}(\delta\tilde\Xi^{*}\cdot)$ is non-degenerate on the eight real directions, so stationarity for every variation is exactly $r_L=r_R=0$, and no boundary term appears. At $\nu_m=0$ the residuals decouple into two independent one-sided equations, and the action becomes a sum of two independent functionals.

### 4. The constraints: a first-order pair, and the mass does not change the count

The density carries one time derivative, so the momenta are not new variables: differentiating with respect to the two rates gives the two momenta as the halves' own adjoints multiplied by $\frac{hc}{4\pi}$, with the sign carried by $\tilde\nabla_\Phi$. The pair is second class: the bracket between the constraints does not vanish, because the two halves are conjugate to each other on the element's eight real coordinates, and a non-vanishing bracket is the definition of second class.

The mass term is off-diagonal and adds nothing to the count: every other term pairs a half with its own derivative, while the mass pairs the two halves and carries no derivative, and a term without a derivative changes the equations and leaves the constraint structure alone. The article does not compute the Dirac bracket and nothing depends on one; what it states is that there are two primary constraints, second class, one per half, and that the split into halves is imposed by the first-order form rather than chosen.

### 5. The two-sided form has no action of its own

The parent's second display, $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L i\vec v$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R i\vec v$ with $\vec v$ a fixed unit spatial direction, has no action, and the reason is structural: right multiplication by a constant unit is invertible and commutes with $\tilde\nabla_\Phi$, so the second display is the first composed with the fixed element $\tilde\Xi\mapsto\tilde\Xi i\vec v$ on the right of each part.

The range of that argument, stated exactly: it applies to a change of variable that is complex-linear, and $i\vec v$ is central and constant, so it applies here; it does not apply to the parent's dictionary with conjugation. What the direction buys is that the letters can be read as values, since right multiplication by $i\vec v$ with $\vec v\perp\vec e_z$ reverses the value and the two sides then agree in value. The price: a fixed direction is an extra datum, which the action of this article does not carry — hence it is the version to use when the frame is not already declared.

### 6. The Noether currents, and what is deliberately absent

Under $\tilde\Xi_{L,R}\mapsto e^{i\alpha}\tilde\Xi_{L,R}$ the Lagrangian is invariant, and the Noether current is $J^t=\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\Xi_R]$, $J_\imath=\mathrm{Re}\,\mathrm{Sc}[i(\tilde\Xi_R^{*}\vec e_\imath\tilde\Xi_R-\tilde\Xi_L^{*}\vec e_\imath\tilde\Xi_L)]$, with $\sum_\imath\partial_\imath J_\imath=0$ on solutions.

The time component is a sum over the parts and the spatial component a difference — not an error, since the two parts carry conjugate spatial derivatives — and that is a limitation of this derivation: the action's own current is the two-part display and is conserved whatever the reading. In the polar reading with $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r}$ one gets $J^t=\rho\cosh\theta_{\mathrm{rpd}}=\rho\gamma$ and $J_\imath=\rho\sinh\theta_{\mathrm{rpd}}u_{\mathrm b,k}=\rho\gamma v_\imath/c$, which is the polar parent's $\tilde J_\Phi=\rho\tilde V_\Phi$ divided by $ic$; the two readings agree in the time component and differ in the spatial one.

Energy and momentum: the Lagrangian has no explicit coordinate dependence, so translation gives four conserved charges with $T_{\imath\jmath}=\sum_p\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_p^{*}s_\imath e_\imath\partial_\jmath\tilde\Xi_p]-\delta_{\imath\jmath}\mathcal{L}$ and $E=T^t{}_t$. Deliberately absent: there is no spin current here, because the spin of this field is the rotor's, it is not a Noether current of the element action, and a "spin current" derived here would be a second derivation of something the polar companion already owns.

The ledger: the principle adds a compact statement of the pair as one variation, the electric and translational currents in one derivation, and the reason the split is a factorization rather than a convenience; it relabels nothing — no new prediction, no new solution, the plane waves and mass shell the parent's — and the genuinely different feature from the Schrödinger case is that the action is four terms on two elements with a first-order equation in both space and time. An integral and a local equation are not opposed: the variational form is equivalent to the equation and delivers the currents.

## Five-Sentence Summary

1. The pair is the Euler–Lagrange equation of one action whose kinetic terms are diagonal in the two parts and whose mass term alone couples them.
2. The real part in the action is not a truncation, because both gradients are self-adjoint and the imaginary part of the bracket is a total divergence.
3. The massless action has two independent phase symmetries and the massive one only their sum, so the chiral current is conserved exactly at $\nu_m=0$.
4. The variation gives two residuals of eight real components each — sixteen equations on sixteen unknowns — and the pair is second class with one primary constraint per half, unaffected by the mass.
5. The two-sided form of the equation is a composition with the right multiplication $\tilde\Xi\mapsto\tilde\Xi i\vec v$, so it has no action of its own and costs a fixed direction, while the currents are the electric and translational ones and no spin current.

## One-Sentence Version

The Dirac pair follows from one element-form action with diagonal kinetic terms and an off-diagonal mass, whose variation gives sixteen real equations in two second-class halves, whose two-sided display has no action of its own, and whose symmetries yield the electric, chiral and translational currents but no spin current.

## What This Simplification Omits

- The conventions section beyond the symbols listed, the aside on the count of the pair, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the definite-value convention; the action in full; the diagonal/off-diagonal reading; the self-adjointness argument with its boundary terms and the role of the $i$; the constant $\frac{h}{2\pi}c$; both phase settings with the chiral caution; the variation with both residuals and the sixteen-equation count; the non-degeneracy of the pairing; the massless decoupling; the momentum and second-class statements; the mass term's non-effect on the count; the no-Dirac-bracket qualifier; the two-sided display and its composition reading with the range of the argument and the price of the value-reading; both currents with the polar values $\rho\gamma$ and $\rho\gamma v_\imath/c$; the spatial-component limitation; the stress tensor and energy; the absent spin current; and the adds/relabels ledger.
