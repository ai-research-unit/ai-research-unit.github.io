# __The Symmetry Group SU(3)_c × U(1)_em of QCD+QED: Two Factors, Two Couplings and One Charge Matrix__

----> <a href="../articles_physics_simplified/the-symmetry-group-su-3-c-x-u-1-em-of-qcd-plus-qed-two-factors-two-couplings-and-one-charge-matrix_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The gauge group of QCD+QED is the direct product $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$. It has two independent factors, two independent couplings $g_s$ and $e$, and one charge matrix $Q$ that tells the electromagnetic factor how to act on each fermion multiplet. The factors commute, so there is no kinetic mixing; the fermion charges are vector-like, so gauge anomalies cancel pairwise while the axial anomaly remains.

**The one-line statement.** Two factors, two couplings, one charge matrix; the direct product forbids mixing, the vector-like charge assignment cancels gauge anomalies, and the axial anomaly survives.

**Where this sits.** The previous article, [The Fields and Admissible Terms of QCD+QED](the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list.html), listed the fields. This article writes the group data that organise them, including the charge matrix that replaces the deleted weak structure. It cites the QCD and QED parents for representation theory.

## The Group and Its Generators

The group is
$$
\mathcal G=\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}.
$$
A group element acts as
$$
\psi\longmapsto e^{i2\pi\alpha_u Q}U\psi,
$$
where $U\in\mathrm{SU}(3)_c$ acts on colour indices and $e^{i2\pi\alpha_u Q}$ is the electromagnetic phase with charge matrix $Q$. Because $Q$ is proportional to the identity on every colour multiplet, the factors commute and the Lie algebra splits:
$$
\mathfrak{su}(3)_c\oplus\mathfrak u(1)_{\mathrm{em}}.
$$

**Colour generators.** Eight Hermitian generators $T_{a}=\lambda_{a}/2$, $a=1,\dots,8$, satisfy
$$
[T_{a},T_{b}]=i f_{abc}T_{c},\qquad
\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}.
$$
They act in the fundamental on the quark triplet, in the conjugate on the antiquark, in the adjoint on the gluon via the structure constants, and trivially on leptons and the photon. The Casimirs are
$$
C_A=N_c=3,\qquad C_F=\frac{N_c^2-1}{2N_c}=\frac43,\qquad T_R=\tfrac12.
$$

**The electromagnetic generator.** One generator $Q$, diagonal on the nine Dirac species:
$$
Q=\mathrm{diag}\Big(+\tfrac23,+\tfrac23,+\tfrac23,\,-\tfrac13,-\tfrac13,-\tfrac13,\,-1,-1,-1\Big)
$$
in the basis $(u,c,t,d,s,b,e,\mu,\tau)$. On the gluon and photon, $Q=0$. On the quark colour triplet, $Q=Q_f\mathbf 1_3$: the same charge for all three colours, which is the statement that colour and electricity do not mix.

## Representations of the Carriers

| Carrier | $\mathrm{SU}(3)_c$ | $\mathrm{U}(1)_{\mathrm{em}}$ charge |
|---|---|---:|
| $G_{a,\imath}$ | $\mathbf 8$ (adjoint) | 0 |
| $A_{\imath}$ | $\mathbf 1$ (connection) | 0 |
| $q_{u,c,t}$ | $\mathbf 3$ | $+\tfrac23$ |
| $q_{d,s,b}$ | $\mathbf 3$ | $-\tfrac13$ |
| $\bar q_{u,c,t}$ | $\bar{\mathbf 3}$ | $-\tfrac23$ |
| $\bar q_{d,s,b}$ | $\bar{\mathbf 3}$ | $+\tfrac13$ |
| $\ell_{e,\imath,\tau}$ | $\mathbf 1$ | $-1$ |
| $\bar\ell_{e,\imath,\tau}$ | $\mathbf 1$ | $+1$ |

All left- and right-handed components of a given Dirac field sit in the same row: $q_{u,L}$ and $q_{u,R}$ both transform as $(\mathbf 3,+\tfrac23)$. This is the **vector-like** property produced by the projection onto $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, and it is why mass terms are allowed.

## The Covariant Derivative and the Two Couplings

