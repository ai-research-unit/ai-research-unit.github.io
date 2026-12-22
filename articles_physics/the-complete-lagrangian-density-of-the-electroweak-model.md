# __The Complete Lagrangian Density of the Electroweak Model__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-complete-lagrangian-density-of-the-electroweak-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The complete Lagrangian density of the Electroweak Model is the Standard Model density with the colour connection, colour vertices and strong topological term deleted, while retaining the four electroweak connections, twelve fermion species with colour multiplicity three, one scalar doublet and the Yukawa block. It is renormalisable, gauge invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, and carries seventeen parameters.

**The answer.**

$$
\boxed{\;
\begin{aligned}
\mathcal L_{\mathrm{EW}}={}&-\tfrac14\sum_{a=1}^3W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14 B_{\imath\jmath}B_{\imath\jmath}
+\sum_{q}3\,\bar q\,\mathbf D q+\sum_{\ell}\bar\ell\,\mathbf D\ell\\
&+(D_{\imath} H)^\dagger(D_{\imath} H)+\mu^2H^\dagger H-\lambda(H^\dagger H)^2\\
&-\sum_{i,j=1}^3\left[Y_{u,ij}\bar Q_{Li}\tilde H u_{Rj}+Y_{d,ij}\bar Q_{Li}H d_{Rj}+Y_{e,ij}\bar L_{Li}H e_{Rj}+\mathrm{h.c.}\right].
\end{aligned}
\;}
$$

The quark sums carry an explicit factor three and no colour generator. The field strengths and covariant derivative are

$$
W_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath},\quad
B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath},\quad
D_{\imath}=\partial_{\imath}-ig\frac{\tau_{a}}{2}W_{a,\imath}-ig_{\mathrm Y}YB_{\imath} ,
\qquad H=\begin{pmatrix}H_{+}\\H_{0}\end{pmatrix},\ Y_H=\tfrac12 .
$$

## The Pieces in Order

| piece | expression | content |
|---|---|---|
| gauge kinetic | $-\tfrac14W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14B_{\imath\jmath}B_{\imath\jmath}$ | four connections; $g,g_{\mathrm Y}$ |
| fermion kinetic | $\sum_q3\,\bar q \mathbf D q+\sum_\ell\bar\ell \mathbf D\ell$ | twelve species; colour multiplicity three on quarks |
| scalar kinetic | $(D_{\imath} H)^\dagger(D_{\imath} H)$ | one doublet; vector and Higgs couplings |
| scalar potential | $\mu^2H^\dagger H-\lambda(H^\dagger H)^2$ | two scalar parameters mapping to $v,m_h$ |
| Yukawa | three matrices with $H$ and $\tilde H$ | nine masses, four CKM parameters |
| topological | none | strong term deleted; no electroweak $\theta$ term in the minimal list |

There is no colour field strength, no quark–colour vertex, no colour ghost and no strong topological term. When those objects are named, it is only to record their absence. The Standard Model's Lagrangian is not edited: [the complete Standard Model density](the-complete-lagrangian-density-of-the-standard-model.html) keeps its gluon and topological blocks; this article writes the particular case in which they are set to zero.

## Broken Phase

In unitary gauge, $H=(0,(v+h)/\sqrt2)^T$, and the density becomes

$$
\begin{aligned}
\mathcal L_{\mathrm{EW},\mathrm{broken}}={}&-\tfrac14W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14B_{\imath\jmath}B_{\imath\jmath}
+\sum_f n_f\bar\psi_f(\mathbf D-m_f)\psi_f\\
&+\tfrac12\partial_{\imath} h\partial_{\imath} h-\tfrac12m_h^2h^2
+\frac{2m_W^2}{v}hW_{+,\imath} W_{-,\imath}+\frac{m_Z^2}{v}hZ_{\imath} Z_{\imath}
-\sum_f n_f\frac{m_f}{v}h\bar f f+\mathcal L_{h^3,h^4,hhVV},
\end{aligned}
$$

