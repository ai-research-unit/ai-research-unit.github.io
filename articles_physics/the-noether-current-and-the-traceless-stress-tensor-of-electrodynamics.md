# __The Noether Current and the Traceless Stress Tensor of Electrodynamics__

----> <a href="../articles_physics_simplified/the-noether-current-and-the-traceless-stress-tensor-of-electrodynamics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Two symmetries of the electrodynamic density — the global phase and translation — give two
conserved currents. What are they, why is the second one not symmetric as it comes out of the theorem, and what has to
be added to make it symmetric, gauge invariant and — for the Maxwell field — traceless?

**The claim.** The phase current is the Maxwell source and is conserved identically by the second Noether theorem.
The canonical translation current is neither symmetric nor gauge invariant; the Belinfante improvement, a divergence
of an antisymmetric superpotential, fixes both without changing the conserved charges. The improved Maxwell tensor is

$$
\boxed{\;
J_{\imath}=-\frac{\partial\mathcal L_{\mathrm{em}}}{\partial A_{\imath}},
\qquad
T_{\imath\jmath}=F_{\imath\alpha}F_{\jmath\alpha}-\tfrac14\delta_{\imath\jmath}F^{2}
+T^{\text{matter}}_{\imath\jmath},
\qquad
T_{\imath\imath}=0\ \text{(Maxwell)},\qquad m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f\ \text{(Dirac)} .
\;}
$$

**Why the trace matters.** A traceless stress tensor is the statement that the theory has no dimensionful parameter in
its gauge sector: the trace is the response to a rigid rescaling, and a scale-invariant classical theory has none. The
Maxwell tensor's vanishing trace is the classical statement; the fermion mass breaks it; and the quantum trace is the
anomaly, which is the same coefficient the regulator slot computes, read in a different channel.

**What it does not do.** It does not compute the quantum trace — that is the gauge slot's, quoted here — and it does
not solve the conservation laws. It derives the two currents, performs the improvement, and computes the traces.

## The Phase Current

**The derivation.** The density is invariant under the global phase $\tilde{Ξ}_f\mapsto e^{2\pi iϙQ_f\theta}\tilde{Ξ}_f$,
$\Xi\mapsto e^{2\pi iϙ\theta}\Xi$. The Noether current of a symmetry acting on the matter fields, written in terms
of the connection it couples to, is

$$
J_{\imath}=\frac{\partial\mathcal L_{\mathrm{em}}}{\partial(\partial_{\imath}\varsigma)}\,\delta\varsigma
=-\frac{\partial\mathcal L_{\mathrm{em}}}{\partial A_{\imath}}
=2\piϙ\sum_f\left(i\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,Q_f\,\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)}\right) ,
$$

the last equality because $A_{\imath}$ appears only through $D_{\imath}=\partial_{\imath}+2\pi iϙQA_{\imath}$, so
$\partial\mathcal L_{\mathrm{em}}/\partial A_{\imath}=-2\piϙQ\left(i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)}\right)$, the $i$ of the
kinetic term cancelling the $i$ inside the covariant derivative. The scalar, when present, adds its own term,
$ϙ\,\Xi^{\natural}i\overleftrightarrow{\partial} _{\imath}\Xi$.

**Why it is the source.** The field equation of the connection is $\partial_{\jmath} F_{\jmath\imath}=J_{\imath}$: the
current the theorem produces is exactly the right-hand side of Maxwell's equation, not a different object that happens
to be conserved. That is the content of the statement that the gauge field couples to the Noether current of the
symmetry that the gauge field exists to make local.

**Why it is conserved identically.** Two proofs, and they are different statements.

*From the field equation.* Taking the divergence of $\partial_{\jmath} F_{\jmath\imath}=J_{\imath}$ gives
$\partial_{\imath} J_{\imath}=\partial_{\imath}\partial_{\jmath} F_{\jmath\imath}=0$, because $\partial_{\imath}\partial_{\jmath}$
is symmetric and $F$ antisymmetric. This proof uses the field equation.

