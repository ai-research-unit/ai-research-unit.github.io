# __The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The axioms of the Electroweak Model are: four gauge connections $W_{1},W_{2},W_{3},B$; one complex scalar doublet with $Y=1/2$; twelve fermion species with colour multiplicity three on quarks; a dimension-four local Lagrangian; and seventeen parameters. The quantum gauge identity (Ward/Slavnov–Taylor) holds only if the gauge anomalies cancel. With the Standard Model hypercharges and colour factor three on quarks, all three perturbative anomaly sums vanish; with quarks deleted they do not. The strong sector is absent, so no colour anomaly or colour $\theta$ term is part of the axioms.

**The answer.**

$$
\boxed{\;
\text{Axioms: } G=\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y,\ 4\ \text{connections},\ 1\ \text{doublet},\ 12\ \text{species},\ \dim\le4,\ 17\ \text{parameters};
\;}
$$

$$
\boxed{\;
3Y_Q+Y_L=0,\qquad
6Y_Q-3Y_u-3Y_d+2Y_L-Y_e=0,\qquad
6Y_Q^3-3Y_u^3-3Y_d^3+2Y_L^3-Y_e^3=0 .
\;}
$$

## The Gauge Identity

The BRST identity (Slavnov–Taylor) of the gauge-fixed theory is

$$
\mathcal S(\Gamma)=0 ,
$$

which implies the Ward identities for the electromagnetic current and the Slavnov–Taylor identities for the non-abelian $W$ currents. At one loop the identity can be broken by the gauge anomaly, the failure of the regularized measure to be invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. The anomaly is local and dimension four:

$$
\mathcal A\propto \sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\left[
A_2\,\mathrm{tr}(W_{\imath\jmath}W_{\rho\sigma})
+B\,B_{\imath\jmath}B_{\rho\sigma}
+C\,\mathrm{tr}(\tau_{a}W_{\imath\jmath})\,B_{\rho\sigma}
\right],
$$

with coefficients given by the triangle sums over the left-handed fermions. The three conditions in the boxed answer are exactly the vanishing of the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$, gravitational–$\mathrm{U}(1)_Y$ and $\mathrm{U}(1)_Y^3$ coefficients.

## Anomaly Cancellation with Colour Multiplicity

Each quark row carries colour multiplicity three, which enters the sums as a factor three; there is no colour gauge field and no colour anomaly. With the hypercharges $Y_Q=1/6$, $Y_u=2/3$, $Y_d=-1/3$, $Y_L=-1/2$, $Y_e=-1$, the three sums vanish:

$$
3Y_Q+Y_L=\tfrac12-\tfrac12=0,
$$

$$
6Y_Q-3Y_u-3Y_d+2Y_L-Y_e=1-2+1-1+1=0,
$$

$$
6Y_Q^3-3Y_u^3-3Y_d^3+2Y_L^3-Y_e^3=\tfrac{1}{36}-\tfrac{8}{9}+\tfrac{1}{9}-\tfrac{1}{4}+1=0 .
$$

The first condition alone fixes $Y_L=-3Y_Q$; the second and third then fix the relative hypercharges of the right-handed fields. Deleting the quarks removes the factor-three terms: the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$ condition becomes $Y_L=0$, incompatible with the electron charge, and the $\mathrm{U}(1)_Y^3$ sum is nonzero. Hence the lepton-only model is anomalous; see [the lepton-only article](the-lepton-only-electroweak-model-is-anomalous-why-quarks-cannot-be-deleted.html).

There are global (nonperturbative) anomalies for $B+L$ in the Standard Model, associated with the sphaleron; they do not cancel and do not violate the perturbative gauge identity. In this category the sphaleron exists as a classical saddle of the electroweak gauge equations, but there is no colour instanton contribution and no strong CP angle. The global anomaly is therefore present in the same electroweak sense, while the perturbative gauge anomalies vanish.

## Axioms and Consequences

The axioms are minimal and independent:

