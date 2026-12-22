# __The Chain of the Electroweak Model: The Propagators, the Generating Functional and the Amplitudes__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-chain-of-the-electroweak-model-the-propagators-the-generating-functional-and-the-amplitudes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The quantum Electroweak Model is defined by a path integral over four gauge connections, the scalar doublet and twelve fermion species with colour multiplicity three on quarks. The generating functional $Z[J,\bar\eta,\eta]$ with gauge fixing and ghosts yields the propagators: the massless photon, the massive $W_{\pm}$ and $Z$, fermion and scalar propagators, and ghost propagators. Connected and amputated Green's functions give the amplitudes; the colour multiplicity enters as an overall factor in quark loops and external quark sums, not as a colour propagator.

**The answer.**

$$
\boxed{\;
\Delta_{A,\imath\jmath}(q)=\frac{-i\delta_{\imath\jmath}}{q^2+i\epsilon},\quad
\Delta_{Z,\imath\jmath}(q)=\frac{-i(\delta_{\imath\jmath}-q_{\imath} q_{\jmath}/M_Z^2)}{q^2-M_Z^2+i\epsilon},\quad
\Delta_{W,\imath\jmath}(q)=\frac{-i(\delta_{\imath\jmath}-q_{\imath} q_{\jmath}/M_W^2)}{q^2-M_W^2+i\epsilon}
\;}
$$

in unitary gauge; in $R_\xi$ gauges the longitudinal numerator is replaced by $-i(\delta_{\imath\jmath}-(1-\xi)q_{\imath} q_{\jmath}/(q^2-\xi M^2))/(q^2-M^2+i\epsilon)$. The fermion propagator is $S_f(q)=i\bigl(i\sum_{\imath} q_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m_f\bigr)/(q^2-m_f^2+i\epsilon)$; the ghost propagator is $i/(q^2-\xi M^2+i\epsilon)$ for the adjoint $\mathrm{SU}(2)_L$ ghosts.

## The Generating Functional

The path integral is

