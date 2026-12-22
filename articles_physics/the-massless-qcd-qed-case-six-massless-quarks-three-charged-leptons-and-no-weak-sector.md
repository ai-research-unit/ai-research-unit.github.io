# __The Massless QCD+QED Case: Six Massless Quarks, Three Charged Leptons and No Weak Sector__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-massless-qcd-qed-case-six-massless-quarks-three-charged-leptons-and-no-weak-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The claim.** The Massless QCD+QED case is the sectoral limit of the Yukawa-free Standard Model in which the weak bosons, the Higgs doublet and all weak interactions are deleted. It has gauge group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, eight massless gluons, one massless photon, six massless quark flavours and three massless charged leptons. Its parameters are $g_s$ and $e$; the theta angle is removed by chiral rephasing.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{QCD+QED}}^{(m_f=0)}
=-\frac14G_{A,\imath\jmath}G_{A,\imath\jmath}-\frac14F_{\imath\jmath}F_{\imath\jmath}
+\sum_{q=1}^6\bar q\,\mathbf D\,q+\sum_{\ell=e,\imath,\tau}\bar\ell\,\mathbf D\ell,
\quad g_s,e,\quad \theta_{\mathrm{QCD}}=0.\;}
$$

## Field Content and Coupling

The eight gluons carry colour, the photon couples with electric charge $eQ$; quarks are colour triplets and carry fractional electric charges $2/3$ and $-1/3$, charged leptons carry charge $-1$. There is no $W_{\pm},Z$, no Higgs, no weak charged or neutral current and no fermion mass. The gauge couplings are $g_s$ and $e$; the theta term is a total derivative removed by an axial rephasing of the massless quarks. The theory is vector-like with respect to QED and QCD after summing the two chiralities of each massless fermion, so the local gauge anomalies cancel; the global chiral symmetry is broken spontaneously to give $35$ massless Goldstones.

## Chiral and Confining Dynamics

At high energy quarks and gluons are asymptotically free, with $b_3=-7$ for six flavours. At low energy QCD confines and the chiral condensate breaks $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R\to\mathrm{SU}(6)_V$, producing $35$ massless Goldstone bosons in the massless chiral Lagrangian. The photon remains massless; QED with massless charged fermions has infrared divergences requiring inclusive observables. There is no weak sector, no Fermi interaction, no $h\bar ff$ coupling and no electroweak scale.

## Checks

1. Eight gluons, one photon, six massless quarks and three charged leptons.
2. Couplings $g_s$ and $e$; theta removed by chiral rephasing.
3. Anomalies cancel; $35$ massless QCD Goldstones.
4. No weak bosons, no Higgs, no fermion mass.
5. $b_3=-7$ for six massless flavours.

## Summary

Massless QCD+QED is the weak-sector-free limit of the Yukawa-free Standard Model. It keeps the colour and electromagnetic gauge fields and the massless quarks and charged leptons, with couplings $g_s$ and $e$.

The theta angle is unphysical and removable; QCD confines and chiral symmetry breaking gives $35$ massless Goldstones.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_{\imath}$ | Covariant derivative, $\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ieQA_{\imath}$ |
| $Y_{u},Y_{d},Y_{e}$ | Yukawa matrices, all set to zero |
| $g_s,e$ | Strong and electromagnetic couplings; no weak couplings |
| $42$ | Massless Weyl components: six quark flavours with colour plus three charged leptons |
| $v,m_h$ | Absent in this limit; no Higgs or electroweak scale |

## Extended Review: Derivation, Limits, and Consistency

**The result at equation level.** The massless QCD+QED case keeps the colour and electromagnetic gauge fields, six massless quark flavours and three massless charged leptons; it has couplings $g_s$ and $e$, no weak bosons or Higgs, and theta removed by chiral rephasing. The load-bearing equation is reproduced here to fix signs, normalisations and index placement:

