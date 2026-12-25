# __The Mixed One-Loop Contributions: Quark Loops in the Photon Self-Energy and Charged-Loop Corrections to the Gluon__

----> <a href="../articles_physics_simplified/the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The two gauge sectors meet in loops through the charged quarks. At one loop the quark loop contributes to the photon self-energy with its colour factor $N_c=3$ and charge squared $Q_f^2$, and to the gluon self-energy with the colour factor $T_R=\tfrac12$ independent of charge. The mixed two-point function between a gluon and a photon vanishes identically because $\mathrm{tr}(T_{a})=0$. Corrections that depend on both couplings in a single diagram — a photon exchanged inside a quark loop or a gluon exchanged inside a photon vertex — are genuine mixed one-loop contributions to vertices; they carry $e^2g_s^2$ or higher and are the first place where the two couplings multiply.

**The one-line statement.** The quark loop is simultaneously coloured and charged: it screens the photon with weight $N_cQ_f^2$ and antiscreens the gluon with weight $T_R$; no gluon–photon mixing occurs because the single-generator colour trace vanishes.

**Where this sits.** This follows the two beta functions of [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) and expands the "mixed" entries of the one-loop tables. The physical running is in [What the Coefficient Is For in QCD+QED](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html).

## Photon Self-Energy with Quark Loops

**One quark flavour.** For a Dirac quark of flavour $f$, colour $N_c=3$, mass $m_f$ and charge $Q_f$, the one-loop vacuum polarisation is
$$
\Pi_{\imath\jmath,f}(q)=i\big(q_{\imath} q_{\jmath}-q^2\delta_{\imath\jmath}\big)\Pi_f(q^2),
$$
with the renormalised scalar function containing
$$
\Pi_f(q^2)\supset\frac{N_cQ_f^2}{2\pi^2}\int_0^1\mathrm dx\,x(1-x)
\ln\frac{m_f^2+x(1-x)q^2}{\mu^2}
$$
(up to scheme constants). The ultraviolet divergence is proportional to $N_cQ_f^2$ and is cancelled by the photon wave-function counterterm of [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html). The colour factor multiplies each quark loop; the charge appears squared.

**Summing the six quarks.**
$$
\sum_{f=u,d,s,c,b,t}N_cQ_f^2
=3\left(3\cdot\frac49+3\cdot\frac19\right)
=3\cdot\frac53=5.
$$
The three up-type quarks contribute $3\cdot\tfrac49=\tfrac43$ before colour, the three down-type $\tfrac13$; with $N_c=3$ the colour-summed weight is $4+1=5$. The three charged leptons add
$$
\sum_{\alpha=e,\imath,\tau}Q_\alpha^2=3,
$$
so the total is $5+3=8$, the number entering $b_{\mathrm{em}}=\tfrac43\cdot8=\tfrac{32}{3}$.

**What this contributes to the running.** The photon self-energy coefficient is the QED beta-function coefficient. The quark loop is the "hadronic" part: it is colour-enhanced by $N_c=3$ relative to a single colour-singlet fermion of the same charge. The leptons are the colour-singlet part. Below a quark mass the heavy quark decouples from the running; below the electron mass the electron decouples and the effective theory is Euler–Heisenberg.

## Charged-Loop Corrections to the Gluon

**One-loop quark loop in the gluon self-energy.** For each quark flavour the diagram with two external gluons and a closed quark loop gives
$$
\Pi_{ab,\imath\jmath}(k)=i\delta_{ab}\big(k_{\imath} k_{\jmath}-k^2\delta_{\imath\jmath}\big)\Pi_q(k^2),
$$
with the colour factor $T_R=\tfrac12$ and the number of flavours $N_f=6$. The coefficient in the gluon beta function is the screening term
$$
-\frac43T_RN_f=-\frac43\cdot\frac12\cdot6=-4.
$$
The quark loop diagram itself is independent of the electric charge $Q_f$: the strong coupling does not see $Q_f$. It is a "charged-loop" only because the fermion running in it happens to be a quark, which is electrically charged. No lepton loop contributes to the gluon self-energy because leptons are colour singlets.

**Why there is no gluon–photon mixing.** The mixed two-point diagram has one external gluon, one external photon and a closed quark loop with vertices $T_{a}$ and $Q_f\mathbf 1$. Its colour trace is
$$
\mathrm{tr}(T_{a})=0,
$$
so the amplitude vanishes for every loop order, not only at one loop. There is no kinetic mixing term $F_{\imath\jmath}G_{a,\imath\jmath}$ and no mass mixing; the two massless gauge bosons remain unmixed in the two-point sector.

