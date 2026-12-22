# __The Yukawa-Free Electroweak Model: One Doublet, Three Generations and No Colour__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-yukawa-free-electroweak-model-one-doublet-three-generations-and-no-colour_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** The Yukawa-Free Electroweak Model is the electroweak sector of the Standard Model with the gluons deleted and all Yukawa matrices set to zero: one scalar doublet, three chiral generations of massless fermions, four electroweak gauge bosons, no colour gauge field and no colour interaction. Quark sums retain the colour multiplicity three as a degeneracy. Its parameters are four: $g,g_{\mathrm Y},v,m_h$.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{YF-EW}}=\mathcal L_{\mathrm{SM}}\big|_{g_s=0,\ Y_{u}=Y_{d}=Y_{e}=0,\ \text{no gluons}},
\qquad (g,g_{\mathrm Y},v,m_h)\ \text{four parameters}.\;}
$$

## Field Content and Symmetry

The gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with connections $W_{1},W_{2},W_{3},B$; there is no $\mathrm{SU}(3)_c$ connection. The fermions are three generations of massless chiral fields: six quark flavours with colour multiplicity three and six leptons, giving $45$ Weyl components in total, the colour copies being exact degeneracies. The scalar is one complex doublet $H$ with $Y_H=1/2$. Anomalies cancel generation by generation because the colour factor three enters the quark sums exactly as in the full theory; the Witten anomaly is absent with $12$ doublets.

## Broken Phase and Parameters

The scalar potential $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$. The photon is massless; the three Goldstones are eaten. All fermions remain massless, so there is no $h\bar ff$ vertex and no CKM matrix; $\theta_{\mathrm{QCD}}$ is absent with the gluons. The physical parameters are $g,g_{\mathrm Y},v,m_h$.

## Checks

1. Four gauge connections, no gluon field, colour multiplicity three retained on quarks.
2. $45$ massless Weyl components, one doublet, anomalies cancel per generation.
3. $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $m_h=\sqrt{2\lambda}v$.
4. No fermion masses, no Yukawa coupling, no CKM matrix.
5. Four physical parameters.

## Summary

The Yukawa-Free Electroweak Model keeps the four electroweak connections, one scalar doublet and three massless chiral generations, with colour appearing only as multiplicity three on quarks. Electroweak breaking gives masses to $W,Z,h$ but not to fermions.

Its anomaly sums vanish generation by generation and its parameter count is four.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ (no colour connection) |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g,g_{\mathrm Y}$ | Electroweak couplings; $g_s=0$ and colour is not gauged |
| $45$ | Massless Weyl components; colour multiplicity retained as an exact degeneracy |
| $v,m_h$ | Vacuum value and Higgs mass; four parameters $g,g_{\mathrm Y},v,m_h$ in this companion limit |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** The Yukawa-free Electroweak Model is the electroweak sector of the Standard Model with gluons deleted and all Yukawa matrices zero: one scalar doublet, three chiral generations of massless fermions, four electroweak gauge bosons and four parameters $g,g_{\mathrm Y},v,m_h$. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
\mathcal L_{\mathrm{YF-EW}}=\mathcal L_{\mathrm{SM}}\big|_{g_s=0,\ Y_{u}=Y_{d}=Y_{e}=0,\ \text{no gluons}},
\qquad (g,g_{\mathrm Y},v,m_h)\ \text{four parameters}.\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ with no colour connection, and the sign convention is the one declared in the parent Standard Model articles, so every covariant derivative and field strength in this companion has the same sign as in the electroweak siblings. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. Start from the Yukawa-free Standard Model and set $g_s=0$ and delete the eight gluons and the colour index; the gauge group reduces to $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$.
2. Keep three chiral generations of massless quarks and leptons with the standard electroweak quantum numbers; colour multiplicity three is retained as an exact degeneracy on the quark fields while the colour gauge connection is absent.
3. Keep one scalar doublet with $Y_H=1/2$ and the potential $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$.
4. Write the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ and the density with the $W$ and $B$ curvature squares, massless fermion kinetic terms and scalar kinetic and potential terms.
5. Break the symmetry to $\mathrm{U}(1)_{\mathrm{em}}$: $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $m_h=\sqrt{2\lambda}v$, photon massless and all fermions massless.
6. Check anomaly cancellation per generation with colour multiplicity three in the quark sums and verify that the parameter count is four.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as the vacuum value $v$ and group constants such as the colour multiplicity $N_c=3$ treated as fixed data rather than independent parameters; no colour gauge constants enter because colour is not gauged. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the Yukawa-free Electroweak Model, the field content is the electroweak sector with the colour connection deleted: four gauge bosons $W_{1},W_{2},W_{3},B$, three chiral generations of Weyl fermions with colour multiplicity three retained as an exact degeneracy giving $45$ massless Weyl components, and one complex scalar doublet $H$. The Yukawa matrices are zero, $Y_{u}=Y_{d}=Y_{e}=0$, so no fermion mass term and no $h\bar ff$ vertex is present. The electroweak breaking still gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$; the photon stays massless and there are no gluons. The model has four parameters $g,g_{\mathrm Y},v,m_h$; the gluon coupling $g_s$ and colour are absent, and all fermion masses and mixing parameters vanish.