$$
\boxed{\;
\mathcal L_{\mathrm{QCD+QED}}^{(m_f=0)}
=-\frac14G_{A,\imath\jmath}G_{A,\imath\jmath}-\frac14F_{\imath\jmath}F_{\imath\jmath}
+\sum_{q=1}^6\bar q\,\mathbf D\,q+\sum_{\ell=e,\imath,\tau}\bar\ell\,\mathbf D\ell,
\quad g_s,e,\quad \theta_{\mathrm{QCD}}=0.\;}
$$

In this review the derivation is separated from the result: first the logical steps that force the statement, then the census of fields and parameters, then the consistency audit, then the limits that connect the article to its neighbours, and finally the checks a reader can repeat. The purpose is not to add assumptions but to make the existing statement auditable. Every symbol below has the meaning assigned in the Summary of Notation of the full article; the covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ieQA_{\imath}$ with no weak connections, and the sign convention is the one declared in the parent Standard Model articles, so every covariant derivative and field strength in this limit has the same sign as in the QCD+QED sibling. No dimensionful number survives because the Original Planck Units make every ratio implicit in the letter.

### Derivation in Steps

The statement of this article follows from the field content, the gauge group and the dimension-four census. The steps below make the chain explicit; each step is a finite algebraic or counting operation, not an appeal to a dynamical approximation.

1. Delete the weak bosons $W_{\pm},Z$, the Higgs doublet and all weak interactions from the Yukawa-free Standard Model.
2. Keep the eight gluons and the photon with gauge group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ and couplings $g_s$ and $e$, with $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$ inherited from the parent.
3. Keep six massless quark flavours in colour triplets and three massless charged leptons; all quarks and leptons have zero mass because the Yukawa matrices are zero.
4. Check local anomaly cancellation: the theory is vector-like with respect to QCD and QED after summing chiralities, and the massless quark chiral symmetry is broken spontaneously to give $35$ Goldstones.
5. Remove the theta angle by an axial rephasing of the massless quarks; the theta term is a total derivative.
6. Verify the beta function $b_3=-7$ for six massless flavours and the QED running with three charged leptons and six quarks, with no weak contribution.

The order of the steps matters. One first fixes the representations and the symmetry group, because those determine which local operators are allowed. One then writes all independent dimension-four operators invariant under the group, with the fermion content kept chiral and massless. One separates the classical density from the quantum gauge-fixed action: gauge-fixing and ghost terms are not physical and do not enter the census of parameters. One checks that the parameter count is exactly the number of independent coefficients in the allowed operator list, with derived scales such as $\Lambda_{\mathrm{QCD}}$, the vacuum value $v$ where appropriate, and group constants such as $N_c=3$ and $C_F=4/3$ excluded from the count. Finally one verifies that setting all interactions to zero, or deleting the appropriate fields, reproduces the stated particular cases. This is the same procedure used in the QCD, QED, QCD+QED, Electroweak Model and Bosonic Electroweak categories, so the conventions and the counting rules agree across categories.

### The Census and the Parameter Ledger

For the massless QCD+QED case, the field content is the colour and electromagnetic sector with the weak bosons, Higgs and weak interactions deleted: nine gauge bosons (eight gluons $G_{A}$ and the photon $A$), six massless quark flavours in colour triplets and three massless charged leptons, with no scalar doublet. The Yukawa matrices vanish and all fermions are massless, so no fermion mass term and no $h\bar ff$ vertex can appear. There is no electroweak symmetry breaking and no Higgs; the photon and gluons are massless, and the two parameters are $g_s$ and $e$. The theta angle is removed by chiral rephasing and no weak mixing angle appears.

The table below records the census of this sectoral limit.

| item | count | comment |
|---|---:|---|
| gauge bosons | $9$ | $8$ gluons and one photon; no $W_{1},W_{2},W_{3},B$ |
| massless fermions | $42$ Weyl | six quark flavours with colour ($36$) and three charged leptons ($6$) |
| scalar doublets | $0$ | Higgs and weak sector deleted |
| physical parameters | $2$ | $g_s,e$ |
| Yukawa matrices | $0$ | all fermion masses vanish |
| theta angle | removed | chiral rephasing of massless quarks |

The load-bearing facts specific to this article are:

