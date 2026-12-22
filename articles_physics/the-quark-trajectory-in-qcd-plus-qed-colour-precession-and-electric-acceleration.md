# __The Quark Trajectory in QCD+QED: Colour Precession and Electric Acceleration__

----> <a href="../articles_physics_simplified/the-quark-trajectory-in-qcd-plus-qed-colour-precession-and-electric-acceleration_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** A quark in external gluon and photon fields has two simultaneous motions: its position accelerates under the electric force $eQ_f\mathbf E$ plus the colour force, and its colour charge precesses in the adjoint under the gluon potential. The electric acceleration is ordinary Lorentz acceleration; the colour precession is a rotation in colour space with conserved norm. The two are independent in the sense that the photon field does not rotate colour and the colour field does not change electric charge.

**The one-line statement.** Position follows the summed Lorentz–Wong force; colour follows the Wong parallel-transport equation; electric charge is a constant.

**Where this sits.** This specialises [The Force on a Trajectory in QCD+QED](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html) to a single quark and separates the two motions. It is the trajectory counterpart of [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html).

## The Equations for a Quark

A quark of flavour $f$ has electric charge $Q_f=+\tfrac23$ or $-\tfrac13$, mass $m_f$, and colour charge $Q_{a}$ in the adjoint (classical limit of the colour line). Its equations are
$$
\frac{\mathrm dp_{\imath}}{\mathrm d\tau}
=eQ_fF_{\imath\jmath}\dot x_{\jmath}
+g_sQ_{a}G_{a,\imath\jmath}\dot x_{\jmath},
\qquad
\frac{\mathrm dQ_{a}}{\mathrm d\tau}
+g_s f_{abc}\dot x_{\imath} G_{b,\imath}Q_{c}=0,
$$
with $\dot x_{\imath}=\mathrm dx_{\imath}/\mathrm d\tau$, $p_{\imath}=m_f\dot x_{\imath}$, and
$$
\sum_aQ_{a}Q_{a}=\text{const}.
$$
The quark also feels the strong force from its own colour charge; a single isolated quark is confined, so the trajectory is a formal classical description useful in perturbation theory, in a colour field, or inside a colour-singlet composite.

## Electric Acceleration

Take a purely electric static photon field in the $z$ direction, $A_0=-\mathbf E\cdot\mathbf x$ (sign convention), $F_{0i}=E_i$, and set the colour field to zero. Then
$$
\frac{\mathrm dp_{\imath}}{\mathrm d\tau}=eQ_fF_{\imath\jmath}\dot x_{\jmath}.
$$
For a quark starting from rest, the spatial momentum grows in the field direction and the energy grows according to the relativistic work equation; in the non-relativistic limit
$$
m_f\frac{\mathrm d^2\mathbf x}{\mathrm dt^2}=eQ_f\mathbf E,
$$
so the acceleration is $\mathbf a=eQ_f\mathbf E/m_f$: up-type quarks accelerate in the direction of $\mathbf E$ with $+\tfrac23 e$, down-type quarks opposite with $-\tfrac13 e$, and the acceleration is inversely proportional to the quark mass. The quarks are never asymptotically free because of confinement, but in a short-lived hard process the electric acceleration is the ordinary Lorentz result.

**Magnetic part.** For a pure magnetic field $\mathbf B$, the spatial force is $eQ_f\mathbf v\times\mathbf B$; the speed is constant and the motion is circular with cyclotron frequency $eQ_fB/E$. The quark's electric charge is the only coupling to the photon; there is no anomalous magnetic moment term at dimension four.

## Colour Precession

Take a purely electric colour potential, $G_{b,0}=\phi_{b}(\mathbf x)$, $G_{b,i}=0$, and set the photon field to zero. For a slowly moving quark ($\dot x_{0}\simeq1$, $\dot x_{i}\simeq0$), the precession equation becomes
$$
\frac{\mathrm dQ_{a}}{\mathrm dt}
=-g_s f_{abc}\phi_{b}Q_{c}.
$$
This is a rotation of the adjoint vector $Q_{a}$ with generator $(T_{\mathrm{adj},b})_{ac}=-if_{abc}$ (in the convention where the adjoint generators satisfy $[T_{\mathrm{adj},b},T_{\mathrm{adj},c}]=if_{bcd}T_{\mathrm{adj},d}$): the colour charge rotates in colour space under the colour-electric potential. The angular frequency is of order $g_s|\phi|$, and the rotation axis is the direction $\phi_{b}$ in adjoint space.

**Norm conservation.** The norm $\sum_aQ_{a}Q_{a}$ is constant because $f_{abc}$ is antisymmetric in $a,c$. The precession does not shrink the colour charge; it changes its orientation. A colour-singlet combination $\sum_aQ_{a}Q_{a}=0$ would not precess (classically), consistent with its zero net colour.

