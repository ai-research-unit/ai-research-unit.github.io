# __The Informational Sector in QCD+QED: Colour Confinement, Charge Superselection and the Loss of Partonic Information__

----> <a href="../articles_physics_simplified/the-informational-sector-in-qcd-plus-qed-colour-confinement-charge-superselection-and-the-loss-of-partonic-information_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The information-theoretic structure of QCD+QED is fixed by two superselection rules and one dynamical loss. Electric charge and quark/lepton number are superselection numbers: the physical Hilbert space decomposes into coherent sectors that do not superpose. Colour is a stronger selection rule: only colour-singlet states are asymptotic, so the physical Hilbert space contains no coloured states at all. Confinement and hadronization irreversibly erase partonic information: the detailed colour, spin and flavour correlations of quarks and gluons at short distance are replaced by the limited information carried by colour-singlet hadrons, photons and charged leptons. There is no weak or neutrino information channel in the category.

**The one-line statement.** Physical states are colour singlets with definite electric charge and quark/lepton number; partonic information is lost in hadronization; no weak or neutrino sector can carry it away.

**Where this sits.** This uses the gauge identities and anomaly of [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) and the fluid/thermodynamic description of [The QCD+QED Fluid](the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html). It is the combined version of the QCD and QED informational-sector articles restricted to the retained content.

## The Physical Hilbert Space and Superselection

**Electric charge.** The electric current is conserved, $\partial_{\imath} J_{\mathrm{em},\imath}=0$, and the total charge operator
$$
Q_{\mathrm{em}}=\int\mathrm d^3x\,J_{\mathrm{em},0}(x)
$$
commutes with the Hamiltonian. The physical Hilbert space decomposes as a direct sum over charge eigenvalues:
$$
\mathcal H_{\mathrm{phys}}=\bigoplus_{Q\in\mathbb Z}\mathcal H_Q,
$$
where the quark fractional charges combine with colour multiplicity so that every asymptotic hadron has integer total charge (quarks are confined in triples and meson pairs with integer total). Coherences between different $Q$ sectors are unobservable: a superposition of different charges is a mixture for all local observables. This is the electric-charge superselection rule.

**Quark and lepton number.** The non-gauged conserved currents give total quark number (baryon number in the confined phase) and total lepton number; these also label superselection sectors. In perturbation theory they are exactly conserved; the category contains no weak interaction to violate them. The physical sectors are labelled by $(Q_{\mathrm{em}},N_q,N_\ell)$.

**Colour.** The colour gauge symmetry is unbroken and only colour-singlet combinations are physical asymptotic states. The physical Hilbert space is the colour-singlet subspace:
$$
\mathcal H_{\mathrm{phys}}\subset\mathcal H_{\mathrm{colour\ singlet}},
\qquad
Q_{\mathrm{colour},a}v_\psi=0.
$$
There is no observable coloured charge; a single quark cannot be prepared as an asymptotic state. This is stronger than ordinary superselection: it is a gauge restriction, not merely a lack of coherence. The colour charge operator generates gauge transformations and annihilates physical states (Gauss law); coloured states are not in the physical spectrum.

**Confinement and the Wilson loop.** The area law of the Wilson loop,
$$
\langle W(C)\rangle\propto e^{-\sigma\,\mathrm{Area}(C)},
$$
Signal the linear potential and the confinement of colour. In the dual language, a colour flux tube forms between a separated quark and antiquark; its energy grows linearly with separation until pair creation (string breaking) produces colour-singlet hadrons. The physical information is carried by the singlet hadrons, not by the individual quarks.

## Entanglement and the Loss of Partonic Information

**Partonic entanglement.** At short distances (high $Q^2$) a hard process prepares a state with many quarks and gluons carrying colour, spin and flavour correlations. These correlations are described by a parton distribution function or a density matrix in the partonic Hilbert space, with colour indices entangled across the produced partons.

**Hadronization.** As the partonic system evolves to distances $\gtrsim1/\Lambda_{\mathrm{QCD}}$, confinement forces it into colour-singlet hadrons. The mapping from partonic state to hadronic final state is not one-to-one: many partonic configurations yield the same hadronic final state, and the hadronic state carries only colour-singlet quantum numbers. The reduced density matrix of the observed hadrons is obtained by tracing over the unobserved colour, spin and flavour correlations:
$$
\rho_{\mathrm{had}}=\mathrm{Tr}_{\mathrm{unobserved}}\,\rho_{\mathrm{parton}}\quad\text{at the hadronization scale}.
$$
The entropy of $\rho_{\mathrm{had}}$ is larger than that of the pure partonic state; the difference is the information lost to the unobserved colour correlations. This is not a violation of unitarity: the full quantum evolution is unitary, but the final-state colour-singlet filter traces out the coloured/confined degrees of freedom that are never observed as asymptotic particles.

