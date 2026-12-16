# __The Large-$N$ Corner of QCD+QED: Colour at $N=3$ and the Abelian Limit__

----> <a href="../articles_physics_simplified/the-large-n-corner-of-qcd-plus-qed-colour-at-n-3-and-the-abelian-limit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Generalising the colour group from $\mathrm{SU}(3)_c$ to $\mathrm{SU}(N)_c$ with $N$ colours displays the structure of QCD+QED as a function of $N$: the colour beta coefficient is $b_0=\tfrac{11}{3}N-\tfrac23N_f$, the electromagnetic beta coefficient is $b_{\mathrm{em}}=\tfrac43\left[N\sum_fQ_f^2+\sum_\alpha Q_\alpha^2\right]$, and the large-$N$ limit (with $g_s^2N$ fixed and $e$ fixed) is the planar 't Hooft limit in which quark loops are $1/N$ suppressed while the photon remains weakly coupled. At $N=3$ these reproduce $b_0=7$ (with $N_f=6$) and $b_{\mathrm{em}}=\tfrac{32}{3}$. The Abelian limit $N=1$ (formally $\mathrm{SU}(1)$ is trivial) removes the non-abelian gluon self-interaction and reduces the colour sector to an ungauged multiplicity; the gauge group becomes $\mathrm{U}(1)_{\mathrm{em}}$ alone, the QED case.

**The one-line statement.** Generalise colour to $\mathrm{SU}(N)$: $b_0=\tfrac{11}{3}N-\tfrac23N_f$, $b_{\mathrm{em}}=\tfrac43(N\sum_fQ_f^2+3)$; at $N=3$ these are $7$ and $32/3$; the large-$N$ limit is planar with suppressed quark loops; the $N=1$ Abelian limit removes the gluon self-interaction.

**Where this sits.** This is the large-$N$ version of [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html), and it connects to [The Quantum Electrodynamics Case](the-quantum-electrodynamics-case-the-photon-quarks-and-charged-leptons-without-gluons.html). It is the QCD+QED member of the large-$N$ family of the Standard Model and QCD menus.

## The $\mathrm{SU}(N)$ Generalisation