| axiom | statement | consequence |
|---|---|---|
| group | $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | four gauge connections, $\tan\theta_W=g_{\mathrm Y}/g$ |
| scalar | one complex doublet $Y=1/2$ | breaking to $\mathrm{U}(1)_{\mathrm{em}}$, $\rho=1$ |
| matter | twelve species, colour mult. $3$ on quarks | anomaly cancellation, $45$ Weyl with colour |
| dimension | local terms of dimension $\le4$ | renormalizability, $17$ parameters |
| no colour gauge | colour not gauged | no colour connection, vertex, ghost or $\theta$ term |

From these axioms follow: the photon is massless; $M_W=\hat g\,v/2$, $M_Z=M_W/\cos\theta_W$; the three neutrinos are massless; the CKM matrix has four parameters; no strong coupling or strong angle exists. Conversely, the gauge identity plus renormalizability and the field content forces the hypercharge relations up to normalization, so the axioms are tightly linked.

## Detail: The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model
This article is about the shape of the model rather than a new dynamical calculation: the group, the field content and the boundary conditions determine what can be written.

The central relation of the article is

$$
\boxed{\;
\text{Axioms: } G=\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y,\ 4\ \text{connections},\ 1\ \text{doublet},\ 12\ \text{species},\ \dim\le4,\ 17\ \text{parameters};
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** which implies the Ward identities for the electromagnetic current and the Slavnov–Taylor identities for the non-abelian $W$ currents. At one loop the identity can be broken by the gauge anomaly, the failure of the regularized measure to be invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. The anomaly is local and dimension four:

**Step 2.** with coefficients given by the triangle sums over the left-handed fermions. The three conditions in the boxed answer are exactly the vanishing of the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$, gravitational–$\mathrm{U}(1)_Y$ and $\mathrm{U}(1)_Y^3$ coefficients.

**Step 3.** Each quark row carries colour multiplicity three, which enters the sums as a factor three; there is no colour gauge field and no colour anomaly. With the hypercharges $Y_Q=1/6$, $Y_u=2/3$, $Y_d=-1/3$, $Y_L=-1/2$, $Y_e=-1$, the three sums vanish:

**Step 4.** The first condition alone fixes $Y_L=-3Y_Q$; the second and third then fix the relative hypercharges of the right-handed fields. Deleting the quarks removes the factor-three terms: the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$ condition becomes $Y_L=0$, incompatible with the electron charge, and the $\mathrm{U}(1)_Y^3$ sum is nonzero.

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

Applied to this article, the ledger gives: The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- Each quark row carries colour multiplicity three, which enters the sums as a factor three; there is no colour gauge field and no colour anomaly.
- There are global (nonperturbative) anomalies for $B+L$ in the Standard Model, associated with the sphaleron; they do not cancel and do not violate the perturbative gauge identity.
- In this category the sphaleron exists as a classical saddle of the electroweak gauge equations, but there is no colour instanton contribution and no strong CP angle.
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
Read this article alongside its checks and cross-links. The central content is the gauge identity, the anomaly and the axioms of the electroweak model. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model states one part of the Electroweak Model: the gauge identity, the anomaly and the axioms of the electroweak model. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Effective Theory of the Electroweak Model: The Fermi Theory, the Derivative Cut and the Matching at $M_W$](the-effective-theory-of-the-electroweak-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Checks

1. Four gauge connections and one doublet; twelve species with colour multiplicity three.
2. Dimension-four list and seventeen parameters.
3. All three perturbative gauge anomaly sums vanish with the Standard Model hypercharges and colour factor three.
4. Deleting quarks makes the $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$ and $\mathrm{U}(1)_Y^3$ sums nonzero.
5. No colour anomaly, no colour $\theta$ term, no colour instanton; the electroweak sphaleron remains a classical saddle.
6. Ward and Slavnov–Taylor identities hold; the global $B+L$ anomaly is nonperturbative.

## Cross-Links

The quantum counterterms are [The Regulator and the Subtraction of the Electroweak Model](the-regulator-and-the-subtraction-of-the-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The hypercharges are [The Electroweak Symmetry Group and the Hypercharge Assignment](the-electroweak-symmetry-group-and-the-hypercharge-assignment-the-group-and-the-derived-y.html). The lepton-only branch is [The Lepton-Only Electroweak Model Is Anomalous](the-lepton-only-electroweak-model-is-anomalous-why-quarks-cannot-be-deleted.html).
