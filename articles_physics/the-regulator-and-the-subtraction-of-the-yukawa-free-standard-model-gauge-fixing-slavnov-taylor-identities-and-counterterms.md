# __The Regulator and the Subtraction of the Yukawa-Free Standard Model: Gauge Fixing, Slavnov-Taylor Identities and Counterterms__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-the-yukawa-free-standard-model-gauge-fixing-slavnov-taylor-identities-and-counterterms_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** The regulator and subtraction of the Yukawa-free Standard Model are the Standard Model gauge and scalar renormalisation with the Yukawa block absent. Dimensional regularisation with $d=4-\epsilon$ preserves gauge invariance and the Slavnov–Taylor identities; counterterms are needed for $g_s,g,g_{\mathrm Y},\mu^2,\lambda$ and wavefunctions. Chiral symmetry keeps the fermion mass and Yukawa counterterms zero.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{ct}}=-\frac14\delta Z_G G^2-\frac14\delta Z_W W^2-\frac14\delta Z_B B^2
+\delta Z_\psi\sum_f \bar\psi_f\mathbf D\psi_f
+\delta Z_H|D H|^2-\delta\mu^2H^\dagger H-\delta\lambda(H^\dagger H)^2;\;}
$$

## Gauge Fixing and Slavnov–Taylor

Gauge fixing is implemented by the Faddeev–Popov procedure with ghosts in the adjoint representations, as in [The Promotion](the-promotion-of-the-yukawa-free-standard-model-gauge-fixing-ghosts-and-massless-fermion-propagators.html). BRST symmetry yields the Slavnov–Taylor identities: the longitudinal gauge-boson, Goldstone and ghost correlators are related, and physical amplitudes are independent of the gauge parameters. In dimensional regularisation the measure preserves the non-abelian gauge symmetry; the axial anomaly is handled by the standard $\mathsf{V}_{\mathrm{vol}}$ prescription and cancels in gauge anomaly sums generation by generation.

## Counterterms and Subtraction

The independent counterterms are those of the five parameters plus field renormalisations. For the gauge couplings the renormalisation constants are defined from the three-point functions; the scalar mass and quartic from the one-point/two-point and four-point functions. In $\overline{\mathrm{MS}}$ the poles in $1/\epsilon$ are subtracted and the five renormalised parameters run according to the beta functions of [The One-Loop Coefficient](the-one-loop-coefficient-of-the-yukawa-free-standard-model-beta-functions-of-g-s-g-g-y-and-the-higgs-quartic-without-yukawa-terms.html). No counterterm of the form $\bar\psi\psi$ or $\bar\psi\psi H$ is generated because no such operator is present and chiral symmetry forbids a mass term for the massless fermions. Fermion loops do contribute to gauge and scalar self-energies through their gauge couplings, so their wavefunction and gauge-coupling renormalisations remain.

## Checks

1. Gauge fixing and ghosts as in promotion; Slavnov–Taylor identities hold.
2. Counterterms cover $g_s,g,g_{\mathrm Y},\mu^2,\lambda$ and wavefunctions.
3. No Yukawa or fermion mass counterterm.
4. Fermion loops contribute to gauge/scalar renormalisation.
5. Dimensional regularisation preserves gauge symmetry; anomalies cancel.

## Summary

The regulator is dimensional regularisation with Faddeev–Popov gauge fixing and BRST/Slavnov–Taylor identities. Subtractions are made for the five parameters and field wavefunctions.

