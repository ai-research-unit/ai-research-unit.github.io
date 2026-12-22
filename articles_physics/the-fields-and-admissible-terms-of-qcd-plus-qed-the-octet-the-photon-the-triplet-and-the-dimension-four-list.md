# __The Fields and Admissible Terms of QCD+QED: The Octet, the Photon, the Triplet and the Dimension-Four List__

----> <a href="../articles_physics_simplified/the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The content of QCD+QED is fixed by the parent's census rule after the weak sector is deleted: one massless gluon octet, one massless photon, six quark fields in the colour triplet, three charged leptons in the colour singlet, and no scalar. The admissible terms at dimension four are exactly the two curvature squares, the covariant Dirac kinetic terms, the nine Dirac mass terms, and the theta term.

**The one-line statement.** Three carriers — the octet, the photon, and the charged Dirac fermion — plus two gauge curvatures, one Dirac kinetic operator and one vacuum angle; the list is complete at dimension four.

**Where this sits.** The previous article, [Origin of the Model](origin-of-the-model-the-strong-electromagnetic-projection-and-the-deletion-of-the-weak-sector.html), states the projection and the deleted sector. This article writes the resulting field list and applies the four-part census rule. The next two articles refine the group data and the parameter count, and [The Density and the Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html) assembles these terms into an integrand.

## The Field Content

| Field | Spin | Gauge representation | Components / count | Mass |
|---|---:|---|---:|---:|
| gluon octet $G_{a,\imath}$ | 1 | $(\mathbf 8,0)$ | $8\times 2$ physical polarisations | 0 |
| photon $A_{\imath}$ | 1 | $(\mathbf 1,0)$ | $2$ physical polarisations | 0 |
| quarks $q_{f,i}$ | $\tfrac12$ | $(\mathbf 3,Q_f)$ | 6 flavours $\times 3$ colours $\times 4$ Dirac components | $m_f$ |
| charged leptons $\ell_\alpha$ | $\tfrac12$ | $(\mathbf 1,-1)$ | 3 species $\times 4$ Dirac components | $m_\alpha$ |

**The gluon.** Eight real fields $G_{a,\imath}$, $a=1,\dots,8$, in the adjoint representation of $\mathrm{SU}(3)_c$. It is massless and carries no electric charge. Its colour index is a free index in every term, summed only through contractions or traces.

**The photon.** One real field $A_{\imath}$, singlet under $\mathrm{SU}(3)_c$ and the gauge boson of $\mathrm{U}(1)_{\mathrm{em}}$. It is massless, neutral, and does not couple to itself.

**The quarks.** Six Dirac fields $q_f$, $f=u,d,s,c,b,t$, each with a colour triplet index $i=1,2,3$ and electric charge $Q_u=Q_c=Q_t=+\tfrac23$, $Q_d=Q_s=Q_b=-\tfrac13$. The antiquark is the conjugate field $\bar q_f$ in the antitriplet; it is not an independent carrier.

**The charged leptons.** Three Dirac fields $\ell_\alpha$, $\alpha=e,\mu,\tau$, colour singlets and charge $Q_\alpha=-1$. There are no neutral leptons in the category.

**What is absent.** No elementary scalar; no colour-octet fermion; no $W_{\pm}$, $Z$, no neutrino, no CKM mixing. The scalar absence is a statement about the carrier list: a fundamental colour-singlet scalar doublet is an $\mathrm{SU}(2)_L$ object and is deleted with the weak sector; a colour-triplet or colour-octet scalar is simply not in the world's content. Composite scalars belong to the effective theory below the QCD scale, not to this dimension-four list.

## The Dimension-Four Census Rule

A term is admissible if and only if it satisfies four conditions: it is a Lorentz scalar; it is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; it is built from the fields of this category; and its dimension is at most four. Applied to the carriers above, it returns the following list.

