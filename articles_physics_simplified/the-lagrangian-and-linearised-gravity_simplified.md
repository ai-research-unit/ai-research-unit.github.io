# __The Lagrangian and Linearised Gravity (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-linearised-gravity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The linearised gravitational action is the second variation of the Einstein–Hilbert action — a Fierz–Pauli quadratic form with the mass set to zero — and it earns three things the equation alone does not: the linearised Einstein tensor as its variation, the Bianchi identity as a Noether identity, and the two-degrees-of-freedom count $10-4-4=2$ as a consequence of the action's symmetries rather than of a list of conditions.

**Symbols:** $h_{\imath\jmath}$ the metric perturbation, $h$ its trace, $\bar h_{\imath\jmath}$ the trace-reversed perturbation with $\bar h=-h$; $\delta_{\imath\jmath}=\mathrm{diag}(-1,+1,+1,+1)$ the interval's array (the one place a metric other than the corpus's $\delta_{\imath\jmath}=(1,1,1,1)$ appears); $\delta\tilde E_{\Phi,\imath}\in\mathbb B_\Phi$ the frame perturbation with $h_{\imath\jmath}=\langle\varepsilon_{\imath},\delta\tilde E_{\Phi,\jmath}\rangle_{\natural}+\langle\delta\tilde E_{\Phi,\imath},\varepsilon_{\jmath}\rangle_{\natural}$, $\varepsilon_{\imath}$ the material basis, $\langle\cdot,\cdot\rangle_{\natural}$ the bilinear form, $\mathrm{Sc}$ the scalar part, $\mathrm{Re}$ the real part; $S^{(2)}$ the quadratic action, $\kappa^{2}$ the coupling with $1/2\kappa^{2}=1/16\pi G$ ($G$ Newton's constant, the light speed), $\Box$ the wave operator, $\partial_{\imath}$ a partial derivative; $\delta G_{\imath\jmath}$ the linearised Einstein tensor, $\zeta_{\imath}$ an infinitesimal coordinate shift, $h_{ij}$ the spatial components, $h_{ll}$ their trace.

## The Load-Bearing Ideas

### 1. The action is the second variation, and it is quadratic

Expanding $\sqrt{-g}R$ (the Einstein–Hilbert density, cosmological term absent) to second order in $h$, the first-order term is a total derivative and the action begins at second order: $S^{(2)}=\frac{1}{2\kappa^{2}}\int\mathrm{d}^{4}x\{-\frac12\partial_{\imath} h_{\imath\jmath}\partial_{\imath} h_{\imath\jmath}+\partial_{\imath} h_{\imath\jmath}\partial_{\jmath} h-\partial_{\imath} h_{\imath\jmath}\partial_{\imath} h_{\jmath\imath}+\cdots\}$, the Fierz–Pauli form with the mass set to zero. In the trace-reversed variable it is one line shorter, $S^{(2)}=\frac{1}{2\kappa^{2}}\int\mathrm{d}^{4}x\{\frac12\partial_{\imath}\bar h_{\imath\jmath}\partial_{\imath}\bar h_{\imath\jmath}-\frac14\partial_{\imath}\bar h\,\partial_{\imath}\bar h\}$ plus the de Donder total derivative, because the trace-reversed variable absorbs the two cross terms up to a surface term; the two displays are one action written twice, and the second is the one the variation uses. Its reality: in the frame perturbation the quadratic form is $\mathrm{Re}\,\mathrm{Sc}$ of a product of two derivatives of $\delta\tilde E_\Phi$, each factor in $\mathbb B_\Phi$, with the signature carried by the frame. Its normalisation is quoted, not derived: the factor $1/2\kappa^{2}$ is the expansion of $1/16\pi G$, the same constant that makes the Newtonian limit come out. A linear action would have a first variation not vanishing at $h=0$, and $h=0$ is flat space, a solution — so the expansion must start at second order.

### 2. The variation, and what it gives that the equation does not

Varying $\bar h_{\imath\jmath}$ and integrating by parts twice moves the derivatives onto the perturbation; the result is $\delta S^{(2)}=-\frac{1}{2\kappa^{2}}\int\mathrm{d}^{4}x\,\delta\bar h_{\imath\jmath}(\Box\bar h_{\imath\jmath}-\delta_{\imath\jmath}\Box\bar h-\partial_{\imath}\partial_{\imath}\bar h_{k\jmath}-\partial_{\jmath}\partial_{\jmath}\bar h_{\imath k}+\cdots)$, whose bracket is the linearised Einstein tensor in the trace-reversed variable, so stationarity gives $\delta G_{\imath\jmath}=0$ — the parent's equation. The boundary term needs care: the action carries two derivatives, so its surface term is bilinear in $\partial\delta\bar h$ and does not vanish under $\delta\bar h=0$ alone; what cancels it is the quadratic part of the boundary term. What the variation gives that the equation does not is the Bianchi identity: the bracket's divergence vanishes identically because it is built from a diffeomorphism-invariant functional, so the equation's left side is conserved without being imposed. What it does not give is the non-linear terms: the expansion truncated at second order in $h$ cannot produce the $h^{2}$ terms of the exact equation.

### 3. Constraints, and the count from the action

Of the ten equations $\delta G_{\imath\jmath}=0$, the time-time component carries no second time derivative of $h_{ij}$; it is $\partial_j\partial_{\imath}(h_{j\imath}-\delta_{j\imath}h_{ll})+(\text{terms with one time derivative})=0$, a condition on the initial data at every time — the counterpart of Gauss's law, in which the field's temporal component is not dynamical and the equation that would determine it is a constraint. The action is invariant under the linearised diffeomorphism, so the orbit of a solution is a family of representatives; the count is ten components, four redundant directions, four constraints (the time-time and time-space equations, four conditions and not evolution equations), two remaining — the transverse-traceless polarisations. The constraints are not the de Donder condition: $\partial_{\imath}\bar h_{k\imath}=0$ is a choice of representative used to shorten the variation, while the constraints are equations that hold for every representative.

### 4. The structural consequence: the count needs both, and the algebra sees only one

The two degrees of freedom come from ten minus four minus four, while the algebra's single-biquaternion carrier holds the trace's part of the ten and not the transverse-traceless part. The hand check: $\sum_{\imath\jmath}h_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}^{\natural}=h\,e_t$, the trace times the time unit, and a transverse-traceless perturbation has $h=0$, so the single element vanishes on exactly the part that propagates. What the frame perturbation holds is sixteen components: six infinitesimal local Lorentz transformations and ten metric components, and the action is invariant under the six, so it is a functional of the ten. This forbids writing the graviton's action as a functional of one element, the way the Proca action is a functional of one element: the vector case works because a vector's data is one element, and the graviton's is not.

