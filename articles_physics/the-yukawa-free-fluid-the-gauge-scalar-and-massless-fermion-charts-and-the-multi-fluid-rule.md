# __The Yukawa-Free Fluid: The Gauge, Scalar and Massless-Fermion Charts and the Multi-Fluid Rule__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-yukawa-free-fluid-the-gauge-scalar-and-massless-fermion-charts-and-the-multi-fluid-rule_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** The Yukawa-free Standard Model admits a multi-fluid description with a gauge chart, a scalar chart and massless-fermion charts. The charts are bookkeeping decompositions of the total stress tensor and currents; they interact through gauge and scalar couplings. The multi-fluid rule is that each chart has its own velocity and equation of state, but the total energy–momentum is conserved and exchange terms are fixed by the interactions. No fermion mass rest frame exists, so the fermion chart is always radiation-like.

**The answer.**

$$
\boxed{\;
T_{\mathrm{tot},\imath\jmath}=\sum_I T_{I,\imath\jmath},\quad
\nabla_{\imath} T_{I,\imath\jmath}=Q_{I,\jmath},\quad
\sum_IQ_{I,\jmath}=0,\quad
p_f=\frac13\rho_f\ \text{for massless fermions}.\;}
$$

## The Charts

**Gauge chart.** The gauge fields carry stress $T_{\imath\jmath,V}$ with equation of state $p_V=\tfrac13\rho_V$ in the high-temperature or free-wave limit; the gluon and electroweak components have their own colour/weak indices. Their conserved currents are the colour, electromagnetic and weak currents, with exchange between quarks and gauge fields.

**Scalar chart.** The doublet has kinetic and potential stress. Around the broken vacuum the radial Higgs mode has $p_h$ determined by its potential, while the three Goldstone directions are absorbed into the longitudinal vector modes; in the symmetric phase the scalar is a radiation-like complex doublet with $p=\rho/3$ for the kinetic-dominated UV part. The scalar couples to vectors through $(D_{\imath} H)^\dagger(D_{\imath} H)$ and to itself through $\lambda$.

**Massless-fermion charts.** Each of the $45$ Weyl components has a stress tensor with $T_{\imath,\imath}=0$ on shell because $m_f=0$. In kinetic or thermal equilibrium each chiral species has $p=\rho/3$ and no rest-frame energy density. The quarks carry colour exchange with gluons and electric/weak charges; leptons carry electroweak charges. There is no Yukawa exchange, so no scalar–fermion energy exchange term exists. The flavour basis is arbitrary and no flavour-dependent equation of state appears.

## Multi-Fluid Rule

The charts exchange energy–momentum through the gauge and scalar interactions:

$$
Q_{V,\jmath}=-Q_{H,\jmath}-Q_{f,\jmath},\qquad
Q_{f,\jmath}\ \text{from gauge currents only},\qquad
Q_{H,\jmath}\ \text{from gauge and scalar self-couplings}.
$$

The total $T_{\imath\jmath}$ is conserved by the field equations. The decomposition is not unique; it is a chart choice, not a new symmetry. Because fermions are massless, a fermion chart cannot be put in a rest frame; its velocity is light-like or, in a thermal bath, defined by the bath frame. The absence of Yukawa couplings means the scalar chart and fermion charts exchange only through gauge bosons, not through a direct Higgs–fermion collision term.

## Checks

1. Total stress is sum of gauge, scalar and massless-fermion charts.
2. Each chart obeys exchanges summing to zero.
3. Fermion chart has $p=\rho/3$ and no rest frame.
4. No scalar–fermion Yukawa exchange; exchange proceeds through gauge fields.
5. No flavour-dependent chart equation of state.

## Summary

