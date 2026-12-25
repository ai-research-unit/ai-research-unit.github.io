# __The Solutions of QCD+QED: Instantons, the Theta Vacuum and the Coulomb Field__

----> <a href="../articles_physics_simplified/the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped of its load-bearing ideas. -->

## Introduction

**The claim.** The equations of QCD+QED have three families of solutions that define the category: the non-abelian instantons of the colour sector, the theta vacuum that weights their topological sectors, and the Coulomb field of the photon sourced by electric charge. The colour sector also has plane-wave and self-dual solutions; the photon sector is the standard Maxwell theory.

**The one-line statement.** Instantons carry integer topological charge and action $8\pi^2/g_s^2$; the theta vacuum weights them by $e^{i\theta_{\mathrm{QCD}}\varkappa}$; the photon's Coulomb field is the abelian $1/r$ solution with charge $eQ$.

**Where this sits.** This article solves the equations of [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html); the classical solutions are enumerated further in [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html). It parallels the QCD article [The Solutions of QCD: Instantons, the Theta Vacuum and the Solitons](../articles_physics/the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons.html).

## Instantons

**The Euclidean solution.** In Euclidean signature the colour equation $D_{\imath} G_{a,\imath\jmath}=0$ (pure glue; quarks vanish in the instanton background at leading order) admits a self-dual or anti-self-dual solution $G_{a,\imath\jmath}=\pm\tilde G_{a,\imath\jmath}$ localised in all four dimensions. After a scale and colour rotation, a single instanton has
$$
G_{a,\imath\jmath}(x)=\frac{4}{g_s}\frac{\eta_{a,\imath\jmath}(x-x_0)^2-2\eta_{a,\imath\rho}(x-x_0)_\rho(x-x_0)_{\jmath}}{\big((x-x_0)^2+\rho^2\big)^2}
$$
with centre $x_0$, size $\rho$, and 't Hooft symbol $\eta_{a,\imath\jmath}$; the gauge potential has the standard BPST form. It is a solution of the classical Yang–Mills equation and carries a nonzero topological charge.

**Topological charge.** The integral
$$
\varkappa=\frac{g_s^2}{32\pi^2}\int\mathrm d^4x\sum_{a,\imath\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}\in\mathbb Z
$$
is an integer for a configuration with finite action on a compactified space. For a single instanton $\varkappa=+1$; for an anti-instanton $\varkappa=-1$. The action is
$$
S_{\mathrm{inst}}=\frac{8\pi^2}{g_s^2}|\varkappa|,
$$
so the dilute-instanton contribution is weighted by $\exp(-8\pi^2/g_s^2)$.

**Zero modes and the axial anomaly.** In an instanton background of charge $\varkappa=1$ the Dirac operator for each quark flavour has one normalisable zero mode of a definite chirality (Atiyah–Singer index theorem). The six quark flavours therefore supply six zero modes, and the axial rotation that would remove $\theta_{\mathrm{QCD}}$ changes the measure with the same coefficient as the anomaly. This is the microscopic statement behind the theta term's physical status.

**What the photon does not have.** On $\mathbb R^4$ (or $S^4$) the abelian gauge bundle is trivial: there is no nontrivial $\mathrm{U}(1)$ instanton in four dimensions, and $\int F\wedge F$ vanishes for smooth finite-action configurations. Hence there is no independent electromagnetic theta angle and no photon instanton contribution. The photon's topological density $F\tilde F$ is a total derivative with no nontrivial sector to weight; it is absent from the category's parameter list.

## The Theta Vacuum

**The vacuum angle.** The classical density contains a total derivative $\theta_{\mathrm{QCD}}\,g_s^2/(32\pi^2)G\tilde G$. In a sector of topological charge $\varkappa$ the action acquires the phase
$$
\exp\!\big(i\theta_{\mathrm{QCD}}\varkappa\big).
$$
The true vacuum is a superposition of winding-number vacua $v_n$ with relative phases $e^{in\theta_{\mathrm{QCD}}}$:
$$
v_{\theta_{\mathrm{QCD}}}=\sum_{n\in\mathbb Z}e^{in\theta_{\mathrm{QCD}}}v_n.
$$
Local observables in the theta vacuum are periodic in $\theta_{\mathrm{QCD}}$ with period $2\pi$; the parameter is an angle.

**Why $\theta$ is physical.** Classically the term is a total derivative and drops out of the equations of motion. Quantum-mechanically the instanton sectors make the integral a nonzero integer, and the axial anomaly ties the removal by a quark rotation to the phase of the fermion determinant. The invariant combination is $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$; in this category the six quark masses are real and positive, so the invariant is $\theta_{\mathrm{QCD}}$ itself. Its bound $|\bar\theta|\lesssim10^{-10}$ from the neutron electric dipole moment is the smallest dimensionless number in the category.

**What is not present.** There is no weak CP-violating phase because the weak sector is deleted; no CKM phase survives. The only CP-odd parameter of the category is $\theta_{\mathrm{QCD}}$.

## The Coulomb Field

