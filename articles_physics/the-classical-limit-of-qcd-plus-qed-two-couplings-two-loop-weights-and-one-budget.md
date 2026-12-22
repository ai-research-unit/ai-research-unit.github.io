# __The Classical Limit of QCD+QED: Two Couplings, Two Loop Weights and One Budget__

----> <a href="../articles_physics_simplified/the-classical-limit-of-qcd-plus-qed-two-couplings-two-loop-weights-and-one-budget_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The classical limit of QCD+QED is obtained by taking $\lambda\to0$ at fixed dimensionful couplings $g_s,e$ and masses: the path integral is dominated by its saddle points, the equations of motion are the Yang–Mills equation with the colour current, Maxwell's equation with the electric current, and the Dirac equation with the combined gauge field. In the loop expansion, each loop carries one factor of $\lambda$; this is the single loop budget. The two couplings furnish two loop weights, $g_s^2/(16\pi^2)$ and $\alpha_u/2$ (or $\alpha_s/(4\pi)$ and $\alpha_u/2$ in the standard convention), which multiply independently at vertices, but the number of loops is counted once: a diagram with $L$ loops carries $\lambda^L$ regardless of how many are colour loops and how many are electromagnetic. There is no separate classical limit for the two sectors.

**The one-line statement.** One $\lambda$ counts the loops; two couplings weight the vertices; the classical equations are the sum of the Yang–Mills, Maxwell and Dirac equations.

**Where this sits.** This is the formal statement behind the classical solutions of [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html) and the one-loop coefficients of [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html). It is the combined version of the classical-limit articles of the QCD and QED menus.

## The Saddle Point and the Classical Equations

Restoring $\lambda$ in the path integral,
$$
Z=\int\mathcal D\Phi\;\exp\!\left(\frac{i}{\lambda}S[\Phi]\right),
$$
where $\Phi$ collects $G_{a,\imath},A_{\imath},q_f,\ell_\alpha$ and $\lambda$ has been factored out of the action (equivalently, the couplings and masses are held fixed in the classical limit). As $\lambda\to0$ the stationary phase is exact:
$$
\frac{\delta S}{\delta\Phi}=0.
$$
The equations are:
- the Yang–Mills equation $D_{\jmath} G_{a,\jmath\imath}=g_s J_{a,\imath}$ with the colour current $J_{a,\imath}=\sum_f\bar q_f\mathbf{g}_{\imath} T_{a} q_f$;
- Maxwell's equation $\partial_{\jmath} F_{\jmath\imath}=e J_{\mathrm{em},\imath}$ with the electric current $J_{\mathrm{em},\imath}=\sum_fQ_f\bar q_f\mathbf{g}_{\imath} q_f+\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha$;
- the Dirac equations $(\mathbf D-m_f)q_f=0$ and $(\mathbf D_\partial-eQ_\alpha\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath}-m_\alpha)\ell_\alpha=0$, where $D_{\imath}=\partial_{\imath}-ig_sT_{a}G_{a,\imath}-ieQ_fA_{\imath}$ for quarks.

The two gauge fields couple to the same quarks, with $g_sT_{a}$ and $eQ_f$ respectively; the photon couples to the leptons with $eQ_\alpha$; the gluon does not couple to leptons. The classical equations are coupled through the quark current only — there is no direct photon–gluon coupling.

**Classical charges and currents.** The quark colour current sources the gluon field non-abelianly; the quark and lepton electric currents source the photon. The classical action is $S=\int\mathrm d^4x\,\mathcal L_{\mathrm{QCD+QED}}$ with the theta term omitted from the local equations: it is a total derivative at the classical level and does not affect the classical equations of motion, contributing only to boundary/topological sectors and quantum phases. This is the content of [The Angle the Classical Limit Cannot See in QCD+QED](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html).

## The Two Loop Weights

**Definition.** In the loop expansion, each interaction vertex brings a coupling, and each loop brings a factor of $\lambda$ times $1/(16\pi^2)$ in four dimensions after the standard momentum integrals. It is convenient to define the two dimensionless loop weights
$$
w_s=\frac{g_s^2}{16\pi^2},\qquad w_e=\alpha_u/2=\alpha_u/2,
\qquad
\alpha_s=\frac{g_s^2}{4\pi},\quad \alpha_u=e^2/(\epsilon_0hc_0)=1/861.023.
$$
An $L$-loop diagram with $V_s$ colour vertices, $V_e$ electromagnetic vertices and $V$ total vertices scales as
$$
\mathcal M^{(L)}\sim \left(\frac{1}{16\pi^2}\right)^L g_s^{V_s}e^{V_e}\,\lambda^L\times(\text{kinematic factor}).
$$
The two couplings track the vertices; the factor $\lambda^L$ tracks the loops. In the alternative convention the weights are $\alpha_s/(4\pi)$ and $\alpha_u/2$ per loop; the powers of $4\pi$ are bookkeeping and cancel in physical ratios.