**Magnetic colour.** For a colour-magnetic field $G_{b,i}$, the equation has the analogous $\dot x_iG_{b,i}$ term, giving a colour-magnetic rotation much like the Lorentz force's magnetic part. The full covariant equation is the adjoint parallel transport along the worldline, valid for arbitrary velocity.

**Abelian limit.** Setting $f_{abc}=0$ freezes the colour charge: $\mathrm dQ_{a}/\mathrm dt=0$. The precession is a purely non-abelian phenomenon; eight independent abelian colour charges would each be constant.

## Comparing the Two Motions

| Motion | Field that drives it | Rate | Conserved quantity |
|---|---|---|---|
| electric acceleration | photon $F_{\imath\jmath}$ | $eQ_fE/m_f$ (non-relativistic) | electric charge $Q_f$ |
| magnetic bending | photon $F_{\imath\jmath}$ | $eQ_fB/E$ | speed $|\mathbf v|$ |
| colour precession | gluon $G_{a,\imath}$ | $\sim g_s|\phi|$ | colour norm $Q_{a}Q_{a}$ |
| colour magnetic rotation | gluon $G_{a,i}$ | $\sim g_s|\mathbf A|$ | colour norm $Q_{a}Q_{a}$ |

The photon drives the position but never rotates the colour index. The gluon drives both position (through the colour field strength) and colour orientation (through parallel transport). Electric charge is a fixed label of the species; colour orientation is dynamical.

**Time-scale remark.** For a relativistic quark in a hard process, the colour precession frequency $g_s\phi$ and the electric acceleration rate $eQ_fE/m_f$ are independent; neither is tuned to the other. In a colour-singlet bound state, the colour field adjusts so that the net colour force cancels, while the electric Coulomb field acts on the fractional charges.

## Biquaternion Form

In the biquaternion language the four-velocity and momentum are biquaternion-valued, the force equation is one biquaternion equation with the summed field strength $F_{\imath\jmath}+g_sQ_{a}G_{a,\imath\jmath}/(eQ_f)$ (with the colour index inert), and the precession equation acts on the adjoint colour label. The photon and gluon contributions add because they multiply the same four-velocity; the colour rotation is an internal adjoint action independent of the spacetime part. The charge $Q_f$ is a real number multiplying the photon connection; no colour matrix multiplies it.

## Checks

**Charge constancy.** $\dot Q_f=0$; the photon coupling does not change the species.

**Norm conservation.** $\mathrm d(Q_{a}Q_{a})/\mathrm dt=-2g_sf_{abc}\phi_{b}Q_{a}Q_{c}=0$ by antisymmetry of $f_{abc}$.

**Abelian limit.** $f_{abc}=0$ gives $\dot Q_{a}=0$ and an ordinary Lorentz force for each off the eight colour directions.

**Non-relativistic limit.** For $\mathbf v\ll1$, $\mathrm d\mathbf p/\mathrm dt\simeq m_f\mathrm d\mathbf v/\mathrm dt=eQ_f\mathbf E+\text{colour term}$, matching the Newtonian form.

**Absence checks.** No weak force, no scalar force, no electric-charge precession, no colour mixing from the photon.

## Summary

A quark trajectory in QCD+QED is the superposition of electric acceleration under the Lorentz force $eQ_fF_{\imath\jmath}\dot x_{\jmath}$ and colour motion under the Wong equation. In a static colour potential the colour charge precesses in the adjoint at a rate set by $g_s\phi$ with conserved norm; in an abelian limit the precession freezes. The electric charge is constant and the photon does not rotate colour. The two forces add in the momentum equation without mixing.

## Extended Review: Derivation, Limits, and Consistency

The quark trajectory is the concrete case of a colour triplet with electric charge $Q_f$. In an external gluon field its colour charge rotates; in an external photon field its electric charge accelerates it; the two effects add without mixing.

The classical analysis begins by varying the density with respect to the independent connection fields and the fermion fields. Varying with respect to the gluon potential produces the Yang–Mills equation with a colour current; varying with respect to the photon potential produces Maxwell's equation with an electric current. The colour current is $g_s\bar q\mathbf{g}_{\imath} T_{a} q$, while the electric current contains both quark and lepton contributions, $e\sum_f Q_f\bar q_f\mathbf{g}_{\imath} q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha$. The fermion equation is the covariant Dirac equation with both connections. Because the colour group is non-abelian, the gluon equation is nonlinear; because the abelian group is not, Maxwell's equation is linear in the photon field apart from its sources.

The Bianchi identity $D_{\imath}\tilde G_{a,\imath\jmath}=0$ is an identity of the curvature, not an equation of motion. The electric Bianchi identity $\partial_{\imath}\tilde F_{\imath\jmath}=0$ similarly follows from the definition of $F_{\imath\jmath}$. Taking the divergence of the Yang–Mills equation mixes the colour current with the commutator of the potential and the field strength, so its conservation law is covariant rather than ordinary; taking the divergence of Maxwell's equation gives ordinary conservation of the total electric current because the photon has no self-coupling. The two conservation equations are independent and reflect the two gauge factors.