**The electric solution.** For a point electric charge $Q_{\mathrm{tot}}$ at rest, the Maxwell equation $\partial_{\imath} F_{\imath\jmath}=eJ_{\mathrm{em},\jmath}$ gives
$$
F_{0i}=\frac{eQ_{\mathrm{tot}}}{r^2}\frac{x_i}{r},\qquad
A_0=\frac{eQ_{\mathrm{tot}}}{r},\qquad
\mathbf E=\frac{eQ_{\mathrm{tot}}}{r^2}\hat{\mathbf r}.
$$
The potential is the usual $1/r$ Coulomb potential. For a static source made of a quark and an antiquark the total electric charge is the sum of their charges; for a colour-singlet hadron it is an integer or fractional multiple of $e$ fixed by the quark content.

**Colour Coulomb field.** The Yang–Mills equation linearised around a static colour source gives a colour potential. In a colour-singlet state the one-gluon-exchange potential between a quark and an antiquark is
$$
V_{q\bar q}(r)=-\frac{C_F\alpha_s}{r},\qquad C_F=\frac43,
$$
and between two quarks in the colour octet it is repulsive with a different colour factor. This is the perturbative Coulomb part; confinement adds a linear term at large distance, treated in [The Colour–Coulomb Potential at N=3](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html) and [The Strong-Coupling Corner of QCD+QED](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html).

**The magnetic dual and monopoles.** The photon has no magnetic monopole source in this category; the electric Maxwell equations have no magnetic charge term. The colour sector has no 't Hooft–Polyakov monopole because there is no adjoint scalar to provide the Higgs phase; the absence of a scalar is the reason the classical soliton list is short.

**Superposition and linearity of the photon.** Because Maxwell is linear, Coulomb fields superpose. The colour field does not superpose because of the self-interaction; the nonlinear term $g_s f_{abc}G_{b}G_{c}$ is what makes a single-gluon Coulomb field a solution only at weak coupling.

## Classical Solutions, Summarised

| Sector | Solution | Status |
|---|---|---|
| colour | plane wave (weak field) | free gluon wave |
| colour | BPST instanton / anti-instanton | Euclidean, $\varkappa=\pm1$ |
| colour | meron / self-dual multi-instanton | Euclidean, higher $\varkappa$ |
| colour | Coulomb exchange | perturbative potential |
| photon | plane wave | free photon |
| photon | Coulomb field | static charge |
| photon | no instanton | trivial bundle on $\mathbb R^4$ |

The classical solutions are the content of [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html); here the emphasis is that the instanton and the Coulomb field belong to different factors of the gauge group and that only the colour factor has a nontrivial topological sector.

## Checks

**Instanton charge.** The integral $\int G\tilde G\,g_s^2/(32\pi^2)=1$ for the BPST instanton with the trace normalisation $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$.

**Action.** $S_{\mathrm{inst}}=8\pi^2/g_s^2$ per unit topological charge, the standard value.

**Abelian absence.** $\int F\wedge F=0$ on $\mathbb R^4$; hence no $\theta_{\mathrm{em}}$.

**Coulomb normalisation.** $A_0=eQ_{\mathrm{tot}}/r$ with $\nabla^2(1/r)=-4\pi\delta^3(\mathbf r)$; the sign gives repulsion for like charges.

**Absence of scalar solitons.** No adjoint scalar means no 't Hooft–Polyakov monopole; no scalar means no soliton in the category.

## Summary

The solutions of QCD+QED are the non-abelian instantons of the colour sector, carrying integer topological charge and action $8\pi^2/g_s^2$, the theta vacuum weighting winding sectors by $e^{i\theta_{\mathrm{QCD}}\varkappa}$, and the Coulomb field of the photon with $A_0=eQ/r$. The photon has no instanton sector and no independent theta angle. The six quark zero modes in an instanton background connect the topological charge to the axial anomaly and make $\theta_{\mathrm{QCD}}$ physical. Colour and electric fields differ in linearity: Maxwell superposes, Yang–Mills does not.

## Extended Review: Derivation, Limits, and Consistency

The solutions article collects the three classical configurations that organise the category: instantons of the colour gauge field, the theta vacuum they label, and the Coulomb field of the abelian sector. Instantons are non-abelian and carry topological charge; the Coulomb solution is abelian and long-range; theta weights colour topological sectors.

The classical analysis begins by varying the density with respect to the independent connection fields and the fermion fields. Varying with respect to the gluon potential produces the Yang–Mills equation with a colour current; varying with respect to the photon potential produces Maxwell's equation with an electric current. The colour current is $g_s\bar q\mathbf{g}_{\imath} T_{a} q$, while the electric current contains both quark and lepton contributions, $e\sum_f Q_f\bar q_f\mathbf{g}_{\imath} q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha$. The fermion equation is the covariant Dirac equation with both connections. Because the colour group is non-abelian, the gluon equation is nonlinear; because the abelian group is not, Maxwell's equation is linear in the photon field apart from its sources.

