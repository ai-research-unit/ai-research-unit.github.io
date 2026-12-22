# __The Electroweak Fluid: The Four-Carrier Chart, the Doublet Chart and the Multi-Fluid Rule__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-electroweak-fluid-the-four-carrier-chart-the-doublet-chart-and-the-multi-fluid-rule_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The electroweak fluid description has two charts: the four-carrier chart ($W_{+},W_{-},Z,A$) with conserved currents and the doublet chart $H$ with four real components (modulus and three Goldstone directions). The multi-fluid rule assigns one fluid per fermion species, with colour multiplicity three on quark fluids and multiplicity one on lepton fluids. No colour carrier exists because colour is not gauged; the quark fluids are three identical copies moving in the same electroweak fields.

**The answer.**

$$
\boxed{\;
\partial_{\imath} J_{a,\imath}+g\epsilon_{abc}W_{b,\imath} J_{c,\imath}=0,\qquad
\partial_{\imath} J_{Y,\imath}=0,\qquad
\partial_{\imath} J_{\mathrm{em},\imath}=0;
\qquad
J_{\imath,f}=n_f\,\bar\psi_f\mathbf{g}_{\imath}\psi_f,\quad n_f=3\ (\text{quarks}),\ 1\ (\text{leptons}).
\;}
$$

## The Four-Carrier Chart

The gauge carriers are the four connections. In the broken basis they are the charged $W_{\pm}$, the neutral $Z$, and the photon $A$. The corresponding currents are

$$
J_{\mathrm{em},\imath}=\sum_f n_fQ_f\bar f\mathbf{g}_{\imath} f,\qquad
J_{\imath,Z}=\sum_f n_f\bar f\mathbf{g}_{\imath}(T_3P_L-Q_f s_W^2)f,\qquad
J_{W,+,\imath}=\frac{1}{\sqrt2}\sum_f n_f\,\bar f'\mathbf{g}_{\imath}(V P_L)f .
$$

The fluid equations are the covariant conservation laws obtained by taking the divergence of the Yang–Mills equations. In the unbroken basis the $\mathrm{SU}(2)_L$ current obeys $\partial_{\imath} J_{a,\imath}+g\epsilon_{abc}W_{b,\imath} J_{c,\imath}=0$ and the hypercharge current is conserved, $\partial_{\imath} J_{Y,\imath}=0$. The two combine to the electromagnetic current conservation of the broken phase. The sources are the fluid densities and velocities; a fluid element moves along the guidance velocity $v_{\imath}=J_{\imath}/\rho$ discussed in [the trajectory article](the-force-on-a-trajectory-in-the-electroweak-model-the-charged-and-neutral-currents.html).

The four carriers are not independent ideal fluids: they share the same matter sources and interact through the non-abelian $W$ self-interactions. In the broken phase the photon fluid couples to $Q$, the $Z$ fluid to $T_3-Q s_W^2$, and the charged carriers to left-handed flavour-changing currents. The equations close with the constitutive relations of the fermion fluids and the scalar condensate.

## The Doublet Chart

The scalar doublet $H$ has four real components. Writing $H=\rho\,U(\theta)$ with $\rho\ge0$ the modulus and $U\in\mathrm{SU}(2)$ the angular part, the doublet chart separates the radial fluid (the Higgs modulus) from the three Goldstone directions. At the vacuum $\rho=v/\sqrt2$ and the angular directions are pure gauge; the three Goldstone fluids are eaten by $W_{\pm},Z$. In the unbroken phase all four components are dynamical; the scalar kinetic term gives a $4$-component fluid with a global $\mathrm{SU}(2)\times\mathrm{U}(1)$ symmetry, and the potential supplies the pressure with minimum at $|H|^2=v^2/2$.

The doublet couples to the four carriers through $|D_{\imath} H|^2$; its hypercharge current contributes to $J_{Y,\imath}$ and its isospin current to $J_{a,\imath}$. The energy-momentum tensor of the scalar fluid is added to the fermion and gauge contributions; the total is conserved. No colour charge or colour fluid is associated with the doublet, which is a colour singlet.

## Multi-Fluid Rule

Each of the twelve fermion species is a separate fluid with its own density and velocity, coupled through the shared gauge fields. The rule is:

