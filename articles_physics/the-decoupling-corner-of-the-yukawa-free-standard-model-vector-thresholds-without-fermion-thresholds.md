# __The Decoupling Corner of the Yukawa-Free Standard Model: Vector Thresholds Without Fermion Thresholds__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-decoupling-corner-of-the-yukawa-free-standard-model-vector-thresholds-without-fermion-thresholds_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** In the decoupling corner the heavy electroweak bosons $W_{\pm},Z$ and the Higgs are integrated out at their mass thresholds, leaving massless QCD+QED with massless fermions. There are vector thresholds at $M_W,M_Z,m_h$ but no fermion mass thresholds: the fermions are massless at every scale and never decouple. The matching at $M_W$ gives the Fermi constant $G_F/\sqrt2=\hat g^2/(8M_W^2)=1/(2v^2)$ and four-fermion operators with no CKM factor.

**The answer.**

$$
\boxed{\;
\Lambda=M_W:\quad \mathcal L_{\mathrm{eff}}
=\mathcal L_{\mathrm{QCD+QED}}^{(m_f=0)}
-\frac{4G_F}{\sqrt2}\sum_i c_iO_i^{(6)}+\mathcal O(M_W^{-4}),\qquad
m_f=0\ \text{all scales}.\;}
$$

## Thresholds and Matching

At $\mu=M_W$ the $W,Z$ and Higgs are removed; the matching is local because the heavy masses set the expansion scale. The tree-level charged-current operator has coefficient $\hat g^2/(2M_W^2)$ and the neutral-current operator coefficient proportional to $\hat g^2/(M_Z^2\cos^2\theta_W)$ times the $T_3-\sin^2\theta_WQ$ weights. There is no CKM matrix because the flavour basis is arbitrary, and no Yukawa matching because $h\bar f f=0$. The Higgs decouples at $m_h$ with no fermion-loop threshold correction: its couplings to fermions vanish, and its gauge couplings are already accounted for in the bosonic matching. Above $M_W$ all six massless quark flavours and three generations contribute to gauge beta functions; below $M_W$ the same massless fermions remain in QCD+QED, so $b_3=-7$ and the QED beta function are unchanged by the decoupling of the weak bosons except for the removal of the weak contribution.

## No Fermion Thresholds

Because all fermions are massless, there is no scale at which any fermion becomes heavy and decouples. The top quark is not a heavy particle: it contributes as a massless quark to $b_3$, $b_2$, $b_Y$ and to the QED beta function at all scales. There is no $t\bar t$ threshold in the effective theory and no top-Yukawa matching correction to the Higgs quartic. The only thresholds are the vector and Higgs masses; below them the effective theory is massless QCD+QED (with the photon) and above them the full Yukawa-free Standard Model.

## Checks

1. Integrate out $W,Z,h$ at their mass thresholds; below $M_W$ massless QCD+QED.
2. Matching $G_F/\sqrt2=\hat g^2/(8M_W^2)=1/(2v^2)$; neutral-current coefficients present.
3. No CKM factor and no Yukawa matching.
4. No fermion mass threshold; top is massless and never decoupled.
5. Only vector and Higgs thresholds; $b_3=-7$ from six massless flavours.

## Summary

Decoupling removes $W,Z,h$ at their masses and matches to massless QCD+QED with Fermi four-fermion operators. There are no fermion mass thresholds because every fermion is massless.

