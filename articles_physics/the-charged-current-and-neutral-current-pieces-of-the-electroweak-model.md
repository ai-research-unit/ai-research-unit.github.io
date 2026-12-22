# __The Charged-Current and Neutral-Current Pieces of the Electroweak Model__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-charged-current-and-neutral-current-pieces-of-the-electroweak-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** Expanding the fermion kinetic term in the mass basis produces three current couplings: the electromagnetic current with $eQ$, the weak charged current with $W_{\pm}$, and the neutral current with $Z$. The charged current changes fermion flavour through the CKM matrix and couples only to left-handed fields; the neutral current is diagonal in flavour and couples to both chiralities with $T_3-\sin^2\theta_WQ$. Every quark current sum carries colour multiplicity three, and there is no colour vertex.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{int},\mathrm{ferm}}
=eA_{\imath} J_{\mathrm{em},\imath}
+\frac{\hat g}{\sqrt2}\big(W_{+,\imath} J_{W,+,\imath}+W_{-,\imath} J_{W,-,\imath}\big)
+\frac{g}{\cos\theta_W}Z_{\imath} J_{\imath,Z} ,
\;}
$$

with $J_{\mathrm{em},\imath}=\sum_f n_f Q_f\bar f\mathbf{g}_{\imath} f$, $J_{\imath,Z}=\sum_f n_f\bar f\mathbf{g}_{\imath}(T_{3f}P_L-Q_f\sin^2\theta_W)f$, and $J_{W,+,\imath}=\sum_{\mathrm{gen}}\sum_{u,d}3\,V_{ud}^*\bar u_L\mathbf{g}_{\imath} d_L+\sum_\ell\bar\nu_L\mathbf{g}_{\imath} e_L$.

## The Three Couplings

| gauge boson | fermion current | chiral structure | flavour | colour factor in sum |
|---|---|---|---|---|
| $A$ | $eQ_f\bar f\mathbf{g}_{\imath} f$ | vector (both $L,R$ equally) | diagonal | $3$ for quarks, $1$ for leptons |
| $Z$ | $\dfrac{g}{\cos\theta_W}\bar f\mathbf{g}_{\imath}(T_3P_L-Q s_W^2)f$ | $g_L=T_3-Q s_W^2$, $g_R=-Q s_W^2$ | diagonal | $3$ for quarks, $1$ for leptons |
| $W_{\pm}$ | $\dfrac{g}{\sqrt2}\bar u_L\mathbf{g}_{\imath} V_{ud}d_L$ (and leptons) | left-handed only | CKM-mixed quarks; leptons diagonal | $3$ for quarks, $1$ for leptons |

Here $s_W^2=\sin^2\theta_W$, $P_L=(1-\mathsf{V}_{\mathrm{vol}})/2$, and $n_f$ is the colour multiplicity. The $Z$ couplings for a fermion with $T_3$ and $Q$ are $g_V=T_3-2Q s_W^2$ and $g_A=T_3$ in the convention where the overall factor is $g/(2\cos\theta_W)$; the two conventions differ only by the placement of the factor two.

For the left-handed fields the $W$ coupling is $g/\sqrt2$; for the right-handed fields it is zero. The $Z$ coupling preserves chirality, while the $W$ changes a left-handed up-type field into a left-handed down-type field. In the quark sector the mass-eigenstate rotations leave $V_{\mathrm{CKM}}=U_u^\dagger U_d$ in the charged current; in the neutral current the same rotations cancel because $U_u^\dagger U_u=U_d^\dagger U_d=1$ and the coupling is generation-universal. That is why the GIM mechanism operates at tree level for the $Z$ and why flavour-changing neutral currents are absent in the minimal model.

## The Charged Current

The charged-current Lagrangian is

$$
\mathcal L_{CC}
=\frac{\hat g}{\sqrt2}\sum_{\imath}\varepsilon_{\imath} W_{+,\imath}\left(\sum_{i,j=1}^3 3\,V_{ij}^{*}\,\bar u_{Li}\mathbf{g}_{\imath} d_{Lj}
+\sum_{i=1}^3\bar\nu_{Li}\mathbf{g}_{\imath} e_{Li}\right)+\mathrm{h.c.}
$$

The factor three is the colour multiplicity of every quark line; it is not a colour trace and there is no colour gauge field. The CKM matrix $V$ is unitary, with three angles and one CP-violating phase. The leptonic part is diagonal because the minimal model has massless neutrinos and one can choose the charged-lepton and neutrino bases simultaneously; with neutrino masses and the PMNS matrix the leptonic current would carry a mixing matrix analogous to $V$.

## The Neutral Current and the Photon

The neutral current is

$$
\mathcal L_{NC}
=\frac{g}{\cos\theta_W}\sum_{\imath}\varepsilon_{\imath} Z_{\imath}\sum_f n_f\,\bar f\mathbf{g}_{\imath}\left(T_{3f}P_L-Q_f\sin^2\theta_W\right)f
+e\sum_{\imath}\varepsilon_{\imath} A_{\imath}\sum_f n_f Q_f\,\bar f\mathbf{g}_{\imath} f .
$$

