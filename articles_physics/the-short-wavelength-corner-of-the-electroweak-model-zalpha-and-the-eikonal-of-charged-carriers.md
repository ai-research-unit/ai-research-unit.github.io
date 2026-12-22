# __The Short-Wavelength Corner of the Electroweak Model: $2\pi Z\alpha_u$ and the Eikonal of Charged Carriers__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-short-wavelength-corner-of-the-electroweak-model-zalpha-and-the-eikonal-of-charged-carriers_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. Quark sums carry the colour multiplicity three; colour is not gauged in this category.

## Introduction

**The claim.** At short wavelengths the scattering of charged carriers is described by the eikonal approximation: for $s\gg|t|$ and impact parameter $b$ small compared with the interaction range, the amplitude exponentiates the Coulomb phase $\chi(b)\sim Z_1Z_4\pi\alpha_u\ln b$. The expansion parameter is $2\pi Z\alpha_u$ (for a charged projectile in the field of a charge $Z$), not a loop factor or a colour coupling; the eikonal resums the leading powers automatically. In the Electroweak Model the photon gives the long-range Coulomb phase, the massive $W,Z$ give a short-range Yukawa phase that falls like $e^{-M_W b}$, and there is no colour eikonal because there is no colour gauge field.

**The answer.**

$$
\boxed{\;
\mathcal M(s,t)\simeq \int d^2b\,e^{i\mathbf q_\perp\cdot\mathbf b}
\left(e^{2i\delta(b)}-1\right),\qquad
2\delta(b)=-\frac{Z_1Z_4\pi\alpha_u}{\pi}\ln(b\Lambda)+\chi_{\mathrm{short}}(b);
\;}
$$

with $\chi_{\mathrm{short}}(b)\sim e^{-M_W b}$ from the massive electroweak exchanges and no colour contribution.

## The Eikonal Approximation

In the short-wavelength limit $s\gg|t|$ and $b\ll R_{\mathrm{int}}$, the scattering amplitude is the two-dimensional Fourier transform of the eikonal phase. For a Coulomb field the phase is logarithmically divergent at large $b$ (regulated by a screening or mass) and gives the exact Coulomb amplitude when exponentiated:

$$
2\delta_C(b)=-\frac{Z_1Z_4\pi\alpha_u}{\pi}\ln(b\,\mu_{\mathrm{IR}}),\qquad
\mathcal M_C\propto\frac{1}{\mathbf q_\perp^2},
$$

where $Z_1$ is the projectile charge and $Z_2$ the target charge. The parameter $2\pi Z\alpha_u$ controls the strength: for $Z=1$ it is $2\pi\alpha_u$, for heavy ions it can be $2\pi Z\alpha_u\sim0.1$–$0.6$, still allowing an eikonal treatment; for $2\pi Z\alpha_u\to1$ the expansion breaks down and the Dirac equation must be solved nonperturbatively. The leading eikonal approximation is insensitivity to the spin and to the detailed short-distance structure; spin effects enter as subleading $1/s$ corrections.

The massive electroweak exchanges ($W_{\pm},Z$) are short-ranged: their eikonal phase decays exponentially with $b$ on the scale $1/M_W$, so at short wavelength they act as contact interactions rather than Coulomb fields. The photon remains massless and gives the long-range phase; the $Z$ and $W$ give local corrections to the phase and to the prefactor. The weak interactions violate parity (the $Z$ axial coupling and the $W$ charged current) and therefore generate spin-dependent eikonal phases at short distance, which are suppressed by $g^2$ relative to the electromagnetic $e^2$ at the same impact parameter.

## Charged Carriers and Colour

The charged carriers in the Electroweak Model are the nine charged fermion species (six quark flavours and three charged leptons) and the $W_{\pm}$; the neutrinos do not couple to the photon and have no Coulomb eikonal phase, only the short-range neutral-current phase. Quarks carry colour multiplicity three, but because colour is not gauged there is no colour Coulomb phase, no colour eikonal exponentiation and no colour string or colour transparency effect. The factor three multiplies each quark leg and each quark-controlled amplitude as a real multiplicity; it does not generate a new phase.

