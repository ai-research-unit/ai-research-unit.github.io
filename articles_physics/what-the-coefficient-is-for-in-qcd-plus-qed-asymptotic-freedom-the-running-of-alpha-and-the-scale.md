# __What the Coefficient Is For in QCD+QED: Asymptotic Freedom, the Running of $2\pi\alpha_u$ and the Scale__

----> <a href="../articles_physics_simplified/what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The one-loop coefficients $b_0=7$ and $b_{\mathrm{em}}=\tfrac{32}{3}$ are not bookkeeping: they determine the physics of QCD+QED across all scales. $b_0>0$ makes the colour coupling decrease at short distances (asymptotic freedom), so quarks and gluons are resolved as partons at high $Q^2$ and $b_0$ generates the scale $\Lambda_{\mathrm{QCD}}$ by dimensional transmutation. $b_{\mathrm{em}}>0$ makes the electric coupling increase at short distances (screening), so $2\pi\alpha_u$ grows logarithmically until thresholds or a Landau pole intervene. The two signs explain why the strong sector confines at long distance while the photon remains long-ranged.

**The one-line statement.** $b_0=7$ gives $\alpha_s\downarrow$ and $\Lambda_{\mathrm{QCD}}$; $b_{\mathrm{em}}=32/3$ gives $2\pi\alpha_u\uparrow$; the coefficient of QCD sets the scale of the category.

**Where this sits.** This is the physical reading of [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html). The mixed contributions are in [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html), and the effective descriptions are in [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html).

## Asymptotic Freedom

**The running.** With $b_0=11-\tfrac23N_f=7$ for six active flavours,
$$
\alpha_s(\mu)=\frac{\alpha_s(\mu_0)}{1+\frac{b_0\alpha_s(\mu_0)}{2\pi}\ln(\mu/\mu_0)}.
$$
As $\mu$ increases, $\alpha_s$ decreases. For $\mu\to\infty$, $\alpha_s\to0$ logarithmically: quarks and gluons behave as free partons in hard processes. This is asymptotic freedom, and it is the reason the parton-model applications of the previous section are calculable.

**The sign's origin.** The gluon and ghost loop gives the $+11$ antiscreening; the six quark flavours give $-4$ screening. Since $11>4$, the net is antiscreening. With more than sixteen Dirac quark flavours the sign would flip; the category has six, so $b_0=7>0$ robustly. There is no scalar contribution (a charged scalar would add a small screening term, but there is no scalar); no weak or neutrino contribution.

**The scale $\Lambda_{\mathrm{QCD}}$.** Solving the running gives a dimensionful scale
$$
\Lambda_{\mathrm{QCD}}=\mu_0\exp\!\left(-\frac{2\pi}{b_0\alpha_s(\mu_0)}\right)
$$
(depending on scheme and active flavour number). Because $\alpha_s$ decreases with $\mu$, the coupling at low momentum is large and reaches strong-coupling strength at $\mu\sim\Lambda_{\mathrm{QCD}}\sim6.5353\times10^{-21}\text{--}9.8029\times10^{-21}$. The scale is not an input parameter: it is generated from the dimensionless coupling $g_s$ by dimensional transmutation. Different definitions (scheme, number of flavours) give different numerical values of the same physical scale; the category has one generated scale from QCD.

**What asymptotic freedom explains.** Deep inelastic scattering: the photon at $Q^2\gg\Lambda_{\mathrm{QCD}}^2$ resolves almost free quarks. Jets: hard quark/gluon production is perturbative and fragments non-perturbatively. The smallness of $\alpha_s(M_Z)\simeq0.118$: the high scale makes the colour coupling weak, while the low scale makes it strong and confining.

## The Running of $2\pi\alpha_u$

**The running.** With $b_{\mathrm{em}}=\tfrac43\sum_\psi N_cQ_\psi^2=\tfrac{32}{3}$,
$$
2\pi\alpha_u(\mu)=\frac{2\pi\alpha_u(\mu_0)}{1-\frac{b_{\mathrm{em}}2\pi\alpha_u(\mu_0)}{2\pi}\ln(\mu/\mu_0)}.
$$
As $\mu$ increases, $2\pi\alpha_u$ increases: the vacuum polarisation screens the charge at long distance (the low-energy $\alpha_u\simeq1/861.023$) and antiscreens at short distance, so the effective charge grows. The one-loop formula has a Landau pole at exponentially large scale $\mu_{\mathrm{LP}}\sim\mu_0\exp(2\pi/(b_{\mathrm{em}}2\pi\alpha_u(\mu_0)))$; in practice the theory is replaced by a more complete description or the growth is cut by thresholds and new physics before that scale, but in this category it is simply the one-loop extrapolation.

