# __The Composite Corner of QCD+QED: Thomas Precession and Wong's Equation__

----> <a href="../articles_physics_simplified/the-composite-corner-of-qcd-plus-qed-thomas-precession-and-wong-s-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** A composite particle — a hadron or a colour-singlet bound state — has a centre-of-mass trajectory governed by the total electric charge (and no net colour), while its spin undergoes Thomas precession from the acceleration of the trajectory and, if the object carries a magnetic dipole moment, additional spin precession in the external fields. The internal constituents experience the Wong colour precession with their individual colour charges; for a colour-singlet composite the total colour charge vanishes, so the centre-of-mass motion has no net colour force or colour precession from the external colour field. The composite corner thus shows two different precessions: kinematic spin precession (Thomas) and dynamical colour precession of constituents (Wong's equation).

**The one-line statement.** A composite colour-singlet moves electrically and its spin undergoes Thomas precession; its coloured constituents obey Wong's equation internally; the total colour charge of the singlet is zero.

**Where this sits.** This combines [The Quark Trajectory in QCD+QED](the-quark-trajectory-in-qcd-plus-qed-colour-precession-and-electric-acceleration.html) with the classical spin/Thomas precession of the Standard Model article of the same name. It sits in the non-relativistic/composite approximation family with [The Non-Relativistic Corner](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html).

## The Composite Trajectory

**Total charges.** A colour-singlet composite (meson, baryon, positronium, hydrogen-like atom) has
$$
Q_{\mathrm{colour},a}=\sum_{\text{constituents}}Q_{i,a}=0,
\qquad
Q_{\mathrm{em}}=\sum_{\text{constituents}}Q_i.
$$
The centre-of-mass motion in external gluon and photon fields obeys the Lorentz–Wong equation with $Q_{a}=0$ for the total colour:
$$
\frac{\mathrm dp_{\imath}}{\mathrm d\tau}=eQ_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath},
\qquad
\frac{\mathrm dQ_{a}}{\mathrm d\tau}=0\quad(Q_{a}=0).
$$
Hence a colour-singlet composite moves like a charged point particle with charge $Q_{\mathrm{em}}$, no net colour force, and no centre-of-mass colour precession. The quark constituents inside still feel the gluon field and undergo internal Wong precession; the internal colour forces bind them and cancel in the sum for the singlet.

**If the composite is not a singlet.** A coloured composite (a hypothetical colour non-singlet bound state, or a coloured constituent in a larger system) would have $Q_{a}\ne0$ and would obey the full Wong equation at the centre-of-mass level; such states are not asymptotic in QCD+QED because of confinement. In a colour-singlet hadron the total $Q_{a}$ vanishes and the long-wavelength gluon field couples only to the internal colour polarisability, not to a net colour charge.

**Constituent trajectories.** Inside the composite the individual quark colour charges obey
$$
\frac{\mathrm dQ_{i,a}}{\mathrm d\tau}+g_sf_{abc}\dot x_{i\imath}G_{b,\imath}Q_{i,c}=0,
$$
with $\sum_iQ_{i,a}=0$ at each time (singlet). The internal gluon field is strong, so the constituent colour precession is fast compared with the centre-of-mass precession; the composite's colour response is the average of the internal dynamics.

## Thomas Precession

**Kinematic origin.** Thomas precession is the rotation of the rest frame of an accelerated particle relative to the lab frame; it follows from the non-commutativity of boosts and is purely kinematic. For a trajectory with velocity $\mathbf v$ and acceleration $\mathbf a$ (in units $c=1$), the Thomas angular velocity is
$$
\boldsymbol\omega_T
=\frac{\gamma^2}{\gamma+1}\,\mathbf a\times\mathbf v
=\frac{\gamma-1}{v^2}\,\mathbf v\times\mathbf a,
$$
with $\gamma=1/\sqrt{1-v^2}$. In the non-relativistic limit $\gamma\simeq1+\tfrac12v^2$,
$$
\boldsymbol\omega_T\simeq\frac12\,\mathbf a\times\mathbf v.
$$
The sign convention is such that for circular motion the Thomas precession is opposite to the orbital angular velocity, reducing the spin–orbit splitting by the factor $1/2$ (the Thomas factor).

**Spin precession.** A spin vector $\mathbf S$ in the rest frame precesses according to
$$
\frac{\mathrm d\mathbf S}{\mathrm dt}=\boldsymbol\omega_T\times\mathbf S+\text{($g$-factor magnetic term)}.
$$
For a particle with magnetic moment $\boldsymbol\mu=g\frac{eQ}{2m}\mathbf S$, the total precession in external fields is given by the Bargmann–Michel–Telegdi equation; in the non-relativistic limit the magnetic term is $-g\frac{eQ}{2m}\mathbf B\times\mathbf S$ plus the Thomas term from the electric field. The combination gives the anomalous magnetic moment contribution; the Thomas term is the kinematic correction required for consistency of the spin dynamics with Lorentz invariance.