$$
Z[J,\bar\eta,\eta]
=\int\mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D\psi\,\mathcal D\bar\psi\,
\exp\left[i\int d^4x\left(\mathcal L_{\mathrm{EW}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+J_{\imath,a}W_{a,\imath}+J_{B,\imath} B_{\imath}+\bar\eta\psi+\bar\psi\eta\right)\right],
$$

with a factor three for the three degenerate colour copies in the quark measure (or equivalently three identical quark fields with no colour interaction). The gauge-fixing and ghost terms remove the overcounting of gauge orbits. The Schwinger–Dyson equations follow from invariance of the measure and give the Ward and Slavnov–Taylor identities among Green's functions. Sources for the ghost fields and for the Nakanishi–Lautrup fields complete the BRST doublets; physical amplitudes are independent of the sources and of $\xi$.

The generating functional of connected Green's functions is $W=-i\ln Z$, and the effective action is the Legendre transform $\Gamma$. The tree-level $\Gamma$ is the classical action with the gauge fixing and ghosts; quantum corrections add the one-loop determinant and higher loops. There is no colour integration and no colour source in the measure; the quark source $\bar\eta$ carries a colour copy label of dimension three but the action is diagonal in it and no colour gauge field couples.

## Propagators and the Colour Factor

| field | propagator | mass | colour factor |
|---|---|---|---|
| photon $A_{\imath}$ | $-i\delta_{\imath\jmath}/(q^2+i\epsilon)$ | $0$ | none |
| $Z_{\imath}$ | $-i(\delta_{\imath\jmath}-q_{\imath} q_{\jmath}/M_Z^2)/(q^2-M_Z^2+i\epsilon)$ | $M_Z$ | none |
| $W_{\pm,\imath}$ | $-i(\delta_{\imath\jmath}-q_{\imath} q_{\jmath}/M_W^2)/(q^2-M_W^2+i\epsilon)$ | $M_W$ | none |
| fermion $\psi_f$ | $i\bigl(i\sum_{\imath} q_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m_f\bigr)/(q^2-m_f^2+i\epsilon)$ | $m_f$ | $3$ for quark flavour sums, $1$ for leptons |
| Higgs $h$ | $i/(q^2-m_h^2+i\epsilon)$ | $m_h$ | none |
| $\mathrm{SU}(2)_L$ ghost $c_{a}$ | $i/(q^2-\xi_WM_W^2+i\epsilon)$ | $\sqrt{\xi_W}M_W$ | none |

The three display propagators in the boxed answer are the photon, $Z$ and $W$; the scalar and fermion propagators are added for completeness. A closed quark loop is multiplied by three because of the degenerate copies; an external quark state is summed over three copies. There is no colour propagator, since no colour generator appears in the action.

## Amplitudes from Amputated Green's Functions

The S-matrix element is obtained from the LSZ reduction of the connected Green's function, with external legs amputated and multiplied by wave-function factors. The tree-level amplitudes use the propagators above and the vertices of [the Feynman-rules article](the-electroweak-feynman-rules-three-propagators-the-charged-and-neutral-vertices-and-the-tree-amplitudes.html). At one loop, the ghost and Goldstone internal lines restore gauge invariance and $\xi$-cancellation; the counterterms renormalize the gauge couplings, masses, Yukawa matrices and scalar quartic, while no colour counterterm exists. The anomaly conditions of [the anomaly article](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html) ensure that the gauge symmetry is not broken by the quantum measure.

Checks: four gauge fields and their propagators; one scalar; twelve species with factor three on quarks; ghost propagator present for $\mathrm{SU}(2)_L$ but no colour ghost; photon massless; $W,Z$ massive with Proca numerators; amplitudes $\xi$-independent; no colour exchange.

## Detail: The Propagators, the Generating Functional and the Amplitudes
This article passes from the classical density to the quantum bookkeeping: modes, gauge fixing, propagators or loops, with the colour multiplicity kept as a plain factor of three.

The central relation of the article is

$$
\boxed{\;
\Delta_{A,\imath\jmath}(q)=\frac{-i\delta_{\imath\jmath}}{q^2+i\epsilon},\quad
\Delta_{Z,\imath\jmath}(q)=\frac{-i(\delta_{\imath\jmath}-q_{\imath} q_{\jmath}/M_Z^2)}{q^2-M_Z^2+i\epsilon},\quad
\Delta_{W,\imath\jmath}(q)=\frac{-i(\delta_{\imath\jmath}-q_{\imath} q_{\jmath}/M_W^2)}{q^2-M_W^2+i\epsilon}
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** in unitary gauge; in $R_\xi$ gauges the longitudinal numerator is replaced by $-i(\delta_{\imath\jmath}-(1-\xi)q_{\imath} q_{\jmath}/(q^2-\xi M^2))/(q^2-M^2+i\epsilon)$. The fermion propagator is $S_f(q)=i\bigl(i\sum_{\imath} q_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m_f\bigr)/(q^2-m_f^2+i\epsilon)$; the ghost propagator is $i/(q^2-\xi M^2+i\epsilon)$ for the adjoint $\mathrm{SU}(2)_L$ ghosts.

**Step 2.** with a factor three for the three degenerate colour copies in the quark measure (or equivalently three identical quark fields with no colour interaction). The gauge-fixing and ghost terms remove the overcounting of gauge orbits.

**Step 3.** The generating functional of connected Green's functions is $W=-i\ln Z$, and the effective action is the Legendre transform $\Gamma$. The tree-level $\Gamma$ is the classical action with the gauge fixing and ghosts; quantum corrections add the one-loop determinant and higher loops.

**Step 4.** The three display propagators in the boxed answer are the photon, $Z$ and $W$; the scalar and fermion propagators are added for completeness. A closed quark loop is multiplied by three because of the degenerate copies; an external quark state is summed over three copies. There is no colour propagator, since no colour generator appears in the action.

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

Applied to this article, the ledger gives: The Propagators, the Generating Functional and the Amplitudes is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- with a factor three for the three degenerate colour copies in the quark measure (or equivalently three identical quark fields with no colour interaction).
- There is no colour propagator, since no colour generator appears in the action.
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
Read this article alongside its checks and cross-links. The central content is the propagators, the generating functional and the amplitudes. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Chain of the Electroweak Model: The Propagators, the Generating Functional and the Amplitudes states one part of the Electroweak Model: the propagators, the generating functional and the amplitudes. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Promotion of the Electroweak System: Mode Expansions, Gauge Fixing and the Ghosts](the-promotion-of-the-electroweak-system-mode-expansions-gauge-fixing-and-the-ghosts.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Cross-Links

The mode expansion and ghosts are [The Promotion of the Electroweak System](the-promotion-of-the-electroweak-system-mode-expansions-gauge-fixing-and-the-ghosts.html). The vertices are [The Electroweak Feynman Rules](the-electroweak-feynman-rules-three-propagators-the-charged-and-neutral-vertices-and-the-tree-amplitudes.html). The tree amplitudes are [The Tree Amplitudes of the Electroweak Model](the-tree-amplitudes-of-the-electroweak-model-muon-decay-neutrino-scattering-and-w-z-production.html).
