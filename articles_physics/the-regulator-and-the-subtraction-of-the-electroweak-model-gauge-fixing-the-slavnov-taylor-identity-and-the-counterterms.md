# __The Regulator and the Subtraction of the Electroweak Model: Gauge Fixing, the Slavnov–Taylor Identity and the Counterterms__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-the-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The Electroweak Model is renormalizable. After gauge fixing and ghost introduction, the Slavnov–Taylor identities protect the gauge structure, and the divergences are absorbed by counterterms of the same dimension-four form: gauge kinetic, fermion kinetic, scalar kinetic and potential, and Yukawa. The counterterms correspond to the seventeen physical parameters plus field renormalizations and gauge-fixing renormalization; no colour counterterm exists because colour is not gauged.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{ct}}
=-\tfrac14\delta Z_W W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14\delta Z_B B_{\imath\jmath}B_{\imath\jmath}
+\sum_q3\,\delta Z_q\bar q\mathbf D q+\sum_\ell\delta Z_\ell\bar\ell\mathbf D\ell
+\delta Z_H|D H|^2-\delta\mu^2H^\dagger H+\delta\lambda(H^\dagger H)^2+\delta\mathcal L_{\mathrm{Yuk}} ;
\;}
$$

with $\delta Z_W=2\delta g/g+\delta Z_{W,\mathrm{field}}$ in the gauge coupling combination fixed by the Slavnov–Taylor identity.

## Gauge Fixing and Slavnov–Taylor

The gauge-fixing and ghost terms are

$$
\mathcal L_{\mathrm{gf+gh}}=-\frac{1}{2\xi_W}(\partial_{\imath} W_{a,\imath})^2-\frac{1}{2\xi_B}(\partial_{\imath} B_{\imath})^2
+\bar c_{a}\big(-\partial_{\imath} D_{\imath,ac}\big)c_{c}+\bar c_{B}(-\partial^2)c_{B} ,
$$

with three $\mathrm{SU}(2)_L$ ghosts and one decoupled abelian ghost. The BRST transformation is nilpotent and leaves the total action invariant. The Slavnov–Taylor identity is the quantum statement of this invariance:

$$
\mathcal S(\Gamma)=0,\qquad
\mathcal S(\Gamma)=\int d^4x\left[\frac{\delta\Gamma}{\delta W_{a,\imath}}\frac{\delta\Gamma}{\delta c_{a}}+\frac{\delta\Gamma}{\delta B_{\imath}}\frac{\delta\Gamma}{\delta c_{B}}+\cdots\right],
$$

where the ellipsis contains the ghost, Goldstone and matter BRST variations. It constrains the divergent counterterms to be gauge-invariant combinations; the gauge-fixing and ghost renormalization is fixed by the same identity. The physical S-matrix is independent of $\xi_W,\xi_B$.

The gauge anomaly cancellation conditions of [the anomaly article](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html) are required for the Slavnov–Taylor identity to survive at one loop. With the Standard Model hypercharges and colour factor three on quarks, the three anomaly sums vanish; without quarks they do not, which is why the lepton-only branch is inconsistent.

## Counterterms and Regularization

A gauge-invariant regularization such as dimensional regularization with anticommuting $\mathsf{V}_{\mathrm{vol}}$ in the 't Hooft–Veltman scheme (or a Pauli–Villars regulator respecting the symmetries) preserves the Slavnov–Taylor identity and the anomaly structure. The one-loop divergences are local dimension-four polynomials in the fields and are absorbed by the counterterm Lagrangian above. The independent counterterms map to:

| counterterm | physical parameter(s) | number |
|---|---|---|
| gauge kinetic $W,B$ and coupling renormalization | $g,g_{\mathrm Y}$ (or $e,\sin^2\theta_W$) | $2$ |
| scalar potential $\delta\mu^2,\delta\lambda$ | $v,m_h$ | $2$ |
| Yukawa matrices $\delta Y_{u},\delta Y_{d},\delta Y_{e}$ | nine fermion masses, four CKM parameters | $13$ |
| wave-function renormalizations | absorbed into field normalization | not physical |
| gauge-fixing and ghost | $\xi_W,\xi_B$; unphysical | not physical |

The count of physical counterterm combinations is $2+2+13=17$, matching the parameter count. There is no counterterm for a colour coupling, no colour field-strength renormalization, no $\theta_{\mathrm{QCD}}$ counterterm and no gluon wave-function renormalization: those terms do not exist in the Electroweak Model. The Standard Model's extra counterterms for $g_s$ and $\theta_{\mathrm{QCD}}$ belong to the parent theory only.

