# __The CKM Matrix in the Yukawa-Free Standard Model: A Basis Artefact and No CP Phase__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-ckm-matrix-in-the-yukawa-free-standard-model-a-basis-artefact-and-no-cp-phase_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** The CKM matrix is absent physically in the Yukawa-free Standard Model. With $Y_{u}=Y_{d}=0$, no quark mass matrix exists, so there is no mass basis and no distinguished unitary rotation between weak and mass eigenstates. A CKM matrix can be introduced as an arbitrary change of flavour basis, but it is not physical and no CP phase exists.

**The answer.**

$$
\boxed{\;
Y_{u}=Y_{d}=0\ \Longrightarrow\ M_u=M_d=0,\qquad
V_{\mathrm{CKM}}\ \text{basis-dependent},\qquad \delta_{\mathrm{CP}}\ \text{unphysical},\qquad \theta_{\mathrm{QCD}}\ \text{removable}.\;}
$$

## Why No Physical Mixing Exists

In the Standard Model, the Yukawa matrices $Y_{u},Y_{d}$ transform under independent unitary rotations of the left doublets and right singlets. Diagonalising them defines the mass basis and leaves the CKM matrix $V=U_{uL}^\dagger U_{dL}$ in the charged current. When both matrices are zero, every left-doublet flavour basis is equivalent: a common unitary rotation

$$
Q_L\to UQ_L,\qquad d_R\to Ud_R,\qquad u_R\to Uu_R
$$

leaves the Lagrangian invariant. One may choose a basis in which the charged-current coupling is diagonal, or introduce an arbitrary $V$ by redefining fields; neither choice is observable.

## CP and Strong CP

The Jarlskog invariant

$$
J=\mathrm{Im}\det[V_{ij}V_{jk}^\dagger V_{kl}V_{li}^\dagger]\propto \mathrm{Im}\,\mathrm{Tr}[M_uM_u^\dagger,M_dM_d^\dagger]^3
$$

vanishes identically because $M_u=M_d=0$. Thus there is no physical CP phase in the quark sector. Similarly $\theta_{\mathrm{QCD}}$ multiplies a total derivative and is removed by a chiral rephasing of the massless quarks, so strong CP is absent. The weak interaction still has a CP phase in principle from the CKM parameterisation, but it is pure gauge.

## Checks

1. No quark mass matrix exists when $Y_{u}=Y_{d}=0$.
2. Any CKM matrix is a basis artefact.
3. Jarlskog invariant vanishes because $M_u=M_d=0$.
4. No physical quark CP phase; $\theta_{\mathrm{QCD}}$ removable.
5. Gauge charged current can be made flavour-diagonal by field redefinition.

## Summary

There is no physical CKM matrix because there is no quark mass basis to compare with the weak basis. The weak charged current is diagonal in an appropriate field basis, and CP violation from quark mixing vanishes.

