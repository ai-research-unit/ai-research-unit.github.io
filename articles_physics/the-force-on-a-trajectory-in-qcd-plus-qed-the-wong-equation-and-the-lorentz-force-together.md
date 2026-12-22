# __The Force on a Trajectory in QCD+QED: The Wong Equation and the Lorentz Force Together__

----> <a href="../articles_physics_simplified/the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** A point particle in QCD+QED carries two charges: an electric charge $q$ that is constant, and a colour charge $Q_{a}$ that precesses in the gluon field. Its trajectory obeys the combined Wong–Lorentz equation, with the colour precession equation completing the system. The two forces add; the colour charge evolves in the covariant way fixed by the non-abelian field.

**The one-line statement.**
$$
\frac{\mathrm dp_{\imath}}{\mathrm d\tau}
=e Q_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath}
+g_s Q_{a}\,G_{a,\imath\jmath}\dot x_{\jmath},
\qquad
\frac{\mathrm dQ_{a}}{\mathrm d\tau}
+g_s f_{abc}\dot x_{\imath}\,G_{b,\imath}Q_{c}=0.
$$

**Where this sits.** This is the worldline form of [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html). It combines the colour force of the QCD category, [The Wong Equation](../articles_physics/the-force-on-a-trajectory-in-qcd-the-wong-equation-and-the-limit-of-the-probe.html), with the ordinary Lorentz force of [The Lorentz Force](../articles_physics/the-lorentz-force-in-biquaternion-form.html). It precedes the covariant trajectory of the same charged coloured particle.

## The Worldline Action

The point-particle action coupled to both gauge fields is
$$
S=-m\int\mathrm d\tau
+\int\mathrm d\tau\,\Big(eQ_{\mathrm{em}}A_{\imath}(x)\dot x_{\imath}
+g_sQ_{a}G_{a,\imath}(x)\dot x_{\imath}\Big)
+\text{colour-transport term}.
$$
The first term is the free massive particle; the middle terms couple the electric charge $Q_{\mathrm{em}}$ to the photon and the colour charge $Q_{a}$ to the gluon. Varying with respect to $x_{\imath}$ gives the force equation; varying with respect to $Q_{a}$ with the constraint $dQ_{a}/d\tau$ gives the precession equation (see [The Wong Equation](../articles_physics/the-force-on-a-trajectory-in-qcd-the-wong-equation-and-the-limit-of-the-probe.html) for the sign convention of the transport term).

**The electric charge.** $Q_{\mathrm{em}}$ is a number fixed by the species: $+\tfrac23$, $-\tfrac13$, or $-1$. It is the same on both chiralities and does not change along the trajectory. There is no electric-charge precession.

**The colour charge.** $Q_{a}$ is a vector in the adjoint of $\mathrm{SU}(3)$, normalised so that $Q_{a}Q_{a}=\sum_aQ_{a}Q_{a}$ is a constant of motion. For an isolated quark it is in the fundamental rather than the adjoint; the adjoint notation here is the classical limit in which the colour charge is treated as an eight-component c-number variable. A quark-line colour charge is a $\mathrm{SU}(3)$ matrix; its adjoint component pushes the particle in the colour-electric and colour-magnetic fields.

**No scalar, no weak force.** There is no scalar force term and no weak interaction term. The particle is not coupled to $W_{\pm}$, $Z$, or a scalar; nor is there a neutrino worldline in the category.

## The Two Force Terms

**Lorentz force.** The electromagnetic part is
$$
f_{\mathrm{em},\imath}=eQ_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath}.
$$
In components with $F_{0i}=E_i$, $F_{ij}=-\varepsilon_{ijk}B_k$ (depending on the metric sign convention), the spatial force is the familiar $eQ_{\mathrm{em}}(\mathbf E+\mathbf v\times\mathbf B)$. The photon is abelian; the force is linear in the field and superposes.

