# __The QCD+QED Fluid: The Gluon, Quark, Photon and Charged-Lepton Charts and the Multi-Fluid Rule__

----> <a href="../articles_physics_simplified/the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The fluid description of QCD+QED is a multi-fluid system with four types of chart: the gluon fluid (colour current), the quark fluid (colour and electric current), the photon fluid (electric current), and the charged-lepton fluid (electric current). Each component has its own energy-momentum tensor, charge current and (for colour) colour current. The multi-fluid rule: the total energy-momentum tensor is the sum of the components and is conserved; the electric current is the sum of the charged components and is conserved; the colour current is covariantly conserved with the gluon contribution included. There are no scalar, weak or neutrino charts because those fields do not exist in the category.

**The one-line statement.** Four charts — gluon, quark, photon, charged lepton — with conserved total stress-energy, conserved total electric current, and covariantly conserved colour current; exchanges redistribute stress-energy and charge among charts but not their totals.

**Where this sits.** This follows the field-level description of [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) and the classical solutions of [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html). The thermodynamic reduction is in [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html).

## The Four Charts

| Chart | Field content | Spin | Colour rep. | Electric charge | Conserved current(s) |
|---|---|---|---|---|---|
| Gluon | 8 gauge fields $G_{a,\imath}$ | 1 | adjoint $\mathbf8$ | 0 | colour current (with quarks) |
| Quark | 6 Dirac flavours $q_f$ + $\bar q_f$ | 1/2 | triplet $\mathbf3$ | $Q_f=+\tfrac23,-\tfrac13$ | colour, electric, quark number |
| Photon | 1 gauge field $A_{\imath}$ | 1 | singlet $\mathbf1$ | 0 | electric current (with fermions) |
| Charged lepton | 3 Dirac species $\ell_\alpha$ + $\bar\ell_\alpha$ | 1/2 | singlet $\mathbf1$ | $Q_\alpha=-1$ | electric current, lepton number |

**Absent charts.** No scalar chart (no scalar field), no weak chart (no $W,Z$), no neutrino chart (no neutrino). The total number of gauge fields is eight plus one; the number of charged fermion species is six plus three, each with its antiparticle.

## The Stress-Energy and Currents

**Total stress-energy.** The total energy-momentum tensor is the sum of gauge and fermion pieces:
$$
T_{\imath\jmath}
=\sum_{a}\left[-G_{a,\imath\rho}G_{a,\jmath,\rho}+\tfrac14(g^{-1})_{\imath\jmath}G_{a,\rho\sigma}G_{a,\rho\sigma}\right]
+\left[-F_{\imath\rho}F_{\jmath,\rho}+\tfrac14(g^{-1})_{\imath\jmath}F_{\rho\sigma}F_{\rho\sigma}\right]
+T_{\mathrm{quark},\imath\jmath}+T_{\mathrm{lepton},\imath\jmath},
$$
with the fermion pieces from the Dirac Lagrangians with their gauge-covariant derivatives. On shell, $\partial_{\imath} T_{\imath\jmath}=0$: total energy and momentum are conserved. Individual charts exchange stress-energy through the couplings $g_s$ and $e$; only the sum is conserved.

**Electric current.** The total electric current is
$$
J_{\mathrm{em},\imath}
=\sum_f Q_f\,\bar q_f\mathbf{g}_{\imath} q_f
+\sum_\alpha Q_\alpha\,\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha,
\qquad \partial_{\imath} J_{\mathrm{em},\imath}=0.
$$
The gluon and photon carry no electric charge themselves; the photon chart's field equation has the total fermion electric current as source, and the photon stress-energy carries the field energy of that current's field. The electric current is conserved globally, so the total electric charge is a superselection quantum.

**Colour current.** The colour current of the quarks is
$$
J_{a,\imath}=\sum_f\bar q_f\mathbf{g}_{\imath} T_{a} q_f,
$$
and the gluon field equation has $J_{a,\imath}$ (plus gauge-field self-interaction terms) as source:
$$
D_{\jmath} G_{a,\jmath\imath}=g_s J_{a,\imath}+\text{(gauge-fixing)}.
$$
The covariant conservation $D_{\imath} J_{a,\imath}=0$ holds when the gluon contribution is included; the colour current alone is not conserved in the ordinary sense because the gluon carries colour. On the fluid level, colour charge is not a globally conserved total (confinement means only colour-singlet states exist asymptotically), but the local covariant conservation equation holds.

