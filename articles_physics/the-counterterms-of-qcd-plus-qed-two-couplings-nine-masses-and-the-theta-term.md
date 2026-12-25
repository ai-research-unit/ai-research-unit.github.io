# __The Counterterms of QCD+QED: Two Couplings, Nine Masses and the Theta Term__

----> <a href="../articles_physics_simplified/the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The counterterms of QCD+QED renormalise two gauge couplings, nine fermion masses, the fields of the nine gauge bosons and nine Dirac species, and the colour ghosts. The theta term requires no perturbative counterterm. There is no counterterm for a gluon mass, a photon mass, a mixed photon–gluon operator, a scalar, a weak boson, a neutrino or a CKM entry.

**The one-line statement.** Write the bare fields and parameters in terms of renormalised ones; the Ward and Slavnov–Taylor identities leave the counterterm list at two couplings, nine masses, and wave-function/ghost renormalisations, with $\theta_{\mathrm{QCD}}$ untouched.

**Where this sits.** This is the algebraic list of divergences whose identities were stated in [The Regulator and the Subtraction of QCD+QED](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html). The one-loop anomalous dimensions and beta functions follow in [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html).

## Bare and Renormalised Fields

Write the bare fields as
$$
G_{a,0\imath}=Z_G^{1/2}G_{a,\imath},\qquad
A_{0\imath}=Z_A^{1/2}A_{\imath},\qquad
q_{f0}=Z_{q_f}^{1/2}q_f,\qquad
\ell_{\alpha0}=Z_{\ell_\alpha}^{1/2}\ell_\alpha,\qquad
c_{a,0}=Z_c^{1/2}c_{a},\qquad
\bar c_{a,0}=Z_c^{1/2}\bar c_{a}.
$$
The colour and electromagnetic couplings and the nine masses are
$$
g_{s0}=Z_{g_s}g_s,\qquad e_0=Z_e e,\qquad
m_{f0}=Z_{m_f}m_f\ (f=u,d,s,c,b,t),\qquad
m_{\alpha0}=Z_{m_\alpha}m_\alpha\ (2\pi\alpha_u=e,\mu,\tau).
$$
The theta parameter is
$$
\theta_{0,\mathrm{QCD}}=\theta_{\mathrm{QCD}}+\text{nonperturbative definition through }\bar\theta,
$$
with no perturbative factor: in the renormalised perturbative action the coefficient of $G\tilde G$ is not multiplied by a new independent counterterm.

**Why nine mass renormalisations.** Each Dirac species has its own mass parameter and its own mass divergences because the mass is proportional to the identity in colour and flavour, and the fermion self-energy is species-dependent through the mass. There is no common mass; six quark and three lepton masses are nine independent counterterms.

**Why one electric coupling.** The Ward identity $Z_{\psi,1,e}=Z_{2,\psi}$ ties the three fermion–photon vertex renormalisations (quark, up-type and down-type charge factors are all proportional to the same $e$, with charges $Q_\psi$ fixed) to the fermion wave-function renormalisations. The charge renormalisation is carried by $e_0$ and the photon field. The colour coupling is similarly one $g_s$ for the quark–gluon, three-gluon, four-gluon and ghost–gluon vertices by the Slavnov–Taylor identities.

## The Counterterm Lagrangian

The renormalised Lagrangian is $\mathcal L_{\mathrm{ren}}=\mathcal L_{\mathrm{QCD+QED}}+\delta\mathcal L$, with the counterterms
$$
\delta\mathcal L=
-\frac14\delta Z_G\,G_{a,\imath\jmath}G_{a,\imath\jmath}
-\frac14\delta Z_A\,F_{\imath\jmath}F_{\imath\jmath}
+\sum_f\sum_{\imath}\varepsilon_{\imath}\bar q_f\,i\mathbf{g}_{\imath}\delta Z_{q_f}\,D_{\imath} q_f+\cdots
$$
Equivalently, in terms of the standard renormalisation constants,
$$
\delta\mathcal L=
-\frac14(Z_G-1)G_{a,\imath\jmath}G_{a,\imath\jmath}
-\frac14(Z_A-1)F_{\imath\jmath}F_{\imath\jmath}
+\sum_f\bar q_f\left[\big(\delta Z_{2,f}+\delta Z_{1,g}T_{a}+\delta Z_{1,e}Q_f\big)\mathbf D-\delta m_f\right]q_f
+\sum_\alpha\bar\ell_\alpha\left[(\delta Z_{2,2\pi\alpha_u}+\delta Z_{1,e}Q_\alpha)\mathbf D-\delta m_\alpha\right]\ell_\alpha
+\text{ghost and gauge-vertex counterterms}.
$$
The precise linear combinations of $Z_G,Z_A,Z_{g_s},Z_e,Z_{q_f},Z_{2,2\pi\alpha_u}$ are fixed by the renormalisation conditions; the key point is that the independent types are those of the table below.

