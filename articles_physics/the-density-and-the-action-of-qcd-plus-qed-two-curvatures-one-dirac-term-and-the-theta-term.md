# __The Density and the Action of QCD+QED: Two Curvatures, One Dirac Term and the Theta Term__

----> <a href="../articles_physics_simplified/the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The QCD+QED Lagrangian density is the sum of five blocks: the colour curvature square, the electromagnetic curvature square, one covariant Dirac term for all nine charged fermion species (containing their nine Dirac masses), and the theta term. Nothing else is present at dimension four.

**The one-line statement.**
$$
\mathcal L_{\mathrm{QCD+QED}}
=-\frac14\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}
-\frac14\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}
+\sum_{\psi}\bar\psi\left(\mathbf D-m_\psi\right)\psi
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
$$
with the sum over $\psi\in\{q_u,q_d,q_s,q_c,q_b,q_t,e,\mu,\tau\}$ and the colour triplet contracted on the quarks.

**Where this sits.** This is the assembly article of the density section. It expands the list of [The Fields and Admissible Terms of QCD+QED](the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list.html), states the sign and trace conventions, and separates the classical density from the gauge-fixed quantum action. The next article treats the gauge self-interactions in detail, and [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) collects every definition in one place.

## The Two Curvatures and the Connection

**Colour connection and curvature.** The gluon field is $G_{a,\imath}$, $a=1,\dots,8$, with generators $T_{a}=\lambda_{a}/2$. The field strength is
$$
G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}.
$$
The first two terms are the abelian curl; the third is the non-abelian commutator and carries the entire self-interaction of the gluon.

**Electromagnetic connection and curvature.** The photon is $A_{\imath}$, and
$$
F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}.
$$
There is no commutator term; the photon is abelian and does not couple to itself.

**Covariant derivative.** On a fermion field $\psi$ with colour generator $T_{a}$ (zero for leptons) and charge $Q_\psi$,
$$
D_{\imath}\psi=\left(\partial_{\imath}-i g_s T_{a} G_{a,\imath}-i e Q_\psi A_{\imath}\right)\psi.
$$
The two couplings enter once each. In the biquaternion writing the Dirac kinetic operator is
$$
\sum_{\imath} \varepsilon_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath},
$$
acting componentwise on the spinor with the colour index inert. The sign rule is $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$ with every summed index written low; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics.

## The Five Blocks

**1. Gluon kinetic block.**
$$
\mathcal L_G=-\frac14\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}.
$$
Expanding the curvature square produces a quadratic term with two derivatives (the inverse gluon propagator), a cubic term with one derivative and three fields (the three-gluon vertex, proportional to $g_s f_{abc}$), and a quartic term with no derivative and four fields (the four-gluon vertex, proportional to $g_s^2$). One coupling $g_s$ fixes all three in the ratio $1:g_s:g_s^2$.

**2. Photon kinetic block.**
$$
\mathcal L_A=-\frac14\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}.
$$
It produces only the quadratic inverse propagator; there is no photon self-coupling.

**3. Fermion Dirac block.** For each species,
$$
\mathcal L_{q_f}=\bar q_f\left(\mathbf D-m_f\right)q_f,\qquad
\mathcal L_{\ell_\alpha}=\bar\ell_\alpha\left(\mathbf D-m_\alpha\right)\ell_\alpha,
$$
with colour indices contracted on the quarks and $T_{a}$ in the fundamental. Expanding $D_{\imath}$ gives the free Dirac kinetic term, the quark–gluon vertex ($-g_s\sum_{\imath}\varepsilon_{\imath}\bar q\mathbf{g}_{\imath} T_{a} q\,G_{a,\imath}$) and the fermion–photon vertex ($-eQ_\psi\sum_{\imath}\varepsilon_{\imath}\bar\psi\mathbf{g}_{\imath}\psi A_{\imath}$). Minimal coupling fixes both interactions; there is no independent four-fermion or magnetic-moment term at dimension four.

**4. Mass terms.** The masses appear as $-\sum_\psi m_\psi\bar\psi\psi$. They are allowed because every retained fermion is vector-like under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the left- and right-handed components pair in the same representation. The six quark masses and three charged-lepton masses are the nine mass parameters.

