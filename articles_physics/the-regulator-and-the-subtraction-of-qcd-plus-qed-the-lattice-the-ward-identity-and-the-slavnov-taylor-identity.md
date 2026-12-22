# __The Regulator and the Subtraction of QCD+QED: The Lattice, the Ward Identity and the Slavnov–Taylor Identity__

----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** To define QCD+QED beyond the classical level one needs a regulator that preserves the two gauge symmetries and the vector-like structure of the fermions, and a subtraction scheme that respects the Ward identity of the electromagnetic factor and the Slavnov–Taylor identities of the colour factor. The lattice supplies a non-perturbative gauge-invariant regulator; dimensional regularisation supplies a perturbative one. The identities protect the two couplings, the nine masses and the absence of a photon mass or a mixed counterterm.

**The one-line statement.** Regulate both factors gauge-invariantly; impose the abelian Ward identity and the non-abelian Slavnov–Taylor identity; the counterterms are then those of [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html).

**Where this sits.** This is the formal bridge between the tree amplitudes and the renormalised theory. It combines the QCD regulator article with the QED Ward-identity article; the next article lists the counterterms, and [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) computes the beta functions with them.

## Why a Gauge-Invariant Regulator

A momentum cutoff $\Lambda$ on loop integrals breaks gauge invariance: it does not preserve the relation between the fermion self-energy and the vertex, and it generates spurious gauge-boson masses and non-transverse self-energies. Since the photon must stay massless and the gluon must stay massless and transversely dressed, the regulator must respect $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$. Two standard choices:

**Dimensional regularisation.** Continue the loop integrals to $D=4-2\epsilon$, keeping the external momenta and polarisations in four dimensions. It preserves both gauge symmetries and the abelian Ward identity. The subtlety is the treatment of $\mathsf{V}_{\mathrm{vol}}$ and of the antisymmetric tensor $\varepsilon_{\imath\jmath\rho\sigma}$ in the axial anomaly and the theta term; the anomaly is reproduced by the standard prescription, and $\theta_{\mathrm{QCD}}$ is kept as an external parameter. Dimensional regularisation does not regulate the theta term's topological sectors, which are non-perturbative; it is used for perturbation theory around a fixed sector.

**The lattice.** Put the theory on a four-dimensional Euclidean lattice with spacing $a$. The gluon link variables are $\mathrm{SU}(3)$ matrices $U_{\imath}(x)\in\mathrm{SU}(3)$, the photon link variables are phases $e^{ieaQ A_{\imath}(x)}\in\mathrm{U}(1)$, and the fermions live on sites with colour and Dirac indices. The Wilson plaquette action for the colour links and the lattice Maxwell kinetic term for the photon preserve both gauge symmetries exactly; the Haar and $\mathrm{U}(1)$ measures are compact. The lattice regulates both sectors non-perturbatively, including instantons and theta sectors.

**Lattice fermions.** A naive lattice Dirac operator has doublers (Nielsen–Ninomiya no-go theorem forbids a strictly local, chiral, doubler-free lattice fermion). Since the retained fermions are vector-like, a Wilson mass term is allowed, and it removes the doublers at the cost of explicit chiral-symmetry breaking. Staggered fermions or domain-wall/overlap formulations are used when chiral symmetry and the axial anomaly are the target. Because there are no ideal chiral gauge couplings in this category — the fermions are vector-like and the gauge group is vector-like — the no-go obstruction is milder than in a chiral gauge theory.

**What is not regulated.** There is no scalar, weak boson or neutrino channel; the regulator therefore has no scalar or weak link variables and no chiral weak doublet.

## The Abelian Ward Identity

