# __The One-Loop Coefficient of QCD+QED: The Two Beta Functions, the Sign of $b_0$ and the Screening of $2\pi\alpha_u$__

----> <a href="../articles_physics_simplified/the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** At one loop the two gauge couplings run independently:
$$
\beta(g_s)\equiv\mu\frac{\mathrm dg_s}{\mathrm d\mu}
=-\frac{b_0g_s^3}{16\pi^2},\qquad b_0=11-\frac23N_f=7>0
$$
with six quark flavours, and
$$
\beta(e)\equiv\mu\frac{\mathrm de}{\mathrm d\mu}
=+\frac{b_{\mathrm{em}}e^3}{16\pi^2},\qquad
b_{\mathrm{em}}=\frac43\sum_\psi N_cQ_\psi^2=\frac{32}{3}>0,
$$
where the sum runs over the nine charged Dirac species. The colour coupling is asymptotically free (antiscreening from gluon loops); the electric coupling is screened (fermion loops only).

**The one-line statement.** Gluon self-interaction gives $11$, each Dirac colour-triplet quark subtracts $\tfrac23$ (six flavours: $4$), leaving $b_0=7$; in QED each charged Dirac fermion adds $\tfrac43N_cQ_\psi^2$, giving $32/3$.

**Where this sits.** This computes the one-loop coefficients with the counterterms of [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html). The mixed one-loop corrections are in [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html), and the physical consequences in [What the Coefficient Is For in QCD+QED](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html).

## The Colour Beta Function

The one-loop gluon self-energy receives two kinds of loop:

**Gluon loop (including ghost).** The non-abelian self-interaction of the gluon gives an antiscreening contribution proportional to $C_A=\tfrac{11}{3}N_c=11$ in the coefficient of $\beta(g_s)=-b_0g_s^3/(16\pi^2)$. The Faddeev–Popov ghost loop is part of the gauge-invariant combination and is necessary for the result; without it the gauge-invariant transversality of the self-energy would fail.

**Quark loop.** Each Dirac quark flavour in the triplet contributes a screening term of $-\tfrac43T_R=-\tfrac23$ to $b_0$ because $T_R=\tfrac12$:
$$
b_0=\frac{11}{3}C_A-\frac43T_R N_f
=\frac{11}{3}\cdot3-\frac23N_f
=11-\frac23N_f.
$$
With $N_f=6$,
$$
b_0=11-4=7>0.
$$
The positive sign of $b_0$ is the statement of asymptotic freedom: $\beta(g_s)<0$, so $g_s(\mu)$ decreases as $\mu$ increases (see the solution below).

**Quark charges do not enter.** The colour coupling is blind to electric charge; each flavour contributes the same $-\tfrac23$ regardless of $Q_f$. The quark masses do not enter the one-loop coefficient either, since mass-independent $\overline{\mathrm{MS}}$ subtraction makes $b_0$ depend only on the field content and representation.

**What if a flavour is integrated out.** Below $m_f$ the flavour decouples and $N_f$ decreases by one, so $b_0$ increases by $\tfrac23$. The piecewise running with thresholds is treated in [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html). With all six active, $b_0=7$; with five active, $b_0=\tfrac{23}{3}$; with three active, $b_0=9$.

## The Electromagnetic Beta Function

The photon self-energy receives only fermion loops; there is no photon self-interaction and no photon ghost loop.

**One Dirac fermion of charge $Q$ and colour factor $N_c$.** Its vacuum-polarisation diagram gives the screening contribution $+\tfrac43N_cQ^2$ to $b_{\mathrm{em}}$ in the convention $\beta(e)=+b_{\mathrm{em}}e^3/(16\pi^2)$. For a single colour-singlet Dirac fermion of charge 1 this is $b_{\mathrm{em}}=\tfrac43$, which gives the standard $\beta(e)=e^3/(12\pi^2)$.