### 5. Noether currents, and what the principle adds

There is no charge and there is a stress, and the stress is not a tensor: the action is invariant under diffeomorphisms, not a phase rotation, so there is no conserved charge and no sign of a charge to fix. The stress is representative-dependent because the perturbation is defined relative to a background, and the split into background plus perturbation is not invariant under the very diffeomorphisms the action is invariant under. What survives without averaging is the sign — the energy of a transverse-traceless wave is positive for either polarisation — and the flux, in the sense that the averaged Poynting-like quantity is positive and directed. The contrast with the Maxwell article: there the stress is a tensor and the energy density is positive pointwise; here it is not, and that is not a defect of the calculation but the statement that the gravitational field's localisation is not diffeomorphism-invariant. The principle adds the variational derivation of the linearised equation, the Bianchi identity as a Noether identity, and the count as a consequence of the action's symmetries; it relabels the parent's equation, redundancy, curvature and polarisations, adds nothing predictive and determines no constant the gravity articles had not already fixed — and it reaches neither the non-linear completion nor quantisation, since nothing here is quantised: no graviton operator, no Fock space, no propagator, no loop, no statement about renormalisability.

## What the Article Does Not Claim

It does not quantise anything: there is no graviton operator, Fock space, propagator, loop or renormalisability claim. It does not claim the normalisation is derived: $1/2\kappa^{2}=1/16\pi G$ is quoted. It does not claim the truncated action produces the non-linear terms. It does not claim the constraints are the de Donder condition. It does not claim a conserved charge or a tensorial stress. It does not claim the principle adds predictions: it derives, it does not predict. It does not claim to reach the non-linear completion or a quantum theory.

## Five-Sentence Summary

1. The action is the second variation of the Einstein–Hilbert term, the massless Fierz–Pauli quadratic form, quoted with $1/2\kappa^{2}=1/16\pi G$.
2. Its variation gives the linearised Einstein tensor and, identically, the Bianchi identity, but not the non-linear terms.
3. The time-time equation is a constraint, so ten components lose four to redundancy and four to constraints, leaving two polarisations.
4. The algebra's single-biquaternion packaging keeps only the trace and vanishes on the propagating part, so the carrier must be the frame perturbation.
5. There is no conserved charge and no tensorial stress, and the action adds a derivation and a count, not new predictions or a quantum theory.

## One-Sentence Version

The linearised action is the massless Fierz–Pauli second variation, and it earns the linearised equation, the Bianchi identity and the count of two polarisations, while adding no prediction the parent lacked and no quantum theory.

## What This Simplification Omits

- The full component form of the quadratic action and of the varied bracket; the detailed boundary-term discussion; the notation table and further reading.

Kept: the claim; the symbol list; the action and its two displays with $1/16\pi G$; why quadratic; the variation and the Bianchi identity; the non-linear gap; the constraint, the count $10-4-4=2$ and the de Donder distinction; the trace packaging and $16=6+10$; the Noether section and every non-claim, including the no-quantisation boundary.
