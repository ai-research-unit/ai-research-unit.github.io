# __The Decoupling Corner of QCD+QED: The Electron Threshold and the QCD Scale__

----> <a href="../articles_physics_simplified/the-decoupling-corner-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** In QCD+QED the two scales $m_e$ (the electron threshold, the lightest charged-fermion mass) and $\Lambda_{\mathrm{QCD}}$ (the confinement/chiral scale) separate the theory into regimes described by effective field theories: above all thresholds the full theory is active; crossing a heavy-fermion threshold that fermion decouples and the couplings are matched; below $\Lambda_{\mathrm{QCD}}$ the coloured degrees of freedom are replaced by colour-singlet hadrons and chiral perturbation theory; below $m_e$ the electron and positron are integrated out into the Euler–Heisenberg Lagrangian. The decoupling theorem guarantees that heavy fields leave only local, suppressed operators in the low-energy theory.

**The one-line statement.** As the energy is lowered: heavy quarks and leptons decouple at their masses, the coloured theory becomes hadronic at $\Lambda_{\mathrm{QCD}}$, and the electron/positron decouple at $m_e$ into Euler–Heisenberg operators; in the QCD+QED category $m_e\simeq1.6698\times10^{-23}$ lies well below $\Lambda_{\mathrm{QCD}}\sim6.5353\times10^{-21}$.

**Where this sits.** This is the explicit threshold analysis behind [The Threshold Scales of QCD+QED](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) and [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html); it specialises [The Decoupling Corner of the Standard Model](../articles_physics/the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html) to QCD+QED.

## The Decoupling Theorem and Matching

**Statement.** In a renormalisable theory, a heavy field of mass $M$ decouples from the low-energy physics at energies $E\ll M$: its effects are encoded in local operators suppressed by powers of $1/M$ (Appelquist–Carazzone theorem). The low-energy couplings are matched to the full theory at the threshold scale $\mu\sim M$; the matching conditions are computed order by order in perturbation theory (and, for the light-quark/hadronic thresholds, matched non-perturbatively).

**Matching rule.** At each threshold, the effective Lagrangian is
$$
\mathcal L_{\mathrm{eff}}^{(<M)}
=\mathcal L_{\mathrm{light}}+\sum_{d>4}\frac{c_d^{(d)}}{M^{d-4}}\mathcal O_d,
$$
where the sum runs over local operators made of the light fields; the coefficients satisfy the matching conditions
$$
c_d^{(d)}(\mu\sim M)
=\text{(hard contribution of the heavy field)},\qquad
\mu\frac{\mathrm dc_d^{(d)}}{\mathrm d\mu}=\gamma_d\,c_d^{(d)}
$$
with the anomalous dimension of the operator. The heavy field's mass appears only in the matching coefficients and in decoupling shifts of the light couplings; for QCD+QED the largest effects are the shifts of $\alpha_s$ and $2\pi\alpha_u$ across heavy-quark thresholds and the Euler–Heisenberg operators from the electron.

**Decoupling of the couplings.** The QED coupling defined in the full theory and in the effective theory below a heavy fermion differ by a matching constant; the beta function changes because the heavy fermion no longer contributes to $b_{\mathrm{em}}$ (and, for quarks, to $b_0$). The relation between the couplings is
$$
2\pi\alpha_u^{(n_f-1)}(\mu)=2\pi\alpha_u^{(n_f)}(\mu)\left[1+\frac{2\pi\alpha_u^{(n_f)}(\mu)}{6\pi}\ln\frac{\mu}{M}+\cdots\right]
$$
for a heavy charged fermion integrated out; the coefficient is the finite matching term. Similarly for $\alpha_s$ across a heavy-quark threshold with
$$
\alpha_s^{(n_f-1)}(\mu)=\alpha_s^{(n_f)}(\mu)\left[1+\frac{\alpha_s^{(n_f)}(\mu)}{6\pi}\ln\frac{\mu}{M}+\cdots\right]
$$
in the conventional scheme (the colour factor for a heavy quark loop). Below the threshold the heavy field is absent from the effective theory; its residual effects are the local operators plus these matching shifts.

## The Thresholds

The charged fermion masses in QCD+QED, from heaviest to lightest (approximate values):
$$
m_t\simeq5.653\times10^{-18},\quad
m_b\simeq1.3724\times10^{-19},\quad
m_\tau\simeq5.8164\times10^{-20},\quad
m_c\simeq4.2479\times10^{-20},\quad
m_\mu\simeq3.431\times10^{-21},\quad
m_s\simeq3.0389\times10^{-21},\quad
m_e\simeq1.6698\times10^{-23},
\quad m_u,m_d\sim(6.5353\times10^{-23}\text{--}1.6338\times10^{-22}).
$$
The QCD scale is $\Lambda_{\mathrm{QCD}}\sim6.5353\times10^{-21}$ (with $n_f=3$ light flavours; the precise value depends on the scheme and flavour number). The hierarchy is
$$
m_e\ \ll\ \Lambda_{\mathrm{QCD}}\ \lesssim\ m_s,m_\mu\ <\ m_c,m_\tau\ <\ m_b\ <\ m_t,
$$
with the light quark masses $m_u,m_d$ below $\Lambda_{\mathrm{QCD}}$ and treated in chiral perturbation theory.

