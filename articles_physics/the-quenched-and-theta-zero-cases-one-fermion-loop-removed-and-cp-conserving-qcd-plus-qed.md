# __The Quenched and Theta-Zero Cases: One Fermion Loop Removed and CP-Conserving QCD+QED__

----> <a href="../articles_physics_simplified/the-quenched-and-theta-zero-cases-one-fermion-loop-removed-and-cp-conserving-qcd-plus-qed_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Two further sub-cases of QCD+QED are commonly used. The quenched case removes closed fermion loops (the fermion determinant is set to one), leaving valence quarks in external gluon and photon fields; its beta coefficients lose the fermion screening terms and the quenched approximation violates unitarity. The theta-zero case sets $\theta_{\mathrm{QCD}}=0$, leaving a CP-conserving QCD+QED with eleven parameters and no strong CP-odd source; instantons still exist but the theta vacuum is CP-symmetric.

**The one-line statement.** Quench the fermion loops: $b_0\to11$, the photon polarisation loses quark loops (and lepton loops if also quenched), unitarity is lost; set $\theta_{\mathrm{QCD}}=0$: CP-conserving, eleven parameters, no axion.

**Where this sits.** This completes the particular cases introduced in [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html). It is the companion of [The Pure Yang–Mills Case](the-pure-yang-mills-case-the-gluon-octet-without-quarks.html), [The Quantum Electrodynamics Case](the-quantum-electrodynamics-case-the-photon-quarks-and-charged-leptons-without-gluons.html) and [The Free Layer](the-free-layer-of-qcd-plus-qed-one-photon-eight-gluons-and-nine-charged-fermions.html).

## The Quenched Case

**Definition.** In the path integral the fermion determinant is the weight of closed fermion loops:
$$
Z=\int\mathcal DG\,\mathcal DA\;\det\!\big(i\not\!D-m\big)\cdots.
$$
In the quenched approximation one replaces the determinant by a constant ($\det\to1$), or equivalently omits all closed quark loops from the sea; valence quarks still propagate in the external gluon and photon fields and still appear on external legs. This is a computational approximation historically used in lattice QCD (valence quarks only, no sea quarks), not a consistent unitary quantum theory.

**Beta functions in the quenched limit.** The quark screening term in $b_0$ comes entirely from the closed quark loop; removing it gives
$$
b_{\mathrm{quenched},0}=11-\frac23N_{\mathrm{sea}}=11\quad(N_{\mathrm{sea}}=0),
$$
the pure Yang–Mills value, while the valence quarks remain dynamical in the external fields. In the electromagnetic sector, removing closed quark loops removes the quark contribution $5$ from $\sum_\psi N_cQ_\psi^2$; if the charged-lepton loops are retained (quenching only the colour sector's sea quarks), the sum becomes $3$ and
$$
b_{\mathrm{em},\mathrm{quenched}}= \frac43\cdot3=4.
$$
If all closed fermion loops are removed (quenching both sectors), $b_{\mathrm{em}}=0$ and $2\pi\alpha_u$ does not run at all. If only one fermion loop (say the top quark loop) is removed, the change is the corresponding species contribution: removing the top changes $b_0$ by $+\tfrac23$ and $b_{\mathrm{em}}$ by $-\tfrac43N_cQ_t^2=-\tfrac{16}{9}$. The phrase "one fermion loop removed" covers both the full quench (all sea loops) and the removal of a specified closed loop; the table records the contributions.

**Consequences and pathology.** Without closed fermion loops:
- the vacuum polarisation of the gluon loses quark screening, so $\alpha_s$ runs faster (b0=11);
- the photon vacuum polarisation loses the quark contribution (and possibly the lepton one), so the running of $2\pi\alpha_u$ is altered;
- the theory is non-unitary: the quenched approximation can produce negative probabilities or negative cross-sections in channels where a closed fermion loop is required for unitarity (e.g. $s$-channel quark-loop contributions to amplitudes); it also violates the optical theorem in those channels;
- the chiral condensate and the $\eta'$ mass receive quenched artefacts (quenched chiral logarithms, the $\eta'$ problem);
- confinement and the valence quark dynamics in external fields still make sense as a model, and valence-quark hadron masses can be computed, but the approximation is not a limit of the full category (there is no parameter whose variation removes loops while keeping valence quarks; the valence/sea distinction is an approximation, not a coupling limit).

**Relation to full QCD+QED.** The full theory has all fermion loops: $b_0=7$ with six flavours, $b_{\mathrm{em}}=32/3$. The quenched case is recovered formally by setting the sea fermion determinant to one; it is not obtained by sending a coupling to zero (the valence coupling remains $g_s,e$).

