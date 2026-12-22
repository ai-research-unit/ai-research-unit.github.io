# __The Neighbouring Objects of the Electroweak Model: QCD+QED, Bosonic Electroweak and the Free Layer__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-neighbouring-objects-of-the-electroweak-model-qcd-plus-qed-bosonic-electroweak-and-the-free-layer_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The Electroweak Model lies among three neighbours in the corpus taxonomy: the full Standard Model (QCD+QED, the parent with eight gluons, QCD vertex and $\theta_{\mathrm{QCD}}$), the bosonic electroweak model (the same four gauge fields and one doublet without the twelve fermion species), and the electroweak free layer (four vectors, twelve species and one scalar with all vertices deleted). The Standard Model keeps the complete Lagrangian; the Electroweak Model is its particular case obtained by deleting the colour gauge sector. The bosonic and free-layer cases are obtained by deleting matter and interactions respectively.

**The answer.**

$$
\boxed{\;
\begin{array}{l|l|l}
\text{object} & \text{fields and couplings} & \text{parameters}\\
\hline
\text{Standard Model (QCD+QED)} & 12\ \text{gauge fields},\ 12\ \text{species}\times3,\ 1\ \text{doublet},\ \text{QCD vertex},\ \theta_{\mathrm{QCD}} & 19\\
\text{Electroweak Model} & 4\ \text{gauge fields},\ 12\ \text{species}\times3,\ 1\ \text{doublet} & 17\\
\text{Bosonic Electroweak} & 4\ \text{gauge fields},\ 1\ \text{doublet} & 5\\
\text{Electroweak Free Layer} & 4\ \text{vectors},\ 12\ \text{species},\ 1\ \text{scalar},\ \text{no vertices} & \text{masses only}
\end{array}
\;}
$$

## The Parent Standard Model

The Standard Model extends the Electroweak Model by the colour gauge group $\mathrm{SU}(3)_C$: eight gluon fields, the QCD coupling $g_s$, the quark–gluon vertex, the gluon self-interactions, the colour ghosts and the strong topological angle $\theta_{\mathrm{QCD}}$. The Standard Model Lagrangian is kept complete in this corpus: it contains the electroweak density plus the colour kinetic term $-\frac14G_{a,\imath\jmath}G_{a,\imath\jmath}$, the quark kinetic coupling to gluons, and the $\theta_{\mathrm{QCD}}$ term. The electroweak category deletes all of these; it does not modify the Standard Model, it selects a boundary of it. The parameter count rises from $17$ to $19$ by adding $g_s$ and $\theta_{\mathrm{QCD}}$.

Deleting the colour gauge sector keeps the colour multiplicity three in the quark representation: the quarks still come in three identical copies, and every quark loop or external quark sum carries factor three. The difference from the Standard Model is only in the gauge sector: no colour connection, no colour vertex, no colour ghost and no strong angle. All electroweak couplings, the scalar doublet and the Yukawa block are unchanged.

## Bosonic Electroweak and Free Layer

The bosonic electroweak model deletes the twelve fermion species and their Yukawa couplings. It keeps the four gauge fields, the scalar doublet and the scalar potential. Its parameters are the two gauge couplings, the scalar mass and quartic, and the scale $v$ (or equivalently $g,g_{\mathrm Y},v,\lambda,m_h$ with one relation), so it is a five-parameter theory before the mass relation. It has no CKM matrix, no fermion masses and no anomaly cancellation constraint requiring quarks; the gauge anomaly is absent because there are no chiral fermions, and the model is automatically anomaly-free in the perturbative gauge sense.

The electroweak free layer deletes all vertices. It keeps four vector fields with their kinetic terms and masses, twelve fermion species with their masses, and one scalar with its mass. It has no gauge interactions, no Yukawa couplings, no scalar potential and no gauge fixing beyond the free quadratic terms. Its parameters are the masses (subject to the conventions of the layer); it is a theory of free fields and serves as the boundary case where all couplings are set to zero. Neither neighbour has a colour gauge field; the free layer has no interactions at all.

## Detail: QCD+QED, Bosonic Electroweak and the Free Layer
The content of this article is a list: what is present, how each row transforms, and which monomials survive the dimension-four census.

The central relation of the article is

