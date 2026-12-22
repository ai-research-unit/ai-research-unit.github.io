# __The Photon Gas and the Pair Plasma at Finite Temperature__

----> <a href="../articles_physics_simplified/the-photon-gas-and-the-pair-plasma-at-finite-temperature_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** In QCD+QED the electromagnetic sector at finite temperature is a photon gas, and when $T$ is comparable to or above the electron mass it becomes an electron–positron–photon pair plasma. The photon gas has two bosonic degrees of freedom, $\rho_\gamma=\pi^2T^4/15$ and $p_\gamma=\rho_\gamma/3$; the relativistic pair plasma adds the four $e_{\pm}$ states (two spins each for particle and antiparticle) with the Fermi–Dirac factor $\tfrac78$, giving a total of $g_*=2+\tfrac78\cdot4=\tfrac{11}{2}$ effective bosonic degrees of freedom at $T\gg m_e$ (below the muon and hadronic thresholds). Charge neutrality fixes $\mu_{e_{+}}=-\mu_{e_{-}}$; pair creation/annihilation $\gamma\gamma\leftrightarrow e_{+}e_{-}$ maintains equilibrium. There are no neutrinos (the weak sector is deleted), so the plasma is purely electromagnetic plus, at higher $T$, quarks and gluons.

**The one-line statement.** Photon gas: $g=2$, $\rho=\pi^2T^4/15$, $p=\rho/3$; $e_{\pm}\gamma$ pair plasma: $g_*=11/2$ for $T\gg m_e$, charge neutral, equilibrium via $\gamma\gamma\leftrightarrow e_{+}e_{-}$; no neutrino component.

**Where this sits.** This is the finite-temperature counterpart of [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html), and it details the pair-plasma part of [The QCD+QED Fluid](the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html). It is the QCD+QED version of the Standard Model photon/neutrino gas articles, with neutrinos deleted.

## The Photon Gas

**Distribution and pressure.** For a massless photon with two polarisation states and zero chemical potential (photons are their own antiparticles, $\mu_\gamma=0$),
$$
n_\gamma=\frac{2\zeta(3)}{\pi^2}T^3,
\qquad
\rho_\gamma=\frac{\pi^2}{15}T^4,
\qquad
p_\gamma=\frac{\rho_\gamma}{3}=\frac{\pi^2}{45}T^4,
\qquad
s_\gamma=\frac{4\rho_\gamma}{3T}=\frac{4\pi^2}{45}T^3.
$$
The energy density follows from the Bose–Einstein integral with $g=2$:
$$
\rho_\gamma=g\int\frac{\mathrm d^3k}{(2\pi)^3}\frac{k}{e^{k/T}-1}
=2\cdot\frac{\pi^2}{30}T^4=\frac{\pi^2}{15}T^4.
$$
This is the blackbody radiation of the photon; it is the $T\to0$ (below $m_e$) limit of the electromagnetic sector when no charged particles are active.

**Photon number and entropy.** $n_\gamma\simeq60.5\,T^3$; the entropy density is $s_\gamma=\tfrac{4\pi^2}{45}T^3$. The photon chemical potential is zero because photon number is not conserved (the electromagnetic interactions $e_{+}\!e_{-}\leftrightarrow\gamma\gamma$ and $\gamma\gamma\leftrightarrow e_{+}e_{-}$ change photon number freely). There is no photon self-interaction and no photon mass; the photon remains one of the two lightest degrees of freedom at all temperatures.

**At low $T$.** For $T\ll m_e$, the electron/positron are Boltzmann suppressed ($n_{e}\propto(m_eT)^{3/2}e^{-m_e/T}$), the photon gas is essentially blackbody radiation, and the effective degrees of freedom are $g_*=2$; the Euler–Heisenberg interaction between photons is an irrelevant operator suppressed by $T^4/m_e^4$ (its contribution to the pressure is $\sim\alpha^2T^8/m_e^4$).

## The Pair Plasma