**Two weights, one budget.** The total loop number is
$$
L=L_{\mathrm{colour}}+L_{\mathrm{em}}+L_{\mathrm{mixed}},
$$
where a loop containing both a gluon and a photon propagator is a mixed loop. It is counted once in $L$: there is a single $\lambda^L$ for the diagram. The two couplings multiply the vertices (or the renormalisation factors) independently, but there is no separate $\lambda_s$ and $\lambda_e$. Consequently:
- the classical limit kills all loops simultaneously: $L\ge1$ terms vanish as $\lambda\to0$ for both sectors at once;
- the relative importance of colour and electromagnetic loops at a given loop order is set by $w_s$ and $w_e$ (and the colour/charge factors), not by different powers of $\lambda$;
- the mixed loops carry both weights in their couplings but one power of $\lambda$.

**One-loop examples.** The gluon self-energy at one loop carries $w_s$ times the colour coefficient $b_0=7$ (including quarks); the photon self-energy carries $w_e$ times $b_{\mathrm{em}}=32/3$; the mixed corrections of [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html) carry products of $w_s$ and $w_e$ at higher loop order with one fewer power of $\lambda$ per mixed vertex insertion.

## The Loop Expansion in Powers of $\lambda$

Write the effective action as
$$
\Gamma[\Phi_{\mathrm{cl}}]=S[\Phi_{\mathrm{cl}}]+\lambda\,\Gamma_1[\Phi_{\mathrm{cl}}]+\lambda^2\Gamma_2[\Phi_{\mathrm{cl}}]+\cdots.
$$
$\Gamma_0=S$ is the classical action; $\Gamma_1$ is the one-loop determinant (the sum of the log-det terms from the fluctuation operators of all fields: gluon, photon, quark, lepton, ghosts); each $\Gamma_L$ is a sum of $L$-loop vacuum diagrams. The background-field method makes the gauge invariance of each order manifest, with the background fields including both $G_{a,\imath}$ and $A_{\imath}$. The loop expansion is thus a single expansion in powers of $\lambda$; the two couplings enter the fluctuation operators through the background-field covariant derivatives and the vertices.

**Weights in the effective potential.** For a constant background field strength, the one-loop effective Lagrangian has the form
$$
\mathcal L_1=\frac{\lambda}{64\pi^2}\left[
\sum_{\mathrm{bos}}\text{(coefficients)}\left(g_s^2(G_{a,\imath\jmath})^2+e^2F_{\imath\jmath}^2\right)\ln\frac{\cdot}{\mu^2}
-\sum_{\mathrm{ferm}}\cdots\right],
$$
with the colour and electromagnetic field strengths entering through the covariant derivatives; the two loop weights are the coefficients $g_s^2/(16\pi^2)$ and $\alpha_u/2$ multiplying the respective field invariants and the running logs. The Euler–Heisenberg term is the order-$\lambda$ four-photon term in this expansion, with coefficient $e^4/(16\pi^2 m_e^4)$ times kinematics.

**Classical limit as a formal limit.** Because the loop weights contain $\lambda$, setting $\lambda\to0$ with $g_s,e$ fixed keeps only $\Gamma_0=S$: the classical Yang–Mills–Maxwell–Dirac system. The one-loop beta functions are quantum ($\lambda$) corrections; the theta term is a total derivative at $\Gamma_0$ and acquires quantum significance through instantons and the anomaly at loop level. If instead one sends the couplings to zero while keeping $\lambda$, one approaches the free layer of [The Free Layer](the-free-layer-of-qcd-plus-qed-one-photon-eight-gluons-and-nine-charged-fermions.html) (for the gauge interactions; the free limit is not the classical limit unless both $\lambda$ and couplings are handled).

## One Budget Table

| Expansion parameter | Colour sector | Electromagnetic sector | Mixed |
|---|---|---|---|
| Coupling weight per vertex | $g_s$ | $eQ_\psi$ | $g_seQ_\psi$ |
| Loop weight (conventional) | $w_s=g_s^2/(16\pi^2)$ | $w_e=\alpha_u/2$ | product $w_sw_e$ at higher loops |
| Loop count | $L_{\mathrm{colour}}$ | $L_{\mathrm{em}}$ | $L_{\mathrm{mixed}}$ (counted once in $L$) |
| $\lambda$ factor | $\lambda^L$ shared | $\lambda^L$ shared | $\lambda^L$ shared |
| One-loop coefficient | $b_0=7$ | $b_{\mathrm{em}}=32/3$ | mixed at two loops |
| Classical limit ($\lambda\to0$) | tree Yang–Mills | tree Maxwell | tree coupled |