The table below records the census of this companion limit.

| item | count | comment |
|---|---:|---|
| gauge bosons | $4$ | $W_{1},W_{2},W_{3}$, $B$; no gluons |
| Weyl fermion components | $45$ | three chiral generations; colour multiplicity retained as degeneracy |
| scalar doublets | $1$ | four real components; three Goldstones eaten |
| physical parameters | $4$ | $g,g_{\mathrm Y},v,m_h$ |
| Yukawa matrices | $0$ | $Y_{u}=Y_{d}=Y_{e}=0$; no fermion masses |
| theta angle | absent | no colour sector; removed where defined |

The load-bearing facts specific to this article are:

- The gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four gauge bosons $W_{1},W_{2},W_{3},B$ and no gluons.
- The matter content is three chiral generations of massless quarks and leptons with colour multiplicity three retained on quarks, plus one scalar doublet; the Weyl component count is $45$, the colour copies being exact degeneracies.
- All Yukawa matrices vanish, so all fermions are massless and there is no $h\bar ff$ or Goldstone–fermion coupling.
- The broken spectrum has massive $W_{\pm},Z$ and Higgs, a massless photon and $45$ massless Weyl components; the three Goldstones are eaten.
- The parameter count is four: $g,g_{\mathrm Y},v,m_h$; the theta angle is absent because there is no colour sector.

Two counting checks eliminate the usual ambiguities. First, the continuous parameters are $g$, $g_{\mathrm Y}$, $v$ and $m_h$: the two electroweak gauge couplings, the electroweak scale and the Higgs mass. The vector masses $M_W$ and $M_Z$ are derived from $g,g_{\mathrm Y},v$ and are not independent; the colour coupling $g_s$ and the QCD scale are absent because the colour connection is deleted. Second, there is no theta angle because there is no colour sector; the CKM matrix is a basis artefact because there is no quark mass basis to compare with the weak basis, so there is no physical quark CP phase. Neither an axion nor a right-handed neutrino is added; adding either would enlarge the field list and change the parameter count.

### Consistency Audit

The following audit is the shortest complete check that this article is consistent with the parent Standard Model and with the neighbouring categories.