The top quark is not integrated out as a heavy state; it contributes as a massless flavour to all gauge beta functions and introduces no threshold or Yukawa matching correction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g_s,g,g_{\mathrm Y}$ | Gauge couplings of $\mathrm{SU}(3)_c,\mathrm{SU}(2)_L,\mathrm{U}(1)_Y$ |
| $45$ | Massless Weyl components over three chiral generations with colour |
| $v,m_h$ | Vacuum value and Higgs mass; five parameters with the three gauge couplings |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** In the decoupling corner the heavy $W_{\pm},Z$ and Higgs are integrated out at $M_W,M_Z,m_h$, leaving massless QCD+QED with massless fermions; there are vector thresholds but no fermion mass thresholds, and the matching gives $G_F/\sqrt2=\hat g^2/(8M_W^2)=1/(2v^2)$ with no CKM factor. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
\Lambda=M_W:\quad \mathcal L_{\mathrm{eff}}
=\mathcal L_{\mathrm{QCD+QED}}^{(m_f=0)}
-\frac{4G_F}{\sqrt2}\sum_i c_iO_i^{(6)}+\mathcal O(M_W^{-4}),\qquad
m_f=0\ \text{all scales}.\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ with the sign convention declared in the parent Standard Model articles, so every covariant derivative and field strength in this category has the same sign as in the electroweak and QCD+QED siblings. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. Integrate out the $W,Z$ and Higgs at their mass thresholds $M_W,M_Z,m_h$; below $M_W$ the effective theory is massless QCD+QED with Fermi four-fermion operators.
2. Match the charged-current operator coefficient $\hat g^2/(2M_W^2)$ and the neutral-current coefficient proportional to $\hat g^2/(M_Z^2\cos^2\theta_W)$ times the $T_3-\sin^2\theta_WQ$ weights.
3. Use $G_F/\sqrt2=\hat g^2/(8M_W^2)=1/(2v^2)$ with $M_W=\hat g\,v/2$ to fix the Fermi matching; no CKM factor enters because the flavour basis is arbitrary in the massless theory.
4. Show that the Higgs decouples at $m_h$ with no fermion-loop matching correction: its couplings to fermions vanish and its gauge couplings are accounted for in the bosonic matching.
5. Check that all six quark flavours and three generations contribute as massless fields to $b_3=-7$ and to the QED and weak gauge beta functions above $M_W$; below $M_W$ the same massless fermions remain in QCD+QED, so no fermion threshold occurs.
6. Note that the top quark is not a heavy state and is never integrated out; there is no $t\bar t$ threshold and no top-Yukawa matching correction to the Higgs quartic.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as $\Lambda_{\mathrm{QCD}}$, the vacuum value $v$ where appropriate, and group constants such as $N_c=3$ and $C_F=4/3$ excluded from the count. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the decoupling corner of the Yukawa-free Standard Model, the field content is fixed once and for all by the Standard Model list: twelve gauge bosons (eight gluons $G_{A}$, $W_{1},W_{2},W_{3}$ and $B$), three chiral generations of Weyl fermions with colour multiplicity where applicable, giving $45$ massless Weyl components, and one complex scalar doublet $H$. The Yukawa matrices are zero, $Y_{u}=Y_{d}=Y_{e}=0$, so no fermion mass term and no $h\bar ff$ vertex is present. The electroweak breaking still gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$; the photon and the gluons stay massless. The matching uses $g,g_{\mathrm Y},v$; below the electroweak thresholds the theory has $g_s$ and $e$, with all six quark flavours and three charged leptons massless at every scale.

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

