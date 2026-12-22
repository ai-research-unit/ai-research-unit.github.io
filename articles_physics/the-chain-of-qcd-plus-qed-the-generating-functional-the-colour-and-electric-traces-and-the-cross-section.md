# __The Chain of QCD+QED: The Generating Functional, the Colour and Electric Traces and the Cross Section__

----> <a href="../articles_physics_simplified/the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The chain from the QCD+QED action to a measured cross-section has four links: the generating functional $Z$ of the gauge-fixed path integral; the correlation functions and $S$-matrix from its derivatives; the colour and electric traces that factorise an amplitude; and the cross-section formula with initial-state averaging and final-state summing. Each link is fixed by the fields and couplings of the category; no weak or scalar link exists.

**The one-line statement.** $Z$ gives the amplitudes, the colour and charge traces factorise them, and the cross-section turns their averaged square into a number.

**Where this sits.** This follows [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html) and precedes [The QCD+QED Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html). It is the combined version of the QCD and QED chain articles.

## The Generating Functional

The path integral with sources is
$$
Z[J,\eta,\bar\eta,\xi,\bar\xi,\zeta,\bar\zeta]
=\int\mathcal DG\,\mathcal DA\,\mathcal Dq\,\mathcal D\bar q\,\mathcal D\ell\,\mathcal D\bar\ell\,\mathcal D\bar c\,\mathcal Dc\;
\exp\!\left(i\int\mathrm d^4x\left[\mathcal L_{\mathrm{GF+gh}}+\mathcal L_{\mathrm{src}}\right]\right),
$$
where $\mathcal L_{\mathrm{GF+gh}}$ is the complete gauge-fixed QCD+QED Lagrangian including ghosts, and
$$
\mathcal L_{\mathrm{src}}
=\sum_a G_{a,\imath} J_{a,\imath}+A_{\imath} J_{\mathrm{em},\imath}
+\sum_f(\bar\eta_f q_f+\bar q_f\eta_f)
+\sum_\alpha(\bar\xi_2\pi\alpha_u\ell_\alpha+\bar\ell_\alpha\xi_2\pi\alpha_u)
+\text{ghost sources}.
$$
The fields in the measure are exactly the nine gauge fields, the nine charged Dirac species and the colour ghosts. There is no scalar, weak boson or neutrino source.

**Connected and 1PI functionals.** Write $Z=e^{iW}$; $-iW$ generates connected correlators. The Legendre transform gives the effective action $\Gamma$, whose second derivative is the full inverse propagator and whose higher derivatives are the 1PI vertices. The loop expansion of $\Gamma$ is the loop expansion of the category.

**Vacuum and stability.** The vacuum-to-vacuum amplitude $v_0^{\dagger}v_0$ is the phase of the path integral. Its imaginary part encodes vacuum decay into real charged pairs; the real part gives the vacuum energy. The theta dependence is in the weight of topological sectors.

## From $Z$ to the S-Matrix

The LSZ reduction strips the external propagators and puts external legs on shell:
$$
S_{fi}=\langle v_{f,\mathrm{out}},\,v_{i,\mathrm{in}}\rangle
=\text{LSZ}\left[\langle T\prod\phi_{i}(x_i)\prod\phi_f^*(y_f)\rangle_{\mathrm{vac}}\right].
$$
The $S$-matrix element is $S_{fi}=\delta_{fi}+(2\pi)^4\delta^4(P_f-P_i)\,i\mathcal M_{fi}$. The amplitude $\mathcal M_{fi}$ is read from the Green's function of the external fields:
- external gluons from $T(G_{a,\imath} G_{b,\jmath}\cdots)$ with polarisation vectors;
- external photons from $T(A_{\imath}\cdots)$ with polarisation vectors;
- external quarks from $T(q_f\bar q_f\cdots)$ with Dirac spinors;
- external antiquarks from $T(\bar q_f q_f\cdots)$ with conjugate spinors;
- external charged leptons from $T(\ell_\alpha\bar\ell_\alpha\cdots)$.

**Ghosts and external states.** Ghost fields $c_{a},\bar c_{a}$ have no external on-shell states; Their correlators enter only inside loops and cancel the unphysical gluon polarisations. Physical external states are transverse gluons, transverse photons, and on-shell quarks and charged leptons with the appropriate spin polarisations. No external ghost, no scalar, no weak boson, no neutrino.

**Ward–Slavnov–Taylor identities.** The gauge invariance of the action implies Slavnov–Taylor identities among the correlators: the colour ones follow from $\mathrm{SU}(3)_c$ gauge invariance and involve ghosts; the abelian ones are the Ward identities of $\mathrm{U}(1)_{\mathrm{em}}$. They enforce transversality of the gauge-boson self-energies and equality of the vertices in the gauge-invariant combinations.