| check | what is verified | result |
|---|---|---|
| field content | gauge bosons, Weyl components, scalar doublet | $4$ gauge bosons, $45$ massless Weyl components, one doublet |
| Yukawa sector | all Yukawa matrices set to zero | $Y_{u}=Y_{d}=Y_{e}=0$; no fermion mass and no $h\bar ff$ vertex |
| parameter count | independent continuous parameters | four: $g,g_{\mathrm Y},v,m_h$ |
| quantum consistency | anomalies and Ward identities | anomalies cancel generation by generation; BRST/Slavnov–Taylor identities hold |
| limits | deformations to parents and neighbours | Electroweak Model parent, Bosonic Electroweak and free layer; restoring gluons gives the full Yukawa-free Standard Model |
| gauge sector | electroweak group without colour | $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four gauge bosons and no gluons |
| matter and parameters | massless chiral fermions and doublet | $45$ massless Weyl components and one doublet; four parameters $g,g_{\mathrm Y},v,m_h$ |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a deletion of colour or of the fermions that would turn the companion into a different limit. The Yukawa row catches a spurious mass term or $h\bar ff$ coupling. The parameter row catches a derived scale counted as independent, a missing gluon coupling counted as present, or a theta angle retained without a colour sector. The quantum row checks that the massless chiral content has the same anomaly sums as the full category, generation by generation, with twelve doublets counting colour so the Witten anomaly is absent. The limits row checks that restoring $g_s$ and the gluons returns the five-parameter category, deleting fermions gives Bosonic Electroweak, and deleting the electroweak couplings gives the free electroweak layer. None of the rows requires an assumption beyond the definition $Y_{u}=Y_{d}=Y_{e}=0$ and the stated field content of this companion.

### Limits and Degenerations

- Restoring $g_s$ and the gluons returns the full Yukawa-free Standard Model with five parameters.
- Deleting the fermions gives Bosonic Electroweak with the same four parameters and no fermion fields.
- Setting the electroweak couplings to zero gives a free electroweak layer with massless and massive free vectors and free fermions.

Each limit is a directed boundary of the companion model rather than an independent category. Restoring $g_s$ and the eight gluons returns the five-parameter Yukawa-free Standard Model. Deleting the fermions gives Bosonic Electroweak with the same four electroweak parameters. Setting $g$ and $g_{\mathrm Y}$ to zero leaves a free layer of electroweak vectors and massless fermions. Restoring the Yukawa matrices instead deforms the companion continuously to the Electroweak Model with massive fermions, physical CKM mixing and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. The Yukawa deformation is a continuous parameter path, while the colour and fermion deletions are field deletions; keeping that distinction sharp avoids confusing this companion with the full Yukawa-free Standard Model.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [Electroweak Symmetry Breaking in the Yukawa-Free Standard Model: Vector Masses Without Fermion Masses](electroweak-symmetry-breaking-in-the-yukawa-free-standard-model-vector-masses-without-fermion-masses.html)
- [The CKM Matrix in the Yukawa-Free Standard Model: A Basis Artefact and No CP Phase](the-ckm-matrix-in-the-yukawa-free-standard-model-a-basis-artefact-and-no-cp-phase.html)
- [The Particular Cases of the Yukawa-Free Standard Model: Massless QCD+QED, Bosonic Electroweak and the Free Layer](the-particular-cases-of-the-yukawa-free-standard-model-massless-qcd-qed-bosonic-electroweak-and-the-free-layer.html)
- [The Massless QCD+QED Case: Six Massless Quarks, Three Charged Leptons and No Weak Sector](the-massless-qcd-qed-case-six-massless-quarks-three-charged-leptons-and-no-weak-sector.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are traceable to the colour deletion: the fermions remain massless and chiral (unlike Bosonic Electroweak, which deletes them), the electroweak gauge interactions remain, and colour survives only as an exact multiplicity degeneracy on quarks (unlike QCD+QED and the full category, where colour is gauged). Every statement about electroweak vector and Higgs masses matches the Electroweak Model and Bosonic Electroweak once the fermion-loop contributions to the electroweak beta functions are retained; pure QCD statements require restoring the gluons.

### Worked Checks

1. Verify the gauge group and the absence of gluons and colour.
2. Count the Weyl components: $15$ per generation including colour multiplicity and $45$ in total; the colour copies are degenerate because there is no colour gauge field.
3. Check the broken masses $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}v$.
4. Check that the parameter count is four and that no theta angle appears.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$; the field strengths are $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$; the scalar potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. The fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with colour multiplicity retained as an exact degeneracy on the quarks and no mass term. Any sign discrepancy in a draft can be traced to an overall sign in the covariant derivative, the sign of the structure-constant term in the $W$ field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the electroweak siblings.