At asymptotically short wavelengths $E\gg M_W$ the massive gauge bosons become effectively massless and the electroweak symmetry is restored; the eikonal phase then contains the full $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ gauge structure, still with no colour. The short-wavelength limit of the Electroweak Model is therefore a weakly coupled electroweak eikonal theory with the photon Coulomb phase, the local $W,Z$ phase, and no colour eikonal.

Checks: short-wavelength condition $s\gg|t|$; eikonal phase $2\delta_C=-Z_1Z_4\pi\alpha_u\ln(b\Lambda)/\pi$; expansion parameter $2\pi Z\alpha_u$; exact Coulomb amplitude from exponentiation; massive $W,Z$ phase exponentially suppressed at large $b$; nine charged fermion species and $W_{\pm}$ have Coulomb phase; neutrinos do not; no colour eikonal or colour phase.

## Detail: $2\pi Z\alpha_u$ and the Eikonal of Charged Carriers
This article isolates one corner of the Electroweak Model by taking a limit or deleting a sector, and records both what survives and what the limit removes.

The central relation of the article is

$$
\boxed{\;
\mathcal M(s,t)\simeq \int d^2b\,e^{i\mathbf q_\perp\cdot\mathbf b}
\left(e^{2i\delta(b)}-1\right),\qquad
2\delta(b)=-\frac{Z_1Z_4\pi\alpha_u}{\pi}\ln(b\Lambda)+\chi_{\mathrm{short}}(b);
\;}
$$

The conventions are those fixed at the head of the category: the gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with four connections $W_{1},W_{2},W_{3},B$; the fermion list is twelve species with colour entering only as multiplicity three on every quark line; the scalar is one complex doublet $H$ with $Y_H=1/2$; and the truncation is dimension four. No colour connection is present, so no colour generator can be contracted and no colour vertex exists. Every equation below is dimensionless in the Original Planck Units, and every quark sum carries the explicit factor three.

**Step 1.** with $\chi_{\mathrm{short}}(b)\sim e^{-M_W b}$ from the massive electroweak exchanges and no colour contribution.

**Step 2.** In the short-wavelength limit $s\gg|t|$ and $b\ll R_{\mathrm{int}}$, the scattering amplitude is the two-dimensional Fourier transform of the eikonal phase. For a Coulomb field the phase is logarithmically divergent at large $b$ (regulated by a screening or mass) and gives the exact Coulomb amplitude when exponentiated:

**Step 3.** where $Z_1$ is the projectile charge and $Z_2$ the target charge. The parameter $2\pi Z\alpha_u$ controls the strength: for $Z=1$ it is $2\pi\alpha_u$, for heavy ions it can be $2\pi Z\alpha_u\sim0.1$–$0.6$, still allowing an eikonal treatment; for $2\pi Z\alpha_u\to1$ the expansion breaks down and the Dirac equation must be solved nonperturbatively.

**Step 4.** The massive electroweak exchanges ($W_{\pm},Z$) are short-ranged: their eikonal phase decays exponentially with $b$ on the scale $1/M_W$, so at short wavelength they act as contact interactions rather than Coulomb fields. The photon remains massless and gives the long-range phase; the $Z$ and $W$ give local corrections to the phase and to the prefactor.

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

Applied to this article, the ledger gives: $2\pi Z\alpha_u$ and the Eikonal of Charged Carriers is counted with the same four gauge connections, twelve fermion species, one doublet and colour multiplicity three on quarks; no colour connection is present.

The count of parameters is stable under the choice of basis. One may use $(g,g_{\mathrm Y},v,m_h)$ or the equivalent broken-phase set $(e,M_W,M_Z,m_h)$ together with the tree-level relations $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $M_W=\hat g\,v/2$ and $M_Z=M_W/\cos\theta_W$. The nine fermion masses and the four CKM parameters are common to both bases. A reader who changes basis must not add a parameter: the bases are invertible at tree level.

