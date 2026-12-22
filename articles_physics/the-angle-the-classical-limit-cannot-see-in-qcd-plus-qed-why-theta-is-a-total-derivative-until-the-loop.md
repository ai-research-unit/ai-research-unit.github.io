# __The Angle the Classical Limit Cannot See in QCD+QED: Why $\theta$ Is a Total Derivative Until the Loop__

----> <a href="../articles_physics_simplified/the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The QCD theta term,
$$
\mathcal L_\theta=\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
=\theta_{\mathrm{QCD}}\sum_{\imath}\partial_{\imath} K_{\imath},
$$
is a total derivative. In the classical limit ($\lambda\to0$ with $g_s$ fixed, where $\lambda$ is the dimensionless loop-counting parameter) it contributes only a surface term and does not affect the equations of motion; in perturbation theory around the vacuum it produces no on-shell amplitudes because its vertex carries the epsilon tensor and the momentum transfer is constrained. It becomes physical only at the quantum level through the topology of the gauge field (instantons, the theta vacuum) and through the one-loop axial anomaly (the Adler–Bell–Jackiw triangle): a fermion chiral rotation shifts $\theta_{\mathrm{QCD}}$ and the fermion measure is not invariant, with the anomaly providing the compensating term. There is no electromagnetic theta angle (the abelian group has no instantons and $F\tilde F$ is a total derivative with trivial topology), and there is no weak CKM phase to absorb or generate CP violation.

**The one-line statement.** $\theta_{\mathrm{QCD}}$ multiplies a total derivative $\sum_{\imath}\partial_{\imath} K_{\imath}$: classically invisible, perturbatively null, but quantum-mechanically physical through instantons and the one-loop axial anomaly; there is no $\theta_{\mathrm{em}}$ and no CKM phase.

**Where this sits.** This explains [The Solutions of QCD+QED: Instantons, the Theta Vacuum and the Coulomb Field](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html), the counterterm counting of [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html), and the anomaly of [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html).

## The Total Derivative

**Chern–Simons current.** For $\mathrm{SU}(3)$,
$$
\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
=2\sum_{\imath}\partial_{\imath}\left[\sum_{\jmath,\rho,\sigma}\sum_a\varepsilon_{\imath\jmath\rho\sigma}
\left(A_{a,\jmath}\partial_\rho A_{a,\sigma}+\frac{g_s}{3}\sum_{b,c}f_{abc}A_{a,\jmath} A_{b,\rho} A_{c,\sigma}\right)\right],
$$
so
$$
K_{\imath}=\frac{g_s^2}{16\pi^2}\sum_{\jmath,\rho,\sigma}\sum_a\varepsilon_{\imath\jmath\rho\sigma}
\left(A_{a,\jmath}\partial_\rho A_{a,\sigma}+\frac{g_s}{3}\sum_{b,c}f_{abc}A_{a,\jmath} A_{b,\rho} A_{c,\sigma}\right)
$$
(some conventions absorb a factor 2), and
$$
\mathcal L_\theta=\theta_{\mathrm{QCD}}\sum_{\imath}\partial_{\imath} K_{\imath},
\qquad
\int\mathrm d^4x\,\mathcal L_\theta
=\theta_{\mathrm{QCD}}\int\mathrm d^3x\,K_{0}\Big|_{\text{boundary}}.
$$
The integral of the topological density is the topological charge
$$
Q_{\mathrm{top}}=\frac{g_s^2}{32\pi^2}\int\mathrm d^4x\,\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}\in\mathbb Z.
$$

**Classical limit.** Since $\mathcal L_\theta$ is a total derivative, its variation is a boundary term: $\delta\int\mathcal L_\theta=0$ for variations vanishing at infinity. The classical equations of motion are therefore independent of $\theta_{\mathrm{QCD}}$:
$$
\sum_{\jmath} D_{\jmath} G_{a,\jmath\imath}=g_sJ_{a,\imath},\qquad
\sum_{\jmath}\partial_{\jmath} F_{\jmath\imath}=eJ_{\mathrm{em},\imath},\qquad
(i\not\!D-m)q=0.
$$
In the classical limit of [The Classical Limit of QCD+QED](the-classical-limit-of-qcd-plus-qed-two-couplings-two-loop-weights-and-one-budget.html), $\theta_{\mathrm{QCD}}$ is completely invisible. This is the "angle the classical limit cannot see": it multiplies a total derivative and affects no classical trajectory, energy, field or current.

