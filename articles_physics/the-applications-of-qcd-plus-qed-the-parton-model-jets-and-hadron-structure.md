# __The Applications of QCD+QED: The Parton Model, Jets and Hadron Structure__

----> <a href="../articles_physics_simplified/the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** At high momentum transfer, QCD+QED is the theory of partons: quarks, gluons and photons resolved inside hadrons, with the strong coupling small by asymptotic freedom and the electric coupling small at all accessible scales. The applications are deep inelastic scattering, jet production, and the parton distribution functions of hadrons. The photon's role is the hard probe and the radiative correction; the gluon's role is the radiation and the binding.

**The one-line statement.** A virtual photon resolves quarks and gluons; the quarks fragment into jets; the parton distribution functions summarise the colour-bound hadron; the electron and muon see the photon.

**Where this sits.** This is the first of two application articles. The second, [The Applications of QCD+QED: Bound States, Compton Scattering and Radiative Corrections](the-applications-of-qcd-plus-qed-bound-states-compton-scattering-and-radiative-corrections.html), treats the low-energy and precision side. Both rely on the running couplings of [What the Coefficient Is For in QCD+QED](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html).

## The Parton Model

**The probe.** In deep inelastic scattering an electrically charged lepton scatters off a hadron through a virtual photon of momentum $q$ and $Q^2=-q^2\gg\Lambda_{\mathrm{QCD}}^2$. The photon couples to each quark with charge $eQ_f$; it does not couple to gluons. Because $Q^2$ is large, the strong coupling $\alpha_s(Q^2)$ is small and the struck quark can be treated as free during the hard collision.

**The cross-section.** At leading order in $\alpha_s$, the structure functions are
$$
F_2(x,Q^2)=\sum_{f=u,d,s,c,b,t}Q_f^2\,x\big[q_f(x,Q^2)+\bar q_f(x,Q^2)\big],
\qquad
F_1(x,Q^2)=\frac{1}{2x}F_2(x,Q^2),
$$
where $x=Q^2/(2P\cdot q)$ is the Bjorken variable and $q_f(x,Q^2)$ is the probability density to find a quark of flavour $f$ carrying fraction $x$ of the hadron momentum. The Callan–Gross relation $F_1=F_2/(2x)$ is the statement that the quarks are spin-$\tfrac12$ and the leading twist is free.

**The parton distribution functions.** The PDFs $f_i(x,Q^2)$ for $i=q_f,\bar q_f,g,\gamma$ are non-perturbative inputs fixed by experiment. They obey the momentum sum rule
$$
\sum_i\int_0^1\mathrm dx\,x\,f_i(x,Q^2)=1
$$
and the baryon-number sum rule
$$
\sum_{f=u,d,s}\int_0^1\mathrm dx\,\big(q_f(x,Q^2)-\bar q_f(x,Q^2)\big)=N_{\mathrm{valence}},
$$
with $N_{\mathrm{valence}}=3$ for a nucleon. A photon PDF $f_\gamma(x,Q^2)$ is present because the proton is electrically charged; it is generated perturbatively at higher order and is small (of order $2\pi\alpha_u$). Gluons enter the scaling violations through $g(x,Q^2)$, though they do not couple to the photon at leading order.

**Evolution.** The PDFs depend on $Q^2$ through the DGLAP equations, with splitting functions built from the quark–gluon and quark–photon vertices. The strong evolution dominates; the electromagnetic splitting is a small correction proportional to $2\pi\alpha_u$. This is the practical use of the two couplings side by side.

**Why the weak sector is irrelevant here.** Neutral-current and charged-current DIS would involve $Z$ and $W$ exchange and neutrino beams; in this category the probe is the photon only, and the target is a colour-singlet hadron made of quarks and gluons. The absence of weak bosons and neutrinos removes those channels from the application list, not from the parent Standard Model.

## Jets

**What a jet is.** A high-energy quark or gluon produced in a hard collision cannot appear as a free coloured particle. It fragments into a collimated spray of colour-singlet hadrons — a jet — with total energy and momentum close to those of the original parton. The fragmentation is non-perturbative, but the production rate of the parton is calculable.

