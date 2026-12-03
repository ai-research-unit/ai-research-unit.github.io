# __The Noether Current and the Traceless Stress Tensor of Electrodynamics (simplified)__

----> <a href="../articles_physics/the-noether-current-and-the-traceless-stress-tensor-of-electrodynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The phase current is $J_{\imath}=-\partial\mathcal L_{\mathrm{em}}/\partial A_{\imath}=\frac{2\piϙ}{h}\sum_f\bar\psi_f\gamma_{\imath} Q_f\psi_f$ and is Maxwell's source, conserved by the second Noether theorem; the canonical translation current is neither symmetric nor gauge invariant, and one Belinfante superpotential fixes both without changing the charges; the improved Maxwell tensor $F_{\imath\alpha}F_{\jmath\alpha}-\tfrac14\delta_{\imath\jmath}F^{2}$ is symmetric, gauge invariant and exactly traceless, the fermion's trace is $m_f\bar\psi_f\psi_f$, and the quantum trace is the beta function.

## The Load-Bearing Ideas

### 1. The phase current and its conservation

The density is invariant under the global phase; the Noether current through the connection is
$$
J_{\imath}=-\frac{\partial\mathcal L_{\mathrm{em}}}{\partial A_{\imath}}=\frac{2\piϙ}{h}\sum_f\bar\psi_f\gamma_{\imath} Q_f\psi_f,
$$
because $A_{\imath}$ appears only through $D_{\imath}=\partial_{\imath}+\frac{2\pi iϙ}{h}QA_{\imath}$, and the $i$ of the kinetic term cancels the $i$ inside the derivative; a charged scalar adds its own term. The sign is worth reading twice: the derivative is minus the density's derivative with respect to the connection, so the current is the object the connection couples to rather than an independent quantity. It is the source, $\partial_{\jmath} F_{\jmath\imath}=J_{\imath}$: the theorem's current is exactly Maxwell's right-hand side, not a different object that happens to be conserved. That equality is what it means for the gauge field to couple to the Noether current of the symmetry the gauge field exists to make local. Conservation has two proofs: the divergence of the field equation gives $\partial_{\imath} J_{\imath}=\partial_{\imath}\partial_{\jmath} F_{\jmath\imath}=0$, since $\partial\partial$ is symmetric and $F$ antisymmetric; and the second Noether theorem gives the off-shell identity $\partial_{\imath}(\partial\mathcal L/\partial A_{\imath})\equiv0$, because the local phase is a redundancy — conservation follows from gauge invariance, not from the equation. The total charge $\int\mathrm d^{3}r\,J_0$ has density $J_0=\frac{2\piϙ}{h}\sum_f\psi_f^{\dagger}Q_f\psi_f$, with $ϙ=-e$ for the electron, the sign that makes the electron's charge negative and the proton's positive.

### 2. The canonical tensor and its two defects

Translation invariance gives
$$
T^{\text{can}}_{\imath\jmath}=\frac{\partial\mathcal L}{\partial(\partial_{\imath}\phi)}\,\partial_{\jmath}\phi-\delta_{\imath\jmath}\mathcal L,
$$
and for Maxwell alone $T^{\text{can}}_{\imath\jmath}=-F_{\imath\alpha}\partial_{\jmath} A_\alpha+\tfrac14\delta_{\imath\jmath}F^{2}$: not symmetric, and not gauge invariant, since under $A_\alpha\mapsto A_\alpha+\partial_\alpha\Lambda$ it shifts by a total derivative plus a field-equation term, so the integrated momentum is invariant only on shell while gravity couples off shell. A tensor that is invariant only on shell cannot be the object gravity couples to. The two defects are one: $T^{\text{can}}_{[\imath\jmath]}=-\tfrac12\partial_\alpha\Sigma_{\alpha\imath\jmath}$, the spin density's divergence.

### 3. The Belinfante improvement

The improvement is $T_{\imath\jmath}=T^{\text{can}}_{\imath\jmath}+\partial_\alpha\Sigma_{\alpha\imath\jmath}$ with $\Sigma_{\alpha\imath\jmath}=-\Sigma_{\imath\alpha\jmath}$. Since $\Sigma$ is antisymmetric in its first two indices, $\partial_{\jmath} T_{\imath\jmath}=\partial_{\jmath} T^{\text{can}}_{\imath\jmath}$: the charges are unchanged, only the stress's distribution changes. What the improvement changes is where the momentum is stored: the canonical density is symmetric only after integration, and the improved one is symmetric at every point. With $\Sigma_{\alpha\imath\jmath}=F_{\alpha\imath}A_{\jmath}$, antisymmetrised in $\alpha\imath$,

| component | value | reading |
|---|---|---|
| $T_{00}$ | $\tfrac12(\lvert\vec E\rvert^{2}+\lvert\vec B\rvert^{2})$ | energy density |
| $T_{0i}$ | $(\vec E\times\vec B)_i$ | Poynting vector |
| $T_{ij}$ | $-E_iE_j-B_iB_j+\tfrac12\delta_{ij}(E^{2}+B^{2})$ | Maxwell stress |