**Summing over the nine species.**
$$
\sum_\psi N_cQ_\psi^2
=3\left[3\cdot\frac49+3\cdot\frac19\right]+3\cdot1
=3\cdot\frac53+3
=5+3=8.
$$
Here the bracket is the sum over the six quark flavours (three up-type with $Q^2=\tfrac49$, three down-type with $Q^2=\tfrac19$), multiplied by $N_c=3$; the last term is the three charged leptons with $Q^2=1$. Therefore
$$
b_{\mathrm{em}}=\frac43\cdot8=\frac{32}{3}.
$$
The charges are those of the retained category: the up-type quarks, down-type quarks and charged leptons. There are no neutrinos to contribute; there are no $W$ bosons to contribute $-\tfrac{22}{3}$ as in the full Standard Model; there is no scalar to contribute.

**Sign and screening.** $b_{\mathrm{em}}>0$, so $\beta(e)>0$: $e(\mu)$ increases as $\mu$ increases. The photon vacuum polarisation screens a test charge at long distances and antiscreens at short distances; the running is the quantitative statement.

**Charge-by-charge sum.** $\sum_\psi N_cQ_\psi^3$ is nonzero (and equals $3(3\cdot8/27-3\cdot1/27)+3(-1)=3(8/9-1/9)-3=3\cdot7/9-3=7/3-3=-2/3$), but it does not enter the one-loop beta function; it enters three-photon fermion amplitudes. The one-loop coefficient depends on $Q^2$ only.

## The Running Solutions

**Colour coupling.** Solving $\mu dg_s/d\mu=-b_0g_s^3/(16\pi^2)$ with $\alpha_s=g_s^2/(4\pi)$ gives
$$
\alpha_s(\mu)=\frac{\alpha_s(\mu_0)}{1+\dfrac{b_0\alpha_s(\mu_0)}{2\pi}\ln\dfrac{\mu}{\mu_0}}.
$$
For $\mu>\mu_0$ the denominator grows, so $\alpha_s$ decreases; for $\mu<\mu_0$ it eventually grows and reaches a Landau pole at
$$
\Lambda_{\mathrm{QCD}}=\mu_0\exp\!\left(-\frac{2\pi}{b_0\alpha_s(\mu_0)}\right)
$$
(up to scheme-dependent constants). The scale $\Lambda_{\mathrm{QCD}}$ is generated by dimensional transmutation from $g_s$, not an independent parameter.

**Electric coupling.** Solving $\mu de/d\mu=+b_{\mathrm{em}}e^3/(16\pi^2)$ gives
$$
2\pi\alpha_u(\mu)=\frac{2\pi\alpha_u(\mu_0)}{1-\dfrac{b_{\mathrm{em}}2\pi\alpha_u(\mu_0)}{2\pi}\ln\dfrac{\mu}{\mu_0}}.
$$
For $\mu>\mu_0$ the denominator decreases, so $2\pi\alpha_u$ increases; the one-loop formula has a Landau pole at exponentially large scales. In practice the running is used between the electron threshold and the electroweak scale, with thresholds at each fermion mass.

**Numerical check at one loop.** At a scale above $m_t$ with all six flavours active, $b_0=7$; taking $\alpha_s\simeq0.118$ as a benchmark coupling, the decrease over a decade is $\Delta\alpha_s/\alpha_s\simeq -b_0\alpha_s/(2\pi)\ln10\simeq -7\cdot0.118/(6.283)\cdot2.303\simeq-0.30$, so $\alpha_s$ drops by roughly $30\%$ per decade in the six-flavour regime; with the five-flavour coefficient $b_0=23/3$ the drop is slightly smaller. For QED with $b_{\mathrm{em}}=32/3$ and $\alpha_u\simeq1/861.023$ above all charged thresholds, $\alpha_u$ increases by about $\tfrac{32}{3}\cdot\tfrac{1}{861.023}\ln10\simeq0.028$ per decade relative, i.e. about $3\%$ per decade in the one-loop leading-log approximation.

## Why the Coefficients Are Universal

