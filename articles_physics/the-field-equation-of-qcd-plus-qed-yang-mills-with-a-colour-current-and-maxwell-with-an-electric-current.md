# __The Field Equation of QCD+QED: Yang–Mills with a Colour Current and Maxwell with an Electric Current__

----> <a href="../articles_physics_simplified/the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Varying the QCD+QED action gives two gauge field equations and the fermion equations. The colour equation is Yang–Mills sourced by the colour current of the six quarks; the electromagnetic equation is Maxwell sourced by the electric current of all nine charged species. The fermion equations are the Dirac equation with the combined covariant derivative. No scalar equation exists.

**The one-line statement.** One non-abelian equation, one abelian equation, two fermion equations:
$$
D_{\imath} G_{a,\imath\jmath}=g_s J_{a,\jmath},\qquad
\partial_{\imath} F_{\imath\jmath}=e J_{\mathrm{em},\jmath},\qquad
(\mathbf D-m_\psi)\psi=0.
$$

**Where this sits.** This is the variation of [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html). It is the combined version of [The Field Equation of QCD](../articles_physics/the-field-equation-of-qcd-the-yang-mills-equation-with-a-colour-current.html) and the Maxwell equation of [The Field Equation of the Free Layer](../articles_physics/the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html). The currents are the sources; their conservation follows from the equations and the Bianchi identities.

## The Currents

**Colour current.** From the six quark flavours,
$$
J_{a,\jmath}=\sum_{f=u,d,s,c,b,t}\bar q_f\mathbf{g}_{\jmath} T_{a} q_f,
$$
with $T_{a}$ in the fundamental and the colour index contracted. It is an octet current: it carries one adjoint colour index.

**Electric current.** From all nine charged species,
$$
J_{\mathrm{em},\jmath}=\sum_{f=u,d,s,c,b,t}Q_f\,\bar q_f\mathbf{g}_{\jmath} q_f
+\sum_{\alpha=e,\imath,\tau}Q_\alpha\,\bar\ell_\alpha\mathbf{g}_{\jmath}\ell_\alpha,
$$
with the quark colour index traced ($\mathbf 1_3$). It is a colour singlet.

**What is absent.** There is no weak current, no axial current coupling to a gauge boson, and no scalar current. The vector currents above are the only dimension-four sources.

## The Field Equations

**Colour (Yang–Mills).** With the adjoint covariant derivative
$$
D_{\imath} G_{a,\jmath\rho}=\partial_{\imath} G_{a,\jmath\rho}+g_s f_{abc}G_{b,\imath} G_{c,\jmath\rho},
$$
the equation is
$$
D_{\imath} G_{a,\imath\jmath}=g_s J_{a,\jmath}.
$$
Expanding the covariant derivative gives
$$
\partial_{\imath} G_{a,\imath\jmath}+g_s f_{abc}G_{b,\imath} G_{c,\imath\jmath}=g_s J_{a,\jmath}.
$$
The second term is the non-abelian self-interaction of the gluon field; it is the term that makes the colour equation nonlinear even in the absence of quarks.

**Electromagnetic (Maxwell).** The equation is
$$
\partial_{\imath} F_{\imath\jmath}=e J_{\mathrm{em},\jmath}.
$$
There is no photon self-interaction term and no commutator term. The electric charge density is the $\nu=0$ component, and the spatial components are Ampère–Maxwell.

**Fermion equations.** For each quark and lepton,
$$
(\mathbf D-m_\psi)\psi=0,
$$
with $D_{\imath}$ containing $g_sT_{a}G_{a,\imath}$ for quarks and $eQ_\psi A_{\imath}$ for all charged fermions. The quark equation carries the colour triplet index; the lepton equation is a colour singlet. There is no neutrino equation and no scalar equation.