The result $T_{\imath\jmath}=F_{\imath\alpha}F_{\jmath\alpha}-\tfrac14\delta_{\imath\jmath}F^{2}$ is symmetric and gauge invariant because $F$ is. The canonical $T_{00}$ agrees, but its $T_{0i}=-E_j\partial_iA_j$ is neither the Poynting vector nor gauge invariant; the improved object is what the fluid slot and gravity use. Symmetry is demanded three times — by gravity's metric, because the coupling contracts with a symmetric metric; by the fluid's stress, because an asymmetric one carries a spurious couple; and by the algebra's time row, because a nonsymmetric $T_{0i}$ would make the momentum density depend on the gauge. Symmetry, gauge invariance and the Maxwell trace fix the improvement up to a conformal superpotential $\propto(\partial_{\imath}\partial_{\jmath}-\delta_{\imath\jmath}\Box)$ of a scalar, absent for Maxwell, so the tensor is unique.

### 4. The trace

For Maxwell, $\delta_{\imath\imath}=4$, so
$$
T_{\imath\imath}=F_{\imath\alpha}F_{\imath\alpha}-\tfrac14\cdot4\,F^{2}=F^{2}-F^{2}=0.
$$
The vanishing is exact, from the dimension and the $\tfrac14$ that makes the energy positive: the coefficient that gives a positive energy and the coefficient that makes the trace vanish are the same coefficient, so the two facts are one fact. For a free Dirac field it is $m_f\bar\psi_f\psi_f$: the mass is the only dimensionful parameter, and the trace is its response to a rescaling; a massless fermion is traceless classically, and the trace reappears at one loop as the anomaly. With the vacuum-polarisation coefficient,
$$
\langle T_{\imath\imath}\rangle=\frac{\beta(ϙ)}{2ϙ}F^{2},\qquad \beta(ϙ)=\frac{ϙ^{3}}{12\pi^{2}}\ \text{per species},
$$
the coefficient is $ϙ^{2}/(24\pi^{2})=\alpha/(6\pi)$ per species, weighted by $Q_f^{2}$ and summed — the same coefficient the running carries, read in the trace channel: a running coupling means a nonzero trace. The two channels must agree because the trace is the response to a change of scale and the running coupling is the statement of how the theory changes under a change of scale; a theory whose coupling does not run, the free Maxwell field, has no trace. The agreement is a consistency condition and not a coincidence, and it is checked by computing both.

### 5. The matter's stress and the balance

The fermion's canonical tensor is not symmetric either; Belinfante with the spin current makes it symmetric, with $T_{00}=\psi^{\dagger}H\psi$. The fluid decomposes the same $T_{\imath\jmath}$ into energy density, pressure and shear; a spin fluid adds a couple stress with the Frenkel condition, and the Korteweg stress is constitutive — the one non-field term. The conservation law is
$$
\partial_{\jmath} T_{\imath\jmath}=F_{\imath\alpha}\partial_{\jmath} F_{\jmath\alpha}-\tfrac12F_{\alpha\beta}\partial_{\imath} F_{\alpha\beta}=F_{\imath\alpha}J_\alpha,
$$
using $\partial_{\jmath} F_{\jmath\alpha}=J_\alpha$ and the Bianchi identity: the field's stress diverges to minus the force density on the matter, so field plus matter is conserved — the Lorentz force as a divergence. The fermion's canonical tensor is not symmetric either; the Belinfante improvement with the spin current of the spinor makes it symmetric, with $T_{00}=\psi^{\dagger}H\psi$, and the fluid slot reads the same object as an energy density, a pressure and a shear, with a couple stress added when the fluid carries spin.

## What the Article Does Not Claim

- It does not compute the quantum trace, which is the gauge slot's and is quoted here.
- It does not solve the conservation laws; it derives the currents, the improvement and the traces.
- It does not claim the improvement unique: a conformal superpotential survives, though none exists for Maxwell.
- It does not treat the fluid's constitutive stresses in full; Korteweg is the one non-field term noted.

## Five-Sentence Summary

1. The phase current is minus the density's derivative with respect to the connection; it is Maxwell's source and is conserved from the field equation and the second Noether identity.
2. The canonical translation current is asymmetric and gauge-dependent, its two defects being one: the spin density's divergence.
3. One antisymmetric superpotential removes both without changing the charges, giving the symmetric, gauge-invariant Maxwell tensor.
4. Its trace is exactly zero because $\delta_{\imath\imath}=4$; the fermion's trace is its mass, and the quantum trace is the beta function.
5. Field plus matter is conserved, $\partial_{\jmath} T_{\imath\jmath}=-F_{\imath\alpha}J_\alpha$: the Lorentz force as a divergence.

## One-Sentence Version

The phase current is Maxwell's source and is conserved identically, while one Belinfante superpotential turns the asymmetric gauge-dependent canonical tensor into the symmetric, gauge-invariant, exactly traceless Maxwell tensor whose trace, for fermions, is the mass and, at one loop, the beta function.

## What This Simplification Omits

- The fuller derivations, the second-Noether discussion, the component checks, the conformal case, the fluid and Frenkel detail, the fourteen checks, the notation summary, the summary, and the further reading.

Kept: the phase current with its source and two conservation proofs; the canonical tensor, its defects and the single-defect identity; the improvement and the component table; the trace zero from $\delta_{\imath\imath}=4$; the Dirac trace and the quantum beta with $\alpha/(6\pi)$ per species; and the matter balance.