**5. Theta block.**
$$
\mathcal L_\theta=\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath},
\qquad
\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}.
$$
It is a total derivative, $\sum_a G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}=\sum_{\imath}\partial_{\imath} K_{\imath}$ for the Chern–Simons current $K_{\imath}$ including the $f_{abc}$ cubic term. Its integral on a compactified configuration is $32\pi^2$ times an integer. It does not affect the classical equations of motion but weights instanton sectors and is physical through the axial anomaly.

**What is not in the density.** The gauge-fixing term $-\frac1{2\zeta}\sum_a(\partial_{\imath} G_{a,\imath})^2$ and the ghost term $\bar c_{a}(-\partial^2)c_{a}+\cdots$ are added by the promotion, not by the classical density. They depend on the gauge parameter and are not physical fields. The classical density has the five blocks; the quantum action has the extra fixing and ghost blocks.

## The Action

The action is the integral of the density over four-volume:
$$
S_{\mathrm{QCD+QED}}=\int\mathrm d^4x\,\mathcal L_{\mathrm{QCD+QED}}.
$$
The action adds boundary data, the variational principle, and the topological quantisation of the theta term. Its variation gives the field equations of [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html).

**The parameter count of the density.** The coefficients are $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$: twelve. The gauge principle fixes the form of every interaction once the group, representations and charges are fixed; it does not fix the numerical values of the couplings, masses or angle.

## How This Density Relates to the Parent

Starting from the complete Standard Model Lagrangian in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html), delete the weak-boson kinetic and mass terms, the weak charged and neutral currents, the scalar kinetic, potential and Higgs blocks, the Yukawa block, the neutrino kinetic terms and the CKM matrix. Keep the photon combination and replace the remaining covariant derivative by $D_{\imath}=\partial_{\imath}-ig_sT_{a}G_{a,\imath}-ieQA_{\imath}$. What remains is the five-block density above, with the quarks and charged leptons written as Dirac fields with Dirac masses.

**What is not changed.** The colour sector is the QCD block of the parent; the electromagnetic sector is the QED block of the parent restricted to the nine charged species; the theta term is the parent's $\theta_{\mathrm{QCD}}$ term. The density is a restriction, not a new construction. In the corpus's biquaternion language the photon and Dirac blocks are the blocks of [The Density and the Action of Electrodynamics](../articles_physics/the-density-and-the-action-of-electrodynamics.html), and the colour and theta blocks are those of [The Density and the Action of QCD](../articles_physics/the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html).

## Checks

**Term count.** Five blocks: gluon kinetic, photon kinetic, fermion Dirac (including masses), theta. Splitting masses from kinetic, or the two curvature squares, changes the block grouping but not the content.

**Coupling count.** Two independent gauge couplings $g_s$, $e$; nine mass coefficients; one angle.

**Gauge invariance.** The curvature squares are invariant because the curvatures transform homogeneously; the Dirac term because $D_{\imath}$ transforms with the same matrices as the spinor; the mass terms because chirality pairs in the same representation; the theta term as a total derivative of a gauge-invariant density.

**Sign and factor checks.** With $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ the $-\tfrac14$ of the gluon kinetic term is canonical; the photon kinetic term has the same normalisation; the quark–gluon vertex carries $g_sT_{a}$ and the fermion–photon vertex carries $eQ_\psi$. The theta normalisation $g_s^2/(32\pi^2)$ makes its integral an integer multiple of $\theta_{\mathrm{QCD}}$.

**No forbidden content.** No $W_{\pm}$, $Z$, scalar doublet, Yukawa coupling, neutrino or CKM entry appears in any block.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G_{a,\imath}$, $G_{a,\imath\jmath}$ | gluon connection and curvature, $a=1,\dots,8$ |
| $A_{\imath}$, $F_{\imath\jmath}$ | photon and its curvature |
| $T_{a}=\lambda_{a}/2$ | colour generators on the triplet |
| $f_{abc}$ | $\mathrm{SU}(3)$ structure constants |
| $Q_\psi$ | electric charge of species $\psi$ |
| $D_{\imath}$ | covariant derivative with both connections |
| $q_f$, $\ell_\alpha$ | six quark and three charged-lepton Dirac fields |
| $m_f$, $m_\alpha$ | the nine Dirac masses |
| $g_s$, $e$ | strong and electromagnetic couplings |
| $\theta_{\mathrm{QCD}}$ | vacuum angle |
| $\tilde G_{a,\imath\jmath}$ | dual field strength |