Chiral symmetry and the absence of Yukawa vertices prevent any fermion mass or Yukawa counterterm from being generated, while massless fermion loops still renormalise the gauge sector.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g_s,g,g_{\mathrm Y}$ | Gauge couplings of $\mathrm{SU}(3)_c,\mathrm{SU}(2)_L,\mathrm{U}(1)_Y$ |
| $45$ | Massless Weyl components over three chiral generations with colour |
| $v,m_h$ | Vacuum value and Higgs mass; five parameters with the three gauge couplings |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** The regulator and subtraction are the Standard Model gauge and scalar renormalisation with the Yukawa block absent: dimensional regularisation with $d=4-\epsilon$ preserves gauge invariance and Slavnov–Taylor identities, and the counterterms cover the gauge, scalar, ghost and massless fermion wavefunctions and the five parameters only. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
\mathcal L_{\mathrm{ct}}=-\frac14\delta Z_G G^2-\frac14\delta Z_W W^2-\frac14\delta Z_B B^2
+\delta Z_\psi\sum_f \bar\psi_f\mathbf D\psi_f
+\delta Z_H|D H|^2-\delta\mu^2H^\dagger H-\delta\lambda(H^\dagger H)^2;\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ with the sign convention declared in the parent Standard Model articles, so every covariant derivative and field strength in this category has the same sign as in the electroweak and QCD+QED siblings. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. Continue spacetime to $d=4-\epsilon$ and keep the gauge couplings with their $d$-dimensional normalization; the gauge and scalar curvature terms preserve the Slavnov–Taylor identities.
2. List the counterterms: $\delta Z_G,\delta Z_W,\delta Z_B$ for the gauge fields, $\delta Z_\psi$ for the massless fermions, $\delta Z_H$ for the scalar, and parameter renormalisations $\delta g_s,\delta g,\delta g_{\mathrm Y},\delta\mu^2,\delta\lambda$.
3. Because the Yukawa matrices vanish, no fermion mass counterterm and no Yukawa vertex counterterm is generated; the fermion wavefunction counterterm is the only fermionic counterterm.
4. Choose a subtraction scheme, for example $\overline{\mathrm{MS}}$ with $\mu^{2\epsilon}$ factors; the poles in $1/\epsilon$ cancel in physical amplitudes and the finite parts define the renormalised parameters.
5. Check the Ward and Slavnov–Taylor identities: the gauge-fixing and ghost counterterms are related to the gauge-field wavefunction counterterms, and the photon remains massless.
6. Verify the renormalisation of the scalar sector: $\delta\mu^2$ and $\delta\lambda$ absorb the scalar and gauge loops; no top-quark loop contributes because $y_t=0$.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as $\Lambda_{\mathrm{QCD}}$, the vacuum value $v$ where appropriate, and group constants such as $N_c=3$ and $C_F=4/3$ excluded from the count. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the regulator and subtraction of the Yukawa-free Standard Model, the field content is fixed once and for all by the Standard Model list: twelve gauge bosons (eight gluons $G_{A}$, $W_{1},W_{2},W_{3}$ and $B$), three chiral generations of Weyl fermions with colour multiplicity where applicable, giving $45$ massless Weyl components, and one complex scalar doublet $H$. The Yukawa matrices are zero, $Y_{u}=Y_{d}=Y_{e}=0$, so no fermion mass term and no $h\bar ff$ vertex is present. The electroweak breaking still gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$; the photon and the gluons stay massless. The subtraction basis has counterterms for $g_s,g,g_{\mathrm Y},v,m_h$ and the wavefunctions; there is no Yukawa counterterm and no fermion mass counterterm.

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

- The counterterm Lagrangian is $\mathcal L_{\mathrm{ct}}=-\frac14\delta Z_GG^2-\frac14\delta Z_WW^2-\frac14\delta Z_BB^2+\delta Z_\psi\sum_f\bar\psi_f i\mathbf D\psi_f+\delta Z_H|DH|^2-\delta\mu^2H^\dagger H+\delta\lambda(H^\dagger H)^2$.
- The fermion wavefunction counterterm is present and equal to the massless limit of the parent; no fermion mass counterterm exists because $m_f=0$.
- The gauge-field and ghost counterterms satisfy the Slavnov–Taylor identities; the photon remains massless and the gluon remains massless.
- No Yukawa vertex counterterm appears because the classical Yukawa block is identically zero and counterterms are proportional to the operators present.
- The scalar mass and quartic counterterms receive gauge and scalar loops with no top-Yukawa contribution.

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
| regulator | dimensional regularisation and scheme | $d=4-\epsilon$ preserves gauge invariance and Slavnov–Taylor identities; $\overline{\mathrm{MS}}$ subtraction |
| counterterms | operator basis and parameters | gauge, scalar, ghost and massless fermion wavefunctions plus five parameters; no Yukawa or mass counterterm |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a deletion of fermions that would turn the category into Bosonic Electroweak. The Yukawa row catches a spurious mass term or $h\bar ff$ coupling. The parameter row catches a derived scale counted as independent or a removable angle retained as physical. The quantum row catches an anomaly obstruction: because the chiral fermion content is unchanged from the Standard Model, the local anomaly sums vanish generation by generation, and the number of $\mathrm{SU}(2)_L$ doublets is twelve (colour included), so the Witten global anomaly is absent. The limits row catches a mismatch with the siblings: the category is a parameter specialisation, not a field deletion, and it must reduce to QCD+QED when the weak sector is decoupled and to the free layer when all couplings are deleted. None of the rows requires an assumption beyond the definition $Y_{u}=Y_{d}=Y_{e}=0$ and the standard field content.