| Piece | Explicit expression | Dimension | Coefficient count |
|---|---|---:|---:|
| Gluon kinetic | $-\tfrac14\sum_{a,\imath\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}$ | 4 | one ($g_s$ sits in $G$) |
| Photon kinetic | $-\tfrac14\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}$ | 4 | one ($e$ sits in $D$) |
| Quark Dirac term | $\sum_f\bar q_f(\mathbf D-m_f)q_f$ | 4 | six masses |
| Charged-lepton Dirac term | $\sum_\alpha\bar\ell_\alpha(\mathbf D-m_\alpha)\ell_\alpha$ | 4 | three masses |
| Theta term | $\dfrac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$ | 4 | one angle |

In the biquaternion writing the Dirac kinetic term is
$$
\sum_f\sum_{\imath}\bar q_f\,\varepsilon_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath} q_f
+\sum_\alpha\sum_{\imath}\bar\ell_\alpha\,\varepsilon_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\ell_\alpha,
$$
with the colour index inert under the biquaternion product; the covariant derivative is
$$
D_{\imath}=\partial_{\imath}-i g_s T_{a} G_{a,\imath}-i e Q A_{\imath}.
$$
Here $T_{a}=\lambda_{a}/2$ are the eight Gell-Mann generators on the triplet, $T_{a}=0$ on the colour singlet, and $Q$ is the charge matrix of the previous article.

**Why the gluon and photon masses are absent.** A mass term $m_G^2G_{a,\imath} G_{a,\imath}$ or $m_\gamma^2A_{\imath} A_{\imath}$ is not gauge invariant. For the photon the failure is the Proca obstruction; for the gluon the mass term also destroys the local algebra required by the self-couplings. Both gauge bosons are massless because no mass row is admissible, not because a mass has been tuned to zero.

**Why the gluon self-couplings are not separate rows.** They are contained in the square $G_{a,\imath\jmath}G_{a,\imath\jmath}$: the curvature contains the abelian curl and the commutator $g_s f_{abc}G_{b,\imath} G_{c,\jmath}$; squaring produces the quadratic inverse propagator, the three-gluon vertex and the four-gluon vertex in the fixed ratio $1:g_s:g_s^2$. The photon curvature $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ has no commutator term, so no photon self-coupling exists.

**Why mixed gauge invariants are absent.** A term $F_{\imath\jmath}G_{a,\imath\jmath}$ vanishes identically because $F$ is a colour singlet and $G_{a}$ is in the adjoint: the colour trace of a single generator is zero. A term $A_{\imath} G_{a,\imath}$ is not gauge invariant. There is no kinetic mixing between the two factors: the direct product and the commuting generators forbid it.

**Why four-fermion operators are absent.** They have dimension six and belong to the effective-theory tower. The first genuinely new dimension-five operator is the magnetic-moment term $\bar q\sigma_{\imath\jmath}G_{a,\imath\jmath}T_{a} q$, suppressed by one power of a scale; it is not part of the dimension-four density.

**Why the theta term has only one coefficient.** The colour topological density $G\tilde G$ is gauge invariant, dimension four, and a total derivative. Its integral over a configuration is $32\pi^2$ times an integer (with the trace normalisation $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$). The abelian density $F\tilde F$ is also a total derivative and has no instanton sectors on $\mathbb R^4$, so no independent $\theta_{\mathrm{em}}$ parameter appears; only $\theta_{\mathrm{QCD}}$ is retained.

## The Census Table, Row by Row

| Candidate | Lorentz scalar | Gauge invariant | Carriers present | Dimension | Verdict |
|---|---|---|---:|---:|---|
| $G_{a,\imath\jmath}G_{a,\imath\jmath}$ | yes | yes | gluon | 4 | kept |
| $F_{\imath\jmath}F_{\imath\jmath}$ | yes | yes | photon | 4 | kept |
| $\bar q\,\mathbf D q$ | yes | yes | quark, gluon, photon | 4 | kept |
| $\bar\ell\,\mathbf D\ell$ | yes | yes | lepton, photon | 4 | kept |
| $\bar q_f q_f$ | yes | yes | quark | 3 | kept, mass |
| $\bar\ell_\alpha\ell_\alpha$ | yes | yes | lepton | 3 | kept, mass |
| $G\tilde G$ | yes | yes | gluon | 4 | kept, $\theta$ |
| $G_{a,\imath} G_{a,\imath}$ | yes | no | gluon | 2 | forbidden |
| $A_{\imath} A_{\imath}$ | yes | no | photon | 2 | forbidden |
| $F_{\imath\jmath}G_{a,\imath\jmath}$ | yes | no (colour trace zero) | both | 4 | forbidden |
| $(\bar q q)^2$ | yes | yes | quark | 6 | tower |
| $\bar q\sigma G q$ | yes | yes | quark, gluon | 5 | tower |
| $\sum_{\imath}\varepsilon_{\imath} A_{\imath}\bar q\mathbf{g}_{\imath} q$ | not scalar alone | requires current conservation | — | 4 | inside $D_{\imath}$ kinetic term |

