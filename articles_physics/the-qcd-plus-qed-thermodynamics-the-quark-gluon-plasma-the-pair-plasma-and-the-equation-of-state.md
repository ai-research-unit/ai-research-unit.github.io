# __The QCD+QED Thermodynamics: The Quark-Gluon Plasma, the Pair Plasma and the Equation of State__

----> <a href="../articles_physics_simplified/the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** At finite temperature QCD+QED has two characteristic regimes: the quark–gluon plasma at $T\gtrsim\Lambda_{\mathrm{QCD}}$ (quarks and gluons deconfined, with the photon and charged leptons also present), and the pair plasma at $T\sim m_e$ (electrons, positrons and photons in equilibrium, with leftover hadrons/leptons depending on $T$). The equation of state is fixed by the field content: 18 bosonic degrees of freedom (16 gluon + 2 photon) and 84 fermionic degrees of freedom (72 quark + 12 charged lepton), giving the massless Ste­fan–Boltzmann coefficient $g_*=18+\tfrac78\cdot84=91.5$. There is no weak, scalar or neutrino contribution.

**The one-line statement.** Count the retained degrees of freedom: $g_* = 18 + \tfrac78\times84=91.5$ at high $T$; confinement at $T_c\sim4.9014\times10^{-21}\text{--}5.2282\times10^{-21}$; electron pair annihilation near $T\sim m_e$; no weak or scalar transition.

**Where this sits.** This is the thermodynamic reduction of [The QCD+QED Fluid](the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html), and the companion of [The Photon Gas and the Pair Plasma at Finite Temperature](the-photon-gas-and-the-pair-plasma-at-finite-temperature.html).

## The Degrees of Freedom

**At high temperature** ($T\gg$ all nine fermion masses, in particular $T\gg m_t$):
- Gluons: $8$ fields $\times2$ polarisations $=16$ bosonic.
- Photon: $1\times2=2$ bosonic.
- Quarks: $6$ flavours $\times3$ colours $\times2$ spins $\times2$ (particle/antiparticle) $=72$ fermionic.
- Charged leptons: $3$ species $\times2$ spins $\times2$ (particle/antiparticle) $=12$ fermionic.

Total:
$$
g_{\mathrm{bos}}=18,\qquad g_{\mathrm{ferm}}=72+12=84,
\qquad g_*=g_{\mathrm{bos}}+\frac78g_{\mathrm{ferm}}=18+\frac78\cdot84=18+73.5=91.5.
$$
There are no neutrinos, no $W/Z$ bosons (which would contribute nine bosonic states in the relativistic limit) and no scalar; the full Standard Model $g_*\simeq106.75$ is larger. The category's $91.5$ is the exact massless limit of the retained content.

**With chemical potentials.** In a plasma with net electric charge density and net quark number, each species has chemical potential $\mu_i$; electric charge neutrality requires
$$
\sum_f N_c Q_f n_f+\sum_\alpha Q_\alpha n_\alpha=0
$$
(with antiparticles included in $n_i$), and the net baryon/quark number density is fixed by the initial conditions. The chemical potentials are thermodynamic Lagrange multipliers for the conserved currents of the fluid; they are not new Lagrangian parameters.

## The Quark–Gluon Plasma

**Regime.** For $T\gtrsim T_c\simeq4.9014\times10^{-21}\text{--}5.2282\times10^{-21}$ (lattice QCD value; in this category the transition is a crossover for physical light quark masses, not a first-order transition as in pure Yang–Mills) quarks and gluons are deconfined and chiral symmetry is restored. The plasma is weakly coupled at $T\gg\Lambda_{\mathrm{QCD}}$ (asymptotic freedom) and becomes strongly coupled near $T_c$.

**Equation of state at high $T$.** For massless free quarks and gluons (plus photon and leptons), the pressure, energy density and entropy density are
$$
p=\frac{\pi^2}{90}g_*T^4,\qquad
\varepsilon=3p=\frac{\pi^2}{30}g_*T^4,\qquad
s=\frac{4p}{T}.
$$
With $g_*=91.5$ this is the ideal-gas limit with QCD+QED degrees of freedom. Interactions modify it: the QCD trace anomaly and the QED plasma corrections are expanded in $\alpha_s(T)$ and $\alpha(T)$; near $T_c$ lattice QCD is needed for the strong sector.

**Trace anomaly and lattice.** The interaction measure $\varepsilon-3p$ vanishes for a conformal massless gas and is nonzero in QCD because of the trace anomaly (the running of $g_s$ and the quark masses) and the confinement transition; the lattice computation of the equation of state uses the Wilson or staggered fermion action for the colour sector, with the photon included in the continuum/effective treatment. The colour sector's contribution to $\varepsilon-3p$ is proportional to $\beta(g_s)\langle G^2\rangle$ plus mass terms; the electromagnetic contribution is proportional to the QED beta function times $\langle F^2\rangle$, with the quark loops carrying both colour and charge.

