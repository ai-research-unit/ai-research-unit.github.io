# __The Field Equations of the Yukawa-Free Standard Model: Yang-Mills, Massless Dirac and Klein-Gordon__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-field-equations-of-the-yukawa-free-standard-model-yang-mills-massless-dirac-and-klein-gordon_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** The field equations are Yang–Mills equations for gluons and weak bosons, Maxwell/Proca for the neutral vectors, the massless Dirac equation for all fermions and the gauged Klein–Gordon equation for the doublet. No Yukawa source or fermion mass appears.

**The answer.**

$$
\boxed{\;
D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath},\quad
D_{\imath} W_{a,\imath\jmath}=gj_{a,\jmath},\quad
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}j_{Y,\jmath},\quad
\mathbf D\psi_f=0,\quad
D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0.\;}
$$

## Gauge Equations and Currents

The currents are

$$
j_{A,\jmath}=\sum_q\bar q\mathbf{g}_{\jmath} T_{A}q,\quad
j_{a,\jmath}=\sum_f\bar f\mathbf{g}_{\jmath}\frac{\tau_{a}}{2}f+j_{\mathrm{scalar},a,\jmath},\quad
j_{Y,\jmath}=\sum_fY_f\bar f\mathbf{g}_{\jmath} f+j_{Y,\mathrm{scalar},\jmath},
$$

with

$$
j_{\mathrm{scalar},a,\jmath}=i\Bigl[H^\dagger\frac{\tau_{a}}{2}D_{\jmath} H-(D_{\jmath} H)^\dagger\frac{\tau_{a}}{2}H\Bigr],\quad
j_{Y,\mathrm{scalar},\jmath}=i\frac12\bigl[H^\dagger D_{\jmath} H-(D_{\jmath} H)^\dagger H\bigr].
$$

Covariant conservation follows from the Bianchi identities and equations; temporal components are Gauss constraints.

## Broken, Fermion and Scalar Equations

After breaking the photon obeys $\partial_{\imath} F_{\imath\jmath}=ej_{\mathrm{em},\jmath}$; massive vectors obey Proca equations

$$
\partial_{\imath} Z_{\imath\jmath}+M_Z^2Z_{\jmath}=j_{Z,\jmath},\qquad
D_{\imath} W_{\pm,\imath\jmath}+M_W^2W_{\pm,\jmath}=j_{W,\pm,\jmath}.
$$

Every Weyl component obeys $\mathbf D\psi_f=0$ with no mass or Yukawa coupling. The scalar equation is

$$
D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0.
$$

Around $H=(0,(v+h)/\sqrt2)^T$ it gives $(\partial^2+m_h^2)h=0$, $m_h^2=2\lambda v^2$; three Goldstone directions supply longitudinal vector modes.

## Checks

1. Gauge equations follow from varying curvature squares.
2. Currents include fermion and scalar contributions.
3. Fermion equation massless and chirally invariant.
4. Scalar equation gives $m_h^2=2\lambda v^2$.
5. Broken $W,Z$ obey Proca; photon Maxwell; gluons Yang–Mills.
6. No Yukawa source.

## Summary

