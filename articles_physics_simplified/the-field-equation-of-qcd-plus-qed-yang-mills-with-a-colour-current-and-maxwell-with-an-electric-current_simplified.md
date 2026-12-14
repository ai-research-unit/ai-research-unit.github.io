# __The Field Equation of QCD+QED: Yang–Mills with a Colour Current and Maxwell with an Electric Current (simplified)__

----> <a href="../articles_physics/the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Varying the QCD+QED action gives Yang–Mills sourced by the quark colour current, Maxwell sourced by the electric current of all nine charged species, and the Dirac equation for each of them.

## The Load-Bearing Ideas

### 1. The three equations
$$
D_\mu G_{a,\mu\nu}=g_s J_{a,\nu},\qquad
\partial_\mu F_{\mu\nu}=e J_{\mathrm{em},\nu},\qquad
(\mathbf D-m_\psi)\psi=0.
$$
$D_\mu$ is the covariant derivative with both $g_sT_{a}G_{a,\mu}$ (quarks) and $eQ_\psi A_\mu$ (all charged fermions). There is no scalar equation.

### 2. The two currents
The colour current is
$$
J_{a,\nu}=\sum_{f=u,d,s,c,b,t}\bar q_f\mathbf{g}_\nu T_{a} q_f,
$$
an octet current. The electric current is
$$
J_{\mathrm{em},\nu}=\sum_f Q_f\bar q_f\mathbf{g}_\nu q_f+\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_\nu\ell_\alpha,
$$
a colour singlet with $Q_{u,c,t}=+\tfrac23$, $Q_{d,s,b}=-\tfrac13$, $Q_{e,\mu,\tau}=-1$. No weak, axial-gauge or scalar current appears.

### 3. Expanded equations
$$
\partial_\mu G_{a,\mu\nu}+g_s f_{abc}G_{b,\mu} G_{c,\mu\nu}=g_s J_{a,\nu},
\qquad
\partial_\mu F_{\mu\nu}=e J_{\mathrm{em},\nu}.
$$
Only the colour equation has the self-interaction term. The identities $D_{[\mu}G_{a,\nu\rho]}=0$ and $\partial_{[\mu}F_{\nu\rho]}=0$ hold identically.

### 4. Conservation
Contracting the colour equation with $D_\nu$ and using the Bianchi identity gives
$$
D_\nu J_{a,\nu}=0
$$
(covariant conservation because $D$ acts on the adjoint index). Contracting Maxwell with $\partial_\nu$ gives
$$
\partial_\nu J_{\mathrm{em},\nu}=0.
$$
The vector currents have no anomaly; the axial current does.

### 5. Limits
Setting $f_{abc}=0$ gives eight copies of Maxwell in the colour sector. Setting $g_s=e=0$ gives free gluons, free photon and free Dirac fermions. The only coupling between the two gauge sectors is through the shared charged fermions.


### 6. Additional review points
- Varying the gluon potential gives a covariant Yang–Mills equation sourced by the quark colour current.
- Varying the photon potential gives Maxwell's equation sourced by the total electric current of quarks and leptons.
- Varying a fermion field gives the covariant Dirac equation with the appropriate colour and electric connections.
- The colour current is covariantly conserved; the electric current is ordinarily conserved; the axial current has an anomaly.
- The theta term is a total derivative and does not enter the local equations of motion.

### Why this article is longer than a bare definition

The full article writes the two field equations, the Dirac equations, the Bianchi identities, the stress tensor, and the current-conservation identities, and explains how the theta term affects only boundary and topological data.


### 7. Key checks and limits

**Derivation snapshot.** For the gluon the variation yields $D_\mu G_{a,\mu\nu}=g_s\sum_f\bar q_f\mathbf{g}_\nu T_{a} q_f$, where the covariant divergence contains the commutator term with the potential and the colour current is a quark bilinear only (the lepton carries no colour). For the photon the variation yields $\partial_\mu F_{\mu\nu}=e\sum_f Q_f\bar q_f\mathbf{g}_\nu q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_\nu\ell_\alpha$; because the abelian structure constants vanish there is no photon self-interaction in the derivative.

**Counting check.** The gluon equation has a colour current from quarks only; the photon equation has a total electric current from quarks and charged leptons. There is no lepton colour current and no gluon electric current.

**Limit check.** Set $g_s=0$: the Yang–Mills equation loses its self-coupling and the color current decouples from the photon; set $e=0$: Maxwell's equation becomes sourceless and the lepton equation becomes free.


**Place in the category.** The equations are derived from The Complete Lagrangian Density and solved in The Solutions of QCD+QED and The Classical Solutions. The force law on a trajectory is in The Force on a Trajectory. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
Varying the QCD+QED density yields a Yang–Mills equation with the quark colour current, a Maxwell equation with the electric current of six quarks and three charged leptons, and Dirac equations for all nine species. The colour equation has the gluon self-interaction term; the Maxwell equation has none. The colour current is covariantly conserved and the electric current ordinarily conserved. The Bianchi identities hold identically. There is no gauge-boson mass term, no photon self-coupling, no scalar and no weak current.

## The One-Sentence Version
The equations are $D_\mu G_{a,\mu\nu}=g_sJ_{a,\nu}$, $\partial_\mu F_{\mu\nu}=eJ_{\mathrm{em},\nu}$ and $(\mathbf D-m_\psi)\psi=0$, with the quark colour current and the electric current of nine charged species.

## What This Simplification Omits
The explicit derivation by varying the action, the detailed index conventions, the discussion of the metric sign rule and the separate abelian/classical limits are compressed. The full article also spells out the Bianchi identities and the current-conservation consistency with the Dirac equations.