For a fermion species $\psi$ with charge $Q_\psi$, the electromagnetic vertex $\Gamma_{\psi,\imath}(p',p)$ and the full propagator $S_\psi(p)$ satisfy the Ward–Takahashi identity
$$
k_{\imath}\Gamma_{\psi,\imath}(p+k,p)
=eQ_\psi\left[S_\psi^{-1}(p+k)-S_\psi^{-1}(p)\right],
\qquad k=p'-p.
$$
This identity follows from the $\mathrm{U}(1)_{\mathrm{em}}$ gauge invariance of the fermion–photon coupling and holds in any gauge-invariant regulator.

**Consequences.**
- The photon self-energy $\Pi_{\imath\jmath}(k)$ is transverse: $k_{\imath}\Pi_{\imath\jmath}(k)=0$. Hence no photon mass term is generated; a mass term would require a longitudinal pole.
- The electric vertex renormalisation is tied to the fermion field renormalisation: $Z_{\psi,1,e}=Z_{2,\psi}$ (with the charge renormalisation carried by the photon field and coupling). There is one electric coupling $e$, not one independent coupling per species.
- The electron anomalous magnetic moment is finite after the standard charge and mass renormalisation; the Ward identity fixes the vertex at zero momentum transfer.
- The mixed quark–photon–gluon amplitude satisfies the abelian Ward identity for the photon leg; the colour trace $\mathrm{Tr}(T_{a})=0$ and the transverse projection kill the would-be mixed two-gluon–photon counterterm.

**Anomalous axial Ward identity.** The axial current is not conserved:
$$
\partial_{\imath} j_{5,\imath}=\frac{g_s^2N_f}{16\pi^2}G\tilde G+\alpha_u/2\sum_\psi N_cQ_\psi^2 F\tilde F.
$$
This is the anomalous Ward identity; it is not a gauge anomaly because the gauge currents are vector and conserved. It is the quantum statement behind the theta term and the $\pi_{0}\to\gamma\gamma$ amplitude in the effective theory.

## The Non-Abelian Slavnov–Taylor Identity

In the colour sector, gauge fixing and ghosts replace the simple Ward identity by the Slavnov–Taylor identity. For the quark–gluon vertex,
$$
k_{\imath}\Gamma_{q\bar q g,a,\imath}(p+k,p)
=g_sT_{a}\left[S^{-1}(p+k)-S^{-1}(p)\right]+\text{ghost dressing term},
$$
where the extra term involves the ghost–quark–antiquark kernel and vanishes in Feynman gauge (or Landau gauge for the longitudinal part). In general the vertex renormalisation is related to the ghost and quark field renormalisations and not simply to $Z_2$.

**Ghost and gauge-field identities.** The ghost–gluon vertex satisfies its own Slavnov–Taylor identity, and the gluon self-energy satisfies $k_{\imath}\Pi_{ab,\imath\jmath}(k)=0$ up to gauge-fixing terms. In covariant gauge the longitudinal part is fixed by the gauge parameter $\xi$ and not renormalised independently. The three-gluon and four-gluon vertices obey the corresponding identities, which enforce the equality of the renormalised colour coupling in all vertices.

**What the identities protect.** They protect:
- the absence of a gluon mass and of a photon mass;
- the absence of mixed photon–gluon counterterms;
- the single renormalisation of $g_s$ and of $e$;
- the equality of the renormalised couplings in all ghost, gluon and fermion vertices;
- the vector-current conservation $\partial_{\jmath} J_{\mathrm{em},\jmath}=0$ and $D_{\jmath} J_{a,\jmath}=0$.

**BRST form.** Both gauge symmetries can be combined into a BRST transformation with two independent anticommuting parameters (one for the colour factor, one for the abelian factor). The ghosts $c_{a}$ for $\mathrm{SU}(3)_c$ and the abelian ghost $c_{\mathrm{em}}$ decouple from physical observables. The Slavnov–Taylor identity is the BRST master equation.

## Subtraction Scheme

After regulation, the divergences are removed by the counterterms of the next article. A convenient choice is $\overline{\mathrm{MS}}$ for the colour and electromagnetic couplings and masses; the wave-function renormalisations follow from the two-point functions. The scheme must preserve the Ward and Slavnov–Taylor identities; mass-independent schemes do so automatically when the identities hold in $D$ dimensions.

**Renormalisation conditions.** On shell or $\overline{\mathrm{MS}}$ conditions fix:
- $g_s(\mu)$ and $e(\mu)$ at the scale $\mu$;
- the nine masses $m_f(\mu),m_\alpha(\mu)$;
- the fields $G_{a},A,q_f,\ell_\alpha$ and ghosts;
- $\theta_{\mathrm{QCD}}$ is not renormalised perturbatively: the perturbative counterterm for $G\tilde G$ vanishes because it is a total derivative and there is no other dimension-four CP-odd gauge-invariant operator in the colour sector to mix with. Its physical definition is in terms of the θ vacuum and the invariant $\bar\theta$, including the quark mass phase.

**Landau gauge and the photon.** In Landau gauge ($\xi=\zeta=0$) the gluon and photon propagators are transverse; the Ward and Slavnov–Taylor identities simplify, and the photon self-energy is manifestly transverse. This is the standard gauge for the one-loop beta functions.

## Checks

**Abelian Ward identity.** $k_{\imath}\Gamma_{\imath}=eQ[S^{-1}(p+k)-S^{-1}(p)]$; in the free limit $\Gamma_{\imath}=\mathbf{g}_{\imath} eQ$, $S^{-1}(p)=\not\!p-m$, the identity reduces to $\not\!k=\not\!k$.

**Transversality.** $k_{\imath}\Pi_{\imath\jmath}=0$ after the Ward identity; the photon remains massless.

**Colour transversality.** $k_{\imath}\Pi_{ab,\imath\jmath}=0$ modulo gauge-fixing; the gluon remains massless.

**Trace checks.** $\mathrm{Tr}(T_{a})=0$; the mixed photon–gluon counterterm vanishes.

**Anomaly check.** The coefficient of $G\tilde G$ in $\partial_{\imath} j_{5,\imath}$ matches the coefficient of the theta term: $N_fg_s^2/(16\pi^2)$ versus $\theta_{\mathrm{QCD}}g_s^2/(32\pi^2)$ with the generator normalisation.

**Lattice check.** The Wilson plaquette action has the correct continuum limit $-\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}$; the photon lattice action has the correct continuum limit $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$; both preserve their respective gauge symmetries exactly at finite $a$.