**Bianchi identities.** The identities
$$
D_{[\imath}G_{a,\jmath\rho]}=0,\qquad \partial_{[\imath}F_{\jmath\rho]}=0
$$
hold identically. The first is the non-abelian Bianchi identity with covariant derivative in the adjoint; the second is the abelian one.

## Current Conservation

Contracting the colour equation with $D_{\jmath}$ and using the antisymmetry of $G_{a,\imath\jmath}$ and the Bianchi identity gives
$$
D_{\jmath} J_{a,\jmath}=0,
$$
where $D_{\jmath}$ acts on the adjoint index. The colour current is conserved covariantly, not by a plain divergence; the difference is the gluon's self-interaction.

Contracting the Maxwell equation with $\partial_{\jmath}$ gives
$$
\partial_{\jmath} J_{\mathrm{em},\jmath}=0
$$
because $\partial_{\jmath}\partial_{\imath} F_{\imath\jmath}=0$. The electric current is conserved by a plain divergence.

**Consistency with the fermion equations.** The vector current conservation also follows from the Dirac equations: $\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath}(\bar\psi\mathbf{g}_{\jmath}\psi)=0$ for a massive Dirac field, and $\sum_{\jmath}\varepsilon_{\jmath} D_{\jmath}(\bar q\mathbf{g}_{\jmath} T_{a} q)=0$ for the colour current up to the covariant derivative. There is no vector anomaly; the axial anomaly is a separate divergence of $j_{5,\imath}$ and is treated in [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html).

## The Two Limits

**Abelian limit.** Setting $f_{abc}=0$ removes the commutator from both the curvature and its covariant derivative. The colour equation becomes eight copies of Maxwell with sources $g_sJ_{a,\jmath}$, and the colour current becomes eight conserved abelian currents. The photon equation is already in this form.

**Classical limit.** Setting $g_s=e=0$ decouples the gauge fields from the fermions and from themselves. The gluon equation becomes $\partial_{\imath} G_{a,\imath\jmath}=0$ for each $a$; the photon equation becomes the free Maxwell equation; the fermion equations become the free Dirac equations with nine masses. This is the free layer of the category, treated in [The Free Layer of QCD+QED](the-free-layer-of-qcd-plus-qed-one-photon-eight-gluons-and-nine-charged-fermions.html).

**What the equations do not contain.** No gluon or photon mass terms, no photon self-coupling, no scalar field, no weak current, no cross term between colour and electricity. The only coupling between the two gauge sectors is through the shared charged fermions.

## Checks

**Variation of the action.** The gauge field variation of $-\tfrac14G^2$ gives $D_{\imath} G_{a,\imath\jmath}$; the quark variation gives $g_sJ_{a,\jmath}$. The variation of $-\tfrac14F^2$ gives $\partial_{\imath} F_{\imath\jmath}$; the fermion variation gives $eJ_{\mathrm{em},\jmath}$. The fermion variation gives the Dirac equations.

**Sign check.** With $D_{\imath}=\partial_{\imath}-ig_sT_{a}G_{a,\imath}-ieQ A_{\imath}$ and a mostly-minus metric, the signs above are consistent with the Lagrangian of [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html). Changing the metric convention flips summed-index signs but not the physics.

**Count check.** Eight colour equations (one per adjoint generator), one electromagnetic equation, nine fermion Dirac equations. No scalar equation.

**Absence check.** No equation contains $W_{\pm}$, $Z$, a scalar doublet, a neutrino or a CKM entry.

## Summary

Varying the QCD+QED action yields the Yang–Mills equation $D_{\imath} G_{a,\imath\jmath}=g_sJ_{a,\jmath}$ with the quark colour current, Maxwell's equation $\partial_{\imath} F_{\imath\jmath}=eJ_{\mathrm{em},\jmath}$ with the electric current of six quarks and three charged leptons, and the Dirac equations for the nine species with the combined covariant derivative. The colour current is covariantly conserved and the electric current ordinarily conserved. The equations contain no mass term for the gauge bosons, no photon self-interaction, no scalar, and no weak or neutrino content.

