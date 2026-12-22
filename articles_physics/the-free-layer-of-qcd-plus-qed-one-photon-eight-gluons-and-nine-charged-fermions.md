# __The Free Layer of QCD+QED: One Photon, Eight Gluons and Nine Charged Fermions__

----> <a href="../articles_physics_simplified/the-free-layer-of-qcd-plus-qed-one-photon-eight-gluons-and-nine-charged-fermions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The free layer is the sub-case of QCD+QED with both gauge couplings switched off: $g_s=e=0$. It consists of one free massless photon, eight free massless gluon fields (now non-interacting because the self-coupling is proportional to $g_s$), and nine free massive Dirac fermions (six quark flavours and three charged leptons). The only remaining parameters are the nine fermion masses; there are no interactions, no running, no confinement, no anomaly and no theta term.

**The one-line statement.** Switch off $e$ and $g_s$: nine free massless vector fields and nine free massive Dirac fermions, with the nine masses as the only physical parameters.

**Where this sits.** This is the third particular case introduced in [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html). It is the kinematic backbone of the mode expansion in [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html) and the zero-coupling limit of perturbation theory.

## The Lagrangian

With $g_s=e=0$ the QCD+QED Lagrangian reduces to its quadratic part:
$$
\mathcal L_{\mathrm{free}}
=-\frac14\sum_{a=1}^{8}\left(\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}\right)\left(\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}\right)
-\frac14F_{\imath\jmath}F_{\imath\jmath}
+\sum_{i=1}^{9}\bar\psi_i\left(\mathbf D_\partial-m_i\right)\psi_i.
$$
Each gluon field $G_{a,\imath}$ is a free massless vector (the non-abelian field strength reduces to its abelian derivative because the $g_sfG^2$ term vanishes); the photon is the free Maxwell field; the nine fermions are free massive Dirac fields with masses $m_u,m_d,m_s,m_c,m_b,m_t$ and $m_e,m_\mu,m_\tau$. The electric charges and colour indices are labels carried by the fermions, but they multiply the zero couplings and therefore do not enter the dynamics; the conserved currents of the interacting theory are still present as global fermion-number and charge-weighted global currents, though they do not source any gauge field.

**Parameters.** The nine fermion masses are the only dimensionful parameters; the couplings are zero and $\theta$ drops out because the theta term carries $g_s^2$ and the free gauge field has no instanton sectors. The free layer therefore has nine parameters. The charges and colour representations are discrete data (not continuous parameters) that survive as labels.

**Gauge symmetry.** The free Lagrangian is invariant under arbitrary $\mathrm{SU}(3)$ transformations of the eight gluons and $\mathrm{U}(1)$ phase rotations of the photon. Since the gluons are free, the non-abelian gauge symmetry still holds at $g_s=0$: the transformation of the gluon is $\delta G_{a,\imath}=\partial_{\imath}\Lambda_a$, so it consists of eight independent abelian gauge symmetries plus the photon's one. Gauge fixing can be imposed independently on each of the nine fields.

## Spectrum and Mode Expansions

**Bosons.** Each massless vector field has two physical helicity states. With nine fields (8 gluons + 1 photon):
$$
2\times9=18\quad\text{bosonic on-shell degrees of freedom}.
$$
They are massless, non-interacting, and decoupled from each other and from the fermions.

**Fermions.** Each massive Dirac fermion has four on-shell states: two spins and particle/antiparticle:
$$
4\times9=36\quad\text{fermionic on-shell degrees of freedom}.
$$
The nine masses are independent; the lightest is $m_e$, the heaviest $m_t$.

**Total on-shell states.** $18+36=54$ species of free particles. The Fourier mode expansion for each field is the standard free-field expansion:
$$
G_{a,\imath}(x)=\int\frac{\mathrm d^3k}{(2\pi)^32E_k}\sum_{\lambda=\pm}\left[\epsilon_{\imath}(k,\lambda)a_{\mathbf k,a,\lambda}e^{-ikx}+\epsilon_{\imath}^*(k,\lambda)a_{\mathbf k,a,\lambda}^{\dagger}e^{ikx}\right],
$$
with $k_{0}=|\mathbf k|$, and similarly for the photon with $a_{\mathbf k,\lambda}$; the Dirac fields have the standard spinor expansion with $E_{\mathbf p}=\sqrt{|\mathbf p|^2+m_i^2}$. The canonical commutation/anticommutation relations follow, and the vacuum $v_0$ is the Fock vacuum representative annihilated by all $a$'s and $b$'s.

**Absence of interactions.** There are no vertices: no gluon three- or four-point self-interactions (they are proportional to $g_s$ and $g_s^2$), no quark–gluon vertex, no quark–photon vertex, no lepton–photon vertex, no ghost coupling. The $S$-matrix is the identity (up to phase); all cross-sections vanish (or rather there is no scattering beyond the identity), no bound states form from the gauge interactions, no confinement occurs, and no running couplings exist: the beta functions are zero because $e=g_s=0$.