**Wong force.** The colour part is
$$
f_{\mathrm{col},\imath}=g_sQ_{a}G_{a,\imath\jmath}\dot x_{\jmath}.
$$
It has the same Lorentz structure as the electric force, but with an octet colour charge $Q_{a}$ and an octet field strength $G_{a,\imath\jmath}$. Because the field strength contains the commutator term $g_s f_{abc}G_{b}G_{c}$, the colour force is nonlinear in the gauge potential.

**The total equation.** The two terms add without cross terms:
$$
\frac{\mathrm dp_{\imath}}{\mathrm d\tau}
=f_{\mathrm{em},\imath}+f_{\mathrm{col},\imath}.
$$
There is no mixed $A G$ force because there is no mixed field strength.

## The Wong Precession Equation

The colour charge is not constant:
$$
\frac{\mathrm dQ_{a}}{\mathrm d\tau}
=-g_s f_{abc}\,\dot x_{\imath} G_{b,\imath}Q_{c}.
$$
This can be written in covariant form using the adjoint covariant derivative along the worldline,
$$
\frac{\mathrm DQ_{a}}{\mathrm d\tau}
=\frac{\mathrm dQ_{a}}{\mathrm d\tau}
+g_s f_{abc}\dot x_{\imath} G_{b,\imath}Q_{c}=0.
$$
The equation says the colour charge is parallel-transported in the adjoint representation along the trajectory. The norm
$$
\frac{\mathrm d}{\mathrm d\tau}\left(\sum_aQ_{a}Q_{a}\right)=2g_s f_{abc}\dot x_{\imath} G_{b,\imath}Q_{a}Q_{c}=0
$$
is conserved because $f_{abc}$ is antisymmetric in $a,c$. The colour charge rotates rather than shrinks.

**The abelian limit.** Setting $f_{abc}=0$ gives $\mathrm dQ_{a}/\mathrm d\tau=0$: eight constant abelian colour charges, each obeying an ordinary Lorentz force. This matches eight copies of QED in the colour sector.

**The singlet.** If $\sum_aQ_{a}Q_{a}=0$ (the classical colour-singlet condition), the colour force vanishes, and the particle moves only according to its electric charge. A colour-singlet composite with zero net electric charge therefore feels neither force at the classical point-particle level; its internal structure feels the fields through higher multipoles.

## The Fields Acting on the Particle

The force equation is coupled to the field equations of [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html). In the test-particle approximation the fields are fixed external solutions:
- the photon field is the Maxwell solution, e.g. the Coulomb field $A_0=eQ_{\mathrm{tot}}/r$ for a static charge;
- the gluon field is a solution of the Yang–Mills equation, e.g. a weak plane wave or (in Euclidean signature) an instanton.

The backreaction is included by retaining the currents $J_{a,\jmath}$ and $J_{\mathrm{em},\jmath}$ in the field equations. For a system of particles the colour current is $J_{a,\jmath}(x)=\sum_i g_s Q_{i,a}\dot x_{i,\jmath}\delta^{(3)}(\mathbf x-\mathbf x_i)$ (with the appropriate proper-time factor) and the electric current is $J_{\mathrm{em},\jmath}(x)=\sum_i eQ_{\mathrm{em},i}\dot x_{i,\jmath}\delta^{(3)}(\mathbf x-\mathbf x_i)$.

## Biquaternion Form of the Worldline

In the biquaternion language the four-momentum $p_{\imath}$ and field strengths $F_{\imath\jmath}$, $G_{a,\imath\jmath}$ are encoded in biquaternion-valued objects; the force equation becomes a single biquaternion equation, and the colour index is an inert adjoint label. The electric and colour forces add because the photon and gluon field strengths are both biquaternion-valued and their sum multiplies the velocity; the precession equation acts only on the colour label. The sign rule and dictionary are the same as in the QCD Wong equation and the QED Lorentz force articles.

## Checks

