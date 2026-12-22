# __The Neighbouring Objects of the Bosonic Electroweak Model: Electroweak Model, Charged Proca and the Higgs Sector__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-neighbouring-objects-of-the-bosonic-electroweak-model-electroweak-model-charged-proca-and-the-higgs-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak model sits between three neighbouring objects: the full Electroweak Model, which adds spin-half fields, Yukawa couplings and mixing; the charged Proca case, which deletes the $Z$ and the scalar doublet and keeps $W_{\pm}$ coupled to the photon; and the Higgs sector, which keeps one real scalar with no gauge fields. The three are obtained by deleting different rows of the four-parameter bosonic model or adding rows back to it.

**The answer.**

| Object | Gauge fields | Scalar | Spin-half | Parameters | Complete? |
|---|---|---|---|---:|---|
| Electroweak Model | $W_{1},W_{2},W_{3},B$ | one doublet | twelve species | $17$ | yes |
| Bosonic electroweak (this category) | $W_{1},W_{2},W_{3},B$ | one doublet | none | $4$ | yes |
| Charged Proca | $W_{\pm},A$ | none | none | $2$ | no (cutoff) |
| Higgs sector | none | one real scalar | none | $2$ | yes |

The bosonic electroweak model is the parent Electroweak Model with the spin-half block and the Yukawa/mixing/colour rows deleted; the charged Proca case is the bosonic model with the neutral $Z$ and the scalar doublet deleted; the Higgs sector is the bosonic model with all gauge connections deleted.

## The Electroweak Model

The parent Electroweak Model has the same four gauge connections and the same scalar doublet, plus twelve spin-half species with colour multiplicity three on quarks, Yukawa matrices, fermion masses, CKM mixing and the electroweak gauge anomalies. Its parameter count is $17$: the four bosonic parameters $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$), nine fermion masses and four CKM parameters. The anomaly cancellation conditions of [the gauge identity article](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html) are non-empty because of the chiral fermions.

Deleting the spin-half fields, the Yukawa block, the mixing matrices and the colour multiplicity removes $13$ parameters and all anomaly sums, leaving the bosonic model with four parameters. The Standard Model itself remains intact: its complete Lagrangian, including the fermion and Yukawa terms, is the parent and is not modified by this category.

## The Charged Proca Case

The charged Proca case keeps the charged vector pair $W_{\pm}$ coupled to the electromagnetic field $A$ and deletes the neutral $Z$, the scalar doublet and the Higgs. Its density is