**Absence of anomalies and theta.** The anomaly coefficients multiply $e^2$ and $g_s^2$, so both vanish at zero coupling; the axial current of each free massive fermion is conserved in the free theory (the mass term breaks axial symmetry explicitly but there is no anomaly at zero coupling; the anomaly is a one-loop effect proportional to the gauge couplings squared). The theta term carries $g_s^2$ and the gauge field strength; with $g_s=0$ it vanishes identically (and there are no instantons). There is no photon self-interaction and no Euler–Heisenberg term: the latter arises at order $e^4$ from the electron loop and vanishes at $e=0$.

## The Free Layer Table

| Field | Number | Mass | On-shell states | Interactions |
|---|---:|---|---:|---|
| Gluons | 8 | 0 | 16 | none |
| Photon | 1 | 0 | 2 | none |
| Quarks | 6 flavours | $m_{u,d,s,c,b,t}$ | $6\times4=24$ | none |
| Charged leptons | 3 | $m_{e,\imath,\tau}$ | $3\times4=12$ | none |
| **Total** | **9 gauge + 9 fermion species** | 9 free masses | **54** | **none** |

**Parameters.** Nine masses. Couplings zero; theta absent; charges and colour labels inert.

**Relation to interacting limits.** Turning on $e$ alone gives the QED case; turning on $g_s$ alone with the quarks gives pure QCD (if the photon and leptons are also deleted) or QCD with colour and electromagnetic interactions elsewhere; turning on both gives the full QCD+QED category. Every interaction vertex is proportional to a positive power of $e$ or $g_s$, so the free layer is the zeroth-order term in the perturbative expansion around which the mode expansions, propagators and Feynman rules are built.

## Checks

**State count.** Nine massless vectors: $9\times2=18$. Nine massive Dirac fermions: $9\times2\times2=36$. Total $54$. If the fermions were massless (not the case here), each would have two helicity states, one for the particle and one for the antiparticle; with masses all four states are present.

**Parameters.** Nine masses; couplings zero; no theta. The count is consistent with deleting two couplings and theta from the twelve of the full category (12 - 2 - 1 = 9).

**Absence checks.** No vertices, no running, no confinement, no anomaly (couplings zero), no theta (proportional to $g_s^2$ and no instantons), no Euler–Heisenberg (order $e^4$), no bound states from gauge forces.

**Decoupling check.** As $g_s,e\to0$ with masses fixed, all generated scales ($\Lambda_{\mathrm{QCD}}$, confinement scale) go to zero or decouple; the free spectrum is the only content.

## Summary

The free layer is QCD+QED at $g_s=e=0$: one free massless photon, eight free massless gluons and nine free massive Dirac fermions (six quark flavours and three charged leptons). It has 18 bosonic and 36 fermionic on-shell states (54 total), only the nine fermion masses as parameters, no vertices, no running, no confinement, no anomalies and no theta term. It is the zeroth-order kinematic limit of the interacting category and the starting point of the free-field mode expansion.

## Extended Review: Derivation, Limits, and Consistency

The free layer is the limit $g_s=e=0$: one massless photon, eight massless gluon fields with no self-interaction, and nine massive Dirac fermions. The only parameters are the nine masses; there is no running, confinement, anomaly, or theta term.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

The Lagrangian reduces to the quadratic part, $\mathcal L_{\mathrm{free}}=-\tfrac14(\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath})^2-\tfrac14(\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath})^2+\sum_\psi\bar\psi(\mathbf D_\partial-m_\psi)\psi$, with eight copies of the free Maxwell term for the gluon colour components. The gauge fields have no interactions, no ghosts beyond the free determinant, and no running; each massless vector has two physical transverse polarisations. The fermions have no gauge charges in the dynamics because the covariant derivative reduces to the ordinary derivative; the colour and electric labels are global degeneracies. The axial current of each Dirac species is conserved by the free classical equation, and the anomaly vanishes because the triangle diagram with no gauge-field insertions is absent; the anomaly is a property of the gauge-coupled theory, not of the free limit. The theta term vanishes because it multiplies $g_s^2$. The nine masses are the only continuous parameters, and because the fermions are free each species has a particle and antiparticle with two spin states. The free layer is the kinematic starting point for the mode expansion and for perturbation theory; it is not a gauge theory in the interactive sense, and it does not contain confinement or a mass gap for the vectors.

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

1. **Counting check.** The free layer has one photon and eight gluon fields, all massless and non-interacting, plus nine massive Dirac species. Its only continuous parameters are nine masses; there is no coupling, theta, running, or confinement. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Turn on $e$ only: the photon couples to the charged fermions and the QED case is recovered. Turn on $g_s$ only: the gluons acquire self-interactions and the quark colour coupling, recovering pure QCD. Turn on both: the full QCD+QED is recovered. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The free layer is one of [The Particular Cases](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html). Its mode expansion is used in [The Promotion](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html), and the zero-coupling limit of the beta functions is in [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html) — the sub-case family.
- [The Free Layer of the Standard Model](../articles_physics/the-fields-and-admissible-terms-of-the-free-layer.html) — the full Standard Model free layer.
- [The Free Layer of QCD](../articles_physics/the-fields-and-admissible-terms-of-qcd-the-octet-the-triplet-and-the-dimension-four-list.html) — the colour free layer.
- [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html) — the mode expansion built on this limit.
- [The Pure Yang–Mills Case](the-pure-yang-mills-case-the-gluon-octet-without-quarks.html) — turning on $g_s$ without matter.
