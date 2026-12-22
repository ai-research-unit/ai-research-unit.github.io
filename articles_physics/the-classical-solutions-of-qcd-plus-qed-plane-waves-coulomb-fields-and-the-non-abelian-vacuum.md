# __The Classical Solutions of QCD+QED: Plane Waves, Coulomb Fields and the Non-Abelian Vacuum__

----> <a href="../articles_physics_simplified/the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The classical solutions of QCD+QED split by gauge factor. The photon factor has free plane waves and Coulomb fields, and its vacuum is unique. The colour factor has free plane waves and Coulomb exchanges in the weak-field regime, but its vacuum is not unique: gauge-equivalent pure-gauge configurations are labelled by a winding number, and instantons tunnel between them. This non-uniqueness is the classical seed of the theta vacuum.

**The one-line statement.** Plane waves for both factors, $1/r$ Coulomb fields for electric charge, and a periodic non-abelian vacuum structure for the colour factor that the abelian factor does not possess.

**Where this sits.** This is the solution catalogue companion to [The Solutions of QCD+QED: Instantons, the Theta Vacuum and the Coulomb Field](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html). It expands the classical side of [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) and cites the QCD parent for the vacuum classification.

## Free Plane Waves

**Photon.** For $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$, the free equation $\partial_{\imath} F_{\imath\jmath}=0$ in Lorenz gauge $\partial_{\imath} A_{\imath}=0$ is $\Box A_{\imath}=0$. A plane wave is
$$
A_{\imath}(x)=\epsilon_{\imath}(\mathbf k)e^{-i\omega t+i\mathbf k\cdot\mathbf x}+\text{c.c.},\qquad \omega=|\mathbf k|,\qquad k_{\imath}\epsilon_{\imath}=0,
$$
with two independent transverse polarisations. The photon is exactly free in the Maxwell sector.

**Gluon.** For the colour sector, the vacuum $G_{a,\imath}=0$ solutions of $D_{\imath} G_{a,\imath\jmath}=0$ linearised around zero are eight copies of the Maxwell plane wave:
$$
G_{a,\imath}(x)=\epsilon_{a,\imath}(\mathbf k)e^{-i\omega t+i\mathbf k\cdot\mathbf x}+\text{c.c.},\qquad \omega=|\mathbf k|,\qquad k_{\imath}\epsilon_{a,\imath}=0.
$$
Each adjoint colour label $a=1,\dots,8$ carries two polarisations, giving sixteen states. At finite amplitude the non-abelian term $g_sf_{abc}G_{b}G_{c}$ makes the superposition nonlinear: two plane waves do not simply add. Plane waves are exact solutions only in the linearised (weak-field) limit or for special polarisations that make the commutator vanish (e.g. a single plane wave with a fixed colour direction).

**Why linear superposition differs.** Maxwell's equation is linear in $A$, so arbitrary superpositions of photon plane waves solve it. The colour equation is nonlinear, so arbitrary superpositions of gluon plane waves do not; the nonlinearity is the same term that gives the three- and four-gluon vertices.

## Coulomb Fields

**Electric Coulomb field.** For a static point charge $Q_{\mathrm{tot}}$ at the origin, solving $\partial_{\imath} F_{\imath\jmath}=eJ_{\mathrm{em},\jmath}$ with $J_{0}=Q_{\mathrm{tot}}\delta^3(\mathbf x)$ gives
$$
A_0(r)=\frac{eQ_{\mathrm{tot}}}{r},\qquad A_i=0,\qquad \mathbf E=\frac{eQ_{\mathrm{tot}}}{r^2}\hat{\mathbf r},\qquad \mathbf B=0.
$$
The total charge of a composite state is the sum $Q_{\mathrm{tot}}=\sum_i Q_i$ of its charged constituents, so a proton has charge $+1$, a neutron $0$, a quark $+\tfrac23$ or $-\tfrac13$, and a charged lepton $-1$.