**Content.** At temperatures above or around $m_e$ ($T\gtrsim m_e$), the electron–positron pairs are abundant: the plasma is $e_{+},e_{-},\gamma$ (plus, at $T\gtrsim m_\mu$, muons; at $T\gtrsim\Lambda_{\mathrm{QCD}}$, quarks and gluons; at $T\gtrsim m_\tau$, tauons). In the range $m_e\ll T\ll m_\mu$ the only active charged particles are $e_{\pm}$.

**Equilibrium and charge neutrality.** The reactions $\gamma\gamma\leftrightarrow e_{+}e_{-}$ and $e_{+}e_{-}\leftrightarrow\gamma\gamma$ are electromagnetic and maintain chemical equilibrium. Charge neutrality requires
$$
n_{e_{-}}-n_{e_{+}}=0\quad(\text{net charge zero}),
\qquad
\mu_{e_{-}}+\mu_{e_{+}}=0\quad(\text{pair chemical potential}).
$$
At zero net charge, $\mu_{e_{-}}=\mu_{e_{+}}=0$ solves the equilibrium condition; if a net charge density is imposed, a chemical potential shifts the difference.

**Distribution functions.** With $E=\sqrt{p^2+m_e^2}$ and $\mu=0$,
$$
n_{e_{-}}=n_{e_{+}}=2\int\frac{\mathrm d^3p}{(2\pi)^3}\frac{1}{e^{E/T}+1},
\qquad
\rho_{e_{\pm}}=2g_s\int\frac{\mathrm d^3p}{(2\pi)^3}\frac{E}{e^{E/T}+1},
$$
where the factor 2 is spin; the particle and antiparticle each contribute, and the total fermionic degeneracy is $g_f=4$ (2 spin × 2 charge states).

**Relativistic limit $T\gg m_e$.** The massless Fermi–Dirac integrals give
$$
\rho_{e_{\pm}}=\frac78\cdot g_f\cdot\frac{\pi^2}{30}T^4
=\frac78\cdot4\cdot\frac{\pi^2}{30}T^4
=\frac{7\pi^2}{60}T^4,
\qquad
p_{e_{\pm}}=\frac{\rho_{e_{\pm}}}{3}.
$$
Adding the photon:
$$
\rho_{\mathrm{tot}}=\frac{\pi^2}{15}T^4+\frac{7\pi^2}{60}T^4
=\frac{11\pi^2}{60}T^4,
\qquad
p_{\mathrm{tot}}=\frac{\rho_{\mathrm{tot}}}{3},
$$
so the effective bosonic degrees of freedom are
$$
g_*=2+\frac78\cdot4=2+\frac72=\frac{11}{2}=5.5.
$$
The entropy density is $s_{\mathrm{tot}}=\tfrac{4\rho_{\mathrm{tot}}}{3T}=\tfrac{11\pi^2}{45}T^3$.

**Below $T\ll m_e$.** The pair density is exponentially suppressed:
$$
n_{e_{\pm}}\simeq 2\left(\frac{m_eT}{2\pi}\right)^{3/2}e^{-m_e/T}\quad(T\ll m_e),
$$
and the plasma reduces to the pure photon gas. At $T\sim m_e$ the transition is a smooth crossover (the electron mass is fixed; there is no phase transition, just Boltzmann suppression), with $g_*$ interpolating from $11/2$ to $2$. The pair plasma at $T\sim$ few $\times10^{-23}$ is the relevant setting for primordial-like pair equilibrium in this theory — but there is no weak interaction and no neutrinos, so there is no neutrino decoupling and no big-bang nucleosynthesis weak freeze-out.

**Higher thresholds.** At $T\gtrsim m_\mu\simeq3.431\times10^{-21}$ the muon pairs join ($g_f$ adds 4 states), then at $T\gtrsim m_\pi,\Lambda_{\mathrm{QCD}}$ the hadrons/quarks-and-gluons join, and at $T\gtrsim m_\tau$ the tauons. In this article the pair plasma is the electromagnetic $e_{\pm}\gamma$ plasma; the full QCD+QED equation of state including the quark–gluon plasma is in [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html).

## The Plasma Table