The photon coupling is purely vector and fixes the electric charge. The $Z$ coupling contains both vector and axial pieces; the axial coupling is nonzero for the left-handed doublets and zero for right-handed singlets, so parity is not conserved. The neutrino has $T_3=1/2$, $Q=0$, so its $Z$ coupling is purely left-handed with strength $1/2$; this is why the invisible $Z$ width counts three massless neutrinos without depending on $\sin^2\theta_W$ at tree level.

There is no colour exchange term: the quark currents are colour-blind bilinears summed over the three degenerate copies. A quark scattering amplitude through $W$, $Z$ or $\gamma$ therefore carries a factor three in the sum over colours, but no colour generator or colour average. The Standard Model's colour-current terms are simply absent here; [the QED current article](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html) gives the abelian limit and [the Standard Model neutral-current article](the-neutral-current-piece-two-coefficient-tables-and-the-two-zeros-that-are-not-the-same.html) gives the colour-carrying counterpart.

## Detail: The Charged-Current and Neutral-Current Pieces of the Electroweak Model
This article states one part of the Electroweak Model and separates its derivation from its imported input.

The central relation of the article is

$$
\boxed{\;
\mathcal L_{\mathrm{int},\mathrm{ferm}}
=eA_{\imath} J_{\mathrm{em},\imath}
+\frac{\hat g}{\sqrt2}\big(W_{+,\imath} J_{W,+,\imath}+W_{-,\imath} J_{W,-,\imath}\big)
+\frac{g}{\cos\theta_W}Z_{\imath} J_{\imath,Z} ,
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** with $J_{\mathrm{em},\imath}=\sum_f n_f Q_f\bar f\mathbf{g}_{\imath} f$, $J_{\imath,Z}=\sum_f n_f\bar f\mathbf{g}_{\imath}(T_{3f}P_L-Q_f\sin^2\theta_W)f$, and $J_{W,+,\imath}=\sum_{\mathrm{gen}}\sum_{u,d}3\,V_{ud}^*\bar u_L\mathbf{g}_{\imath} d_L+\sum_\ell\bar\nu_L\mathbf{g}_{\imath} e_L$.

**Step 2.** Here $s_W^2=\sin^2\theta_W$, $P_L=(1-\mathsf{V}_{\mathrm{vol}})/2$, and $n_f$ is the colour multiplicity. The $Z$ couplings for a fermion with $T_3$ and $Q$ are $g_V=T_3-2Q s_W^2$ and $g_A=T_3$ in the convention where the overall factor is $g/(2\cos\theta_W)$; the two conventions differ only by the placement of the factor two.

**Step 3.** For the left-handed fields the $W$ coupling is $g/\sqrt2$; for the right-handed fields it is zero. The $Z$ coupling preserves chirality, while the $W$ changes a left-handed up-type field into a left-handed down-type field.

**Step 4.** The factor three is the colour multiplicity of every quark line; it is not a colour trace and there is no colour gauge field. The CKM matrix $V$ is unitary, with three angles and one CP-violating phase.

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

Applied to this article, the ledger gives: The Charged-Current and Neutral-Current Pieces of the Electroweak Model is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- The factor three is the colour multiplicity of every quark line; it is not a colour trace and there is no colour gauge field.
- The $Z$ coupling contains both vector and axial pieces; the axial coupling is nonzero for the left-handed doublets and zero for right-handed singlets, so parity is not conserved.
- There is no colour exchange term: the quark currents are colour-blind bilinears summed over the three degenerate copies.
- A quark scattering amplitude through $W$, $Z$ or $\gamma$ therefore carries a factor three in the sum over colours, but no colour generator or colour average.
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
Read this article alongside its checks and cross-links. The central content is the charged-current and neutral-current pieces of the electroweak model. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Charged-Current and Neutral-Current Pieces of the Electroweak Model states one part of the Electroweak Model: the charged-current and neutral-current pieces of the electroweak model. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Four Field Strengths of the Electroweak Model: The Photon, the $Z$ and the Charged Pair](the-four-field-strengths-of-the-electroweak-model-the-photon-the-z-and-the-charged-pair.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Checks

1. Three couplings: electromagnetic with $eQ$, charged with $g/\sqrt2$ and CKM, neutral with $g/\cos\theta_W$ and $T_3-Q\sin^2\theta_W$.
2. Charged current is left-handed and changes flavour in the quark sector through $V_{\mathrm{CKM}}$; leptonic part is diagonal in the minimal model.
3. Neutral current is diagonal in flavour, preserves chirality, and has $g_L=T_3-Q\sin^2\theta_W$, $g_R=-Q\sin^2\theta_W$.
4. Photon coupling is vector and proportional to $Q$.
5. Every quark sum carries colour multiplicity three; no colour generator, vertex or trace.
6. Neutrino $Z$ coupling is left-handed with $T_3=1/2$ and $Q=0$.

## Cross-Links

The CKM matrix is [The CKM Matrix and CP Violation in Biquaternionic Form](the-ckm-matrix-and-cp-violation-in-biquaternionic-form.html). The charged current is expanded in [The Tree Amplitudes of the Electroweak Model](the-tree-amplitudes-of-the-electroweak-model-muon-decay-neutrino-scattering-and-w-z-production.html). The gauge kinetic terms are [The Four Field Strengths of the Electroweak Model](the-four-field-strengths-of-the-electroweak-model-the-photon-the-z-and-the-charged-pair.html).
