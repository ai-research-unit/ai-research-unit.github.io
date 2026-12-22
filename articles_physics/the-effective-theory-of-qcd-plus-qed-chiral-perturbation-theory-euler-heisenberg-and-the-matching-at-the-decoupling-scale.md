# __The Effective Theory of QCD+QED: Chiral Perturbation Theory, Euler–Heisenberg and the Matching at the Decoupling Scale__

----> <a href="../articles_physics_simplified/the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Below the QCD scale the category is described by an effective theory of composite colour-singlet mesons coupled to the photon: chiral perturbation theory with the photon as an external gauge field. Below the electron mass the photon theory itself becomes the Euler–Heisenberg effective Lagrangian. Between these regimes, heavy quarks and heavy leptons are integrated out at their mass thresholds, with matching conditions that make the effective couplings agree with the full QCD+QED theory above the threshold. No scalar doublet, weak boson, neutrino or CKM matrix appears in any effective description because none exists in the category.

**The one-line statement.** Match at each threshold: quarks and gluons above $\Lambda_{\mathrm{QCD}}$ become mesons in chiral perturbation theory below; electrons and heavier charged fermions below their masses become Euler–Heisenberg operators; the photon stays as the external gauge field throughout.

**Where this sits.** This builds on the running couplings of [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) and the thresholds of [The Threshold Scales of QCD+QED](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html). It is the combined version of the QCD chiral EFT article and the QED Euler–Heisenberg article.

## Chiral Perturbation Theory with the Photon

**Symmetry breaking pattern.** In the massless quark limit the colour sector has the chiral symmetry $\mathrm{SU}(3)_L\times\mathrm{SU}(3)_R$ for three light flavours (or $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ for two). The QCD condensate breaks it to the diagonal $\mathrm{SU}(3)_V$, producing eight Goldstone bosons: the pions $\pi_{\pm},\pi_{0}$, kaons $K_{\pm},K_{0},\bar K_{0}$, and the $\eta$. The photon is coupled to the electric charge matrix
$$
Q=\mathrm{diag}\big(+\tfrac23,-\tfrac13,-\tfrac13\big)
$$
in the light three-flavour space; because $Q$ is not proportional to the identity, the electromagnetic interaction breaks $\mathrm{SU}(3)_V$ explicitly, giving the charged pions and kaons a Coulomb self-energy shift proportional to $2\pi\alpha_u$. This is the QED correction to the pseudoscalar masses.

**The chiral Lagrangian.** The leading-order Lagrangian in the external photon field is
$$
\mathcal L_{\chi\mathrm{PT}}^{(2)}
=\frac{f_\pi^2}{4}\mathrm{Tr}\!\left[D_{\imath} U\,D_{\imath} U^\dagger\right]
+\frac{f_\pi^2B_0}{2}\mathrm{Tr}\!\left[M_q^\dagger U+U^\dagger M_q\right]
+\cdots,
\qquad
D_{\imath} U=\partial_{\imath} U-i e A_{\imath}[Q,U],
$$
where $U=\exp(2i\Phi/f_\pi)$ collects the pseudoscalar fields, $M_q=\mathrm{diag}(m_u,m_d,m_s)$ is the light quark mass matrix, $f_\pi\simeq3.0062\times10^{-21}$ is the decay constant, and $B_0$ fixes the quark-condensate normalisation. The photon enters only through the covariant derivative $D_{\imath} U$ with the commutator $[Q,U]$; the neutral pseudoscalars do not couple to the photon at this order except through the two-photon anomaly term.

**Charged and neutral states.** With $Q=\mathrm{diag}(Q_u,Q_d,Q_s)$, the charged combinations $\pi_{\pm},K_{\pm}$ couple to $A_{\imath}$; the neutral $\pi_{0},K_{0},\bar K_{0},\eta$ do not at leading order but receive two-photon couplings through the Wess–Zumino–Witten term, fixed by the axial anomaly:
$$
\mathcal L_{\mathrm{WZW}}\supset\frac{N_c e^2}{48\pi^2 f_\pi}\pi_{0}\sum_{\imath,\jmath,\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma},
$$
which reproduces the $\pi_{0}\to\gamma\gamma$ amplitude with $N_c=3$. This is the same axial anomaly that gives the theta term its status.

