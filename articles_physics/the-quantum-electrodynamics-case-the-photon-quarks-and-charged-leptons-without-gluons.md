# __The Quantum Electrodynamics Case: The Photon, Quarks and Charged Leptons Without Gluons__

----> <a href="../articles_physics_simplified/the-quantum-electrodynamics-case-the-photon-quarks-and-charged-leptons-without-gluons_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The QED case of QCD+QED is the theory with the photon and the nine charged Dirac species — six quark flavours and three charged leptons — and no gluon: gauge group $\mathrm{U}(1)_{\mathrm{em}}$, one gauge field, nine charged fermion species, ten parameters ($e$ and nine masses), no theta angle. The photon self-energy is transverse by the Ward identity; $2\pi\alpha_u$ is screened and grows logarithmically; there is no confinement of colour (the colour indices, if retained, are an ungauged degeneracy); and below $m_e$ the Euler–Heisenberg effective theory applies.

**The one-line statement.** One photon, nine charged species, ten parameters, positive $b_{\mathrm{em}}$, no gluon, no theta, no colour gauge interaction.

**Where this sits.** This is the second particular case introduced in [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html). It is QED with the quark content included, the electromagnetic analogue of [The Pure Yang–Mills Case](the-pure-yang-mills-case-the-gluon-octet-without-quarks.html).

## The Lagrangian and Parameters

$$
\mathcal L_{\mathrm{QED}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
+\sum_{i=1}^{9}\bar\psi_i\left(\mathbf D_\partial-eQ_i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath}-m_i\right)\psi_i,
$$
with the charges
$$
Q_i\in\left\{\underbrace{+\tfrac23,+\tfrac23,+\tfrac23}_{u,c,t},
\underbrace{-\tfrac13,-\tfrac13,-\tfrac13}_{d,s,b},
\underbrace{-1,-1,-1}_{e,\imath,\tau}\right\}.
$$

**Parameters.** $e$ and the nine masses $m_i$: ten. There is no $\theta$ parameter: the abelian group $\mathrm{U}(1)_{\mathrm{em}}$ has no instanton sectors, and $F\tilde F$ is a total derivative with no topological sectors to give it a vacuum angle. The coupling $e$ is the same at all vertices by the Ward identity; the charges $Q_i$ are fixed labels.

**Colour.** Removing the gluon does not by itself remove the colour indices from the quarks. In the limit taken at fixed matter content, each quark flavour retains $N_c=3$ internal states as an ungauged (global) degeneracy; the photon coupling is proportional to the identity in colour, so each closed quark loop carries $N_c=3$. In that reading the charge sum is
$$
\sum_\psi N_cQ_\psi^2
=3\left(3\cdot\frac49+3\cdot\frac19\right)+3\cdot1=5+3=8,
\qquad b_{\mathrm{em}}=\frac43\cdot8=\frac{32}{3}.
$$
If instead the quarks are taken as colour singlets ($N_c=1$), the quark sum is $\sum_fQ_f^2=\tfrac53$, the total is $\tfrac53+3=\tfrac{14}{3}$, and
$$
b_{\mathrm{em}}=\frac43\cdot\frac{14}{3}=\frac{56}{9}.
$$
The parent QCD+QED category uses $N_c=3$; both readings are explicitly recorded here so that the QED sub-case is unambiguous when compared with the QED menu.

**No gluon sector.** There is no colour gauge interaction, no colour beta function, no $b_0$, no confining dynamics in this limit (the colour degeneracy, if retained, is a global spectator), and no $\theta_{\mathrm{QCD}}$ term in the local Lagrangian: the theta term is a colour topological term and requires the gluon field, so it is absent. The axial anomaly from the fermions still has the electromagnetic piece $e^2\sum_\psi N_cQ_\psi^2\,F\tilde F/(16\pi^2)$; the colour piece is absent.

## Ward Identity, Screening and Running

