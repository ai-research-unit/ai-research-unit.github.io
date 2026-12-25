# __The Gauge Identity, the Anomaly and the Axioms of QCD+QED__

----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** QCD+QED is defined by five axioms — Lorentz invariance, locality, unitarity, gauge invariance under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, and the field content of nine gauge bosons and nine vector-like charged fermions — together with the gauge identities that follow. Because the fermions are vector-like, the gauge anomalies cancel pairwise and both gauge currents are conserved. The axial anomaly remains: the singlet axial current is not conserved, with coefficients fixed by the same $g_s^2$ and $e^2$ as the theta term and the Wess–Zumino–Witten term. There is no scalar, weak boson, neutrino or CKM sector in the axioms or their consequences.

**The one-line statement.** Vector-like content cancels gauge anomalies; the axial anomaly survives with the colour and electromagnetic coefficients; the theta angle is the single physical CP-odd parameter and the $\mathrm{U}(1)$ topological angle is absent.

**Where this sits.** This synthesises the gauge identity and anomaly material of [The Regulator and the Subtraction of QCD+QED](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html) and [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html). It is the combined version of the Standard Model gauge/anomaly article restricted to the retained content.

## The Axioms

The theory is specified by:

1. **Spacetime and locality.** A four-dimensional Minkowski spacetime, local fields, and a local Lagrangian density $\mathcal L$ of dimension four (plus effective higher-dimension operators in the low-energy description).
2. **Gauge symmetry.** $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ with nine gauge fields: the gluon octet $G_{a,\imath}$ ($a=1,\dots,8$) and the photon $A_{\imath}$.
3. **Field content.** Nine charged Dirac fermion species in representations of the gauge group: six quark flavours $q_f$ in the colour triplet $(\mathbf3, Q_f)$ with $Q_u=Q_c=Q_t=+\tfrac23$ and $Q_d=Q_s=Q_b=-\tfrac13$; three charged leptons $\ell_\alpha$ in the colour singlet $(\mathbf1, -1)$. The fermions are vector-like: the same representation for left and right chiralities.
4. **Renormalisability and gauge-invariant dimension-four interactions.** The allowed terms are the two gauge kinetic terms, the two gauge self-interaction structures (colour triple and quartic vertices; none for the photon), the fermion kinetic and Dirac mass terms, and the theta term.
5. **Unitarity and positivity.** A positive-definite Hilbert space with an $S$-matrix whose probabilities sum to one; the gauge-fixing and ghost construction implements this in perturbation theory.

**Parameter count.** $g_s$, $e$, six quark masses, three charged-lepton masses, $\theta_{\mathrm{QCD}}$: twelve. The axioms admit no other dimensionless or dimensionful parameter at dimension four.

## The Gauge Identities

**BRST symmetry.** Gauge fixing introduces the colour ghosts $c_{a},\bar c_{a}$ for $\mathrm{SU}(3)_c$; the abelian factor requires an abelian ghost $c_{\mathrm{em}}$ that decouples from all physical amplitudes. The combined BRST transformation with two anticommuting parameters is nilpotent, and its master equation is the Slavnov–Taylor identity:
$$
\mathcal S(\Gamma)=0,
$$
where $\Gamma$ is the effective action. The physical Hilbert space is the cohomology of the BRST operator at ghost number zero.

**Current conservation.** The two gauge currents are conserved:
$$
D_{\imath} J_{a,\imath}=0,\qquad \partial_{\imath} J_{\mathrm{em},\imath}=0,
$$
at the quantum level, with the covariant derivative $D_{\imath}$ in the adjoint for the colour current. The electric current is
$$
J_{\mathrm{em},\imath}=\sum_f Q_f\,\bar q_f\mathbf{g}_{\imath} q_f+\sum_\alpha Q_\alpha\,\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha,
\qquad Q_\alpha=-1.
$$
The colour current is
$$
J_{a,\imath}=\sum_f \bar q_f\mathbf{g}_{\imath} T_{a} q_f+\text{(ghost/gluon pieces in the gauge-fixed effective action)}.
$$
The gauge currents are the Noether currents of the two gauge symmetries and are exactly conserved; this is the statement that there is no gauge anomaly.

