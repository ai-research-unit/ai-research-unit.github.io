# __The Lagrangian and the Klein–Gordon Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-klein-gordon-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One action in element form has the biquaternion Klein–Gordon equation $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi=0$ as its Euler–Lagrange equation, its three continuous symmetries give the charge, the energy and the stress, and it separates exactly into four scalar actions, one per coefficient — so the biquaternion form adds a compact statement of the equation and one derivation of three currents, and no new physics.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the algebra with $e_t=1$, $\vec e_\imath^2=-e_t$ and central $i$; $\tilde\Xi=\Xi_te_t+\Xi_x\vec e_x+\Xi_y\vec e_y+\Xi_z\vec e_z$ the field; $\tilde\Xi^{*}$ the Hermitian conjugate, treated as independent in the variation; $\mathrm{Sc}$ the coefficient of $e_t$; $\tilde\nabla_\Phi$ the gradient with $R_t=ir_t^{\prime}$ and $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^2/\partial r_t^{\prime 2}$; $\nu_m=mc/h$; $j$ the charge current; $\rho_{\mathrm{chg}}$ the parent's charge density; $T_{\imath\jmath}$ the stress; $\mathcal{L}$ the Lagrangian density; $\tilde M$ the potential coefficient.

## The Load-Bearing Ideas

### 1. The action, its signs, and the equation it returns

$S[\tilde\Xi,\tilde\Xi^{*}]=\int d^4x\,\mathrm{Sc}[(\partial_{r_t^{\prime}}\tilde\Xi)^{*}\partial_{r_t^{\prime}}\tilde\Xi-\sum_{\imath\in\{x,y,z\}}(\partial_{r_k}\tilde\Xi)^{*}\partial_{r_k}\tilde\Xi-4\pi^2\nu_m^2\tilde\Xi^{*}\tilde\Xi]$. The signs are written out deliberately: a compact form would need the temporal slot raised, and this corpus raises no index.