The strong theta angle is also removable by chiral rephasing of the massless quarks.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g_s,g,g_{\mathrm Y}$ | Gauge couplings of $\mathrm{SU}(3)_c,\mathrm{SU}(2)_L,\mathrm{U}(1)_Y$ |
| $45$ | Massless Weyl components over three chiral generations with colour |
| $v,m_h$ | Vacuum value and Higgs mass; five parameters with the three gauge couplings |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** The CKM matrix is absent physically when $Y_{u}=Y_{d}=0$: there is no quark mass matrix, hence no mass basis and no distinguished unitary rotation between weak and mass eigenstates; any CKM matrix is an arbitrary flavour-basis choice and there is no physical CP phase. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
Y_{u}=Y_{d}=0\ \Longrightarrow\ M_u=M_d=0,\qquad
V_{\mathrm{CKM}}\ \text{basis-dependent},\qquad \delta_{\mathrm{CP}}\ \text{unphysical},\qquad \theta_{\mathrm{QCD}}\ \text{removable}.\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ with the sign convention declared in the parent Standard Model articles, so every covariant derivative and field strength in this category has the same sign as in the electroweak and QCD+QED siblings. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. With $Y_{u}=Y_{d}=0$ the up and down quark mass matrices vanish, $M_u=M_d=0$; there is no mass eigenbasis to define weak mixing.
2. An arbitrary unitary rotation of the six massless quark flavours can be inserted in the weak charged current; the CKM matrix is the change-of-basis matrix, not a physical parameter.
3. Because the left- and right-handed quark fields are massless, a chiral rephasing removes $\theta_{\mathrm{QCD}}$; the theta term is a total derivative.
4. All flavour-changing and CP-violating effects in the massless-quark sector depend on basis choices and cancel in physical amplitudes.
5. The only physical CP violation in the gauge sector at this level would require a complex invariant built from the Yukawa matrices or a physical theta angle, neither of which is present.
6. In contrast, the parent Standard Model becomes physical CKM and a physical CP phase only after both up and down Yukawa matrices are nonzero and non-degenerate.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as $\Lambda_{\mathrm{QCD}}$, the vacuum value $v$ where appropriate, and group constants such as $N_c=3$ and $C_F=4/3$ excluded from the count. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the CKM matrix and CP phase in the Yukawa-free Standard Model, the field content is fixed once and for all by the Standard Model list: twelve gauge bosons (eight gluons $G_{A}$, $W_{1},W_{2},W_{3}$ and $B$), three chiral generations of Weyl fermions with colour multiplicity where applicable, giving $45$ massless Weyl components, and one complex scalar doublet $H$. The Yukawa matrices are zero, $Y_{u}=Y_{d}=Y_{e}=0$, so no fermion mass term and no $h\bar ff$ vertex is present. The electroweak breaking still gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$; the photon and the gluons stay massless. The quark sector contributes no mixing parameters: the three quark mixing angles and the CP phase are absent because the Yukawa matrices vanish, and the theta angle is removable by chiral rephasing.

The table below records the census that is used throughout the category.

| item | count | comment |
|---|---:|---|
| gauge bosons | $12$ | $8$ gluons, $W_{1},W_{2},W_{3}$, $B$ |
| Weyl fermion components | $45$ | three chiral generations; colour multiplicity included |
| scalar doublets | $1$ | four real components; three Goldstones eaten |
| physical parameters | $5$ | $g_s,g,g_{\mathrm Y},v,m_h$ |
| Yukawa matrices | $0$ | $Y_{u}=Y_{d}=Y_{e}=0$; no fermion masses |
| theta angle | removed | chiral rephasing of massless quarks |

The load-bearing facts specific to this article are:

- With $Y_{u}=Y_{d}=0$, $M_u=M_d=0$ and no mass basis exists; $V_{\mathrm{CKM}}$ is basis-dependent.
- Any unitary matrix can be removed by a redefinition of the six massless quark fields; there is no flavour-invariant content in $V_{\mathrm{CKM}}$.
- The theta angle is removable by a chiral rephasing because the six quarks are massless; no physical strong CP phase exists.
- No tree-level flavour-changing neutral current and no CP asymmetry from quark mixing appears in this category.
- Restoring the up and down Yukawa matrices makes $V_{\mathrm{CKM}}=U_{uL}^\dagger U_{dL}$ physical, with three angles and one CP phase when the masses are non-degenerate.

Two counting checks eliminate the usual ambiguities. First, the continuous parameters are $g_s$, $g$, $g_{\mathrm Y}$, $v$ and $m_h$: the three gauge couplings, the electroweak scale and the Higgs mass. The vector masses $M_W$ and $M_Z$ are derived from $g,g_{\mathrm Y},v$ and are not independent; the QCD scale $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not independent; the group constants $N_c=3$, $C_F=4/3$ and $C_A=3$ are discrete data of the representation. Second, with massless quarks the angle $\theta_{\mathrm{QCD}}$ multiplies a total derivative and is removed by an axial rephasing, and the CKM matrix is a basis artefact because there is no quark mass basis to compare with the weak basis. Hence there is no physical CP phase in the quark sector and no physical theta angle. Neither an axion nor a right-handed neutrino is added; adding either would enlarge the field list and change the parameter count.

### Consistency Audit

The following audit is the shortest complete check that this article is consistent with the parent Standard Model and with the neighbouring categories.