**Quark number and lepton number.** Within the category the six quark flavours have conserved quark number (baryon number in the hadronic phase) and the three charged leptons have conserved total lepton number; these currents are not gauged and not coupled to a gauge boson, but they are conserved at the classical and quantum level in perturbation theory. They enter the thermodynamics as chemical potentials.

## The Multi-Fluid Rule

**Rule 1: add the stress-energy.** The total stress-energy is the sum of the gluon, quark, photon and charged-lepton parts; the equations of motion of each part contain source terms from the others such that the divergence of the sum vanishes.

**Rule 2: add the currents.** The electric current is the sum of the quark and charged-lepton pieces; the photon couples to this sum with strength $e$. The colour current is the sum of the quark and gluon pieces; the gluon couples to the sum with strength $g_s$. No photon–gluon mixing term exists, so the two currents never source each other directly; they interact only through the shared charged quarks.

**Rule 3: separate velocities, common conservation.** In the kinetic/multi-fluid description each chart has its own flow velocity or distribution function: $f_g(x,p)$ for gluons, $f_{q_f}(x,p)$ for quarks, $f_\gamma(x,p)$ for photons, $f_{\ell_\alpha}(x,p)$ for charged leptons. The moments give each chart's $T_{i,\imath\jmath}$ and currents; collisions and gauge interactions transfer energy-momentum and charge between charts, with total $T_{\imath\jmath}$ and total $J_{\mathrm{em},\imath}$ conserved. The colour current's covariant conservation involves the gluon field, not a sum over independent conserved colour charges.

**Rule 4: charges fix the coupling matrix.** The electric coupling of chart $i$ is $eQ_i$ with $Q_g=Q_\gamma=0$, $Q_{q_f}=+\tfrac23$ or $-\tfrac13$, $Q_{\ell_\alpha}=-1$. The colour coupling is $g_sT_{a}$ for quarks and the adjoint coupling for gluons; photons and leptons have no colour coupling. These couplings are the same parameters $e$ and $g_s$ as in the Lagrangian; no new fluid parameter appears.

**Rule 5: no chart for deleted fields.** There is no scalar fluid (no scalar field), no weak fluid (no $W,Z$), no neutrino fluid (no neutrino). The four charts exhaust the field content.

## Fluid Equations in Terms of the Distribution Functions

For each species, the Boltzmann equation in the presence of the fields is
$$
p_{\imath}\partial_{\imath} f_i+C_i[f]=S_i[f_g,f_q,f_\gamma,f_\ell],
$$
where $C_i$ collects the collisions (including $2\to2$ scattering and annihilation) and $S_i$ collects the coherent field-force terms (the Lorentz force for charged species, the Wong colour force for quarks). The moments
$$
T_{i,\imath\jmath}=\int\frac{\mathrm d^3p}{(2\pi)^3p_{0}}\,p_{\imath} p_{\jmath} f_i,\qquad
J_{i,\imath}=\int\frac{\mathrm d^3p}{(2\pi)^3p_{0}}\,p_{\imath} q_i f_i
$$
satisfy the multi-fluid conservation laws.

**Perfect-fluid limit.** If each chart is in local equilibrium with common temperature and chemical potentials, the charts combine into a single perfect fluid with
$$
T_{\imath\jmath}=(\varepsilon+p)u_{\imath} u_{\jmath}-pg_{\imath\jmath},
$$
where $\varepsilon$ and $p$ are sums over charts, and the electric current is $J_{\mathrm{em},\imath}=\sum_i q_i n_i u_{\imath}$ in the common rest frame. The equation of state is the subject of [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html).