The fluid description has gauge, scalar and massless-fermion charts. Each has its own velocity and equation of state; the massless-fermion charts are radiation-like and have no rest frame. Interactions exchange energy–momentum through gauge and scalar couplings, never through a Yukawa vertex.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g_s,g,g_{\mathrm Y}$ | Gauge couplings of $\mathrm{SU}(3)_c,\mathrm{SU}(2)_L,\mathrm{U}(1)_Y$ |
| $45$ | Massless Weyl components over three chiral generations with colour |
| $v,m_h$ | Vacuum value and Higgs mass; five parameters with the three gauge couplings |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** The Yukawa-free Standard Model admits a multi-fluid description with a gauge chart, a scalar chart and massless-fermion charts; the charts are bookkeeping decompositions of the total stress tensor and currents, interacting through gauge and scalar couplings, and massless fermions obey $p_f=\rho_f/3$. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
T_{\mathrm{tot},\imath\jmath}=\sum_I T_{I,\imath\jmath},\quad
\nabla_{\imath} T_{I,\imath\jmath}=Q_{I,\jmath},\quad
\sum_IQ_{I,\jmath}=0,\quad
p_f=\frac13\rho_f\ \text{for massless fermions}.\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ with the sign convention declared in the parent Standard Model articles, so every covariant derivative and field strength in this category has the same sign as in the electroweak and QCD+QED siblings. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. Decompose the total stress-energy tensor into gauge, scalar and fermion pieces and write the conservation equations $\nabla_{\imath} T_{I,\imath\jmath}=Q_{I,\jmath}$ with total exchange sum $\sum_IQ_{I,\jmath}=0$.
2. Write the gauge-chart stress tensor from the field strengths and the gauge-invariant field equations; the gauge fields exchange energy-momentum with the fermion and scalar currents.
3. Write the scalar chart from the Higgs kinetic term and potential; the scalar exchanges energy-momentum with the gauge fields through the covariant kinetic term and with fermions through no Yukawa coupling (zero exchange).
4. Write the fermion charts for the $45$ massless Weyl components; each is a chiral fluid with equation of state $p_f=\rho_f/3$ and gauge charges, and the gauge exchange is the Lorentz force from the gauge fields.
5. Check total conservation: $\sum_IQ_{I,\jmath}=0$ follows from the Bianchi identities and the gauge field equations.
6. Check the massless limit: the fermion energy density scales as $T^4$ and the sound speed is $c_s^2=1/3$; no rest mass or Yukawa exchange appears.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as $\Lambda_{\mathrm{QCD}}$, the vacuum value $v$ where appropriate, and group constants such as $N_c=3$ and $C_F=4/3$ excluded from the count. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the multi-fluid description of the Yukawa-free Standard Model, the field content is fixed once and for all by the Standard Model list: twelve gauge bosons (eight gluons $G_{A}$, $W_{1},W_{2},W_{3}$ and $B$), three chiral generations of Weyl fermions with colour multiplicity where applicable, giving $45$ massless Weyl components, and one complex scalar doublet $H$. The Yukawa matrices are zero, $Y_{u}=Y_{d}=Y_{e}=0$, so no fermion mass term and no $h\bar ff$ vertex is present. The electroweak breaking still gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$; the photon and the gluons stay massless. The fluid equations depend on $g_s,g,g_{\mathrm Y},v,m_h$ and the equation of state $p_f=\rho_f/3$ for massless chiral fermions; no fermion mass or Yukawa force enters.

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

- The total stress-energy tensor decomposes as $T_{\mathrm{tot},\imath\jmath}=\sum_IT_{I,\imath\jmath}$ with exchange terms $\nabla_{\imath} T_{I,\imath\jmath}=Q_{I,\jmath}$ and $\sum_IQ_{I,\jmath}=0$.
- The massless fermion charts obey $p_f=\rho_f/3$; their stress tensor is traceless and their sound speed is $1/\sqrt3$.
- The gauge chart exchanges energy-momentum with the fermion and scalar charts through the gauge currents and the covariant scalar kinetic term.
- The scalar chart has an exchange source from the gauge field but no scalar–fermion exchange because the Yukawa coupling vanishes.
- All charts are gauge-invariant bookkeeping splits; the split depends on the chosen improvement terms and is not a physical decomposition of the microscopic fields.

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
| multi-fluid split | gauge, scalar and fermion charts | $T_{\mathrm{tot}}=\sum_IT_I$ with $\sum_IQ_I=0$; massless fermions $p_f=\rho_f/3$ |
| exchange terms | gauge and Yukawa sources | gauge exchange present; scalar–fermion exchange zero because Yukawa vanishes |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a deletion of fermions that would turn the category into Bosonic Electroweak. The Yukawa row catches a spurious mass term or $h\bar ff$ coupling. The parameter row catches a derived scale counted as independent or a removable angle retained as physical. The quantum row catches an anomaly obstruction: because the chiral fermion content is unchanged from the Standard Model, the local anomaly sums vanish generation by generation, and the number of $\mathrm{SU}(2)_L$ doublets is twelve (colour included), so the Witten global anomaly is absent. The limits row catches a mismatch with the siblings: the category is a parameter specialisation, not a field deletion, and it must reduce to QCD+QED when the weak sector is decoupled and to the free layer when all couplings are deleted. None of the rows requires an assumption beyond the definition $Y_{u}=Y_{d}=Y_{e}=0$ and the standard field content.