**Numerical scale.** From the electron threshold to $M_Z$, $2\pi\alpha_u$ rises from $\sim1/861.023$ to $\sim1/128$; the leading-log estimate with $b_{\mathrm{em}}=32/3$ gives the right order of magnitude, with the exact value depending on the thresholds of the muon, tau and quarks. The mixing of the running of $2\pi\alpha_u$ and $\alpha_s$ occurs only through the common fermion loops and the two-loop mixed corrections, not through a mixed gauge boson.

**Why the photon stays long-ranged.** Because $2\pi\alpha_u$ grows only logarithmically with energy, the photon remains weakly coupled at all accessible scales; there is no analogue of confinement in the abelian factor. The Coulomb potential $eQ/(4\pi r)$ survives at long distances because the photon is massless and not self-interacting, even though virtual charged pairs screen it.

**No scalar or weak thresholds.** In the full Standard Model the running of $2\pi\alpha_u$ and $\alpha_s$ receives thresholds from $W,Z,h$; in this category those are deleted. The thresholds are only the nine fermion masses $m_e,m_\mu,m_\tau$ and $m_u,m_d,m_s,m_c,m_b,m_t$. Between thresholds the coefficients are fixed by the active field content.

## The Scale and the Field Theory

| Scale | Active content | Coupling behavior |
|---|---|---|
| $\mu\ll m_e$ | photons + Euler–Heisenberg (e integrated out) | $\alpha_u\to\alpha_u(0)\simeq1/861.023$ |
| $m_e<\mu<m_\mu$ | photon + electron + light quarks (below $\Lambda_{\mathrm{QCD}}$, hadrons) | α slowly increasing |
| $\mu\sim\Lambda_{\mathrm{QCD}}$ | strong coupling strong; confinement/chiral breaking | $\alpha_s\sim O(1)$ |
| $\mu\gg\Lambda_{\mathrm{QCD}}$ | quarks and gluons, partons | $\alpha_s$ decreases; α increases |
| $\mu\gg m_t$ | all nine fermions active | $b_0=7$, $b_{\mathrm{em}}=32/3$ |

**One scale from colour, one hierarchy of masses.** The category has two couplings and nine masses; the strong sector generates one scale $\Lambda_{\mathrm{QCD}}$ from $g_s$, while QED has no generated scale (no confinement) — its only scales are the fermion masses and the huge Landau-pole scale of the one-loop approximation. The ratio $\Lambda_{\mathrm{QCD}}/m_e\sim400$ and the mass ratios $m_\mu/m_e\simeq206.8$, $m_\tau/m_\mu\simeq16.8$ are the hierarchy data of the category, treated in [The Two Scales of QCD+QED](the-two-scales-of-qcd-plus-qed-lambda-qcd-and-m-e-in-one-category.html).

**No Grand Unification.** The two couplings run with opposite signs and are not required to meet at a high scale; in this category they are independent parameters. The coefficients determine whether they meet (they do not in the retained content without additional fields), but no unification is claimed or needed.

## Checks

**Asymptotic-freedom check.** $b_0=11-\tfrac23\cdot6=7>0$; $\beta(g_s)<0$; $g_s(\mu)\to0$ as $\mu\to\infty$. A theory with $N_f\le16$ has $b_0>0$.

**Screening check.** $b_{\mathrm{em}}=\tfrac43\cdot8=32/3>0$; $\beta(e)>0$; $e(\mu)$ increases with $\mu$; $\alpha_u(0)\simeq1/861.023$ is the long-distance value.

**Threshold check.** Each quark decouples at its mass: $N_f$ drops, $b_0$ increases, so $\alpha_s$ still decreases above and below thresholds, but with different slopes. Each charged lepton decouples at its mass; $b_{\mathrm{em}}$ drops by $\tfrac43$ per charged lepton removed.

**Dimensional-transmutation check.** $\Lambda_{\mathrm{QCD}}$ has dimension of mass from $\mu_0\exp(-2\pi/(b_0\alpha_s))$; in the one-loop scheme it is the only dimensionful scale generated from $g_s$.

