# __The Applications of QCD+QED: Bound States, Compton Scattering and Radiative Corrections__

----> <a href="../articles_physics_simplified/the-applications-of-qcd-plus-qed-bound-states-compton-scattering-and-radiative-corrections_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** At low energy and high precision, QCD+QED describes bound states through the Coulombic $1/r$ potentials of the photon and the perturbative colour octet, Compton scattering through the quark–photon and quark–gluon vertices, and radiative corrections through the loops of the nine charged species. The two couplings play distinct roles: $2\pi\alpha_u$ binds and radiates electrically, $\alpha_s$ binds quarks into colour singlets and corrects hard processes.

**The one-line statement.** Electric Coulomb binding, colour-Coulomb quarkonium, photon–fermion Compton amplitudes, and one-loop radiative corrections including the electron anomalous magnetic moment and the running of $2\pi\alpha_u$.

**Where this sits.** This is the second applications article, following [The Applications of QCD+QED: The Parton Model, Jets and Hadron Structure](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html). It connects to the non-relativistic corner [The Non-Relativistic Corner of QCD+QED](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html) and to the one-loop articles.

## Bound States

**Positronium and hydrogen.** An electron and a positron bind through the photon's Coulomb potential:
$$
V_{e_{+}\!e_{-}}(r)=-\frac{\alpha_u}{r}.
$$
With reduced mass $\mu=m_e/2$, the non-relativistic levels are
$$
E_n=-\frac{\mu(2\pi\alpha_u)^{2}}{2n^2}=-\frac{m_e(2\pi\alpha_u)^{2}}{4n^2},
$$
so the ground state is at $-2.222\times10^{-28}$. The hyperfine splitting between ortho- and para-positronium is a QED radiative quantity of order $m_e(2\pi\alpha_u)^{4}$. Hydrogen, with reduced mass $\mu=m_em_p/(m_e+m_p)$, has the same $1/r$ potential and levels $E_n=-\mu(2\pi\alpha_u)^{2}/(2n^2)$, plus recoil and radiative corrections. These are pure electromagnetic bound states; the colour sector does not act on leptons.

**Quarkonium.** A heavy quark and its antiquark (charmonium $c\bar c$, bottomonium $b\bar b$) bind through the colour-Coulomb potential
$$
V_{q\bar q}(r)=-\frac{C_F\alpha_s}{r}+\sigma r,
\qquad C_F=\frac43,
$$
at short distance plus a confining linear term $\sigma$ at large distance. In a colour-singlet $q\bar q$ the short-distance Coulomb part is attractive with $C_F=\tfrac43$; the spin-dependent splittings are hyperfine and fine-structure corrections. The linear term is non-perturbative and is not derived from one-gluon exchange, but the Coulomb part follows from the same colour factor that appears in the quark–antiquark scattering amplitude.

**Colour-octet repulsion.** If the $q\bar q$ pair is in a colour-octet state, the colour-Coulomb factor has the opposite sign and the potential is repulsive; the pair cannot bind into a colour-singlet meson. This is the colour-factor difference between the singlet and octet channels, and it is the reason only the singlet binds. The exact octet potential is treated in [The Colour–Coulomb Potential at N=3](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html).

**No weak or scalar bound states.** There is no $W/Z$ exchange contribution and no scalar exchange; the deuteron in this category would be bound by colour van der Waals forces at the effective level, not by a fundamental scalar. No scalar Higgs level exists.

## Compton Scattering