## The Counterterm Table

| Counterterm | Multiplicity | Identities / constraints |
|---|---:|---|
| Coupling $g_s$ | 1 | all colour vertices share it (Slavnov–Taylor) |
| Coupling $e$ | 1 | all electromagnetic vertices share it (Ward) |
| Quark masses | 6 | one per flavour |
| Charged-lepton masses | 3 | one per species |
| Gluon field $Z_G$ | 1 | colour self-energy transverse |
| Photon field $Z_A$ | 1 | photon self-energy transverse |
| Quark fields $Z_{q_f}$ | 6 | tied to electric vertices by Ward |
| Lepton fields $Z_{\ell_\alpha}$ | 3 | tied to electric vertices by Ward |
| Colour ghosts $Z_c$ | 1 | adjoint; ghost–gluon identity |
| Gauge-fixing parameters | ($\xi,\zeta$) | renormalised but unphysical; independent of physical parameters |
| Theta $\theta_{\mathrm{QCD}}$ | 0 perturbative counterterms | total derivative; physical non-perturbatively |

**Absent counterterms.** No gluon mass counterterm ($\Pi_{ab,\imath\jmath}$ transverse by Slavnov–Taylor); no photon mass counterterm (Ward identity); no mixed photon–gluon kinetic or vertex counterterm (colour trace zero and abelian Ward identity); no scalar mass/quartic/Yukawa counterterms (no scalar); no weak or neutrino counterterms; no CKM counterterms.

**Gauge-fixing and ghost counterterms.** The gauge-fixing parameters $\xi,\zeta$ are renormalised by the field renormalisations; they are not physical parameters. The ghost counterterm is the adjoint ghost wave-function renormalisation, one constant $Z_c$ (and the ghost–gluon vertex tied to it by the Slavnov–Taylor identity). No abelian ghost counterterm couples to anything because the photon ghost decouples.

## Renormalisation Conditions

**$\overline{\mathrm{MS}}$ scheme.** The counterterms cancel only the poles in $\epsilon=(4-D)/2$ plus the standard $\ln4\pi-\gamma_E$ constants. The renormalised couplings and masses depend on the scale $\mu$; the beta functions and anomalous dimensions are mass-independent.

**On-shell scheme.** The photon vacuum polarisation vanishes at $q^2=0$, fixing $\alpha_u=e^2/(\epsilon_0hc_0)=1/861.023$ to its Thomson value; the fermion masses are the pole masses of the nine species; the electron anomalous magnetic moment is then a finite prediction. The colour coupling can be defined in a physical scheme or in $\overline{\mathrm{MS}}$.

**Relation between schemes.** $\overline{\mathrm{MS}}$ and on-shell differ by finite terms computed from the one-loop self-energies; the beta-function coefficients are universal at one loop. Physical cross-sections agree when expressed in the same scheme.

**Theta term.** Because $G\tilde G$ is a total derivative and there is no other dimension-four CP-odd gauge-invariant colour operator, no perturbative counterterm is needed. Non-perturbatively, the invariant parameter is $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$; the theta term's coefficient is the renormalised $\theta_{\mathrm{QCD}}$ in the convention where the quark masses are real and positive. There is no $\theta_{\mathrm{em}}$ counterterm because there is no $\theta_{\mathrm{em}}$ parameter.

## Checks

**Parameter count after renormalisation.** Two couplings, nine masses, one theta angle: twelve, matching the physical parameter count. Field renormalisations and gauge-fixing parameters are not physical parameters.

**Ward identity check.** In the abelian sector, only one vertex renormalisation per species appears and it equals the fermion field renormalisation; the photon mass counterterm is absent.

**Slavnov–Taylor check.** The colour coupling renormalisation is the same in the quark–gluon, three-gluon, four-gluon and ghost–gluon vertices; the gluon mass counterterm is absent.

**Absence checks.** No counterterm contains a scalar, $W$, $Z$, neutrino or CKM entry; no mixed $F G$ operator.

## Summary

The counterterms of QCD+QED renormalise two gauge couplings, nine fermion masses, the gluon, photon, quark, charged-lepton and colour-ghost fields. The abelian Ward identity and the non-abelian Slavnov–Taylor identities tie the vertex renormalisations to the field renormalisations and forbid gauge-boson mass and mixed photon–gluon counterterms. The theta term has no perturbative counterterm; its physical definition is through the theta vacuum and $\bar\theta$. No scalar, weak, neutrino or CKM counterterm exists.