Fermion mass and CKM counterterms respect the chiral structure: the Yukawa matrices are renormalized multiplicatively and additively, and the CKM matrix is renormalized by finite field rotations; the physical Jarlskog invariant is RG invariant. The scalar quartic and mass are renormalized with the tadpole condition fixing $v$; in the on-shell scheme the physical Higgs mass and $v$ are inputs. The gauge couplings are renormalized in a chosen scheme (on-shell or $\overline{\mathrm{MS}}$); the difference is a finite redefinition of the seventeen parameters.

## Detail: Gauge Fixing, the Slavnov–Taylor Identity and the Counterterms
This article is about the shape of the model rather than a new dynamical calculation: the group, the field content and the boundary conditions determine what can be written.

The central relation of the article is

$$
\boxed{\;
\mathcal L_{\mathrm{ct}}
=-\tfrac14\delta Z_W W_{a,\imath\jmath}W_{a,\imath\jmath}-\tfrac14\delta Z_B B_{\imath\jmath}B_{\imath\jmath}
+\sum_q3\,\delta Z_q\bar q\mathbf D q+\sum_\ell\delta Z_\ell\bar\ell\mathbf D\ell
+\delta Z_H|D H|^2-\delta\mu^2H^\dagger H+\delta\lambda(H^\dagger H)^2+\delta\mathcal L_{\mathrm{Yuk}} ;
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** with $\delta Z_W=2\delta g/g+\delta Z_{W,\mathrm{field}}$ in the gauge coupling combination fixed by the Slavnov–Taylor identity.

**Step 2.** with three $\mathrm{SU}(2)_L$ ghosts and one decoupled abelian ghost. The BRST transformation is nilpotent and leaves the total action invariant. The Slavnov–Taylor identity is the quantum statement of this invariance:

**Step 3.** where the ellipsis contains the ghost, Goldstone and matter BRST variations. It constrains the divergent counterterms to be gauge-invariant combinations; the gauge-fixing and ghost renormalization is fixed by the same identity. The physical S-matrix is independent of $\xi_W,\xi_B$.

**Step 4.** The gauge anomaly cancellation conditions of [the anomaly article](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html) are required for the Slavnov–Taylor identity to survive at one loop.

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

Applied to this article, the ledger gives: Gauge Fixing, the Slavnov–Taylor Identity and the Counterterms is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- There is no counterterm for a colour coupling, no colour field-strength renormalization, no $\theta_{\mathrm{QCD}}$ counterterm and no gluon wave-function renormalization: those terms do not exist in the Electroweak Model.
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
Read this article alongside its checks and cross-links. The central content is gauge fixing, the slavnov–taylor identity and the counterterms. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Regulator and the Subtraction of the Electroweak Model: Gauge Fixing, the Slavnov–Taylor Identity and the Counterterms states one part of the Electroweak Model: gauge fixing, the slavnov–taylor identity and the counterterms. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The CKM Matrix, CP Violation and the PMNS Matrix in the Electroweak Model](the-ckm-matrix-cp-violation-and-the-pmns-matrix-in-the-electroweak-model.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Checks

1. Gauge-fixing terms for $W_{a}$ and $B$; three $\mathrm{SU}(2)_L$ ghosts and one decoupled abelian ghost; no colour ghosts.
2. Slavnov–Taylor identity constrains counterterms to gauge-invariant dimension-four operators.
3. Anomaly sums vanish with colour factor three on quarks; lepton-only fails.
4. Counterterms renormalize $g,g_{\mathrm Y},v,m_h$, nine masses, four CKM parameters: $17$ physical combinations.
5. Wave-function, $\xi$ and ghost renormalizations are unphysical and cancel in the S-matrix.
6. No colour coupling, colour field strength, gluon or strong-angle counterterm exists.

## Cross-Links

The quantum promotion is [The Promotion of the Electroweak System](the-promotion-of-the-electroweak-system-mode-expansions-gauge-fixing-and-the-ghosts.html). The one-loop coefficients are [The One-Loop Coefficient of the Electroweak Model](the-one-loop-coefficient-of-the-electroweak-model-the-beta-functions-of-g-and-g-y-the-top-yukawa-and-the-higgs-quartic.html). The anomaly is [The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html).
