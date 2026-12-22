# __The Chiral Limit of QCD in the Yukawa-Free Standard Model: Exact Chiral Symmetry and Massless Goldstones__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-chiral-limit-of-qcd-in-the-yukawa-free-standard-model-exact-chiral-symmetry-and-massless-goldstones_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** In the quark sector with $Y_{u}=Y_{d}=0$, the QCD Lagrangian has exact chiral symmetry $\mathrm{SU}(N_f)_L\times\mathrm{SU}(N_f)_R\times\mathrm{U}(1)_V\times\mathrm{U}(1)_A$ at the classical level, with $N_f=6$ massless flavours (and the axial anomaly leaves $\mathrm{SU}(N_f)_A$ and $\mathrm{U}(1)_V$ as the quantum flavour group). Spontaneous breaking $\mathrm{SU}(N_f)_A\to\mathrm{SU}(N_f)_V$ gives $N_f^2-1=35$ massless Goldstone bosons. The $\eta'$ is not a Goldstone because of the axial anomaly.

**The answer.**

$$
\boxed{\;
\mathcal L_q=\sum_{f=1}^6\bar q_f \mathbf D q_f,\qquad
Y_{u}=Y_{d}=0,\qquad
\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R\to\mathrm{SU}(6)_V,\qquad N_{GB}=6^2-1=35.\;}
$$

## Chiral Symmetry

With no quark mass matrix, left and right quark multiplets rotate independently. The vector subgroup is quark number and flavour; the axial transformations are also symmetries of the classical kinetic term. The $\mathrm{U}(1)_A$ current has an anomaly with gluons, so $\theta_{\mathrm{QCD}}$ is a total derivative and is removed by a chiral rephasing; the anomalous $\eta'$ stays massive in the interacting theory. The non-abelian axial group is broken spontaneously by the quark condensate $\langle\bar q_Lq_R\rangle\neq0$, the order parameter of chiral symmetry breaking.

## Goldstone Spectrum and Low-Energy Limit

Goldstone's theorem gives $N_f^2-1$ massless pseudoscalars. In the chiral Lagrangian

$$
\mathcal L_{\chi}=\frac{f_\pi^2}{4}\mathrm{Tr}(\partial_{\imath} U^\dagger\partial_{\imath} U)+\cdots,
\qquad U=e^{2i\boldsymbol{\pi}/f_\pi},
$$

the Goldstones are massless because no mass term breaks the axial symmetry. If small quark masses are added, $m_\pi^2\propto(m_u+m_d)$; in this category they are exactly zero. No axion is introduced; the strong CP phase is removed by rephasing.

## Checks

1. Massless-quark QCD has exact classical chiral symmetry.
2. Quantum anomaly leaves $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R\times\mathrm{U}(1)_V$ (local); axial $\mathrm{U}(1)_A$ anomalous.
3. Condensate breaks $\mathrm{SU}(6)_A\to\mathrm{SU}(6)_V$: $35$ massless Goldstones.
4. $\eta'$ not a Goldstone; no axion.
5. Quark masses exactly zero; no explicit chiral breaking.

## Summary

In the Yukawa-free limit the quark sector has exact chiral symmetry. Spontaneous breaking gives $35$ massless Goldstones for six flavours, while the axial anomaly makes the $\eta'$ non-Goldstone.

There is no axion and no quark mass term; the low-energy dynamics is the massless chiral Lagrangian with $N_f=6$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g_s,g,g_{\mathrm Y}$ | Gauge couplings of $\mathrm{SU}(3)_c,\mathrm{SU}(2)_L,\mathrm{U}(1)_Y$ |
| $45$ | Massless Weyl components over three chiral generations with colour |
| $v,m_h$ | Vacuum value and Higgs mass; five parameters with the three gauge couplings |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** With $Y_{u}=Y_{d}=0$ the six-flavour QCD Lagrangian has exact chiral symmetry $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R$ at the classical level; spontaneous breaking to $\mathrm{SU}(6)_V$ gives $35$ massless Goldstone bosons, while the axial singlet is anomalous. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
\mathcal L_q=\sum_{f=1}^6\bar q_f \mathbf D q_f,\qquad
Y_{u}=Y_{d}=0,\qquad
\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R\to\mathrm{SU}(6)_V,\qquad N_{GB}=6^2-1=35.\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ with the sign convention declared in the parent Standard Model articles, so every covariant derivative and field strength in this category has the same sign as in the electroweak and QCD+QED siblings. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. The massless quark Lagrangian $\sum_{f=1}^6\bar q_f i\mathbf D q_f$ is invariant under independent $\mathrm{SU}(6)_L$ and $\mathrm{SU}(6)_R$ rotations, with the axial singlet broken by the anomaly.
2. At low energies colour confines and the chiral symmetry breaks spontaneously to the diagonal vector subgroup $\mathrm{SU}(6)_V$.
3. Goldstone theorem gives $6^2-1=35$ massless pseudoscalar Goldstones, one per broken generator of the coset $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R/\mathrm{SU}(6)_V$.
4. Explicit breaking terms are absent because all six quark masses vanish; therefore the Goldstone masses vanish in the strict chiral limit.
5. Write the leading chiral Lagrangian $\frac{f_\pi^2}{4}\mathrm{Tr}(\partial_{\imath} U^\dagger\partial_{\imath} U)$ with $U=\exp(i\lambda_{a}\pi_{a}/f_\pi)$ and the WZW term encoding the anomaly.
6. The theta angle is removed by a chiral rephasing because the quarks are massless; the strong CP phase is absent.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as $\Lambda_{\mathrm{QCD}}$, the vacuum value $v$ where appropriate, and group constants such as $N_c=3$ and $C_F=4/3$ excluded from the count. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the chiral limit of QCD in the Yukawa-free Standard Model, the field content is fixed once and for all by the Standard Model list: twelve gauge bosons (eight gluons $G_{A}$, $W_{1},W_{2},W_{3}$ and $B$), three chiral generations of Weyl fermions with colour multiplicity where applicable, giving $45$ massless Weyl components, and one complex scalar doublet $H$. The Yukawa matrices are zero, $Y_{u}=Y_{d}=Y_{e}=0$, so no fermion mass term and no $h\bar ff$ vertex is present. The electroweak breaking still gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$; the photon and the gluons stay massless. The chiral limit removes the six quark masses, so the Goldstone bosons are massless; the QCD scale $\Lambda_{\mathrm{QCD}}$ remains generated by $g_s$ and is not an independent parameter.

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