- Below $M_W$ the effective Lagrangian is $\mathcal L_{\mathrm{eff}}=\mathcal L_{\mathrm{QCD+QED}}^{(m_f=0)}-\frac{4G_F}{\sqrt2}\sum_ic_iO_i^{(6)}+\mathcal O(M_W^{-4})$ with $m_f=0$ at all scales.
- The matching gives $G_F/\sqrt2=\hat g^2/(8M_W^2)=1/(2v^2)$ and flavour-diagonal four-fermion operators with no CKM factor.
- The only thresholds are the vector and Higgs masses $M_W,M_Z,m_h$; there is no fermion mass threshold and the top is massless at every scale.
- Above $M_W$ all six massless quark flavours contribute to $b_3=-7$ and to the gauge beta functions; below $M_W$ no fermion is removed.
- No top-Yukawa matching correction to the Higgs quartic appears because $y_t=0$, and no $t\bar t$ threshold exists.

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
| decoupling | heavy thresholds and matching | $W,Z,h$ integrated out at $M_W,M_Z,m_h$; $G_F/\sqrt2=1/(2v^2)$; no CKM factor |
| fermion thresholds | massless fermions and top | none: all fermions massless at all scales; top contributes masslessly; no Yukawa matching |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a deletion of fermions that would turn the category into Bosonic Electroweak. The Yukawa row catches a spurious mass term or $h\bar ff$ coupling. The parameter row catches a derived scale counted as independent or a removable angle retained as physical. The quantum row catches an anomaly obstruction: because the chiral fermion content is unchanged from the Standard Model, the local anomaly sums vanish generation by generation, and the number of $\mathrm{SU}(2)_L$ doublets is twelve (colour included), so the Witten global anomaly is absent. The limits row catches a mismatch with the siblings: the category is a parameter specialisation, not a field deletion, and it must reduce to QCD+QED when the weak sector is decoupled and to the free layer when all couplings are deleted. None of the rows requires an assumption beyond the definition $Y_{u}=Y_{d}=Y_{e}=0$ and the standard field content.

### Limits and Degenerations

- Going above $M_W$ requires the full Yukawa-free Standard Model with dynamical $W,Z$ and Higgs.
- Restoring the top Yukawa introduces a top threshold and top-loop matching corrections.
- Below the QCD scale confinement and chiral symmetry breaking replace the quark–gluon description by the chiral Lagrangian with $35$ massless Goldstones.