| check | what is verified | result |
|---|---|---|
| field content | gauge bosons, Weyl components, scalar doublet | $12$ gauge bosons, $45$ massless Weyl components, one doublet |
| Yukawa sector | all Yukawa matrices set to zero | $Y_{u}=Y_{d}=Y_{e}=0$; no fermion mass and no $h\bar ff$ vertex |
| parameter count | independent continuous parameters | five: $g_s,g,g_{\mathrm Y},v,m_h$ |
| quantum consistency | anomalies and Ward identities | anomalies cancel generation by generation; BRST/Slavnov–Taylor identities hold |
| limits | deformations to parents and neighbours | reduces to Standard Model, Electroweak, Bosonic Electroweak, QCD+QED or free layer as stated |
| CKM matrix | quark mixing with massless quarks | basis-dependent and unphysical; $M_u=M_d=0$ |
| CP and theta | CP phase and strong CP angle | no physical CP phase in the quark sector; $\theta_{\mathrm{QCD}}$ removable |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a deletion of fermions that would turn the category into Bosonic Electroweak. The Yukawa row catches a spurious mass term or $h\bar ff$ coupling. The parameter row catches a derived scale counted as independent or a removable angle retained as physical. The quantum row catches an anomaly obstruction: because the chiral fermion content is unchanged from the Standard Model, the local anomaly sums vanish generation by generation, and the number of $\mathrm{SU}(2)_L$ doublets is twelve (colour included), so the Witten global anomaly is absent. The limits row catches a mismatch with the siblings: the category is a parameter specialisation, not a field deletion, and it must reduce to QCD+QED when the weak sector is decoupled and to the free layer when all couplings are deleted. None of the rows requires an assumption beyond the definition $Y_{u}=Y_{d}=Y_{e}=0$ and the standard field content.

### Limits and Degenerations

- Restoring $Y_{u}$ and $Y_{d}$ gives quark masses and a physical CKM matrix with a CP phase if the two Yukawa matrices are not aligned.
- Restoring only one Yukawa matrix leaves a degenerate massless sector; flavour mixing remains unphysical until both sectors are massive.
- Decoupling the weak sector leaves massless QCD+QED, where flavour rotations of the massless quarks are exact symmetries.

