# __The Content and Coefficients of QCD+QED: Nine Vectors, Nine Charged Fermions and Twelve Parameters__

----> <a href="../articles_physics_simplified/the-content-and-coefficients-of-qcd-plus-qed-nine-vectors-nine-charged-fermions-and-twelve-parameters_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** QCD+QED contains nine gauge fields, nine charged fermion species, and twelve independent parameters. Every number is a count with a reason: eight gluons plus one photon, six quarks with colour plus three charged leptons, and two couplings plus nine masses plus one vacuum angle.

**The one-line statement.** Nine vectors, nine charged fermions, twelve parameters; the difference from the Standard Model's twelve vectors, twelve fermions and nineteen parameters is exactly the deleted weak and scalar sector.

**Where this sits.** This is the counting companion to [The Fields and Admissible Terms of QCD+QED](the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list.html) and [The Symmetry Group](the-symmetry-group-su-3-c-x-u-1-em-of-qcd-plus-qed-two-factors-two-couplings-and-one-charge-matrix.html). It fixes the dictionary of inputs and derived quantities used by later articles.

## Nine Gauge Fields

| Field | Group factor | Number | Mass | Physical polarisations |
|---|---|---:|---:|---:|
| $G_{a,\imath}$, $a=1,\dots,8$ | $\mathrm{SU}(3)_c$ adjoint | 8 | 0 | $8\times 2=16$ |
| $A_{\imath}$ | $\mathrm{U}(1)_{\mathrm{em}}$ | 1 | 0 | 2 |
| **Total** | | **9** | | **18** |

**Why eight gluons.** The adjoint of $\mathrm{SU}(3)$ has $N_c^2-1=8$ states labelled by the Gell-Mann generators. The photon is the single connection of the abelian factor. No weak bosons are present.

**Polarisation count.** Each massless vector has two physical polarisations, giving eighteen bosonic degrees of freedom: sixteen gluon states and two photon states. Off shell each field has four components per colour, but gauge fixing and ghosts remove the unphysical ones; the ghost is not a gauge field and is counted only in the quantum action.

## Nine Charged Fermion Species

| Species | Type | Colour | Electric charge | Dirac masses | Count |
|---|---|---|---:|---|---:|
| $u,c,t$ | quarks | $\mathbf 3$ | $+\tfrac23$ | $m_u,m_c,m_t$ | 3 |
| $d,s,b$ | quarks | $\mathbf 3$ | $-\tfrac13$ | $m_d,m_s,m_b$ | 3 |
| $e,\mu,\tau$ | charged leptons | $\mathbf 1$ | $-1$ | $m_e,m_\mu,m_\tau$ | 3 |
| **Total** | | | | **9 masses** | **9** |

**What "species" counts.** A species is a four-component Dirac field. A quark species carries a colour triplet index; a charged-lepton species is a colour singlet. Counting Dirac components with colour gives $6\times 3=18$ coloured Dirac fields plus $3$ lepton Dirac fields, total $21$. Counting gauge species gives $6+3=9$.

**Antiparticles.** Each Dirac field describes a particle and an antiparticle of opposite charge. The antiquark transforms in $\bar{\mathbf 3}$ with charge $-Q_f$; the antilepton has charge $+1$. Antiparticles are not extra species; they are the negative-frequency modes of the same field.

**Fermionic degrees of freedom.** Each massive Dirac species has four internal states (two spins for particle and two for antiparticle). The coloured sector has $6\times 3\times 4=72$ states and the lepton sector $3\times 4=12$, total $84$. This number enters the finite-temperature counting of the fluid articles.

**No neutrinos.** A neutrino would be electrically neutral and colourless; with the weak sector deleted it has no gauge interaction at dimension four and no scalar Yukawa term, so it is not a species of this category.

## Twelve Parameters

