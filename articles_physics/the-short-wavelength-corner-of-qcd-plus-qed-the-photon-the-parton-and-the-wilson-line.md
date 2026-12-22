# __The Short-Wavelength Corner of QCD+QED: The Photon, the Parton and the Wilson Line__

----> <a href="../articles_physics_simplified/the-short-wavelength-corner-of-qcd-plus-qed-the-photon-the-parton-and-the-wilson-line_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** At short wavelengths, $Q\gg\Lambda_{\mathrm{QCD}}$, QCD+QED is the theory of point-like partons — quarks and gluons — probed by a point-like photon. Asymptotic freedom makes the colour coupling small at $Q$, the photon couples directly to quark electric charge, and the gauge-invariant parton distributions are defined with a Wilson line that makes the bilinear (or the Stückelberg–Feynman gauge-invariant operator) colour- and electromagnetic-gauge invariant. In this corner the photon is both a probe (deep inelastic scattering, $e_{+}e_{-}$ annihilation) and a parton-like object (it can split into $q\bar q$ at order $e^2$). There is no $Z$ or $W$ exchange: the probe is purely electromagnetic.

**The one-line statement.** At $Q\gg\Lambda_{\mathrm{QCD}}$: asymptotically free quarks and gluons, a pointlike photon probe, gauge-invariant parton densities built with Wilson lines, and only photon exchange.

**Where this sits.** This uses [What the Coefficient Is For in QCD+QED](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html) for the running couplings and [The Applications of QCD+QED: The Parton Model, Jets and Hadron Structure](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html) for the parton model. It is the combined short-distance limit of the QCD and QED short-wavelength corners.

## The Photon as Probe

**Electromagnetic current.** The photon couples to the electric current
$$
J_{\mathrm{em},\imath}=\sum_fQ_f\,\bar q_f\mathbf{g}_{\imath} q_f+\sum_\alpha Q_\alpha\,\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha,
\qquad \mathcal L_{\mathrm{int}}=-eA_{\imath} J_{\mathrm{em},\imath}.
$$
At momentum transfer $Q\gg\Lambda_{\mathrm{QCD}}$, the photon wavelength $1/Q$ resolves individual quarks and leptons; the coupling $2\pi\alpha_u(Q)$ is small and runs slowly upward. Deep inelastic scattering of a charged lepton off a hadron proceeds by one-photon exchange (there is no $Z$-exchange in this category); the structure functions are the quark and gluon distributions.

**No weak probe.** The neutral-current and charged-current exchanges of the Standard Model are deleted; the only electroweak-like probe is the photon. Consequently the structure functions are purely electromagnetic: the photon couples to $Q_f^2$ (in the cross-section), and there are no parity-violating structure functions from $Z$ exchange, no $W$-exchange charged-current processes, and no neutrino scattering (no neutrinos).

**Photon splitting and resolved photon.** At short distances the photon can fluctuate into a $q\bar q$ pair (or a lepton pair) with probability order $2\pi\alpha_u$, giving the resolved-photon contribution: the photon's parton content is
$$
\gamma\to q\bar q,\qquad \gamma\to\ell_{+}\ell_{-},
$$
with splitting functions proportional to $2\pi\alpha_u\,N_cQ_q^2$. This is a QED effect (order $e^2$); asymptotically free QCD radiation dresses the pair. The photon remains massless and has no self-interaction; its splitting is the leading QED source of hadronic-like fluctuations in the photon.

## Partons and the Parton Model