### Limits and Degenerations

- Restoring the Yukawa matrices adds scalar–fermion exchange terms and massive fermion equations of state.
- Deleting the weak and scalar sectors leaves the QCD+QED multi-fluid with gluon, photon and massless quark and lepton charts.
- In the free limit there are no exchange terms; each chart is separately conserved.

Each limit is a directed boundary of the category rather than an independent model. Turning a Yukawa matrix on deforms the category continuously back to the Standard Model: the fermion mass $m_f=y_fv/\sqrt2$ becomes nonzero, the $h\bar ff$ vertex turns on, the CKM matrix becomes physical once both quark Yukawa matrices are nonzero, the theta angle becomes physical once all quark masses are nonzero, and the top-Yukawa contributions $-6y_t^4+12\lambda y_t^2$ reappear in the Higgs quartic beta function. Deleting the weak sector instead gives massless QCD+QED; deleting colour gauge dynamics gives the Yukawa-free Electroweak Model; deleting all fermions gives Bosonic Electroweak; deleting every coupling gives the Free Layer. These operations are not all of the same type: the Yukawa deformation is a continuous parameter path, while the others are field or interaction deletions. Keeping that distinction sharp avoids the error of describing the category as a bosonic theory or as a free theory.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [The Force on a Trajectory in the Yukawa-Free Standard Model: Charged and Neutral Currents Without Flavour Mixing](the-force-on-a-trajectory-in-the-yukawa-free-standard-model-charged-and-neutral-currents-without-flavour-mixing.html)
- [The Thermodynamics of the Yukawa-Free Standard Model: The Gauge-Higgs-Massless-Fermion Plasma and the Electroweak Phase Transition](the-thermodynamics-of-the-yukawa-free-standard-model-the-gauge-higgs-massless-fermion-plasma-and-the-electroweak-phase-transition.html)
- [The Informational Sector in the Yukawa-Free Standard Model: Massless Chiral Fermions, Generations and the Absence of Flavour Entanglement](the-informational-sector-in-the-yukawa-free-standard-model-massless-chiral-fermions-generations-and-the-absence-of-flavour-entanglement.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are always traceable to two rules: fermions remain massless and chiral (unlike Bosonic Electroweak, which deletes them), and all gauge interactions remain (unlike the Free Layer, which deletes them). Every statement about pure gauge dynamics with massless quarks therefore matches QCD+QED, and every statement about vector and Higgs masses matches the Electroweak Model and Bosonic Electroweak once the fermion-loop contributions to gauge beta functions are retained.

### Worked Checks

1. Verify the total conservation law from the Bianchi identity and the gauge field equations.
2. Check the massless fermion equation of state $p_f=\rho_f/3$ and the tracelessness of $T_{f,\imath\jmath}$.
3. Check that the projected weak equivalence principle holds: free-falling massless and massive test particles follow the same geometry, with gauge forces determined by charges.
4. Check that no Yukawa exchange source exists between the scalar chart and the fermion charts.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$; the field strengths are $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$; the scalar potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. The fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with the colour index contracted on quarks and no mass term. Any sign discrepancy in a draft can be traced to one of three places: an overall sign in the covariant derivative, the sign of the structure-constant term in the field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the electroweak siblings.

### What Would Change the Answer

The answer would change if any of the defining specialisations were relaxed. Restoring $Y_{u},Y_{d},Y_{e}$ gives fermion masses, flavour mixing, a physical CP phase and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino and a neutrino Yukawa matrix enlarges the field list and introduces a PMNS matrix; adding a Majorana mass would go beyond the Dirac Standard Model and introduce lepton-number violation. Adding an axion would make $\theta_{\mathrm{QCD}}$ a dynamical field and introduce a new light pseudoscalar. Changing the scalar sector to a composite Higgs or adding extra generations, leptoquarks or dark sectors would add fields and parameters. Changing the gauge group to a different global form or adding a discrete theta term would change the classification of the topological sector. None of these deformations is part of the category as defined; each is a different effective theory or a different model, and the category boundary is exactly the five-parameter specialisation with the field content of the Standard Model and all Yukawa matrices zero.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{tr}(T_{A}T_{B})=\frac12\delta_{AB}$ in the fundamental of $\mathrm{SU}(3)_c$, $\mathrm{tr}(\tau_{a}\tau_{b})=2\delta_{ab}$ for the Pauli matrices with $T_{a}=\tau_{a}/2$, and the hypercharge normalisation $Y_H=1/2$ for the Higgs doublet; these fix the normalisations of the curvature squares and of the gauge vertices. Third, the counting of degrees of freedom: massless vectors have two polarisations, massive vectors have three, a real scalar has one, and each Weyl component carries one helicity state; the $45$ Weyl components therefore give $90$ helicity states when particle and antiparticle are counted, and the massless-fermion thermal weights carry the Fermi factor $7/8$ relative to bosons. The theta angle, where mentioned for comparison with the massive-quark parent, is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$ with $\tilde G_{A,\imath\jmath}=\frac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{A,\rho\sigma}$; in this category the angle is removed by chiral rephasing because the quarks are massless. These conventions agree with the Standard Model, Electroweak Model, Bosonic Electroweak and QCD+QED articles; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Multi-fluid split: gauge, scalar and fermion charts — $T_{\mathrm{tot}}=\sum_IT_I$ with $\sum_IQ_I=0$; massless fermions $p_f=\rho_f/3$. Exchange terms: gauge and Yukawa sources — gauge exchange present; scalar–fermion exchange zero because Yukawa vanishes. Restoring $Y_{u},Y_{d},Y_{e}$ deforms the category continuously to the Standard Model parent, with $m_f=y_fv/\sqrt2$, physical CKM mixing once the quark masses are non-degenerate, and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. Deleting fields or interactions gives the Bosonic Electroweak, massless QCD+QED, Yukawa-free Electroweak and Free Layer boundaries described above, with the parameter count changed according to the deleted content. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so gauge beta functions keep the fermion-loop contributions $b_3=-7$, $b_2=-19/6$ and $b_Y=41/6$ whenever the corresponding gauge group and matter are retained. The covariant derivative and field strengths are the same as in the parent and siblings: $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$, $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$.

## Further Reading

- [The Force on a Trajectory in the Yukawa-Free Standard Model: Charged and Neutral Currents Without Flavour Mixing](the-force-on-a-trajectory-in-the-yukawa-free-standard-model-charged-and-neutral-currents-without-flavour-mixing.html). Sibling article in the same category.
- [The Thermodynamics of the Yukawa-Free Standard Model: The Gauge-Higgs-Massless-Fermion Plasma and the Electroweak Phase Transition](the-thermodynamics-of-the-yukawa-free-standard-model-the-gauge-higgs-massless-fermion-plasma-and-the-electroweak-phase-transition.html). Sibling article in the same category.
- [The Informational Sector in the Yukawa-Free Standard Model: Massless Chiral Fermions, Generations and the Absence of Flavour Entanglement](the-informational-sector-in-the-yukawa-free-standard-model-massless-chiral-fermions-generations-and-the-absence-of-flavour-entanglement.html). Sibling article in the same category.