**Electric and colour fields.** The Thomas precession is driven by acceleration regardless of its cause: an electric Coulomb acceleration, a confining colour force, or a combination. In a bound composite the acceleration of the constituents produces Thomas precession of their spins; the centre-of-mass acceleration produces the Thomas precession of the composite spin. The colour field enters through the acceleration it produces, not as a separate spin–colour coupling at leading order.

## Wong's Equation for the Composite

**Constituent colour precession.** Wong's equation for each constituent is the colour parallel transport along its worldline:
$$
\frac{\mathrm dQ_{i,a}}{\mathrm d\tau}
+g_sf_{abc}\dot x_{i\imath}G_{b,\imath}Q_{i,c}=0.
$$
For the composite, summing over constituents gives the total colour charge evolution. Since $f_{abc}$ is linear and the same field acts on all constituents at the same point (long-wavelength approximation),
$$
\frac{\mathrm d}{\mathrm d\tau}\sum_iQ_{i,a}
+g_sf_{abc}\dot x_{\imath} G_{b,\imath}\sum_iQ_{i,c}=0.
$$
If $\sum_iQ_{i,a}=0$ initially (colour singlet), the total colour charge remains zero: the singlet is colour-neutral and does not precess as a whole. This is the colour analogue of total electric charge conservation: a neutral composite has no net colour precession.

**Internal colour precession.** The individual $Q_{i,a}$ are nonzero and precess around the internal gluon field; their precession is fast (rate $\sim g_s|\phi_{\mathrm{int}}|\sim\Lambda_{\mathrm{QCD}}$) and is part of the binding dynamics. The composite's internal state is a colour singlet at every time; the internal colour orientations rearrange as the constituents move.

**No electric precession of colour.** The photon field does not enter Wong's equation for $Q_{a}$; it acts only on the electric charge $Q_{\mathrm{em}}$. In the Lorentz–Wong equation the colour precession term uses only the gluon potential $G_{b,\imath}$, while the force term uses both $F_{\imath\jmath}$ and $G_{a,\imath\jmath}$. Hence the photon accelerates the composite electrically but never rotates its colour charge or its constituents' colour charges.

## The Two Precessions Compared

| Precession | What precesses | Driver | Formula | Exists for colour singlet? |
|---|---|---|---|---|
| Thomas | spin $\mathbf S$ | acceleration $\mathbf a$ (any force) | $\boldsymbol\omega_T=\frac{\gamma^2}{\gamma+1}\mathbf a\times\mathbf v$ | yes (centre of mass and constituents) |
| Magnetic spin | spin $\mathbf S$ | external $\mathbf B$ and $\mathbf E$ | BMT equation with $g,Q$ | yes (electric charge and moment) |
| Wong (colour) | colour charge $Q_{a}$ | gluon potential $G_{b,\imath}$ | $\frac{\mathrm dQ_{a}}{\mathrm d\tau}+g_sf_{abc}\dot x_{\imath} G_{b,\imath}Q_{c}=0$ | total $Q_{a}=0$: no; constituents: yes |
| Electric acceleration | momentum $p_{\imath}$ | photon $F_{\imath\jmath}$ | $\frac{\mathrm dp_{\imath}}{\mathrm d\tau}=eQ_{\mathrm{em}}F_{\imath\jmath}\dot x_{\jmath}$ | yes (total charge) |