| Parameter | Symbol | Count | Origin |
|---|---|---:|---|
| Strong coupling | $g_s$ | 1 | gauge principle, value free |
| Electromagnetic coupling | $e$ | 1 | gauge principle, value free |
| Quark masses | $m_u,m_d,m_s,m_c,m_b,m_t$ | 6 | inputs, inherited as numbers from Yukawa sector |
| Charged-lepton masses | $m_e,m_\mu,m_\tau$ | 3 | inputs, inherited as numbers from Yukawa sector |
| Vacuum angle | $\theta_{\mathrm{QCD}}$ | 1 | coefficient of $G\tilde G$ |
| **Total** | | **12** | |

**The arithmetic from the Standard Model.** The Standard Model has nineteen parameters: three gauge couplings, six quark masses, three charged-lepton masses, the scalar mass and vacuum value, four CKM mixing parameters, and $\theta_{\mathrm{QCD}}$. Deleting the weak sector removes one gauge coupling, the two scalar parameters and the four CKM parameters:
$$
19-1-2-4=12.
$$
The nine fermion masses and $\theta_{\mathrm{QCD}}$ are untouched, and the strong coupling stays. The electromagnetic coupling is the surviving abelian coupling; here it is an independent parameter of the $\mathrm{U}(1)_{\mathrm{em}}$ factor.

**What is not a parameter.** $N_c=3$ is group data; $C_A=3$ and $C_F=\tfrac43$ are arithmetic; $T_R=\tfrac12$ is a normalisation convention; $\alpha_u=e^2/(\epsilon_0hc_0)=1/861.023$ and $\alpha_s=g_s^2/(4\pi)$ are derived couplings; $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation; the charges $Q_f$ are fixed by the representation. A reader who counts fourteen has counted $N_c$ and $\Lambda_{\mathrm{QCD}}$.

**The theta angle.** $\theta_{\mathrm{QCD}}$ multiplies $g_s^2/(32\pi^2)G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}$. It is dimensionless, is a total derivative classically, and is physical at quantum level because the axial rotation that would remove it is anomalous. Its experimental bound $|\bar\theta|\lesssim10^{-10}$ from the neutron electric dipole moment makes it the smallest dimensionless parameter of the category. There is no independent electromagnetic theta angle: $F\tilde F$ has no instanton sector on $\mathbb R^4$.

## Derived Quantities and Their Relations

| Quantity | Definition or relation | Value / note |
|---|---|---|
| Strong coupling constant | $\alpha_s=g_s^2/(4\pi)$ | runs with scale |
| Fine-structure constant | $\alpha_u=e^2/(\epsilon_0hc_0)=1/861.023$ | $\simeq1/861.023$ at low energy |
| Colour Casimirs | $C_A=3$, $C_F=\tfrac43$, $T_R=\tfrac12$ | from $N_c=3$ |
| Charge sum | $\sum_\psi N_c Q_\psi^2=8$ | enters QED beta function |
| QCD scale | $\Lambda_{\mathrm{QCD}}$ | generated from $g_s$ by dimensional transmutation |
| One-loop QCD coefficient | $b_{\mathrm{QCD},0}=11-\tfrac23N_f$ | with all six quarks active: $7$ |

**The one-loop coefficients.** With $N_f=6$ active quark flavours, in the convention $\beta(g_s)=-g_s^3 b_0/(16\pi^2)$,
$$
b_{\mathrm{QCD},0}=11-\frac23 N_f=11-4=7>0,
$$
which is asymptotic freedom. The QED coefficient in $\beta(e)=e^3 b_{\mathrm{em}}/(16\pi^2)$ is
$$
b_{\mathrm{em}}=\frac43\sum_\psi N_c Q_\psi^2=\frac43\cdot 8=\frac{32}{3}>0,
$$
which is screening. The two signs are opposite because the gluon's antiscreening dominates its quark screening while the photon has no self-interaction. These numbers are derived in the one-loop articles.

## Biquaternion Dictionary of the Count