## Extended Review: Derivation, Limits, and Consistency

Varying the QCD+QED action gives the Yang–Mills equation with a colour current for the gluon, Maxwell's equation with an electric current for the photon, and the covariant Dirac equation for each charged species. The Bianchi identities and current conservation follow from gauge invariance.

The classical analysis begins by varying the density with respect to the independent connection fields and the fermion fields. Varying with respect to the gluon potential produces the Yang–Mills equation with a colour current; varying with respect to the photon potential produces Maxwell's equation with an electric current. The colour current is $g_s\bar q\mathbf{g}_{\imath} T_{a} q$, while the electric current contains both quark and lepton contributions, $e\sum_f Q_f\bar q_f\mathbf{g}_{\imath} q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha$. The fermion equation is the covariant Dirac equation with both connections. Because the colour group is non-abelian, the gluon equation is nonlinear; because the abelian group is not, Maxwell's equation is linear in the photon field apart from its sources.

The Bianchi identity $D_{\imath}\tilde G_{a,\imath\jmath}=0$ is an identity of the curvature, not an equation of motion. The electric Bianchi identity $\partial_{\imath}\tilde F_{\imath\jmath}=0$ similarly follows from the definition of $F_{\imath\jmath}$. Taking the divergence of the Yang–Mills equation mixes the colour current with the commutator of the potential and the field strength, so its conservation law is covariant rather than ordinary; taking the divergence of Maxwell's equation gives ordinary conservation of the total electric current because the photon has no self-coupling. The two conservation equations are independent and reflect the two gauge factors.

Boundary terms and the theta angle require separate treatment. At the classical level $G\tilde G$ is a total derivative, so it changes the action only by a boundary term and does not alter the local field equations for variations that vanish at infinity. It nevertheless contributes to the value of the action on topological sectors and therefore to the phase of a quantum configuration. The classical article must state both facts: theta is invisible in the local equations of motion, and theta is not a redundant parameter of the quantum theory. For the abelian field $F\tilde F$ is also a total derivative, but there is no instanton sector and no physical angle in the QED limit.

Plane-wave and Coulomb solutions illustrate the different characters of the two sectors. In the free limit the photon has two transverse polarisations, while the gluon has two transverse polarisations for each of eight colour directions. Around a weakly coupled Coulomb source the photon field is the standard $1/r$ potential; the colour field is not an abelian copy because the gluon self-coupling rearranges the nonlinear solution. At short distances asymptotic freedom makes the colour potential Coulomb-like with colour factor $C_F=4/3$ or $C_A=3$; at long distances the perturbative solution ceases to describe confinement. The article keeps these regimes distinct and does not import a linear confining term into the fundamental equations.

The classical equations are best read in pairs: the colour equation is nonlinear and covariant, while the electromagnetic equation is linear and supplies a long-range field. The quark and lepton equations are the same Dirac equation with different connections, so the coupling of matter to the two gauge fields is fixed by the same minimal-coupling prescription. The stress tensor obtained by varying the action with respect to the metric is the sum of the gauge-field stress tensors and the fermion stress tensors; each piece is separately conserved only when its own current is conserved, while the total is conserved identically. Boundary terms in the action change the canonical charges but not the local equations, which is why the theta term can be a total derivative and still label a distinct quantum vacuum.

A subtlety in the classical analysis is the difference between the colour current and the electric current. The colour current carries an adjoint index and is covariantly conserved; its conservation law contains a term with the gluon potential because the colour group is non-abelian. The electric current is a colour singlet and is ordinarily conserved because the photon has no self-interaction. When quarks are present, the same quark field contributes to both currents, so the two conservation laws are not independent at the level of the fermion equations: they are two faces of the same covariant Dirac equation. This coupling is the classical origin of mixed loop contributions such as quark loops with both gluon and photon external legs.

