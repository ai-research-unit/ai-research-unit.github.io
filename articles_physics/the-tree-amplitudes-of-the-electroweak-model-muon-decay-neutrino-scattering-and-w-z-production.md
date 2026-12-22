# __The Tree Amplitudes of the Electroweak Model: Muon Decay, Neutrino Scattering and $W/Z$ Production__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-tree-amplitudes-of-the-electroweak-model-muon-decay-neutrino-scattering-and-w-z-production_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** The tree-level amplitudes of the Electroweak Model are obtained from the charged-, neutral- and electromagnetic currents with one vector propagator. The three benchmarks are muon decay $\mu_{-}\to e_{-}\bar\nu_e\nu_\mu$, neutrino–electron and neutrino–quark scattering, and $W/Z$ production in fermion annihilation. Every quark line contributes colour multiplicity three in the sum; no colour exchange amplitude exists.

**The answer.**

$$
\boxed{\;
\mathcal M(\mu_{-}\to e_{-}\bar\nu_e\nu_\mu)=\frac{\hat g^2}{2M_W^2}\sum_{\imath}\varepsilon_{\imath}(\bar e\mathbf{g}_{\imath} P_L\mu)(\bar\nu_\mu\mathbf{g}_{\imath} P_L\nu_e)\ \xrightarrow{q^2\ll M_W^2}\ 4\frac{G_F}{\sqrt2}\sum_{\imath}\varepsilon_{\imath}(\bar e\mathbf{g}_{\imath} P_L\mu)(\bar\nu_\mu\mathbf{g}_{\imath} P_L\nu_e);
\;}
$$

with $G_F/\sqrt2=\hat g^2/(8M_W^2)$; the $Z$ and $W$ exchange amplitudes for neutrino scattering and Drell–Yan production follow by crossing.

## Muon Decay

The muon decay amplitude is the $t$-channel $W$ exchange

$$
\mathcal M=-\frac{\hat g^2}{2}\sum_{\imath}\varepsilon_{\imath}\big(\bar\nu_\mu\mathbf{g}_{\imath} P_L\mu\big)\frac{1}{q^2-M_W^2}\big(\bar e\mathbf{g}_{\imath} P_L\nu_e\big),
$$

with $q=p_\mu-p_{\nu_\mu}$. For $q^2\ll M_W^2$ the propagator becomes $-1/M_W^2$ and the amplitude is the Fermi contact term with $4G_F/\sqrt2$. Squaring and integrating over three-body phase space gives

$$
\Gamma_\mu=\frac{G_F^2m_\mu^5}{192\pi^3}f(m_e^2/m_\mu^2),
$$

where $f\approx1$ for $m_e\ll m_\mu$. The process is purely leptonic; no quark or colour factor enters. The amplitude is left-handed in both currents and conserves lepton number in the minimal model.

## Neutrino Scattering

For $\nu_\mu e\to\nu_\mu e$ the tree amplitude is $Z$ exchange in the $t$ channel:

$$
\mathcal M_Z=\frac{\hat g^2}{\cos^2\theta_W}\sum_{\imath}\varepsilon_{\imath}\big(\bar\nu_\mu\mathbf{g}_{\imath}\tfrac12P_L\nu_\mu\big)\frac{1}{q^2-M_Z^2}\big(\bar e\mathbf{g}_{\imath}(g_{V,e}-g_{A,e}\mathsf{V}_{\mathrm{vol}})e\big),
$$

with $g_{V,e}=-\tfrac12+2s_W^2$ and $g_{A,e}=-\tfrac12$. In the local limit $q^2\ll M_Z^2$ this becomes $4G_F/\sqrt2$ times the current product. For $\nu_e e$ there is an additional $t$-channel $W$ exchange; for $\bar\nu$ the sign of the axial coupling flips.

Neutrino–quark scattering has the same structure with quark currents summed over colour multiplicity three. For $\nu_\mu q\to\nu_\mu q$ the $Z$ amplitude multiplies by the quark charge and isospin factors; for $\nu_\mu\bar q$ the axial sign reverses. The amplitude for charged-current $\nu_\mu d\to\mu_{-}u$ uses $g/\sqrt2$ and $V_{ud}$; its rate carries the factor three from the three quark copies. There is no colour exchange and no QCD correction at tree level.

## W and Z Production

In $f\bar f\to W_{+}\to f'\bar f''$ the $s$-channel $W$ amplitude is

$$
\mathcal M(q\bar q\to W_{+}\to\ell_{+}\nu)
=\frac{\hat g^2}{2}V_{qq'}\sum_{\imath}\varepsilon_{\imath}\big(\bar v_q\mathbf{g}_{\imath} P_L u_{q'}\big)\frac{1}{s-M_W^2}\big(\bar u_\ell\mathbf{g}_{\imath} P_L v_{\jmath}\big)
$$