The one-loop beta-function coefficients are independent of the subtraction scheme and of the gauge-fixing parameters; they depend only on the field content and representations. This is why they can be computed in Landau gauge with the simplest diagrams and quoted as the definitive one-loop result. The two-loop coefficients are scheme-dependent.

**What is not in the beta functions.** No scalar contribution; no weak-boson contribution; no neutrino contribution; no CKM entry; no theta dependence. The theta term is a total derivative and does not affect the perturbative beta functions.

## Checks

**Colour coefficient.** $\tfrac{11}{3}C_A-\tfrac43T_RN_f=11-\tfrac23\cdot6=7$. With $N_f=3$: $9$; with $N_f=5$: $23/3$; with $N_f=6$: $7$. All positive for $N_f\le16$ (above that asymptotic freedom is lost).

**Electric coefficient.** $\tfrac43\sum_\psi N_cQ_\psi^2=\tfrac43\cdot8=32/3$. Per species the contribution is $\tfrac43N_cQ^2$: an up quark gives $\tfrac43\cdot3\cdot\tfrac49=\tfrac{16}{9}$ (three up quarks $\tfrac{16}{3}$), a down quark gives $\tfrac43\cdot3\cdot\tfrac19=\tfrac49$ (three down quarks $\tfrac43$), so quarks total $\tfrac{20}{3}=5\cdot\tfrac43$; the three charged leptons give $\tfrac43\cdot3=4$; total $\tfrac{20}{3}+4=\tfrac{32}{3}$.

**Sign check.** $\beta(g_s)<0$ (asymptotic freedom), $\beta(e)>0$ (screening).

**Threshold check.** $N_f$ counts active flavours only; the coefficient changes at each quark mass. The three charged leptons are active below and above their thresholds, with $b_{\mathrm{em}}$ receiving $\tfrac43$ per charged lepton.

**Absence check.** No $W$, $Z$, Higgs, neutrino or CKM contribution to either coefficient.

## Summary

At one loop the colour beta function has coefficient $b_0=11-\tfrac23N_f=7$ with six active quarks, positive because the gluon and ghost self-interaction ($11$) dominates the quark screening ($4$), so $\alpha_s$ decreases at high energy. The electromagnetic beta function has coefficient $b_{\mathrm{em}}=\tfrac43\sum_\psi N_cQ_\psi^2=\tfrac{32}{3}$, positive because only charged fermion loops contribute, so $2\pi\alpha_u$ increases at high energy. The running solutions give $\Lambda_{\mathrm{QCD}}$ by dimensional transmutation and a growing $2\pi\alpha_u$; both one-loop coefficients are universal and depend only on the field content and representations.

## Extended Review: Derivation, Limits, and Consistency

