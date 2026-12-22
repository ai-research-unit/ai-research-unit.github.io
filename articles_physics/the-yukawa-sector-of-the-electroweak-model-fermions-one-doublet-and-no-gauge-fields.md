# __The Yukawa Sector of the Electroweak Model: Fermions, One Doublet and No Gauge Fields__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-yukawa-sector-of-the-electroweak-model-fermions-one-doublet-and-no-gauge-fields_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The Yukawa sector of the Electroweak Model is the particular case that deletes the four gauge connections $W_{1},W_{2},W_{3},B$ and retains the twelve fermion species, the one complex scalar doublet and the three Yukawa matrices. With ordinary derivatives in place of covariant derivatives, the scalar can still take a vacuum value $v$ through its potential, so the nine fermion masses and the Higgs–fermion couplings survive. The charged-current definition of the CKM matrix disappears with the gauge fields: the mixing angles and the CP phase are removable by flavour-basis rotations, and no CP-violating phase remains in the dimension-four Yukawa sector. The Standard Model keeps its complete Lagrangian; this is only a particular case of the Electroweak Model.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{Yuk}}
=\sum_{\psi}\bar\psi\,\mathbf D_\partial\psi
+\partial_{\imath} H^\dagger\partial_{\imath} H+\mu^2H^\dagger H-\lambda(H^\dagger H)^2
-\bar Q_L\tilde H Y_{u} u_R-\bar Q_L H Y_{d} d_R-\bar L_L H Y_{e} e_R+\text{h.c.}
\;}
$$

There are no gauge fields, no covariant derivatives, no gauge-fixing terms and no ghosts in this density. The Yukawa matrices are the same three $3\times3$ matrices of the Electroweak Model, and colour enters only as the multiplicity three on every quark line.

## What Is Kept and What Is Deleted

The Electroweak Model has four gauge connections, twelve fermion species with colour multiplicity three on quarks, one scalar doublet, the Yukawa block and seventeen parameters. This particular case removes the gauge connections and leaves the matter and Yukawa content in place.

| Item | Electroweak Model | Yukawa sector |
|---|---:|---:|
| Gauge connections | $W_{1},W_{2},W_{3},B$ (four) | none |
| Fermion species | twelve, colour multiplicity three on quarks | twelve, colour multiplicity three on quarks |
| Scalar doublet | one complex doublet | one complex doublet |
| Gauge couplings | $g$, $g_{\mathrm Y}$ | absent |
| Yukawa matrices | $Y_{u},Y_{d},Y_{e}$ | $Y_{u},Y_{d},Y_{e}$ |
| Parameters | $17$ | $11$ |

Deleted: the four gauge connections and their field strengths; the gauge kinetic terms; the triple and quartic gauge vertices; the gauge-fixing and ghost pieces; the gauge couplings $g$ and $g_{\mathrm Y}$; the weak mixing angle; and the charged-current basis in which the CKM matrix is defined. Kept: the twelve fermion species with their kinetic terms and colour multiplicity three on quarks; the scalar doublet with its kinetic term and potential; the three Yukawa matrices; the scalar vacuum value $v$; the physical scalar $h$; and the nine fermion masses. There is no gluon, no colour connection, no QCD vertex and no $\theta_{\mathrm{QCD}}$ term: colour is only a degeneracy factor three, as in the parent Electroweak Model.

## The Scalar Sector Without Gauge Fields

Without gauge connections the scalar sector carries the global group $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, not a local one. The potential is

$$
V(H)=-\mu^2 H^\dagger H+\lambda(H^\dagger H)^2,\qquad v^2=\frac{\mu^2}{\lambda},\qquad m_h^2=2\lambda v^2,
$$

and the doublet takes the vacuum value $H=(0,v/\sqrt2)^T$. Because no gauge field is present, the three Goldstone modes are not eaten: they remain massless in the global breaking, while the fourth component is the physical scalar $h$ of mass $m_h$. The scale $v$ is still the scale of the Yukawa block, through $m_f=Y_f v/\sqrt2$; it no longer fixes any vector-boson mass because there are no vector bosons in this case. The parameters of the scalar and Yukawa blocks in this basis are $v$, $m_h$ and the nine fermion masses, eleven in total.