The Bianchi identity $D_{\imath}\tilde G_{a,\imath\jmath}=0$ is an identity of the curvature, not an equation of motion. The electric Bianchi identity $\partial_{\imath}\tilde F_{\imath\jmath}=0$ similarly follows from the definition of $F_{\imath\jmath}$. Taking the divergence of the Yang–Mills equation mixes the colour current with the commutator of the potential and the field strength, so its conservation law is covariant rather than ordinary; taking the divergence of Maxwell's equation gives ordinary conservation of the total electric current because the photon has no self-coupling. The two conservation equations are independent and reflect the two gauge factors.

Boundary terms and the theta angle require separate treatment. At the classical level $G\tilde G$ is a total derivative, so it changes the action only by a boundary term and does not alter the local field equations for variations that vanish at infinity. It nevertheless contributes to the value of the action on topological sectors and therefore to the phase of a quantum configuration. The classical article must state both facts: theta is invisible in the local equations of motion, and theta is not a redundant parameter of the quantum theory. For the abelian field $F\tilde F$ is also a total derivative, but there is no instanton sector and no physical angle in the QED limit.

Plane-wave and Coulomb solutions illustrate the different characters of the two sectors. In the free limit the photon has two transverse polarisations, while the gluon has two transverse polarisations for each of eight colour directions. Around a weakly coupled Coulomb source the photon field is the standard $1/r$ potential; the colour field is not an abelian copy because the gluon self-coupling rearranges the nonlinear solution. At short distances asymptotic freedom makes the colour potential Coulomb-like with colour factor $C_F=4/3$ or $C_A=3$; at long distances the perturbative solution ceases to describe confinement. The article keeps these regimes distinct and does not import a linear confining term into the fundamental equations.

The classical equations are best read in pairs: the colour equation is nonlinear and covariant, while the electromagnetic equation is linear and supplies a long-range field. The quark and lepton equations are the same Dirac equation with different connections, so the coupling of matter to the two gauge fields is fixed by the same minimal-coupling prescription. The stress tensor obtained by varying the action with respect to the metric is the sum of the gauge-field stress tensors and the fermion stress tensors; each piece is separately conserved only when its own current is conserved, while the total is conserved identically. Boundary terms in the action change the canonical charges but not the local equations, which is why the theta term can be a total derivative and still label a distinct quantum vacuum.

A subtlety in the classical analysis is the difference between the colour current and the electric current. The colour current carries an adjoint index and is covariantly conserved; its conservation law contains a term with the gluon potential because the colour group is non-abelian. The electric current is a colour singlet and is ordinarily conserved because the photon has no self-interaction. When quarks are present, the same quark field contributes to both currents, so the two conservation laws are not independent at the level of the fermion equations: they are two faces of the same covariant Dirac equation. This coupling is the classical origin of mixed loop contributions such as quark loops with both gluon and photon external legs.

The instanton is a finite-action solution of the Euclidean Yang–Mills equation with the field strength proportional to its dual. Its topological charge is the integral of $g_s^2G\tilde G/(32\pi^2)$, an integer that determines the winding of the gauge transformation at infinity. The theta term adds $i\theta_{\mathrm{QCD}}$ times this integer to the Euclidean action, so a configuration of charge $k$ receives weight $e^{i\theta k}$; summing over $k$ produces a periodic dependence on theta with period $2\pi$. The abelian sector has no finite-energy instanton in four-dimensional flat spacetime because the electromagnetic gauge field is not non-abelian and has no integer topological charge; a Coulomb solution is instead specified by a point charge $Q$ and potential $A_0=eQ/r$, with field strength $F_{0i}=eQ\hat r_i/r^2$. In the presence of a static colour source the Yang–Mills equation is nonlinear and the Coulomb-like solution is only reliable at short distances where the coupling is small; confinement changes the long-distance potential. The theta vacuum is the coherent superposition of colour gauge-field configurations weighted by $e^{i\theta k}$, and the energy depends on theta through the topological susceptibility; the abelian Coulomb field is an ordinary coherent vertex operator with no theta parameter. The article keeps the two solution types separate because they belong to different gauge factors and have different topological and infrared behaviour.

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

1. **Counting check.** The instanton has integer topological charge and action contribution $i\theta_{\mathrm{QCD}}k$; the Coulomb field has charge $Q$ and $F_{0i}=eQ\hat r_i/r^2$, with no theta dependence. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: instantons and the theta vacuum disappear, leaving the Coulomb field of the abelian sector. Set $e=0$: the Coulomb field disappears, leaving the colour instanton and theta vacuum. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The solutions follow from [The Field Equation](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) and are used in [The Classical Solutions](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html), [The Angle the Classical Limit Cannot See](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html), and [The Solutions of QCD: Instantons, the Theta Vacuum and the Solitons](../articles_physics/the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Solutions of QCD: Instantons, the Theta Vacuum and the Solitons](../articles_physics/the-solutions-of-qcd-instantons-the-theta-vacuum-and-the-solitons.html) — the colour solutions in full.
- [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) — the equations solved here.
- [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html) — plane waves, Coulomb and the non-abelian vacuum.
- [The Angle the Classical Limit Cannot See in QCD+QED](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html) — why $\theta$ is a total derivative until the loop.