**The cleanest source.** Electron–positron annihilation $e_{+}e_{-}\to\gamma^*\to q\bar q$ at centre-of-mass energy $\sqrt s$ produces a quark–antiquark pair. The total hadronic cross-section ratio is
$$
R=\frac{\sigma(e_{+}e_{-}\to\mathrm{hadrons})}{\sigma(e_{+}e_{-}\to\mu_{+}\mu_{-})}
=N_c\sum_{f}Q_f^2,
$$
with the sum over flavours active at $\sqrt s$, $N_c=3$, and $Q_f$ the quark charges. The factor $N_c=3$ is a direct colour measurement. Above the $b$-threshold, five flavours give
$$
R=3\left[3\cdot\frac49+2\cdot\frac19\right]=3\cdot\frac{14}{9}=\frac{14}{3}\ \ (\text{for }u,d,s,c,b),
$$
and with the top included $R=3\cdot\tfrac{11}{9}=\tfrac{11}{3}$ at energies above $2m_t$.

**Three-jet events.** A hard gluon emitted from a quark gives $e_{+}e_{-}\to q\bar q g$, producing three jets. The matrix element is proportional to $g_s e^2$ and contains the quark–gluon vertex; the angular distribution is the $q\bar q g$ tree amplitude. The observation of three-jet events established the gluon's existence and its spin-1 coupling.

**Four-jet events.** $e_{+}e_{-}\to q\bar q gg$ and $q\bar q q'\bar q'$ involve the three-gluon vertex and the four-gluon vertex respectively; they test the non-abelian self-couplings and hence $C_A=3$.

**Jet algorithms.** A jet is defined by a clustering rule (e.g. anti-$k_t$) that groups particles within a cone or by sequential recombination. The perturbative calculation is infrared-safe when the observable is insensitive to soft and collinear radiation; the cancellation of soft divergences involves real gluon emission and virtual loops, the same cancellation that makes the running coupling well defined.

**Photon radiation.** In $e_{+}e_{-}\to q\bar q\gamma$ the photon can be emitted from the initial-state electron or from the final-state quark; the amplitude is proportional to $e^3$ (with one $Q_f$ factor from the final state). This is the QED analogue of gluon radiation and is used to calibrate the jet-energy scale.

## Hadron Structure

**The colour-singlet requirement.** All observed hadrons are colour singlets. The proton is $uud$ in a colour-singlet combination; the pion is $u\bar d$ or $d\bar u$; the neutron is $udd$. Confinement means that coloured states are absent from the physical spectrum, so the PDFs are defined inside colour-singlet hadrons.

**Valence and sea.** At low $Q^2$, the proton's valence content is two $u$ and one $d$ quark; the sea contains $u\bar u$, $d\bar d$, $s\bar s$ pairs and gluons generated by evolution. The electric charge of the proton is
$$
\int_0^1\mathrm dx\,\left[\frac23\big(u(x)-\bar u(x)\big)-\frac13\big(d(x)-\bar d(x)\big)+\cdots\right]=1,
$$
which is the statement that the electric charge sum of the valence quarks is $+\tfrac23+\tfrac23-\tfrac13=+1$.

**Gluon distribution.** The gluon carries roughly half the proton momentum at $Q^2\sim$ few$\times10^{-39}$; it is probed indirectly through scaling violations and through processes with a final-state gluon, since the photon does not couple to it directly.

**QED corrections to structure.** At high precision the photon PDF, the lepton–photon vertex correction and photon radiation from the scattered lepton are included. They shift $F_2$ by terms of order $2\alpha_u$ and are part of the radiative-correction programme of the second application article.

**What is not in hadron structure here.** No $W/Z$ exchange, no neutrino-nucleon scattering, no CKM-dependent flavour-changing processes, no scalar exchange. The flavour content is fixed by the six quark masses and the electric charges; flavour mixing is absent because the CKM matrix is deleted.

## Checks

**Charge-sum check.** For the proton, $\tfrac23+\tfrac23-\tfrac13=1$; for the neutron, $\tfrac23-\tfrac13-\tfrac13=0$; for the pion $u\bar d$, $\tfrac23-(-\tfrac13)=1$. All match the observed charges.

**$R$-ratio check.** With $N_c=3$ and the five flavours $u,d,s,c,b$, $R=3(3\cdot4/9+2\cdot1/9)=14/3$. With all six flavours, $R=3(3\cdot4/9+3\cdot1/9)=11/3$.

**Scaling check.** $F_1=F_2/(2x)$ at leading order is the free spin-$\tfrac12$ parton result; deviations are higher twist or radiative.

**Absence checks.** No photon coupling to gluons at leading order; no weak or neutrino process; no scalar contribution.

## Summary