**Ward and Slavnov–Taylor identities.** The abelian Ward identity fixes the longitudinal photon vertex and the transversality of the photon self-energy; the Slavnov–Taylor identities do the same for the gluon with ghost terms. They are the quantum expressions of the two gauge identities and are the reason the counterterm list is the short list of [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html).

## Gauge Anomalies Cancel

A gauge anomaly would appear if the fermion content gave a nonzero coefficient to the triangular anomaly of a gauge current. The anomaly coefficient for three gauge bosons with generators $T_{A},T_{B},T_{C}$ is proportional to
$$
\mathcal A_{ABC}\propto\mathrm{tr}\big(\{T_{A},T_{B}\}T_{C}\big)_{\mathrm{left}}
-\mathrm{tr}\big(\{T_{A},T_{B}\}T_{C}\big)_{\mathrm{right}}
$$
(weighted by charges in the abelian case). Because the retained fermions are vector-like — the left and right chiralities transform in the same representation with the same charge — the left and right contributions are identical and cancel pairwise.

**Explicitly.**
- Colour–colour–colour: the quark representation is a real (vector-like) triplet; the $\mathrm{SU}(3)$ anomaly coefficient for a Dirac triplet vanishes (the symmetric trace of three triplet generators is zero since the triplet is real up to equivalence). The colour gauge anomaly is absent.
- Colour–colour–photon: the coefficient involves $\mathrm{tr}_{\mathbf3}(\{T_{a},T_{b}\}Q_f)\propto\mathrm{tr}(T_{a}T_{b})\sum_f Q_f$; the colour trace is $\tfrac12\delta_{ab}$ and the charge sum over all six quarks is $\sum_fQ_f=3\cdot\tfrac23+3\cdot(-\tfrac13)=1$. This is the coefficient of the would-be mixed colour–colour–electromagnetic anomaly if the content were chiral; for vector-like content left and right are identical, so the left-minus-right difference cancels for every flavour separately.
- Photon–photon–photon: the charge sum $\sum_\psi N_cQ_\psi^3$ with left minus right; vector-like again cancels.
- Gravitational and mixed anomalies: same cancellation for each Dirac species.

The gauge group is non-chiral and the content is vector-like, so the category is gauge-anomaly-free by construction. No Green–Schwarz mechanism, no extra fermion, no scalar is needed.

## The Axial Anomaly Remains

The axial current of a Dirac fermion species,
$$
j_{5,\imath}=\bar\psi\mathbf{g}_{\imath}\mathsf{V}_{\mathrm{vol}}\psi,
$$
is not conserved even with vector-like content. In QCD+QED the flavour-singlet axial current anomaly is
$$
\partial_{\imath} j_{5,\imath}
=\frac{g_s^2N_f}{16\pi^2}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
+\alpha_u/2\sum_\psi N_cQ_\psi^2\,F_{\imath\jmath}\tilde F_{\imath\jmath}
+\text{mass terms},
$$
with $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$ and similarly for $F$, and $N_f$ the number of quark flavours contributing through the colour term. For the flavour-singlet current with six flavours the colour coefficient is $N_f=6$; the electromagnetic coefficient uses the charge sum $\sum_\psi N_cQ_\psi^2=8$.

**The coefficients.** Both coefficients are one-loop exact (Adler–Bardeen): they are fixed by the anomaly and receive no higher-order corrections. The colour term's coefficient matches the theta term weight $g_s^2\theta_{\mathrm{QCD}}/(32\pi^2)$ up to the conventional factor of $N_f$; the electromagnetic term's coefficient matches the Wess–Zumino–Witten term that gives $\pi_{0}\to\gamma\gamma$ the factor $N_c=3$.

