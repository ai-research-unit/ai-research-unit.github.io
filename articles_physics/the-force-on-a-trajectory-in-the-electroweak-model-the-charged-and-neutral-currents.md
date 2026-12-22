# __The Force on a Trajectory in the Electroweak Model: The Charged and Neutral Currents__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-electroweak-model-the-charged-and-neutral-currents_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** In the trajectory (guidance-equation) language, a point particle's worldline is tangent to the conserved current, $v_{\imath}=j_{\imath}/\rho$. For a charged particle this reproduces the Lorentz force with the electromagnetic field strength; for a neutral particle the $Z$ current gives a neutral-current force proportional to $g_Z$ and suppressed by $M_Z^2$ at low energy. There is no colour force because there is no colour connection or colour current. The force is read from the same charged and neutral currents that enter the quantum amplitudes.

**The answer.**

$$
\boxed{\;
v_{\imath}=\frac{j_{\imath}}{\rho},\qquad
m\frac{d^2x_{\imath}}{d\tau^2}=qF_{\imath\jmath}u_{\jmath}
+\frac{g}{\cos\theta_W}\big(g_V F_{Z,\imath\jmath}+g_A\sum_{\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}u_\rho\partial_\sigma\big)u_{\jmath}+\cdots
\;}
$$

where the ellipsis denotes contact and recoil terms from the finite $W,Z$ masses; in the local limit the neutral-current force is suppressed by $1/M_Z^2$. No colour term appears.

## The Guidance Current and the Trajectory Equation

Write the matter current as $j_{\imath}=\sum_f n_f\bar\psi_f\mathbf{g}_{\imath}\psi_f$ and the density as $\rho=j_{0}$. The guidance equation equates the trajectory four-velocity to the normalized current,

$$
\frac{dx_{\imath}}{d\tau}=\frac{j_{\imath}}{\sqrt{j_{\jmath} j_{\jmath}}} ,
$$

which in the non-relativistic limit gives the velocity field $v_{i}=j_{i}/j_{0}$. Differentiating along the trajectory gives the acceleration, which for a Dirac field in an external electromagnetic field is the Lorentz force $m\ddot x_{i}=q(E_{i}+\epsilon_{ijk}v_jB_k)$. The same derivation applied to a $Z$ current gives a neutral-current force with vector and axial pieces; the axial piece involves the spin density and is the classical limit of the axial $Z$ coupling.

The electromagnetic force acts on all charged fields with strength $eQ$, independent of chirality. The $W$ charged current couples only left-handed fields and changes flavour; a trajectory in a non-abelian background experiences a force containing the $W_{\pm}$ field strength and the CKM mixing, with the corresponding suppression at low energy. Quarks are colour-degenerate: the force on each of the three copies is identical and no colour term appears because there is no colour field.

## Table of Forces

| interaction | current | force strength | chirality | colour |
|---|---|---|---|---|
| electromagnetic | $J_{\mathrm{em},\imath}=\sum_f n_f Q_f\bar f\mathbf{g}_{\imath} f$ | $\hat e Q$ | vector | multiplicity $3$ on quarks; no force |
| neutral weak | $J_{\imath,Z}=\sum_f n_f\bar f\mathbf{g}_{\imath}(T_3P_L-Qs_W^2)f$ | $g/\cos\theta_W$ (local: $G_F$) | $V,A$; $g_A=T_3$ | multiplicity $3$; no force |
| charged weak | $J_{W,\pm,\imath}$ with $V_{\mathrm{CKM}}$ | $g/\sqrt2$ (local: $G_F$) | left-handed only | multiplicity $3$; no force |
| colour | none | $0$ | — | no colour field |

In the local limit $M_W,M_Z\to\infty$ the weak forces reduce to Fermi contact terms proportional to $G_F$, which is why they are negligible on macroscopic trajectories compared with electromagnetism. The exact tree-level propagator $1/(q^2-M_{W,Z}^2)$ gives a Yukawa-like short-range force; for a neutral particle the leading long-range force vanishes because the photon coupling is zero and the $Z$ exchange has range $1/M_Z$.

## Coupling to Spin and Conservation