The applications of QCD+QED at high energy are the parton model, jets and hadron structure. A virtual photon resolves quarks with cross-section set by $Q_f^2$ and $x q_f(x,Q^2)$; the PDFs obey momentum and baryon-number sum rules and evolve with the two couplings. Jets are the fragmentation of quarks and gluons into colour-singlet hadrons; the $R$-ratio measures $N_c=3$, three-jet events exhibit the quark–gluon vertex, and four-jet events test the gluon self-couplings. The photon is the probe and the radiative correction; the colour sector supplies the binding, the radiation and the confinement.

## Extended Review: Derivation, Limits, and Consistency

The article applies QCD+QED to the parton model, jets, and hadron structure. Short-distance scattering is computed in the quark-gluon-photon variables; the photon adds electromagnetic radiation and charge-dependent corrections, while colour confinement turns the partonic cross section into hadronic observables through parton distributions and fragmentation.

The applications follow from the same two gauge interactions acting on nine charged Dirac species. In the perturbative short-distance regime the quark and gluon vertices produce jet-like radiation and the running of $\alpha_s$, while the photon produces electromagnetic radiation, Compton scattering, and pair production. The separation of the two couplings is meaningful because the photon couples to electric charge and the gluon to colour: the colour factor multiplies every gluon attachment, the charge $Q_f$ multiplies every photon attachment to a quark, and the lepton carries only electric charge. A process with both kinds of external leg factorises into a colour part and a charge part at tree level, with mixed loop corrections suppressed by the product of the couplings.

At the level of cross sections the calculation uses standard relativistic phase space and spin sums. The amplitude is expanded in the two couplings, squared, summed over final spins and colours, and averaged over initial spins and colours. Colour averaging brings factors of $1/N_c$ and $1/(N_c^2-1)$; colour traces use $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and the Casimirs $C_F=\tfrac43$ and $C_A=3$. Electric-charge factors appear as $Q_f$ at each photon vertex. The resulting cross sections reduce to QED results when the colour factor is set to one and to QCD results when photon attachments are deleted. The article records the normalisations so that factors of $2$, $3$, and $4/3$ are not lost between the two parents.

Bound states and infrared physics require a different organisation. Coulomb exchange between a colour triplet and antitriplet is attractive in the colour-singlet channel with coefficient $C_F=4/3$ and repulsive in the octet channel; electromagnetic exchange adds a smaller charge-dependent term. At short distances the non-relativistic expansion applies with velocity power counting in which the colour-Coulomb potential is leading order. At long distances confinement removes coloured states from the spectrum and replaces the perturbative potential by a linear term generated non-perturbatively. The photon remains dynamical at all distances, so positronium and hydrogen-like electromagnetic bound states coexist with colour-singlet hadrons. The article keeps these binding mechanisms separate rather than adding potentials without stating the regime.

Thermal and fluid applications use the same species list and couplings. At high temperature the plasma contains gluons, quarks, the photon, and three charged leptons, with equilibrium maintained by both interactions. Energy density, pressure, and entropy follow from the relativistic degeneracy count; at lower temperature the coloured sector confines into hadrons and the electromagnetic sector becomes a photon gas with occasional electron–positron pairs. Charge neutrality constrains electric chemical potentials, while colour neutrality constrains the colour charge of physical states. Because there is no weak interaction, net quark flavour numbers and net electric charge are separately conserved inputs; there is no weak conversion between them. Numerical tables follow from these conservation laws and the degeneracy count.

A practical application must state its accuracy and its regime. Tree-level partonic cross sections are leading order in both couplings; one-loop corrections bring logarithms of scale ratios and constants, and the mixed corrections are suppressed by $2\pi\alpha_u\alpha_s$ or $(2\pi\alpha_u)^{2}\alpha_s$. Bound-state calculations use the non-relativistic expansion in the velocity and resum the Coulomb exchange; thermal calculations use the relativistic gas approximation at temperatures well above the relevant masses and switch to a Boltzmann-suppressed gas below a mass threshold. In every case the expansion parameter must be displayed, because the two couplings and the mass ratios are very different in size and a result that is leading order in one may be higher order in the other.

Cross-category checks are particularly informative for applications. A purely electromagnetic process such as $e_{+}e_{-}\to\mu_{+}\mu_{-}$ must reproduce the QED result with no colour factor, while a coloured process such as $q\bar q\to gg$ must reproduce the QCD result with the photon deleted. A mixed process such as $q\bar q\to g\gamma$ must factorise into a colour factor and a charge factor at tree level. The article's normalisations can therefore be checked by taking either coupling to zero and comparing with the appropriate parent article. If the limit does not reproduce the parent, the error is in the colour trace, the charge normalisation, or the phase-space convention, not in the new physics.