## Flavour Basis, CKM and CP

In the Electroweak Model the quark Yukawa matrices are two independent $3\times3$ matrices, and the mismatch of their left-handed diagonalisations is the CKM matrix. That matrix is physical because the $W_{\pm}$ charged current couples to the mismatch; its three mixing angles and one Dirac phase appear in the charged-current vertices, and the phase is the only dimension-four source of CP violation. Deleting the gauge connections deletes the charged current together with the $W_{\pm}$. The only flavour-dependent terms left are the kinetic terms, which are universal, and the Yukawa matrices themselves. Flavour-basis rotations can therefore bring the up, down and charged-lepton Yukawa matrices to diagonal form, leaving nine masses and no mixing matrix. The three quark mixing angles and the CP phase are unphysical; the leptonic PMNS matrix was already removable in the minimal content because the three neutrinos are massless. The Yukawa sector has no CP-violating phase at dimension four.

The physical scalar $h$ couples diagonally in the same mass basis:

$$
\mathcal L_{h\bar f f}=-\sum_f\frac{m_f}{v}\,h\,\bar\psi_f\psi_f,
$$

so the Higgs–fermion couplings are fixed by the same nine masses that enter the kinetic terms. There is no $hWW$, $hZZ$ or $h\gamma\gamma$ coupling because there are no gauge fields, and no $hgg$ coupling because there is no colour connection.

## Parameters and Counting

| Parameter | Count | Origin |
|---|---:|---|
| $v$ | 1 | scalar potential, equivalently $\mu^2/\lambda$ |
| $m_h$ | 1 | scalar potential, equivalently $2\lambda v^2$ |
| Fermion masses | 9 | six quark masses and three charged-lepton masses |
| CKM angles and CP phase | 0 | removed with the charged current |
| Gauge couplings and mixing angle | 0 | removed with $g,g_{\mathrm Y},\theta_W$ |
| **Total** | **11** | $2+9$ |

The count is the Electroweak Model's $17$ minus $g$, $g_{\mathrm Y}$, the three mixing angles and the CP phase, with the same nine fermion masses and the same two scalar parameters. The three neutrinos remain massless: the minimal content has no right-handed neutrino and therefore no neutrino Yukawa matrix. Colour multiplicity three is not a parameter; it is a fixed degeneracy of the quark copies. The Standard Model's nineteen parameters are not changed or moved; this table records only the particular case.

## Quantum Consistency and the Anomaly Boundary

With no gauge connections the theory is not a gauge theory, so the gauge anomaly conditions of the Electroweak Model are not consistency conditions here. The matter content still has the same twelve species and the same colour multiplicity three as the parent; deleting the gauge fields does not delete the quark rows or change their colour degeneracy. Restoring the four connections brings back the gauge couplings, the weak mixing angle, the charged-current basis of the CKM matrix, the CP phase and the requirement that the gauge anomaly sums vanish. The anomaly cancellation that ties quarks and leptons together is therefore a statement about the parent and about every gauge-restoring neighbour, not a condition imposed on this global-Yukawa subcase. The three Goldstones are physical massless scalars in the global breaking; there is no Higgs mechanism and no eaten mode.

## Relation to the Parent and the Neighbours

The parent object is the complete Standard Model Lagrangian, which remains intact and keeps every article it has. The immediate parent is the Electroweak Model: it deletes the eight gluons, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term while retaining four electroweak gauge connections, twelve species, one doublet and the Yukawa block. This Yukawa sector deletes the remaining four gauge connections and keeps the fermion and scalar matter plus the Yukawa block. It is a particular case of the Electroweak Model, not a new parent and not a modification of the Standard Model.

The other particular cases sit on different boundaries: the bosonic electroweak model deletes the twelve fermion species and the Yukawa block while keeping the four gauge connections and the doublet; the lepton-only case deletes the quarks and is anomalous; the charged Proca case keeps $W_{\pm}$ coupled to $A$ and deletes $Z$ and the Higgs doublet; the free layer deletes all vertices, gauge and Yukawa alike; and the no-mixing and CP-conserving cases retain the gauge fields while restricting the CKM parameters. The Yukawa sector is the only one that removes the gauge connections while retaining the full Yukawa block, which is why the CKM matrix disappears rather than becoming a constrained matrix.