- In the massless-quark limit the QCD Lagrangian has exact chiral symmetry; the singlet axial current is anomalous, so the would-be $\eta_{\mathrm{s}}$ is not a Goldstone boson.
- Spontaneous breaking gives $N_{GB}=N_f^2-1=36-1=35$ massless Goldstones for $N_f=6$.
- The chiral effective Lagrangian is $\mathcal L_{\mathrm{eff}}=\frac{f_\pi^2}{4}\mathrm{Tr}(\partial_{\imath} U^\dagger\partial_{\imath} U)+\cdots$, with $U$ taking values in the coset $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R/\mathrm{SU}(6)_V$.
- The WZW term reproduces the anomaly and the $\pi_{0}\to\gamma\gamma$ amplitude in the massless-quark limit.
- The theta angle is removed by a chiral rephasing of the massless quark fields, so no strong CP phase appears.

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
| chiral symmetry | massless quark Lagrangian | exact chiral symmetry $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R$; only the axial singlet anomaly remains |
| Goldstone spectrum | spontaneous breaking and Goldstone mass | $35$ massless Goldstones; masses zero in the strict chiral limit |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a deletion of fermions that would turn the category into Bosonic Electroweak. The Yukawa row catches a spurious mass term or $h\bar ff$ coupling. The parameter row catches a derived scale counted as independent or a removable angle retained as physical. The quantum row catches an anomaly obstruction: because the chiral fermion content is unchanged from the Standard Model, the local anomaly sums vanish generation by generation, and the number of $\mathrm{SU}(2)_L$ doublets is twelve (colour included), so the Witten global anomaly is absent. The limits row catches a mismatch with the siblings: the category is a parameter specialisation, not a field deletion, and it must reduce to QCD+QED when the weak sector is decoupled and to the free layer when all couplings are deleted. None of the rows requires an assumption beyond the definition $Y_{u}=Y_{d}=Y_{e}=0$ and the standard field content.

### Limits and Degenerations

- Restoring the quark Yukawa couplings gives quark masses, explicit chiral breaking and nonzero Goldstone masses through the Gell-Mann–Oakes–Renner relation.
- Taking $g_s\to0$ removes confinement and spontaneous chiral breaking; the Goldstones become free massless scalars.
- Decoupling the weak sector gives massless QCD+QED with the same exact chiral limit and massless Goldstones.