Varying $\tilde\Xi$ with $\tilde\Xi^{*}$ independent — legitimate over $\mathbb{C}$ and the standard device for an action first order in the conjugate — gives $S[\tilde\Xi+\delta\tilde\Xi]-S[\tilde\Xi]=2\,\mathrm{Re}\int d^4x\,\mathrm{Sc}[\delta\tilde\Xi^{*}(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi]$, and since $\mathrm{Sc}$ is non-degenerate on $\mathbb{B}$ the bracket must vanish: $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi=0$ as an element, which is eight real equations.

The three signs are fixed from one plane wave: with coefficients $(a,b,c)$ the Euler–Lagrange equation forces $a\nu_t^{\prime 2}+b\nu_\Phi^2=c\nu_m^2$, and the convention $\Box_\Phi=\Delta_\Phi-\partial_{r_t^{\prime}}^2$ requires $\nu_t^{\prime 2}-\nu_\Phi^2=+\nu_m^2$, so $(a,b,c)=(1,-1,1)$. The overall normalisation is fixed once: there is no factor of $\frac12$, so the charge and energy below carry the constants written and no others.

### 2. Why the Hermitian pairing and not the quaternionic one

$\mathrm{Sc}(A^{*}B)$ is the Hermitian form and $\mathrm{Sc}(A^{\natural}B)$ the quaternionic one; they agree on real coefficients and differ on complex ones, since $\mathrm{Sc}(A^{*}A)=\sum_\imath|a_\imath|^2$ is real and equal to the Hermitian norm, while $\mathrm{Sc}(A^{\natural}A)=\sum_\imath a_\imath^2$ is complex in general.

The second fails in two ways: it is not real — for $\partial_{r_t^{\prime}}\tilde\Xi=(1+i)e_t$ at one event, $\mathrm{Sc}(A^{\natural}A)=2i$, whose real part is zero while the rate of change is not, so the Lagrangian would vanish on a nonzero rate — and its real part is not positive, since for $A=(1+i)e_t$ and $A'=(1-i)e_t$ the values $2i$ and $-2i$ differ only in sign, so no overall sign makes $\mathrm{Re}\,\mathrm{Sc}(A^{\natural}A)$ a sum of squares. The quaternionic reading looks right because for real quaternionic coefficients the two coincide, and it is unavailable here. What the pairing does not decide: it fixes the density's reality and nothing about the potential — which potentials are admissible is the selection rule, read on the potential's type.

The kinetic term is real because every term has the form $\mathrm{Sc}(A^{*}A)=\sum_\imath|a_\imath|^2$; the potential term is real because with $\tilde M\in\mathbb{B}_\Psi$ Hermitian, $(\tilde\Xi^{*}\tilde M\tilde\Xi)^{*}=\tilde\Xi^{*}\tilde M^{*}\tilde\Xi=\tilde\Xi^{*}\tilde M\tilde\Xi$, and a Hermitian element has a real scalar part. For the free field $\tilde M=4\pi^2\nu_m^2e_t$ is central and Hermitian at once, so both sectors pass and no sector is excluded; and the gap between a real action and a real spectrum opens only where the potential is a free element, which is not at issue here.

### 3. Two settings, and what does not transfer

With $\nu_m$ a number and no other coefficient the equation is translation invariant, the parent's plane waves are the complete set of modes and the pair propagator is available; with $\tilde M=\tilde M(x)$ Hermitian and not constant the equation keeps its form and loses its modes, with no closed-form propagator. Two statements of the Schrödinger pair have no counterpart and are not imported: there is no setting in which the equation is an ordinary differential equation, because the Laplacian is in the operator. What does survive at small size: on a Fourier mode of fixed wave vector the conjugate pair obeys a $2\times2$ system with constant coefficients and a closed-form block.

### 4. The variation in full, and the boundary term

Varying the conjugate and integrating by parts twice, one per derivative, gives $\delta S=\int d^4x\,\mathrm{Sc}[\delta\tilde\Xi^{*}(\Delta_\Phi\tilde\Xi-\partial_t^2\tilde\Xi-4\pi^2\nu_m^2\tilde\Xi)]+\oint d\Sigma\,\mathrm{Sc}[\delta\tilde\Xi^{*}\partial_n\tilde\Xi]$, with the spatial second derivative carrying the plus that the metric sign and the minus in the action cancel.

The boundary term vanishes: on a region whose boundary is held fixed $\delta\tilde\Xi^{*}=0$ there, and on a region extending to infinity the flux is killed by the fall-off of a solution. The equation is recovered, not assumed: stationarity for every $\delta\tilde\Xi^{*}$ forces the bracket to vanish, and varying $\tilde\Xi$ instead gives the Hermitian conjugate of the same equation.

### 5. There are no constraints

One element has eight real components, one second-order equation per component, and momenta that are the velocities; the relation is invertible, so there is no primary constraint, no Dirac bracket and no confinement — and this absence is the reference case, since the Proca readings have the Lorenz condition, the representative readings their Gauss laws, the sigma model its unit surface, and the first-order readings their second-class constraints.

The one thing that looks like a constraint and is not: the reality of the density, which is a property of the functional checked term by term and restricts nothing in the variation. What the section does not claim: not that the theory is trivial, only that its action imposes no relation among the canonical variables.

### 6. The four scalar actions

By $\mathrm{Sc}[(\partial\tilde\Xi)^{*}\partial\tilde\Xi]=\sum_\imath\partial\Xi_\imath^{*}\partial\Xi_\imath$ and $\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=\sum_\imath|\Xi_\imath|^2$, every term is a sum over the four coefficients, so $S[\tilde\Xi]=\sum_\imath S[\Xi_\imath]$ with no cross terms, because the four units are orthogonal for the Hermitian pairing and every off-diagonal product vanishes. Hence on the centre there is one coefficient, one action and one solution set, and on the whole algebra the four coefficients are independent with solution space $\mathbb{C}^4$. What breaks it: a non-central Hermitian coefficient $\tilde M$ in the potential term does couple the coefficients, since left multiplication by $\tilde M$ is a real-linear map of $\mathbb{B}$.

### 7. The three currents

Phase symmetry $\tilde\Xi\mapsto e^{i\alpha}\tilde\Xi$, with the central $i$ commuting with the whole algebra, gives $j_{r_t^{\prime}}=2\,\mathrm{Re}\,\mathrm{Sc}[i(\partial_{r_t^{\prime}}\tilde\Xi)^{*}\tilde\Xi]$ and $j_\imath=-2\,\mathrm{Re}\,\mathrm{Sc}[i(\partial_{r_k}\tilde\Xi)^{*}\tilde\Xi]$, whose divergence is the equation itself: $\partial_{r_t^{\prime}}j_{r_t^{\prime}}+\sum_\imath\partial_{r_k}j_\imath=-2\,\mathrm{Im}\,\mathrm{Sc}[\tilde\Xi^{*}(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi]$, zero on every solution — an identity exact off shell. The factor is computed, not fitted: on the positive-frequency mode the ratio is $-2\nu_m$ and $\rho_{\mathrm{chg}}=\frac{i}{4\pi\nu_m}(\Xi_t^{*}\partial_{r_t^{\prime}}\Xi_t-\Xi_t\partial_{r_t^{\prime}}\Xi_t^{*})=\frac{\nu_t^{\prime}}{\nu_m}|A|^2$, so for a central field $j_{r_t^{\prime}}=-4\pi\nu_m\rho_{\mathrm{chg}}$; the constant is a normalisation convention, the sign is not, being the sign of the action and the same for every field. The defect is visible: the density of the action's Noether charge changes sign with the branch, exactly as the parent's does.

Time translation $r_t^{\prime}\mapsto r_t^{\prime}+\epsilon$ gives the energy $E_{\mathrm{nrg}}=\int d^3x\,\mathrm{Sc}[(\partial_{r_t^{\prime}}\tilde\Xi)^{*}\partial_{r_t^{\prime}}\tilde\Xi+\sum_\imath(\partial_{r_k}\tilde\Xi)^{*}\partial_{r_k}\tilde\Xi+4\pi^2\nu_m^2\tilde\Xi^{*}\tilde\Xi]$, non-negative term by term — and the contrast with the charge is not a matter of normalisation: the energy is a sum of four moduli squared per coefficient, the charge a difference.

Space translations and rotations give one tensor, $T_{\imath\jmath}=\mathrm{Sc}[(\partial_\imath\tilde\Xi)^{*}\partial_\jmath\tilde\Xi+(\partial_\jmath\tilde\Xi)^{*}\partial_\imath\tilde\Xi]-\delta_{\imath\jmath}\mathcal{L}$, whose divergence $\sum_\imath\partial_\imath T_{\imath\jmath}=-2\,\mathrm{Re}\,\mathrm{Sc}[(\partial_\jmath\tilde\Xi)^{*}(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi]$ vanishes on solutions, so conservation of the stress is the equation and nothing else. There is no spin current: the field carries no spin index and the action has no spin term. The improvement term and the trace belong to the quantum stress article.

### 8. The ledger, and the verification

What the principle adds: one action whose Euler–Lagrange equation is the parent's, in eight real components at once, and one derivation of three currents with their conservation proved by the same identity. What it relabels: no new prediction, no new solution, no new physical principle — the action is the standard one for a complex scalar field, and the four-copy structure is the parent's independence of the coefficients read on the Lagrangian. The distinction that matters: the principle is integral in form and local in content, so it is equivalent to the parent and not opposed to it.

Checks: the difference quotient of the action agreed with $2\,\mathrm{Re}\int\mathrm{Sc}[\delta\tilde\Xi^{*}(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi]$ to ten significant figures on a periodic grid; the imaginary part of $S$ vanished identically on every field tried; the current identity was checked off shell with four modes to $10^{-13}$ at every point and gave zero divergence to machine precision on an exact solution, with $j_{r_t^{\prime}}/\rho_{\mathrm{chg}}=-4\pi\nu_m$ on the mode $\omega=2$, $2\pi\nu_x=1$, $2\pi\nu_m=\sqrt3$; the stress divergence vanished at the level of the finite-difference truncation on the exact plane wave; and a cosine of each sign of $\omega$ solved the equation on that same case, confirming the coefficient $(1,-1,1)$.

## Five-Sentence Summary

1. One element-form action, with no factor of one half and signs $(1,-1,1)$, has the biquaternion Klein–Gordon equation as its Euler–Lagrange equation in eight real components.
2. The Hermitian pairing is forced because the quaternionic one is neither real nor positive, and both the kinetic and the central Hermitian potential terms give a real density.
3. The action imposes no constraints, and it separates exactly into four scalar actions, one per coefficient, broken only by a non-central potential.
4. Phase symmetry gives the charge with $j_{r_t^{\prime}}=-4\pi\nu_m\rho_{\mathrm{chg}}$, time translation the positive energy, and the spacetime symmetries the stress, each conservation law being the equation itself.
5. The principle adds an action and one derivation of three currents and relabels nothing, carrying no new prediction.

## One-Sentence Version

The element-form action is the standard complex scalar action rewritten in the algebra, and it yields the Klein–Gordon equation in eight real components together with charge, energy and stress currents whose conservation is that equation.

## What This Simplification Omits

- The full conventions restatement, the aside on the conjugate pair and its ordinary differential equation, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the explicit action with all signs and the reason they are written out; the variation identity with the factor $2\,\mathrm{Re}$; the eight-real-equations statement; the $(a,b,c)$ sign argument; the no-factor-of-one-half convention; both pairings with $\sum|a_\imath|^2$ and $\sum a_\imath^2$; both failures of the quaternionic pairing with the $2i$ and $-2i$ examples; the real-coefficient coincidence; the pairing-does-not-decide-potentials remark; both reality arguments; the free-field $\tilde M$ and the no-sector-excluded statement; the real-action/real-spectrum gap; both settings and what does not transfer with the $2\times2$ Fourier block; the two integrations by parts, the boundary term and the recovery of the equation; the no-constraint count with the comparison list; the reality-not-a-constraint remark and the not-trivial claim; the exact separation with both identities and the cross-term reason; the $\mathbb{C}^4$ solution space; the non-central breaking; all three currents with their displays, the $-2\nu_m$ ratio, the $-4\pi\nu_m$ relation, the normalisation-versus-sign remark, the charge's branch defect, the positive energy, the stress tensor and its divergence; the absence of a spin current; all five verification results including ten significant figures, $10^{-13}$ and the $\sqrt3$ mode.