**Colour fluid.** The gluon and quark colour currents obey the covariant conservation law and the Yang–Mills equation; in the fluid limit the colour field can be described by a colour conductivity or by the gluon distribution, with the non-abelian self-interaction supplying the triple and quartic couplings. Because colour is confined, the asymptotic colour current vanishes for colour-singlet states; locally in a plasma it fluctuates and is screened at the Debye scale.

## Checks

**Total electric charge.** Conserved because $\partial_{\imath} J_{\mathrm{em},\imath}=0$; the quark contribution carries fractional charges with colour multiplicity, the lepton contribution integer $-1$.

**Total energy-momentum.** Conserved because the Lagrangian is invariant under spacetime translations; the sum over all four charts is necessary, individual charts exchange stress-energy.

**Colour conservation.** $D_{\imath} J_{a,\imath}=0$ involves the gluon field; the colour current is not globally conserved as a total because gluons carry colour and only colour-singlet asymptotic states exist.

**Absence checks.** No scalar, weak or neutrino chart; no photon–gluon mixing term; no chart carries an electric charge other than the quark and charged-lepton charges.

**Coupling matrix.** $Q_g=Q_\gamma=0$; $Q_{q_f}\in\{+\tfrac23,-\tfrac13\}$; $Q_{\ell_\alpha}=-1$; colour coupling only for quarks and gluons.

## Summary

The QCD+QED fluid has four charts — gluon, quark, photon and charged lepton — each with its stress-energy tensor and currents. The total stress-energy and the total electric current are sums of the chart contributions and are conserved; the colour current is covariantly conserved together with the gluon field. The multi-fluid rule adds the stress-energy and currents, allows separate flow velocities and interactions that redistribute energy and charge, and uses only the two couplings $g_s$ and $e$ and the fixed charges. No scalar, weak or neutrino chart exists.

## Extended Review: Derivation, Limits, and Consistency

The fluid description treats the gluon, quark, photon, and charged-lepton components as separate interacting fluids with a multi-fluid rule: each component has its own stress tensor and current, and the total stress tensor is conserved because the interactions transfer energy and momentum between components. Colour neutrality and electric charge conservation constrain the physical mixture.

The applications follow from the same two gauge interactions acting on nine charged Dirac species. In the perturbative short-distance regime the quark and gluon vertices produce jet-like radiation and the running of $\alpha_s$, while the photon produces electromagnetic radiation, Compton scattering, and pair production. The separation of the two couplings is meaningful because the photon couples to electric charge and the gluon to colour: the colour factor multiplies every gluon attachment, the charge $Q_f$ multiplies every photon attachment to a quark, and the lepton carries only electric charge. A process with both kinds of external leg factorises into a colour part and a charge part at tree level, with mixed loop corrections suppressed by the product of the couplings.

At the level of cross sections the calculation uses standard relativistic phase space and spin sums. The amplitude is expanded in the two couplings, squared, summed over final spins and colours, and averaged over initial spins and colours. Colour averaging brings factors of $1/N_c$ and $1/(N_c^2-1)$; colour traces use $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and the Casimirs $C_F=\tfrac43$ and $C_A=3$. Electric-charge factors appear as $Q_f$ at each photon vertex. The resulting cross sections reduce to QED results when the colour factor is set to one and to QCD results when photon attachments are deleted. The article records the normalisations so that factors of $2$, $3$, and $4/3$ are not lost between the two parents.

Bound states and infrared physics require a different organisation. Coulomb exchange between a colour triplet and antitriplet is attractive in the colour-singlet channel with coefficient $C_F=4/3$ and repulsive in the octet channel; electromagnetic exchange adds a smaller charge-dependent term. At short distances the non-relativistic expansion applies with velocity power counting in which the colour-Coulomb potential is leading order. At long distances confinement removes coloured states from the spectrum and replaces the perturbative potential by a linear term generated non-perturbatively. The photon remains dynamical at all distances, so positronium and hydrogen-like electromagnetic bound states coexist with colour-singlet hadrons. The article keeps these binding mechanisms separate rather than adding potentials without stating the regime.