## Summary

The QCD+QED density is two curvature squares (non-abelian colour, abelian photon), one covariant Dirac term for six coloured quarks and three charged leptons with their nine Dirac masses, and the theta term. The gauge self-interactions and the fermion–gauge vertices are contained in these blocks; no independent scalar, four-fermion, or magnetic-moment term exists at dimension four. Gauge-fixing and ghosts belong to the promotion, not the density. The twelve parameters are the two couplings, nine masses and one angle, and the density is the parent Standard Model density with the weak and scalar rows deleted.

## Extended Review: Derivation, Limits, and Consistency

The density consists of two curvature squares, a single covariant Dirac term for all nine charged species with their nine masses, and the theta term. The classical density is distinct from the gauge-fixed quantum action; gauge fixing and ghosts are added by the promotion.

On the derivation side, the logic is the gauge principle followed by the census. One writes the most general local density of dimension four that is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, allows the nine charged Dirac species their colour and electric charges, and includes every renormalisable term compatible with the field content. The curvature squares are forced by the kinetic terms, the covariant Dirac bilinears are forced by minimal coupling, the nine mass terms are permitted because the retained representations are vector-like, and the theta term is the single dimension-four total derivative in the colour sector. Nothing else survives: no second scalar, no four-fermion term at dimension four, no gauge-field mass term, and no mixing between the two gauge curvatures. The classification is the complete answer to a finite enumeration problem.

Conventions matter more in this calculation than in a numerical estimate. The generators are normalised by $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, the curvature is $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$, and the theta term uses $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$. A change of generator normalisation rescales $g_s$ and every colour trace together, leaving physical ratios unchanged. A change of theta normalisation would change the period of the angle, so the conventional period $2\pi$ is part of the parameter's definition. The metric signature changes index placement and signs of summed pairs, not the operator content or the parameter count.

Field-by-field bookkeeping is the cleanest audit of the census. The gauge sector contributes eight adjoint colour fields and one real abelian vector: nine Lorentz vectors and eighteen massless physical polarisations. The matter sector contributes six quark Dirac species, each a colour triplet, and three charged-lepton Dirac species, each a colour singlet: nine Dirac species, eighteen particle-antiparticle helicity labels before masses and thirty-six massive one-particle states after masses. The discrete data — three colours, quark charges $+\tfrac23$ and $-\tfrac13$, lepton charge $-1$ — are not continuous parameters. The continuous list is exactly $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, giving twelve. Any different count has included a derived scale such as $\Lambda_{\mathrm{QCD}}$, a group constant such as $N_c=3$, or a redundant coupling absorbed by a field redefinition.

The boundary of the category is equally important. Every statement must reduce to the QCD or QED parent when the other sector is switched off, and to the Standard Model when the deleted weak, scalar, neutrino, and flavour-mixing data are restored. The deletion is not a dynamical decoupling limit with a new scalar left behind: it is the restriction of the field list and symmetry group. That is why the retained fermions are vector-like, why their masses are Dirac parameters, why there is no Goldstone mode, and why the axial anomaly survives as a real quantum effect even though the mixed vector anomalies cancel.

It is useful to separate three questions that are often conflated in a field-list article: which fields exist, which symmetries act on them, and which parameters are independent. The field list is fixed by the representation content of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the symmetry group is fixed by the gauge principle and by the choice of representations; the parameter list is fixed by the census of gauge-invariant dimension-four operators plus the topological angle. A reader who changes one of the three must redo the others, because the three are linked by gauge invariance. For example, adding a coloured scalar would enlarge the field list and add a scalar quartic and mass, but it would also add a new contribution to the colour beta function and a new gauge-invariant operator to the census. Deleting the gluon would remove the theta angle and the colour axial anomaly along with the colour coupling.

The distinction between a parameter and a derived quantity is especially sharp here. The two couplings and nine masses are inputs that must be measured or fixed by matching; $\theta_{\mathrm{QCD}}$ is a dimensionless angle whose periodicity follows from the topology of the colour gauge group; $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not an independent entry. The group constants $N_c=3$, $C_F=4/3$, $C_A=3$, and $T_F=1/2$ are fixed by the representation and normalisation, while the electric charges are quantised discrete data of the retained fermions. A careful count therefore lists only $2+9+1=12$ continuous parameters and treats every other number as either discrete data, a convention, or a derived scale.