The field equations are the Standard Model equations with Yukawa coupling zero. Gauge equations contain fermion and scalar currents; fermion equations are massless Dirac; the scalar equation is gauged Klein–Gordon with the doublet potential.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g_s,g,g_{\mathrm Y}$ | Gauge couplings of $\mathrm{SU}(3)_c,\mathrm{SU}(2)_L,\mathrm{U}(1)_Y$ |
| $45$ | Massless Weyl components over three chiral generations with colour |
| $v,m_h$ | Vacuum value and Higgs mass; five parameters with the three gauge couplings |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** The field equations are Yang–Mills equations for gluons and weak bosons, Maxwell/Proca equations for the neutral vectors, the massless Dirac equation for all fermions and the gauged Klein–Gordon equation for the doublet; no Yukawa source or fermion mass appears. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath},\quad
D_{\imath} W_{a,\imath\jmath}=gj_{a,\jmath},\quad
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}j_{Y,\jmath},\quad
\mathbf D\psi_f=0,\quad
D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0.\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$ with the sign convention declared in the parent Standard Model articles, so every covariant derivative and field strength in this category has the same sign as in the electroweak and QCD+QED siblings. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. Vary the action with respect to $G_{A,\imath}$ to obtain $D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath}$ with colour current $j_{A,\jmath}=\bar q\mathbf (g^{-1})_{\jmath} T_{A}q$; the covariant divergence includes the $f_{ABC}$ term.
2. Vary with respect to $W_{a,\imath}$ and $B_{\imath}$ to obtain the weak and hypercharge equations; in the broken phase the neutral system reduces to Maxwell for the photon and Proca for the $Z$.
3. Vary with respect to the fermion fields to obtain the massless Dirac equation $\mathbf D\psi_f=0$, with the covariant derivative in the appropriate representation and no mass term.
4. Vary with respect to $H^\dagger$ to obtain $D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0$; in the broken phase the radial mode obeys $(\partial^2+m_h^2)h=0$.
5. Check the Bianchi identities $D_{\imath}\tilde G_{A,\imath\jmath}=0$ and the weak counterpart, which follow from the curvature definitions.
6. Check current conservation: colour and electromagnetic currents are covariantly conserved and the total energy-momentum tensor is conserved.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as $\Lambda_{\mathrm{QCD}}$, the vacuum value $v$ where appropriate, and group constants such as $N_c=3$ and $C_F=4/3$ excluded from the count. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the field equations of the Yukawa-free Standard Model, the field content is fixed once and for all by the Standard Model list: twelve gauge bosons (eight gluons $G_{A}$, $W_{1},W_{2},W_{3}$ and $B$), three chiral generations of Weyl fermions with colour multiplicity where applicable, giving $45$ massless Weyl components, and one complex scalar doublet $H$. The Yukawa matrices are zero, $Y_{u}=Y_{d}=Y_{e}=0$, so no fermion mass term and no $h\bar ff$ vertex is present. The electroweak breaking still gives $v=\sqrt{\mu^2/\lambda}$, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $m_h=\sqrt{2\lambda}\,v$; the photon and the gluons stay massless. The field equations involve $g_s,g,g_{\mathrm Y},\mu^2,\lambda$ (or $g_s,g,g_{\mathrm Y},v,m_h$ in the broken phase); no fermion mass term and no theta term appears.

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