### What Would Change the Answer

The answer would change if any of the defining specialisations were relaxed. Restoring $Y_{u},Y_{d},Y_{e}$ gives fermion masses, flavour mixing, a physical CP phase and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino and a neutrino Yukawa matrix enlarges the field list and introduces a PMNS matrix; adding a Majorana mass would go beyond the Dirac Standard Model and introduce lepton-number violation. Adding an axion would make $\theta_{\mathrm{QCD}}$ a dynamical field and introduce a new light pseudoscalar. Changing the scalar sector to a composite Higgs or adding extra generations, leptoquarks or dark sectors would add fields and parameters. Changing the gauge group to a different global form or adding a discrete theta term would change the classification of the topological sector. None of these deformations is part of the companion model as defined; each is a different effective theory or a different model, and this companion boundary is the four-parameter electroweak limit with no colour, while the five-parameter specialisation belongs to the full Yukawa-free Standard Model.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{Tr}(\tau_{a}\tau_{b})=2\delta_{ab}$ for the Pauli matrices with $T_{a}=\tau_{a}/2$, and the hypercharge normalisation $Y_H=1/2$ for the Higgs doublet; the $\mathrm{SU}(3)_c$ generator trace is absent because colour is not gauged, though the colour multiplicity three remains as a degeneracy on quarks. Third, the counting of degrees of freedom: massless vectors have two polarisations, massive vectors have three, a real scalar has one, and each Weyl component carries one helicity state; the $45$ Weyl components therefore give $90$ helicity states when particle and antiparticle are counted, and the massless-fermion thermal weights carry the Fermi factor $7/8$ relative to bosons. The theta angle is absent because there is no colour sector, and no axion is added. These conventions agree with the parent Standard Model, Electroweak Model and Bosonic Electroweak articles; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Gauge sector: electroweak group without colour — $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four gauge bosons and no gluons. Matter and parameters: massless chiral fermions and doublet — $45$ massless Weyl components and one doublet; four parameters $g,g_{\mathrm Y},v,m_h$. Restoring the Yukawa matrices deforms this companion limit to the Electroweak Model parent with massive fermions, physical CKM mixing once the quark masses are non-degenerate, and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$; restoring $g_s$ and the gluons returns the full Yukawa-free Standard Model. Deleting the fermions gives Bosonic Electroweak, deleting the electroweak couplings gives the free electroweak layer, and restoring the colour sector returns the full Yukawa-free Standard Model, with the parameter count changing according to the fields retained. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so the electroweak gauge beta functions keep the fermion-loop contributions $b_2=-19/6$ and $b_Y=41/6$ whenever the electroweak gauge group and matter are retained; there is no $b_3$ running because colour is not gauged. The covariant derivative and field strengths are $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$.

## Further Reading

- [Electroweak Symmetry Breaking in the Yukawa-Free Standard Model: Vector Masses Without Fermion Masses](electroweak-symmetry-breaking-in-the-yukawa-free-standard-model-vector-masses-without-fermion-masses.html). Sibling article in the same category.
- [The CKM Matrix in the Yukawa-Free Standard Model: A Basis Artefact and No CP Phase](the-ckm-matrix-in-the-yukawa-free-standard-model-a-basis-artefact-and-no-cp-phase.html). Sibling article in the same category.
- [The Particular Cases of the Yukawa-Free Standard Model: Massless QCD+QED, Bosonic Electroweak and the Free Layer](the-particular-cases-of-the-yukawa-free-standard-model-massless-qcd-qed-bosonic-electroweak-and-the-free-layer.html). Sibling article in the same category.
- [The Massless QCD+QED Case: Six Massless Quarks, Three Charged Leptons and No Weak Sector](the-massless-qcd-qed-case-six-massless-quarks-three-charged-leptons-and-no-weak-sector.html). Sibling article in the same category.