The last row is the statement of minimal coupling: the photon–fermion interaction is in $D_{\imath}$, not a separate term. The same holds for the gluon.

## The Representations and Their Traces

The colour factors are fixed by the QCD parent. With $T_{a}=\lambda_{a}/2$:
$$
\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab},\qquad
[T_{a},T_{b}]=if_{abc}T_{c},\qquad
f_{acd}f_{bcd}=C_A\delta_{ab},\quad C_A=3,
$$
and
$$
\sum_a T_{a,ij}T_{a,kl}=C_F\left(\delta_{il}\delta_{jk}-\frac1{N_c}\delta_{ij}\delta_{kl}\right),\qquad
C_F=\frac{N_c^2-1}{2N_c}=\frac43,
$$
with $T_R=\tfrac12$ for the quark loop. The electromagnetic factor acts by the charge matrix $Q$; because $Q$ is proportional to the identity in colour space, the two factors commute and no mixed colour–charge generator exists. The one-loop charge sum that enters the photon self-energy is
$$
\sum_{\text{fermions}}N_c Q_f^2=3\left(3\cdot\frac49+3\cdot\frac19\right)+3\cdot 1=4+1+3=8,
$$
the first bracket from the six quarks and the last term from the three charged leptons. This number is used in the one-loop articles of the category.

## No Scalar, and What the Absence Costs

A colour-singlet scalar would have been allowed by $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ if it were neutral, and it would add a mass, a quartic self-coupling and Yukawa couplings. It is absent because the only scalar of the parent is the doublet, which is deleted with the weak sector. A colour-triplet scalar is also absent, for reasons of content; if present it would add a mass, a quartic and a coupling $q^T\epsilon q$. Neither appears in the dimension-four list, and their absence is why the category has no scalar line, no scalar mass, no quartic coupling and no Yukawa coupling. The scalar sector is treated only as a counterfactual in [Branches Not Taken in QCD+QED](branches-not-taken-in-qcd-plus-qed-a-scalar-sector-weak-currents-and-the-ckm-matrix.html).

## Checks

**Field count.** $8$ gluons $+1$ photon $=9$ gauge fields; $6$ quarks $\times 3$ colours $+3$ leptons $=21$ Dirac species counted with colour, or $9$ species counted without colour; $9$ masses.

**Dimension count.** $[G]=[A]=1$, $[q]=[\ell]=\tfrac32$, $[g_s]=[e]=0$, $[m]=1$, $[\theta]=0$. Then $[G^2]=[F^2]=4$, $[\bar qDq]=[\bar\ell D\ell]=4$, $[\bar qq]=3$ with a mass supplying the fourth power, and $[G\tilde G]=4$.

**Invariance checks.** Both curvature squares are invariant under their own factors and singlets under the other; the Dirac kinetic terms are invariant because $D_{\imath}$ transforms by the same phase/colour matrix as the spinor; the mass terms are invariant because the triplet and antitriplet (or singlet) indices are contracted; the theta term is invariant and a total derivative.