## Extended Review: Derivation, Limits, and Consistency

The counterterm list contains the two gauge couplings, the nine fermion masses, the gauge-field and fermion wave-function renormalisations, and the theta angle. There is no independent mixed gauge counterterm, no scalar counterterm, and no new interaction at dimension four.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_\alpha$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

Writing $\mathcal L_{\mathrm{ren}}=\mathcal L+\delta\mathcal L$, the quadratic gauge terms receive $\delta Z_G$ and $\delta Z_A$ for the colour and photon curvatures; the fermion kinetic terms receive $\delta Z_{q_f}$ and $\delta Z_{\ell_\alpha}$; the mass terms receive $\delta m_f$ and $\delta m_\alpha$; and the couplings receive $\delta g_s$ and $\delta e$. The theta term can be shifted by the anomaly-induced phase of the fermion measure, so its renormalisation is tied to the chiral rotation and is not an independent perturbative divergence. The three-gluon and four-gluon vertices are not given independent counterterms because the Slavnov–Taylor identity ties them to the gluon field and coupling renormalisation; likewise the quark–gluon vertex is tied to $\delta Z_g$ and the quark wave function. The quark–photon and lepton–photon vertices are tied to $\delta e$ and the fermion wave functions by the Ward identity. The absence of a photon self-energy counterterm beyond $\delta Z_A$ follows from transversality; the absence of a mass counterterm for the gauge fields follows from gauge invariance; the absence of a four-fermion counterterm follows from dimension counting. The number of independent counterterms therefore matches the twelve parameters plus the field normalisations, which is the operational definition of renormalisability for this category.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The ultraviolet and infrared limits provide two sharp consistency tests. In the ultraviolet, the one-loop coefficients make the colour coupling decrease and the electric coupling increase; the theory is asymptotically free in the colour sector and has a Landau pole in the abelian sector at exponentially high scales within the one-loop approximation. In the infrared, quarks and gluons confine and coloured degrees of freedom are absent from the physical spectrum, while the photon remains massless and the charged leptons and hadrons appear as gauge-singlet asymptotic states. The quantum article must state that confinement is a property of the spectrum and vacuum, not a term added to the density or a modification of the propagator by hand.

A second limit is heavy-fermion decoupling. When one fermion mass is much larger than the external momentum, its loop is expanded in inverse powers of the mass and matched onto local operators. Leading dimension-four terms renormalise the gauge couplings and the gauge kinetic terms; higher-dimension operators are suppressed by $1/m^2$ and above. Matching is perturbative because the heavy fermion is weakly coupled at its own mass scale, except in the colour sector near $\Lambda_{\mathrm{QCD}}$ where confinement requires a hadronic effective theory rather than a quark-gluon loop expansion.

The third check is the anomaly. Vector gauge anomalies cancel pairwise because every retained Dirac species is vector-like: left and right transform in the same representation with the same charge. The axial anomaly does not cancel; its colour coefficient counts the quark flavours and its electromagnetic coefficient sums $N_cQ_f^2$ over quarks and $Q_\alpha^{2}$ over charged leptons. The anomaly is a one-loop triangle effect and is exact, not a scheme-dependent truncation. Its presence does not spoil renormalisability or gauge invariance because the anomalous current is the axial current, not a gauged current; the gauged vector currents remain conserved.

### Worked Checks and Exercises

1. **Counting check.** The independent counterterms are two couplings, nine masses, two gauge wave functions, nine fermion wave functions, and the anomaly-tied theta phase. Vertex and three-/four-gluon counterterms are not independent. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Delete the photon: the counterterms reduce to $g_s$, six quark masses, gluon and quark wave functions, and theta. Delete the gluon: they reduce to $e$, nine masses, photon and fermion wave functions. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The list is dictated by [The Regulator and Subtraction](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html) and yields the beta functions of [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html). The theta renormalisation is discussed in [The Angle the Classical Limit Cannot See](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Counterterms of QCD: The Colour Counterterms](../articles_physics/the-regulator-and-the-subtraction-of-qcd-the-lattice-the-slavnov-taylor-identity-and-the-gribov-question.html) — the colour-sector counterterms.
- [The Counterterms of Electrodynamics](../articles_physics/the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html) — the QED counterterms.
- [The Regulator and the Subtraction of QCD+QED](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html) — the identities enforcing this list.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the beta functions from these counterterms.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the theta term's status.