Thermal and fluid applications use the same species list and couplings. At high temperature the plasma contains gluons, quarks, the photon, and three charged leptons, with equilibrium maintained by both interactions. Energy density, pressure, and entropy follow from the relativistic degeneracy count; at lower temperature the coloured sector confines into hadrons and the electromagnetic sector becomes a photon gas with occasional electron–positron pairs. Charge neutrality constrains electric chemical potentials, while colour neutrality constrains the colour charge of physical states. Because there is no weak interaction, net quark flavour numbers and net electric charge are separately conserved inputs; there is no weak conversion between them. Numerical tables follow from these conservation laws and the degeneracy count.

A practical application must state its accuracy and its regime. Tree-level partonic cross sections are leading order in both couplings; one-loop corrections bring logarithms of scale ratios and constants, and the mixed corrections are suppressed by $2\pi\alpha_u\alpha_s$ or $(2\pi\alpha_u)^{2}\alpha_s$. Bound-state calculations use the non-relativistic expansion in the velocity and resum the Coulomb exchange; thermal calculations use the relativistic gas approximation at temperatures well above the relevant masses and switch to a Boltzmann-suppressed gas below a mass threshold. In every case the expansion parameter must be displayed, because the two couplings and the mass ratios are very different in size and a result that is leading order in one may be higher order in the other.

Cross-category checks are particularly informative for applications. A purely electromagnetic process such as $e_{+}e_{-}\to\mu_{+}\mu_{-}$ must reproduce the QED result with no colour factor, while a coloured process such as $q\bar q\to gg$ must reproduce the QCD result with the photon deleted. A mixed process such as $q\bar q\to g\gamma$ must factorise into a colour factor and a charge factor at tree level. The article's normalisations can therefore be checked by taking either coupling to zero and comparing with the appropriate parent article. If the limit does not reproduce the parent, the error is in the colour trace, the charge normalisation, or the phase-space convention, not in the new physics.

The total stress tensor is the sum of the gauge-field and fermion contributions; the divergence of each component's stress tensor equals the force density it receives from the other components, and the sum of the force densities vanishes by the field equations, so the total is conserved. A gluon–quark fluid exchanges energy and momentum through the colour interaction; a photon–charged-lepton fluid exchanges through the electromagnetic interaction; the quark participates in both exchanges because it carries both colour and electric charge. In the hot regime above $\Lambda_{\mathrm{QCD}}$ and the fermion masses, all species are relativistic and the fluid is described by a common temperature and velocity with separate chemical potentials for the conserved charges (net electric charge and net quark flavour numbers). Below the QCD scale the coloured components hadronise into a colour-singlet hadron fluid, while the photon and charged leptons remain as a coupled electromagnetic fluid; at low temperature the electrons and positrons annihilate and the photon fluid decouples. The multi-fluid rule forbids adding an arbitrary coupling between the components: the exchange terms are fixed by the underlying gauge couplings and the currents, and colour neutrality is imposed on the total fluid, not separately on the gluon component. The article's charts record the energy density, pressure, entropy, and number densities for each component in the regimes where the relativistic or non-relativistic approximation applies.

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

1. **Counting check.** The total stress tensor is the sum of gauge and fermion pieces, and its conservation follows from the field equations; the quark appears in both the colour and electric currents, while the photon does not enter the colour current. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set the colour coupling to zero: the gluon and quark fluids decouple from the colour exchange, leaving a QED fluid of charged species plus a free colour multiplicity. Set the electric coupling to zero: the photon and lepton fluids decouple, leaving the colour fluid. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The fluid equations follow from [The Field Equation](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) and are applied in [The Thermodynamics of QCD+QED](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html) and [The Photon Gas and the Pair Plasma](the-photon-gas-and-the-pair-plasma-at-finite-temperature.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Fluid of QCD](../articles_physics/the-qcd-fluid-the-gluon-quark-and-condensate-charts-and-the-multi-fluid-rule.html) — the colour fluid parent.
- [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) — the field equations behind the fluid.
- [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html) — the equilibrium reduction.
- [The Photon Gas and the Pair Plasma at Finite Temperature](the-photon-gas-and-the-pair-plasma-at-finite-temperature.html) — the QED fluid at finite temperature.
