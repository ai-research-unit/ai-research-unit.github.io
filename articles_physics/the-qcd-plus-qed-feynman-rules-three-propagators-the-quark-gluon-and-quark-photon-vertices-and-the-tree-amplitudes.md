# __The QCD+QED Feynman Rules: Three Propagators, the Quark-Gluon and Quark-Photon Vertices and the Tree Amplitudes__

----> <a href="../articles_physics_simplified/the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The Feynman rules of QCD+QED are the rules of the colour sector plus the rules of the electromagnetic sector, with no mixed vertex and no photon self-vertex. There are three propagators (gluon, photon, fermion), two fermion–gauge vertices (quark–gluon, quark–photon/lepton–photon), two pure-gluon vertices (cubic, quartic), and one ghost–gluon vertex. Tree amplitudes are assembled from them with overall colour and charge factors.

**The one-line statement.** Read the five blocks of the density as vertex rules: the curvature squares give gluon self-vertices and the photon inverse propagator; the covariant Dirac term gives the quark–gluon and fermion–photon vertices; the mass terms give the fermion inverse propagator; the theta term is a total derivative and contributes to instanton sectors, not to local Feynman rules.

**Where this sits.** This is the momentum-space translation of [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) and [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html). It combines the QCD article [The QCD Feynman Rules](../articles_physics/the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes.html) with the QED rules of [The Feynman Rules of Electrodynamics](../articles_physics/the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html).

## Propagators

**Gluon.** In covariant gauge with parameter $\xi$,
$$
D_{ab,\imath\jmath}(k)=\frac{-i\,\delta_{ab}}{k^2+i0}\left(g_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^2+i0}\right).
$$
The colour factor is $\delta_{ab}$; the eight species of internal line are a consequence of the adjoint representation.

**Photon.** In covariant gauge with parameter $\zeta$,
$$
D_{\imath\jmath}(k)=\frac{-i}{k^2+i0}\left(g_{\imath\jmath}-(1-\zeta)\frac{k_{\imath} k_{\jmath}}{k^2+i0}\right).
$$
Same tensor structure, no colour delta.

**Fermion.** For a quark of flavour $f$ and colour $i$,
$$
S_{f,ij}(p)=\frac{i\,(\mathbf{g}_{\imath} p_{\imath}+m_f)\delta_{ij}}{p^2-m_f^2+i0},
$$
and for a charged lepton $2\pi\alpha_u$,
$$
S_\alpha(p)=\frac{i\,(\mathbf{g}_{\imath} p_{\imath}+m_\alpha)}{p^2-m_\alpha^{2}+i0}.
$$
All nine species have the same Dirac numerator; only the mass and internal index differ.

**Ghost.** For completeness, the colour ghost propagator is
$$
\Delta_{ab}(k)=\frac{i\,\delta_{ab}}{k^2+i0},
$$
with two adjoint Grassmann lines and no physical external states. The photon has no ghost line.

## Vertices

**Quark–gluon.** For a quark of flavour $f$, colour $i$ incoming and $j$ outgoing, gluon colour $a$ and Lorentz index $\mu$:
$$
V_{q\bar q g,a,\imath ij}=-i g_s\,\mathbf{g}_{\imath}\,T_{a,ij}.
$$
The factor $T_{a,ij}$ carries the colour.

**Quark–photon.** For the same quark line with a photon of Lorentz index $\mu$ and charge $Q_f$:
$$
V_{q\bar q\gamma,\imath ij}=-i e\,\mathbf{g}_{\imath}\,Q_f\,\delta_{ij}.
$$
The charge is proportional to the identity in colour, so colour is conserved along the fermion line.

**Charged-lepton–photon.** Same form, colour singlet:
$$
V_{\ell\bar\ell\gamma,\imath}=-i e\,\mathbf{g}_{\imath}\,Q_\alpha,\qquad Q_\alpha=-1.
$$

**Three-gluon.** With all momenta incoming, legs $(a,\mu),(b,\nu),(c,\rho)$:
$$
g_s f_{abc}\Big[(p_1-p_2)_\rho\delta_{\imath\jmath}+(p_2-p_3)_{\imath}\delta_{\jmath\rho}+(p_3-p_1)_{\jmath}\delta_{\rho\imath}\Big].
$$
**Four-gluon.** The expression from [The Gauge Self-Interactions of QCD+QED](the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling.html), proportional to $g_s^2$ with three $ff$ pairings.

**Ghost–gluon.** From $\mathcal L_{\mathrm{gh}}$:
$$
-g_s f_{abc}\,p_{\imath}
$$
for a ghost momentum $p$ entering the ghost–gluon–antighost vertex, with $f_{abc}$ the colour tensor.