**Perturbative null.** In perturbation theory around trivial topology, $G\tilde G$ is a total derivative and its Fourier transform carries a factor of the momentum transfer contracted with the epsilon tensor; the theta vertex vanishes on shell (for on-shell external legs the amplitude is proportional to the sum of external momenta, which vanishes by momentum conservation) and does not contribute to any perturbative $S$-matrix element at any loop order (up to the anomaly-induced effects discussed below). It is not a parameter of the perturbative Feynman rules in the topologically trivial sector.

## The Quantum Resolution

**Instantons and the theta vacuum.** The Euclidean Yang–Mills equations have finite-action solutions with integer topological charge $Q_{\mathrm{top}}$ (instantons) and action
$$
S_I=\frac{8\pi^2}{g_s^2}.
$$
The theta term contributes a phase $e^{i\theta_{\mathrm{QCD}}Q_{\mathrm{top}}}$ to each topological sector:
$$
v_\theta=\sum_{Q\in\mathbb Z}e^{i\theta Q}v_Q.
$$
The partition function becomes
$$
Z(\theta)=\sum_{Q}\int\mathcal D\Phi_Q\,e^{-S[\Phi]}\,e^{i\theta Q},
$$
so $\theta_{\mathrm{QCD}}$ weights the sectors and becomes a physical parameter of the quantum vacuum. Instantons are non-perturbative ($e^{-8\pi^2/g_s^2}$), which is why they are invisible to the classical limit and to perturbation theory in the trivial sector. The theta dependence of the vacuum energy is of order $e^{-8\pi^2/g_s^2}$ in the semiclassical regime, and non-perturbative in general; the topological susceptibility $\chi_t=\langle Q_{\mathrm{top}}^2\rangle/V$ is nonzero.

**The axial anomaly.** At one loop the axial current of a massless quark is not conserved:
$$
\sum_{\imath}\partial_{\imath} J_{5,\imath}
=\frac{g_s^2N_f}{16\pi^2}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}
+\alpha_u/2\sum_fN_cQ_f^2\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}
+2im_q\bar q\mathsf{V}_{\mathrm{vol}}q+\cdots,
$$
the Adler–Bell–Jackiw anomaly, arising from the triangle diagram with two gauge fields and an axial current (one-loop). The colour term and the electromagnetic term both appear; the colour coefficient is proportional to $N_f$ (the number of massless quarks in the anomaly) and the electromagnetic coefficient to $\sum_fN_cQ_f^2$ (which in QCD+QED is $5$ for quarks; leptons contribute to the electromagnetic anomaly if their axial current is considered, with $\sum_\alpha Q_\alpha^{2}=3$; the total electromagnetic anomaly coefficient involves all charged species, while the colour anomaly involves only quarks).

**Chiral rotation and the theta shift.** A chiral rotation of a quark field, $q\to e^{i2\pi\alpha_u\mathsf{V}_{\mathrm{vol}}}q$, shifts the theta term at the quantum level through the anomaly: the axial rotation of the massless quark field changes the fermion measure by
$$
\mathcal Dq\,\mathcal D\bar q\to
\mathcal Dq\,\mathcal D\bar q\,
\exp\!\left[i2\pi\alpha_u\frac{g_s^2}{16\pi^2}\int\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}+\cdots\right],
$$
which shifts $\theta_{\mathrm{QCD}}$ by a multiple of $2\pi\alpha_u$. Equivalently, the physical invariant is
$$
\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q,
$$
where $M_q$ is the quark mass matrix; a rotation of the quark fields can move the phase between the mass matrix and $\theta$, but the combination $\bar\theta$ is invariant. With real positive quark masses, $\bar\theta=\theta_{\mathrm{QCD}}$. In the Standard Model the weak CKM phase would also contribute to CP violation and could in principle absorb a field rephasing; in QCD+QED there is no weak sector and no CKM matrix, so $\bar\theta$ is the only CP-odd parameter of the strong sector. Setting $\theta_{\mathrm{QCD}}=0$ with real masses gives the CP-conserving theta-zero case of [The Quenched and Theta-Zero Cases](the-quenched-and-theta-zero-cases-one-fermion-loop-removed-and-cp-conserving-qcd-plus-qed.html).