**Absence check.** No $W,Z,h$ threshold; no neutrino contribution; no scalar contribution.

## Summary

The one-loop coefficients determine the qualitative physics of QCD+QED: $b_0=7>0$ makes the colour coupling asymptotically free, generates $\Lambda_{\mathrm{QCD}}$ by dimensional transmutation, and underlies the parton model and confinement; $b_{\mathrm{em}}=32/3>0$ makes the electric coupling grow logarithmically, so the photon remains long-ranged and weakly coupled while its effective charge increases at short distances. The thresholds are the nine fermion masses only, with no weak or scalar thresholds, and the two couplings run independently.

## Extended Review: Derivation, Limits, and Consistency

The one-loop coefficients determine the physics across scales. $b_0=7>0$ makes the colour coupling decrease at short distances and generates $\Lambda_{\mathrm{QCD}}$ by dimensional transmutation; $b_{\mathrm{em}}=32/3>0$ makes the electric coupling increase. The two signs explain confinement at long distance and the long-ranged photon.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_2\pi\alpha_u$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{Tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

The running of the colour coupling is $\alpha_s(\mu)=\alpha_s(\mu_0)/[1+\tfrac{b_0\alpha_s(\mu_0)}{2\pi}\ln(\mu/\mu_0)]$, which tends to zero as $\mu\to\infty$; the scale at which the denominator vanishes in the extrapolation to low scales defines $\Lambda_{\mathrm{QCD}}$ through dimensional transmutation, so $\Lambda_{\mathrm{QCD}}$ is not a parameter but a derived scale. The running of the electric coupling is $2\pi\alpha_u(\mu)=2\pi\alpha_u(\mu_0)/[1-\tfrac{b_{\mathrm{em}}2\pi\alpha_u(\mu_0)}{2\pi}\ln(\mu/\mu_0)]$, so $2\pi\alpha_u$ increases at short distances and would reach a Landau pole at exponentially high scales if the one-loop formula were valid there. The colour coupling's asymptotic freedom justifies the parton-model calculations in the high-momentum applications; the abelian screening explains why the photon remains weakly coupled at ordinary scales and why vacuum polarisation screens charge at long distances. Thresholds modify the coefficients: a quark flavour decouples when $\mu$ falls below its mass, changing $b_0$ from $7$ to $11-\tfrac23N_f$ with the active $N_f$; a charged lepton decouples below its mass, changing $b_{\mathrm{em}}$. At very low scales the colour coupling becomes strong and the perturbative running must be replaced by the confined effective theory, while the electric coupling remains small enough for perturbation theory in the electromagnetic sector.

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

The third check is the anomaly. Vector gauge anomalies cancel pairwise because every retained Dirac species is vector-like: left and right transform in the same representation with the same charge. The axial anomaly does not cancel; its colour coefficient counts the quark flavours and its electromagnetic coefficient sums $N_cQ_f^2$ over quarks and $Q_(2\pi\alpha_u)^{2}$ over charged leptons. The anomaly is a one-loop triangle effect and is exact, not a scheme-dependent truncation. Its presence does not spoil renormalisability or gauge invariance because the anomalous current is the axial current, not a gauged current; the gauged vector currents remain conserved.

### Worked Checks and Exercises

1. **Counting check.** The colour coupling decreases with $\mu$ because $b_0=7>0$; the electric coupling increases because $b_{\mathrm{em}}=32/3>0$. $\Lambda_{\mathrm{QCD}}$ is the dimensionally transmuted scale where the colour coupling becomes strong. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** With all quarks removed above their thresholds, $b_0$ approaches $11$; with all charged fermions removed, $b_{\mathrm{em}}$ approaches zero and the photon becomes free. In the QED limit $N_c$ enters only through the quark multiplicity in the vacuum polarisation. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The coefficients are computed in [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html). The effective descriptions are in [The Effective Theory of QCD+QED](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html) and [The Threshold Scales](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the coefficients derived.
- [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html) — the shared quark loops.
- [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html) — piecewise running and thresholds.
- [The Threshold Scales of QCD+QED](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) — the two principal scales.
- [The Two Scales of QCD+QED](the-two-scales-of-qcd-plus-qed-lambda-qcd-and-m-e-in-one-category.html) — $\Lambda_{\mathrm{QCD}}$ and $m_e$.