**QED in the plasma.** The photon remains massless in the vacuum but is screened in the plasma: the Debye mass is $m_D^2=e^2(\sum_f N_cQ_f^2\,\partial n_f/\partial\mu_f+\cdots)$; the photon acquires a plasma frequency $\omega_p$ and the longitudinal mode is screened. Charged leptons (electron, muon, tau if $T>m_\alpha$) and quarks contribute to the screening; neutrinos would not (absent). The electromagnetic correction to the QGP equation of state is of order $\alpha/\alpha_s$ relative to the strong correction at the same scale.

## The Pair Plasma

**Regime.** At $T\sim m_e\simeq1.6698\times10^{-23}$, below the QCD scale so hadronic matter is confined, the gas consists of photons and electron–positron pairs. Muons with $m_\mu\simeq3.4539\times10^{-21}>m_e$ are non-relativistic and absent near $m_e$, and muon pairs appear only at higher $T\sim m_\mu$. Electrons and positrons are in thermal equilibrium with photons through $e_{+}e_{-}\leftrightarrow\gamma\gamma$ and Compton scattering.

**Equation of state.** With electrons and positrons relativistic ($T\gg m_e$) and photons, the effective degeneracy is
$$
g_{\mathrm{pair},*}=2\text{ (photon)}+\frac78\times4\text{ (}e_{\pm}\text{ spin 2)}=2+3.5=5.5.
$$
Electrons: spin 2 × particle/antiparticle 2 = 4; $\tfrac78\cdot4=3.5$; total $5.5$. If muons are also relativistic at $T\gg m_\mu$, add $\tfrac78\cdot4=3.5$ for each charged-lepton species; the three charged leptons add at most $10.5$ to $g_*$ in the relativistic limit. At $T\ll m_e$ the pairs annihilate and only the photon remains: $g_*\to2$; entropy is transferred to the photons, and the photon temperature falls as $T\propto1/a$ (with no neutrino sector to share entropy — absent here). The energy density at low $T$ is $\varepsilon=\pi^2T^4/15$, $p=\pi^2T^4/45$.

**Charge neutrality and residual charge.** If the universe/plasma has a net electric charge, the residual asymmetry is carried by electrons or protons/hadrons; in the category, charge neutrality is a constraint on the chemical potentials. There is no weak interaction to convert protons/neutrons or produce neutrinos, so the net quark number and net electric charge are fixed inputs; there is no $n\leftrightarrow p$ weak equilibrium.

**Vacuum pairs and Euler–Heisenberg.** Below $T\sim m_e$ the electron is non-relativistic and the low-energy photon interactions are described by the Euler–Heisenberg Lagrangian; thermal pair density is Boltzmann suppressed $n_{e_{\pm}}\propto(m_eT)^{3/2}e^{-m_e/T}$ down to the annihilation freeze-out around $T\sim m_e/20$.

## The Equation-of-State Table

| Regime | Temperature | Active content | $g_*$ (massless limit) |
|---|---|---:|---:|
| full QCD+QED | $T\gg m_t$ | 6 quarks, 3 leptons, gluon, photon | $91.5$ |
| QGP + leptons | $\Lambda_{\mathrm{QCD}}\ll T\ll m_t$ | 3–5 quarks, 3 leptons, gluon, photon | $<91.5$ with mass thresholds |
| QGP threshold | $T\sim T_c\sim4.9014\times10^{-21}\text{--}5.2282\times10^{-21}$ | confined hadrons vanish into QGP | crossover |
| hadron + photon gas | $m_\mu\ll T\ll\Lambda_{\mathrm{QCD}}$ | pions, kaons, photon (muons Boltzmann) | hadronic dof + 2 |
| pair plasma | $T\sim m_e$ | $e_{\pm}$ + photon (+ muons if $T\gtrsim m_\mu$) | $5.5$ (e_{\pm}+\gamma) |
| photon gas | $T\ll m_e$ | photon only | $2$ |

**Absence from the table.** No $W,Z$ threshold, no electroweak transition, no scalar/Higgs transition, no neutrino decoupling and no neutrino contribution to $g_*$. The only phase transition is the QCD confinement/chiral crossover (and the electron pair annihilation is a smooth crossover).

## Checks

**Degree-of-freedom count.** Bosons $16+2=18$; fermions $72+12=84$; $g_*=18+\tfrac78\cdot84=91.5$. Without weak bosons/scalars/neutrinos, $91.5$ is the high-$T$ limit.

**Massless thermodynamics.** For bosons $p=\pi^2gT^4/90$; for fermions $p=(7/8)\pi^2gT^4/90$; $\varepsilon=3p$; $s=4p/T$. At low $T$ with only the photon, $p=\pi^2T^4/45$, $\varepsilon=\pi^2T^4/15$.