**What the loop sees.** The anomaly is a one-loop effect: the triangle diagram with an axial current insertion and two gauge bosons is finite and gives the coefficient $1/(16\pi^2)$ times the field strengths squared. It makes the divergence of the axial current proportional to $G\tilde G$ and $F\tilde F$, which are total derivatives; so the anomalous divergence is itself a total divergence whose integral counts topological charge (for the colour term) or is trivial (for the abelian term on $\mathbb R^4$). The anomaly is thus the quantum statement that the classical axial symmetry is broken by the measure, and it is the reason the theta angle can be shifted by chiral rotations and is physical. The $\pi_{0}\to\gamma\gamma$ decay and the $\eta'$ mass are consequences of the anomaly in the strong sector; the anomaly matching is the reason the Wess–Zumino–Witten term appears in chiral perturbation theory.

## Why There Is No Electromagnetic Theta

**Abelian topology.** The electromagnetic term $e^2\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}/(32\pi^2)$ is also a total derivative,
$$
\sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}=2\sum_{\imath}\partial_{\imath}\left(\sum_{\jmath,\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}A_{\jmath}\partial_\rho A_\sigma\right),
$$
with $\int F\tilde F$ a surface term. For $\mathrm{U}(1)$ on $\mathbb R^4$, $\pi_3(\mathrm{U}(1))=0$: there are no finite-action instantons and no integer topological sectors; the integral of $F\tilde F$ over a compact Euclidean space vanishes (or is a boundary term), so there is no theta vacuum and no physical electromagnetic theta angle. The electromagnetic anomaly still exists in the divergence of the axial current (the $F\tilde F$ term in the anomaly equation), but with no instanton sectors it does not define an independent theta parameter; it is part of the anomaly matching of the axial current. Thus QCD+QED has exactly one theta parameter, $\theta_{\mathrm{QCD}}$, associated with the $\mathrm{SU}(3)_c$ topology; the QED case of [The Quantum Electrodynamics Case](the-quantum-electrodynamics-case-the-photon-quarks-and-charged-leptons-without-gluons.html) has none.

## Checks

**Total derivative identity.** $\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}=\sum_{\imath}\partial_{\imath}(\cdots)$ identically in the gauge field; the integral is $Q_{\mathrm{top}}$ with the $g_s^2/(32\pi^2)$ normalisation; integer for finite-action configurations with $G_{\imath\jmath}\to0$ at infinity; instanton action $8\pi^2/g_s^2$.

**Classical invisibility.** $\delta S_\theta=0$ for variations vanishing at infinity; the classical equations are independent of $\theta_{\mathrm{QCD}}$; the classical solutions of the category do not depend on $\theta$.

**Perturbative nullity.** The theta vertex is a total derivative; on-shell amplitudes in the trivial sector vanish; the first physical effects are non-perturbative instantons ($e^{-8\pi^2/g_s^2}$) and the one-loop anomaly.

**Anomaly coefficients.** Colour: $g_s^2N_f/(16\pi^2)$ multiplying $G\tilde G$; the triangle coefficient is one per quark flavour and is independent of the quark mass, with the mass term appearing separately in the divergence equation. Electromagnetic: $e^2\sum_fN_cQ_f^2/(16\pi^2)\,F\tilde F$ (quark sum $5$ with six flavours; leptons add if their axial current is included).

**Theta invariance.** $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$; with real positive masses $\bar\theta=\theta_{\mathrm{QCD}}$; no weak CKM phase to contribute; CP violation is controlled by $\bar\theta$ (if nonzero, induces a CP-odd electric dipole moment; no axion is present to relax it).

**Absence checks.** No electromagnetic theta; no weak CP phase; no CKM; no axion; no scalar. The theta angle is the only CP-odd parameter in the category (one of the 12 parameters).

## Summary

The QCD theta term $\theta_{\mathrm{QCD}}g_s^2\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}/(32\pi^2)$ is a total derivative $\theta_{\mathrm{QCD}}\sum_{\imath}\partial_{\imath} K_{\imath}$ and integrates to $\theta_{\mathrm{QCD}}Q_{\mathrm{top}}$: the classical equations and perturbative amplitudes in the trivial sector are independent of it. At the quantum level it becomes physical through instantons (action $8\pi^2/g_s^2$, theta vacuum $v_\theta=\sum_Qe^{i\theta Q}v_Q$) and through the one-loop axial anomaly, which shifts $\theta_{\mathrm{QCD}}$ under chiral rotations and makes $\bar\theta=\theta_{\mathrm{QCD}}+\arg\det M_q$ the invariant CP-odd parameter. There is no electromagnetic theta angle because $\mathrm{U}(1)$ has no instantons and $F\tilde F$ has trivial topology; there is no weak CKM phase to share CP violation, so $\bar\theta$ is the only strong CP-odd parameter. The anomaly also drives $\pi_{0}\to\gamma\gamma$ and the $\eta'$ mass, and its matching requires the Wess–Zumino–Witten term.