Each limit is a directed boundary of the category rather than an independent model. Turning a Yukawa matrix on deforms the category continuously back to the Standard Model: the fermion mass $m_f=y_fv/\sqrt2$ becomes nonzero, the $h\bar ff$ vertex turns on, the CKM matrix becomes physical once both quark Yukawa matrices are nonzero, the theta angle becomes physical once all quark masses are nonzero, and the top-Yukawa contributions $-6y_t^4+12\lambda y_t^2$ reappear in the Higgs quartic beta function. Deleting the weak sector instead gives massless QCD+QED; deleting colour gauge dynamics gives the Yukawa-free Electroweak Model; deleting all fermions gives Bosonic Electroweak; deleting every coupling gives the Free Layer. These operations are not all of the same type: the Yukawa deformation is a continuous parameter path, while the others are field or interaction deletions. Keeping that distinction sharp avoids the error of describing the category as a bosonic theory or as a free theory.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [The Effective Theory of the Yukawa-Free Standard Model: The Fermi Theory, the Derivative Cut and the Matching at M_W](the-effective-theory-of-the-yukawa-free-standard-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html)
- [The Low-Energy Limit of the Yukawa-Free Standard Model: QCD+QED with Massless Quarks and the Chiral Lagrangian](the-low-energy-limit-of-the-yukawa-free-standard-model-qcd-qed-with-massless-quarks-and-the-chiral-lagrangian.html)
- [The Massless QCD+QED Case: Six Massless Quarks, Three Charged Leptons and No Weak Sector](the-massless-qcd-qed-case-six-massless-quarks-three-charged-leptons-and-no-weak-sector.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are always traceable to two rules: fermions remain massless and chiral (unlike Bosonic Electroweak, which deletes them), and all gauge interactions remain (unlike the Free Layer, which deletes them). Every statement about pure gauge dynamics with massless quarks therefore matches QCD+QED, and every statement about vector and Higgs masses matches the Electroweak Model and Bosonic Electroweak once the fermion-loop contributions to gauge beta functions are retained.

### Worked Checks

1. Verify the decoupling at $M_W,M_Z,m_h$ and the resulting massless QCD+QED below $M_W$.
2. Check the matching $G_F/\sqrt2=\hat g^2/(8M_W^2)=1/(2v^2)$ and the absence of CKM factors.
3. Check that no fermion mass threshold exists and that the top remains massless at every scale.
4. Check that $b_3=-7$ arises from six massless flavours and that no top-Yukawa matching correction appears.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$; the field strengths are $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$; the scalar potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. The fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with the colour index contracted on quarks and no mass term. Any sign discrepancy in a draft can be traced to one of three places: an overall sign in the covariant derivative, the sign of the structure-constant term in the field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the electroweak siblings.

### What Would Change the Answer

The answer would change if any of the defining specialisations were relaxed. Restoring $Y_{u},Y_{d},Y_{e}$ gives fermion masses, flavour mixing, a physical CP phase and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino and a neutrino Yukawa matrix enlarges the field list and introduces a PMNS matrix; adding a Majorana mass would go beyond the Dirac Standard Model and introduce lepton-number violation. Adding an axion would make $\theta_{\mathrm{QCD}}$ a dynamical field and introduce a new light pseudoscalar. Changing the scalar sector to a composite Higgs or adding extra generations, leptoquarks or dark sectors would add fields and parameters. Changing the gauge group to a different global form or adding a discrete theta term would change the classification of the topological sector. None of these deformations is part of the category as defined; each is a different effective theory or a different model, and the category boundary is exactly the five-parameter specialisation with the field content of the Standard Model and all Yukawa matrices zero.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{Tr}(T_{A}T_{B})=\frac12\delta_{AB}$ in the fundamental of $\mathrm{SU}(3)_c$, $\mathrm{Tr}(\tau_{a}\tau_{b})=2\delta_{ab}$ for the Pauli matrices with $T_{a}=\tau_{a}/2$, and the hypercharge normalisation $Y_H=1/2$ for the Higgs doublet; these fix the normalisations of the curvature squares and of the gauge vertices. Third, the counting of degrees of freedom: massless vectors have two polarisations, massive vectors have three, a real scalar has one, and each Weyl component carries one helicity state; the $45$ Weyl components therefore give $90$ helicity states when particle and antiparticle are counted, and the massless-fermion thermal weights carry the Fermi factor $7/8$ relative to bosons. The theta angle, where mentioned for comparison with the massive-quark parent, is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$ with $\tilde G_{A,\imath\jmath}=\frac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{A,\rho\sigma}$; in this category the angle is removed by chiral rephasing because the quarks are massless. These conventions agree with the Standard Model, Electroweak Model, Bosonic Electroweak and QCD+QED articles; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Decoupling: heavy thresholds and matching — $W,Z,h$ integrated out at $M_W,M_Z,m_h$; $G_F/\sqrt2=1/(2v^2)$; no CKM factor. Fermion thresholds: massless fermions and top — none: all fermions massless at all scales; top contributes masslessly; no Yukawa matching. Restoring $Y_{u},Y_{d},Y_{e}$ deforms the category continuously to the Standard Model parent, with $m_f=y_fv/\sqrt2$, physical CKM mixing once the quark masses are non-degenerate, and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. Deleting fields or interactions gives the Bosonic Electroweak, massless QCD+QED, Yukawa-free Electroweak and Free Layer boundaries described above, with the parameter count changed according to the deleted content. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so gauge beta functions keep the fermion-loop contributions $b_3=-7$, $b_2=-19/6$ and $b_Y=41/6$ whenever the corresponding gauge group and matter are retained. The covariant derivative and field strengths are the same as in the parent and siblings: $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$, $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$.

## Further Reading

- [The Effective Theory of the Yukawa-Free Standard Model: The Fermi Theory, the Derivative Cut and the Matching at M_W](the-effective-theory-of-the-yukawa-free-standard-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html). Sibling article in the same category.
- [The Low-Energy Limit of the Yukawa-Free Standard Model: QCD+QED with Massless Quarks and the Chiral Lagrangian](the-low-energy-limit-of-the-yukawa-free-standard-model-qcd-qed-with-massless-quarks-and-the-chiral-lagrangian.html). Sibling article in the same category.
- [The Massless QCD+QED Case: Six Massless Quarks, Three Charged Leptons and No Weak Sector](the-massless-qcd-qed-case-six-massless-quarks-three-charged-leptons-and-no-weak-sector.html). Sibling article in the same category.
