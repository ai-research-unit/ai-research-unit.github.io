# __The Applications of the Electroweak Model: Muon Decay, Neutrino Scattering and Electroweak Precision__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-applications-of-the-electroweak-model-muon-decay-neutrino-scattering-and-electroweak-precision_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The Electroweak Model's three benchmark applications are muon decay, neutrino–electron scattering, and electroweak precision observables. They determine the Fermi constant $G_F$, measure $\sin^2\theta_W$, and test the tree-level relations $M_W=\hat g\,v/2$, $M_Z=M_W/\cos\theta_W$, and $\rho=1$. All amplitudes use the four electroweak gauge fields, twelve species with colour multiplicity three on quarks, and one doublet; no colour exchange enters any external amplitude.

**The answer.**

$$
\boxed{\;
\Gamma(\mu_{-}\to e_{-}\bar\nu_e\nu_\mu)=\frac{G_F^2m_\mu^5}{192\pi^3},
\qquad
\frac{G_F}{\sqrt2}=\frac{\hat g^2}{8M_W^2}=\frac{1}{2v^2},
\qquad
\sigma(\nu_\mu e)\sim\frac{G_F^2m_eE_\nu}{\pi}\,\big(1-4\sin^2\theta_W+\tfrac{16}{3}\sin^4\theta_W\big).
\;}
$$

## Muon Decay

At low momentum transfer the $W$-exchange amplitude reduces to the Fermi contact interaction

$$
\mathcal L_{\mathrm{Fermi}}
=-\frac{4G_F}{\sqrt2}\sum_{\imath}\varepsilon_{\imath}(\bar\nu_\mu\mathbf{g}_{\imath} P_L\mu)(\bar e\mathbf{g}_{\imath} P_L\nu_e)+\cdots,
\qquad
G_F=\frac{\sqrt2\\,\hat g^2}{8M_W^2}=\frac{1}{\sqrt2\,v^2}.
$$

The decay rate into $e_{-}\bar\nu_e\nu_\mu$ is $\Gamma_\mu=G_F^2m_\mu^5/(192\pi^3)$ times phase-space and radiative corrections; using $m_\mu$ and $\Gamma_\mu$ gives $G_F\approx1.0924\times10^{34}$, and hence $v\approx8.0456\times10^{-18}$. The amplitude is a purely leptonic weak process; quarks do not appear, so no colour factor enters. The unbroken theory's $W$ is massless and the contact limit is the $M_W\to\infty$ effective theory matched at $M_W$; this matching is the content of [the effective-theory article](the-effective-theory-of-the-electroweak-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html).

## Neutrino Scattering

For $\nu_\mu e\to\nu_\mu e$, both $Z$ and $W$ exchanges contribute: the $Z$ graph is flavour-diagonal and has $g_L=\tfrac12$ for the neutrino and $g_L=-\tfrac12+s_W^2$, $g_R=s_W^2$ for the electron; the $W$ graph contributes only to $\nu_e e$ scattering through the charged-current channel. The low-energy cross section has the form

$$
\sigma(\nu_\mu e)=\frac{G_F^2m_eE_\nu}{\pi}\left[(g_V+g_A)^2+\frac13(g_V-g_A)^2\right],
\qquad
g_V=-\tfrac12+2s_W^2,\quad g_A=-\tfrac12,
$$

while $\nu_e e$ includes an additional charged-current term with $g_V=g_A=1$. The standard tree-level result for $\nu_\mu e$ is $g_V=-1/2+2\sin^2\theta_W$, $g_A=-1/2$, and for $\bar\nu_\mu e$ the axial sign flips. The measurement of the ratio of neutrino and antineutrino cross sections determines $\sin^2\theta_W$; the value is consistent with the $Z$-pole determination $\sin^2\theta_W\approx0.23122$.

Quarks enter through deep-inelastic and elastic neutrino–quark scattering: the $W$ couples to the full CKM matrix, and every quark current carries colour multiplicity three. The cross section is proportional to the number of colour copies, $3$, because the three copies are degenerate; there is no colour exchange and no QCD evolution in this category. The resulting rate is the electroweak tree-level rate with factor three, not a QCD-corrected rate.

## Electroweak Precision

The tree-level relations are

$$
M_W=\frac{\hat g\,v}{2},\qquad M_Z=\frac{M_W}{\cos\theta_W},\qquad
\sin^2\theta_W=1-\frac{M_W^2}{M_Z^2},\qquad
\alpha_u=e^2/(\epsilon_0hc_0)=1/861.023=\frac{g^2s_W^2}{4\pi}.
$$

The three precise inputs $(2\pi\alpha_u,M_Z,G_F)$ determine the tree-level predictions for $M_W$ and $\sin^2\theta_W$; loop corrections shift them and define the precision fit of [the precision-fit article](the-electroweak-precision-fit-three-inputs-the-observables-and-the-constraint-on-new-content.html). The measured values are $M_W\approx2.6262\times10^{-18}$, $M_Z\approx2.9797\times10^{-18}$, $\sin^2\theta_W\approx0.23122$, and $\alpha_u\approx1/861.023$. The tree-level $\rho=1$ is protected by the doublet quantum numbers; the observed $\rho$ is near one, with loop and hadronic effects.