On a field $\psi$ with colour generator $T_{a}$ and charge $Q$, the covariant derivative is
$$
D_{\imath}\psi=\left(\partial_{\imath}-i g_s T_{a} G_{a,\imath}-i e Q A_{\imath}\right)\psi.
$$
The two couplings appear once each, multiplying the two commuting generators. There is no cross term: a mixed generator proportional to both $T_{a}$ and $Q$ would require a non-central element commuting with all of $\mathrm{SU}(3)$, and none exists beyond the identity, already absorbed into $Q$.

**Why exactly two couplings.** A single coupling would require the two factors to be embedded in a simple group. Here no embedding is present, so the colour coupling $g_s$ and the electric coupling $e$ are independent parameters. The weak coupling and hypercharge coupling are absent because the weak factor is deleted.

**The field strengths.** The colour curvature is
$$
G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath},
$$
and the electromagnetic curvature is
$$
F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}.
$$
The non-abelian term is present only in $G$; $F$ is abelian. The two couplings run independently at one loop: $g_s$ is asymptotically free with the six active quarks, $b_{\mathrm{QCD},0}=11-\tfrac23\cdot6=7>0$, while $e$ is screened by all charged fermions, $b_{\mathrm{em}}=\tfrac43\cdot 8=\tfrac{32}{3}>0$.

## The Charge Matrix and the Anomalies

The matrix $Q$ is the only non-trivial $\mathrm{U}(1)$ datum. Its entries are fixed by the electric charges of the retained parent fermions:
$$
Q_u=Q_c=Q_t=+\frac23,\qquad Q_d=Q_s=Q_b=-\frac13,\qquad Q_e=Q_{\imath}=Q_\tau=-1.
$$

**Vector-like check.** On each Dirac field, $Q_L=Q_R$. Therefore the electromagnetic current is purely vector,
$$
J_{\mathrm{em},\imath}=\sum_\psi Q_\psi\bar\psi\mathbf{g}_{\imath}\psi,
$$
with no axial part.

**Gauge anomalies.** The triangle anomaly is proportional to the difference between left- and right-handed charges. Because $Q_L=Q_R$ for every species, each species contributes zero to the gauge anomaly sums; hence the $\mathrm{SU}(3)^3$, $\mathrm{SU}(3)^2\mathrm{U}(1)$, $\mathrm{U}(1)^3$ and mixed gravitational anomalies cancel pairwise. The charge sums that enter loop amplitudes are not zero:
$$
\sum_\psi Q_\psi^2=\frac{16}{3},\qquad
\sum_\psi N_c Q_\psi^2=3\left(3\cdot\frac49+3\cdot\frac19\right)+3=8.
$$
The first counts colour singlets as one; the second includes $N_c=3$ for the six quarks and $1$ for the three leptons. The fact that $\sum_\psi Q_\psi=-2\neq0$ does not signal a gauge anomaly in a vector-like theory; it is the coefficient of a mixed anomaly with an external axial current, not a gauge-gauge-gauge triangle.

**The axial anomaly.** The singlet axial current
$$
j_{5,\imath}=\sum_{\text{species}}\bar\psi\mathbf{g}_{\imath}\mathsf{V}_{\mathrm{vol}}\psi
$$
is not conserved:
$$
\partial_{\imath} j_{5,\imath}=\frac{g_s^2 N_f}{16\pi^2}\sum_a G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
+\alpha_u/2\sum_\psi N_c Q_\psi^2\,F_{\imath\jmath}\tilde F_{\imath\jmath},
$$
with the trace normalisation $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and $N_f=6$ coloured quark flavours. The colour coefficient is fixed by the same normalisation that fixes the coefficient of the theta term; the anomaly and $\theta_{\mathrm{QCD}}$ are two readings of one number. This surviving axial anomaly is treated in [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html).

## Trace Factorisation and the Biquaternion Language

The trace conventions are inherited from the QCD parent:
$$
\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab},\qquad
\sum_a T_{a,ij}T_{a,kl}=C_F\left(\delta_{il}\delta_{jk}-\tfrac1{N_c}\delta_{ij}\delta_{kl}\right).
$$
Because $Q$ is proportional to the identity in colour, a closed quark loop with both gluons and photons attached factorises into a colour trace $\mathrm{Tr}(T_{a_1}\cdots T_{a_m})$ and a charge factor $\prod Q_f$. Every mixed amplitude therefore has a colour factor equal to the pure QCD factor times a charge factor.