**Gauge group.** Replace $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ by $\mathrm{SU}(N)_c\times\mathrm{U}(1)_{\mathrm{em}}$. The gluon field $G_{a,\imath}$ now has $N^2-1$ components in the adjoint; the quarks are in the fundamental $N$; the leptons are colour singlets. The gauge coupling $g_s$ and the electric coupling $e$ are independent. The field strengths and vertices have the same form with structure constants $f_{abc}$ of $\mathrm{SU}(N)$ and generators $T_{a}$ normalised to $\operatorname{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$.

**Colour factors.** The Casimirs are
$$
C_F=\frac{N^2-1}{2N},\qquad C_A=N,\qquad T_F=\frac12.
$$
At $N=3$: $C_F=\tfrac43$, $C_A=3$, $T_F=\tfrac12$. The colour–Coulomb singlet coefficient generalises to $C_F\alpha_s$, and the octet coefficient to $\tfrac{1}{2N}\alpha_s$.

**Beta functions.** With $N_f=6$ quark flavours (each in the fundamental) and three charged leptons (colour singlets), the standard one-loop coefficient in the convention $\beta(g_s)=-b_0g_s^3/(16\pi^2)$ is
$$
b_0(N)=\frac{11}{3}N-\frac23N_f,
$$
where $N_f$ counts Dirac quark flavours (each contributes $\tfrac23$). At $N=3,N_f=6$: $b_0=11-4=7$. The electromagnetic coefficient receives the colour multiplicity $N$ for each quark species:
$$
b_{\mathrm{em}}(N)=\frac43\left[N\sum_{f=1}^{6}Q_f^2+\sum_{\alpha=1}^{3}Q_\alpha^2\right]
=\frac43\left[\frac53N+3\right].
$$
At $N=3$: $\tfrac43(5+3)=\tfrac{32}{3}$. At $N=1$: $\tfrac43(\tfrac53+3)=\tfrac43\cdot\tfrac{14}{3}=\tfrac{56}{9}$ (the colour-singlet QED case); at $N=3$ it is $\tfrac{32}{3}$.

**Parameter count.** The parameters are $g_s$, $e$, the six quark masses, the three lepton masses and $\theta_{\mathrm{QCD}}$: twelve for every $N$ (the constants $N$ and the charges are discrete data). Asymptotic freedom requires $b_0(N)>0$, i.e. $N>2N_f/11=\tfrac{12}{11}\simeq1.09$, so $N\ge2$ for $N_f=6$; $N=1$ is not asymptotically free in the non-abelian sense (and $\mathrm{SU}(1)$ has no gluons).

**Theta.** The theta term $g_s^2G\tilde G/(32\pi^2)$ exists for every $N\ge2$; its physics (instantons, theta vacuum) scales with $N$. At $N=1$ it disappears with the gluon field.

## The Large-$N$ Limit

**'t Hooft limit.** Send $N\to\infty$ with the 't Hooft coupling
$$
\lambda=g_s^2N
$$
fixed (and $e$, the masses, $N_f$ fixed). Then $g_s\sim1/\sqrt N\to0$, while $g_s^2N=\lambda$ stays finite. The beta function in terms of $\lambda$:
$$
\mu\frac{\mathrm d\lambda}{\mathrm d\mu}
=-\frac{\lambda^2}{8\pi^2}\left[\frac{11}{3}-\frac{2N_f}{3N}\right]+\cdots.
$$
The leading large-$N$ term is $-\tfrac{11}{3}\lambda^2/(8\pi^2)$; the planar limit is controlled by $\lambda$ and the $1/N$ expansion is an expansion in $1/N$ at fixed $\lambda$.

**Planar diagrams.** Gluon lines can be drawn as double lines (colour lines); at large $N$ the dominant diagrams are planar (no crossed colour lines) and have the topology of a sphere; non-planar diagrams are suppressed by $1/N^2$. Quark loops are suppressed by $1/N$ relative to gluon lines (each closed colour loop gives a factor $N$ but the vertex/planar count gives $1/N$ overall); hence the quenched approximation becomes exact at leading order in $1/N$: sea quark loops are $1/N$ suppressed. The meson sector is described by a planar effective action; meson masses and couplings are $O(1)$ in $N$, meson widths are $O(1/N)$, and baryons have masses of order $N$ (they are solitons of the large-$N$ effective theory).

**Photon in the large-$N$ limit.** The photon coupling $e$ is fixed, not scaled with $N$; the electromagnetic coupling is not a large-$N$ coupling. The photon couples to quarks with charge $Q_f$ and to leptons with $Q_\alpha$; each closed quark loop in the photon self-energy carries $N$ (colour multiplicity) and is $O(N)$ in the large-$N$ counting, so the one-loop photon beta function $b_{\mathrm{em}}\sim\tfrac43(\tfrac53N+3)$ grows with $N$. However, in the large-$N$ limit with $\lambda$ fixed and $e$ fixed, the photon remains weakly coupled at low energy ($\alpha\ll1$); the large-$N$ resummation of the colour sector does not change the QED coupling's smallness, and the leading photon interaction is still one-photon exchange. The photon's colour-singlet nature means it does not participate in the planar colour counting; it is a flavour/gauge singlet probe. Mixed diagrams with one photon and many gluons are organised by $1/N$ and $\alpha$.

**Mesons and glueballs.** At large $N$ the colour-singlet spectrum consists of mesons (quark–antiquark) and glueballs (gluon bound states); the meson sector is stable (narrow widths $O(1/N)$), glueballs are also stable at leading order, and the chiral condensate scales as $N$ (the 't Hooft anomaly matching works with $N$ colours). The QED corrections to meson masses are $O(\alpha)$ and calculable; at $N=3$ the $1/N$ corrections are substantial (the real world).

## The Abelian Limit $N=1$

**What happens.** Formally set $N=1$: $\mathrm{SU}(1)$ is the trivial group, $N^2-1=0$ gluons, $C_A=0$, $C_F=0$, $f_{abc}=0$. The non-abelian gluon field and all its self-interactions disappear; the quarks are colour singlets (the fundamental of $\mathrm{SU}(1)$ is one-dimensional); the gauge group is $\mathrm{U}(1)_{\mathrm{em}}$ alone. This is the QED case of [The Quantum Electrodynamics Case](the-quantum-electrodynamics-case-the-photon-quarks-and-charged-leptons-without-gluons.html) with one photon and nine charged species, no gluon, no theta term, and
$$
b_{\mathrm{em}}(1)=\frac43\left(\frac53+3\right)=\frac{56}{9},\qquad b_0\text{ absent}.
$$
The colour–Coulomb potential vanishes (no colour force), confinement is absent, and the quarks are free fractional-charge particles in the abelian theory.

**The Abelian limit of the gluon sector.** Taking $N\to1$ is formal: the non-abelian couplings $g_sf_{abc}$ vanish, so the gluon self-interaction and the quark–gluon vertex disappear together; the gluon fields decouple. The colour multiplicity $N$ in the photon loops goes to $1$, which is why $b_{\mathrm{em}}$ changes from $\tfrac{32}{3}$ to $\tfrac{56}{9}$. There is no continuous path from $N=3$ to $N=1$ within integer $N$; the comparison is a formal extrapolation of the $N$-dependent formulas, useful for bookkeeping the colour factors.

## The $N$ Table

| Quantity | $N=3$ | Large $N$ | $N=1$ (Abelian limit) |
|---|---|---|---|
| Gauge group | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ | $\mathrm{SU}(N)_c\times\mathrm{U}(1)_{\mathrm{em}}$ | $\mathrm{U}(1)_{\mathrm{em}}$ |
| Gluons | 8 | $N^2-1$ | 0 |
| $C_F$ | $4/3$ | $(N^2-1)/(2N)$ | 0 |
| $C_A$ | 3 | $N$ | 0 |
| $b_0$ | $7$ | $\tfrac{11}{3}N-\tfrac23N_f$ | absent |
| $b_{\mathrm{em}}$ | $32/3$ | $\tfrac43(\tfrac53N+3)$ | $56/9$ |
| Quark loops | present | $1/N$ suppressed | present (nine species, colour singlets) |
| Photon | weakly coupled | fixed $e$, weakly coupled | weakly coupled |
| Confinement | yes | yes ($N\ge2$) | no |
| Theta | yes | yes | absent |
| Parameters | 12 | 12 | 10 ($e$, 9 masses) |

**Checks.** $b_0(3)=11-4=7$; $b_{\mathrm{em}}(3)=\tfrac43(5+3)=\tfrac{32}{3}$; $b_{\mathrm{em}}(1)=\tfrac43(\tfrac53+3)=\tfrac{56}{9}$; $b_0(N)>0$ for $N\ge2$ with $N_f=6$; the large-$N$ limit has fixed $\lambda=g_s^2N$, planar diagrams, quark loops $1/N$ suppressed, photon fixed $e$.

## Checks

**Casimirs.** $C_F=\tfrac{N^2-1}{2N}$, $C_A=N$; at $N=3$, $\tfrac43$ and $3$. Colour–Coulomb singlet $C_F\alpha_s/r=\tfrac43\alpha_s/r$; octet $\tfrac{1}{2N}\alpha_s/r=\tfrac16\alpha_s/r$.

**Beta functions.** $b_0=\tfrac{11}{3}N-\tfrac23N_f$; $b_{\mathrm{em}}=\tfrac43(N\sum_fQ_f^2+\sum_\alpha Q_\alpha^2)=\tfrac43(\tfrac53N+3)$. At $N=3$, $7$ and $\tfrac{32}{3}$; at $N=1$, $b_0$ absent and $b_{\mathrm{em}}=\tfrac{56}{9}$.

**Large-$N$ counting.** $\lambda=g_s^2N$ fixed; planar leading, non-planar $1/N^2$; closed quark loops $1/N$; meson widths $1/N$; baryon masses $O(N)$; photon fixed $e$ and weakly coupled.

**Abelian limit.** No gluon self-interaction, no colour, no theta; gauge group $\mathrm{U}(1)_{\mathrm{em}}$; parameter count 10.

**Absence checks.** No scalar, weak or neutrino content at any $N$; no CKM.

## Summary

Generalising colour to $\mathrm{SU}(N)$ gives $b_0=\tfrac{11}{3}N-\tfrac23N_f$ and $b_{\mathrm{em}}=\tfrac43(\tfrac53N+3)$; at $N=3$ these are $7$ and $\tfrac{32}{3}$. The large-$N$ limit with $\lambda=g_s^2N$ fixed is planar, with closed quark loops $1/N$ suppressed, meson widths $1/N$, baryon masses $O(N)$, and a fixed weakly coupled photon. The formal Abelian limit $N=1$ removes the gluons and colour dynamics, leaves $\mathrm{U}(1)_{\mathrm{em}}$ with nine charged species, and gives $b_{\mathrm{em}}=\tfrac{56}{9}$ with ten parameters. Twelve parameters and the same field content (for $N\ge2$) persist at every $N$; no scalar, weak or neutrino content exists.

## Extended Review: Derivation, Limits, and Consistency

The large-$N$ corner treats the number of colours $N_c$ as a parameter and compares the non-abelian limit $N_c\to\infty$ with the abelian limit $N_c\to1$. At $N_c=3$ the colour factors are $C_F=4/3$, $C_A=3$, $T_F=1/2$; the planar limit keeps $g_s^2N_c$ fixed, while the abelian limit reduces the colour group to a single $\mathrm{U}(1)$ factor.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $\alpha$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

The colour factors for $\mathrm{SU}(N_c)$ are $C_F=(N_c^2-1)/(2N_c)$, $C_A=N_c$, and $T_F=1/2$. At $N_c=3$ they give $C_F=4/3$ and $C_A=3$; at $N_c=1$ the adjoint has dimension zero and the non-abelian self-interactions vanish, leaving an abelian theory of a single photon-like field coupled to fermions of charge $Q_f$ with the colour multiplicity removed. In the 't Hooft limit $N_c\to\infty$ with $\lambda=g_s^2N_c$ fixed, a quark loop contributes a factor $N_c$ and a gluon loop a factor $N_c^2$; the leading diagrams are planar, the beta-function coefficient behaves as $b_0\sim\tfrac{11}{3}N_c$ at fixed $N_f$, and the colour coupling $g_s$ scales as $N_c^{-1/2}$ so that $g_s^2N_c$ stays finite. The colour-singlet meson sector becomes stable and weakly interacting in this limit, with the baryon mass scaling as $N_c$. For the QCD+QED category the electromagnetic coupling is not rescaled with $N_c$: the photon couples to the charge matrix $Q_f$, which is independent of $N_c$, so the electromagnetic contributions to the beta functions carry the quark multiplicity $N_c$ while the photon self-interaction remains absent. The $N_c\to1$ abelian limit is not the same as deleting colour: the colour factor $N_c$ still counts the species multiplicity in loops, so the abelian limit must be taken carefully to avoid confusing the colour label with a family label.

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

The second test is the small-parameter hierarchy. In QCD+QED there are two couplings, $\alpha_s$ and $\alpha$, and several mass ratios such as $m_e/m_\mu$, $m_e/\Lambda_{\mathrm{QCD}}$, and $m_Q/\Lambda_{\mathrm{QCD}}$. A corner expansion must specify which ratio is small. In the perturbative high-energy corner $\alpha_s$ and $\alpha$ are both small; in the non-relativistic corner the velocity is small while $\alpha_s$ may be order one at the binding scale; in the decoupling corner $E/M$ is small and the coupling at $M$ is perturbative if $M$ is heavy enough. Confusing these hierarchies is the most common source of overstatement.

The third test is symmetry and anomaly content of the effective theory. Integrating out a heavy fermion can generate local operators such as the Euler–Heisenberg four-photon term or higher-dimension colour operators, but it cannot change the gauge group or the anomaly coefficient of retained massless fields. Anomaly matching requires the effective theory to reproduce the full anomaly of the light content; the Wess–Zumino–Witten term in the hadronic theory is the classic example. The article states where anomaly matching fixes a coefficient and where a non-perturbative matrix element remains an input.

### Worked Checks and Exercises

1. **Counting check.** At $N_c=3$, $C_F=4/3$, $C_A=3$, $T_F=1/2$; the 't Hooft limit keeps $\lambda=g_s^2N_c$ fixed and makes planar diagrams dominant. The abelian limit $N_c\to1$ removes non-abelian self-interactions. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $N_c=1$ in the colour factors: $C_F=0$ and $C_A=0$, so gluon loops and self-vertices vanish and the colour sector becomes abelian-like; the quark multiplicity in the photon vacuum polarisation is then one. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The large-$N$ limit organises the amplitudes of [The Tree Amplitudes](the-tree-amplitudes-of-qcd-plus-qed-quark-scattering-compton-scattering-and-pair-annihilation.html) and the colour traces of [The Chain of QCD+QED](the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section.html). The abelian limit is compared with [The Quantum Electrodynamics Case](the-quantum-electrodynamics-case-the-photon-quarks-and-charged-leptons-without-gluons.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Large-$N$ Corner of QCD](../articles_physics/the-planar-limit-and-the-two-small-parameters-at-n-equals-three.html) — the colour parent.
- [The Large-$N$ Corner of the Standard Model](../articles_physics/the-fluid-carries-no-colour-why-the-large-n-limit-forgets-the-index.html) — the Standard Model version.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the beta functions at $N=3$.
- [The Quantum Electrodynamics Case](the-quantum-electrodynamics-case-the-photon-quarks-and-charged-leptons-without-gluons.html) — the corresponding photon-only limit.
- [The Colour–Coulomb Potential at $N=3$](the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion.html) — the colour factors.