The $Z$ width into quarks carries a factor $3$ from colour multiplicity and no $\alpha_s$ correction, because the strong coupling is absent in this category. The invisible width counts the three massless neutrinos, each with $Z$ coupling $g_L=1/2$, $g_R=0$. Precision observables therefore test the electroweak sector and the colour-multiplicity bookkeeping, not a strong interaction.

## Detail: Muon Decay, Neutrino Scattering and Electroweak Precision
This article applies the Electroweak Model to an observable or a precision test, where the seventeen parameters enter through a small number of measured combinations.

The central relation of the article is

$$
\boxed{\;
\Gamma(\mu_{-}\to e_{-}\bar\nu_e\nu_\mu)=\frac{G_F^2m_\mu^5}{192\pi^3},
\qquad
\frac{G_F}{\sqrt2}=\frac{\hat g^2}{8M_W^2}=\frac{1}{2v^2},
\qquad
\sigma(\nu_\mu e)\sim\frac{G_F^2m_eE_\nu}{\pi}\,\big(1-4\sin^2\theta_W+\tfrac{16}{3}\sin^4\theta_W\big).
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** At low momentum transfer the $W$-exchange amplitude reduces to the Fermi contact interaction

**Step 2.** The decay rate into $e_{-}\bar\nu_e\nu_\mu$ is $\Gamma_\mu=G_F^2m_\mu^5/(192\pi^3)$ times phase-space and radiative corrections; using $m_\mu$ and $\Gamma_\mu$ gives $G_F\approx1.0924\times10^{34}$, and hence $v\approx8.0456\times10^{-18}$. The amplitude is a purely leptonic weak process; quarks do not appear, so no colour factor enters.

**Step 3.** For $\nu_\mu e\to\nu_\mu e$, both $Z$ and $W$ exchanges contribute: the $Z$ graph is flavour-diagonal and has $g_L=\tfrac12$ for the neutrino and $g_L=-\tfrac12+s_W^2$, $g_R=s_W^2$ for the electron; the $W$ graph contributes only to $\nu_e e$ scattering through the charged-current channel. The low-energy cross section has the form

**Step 4.** while $\nu_e e$ includes an additional charged-current term with $g_V=g_A=1$. The standard tree-level result for $\nu_\mu e$ is $g_V=-1/2+2\sin^2\theta_W$, $g_A=-1/2$, and for $\bar\nu_\mu e$ the axial sign flips.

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

Applied to this article, the ledger gives: Muon Decay, Neutrino Scattering and Electroweak Precision is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- The amplitude is a purely leptonic weak process; quarks do not appear, so no colour factor enters.
- The cross section is proportional to the number of colour copies, $3$, because the three copies are degenerate; there is no colour exchange and no QCD evolution in this category.
- The $Z$ width into quarks carries a factor $3$ from colour multiplicity and no $\alpha_s$ correction, because the strong coupling is absent in this category.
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
Read this article alongside its checks and cross-links. The central content is muon decay, neutrino scattering and electroweak precision. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Applications of the Electroweak Model: Muon Decay, Neutrino Scattering and Electroweak Precision states one part of the Electroweak Model: muon decay, neutrino scattering and electroweak precision. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Majorana Equation in the Electroweak Model: The Neutral Fermion and Its Mass](the-majorana-equation-in-the-electroweak-model-the-neutral-fermion-and-its-mass.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Checks

1. Muon decay: $\Gamma_\mu=G_F^2m_\mu^5/(192\pi^3)$; $G_F/\sqrt2=\hat g^2/(8M_W^2)=1/(2v^2)$.
2. Neutrino scattering: $Z$ and $W$ exchange, $g_L=-1/2+s_W^2$, $g_R=s_W^2$ for the electron; $\nu_\mu e$ has no charged-current graph.
3. Quark currents carry factor $3$; no colour exchange or QCD correction.
4. Precision inputs $(2\pi\alpha_u,M_Z,G_F)$ determine tree-level $M_W$ and $\sin^2\theta_W$.
5. $M_W/M_Z=\cos\theta_W$ and $\rho=1$ at tree level; $M_A=0$.
6. Invisible $Z$ width has three massless neutrinos; $Z\to q\bar q$ has colour factor three.

## Cross-Links

The effective theory is [The Effective Theory of the Electroweak Model](the-effective-theory-of-the-electroweak-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html). The tree amplitudes are [The Tree Amplitudes of the Electroweak Model](the-tree-amplitudes-of-the-electroweak-model-muon-decay-neutrino-scattering-and-w-z-production.html). The precision fit is [The Electroweak Precision Fit](the-electroweak-precision-fit-three-inputs-the-observables-and-the-constraint-on-new-content.html).