## Colour and Electric Traces

Because the group is a direct product and $Q$ is central in colour, every amplitude factorises:
$$
\mathcal M = \mathcal M_{\mathrm{Lor/spec}} \times \mathcal C_{\mathrm{colour}} \times \mathcal Q_{\mathrm{charge}},
$$
where $\mathcal C_{\mathrm{colour}}$ is a product of $T_{a}$'s and $f_{abc}$'s contracted or traced, and $\mathcal Q_{\mathrm{charge}}$ is a product of the species' charges and $e$'s (and $g_s$'s for gluon vertices).

**Colour trace rules.** For a closed quark line with $n$ gluons:
$$
\mathrm{Tr}(T_{a_1}T_{a_2}\cdots T_{a_n}),\qquad \mathrm{Tr}(T_{a})=0,\qquad \mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}.
$$
For an external quark line, the ordered matrix $(T_{a_1}T_{a_2}\cdots)_{ij}$. For an external antiquark, $(\cdots T_{a_n}T_{a_1})_{ij}$, with the reversed order. The structure-constant contractions satisfy $f_{acd}f_{bcd}=C_A\delta_{ab}$, $C_A=3$. Quark loops with an odd number of photon insertions do not vanish by colour (photons carry no colour) but the charge trace may vanish or be nonzero according to the charges; e.g. $\sum_f Q_f^3$ is nonzero in this category.

**Electric trace rules.** A closed fermion line with $n$ photons carries $Q_f^n$ times a colour factor $N_c$ if the fermion is a quark, or $1$ if a lepton, summed over flavours. At one loop the photon vacuum-polarisation sum is
$$
\sum_\psi N_cQ_\psi^2=3\left(3\cdot\frac49+3\cdot\frac19\right)+3\cdot1=8.
$$
A closed quark line with one photon and one gluon carries $\mathrm{Tr}(T_{a})\sum_f Q_f=0$: the colour trace kills it, consistent with the absence of a mixed two-gluon–photon local counterterm.

**Averaging and summing.** Physical cross-sections average over initial colour ($1/N_c$ per initial quark) and spin ($1/2$ per initial fermion polarisation; $1/2$ per gauge-boson polarisation), and sum over final colour and spin. For an initial $q\bar q$ pair with colour average,
$$
\frac{1}{N_c}\sum_{a,ij}(T_{a,ij})(T_{a,ij})^*=\frac{1}{N_c}\mathrm{Tr}(T_{a}T_{a})=C_F=\frac43.
$$
For an initial colour-singlet hadron the average is over its colour-singlet state, which is one colour state.

## The Cross-Section

For a $2\to n$ scattering with initial momenta $p_1,p_2$ and final momenta $p_3,\dots,p_{n+2}$,
$$
\mathrm d\sigma
=\frac{1}{4\sqrt{(p_1\cdot p_2)^2-m_1^2m_2^2}}\;
\overline{|\mathcal M|^2}\;
(2\pi)^4\delta^4\!\left(p_1+p_2-\sum_f p_f\right)
\prod_f\frac{\mathrm d^3p_f}{(2\pi)^32E_f}.
$$
The factor $4\sqrt{\cdots}$ is the flux; $\overline{|\mathcal M|^2}$ is the spin- and colour-averaged squared amplitude summed over final colours and spins. The phase-space integral is Lorentz invariant.

**Example: $e_{+}e_{-}\to\mu_{+}\mu_{-}$.** Only the photon $s$-channel diagram contributes, with $\mathcal M=i e^2Q_eQ_{\imath}\,\sum_{\imath}\varepsilon_{\imath}\bar v\mathbf{g}_{\imath} u\,\bar u\mathbf{g}_{\imath} v/s$. Its spin-averaged square in the massless limit is
$$
\overline{|\mathcal M|^2}=2e^4\frac{t^2+u^2}{s^2}=e^4(1+\cos^2\theta),
$$
and
$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{(2\pi\alpha_u)^{2}}{4s}(1+\cos^2\theta),\qquad
\sigma=\frac{16\pi^3\alpha_u^2}{3s}.
$$
No colour factor appears because both species are colour singlets.

**Example: $e_{+}e_{-}\to q\bar q$.** The same photon diagram with $Q_{\imath}\to Q_f$ and an extra colour sum over final states:
$$
R=\frac{\sigma(e_{+}e_{-}\to q\bar q)}{\sigma(e_{+}e_{-}\to\mu_{+}\mu_{-})}=N_cQ_f^2=3Q_f^2.
$$
Summing over flavours gives the $R$-ratio of the previous application article.