Each limit is a directed boundary of the category rather than an independent model. Turning a Yukawa matrix on deforms the category continuously back to the Standard Model: the fermion mass $m_f=y_fv/\sqrt2$ becomes nonzero, the $h\bar ff$ vertex turns on, the CKM matrix becomes physical once both quark Yukawa matrices are nonzero, the theta angle becomes physical once all quark masses are nonzero, and the top-Yukawa contributions $-6y_t^4+12\lambda y_t^2$ reappear in the Higgs quartic beta function. Deleting the weak sector instead gives massless QCD+QED; deleting colour gauge dynamics gives the Yukawa-free Electroweak Model; deleting all fermions gives Bosonic Electroweak; deleting every coupling gives the Free Layer. These operations are not all of the same type: the Yukawa deformation is a continuous parameter path, while the others are field or interaction deletions. Keeping that distinction sharp avoids the error of describing the category as a bosonic theory or as a free theory.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [The Chiral Content of the Yukawa-Free Standard Model: Three Generations Without Mass Terms](the-chiral-content-of-the-yukawa-free-standard-model-three-generations-without-mass-terms.html)
- [The CKM Matrix in the Yukawa-Free Standard Model: A Basis Artefact and No CP Phase](the-ckm-matrix-in-the-yukawa-free-standard-model-a-basis-artefact-and-no-cp-phase.html)
- [The Low-Energy Limit of the Yukawa-Free Standard Model: QCD+QED with Massless Quarks and the Chiral Lagrangian](the-low-energy-limit-of-the-yukawa-free-standard-model-qcd-qed-with-massless-quarks-and-the-chiral-lagrangian.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are always traceable to two rules: fermions remain massless and chiral (unlike Bosonic Electroweak, which deletes them), and all gauge interactions remain (unlike the Free Layer, which deletes them). Every statement about pure gauge dynamics with massless quarks therefore matches QCD+QED, and every statement about vector and Higgs masses matches the Electroweak Model and Bosonic Electroweak once the fermion-loop contributions to gauge beta functions are retained.

### Worked Checks

1. Verify the breaking pattern: $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R\to\mathrm{SU}(6)_V$ gives $36-1=35$ broken generators and $35$ Goldstones.
2. Verify the absence of explicit breaking: all quark masses vanish because $Y_{u}=Y_{d}=Y_{e}=0$.
3. Verify the anomaly: the singlet axial current is anomalous and does not produce an extra Goldstone boson.
4. Verify the theta removal: axial rephasing of the massless quark fields removes $\theta_{\mathrm{QCD}}$ without changing any physical mass.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$; the field strengths are $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$; the scalar potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. The fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with the colour index contracted on quarks and no mass term. Any sign discrepancy in a draft can be traced to one of three places: an overall sign in the covariant derivative, the sign of the structure-constant term in the field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the electroweak siblings.

### What Would Change the Answer

The answer would change if any of the defining specialisations were relaxed. Restoring $Y_{u},Y_{d},Y_{e}$ gives fermion masses, flavour mixing, a physical CP phase and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino and a neutrino Yukawa matrix enlarges the field list and introduces a PMNS matrix; adding a Majorana mass would go beyond the Dirac Standard Model and introduce lepton-number violation. Adding an axion would make $\theta_{\mathrm{QCD}}$ a dynamical field and introduce a new light pseudoscalar. Changing the scalar sector to a composite Higgs or adding extra generations, leptoquarks or dark sectors would add fields and parameters. Changing the gauge group to a different global form or adding a discrete theta term would change the classification of the topological sector. None of these deformations is part of the category as defined; each is a different effective theory or a different model, and the category boundary is exactly the five-parameter specialisation with the field content of the Standard Model and all Yukawa matrices zero.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{Tr}(T_{A}T_{B})=\frac12\delta_{AB}$ in the fundamental of $\mathrm{SU}(3)_c$, $\mathrm{Tr}(\tau_{a}\tau_{b})=2\delta_{ab}$ for the Pauli matrices with $T_{a}=\tau_{a}/2$, and the hypercharge normalisation $Y_H=1/2$ for the Higgs doublet; these fix the normalisations of the curvature squares and of the gauge vertices. Third, the counting of degrees of freedom: massless vectors have two polarisations, massive vectors have three, a real scalar has one, and each Weyl component carries one helicity state; the $45$ Weyl components therefore give $90$ helicity states when particle and antiparticle are counted, and the massless-fermion thermal weights carry the Fermi factor $7/8$ relative to bosons. The theta angle, where mentioned for comparison with the massive-quark parent, is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$ with $\tilde G_{A,\imath\jmath}=\frac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{A,\rho\sigma}$; in this category the angle is removed by chiral rephasing because the quarks are massless. These conventions agree with the Standard Model, Electroweak Model, Bosonic Electroweak and QCD+QED articles; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Chiral symmetry: massless quark Lagrangian — exact chiral symmetry $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R$; only the axial singlet anomaly remains. Goldstone spectrum: spontaneous breaking and Goldstone mass — $35$ massless Goldstones; masses zero in the strict chiral limit. Restoring $Y_{u},Y_{d},Y_{e}$ deforms the category continuously to the Standard Model parent, with $m_f=y_fv/\sqrt2$, physical CKM mixing once the quark masses are non-degenerate, and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. Deleting fields or interactions gives the Bosonic Electroweak, massless QCD+QED, Yukawa-free Electroweak and Free Layer boundaries described above, with the parameter count changed according to the deleted content. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so gauge beta functions keep the fermion-loop contributions $b_3=-7$, $b_2=-19/6$ and $b_Y=41/6$ whenever the corresponding gauge group and matter are retained. The covariant derivative and field strengths are the same as in the parent and siblings: $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$, $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$.

## Further Reading

- [The Chiral Content of the Yukawa-Free Standard Model: Three Generations Without Mass Terms](the-chiral-content-of-the-yukawa-free-standard-model-three-generations-without-mass-terms.html). Sibling article in the same category.
- [The CKM Matrix in the Yukawa-Free Standard Model: A Basis Artefact and No CP Phase](the-ckm-matrix-in-the-yukawa-free-standard-model-a-basis-artefact-and-no-cp-phase.html). Sibling article in the same category.
- [The Low-Energy Limit of the Yukawa-Free Standard Model: QCD+QED with Massless Quarks and the Chiral Lagrangian](the-low-energy-limit-of-the-yukawa-free-standard-model-qcd-qed-with-massless-quarks-and-the-chiral-lagrangian.html). Sibling article in the same category.