**Completeness.** At dimension four the list is complete: every gauge-invariant Lorentz scalar monomial in $G$, $F$, $q$, $\bar q$, $\ell$, $\bar\ell$ is either one of the five rows or a rewriting of one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G_{a,\imath}$, $a=1,\dots,8$ | gluon connection, adjoint of $\mathrm{SU}(3)_c$ |
| $G_{a,\imath\jmath}$ | gluon field strength |
| $A_{\imath}$ | photon field |
| $F_{\imath\jmath}$ | photon field strength |
| $q_f$, $f=u,d,s,c,b,t$ | quark Dirac fields, colour triplet |
| $\ell_\alpha$, $\alpha=e,\mu,\tau$ | charged-lepton Dirac fields, colour singlet |
| $T_{a}=\lambda_{a}/2$ | $\mathrm{SU}(3)$ generators |
| $Q$ | electric charge matrix, $\mathrm{diag}(+\tfrac23^3,-\tfrac13^3,-1^3)$ |
| $D_{\imath}=\partial_{\imath}-ig_sT_{a}G_{a,\imath}-ieQA_{\imath}$ | covariant derivative |
| $\theta_{\mathrm{QCD}}$ | vacuum angle |

## Summary

The field content is the gluon octet, the photon, six coloured quark Dirac fields and three colour-singlet charged-lepton Dirac fields. The dimension-four admissible list consists of the two curvature squares, the two covariant Dirac kinetic terms, nine Dirac masses, and the theta term. Every absence in the list is a statement: gauge invariance forbids gauge-boson masses, the abelian curvature has no commutator so the photon has no self-coupling, four-fermion operators are dimension six, and the scalar, weak bosons, neutrinos and CKM matrix are deleted with the weak sector.

## Extended Review: Derivation, Limits, and Consistency

The field list is the octet $G_{a,\imath}$, the photon $A_{\imath}$, six quark triplets $q_{f,i}$ with charges $+\tfrac23$ or $-\tfrac13$, and three charged-lepton singlets $\ell_\alpha$. The dimension-four census admits exactly two curvature squares, the covariant Dirac kinetic terms, nine mass terms, and the colour theta term.

On the derivation side, the logic is the gauge principle followed by the census. One writes the most general local density of dimension four that is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, allows the nine charged Dirac species their colour and electric charges, and includes every renormalisable term compatible with the field content. The curvature squares are forced by the kinetic terms, the covariant Dirac bilinears are forced by minimal coupling, the nine mass terms are permitted because the retained representations are vector-like, and the theta term is the single dimension-four total derivative in the colour sector. Nothing else survives: no second scalar, no four-fermion term at dimension four, no gauge-field mass term, and no mixing between the two gauge curvatures. The classification is the complete answer to a finite enumeration problem.

Conventions matter more in this calculation than in a numerical estimate. The generators are normalised by $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, the curvature is $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$, and the theta term uses $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$. A change of generator normalisation rescales $g_s$ and every colour trace together, leaving physical ratios unchanged. A change of theta normalisation would change the period of the angle, so the conventional period $2\pi$ is part of the parameter's definition. The metric signature changes index placement and signs of summed pairs, not the operator content or the parameter count.

Field-by-field bookkeeping is the cleanest audit of the census. The gauge sector contributes eight adjoint colour fields and one real abelian vector: nine Lorentz vectors and eighteen massless physical polarisations. The matter sector contributes six quark Dirac species, each a colour triplet, and three charged-lepton Dirac species, each a colour singlet: nine Dirac species, eighteen particle-antiparticle helicity labels before masses and thirty-six massive one-particle states after masses. The discrete data — three colours, quark charges $+\tfrac23$ and $-\tfrac13$, lepton charge $-1$ — are not continuous parameters. The continuous list is exactly $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, giving twelve. Any different count has included a derived scale such as $\Lambda_{\mathrm{QCD}}$, a group constant such as $N_c=3$, or a redundant coupling absorbed by a field redefinition.

The boundary of the category is equally important. Every statement must reduce to the QCD or QED parent when the other sector is switched off, and to the Standard Model when the deleted weak, scalar, neutrino, and flavour-mixing data are restored. The deletion is not a dynamical decoupling limit with a new scalar left behind: it is the restriction of the field list and symmetry group. That is why the retained fermions are vector-like, why their masses are Dirac parameters, why there is no Goldstone mode, and why the axial anomaly survives as a real quantum effect even though the mixed vector anomalies cancel.