## Extended Review: Derivation, Limits, and Consistency

The theta term is a total derivative and is classically invisible, perturbatively null around the trivial vacuum, but physical through instantons and the one-loop axial anomaly. A chiral rotation shifts theta while the anomaly supplies the compensating measure term. There is no electromagnetic theta angle and no CKM phase in the category.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

The theta term is $\mathcal L_\theta=\theta_{\mathrm{QCD}}g_s^2\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}/(32\pi^2)=\theta_{\mathrm{QCD}}\sum_{\imath}\partial_{\imath} K_{\imath}$, with $K_{\imath}$ the Chern–Simons current. In the classical equations of motion it contributes only a surface term, so it does not change local solutions; in perturbation theory around the trivial vacuum, the vertex carries the epsilon tensor and on-shell amplitudes vanish because the total derivative cannot transfer momentum. At the quantum level the topological charge $Q=\int g_s^2\sum_{a,\imath,\jmath}G_{a,\imath\jmath}\tilde G_{a,\imath\jmath}/(32\pi^2)$ is an integer on compactified Euclidean space, instantons carry charge and weight $e^{i\theta Q}$, and the theta vacuum is a coherent superposition of charge sectors. A chiral rotation of the quark fields by $2\pi\alpha_u$ shifts the theta angle by $4\pi\alpha_u$ times the number of Dirac species, while the fermion measure is not invariant; the anomaly produces a compensating term proportional to $g_s^2G\tilde G/(16\pi^2)$ and $e^2Q_f^2F\tilde F/(16\pi^2)$. The abelian $F\tilde F$ term is also a total derivative, but the electromagnetic group has no instanton number in four-dimensional flat spacetime, so there is no independent $\theta_{\mathrm{em}}$ parameter. The quark mass matrix and theta can be rotated; in the absence of weak flavour mixing there is no CKM phase, and the physical CP-odd parameter is the combination of theta and the quark-mass phases. The article explains why the classical limit cannot see theta and why the loop-level anomaly and non-perturbative topology make it physical.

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

1. **Counting check.** The theta term is proportional to $\sum_{\imath}\partial_{\imath} K_{\imath}$ and has no effect on local classical equations. Its quantum effects enter through integer instanton charge in $e^{i\theta Q}$ and through the one-loop axial anomaly. There is no $\theta_{\mathrm{em}}$ and no CKM phase. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $\theta_{\mathrm{QCD}}=0$: the CP-odd topological source is removed but the axial anomaly remains. Set $g_s=0$: the colour topological term disappears, leaving only the electromagnetic $F\tilde F$ total derivative with no theta parameter. The anomaly's electromagnetic term remains even without theta. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The article connects [The Gauge Identity and Anomaly](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html), [The Solutions of QCD+QED](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html), and [The Counterterms](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html). The theta-zero case is in [The Quenched and Theta-Zero Cases](the-quenched-and-theta-zero-cases-one-fermion-loop-removed-and-cp-conserving-qcd-plus-qed.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Angle the Classical Limit Cannot See in QCD+QED of QCD](../articles_physics/the-angle-the-classical-limit-cannot-see-why-theta-is-a-total-derivative-until-the-loop.html) — the QCD parent.
- [The Angle the Classical Limit Cannot See in the Standard Model](../articles_physics/the-theta-parameter-and-strong-cp-in-biquaternionic-form.html) — the Standard Model version (with CKM).
- [The Solutions of QCD+QED](the-solutions-of-qcd-plus-qed-instantons-the-theta-vacuum-and-the-coulomb-field.html) — instantons and the theta vacuum.
- [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html) — theta as a counterterm.
- [The Gauge Identity, the Anomaly and the Axioms of QCD+QED](the-gauge-identity-the-anomaly-and-the-axioms-of-qcd-plus-qed.html) — the axial anomaly.