| fluid family | number of fluids | colour factor | gauge couplings |
|---|---|---|---|
| quark flavours (up-type, down-type) | $6$ flavours | $3$ identical copies each | $Q=T_3+Y$, left-handed $W$, neutral $Z$ |
| charged leptons | $3$ flavours | $1$ | $Q=-1$, left-handed $W$, neutral $Z$ |
| neutrinos | $3$ flavours | $1$ | $Q=0$, left-handed $W$, neutral $Z$ only |

The colour multiplicity three is a degeneracy: the three quark copies have identical charges, masses and equations of motion, so the total quark fluid is three times the single-copy fluid. There is no colour pressure, colour velocity or colour current; the quark copies do not exchange anything beyond the shared electroweak fields. The multi-fluid rule therefore reduces to twelve species with weights $3$ on the six quark families and $1$ on the six lepton families.

Checks: four gauge carriers ($W_{\pm},Z,A$); one doublet with four real components; twelve species with weights three on quarks; currents conserved with the covariant divergence; no colour fluid or colour charge; the Goldstone directions are gauge and eaten in the broken phase.

## Detail: The Four-Carrier Chart, the Doublet Chart and the Multi-Fluid Rule
This article passes from the classical density to the quantum bookkeeping: modes, gauge fixing, propagators or loops, with the colour multiplicity kept as a plain factor of three.

The central relation of the article is

$$
\boxed{\;
\partial_{\imath} J_{a,\imath}+g\epsilon_{abc}W_{b,\imath} J_{c,\imath}=0,\qquad
\partial_{\imath} J_{Y,\imath}=0,\qquad
\partial_{\imath} J_{\mathrm{em},\imath}=0;
\qquad
J_{\imath,f}=n_f\,\bar\psi_f\mathbf{g}_{\imath}\psi_f,\quad n_f=3\ (\text{quarks}),\ 1\ (\text{leptons}).
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** The gauge carriers are the four connections. In the broken basis they are the charged $W_{\pm}$, the neutral $Z$, and the photon $A$. The corresponding currents are

**Step 2.** The fluid equations are the covariant conservation laws obtained by taking the divergence of the Yang–Mills equations. In the unbroken basis the $\mathrm{SU}(2)_L$ current obeys $\partial_{\imath} J_{a,\imath}+g\epsilon_{abc}W_{b,\imath} J_{c,\imath}=0$ and the hypercharge current is conserved, $\partial_{\imath} J_{Y,\imath}=0$.

**Step 3.** The four carriers are not independent ideal fluids: they share the same matter sources and interact through the non-abelian $W$ self-interactions. In the broken phase the photon fluid couples to $Q$, the $Z$ fluid to $T_3-Q s_W^2$, and the charged carriers to left-handed flavour-changing currents.

**Step 4.** The scalar doublet $H$ has four real components. Writing $H=\rho\,U(\theta)$ with $\rho\ge0$ the modulus and $U\in\mathrm{SU}(2)$ the angular part, the doublet chart separates the radial fluid (the Higgs modulus) from the three Goldstone directions.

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

Applied to this article, the ledger gives: The Four-Carrier Chart, the Doublet Chart and the Multi-Fluid Rule is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- The four carriers are not independent ideal fluids: they share the same matter sources and interact through the non-abelian $W$ self-interactions.
- There is no colour pressure, colour velocity or colour current; the quark copies do not exchange anything beyond the shared electroweak fields.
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
Read this article alongside its checks and cross-links. The central content is the four-carrier chart, the doublet chart and the multi-fluid rule. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Electroweak Fluid: The Four-Carrier Chart, the Doublet Chart and the Multi-Fluid Rule states one part of the Electroweak Model: the four-carrier chart, the doublet chart and the multi-fluid rule. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Cross-Links

The field equations are [The Field Equation of the Electroweak Model](the-field-equation-of-the-electroweak-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html). The trajectory force is [The Force on a Trajectory in the Electroweak Model](the-force-on-a-trajectory-in-the-electroweak-model-the-charged-and-neutral-currents.html). The thermodynamic continuation is [The Electroweak Thermodynamics](the-electroweak-thermodynamics-the-w-z-bath-the-doublet-and-the-equation-of-state.html).