**No additional budget.** There is no separate loop-counting parameter for $\theta$ (it multiplies $G\tilde G$ with $g_s^2$, and its classical effect is a total derivative); no scalar, weak or neutrino loop weights; no gravitational coupling. The total budget is the single loop number $L$.

## Checks

**Classical equations.** $\delta S/\delta G_{a,\imath}$ gives $D_{\jmath} G_{a,\jmath\imath}=g_sJ_{a,\imath}$; $\delta S/\delta A_{\imath}$ gives $\partial_{\jmath} F_{\jmath\imath}=eJ_{\mathrm{em},\imath}$; $\delta S/\delta\bar q_f$ gives the Dirac equation with both $g_sT_{a}G_{a}$ and $eQ_fA$; $\delta S/\delta\bar\ell_\alpha$ gives the Dirac equation with $eQ_\alpha A$ only. The theta term's variation is a total derivative (topological), vanishing for perturbative variations.

**Loop weights.** $q\bar q\to\gamma$ tree is $e$ (no loop, $\lambda^0$); the one-loop photon vacuum polarisation is $e^2\lambda$ with coefficient $b_{\mathrm{em}}=32/3$; the one-loop gluon vacuum polarisation is $g_s^2\lambda$ with coefficient $b_0=7$; a two-loop mixed diagram is order $g_s^2e^2\lambda^2$ with $L=2$. Correct.

**Single $\lambda$ budget.** In the effective action expansion $\Gamma=S+\lambda\Gamma_1+\lambda^2\Gamma_2+\cdots$, every $L$-loop contribution sits at $\lambda^L$; the colour and electromagnetic fields both appear in the fluctuation operator at the same order.

**Absence checks.** No scalar, weak, neutrino or gravitational loop weight; no separate theta loop count; no sector-specific classical limit.

## Summary

The classical limit of QCD+QED is the tree-level saddle-point system: Yang–Mills with the colour current, Maxwell with the electric current and the Dirac equations with the combined gauge fields. The loop expansion is a single expansion in powers of $\lambda$: one loop budget $L=L_{\mathrm{colour}}+L_{\mathrm{em}}+L_{\mathrm{mixed}}$, with $\lambda^L$ per diagram. The two couplings give two loop weights $w_s=g_s^2/(16\pi^2)$ and $w_e=\alpha_u/2$ multiplying the vertices and the one-loop coefficients $b_0=7$ and $b_{\mathrm{em}}=32/3$. There is no separate loop budget per sector and no scalar, weak or neutrino contribution; the theta term is a total derivative classically and quantum-mechanically active at loop/topological level.

## Extended Review: Derivation, Limits, and Consistency

The classical limit takes $\lambda\to0$ at fixed couplings and masses: the path integral is dominated by saddle points and the equations of motion are the Yang–Mills, Maxwell, and Dirac equations. In the loop expansion one $\lambda$ counts the loops, while the two couplings weight vertices; there is one loop budget, not two.

The classical analysis begins by varying the density with respect to the independent connection fields and the fermion fields. Varying with respect to the gluon potential produces the Yang–Mills equation with a colour current; varying with respect to the photon potential produces Maxwell's equation with an electric current. The colour current is $g_s\bar q\mathbf{g}_{\imath} T_{a} q$, while the electric current contains both quark and lepton contributions, $e\sum_f Q_f\bar q_f\mathbf{g}_{\imath} q_f+e\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha$. The fermion equation is the covariant Dirac equation with both connections. Because the colour group is non-abelian, the gluon equation is nonlinear; because the abelian group is not, Maxwell's equation is linear in the photon field apart from its sources.

The Bianchi identity $D_{\imath}\tilde G_{a,\imath\jmath}=0$ is an identity of the curvature, not an equation of motion. The electric Bianchi identity $\partial_{\imath}\tilde F_{\imath\jmath}=0$ similarly follows from the definition of $F_{\imath\jmath}$. Taking the divergence of the Yang–Mills equation mixes the colour current with the commutator of the potential and the field strength, so its conservation law is covariant rather than ordinary; taking the divergence of Maxwell's equation gives ordinary conservation of the total electric current because the photon has no self-coupling. The two conservation equations are independent and reflect the two gauge factors.