**Pair plasma count.** Photon $2$ plus $e_{\pm}$ $4$ with $7/8$: $2+3.5=5.5$.

**Charge neutrality.** Enforced by the chemical potentials with the quark and lepton electric charges; no weak conversion.

**Absence checks.** No neutrino, weak boson or scalar contribution at any temperature; no electroweak transition.

## Summary

At high temperature QCD+QED is a quark–gluon plasma with the photon and charged leptons, with $g_*=18+\tfrac78\cdot84=91.5$ in the massless limit and an equation of state modified by the QCD trace anomaly near the confinement crossover $T_c\sim4.9014\times10^{-21}\text{--}5.2282\times10^{-21}$. At $T\sim m_e$ the system is an electron–positron–photon pair plasma with $g_*=5.5$; below $m_e$ the pairs annihilate and the photon gas remains with $g_*=2$. Electric charge neutrality and conserved quark number are imposed through chemical potentials. There is no weak, scalar or neutrino transition.

## Extended Review: Derivation, Limits, and Consistency

The thermodynamics article gives the equation of state across the two sectors: at high temperature a quark–gluon plasma coexists with a photon and charged-lepton pair plasma; at lower temperature the colour sector confines into a hadron gas and the electromagnetic sector becomes a photon gas with Boltzmann-suppressed pairs.

The applications follow from the same two gauge interactions acting on nine charged Dirac species. In the perturbative short-distance regime the quark and gluon vertices produce jet-like radiation and the running of $\alpha_s$, while the photon produces electromagnetic radiation, Compton scattering, and pair production. The separation of the two couplings is meaningful because the photon couples to electric charge and the gluon to colour: the colour factor multiplies every gluon attachment, the charge $Q_f$ multiplies every photon attachment to a quark, and the lepton carries only electric charge. A process with both kinds of external leg factorises into a colour part and a charge part at tree level, with mixed loop corrections suppressed by the product of the couplings.

At the level of cross sections the calculation uses standard relativistic phase space and spin sums. The amplitude is expanded in the two couplings, squared, summed over final spins and colours, and averaged over initial spins and colours. Colour averaging brings factors of $1/N_c$ and $1/(N_c^2-1)$; colour traces use $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and the Casimirs $C_F=\tfrac43$ and $C_A=3$. Electric-charge factors appear as $Q_f$ at each photon vertex. The resulting cross sections reduce to QED results when the colour factor is set to one and to QCD results when photon attachments are deleted. The article records the normalisations so that factors of $2$, $3$, and $4/3$ are not lost between the two parents.

Bound states and infrared physics require a different organisation. Coulomb exchange between a colour triplet and antitriplet is attractive in the colour-singlet channel with coefficient $C_F=4/3$ and repulsive in the octet channel; electromagnetic exchange adds a smaller charge-dependent term. At short distances the non-relativistic expansion applies with velocity power counting in which the colour-Coulomb potential is leading order. At long distances confinement removes coloured states from the spectrum and replaces the perturbative potential by a linear term generated non-perturbatively. The photon remains dynamical at all distances, so positronium and hydrogen-like electromagnetic bound states coexist with colour-singlet hadrons. The article keeps these binding mechanisms separate rather than adding potentials without stating the regime.

Thermal and fluid applications use the same species list and couplings. At high temperature the plasma contains gluons, quarks, the photon, and three charged leptons, with equilibrium maintained by both interactions. Energy density, pressure, and entropy follow from the relativistic degeneracy count; at lower temperature the coloured sector confines into hadrons and the electromagnetic sector becomes a photon gas with occasional electron–positron pairs. Charge neutrality constrains electric chemical potentials, while colour neutrality constrains the colour charge of physical states. Because there is no weak interaction, net quark flavour numbers and net electric charge are separately conserved inputs; there is no weak conversion between them. Numerical tables follow from these conservation laws and the degeneracy count.

A practical application must state its accuracy and its regime. Tree-level partonic cross sections are leading order in both couplings; one-loop corrections bring logarithms of scale ratios and constants, and the mixed corrections are suppressed by $\alpha\alpha_s$ or $\alpha^2\alpha_s$. Bound-state calculations use the non-relativistic expansion in the velocity and resum the Coulomb exchange; thermal calculations use the relativistic gas approximation at temperatures well above the relevant masses and switch to a Boltzmann-suppressed gas below a mass threshold. In every case the expansion parameter must be displayed, because the two couplings and the mass ratios are very different in size and a result that is leading order in one may be higher order in the other.