## Summary

A gauge-invariant regulator for QCD+QED is dimensional regularisation for perturbation theory and the lattice with compact $\mathrm{SU}(3)$ and $\mathrm{U}(1)$ links for non-perturbative work. The abelian Ward identity enforces photon transversality and ties the electric vertex to the fermion field renormalisation; the non-abelian Slavnov–Taylor identities enforce gluon transversality and the single colour coupling. The anomalous axial Ward identity carries the coefficient matching the theta term. No scalar, weak or neutrino regulator field is present. Subtraction is performed with counterterms that respect these identities, with $\theta_{\mathrm{QCD}}$ unrenormalised perturbatively.

## Extended Review: Derivation, Limits, and Consistency

The article describes the regulator and subtraction scheme: a lattice or dimensional regulator cuts off the ultraviolet, additive counterterms cancel subdivergences, and the Ward and Slavnov–Taylor identities constrain the renormalisation of the abelian and non-abelian sectors. The identities are the quantum checks that keep the two couplings and the nine masses consistent.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_\alpha$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{Tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

A lattice regulator preserves gauge invariance and the compact topology of the colour group, at the cost of breaking Lorentz invariance explicitly; a dimensional regulator preserves Lorentz invariance and the Ward identities for the abelian sector, and the non-abelian Slavnov–Taylor identities require a consistent treatment of the Levi-Civita tensor and the gamma-five sector, though the vector current and the beta functions do not depend on that choice. In either scheme the divergences are local polynomials in momenta and masses. Subtractions are performed order by order in the loop expansion and in the couplings; minimal subtraction absorbs only the pole terms, while on-shell subtraction fixes the electric charge and the lepton masses at the physical point. The Ward identity $k_{\imath}\Gamma_{\imath}=0$ for the photon–fermion vertex guarantees that the electric charge is not renormalised in the on-shell scheme and that the photon self-energy's longitudinal part cancels. The Slavnov–Taylor identities relate the gluon self-energy, the ghost self-energy, the three-gluon vertex, and the quark–gluon vertex; they imply that $Z_g$ is fixed by the ghost–gluon vertex and that the colour coupling inherits the same renormalisation in every vertex. Mixed amplitudes with both gauge fields obey the product of the two identities. The regulator must therefore preserve enough symmetry to keep the algebraic identities, or the identities must be restored by finite counterterms before physical predictions are extracted.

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

1. **Counting check.** The Ward identity protects the abelian vertex and electric-charge universality; the Slavnov–Taylor identity relates the gluon, ghost, and quark–gluon renormalisations. The regulator must preserve or restore these identities. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** In the QED limit $g_s=0$, only the Ward identity remains and the photon self-energy is transverse. In the QCD limit $e=0$, only the Slavnov–Taylor identities remain and the gluon–ghost relation fixes the colour beta function. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The identities constrain the counterterms of [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html) and the one-loop coefficients of [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html). The gauge-fixing and ghost sector is in [The Promotion](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Regulator and the Subtraction of QCD](../articles_physics/the-regulator-and-the-subtraction-of-qcd-the-lattice-the-slavnov-taylor-identity-and-the-gribov-question.html) — the colour sector's identities.
- [The Ward Identity of Electrodynamics](../articles_physics/the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html) — the abelian identity.
- [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html) — the divergences removed.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the beta functions computed in the regulated theory.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the anomaly treated in full.