**The theta term and $\theta_{\mathrm{em}}$.** The theta term is the total derivative
$$
\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
=\partial_{\imath} K_{\imath},
$$
but non-perturbative $\mathrm{SU}(3)$ instantons give it physical meaning through the theta vacuum; it is the single CP-odd parameter of the category. The electromagnetic term $F\tilde F$ is also a total derivative, but the $\mathrm{U}(1)_{\mathrm{em}}$ group has no instanton sectors, so there is no independent $\theta_{\mathrm{em}}$ parameter; the only physical CP-odd angle is $\theta_{\mathrm{QCD}}$, and the invariant combination with the quark mass phase is $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$. The axial rotation shifts $\theta_{\mathrm{QCD}}$ and the quark mass phases together, leaving $\bar\theta$ invariant.

**Anomaly matching.** In the effective chiral theory below $\Lambda_{\mathrm{QCD}}$, the same anomaly is reproduced by the Wess–Zumino–Witten term; the coefficient $N_c=3$ is fixed by the underlying colour and is not a new parameter. The axial anomaly is thus the bridge between the ultraviolet QCD+QED description and the low-energy $\pi_{0}\gamma\gamma$ vertex, and the physics behind the theta vacuum.

**Why no anomaly cancels it.** The axial anomaly is not a gauge anomaly; it does not spoil unitarity or gauge invariance because the gauge currents (vector) are conserved. It is a genuine quantum breaking of a global symmetry, and the corresponding Goldstone boson (the $\eta'$) is heavy because the anomaly removes the would-be symmetry.

## Summary of Axioms and Consequences

| Axiom / identity | Content | Consequence |
|---|---|---|
| Gauge symmetry | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ | 8 gluons + photon; two couplings |
| Field content | 6 quarks (colour), 3 charged leptons (singlets), vector-like | nine charged fermion species; no gauge anomaly |
| Dimension-four terms | two curvatures, Dirac terms, theta, gauge self-interactions | twelve parameters; no scalar, no weak terms |
| Gauge identities | BRST, Ward, Slavnov–Taylor | transverse photon/gluon, short counterterm list |
| Current conservation | $D_{\imath} J_{a,\imath}=0$, $\partial_{\imath} J_{\mathrm{em},\imath}=0$ | exact gauge currents |
| Axial anomaly | $\partial_{\imath} j_{5,\imath}\propto g_s^2N_fG\tilde G+e^2\sum N_cQ^2F\tilde F$ | anomaly matching; $\pi_{0}\gamma\gamma$; theta physics |
| Theta term | total derivative + instantons | one CP-odd parameter $\theta_{\mathrm{QCD}}$; no $\theta_{\mathrm{em}}$ |

## Checks

**Vector-like cancellation.** For every Dirac species left and right have the same representation, so the difference in the anomaly coefficient is identically zero; hence no gauge anomaly. The colour triplet is real (pseudoreal) and contributes no $\mathrm{SU}(3)^3$ anomaly.

**Anomaly coefficients.** $\sum_\psi N_cQ_\psi^2=8$ (six quarks give $5$, three leptons give $3$). $\sum_fQ_f=1$ over the six quarks; $\sum_\psi N_cQ_\psi^3=3(3\cdot8/27+3\cdot(-1/27))+3(-1)=3(7/9)-3=-2/3$ (a number relevant to three-photon amplitudes, not to the one-loop beta function).

**Current conservation.** $\partial_{\imath} J_{\mathrm{em},\imath}=0$ at the quantum level because the abelian Ward identity holds; $D_{\imath} J_{a,\imath}=0$ by the Slavnov–Taylor identity. The axial current is not conserved.

**Absence checks.** No gauge anomaly requiring new fields; no scalar; no weak current; no neutrino; no CKM matrix. The only CP-odd parameter is $\theta_{\mathrm{QCD}}$; $\theta_{\mathrm{em}}$ is absent.

## Summary

The axioms of QCD+QED are Lorentz invariance, locality, unitarity, gauge invariance under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, and the vector-like content of nine gauge bosons and nine charged Dirac fermions with the dimension-four interactions. Because the fermions are vector-like, all gauge anomalies cancel pairwise and both gauge currents are conserved, as expressed in the Ward and Slavnov–Taylor identities. The axial anomaly remains: the singlet axial current divergence carries the colour term with $N_f$ and the electromagnetic term with $\sum_\psi N_cQ_\psi^2=8$, matching the theta term and the Wess–Zumino–Witten coefficient $N_c=3$. The theta term is the single physical CP-odd parameter; there is no $\theta_{\mathrm{em}}$.

## Extended Review: Derivation, Limits, and Consistency

The article states the axioms that define QCD+QED as a gauge theory and derives the anomaly structure. Vector gauge invariance, locality, Lorentz invariance, unitarity, and renormalisability hold; the vector anomalies cancel; the axial anomaly remains with colour and electromagnetic contributions.

This article positions QCD+QED among its neighbouring theories rather than deriving a new term. The comparison is made at the level of field content, gauge group, parameter count, symmetries, and anomaly structure. The full category has gauge group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, eight gluons and one photon, nine charged Dirac species, and twelve parameters. Deleting the colour sector gives the QED case with one photon and the same charged fermions; deleting the electromagnetic sector gives QCD with the octet and six quarks; deleting both interactions leaves the free layer. Restoring the weak and scalar content gives the Standard Model, the parent, which is not modified by this comparison.

The map between theories is most clearly written as a table of inclusions and limits. Each row records gauge fields, fermion species, continuous parameters, and surviving quantum numbers. A limit that sends a coupling to zero removes interactions but may leave discrete labels such as colour multiplicity or electric charge; a deletion that removes a field also removes its kinetic term, ghosts, and topological angle. The distinction between a coupling limit and a field deletion matters for the anomaly and the parameter count, and the article keeps the two operations separate.

Structural comparisons explain which features are shared and which are inherited from the parent. The non-abelian curvature, asymptotic freedom of the colour coupling, the theta vacuum, confinement, and the colour axial anomaly belong to the colour factor. The abelian curvature, screening, the photon gas, positronium, and the electromagnetic axial anomaly belong to the electromagnetic factor. The quark carries both colour and electric charge, so it couples the two sectors in its covariant derivative and loop contributions; the charged lepton carries only electric charge. The absence of mixed gauge self-coupling follows from the product structure of the group and the tracelessness of the colour generators.

The comparison must also respect the global and information-theoretic structure. Colour is confined in the infrared, so physical states are colour singlets and partonic colour information is lost in hadronisation; electric charge is a superselection quantum number and remains visible through the long-range photon field. The theta angle is a parameter of the colour topological sector; the abelian theory has no corresponding physical angle. Because the retained fermions are vector-like, discrete symmetries are simpler than in the parent with chiral weak couplings, and there is no flavour-mixing matrix. These statements are consequences of the field list, not additional assumptions.

Comparisons among theories are most reliable when they are made term by term rather than by analogy. The QCD+QED density has five blocks: two curvature squares, two covariant Dirac terms, and the theta term. Every neighbouring theory is obtained by deleting a subset of these blocks and their associated fields and parameters. The Standard Model adds the weak and scalar blocks; the QED case deletes the colour curvature and theta; pure QCD deletes the photon curvature and the lepton Dirac term; the free layer deletes the interaction terms by setting both couplings to zero and dropping theta. A table of blocks makes clear which features are inherited and which are genuinely new.

Structural comparisons must also account for the global form of the gauge group and for the matter representations. The colour group acts only on quarks; the electromagnetic group acts on quarks and charged leptons with different charges; the two groups commute, so the gauge group is a direct product. The quark representation is the tensor product of a colour triplet and a one-dimensional electric-charge representation, while the lepton is a colour singlet. This product structure is why the colour and electric currents can both be constructed from the same quark field and why the mixed gauge self-couplings are absent. It also explains why the anomaly cancellation is flavour-by-flavour for the vector currents and why the axial anomaly has separate colour and electromagnetic pieces.

The axioms are the standard ones of a four-dimensional local gauge theory: the fields transform under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, the action is local and Lorentz invariant, the S-matrix is unitary, and the theory is renormalisable with the twelve parameters and field normalisations. The gauge identities follow from the Slavnov–Taylor and Ward identities; they imply that unphysical polarisations decouple and that the gauge parameters drop out of physical amplitudes. The global symmetries include the vector baryon-number-like quark number (one per flavour in the absence of mixing) and the vector electric charge; the axial transformations are anomalous. For a Dirac species the vector current $\bar\psi\mathbf{g}_{\imath}\psi$ is conserved by the gauge-invariant measure, while the axial current $\bar\psi\mathbf{g}_{\imath}\mathsf{V}_{\mathrm{vol}}\psi$ has a divergence containing $g_s^2G\tilde G\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}G_{a,\imath\jmath}G_{a,\rho\sigma}/(16\pi^2)$ and $e^2Q_f^2F\tilde F/(16\pi^2)$, with the sums over species. The coefficients are fixed by the triangle diagram and are not renormalised beyond one loop. The anomaly is consistent with the Ward identities because it is the divergence of a global current, not of a gauged current; the gauged vector currents remain conserved. The theta angle is the coupling of the colour topological density, and its periodicity follows from the quantisation of the instanton number. The axioms therefore fix the field content, the allowed terms, and the anomaly, without introducing a scalar, weak boson, neutrino, or mixing matrix.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The first comparison check is parameter arithmetic. From the Standard Model's nineteen parameters, deleting weak couplings and mixing, the scalar mass and quartic, and treating the nine fermion masses as Dirac parameters leaves twelve: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$. From those twelve, deleting the photon coupling and three charged-lepton masses leaves eight for pure QCD; deleting the colour coupling, theta, and six quark masses leaves ten for the nine-species QED case; deleting both couplings and theta leaves nine masses for the free layer. Every difference must correspond to a deleted term or parameter.