Cross-category checks are particularly informative for applications. A purely electromagnetic process such as $e_{+}e_{-}\to\mu_{+}\mu_{-}$ must reproduce the QED result with no colour factor, while a coloured process such as $q\bar q\to gg$ must reproduce the QCD result with the photon deleted. A mixed process such as $q\bar q\to g\gamma$ must factorise into a colour factor and a charge factor at tree level. The article's normalisations can therefore be checked by taking either coupling to zero and comparing with the appropriate parent article. If the limit does not reproduce the parent, the error is in the colour trace, the charge normalisation, or the phase-space convention, not in the new physics.

For a relativistic ideal gas the pressure is $P=g_*\pi^2T^4/90$ and the energy density is $\epsilon=g_*\pi^2T^4/30$ for bosons plus the corresponding Fermi-Dirac coefficient $7/8$ for fermions, where $g_*$ counts the relativistic degrees of freedom. The gluons contribute $2(N_c^2-1)=16$ bosonic states; the photon contributes $2$; the six quarks with three colours and particle-antiparticle degrees of freedom contribute $6\times3\times2\times2=72$ fermionic states before spin; the three charged leptons contribute $3\times2\times2=12$ fermionic states. The interaction pressure is a correction that is perturbative in $\alpha_s$ and $\alpha$ at high temperature and becomes non-perturbative near $\Lambda_{\mathrm{QCD}}$. At low temperature the confined phase is a gas of colour-singlet hadrons; below the pion mass it is dominated by photons with exponentially suppressed $e_{+}e_{-}$ pairs. The equation of state is continuous across the crossover region, but the relevant degrees of freedom change; the colour sector has a crossover or phase transition at $T\sim\Lambda_{\mathrm{QCD}}$, while the electromagnetic sector has no transition and only thresholds at lepton masses. Electric charge neutrality fixes the electron chemical potential relative to the photon; colour neutrality is automatically satisfied by the colour-singlet physical states. The pressure and energy density determine the expansion rate and sound speed of a homogeneous plasma, with the two couplings entering through the interaction corrections and the running.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The weak-coupling limit is the first test: at high momentum transfer, $\alpha_s$ is small enough for perturbation theory, and $\alpha$ is even smaller. The ratio $\alpha/\alpha_s$ is numerically small in the perturbative regime, so purely electromagnetic corrections are suppressed relative to colour ones for coloured processes, while purely electromagnetic processes have no colour counterpart. The article must state where this hierarchy fails: near $\Lambda_{\mathrm{QCD}}$, $\alpha_s$ becomes order one and the quark-gluon description breaks down, whereas $\alpha$ remains small and the photon description survives into the confined phase.

The second test is colour-singlet projection. Physical asymptotic states in the confined phase carry zero colour, so amplitudes with coloured external quarks or gluons are partonic building blocks that must be convolved with fragmentation or parton distribution functions. The photon, being colour-neutral, can appear as an external state directly. Electromagnetic charge is a superselection quantum number: physical states can carry nonzero electric charge, and the photon couples to it at long range. This asymmetry explains why the photon appears in asymptotic states while the gluon does not.

The third test is thresholds and higher-order corrections. Every charged fermion mass sets a threshold in the electromagnetic vacuum polarisation, and every quark mass sets a threshold in the colour running once the scale is above confinement. One-loop running is only the leading-log approximation; at two loops the coefficients become scheme-dependent and matching at thresholds requires finite constants. The article marks which numbers are leading-order corner values and which are exact structural statements.

### Worked Checks and Exercises

1. **Counting check.** At high temperature the relativistic degrees of freedom count gluons (16 bosonic), photon (2 bosonic), six quark flavours (72 fermionic including colour and particle-antiparticle), and three charged leptons (12 fermionic). The pressure and energy density follow from the standard $g_*$ formulas plus interaction corrections. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** At low temperature the coloured sector is replaced by a hadron gas and the electromagnetic sector by a photon gas with suppressed pairs; the equation of state must match the high-temperature one across the crossover through the appropriate degrees-of-freedom change. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The thermodynamic content follows from the species count in [The Content and Coefficients](the-content-and-coefficients-of-qcd-plus-qed-nine-vectors-nine-charged-fermions-and-twelve-parameters.html) and the fluid description in [The Fluid of QCD+QED](the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html). The photon gas limit is in [The Photon Gas and the Pair Plasma](the-photon-gas-and-the-pair-plasma-at-finite-temperature.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Thermodynamics of QCD: The Quark-Gluon Plasma and the Equation of State](../articles_physics/the-qcd-thermodynamics-the-quark-gluon-plasma-the-confinement-transition-and-the-equation-of-state.html) — the QGP parent.
- [The QCD+QED Fluid](the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html) — the fluid derivation.
- [The Photon Gas and the Pair Plasma at Finite Temperature](the-photon-gas-and-the-pair-plasma-at-finite-temperature.html) — the QED thermal regime.
- [The Strong-Coupling Corner of QCD+QED](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html) — the confinement transition.