*From the second Noether theorem.* The local phase symmetry is a redundancy of the description: the transformation
with $\alpha(x)$ is a symmetry of the action for every function $\alpha$, and the theorem says that a symmetry whose
parameter is an arbitrary function gives an identity among the equations of motion, not a conservation law on shell.
The identity is $\partial_{\imath}\bigl(\partial\mathcal L/\partial A_{\imath}\bigr)\equiv0$, holding off shell. The two
statements agree on shell, and the second is stronger: it says the current's conservation is not a consequence of
Maxwell's equation but of the structure that makes Maxwell's equation gauge invariant.

**The charge.** $Q_{\text{tot}}=\int\mathrm d^{3}r\,J_0$ is the total charge, and its conservation is the integrated
form. In the corpus's units $J_0=2\piϙ\sum_f\tilde{Ξ}_f^{\dagger}Q_f\tilde{Ξ}_f$ is the charge density, and the electron's
$ϙ=-e$ gives the sign that makes the electron's charge negative and the proton's positive.

## The Canonical Stress Tensor

**The derivation.** Translation invariance gives the canonical tensor

$$
T^{\text{can}}_{\imath\jmath}
=\frac{\partial\mathcal L}{\partial(\partial_{\imath}\xi)}\,\partial_{\jmath}\xi-\delta_{\imath\jmath}\mathcal L ,
$$

summed over every field $\xi$. For the Maxwell field alone,

$$
T^{\text{can}}_{\imath\jmath}=-F_{\imath\alpha}\partial_{\jmath} A_\alpha+\tfrac14\delta_{\imath\jmath}F^{2}.
$$

**The two defects.** It is not symmetric — $F_{\imath\alpha}\partial_{\jmath} A_\alpha$ is not symmetric in
$\imath\jmath$ — and it is not gauge invariant. The second defect is easy to see: under
$A_\alpha\mapsto A_\alpha+\partial_\alpha\Lambda$,

$$
\delta T^{\text{can}}_{\imath\jmath}
=-F_{\imath\alpha}\partial_{\jmath}\partial_\alpha\Lambda
=-\partial_\alpha\bigl(F_{\imath\alpha}\partial_{\jmath}\Lambda\bigr)
+\bigl(\partial_\alpha F_{\imath\alpha}\bigr)\partial_{\jmath}\Lambda ,
$$

a total derivative plus a term proportional to the field equation. So the *integrated* momentum is gauge invariant
once the equation holds, and the density is not. A tensor that is only gauge invariant on shell cannot be the object
gravity couples to, because gravity couples off shell.

**Why the defects are one defect.** The antisymmetric part of the canonical tensor is, by a one-line computation, minus
the divergence of the spin density:

$$
T^{\text{can}}_{[\imath\jmath]}=-\tfrac12\partial_\alpha\Sigma_{\alpha\imath\jmath},
$$

with $\Sigma$ the spin current of the field. So the two defects have one cure: add a superpotential.

## The Improvement

**The move.** Define

$$
T_{\imath\jmath}=T^{\text{can}}_{\imath\jmath}
+\partial_\alpha\Sigma_{\alpha\imath\jmath},
\qquad
\Sigma_{\alpha\imath\jmath}=-\Sigma_{\imath\alpha\jmath}.
$$

Because $\Sigma$ is antisymmetric in its first two indices, $\partial_{\jmath} T_{\imath\jmath}=\partial_{\jmath} T^{\text{can}}_{\imath\jmath}$:
the divergence of the improvement vanishes identically, so the conserved densities are
unchanged. What changes is the distribution of the stress, and the change is exactly what is needed to make it
symmetric and gauge invariant.

**The result for Maxwell.** With $\Sigma_{\alpha\imath\jmath}=F_{\alpha\imath}A_{\jmath}$ (antisymmetrised in
$\alpha\imath$, which is what $F$ supplies),

$$
T_{\imath\jmath}=F_{\imath\alpha}F_{\jmath\alpha}-\tfrac14\delta_{\imath\jmath}F^{2}.
$$