**Genuine mixed loop corrections to vertices.** The first diagrams containing both couplings in one loop are:
- a gluon exchanged inside the quark triangle or box attached to external photons: e.g. the two-loop correction to the photon self-energy with an internal gluon, proportional to $e^2g_s^2C_FN_c\sum_f Q_f^2$ and to colour factors; 
- a photon exchanged inside the quark loop contributing to the gluon self-energy, proportional to $g_s^2e^2\sum_f Q_f^2$ at two loops;
- a photon attached to the quark line in a one-loop correction to the quark–gluon vertex (mixed vertex correction), proportional to $g_s^3 e^2$ with colour factor $C_F$ and charge $Q_f^2$;
- a gluon attached to the quark line in the one-loop correction to the quark–photon vertex, proportional to $e^3 g_s^2$.

At one loop in the strict sense, the only diagrams with both couplings are those where a single closed quark loop carries one gluon and one photon external leg; those vanish in the two-point function by $\mathrm{tr}(T_{a})=0$, and with more external legs (e.g. two gluons and one photon via quark loop) they are proportional to $g_s^2 e Q_f$ and contribute to the effective $gg\gamma$ vertex. For example, the quark loop with two gluon legs and one photon leg has colour factor $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and charge sum $\sum_f Q_f=1$, and is finite; it is a mixed one-loop contribution to the three-point sector.

**Charge sum in the mixed three-point function.** For two external gluons and one photon attached to a closed quark loop, the colour-charge factor is
$$
\mathrm{tr}(T_{a}T_{b})\sum_f Q_f=\frac12\delta_{ab}\cdot 1=\frac12\delta_{ab},
$$
where $\sum_f Q_f=3\cdot\tfrac23+3\cdot(-\tfrac13)=2-1=1$. With the $\tfrac12$ from the colour trace and this charge sum, the colour-charge weight is $\tfrac12\delta_{ab}$. The lepton loop cannot attach to gluons. This finite amplitude is the perturbative piece matched to the $gg\gamma$ vertex of the effective theory; it has no ultraviolet divergence because the tensor structure is not a dimension-four local counterterm.

**Mixed corrections to running.** The two-loop mixed corrections shift the relation between the two couplings and the high-scale matching, but they do not change the one-loop signs: $b_0=7$, $b_{\mathrm{em}}=32/3$. They are part of the matching at the decoupling scale treated in [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html).

## Mixed Contribution Table

| Object | Coupling order | Colour factor | Charge factor | Divergent? |
|---|---|---:|---|---|
| photon self-energy, quark loop | $e^2$ | $N_c=3$ | $Q_f^2$ | yes ($Z_A$) |
| photon self-energy, lepton loop | $e^2$ | $1$ | $Q_\alpha^2$ | yes ($Z_A$) |
| gluon self-energy, quark loop | $g_s^2$ | $T_R=\tfrac12$ | none | yes ($Z_G$) |
| gluon–photon two-point | $eg_s$ | $\mathrm{tr}(T_{a})=0$ | $Q_f$ | vanishes |
| quark–photon vertex, gluon exchange | $e g_s^2$ | $C_F=\tfrac43$ | $Q_f$ | mixed counterterm tied by Ward |
| quark–gluon vertex, photon exchange | $g_s e^2$ | $C_F$ | $Q_f^2$ | mixed counterterm tied by Slavnov–Taylor |
| $gg\gamma$ three-point, quark loop | $g_s^2 e$ | $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ | $\sum_fQ_f=1$ | finite |

**Note on the one-loop mixed vertex counterterms.** The Ward identity ties the photon vertex correction to the fermion field renormalisation even when a gluon runs inside the loop; the Slavnov–Taylor identity ties the gluon vertex correction to the ghost and quark renormalisations even when a photon runs inside. The mixed divergences are therefore not new independent parameters: they are combinations of $Z_{q_f}$, $Z_G$, $Z_A$, $Z_{g_s}$, $Z_e$.

## Checks

**Colour trace checks.** $\mathrm{tr}(T_{a})=0$ kills gluon–photon two-point mixing; $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ gives the quark-loop gluon self-energy colour factor; $N_c=3$ gives the quark-loop photon self-energy factor.