**Colour Coulomb field.** Linearising the Yang–Mills equation around a static colour source $J_{a,0}=\sum_i Q_{i,a}\delta^3(\mathbf x-\mathbf x_i)$ gives an octet potential $G_{a,0}(r)\propto g_s Q_{a}/(4\pi r)$. Between a quark and an antiquark in a colour-singlet state the exchange potential is
$$
V_{q\bar q}(r)=-\frac{C_F\alpha_s}{r},\qquad C_F=\frac43,\qquad \alpha_s=\frac{g_s^2}{4\pi},
$$
the perturbative colour-Coulomb potential. Between two quarks in a colour-octet state the colour factor is positive, giving repulsion in the relevant channel; the general colour dependence is through the quadratic Casimir of the pair, treated in [The Colour–Coulomb Potential at N=3](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html).

**Why the colour potential is only perturbative.** At large separation the nonlinear self-interaction produces confinement rather than a $1/r$ tail; the $1/r$ form is the one-gluon-exchange approximation valid at short distance. The electric Coulomb field suffers no such modification because the photon has no self-interaction and electric charges are not confined.

**No magnetic monopole solution.** The Maxwell equation has no magnetic source term, so there is no magnetically charged solution. In the colour sector, a 't Hooft–Polyakov monopole would require an adjoint scalar field in a Higgs phase; the category has no scalar, so no such classical soliton exists. There is also no scalar lump or scalar Q-ball.

## Gauge Transformations and the Non-Abelian Vacuum

**Pure gauge configurations.** For either factor, setting the curvature to zero gives a pure gauge connection:
$$
G_{a,\imath}=0 \quad\text{or}\quad G_{\imath}=\frac{i}{g_s}U^{-1}\partial_{\imath} U,
\qquad
F_{\imath\jmath}=0.
$$
For the abelian factor $U=e^{-ie\Lambda(x)}$ is a phase and the pure-gauge configurations are all continuously connected to $A_{\imath}=0$ on $\mathbb R^4$ (the abelian bundle is trivial). For the colour factor, a gauge transformation $U(\mathbf x)$ that tends to a constant at spatial infinity carries a winding number
$$
n[U]=\frac{1}{24\pi^2}\int\mathrm d^3x\,\varepsilon_{ijk}\,\mathrm{Tr}\big[(U^{-1}\partial_iU)(U^{-1}\partial_jU)(U^{-1}\partial_kU)\big]\in\mathbb Z.
$$
Gauge transformations with different $n$ cannot be continuously deformed into one another without leaving the set of vacuum configurations.

**The $n$ vacua.** The classical colour vacuum is therefore a set of copies $v_n$, one per winding number, separated by energy barriers. A Euclidean instanton (of the previous article) is a finite-action configuration that interpolates from $v_n$ at $t=-\infty$ to $v_{n+1}$ at $t=+\infty$; its action is $8\pi^2/g_s^2$. The true quantum vacuum is the theta superposition
$$
v_{\theta_{\mathrm{QCD}}}=\sum_{n\in\mathbb Z}e^{in\theta_{\mathrm{QCD}}}v_n.
$$
The abelian factor has no analogous winding sectors on $\mathbb R^4$; its vacuum is unique and there is no $\theta_{\mathrm{em}}$.

**Gribov copies.** For large gauge fields the Coulomb-gauge condition can have multiple solutions (Gribov copies). This is a non-perturbative issue of the colour factor, absent in the abelian factor. It is not visible in the weak-coupling expansion used in the loop articles, and it is mentioned here only to mark the boundary of the classical count.

## The Classical Solution Table

| Sector | Configuration | Equation | Notes |
|---|---|---|---|
| photon | free plane wave | $\Box A_{\imath}=0$ | two polarisations |
| photon | Coulomb field | $\partial_{\imath} F_{\imath\jmath}=eJ_{\jmath}$ | $A_0=eQ/r$ |
| photon | pure gauge $A=e^{-1}\partial2\pi\alpha_u$ | $F=0$ | all connected to $A=0$ |
| colour | linearised plane wave | $D_{\imath} G_{a,\imath\jmath}=0$ | eight colours, sixteen states |
| colour | perturbative colour Coulomb | linearised YM | $V_{q\bar q}=-C_F\alpha_s/r$ |
| colour | pure gauge $G=\frac{i}{g_s}U^{-1}\partial U$ | $G_{a,\imath\jmath}=0$ | winding number $n\in\mathbb Z$ |
| colour | instanton | Euclidean YM | tunnels $n\to n+1$ |
| both | point-charge self-field | Gauss law | unscreened electric, confined colour |

## Checks

**Plane-wave dispersion.** Both massless factors obey $\omega=|\mathbf k|$; the two transverse polarisations follow from the Lorenz condition. No longitudinal physical mode exists.