$$
\mathcal L_{\mathrm{Proca}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+ieA_{\imath}\bigl(W_{+,\jmath} W_{-,\jmath\imath}-W_{-,\jmath} W_{+,\jmath\imath}\bigr)+\cdots
$$

with the $AWW$ and $AAWW$ minimal-coupling terms. The parameters reduce to $e$ and $M_W$ (plus the normalization of the self-coupling fixed by the charge). The mass term is added by hand and breaks gauge invariance; the longitudinal $W$ mode has no Goldstone or Higgs partner, so tree-level unitarity fails above $M_W$. The case is an effective theory with cutoff $\Lambda\lesssim M_W$, not a complete quantum theory.

The Proca case is obtained from the bosonic electroweak model by deleting the neutral $Z$, the scalar doublet and the Higgs; the photon remains and the $W_{\pm}$ stay massive. There is no colour and no spin-half field in either model.

## The Higgs Sector

The Higgs sector keeps one real scalar $h$ with

$$
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4,
$$

with parameters $m_h$ and $v$ (or $m_h$ and $\lambda=m_h^2/(2v^2)$). It has no gauge connections, no Goldstones, no spin-half fields and no colour. The model is renormalisable and the potential is bounded below for $\lambda>0$. It is obtained from the bosonic electroweak model by deleting all four gauge connections and taking the scalar doublet to its real neutral component; the three Goldstones and the gauge fields disappear together.

## How the Neighbours Sit

The four objects form a small lattice of deletions:

- **Electroweak Model $\to$ Bosonic electroweak:** delete the spin-half sector, Yukawa block, fermion masses, mixing and colour multiplicity; parameters $17\to4$; no anomaly sums remain.
- **Bosonic electroweak $\to$ Charged Proca:** delete the $Z$ and the scalar doublet (hence the Higgs and Goldstones); parameters $4\to2$; gauge invariance broken, cutoff required.
- **Bosonic electroweak $\to$ Higgs sector:** delete all gauge fields; parameters $4\to2$ (the gauge couplings disappear); renormalisable single scalar.
- **Electroweak Model $\to$ Charged Proca / Higgs sector:** the corresponding deletions applied to the parent, with the same results.

Each boundary is a statement about which rows of the dimension-four density survive. No neighbour adds a colour field or a spin-half field to the bosonic model; only the Electroweak Model does.

## The Full Electroweak Model as Parent

The parent Electroweak Model has the same gauge group $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, the same four connections and the same scalar doublet, plus the spin-half matter sector. In the Standard Model the matter sector contains three generations of quarks and leptons with colour multiplicity three for quarks, Yukawa couplings to the Higgs doublet, fermion masses, the CKM mixing matrix in the quark sector, the PMNS mixing matrix and neutrino masses in the extended version, and the QCD sector with eight gluons and the $\theta_{\mathrm{QCD}}$ term. The parameter count of the Electroweak Model is $17$: the four bosonic parameters $g,g_{\mathrm Y},v,m_h$ (or $e,\theta_W,v,m_h$), nine fermion masses and four CKM parameters. The gauge anomaly cancellation conditions are non-trivial because the chiral fermions contribute triangle anomalies; the hypercharge assignments and the colour multiplicity are chosen so that the sums vanish.

The bosonic electroweak model is obtained from the parent by deleting the spin-half fields, the entire Yukawa block, the fermion masses, the mixing matrices, the neutrino sector and the colour multiplicity, and by deleting the QCD sector, the gluons, the colour gauge group and the $\theta_{\mathrm{QCD}}$ term. The deletion removes thirteen parameters and all anomaly sums. The Standard Model itself remains intact: its complete Lagrangian, including the fermion, Yukawa, colour and theta terms, is the parent and is not modified by this category. The bosonic model is a particular case of the Standard Model, not a replacement for it.

## The Charged Proca Case

The charged Proca case keeps the charged vector pair $W_{\pm}$ coupled to the electromagnetic field $A$ and deletes the neutral $Z$, the scalar doublet, the Higgs and the Goldstones. Its density is

$$
\mathcal L_{\mathrm{Proca}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
-\frac12W_{+,\imath\jmath}W_{-,\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}
+ieA_{\imath}\left(W_{+,\jmath} W_{-,\jmath\imath}-W_{-,\jmath} W_{+,\jmath\imath}\right)
+\text{quartic terms},
$$

where the field strengths are $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ and $W_{\pm,\imath\jmath}=\partial_{\imath} W_{\pm,\jmath}-\partial_{\jmath} W_{\pm,\imath}$, and the quartic terms are fixed by the minimal coupling $D_{\imath} W_{\pm,\jmath}=\partial_{\imath} W_{\pm,\jmath}\mp ieA_{\imath} W_{\pm,\jmath}$. The independent parameters are $e$ and $M_W$; the quartic $AWW$ coupling is the geometric-mean relation fixed by $e$. The mass term is added by hand and breaks the local gauge invariance; the longitudinal $W$ mode has no Goldstone or Higgs partner, so the tree-level amplitude for $W_{+}W_{-}\to W_{+}W_{-}$ grows as $E^2/M_W^2$ and violates unitarity above a scale of order $M_W$. The theory is therefore an effective theory with a cutoff $\Lambda\lesssim M_W$, not a complete renormalisable quantum theory. It has no scalar, no Higgs, no neutral $Z$ and no spin-half or colour fields.

The Proca case is obtained from the bosonic electroweak model by deleting the neutral $Z$, the scalar doublet and the Higgs and taking the gauge group to $\mathrm{U}(1)_{\mathrm{em}}$ with the $W_{\pm}$ as charged massive vectors. The photon remains and the $W_{\pm}$ stay massive; the deletion removes the Higgs mechanism that would have made the mass term gauge invariant. The parameter count drops from four to two, and the gauge invariance is broken explicitly by the mass term.

## The Higgs Sector

The Higgs sector keeps one real scalar $h$ with the density

$$
\mathcal L_{\mathrm{Higgs}}
=\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4,
$$

with parameters $m_h$ and $v$ (or $m_h$ and $\lambda=m_h^2/(2v^2)$). It has no gauge connections, no Goldstones, no spin-half fields and no colour. The model is renormalisable and the potential is bounded below for $\lambda>0$; it is the scalar sector of the bosonic electroweak model with all gauge fields deleted and with the doublet reduced to its real neutral modulus. The Goldstones and the gauge fields disappear together in this limit. The Higgs sector has a single physical scalar and no gauge anomaly; its triviality Landau pole is the same as that of the scalar quartic in the larger model.

The Higgs sector is obtained from the bosonic electroweak model by deleting all four gauge connections and taking the scalar doublet to its real neutral component. The scalar potential is the same Mexican-hat potential expanded around the vacuum, with the cubic and quartic self-couplings fixed by $m_h$ and $v$. The parameter count drops from four to two because the gauge couplings $g$ and $g_{\mathrm Y}$ disappear with the connections.

## The Lattice of Deletions

The four objects form a small lattice of deletions and restorations:

- **Electroweak Model $\to$ Bosonic electroweak:** delete the spin-half sector, the Yukawa block, the fermion masses, the mixing and the colour multiplicity. Parameters $17\to4$; all anomaly sums become empty; the QCD and theta sectors are removed.
- **Bosonic electroweak $\to$ Charged Proca:** delete the $Z$ and the scalar doublet, hence the Higgs and the Goldstones. Parameters $4\to2$; gauge invariance is broken explicitly, and a cutoff is required.
- **Bosonic electroweak $\to$ Higgs sector:** delete all four gauge connections and reduce the doublet to the real modulus. Parameters $4\to2$; the single scalar is renormalisable.
- **Electroweak Model $\to$ Charged Proca or Higgs sector:** the corresponding deletions applied directly to the parent give the same results, because the deleted sectors are independent.

Each boundary is a statement about which rows of the dimension-four density survive and which fields are set absent. No neighbour adds a colour field or a spin-half field to the bosonic model; only the parent Electroweak Model does. The Standard Model complete Lagrangian remains the parent and is unchanged; the bosonic category is its particular case with the spin-half, Yukawa, mixing and colour rows deleted.

## Checks on the Neighbouring Objects

First, the parameter counts are Electroweak Model $17$, bosonic electroweak $4$, charged Proca $2$ and Higgs sector $2$. Second, the bosonic electroweak model is the Electroweak Model with the spin-half, Yukawa, mixing and colour multiplicity deleted. Third, the charged Proca case keeps $W_{\pm}$ and the photon, deletes the $Z$ and the scalar, and is not renormalisable, with cutoff of order $M_W$. Fourth, the Higgs sector keeps one real scalar with no gauge fields and is renormalisable with $m_h$ and $v$. Fifth, no neighbour introduces colour or spin-half fields except the parent Electroweak Model. Sixth, the complete Standard Model Lagrangian remains the parent and is unchanged. These checks locate the bosonic electroweak model precisely among its neighbours and confirm that each boundary is a consistent deletion of fields and terms.

## Checks

1. Parameter counts: Electroweak Model $17$, bosonic electroweak $4$, charged Proca $2$, Higgs sector $2$.
2. Bosonic electroweak is the Electroweak Model with spin-half, Yukawa, mixing and colour multiplicity deleted.
3. Charged Proca keeps $W_{\pm}$ and photon, deletes $Z$ and scalar; not renormalisable, cutoff $M_W$.
4. Higgs sector keeps one real scalar, no gauge fields; renormalisable with $m_h,v$.
5. No neighbour introduces colour or spin-half fields except the parent Electroweak Model.
6. The complete Standard Model Lagrangian remains the parent and is unchanged.

## Summary

The bosonic electroweak model has four neighbouring objects: the full Electroweak Model ($17$ parameters, with spin-half, Yukawa and mixing), the charged Proca case ($2$ parameters, $W_{\pm}$ plus photon, cutoff theory), and the Higgs sector ($2$ parameters, one real scalar without gauge fields).

Each neighbour is a deletion or restoration of rows of the dimension-four density. The Standard Model remains intact as the parent; the bosonic category is its particular case without spin-half, Yukawa, mixing or colour.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $W_{\pm}$ | Charged massive vectors |
| $A$ | Photon |
| $h$ | Real Higgs scalar |
| $v$ | Vacuum expectation value |
| $M_W$ | Vector mass |

## Further Reading

- [The Charged Proca Case](the-charged-proca-case-w-coupled-to-a-without-z-and-the-higgs.html). The $W_{\pm}$–photon subcase.
- [The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html). The parent with fermions.
- [The Particular Cases of the Bosonic Electroweak Model](the-particular-cases-of-the-bosonic-electroweak-model-charged-proca-the-higgs-sector-and-the-free-bosonic-layer.html). The same boundaries as formal cases.