In the biquaternion language the algebra carries the Lorentz/spinor structure, while the group acts on internal indices and commutes with the spacetime algebra. The $\mathrm{U}(1)_{\mathrm{em}}$ factor is the charge matrix $Q$, and the colour factor is the set of Gell-Mann matrices transcribed from the QCD parent (the algebra has no $\mathfrak{su}(3)$). The combined covariant derivative $D_{\imath}=\partial_{\imath}-ig_sT_{a}G_{a,\imath}-ieQA_{\imath}$ is the one that enters the retained Dirac kinetic term in [The Density and the Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html).

## Checks

**Commuting check.** $[T_{a},Q]=0$ on every multiplet because $Q=Q_f\mathbf 1_3$ on the quark triplet and $T_{a}=0$ on leptons; the group is a direct product.

**Charge-assignment check.** The charges are those of the retained Standard Model fermions: $+\tfrac23$ for up-type quarks, $-\tfrac13$ for down-type quarks, $-1$ for charged leptons.

**Count check.** Nine gauge fields: eight from the adjoint of $\mathrm{SU}(3)$ and one from $\mathrm{U}(1)$. Two couplings: one per factor. One charge matrix: one $\mathrm{U}(1)$ generator.

**Anomaly check.** Vector-likeness $Q_L=Q_R$ cancels all gauge triangle anomalies pairwise; the singlet axial anomaly is nonzero and proportional to $G\tilde G$ and $F\tilde F$.

## Summary

The gauge group is the direct product $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, with eight colour generators $T_{a}=\lambda_{a}/2$ and one charge matrix $Q$. Two independent couplings $g_s$ and $e$ enter the covariant derivative; the colour curvature is non-abelian and the photon curvature abelian. The retained fermions are vector-like, so gauge anomalies cancel pairwise; the axial anomaly remains and is tied to the theta term. Colour and charge traces factorise, which fixes the mixed one-loop arithmetic.

## Extended Review: Derivation, Limits, and Consistency

The group is the direct product $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$. The factors commute, so there is no kinetic mixing and no mixed gauge self-coupling; the charge matrix assigns $+\tfrac23$ or $-\tfrac13$ to each quark flavour and $-1$ to each charged lepton.

On the derivation side, the logic is the gauge principle followed by the census. One writes the most general local density of dimension four that is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, allows the nine charged Dirac species their colour and electric charges, and includes every renormalisable term compatible with the field content. The curvature squares are forced by the kinetic terms, the covariant Dirac bilinears are forced by minimal coupling, the nine mass terms are permitted because the retained representations are vector-like, and the theta term is the single dimension-four total derivative in the colour sector. Nothing else survives: no second scalar, no four-fermion term at dimension four, no gauge-field mass term, and no mixing between the two gauge curvatures. The classification is the complete answer to a finite enumeration problem.

Conventions matter more in this calculation than in a numerical estimate. The generators are normalised by $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, the curvature is $G_{a,\imath\jmath}=\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath}+g_s f_{abc}G_{b,\imath} G_{c,\jmath}$, and the theta term uses $\tilde G_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{a,\rho\sigma}$. A change of generator normalisation rescales $g_s$ and every colour trace together, leaving physical ratios unchanged. A change of theta normalisation would change the period of the angle, so the conventional period $2\pi$ is part of the parameter's definition. The metric signature changes index placement and signs of summed pairs, not the operator content or the parameter count.

Field-by-field bookkeeping is the cleanest audit of the census. The gauge sector contributes eight adjoint colour fields and one real abelian vector: nine Lorentz vectors and eighteen massless physical polarisations. The matter sector contributes six quark Dirac species, each a colour triplet, and three charged-lepton Dirac species, each a colour singlet: nine Dirac species, eighteen particle-antiparticle helicity labels before masses and thirty-six massive one-particle states after masses. The discrete data — three colours, quark charges $+\tfrac23$ and $-\tfrac13$, lepton charge $-1$ — are not continuous parameters. The continuous list is exactly $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, giving twelve. Any different count has included a derived scale such as $\Lambda_{\mathrm{QCD}}$, a group constant such as $N_c=3$, or a redundant coupling absorbed by a field redefinition.