**Dimensions.** $[\dot x]=0$ in proper time, $[p]=1$, $[F]=2$, $[e]=[g_s]=0$ in these units, so both force terms have dimension $3$ per unit proper time; consistent.

**Charge conservation.** $Q_{\mathrm{em}}$ is constant; $Q_{a}Q_{a}$ is conserved by the antisymmetry of $f_{abc}$.

**Gauge covariance.** Under a gauge transformation $Q_{a}$ transforms in the adjoint; the precession equation is covariant and the force equation transforms with $x_{\imath}$ unchanged.

**Abelian limit.** $f_{abc}=0$ gives eight constant colour charges and ordinary Lorentz forces, matching eight free Maxwell fields.

**Absence checks.** No weak force, no scalar force, no photon–gluon mixed force, no neutrino trajectory.

## Summary

A trajectory in QCD+QED is governed by the sum of the Lorentz force $eQ_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath}$ and the Wong force $g_sQ_{a}G_{a,\imath\jmath}\dot x_{\jmath}$, together with the adjoint parallel transport of the colour charge $Q_{a}$. The electric charge is constant; the colour charge precesses with conserved norm. The two factors add without mixing, and in the abelian limit the colour charges become eight constant abelian charges. No scalar, weak or mixed force is present.

## Extended Review: Derivation, Limits, and Consistency

A point particle carrying both colour charge $Q_{a}$ and electric charge $Q_{\mathrm{em}}$ obeys the Wong equation for its colour precession and the Lorentz force for its electric acceleration. The two forces act on different internal charges and do not mix at the classical level.

The classical analysis begins by varying the density with respect to the independent connection fields and the fermion fields. Varying with respect to the gluon potential produces the Yang–Mills equation with a colour current; varying with respect to the photon potential produces Maxwell's equation with an electric current. The colour current is $g_s\bar q\mathbf{g}_{\imath} T_{a} q$, while the electric current contains both quark and lepton contributions, $e\sum_f Q_f\bar q_f\mathbf{g}_{\imath} q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha$. The fermion equation is the covariant Dirac equation with both connections. Because the colour group is non-abelian, the gluon equation is nonlinear; because the abelian group is not, Maxwell's equation is linear in the photon field apart from its sources.

The Bianchi identity $D_{\imath}\tilde G_{a,\imath\jmath}=0$ is an identity of the curvature, not an equation of motion. The electric Bianchi identity $\partial_{\imath}\tilde F_{\imath\jmath}=0$ similarly follows from the definition of $F_{\imath\jmath}$. Taking the divergence of the Yang–Mills equation mixes the colour current with the commutator of the potential and the field strength, so its conservation law is covariant rather than ordinary; taking the divergence of Maxwell's equation gives ordinary conservation of the total electric current because the photon has no self-coupling. The two conservation equations are independent and reflect the two gauge factors.

Boundary terms and the theta angle require separate treatment. At the classical level $G\tilde G$ is a total derivative, so it changes the action only by a boundary term and does not alter the local field equations for variations that vanish at infinity. It nevertheless contributes to the value of the action on topological sectors and therefore to the phase of a quantum configuration. The classical article must state both facts: theta is invisible in the local equations of motion, and theta is not a redundant parameter of the quantum theory. For the abelian field $F\tilde F$ is also a total derivative, but there is no instanton sector and no physical angle in the QED limit.

Plane-wave and Coulomb solutions illustrate the different characters of the two sectors. In the free limit the photon has two transverse polarisations, while the gluon has two transverse polarisations for each of eight colour directions. Around a weakly coupled Coulomb source the photon field is the standard $1/r$ potential; the colour field is not an abelian copy because the gluon self-coupling rearranges the nonlinear solution. At short distances asymptotic freedom makes the colour potential Coulomb-like with colour factor $C_F=4/3$ or $C_A=3$; at long distances the perturbative solution ceases to describe confinement. The article keeps these regimes distinct and does not import a linear confining term into the fundamental equations.