with the propagator's numerator $-i(g_{\imath\jmath}-q_{\imath} q_{\jmath}/M_W^2)$; the longitudinal term vanishes when contracted with the conserved massless fermion currents. The quark colour sum multiplies the cross section by three. In $f\bar f\to Z\to f'\bar f'$ the $Z$ amplitude uses $g_V,g_A$ for both currents and the same colour factor for quarks.

The process $e_{+}e_{-}\to W_{+}W_{-}$ is $s$-channel photon and $Z$ exchange plus $t$-channel neutrino exchange. The individual graphs grow with energy, and only the sum including the $WW\gamma$ and $WWZ$ triple vertices is unitary. The tree-level cross section scales as $\sigma\sim\pi\alpha^2/(s s_W^4)$ times a function of the velocity; the exact tree-level expression is the benchmark for the electroweak precision tests of [the precision-fit article](the-electroweak-precision-fit-three-inputs-the-observables-and-the-constraint-on-new-content.html).

## Detail: Muon Decay, Neutrino Scattering and $W/Z$ Production
This article passes from the classical density to the quantum bookkeeping: modes, gauge fixing, propagators or loops, with the colour multiplicity kept as a plain factor of three.

The central relation of the article is

$$
\boxed{\;
\mathcal M(\mu_{-}\to e_{-}\bar\nu_e\nu_\mu)=\frac{\hat g^2}{2M_W^2}\sum_{\imath}\varepsilon_{\imath}(\bar e\mathbf{g}_{\imath} P_L\mu)(\bar\nu_\mu\mathbf{g}_{\imath} P_L\nu_e)\ \xrightarrow{q^2\ll M_W^2}\ 4\frac{G_F}{\sqrt2}\sum_{\imath}\varepsilon_{\imath}(\bar e\mathbf{g}_{\imath} P_L\mu)(\bar\nu_\mu\mathbf{g}_{\imath} P_L\nu_e);
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** with $G_F/\sqrt2=\hat g^2/(8M_W^2)$; the $Z$ and $W$ exchange amplitudes for neutrino scattering and Drell–Yan production follow by crossing.

**Step 2.** with $q=p_\mu-p_{\nu_\mu}$. For $q^2\ll M_W^2$ the propagator becomes $-1/M_W^2$ and the amplitude is the Fermi contact term with $4G_F/\sqrt2$. Squaring and integrating over three-body phase space gives

**Step 3.** where $f\approx1$ for $m_e\ll m_\mu$. The process is purely leptonic; no quark or colour factor enters. The amplitude is left-handed in both currents and conserves lepton number in the minimal model.

**Step 4.** For $\nu_\mu e\to\nu_\mu e$ the tree amplitude is $Z$ exchange in the $t$ channel:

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

Applied to this article, the ledger gives: Muon Decay, Neutrino Scattering and $W/Z$ Production is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- In the local limit $q^2\ll M_Z^2$ this becomes $4G_F/\sqrt2$ times the current product.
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
Read this article alongside its checks and cross-links. The central content is muon decay, neutrino scattering and $w/z$ production. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Tree Amplitudes of the Electroweak Model: Muon Decay, Neutrino Scattering and $W/Z$ Production states one part of the Electroweak Model: muon decay, neutrino scattering and $w/z$ production. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Electroweak Feynman Rules: Three Propagators, the Charged and Neutral Vertices and the Tree Amplitudes](the-electroweak-feynman-rules-three-propagators-the-charged-and-neutral-vertices-and-the-tree-amplitudes.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Checks

1. Muon decay amplitude reduces to $4G_F/\sqrt2$ with $G_F/\sqrt2=\hat g^2/(8M_W^2)$; rate $G_F^2m_\mu^5/(192\pi^3)$.
2. Neutrino–electron scattering has $Z$ exchange with $g_{V,e}=-1/2+2s_W^2$, $g_{A,e}=-1/2$; $\nu_e e$ adds $W$ exchange.
3. Neutrino–quark scattering carries colour factor three; no colour exchange.
4. $W$ production uses $g/\sqrt2$ and $V_{qq'}$; $Z$ production uses $g_V,g_A$; quark initial states carry factor three.
5. $e_{+}e_{-}\to W_{+}W_{-}$ requires triple gauge vertices for high-energy unitarity.
6. All amplitudes are gauge-parameter independent and use no QCD coupling.

## Cross-Links

The rules are [The Electroweak Feynman Rules](the-electroweak-feynman-rules-three-propagators-the-charged-and-neutral-vertices-and-the-tree-amplitudes.html). The CKM and PMNS matrix is [The CKM Matrix, CP Violation and the PMNS Matrix in the Electroweak Model](the-ckm-matrix-cp-violation-and-the-pmns-matrix-in-the-electroweak-model.html). The precision fit is [The Electroweak Precision Fit](the-electroweak-precision-fit-three-inputs-the-observables-and-the-constraint-on-new-content.html).