It is useful to separate three questions that are often conflated in a field-list article: which fields exist, which symmetries act on them, and which parameters are independent. The field list is fixed by the representation content of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the symmetry group is fixed by the gauge principle and by the choice of representations; the parameter list is fixed by the census of gauge-invariant dimension-four operators plus the topological angle. A reader who changes one of the three must redo the others, because the three are linked by gauge invariance. For example, adding a coloured scalar would enlarge the field list and add a scalar quartic and mass, but it would also add a new contribution to the colour beta function and a new gauge-invariant operator to the census. Deleting the gluon would remove the theta angle and the colour axial anomaly along with the colour coupling.

The distinction between a parameter and a derived quantity is especially sharp here. The two couplings and nine masses are inputs that must be measured or fixed by matching; $\theta_{\mathrm{QCD}}$ is a dimensionless angle whose periodicity follows from the topology of the colour gauge group; $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not an independent entry. The group constants $N_c=3$, $C_F=4/3$, $C_A=3$, and $T_F=1/2$ are fixed by the representation and normalisation, while the electric charges are quantised discrete data of the retained fermions. A careful count therefore lists only $2+9+1=12$ continuous parameters and treats every other number as either discrete data, a convention, or a derived scale.

The census lists all gauge-invariant local operators without derivatives beyond those required by Lorentz invariance. For the gauge fields the only dimension-four Lorentz scalars are $G_{a,\imath\jmath}G_{a,\imath\jmath}$ and $F_{\imath\jmath}F_{\imath\jmath}$; a mixed term $G_{a,\imath\jmath}F_{\imath\jmath}$ would be a colour octet and cannot be formed because the photon curvature is a colour singlet, so any contraction with $G_{a}$ leaves a free adjoint index. Three- or four-field gauge interactions without curvature are forbidden by gauge invariance except through the non-abelian curvature square already included. For the fermions the only dimension-four bilinears are $\bar\psi \mathbf D\psi$ and $\bar\psi\psi$; the first carries one derivative and the second is the mass term. A pseudoscalar bilinear $\bar\psi i\mathsf{V}_{\mathrm{vol}}\psi$ is not gauge-invariant for the vector-like charge assignment because left and right mass terms are not independent. Four-fermion operators have dimension six and are excluded. For the gauge sector the only total derivative that can be added is $g_s^2G\tilde G/(32\pi^2)$; the abelian analogue is also a total derivative but has no topological quantisation in the QED limit. The resulting list is unique up to field redefinitions and total derivatives.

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

1. **Counting check.** The field table has eight gluons plus one photon, six quark species with three colours each, and three charged leptons; the independent parameters are $g_s,e$, the nine masses and $\theta_{\mathrm{QCD}}$. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Deleting the photon and the three leptons leaves the octet and six quarks with seven parameters plus theta; deleting the octet and theta leaves the photon and nine species with one coupling plus nine masses. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The field list is assembled into a density in [The Density and Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html), given a group-theoretic basis in [The Symmetry Group](the-symmetry-group-su-3-c-x-u-1-em-of-qcd-plus-qed-two-factors-two-couplings-and-one-charge-matrix.html), and counted in [The Content and Coefficients of QCD+QED](the-content-and-coefficients-of-qcd-plus-qed-nine-vectors-nine-charged-fermions-and-twelve-parameters.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Fields and Admissible Terms of QCD](../articles_physics/the-fields-and-admissible-terms-of-qcd-the-octet-the-triplet-and-the-dimension-four-list.html) — the colour part of this list.
- [The Fields and Admissible Terms of Electrodynamics](../articles_physics/the-fields-and-admissible-terms-of-electrodynamics.html) — the electromagnetic part.
- [The Symmetry Group SU(3)_c × U(1)_em of QCD+QED](the-symmetry-group-su-3-c-x-u-1-em-of-qcd-plus-qed-two-factors-two-couplings-and-one-charge-matrix.html) — the group behind the representations.
- [The Density and the Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html) — the list assembled into an integrand.
- [The Content and Coefficients of QCD+QED](the-content-and-coefficients-of-qcd-plus-qed-nine-vectors-nine-charged-fermions-and-twelve-parameters.html) — the parameter count that follows from the list.