Writing the two curvature squares explicitly, the colour term expands into the gluon propagator inverse, the three-gluon vertex and the four-gluon vertex, while the photon term gives the photon propagator inverse and no self-vertex. The Dirac term expands into the free kinetic term plus two minimal-coupling vertices: a quark–gluon vertex with colour generator $T_{a}$ and a quark–photon vertex with charge $Q_f$, while the charged lepton has only the photon vertex. The mass terms are the nine Dirac masses, allowed because the left and right fields sit in the same representation. The theta term is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$, a total derivative whose integral is $32\pi^2$ times an integer; it does not affect the local equations of motion but labels the vacuum. The action is the spacetime integral of the density plus boundary conditions; in the quantum generating functional the gauge-fixing terms $-\frac1{2\zeta}(\partial_{\imath} G_{a,\imath})^2-\frac1{2\xi}(\partial_{\imath} A_{\imath})^2$ and the ghost term $\bar c_{a}(-\partial^2)c_{a}+\cdots$ are required to invert the quadratic kernels. They depend on gauge parameters and are not part of the physical density. The biquaternion writing replaces the spacetime Dirac operator by a sum of products of left/right algebra generators and the covariant derivative, with colour treated as an inert internal index and the photon connection as the abelian part; the sign rule $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$ fixes metric contractions.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

Three independent limits organise consistency. Setting $g_s=0$ removes the colour interaction while retaining the photon and the charged spectrum; setting $e=0$ removes the electromagnetic interaction while retaining the colour octet and its self-couplings; setting both to zero leaves the free layer with nine massless vectors and nine massive Dirac fermions. The theta angle is a colour topological parameter and disappears with the gluon field. In each limit the parameter count drops by the expected number of couplings, while the discrete colour and charge assignments remain bookkeeping labels.

Another check is operator uniqueness at dimension four. The two curvature squares are the only gauge-invariant four-derivative structures; the Dirac kinetic terms are the only fermion bilinears with one derivative; the mass terms are the only Lorentz scalars formed from one left and one right field; and the theta term is the only total derivative not fixed as the divergence of a gauge-covariant current alone. There is no dimension-four operator mixing colour and electromagnetic field strengths, because the only singlet contractions vanish by the tracelessness of the generators and the abelian curvature is colour-neutral. A term such as $G_{a,\imath\jmath}F_{\imath\jmath}$ would require a colour octet source, which the photon does not supply.

Finally, the quantum numbers of the retained fields close under the gauge group without additional matter. A quark triplet with charge $Q_f$ and its Dirac conjugate are in the same colour representation, so the mass bilinear is invariant and no scalar is needed to pair them. The charged lepton is a colour singlet with the same structure. Consequently the gauge anomalies of the vector currents cancel between left and right for each Dirac species, while the axial anomaly remains and is accounted for by the triangle diagram. This is the structural reason the category is anomaly-free without a Green–Schwarz term, extra fermions, or a scalar sector.

### Worked Checks and Exercises

1. **Counting check.** The density has five blocks and twelve parameters; the gauge-fixing and ghost terms are absent from the classical list but present in the quantum action. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Setting $g_s=0$ removes the colour curvature and theta, leaving the photon curvature plus the Dirac term for nine species; setting $e=0$ removes the photon curvature and the lepton coupling, leaving the colour curvature and six quark species. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The density assembles [The Fields and Admissible Terms](the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list.html) and the gauge vertices in [The Gauge Self-Interactions](the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling.html); the complete boxed form is in [The Complete Lagrangian Density](the-complete-lagrangian-density-of-qcd-plus-qed.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Density and the Action of QCD](../articles_physics/the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html) — the colour block.
- [The Density and the Action of Electrodynamics](../articles_physics/the-density-and-the-action-of-electrodynamics.html) — the electromagnetic block.
- [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html) — the parent density.
- [The Gauge Self-Interactions of QCD+QED](the-gauge-self-interactions-of-qcd-plus-qed-the-gluon-triple-and-quartic-vertices-and-no-photon-self-coupling.html) — the curvature square expanded.
- [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) — the same density with every definition collected.