The biquaternion algebra carries the spacetime and spinor indices of the nine Dirac fields and the two curvature tensors. The colour index and the charge matrix are internal labels appended to the biquaternion-valued Dirac field. The count of fields is therefore the same as in the component writing: the algebra neither supplies nor removes any gauge field. The eight gluons are transcribed from the QCD parent, the photon is the $\mathrm{U}(1)$ connection as in the QED parent, and the charge matrix $Q$ is the diagonal matrix recorded in [The QED Piece](../articles_physics/the-qed-piece-one-charge-matrix-and-the-charge-table-it-fixes.html).

## Checks

**Gauge-field count.** $8+1=9$. The parent has $8+3+1=12$; deleting the three weak bosons gives nine.

**Fermion count.** $3$ up-type $+3$ down-type $+3$ charged leptons $=9$ species. Counting colours: $6\times3+3=21$ Dirac fields. Counting massive Dirac degrees of freedom: $21\times4=84$.

**Mass count.** Six quark masses plus three charged-lepton masses equals nine, matching the nine species.

**Parameter count.** $1$ strong coupling $+1$ electric coupling $+9$ masses $+1$ angle $=12$.

**Dimensionless-constant check.** $\alpha_s$ and $2\pi\alpha_u$ are derived, not counted; $\theta_{\mathrm{QCD}}$ is the only angle; $N_c=3$ is not a parameter.

## Summary

QCD+QED has nine gauge fields (eight gluons and one photon), nine charged fermion species (six coloured quarks and three colour-singlet charged leptons), nine Dirac masses, two independent gauge couplings, and one vacuum angle: twelve parameters in all. The counts follow from deleting the weak sector of the Standard Model, and every absence — no weak bosons, no scalar, no neutrinos, no CKM — is reflected in the numbers. The derived quantities $\alpha_s$, $2\pi\alpha_u$, the Casimirs and $\Lambda_{\mathrm{QCD}}$ are not parameters.

## Extended Review: Derivation, Limits, and Consistency

The counting article fixes nine gauge fields, nine charged fermion species, and twelve continuous parameters. Eight gluons and one photon give nine vectors; six coloured quarks and three charged leptons give nine Dirac species; $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$ give twelve parameters.

On the derivation side, the logic is the gauge principle followed by the census. One writes the most general local density of dimension four that is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, allows the nine charged Dirac species their colour and electric charges, and includes every renormalisable term compatible with the field content. The curvature squares are forced by the kinetic terms, the covariant Dirac bilinears are forced by minimal coupling, the nine mass terms are permitted because the retained representations are vector-like, and the theta term is the single dimension-four total derivative in the colour sector. Nothing else survives: no second scalar, no four-fermion term at dimension four, no gauge-field mass term, and no mixing between the two gauge curvatures. The classification is the complete answer to a finite enumeration problem.

Conventions matter more in this calculation than in a numerical estimate. The generators are normalised by $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, the curvature is $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$, and the theta term uses $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$. A change of generator normalisation rescales $g_s$ and every colour trace together, leaving physical ratios unchanged. A change of theta normalisation would change the period of the angle, so the conventional period $2\pi$ is part of the parameter's definition. The metric signature changes index placement and signs of summed pairs, not the operator content or the parameter count.

Field-by-field bookkeeping is the cleanest audit of the census. The gauge sector contributes eight adjoint colour fields and one real abelian vector: nine Lorentz vectors and eighteen massless physical polarisations. The matter sector contributes six quark Dirac species, each a colour triplet, and three charged-lepton Dirac species, each a colour singlet: nine Dirac species, eighteen particle-antiparticle helicity labels before masses and thirty-six massive one-particle states after masses. The discrete data — three colours, quark charges $+\tfrac23$ and $-\tfrac13$, lepton charge $-1$ — are not continuous parameters. The continuous list is exactly $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, giving twelve. Any different count has included a derived scale such as $\Lambda_{\mathrm{QCD}}$, a group constant such as $N_c=3$, or a redundant coupling absorbed by a field redefinition.

