# __Branches Not Taken in QCD+QED: A Scalar Sector, Weak Currents and the CKM Matrix__

----> <a href="../articles_physics_simplified/branches-not-taken-in-qcd-plus-qed-a-scalar-sector-weak-currents-and-the-ckm-matrix_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Three branches of the Standard Model are deliberately not taken in QCD+QED: a scalar sector, weak currents, and the CKM mixing matrix. Each is absent for a structural reason within the category: without a scalar doublet there is no symmetry breaking or Yukawa coupling; without the $\mathrm{SU}(2)_L$ weak factor there are no $W/Z$ currents; without a weak charged current the CKM matrix is removable by flavour rotations and has no physical phase. The three absences are connected: restoring the weak sector requires the scalar to give $W/Z$ masses, and the chiral weak content brings the CKM matrix with it.

**The one-line statement.** No scalar, no weak currents, no CKM: the retained content is vector-like, has no electroweak symmetry breaking, and has no flavour-changing charged current to make a mixing matrix physical.

**Where this sits.** This follows [The Neighbouring Objects of QCD+QED](the-neighbouring-objects-of-qcd-plus-qed-pure-qcd-pure-quantum-electrodynamics-and-the-standard-model.html) and precedes [Deformations of QCD+QED](deformations-of-qcd-plus-qed-adding-a-scalar-adding-a-weak-boson-and-the-return-to-the-standard-model.html), which shows what adding each branch back would do.

## Branch 1: A Scalar Sector

**What a scalar sector would add.** In the Standard Model the scalar sector consists of a complex $\mathrm{SU}(2)_L$ doublet $H$ with hypercharge $+\tfrac12$:
$$
\mathcal L_H=(D_{\imath} H)^\dagger(D_{\imath} H)+\mu^2H^\dagger H-\lambda(H^\dagger H)^2
-\sum_{\psi}Y_\psi\,\bar\psi_L H\psi_R+\text{h.c.}
$$
It gives masses to $W,Z$ and to the fermions after $H$ acquires a vacuum expectation value, and it leaves one physical Higgs boson $h$ with mass $m_h$.

**Why it is not in QCD+QED.** QCD+QED has no $\mathrm{SU}(2)_L$ factor, so the doublet would not be a doublet of any gauged group; it would be an extra singlet or charged scalar with no role in the gauge sector. The fermion masses in QCD+QED are Dirac mass terms
$$
\mathcal L_{\mathrm{mass}}=-\sum_f m_f\,\bar q_fq_f-\sum_\alpha m_\alpha\,\bar\ell_\alpha\ell_\alpha,
$$
which are gauge invariant because the fermions are vector-like and the mass term is a singlet under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ (a left–right bilinear with the same representation on both sides has the charges cancel). No Yukawa coupling and no symmetry breaking are needed or possible at dimension four.

**Structural consequences of not taking it.** No Higgs boson; no scalar loop in any beta function; no scalar threshold; no electroweak symmetry breaking; no $W/Z$ masses; no Yukawa couplings; no CP violation from the scalar sector; no Mexican-hat potential; no triple/quartic scalar couplings. Adding a gauge-singlet scalar would be a deformation (see the companion article) that introduces a new mass, quartic and possibly scalar–fermion couplings, but it would not reproduce the Standard Model.

## Branch 2: Weak Currents

**What weak currents would add.** The Standard Model gauges $\mathrm{SU}(2)_L$ with three weak gauge fields $W_{i,\imath}$ and hypercharge $\mathrm{U}(1)_Y$, leading after symmetry breaking to the massive $W_{\pm},Z$ bosons and the massless photon. The weak charged current
$$
J_{\pm,\imath}\supset\bar u_L\mathbf{g}_{\imath} d_L,\quad \bar c_L\mathbf{g}_{\imath} s_L,\quad \bar t_L\mathbf{g}_{\imath} b_L,\quad \bar\nu_L\mathbf{g}_{\imath} e_L,\dots
$$
couples only left-handed fermions; the neutral current couples to both but with chiral structure. The fermion representations become chiral: left-handed doublets and right-handed singlets under $\mathrm{SU}(2)_L$.