The signs in the ledger follow from the covariant derivative $D_{\imath}=\partial_{\imath}-ig\tau_{a}W_{a,\imath}/2-ig_{\mathrm Y}YB_{\imath}$. The $\mathrm{SU}(2)_L$ generator is $T_{a}=\tau_{a}/2$ and the charge is $Q=T_3+Y$. In the broken basis the photon couples to $eQ$, the $Z$ to $g(T_3-\sin^2\theta_WQ)/\cos\theta_W$, and the $W_{\pm}$ to $g/\sqrt2$ acting on left-handed doublets. The quark current carries the extra factor three in the sum over degenerate colour copies; it carries no colour matrix.

## Limits and Special Cases
The article's statement is stable under the standard limiting operations of the category, and each limit removes a definite piece.
- with $\chi_{\mathrm{short}}(b)\sim e^{-M_W b}$ from the massive electroweak exchanges and no colour contribution.
- In the short-wavelength limit $s\gg|t|$ and $b\ll R_{\mathrm{int}}$, the scattering amplitude is the two-dimensional Fourier transform of the eikonal phase.
- The charged carriers in the Electroweak Model are the nine charged fermion species (six quark flavours and three charged leptons) and the $W_{\pm}$; the neutrinos do not couple to the photon and have no Coulomb eikonal phase, only the short-range neutral-current.
- At asymptotically short wavelengths $E\gg M_W$ the massive gauge bosons become effectively massless and the electroweak symmetry is restored; the eikonal phase then contains the full $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ gauge structure, still with no colour.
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
Read this article alongside its checks and cross-links. The central content is $z2\pi\alpha_u$ and the eikonal of charged carriers. The reader should keep three distinctions: the gauge group has four connections, not eight; colour is a multiplicity factor three on quark lines, not a gauge symmetry in this category; and the dimension-four cut is what makes the parameter list finite at seventeen, not a claim that the full quantum theory has no higher-dimensional operators.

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
The Short-Wavelength Corner of the Electroweak Model: $2\pi Z\alpha_u$ and the Eikonal of Charged Carriers states one part of the Electroweak Model: $z2\pi\alpha_u$ and the eikonal of charged carriers. The model has four electroweak gauge connections, twelve fermion species with colour multiplicity three on quarks, one complex scalar doublet and seventeen parameters after breaking. Its dimension-four density keeps the two gauge kinetic terms, the fermion kinetic term, the scalar kinetic term, the two scalar potential terms and the three Yukawa matrices; it has no bare fermion mass and no colour connection.

The parent Standard Model Lagrangian remains intact. This category deletes the gluon fields, the QCD vertex and the $\theta_{\mathrm{QCD}}$ term only, and it never introduces them as terms of the Electroweak Model. Colour persists as the factor three in quark sums and as the anomaly-cancellation multiplicity.

## Further Reading
- [The Composite Corner of the Electroweak Model: The Thomas Half and the Neutral Current](the-composite-corner-of-the-electroweak-model-the-thomas-half-and-the-neutral-current.html) — the previous article in this category.
- [the-complete-lagrangian-density-of-the-standard-model](the-complete-lagrangian-density-of-the-standard-model.html) — the complete Standard Model Lagrangian.
- [the-standard-model-content-quantum-numbers-and-the-nineteen-parameters](the-standard-model-content-quantum-numbers-and-the-nineteen-parameters.html) — the Standard Model content and parameter count.
- [origin-of-the-model-the-strong-projection-and-the-colour-wall](origin-of-the-model-the-strong-projection-and-the-colour-wall.html) — the QCD particular case.

## Cross-Links

The effective theory is [The Effective Theory of the Electroweak Model](the-effective-theory-of-the-electroweak-model-the-fermi-theory-the-derivative-cut-and-the-matching-at-m-w.html). The fluctuation corner is [The Mean-Field Corner of the Electroweak Model](the-mean-field-corner-of-the-electroweak-model-n-2-and-the-doublet-gradient.html). The strong-coupling corner is [The Missing Strong-Coupling Corner](the-missing-strong-coupling-corner-why-the-electroweak-model-has-no-alpha-s.html).