- The gauge group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ with eight massless gluons and one massless photon; the couplings are $g_s$ and $e$.
- The matter content is six massless quark flavours and three massless charged leptons; there is no $W,Z$, no Higgs and no weak interaction.
- The theta angle is removed by chiral rephasing of the massless quarks, so no strong CP phase appears.
- QCD confines and chiral symmetry breaking gives $35$ massless Goldstones; the one-loop QCD coefficient is $b_3=-7$.
- QED with massless charged fermions has infrared divergences requiring inclusive observables; there is no weak sector and no electroweak scale.

Two counting checks eliminate the usual ambiguities. First, the continuous parameters are $g_s$ and $e$: the strong and electromagnetic couplings. There is no weak mixing angle, no Higgs mass and no electroweak scale because the weak bosons and Higgs are deleted; the QCD scale $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation and is not independent. Second, the angle $\theta_{\mathrm{QCD}}$ multiplies a total derivative and is removed by an axial rephasing of the massless quarks, so no physical theta angle appears; the CKM matrix is absent with the weak sector. Neither an axion nor a right-handed neutrino is added; adding either would enlarge the field list and change the low-energy spectrum.

### Consistency Audit

The following audit is the shortest complete check that this article is consistent with the parent Standard Model and with the neighbouring categories.

| check | what is verified | result |
|---|---|---|
| field content | gauge bosons, Weyl components, scalar doublet | $9$ gauge bosons (8 gluons + photon), $42$ massless Weyl components, no scalar doublet |
| Yukawa sector | all Yukawa matrices set to zero | $Y_{u}=Y_{d}=Y_{e}=0$; no fermion mass and no $h\bar ff$ vertex |
| parameter count | independent continuous parameters | two: $g_s,e$ |
| quantum consistency | anomalies and Ward identities | vector-like after summing chiralities, so local gauge anomalies cancel; BRST/Slavnov–Taylor identities hold |
| limits | deformations to parents and neighbours | restoring weak sector and Higgs gives the full Yukawa-free Standard Model; this limit has two couplings |
| field content | massless QCD+QED sector | eight gluons, photon, six massless quarks, three charged leptons |
| parameters and theta | couplings and chiral symmetry | two couplings $g_s,e$; theta removed; $35$ massless Goldstones; $b_3=-7$ |

The audit is not a repetition of the summary: each row tests a different risk. The field-content row catches a spurious weak boson, Higgs or scalar doublet; it fixes eight gluons, one photon, six massless quarks and three charged leptons. The Yukawa row catches a fermion mass term, which would break the exact massless chiral limit. The parameter row checks that only $g_s$ and $e$ are counted and that $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation rather than being independent. The quantum row checks that the theory is vector-like after summing chiralities, so the local gauge anomalies cancel without a Witten test. The limits row checks that restoring the weak bosons and Higgs returns the full five-parameter Yukawa-free Standard Model, and that $g_s\to0$ gives massless QED with the same charged matter. None of the rows requires an assumption beyond $Y_{u}=Y_{d}=Y_{e}=0$ and the weak-sector-free field content.

### Limits and Degenerations

- Restoring the weak bosons, Higgs and weak interactions returns the full Yukawa-free Standard Model.
- Restoring quark masses gives massive quarks and explicit chiral symmetry breaking; restoring lepton masses gives charged-lepton thresholds.
- Taking $g_s\to0$ leaves massless QED with three charged leptons and six quark flavours.

Each limit is a directed boundary of the massless QCD+QED case rather than an independent model. Restoring the weak bosons, the Higgs doublet and all weak interactions returns the five-parameter Yukawa-free Standard Model. Turning on quark masses breaks chiral symmetry explicitly and gives massive quarks and massive Goldstones; turning on charged-lepton masses gives charged-lepton thresholds. Taking $g_s\to0$ leaves massless QED with three massless charged leptons and six quark flavours with colour degeneracies. Restoring the weak sector and then the Yukawa matrices recovers the Standard Model parent with physical CKM mixing and the top-Yukawa terms in $\beta_\lambda$. The weak-sector deletion is a field deletion, not a change of the Yukawa matrices.