The classical equations are best read in pairs: the colour equation is nonlinear and covariant, while the electromagnetic equation is linear and supplies a long-range field. The quark and lepton equations are the same Dirac equation with different connections, so the coupling of matter to the two gauge fields is fixed by the same minimal-coupling prescription. The stress tensor obtained by varying the action with respect to the metric is the sum of the gauge-field stress tensors and the fermion stress tensors; each piece is separately conserved only when its own current is conserved, while the total is conserved identically. Boundary terms in the action change the canonical charges but not the local equations, which is why the theta term can be a total derivative and still label a distinct quantum vacuum.

A subtlety in the classical analysis is the difference between the colour current and the electric current. The colour current carries an adjoint index and is covariantly conserved; its conservation law contains a term with the gluon potential because the colour group is non-abelian. The electric current is a colour singlet and is ordinarily conserved because the photon has no self-interaction. When quarks are present, the same quark field contributes to both currents, so the two conservation laws are not independent at the level of the fermion equations: they are two faces of the same covariant Dirac equation. This coupling is the classical origin of mixed loop contributions such as quark loops with both gluon and photon external legs.

The particle's trajectory $x_{\imath}(\tau)$ and colour charge $Q_{a}(\tau)$ are subject to $m\,d u_{\imath}/d\tau=g_sQ_{a}G_{a,\imath\jmath}u_{\jmath}+eQ_{\mathrm{em}}F_{\imath\jmath}u_{\jmath}$ and $dQ_{a}/d\tau=-g_s f_{abc}Q_{b}G_{c,\imath}u_{\imath}$ (with signs fixed by the convention). The colour charge precesses in the colour space under the gluon potential, while the electric charge is a scalar and does not precess. The force term contains both curvatures: the colour part contracts $Q_{a}$ with the gluon field strength, and the electromagnetic part multiplies $Q_{\mathrm{em}}$ by the photon field strength. Because the photon is a colour singlet and the gluon is electrically neutral, there is no cross term $Q_{a} F_{\imath\jmath}$ or $Q_{\mathrm{em}}G_{a,\imath\jmath}$ in the force law; the two interactions couple to their own charges. The colour charge norm $Q_{a}Q_{a}$ is conserved by the Wong equation because the precession is a rotation in colour space, so the Casimir of the representation is a constant of motion. For a colour-singlet composite the total $Q_{a}$ vanishes and the colour force cancels between constituents, while the electric charge is the sum of the constituents' charges and couples to the photon. The equation is the classical limit of the one-loop scattering of a coloured particle in an external colour field and of the eikonal approximation to the quark–gluon vertex.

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

1. **Counting check.** The force has a colour term $g_sQ_{a}G_{a,\imath\jmath}$ and an electric term $eQ_{\mathrm{em}}F_{\imath\jmath}$. The colour charge precesses via the Wong equation; the electric charge is a scalar constant. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** For a colour singlet $Q_{a}=0$, only the Lorentz force remains. For a neutral particle $Q_{\mathrm{em}}=0$, only the colour force and precession remain. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The equations are the classical limit of [The Field Equation](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) and are applied to a quark in [The Quark Trajectory](the-quark-trajectory-in-qcd-plus-qed-colour-precession-and-electric-acceleration.html) and to composites in [The Composite Corner](the-composite-corner-of-qcd-plus-qed-thomas-precession-and-wong-s-equation.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Wong Equation: The Force on a Colour-Charged Trajectory](../articles_physics/the-force-on-a-trajectory-in-qcd-the-wong-equation-and-the-limit-of-the-probe.html) — the colour force in full.
- [The Lorentz Force: The Force on a Charged Trajectory](../articles_physics/the-lorentz-force-in-biquaternion-form.html) — the electromagnetic force.
- [The Field Equation of QCD+QED](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) — the fields in the force.
- [The Free Layer of QCD+QED](the-free-layer-of-qcd-plus-qed-one-photon-eight-gluons-and-nine-charged-fermions.html) — the uncoupled limit.