**Energy and momentum are retained.** Total energy, momentum and electric charge are conserved by hadronization; the lost information is in the colour, spin and flavour correlations, not in the conserved charges. Jet fragmentation functions and hadron multiplicities encode the surviving information; the partonic flavour is only indirectly recoverable through hadron composition (and is degraded by mixing).

**No weak or neutrino information channel.** In the full Standard Model weak decays and neutrino emission can carry away additional quantum numbers and information; here those channels are deleted. The only asymptotic carriers are colour-singlet hadrons, photons, charged leptons and their antiparticles. In particular, a heavy quark's flavour information must end up in hadrons or charged leptons; there is no neutrino channel, no $W$ decay channel, and no Higgs channel.

**Thermalization.** In a QGP, partonic information is thermalized and the state is described by a density matrix with temperature and chemical potentials for the conserved charges; the entropy is extensive with the degrees of freedom counted in [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html). The QCD confinement crossover converts the partonic thermal state into a hadronic thermal state; the entropy is continuous across the crossover, but the microscopic partonic description is lost.

## The Information Table

| Quantity | Conserved? | Carrier after hadronization | Superselection? |
|---|---|---|---|
| Electric charge | yes ($\partial_{\imath} J_{\mathrm{em},\imath}=0$) | hadrons, charged leptons, antiparticles | yes |
| Quark number / baryon number | yes (perturbatively exact) | baryons, mesons (net) | yes |
| Lepton number | yes | charged leptons | yes |
| Colour charge | only singlets physical | none (confined) | gauge restriction |
| Energy-momentum | yes | all asymptotics | no (conserved) |
| Partonic spin/flavour correlations | no (lost/thermalized) | degraded hadron composition | no |
| Theta angle | parameter | vacuum/CP-odd observables | not an observable charge |

**Quantum information measures.** The entanglement entropy of a region in the vacuum of a confining theory obeys an area law (dominated by short-distance correlations); the colour flux tube contributes an area-law term proportional to the string tension. The reduced density matrix of hadrons after hadronization has an entropy determined by the multiplicity distribution (e.g. thermal-like in the statistical model); the partonic information deficit is the logarithm of the number of partonic configurations compatible with the observed hadronic state.

## Checks

**Charge quantization.** Quark charges are fractional but every colour-singlet hadron has integer electric charge: for a baryon of three quarks the charges sum to an integer ($uuu$: $+2$; $uud$: $+1$; $udd$: $0$; $ddd$: $-1$); for mesons $q\bar q'$ the charge is integer; no coloured state appears. Leptons carry integer charge $-1$.

**Superselection.** $[Q_{\mathrm{em}},H]=0$ and $[N_{q,\ell},H]=0$; no local observable connects different eigenvalues. Colour-singlet restriction follows from Gauss law and confinement.

**Unitarity.** The full evolution is unitary; the apparent loss of partonic information is the trace over unobserved (confined/coloured) degrees of freedom. Total probability is conserved and total charge remains exact.

**Absence checks.** No neutrino, $W/Z$ or scalar channel carries information; no weak decays; no CKM mixing information.

## Summary

The physical Hilbert space of QCD+QED is the colour-singlet subspace, decomposed into superselection sectors of electric charge, quark number and lepton number. Colour is confined by the area law, so no coloured asymptotic states exist; the only carriers are colour-singlet hadrons, photons and charged leptons. Partonic colour, spin and flavour correlations are lost in hadronization: the observed hadronic density matrix is obtained by tracing over unobserved confined degrees of freedom, increasing entropy while conserving energy, momentum and charges. There is no weak, scalar or neutrino channel to carry away the missing information.

## Extended Review: Derivation, Limits, and Consistency

The informational article compares colour and electric charge as physical information: colour is confined and partonic colour information is lost in hadronisation, while electric charge is a superselection quantum number visible through the long-range photon. The theta angle and the axial anomaly add global information that is not visible in local perturbation theory.

This article positions QCD+QED among its neighbouring theories rather than deriving a new term. The comparison is made at the level of field content, gauge group, parameter count, symmetries, and anomaly structure. The full category has gauge group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, eight gluons and one photon, nine charged Dirac species, and twelve parameters. Deleting the colour sector gives the QED case with one photon and the same charged fermions; deleting the electromagnetic sector gives QCD with the octet and six quarks; deleting both interactions leaves the free layer. Restoring the weak and scalar content gives the Standard Model, the parent, which is not modified by this comparison.

The map between theories is most clearly written as a table of inclusions and limits. Each row records gauge fields, fermion species, continuous parameters, and surviving quantum numbers. A limit that sends a coupling to zero removes interactions but may leave discrete labels such as colour multiplicity or electric charge; a deletion that removes a field also removes its kinetic term, ghosts, and topological angle. The distinction between a coupling limit and a field deletion matters for the anomaly and the parameter count, and the article keeps the two operations separate.