**Coulomb normalisation.** $\nabla^2(1/r)=-4\pi\delta^3(\mathbf r)$ gives the point-charge Maxwell equation with source $eQ_{\mathrm{tot}}$.

**Winding-number integrality.** The trace integral is an integer for any map $S^3\to\mathrm{SU}(3)$; for $\mathrm{U}(1)$ it vanishes because the bundle on $\mathbb R^4$ is trivial.

**Absence checks.** No scalar soliton, no monopole, no photon instanton, no weak or neutrino solution.

## Summary

The classical solutions of QCD+QED are plane waves for the photon and (linearised) for the gluon, Coulomb fields for electric charge with $A_0=eQ/r$, and a perturbative colour-Coulomb exchange in the colour sector. The colour vacuum is not unique: pure-gauge configurations carry an integer winding number, instantons tunnel between them, and the theta vacuum superposes the sectors. The abelian factor has a unique vacuum and no theta angle, no instanton and no monopole; the absence of a scalar removes scalar solitons from both factors.

## Extended Review: Derivation, Limits, and Consistency

The classical solutions are plane waves of the free gauge fields, Coulomb fields of static electric charges, and the non-abelian vacuum with its theta sectors. The photon is linear and supports ordinary plane waves; the gluon is nonlinear, so its plane-wave superposition is not a solution except in the weak-field limit.

The classical analysis begins by varying the density with respect to the independent connection fields and the fermion fields. Varying with respect to the gluon potential produces the Yang–Mills equation with a colour current; varying with respect to the photon potential produces Maxwell's equation with an electric current. The colour current is $g_s\bar q\mathbf{g}_{\imath} T_{a} q$, while the electric current contains both quark and lepton contributions, $e\sum_f Q_f\bar q_f\mathbf{g}_{\imath} q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha$. The fermion equation is the covariant Dirac equation with both connections. Because the colour group is non-abelian, the gluon equation is nonlinear; because the abelian group is not, Maxwell's equation is linear in the photon field apart from its sources.

The Bianchi identity $D_{\imath}\tilde G_{a,\imath\jmath}=0$ is an identity of the curvature, not an equation of motion. The electric Bianchi identity $\partial_{\imath}\tilde F_{\imath\jmath}=0$ similarly follows from the definition of $F_{\imath\jmath}$. Taking the divergence of the Yang–Mills equation mixes the colour current with the commutator of the potential and the field strength, so its conservation law is covariant rather than ordinary; taking the divergence of Maxwell's equation gives ordinary conservation of the total electric current because the photon has no self-coupling. The two conservation equations are independent and reflect the two gauge factors.

Boundary terms and the theta angle require separate treatment. At the classical level $G\tilde G$ is a total derivative, so it changes the action only by a boundary term and does not alter the local field equations for variations that vanish at infinity. It nevertheless contributes to the value of the action on topological sectors and therefore to the phase of a quantum configuration. The classical article must state both facts: theta is invisible in the local equations of motion, and theta is not a redundant parameter of the quantum theory. For the abelian field $F\tilde F$ is also a total derivative, but there is no instanton sector and no physical angle in the QED limit.

Plane-wave and Coulomb solutions illustrate the different characters of the two sectors. In the free limit the photon has two transverse polarisations, while the gluon has two transverse polarisations for each of eight colour directions. Around a weakly coupled Coulomb source the photon field is the standard $1/r$ potential; the colour field is not an abelian copy because the gluon self-coupling rearranges the nonlinear solution. At short distances asymptotic freedom makes the colour potential Coulomb-like with colour factor $C_F=4/3$ or $C_A=3$; at long distances the perturbative solution ceases to describe confinement. The article keeps these regimes distinct and does not import a linear confining term into the fundamental equations.

The classical equations are best read in pairs: the colour equation is nonlinear and covariant, while the electromagnetic equation is linear and supplies a long-range field. The quark and lepton equations are the same Dirac equation with different connections, so the coupling of matter to the two gauge fields is fixed by the same minimal-coupling prescription. The stress tensor obtained by varying the action with respect to the metric is the sum of the gauge-field stress tensors and the fermion stress tensors; each piece is separately conserved only when its own current is conserved, while the total is conserved identically. Boundary terms in the action change the canonical charges but not the local equations, which is why the theta term can be a total derivative and still label a distinct quantum vacuum.