Boundary terms and the theta angle require separate treatment. At the classical level $G\tilde G$ is a total derivative, so it changes the action only by a boundary term and does not alter the local field equations for variations that vanish at infinity. It nevertheless contributes to the value of the action on topological sectors and therefore to the phase of a quantum configuration. The classical article must state both facts: theta is invisible in the local equations of motion, and theta is not a redundant parameter of the quantum theory. For the abelian field $F\tilde F$ is also a total derivative, but there is no instanton sector and no physical angle in the QED limit.

Plane-wave and Coulomb solutions illustrate the different characters of the two sectors. In the free limit the photon has two transverse polarisations, while the gluon has two transverse polarisations for each of eight colour directions. Around a weakly coupled Coulomb source the photon field is the standard $1/r$ potential; the colour field is not an abelian copy because the gluon self-coupling rearranges the nonlinear solution. At short distances asymptotic freedom makes the colour potential Coulomb-like with colour factor $C_F=4/3$ or $C_A=3$; at long distances the perturbative solution ceases to describe confinement. The article keeps these regimes distinct and does not import a linear confining term into the fundamental equations.

The classical equations are best read in pairs: the colour equation is nonlinear and covariant, while the electromagnetic equation is linear and supplies a long-range field. The quark and lepton equations are the same Dirac equation with different connections, so the coupling of matter to the two gauge fields is fixed by the same minimal-coupling prescription. The stress tensor obtained by varying the action with respect to the metric is the sum of the gauge-field stress tensors and the fermion stress tensors; each piece is separately conserved only when its own current is conserved, while the total is conserved identically. Boundary terms in the action change the canonical charges but not the local equations, which is why the theta term can be a total derivative and still label a distinct quantum vacuum.

A subtlety in the classical analysis is the difference between the colour current and the electric current. The colour current carries an adjoint index and is covariantly conserved; its conservation law contains a term with the gluon potential because the colour group is non-abelian. The electric current is a colour singlet and is ordinarily conserved because the photon has no self-interaction. When quarks are present, the same quark field contributes to both currents, so the two conservation laws are not independent at the level of the fermion equations: they are two faces of the same covariant Dirac equation. This coupling is the classical origin of mixed loop contributions such as quark loops with both gluon and photon external legs.

A quark in a static background has a colour charge $Q_{a}$ in the fundamental representation and an electric charge $Q_f=+2/3$ or $-1/3$. The colour precession rate is proportional to $g_s|G|$; the electric acceleration is proportional to $eQ_f|F|$. Because the colour field is non-abelian, the precession is a rotation generated by the structure constants and the colour charge remains in the same representation; the colour Casimir $C_F=4/3$ is conserved. In a pure Coulomb electric field the quark accelerates along the field with the usual Lorentz force, while its colour charge is unchanged if no gluon field is present. In a pure chromoelectric field the colour charge precesses and the quark feels a colour force depending on its colour orientation; the resulting trajectory is not a simple Coulomb scattering because the orientation changes along the path. If both fields are present, the acceleration is the sum of the electric and colour forces, and the precession is driven only by the gluon potential. At short distances the quark's colour charge is well defined and the classical equation applies; at long distances confinement binds it into a colour-singlet hadron, where the individual colour charge is no longer an observable. The article uses the trajectory to connect the field equations to the Wong equation and to the non-relativistic potential of the heavy-quark bound-state corner.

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

1. **Counting check.** The quark has $Q_f=+2/3$ (up-type) or $-1/3$ (down-type) and colour representation $\mathbf3$ with $C_F=4/3$; the colour precession is generated by the gluon field, the electric acceleration by the photon field. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Turn off the gluon: the colour charge is constant and the trajectory is ordinary electromagnetic. Turn off the photon: the colour charge precesses and the electric acceleration disappears. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The trajectory follows from [The Force on a Trajectory](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html) and is used in the non-relativistic corner [The Colour Coulomb Potential](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html) and [The Composite Corner](the-composite-corner-of-qcd-plus-qed-thomas-precession-and-wong-s-equation.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Force on a Trajectory in QCD+QED](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html) — the combined force equation.
- [The Wong Equation](../articles_physics/the-force-on-a-trajectory-in-qcd-the-wong-equation-and-the-limit-of-the-probe.html) — colour precession in the QCD parent.
- [The Lorentz Force](../articles_physics/the-lorentz-force-in-biquaternion-form.html) — electric acceleration in the QED parent.
- [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html) — the fields acting on the quark.
- [The Composite Corner of QCD+QED](the-composite-corner-of-qcd-plus-qed-thomas-precession-and-wong-s-equation.html) — the composite trajectory.