It is symmetric by inspection, gauge invariant because $F$ is, and its components are the familiar ones:

| component | value | reading |
|---|---|---|
| $T_{00}$ | $\tfrac12\bigl(\lvert\vec E\rvert^{2}+\lvert\vec B\rvert^{2}\bigr)$ | energy density |
| $T_{0i}$ | $(\vec E\times\vec B)_i$ | Poynting vector, momentum density |
| $T_{ij}$ | $-E_iE_j-B_iB_j+\tfrac12\delta_{ij}(E^{2}+B^{2})$ | Maxwell stress |

The three lines are the reason the improvement is not cosmetic: the canonical tensor's $T_{00}$ agrees, but its
$T_{0i}$ is $-E_j\partial_iA_j$, which is not the Poynting vector and is not gauge invariant. The improved object is
the one that appears in the fluid slot and in the gravity coupling.

**The check by components.** $T_{00}=F_{0\alpha}F_{0\alpha}-\tfrac14F^{2}=|\vec E|^{2}-\tfrac14\cdot 2(|\vec B|^{2}-|\vec E|^{2})=\tfrac12(|\vec E|^{2}+|\vec B|^{2})$,
using $F_{0i}=E_i$, $F_{ij}=\epsilon_{ijk}B_k$ and $F^{2}=2(|\vec B|^{2}-|\vec E|^{2})$.
$T_{0i}=F_{0\alpha}F_{i\alpha}=F_{0j}F_{ij}=E_j\epsilon_{ijk}B_k=(\vec E\times \vec B)_i$. Both are the textbook
expressions, and both come out of the same display.

**The symmetry demanded three times.** The gravity coupling needs a symmetric tensor because it contracts with a
symmetric metric; the fluid slot needs one because a stress that is not symmetric has a spurious couple; and the
algebra's four-component time row needs one because a nonsymmetric $T_{0i}$ would make the momentum density depend on
the gauge. Three readers, one answer.

**The freedom that survives.** The improvement is not unique: any superpotential with the right antisymmetry may be
added. The freedom is fixed by three conditions — symmetry, gauge invariance, and the vanishing of the trace for the
Maxwell field — and what remains after them is a conformal improvement, a term proportional to
$(\partial_{\imath}\partial_{\jmath}-\delta_{\imath\jmath}\Box)$ of a scalar. For Maxwell no such scalar exists, so the
tensor is unique; for a scalar field the conformal term is the one that makes the massless scalar's tensor traceless.

## The Trace

**Maxwell: exact zero.** $\delta_{\imath\imath}=4$ in four dimensions, so

$$
T_{\imath\imath}=F_{\imath\alpha}F_{\imath\alpha}-\tfrac14\cdot4\,F^{2}=F^{2}-F^{2}=0 .
$$

The vanishing is exact, classical, and independent of the field's value: it is a consequence of the dimension and of
the coefficient $\tfrac14$, which is the coefficient that makes the energy positive. The two facts are the same fact.

**Dirac: the mass.** For a free Dirac field the improved tensor's trace is $m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f$: the mass is the only
dimensionful parameter, and the trace is its response to a rescaling. A massless fermion has a traceless tensor
classically, and the trace reappears at one loop — that is the anomaly.

**The quantum trace.** With the vacuum polarisation's coefficient in hand,

$$
\langle T_{\imath\imath}\rangle=\frac{\beta(ϙ)}{2ϙ}\,F^{2},
\qquad
\beta(ϙ)=\frac{ϙ^{3}}{12\pi^{2}}\ \text{per Dirac species},
$$

so the coefficient is $ϙ^{2}/(24\pi^{2})=\alpha/(6\pi)$ per species, weighted by $Q_f^{2}$ and summed. The
statement is the same coefficient the regulator slot obtains from the renormalisation of the charge, read in the
trace channel instead of the vertex channel. Two channels, one number: the trace of the stress tensor and the slope of
the coupling are the same anomaly.