**Parton content.** The partons are the six quark flavours and the gluon octet (and, in the resolved-photon sense, the photon's fermion pairs). At high $Q$ the hadron is a collection of nearly free partons; the lepton–hadron cross-section factorises into a hard lepton–parton subprocess times parton distribution functions (PDFs):
$$
\mathrm d\sigma_{\ell H\to\ell X}
=\sum_{i}\int_0^1\mathrm dx\,f_{i/H}(x,\mu)\,f_{i/\ell}(y,\mu)\,\mathrm d\hat\sigma_{\ell i\to\ell i}(Q^2,\mu)
+\text{photon-splitting terms}.
$$
The hard subprocess is computed in perturbation theory with $\alpha_s(\mu)$ and $2\pi\alpha_u(\mu)$ at the hard scale $\mu\sim Q$; the PDFs contain the non-perturbative long-distance physics and are universal. The $Q^2$ dependence of the PDFs is given by the DGLAP equations with splitting functions depending on $\alpha_s$ (and, for the photon's parton content and the lepton PDFs, on $2\pi\alpha_u$).

**Asymptotic freedom input.** The hard subprocess uses $\alpha_s(Q)\ll1$ because $b_0=7>0$; the soft PDFs are non-perturbative but their evolution is perturbative. The photon coupling at $Q$ is $2\pi\alpha_u(Q)$ from the QED beta function $b_{\mathrm{em}}=32/3$ (with all nine species active) or the appropriate threshold value.

**Jets and fragmentation.** Quarks and gluons produced at high $Q$ hadronise into jets; the jet cross-section is calculable in perturbation theory with $\alpha_s(Q)$, and the fragmentation functions obey DGLAP-like evolution with the same $\alpha_s$. Photons produced in hard scattering (prompt photons) can be isolated; the photon fragmentation contribution is order $2\pi\alpha_u$ (or $2\pi\alpha_u/\alpha_s$ depending on the process) and involves the photon's splitting functions.

## The Wilson Line

**Why a Wilson line.** A bilinear $\bar q_f(x)\Gamma q_f(y)$ is not gauge invariant under $\mathrm{SU}(3)_c$ or $\mathrm{U}(1)_{\mathrm{em}}$. The gauge-invariant operator requires a Wilson line connecting $y$ to $x$:
$$
\mathcal O_\Gamma(x,y)
=\bar q_f(x)\,\Gamma\,\mathcal W(x,y)\,q_f(y),
$$
with
$$
\mathcal W(x,y)
=\mathcal P\exp\!\left[i\int_y^x\mathrm dz_{\imath}\left(g_sT_{a}G_{a,\imath}(z)+eQ_fA_{\imath}(z)\right)\right].
$$
The colour piece is the standard straight Wilson line in the fundamental representation; the electromagnetic piece is the phase that compensates the $\mathrm{U}(1)_{\mathrm{em}}$ charge of the quark. For a colour-singlet bilinear the colour line makes the operator gauge invariant; for a colour-octet operator the line transforms adjointly and combines with the colour source. For the photon field the electromagnetic part is the Abelian Wilson line (a phase); it is required for operators carrying nonzero electric charge.

**Parton distribution functions.** The quark PDF is the matrix element of the bilinear with a light-like Wilson line (the collinear Wilson line in $x_{-}$ direction) in the hadron state:
$$
f_{q/H}(x,\mu)
=\int\frac{\mathrm d\xi_{-}}{4\pi}e^{-ixP_{+}\xi_{-}}
\Bigl\langle\bar q(\xi_{-})\Bigl(i\sum_{\imath} n_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\Bigr)\,
\mathcal W(\xi_{-},0)\,q(0)\Bigr\rangle_{H(P)},
$$
with $\mathcal W$ the colour (and, when the quark field carries electric charge, the electromagnetic) Wilson line; the renormalisation scale is $\mu$, and the $\overline{\mathrm{MS}}$ matching subtracts the collinear divergences. The gluon PDF is the analogous matrix element of $G_{a,\imath\jmath}$ with a Wilson line in the adjoint representation; The photon can also be treated as a resolved parton with its own distribution in an electron or hadron, governed by QED splitting functions; in the hadron the photon distribution is induced by the quarks' electric charges at order $2\pi\alpha_u$ and is small. The Wilson line makes each definition gauge invariant and removes the dependence on the gauge choice for the light-like direction.

**Gauge invariance and the soft sector.** The Wilson line is the same object that appears in the definition of transverse-momentum-dependent PDFs (with a more intricate path) and in the soft function of factorisation theorems; its renormalisation introduces the cusp anomalous dimension, which depends on the representation (colour and electric charge) and on $\alpha_s$ and $2\pi\alpha_u$. The electromagnetic contribution is suppressed by $2\pi\alpha_u$ relative to $\alpha_s$ for colour cusp, but it is present and combines with the colour piece in the exponentiation of soft gluons and photons.

## The Short-Wavelength Table

| Object | Definition / role | Coupling | Gauge structure |
|---|---|---|---|
| Photon probe | one-photon exchange; resolves quarks/leptons | $eQ_i$ | $\mathrm{U}(1)_{\mathrm{em}}$ |
| Quark/gluon parton | asymptotically free at $Q\gg\Lambda$ | $\alpha_s(Q)$ | colour $\mathrm{SU}(3)$ |
| Photon splitting | $\gamma\to q\bar q,\ell_{+}\ell_{-}$ | $2\pi\alpha_u$ | QED |
| Quark PDF | bilinear + Wilson line matrix element | $\alpha_s(\mu)$ evolution | colour + EM Wilson lines |
| Gluon PDF | field-strength bilinear + adjoint Wilson line | $\alpha_s(\mu)$ | colour |
| Resolved photon PDF | photon's parton content | $2\pi\alpha_u$ splitting | QED |
| Hard subprocess | partonic cross-section | $\alpha_s(Q),2\pi\alpha_u(Q)$ | both |

**Absence.** No $Z$-exchange structure functions, no $W$-exchange charged current, no neutrino probe, no scalar-mediated process.

## Checks

**Asymptotic freedom.** $\alpha_s(Q)\ll1$ for $Q\gg\Lambda_{\mathrm{QCD}}$ with $b_0=7$; the hard subprocess is perturbative. The photon coupling $2\pi\alpha_u(Q)$ is small and grows slowly (\b_em=32/3 with all species active).

**Gauge invariance of the PDF.** The operator $\bar q(x)\Gamma\mathcal W(x,y)q(y)$ is invariant under local $\mathrm{SU}(3)_c$ and $\mathrm{U}(1)_{\mathrm{em}}$; the Wilson line transformation cancels the fields' transformations exactly because the gauge fields enter with $g_sT_{a}$ and $eQ_f$.

**Only photon exchange.** No $Z$ or $W$ appears in the probe or in the splitting functions; no neutrino in the resolved content; the photon splitting is $O(2\pi\alpha_u)$ and involves $q\bar q$ and $\ell_{+}\ell_{-}$.

**Wilson line representations.** Fundamental for quark bilinears, adjoint for gluon operators, phase for charged leptons; the colour cusp anomalous dimension scales with $C_F$ or $C_A$, the electromagnetic cusp with $Q_i^4\pi\alpha_u$, both present.

## Summary

At short wavelengths $Q\gg\Lambda_{\mathrm{QCD}}$, QCD+QED is asymptotically free partons probed by a pointlike photon: only one-photon exchange exists (no $Z$, $W$ or neutrino), and the hard cross-sections factorise into partonic subprocesses times PDFs. The photon can itself split into $q\bar q$ or $\ell_{+}\ell_{-}$ at order $2\pi\alpha_u$, giving resolved-photon contributions. Gauge-invariant quark and gluon distributions require Wilson lines carrying the colour (and electromagnetic) gauge connections; the colour and electric cusp anomalous dimensions follow. The running couplings at the hard scale are $\alpha_s(Q)$ with $b_0=7$ and $2\pi\alpha_u(Q)$ with $b_{\mathrm{em}}=32/3$.

## Extended Review: Derivation, Limits, and Consistency

At $Q\gg\Lambda_{\mathrm{QCD}}$ the theory is a system of point-like quarks and gluons probed by a point-like photon. Asymptotic freedom makes the colour coupling small, the photon couples directly to electric charge, and gauge-invariant parton densities are built with Wilson lines. There is no weak exchange; the probe is purely electromagnetic.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

The photon interacts through the electromagnetic current $J_{\imath}=\sum_\psi eQ_\psi\bar\psi\mathbf{g}_{\imath}\psi$, so the deep-inelastic structure functions are matrix elements of products of this current. Because quarks carry colour, a gauge-invariant operator cannot be a bare bilinear $\bar q(x)\mathbf{g}_{\imath} q(0)$; it requires a Wilson line $\mathcal W(x,0)=\mathcal P\exp[ig_s\int_0^xT_{a}G_{a,\imath} dz_{\imath}]$ connecting the two points, which makes the operator invariant under both colour and electromagnetic gauge transformations. In a physical gauge the Wilson line becomes a simple transverse gauge link. The hard coefficient functions are expanded in $\alpha_s(Q)$ and $2\pi\alpha_u(Q)$; because $\alpha_s$ decreases at high $Q$, the partonic calculation is reliable, while the parton distribution functions are non-perturbative matrix elements matched at a low scale and evolved with DGLAP. The photon can also split into a quark–antiquark pair at order $e^2$, giving photon-initiated contributions suppressed by $2\pi\alpha_u$. There is no $Z$ or $W$ exchange and no weak charge; the only neutral vector probe is the photon. The Wilson line carries only colour, because the photon is a colour singlet and the bilinear already carries the electric charge through $Q_\psi$.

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

1. **Counting check.** At short distance the hard coefficients are small because $\alpha_s\to0$; the parton densities are gauge-invariant because they include a colour Wilson line. The photon couples through $eQ_\psi$ and there is no weak boson exchange. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: the Wilson line becomes the identity and the parton densities reduce to free quark number densities, the QED short-distance limit. Set $e=0$: the photon probe disappears and only gluon-initiated hard processes remain. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The corner uses [What the Coefficient Is For](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html) and [The Applications of QCD+QED](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html). Its confining counterpart is [The Strong-Coupling Corner](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Short-Wavelength Corner of QCD](../articles_physics/the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three.html) — the colour parent.
- [The Short-Wavelength Corner of the Standard Model](../articles_physics/the-eikonal-of-four-carriers-one-phase-and-three-transport-rules.html) — the Standard Model version.
- [The Applications of QCD+QED: The Parton Model, Jets and Hadron Structure](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html) — the parton model.
- [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html) — the couplings at short distance.
- [The Large-$N$ Corner of QCD+QED](the-large-n-corner-of-qcd-plus-qed-colour-at-n-3-and-the-abelian-limit.html) — colour at $N=3$.