$$
\boxed{\;
\begin{array}{l|l|l}
\text{object} & \text{fields and couplings} & \text{parameters}\\
\hline
\text{Standard Model (QCD+QED)} & 12\ \text{gauge fields},\ 12\ \text{species}\times3,\ 1\ \text{doublet},\ \text{QCD vertex},\ \theta_{\mathrm{QCD}} & 19\\
\text{Electroweak Model} & 4\ \text{gauge fields},\ 12\ \text{species}\times3,\ 1\ \text{doublet} & 17\\
\text{Bosonic Electroweak} & 4\ \text{gauge fields},\ 1\ \text{doublet} & 5\\
\text{Electroweak Free Layer} & 4\ \text{vectors},\ 12\ \text{species},\ 1\ \text{scalar},\ \text{no vertices} & \text{masses only}
\end{array}
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** The Standard Model extends the Electroweak Model by the colour gauge group $\mathrm{SU}(3)_C$: eight gluon fields, the QCD coupling $g_s$, the quark–gluon vertex, the gluon self-interactions, the colour ghosts and the strong topological angle $\theta_{\mathrm{QCD}}$.

**Step 2.** Deleting the colour gauge sector keeps the colour multiplicity three in the quark representation: the quarks still come in three identical copies, and every quark loop or external quark sum carries factor three. The difference from the Standard Model is only in the gauge sector: no colour connection, no colour vertex, no colour ghost and no strong angle.

**Step 3.** The bosonic electroweak model deletes the twelve fermion species and their Yukawa couplings. It keeps the four gauge fields, the scalar doublet and the scalar potential.

**Step 4.** The electroweak free layer deletes all vertices. It keeps four vector fields with their kinetic terms and masses, twelve fermion species with their masses, and one scalar with its mass. It has no gauge interactions, no Yukawa couplings, no scalar potential and no gauge fixing beyond the free quadratic terms.

**What the derivation fixes.** It fixes the coefficient structure, the signs and the counting of rows. It does not fix the numerical values of the seventeen parameters; those are inputs of the model, and the separate parameter articles record their measured values and scheme dependence. The derivation also does not introduce any colour-charged object: the deleted gluon fields, QCD vertex and $\theta_{\mathrm{QCD}}$ term are absent throughout, and the word colour in this article always means the multiplicity factor three.

## Component and Coefficient Ledger
The ledger records what the article counts and how each item enters the action.

| item | entry in the Electroweak Model | colour role | status |
|---|---|---|---|
| gauge connections | $W_{1},W_{2},W_{3},B$ (four real vectors) | none | kept |
| fermion species | six quark flavours and six lepton flavours | multiplicity $3$ on quarks only | kept |
| scalar doublet | $H=(H_{+},H_{0})^T$, $Y=1/2$ | none | kept |
| parameters | $g,g_{\mathrm Y},v,m_h$, nine fermion masses, four CKM parameters | none | $17$ total |
| colour connection, colour vertex, $\theta_{\mathrm{QCD}}$ | absent | colour not gauged | deleted from the parent |

Applied to this article, the ledger gives: QCD+QED, Bosonic Electroweak and the Free Layer is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- The difference from the Standard Model is only in the gauge sector: no colour connection, no colour vertex, no colour ghost and no strong angle.
- **Free-layer limit.** Turning the gauge couplings to zero leaves the four vector fields, the twelve species and the scalar as a free layer; the vertices disappear while the colour multiplicity three remains in the quark sums.
- **No-scalar or decoupling limit.** Removing the doublet or taking its mass scale to infinity deletes the scalar block; the electroweak gauge fields are then not given masses by a vacuum value, and the resulting theory is not the broken Electroweak Model. The category records this as a different particular case, not as a deformation inside the model.

In every limit the Standard Model's complete Lagrangian has not been edited. The Electroweak Model is the particular case of that parent in which the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term are deleted, while the four electroweak gauge fields, twelve fermion species with colour multiplicity three, the scalar doublet and the Yukawa block are retained. The limits above may delete further pieces of the Electroweak Model, but they never add a forbidden colour term.

## Consistency and Completeness
This article is consistent with the category's census when the following checks are read together with the shorter list in its Checks section: (i) the four gauge connections are counted as $3+1$; (ii) the twelve species are six quark flavours and six lepton flavours, with colour as a factor of three; (iii) the scalar contributes one doublet of four real components; (iv) the dimension-four list contains no bare fermion mass, no dimension-five operator and no dimension-six operator; (v) no colour generator, colour field strength or colour topological term appears except in a sentence recording its deletion; and (vi) the broken-phase count is $2+2+9+4=17$ parameters.

For the present topic, the completeness statement is: the displayed terms are all the local, Lorentz-invariant, gauge-invariant monomials of dimension at most four allowed by the stated content. The statement is a completeness statement at dimension four only. The effective tower begins at dimension five with the neutrino-mass operator and at dimension six with four-fermion operators; those are outside this category and are treated in the effective-theory article.

The anomaly conditions are part of the same consistency test. With colour multiplicity three on quark rows, the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$, gravitational–$\mathrm{U}(1)_Y$ and $\mathrm{U}(1)_Y^3$ sums vanish for the Standard Model charges. Deleting the quarks would leave a nonzero lepton anomaly; therefore the quark rows are not optional, and the colour multiplicity three is load-bearing even though colour is not gauged.

## Parent, Neighbours and the Boundary
The parent object is the complete Standard Model Lagrangian. The Electroweak Model is a particular case of it obtained by deleting the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term, while keeping the four electroweak gauge fields, the twelve fermion species with colour multiplicity three, the scalar doublet and the Yukawa block. It is not obtained by deleting the colour multiplicity from the quark sums: the factor three remains as a degeneration of the quark copies, but the colour connection and its interactions are gone.

The nearest neighbours are QCD+QED, Bose-only electroweak, the lepton-only branch and the electroweak free layer. The further particular case of this category is [the Yukawa sector](the-yukawa-sector-of-the-electroweak-model-fermions-one-doublet-and-no-gauge-fields.html): it deletes the four gauge connections while retaining the twelve fermion species, the scalar doublet and the Yukawa block, so the CKM matrix is removable and no CP phase survives. QCD+QED keeps the colour connection and the gluon field and therefore also the QCD vertex and the strong angle; the present category does not. The bosonic electroweak category removes the spin-half species and the Yukawa block; the present category keeps them. The lepton-only branch sets the quark rows to zero and is anomalous, so it is a branch not taken rather than a consistent particular case. The free layer removes the gauge couplings and all vertices, leaving only the fields and their masses.

This article's place in that list is: it keeps the four electroweak gauge connections, twelve species with colour multiplicity three, one doublet and the Yukawa block, while the gluon fields, QCD vertex and theta_QCD term are absent. When a sentence names a colour field strength, a colour vertex or the strong angle, it is naming a deleted object for the purpose of stating the boundary, not introducing a term into the density.

## Reading Notes
Read this article alongside its checks and cross-links. The central content is qcd+qed, bosonic electroweak and the free layer. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

The article does not derive the numerical values of the couplings or masses; it states their place and their count. It does not include right-handed neutrinos, a second scalar doublet, or a dimension-five Weinberg operator. It does not include a colour connection, a QCD vertex, a colour ghost or a strong topological term. It does not modify the Standard Model parent. These qualifications are part of the article, not an apology for it: they locate the particular case precisely.

## Summary of Notation
| symbol | meaning in this article |
|---|---|
| $W_{a,\imath}$ | $\mathrm{SU}(2)_L$ connection, $a=1,2,3$ |
| $B_{\imath}$ | $\mathrm{U}(1)_Y$ connection |
| $g$, $g_{\mathrm Y}$ | $\mathrm{SU}(2)_L$ and $\mathrm{U}(1)_Y$ couplings |
| $\theta_W$ | weak mixing angle, $\tan\theta_W=g_{\mathrm Y}/g$ |
| $H$, $v$ | scalar doublet and vacuum value, $v^2=\mu^2/\lambda$ |
| $Q_L,u_R,d_R,L_L,e_R$ | chiral fermion fields; quark rows carry colour multiplicity $3$ |
| $Y_{u},Y_{d},Y_{e}$ | three $3\times3$ Yukawa matrices |
| $n_f$ | colour multiplicity, $3$ for quarks and $1$ for leptons |

## Summary
The Neighbouring Objects of the Electroweak Model: QCD+QED, Bosonic Electroweak and the Free Layer states one part of the Electroweak Model: qcd+qed, bosonic electroweak and the free layer. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Informational Sector in the Electroweak Model: Chiral Fermions, Hypercharge and the Singlet Reduction](the-informational-sector-in-the-electroweak-model-chiral-fermions-hypercharge-and-the-singlet-reduction.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Checks

1. Standard Model: $12$ gauge fields ($8$ gluons + $4$ electroweak), $12$ species with colour multiplicity three, doublet, QCD vertex, $\theta_{\mathrm{QCD}}$; $19$ parameters.
2. Electroweak Model: $4$ gauge fields, $12$ species with colour multiplicity three, doublet, no colour gauge sector; $17$ parameters.
3. Bosonic Electroweak: $4$ gauge fields, doublet, no fermions; $5$ parameters.
4. Free layer: four vectors, twelve species, one scalar, no vertices.
5. The Electroweak Model is a particular case of the Standard Model, not a modification of it; the Standard Model Lagrangian remains complete.
6. Colour multiplicity three is retained in the matter content of both the Standard Model and the Electroweak Model.

## Cross-Links

The ordinary Standard Model article is [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The census is [The Census Rule of the Electroweak Model](the-census-rule-of-the-electroweak-model-four-gauge-fields-one-doublet-and-the-dimension-four-list.html). The particular cases are [The Particular Cases of the Electroweak Model](the-particular-cases-of-the-electroweak-model-bosonic-electroweak-lepton-only-and-the-free-layer.html).