### Limits and Degenerations

- Restoring the Yukawa matrices adds fermion mass counterterms and Yukawa vertex counterterms; the gauge and scalar counterterms acquire the corresponding top-Yukawa pieces.
- Deleting the weak and scalar sectors gives the QCD+QED subtraction with gluon, photon and massless fermion counterterms and two gauge couplings.
- Taking the free limit removes all divergent loops; the counterterms reduce to wavefunction normalisations.

Each limit is a directed boundary of the category rather than an independent model. Turning a Yukawa matrix on deforms the category continuously back to the Standard Model: the fermion mass $m_f=y_fv/\sqrt2$ becomes nonzero, the $h\bar ff$ vertex turns on, the CKM matrix becomes physical once both quark Yukawa matrices are nonzero, the theta angle becomes physical once all quark masses are nonzero, and the top-Yukawa contributions $-6y_t^4+12\lambda y_t^2$ reappear in the Higgs quartic beta function. Deleting the weak sector instead gives massless QCD+QED; deleting colour gauge dynamics gives the Yukawa-free Electroweak Model; deleting all fermions gives Bosonic Electroweak; deleting every coupling gives the Free Layer. These operations are not all of the same type: the Yukawa deformation is a continuous parameter path, while the others are field or interaction deletions. Keeping that distinction sharp avoids the error of describing the category as a bosonic theory or as a free theory.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [The Promotion](the-promotion-of-the-yukawa-free-standard-model-gauge-fixing-ghosts-and-massless-fermion-propagators.html)
- [The One-Loop Coefficient](the-one-loop-coefficient-of-the-yukawa-free-standard-model-beta-functions-of-g-s-g-g-y-and-the-higgs-quartic-without-yukawa-terms.html)
- [The Gauge Identity, the Anomaly and the Axioms of the Yukawa-Free Standard Model: Anomaly Cancellation Without Fermion Masses](the-gauge-identity-the-anomaly-and-the-axioms-of-the-yukawa-free-standard-model-anomaly-cancellation-without-fermion-masses.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are always traceable to two rules: fermions remain massless and chiral (unlike Bosonic Electroweak, which deletes them), and all gauge interactions remain (unlike the Free Layer, which deletes them). Every statement about pure gauge dynamics with massless quarks therefore matches QCD+QED, and every statement about vector and Higgs masses matches the Electroweak Model and Bosonic Electroweak once the fermion-loop contributions to gauge beta functions are retained.

### Worked Checks

1. Verify that the counterterm operator list matches the classical operator list with no Yukawa operator.
2. Check that the photon and gluon mass counterterms vanish by gauge invariance and that the Slavnov–Taylor identities relate the ghost and gauge counterterms.
3. Check that the $1/\epsilon$ poles cancel in the one-loop gauge boson self-energies and in the scalar mass and quartic renormalisation.
4. Check that the number of independent renormalised parameters remains five.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$; the field strengths are $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$; the scalar potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. The fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with the colour index contracted on quarks and no mass term. Any sign discrepancy in a draft can be traced to one of three places: an overall sign in the covariant derivative, the sign of the structure-constant term in the field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the electroweak siblings.

### What Would Change the Answer

The answer would change if any of the defining specialisations were relaxed. Restoring $Y_{u},Y_{d},Y_{e}$ gives fermion masses, flavour mixing, a physical CP phase and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino and a neutrino Yukawa matrix enlarges the field list and introduces a PMNS matrix; adding a Majorana mass would go beyond the Dirac Standard Model and introduce lepton-number violation. Adding an axion would make $\theta_{\mathrm{QCD}}$ a dynamical field and introduce a new light pseudoscalar. Changing the scalar sector to a composite Higgs or adding extra generations, leptoquarks or dark sectors would add fields and parameters. Changing the gauge group to a different global form or adding a discrete theta term would change the classification of the topological sector. None of these deformations is part of the category as defined; each is a different effective theory or a different model, and the category boundary is exactly the five-parameter specialisation with the field content of the Standard Model and all Yukawa matrices zero.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{tr}(T_{A}T_{B})=\frac12\delta_{AB}$ in the fundamental of $\mathrm{SU}(3)_c$, $\mathrm{tr}(\tau_{a}\tau_{b})=2\delta_{ab}$ for the Pauli matrices with $T_{a}=\tau_{a}/2$, and the hypercharge normalisation $Y_H=1/2$ for the Higgs doublet; these fix the normalisations of the curvature squares and of the gauge vertices. Third, the counting of degrees of freedom: massless vectors have two polarisations, massive vectors have three, a real scalar has one, and each Weyl component carries one helicity state; the $45$ Weyl components therefore give $90$ helicity states when particle and antiparticle are counted, and the massless-fermion thermal weights carry the Fermi factor $7/8$ relative to bosons. The theta angle, where mentioned for comparison with the massive-quark parent, is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$ with $\tilde G_{A,\imath\jmath}=\frac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{A,\rho\sigma}$; in this category the angle is removed by chiral rephasing because the quarks are massless. These conventions agree with the Standard Model, Electroweak Model, Bosonic Electroweak and QCD+QED articles; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Regulator: dimensional regularisation and scheme — $d=4-\epsilon$ preserves gauge invariance and Slavnov–Taylor identities; $\overline{\mathrm{MS}}$ subtraction. Counterterms: operator basis and parameters — gauge, scalar, ghost and massless fermion wavefunctions plus five parameters; no Yukawa or mass counterterm. Restoring $Y_{u},Y_{d},Y_{e}$ deforms the category continuously to the Standard Model parent, with $m_f=y_fv/\sqrt2$, physical CKM mixing once the quark masses are non-degenerate, and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. Deleting fields or interactions gives the Bosonic Electroweak, massless QCD+QED, Yukawa-free Electroweak and Free Layer boundaries described above, with the parameter count changed according to the deleted content. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so gauge beta functions keep the fermion-loop contributions $b_3=-7$, $b_2=-19/6$ and $b_Y=41/6$ whenever the corresponding gauge group and matter are retained. The covariant derivative and field strengths are the same as in the parent and siblings: $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$, $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$.

## Further Reading

- [The Promotion of the Yukawa-Free Standard Model: Gauge Fixing, Ghosts and Massless Fermion Propagators](the-promotion-of-the-yukawa-free-standard-model-gauge-fixing-ghosts-and-massless-fermion-propagators.html). Sibling article in the same category.
- [The One-Loop Coefficient of the Yukawa-Free Standard Model: Beta Functions of g_s, g, g_Y and the Higgs Quartic Without Yukawa Terms](the-one-loop-coefficient-of-the-yukawa-free-standard-model-beta-functions-of-g-s-g-g-y-and-the-higgs-quartic-without-yukawa-terms.html). Sibling article in the same category.
- [The Gauge Identity, the Anomaly and the Axioms of the Yukawa-Free Standard Model: Anomaly Cancellation Without Fermion Masses](the-gauge-identity-the-anomaly-and-the-axioms-of-the-yukawa-free-standard-model-anomaly-cancellation-without-fermion-masses.html). Sibling article in the same category.