**Power counting.** Momenta and meson masses count as $O(p)$, the photon field as $O(p)$ through $eA_{\imath}$, and the chiral Lagrangian is organised in derivatives; loops generate corrections at $O(p^4)$ with the coefficients of the chiral Lagrangian matched to the underlying QCD+QED theory. The expansion parameter is $p^2/(4\pi f_\pi)^2$ and the QED expansion adds $\alpha_u/2$. No scalar doublet or weak boson enters; the $\eta'$ is integrated out or treated separately because the axial anomaly gives it a large mass.

**Validity.** $\chi$PT applies for momenta and meson masses well below the scale of chiral symmetry breaking $\sim4\pi f_\pi\sim3.2676\times10^{-20}$ and below $m_Q$ of integrated-out heavy quarks. It does not apply above the QCD scale, where quarks and gluons are the right degrees of freedom, nor at the electron threshold and below in the purely electromagnetic sector, where the electron is integrated out.

## Integrating Out Heavy Quarks

**Threshold matching.** At a heavy quark mass $m_Q$ (charm, bottom, top; also the strange if one uses two light flavours) the heavy quark is removed from the active content. The strong coupling is matched continuously:
$$
\alpha_s^{(N_f-1)}(\mu)=\alpha_s^{(N_f)}(\mu)+O(\alpha_s^2),
$$
with finite matching corrections at higher orders; at one loop the beta-function coefficient changes by $\Delta b_0=+\tfrac23$ (the coefficient increases as $N_f$ drops). Similarly the photon coupling receives a threshold correction when a heavy charged quark is integrated out, and the heavy quark's contribution to the photon vacuum polarisation is absorbed into the matching constant of $2\pi\alpha_u$.

**Operators generated.** Integrating out a heavy quark at tree level generates no new dimension-four operator beyond the retained ones, because the heavy quark only appears in gauge-invariant kinetic and mass terms. At loop level it generates higher-dimension operators suppressed by $1/m_Q^2$: four-quark operators, chromomagnetic and electromagnetic dipole operators
$$
\mathcal L_{\mathrm{dipole}}\supset\frac{C_{f\gamma}}{m_Q}\,\bar f\sigma_{\imath\jmath}F_{\imath\jmath}f
+\frac{C_{fg}}{m_Q}\,\bar f\sigma_{\imath\jmath}G_{a,\imath\jmath}T_{a}f,
$$
with coefficients proportional to $eQ_f$ and $g_s$ respectively. These are effective operators in the theory below $m_Q$; they are not present at dimension four in the full theory. There is no analogue of a heavy scalar or weak boson to integrate out, because those fields do not exist in the category.

**Decoupling scale.** The matching scale $\mu\simeq m_Q$ is arbitrary; physical results are independent of it up to terms of higher order in the expansion. The standard choice is $\mu=m_Q$, where the logarithms in the matching vanish and the heavy quark decouples smoothly. The remaining light theory has $N_f$ active quarks, the photon, and the same leptons with masses above their thresholds.

## Euler–Heisenberg

**Integrating out the electron.** For photon energies $\omega\ll m_e$, the electron is integrated out. The leading effective Lagrangian for the photon at dimension eight (four field strengths) is
$$
\mathcal L_{\mathrm{EH}}
=\frac{2(2\pi\alpha_u)^{2}}{45m_e^4}
\left[\left(E^2-B^2\right)^2+7\left(\mathbf E\cdot\mathbf B\right)^2\right],
$$
with $E^2=\sum_iF_{0i}F_{0i}$, $B^2=\tfrac12\sum_{ij}F_{ij}F_{ij}$, and $\mathbf E\cdot\mathbf B=\tfrac14\varepsilon_{ijkl}F_{ij}F_{kl}$ in the appropriate normalisation. The coefficients follow from the one-loop electron box: one diagram with four photon legs, no photon self-vertex. This is the leading low-energy photon self-interaction; it is suppressed by $1/m_e^4$, which is why the dimension-four Maxwell theory has no photon self-coupling.