**Charge sums.** $\sum_f Q_f^2=\tfrac53$; with colour $3$ this gives $5$; the three charged leptons give $3$; total $8$. The uncoloured quark charge sum is $\sum_f Q_f=1$. The cubic charge sum is $\sum_\psi N_cQ_\psi^3$: quarks $3[3(8/27)+3(-1/27)]=3(7/9)=7/3$, leptons $3(-1)^3=-3$, total $7/3-3=-2/3$. For the $gg\gamma$ loop there is one quark loop and no colour averaging; $\mathrm{tr}(T_{a}T_{b})=\tfrac12$ times $\sum_f Q_f=1$ gives the factor $\tfrac12$.

**Finite $gg\gamma$ vertex.** The loop is finite because there is no dimension-four gauge-invariant local counterterm with three gauge fields: $GGA$ has dimension $5$ before derivatives ($6$ with a derivative) and $GGF$ has dimension $6$, so no local mixing term is available at dimension four. The one-loop $gg\gamma$ vertex is therefore finite and is fixed by the anomaly-like loop structure.

**Absence checks.** No lepton loop in gluon self-energy; no gluon loop in photon self-energy; no weak or scalar loop; no mixed mass term.

## Summary

The mixed one-loop content is the charged quark loop: it screens the photon with weight $N_cQ_f^2$ (colour-summed total $5$ from quarks, $3$ from leptons, total $8$) and contributes to the gluon self-energy with weight $T_R=\tfrac12$ per flavour independent of charge (six flavours give $-4$ in $b_0$). The gluon–photon two-point function vanishes at all orders because $\mathrm{tr}(T_{a})=0$. Mixed loop corrections to vertices, such as a gluon exchanged in the quark–photon vertex or a photon in the quark–gluon vertex, are tied to the field and coupling renormalisations by the Ward and Slavnov–Taylor identities; the quark-loop $gg\gamma$ three-point function is finite.

## Extended Review: Derivation, Limits, and Consistency

The mixed one-loop article collects the diagrams where the same fermion loop communicates with both gauge fields. A quark loop contributes to the photon self-energy with colour multiplicity and charge weighting; the same quark loop contributes to the gluon self-energy and to mixed vertices. Charged leptons contribute only to the photon self-energy.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_\alpha$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

The photon self-energy has a fermion bubble with two photon vertices; the loop factor is $(-1)$ from Fermi statistics, $N_c Q_f^2$ for quarks, and $Q_\alpha^2$ for charged leptons. Summing over colour for a quark gives $N_c=3$, which is why the quark contribution to $b_{\mathrm{em}}$ is three times what it would be without colour. The gluon self-energy has a quark bubble with two gluon vertices; the colour factor is $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and the charge does not enter, so all six quark flavours contribute equally. A mixed two-point function with one gluon and one photon external leg vanishes because $\mathrm{tr}(T_{a})=0$: the quark loop has one colour matrix and one identity matrix, and the trace is zero. The first mixed amplitudes have three external gauge legs, such as $g g\gamma$ or $g\gamma\gamma$, and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. Mixed fermion-loop corrections to the four-point amplitudes combine a colour trace and a charge product; their ultraviolet divergences cancel after the coupling and wave-function counterterms. The article therefore explains why the two beta functions are independent despite the shared quark loops, and why there is no kinetic mixing between the gluon and the photon.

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

The third check is the anomaly. Vector gauge anomalies cancel pairwise because every retained Dirac species is vector-like: left and right transform in the same representation with the same charge. The axial anomaly does not cancel; its colour coefficient counts the quark flavours and its electromagnetic coefficient sums $N_cQ_f^2$ over quarks and $Q_\alpha^2$ over charged leptons. The anomaly is a one-loop triangle effect and is exact, not a scheme-dependent truncation. Its presence does not spoil renormalisability or gauge invariance because the anomalous current is the axial current, not a gauged current; the gauged vector currents remain conserved.

### Worked Checks and Exercises

1. **Counting check.** A quark loop in the photon self-energy carries $N_cQ_f^2=3Q_f^2$ and a lepton loop carries $Q_\alpha^2$. A quark loop in the gluon self-energy carries $\tfrac12\delta_{ab}$ and no charge factor. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $Q_f=0$: the quark loop disappears from the photon self-energy but remains in the gluon self-energy. Set $g_s=0$: the quark colour trace reduces to a multiplicity factor in the photon loop and the gluon self-energy disappears. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The diagrams are drawn with [The Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) and feed [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html). The tree-level counterpart is [The Tree Amplitudes](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the two beta functions.
- [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html) — the identities tying mixed divergences.
- [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html) — matching of mixed amplitudes.
- [The Regulator and the Subtraction of QCD+QED](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html) — the Ward and Slavnov–Taylor identities.
- [What the Coefficient Is For in QCD+QED](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html) — the physical running.