The boundary of the category is equally important. Every statement must reduce to the QCD or QED parent when the other sector is switched off, and to the Standard Model when the deleted weak, scalar, neutrino, and flavour-mixing data are restored. The deletion is not a dynamical decoupling limit with a new scalar left behind: it is the restriction of the field list and symmetry group. That is why the retained fermions are vector-like, why their masses are Dirac parameters, why there is no Goldstone mode, and why the axial anomaly survives as a real quantum effect even though the mixed vector anomalies cancel.

It is useful to separate three questions that are often conflated in a field-list article: which fields exist, which symmetries act on them, and which parameters are independent. The field list is fixed by the representation content of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the symmetry group is fixed by the gauge principle and by the choice of representations; the parameter list is fixed by the census of gauge-invariant dimension-four operators plus the topological angle. A reader who changes one of the three must redo the others, because the three are linked by gauge invariance. For example, adding a coloured scalar would enlarge the field list and add a scalar quartic and mass, but it would also add a new contribution to the colour beta function and a new gauge-invariant operator to the census. Deleting the gluon would remove the theta angle and the colour axial anomaly along with the colour coupling.

The distinction between a parameter and a derived quantity is especially sharp here. The two couplings and nine masses are inputs that must be measured or fixed by matching; $\theta_{\mathrm{QCD}}$ is a dimensionless angle whose periodicity follows from the topology of the colour gauge group; $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not an independent entry. The group constants $N_c=3$, $C_F=4/3$, $C_A=3$, and $T_F=1/2$ are fixed by the representation and normalisation, while the electric charges are quantised discrete data of the retained fermions. A careful count therefore lists only $2+9+1=12$ continuous parameters and treats every other number as either discrete data, a convention, or a derived scale.

Every count has a reason that can be checked against the field table. The gluon count is $N_c^2-1=8$ for $N_c=3$, and the photon is one real vector for the abelian factor, so the gauge sector has $9$ fields and $18$ massless physical polarisations. The quark sector has six flavours, each a colour triplet with four Dirac components, and the lepton sector has three charged species with four components each; before masses this is $9$ Dirac species and $18$ particle-antiparticle helicity labels, and after masses each Dirac species has two spin states for particle and antiparticle, giving $36$ massive one-particle states. The parameter count is $2$ couplings from the two factors, $6$ quark masses, $3$ charged-lepton masses, and one colour angle. The colour multiplicity $3$, the Casimirs $C_F=4/3$ and $C_A=3$, the trace normalisation $T_F=1/2$, and the charges $+2/3,-1/3,-1$ are discrete data or conventions, not continuous parameters. $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation from $g_s$ and the renormalisation scale and is not an independent input. The parent's nineteen parameters reduce to the twelve retained entries; the difference consists of weak couplings, scalar parameters, neutrino-related and mixing entries.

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

1. **Counting check.** Check the gauge sector as $8+1=9$ vectors, the matter sector as $6$ quark Dirac species plus $3$ charged-lepton Dirac species equals $9$, and the parameter sector as $2+9+1=12$. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Delete the photon and the three charged leptons: $9-1=8$ gauge fields, $6$ Dirac species, and $8$ parameters $(g_s,6\text{ masses},\theta)$. Delete the gluon and theta: the QED case keeps one photon and all nine charged species, so the field count is one vector plus nine Dirac species and the parameter count is $1+9=10$. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The count is the bookkeeping convention for [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html), [The Particular Cases of QCD+QED](the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html), and [The Neighbouring Objects of QCD+QED](the-neighbouring-objects-of-qcd-plus-qed-pure-qcd-pure-quantum-electrodynamics-and-the-standard-model.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Standard Model Content, Quantum Numbers and the Nineteen Parameters](../articles_physics/the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the parent count.
- [The Fields and Admissible Terms of QCD+QED](the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list.html) — the field list behind these counts.
- [The Symmetry Group SU(3)_c × U(1)_em of QCD+QED](the-symmetry-group-su-3-c-x-u-1-em-of-qcd-plus-qed-two-factors-two-couplings-and-one-charge-matrix.html) — the charges and Casimirs.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — where the two beta coefficients are computed.