## Reading Notes

Read this article alongside the scalar and Yukawa pieces of the Electroweak Model, the particular-cases overview and the neighbouring-objects article. Keep three distinctions: the global symmetry is not gauged, so there is no photon, $W$, $Z$ or gluon; the scalar doublet still breaks the global symmetry and supplies $v$, one physical scalar and three massless Goldstones; and the nine fermion masses are the same nine masses of the parent, while the mixing angles and CP phase are removed because there is no charged current. Colour remains a multiplicity factor three on quarks and never a gauge connection. The article does not add right-handed neutrinos, a second doublet, a dimension-five Weinberg operator or any colour-charged object; those are outside this particular case.

## Summary of Notation

| symbol | meaning in this article |
|---|---|
| $H$ | complex scalar doublet, $Y_H=1/2$ |
| $v$ | vacuum value of the doublet, $v^2=\mu^2/\lambda$ |
| $h$ | physical neutral scalar of mass $m_h$ |
| $Q_L,u_R,d_R,L_L,e_R$ | chiral fermion fields; quark rows carry colour multiplicity $3$ |
| $Y_{u},Y_{d},Y_{e}$ | three $3\times3$ Yukawa matrices |
| $m_f$ | nine fermion masses, $m_f=Y_f v/\sqrt2$ |
| $n_f$ | colour multiplicity, $3$ for quarks and $1$ for leptons |

## Summary

The Yukawa Sector of the Electroweak Model: Fermions, One Doublet and No Gauge Fields keeps the twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and the three Yukawa matrices, and deletes the four electroweak gauge connections. The scalar potential still gives $v$ and the physical scalar $h$, with three massless global Goldstones, so the nine fermion masses and the Higgs–fermion couplings survive. The CKM matrix is removable by flavour rotations and no CP phase survives because there is no charged current. The eleven parameters are $v$, $m_h$ and nine masses. The Standard Model parent Lagrangian remains complete and is not edited.

## Further Reading

- [The Scalar and Yukawa Pieces of the Electroweak Model: One Doublet and Nine Masses](the-scalar-and-yukawa-pieces-of-the-electroweak-model-one-doublet-and-nine-masses.html) — the parent Yukawa block and scalar potential.
- [The Particular Cases of the Electroweak Model: Bosonic Electroweak, Lepton-Only and the Free Layer](the-particular-cases-of-the-electroweak-model-bosonic-electroweak-lepton-only-and-the-free-layer.html) — the other particular cases.
- [The Neighbouring Objects of the Electroweak Model: QCD+QED, Bosonic Electroweak and the Free Layer](the-neighbouring-objects-of-the-electroweak-model-qcd-plus-qed-bosonic-electroweak-and-the-free-layer.html) — the boundary of the category.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html) — the parent theory, kept complete.

## Checks

1. Kept fields: twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet, three Yukawa matrices; all with ordinary derivatives.
2. Deleted fields: four electroweak gauge connections $W_{1},W_{2},W_{3},B$, their field strengths and all gauge vertices; no colour connection and no gluon.
3. Scalar: global $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ breaking gives $v$, one physical scalar $h$ and three massless Goldstones; no $W$ or $Z$ mass.
4. Parameters: $v$, $m_h$ and nine fermion masses, total $11$; no $g$, no $g_{\mathrm Y}$, no $\theta_W$, no CKM angles and no CP phase.
5. Flavour: the nine masses remain; the CKM matrix is removable because the charged current is absent; the three neutrinos remain massless.

## Cross-Links

The parent electroweak scalar and Yukawa content is [The Scalar and Yukawa Pieces of the Electroweak Model](the-scalar-and-yukawa-pieces-of-the-electroweak-model-one-doublet-and-nine-masses.html). The particular-cases overview is [The Particular Cases of the Electroweak Model](the-particular-cases-of-the-electroweak-model-bosonic-electroweak-lepton-only-and-the-free-layer.html). The charged Proca neighbour is [The Charged Proca Case](the-charged-proca-case-w-coupled-to-a-without-z-and-the-higgs.html), and the free boundary is [The Electroweak Free Layer](the-electroweak-free-layer-four-vectors-twelve-species-and-one-scalar-without-vertices.html).