## The Theta-Zero Case

**Definition.** Set $\theta_{\mathrm{QCD}}=0$ in the QCD+QED Lagrangian:
$$
\mathcal L_{\theta=0}
=\mathcal L_{\mathrm{QCD+QED}}\big|_{\theta_{\mathrm{QCD}}=0}.
$$
The field content, gauge group and remaining parameters are unchanged; the parameter count is $12-1=11$: $g_s$, $e$, six quark masses, three charged-lepton masses. The theta term is absent.

**CP conservation.** With $\theta_{\mathrm{QCD}}=0$ the local Lagrangian is CP-conserving: the gauge kinetic terms, the Dirac mass terms (with real positive masses), and the interactions are CP-even. The CKM matrix is absent in this category (no weak charged current), so there is no other source of CP violation: the theta-zero case is CP-conserving. Instantons still exist, but the sum over topological sectors weights $Q_{\mathrm{top}}$ and $-Q_{\mathrm{top}}$ equally, so the theta vacuum is CP-invariant; the topological susceptibility is nonzero but no CP-odd observable (such as a permanent electric dipole moment from $\theta$) is generated.

**What is lost and what remains.** Lost: the CP-odd theta parameter and its effects (theta-dependent vacuum energy, CP-odd nucleon/neutron electric dipole moment, theta-dependence of the chiral condensate and meson masses, the $\eta'$ theta mixing). Remains: the axial anomaly (its coefficient is independent of $\theta$), the strong CP problem is simply absent by setting the parameter to zero rather than by a dynamical mechanism; no axion is introduced; instantons and the topological susceptibility persist in the vacuum; confinement and chiral perturbation theory are unchanged in form. The Wess–Zumino–Witten term and $\pi_{0}\to\gamma\gamma$ are unaffected.

**Generality.** $\theta_{\mathrm{QCD}}=0$ is a special value of the parameter; the theory with $\theta_{\mathrm{QCD}}\ne0$ is the full category. The physical invariant is $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$; setting $\theta_{\mathrm{QCD}}=0$ with real positive masses makes $\bar\theta=0$. No weak interaction exists to rephase the quark masses, so the condition $\bar\theta=0$ is a genuine constraint on the parameters.

## The Sub-Case Table

| Case | Action | Parameters | $b_0$ | $b_{\mathrm{em}}$ | Unitarity | CP |
|---|---|---|---:|---:|---|---|
| Full QCD+QED | all terms | 12 | 7 | 32/3 | yes | θ source |
| Quenched (sea loops removed) | fermion det →1 | 12 (valence) | 11 | 4 (leptons retained) or 0 (all removed) | no (approximation) | θ source |
| Theta-zero | $\theta_{\mathrm{QCD}}=0$ | 11 | 7 | 32/3 | yes | CP-conserving |
| One loop removed (e.g. top) | remove a species' loop | 12 | $7+\tfrac23$ | $\tfrac{32}{3}-\tfrac{16}{9}$ | no (if removed inconsistently) | θ source |

**Note on "one fermion loop removed".** If literally one closed loop is removed from the full theory (rather than all sea loops), the changes are additive per species: removing top gives $b_0=7+\tfrac23=\tfrac{23}{3}$ and $b_{\mathrm{em}}=\tfrac{32}{3}-\tfrac{16}{9}=\tfrac{80}{9}$; removing a charged lepton (say electron) changes $b_{\mathrm{em}}$ by $-\tfrac43$ and $b_0$ not at all. The quenched case removes all closed loops of the quenched sector.

## Checks

**Quenched beta check.** $b_0=11-\tfrac23\cdot0=11$; with quarks valence only, $b_0$ equals pure Yang–Mills. Quark contribution to $\sum N_cQ^2$ removed: if leptons retained, sum $=3$, $b_{\mathrm{em}}=4$; if all removed, $0$.

**Theta-zero check.** Setting $\theta_{\mathrm{QCD}}=0$ removes exactly one parameter: $12\to11$. The CP-odd theta term vanishes; no CKM phase exists; the theory is CP-conserving. The axial anomaly coefficients are unchanged; instantons remain.

**Unitarity check.** The full and theta-zero cases are unitary; the quenched approximation is not (removal of closed loops breaks the optical theorem).

**Absence checks.** No weak, scalar or neutrino content in either case; no axion in the theta-zero case; no CKM phase to replace the theta angle.

## Summary

The quenched case removes closed fermion loops (the fermion determinant set to one), leaving valence quarks in external fields; its colour beta coefficient becomes $b_0=11$, the quark contribution to the photon vacuum polarisation disappears (leaving $b_{\mathrm{em}}=4$ if lepton loops are retained or $0$ if all are removed), and the approximation violates unitarity. The theta-zero case sets $\theta_{\mathrm{QCD}}=0$, giving a CP-conserving QCD+QED with eleven parameters and no strong CP-odd source, while keeping instantons, the axial anomaly, confinement and the rest of the content; no axion is added and no CKM phase exists to break CP.

## Extended Review: Derivation, Limits, and Consistency

The quenched case removes closed fermion loops by setting the fermion determinant to one, leaving valence quarks in external gauge fields; its beta coefficients lose the fermion screening terms and the approximation violates unitarity. The theta-zero case sets $\theta_{\mathrm{QCD}}=0$, leaving CP-conserving QCD+QED with eleven parameters.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

In the path integral the fermion determinant gives the weight of closed quark and lepton loops. Quenching replaces it by a constant, so the fermion propagator is still present on valence lines but no virtual fermion loop can close; consequently the gluon self-energy loses its $N_f$ quark-loop contribution and $b_0$ becomes $11$ instead of $7$ with six active quarks, and the photon self-energy loses the quark and lepton vacuum polarisation. The quenched theory is not unitary because probability is not conserved when a valence quark can propagate without its corresponding sea loop; it is a computational approximation, not a consistent quantum theory. The theta-zero case simply chooses a value of the existing parameter: setting theta to zero removes the CP-odd topological term and makes the classical density CP-conserving, leaving the gauge couplings and nine masses as the eleven parameters. Instantons still exist as configurations, but their contributions to the theta vacuum are summed with equal phase and CP is preserved; the mass of the neutron electric dipole moment from theta vanishes, though the QCD axial anomaly remains. The article distinguishes a limit of a parameter from a modification of the measure and warns that results obtained in the quenched approximation can differ qualitatively from the full theory, especially for the running coupling and the hadron spectrum.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The first test of a corner result is matching to the full theory at the boundary of the expansion. At the heavy scale the corner amplitude must approach the full tree or one-loop amplitude; at the light scale the effective theory must reproduce the same low-energy scattering lengths, potentials, or thermodynamic functions after heavy fields are integrated out. A mismatch signals an omitted operator or a wrong matching coefficient. The article's equations include leading matching relations so continuity can be checked order by order.

The second test is the small-parameter hierarchy. In QCD+QED there are two couplings, $\alpha_s$ and $2\pi\alpha_u$, and several mass ratios such as $m_e/m_\mu$, $m_e/\Lambda_{\mathrm{QCD}}$, and $m_Q/\Lambda_{\mathrm{QCD}}$. A corner expansion must specify which ratio is small. In the perturbative high-energy corner $\alpha_s$ and $2\pi\alpha_u$ are both small; in the non-relativistic corner the velocity is small while $\alpha_s$ may be order one at the binding scale; in the decoupling corner $E/M$ is small and the coupling at $M$ is perturbative if $M$ is heavy enough. Confusing these hierarchies is the most common source of overstatement.

The third test is symmetry and anomaly content of the effective theory. Integrating out a heavy fermion can generate local operators such as the Euler–Heisenberg four-photon term or higher-dimension colour operators, but it cannot change the gauge group or the anomaly coefficient of retained massless fields. Anomaly matching requires the effective theory to reproduce the full anomaly of the light content; the Wess–Zumino–Witten term in the hadronic theory is the classic example. The article states where anomaly matching fixes a coefficient and where a non-perturbative matrix element remains an input.

### Worked Checks and Exercises

1. **Counting check.** Quenching sets the fermion determinant to one: valence fermion lines remain, closed loops disappear, $b_0\to11$ and the photon vacuum polarisation loses fermion loops; unitarity fails. Theta-zero sets $\theta_{\mathrm{QCD}}=0$: eleven parameters, CP-conserving, instantons remain. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** In the full theory with six active quarks, $b_0=7$; the quenched limit raises it to $11$. In the theta-zero case, the axial anomaly is unchanged because it does not depend on the value of theta; only the CP-odd topological source is removed. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The quenched and theta-zero cases complete [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html). The beta coefficients are in [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html), and the theta physics is in [The Angle the Classical Limit Cannot See](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html) — the sub-case family.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the full beta coefficients.
- [The Angle the Classical Limit Cannot See in QCD+QED](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html) — the theta term.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the anomaly independent of theta.
- [The Pure Yang–Mills Case](the-pure-yang-mills-case-the-gluon-octet-without-quarks.html) — the $\theta$-bearing, no-fermion limit.