Structural comparisons explain which features are shared and which are inherited from the parent. The non-abelian curvature, asymptotic freedom of the colour coupling, the theta vacuum, confinement, and the colour axial anomaly belong to the colour factor. The abelian curvature, screening, the photon gas, positronium, and the electromagnetic axial anomaly belong to the electromagnetic factor. The quark carries both colour and electric charge, so it couples the two sectors in its covariant derivative and loop contributions; the charged lepton carries only electric charge. The absence of mixed gauge self-coupling follows from the product structure of the group and the tracelessness of the colour generators.

The comparison must also respect the global and information-theoretic structure. Colour is confined in the infrared, so physical states are colour singlets and partonic colour information is lost in hadronisation; electric charge is a superselection quantum number and remains visible through the long-range photon field. The theta angle is a parameter of the colour topological sector; the abelian theory has no corresponding physical angle. Because the retained fermions are vector-like, discrete symmetries are simpler than in the parent with chiral weak couplings, and there is no flavour-mixing matrix. These statements are consequences of the field list, not additional assumptions.

Comparisons among theories are most reliable when they are made term by term rather than by analogy. The QCD+QED density has five blocks: two curvature squares, two covariant Dirac terms, and the theta term. Every neighbouring theory is obtained by deleting a subset of these blocks and their associated fields and parameters. The Standard Model adds the weak and scalar blocks; the QED case deletes the colour curvature and theta; pure QCD deletes the photon curvature and the lepton Dirac term; the free layer deletes the interaction terms by setting both couplings to zero and dropping theta. A table of blocks makes clear which features are inherited and which are genuinely new.

Structural comparisons must also account for the global form of the gauge group and for the matter representations. The colour group acts only on quarks; the electromagnetic group acts on quarks and charged leptons with different charges; the two groups commute, so the gauge group is a direct product. The quark representation is the tensor product of a colour triplet and a one-dimensional electric-charge representation, while the lepton is a colour singlet. This product structure is why the colour and electric currents can both be constructed from the same quark field and why the mixed gauge self-couplings are absent. It also explains why the anomaly cancellation is flavour-by-flavour for the vector currents and why the axial anomaly has separate colour and electromagnetic pieces.

In the confined phase the S-matrix is built from colour-singlet asymptotic states; a scattered quark or gluon cannot appear as an external line, and its colour information is encoded only in the inclusive sum over colour-singlet hadrons. This loss is not a violation of unitarity: the full quantum evolution is unitary on the colour-singlet Hilbert space, but the decomposition into partonic colour correlations is not observable at long distances. The electric charge, by contrast, is conserved and measurable through the Coulomb field; a state of nonzero charge can be an asymptotic state, and the long-range photon field carries the information about the total charge. Colour neutrality is exact for physical states, while electric charge can be nonzero and its conservation is a superselection rule: no local gauge-invariant operator can change the total charge, and a superposition of different charges is not a physical pure state. The theta vacuum adds topological information: the colour vacuum is a superposition of instanton sectors with relative phase $e^{i\theta k}$, and the value of theta is not determined by local perturbation theory, though it can be constrained by the neutron electric dipole moment. The axial anomaly means that the would-be axial charge is not conserved and its information is transferred to gauge-field topology; the abelian $F\tilde F$ term similarly carries information about the electromagnetic field's topological density even though the photon has no instanton sector. The article uses these distinctions to explain which quantities are perturbative, which are non-perturbative, and which are fundamental parameters.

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

1. **Counting check.** Colour is confined: physical asymptotic states are colour singlets, and partonic colour information is lost in inclusive hadronic sums. Electric charge is a superselection quantum number and is visible in the long-range photon field. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Turn off the colour coupling: colour becomes a global label and partonic states can be considered; the electric-charge superselection remains. Turn off the photon: electric charge becomes a global label with no long-range field, while colour confinement remains. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The article connects [The Symmetry Group](the-symmetry-group-su-3-c-x-u-1-em-of-qcd-plus-qed-two-factors-two-couplings-and-one-charge-matrix.html), [The Strong-Coupling Corner](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html), and [The Angle the Classical Limit Cannot See](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html). Its informational comparison is used in [The Neighbouring Objects](the-neighbouring-objects-of-qcd-plus-qed-pure-qcd-pure-quantum-electrodynamics-and-the-standard-model.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Informational Sector of the Standard Model](../articles_physics/confinement-and-the-loss-of-partonic-information-in-biquaternionic-form.html) — the full Standard Model informational article.
- [The Informational Sector of QCD](../articles_physics/the-informational-sector-in-qcd-confinement-the-loss-of-partonic-information-and-the-singlet-algebra.html) — the colour information analysis.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the conserved currents.
- [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html) — the thermal information.
- [The Strong-Coupling Corner of QCD+QED](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html) — confinement and the condensate.