| Component | Degeneracy | Distribution | $\rho$ (massless) | $g_*$ contribution |
|---|---:|---|---|---:|
| Photon | 2 (boson) | Bose–Einstein, $\mu=0$ | $\pi^2T^4/15$ | 2 |
| $e_{+}e_{-}$ pairs ($T\gg m_e$) | 4 (2 spin × 2 charge) | Fermi–Dirac, $\mu=0$ | $7\pi^2T^4/60$ | $7/8\times4=7/2$ |
| Total ($T\gg m_e$) | 2 boson + 4 fermion | — | $11\pi^2T^4/60$ | $11/2=5.5$ |
| Total ($T\ll m_e$) | 2 boson | — | $\pi^2T^4/15$ | 2 |
| Muons ($T\gtrsim m_\mu$) | 4 | Fermi–Dirac | adds $7\pi^2T^4/60$ | $+7/2$ |
| Quarks/gluons ($T\gtrsim\Lambda_{\mathrm{QCD}}$) | colour × flavour × spin | Bose/Fermi | QGP (see thermodynamics article) | large |

**Absence.** No neutrinos: there is no weak interaction, no neutrino decoupling, no neutrino chemical potential. No $W$ or $Z$ bosons. No scalar (Higgs) contribution to the plasma degrees of freedom. No weak freeze-out or neutron beta decay (the neutron is stable under QCD+QED).

## Checks

**Photon gas.** $g=2$; $\rho_\gamma=\pi^2T^4/15$; $p_\gamma=\rho_\gamma/3$; $n_\gamma=2\zeta(3)T^3/\pi^2$; $s_\gamma=4\pi^2T^3/45$; $\mu_\gamma=0$.

**Pair plasma.** $e_{\pm}$ degeneracy $g_f=4$; relativistic $\rho_{e_{\pm}}=\tfrac78\cdot4\cdot\pi^2T^4/30=7\pi^2T^4/60$; total $g_*=2+\tfrac78\cdot4=11/2$; charge neutrality $\mu_{e_{-}}=-\mu_{e_{+}}$ and zero net charge gives $\mu=0$; Boltzmann suppression $e^{-m_e/T}$ below $m_e$.

**Threshold continuity.** As $T$ crosses $m_e$ the pressure and energy interpolate smoothly; no phase transition, only the change in effective degrees of freedom. $g_*$ drops from $11/2$ to $2$ as $T$ decreases through $m_e$.

**Absence checks.** No neutrino component ($g_{\jmath}=0$); no weak bosons; no Higgs/scalar; no weak freeze-out or beta decay. The only active electromagnetic charge carriers at $m_e\ll T\ll m_\mu$ are $e_{\pm}$; at higher $T$, muons, then hadrons/QGP.

## Summary

At finite temperature the electromagnetic sector of QCD+QED is a photon gas with $g=2$, $\rho_\gamma=\pi^2T^4/15$, $p_\gamma=\rho_\gamma/3$ and zero chemical potential. For $T\gtrsim m_e$ it becomes an $e_{+}e_{-}\gamma$ pair plasma with charge neutrality $\mu_{e_{+}}=-\mu_{e_{-}}$ (zero at zero net charge) and equilibrium via $\gamma\gamma\leftrightarrow e_{+}e_{-}$; in the relativistic limit $T\gg m_e$ the fermions add $\tfrac78\cdot4$ and the total is $g_*=11/2$, $\rho=11\pi^2T^4/60$, $p=\rho/3$. Below $T\ll m_e$ the pairs are Boltzmann suppressed and only the photon gas remains; above muon/hadronic thresholds further species join. There are no neutrinos, weak bosons or Higgs contributions to the plasma.

## Extended Review: Derivation, Limits, and Consistency

At finite temperature the electromagnetic sector is a photon gas; above $T\sim m_e$ it becomes an electron–positron–photon pair plasma with $g_*=2+\tfrac78\cdot4=\tfrac{11}{2}$ below the muon and hadronic thresholds. The photon gas has $g=2$, $\rho_\gamma=\pi^2T^4/15$, $p_\gamma=\rho_\gamma/3$; charge neutrality fixes $\mu_{e_{+}}=-\mu_{e_{-}}$ and $\gamma\gamma\leftrightarrow e_{+}e_{-}$ maintains equilibrium. No neutrinos are present.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $\alpha$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