**Interplay.** The composite's spin precession is Thomas plus magnetic moment; the magnetic moment itself receives contributions from the constituents' spins and orbital motion and from the strong binding (the hadron's magnetic moment is a strong-interaction matrix element, not simply the sum of Dirac moments). The colour precession is internal; it does not produce a centre-of-mass colour precession for a singlet. Both precessions ultimately come from the same relativistic trajectory and field structure, but they act on different degrees of freedom: spin (Lorentz) and colour (gauge).

## Checks

**Total colour charge.** $\sum_iQ_{i,a}=0$ for a singlet; Wong's equation preserves this because the equation is linear in $Q_{a}$ and the sum of zero solutions is zero. No centre-of-mass colour precession.

**Thomas formula.** Non-relativistic limit $\boldsymbol\omega_T\simeq\tfrac12\mathbf a\times\mathbf v$; circular motion gives the Thomas factor $1/2$ in spin–orbit coupling; $\gamma\to1$ limit vanishes as required.

**Absence of photon colour rotation.** The Wong equation contains only $G_{b,\imath}$ in the precession term; the photon field appears only in the force term via $F_{\imath\jmath}$ with $eQ_{\mathrm{em}}$. No colour precession from the photon.

**Absence checks.** No scalar, weak or neutrino force contributes to either precession; no net colour precession for a colour singlet.

## Summary

A colour-singlet composite in QCD+QED moves under its total electric charge with no net colour force and no centre-of-mass colour precession; its spin undergoes Thomas precession from the trajectory acceleration (with the relativistic formula $\omega_T=\gamma^2(\mathbf a\times\mathbf v)/(\gamma+1)$) together with the standard magnetic-moment precession. The coloured constituents inside obey Wong's colour precession around the internal gluon field, while the sum of their colour charges stays zero. The photon drives acceleration and magnetic precession but never rotates colour; the gluon drives both the internal colour precession and the strong binding. No scalar, weak or neutrino contribution appears.

## Extended Review: Derivation, Limits, and Consistency

A colour-singlet composite has a centre-of-mass trajectory governed by its total electric charge and no net colour; its spin undergoes Thomas precession from acceleration, and its constituents undergo Wong colour precession internally. The total colour charge is zero, so there is no net colour force or external colour precession on the composite.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

For a composite with constituents $i$, the total colour charge is $Q_{\mathrm{colour},a}=\sum_i Q_{i,a}=0$ in a colour singlet, and the total electric charge is $Q_{\mathrm{em}}=\sum_iQ_i$. The centre-of-mass force equation is $m\,du_{\imath}/d\tau=eQ_{\mathrm{em}}F_{\imath\jmath}u_{\jmath}$ with no colour term; the colour forces cancel between constituents and only the internal binding remains. The spin of the composite undergoes Thomas precession because the centre-of-mass trajectory accelerates in an external electromagnetic field; the Thomas angular velocity is $\boldsymbol\omega_T=(\gamma^2/(\gamma+1))\,\mathbf a\times\mathbf v/c^2$, independent of the internal colour dynamics. The constituents inside the composite obey Wong's equation with their individual colour charges and the external gluon field if present; even when the total colour charge vanishes, the individual colour charges precess and the internal colour state can be polarised by an external colour field. A magnetic dipole moment adds the ordinary Larmor precession in the external magnetic field, and the Thomas term subtracts the kinematic part so that the net spin precession in a storage ring is the $(g-2)$ anomaly term. The article therefore separates three effects: total electromagnetic motion, kinematic Thomas precession of the composite spin, and internal Wong precession of the coloured constituents. It does not introduce a net colour dipole precession of the colour-singlet composite, because the singlet has no net colour charge.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The first test of a corner result is matching to the full theory at the boundary of the expansion. At the heavy scale the corner amplitude must approach the full tree or one-loop amplitude; at the light scale the effective theory must reproduce the same low-energy scattering lengths, potentials, or thermodynamic functions after heavy fields are integrated out. A mismatch signals an omitted operator or a wrong matching coefficient. The article's equations include leading matching relations so continuity can be checked order by order.

The second test is the small-parameter hierarchy. In QCD+QED there are two couplings, $\alpha_s$ and $2\pi\alpha_u$, and several mass ratios such as $m_e/m_\mu$, $m_e/\Lambda_{\mathrm{QCD}}$, and $m_Q/\Lambda_{\mathrm{QCD}}$. A corner expansion must specify which ratio is small. In the perturbative high-energy corner $\alpha_s$ and $2\pi\alpha_u$ are both small; in the non-relativistic corner the velocity is small while $\alpha_s$ may be order one at the binding scale; in the decoupling corner $E/M$ is small and the coupling at $M$ is perturbative if $M$ is heavy enough. Confusing these hierarchies is the most common source of overstatement.

The third test is symmetry and anomaly content of the effective theory. Integrating out a heavy fermion can generate local operators such as the Euler–Heisenberg four-photon term or higher-dimension colour operators, but it cannot change the gauge group or the anomaly coefficient of retained massless fields. Anomaly matching requires the effective theory to reproduce the full anomaly of the light content; the Wess–Zumino–Witten term in the hadronic theory is the classic example. The article states where anomaly matching fixes a coefficient and where a non-perturbative matrix element remains an input.

### Worked Checks and Exercises

1. **Counting check.** A colour singlet has $\sum_iQ_{i,a}=0$, so the centre-of-mass feels only the total electric charge. The spin precesses by Thomas precession from acceleration plus any magnetic-moment term; constituents precess by Wong's equation internally. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set the total electric charge to zero: the centre-of-mass moves inertially and only internal colour precession remains. Set the colour charges of constituents to zero: the internal Wong precession disappears, leaving the electromagnetic composite with Thomas precession. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The corner combines [The Force on a Trajectory](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html), [The Quark Trajectory](the-quark-trajectory-in-qcd-plus-qed-colour-precession-and-electric-acceleration.html), and [The Non-Relativistic Corner](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html). The spin precession comparison is in the Standard Model Thomas-precession article.

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Composite Corner of the Standard Model](../articles_physics/nine-carriers-have-a-thomas-half-and-three-do-not-the-corner-that-needs-a-rest-frame.html) — the Standard Model version.
- [The Force on a Trajectory in QCD+QED](the-force-on-a-trajectory-in-qcd-plus-qed-the-wong-equation-and-the-lorentz-force-together.html) — the Lorentz–Wong equation.
- [The Quark Trajectory in QCD+QED](the-quark-trajectory-in-qcd-plus-qed-colour-precession-and-electric-acceleration.html) — colour precession and electric acceleration.
- [The Non-Relativistic Corner of QCD+QED](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html) — bound composites.
- [The Colour–Coulomb Potential at $N=3$](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html) — the strong binding potential.