**Crossing downward.** Starting at high energy with all nine species active ($n_f=6$ quarks and three leptons):
1. $t$ threshold ($\mu\sim m_t$): integrate out the top quark; $n_f:6\to5$; going downward the top no longer contributes, so $b_0$ increases by $\tfrac23$ from $7$ to $\tfrac{23}{3}$; $b_{\mathrm{em}}$ loses $\tfrac43N_cQ_t^2=\tfrac{16}{9}$.
2. $b$ threshold: $n_f:5\to4$; $b_0$ increases by $\tfrac23$ (to $\tfrac{25}{3}$); $b_{\mathrm{em}}$ loses $\tfrac43N_cQ_b^2=\tfrac43\cdot3\cdot\tfrac19=\tfrac49$.
3. $\tau$ threshold: lepton integrated out; $b_{\mathrm{em}}$ loses $\tfrac43$; $b_0$ unchanged.
4. $c$ threshold: $n_f:4\to3$; $b_0$ increases by $\tfrac23$; $b_{\mathrm{em}}$ loses $\tfrac{16}{9}$.
5. $\Lambda_{\mathrm{QCD}}$: the remaining three light quarks ($u,d,s$) confine; below this scale the effective description is chiral perturbation theory with hadrons and photons. The QED coupling has run with the light quarks and with the muon active when $\Lambda_{\mathrm{QCD}}<m_\mu$; the standard QCD decoupling uses $n_f=3$ below $m_c$ and chiral perturbation theory below $\Lambda_{\mathrm{QCD}}$.
6. $m_\mu$ and $m_s$: the muon is integrated out below $m_\mu$; the strange quark is already confined and its mass is a parameter of chiral perturbation theory rather than a perturbative decoupling threshold.
7. $m_e$: the electron and positron are integrated out; the effective theory is photon + hadrons (and Euler–Heisenberg photon self-interactions); $b_{\mathrm{em}}$ loses $\tfrac43$; below $m_e$ there are no dynamical charged leptons at all.
8. Below $m_e$: Euler–Heisenberg four-photon operators, plus the hadronic chiral Lagrangian with pions and photons; the only light degrees of freedom are the photon and the Goldstone hadrons (and the lightest hadrons with masses $\gtrsim m_\pi$).

**The QCD scale.** $\Lambda_{\mathrm{QCD}}$ is not a parameter of the fundamental Lagrangian; it is generated by dimensional transmutation from $g_s$ (and the light-quark masses set the pion mass and the precise confinement scale). In the decoupling picture it is the scale below which the perturbative quark-gluon description fails and the hadronic effective theory takes over. The ratio $m_e/\Lambda_{\mathrm{QCD}}\sim0.5/200\sim2.5\times10^{-3}$ shows that the electron is far below the QCD scale: the electron decouples in the deep infrared, long after confinement.

## Effective Theories at Each Scale

| Energy range | Active degrees of freedom | Effective description | Key operators / matching |
|---|---|---|---|
| $E\gg m_t$ | 9 charged species, gluons, photon | full QCD+QED ($n_f=6$) | $b_0=7$, $b_{\mathrm{em}}=32/3$ |
| $m_b<E<m_t$ | $n_f=5$ quarks, 3 leptons, gauges | QCD+QED ($n_f=5$) | top matching; $b_0=\tfrac{23}{3}$ |
| $m_\tau<E<m_b$ | $n_f=5$ quarks, $e,\mu$, gauges | QCD+QED | $b$ matching |
| $m_c<E<m_\tau$ | $n_f=4$, $e,\mu$, gauges | QCD+QED | $\tau$ matching |
| $\Lambda<E<m_c$ | $n_f=3$ light quarks, $e,\mu$, gauges | perturbative QCD+QED | $c$ matching; $b_0=9$ ($11-\tfrac23\cdot3$) |
| $m_\mu<E<\Lambda$ | hadrons + photon + muon | chiral EFT + QED | hadronic matching |
| $m_e<E<m_\mu$ | hadrons + photon | chiral EFT + QED (no $\mu$, no $e$) | muon matching: $b_{\mathrm{em}}$ loses $\tfrac43$ |
| $E<m_e$ | hadrons + photon | chiral EFT + Euler–Heisenberg | electron matching: $b_{\mathrm{em}}$ loses $\tfrac43$; $\mathcal L_{\mathrm{EH}}$ |

**Note on the ordering.** The exact ordering of $m_\mu\sim3.431\times10^{-21}$ and $\Lambda_{\mathrm{QCD}}\sim200$–$1.111\times10^{-20}$ (depending on the definition) is scheme-dependent; the qualitative statement is that the muon and the light-quark/hadronic scale are close, while the electron is well below both. The matching across the hadronic scale is non-perturbative for the colour sector; the electromagnetic matching is perturbative.