**Why the two channels must agree.** Because the trace is the response to a change of scale, and the running coupling
is the statement of how the theory changes under a change of scale. A theory whose coupling runs has a nonzero trace
at the quantum level, and a theory whose coupling does not run — the free Maxwell field — has none. The agreement is
a consistency condition and not a coincidence, and it is checked by computing both.

## The Matter's Stress

**The fermion's canonical tensor.** $T^{\text{can}}_{\imath\jmath}=\tfrac{i}{2}\bigl(\bar{\tilde{Ξ}}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}} \partial_{\jmath}\tilde{Ξ}-\partial_{\jmath}\left(i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)}\right)\bigr)-\delta_{\imath\jmath}\mathcal L$
is not
symmetric either; the Belinfante improvement with the spin current of the spinor makes it symmetric, and the result is
the standard symmetric tensor whose $T_{00}$ is $\tilde{Ξ}^{\dagger}H\tilde{Ξ}$.

**The fluid's reading.** The same $T_{\imath\jmath}$ is what the fluid slot decomposes into an energy density, a
pressure and a shear. A spin fluid adds a couple stress, and the Frenkel condition is the statement that the spin
current is divergence-free in the right sense. The Korteweg stress of a density gradient is constitutive and not
bookkeeping, and the article records it here because it is the one place where the fluid's stress is not the field's.

**The conservation law.** $\partial_{\jmath} T_{\imath\jmath}=F_{\imath\alpha}\partial_{\jmath} F_{\jmath\alpha} -\tfrac12F_{\alpha\beta}\partial_{\imath} F_{\alpha\beta}$.
Using $\partial_{\jmath} F_{\jmath\alpha}=J_\alpha$ and the
Bianchi identity, the right-hand side is $F_{\imath\alpha}J_\alpha$: the divergence of the field's stress equals minus
the force density on the matter, and the total — field plus matter — is conserved. That is the balance the force slot
uses, and it is the same identity as the Lorentz force written as a divergence.

## The Four Currents and Which Are Conserved

The category has four currents worth naming, and the table is the cheapest way to keep them apart. Each is the
Noether current of a symmetry, and each fails in a different way.

| current | symmetry | classical conservation | quantum fate |
|---|---|---|---|
| $J_{\imath}$ | local phase | $\partial_{\imath} J_{\imath}=0$, identically | exact |
| $J^{5}_{\imath}$ | chiral phase, $m_f=0$ | $\partial_{\imath} J^{5}_{\imath}=2m_f\left(\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z\right)$ | anomalous: $+ϙ^{2}F\tilde F/(16\pi^{2})$ |
| $T_{\imath\jmath}$ | translations | $\partial_{\jmath} T_{\imath\jmath}=0$ | exact |
| $D_{\imath}=x_{\jmath} T_{\jmath\imath}$ | dilations, $m_f=0$ | $\partial_{\imath} D_{\imath}=T_{\mu\mu}=0$ | anomalous: $+\beta F^{2}/(2ϙ)$ |

**Why the vector current is exact.** Its conservation is the one the field equation gives identically, and no regulator
can spoil it because no regulator breaks the local phase. The exactness is what the Ward identity states, and
$Z_1=Z_2$ is its consequence.

**Why the axial current is not.** The chiral phase is a symmetry of the massless density and not of the measure. The
triangle diagram's divergence is the anomaly, and it is the *same* triangle that gives the pion its decay rate. The
mass term's explicit breaking is separate and is not an anomaly: it is a classical non-conservation that vanishes with
$m_f$.

**Why the trace is not.** The dilation current's divergence is the trace, and the trace vanishes classically for the
massless field because the Maxwell density has no dimensionful coefficient. Quantum mechanically the regulator
introduces a scale, and the scale's coefficient is the beta function. The trace anomaly is therefore the statement
that a classical scale invariance cannot survive regularisation, and it is not a statement about the vacuum.