**Vertices that are absent.** No three-photon or four-photon vertex; no mixed $G_{a}AG_{b}$, $G_{a}A^2$ or $G_{a}F$ vertex; no scalar–fermion or scalar–gauge vertex; no weak vertex; no four-fermion vertex at dimension four.

## Feynman Rules in Practice

1. Draw all topologies with the allowed vertices and propagators; at tree level there are no loops and no symmetry-factor ambiguities except for identical external particles.
2. Assign momenta with overall conservation at every vertex; each internal line carries the momentum fixed by the vertices.
3. Multiply the vertex factors and propagators; for a closed fermion loop multiply by $-1$ and take the colour trace, and add the ghost loop with its own $-1$ and colour factor.
4. Sum over internal colour and flavour indices; the external colour/charge indices are kept.
5. Multiply by the overall factor $i$ and divide by symmetry factors for identical external legs.

**Colour and charge bookkeeping.** Because $T_{a}$ acts on quarks and $Q$ is a multiple of the identity in colour, any amplitude factorises into a colour factor (a product of $T_{a}$'s and $f_{abc}$'s traced or contracted) and a charge factor (a product of the external species' $Q$'s and $e$'s). For example, the quark–gluon vertex carries one $T_{a}$ and $g_s$; the quark–photon vertex one $Q_f$ and $e$.

## Tree Amplitudes

**Quark–antiquark annihilation to a photon.** $q_f(p_1)+\bar q_f(p_2)\to\gamma(k)$:
$$
\mathcal M=i(-ieQ_f)\,\sum_{\imath}\varepsilon_{\imath}\bar v(p_2)\mathbf{g}_{\imath} u(p_1)\,\epsilon_{\imath}(k),
$$
with colour $\delta_{ij}$ inherited from the quark line. The amplitude is proportional to $eQ_f$ and not to $g_s$.

**Quark–antiquark annihilation to a gluon.** $q_f+\bar q_f\to g(k,a)$:
$$
\mathcal M=-i g_s\,T_{a,ij}\,\sum_{\imath}\varepsilon_{\imath}\bar v(p_2)\mathbf{g}_{\imath} u(p_1)\,\epsilon_{a,\imath}^{*}(k),
$$
with the opposite sign convention for the anti-quark vertex absorbed in the definition of the spinor.

**Quark–antiquark annihilation to a gluon and a photon.** $q_f+\bar q_f\to g(k,a)+\gamma(k')$ proceeds through two tree diagrams exchanging a quark in the $t$ and $u$ channels (there is no mixed vertex). The amplitude is proportional to $g_s e Q_f T_{a,ij}$ times the colour/charge-stripped QED-like Compton amplitude. The colour factor of the squared amplitude, summed over final colours and averaged over initial colours, is $\mathrm{Tr}(T_{a}T_{a})/N_c=C_F=\tfrac43$, with the charge factor $e^2Q_f^2$.

**Quark–quark scattering.** $q_f q_{f'}\to q_f q_{f'}$ receives a one-gluon exchange and a one-photon exchange in the $t$ channel:
$$
\mathcal M\sim \frac{g_s^2\,T_{a,i'i}T_{a,j'j}}{t}\,\sum_{\imath}\varepsilon_{\imath}\bar u\mathbf{g}_{\imath} u\,\bar u\mathbf{g}_{\imath} u
+\frac{e^2Q_fQ_{f'}\,\delta_{i'i}\delta_{j'j}}{t}\,\sum_{\imath}\varepsilon_{\imath}\bar u\mathbf{g}_{\imath} u\,\bar u\mathbf{g}_{\imath} u.
$$
The two terms add coherently; the relative strength is set by $g_s^2$ versus $e^2Q_fQ_{f'}$ and by the different colour tensors.

**Electron–muon scattering.** $e_{-}\mu_{-}\to e_{-}\mu_{-}$ has only the photon $t$-channel diagram, with amplitude $\propto e^2Q_eQ_{\imath}$; no gluon diagram exists because leptons are colour singlets.

**Compton-like processes.** $q_f g\to q_f g$ and $q_f\gamma\to q_f\gamma$ each have $s$ and $u$ quark-exchange diagrams; the QCD amplitude has the colour factor $(T_{a}T_{b})_{ij}$ in $s$ and $(T_{b}T_{a})_{ij}$ in $u$; the QED amplitude carries $Q_f^2 e^2$.

**What no tree amplitude contains.** No $W_{\pm}$ or $Z$ exchange, no scalar exchange, no neutrino leg, no CKM factor, no four-fermion contact term. Any diagram with a photon self-vertex or a mixed photon–gluon vertex is absent.

## Checks

**Vertex inventory.** Fermion–gauge: $q\bar qg$, $q\bar q\gamma$, $\ell\bar\ell\gamma$ (three). Pure gauge: $ggg$, $gggg$ (two). Ghost–gluon: one. Total six types of interaction vertex in the classical-plus-ghost action. Photon self-vertices: zero. Mixed vertices: zero.

**Propagator inventory.** Gluon $8\times8$ colour matrix; photon scalar colour; quark $6\times3\times3$ flavour-colour matrix; lepton $3$ diagonal; ghost $8\times8$. Three physical propagator types plus the ghost.

**Colour-factor check.** A closed colour line gives $\mathrm{Tr}(\cdots)$; a quark loop with two gluons gives $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$; with one photon and one gluon gives $\mathrm{Tr}(T_{a})=0$, consistent with no mixed two-gluon–photon effective vertex with one gluon.

**Charge-factor check.** Each photon vertex carries $eQ_\psi$; each gluon vertex carries $g_sT_{a}$; a diagram with $n_\gamma$ photons and $n_g$ gluons scales as $e^{n_\gamma}g_s^{n_g}$ times the product of charges and colour tensors.

## Summary

The QCD+QED Feynman rules consist of the gluon, photon and fermion propagators (plus the colour ghost), the quark–gluon and fermion–photon vertices, the three- and four-gluon vertices, and the ghost–gluon vertex. There are no photon self-vertices and no mixed photon–gluon vertices. Tree amplitudes factorise into colour factors from $T_{a}$ and $f_{abc}$ and charge factors from $Q_\psi$ and $e$; the relative strength of colour and electric exchanges is set by $g_s$ and $eQ$. No weak, scalar, neutrino or CKM content enters any rule.

## Extended Review: Derivation, Limits, and Consistency

The Feynman rules are three propagators (gluon, photon, quark or lepton Dirac), the quark–gluon and quark–photon vertices, the lepton–photon vertex, the three- and four-gluon vertices, and the ghost–gluon vertices. All factors follow from the classical curvature and covariant derivative with the stated generator normalisation.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_\alpha$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{Tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

The gluon propagator is $(-i)\delta_{ab}[g_{\imath\jmath}-(1-\zeta)k_{\imath} k_{\jmath}/k^2]/(k^2+i\epsilon)$ in a covariant gauge; the photon propagator is $(-i)\delta_{\imath\jmath}[g_{\imath\jmath}-(1-\xi)k_{\imath} k_{\jmath}/k^2]/(k^2+i\epsilon)$; the fermion propagator is $i\bigl(i\sum_{\imath} p_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m\bigr)/(p^2-m^2+i\epsilon)$ for each of the nine species. The quark–gluon vertex is $ig_s\mathbf{g}_{\imath} T_{a}$ (sign fixed by $D_{\imath}=\partial_{\imath}-ig_sG$), the quark–photon vertex is $ieQ_f\mathbf{g}_{\imath}$, and the lepton–photon vertex is $ieQ_\alpha\mathbf{g}_{\imath}$. The three-gluon vertex is $g_s f_{abc}$ times a momentum-space tensor with three Lorentz indices and antisymmetry under leg exchange; the four-gluon vertex is $g_s^2$ times a sum of products of two structure constants. The ghost–gluon vertex is proportional to $g_s f_{abc}$ times the momentum of the ghost line. There is no photon self-vertex, no mixed photon–gluon vertex, and no lepton–gluon vertex. The tree amplitudes are assembled by drawing all diagrams with the required external legs, assigning the vertex and propagator factors, summing over colours with the trace normalisation, and imposing momentum conservation and on-shell conditions. The relative signs between diagrams are fixed by the Faddeev–Popov ghost contributions in the gauge sector and by Fermi statistics for fermion exchange.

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

1. **Counting check.** The propagator list has one gluon, one photon, and one Dirac propagator per species. The interaction list has quark–gluon, quark–photon, lepton–photon, three-gluon, four-gluon, and ghost–gluon vertices; no photon self-vertex or mixed gauge vertex appears. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set the photon coupling to zero: the photon propagator and photon vertices decouple, leaving the QCD rules. Set the colour coupling to zero: the gluon propagator and coloured vertices decouple, leaving the QED rules; ghost vertices vanish. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The rules derive from [The Complete Lagrangian Density](the-complete-lagrangian-density-of-qcd-plus-qed.html) and are used in [The Tree Amplitudes](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html), [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html), and [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The QCD Feynman Rules: Propagators, Vertices and Colour Factors](../articles_physics/the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes.html) — the colour-sector rules.
- [The Feynman Rules of Electrodynamics: Propagators and Vertices](../articles_physics/the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html) — the QED rules.
- [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) — the density these rules come from.
- [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html) — the ghost vertex and propagators.
- [The Tree Amplitudes of QCD+QED](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html) — amplitudes and amplitude squares in detail.