## Checks

**Decoupling theorem.** Heavy fields enter only through $1/M$ suppressed local operators and matching shifts; the light theory is renormalisable with its own couplings. Below $m_e$ the only charged dynamical fields are absent; photons interact through the Euler–Heisenberg operators.

**Beta-function jumps.** Each heavy quark removed increases $b_0$ by $\tfrac23$ and decreases $b_{\mathrm{em}}$ by $\tfrac43N_cQ_q^2$; each charged lepton removed decreases $b_{\mathrm{em}}$ by $\tfrac43$ and leaves $b_0$ unchanged. Above all thresholds $b_0=7$, $b_{\mathrm{em}}=32/3$; below $m_e$ (in the purely leptonic photon sector) $b_{\mathrm{em}}$ has no active charged fermions, and the photon effective theory has no running from fermions (the Euler–Heisenberg operators are higher-dimensional).

**Hierarchy.** $m_e\ll\Lambda_{\mathrm{QCD}}<m_c<m_\tau<m_b<m_t$; the electron threshold is in the deep infrared relative to confinement.

**Absence checks.** No $W/Z$ or Higgs thresholds (deleted); no neutrino thresholds; no CKM mixing; no scalar threshold. The only thresholds are the nine charged-fermion masses and the dynamically generated QCD scale.

## Summary

In the decoupling corner, the heavy charged fermions are integrated out at their masses with matching shifts of $\alpha_s$ and $2\pi\alpha_u$ (each heavy quark changes $b_0$ by $\tfrac23$ and $b_{\mathrm{em}}$ by $\tfrac43N_cQ_q^2$; each charged lepton changes $b_{\mathrm{em}}$ by $\tfrac43$). At the dynamically generated scale $\Lambda_{\mathrm{QCD}}$ the three light colours confine and the description passes to chiral perturbation theory with photons; at $m_e\ll\Lambda_{\mathrm{QCD}}$ the electron and positron decouple into the Euler–Heisenberg Lagrangian. The hierarchy $m_e\ll\Lambda_{\mathrm{QCD}}\lesssim m_s,m_\mu<m_c,m_\tau<m_b<m_t$ organises the thresholds, and no weak, scalar or neutrino threshold exists.

## Extended Review: Derivation, Limits, and Consistency

Lowering the energy passes heavy-fermion thresholds, the QCD scale, and the electron threshold. Heavy fields decouple into local operators suppressed by inverse mass powers; below $\Lambda_{\mathrm{QCD}}$ the coloured theory becomes hadronic and chiral perturbation theory; below $m_e$ the electron and positron decouple into Euler–Heisenberg operators.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

The Appelquist–Carazzone decoupling theorem states that a heavy field of mass $M$ leaves low-energy amplitudes containing local operators suppressed by powers of $E/M$; the low-energy couplings are matched to the full theory at $\mu\sim M$. For a heavy quark, its loop contributions to the gluon and photon self-energies are removed below its mass and its effects appear in higher-dimension operators such as four-fermion or magnetic-moment terms suppressed by $1/M^2$. At $\Lambda_{\mathrm{QCD}}$ the coupling becomes strong and the quarks and gluons are replaced by colour-singlet mesons and baryons; this matching is non-perturbative and the chiral low-energy constants are inputs. Below $m_e\simeq1.6698\times10^{-23}$ the electron and positron are integrated out; the photon remains massless and its self-interactions are described by the Euler–Heisenberg operators proportional to $(2\pi\alpha_u)^{2}/m_e^4$. Because $m_e\ll\Lambda_{\mathrm{QCD}}\ll m_\mu,m_\tau$ and the heavy-quark masses, the thresholds are well separated and the effective descriptions apply over wide ranges. The photon remains the external field throughout, and because the weak sector is deleted there is no weak threshold or weak mixing to include.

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

1. **Counting check.** The threshold list is: heavy quarks and tau/muon at their masses, the QCD scale where quarks and gluons are replaced by hadrons, and the electron mass where $e_{\pm}$ are replaced by Euler–Heisenberg operators. The photon remains at all scales. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: the QCD-scale matching disappears, leaving the electromagnetic thresholds and Euler–Heisenberg theory. Set $e=0$: the electron and all electromagnetic thresholds disappear, leaving the colour decoupling and chiral matching. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The corner specialises [The Threshold Scales](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) and [The Effective Theory](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html). The strong-coupling endpoint is [The Strong-Coupling Corner](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Decoupling Corner of the Standard Model](../articles_physics/the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html) — the Standard Model version.
- [The Decoupling Corner of QCD](../articles_physics/the-particular-cases-of-qcd-pure-yang-mills-the-chiral-limit-and-heavy-quarks.html) — the colour decoupling.
- [The Threshold Scales of QCD+QED](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) — the threshold catalogue.
- [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html) — the effective Lagrangians and matching.
- [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html) — the piecewise coupling.