The parton-model cross section is written as a convolution of a hard partonic cross section with parton distribution functions for the initial hadrons and fragmentation functions for the final hadrons. The hard cross section is expanded in $\alpha_s$ and $2\pi\alpha_u$; the colour factors come from traces of $T_{a}$ and the charge factors from $Q_f$, so a photon emission is suppressed by $2\pi\alpha_u$ relative to a gluon emission by $2\pi\alpha_u/\alpha_s$. The colour-averaged amplitude uses $1/N_c$ and $1/(N_c^2-1)$ initial-state factors; the final-state sum uses the dimension of the colour representation. For a hadron carrying colour singlet quantum numbers, the parton distribution functions are non-perturbative inputs and satisfy DGLAP evolution with splitting kernels that receive both colour and electromagnetic contributions; the mixed splitting kernel is proportional to $2\pi\alpha_u\alpha_s$. Jets are defined by a resolution parameter that sets the angular scale; the perturbative calculation is valid when the jet scale is well above $\Lambda_{\mathrm{QCD}}$ and the photon is either included in the jet or isolated. At long distances the coloured partons fragment into colour-singlet hadrons, and the electromagnetic photon remains a physical final state. The factorisation formula is therefore the bridge between the perturbative short-distance theory and the confined spectrum, with the photon treated as a direct external state and the gluon never treated as one.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The weak-coupling limit is the first test: at high momentum transfer, $\alpha_s$ is small enough for perturbation theory, and $2\pi\alpha_u$ is even smaller. The ratio $2\pi\alpha_u/\alpha_s$ is numerically small in the perturbative regime, so purely electromagnetic corrections are suppressed relative to colour ones for coloured processes, while purely electromagnetic processes have no colour counterpart. The article must state where this hierarchy fails: near $\Lambda_{\mathrm{QCD}}$, $\alpha_s$ becomes order one and the quark-gluon description breaks down, whereas $2\pi\alpha_u$ remains small and the photon description survives into the confined phase.

The second test is colour-singlet projection. Physical asymptotic states in the confined phase carry zero colour, so amplitudes with coloured external quarks or gluons are partonic building blocks that must be convolved with fragmentation or parton distribution functions. The photon, being colour-neutral, can appear as an external state directly. Electromagnetic charge is a superselection quantum number: physical states can carry nonzero electric charge, and the photon couples to it at long range. This asymmetry explains why the photon appears in asymptotic states while the gluon does not.

The third test is thresholds and higher-order corrections. Every charged fermion mass sets a threshold in the electromagnetic vacuum polarisation, and every quark mass sets a threshold in the colour running once the scale is above confinement. One-loop running is only the leading-log approximation; at two loops the coefficients become scheme-dependent and matching at thresholds requires finite constants. The article marks which numbers are leading-order corner values and which are exact structural statements.

### Worked Checks and Exercises

1. **Counting check.** The hard partonic cross section has colour factors from $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and charge factors $Q_f$; the distribution functions and fragmentation functions are non-perturbative inputs, not parameters of the Lagrangian. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Delete the photon: the result reduces to the QCD parton-model article. Set $g_s=0$: the colour splitting kernels disappear and the remaining electromagnetic splitting is the usual QED evolution, while colour labels become inert. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The hard amplitudes are built in [The Tree Amplitudes of QCD+QED](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html) and [The Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html). The short-distance corner is in [The Short-Wavelength Corner](the-short-wavelength-corner-of-qcd-plus-qed-the-photon-the-parton-and-the-wilson-line.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Applications of QCD+QED: Bound States, Compton Scattering and Radiative Corrections](the-applications-of-qcd-plus-qed-bound-states-compton-scattering-and-radiative-corrections.html) — the low-energy companion.
- [What the Coefficient Is For in QCD+QED](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html) — asymptotic freedom and the running of $2\pi\alpha_u$.
- [The Tree Amplitudes of QCD+QED](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html) — the hard amplitudes behind jets.
- [The Strong-Coupling Corner of QCD+QED](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html) — confinement and the hadron picture.
- [The Two Scales of QCD+QED](the-two-scales-of-qcd-plus-qed-lambda-qcd-and-m-e-in-one-category.html) — $\Lambda_{\mathrm{QCD}}$ and $m_e$.