**Why it is not in QCD+QED.** QCD+QED has no $\mathrm{SU}(2)_L$ factor and its fermions are vector-like under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$: the left and right components transform identically. Adding weak currents would require (i) the chiral gauge group, (ii) the corresponding $W,Z$ fields and their self-interactions, (iii) a mechanism to give them mass without breaking gauge invariance (the scalar doublet), (iv) neutrinos to complete the lepton doublets and to cancel gauge anomalies, and (v) the chiral fermion content with its mixing. None of these is present. In this category the gauge group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ with nine gauge fields, and the only gauge bosons are the eight gluons and the photon.

**Structural consequences of not taking it.** No $W_{\pm},Z$ propagators; no weak vertices; no neutrino; no parity-violating charged currents; no neutral-current $Z$ exchange; no weak gauge anomalies to cancel (the vector-like content cancels the retained gauge anomalies automatically); no weak contributions to the running of $\alpha$ (in particular no $W$ contribution to $b_{\mathrm{em}}$, which would be large and negative in the full Standard Model); no weak thresholds; no weak decays. Flavour is conserved by both retained gauge interactions: the photon coupling is diagonal in flavour ($\delta_{ff'}$) and the gluon coupling is diagonal in flavour ($\delta_{ff'}$); hence no flavour-changing neutral currents at tree level either, but no charged-current flavour change at all.

## Branch 3: The CKM Matrix

**What the CKM matrix is.** In the Standard Model the weak charged current couples the $u$-type and $d$-type mass eigenstates through the unitary CKM matrix $V_{ud},V_{us},\dots$:
$$
J_{+,\imath}\supset\bar u_{Li}\mathbf{g}_{\imath} (V_{\mathrm{CKM}})_{ij}d_{Lj}.
$$
The CKM matrix has four physical parameters (three angles and one CP-violating phase) after absorbing five phases into the quark fields; it is the source of the observed CP violation in weak decays.

**Why it is not in QCD+QED.** The retained gauge interactions are diagonal in flavour: the photon vertex is $eQ_f\mathbf{g}_{\imath}\delta_{ff'}$, and the gluon vertex is $g_sT_{a}\mathbf{g}_{\imath}\delta_{ff'}$. In the absence of a weak charged current there is no off-diagonal coupling between up-type and down-type quarks. A unitary rotation of the six quark fields by $U(3)_u\times U(3)_d$ leaves the kinetic terms, the diagonal gauge couplings and the six Dirac mass terms invariant (with the mass terms made diagonal by the rotation); therefore any unitary matrix inserted between up-type and down-type fields can be rotated away. There are no physical mixing angles and no CP-violating phase; the only CP-odd parameter in the category is $\theta_{\mathrm{QCD}}$.

**Structural consequences of not taking it.** No flavour-changing transitions at tree level; no CP violation from quark mixing; no unitarity triangle; no $B$/$K$/$D$ oscillation from weak mixing (all absent); the six quark masses are the only flavour parameters (besides the diagonal couplings); flavour rotations are a global symmetry of the category (up to the axial anomaly). The axial anomaly involves flavour-singlet currents and the charge sum, not the CKM matrix.

## The Three Absences Together

| Branch | Fields added if taken | Parameters added | Reason absent in QCD+QED |
|---|---|---|---|
| Scalar sector | complex doublet, Higgs boson | Higgs mass, vev, quartic (or $\mu,\lambda$), Yukawas | no $\mathrm{SU}(2)_L$; vector-like masses need no Yukawa; no symmetry breaking |
| Weak currents | $W_{\pm},Z$, $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | $g,g'$ (one extra relative to $e$), weak sector | gauge group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; no chiral doublets, no neutrinos |
| CKM matrix | mixing among quark flavours | 3 angles + 1 phase | flavour-diagonal gauge couplings; matrix removable by flavour rotations |