where $n_f=3$ for quarks and $1$ for leptons, and $D_{\imath}$ contains only $A,Z,W_{\pm}$. The vector masses and mixing are

$$
M_W=\frac{\hat g\,v}{2},\qquad
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2}=\frac{M_W}{\cos\theta_W},\qquad
M_A=0,\qquad
m_h^2=2\lambda v^2,
$$

with $\tan\theta_W=g_{\mathrm Y}/g$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The nine fermion masses are $m_f=y_fv/\sqrt2$; the neutrinos are massless in the minimal content. The neutral currents and charged current are read from the kinetic term as in [the current article](the-charged-current-and-neutral-current-pieces-of-the-electroweak-model.html).

## Parameters and Checks

The seventeen parameters are $g,g_{\mathrm Y},v,m_h$, nine fermion masses, and four CKM parameters. Equivalently one may use $e,\sin^2\theta_W,M_Z,m_h$ and the same fermion data; tree-level relations $M_W=M_Z\cos\theta_W$ and $G_F=1/(\sqrt2v^2)$ connect the bases. The measured scales in the Original Planck Units are $v\approx8.045\times10^{-18}$, $M_W\approx2.626\times10^{-18}$, $M_Z\approx2.980\times10^{-18}$, $m_h\approx4.088\times10^{-18}$, with $\sin^2\theta_W\approx0.23122$.

Checks: four gauge fields; twelve species; colour factor three in every quark sum; one doublet; no colour term; six displayed blocks; nine fermion masses; four CKM parameters; seventeen total.

## Detail: The Complete Lagrangian Density of the Electroweak Model
This article follows the equations of motion that the density produces, keeping the four electroweak connections, the twelve species and the single doublet in view.

The central relation of the article is