### Relation to the Rest of the Category

The following internal articles supply the definitions and surrounding results used here:

- [The Low-Energy Limit of the Yukawa-Free Standard Model: QCD+QED with Massless Quarks and the Chiral Lagrangian](the-low-energy-limit-of-the-yukawa-free-standard-model-qcd-qed-with-massless-quarks-and-the-chiral-lagrangian.html)
- [The Particular Cases of the Yukawa-Free Standard Model: Massless QCD+QED, Bosonic Electroweak and the Free Layer](the-particular-cases-of-the-yukawa-free-standard-model-massless-qcd-qed-bosonic-electroweak-and-the-free-layer.html)
- [The Yukawa-Free Electroweak Model: One Doublet, Three Generations and No Colour](the-yukawa-free-electroweak-model-one-doublet-three-generations-and-no-colour.html)
- [The Strong-Coupling Corner of the Yukawa-Free Standard Model: QCD Confinement and the Massless Quark Limit](the-strong-coupling-corner-of-the-yukawa-free-standard-model-qcd-confinement-and-the-massless-quark-limit.html)

Within the 21-slot architecture this article plays its declared role: it presupposes the preceding slots (Origin, Fields and Representations, Density and Action, Field Equation, Solutions) and supplies the input to the following slots (Promotion, Chain, Diagram and Cross Section, Regulator and Subtraction, One-Loop Coefficient, Effective Theory, Gauge Promotion and Axioms, Fluid and Thermodynamic equations, Informational Sector, Neighbours, Particular Cases, Approximations). The architecture is common to every category, so the same slot in the Bosonic Electroweak, Electroweak Model and QCD+QED categories can be read side by side. The physics differences are traceable to the weak-sector deletion: colour and electromagnetic gauge interactions remain (unlike the Free Layer, which deletes them), the weak bosons and Higgs are absent, and the fermions remain massless and chiral. Every statement about pure gauge dynamics with massless quarks therefore matches QCD+QED, while electroweak mass statements require restoring the deleted weak sector.

### Worked Checks

1. Verify the gauge group and field content: eight gluons, one photon, six massless quarks, three massless charged leptons.
2. Check anomaly cancellation and the theta removal by chiral rephasing.
3. Check the Goldstone count $35$ from $\mathrm{SU}(6)_L\times\mathrm{SU}(6)_R\to\mathrm{SU}(6)_V$.
4. Check $b_3=-7$ for six massless flavours and the absence of any weak or Higgs parameter.

A reader can repeat each check with the stated conventions. The covariant derivative is $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ieQA_{\imath}$; the field strengths are $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$ and $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$. There is no scalar doublet, no Higgs potential and no weak field strength; the fermion kinetic term is $\sum_f\bar\psi_f iD\!\!\!/\psi_f$ with colour on quarks and electric charge $Q$ on all charged fermions, and no mass term. Any sign discrepancy in a draft can be traced to an overall sign in the covariant derivative, the sign of the structure-constant term in the gluon field strength, or the mostly-minus metric sign on summed Lorentz pairs; the convention stated here is the one used across the parent Standard Model and the QCD+QED siblings.

### What Would Change the Answer

The answer would change if the weak sector or the masslessness of the fermions were relaxed. Restoring the weak bosons, the Higgs doublet and the weak interactions returns the full Yukawa-free Standard Model; restoring the Yukawa matrices there gives the Standard Model parent with massive fermions, physical CKM mixing, a physical theta angle and top-Yukawa terms in the quartic beta function. Adding a right-handed neutrino or an axion would enlarge the field list or change the strong CP solution. Extra generations, leptoquarks, dark sectors or a different global form of the gauge group would change the spectrum or the topological classification. None of these deformations is part of this QCD+QED case, whose boundary is two parameters $g_s$ and $e$, six massless quarks, three massless charged leptons, no weak sector and no Higgs.

### Sign, Factor and Convention Notes