- The Yang–Mills equation is $D_{\imath} G_{A,\imath\jmath}=g_sj_{A,\jmath}$ with $D_{\imath} G_{A,\imath\jmath}=\partial_{\imath} G_{A,\imath\jmath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$.
- The massless Dirac equation is $i\gamma_{\imath} D_{\imath}\psi_f=0$ with $D_{\imath}$ in the appropriate colour, weak and hypercharge representation; there is no mass term.
- The scalar equation is $D_{\imath} D_{\imath} H-\mu^2H+2\lambda(H^\dagger H)H=0$; the vacuum satisfies $H^\dagger H=v^2/2$ with $v^2=\mu^2/\lambda$.
- In the broken phase the equations are Maxwell for $A_{\imath}$, Proca for $Z_{\imath}$ and $W_{\pm,\imath}$, and Yang–Mills for the massless gluons.
- The absence of Yukawa terms means there is no fermion mass source in the Dirac equation and no $h\bar ff$ source in the scalar equation.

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
| field equations | gauge, fermion and scalar sectors | Yang–Mills with colour current, Maxwell/Proca for neutral vectors, massless Dirac and gauged Klein–Gordon |
| sources | fermion current and scalar potential | no fermion mass source and no Yukawa source; scalar source is $\mu^2H-2\lambda(H^\dagger H)H$ |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a deletion of fermions that would turn the category into Bosonic Electroweak. The Yukawa row catches a spurious mass term or $h\bar ff$ coupling. The parameter row catches a derived scale counted as independent or a removable angle retained as physical. The quantum row catches an anomaly obstruction: because the chiral fermion content is unchanged from the Standard Model, the local anomaly sums vanish generation by generation, and the number of $\mathrm{SU}(2)_L$ doublets is twelve (colour included), so the Witten global anomaly is absent. The limits row catches a mismatch with the siblings: the category is a parameter specialisation, not a field deletion, and it must reduce to QCD+QED when the weak sector is decoupled and to the free layer when all couplings are deleted. None of the rows requires an assumption beyond the definition $Y_{u}=Y_{d}=Y_{e}=0$ and the standard field content.

### Limits and Degenerations

- Restoring the Yukawa matrices adds $m_f$ to the Dirac equation and $h\bar ff$ terms to the scalar equation; the gauge equations are unchanged in structure.
- Deleting the weak and scalar fields leaves the QCD+QED equations: Yang–Mills with colour current, Maxwell with electric current, and massless Dirac for quarks and charged leptons.
- Setting all couplings to zero leaves the free equations $\partial_{\imath} F_{\imath\jmath}=0$, $\partial^2H=0$ and $i\partial\!\!\!/\psi=0$.

Each limit is a directed boundary of the category rather than an independent model. Turning a Yukawa matrix on deforms the category continuously back to the Standard Model: the fermion mass $m_f=y_fv/\sqrt2$ becomes nonzero, the $h\bar ff$ vertex turns on, the CKM matrix becomes physical once both quark Yukawa matrices are nonzero, the theta angle becomes physical once all quark masses are nonzero, and the top-Yukawa contributions $-6y_t^4+12\lambda y_t^2$ reappear in the Higgs quartic beta function. Deleting the weak sector instead gives massless QCD+QED; deleting colour gauge dynamics gives the Yukawa-free Electroweak Model; deleting all fermions gives Bosonic Electroweak; deleting every coupling gives the Free Layer. These operations are not all of the same type: the Yukawa deformation is a continuous parameter path, while the others are field or interaction deletions. Keeping that distinction sharp avoids the error of describing the category as a bosonic theory or as a free theory.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [The Complete Lagrangian Density of the Yukawa-Free Standard Model](the-complete-lagrangian-density-of-the-yukawa-free-standard-model.html)
- [The Solutions of the Yukawa-Free Standard Model: W and Z Bosons, the Doublet and Massless Chiral Fermions](the-solutions-of-the-yukawa-free-standard-model-w-and-z-bosons-the-doublet-and-massless-chiral-fermions.html)
- [The Regulator and the Subtraction of the Yukawa-Free Standard Model: Gauge Fixing, Slavnov-Taylor Identities and Counterterms](the-regulator-and-the-subtraction-of-the-yukawa-free-standard-model-gauge-fixing-slavnov-taylor-identities-and-counterterms.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are always traceable to two rules: fermions remain massless and chiral (unlike Bosonic Electroweak, which deletes them), and all gauge interactions remain (unlike the Free Layer, which deletes them). Every statement about pure gauge dynamics with massless quarks therefore matches QCD+QED, and every statement about vector and Higgs masses matches the Electroweak Model and Bosonic Electroweak once the fermion-loop contributions to gauge beta functions are retained.

### Worked Checks

1. Verify the covariant divergence: $D_{\imath} G_{A,\imath\jmath}$ includes the $g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$ term required for gauge covariance.
2. Verify the scalar equation sign: varying $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ gives $-\mu^2H+2\lambda(H^\dagger H)H$, so the vacuum has $v^2=\mu^2/\lambda$.
3. Verify that the fermion equation is massless: the operator has one derivative and no constant-term mass matrix; the propagator is $i k\!\!\!/(k^2+i\epsilon)$.
4. Verify the Bianchi identity $D_{\imath}\tilde G_{A,\imath\jmath}=0$, which holds identically for the defined curvature.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$; the field strengths are $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$; the scalar potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. The fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with the colour index contracted on quarks and no mass term. Any sign discrepancy in a draft can be traced to one of three places: an overall sign in the covariant derivative, the sign of the structure-constant term in the field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the electroweak siblings.

### What Would Change the Answer

The answer would change if any of the defining specialisations were relaxed. Restoring $Y_{u},Y_{d},Y_{e}$ gives fermion masses, flavour mixing, a physical CP phase and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino and a neutrino Yukawa matrix enlarges the field list and introduces a PMNS matrix; adding a Majorana mass would go beyond the Dirac Standard Model and introduce lepton-number violation. Adding an axion would make $\theta_{\mathrm{QCD}}$ a dynamical field and introduce a new light pseudoscalar. Changing the scalar sector to a composite Higgs or adding extra generations, leptoquarks or dark sectors would add fields and parameters. Changing the gauge group to a different global form or adding a discrete theta term would change the classification of the topological sector. None of these deformations is part of the category as defined; each is a different effective theory or a different model, and the category boundary is exactly the five-parameter specialisation with the field content of the Standard Model and all Yukawa matrices zero.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath}\varepsilon_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{tr}(T_{A}T_{B})=\frac12\delta_{AB}$ in the fundamental of $\mathrm{SU}(3)_c$, $\mathrm{tr}(\tau_{a}\tau_{b})=2\delta_{ab}$ for the Pauli matrices with $T_{a}=\tau_{a}/2$, and the hypercharge normalisation $Y_H=1/2$ for the Higgs doublet; these fix the normalisations of the curvature squares and of the gauge vertices. Third, the counting of degrees of freedom: massless vectors have two polarisations, massive vectors have three, a real scalar has one, and each Weyl component carries one helicity state; the $45$ Weyl components therefore give $90$ helicity states when particle and antiparticle are counted, and the massless-fermion thermal weights carry the Fermi factor $7/8$ relative to bosons. The theta angle, where mentioned for comparison with the massive-quark parent, is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$ with $\tilde G_{A,\imath\jmath}=\frac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{A,\rho\sigma}$; in this category the angle is removed by chiral rephasing because the quarks are massless. These conventions agree with the Standard Model, Electroweak Model, Bosonic Electroweak and QCD+QED articles; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Field equations: gauge, fermion and scalar sectors — Yang–Mills with colour current, Maxwell/Proca for neutral vectors, massless Dirac and gauged Klein–Gordon. Sources: fermion current and scalar potential — no fermion mass source and no Yukawa source; scalar source is $\mu^2H-2\lambda(H^\dagger H)H$. Restoring $Y_{u},Y_{d},Y_{e}$ deforms the category continuously to the Standard Model parent, with $m_f=y_fv/\sqrt2$, physical CKM mixing once the quark masses are non-degenerate, and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. Deleting fields or interactions gives the Bosonic Electroweak, massless QCD+QED, Yukawa-free Electroweak and Free Layer boundaries described above, with the parameter count changed according to the deleted content. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so gauge beta functions keep the fermion-loop contributions $b_3=-7$, $b_2=-19/6$ and $b_Y=41/6$ whenever the corresponding gauge group and matter are retained. The covariant derivative and field strengths are the same as in the parent and siblings: $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$, $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$, $W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$ and $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$.

## Further Reading

- [The Complete Lagrangian Density of the Yukawa-Free Standard Model](the-complete-lagrangian-density-of-the-yukawa-free-standard-model.html). Sibling article in the same category.
- [The Solutions of the Yukawa-Free Standard Model: W and Z Bosons, the Doublet and Massless Chiral Fermions](the-solutions-of-the-yukawa-free-standard-model-w-and-z-bosons-the-doublet-and-massless-chiral-fermions.html). Sibling article in the same category.
- [The Regulator and the Subtraction of the Yukawa-Free Standard Model: Gauge Fixing, Slavnov-Taylor Identities and Counterterms](the-regulator-and-the-subtraction-of-the-yukawa-free-standard-model-gauge-fixing-slavnov-taylor-identities-and-counterterms.html). Sibling article in the same category.