A subtlety in the classical analysis is the difference between the colour current and the electric current. The colour current carries an adjoint index and is covariantly conserved; its conservation law contains a term with the gluon potential because the colour group is non-abelian. The electric current is a colour singlet and is ordinarily conserved because the photon has no self-interaction. When quarks are present, the same quark field contributes to both currents, so the two conservation laws are not independent at the level of the fermion equations: they are two faces of the same covariant Dirac equation. This coupling is the classical origin of mixed loop contributions such as quark loops with both gluon and photon external legs.

In the free limit the photon satisfies $\partial^2A_{\jmath}-\partial_{\jmath}\partial_{\imath} A_{\imath}=0$, which in Lorenz gauge reduces to $\partial^2A_{\jmath}=0$ with two transverse polarisations. The gluon in the free limit satisfies the same wave equation for each colour component, but the non-abelian self-coupling makes the full equation nonlinear: a sum of plane waves is not a solution because the quadratic and cubic terms generate new harmonics. A single plane wave with fixed colour direction can be a solution only when the polarisation and colour vectors commute, which is a special abelian-like configuration; in general the nonlinear terms act. The vacuum solution $G_{a,\imath}=0$ and $A_{\imath}=0$ is unique up to gauge transformations; in the colour sector there are additionally topological vacua labelled by theta and instanton number, and the true vacuum is a superposition of them. The Coulomb solution of the photon with a static charge is $A_0=eQ/r$; the colour analogue around a static source is not simply abelian because of the nonlinear self-interaction, and at long distances confinement replaces it. The plane-wave and Coulomb examples therefore show the difference between a linear abelian theory and a nonlinear non-abelian theory even before quantisation.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The zero-coupling limits test the equations directly. Setting $g_s=0$ turns the Yang–Mills equation into eight copies of Maxwell's equation with colour-current sources that decouple from the photon; setting $e=0$ leaves the Yang–Mills equation with only the colour current and the Dirac equation with only the colour connection. Setting both couplings to zero leaves the free Dirac and wave equations, whose solutions are plane waves and Coulomb scattering states. The theta term decouples with $g_s^2$ and is absent from the free equations, as required by its total-derivative form.

A second check is current conservation and its anomalous exception. The vector colour current and the total electric current are conserved by the equations of motion. The axial currents are not conserved in the quantum theory: their divergence contains the gauge-field terms of the Adler–Bell–Jackiw anomaly. At the classical level axial-current conservation is broken by the fermion masses; at one loop the anomaly adds $G\tilde G$ and $F\tilde F$ terms with coefficients proportional to the number and charges of the retained species.

The third check is dimensional and covariance. The density has mass dimension four; $G_{a,\imath\jmath}$ and $F_{\imath\jmath}$ have dimension two; the couplings are dimensionless; the nine masses and $\Lambda_{\mathrm{QCD}}$ have dimension one. The equations are covariant under general coordinate changes and the two gauge groups, and the stress tensor is conserved. No dimensionful coupling or gauge-field mass is introduced, so the classical theory has exactly the two dimensionless couplings, the nine masses, and the dimensionless theta angle allowed by the field content.

### Worked Checks and Exercises

1. **Counting check.** The free photon has two transverse plane-wave polarisations; each of the eight gluon colour components also has two in the free limit, but the interacting gluon equation is nonlinear and does not superpose plane waves. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: the gluon equation linearises into eight abelian copies and plane waves superpose. Set $e=0$: the Coulomb field disappears and only the colour non-abelian solutions remain. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The solutions are classified after [The Solutions of QCD+QED](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html) and before [The Applications of QCD+QED](the-applications-of-qcd-plus-qed-the-parton-model-jets-and-hadron-structure.html). The non-relativistic Coulomb corner is in [The Non-Relativistic Corner](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Solutions of QCD+QED](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html) — instantons and the theta vacuum in detail.
- [The Solutions of QCD: Instantons, the Theta Vacuum and the Solitons](../articles_physics/the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons.html) — the colour-parent classification.
- [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) — the equations solved.
- [The Non-Abelian Vacuum](../articles_physics/the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons.html) — the parent vacuum discussion.
- [The Colour–Coulomb Potential at N=3](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html) — the colour potential.