Three conventions are load-bearing and are stated once here so that they are not re-derived inconsistently in different slots. First, the metric and index rule: every summed index is written low and $\sum_{\imath} X_{\imath} Y_{\imath}=-X\cdot Y$; a reader comparing with a mostly-minus component text finds a sign on summed pairs and the same physics. Second, the generators: $\mathrm{Tr}(T_{A}T_{B})=\frac12\delta_{AB}$ in the fundamental of $\mathrm{SU}(3)_c$ and $Q$ is the $\mathrm{U}(1)_{\mathrm{em}}$ charge; there is no $\mathrm{SU}(2)_L$ generator or hypercharge normalisation in this weak-sector-free limit. Third, the counting of degrees of freedom: the nine massless gauge bosons have two polarisations each, the six quark flavours with colour and the three charged leptons give $42$ massless Weyl components and $84$ helicity states, and the massless-fermion thermal weights carry the Fermi factor $7/8$. The theta angle is $\theta_{\mathrm{QCD}}g_s^2G\tilde G/(32\pi^2)$ with $\tilde G_{A,\imath\jmath}=\frac12\sum_{\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}G_{A,\rho\sigma}$ and is removed by chiral rephasing of the massless quarks. These conventions agree with the parent Standard Model and the QCD+QED sibling; no article in the category declares an alternative.

### Cross-Checks Against the Parent and Siblings

The audit stated above pairs with the parent and the neighbouring categories without changing the field content. For this slot the load-bearing checks are: Field content: massless QCD+QED sector — eight gluons, photon, six massless quarks, three charged leptons. Parameters and theta: couplings and chiral symmetry — two couplings $g_s,e$; theta removed; $35$ massless Goldstones; $b_3=-7$. Restoring the weak bosons, the Higgs doublet and the weak interactions returns the full Yukawa-free Standard Model; restoring the Yukawa matrices there deforms it to the Standard Model parent with $m_f=y_fv/\sqrt2$, physical CKM mixing and the top-Yukawa terms $12\lambda y_t^2-6y_t^4$ in $\beta_\lambda$. This QCD+QED case is itself the weak-sector deletion; setting $g_s\to0$ leaves massless QED with the same charged matter, and deleting every interaction gives the Free Layer. In every comparison the massless chiral fermions remain present unless the boundary explicitly deletes them, so the QCD beta function keeps the fermion-loop contribution $b_3=-7$ and the QED running keeps the charged-fermion loops whenever the corresponding gauge group and matter are retained; the weak coefficients $b_2$ and $b_Y$ do not apply because the weak sector is deleted. The covariant derivative and field strengths are $D_{\imath}=\partial_{\imath}-ig_sT_{A}G_{A,\imath}-ieQA_{\imath}$, $G_{A,\imath\jmath}=\partial_{\imath} G_{A,\jmath}-\partial_{\jmath} G_{A,\imath}+g_sf_{ABC}G_{B,\imath} G_{C,\jmath}$ and $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$.

## Further Reading

- [The Low-Energy Limit of the Yukawa-Free Standard Model: QCD+QED with Massless Quarks and the Chiral Lagrangian](the-low-energy-limit-of-the-yukawa-free-standard-model-qcd-qed-with-massless-quarks-and-the-chiral-lagrangian.html). Sibling article in the same category.
- [The Particular Cases of the Yukawa-Free Standard Model: Massless QCD+QED, Bosonic Electroweak and the Free Layer](the-particular-cases-of-the-yukawa-free-standard-model-massless-qcd-qed-bosonic-electroweak-and-the-free-layer.html). Sibling article in the same category.
- [The Yukawa-Free Electroweak Model: One Doublet, Three Generations and No Colour](the-yukawa-free-electroweak-model-one-doublet-three-generations-and-no-colour.html). Sibling article in the same category.
- [The Strong-Coupling Corner of the Yukawa-Free Standard Model: QCD Confinement and the Massless Quark Limit](the-strong-coupling-corner-of-the-yukawa-free-standard-model-qcd-confinement-and-the-massless-quark-limit.html). Sibling article in the same category.