For the gluon the variation yields $D_{\imath} G_{a,\imath\jmath}=g_s\sum_f\bar q_f\mathbf{g}_{\jmath} T_{a} q_f$, where the covariant divergence contains the commutator term with the potential and the colour current is a quark bilinear only (the lepton carries no colour). For the photon the variation yields $\partial_{\imath} F_{\imath\jmath}=e\sum_f Q_f\bar q_f\mathbf{g}_{\jmath} q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\jmath}\ell_\alpha$; because the abelian structure constants vanish there is no photon self-interaction in the derivative. The fermion variation gives $(\mathbf D-m_f)q_f=0$ and $(\mathbf D-m_\alpha)\ell_\alpha=0$, with the appropriate colour and charge connections. The covariant divergence of the Yang–Mills equation is zero by the Bianchi identity and the antisymmetry of $G_{a,\imath\jmath}$; the ordinary divergence of Maxwell's equation is zero by the antisymmetry of $F_{\imath\jmath}$. The colour current is covariantly conserved, with the non-abelian term supplying the required gauge transformation of the current; the electric current is ordinarily conserved. Taking the divergence of the fermion equation gives a relation for the axial current with a mass term and the gauge-field anomaly terms. The stress tensor from the metric variation is conserved when the fermion equations are used. The theta term is a total derivative and drops out of the local equations for variations vanishing at infinity, but it affects the boundary conditions and the topological charge.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The zero-coupling limits test the equations directly. Setting $g_s=0$ turns the Yang–Mills equation into eight copies of Maxwell's equation with colour-current sources that decouple from the photon; setting $e=0$ leaves the Yang–Mills equation with only the colour current and the Dirac equation with only the colour connection. Setting both couplings to zero leaves the free Dirac and wave equations, whose solutions are plane waves and Coulomb scattering states. The theta term decouples with $g_s^2$ and is absent from the free equations, as required by its total-derivative form.

A second check is current conservation and its anomalous exception. The vector colour current and the total electric current are conserved by the equations of motion. The axial currents are not conserved in the quantum theory: their divergence contains the gauge-field terms of the Adler–Bell–Jackiw anomaly. At the classical level axial-current conservation is broken by the fermion masses; at one loop the anomaly adds $G\tilde G$ and $F\tilde F$ terms with coefficients proportional to the number and charges of the retained species.

The third check is dimensional and covariance. The density has mass dimension four; $G_{a,\imath\jmath}$ and $F_{\imath\jmath}$ have dimension two; the couplings are dimensionless; the nine masses and $\Lambda_{\mathrm{QCD}}$ have dimension one. The equations are covariant under general coordinate changes and the two gauge groups, and the stress tensor is conserved. No dimensionful coupling or gauge-field mass is introduced, so the classical theory has exactly the two dimensionless couplings, the nine masses, and the dimensionless theta angle allowed by the field content.

### Worked Checks and Exercises

1. **Counting check.** The gluon equation has a colour current from quarks only; the photon equation has a total electric current from quarks and charged leptons. There is no lepton colour current and no gluon electric current. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: the Yang–Mills equation loses its self-coupling and the color current decouples from the photon; set $e=0$: Maxwell's equation becomes sourceless and the lepton equation becomes free. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The equations are derived from [The Complete Lagrangian Density](the-complete-lagrangian-density-of-qcd-plus-qed.html) and solved in [The Solutions of QCD+QED](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html) and [The Classical Solutions](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html). The force law on a trajectory is in [The Force on a Trajectory](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Field Equation of QCD](../articles_physics/the-field-equation-of-qcd-the-yang-mills-equation-with-a-colour-current.html) — the Yang–Mills equation alone.
- [The Field Equation of the Free Layer](../articles_physics/the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html) — Maxwell and Dirac in the corpus's conventions.
- [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) — the density varied here.
- [The Solutions of QCD+QED](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html) — the solutions of these equations.
- [The Force on a Trajectory in QCD+QED](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html) — the point-particle limit.