**What the table fixes.** Two of the four survive quantisation unchanged and two develop an anomaly each. The two that
survive are the two the category needs: the vector current for charge conservation, and the stress for energy and
momentum conservation. A theory in which the vector current were anomalous would have no conserved charge, and the
category would have no charge to call its own.

## Checks

1. The phase current. $J_{\imath}=-\partial\mathcal L/\partial A_{\imath}=2\piϙ\sum_f\left(i\bar{\tilde{Ξ}}_f\,\vec e_{\imath}\,Q_f\,\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\imath)}\right)$.
2. The source. $\partial_{\jmath} F_{\jmath\imath}=J_{\imath}$: the theorem's current is Maxwell's right-hand side.
3. Conservation, two ways. Field equation plus antisymmetry; second Noether off shell.
4. The canonical tensor. Asymmetric, gauge-dependent; the change is a total derivative plus a field-equation term.
5. The one defect. $T^{\text{can}}_{[\imath\jmath]}=-\tfrac12\partial_\alpha\Sigma_{\alpha\imath\jmath}$.
6. The improvement. $\partial_\alpha\Sigma_{\alpha\imath\jmath}$ with $\Sigma$ antisymmetric; divergence unchanged.
7. The Maxwell tensor. $F_{\imath\alpha}F_{\jmath\alpha}-\tfrac14\delta_{\imath\jmath}F^{2}$; symmetric, invariant.
8. The energy. $T_{00}=\tfrac12(E^{2}+B^{2})$, checked from $F^{2}=2(B^{2}-E^{2})$.
9. The momentum. $T_{0i}=(\vec E\times\vec B)_i$, checked on the components.
10. The trace. $\delta_{\imath\imath}=4$ gives $F^{2}-F^{2}=0$.
11. The fermion's trace. $m_f\bar{\tilde{Ξ}}_f\tilde{Ξ}_f$; zero for $m_f=0$ classically.
12. The quantum trace. $\beta/(2ϙ)F^{2}$, coefficient $\alpha/(6\pi)$ per species.
13. The balance. $\partial_{\jmath} T_{\imath\jmath}=-F_{\imath\alpha}J_\alpha$; total conserved.
14. The freedom. A conformal superpotential survives; for Maxwell none exists.

## Summary

The phase current is minus the derivative of the density with respect to the connection, and it is Maxwell's source;
its conservation follows both from the field equation and, more strongly, from the second Noether theorem's identity.
The canonical translation current is asymmetric and gauge-dependent, and one superpotential fixes both defects without
changing the charges. The improved Maxwell tensor is symmetric, gauge invariant and exactly traceless; the fermion's
trace is its mass; and the quantum trace is the beta function, the same coefficient the running carries.

The stress tensor is therefore not a bookkeeping object. It is the quantity gravity couples to, the quantity the fluid
decomposes, and the quantity whose trace measures the breaking of scale invariance — three readings of one display.

## Summary of Notation

| symbol | meaning |
|---|---|
| $J_{\imath}$ | the phase current, the Maxwell source |
| $T_{\imath\jmath}$ | the stress tensor |
| $T^{\text{can}}$ | the canonical tensor, before improvement |
| $\Sigma_{\alpha\imath\jmath}$ | the superpotential, antisymmetric in $\alpha\imath$ |
| $\beta(ϙ)$ | the beta function, $ϙ^{3}/(12\pi^{2})$ per species |

## Further Reading

- [Noether's Theorem](noethers-theorem-in-biquaternionic-form.html). The general derivation.
- [Stress–Energy Conservation Laws and the Field Action](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html). The general balance.
- [The Density and the Action of Electrodynamics](the-density-and-the-action-of-electrodynamics.html). The density these currents come from.
- [The Trace Anomaly](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html). The quantum trace in full.
- [The Electrodynamic Fluid](the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.html). The stress decomposed.
- [The Hamiltonian and the Constraints](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html). The same action, read canonically.
- [The Lorentz Force](the-lorentz-force-in-biquaternion-form.html). The balance as a force.
- [The Minimal Coupling](the-minimal-coupling-in-biquaternionic-form.html). The substitution behind the current.