**Photon self-energy.** By the abelian Ward identity,
$$
k_{\imath}\Gamma_{\imath,i}(p+k,p)=eQ_i\left[S_i^{-1}(p+k)-S_i^{-1}(p)\right],
\qquad
k_{\imath}\Pi_{\imath\jmath}(k)=0,
$$
so the photon remains massless and the self-energy is transverse.

**Running.** The one-loop beta function is positive:
$$
\mu\frac{\mathrm de}{\mathrm d\mu}=+\frac{b_{\mathrm{em}}e^3}{16\pi^2},
\qquad
2\pi\alpha_u(\mu)=\frac{2\pi\alpha_u(\mu_0)}{1-\frac{b_{\mathrm{em}}2\pi\alpha_u(\mu_0)}{2\pi}\ln(\mu/\mu_0)}.
$$
The photon vacuum polarisation screens the charge at long distance; $2\pi\alpha_u$ increases logarithmically with energy until the thresholds of the heavier fermions are crossed (each charged fermion contributes $\tfrac43N_cQ^2$ above its mass). The electron is the lightest threshold; below $m_e$ the electron is integrated out and the Euler–Heisenberg theory takes over:
$$
\mathcal L_{\mathrm{EH}}
=\frac{2(2\pi\alpha_u)^{2}}{45m_e^4}\left[(E^2-B^2)^2+7(\mathbf E\cdot\mathbf B)^2\right]
+\text{heavier fermion contributions}.
$$

**No confinement.** In the pure abelian theory the photon is massless and unscreened in vacuum; charged particles exist as asymptotic states (though the fractional charges of quarks would be free if colour is a global spectator, which is why this limit is a formal sub-case rather than a description of isolated quarks). There is no area law, no glueball, no chiral condensate from gluon dynamics.

## Matter Content and Physical Content

| Quantity | QED case | Full QCD+QED |
|---|---:|---:|
| Gauge fields | 1 photon | 9 |
| Gauge group | $\mathrm{U}(1)_{\mathrm{em}}$ | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Charged fermion species | 6 quark + 3 lepton | same 9, with gauged colour |
| Parameters | 10 ($e$ + 9 masses) | 12 |
| Theta angle | none | $\theta_{\mathrm{QCD}}$ |
| $b_{\mathrm{em}}$ | $32/3$ ($N_c=3$) or $56/9$ ($N_c=1$) | $32/3$ |
| $b_0$ | absent | 7 |
| Confinement | none | yes |
| Ward identity | yes | yes |
| Axial anomaly | electromagnetic only | colour + electromagnetic |

**Phenomena.** Positronium and hydrogen-like bound states from the Coulomb force; Compton scattering; pair production $e_{+}e_{-}\to\mu_{+}\mu_{-}$ and $e_{+}e_{-}\to q\bar q$; light-by-light scattering below $m_e$; screening and the Uehling potential; the electron and muon anomalous magnetic moments (only the QED and perturbative quark-loop contributions here: the quark loop still contributes perturbative vacuum polarisation without gluons, while hadronic resonances require gluon dynamics and are absent in the gluon-deleted theory). At finite temperature the electron–positron–photon pair plasma and, at higher $T$, the quark–photon plasma with the colour degeneracy.

**Absence.** No gluon, no colour interaction, no confinement, no glueballs, no chiral symmetry breaking, no $\theta_{\mathrm{QCD}}$, no colour beta function, no colour anomaly. No weak, scalar or neutrino content either (none was ever in QCD+QED).

## Checks

**Field/parameter counts.** 1 gauge field, 9 charged species, $e$ + 9 masses =10; no theta.

**Charge sum.** With $N_c=3$: $5+3=8$, $b_{\mathrm{em}}=\tfrac{32}{3}$. With $N_c=1$: $\tfrac53+3=\tfrac{14}{3}$, $b_{\mathrm{em}}=\tfrac{56}{9}$. Both follow from $\tfrac43\sum N_cQ_\psi^2$.