**Physical effects.** The Euler–Heisenberg terms give vacuum birefringence in strong magnetic fields, light-by-light scattering, and the Delbrück scattering of photons in the Coulomb field of a nucleus. They also contribute to the anomalous magnetic moment of the muon through the electron vacuum polarisation at higher order. The coefficients are proportional to $(2\pi\alpha_u)^{2}$ and to the fourth power of the charge-to-mass ratio; heavier charged leptons ($\mu,\tau$) contribute with their own $1/m^4$ suppression, so the electron dominates.

**What Euler–Heisenberg does not contain.** No photon mass term (gauge invariance forbids it), no photon–gluon coupling (the electron loop has no colour; at higher orders, quark loops with external photons and gluons appear in the hadronic light-by-light contribution, matched from the chiral theory), no weak or scalar operator.

## Matching and the Effective Theory Chain

| Regime | Theory | Active fields | Key matching |
|---|---|---|---|
| $\mu>m_t$ | full QCD+QED | 6 quarks, 3 leptons, gluon, photon | inputs $g_s,e$, nine masses, $\theta$ |
| $m_t>\mu>m_b$ | QCD+QED with $N_f=5$ | 5 quarks, 3 leptons | match $\alpha_s$ at $m_t$; dipole ops $\propto1/m_t$ |
| $m_b>\mu>m_c$ | $N_f=4$ | 4 quarks, 3 leptons | match $\alpha_s$ at $m_b$ |
| $m_c>\mu>\Lambda_{\mathrm{QCD}}$ | $N_f=3$ | 3 quarks, 3 leptons | match $\alpha_s$ at $m_c$ |
| $\Lambda_{\mathrm{QCD}}>\mu>m_e$ | $\chi$PT + photon | pions, kaons, $\eta$, photon, leptons (above $m_e$ if $\mu>m_e$) | match $f_\pi,B_0$ to QCD; WZW fixed by anomaly |
| $\mu<m_e$ | Euler–Heisenberg | photon only (electrons integrated out) | match $2\pi\alpha_u$, EH coefficients to one-loop QED |

**Continuity of observables.** At each threshold the effective description is matched so that physical amplitudes agree at the matching scale; the running below the threshold uses the reduced field content. The two couplings run piecewise with the thresholds of the fermion masses, as described in [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html).

**The theta term in the effective theory.** Below $m_t$ the theta term remains $\theta_{\mathrm{QCD}}$ times the topological charge of the colour field; below $\Lambda_{\mathrm{QCD}}$ its effect is encoded in the QCD vacuum and in the eta mass/$\eta'$ sector and the CP-odd pion interactions; at low energies it manifests through the neutron electric dipole moment. The WZW term's coefficient is fixed by $N_c$ and the anomaly, not by a new parameter. There is no independent electromagnetic theta angle at any scale.

## Checks

**Chiral counting.** $U$ is dimensionless; $D_{\imath} U$ has dimension 1, so $f_\pi^2(D U)^2$ has dimension 4; $M_q$ has dimension 1, so $f_\pi^2B_0M_q$ has dimension 4 since $B_0$ has dimension 1. The WZW term has dimension 4 with $\varepsilon F F$ and $\pi_{0}/f_\pi$.

**WZW normalisation.** The $\pi_{0}\to\gamma\gamma$ amplitude is proportional to $N_c\,e^2/(24\pi^2 f_\pi)$ (with the standard factor from the two identical photons and the trace of $Q^2$); the colour factor $N_c=3$ is required.

**Euler–Heisenberg dimension.** $E$ and $B$ have dimension 2; the quartic terms have dimension 8, suppressed by $m_e^{-4}$; coefficient $2(2\pi\alpha_u)^{2}/45$ for $(E^2-B^2)^2$ and $14(2\pi\alpha_u)^{2}/45$ for $(\mathbf E\cdot\mathbf B)^2$.