Boundary terms and the theta angle require separate treatment. At the classical level $G\tilde G$ is a total derivative, so it changes the action only by a boundary term and does not alter the local field equations for variations that vanish at infinity. It nevertheless contributes to the value of the action on topological sectors and therefore to the phase of a quantum configuration. The classical article must state both facts: theta is invisible in the local equations of motion, and theta is not a redundant parameter of the quantum theory. For the abelian field $F\tilde F$ is also a total derivative, but there is no instanton sector and no physical angle in the QED limit.

Plane-wave and Coulomb solutions illustrate the different characters of the two sectors. In the free limit the photon has two transverse polarisations, while the gluon has two transverse polarisations for each of eight colour directions. Around a weakly coupled Coulomb source the photon field is the standard $1/r$ potential; the colour field is not an abelian copy because the gluon self-coupling rearranges the nonlinear solution. At short distances asymptotic freedom makes the colour potential Coulomb-like with colour factor $C_F=4/3$ or $C_A=3$; at long distances the perturbative solution ceases to describe confinement. The article keeps these regimes distinct and does not import a linear confining term into the fundamental equations.

The classical equations are best read in pairs: the colour equation is nonlinear and covariant, while the electromagnetic equation is linear and supplies a long-range field. The quark and lepton equations are the same Dirac equation with different connections, so the coupling of matter to the two gauge fields is fixed by the same minimal-coupling prescription. The stress tensor obtained by varying the action with respect to the metric is the sum of the gauge-field stress tensors and the fermion stress tensors; each piece is separately conserved only when its own current is conserved, while the total is conserved identically. Boundary terms in the action change the canonical charges but not the local equations, which is why the theta term can be a total derivative and still label a distinct quantum vacuum.

A subtlety in the classical analysis is the difference between the colour current and the electric current. The colour current carries an adjoint index and is covariantly conserved; its conservation law contains a term with the gluon potential because the colour group is non-abelian. The electric current is a colour singlet and is ordinarily conserved because the photon has no self-interaction. When quarks are present, the same quark field contributes to both currents, so the two conservation laws are not independent at the level of the fermion equations: they are two faces of the same covariant Dirac equation. This coupling is the classical origin of mixed loop contributions such as quark loops with both gluon and photon external legs.

Restoring $\lambda$ in the path integral gives $Z=\int\mathcal D\Phi\,e^{iS[\Phi]/\lambda}$, so as $\lambda\to0$ the stationary phase is governed by $\delta S=0$, which yields the classical field equations. A diagram with $L$ independent loops carries $\lambda^L$ regardless of whether the loop is a colour loop or an electromagnetic loop; the couplings enter through vertex factors $g_s$ and $e$, and the loop weights are $g_s^2/(16\pi^2)$ and $\alpha_u/2$ or their $\alpha_s/(4\pi)$, $\alpha_u/2$ equivalents. There is no separate expansion parameter for colour and electromagnetism: expanding simultaneously in both couplings counts each diagram once with its $\!\lambda$ power and its order in each coupling. A quark loop with one gluon and one photon insertion is a single loop with weight proportional to $g_se$; it is not the product of two separate loop expansions in a way that would double-count. The classical equations are the combined equations derived from the full density, with the colour current containing quarks and the electric current containing both quarks and charged leptons; the theta term is a total derivative and does not enter the local classical equations. The classical limit is therefore the common saddle-point limit of both sectors, not the separate classical limits superposed.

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

1. **Counting check.** The saddle-point condition $\delta S=0$ gives the combined field equations. A diagram with $L$ loops carries $\lambda^L$ and vertex factors from $g_s$ and $e$; the loop expansion is organised by $L$, not by two independent loop counts. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: the colour vertices drop out and the classical limit is Maxwell plus Dirac. Set $e=0$: the photon vertices drop out and the classical limit is Yang–Mills plus Dirac. The loop-counting rule remains one $\lambda$ per loop in both limits. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The classical equations are used in [The Field Equation](the-field-equation-of-qcd-plus-qed-yang-mills-with-a-colour-current-and-maxwell-with-an-electric-current.html) and the loop weights in [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html). The promotion is in [The Promotion](the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Classical Limit of QCD](../articles_physics/the-classical-limit-that-is-not-free-gluon-self-coupling-at-tree-order.html) — the colour-sector parent.
- [The Classical Limit of Electrodynamics](../articles_physics/the-deleted-f-four-tower-euler-heisenberg-as-the-only-piece-the-classical-limit-removes.html) — the QED parent.
- [The Classical Solutions of QCD+QED](the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html) — the solutions of the classical equations.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the one-loop weights.
- [The Angle the Classical Limit Cannot See in QCD+QED](the-angle-the-classical-limit-cannot-see-in-qcd-plus-qed-why-theta-is-a-total-derivative-until-the-loop.html) — the theta term and the loop budget.