**Example: $q\bar q\to g\gamma$.** The amplitude is proportional to $g_s eQ_f T_{a,ij}$; the colour-averaged square carries $C_F=\tfrac43$ and the charge factor $Q_f^2$.

## Checks

**Factorisation.** In every amplitude the colour and charge factors are multiplicative and independent; the Lorentz/spinor factor is the same as in a theory with a single abelian factor for each diagram topology.

**Trace checks.** $\mathrm{Tr}(T_{a})=0$ (no mixed kinematic gluon–photon vertex); $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ (gluon vacuum polarisation colour factor); $\sum_fQ_f=2$ and $\sum_fN_cQ_f^2=4$ for the six quarks; $\sum_\alpha Q_\alpha^{2}=3$; total charge sum of squares $4+3+1=8$ with $N_c=3$ included.

**Cross-section limit.** $e_{+}e_{-}\to\mu_{+}\mu_{-}$ gives $\sigma=16\pi^3\alpha_u^2/(3s)$; the photon propagator and vertex normalisation are consistent with [The Feynman Rules of Electrodynamics](../articles_physics/the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html).

**Absence checks.** No $W/Z$ or neutrino initial state; no scalar exchange; no ghost external state; no CKM factor.

## Summary

The chain from action to cross-section runs through the generating functional $Z$ with sources for the gluon, photon, quarks, charged leptons and colour ghosts, the LSZ reduction to amplitudes, the factorisation of colour factors (from $T_{a}$, $f_{abc}$, $\mathrm{Tr}$) and electric factors (from $Q_\psi$, $e$), and the cross-section formula with initial averaging and final summing. The charge sum $\sum_\psi N_cQ_\psi^2=8$ and the colour average $C_F=\tfrac43$ are the two numbers most used in the chain. No weak, scalar, neutrino or CKM element enters it.

## Extended Review: Derivation, Limits, and Consistency

The chain article follows the generating functional from the path integral to the connected correlators, then to the S-matrix and cross section. Colour and electric traces appear in closed fermion loops and in averaged amplitudes; the cross section is obtained from the spin- and colour-summed squared amplitude and the relativistic phase space.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_\alpha$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{Tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

The generating functional $Z[J,\eta,\bar\eta]$ includes sources for the gauge fields and fermions, with the gauge-fixed action and ghost determinant. Taking functional derivatives gives the Green functions; dividing out disconnected pieces gives the connected functions, and the Legendre transform gives the effective action. The S-matrix is obtained from amputated on-shell Green functions, with the external legs projected onto physical polarisations and spinors. A closed quark loop carries a colour trace $\mathrm{Tr}(T_{a_1}\cdots T_{a_k})$ and a factor $N_c=3$ for a closed fundamental loop, together with the product of electric charges at photon attachments. A closed lepton loop carries no colour trace and only the charge product. For an amplitude with external quarks, averaging over initial colours divides by $N_c$ and $N_c^2-1$ for gluons, while summing over final colours multiplies by the representation dimension; the colour algebra is simplified with $T_{a}T_{a}=C_F\mathbf1$, $f_{acd}f_{bcd}=C_A\delta_{ab}$, and the Jacobi identity. The squared amplitude is summed over spins and colours, and the cross section is the flux factor times the Lorentz-invariant phase-space integral. The same chain reduces to the QCD or QED calculation when the other coupling is set to zero; the mixed terms are proportional to products of the two couplings and the corresponding colour and charge factors.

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

1. **Counting check.** A closed quark loop contributes a colour trace and a charge product; a closed lepton loop contributes only the charge product. External colour averaging uses $1/N_c$ or $1/(N_c^2-1)$. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: all colour traces reduce to $N_c$ factors for the species count and external coloured legs disappear, leaving the QED chain. Set $e=0$: all charge factors disappear, leaving the QCD chain. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The chain starts from [The Promotion](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html) and produces [The Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) and [The Tree Amplitudes](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html). The regulator and identities are in [The Regulator and Subtraction](the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Chain of QCD: The Generating Functional, the Colour Trace and the Cross Section](../articles_physics/the-chain-of-qcd-the-generating-functional-the-colour-trace-and-the-cross-section.html) — the colour chain in the parent.
- [The Promotion of the Quark-Gluon-Photon System](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html) — the path integral and ghosts.
- [The QCD+QED Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) — the rules used in the amplitudes.
- [The Tree Amplitudes of QCD+QED](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html) — the amplitudes in detail.
- [The Applications of QCD+QED: The Parton Model, Jets and Hadron Structure](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html) — the cross-sections in use.