The second comparison check is symmetry and limit structure. Sending weak couplings to zero while retaining the scalar would not give QCD+QED, because the retained scalar would still be present and its loops would contribute; the correct relation is deletion of the weak and scalar fields, not a singular limit leaving them in the spectrum. Similarly, sending $g_s\to0$ while retaining coloured quarks as gauge-singlets is a different bookkeeping from deleting the colour gauge field; the article states which convention is used for $N_c$ in each limit.

The third comparison check is the anomaly and symmetry inventory. The Standard Model's gauge anomalies cancel only with the full chiral content including leptons and quarks and the scalar sector's quantum numbers; QCD+QED is vector-like, so its vector anomalies cancel species by species and its axial anomaly survives. QCD alone has the colour axial anomaly and no electromagnetic one; QED alone has the electromagnetic axial anomaly and no colour one; the free layer has no gauge axial anomaly. This inventory is a precise fingerprint of the field content and an independent check on the inclusion map.

### Worked Checks and Exercises

1. **Counting check.** The vector gauge currents are conserved and the vector anomalies cancel; the axial currents have triangle anomalies proportional to the colour and electromagnetic topological densities. The gauge identities hold in both sectors. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: the colour term in the anomaly disappears and only the electromagnetic axial anomaly remains. Set $e=0$: the electromagnetic term disappears and only the colour axial anomaly remains. Set both to zero: no gauge axial anomaly remains. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The axioms underpin [The Symmetry Group](the-symmetry-group-su-3-c-x-u-1-em-of-qcd-plus-qed-two-factors-two-couplings-and-one-charge-matrix.html), [The Regulator and Subtraction](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html), and [The Angle the Classical Limit Cannot See](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Gauge Identity, the Anomaly and the Axioms of the Standard Model](../articles_physics/anomalies-and-anomaly-cancellation.html) — the full Standard Model version.
- [The Gauge Identity, the Anomaly and the Axioms of QCD](../articles_physics/the-gauge-identity-the-anomaly-and-the-axioms-of-qcd.html) — the colour-sector anomalies.
- [The Regulator and the Subtraction of QCD+QED](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html) — the Ward and Slavnov–Taylor identities.
- [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html) — the Wess–Zumino–Witten term and anomaly matching.
- [The Angle the Classical Limit Cannot See in QCD+QED](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html) — why the theta term is a total derivative until the loop.