A charged trajectory in a magnetic field also feels the Stern–Gerlach force from the magnetic moment $g=2$ (with the standard electroweak correction); this follows from the spin-dependent part of the current. A neutral trajectory with spin can feel the $Z$ axial current through spin polarization, but the effect is proportional to $G_F$ and tiny at low energy. For an unpolarized beam the axial force averages out.

The currents are conserved on shell: $\partial_{\imath} J_{\mathrm{em},\imath}=0$, and the full $W,Z$ currents are conserved up to the scalar and Goldstone contributions in the gauge-invariant combination. The trajectory force therefore preserves the associated charges. There is no colour charge to preserve and no colour current to source a force. The Standard Model's extra colour force term is absent here; [the QCD+QED trajectory article](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html) keeps the colour force of the parent.

Checks: electromagnetic force is $eQ$ vector; neutral-current force is suppressed by $1/M_Z^2$; charged-current force is left-handed and flavour mixing; quark forces carry no colour generator; no colour current exists; local limit gives $G_F$ contact terms.

## Detail: The Charged and Neutral Currents
This article follows the equations of motion that the density produces, keeping the four electroweak connections, the twelve species and the single doublet in view.

The central relation of the article is

$$
\boxed{\;
v_{\imath}=\frac{j_{\imath}}{\rho},\qquad
m\frac{d^2x_{\imath}}{d\tau^2}=qF_{\imath\jmath}u_{\jmath}
+\frac{g}{\cos\theta_W}\big(g_V F_{Z,\imath\jmath}+g_A\sum_{\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}u_\rho\partial_\sigma\big)u_{\jmath}+\cdots
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** where the ellipsis denotes contact and recoil terms from the finite $W,Z$ masses; in the local limit the neutral-current force is suppressed by $1/M_Z^2$. No colour term appears.

**Step 2.** Write the matter current as $j_{\imath}=\sum_f n_f\bar\psi_f\mathbf{g}_{\imath}\psi_f$ and the density as $\rho=j_{0}$. The guidance equation equates the trajectory four-velocity to the normalized current,

**Step 3.** which in the non-relativistic limit gives the velocity field $v_{i}=j_{i}/j_{0}$. Differentiating along the trajectory gives the acceleration, which for a Dirac field in an external electromagnetic field is the Lorentz force $m\ddot x_{i}=q(E_{i}+\epsilon_{ijk}v_jB_k)$.

**Step 4.** The electromagnetic force acts on all charged fields with strength $eQ$, independent of chirality. The $W$ charged current couples only left-handed fields and changes flavour; a trajectory in a non-abelian background experiences a force containing the $W_{\pm}$ field strength and the CKM mixing, with the corresponding suppression at low energy.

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

Applied to this article, the ledger gives: The Charged and Neutral Currents is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- where the ellipsis denotes contact and recoil terms from the finite $W,Z$ masses; in the local limit the neutral-current force is suppressed by $1/M_Z^2$.
- The guidance equation equates the trajectory four-velocity to the normalized current, which in the non-relativistic limit gives the velocity field $v_{i}=j_{i}/j_{0}$.
- In the local limit $M_W,M_Z\to\infty$ the weak forces reduce to Fermi contact terms proportional to $G_F$, which is why they are negligible on macroscopic trajectories compared with electromagnetism.
- There is no colour charge to preserve and no colour current to source a force.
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
Read this article alongside its checks and cross-links. The central content is the charged and neutral currents. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Force on a Trajectory in the Electroweak Model: The Charged and Neutral Currents states one part of the Electroweak Model: the charged and neutral currents. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Applications of the Electroweak Model: Muon Decay, Neutrino Scattering and Electroweak Precision](the-applications-of-the-electroweak-model-muon-decay-neutrino-scattering-and-electroweak-precision.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Cross-Links

The currents are derived in [The Charged-Current and Neutral-Current Pieces of the Electroweak Model](the-charged-current-and-neutral-current-pieces-of-the-electroweak-model.html). The tree amplitudes are [The Tree Amplitudes of the Electroweak Model](the-tree-amplitudes-of-the-electroweak-model-muon-decay-neutrino-scattering-and-w-z-production.html). The classical limit is [The Classical Limit of the Electroweak Model](the-classical-limit-of-the-electroweak-model-alpha-pi-and-the-width-it-deletes.html).