$$
\boxed{\;
\begin{aligned}
\mathcal L_{\mathrm{EW}}={}&-\tfrac14\sum_{a=1}^3W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14 B_{\imath\jmath}B_{\imath\jmath}
+\sum_{q}3\,\bar q\,\mathbf D q+\sum_{\ell}\bar\ell\,\mathbf D\ell\\
&+(D_{\imath} H)^\dagger(D_{\imath} H)+\mu^2H^\dagger H-\lambda(H^\dagger H)^2\\
&-\sum_{i,j=1}^3\left[Y_{u,ij}\bar Q_{Li}\tilde H u_{Rj}+Y_{d,ij}\bar Q_{Li}H d_{Rj}+Y_{e,ij}\bar L_{Li}H e_{Rj}+\mathrm{h.c.}\right].
\end{aligned}
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** The quark sums carry an explicit factor three and no colour generator. The field strengths and covariant derivative are

**Step 2.** There is no colour field strength, no quark–colour vertex, no colour ghost and no strong topological term. When those objects are named, it is only to record their absence.

**Step 3.** where $n_f=3$ for quarks and $1$ for leptons, and $D_{\imath}$ contains only $A,Z,W_{\pm}$. The vector masses and mixing are

**Step 4.** with $\tan\theta_W=g_{\mathrm Y}/g$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The nine fermion masses are $m_f=y_fv/\sqrt2$; the neutrinos are massless in the minimal content.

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

Applied to this article, the ledger gives: The Complete Lagrangian Density of the Electroweak Model is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- The quark sums carry an explicit factor three and no colour generator.
- The field strengths and covariant derivative are There is no colour field strength, no quark–colour vertex, no colour ghost and no strong topological term.
- **Free-layer limit.** Turning the gauge couplings to zero leaves the four vector fields, the twelve species and the scalar as a free layer; the vertices disappear while the colour multiplicity three remains in the quark sums.
- **No-scalar or decoupling limit.** Removing the doublet or taking its mass scale to infinity deletes the scalar block; the electroweak gauge fields are then not given masses by a vacuum value, and the resulting theory is not the broken Electroweak Model. The category records this as a different particular case, not as a deformation inside the model.

In every limit the Standard Model's complete Lagrangian has not been edited. The Electroweak Model is the particular case of that parent in which the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term are deleted, while the four electroweak gauge fields, twelve fermion species with colour multiplicity three, the scalar doublet and the Yukawa block are retained. The limits above may delete further pieces of the Electroweak Model, but they never add a forbidden colour term.

## Consistency and Completeness
This article is consistent with the category's census when the following checks are read together with the shorter list in its Checks section: (i) the four gauge connections are counted as $3+1$; (ii) the twelve species are six quark flavours and six lepton flavours, with colour as a factor of three; (iii) the scalar contributes one doublet of four real components; (iv) the dimension-four list contains no bare fermion mass, no dimension-five operator and no dimension-six operator; (v) no colour generator, colour field strength or colour topological term appears except in a sentence recording its deletion; and (vi) the broken-phase count is $2+2+9+4=17$ parameters.

For the present topic, the completeness statement is: the displayed terms are all the local, Lorentz-invariant, gauge-invariant monomials of dimension at most four allowed by the stated content. The statement is a completeness statement at dimension four only. The effective tower begins at dimension five with the neutrino-mass operator and at dimension six with four-fermion operators; those are outside this category and are treated in the effective-theory article.

The anomaly conditions are part of the same consistency test. With colour multiplicity three on quark rows, the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$, gravitational–$\mathrm{U}(1)_Y$ and $\mathrm{U}(1)_Y^3$ sums vanish for the Standard Model charges. Deleting the quarks would leave a nonzero lepton anomaly; therefore the quark rows are not optional, and the colour multiplicity three is load-bearing even though colour is not gauged.

## Parent, Neighbours and the Boundary
The parent object is the complete Standard Model Lagrangian. The Electroweak Model is a particular case of it obtained by deleting the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term, while keeping the four electroweak gauge fields, the twelve fermion species with colour multiplicity three, the scalar doublet and the Yukawa block. It is not obtained by deleting the colour multiplicity from the quark sums: the factor three remains as a degeneration of the quark copies, but the colour connection and its interactions are gone.

The nearest neighbours are QCD+QED, Bose-only electroweak, the lepton-only branch and the electroweak free layer. QCD+QED keeps the colour connection and the gluon field and therefore also the QCD vertex and the strong angle; the present category does not. The bosonic electroweak category removes the spin-half species and the Yukawa block; the present category keeps them. The lepton-only branch sets the quark rows to zero and is anomalous, so it is a branch not taken rather than a consistent particular case. The free layer removes the gauge couplings and all vertices, leaving only the fields and their masses.

This article's place in that list is: it keeps the four electroweak gauge connections, twelve species with colour multiplicity three, one doublet and the Yukawa block, while the gluon fields, QCD vertex and theta_QCD term are absent. When a sentence names a colour field strength, a colour vertex or the strong angle, it is naming a deleted object for the purpose of stating the boundary, not introducing a term into the density.

## Reading Notes
Read this article alongside its checks and cross-links. The central content is the complete lagrangian density of the electroweak model. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Complete Lagrangian Density of the Electroweak Model states one part of the Electroweak Model: the complete lagrangian density of the electroweak model. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Scalar and Yukawa Pieces of the Electroweak Model: One Doublet and Nine Masses](the-scalar-and-yukawa-pieces-of-the-electroweak-model-one-doublet-and-nine-masses.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Cross-Links

The parent is [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The field list is [The Density and the Action of the Electroweak Model](the-density-and-the-action-of-the-electroweak-model-four-field-strengths-the-fermion-kinetic-and-the-scalar-potential.html). The scalar block is [The Scalar and Yukawa Pieces of the Electroweak Model](the-scalar-and-yukawa-pieces-of-the-electroweak-model-one-doublet-and-nine-masses.html).