The boundary of the category is equally important. Every statement must reduce to the QCD or QED parent when the other sector is switched off, and to the Standard Model when the deleted weak, scalar, neutrino, and flavour-mixing data are restored. The deletion is not a dynamical decoupling limit with a new scalar left behind: it is the restriction of the field list and symmetry group. That is why the retained fermions are vector-like, why their masses are Dirac parameters, why there is no Goldstone mode, and why the axial anomaly survives as a real quantum effect even though the mixed vector anomalies cancel.

It is useful to separate three questions that are often conflated in a field-list article: which fields exist, which symmetries act on them, and which parameters are independent. The field list is fixed by the representation content of $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; the symmetry group is fixed by the gauge principle and by the choice of representations; the parameter list is fixed by the census of gauge-invariant dimension-four operators plus the topological angle. A reader who changes one of the three must redo the others, because the three are linked by gauge invariance. For example, adding a coloured scalar would enlarge the field list and add a scalar quartic and mass, but it would also add a new contribution to the colour beta function and a new gauge-invariant operator to the census. Deleting the gluon would remove the theta angle and the colour axial anomaly along with the colour coupling.

The distinction between a parameter and a derived quantity is especially sharp here. The two couplings and nine masses are inputs that must be measured or fixed by matching; $\theta_{\mathrm{QCD}}$ is a dimensionless angle whose periodicity follows from the topology of the colour gauge group; $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not an independent entry. The group constants $N_c=3$, $C_F=4/3$, $C_A=3$, and $T_F=1/2$ are fixed by the representation and normalisation, while the electric charges are quantised discrete data of the retained fermions. A careful count therefore lists only $2+9+1=12$ continuous parameters and treats every other number as either discrete data, a convention, or a derived scale.

The Lie algebra splits as a direct sum, $\mathfrak{su}(3)\oplus\mathfrak{u}(1)$, so a gauge transformation is a pair $(U,e^{i2\pi\alpha_u Q})$ acting on a quark as $U$ on colour and $e^{i2\pi\alpha_u Q_f}$ on the flavour species. Commutativity means the two curvatures do not mix under gauge transformations and their kinetic terms cannot be generated by one another. The structure constants are those of $\mathrm{SU}(3)$ alone; there is no structure constant with one colour and one abelian index, because the abelian generator has no adjoint index to contract. The charge matrix commutes with the colour generators because it is proportional to the identity on each colour multiplet: on quarks it is $Q_f\delta_{ij}$, on leptons it is a scalar $-1$. The representation content is therefore a tensor product: the quark is $(\mathbf3,Q_f)$, the lepton is $(\mathbf1,-1)$. The gauge kinetic terms are fixed by the trace form on each factor, with independent normalisations absorbed into $g_s$ and $e$. The theta angle belongs to the colour factor because only the non-abelian factor has a nontrivial topological charge. The fermion representations are vector-like: for each left-handed field there is a right-handed partner in the same representation, so the mass bilinear is invariant and the vector gauge anomaly cancels. The axial anomaly is a separate global anomaly and is not cancelled by the vector-like assignment.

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

1. **Counting check.** The two coupling constants correspond to the two simple factors; the single charge matrix assigns each retained species its electric charge. Colour is always triplet or singlet, so the photon never carries colour. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set the photon coupling to zero: the $\mathrm{U}(1)$ factor decouples and the charge matrix becomes global labels. Set the colour coupling to zero: the $\mathrm{SU}(3)$ factor decouples and all quark colour labels become global. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The group data are used in the covariant derivative of [The Density and Action of QCD+QED](the-density-and-the-action-of-qcd-plus-qed-two-curvatures-one-dirac-term-and-the-theta-term.html) and in the field equations of [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html). The parent group comparison is in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Symmetry Group $\mathrm{SU}(3)$ of the Strong Force](../articles_physics/the-symmetry-group-su3-of-the-strong-force.html) — the colour factor.
- [The QED Piece: One Charge Matrix and the Charge Table It Fixes](../articles_physics/the-qed-piece-one-charge-matrix-and-the-charge-table-it-fixes.html) — the electromagnetic factor.
- [The QCD Piece: Eight Generators, Three Colours, One Coupling](../articles_physics/the-qcd-piece-eight-generators-three-colours-one-coupling.html) — the colour coupling and normalisation.
- [The Fields and Admissible Terms of QCD+QED](the-fields-and-admissible-terms-of-qcd-plus-qed-the-octet-the-photon-the-triplet-and-the-dimension-four-list.html) — the carriers in this group.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the anomaly treated in full.