**Electron–photon.** The tree-level QED amplitude for $\gamma e_{-}\to\gamma e_{-}$ has $s$- and $u$-channel electron exchange. Its polarised squared amplitude is the Klein–Nishina formula
$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}
=\frac{\alpha_u^{2}}{2m_e^2}\left(\frac{\omega'}{\omega}\right)^2
\left(\frac{\omega'}{\omega}+\frac{\omega}{\omega'}-\sin^2\theta\right),
\qquad
\frac{\omega'}{\omega}=\frac{1}{1+(\omega/m_e)(1-\cos\theta)}.
$$
In the low-energy limit $\omega\ll m_e$ it reduces to the Thomson cross-section $\sigma_T=8\pi\alpha_u^{2}/(3m_e^2)$; in the high-energy limit it falls as $\ln\omega/\omega$.

**Quark–photon.** The same diagrams for a quark give $\gamma q\to\gamma q$, with the quark–photon vertex carrying $eQ_f$ and the intermediate propagator the quark mass $m_f$. The kinematic formula is the same with $m_e\to m_f$, $Q_e^2\to Q_f^2$. Because the quark carries colour, the amplitude is a colour-singlet amplitude for each quark leg; the final coloured quark fragments into a jet. There is no $s$-channel photon self-coupling and no scalar exchange.

**Quark–photon–gluon.** At one higher order in $\alpha_s$, Compton scattering on a quark can emit a gluon, $\gamma q\to\gamma qg$, through the quark–gluon vertex. Its amplitude is proportional to $e^2Q_f^2 g_s$, and it is the perturbative source of photon–jet correlations. The non-abelian analogue in the colour sector, $g q\to g q$, carries the colour factors $(T_{a}T_{b})_{ij}$ in the $s$ channel and $(T_{b}T_{a})_{ij}$ in the $u$ channel.

**Compton on a bound charge.** For a proton, the low-energy Compton amplitude is governed by the proton's electric charge and magnetic moment; at high energy the virtual photon resolves quarks and the parton-model calculation of the previous article applies. The sum of the two regimes is the hadronic Compton scattering treated in the effective theory article [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html).

## Radiative Corrections

**The electron anomalous magnetic moment.** At one loop the photon vertex correction gives
$$
a_e=\frac{g_e-2}{2}=\alpha_u+O((2\pi\alpha_u)^{2}),
$$
with $\alpha_u\simeq0.001161$. The one-loop diagram is a photon attached to the electron line with internal electron propagators; in this category it is the same diagram as in QED, with the internal charged fermions being the electron itself. The muon and tau have the same one-loop formula at their respective masses, with additional lepton and hadronic vacuum-polarisation contributions at two loops. No weak or scalar contribution is present in this category.

**Vacuum polarisation and the running of $2\pi\alpha_u$.** The photon self-energy at one loop receives a fermion loop from every charged species. Its coefficient is
$$
b_{\mathrm{em}}=\frac43\sum_\psi N_cQ_\psi^2=\frac43\cdot 8=\frac{32}{3},
$$
with $N_c=3$ for quarks and $1$ for leptons, and the charge sum $\sum_\psi N_cQ_\psi^2=8$. The running is
$$
2\pi\alpha_u(Q^2)=\frac{2\pi\alpha_u(0)}{1-\frac{2\pi\alpha_u}{3\pi}\sum_\psi N_cQ_\psi^2\ln(Q^2/\mu^2)}
$$
in the one-loop leading-log form, with thresholds when a fermion mass is crossed. This is the QED half of [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html).

**Quark loops in the photon self-energy.** Each quark contributes $N_cQ_f^2$ times the elementary fermion-loop function. The colour factor $N_c=3$ multiplies each quark's charge square; the three leptons contribute their charges without colour. The total coefficient $8$ is what enters $2\pi\alpha_u$'s running and the QED part of the mixed one-loop article.

**Radiative corrections to colour processes.** A hard quark–gluon amplitude receives loops of quarks and gluons; the QCD correction is of order $\alpha_s/\pi$ and can be larger than the QED correction at high scales. Mixed diagrams with both a gluon and a photon attached exist through separate vertices on the same fermion line; there is no mixed local vertex. For an observable with external electric charge, the QED correction is included; for a colour-only observable, the QED correction enters only through fermion loops.

**Renormalisation scale and scheme.** The radiative corrections are finite after the counterterms of [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html); the coupling definitions and subtraction scheme fix the finite parts. The physical anomalous moment and cross-sections are scheme-independent when expressed in terms of $2\pi\alpha_u$ and masses.

## Checks

**Positronium ground-state energy.** $E_1=-m_e(2\pi\alpha_u)^{2}/4\simeq-2.222\times10^{-28}$, using $\alpha_u\simeq1/861.023$ and $m_e\simeq1.6698\times10^{-23}$.

**Thomson limit.** $\sigma_T=8\pi\alpha_u^{2}/(3m_e^2)\simeq4.054\times10^{40}$ in Planck areas (laboratory value $0.665\times10^{-24}\ \mathrm{cm}^2$), the standard value.

**Anomalous moment.** $a_e=\alpha_u\simeq1.161\times10^{-3}$ at one loop, with $\alpha_u=e^2/(\epsilon_0hc_0)=1/861.023$.

**Charge sum.** $\sum_\psi N_cQ_\psi^2=8$; $b_{\mathrm{em}}=32/3$.

**Absence checks.** No weak correction, no scalar exchange, no neutrino loop.

## Summary

At low energy QCD+QED binds $e_{+}e_{-}$ and hydrogen through the photon Coulomb potential and heavy quarks through the colour-Coulomb plus confining potential; the octet colour channel is repulsive. Compton scattering on an electron follows Klein–Nishina, and on a quark the same formula with the quark's mass and charge; higher-order photon–gluon emission adds $g_s e^2$ amplitudes. Radiative corrections include the one-loop anomalous magnetic moment $a_e=\alpha_u$ and the vacuum polarisation of the photon with coefficient $b_{\mathrm{em}}=32/3$ from the nine charged species. There is no weak or scalar contribution.

## Extended Review: Derivation, Limits, and Consistency

The article applies the category to bound states, Compton scattering, and radiative corrections. Colour-Coulomb binding produces colour-singlet hadrons, electromagnetic Coulomb binding produces positronium and hydrogen-like states, and the photon's abelian coupling gives Compton scattering and calculable radiative shifts.

The applications follow from the same two gauge interactions acting on nine charged Dirac species. In the perturbative short-distance regime the quark and gluon vertices produce jet-like radiation and the running of $\alpha_s$, while the photon produces electromagnetic radiation, Compton scattering, and pair production. The separation of the two couplings is meaningful because the photon couples to electric charge and the gluon to colour: the colour factor multiplies every gluon attachment, the charge $Q_f$ multiplies every photon attachment to a quark, and the lepton carries only electric charge. A process with both kinds of external leg factorises into a colour part and a charge part at tree level, with mixed loop corrections suppressed by the product of the couplings.

At the level of cross sections the calculation uses standard relativistic phase space and spin sums. The amplitude is expanded in the two couplings, squared, summed over final spins and colours, and averaged over initial spins and colours. Colour averaging brings factors of $1/N_c$ and $1/(N_c^2-1)$; colour traces use $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and the Casimirs $C_F=\tfrac43$ and $C_A=3$. Electric-charge factors appear as $Q_f$ at each photon vertex. The resulting cross sections reduce to QED results when the colour factor is set to one and to QCD results when photon attachments are deleted. The article records the normalisations so that factors of $2$, $3$, and $4/3$ are not lost between the two parents.

Bound states and infrared physics require a different organisation. Coulomb exchange between a colour triplet and antitriplet is attractive in the colour-singlet channel with coefficient $C_F=4/3$ and repulsive in the octet channel; electromagnetic exchange adds a smaller charge-dependent term. At short distances the non-relativistic expansion applies with velocity power counting in which the colour-Coulomb potential is leading order. At long distances confinement removes coloured states from the spectrum and replaces the perturbative potential by a linear term generated non-perturbatively. The photon remains dynamical at all distances, so positronium and hydrogen-like electromagnetic bound states coexist with colour-singlet hadrons. The article keeps these binding mechanisms separate rather than adding potentials without stating the regime.

Thermal and fluid applications use the same species list and couplings. At high temperature the plasma contains gluons, quarks, the photon, and three charged leptons, with equilibrium maintained by both interactions. Energy density, pressure, and entropy follow from the relativistic degeneracy count; at lower temperature the coloured sector confines into hadrons and the electromagnetic sector becomes a photon gas with occasional electron–positron pairs. Charge neutrality constrains electric chemical potentials, while colour neutrality constrains the colour charge of physical states. Because there is no weak interaction, net quark flavour numbers and net electric charge are separately conserved inputs; there is no weak conversion between them. Numerical tables follow from these conservation laws and the degeneracy count.

A practical application must state its accuracy and its regime. Tree-level partonic cross sections are leading order in both couplings; one-loop corrections bring logarithms of scale ratios and constants, and the mixed corrections are suppressed by $2\pi\alpha_u\alpha_s$ or $(2\pi\alpha_u)^{2}\alpha_s$. Bound-state calculations use the non-relativistic expansion in the velocity and resum the Coulomb exchange; thermal calculations use the relativistic gas approximation at temperatures well above the relevant masses and switch to a Boltzmann-suppressed gas below a mass threshold. In every case the expansion parameter must be displayed, because the two couplings and the mass ratios are very different in size and a result that is leading order in one may be higher order in the other.

Cross-category checks are particularly informative for applications. A purely electromagnetic process such as $e_{+}e_{-}\to\mu_{+}\mu_{-}$ must reproduce the QED result with no colour factor, while a coloured process such as $q\bar q\to gg$ must reproduce the QCD result with the photon deleted. A mixed process such as $q\bar q\to g\gamma$ must factorise into a colour factor and a charge factor at tree level. The article's normalisations can therefore be checked by taking either coupling to zero and comparing with the appropriate parent article. If the limit does not reproduce the parent, the error is in the colour trace, the charge normalisation, or the phase-space convention, not in the new physics.

For a heavy quark–antiquark pair the short-distance potential is colour-Coulomb with coefficient $C_F=4/3$ in the singlet channel and a repulsive octet channel; the electromagnetic potential adds $Q_1Q_2\alpha_u/r$. The non-relativistic bound-state energy is obtained from the Schrödinger equation with these potentials at leading order, with relativistic and spin-dependent corrections in powers of the velocity. The photon's Compton scattering on a charged lepton or quark is the sum of the tree-level diagrams with the external photon attached to both fermion legs and the internal fermion propagator; gauge invariance of the sum is guaranteed by the Ward identity. For a quark the amplitude carries a colour factor only when gluons are also exchanged; for a colour-singlet composite the low-energy Compton amplitude is governed by the total charge and the electric polarisability. Radiative corrections are expanded in $2\pi\alpha_u$ and $\alpha_s$; the electromagnetic correction to a purely colour process is suppressed by $2\pi\alpha_u/\alpha_s$, while the colour correction to a purely electromagnetic process vanishes for colour-singlet external states except through virtual coloured loops. The bound-state and scattering calculations therefore use the same vertices and propagators, with the bound-state wave function or the composite matrix element supplying the non-perturbative input when the colour coupling is strong.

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

1. **Counting check.** The colour-Coulomb singlet coefficient is $C_F=4/3$; the octet channel is repulsive. The electromagnetic potential adds $Q_1Q_2\alpha_u/r$ with the charges of the constituents. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: colour binding disappears and only electromagnetic bound states remain. Set $e=0$: positronium-like electromagnetic binding disappears and only colour singlets remain. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The bound-state corner is developed in [The Non-Relativistic Corner](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html) and [The Colour Coulomb Potential](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html); the scattering amplitudes are in [The Tree Amplitudes](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Applications of QCD+QED: The Parton Model, Jets and Hadron Structure](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html) — the high-energy companion.
- [The Non-Relativistic Corner of QCD+QED](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html) — positronium and colour–Coulomb.
- [The Colour–Coulomb Potential at N=3](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html) — the singlet and octet potentials.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the beta functions behind the running.
- [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html) — the renormalisation used in the radiative corrections.