Each limit is a directed boundary of the category rather than an independent model. Turning a Yukawa matrix on deforms the category continuously back to the Standard Model: the fermion mass $m_f=y_fv/\sqrt2$ becomes nonzero, the $h\bar ff$ vertex turns on, the CKM matrix becomes physical once both quark Yukawa matrices are nonzero, the theta angle becomes physical once all quark masses are nonzero, and the top-Yukawa contributions $-6y_t^4+12\lambda y_t^2$ reappear in the Higgs quartic beta function. Deleting the weak sector instead gives massless QCD+QED; deleting colour gauge dynamics gives the Yukawa-free Electroweak Model; deleting all fermions gives Bosonic Electroweak; deleting every coupling gives the Free Layer. These operations are not all of the same type: the Yukawa deformation is a continuous parameter path, while the others are field or interaction deletions. Keeping that distinction sharp avoids the error of describing the category as a bosonic theory or as a free theory.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [The Chiral Limit of QCD in the Yukawa-Free Standard Model: Exact Chiral Symmetry and Massless Goldstones](the-chiral-limit-of-qcd-in-the-yukawa-free-standard-model-exact-chiral-symmetry-and-massless-goldstones.html)
- [What the Coefficient Is For in the Yukawa-Free Standard Model: Running Couplings, the Higgs Potential and the Removable Theta Angle](what-the-coefficient-is-for-in-the-yukawa-free-standard-model-running-couplings-the-higgs-potential-and-the-removable-theta-angle.html)
- [Deformations of the Yukawa-Free Standard Model: Restoring Yukawa Couplings, Right-Handed Neutrinos and Flavour Thresholds](deformations-of-the-yukawa-free-standard-model-restoring-yukawa-couplings-right-handed-neutrinos-and-flavour-thresholds.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are always traceable to two rules: fermions remain massless and chiral (unlike Bosonic Electroweak, which deletes them), and all gauge interactions remain (unlike the Free Layer, which deletes them). Every statement about pure gauge dynamics with massless quarks therefore matches QCD+QED, and every statement about vector and Higgs masses matches the Electroweak Model and Bosonic Electroweak once the fermion-loop contributions to gauge beta functions are retained.

### Worked Checks

1. Verify that $M_u=M_d=0$ implies no mass basis and therefore no invariant definition of $V_{\mathrm{CKM}}$.
2. Verify basis independence: a unitary rotation $U$ changes $V_{\mathrm{CKM}}\to U_u^\dagger V_{\mathrm{CKM}}U_d$ and leaves all physical amplitudes unchanged.
3. Verify theta removal: an axial rotation of the massless quark fields shifts $\theta_{\mathrm{QCD}}$ by an arbitrary amount.
4. Verify that no CP-violating flavour invariant can be built from $Y_{u}=Y_{d}=0$ and zero theta angle.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$; the field strengths are $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$; the scalar potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. The fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with the colour index contracted on quarks and no mass term. Any sign discrepancy in a draft can be traced to one of three places: an overall sign in the covariant derivative, the sign of the structure-constant term in the field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the electroweak siblings.

### What Would Change the Answer

The answer would change if any of the defining specialisations were relaxed. Restoring $Y_{u},Y_{d},Y_{e}$ gives fermion masses, flavour mixing, a physical CP phase and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino and a neutrino Yukawa matrix enlarges the field list and introduces a PMNS matrix; adding a Majorana mass would go beyond the Dirac Standard Model and introduce lepton-number violation. Adding an axion would make $\theta_{\mathrm{QCD}}$ a dynamical field and introduce a new light pseudoscalar. Changing the scalar sector to a composite Higgs or adding extra generations, leptoquarks or dark sectors would add fields and parameters. Changing the gauge group to a different global form or adding a discrete theta term would change the classification of the topological sector. None of these deformations is part of the category as defined; each is a different effective theory or a different model, and the category boundary is exactly the five-parameter specialisation with the field content of the Standard Model and all Yukawa matrices zero.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{Tr}(T_{A}T_{B})=\frac12\delta_{AB}$ in the fundamental of $\mathrm{SU}(3)_c$, $\mathrm{Tr}(\tau_{a}\tau_{b})=2\delta_{ab}$ for the Pauli matrices with $T_{a}=\tau_{a}/2$, and the hypercharge normalisation $Y_H=1/2$ for the Higgs doublet; these fix the normalisations of the curvature squares and of the gauge vertices. Third, the counting of degrees of freedom: massless vectors have two polarisations, massive vectors have three, a real scalar has one, and each Weyl component carries one helicity state; the $45$ Weyl components therefore give $90$ helicity states when particle and antiparticle are counted, and the massless-fermion thermal weights carry the Fermi factor $7/8$ relative to bosons. The theta angle, where mentioned for comparison with the massive-quark parent, is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$ with $\tilde G_{A,\imath\jmath}=\frac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{A,\rho\sigma}$; in this category the angle is removed by chiral rephasing because the quarks are massless. These conventions agree with the Standard Model, Electroweak Model, Bosonic Electroweak and QCD+QED articles; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Ckm matrix: quark mixing with massless quarks — basis-dependent and unphysical; $M_u=M_d=0$. Cp and theta: CP phase and strong CP angle — no physical CP phase in the quark sector; $\theta_{\mathrm{QCD}}$ removable. Restoring $Y_{u},Y_{d},Y_{e}$ deforms the category continuously to the Standard Model parent, with $m_f=y_fv/\sqrt2$, physical CKM mixing once the quark masses are non-degenerate, and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. Deleting fields or interactions gives the Bosonic Electroweak, massless QCD+QED, Yukawa-free Electroweak and Free Layer boundaries described above, with the parameter count changed according to the deleted content. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so gauge beta functions keep the fermion-loop contributions $b_3=-7$, $b_2=-19/6$ and $b_Y=41/6$ whenever the corresponding gauge group and matter are retained. The covariant derivative and field strengths are the same as in the parent and siblings: $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$, $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$.

## Further Reading

- [The Chiral Limit of QCD in the Yukawa-Free Standard Model: Exact Chiral Symmetry and Massless Goldstones](the-chiral-limit-of-qcd-in-the-yukawa-free-standard-model-exact-chiral-symmetry-and-massless-goldstones.html). Sibling article in the same category.
- [What the Coefficient Is For in the Yukawa-Free Standard Model: Running Couplings, the Higgs Potential and the Removable Theta Angle](what-the-coefficient-is-for-in-the-yukawa-free-standard-model-running-couplings-the-higgs-potential-and-the-removable-theta-angle.html). Sibling article in the same category.
- [Deformations of the Yukawa-Free Standard Model: Restoring Yukawa Couplings, Right-Handed Neutrinos and Flavour Thresholds](deformations-of-the-yukawa-free-standard-model-restoring-yukawa-couplings-right-handed-neutrinos-and-flavour-thresholds.html). Sibling article in the same category.
