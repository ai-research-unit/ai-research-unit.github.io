# __The Tree Amplitudes of QCD+QED: Quark Scattering, Compton Scattering and Pair Annihilation__

----> <a href="../articles_physics_simplified/the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Tree amplitudes in QCD+QED are built from the propagators and vertices of [The QCD+QED Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html). The four generic processes — quark–quark scattering, Compton scattering on a quark, quark–antiquark pair annihilation, and lepton–photon scattering — each exhibit the same structure: a sum of exchange or annihilation diagrams, with colour factors from $T_{a}$ and electric factors from $Q_\psi$. There is no photon self-vertex and no mixed vertex.

**The one-line statement.** Four topologies, factorised colour and charge, and a squared amplitude averaged over colour and spin.

**Where this sits.** This fills in the amplitude examples of the chain article [The Chain of QCD+QED](the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section.html). It is the combined version of the QCD tree-amplitude article and the QED tree-amplitude article.

## Quark–Quark Scattering

**Process.** $q_f(p_1)+q_{f'}(p_2)\to q_f(p_3)+q_{f'}(p_4)$ with colours $i,j\to i',j'$. The $t$-channel exchange is a gluon plus a photon; there is no $s$-channel because the incoming particles are different or identical quarks and the exchanged bosons are neutral under charge. With $t=(p_1-p_3)^2$,
$$
\mathcal M = \mathcal M_q\,\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}\otimes\mathbf{g}_{\imath},
$$
where the spinor factor is $\sum_{\imath}\varepsilon_{\imath}\bar u(p_3)\mathbf{g}_{\imath} u(p_1)\,\bar u(p_4)\mathbf{g}_{\imath} u(p_2)$ and the coefficient is
$$
\mathcal M_q
=(-i g_s)^2\frac{T_{a,i'i}T_{a,j'j}}{t}
+(-i eQ_f)(-i eQ_{f'})\frac{\delta_{i'i}\delta_{j'j}}{t}
=\frac{i}{t}\left[g_s^2T_{a,i'i}T_{a,j'j}+e^2Q_fQ_{f'}\delta_{i'i}\delta_{j'j}\right].
$$
The colour-averaged square of the first term gives $C_F=\tfrac43$ in the colour-singlet channel and the standard colour factor in the octet channels; the photon term contributes with the initial colour average $1/N_c^2$ times $N_c^2$ from the colour deltas, so it is proportional to $e^4Q_f^2Q_{f'}^2$. There is no interference between the colour-matrix term and the colour-delta term after colour averaging:
$$
\frac{1}{N_c^2}\sum_{i,i'}\mathrm{tr}(T_{a}T_{a})=0
$$
because $\sum_aT_{a}=0$ in any trace with one generator; more directly, the colour average of $T_{a,i'i}T_{a,j'j}$ is zero when contracted with $\delta_{i'i}\delta_{j'j}$, since $\sum_{i,i'}T_{a,ii}=0$. Hence the gluon and photon exchanges add incoherently in the colour-averaged cross-section.

**Identical quarks.** For $q_fq_f\to q_fq_f$ there is also a $u$-channel diagram with $p_3\leftrightarrow p_4$, with a relative minus sign from Fermi statistics and the colour indices exchanged. The two gluon diagrams combine into the colour tensors $T_{a,i'i}T_{a,j'j}-T_{a,i'j}T_{a,j'i}$ (up to the crossing momentum), which is the QCD result.

**What is absent.** No $Z$ or $W$ exchange, no scalar exchange. The photon coupling is diagonal in flavour and colour, $\delta_{ff'}\delta_{ij}Q_f$.

## Compton Scattering on a Quark

**Process.** $\gamma(k)+q_f(p)\to\gamma(k')+q_f(p')$. Two tree diagrams: $s$-channel quark exchange and $u$-channel quark exchange. There is no $t$-channel because the photon has no self-coupling and no direct quark–quark–photon contact term.

The amplitude is
$$
\mathcal M_{\gamma q\to\gamma q}
=(-ieQ_f)^2\,\bar u(p')\left[
\not\!\epsilon'^*\frac{\not\!p+\not\!k+m_f}{(p+k)^2-m_f^2}\not\!\epsilon
+\not\!\epsilon\frac{\not\!p-\not\!k'+m_f}{(p-k')^2-m_f^2}\not\!\epsilon'^*
\right]u(p),
$$
with colour indices unchanged (the photon vertex has $\delta_{ij}$). For an electron replace $m_f\to m_e$, $Q_f\to Q_e=-1$. The spin-averaged squared amplitude is the Klein–Nishina expression; in the massless limit it simplifies to
$$
\overline{|\mathcal M|^2}=2e^4Q_f^2\left(\frac{p\cdot k}{p\cdot k'}+\frac{p\cdot k'}{p\cdot k}\right),
$$
which gives the $1+\cos^2\theta$ angular dependence of the massless cross-section.

**Quark–gluon Compton.** The colour analogue $g q\to g q$ has the same two diagrams with gluon vertices; each vertex carries a Gell-Mann matrix and a $g_s$, and the colour factors are $(T_{a}T_{b})_{ij}$ in the $s$ channel and $(T_{b}T_{a})_{ij}$ in the $u$ channel. The sum over final colours and average over initial colours gives the standard QCD colour factors ($C_F$ and $C_A$ pieces in the squared amplitude). There is no three-gluon $s$-channel diagram because the incoming gluon–quark system has net colour; the $s$-channel gluon would couple to a quark–antiquark pair, not to a single quark.

**Absence check.** No three-photon vertex, no photon–gluon mixing, no scalar exchange.

## Quark–Antiquark Pair Annihilation

**To two photons.** $q_f(p_1)+\bar q_f(p_2)\to\gamma(k_1)+\gamma(k_2)$ has a $t$-channel quark exchange and a $u$-channel quark exchange (crossed Compton diagrams). The amplitude is proportional to $e^2Q_f^2$ and carries the colour delta $\delta_{ij}$ on the quark line. There is no $s$-channel photon diagram because the photon has no self-coupling, so the two diagrams are the whole tree amplitude. The cross-section has the same form as $e_{+}e_{-}\to\gamma\gamma$ with $e^2Q_f^2$ in place of $e^2$.

**To two gluons.** $q_f\bar q_f\to g(k_1,a)+g(k_2,b)$ has:
- a $t$-channel quark exchange with colour factor $(T_{a}T_{b})_{ij}$ and $g_s^2$;
- a $u$-channel quark exchange with $(T_{b}T_{a})_{ij}$ and $g_s^2$;
- an $s$-channel gluon exchange through the three-gluon vertex, with colour factor $if_{abc}T_{c,ij}$ and overall coupling $g_s^2$ (one quark–antiquark–gluon vertex and one three-gluon vertex; the $t$- and $u$-channel diagrams each have two quark–gluon vertices, also order $g_s^2$). The colour factor is the standard combination of $T_{a}T_{b}$ and $f_{abc}T_{c}$.
The sum is gauge invariant and gives the QCD $q\bar q\to gg$ amplitude. Colour averaged square contains $C_F$ and $C_A$ terms; the three-gluon vertex contribution carries $C_A=3$.

**To a gluon and a photon.** $q_f\bar q_f\to g(k,a)+\gamma(k')$ has only $t$- and $u$-channel quark exchanges (no mixed vertex). Amplitude proportional to $g_s eQ_f T_{a,ij}$; colour-averaged squared coefficient $C_F e^2 g_s^2Q_f^2$. This process separates the two couplings and directly probes the quark's colour and charge.

**Lepton pair annihilation.** $e_{+}(p_1)+e_{-}(p_2)\to\mu_{+}(k_1)+\mu_{-}(k_2)$ has only the photon $s$-channel, $e_{+}e_{-}\to\gamma^*\to\mu_{+}\mu_{-}$; the amplitude is proportional to $e^2Q_eQ_{\imath}$, and its spin-averaged square is $2e^4(t^2+u^2)/s^2$. No gluon channel exists because leptons are colour singlets.

## Colour and Charge Factorisation in the Squared Amplitude

For any tree amplitude, write $\mathcal M=\mathcal C\,\mathcal Q\,\mathcal L$ with $\mathcal L$ the Lorentz/spinor part. Then
$$
\overline{|\mathcal M|^2}=\overline{|\mathcal L|^2}\;\langle|\mathcal C|^2\rangle\;\langle|\mathcal Q|^2\rangle
+\text{interference terms allowed by the same colour/charge structure}.
$$
The colour average uses $\frac1{N_c^m}\sum_{\text{colour}}\mathrm{tr}(\cdots)$ with $m$ the number of initial coloured particles; the charge factor is the sum/average of products of $Q_\psi$'s.

**Key constants.** $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, $T_R=\tfrac12$, $C_F=\tfrac43$, $C_A=3$, $\sum_\psi N_cQ_\psi^2=8$.

## Checks

**Order in couplings.** $q\bar q\to\gamma$: $e$; $q\bar q\to g$: $g_s$; $q\bar q\to g\gamma$: $g_se$; $q\bar q\to\gamma\gamma$: $e^2$; $q\bar q\to gg$: $g_s^2$; $e_{+}e_{-}\to\mu_{+}\mu_{-}$: $e^2$; Compton: $e^2$; $qg\to qg$: $g_s^2$. All match the number of vertices in each tree diagram.

**Colour trace checks.** A single external colour index gives a matrix element $(T_{a})_{ij}$; no trace. A closed quark loop with two gluons gives $\tfrac12\delta_{ab}$; with one gluon gives $\mathrm{tr}(T_{a})=0$; with one gluon and one photon gives zero.

**Gauge invariance.** The sum of $s$- and $u$-channel diagrams in Compton and in $q\bar q\to gg$ is required by the Ward/Slavnov–Taylor identities; the individual diagrams are not transverse. In $q\bar q\to gg$ the three-gluon $s$-channel is necessary for gauge invariance.

**Absence checks.** No photon self-vertex, no mixed vertex, no $W/Z$, no scalar exchange, no CKM factor, no neutrino leg.

## Summary

Tree amplitudes in QCD+QED have the familiar exchange and annihilation topologies with factorised colour and electric factors. Quark–quark scattering is a sum of gluon and photon $t$-channel exchanges, which add incoherently after colour averaging. Compton scattering on a quark has $s$- and $u$-channel diagrams with amplitude $\propto e^2Q_f^2$; pair annihilation to two photons has the crossed diagrams, to two gluons includes the three-gluon $s$-channel, and to a gluon plus a photon has only quark exchange with amplitude $\propto g_seQ_f$. Lepton pair annihilation is pure photon exchange. No weak, scalar, neutrino or CKM amplitude exists.

## Extended Review: Derivation, Limits, and Consistency

The tree amplitudes cover quark–quark and quark–antiquark scattering by gluon and photon exchange, Compton scattering of a photon on a charged quark or lepton, and pair annihilation into photon or gluon pairs. Each amplitude is a sum of diagrams with colour and charge factors attached to the exchanged boson.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_\alpha$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

Quark–quark scattering receives a gluon-exchange diagram with colour factor $T_{a,ij}T_{a,kl}$ and a photon-exchange diagram with charge factor $Q_fQ_{f'}$; the two add incoherently after squaring when the final states are distinguished by colour or charge, and their interference is absent at tree level for different exchanged bosons. Quark–antiquark scattering has both $s$-channel annihilation and $t$-channel exchange diagrams; the colour factors reduce via $T_{a,ij}T_{a,kl}$ and the identity $T_{a,ij}T_{a,kl}=\tfrac12(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}\delta_{kl})$, separating colour-singlet and octet channels. Compton scattering $q\gamma\to q\gamma$ has two diagrams from the two photon attachments to the quark line; their sum is gauge-invariant by the Ward identity, and the quark's electric charge enters as $e^2Q_f^2$. Pair annihilation $q\bar q\to\gamma\gamma$ has the same two-diagram structure with the photon attachments crossed; the amplitude is proportional to $e^2Q_f^2$ and has no gluon exchange because the final photons are colour singlets. Pair annihilation into $gg$ is proportional to $g_s^2$ and carries a colour factor $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$; the photon cannot be exchanged in the $s$-channel because it is colour-neutral. Amplitudes with one photon and one gluon in the final state combine a quark–photon and a quark–gluon vertex and carry $eQ_f g_sT_{a}$.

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

The third check is the anomaly. Vector gauge anomalies cancel pairwise because every retained Dirac species is vector-like: left and right transform in the same representation with the same charge. The axial anomaly does not cancel; its colour coefficient counts the quark flavours and its electromagnetic coefficient sums $N_cQ_f^2$ over quarks and $Q_\alpha^{2}$ over charged leptons. The anomaly is a one-loop triangle effect and is exact, not a scheme-dependent truncation. Its presence does not spoil renormalisability or gauge invariance because the anomalous current is the axial current, not a gauged current; the gauged vector currents remain conserved.

### Worked Checks and Exercises

1. **Counting check.** Quark–quark scattering has gluon exchange with colour factor $T_{a}T_{a}$ and photon exchange with $Q_fQ_{f'}$. Compton scattering has two photon attachments and charge factor $e^2Q_f^2$. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Delete the photon: the purely colour amplitudes reduce to QCD tree amplitudes. Delete the gluon: the QED Compton, annihilation, and scattering amplitudes remain for the charged species. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The amplitudes use [The Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) and feed [The Chain of QCD+QED](the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section.html) and [The Applications of QCD+QED](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html). The mixed loop completion is in [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Tree Amplitudes of QCD](../articles_physics/the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes.html) — the colour amplitudes in the parent.
- [The Tree Amplitudes of Electrodynamics](../articles_physics/the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) — the QED amplitudes.
- [The QCD+QED Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) — the rules used here.
- [The Chain of QCD+QED](the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section.html) — the cross-section from these amplitudes.
- [The Applications of QCD+QED: The Parton Model, Jets and Hadron Structure](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html) — the physical processes.