At one loop the two gauge couplings run with opposite signs. The colour coefficient is $b_0=7$ with all six quark flavours active; the electromagnetic coefficient is $b_{\mathrm{em}}=32/3$ with all nine charged species active. The colour coupling is asymptotically free; the electric coupling is screened.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_2\pi\alpha_u$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{Tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

The gluon self-energy receives gluon-loop, ghost-loop, and quark-loop contributions. The gluon and ghost loops give the $\tfrac{11}{3}C_A=\tfrac{11}{3}\cdot3=11$ term, and each Dirac quark flavour contributes $-\tfrac{2}{3}$, so with six flavours $b_0=11-4=7$ in the convention $\beta(g_s)=-b_0g_s^3/(16\pi^2)$. The photon self-energy receives only fermion loops because the photon has no self-coupling and no photon ghost; each colour-triplet quark contributes $N_cQ_f^2=3Q_f^2$ and each charged lepton contributes $Q_(2\pi\alpha_u)^{2}$. With $\sum_f Q_f^2=5/3$ over the six quark flavours and $\sum_2\pi\alpha_u Q_(2\pi\alpha_u)^{2}=3$ over the three charged leptons, the coefficient is $b_{\mathrm{em}}=\tfrac43(3\cdot\tfrac53+3)=\tfrac43(5+3)=\tfrac{32}{3}$ in the convention $\beta(e)=+b_{\mathrm{em}}e^3/(16\pi^2)$ (with the sign convention that positive means screening). The one-loop running is $\alpha_s(\mu)=\alpha_s(\mu_0)/[1+b_0\alpha_s(\mu_0)\ln(\mu/\mu_0)/(2\pi)]$ and $2\pi\alpha_u(\mu)=2\pi\alpha_u(\mu_0)/[1-b_{\mathrm{em}}2\pi\alpha_u(\mu_0)\ln(\mu/\mu_0)/(2\pi)]$; the colour coupling decreases at short distances and the electric coupling increases. At a heavy-fermion threshold the active count changes: the colour coefficient steps up when a quark is removed above its mass, and the electromagnetic coefficient steps down when a charged species is removed. The signs and the coefficient normalisations are the content of the article.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The ultraviolet and infrared limits provide two sharp consistency tests. In the ultraviolet, the one-loop coefficients make the colour coupling decrease and the electric coupling increase; the theory is asymptotically free in the colour sector and has a Landau pole in the abelian sector at exponentially high scales within the one-loop approximation. In the infrared, quarks and gluons confine and coloured degrees of freedom are absent from the physical spectrum, while the photon remains massless and the charged leptons and hadrons appear as gauge-singlet asymptotic states. The quantum article must state that confinement is a property of the spectrum and vacuum, not a term added to the density or a modification of the propagator by hand.

A second limit is heavy-fermion decoupling. When one fermion mass is much larger than the external momentum, its loop is expanded in inverse powers of the mass and matched onto local operators. Leading dimension-four terms renormalise the gauge couplings and the gauge kinetic terms; higher-dimension operators are suppressed by $1/m^2$ and above. Matching is perturbative because the heavy fermion is weakly coupled at its own mass scale, except in the colour sector near $\Lambda_{\mathrm{QCD}}$ where confinement requires a hadronic effective theory rather than a quark-gluon loop expansion.

The third check is the anomaly. Vector gauge anomalies cancel pairwise because every retained Dirac species is vector-like: left and right transform in the same representation with the same charge. The axial anomaly does not cancel; its colour coefficient counts the quark flavours and its electromagnetic coefficient sums $N_cQ_f^2$ over quarks and $Q_(2\pi\alpha_u)^{2}$ over charged leptons. The anomaly is a one-loop triangle effect and is exact, not a scheme-dependent truncation. Its presence does not spoil renormalisability or gauge invariance because the anomalous current is the axial current, not a gauged current; the gauged vector currents remain conserved.

### Worked Checks and Exercises

1. **Counting check.** With six quark flavours and $N_c=3$, $b_0=11-6\cdot\tfrac23=7$. With six quark charges summing to $5/3$ and three unit-charged leptons, $b_{\mathrm{em}}=\tfrac43(3\cdot\tfrac53+3)=\tfrac{32}{3}$. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Remove all quarks and leptons: both coefficients vanish and the free layer has no running. Remove the colour factor: the QED coefficient with nine unit-or-fractional charges is obtained by setting $N_c=1$ in the quark sum and keeping the lepton sum. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The coefficients follow from the counterterms of [The Counterterms](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html) and the amplitudes of [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html). Their consequences are in [What the Coefficient Is For](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html) and [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The One-Loop Coefficient of QCD](../articles_physics/the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient.html) — the colour beta function in the parent.
- [The One-Loop Coefficient of Electrodynamics](../articles_physics/the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html) — the QED beta function.
- [The Counterterms of QCD+QED](the-counterterms-of-qcd-plus-qed-two-couplings-nine-masses-and-the-theta-term.html) — the counterterms used.
- [The Mixed One-Loop Contributions](the-mixed-one-loop-contributions-quark-loops-in-the-photon-self-energy-and-charged-loop-corrections-to-the-gluon.html) — the diagrams where the two sectors meet.
- [The Running of the Two Couplings](the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html) — thresholds and piecewise running.
