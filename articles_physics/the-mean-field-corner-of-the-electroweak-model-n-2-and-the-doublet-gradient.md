# __The Mean-Field Corner of the Electroweak Model: $N=2$ and the Doublet Gradient__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-mean-field-corner-of-the-electroweak-model-n-2-and-the-doublet-gradient_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** In the mean-field corner the scalar doublet is treated as an $N=2$ complex multiplet whose expectation value is uniform and whose fluctuations are expanded in gradients. The mean-field approximation replaces the quantum scalar field by its expectation plus Gaussian fluctuations; the leading effective action is the local potential plus the gradient term $Z_{\imath}(D_{\imath} H)^\dagger(D_{\imath} H)$. For $N=2$ the doublet has four real components, and the three Goldstone directions and the radial mode are the fluctuation spectrum around the mean field. There is no colour mean field because colour is not gauged; colour multiplicity three acts only on the quark loops.

**The answer.**

$$
\boxed{\;
H=\frac{1}{\sqrt2}\begin{pmatrix}0\\ v+h(x)\end{pmatrix}+G(x),\qquad
\Gamma_{\mathrm{MF}}[H]=\int d^4x\left[Z\,|D_{\imath} H|^2-V_{\mathrm{eff}}(H^\dagger H)\right],
\quad N=2\ \text{complex (4 real)};
\;}
$$

the gradient expansion keeps the two-derivative term; higher-derivative terms are suppressed by the cutoff scale.

## The N=2 Doublet and Mean Field

The doublet $H=(H_{+},H_{0})$ has $N=2$ complex components, equivalently four real scalar fields. In the unbroken phase the global symmetry is $O(4)\simeq\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ (with hypercharge embedded), and the mean-field order parameter is the vector of four real fields. The mean-field approximation assumes a translation-invariant expectation $\langle H\rangle$ and treats the fluctuations $\delta H$ at Gaussian level. The effective potential $V_{\mathrm{eff}}(H^\dagger H)$ is the zero-gradient part of the effective action; its minimum determines the broken phase, and its curvature determines the radial Higgs mass and the Goldstone masses (zero in the absence of gauge fields, eaten by $W,Z$ after gauging).

The gradient term is fixed by gauge invariance and the wave-function renormalization: $Z\,|D_{\imath} H|^2$ with $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}Y B_{\imath}$. In the mean-field approximation $Z$ is taken at tree level or at one loop; the expansion in gradients is the derivative expansion with cutoff $\Lambda$, and the neglected terms are $O(\partial^4/\Lambda^4, \partial^2H^2/\Lambda^2)$. The doublet gradient controls the Goldstone kinetic terms and the gauge-boson mass terms; the ratio $M_W^2/m_h^2$ reflects the curvature of the potential and the gradient normalization.

## Fluctuations and Absence of Colour

Expanding around the mean field, the radial fluctuation $h$ has mass $m_h^2=2\lambda v^2$ (or the physical renormalized mass) and the three angular fluctuations are the Goldstones, which become the longitudinal polarizations of $W_{\pm},Z$ in the unitary gauge. The mean-field fluctuation determinant contributes the one-loop effective potential; the gradient expansion organizes the momentum dependence of the self-energy. There is no colour mean field, no colour condensate and no colour gradient term; the quarks contribute to the scalar effective potential through the Yukawa coupling and colour multiplicity three, but there is no independent colour order parameter.

The mean-field treatment is controlled by the loop expansion and by the number of components; for $N=2$ it is a four-component $\mathrm{O}(4)$ model, not a large-$N$ limit. The approximations are valid for weak coupling and slowly varying fields; near the electroweak crossover the fluctuations are large and the mean-field treatment needs the thermal resummation of [the thermodynamics article](the-electroweak-thermodynamics-the-w-z-bath-the-doublet-and-the-equation-of-state.html). The absence of a colour sector removes any colour condensate or colour gradient and simplifies the mean-field content to the electroweak doublet and gauge fields only.

Checks: $N=2$ complex doublet (four real components); mean-field effective action with local potential and gradient term; radial mode mass $2\lambda v^2$; three Goldstones eaten; derivative expansion cutoff-suppressed; colour multiplicity three only in quark loops; no colour condensate or colour gradient.

## Detail: $N=2$ and the Doublet Gradient
This article isolates one corner of the Electroweak Model by taking a limit or deleting a sector, and records both what survives and what the limit removes.

The central relation of the article is

$$
\boxed{\;
H=\frac{1}{\sqrt2}\begin{pmatrix}0\\ v+h(x)\end{pmatrix}+G(x),\qquad
\Gamma_{\mathrm{MF}}[H]=\int d^4x\left[Z\,|D_{\imath} H|^2-V_{\mathrm{eff}}(H^\dagger H)\right],
\quad N=2\ \text{complex (4 real)};
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** the gradient expansion keeps the two-derivative term; higher-derivative terms are suppressed by the cutoff scale.

**Step 2.** The doublet $H=(H_{+},H_{0})$ has $N=2$ complex components, equivalently four real scalar fields. In the unbroken phase the global symmetry is $O(4)\simeq\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ (with hypercharge embedded), and the mean-field order parameter is the vector of four real fields.

**Step 3.** The gradient term is fixed by gauge invariance and the wave-function renormalization: $Z\,|D_{\imath} H|^2$ with $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}Y B_{\imath}$.

**Step 4.** Expanding around the mean field, the radial fluctuation $h$ has mass $m_h^2=2\lambda v^2$ (or the physical renormalized mass) and the three angular fluctuations are the Goldstones, which become the longitudinal polarizations of $W_{\pm},Z$ in the unitary gauge.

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

Applied to this article, the ledger gives: $N=2$ and the Doublet Gradient is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- The mean-field treatment is controlled by the loop expansion and by the number of components; for $N=2$ it is a four-component $\mathrm{O}(4)$ model, not a large-$N$ limit.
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
Read this article alongside its checks and cross-links. The central content is $n=2$ and the doublet gradient. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Mean-Field Corner of the Electroweak Model: $N=2$ and the Doublet Gradient states one part of the Electroweak Model: $n=2$ and the doublet gradient. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Decoupling Corner of the Electroweak Model: $\Lambda$ at $M_W$ and the Fermi Constant](the-decoupling-corner-of-the-electroweak-model-lambda-at-m-w-and-the-fermi-constant.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Cross-Links

The symmetry breaking is [Electroweak Symmetry Breaking](electroweak-symmetry-breaking-in-the-electroweak-model-the-doublet-the-potential-and-the-vector-boson-masses.html). The thermodynamics is [The Electroweak Thermodynamics](the-electroweak-thermodynamics-the-w-z-bath-the-doublet-and-the-equation-of-state.html). The effective theory is [The Effective Theory of the Electroweak Model](the-effective-theory-of-the-electroweak-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html).