**Matching check.** $\alpha_s$ is continuous at $m_Q$ at one loop; $b_0$ changes by $+\tfrac23$ per removed flavour; $2\pi\alpha_u$ is continuous across charged-fermion thresholds at one loop with threshold constants at higher order.

**Absence checks.** No scalar, weak, neutrino or CKM field or operator appears at any level of the effective-theory chain.

## Summary

Below the QCD scale QCD+QED is chiral perturbation theory for the pseudoscalar mesons with the photon as an external gauge field; the Wess–Zumino–Witten term carries the anomaly and the colour factor $N_c=3$. Integrating out heavy quarks changes $N_f$ and generates suppressed dipole and four-quark operators matched at the quark masses. Below the electron mass the photon theory becomes the Euler–Heisenberg effective Lagrangian with coefficients $(2\pi\alpha_u)^{2}/m_e^4$. No scalar, weak, neutrino or CKM content appears in any regime.

## Extended Review: Derivation, Limits, and Consistency

Below $\Lambda_{\mathrm{QCD}}$ the colour sector is described by chiral perturbation theory for colour-singlet mesons coupled to the photon as an external gauge field. Below the electron mass the electromagnetic sector becomes the Euler–Heisenberg effective Lagrangian. Heavy quarks and leptons are integrated out at their mass thresholds with matching conditions.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

In the massless three-flavour limit the colour sector has chiral symmetry $\mathrm{SU}(3)_L\times\mathrm{SU}(3)_R$, broken spontaneously by the quark condensate to the diagonal vector group and producing eight pseudoscalar mesons. The photon couples through the charge matrix $Q=\mathrm{diag}(+2/3,-1/3,-1/3)$ on the light quarks; because this matrix is not proportional to the identity, electromagnetism breaks the vector flavour symmetry explicitly and gives charged pions and kaons a Coulomb mass shift proportional to $2\pi\alpha_u$. The chiral Lagrangian is organised by derivative and mass expansion; the low-energy constants are matched to the underlying QCD+QED theory at $\Lambda_{\mathrm{QCD}}$, with electromagnetic corrections included in the matching. Below the electron mass the electron is integrated out, generating the Euler–Heisenberg local operators $(2\pi\alpha_u)^{2}/m_e^4$ times four-photon field strength invariants, plus light-by-light scattering terms; the photon remains as the external gauge field. Between thresholds the effective couplings run with the appropriate beta functions, and at each threshold the matching conditions ensure continuity of physical amplitudes. The matching is perturbative when the integrated-out fermion is heavy compared with the external scale; in the colour sector near $\Lambda_{\mathrm{QCD}}$, the matching to mesons is non-perturbative and its low-energy constants are inputs. No scalar doublet, weak boson, neutrino, or mixing matrix appears in any effective description because none exists in the category.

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

1. **Counting check.** Below $\Lambda_{\mathrm{QCD}}$ the degrees of freedom are colour-singlet mesons plus the photon; below $m_e$ the electron is integrated out and the photon Lagrangian gains Euler–Heisenberg operators. The matching conditions ensure continuity at each threshold. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $e=0$: the chiral Lagrangian loses the photon coupling and the charged-meson Coulomb shifts. Set $g_s=0$: the meson sector is absent and the effective theory is the purely electromagnetic Euler–Heisenberg theory below the lepton masses. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The matching uses [The Threshold Scales](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) and the running of [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html). The decoupling corner is [The Decoupling Corner](the-decoupling-corner-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Effective Theory of QCD: Chiral Perturbation Theory and the Matching](../articles_physics/the-effective-theory-of-qcd-chiral-perturbation-theory-the-derivative-cut-and-the-matching-at-the-qcd-scale.html) — the colour chiral EFT parent.
- [The Effective Theory of QED: Euler–Heisenberg and the Light-by-Light Lagrangian](../articles_physics/the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html) — the QED parent.
- [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html) — piecewise matching.
- [The Threshold Scales of QCD+QED](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) — the decoupling scales.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the anomaly behind the WZW term.