**The connection.** The three are not independent deletions: the weak currents need the scalar for mass and the CKM matrix for the charged current; the scalar needs the weak group to be a doublet and to break; the CKM matrix needs the weak charged current to be physical. Deleting the weak group removes the raison d'être of the others. Conversely, restoring all three (plus the neutrinos to complete the lepton doublets) returns the Standard Model.

**What is retained.** The colour and electromagnetic interactions, the vector-like fermions, the Dirac masses, the theta term. The anomalies of the retained gauge group cancel pairwise; the axial anomaly remains. No scalar, weak or CKM entry appears in any retained equation.

## Checks

**Absence checks.** No $W_{\pm},Z$, Higgs, doublet, Yukawa, neutrino or CKM element appears in the Lagrangian of QCD+QED. No scalar loop, no weak loop, no weak threshold, no CKM phase.

**Flavour diagonality.** $\partial\mathcal L_{\mathrm{ret}}/\partial(\text{off-diagonal flavour})$ vanishes; the photon and gluon couplings are proportional to $\delta_{ff'}$; the six mass terms can be diagonalised simultaneously with the gauge couplings.

**CKM removability.** A unitary rotation $q_{L,R}\to U_{u,d}q_{L,R}$ leaves the kinetic and gauge terms invariant and diagonalises the mass matrix; no residual mixing matrix appears.

**Anomaly check.** Without weak currents, the gauge anomalies of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ vanish pairwise by vector-like content; the axial anomaly remains with colour coefficient $N_f$ and electromagnetic coefficient $\sum_\psi N_cQ_\psi^2=8$.

## Summary

Three Standard Model branches are not taken in QCD+QED. There is no scalar sector: the fermions are vector-like and their Dirac masses need no Yukawa coupling or symmetry breaking, and there is no $\mathrm{SU}(2)_L$ doublet to break. There are no weak currents: the gauge group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ with vector-like fermions, so there are no $W/Z$ bosons, no neutrinos, no chiral weak interactions. There is no CKM matrix: both retained gauge interactions are flavour-diagonal, so any mixing matrix is removable by flavour rotations and there is no CKM CP phase; the only CP-odd parameter is $\theta_{\mathrm{QCD}}$.

## Extended Review: Derivation, Limits, and Consistency

The article catalogues the branches not taken: a scalar sector, weak currents, and the CKM matrix. These objects belong to the deleted parent content; adding them would enlarge the field list and parameter count and would change the symmetry and anomaly structure. The article states what each branch would require without introducing it into QCD+QED.

This article positions QCD+QED among its neighbouring theories rather than deriving a new term. The comparison is made at the level of field content, gauge group, parameter count, symmetries, and anomaly structure. The full category has gauge group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, eight gluons and one photon, nine charged Dirac species, and twelve parameters. Deleting the colour sector gives the QED case with one photon and the same charged fermions; deleting the electromagnetic sector gives QCD with the octet and six quarks; deleting both interactions leaves the free layer. Restoring the weak and scalar content gives the Standard Model, the parent, which is not modified by this comparison.

The map between theories is most clearly written as a table of inclusions and limits. Each row records gauge fields, fermion species, continuous parameters, and surviving quantum numbers. A limit that sends a coupling to zero removes interactions but may leave discrete labels such as colour multiplicity or electric charge; a deletion that removes a field also removes its kinetic term, ghosts, and topological angle. The distinction between a coupling limit and a field deletion matters for the anomaly and the parameter count, and the article keeps the two operations separate.

Structural comparisons explain which features are shared and which are inherited from the parent. The non-abelian curvature, asymptotic freedom of the colour coupling, the theta vacuum, confinement, and the colour axial anomaly belong to the colour factor. The abelian curvature, screening, the photon gas, positronium, and the electromagnetic axial anomaly belong to the electromagnetic factor. The quark carries both colour and electric charge, so it couples the two sectors in its covariant derivative and loop contributions; the charged lepton carries only electric charge. The absence of mixed gauge self-coupling follows from the product structure of the group and the tracelessness of the colour generators.

The comparison must also respect the global and information-theoretic structure. Colour is confined in the infrared, so physical states are colour singlets and partonic colour information is lost in hadronisation; electric charge is a superselection quantum number and remains visible through the long-range photon field. The theta angle is a parameter of the colour topological sector; the abelian theory has no corresponding physical angle. Because the retained fermions are vector-like, discrete symmetries are simpler than in the parent with chiral weak couplings, and there is no flavour-mixing matrix. These statements are consequences of the field list, not additional assumptions.

Comparisons among theories are most reliable when they are made term by term rather than by analogy. The QCD+QED density has five blocks: two curvature squares, two covariant Dirac terms, and the theta term. Every neighbouring theory is obtained by deleting a subset of these blocks and their associated fields and parameters. The Standard Model adds the weak and scalar blocks; the QED case deletes the colour curvature and theta; pure QCD deletes the photon curvature and the lepton Dirac term; the free layer deletes the interaction terms by setting both couplings to zero and dropping theta. A table of blocks makes clear which features are inherited and which are genuinely new.

Structural comparisons must also account for the global form of the gauge group and for the matter representations. The colour group acts only on quarks; the electromagnetic group acts on quarks and charged leptons with different charges; the two groups commute, so the gauge group is a direct product. The quark representation is the tensor product of a colour triplet and a one-dimensional electric-charge representation, while the lepton is a colour singlet. This product structure is why the colour and electric currents can both be constructed from the same quark field and why the mixed gauge self-couplings are absent. It also explains why the anomaly cancellation is flavour-by-flavour for the vector currents and why the axial anomaly has separate colour and electromagnetic pieces.

A scalar sector would require a new spin-zero field with its kinetic term, potential, and couplings to the fermions; it would add scalar parameters and a scalar loop to the beta functions, and its mass and quartic would be new inputs. In the Standard Model the scalar doublet is responsible for the weak symmetry breaking and the Yukawa couplings that generate the charged-fermion masses; in QCD+QED the nine masses are already Dirac parameters and no scalar is needed. Weak currents would require the three weak gauge bosons and the chiral fermion representations, increasing the gauge group by two factors and introducing the weak couplings that run with their own beta functions. The CKM matrix would require the flavour-changing weak charged current and three mixing angles plus a phase; in QCD+QED the quark flavours are distinguished only by their masses and electric charges, and there is no flavour-changing current. Restoring all these branches recovers the Standard Model with its nineteen parameters and twelve gauge bosons, and changes the anomaly cancellation from the vector-like QCD+QED pattern to the chiral Standard Model pattern. The article also notes that these branches are not small deformations: a scalar with a mass below the QCD scale would change confinement and the hadron spectrum, while a weak boson with a mass above the QCD scale would be a heavy addition but its loops would still affect precision observables. The catalogue is therefore a boundary map, not a set of model-building options.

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

1. **Counting check.** The deleted branches are the scalar doublet and its potential/Yukawa terms, the weak bosons and chiral weak currents, and the CKM mixing matrix. None appears as a field, term, or parameter in QCD+QED. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Adding the branches one at a time: scalar adds scalar parameters and Yukawa couplings; weak bosons add two gauge couplings and new gauge fields; CKM adds flavour mixing. Only restoring all of them gives the Standard Model's nineteen parameters. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The addition is studied in [Deformations of QCD+QED](deformations-of-qcd-plus-qed-adding-a-scalar-adding-a-weak-boson-and-the-return-to-the-standard-model.html); the projection that removes these branches is [Origin of the Model](origin-of-the-model-the-strong-electromagnetic-projection-and-the-deletion-of-the-weak-sector.html). The complete parent is [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Neighbouring Objects of QCD+QED](the-neighbouring-objects-of-qcd-plus-qed-pure-qcd-pure-quantum-electrodynamics-and-the-standard-model.html) — the neighbouring theories and the field/parameter counts.
- [Deformations of QCD+QED](deformations-of-qcd-plus-qed-adding-a-scalar-adding-a-weak-boson-and-the-return-to-the-standard-model.html) — adding these branches back.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the anomaly content without weak currents.
- [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) — the retained content written out.