For a massless boson with two polarisations and zero chemical potential the distribution is $n(k)=1/(e^{k/T}-1)$, giving $\rho_\gamma=\pi^2T^4/15$ and $p_\gamma=\rho_\gamma/3$. Adding relativistic electrons and positrons with two spins each and particle-antiparticle degrees of freedom gives four fermionic states; the Fermi–Dirac pressure is $7/8$ of the bosonic result for the same number of states, so the pair plasma contributes $\tfrac78\cdot4=3.5$ effective bosonic degrees of freedom and the total is $g_*=2+3.5=5.5=11/2$. Electric charge neutrality requires the net electron number density to vanish, which sets the chemical potentials $\mu_{e_{+}}=-\mu_{e_{-}}$; photon chemical potential is zero. In equilibrium the reaction $\gamma\gamma\leftrightarrow e_{+}e_{-}$ keeps the pair density at its thermal value when $T\gtrsim m_e$; at lower $T$ the pair density is exponentially suppressed by $e^{-m_e/T}$ and the plasma reduces to a photon gas. At higher $T$ the muon joins at $T\sim m_\mu$, and around $\Lambda_{\mathrm{QCD}}$ quarks and gluons appear as additional relativistic species; the electromagnetic pair plasma calculation is the low-temperature part of the full QCD+QED thermodynamics. Because the weak sector is deleted there are no neutrinos, no weak equilibrium reactions, and no neutrino chemical potential; the plasma is purely electromagnetic at these temperatures.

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

The second test is the small-parameter hierarchy. In QCD+QED there are two couplings, $\alpha_s$ and $\alpha$, and several mass ratios such as $m_e/m_\mu$, $m_e/\Lambda_{\mathrm{QCD}}$, and $m_Q/\Lambda_{\mathrm{QCD}}$. A corner expansion must specify which ratio is small. In the perturbative high-energy corner $\alpha_s$ and $\alpha$ are both small; in the non-relativistic corner the velocity is small while $\alpha_s$ may be order one at the binding scale; in the decoupling corner $E/M$ is small and the coupling at $M$ is perturbative if $M$ is heavy enough. Confusing these hierarchies is the most common source of overstatement.

The third test is symmetry and anomaly content of the effective theory. Integrating out a heavy fermion can generate local operators such as the Euler–Heisenberg four-photon term or higher-dimension colour operators, but it cannot change the gauge group or the anomaly coefficient of retained massless fields. Anomaly matching requires the effective theory to reproduce the full anomaly of the light content; the Wess–Zumino–Witten term in the hadronic theory is the classic example. The article states where anomaly matching fixes a coefficient and where a non-perturbative matrix element remains an input.

### Worked Checks and Exercises

1. **Counting check.** The photon gas has $g=2$ and $\rho=\pi^2T^4/15$; the relativistic $e_{\pm}$ pair plasma adds four fermionic states with factor $7/8$, giving $g_*=11/2$ and $\rho=(\pi^2/15)g_*T^4$ in the ideal-gas approximation. Charge neutrality sets $\mu_{e_{+}}=-\mu_{e_{-}}$. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Below $T\ll m_e$ the pairs are Boltzmann suppressed and the plasma is a photon gas with $g_*=2$. Above $m_\mu$ the muon adds two more fermionic states and the effective count increases; above $\Lambda_{\mathrm{QCD}}$ the coloured plasma adds quarks and gluons. No neutrino states appear at any temperature. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The article is the finite-temperature electromagnetic part of [The Thermodynamics of QCD+QED](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html) and details [The Fluid of QCD+QED](the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html). The decoupling of the electron is in [The Decoupling Corner](the-decoupling-corner-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Photon Gas and the Pair Plasma: Two Statistics and One Temperature](../articles_physics/the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.html) — the QED parent.
- [The QCD+QED Thermodynamics](the-qcd-plus-qed-thermodynamics-the-quark-gluon-plasma-the-pair-plasma-and-the-equation-of-state.html) — the full equation of state.
- [The QCD+QED Fluid](the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html) — the fluid equations.
- [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html) — Euler–Heisenberg at low $T$.