**Ward identity.** $k_{\imath}\Pi_{\imath\jmath}=0$; photon massless; vertex renormalisation tied to fermion field renormalisation.

**Beta sign.** $b_{\mathrm{em}}>0$: screening; $2\pi\alpha_u$ grows at high $\mu$.

**Absence checks.** No theta term; no gluon; no colour gauge dynamics; no confinement; no chiral condensate.

## Summary

The QED case has one photon and the nine charged Dirac species with $e$ and nine masses (ten parameters), no gluon and no theta angle. The photon self-energy is transverse by the Ward identity, and the coupling is screened with $b_{\mathrm{em}}=\tfrac43\sum N_cQ_\psi^2$, equal to $\tfrac{32}{3}$ if the quarks retain their $N_c=3$ colour degeneracy or $\tfrac{56}{9}$ if they are colour singlets. Below $m_e$ the Euler–Heisenberg theory applies. There is no confinement, no colour gauge interaction and no theta vacuum; the axial anomaly has only its electromagnetic term.

## Extended Review: Derivation, Limits, and Consistency

The QED case keeps the photon and the nine charged Dirac species with no gluon: gauge group $\mathrm{U}(1)_{\mathrm{em}}$, one gauge field, nine charged species, ten parameters ($e$ and nine masses), no theta. The photon self-energy is transverse; the coupling is screened; colour, if retained, is an ungauged multiplicity; below $m_e$ the Euler–Heisenberg theory applies.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

The Lagrangian is $\mathcal L_{\mathrm{QED}}=-\tfrac14F_{\imath\jmath}F_{\imath\jmath}+\sum_\psi\bar\psi(\mathbf D-m_\psi)\psi$ with $D_{\imath}=\partial_{\imath}-ieQ_\psi A_{\imath}$, summed over six quark flavours and three charged leptons. The photon self-energy is transverse by the Ward identity, so no photon mass is generated and electric charge renormalisation is universal; the beta function is $\beta(e)=+b_{\mathrm{em}}e^3/(16\pi^2)$ with $b_{\mathrm{em}}=\tfrac43[N_c\sum_fQ_f^2+\sum_\alpha Q_\alpha^{2}]$ where $N_c=3$ is the multiplicity of the quark colour index, which here is a global degeneracy rather than a gauge interaction. The running coupling increases with scale, so the theory has a Landau pole in the one-loop extrapolation but is infrared-free; there is no confinement because there is no colour gauge field, and coloured quark labels are not confined if retained. The axial anomaly exists from the fermion triangle diagrams with two photon insertions; the abelian $F\tilde F$ term is a total derivative and there is no theta parameter because the abelian instanton number is absent in four-dimensional flat spacetime. Below the electron mass the electron is integrated out, producing the Euler–Heisenberg effective Lagrangian; below the other lepton thresholds similar terms appear. The article keeps the photon, charges, and nine masses as the complete physical input and notes that colour multiplicity enters loops but not asymptotic confinement.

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

1. **Counting check.** The QED case has one gauge field, nine charged Dirac species, one coupling, nine masses, and ten parameters. The photon is massless and transverse; the beta coefficient is positive; there is no theta term. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $Q_f$ and $Q_\alpha$ to zero in loops: the photon decouples and the theory becomes the free layer with colour labels as degeneracy. Set the quark masses heavy: they decouple from photon loops and the low-energy theory is QED with three charged leptons. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The QED case is one of [The Particular Cases](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html). Its running is computed in [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html), and its low-energy limit is in [The Effective Theory](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html) — the family of sub-cases.
- [The Quantum Electrodynamics Case of the QED Menu](../articles_physics/the-fields-and-admissible-terms-of-electrodynamics.html) — the QED context.
- [The Ward Identity of Electrodynamics](../articles_physics/the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html) — transversality.
- [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html) — Euler–Heisenberg.
- [The Free Layer of QCD+QED](the-free-layer-of-qcd-plus-qed-one-photon-eight-gluons-and-nine-charged-fermions.html) — the next limit down.
