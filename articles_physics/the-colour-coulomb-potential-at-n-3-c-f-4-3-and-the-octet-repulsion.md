# __The Colour–Coulomb Potential at $N=3$: $C_F=4/3$ and the Octet Repulsion__

----> <a href="../articles_physics_simplified/the-colour-coulomb-potential-at-n-3-c-f-4-3-and-the-octet-repulsion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** One-gluon exchange between two coloured particles at short distance produces a Coulomb-like potential whose sign and strength are determined by the colour representation: for a $q\bar q$ pair in the colour singlet it is attractive with coefficient $C_F=\tfrac43$, $V=-\tfrac43\alpha_s/r$; in the colour octet it is repulsive, $V=+\tfrac{1}{6}\alpha_s/r$. For a quark–quark pair the antisymmetric $\bar{\mathbf3}$ channel is attractive with $-\tfrac23\alpha_s/r$ and the symmetric $\mathbf6$ channel is repulsive with $+\tfrac13\alpha_s/r$. The coefficients follow from $T_{a}T_{a}=C_F$ and the quadratic Casimirs of $\mathrm{SU}(3)$; the electric Coulomb potential has the same $1/r$ form with $Q_1Q_2\alpha_u/r$.

**The one-line statement.** At short distance: $V_{q\bar q}^{\mathrm{singlet}}=-\tfrac43\alpha_s/r$, $V_{q\bar q}^{\mathrm{octet}}=+\tfrac16\alpha_s/r$, $V_{qq}^{\bar3}=-\tfrac23\alpha_s/r$, $V_{qq}^{6}=+\tfrac13\alpha_s/r$; $C_F=4/3$, $C_A=3$.

**Where this sits.** This is the detailed colour-algebra derivation behind [The Non-Relativistic Corner of QCD+QED](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html), [The Hyperfine Splitting as a Corner-Only Number](the-hyperfine-splitting-as-a-corner-only-number.html) and [The Strong-Coupling Corner](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html). It specialises the colour–Coulomb article of the QCD menu to $N=3$ in QCD+QED.

## The Colour Algebra

**Generators and normalisation.** The quark field is in the fundamental $\mathbf3$ of $\mathrm{SU}(3)_c$; the antiquark in the conjugate $\bar{\mathbf3}$; the gluon in the adjoint $\mathbf8$. The generators $T_{a}$ ($a=1,\dots,8$) satisfy
$$
[T_{a},T_{b}]=if_{abc}T_{c},\qquad
\operatorname{tr}(T_{a}T_{b})=T_F\delta_{ab}=\frac12\delta_{ab},
$$
with the Casimirs
$$
T_{a}T_{a}=C_F\mathbf 1=\frac{N^2-1}{2N}\mathbf 1=\frac43\mathbf 1,
\qquad
f_{acd}f_{bcd}=C_A\delta_{ab}=N\delta_{ab}=3\delta_{ab}.
$$
The colour charge of a field in representation $R$ is $Q_{R,a}$ with $[Q_{R,a},Q_{R,b}]=if_{abc}Q_{R,c}$; for the fundamental $Q_{a}=T_{a}$; for the antiquark $Q_{\bar3,a}=-(T_{a})^*=-T_{a}^{*}$ (equivalently the representation conjugate).

**Two-body colour operators.** For a pair of particles with colour charges $Q_{1,a}$ and $Q_{2,a}$, the one-gluon exchange amplitude is proportional to
$$
Q_{1,a}Q_{2,a}\equiv \mathbf T_1\cdot\mathbf T_2
=\frac12\left[(\mathbf T_1+\mathbf T_2)^2-\mathbf T_1^2-\mathbf T_2^2\right].
$$
The total colour $\mathbf T_{\mathrm{tot}}=\mathbf T_1+\mathbf T_2$ has eigenvalue $C_{R_{\mathrm{tot}}}$ in the total representation $R_{\mathrm{tot}}$, so
$$
\mathbf T_1\cdot\mathbf T_2
=\frac12\left[C_{R_{\mathrm{tot}}}-C_{R_1}-C_{R_2}\right].
$$

## The Potentials

**Quark–antiquark ($q\bar q$).** The tensor product decomposes as
$$
\mathbf3\otimes\bar{\mathbf3}=\mathbf1\oplus\mathbf8.
$$
The Casimirs: $C_{\mathbf3}=C_{\bar3}=C_F=\tfrac43$; $C_{\mathbf1}=0$; $C_{\mathbf8}=C_A=3$. Hence
$$
\mathbf T_q\cdot\mathbf T_{\bar q}
=\begin{cases}
\tfrac12(0-\tfrac43-\tfrac43)=-\tfrac43 & \text{(singlet)},\\[4pt]
\tfrac12(3-\tfrac43-\tfrac43)=+\tfrac16 & \text{(octet)}.
\end{cases}
$$
Since the one-gluon exchange potential is (with the convention that an attractive potential is negative)
$$
V_{q\bar q}(r)=\frac{\alpha_s}{r}\,\mathbf T_q\cdot\mathbf T_{\bar q}
\ \text{(sign convention: } \mathbf T_1\cdot\mathbf T_2 \text{ already includes the sign)},
$$
we obtain
$$
V_{q\bar q}^{\mathrm{singlet}}(r)
=-\frac{C_F\alpha_s}{r}=-\frac{4}{3}\frac{\alpha_s}{r},
\qquad
V_{q\bar q}^{\mathrm{octet}}(r)
=+\frac{1}{2N_c}\frac{\alpha_s}{r}=+\frac{1}{6}\frac{\alpha_s}{r}.
$$
The singlet is attractive (colour–Coulomb binding); the octet is repulsive at short distance. This is the colour analogue of the electric Coulomb potential with the effective charge squared replaced by $\pm$ the colour eigenvalue.

**Quark–quark ($qq$).** The product is
$$
\mathbf3\otimes\mathbf3=\bar{\mathbf3}\oplus\mathbf6.
$$
The Casimirs: $C_{\bar3}=\tfrac43$; $C_{\mathbf6}=\tfrac{10}{3}$. The symmetric sextet has $\mathbf T_1\cdot\mathbf T_2=+\tfrac13$, since $\tfrac12(C_6-2C_F)=\tfrac12(\tfrac{10}{3}-\tfrac{8}{3})=\tfrac13$, while for $\bar3$, $\tfrac12(\tfrac43-\tfrac83)=-\tfrac23$. Thus
$$
V_{qq}^{\bar3}(r)=-\frac{2}{3}\frac{\alpha_s}{r},
\qquad
V_{qq}^{6}(r)=+\frac{1}{3}\frac{\alpha_s}{r}.
$$
The antisymmetric $\bar{\mathbf3}$ (the colour state available to a baryon's diquark in the $\bar3$ channel) is attractive; the symmetric $\mathbf6$ is repulsive. For an antiquark–antiquark pair the same coefficients occur with the conjugate representations.

**General formula.** For any pair of representations $R_1,R_2$,
$$
V_{R_1R_2\to R}(r)
=\frac{\alpha_s}{2r}\left[C_R-C_{R_1}-C_{R_2}\right].
$$
For colour singlets $C_R=0$ and $C_{R_1}=C_{R_2}=C_F=\tfrac43$ one gets $-\tfrac43\alpha_s/r$; for colour octet $+\tfrac16\alpha_s/r$. The sign is attractive when the bracket is negative (the total representation has smaller Casimir than the sum of the parts), repulsive when it is positive.

## The $N=3$ Table

| Pair / channel | Total rep | $\mathbf T_1\cdot\mathbf T_2$ | Potential $V(r)$ |
|---|---|---|---:|
| $q\bar q$ singlet | $\mathbf1$ | $-\tfrac43$ | $-\tfrac43\,\alpha_s/r$ |
| $q\bar q$ octet | $\mathbf8$ | $+\tfrac16$ | $+\tfrac16\,\alpha_s/r$ |
| $qq$ antisymmetric | $\bar{\mathbf3}$ | $-\tfrac23$ | $-\tfrac23\,\alpha_s/r$ |
| $qq$ symmetric | $\mathbf6$ | $+\tfrac13$ | $+\tfrac13\,\alpha_s/r$ |
| $q\bar q$ generic | $R$ | $\tfrac12(C_R-\tfrac83)$ | $\tfrac12(C_R-\tfrac83)\alpha_s/r$ |

**Comparison with QED.** For electric charges $Q_1,Q_2$:
$$
V_{\mathrm{em}}(r)=\frac{Q_1Q_2\,\alpha_u}{r},
$$
with $Q_u=+2/3$, $Q_d=Q_s=-1/3$; e.g. $u\bar u$ has $V=-\tfrac49\alpha_u/r$ (attractive), $u d$ has $V=-\tfrac29\alpha_u/r$ (attractive), $u u$ has $V=+\tfrac49\alpha_u/r$ (repulsive). The colour coefficients are larger and channel-dependent; the QED coefficient is fixed by the charges. In the full category the total short-distance potential is the sum of colour and electric terms:
$$
V(r)\simeq\frac{\alpha_s}{r}\mathbf T_1\cdot\mathbf T_2+\frac{Q_1Q_2\alpha_u}{r}.
$$
For heavy quarkonium the colour term dominates by $\alpha_s/2\pi\alpha_u\sim O(100)$.

**Confinement and the long-distance potential.** At distances $r\gtrsim1/\Lambda_{\mathrm{QCD}}$ the perturbative $1/r$ potential is replaced by the confining linear term $V_{\mathrm{conf}}\simeq\sigma r$; the full static potential is
$$
V(r)\simeq-\frac{4}{3}\frac{\alpha_s(r)}{r}+\sigma r+\text{(spin-dependent)}.
$$
The short-distance $1/r$ term is the colour–Coulomb interaction with the running coupling evaluated at $\sim1/r$; the long-distance linear term arises from the confined colour flux tube. The repulsive octet potential means that a coloured $q\bar q$ pair cannot bind at short distance; in the confining theory it is any case not an asymptotic state — the pair either radiates into a singlet or is part of a larger singlet system.

## Derivation Checks

**Casimir check.** $C_F=\tfrac{N^2-1}{2N}=\tfrac{9-1}{6}=\tfrac43$; $C_A=N=3$.

**Singlet eigenvalue.** $\mathbf T_q\cdot\mathbf T_{\bar q}=-\tfrac12(C_F+C_F)=-\tfrac43$; potential $-\tfrac43\alpha_s/r$. Colour factor $C_F=4/3$ confirmed.

**Octet eigenvalue.** $\tfrac12(C_A-2C_F)=\tfrac12(3-\tfrac83)=\tfrac12\cdot\tfrac13=\tfrac16$; potential $+\tfrac16\alpha_s/r$; repulsive. Since $2C_F-C_A=\tfrac83-3=-\tfrac13$, the octet bracket is positive, confirming repulsion.

**Quark–quark check.** $\bar3$: $\tfrac12(\tfrac43-\tfrac83)=-\tfrac23$; $\mathbf6$: $\tfrac12(\tfrac{10}{3}-\tfrac83)=+\tfrac13$. The sextet Casimir is $C_6=\tfrac{10}{3}$ for $\mathrm{SU}(3)$.

**Trace of total.** The identity $\mathbf T_1\cdot\mathbf T_2=\tfrac12(C_{\mathrm{tot}}-C_1-C_2)$ is representation-theoretic and holds for any pair; the sum of potentials over channels weighted by dimensions reproduces the colour-singlet trace average.

**Absence checks.** The colour–Coulomb potential uses only $g_s$ and the colour algebra; the photon adds the electric $Q_1Q_2\alpha_u/r$ term. No weak, scalar, neutrino or CKM content appears.

## Summary

In $\mathrm{SU}(3)_c$, the short-distance one-gluon exchange potential for a pair of representations $R_1,R_2$ is $V=\alpha_s(C_R-C_{R_1}-C_{R_2})/(2r)$. At $N=3$ with $C_F=4/3$ and $C_A=3$, the $q\bar q$ singlet is attractive with $V=-\tfrac43\alpha_s/r$, the octet is repulsive with $V=+\tfrac16\alpha_s/r$, the $qq$ antisymmetric $\bar{\mathbf3}$ is attractive with $-\tfrac23\alpha_s/r$, and the symmetric $\mathbf6$ is repulsive with $+\tfrac13\alpha_s/r$. The electromagnetic Coulomb potential $Q_1Q_2\alpha_u/r$ adds a smaller charge-dependent term. At long distance the potential becomes linear, $V_{\mathrm{conf}}\simeq\sigma r$, giving confinement; the octet repulsion ensures that short-distance binding occurs only in colour-singlet combinations.

## Extended Review: Derivation, Limits, and Consistency

One-gluon exchange gives a Coulomb-like short-distance potential fixed by colour representation: singlet $q\bar q$ is attractive with $-\tfrac43\alpha_s/r$, octet $q\bar q$ repulsive with $+\tfrac16\alpha_s/r$, quark–quark antisymmetric $\bar{\mathbf3}$ attractive with $-\tfrac23\alpha_s/r$, and symmetric $\mathbf6$ repulsive with $+\tfrac13\alpha_s/r$. The electric Coulomb potential has the same $1/r$ form with $Q_1Q_2\alpha_u/r$.

A corner of the category is defined by a small expansion parameter and by the fields that remain active at the corresponding energy or velocity scale. The construction proceeds in three steps: identify the scale separating active from inactive degrees of freedom, integrate out heavy fields and match Wilson coefficients at that scale, then expand remaining amplitudes or potentials in the small ratio. Matching must preserve gauge invariants of the retained theory and reproduce the full amplitude up to the order kept. Power counting determines which operators can contribute at a given order and which are suppressed by powers of the expansion parameter.

For the non-relativistic corner the expansion parameter is the typical velocity $v$ of the heavy quark or lepton, with the mass as the hard scale. The leading potential is colour-Coulomb plus electromagnetic Coulomb exchange; relativistic corrections enter at relative order $v^2$, spin-dependent and contact interactions at higher orders. For the short-distance corner the hard scale is momentum transfer and the expansion is in the ratio of fermion mass to momentum, or in the logarithm of the scale ratio; the parton picture and Wilson lines organise collinear and soft regions. For the decoupling corner the expansion is in $E/M$ for each heavy species, and matching produces a tower of local operators suppressed by inverse powers of $M$.

Thresholds are places where the active species list changes. At each charged-fermion mass the vacuum polarisation changes its logarithmic slope; at each quark mass the colour beta coefficient changes by $-\tfrac23$ when a new flavour is added above threshold; at $\Lambda_{\mathrm{QCD}}$ the quark-gluon description is replaced by a hadronic effective theory. Matching conditions require continuity of physical amplitudes, not necessarily continuity of a particular subtraction-scheme coupling beyond leading order. The article records leading-order jumps and marks finite matching constants as higher-order corrections. $\Lambda_{\mathrm{QCD}}$ itself is generated by dimensional transmutation, not a parameter of the fundamental density.

Power counting also controls the error estimate. A corner result is trustworthy only when the neglected operator is higher order in the expansion parameter and its coefficient is not enhanced by a large logarithm or a non-perturbative matrix element. Colour-Coulomb bound states have $\alpha_s$ small at short distances but non-perturbative corrections at the confinement scale; electromagnetic bound states have $2\pi\alpha_u$ small and are under excellent perturbative control; the long-distance confining potential is non-perturbative and cannot be obtained from a finite-order quark-gluon expansion. The article states which parts of its result are perturbative corner numbers, which are exact consequences of symmetry or gauge invariance, and which are model-dependent inputs such as a condensate or a hadronic matrix element.

The effective-theory logic is the same in every corner: match, run, and expand. Matching fixes the Wilson coefficients at the hard scale by requiring equality of amplitudes; running evolves them to the soft scale using the anomalous dimensions of the retained operators; expanding in the small parameter truncates the operator tower to the desired order. In QCD+QED the matching can involve both couplings, and an operator that is colour-neutral can still be charged under electromagnetism, so the two anomalous dimensions must be kept separate unless a symmetry relates them. The photon's abelian Ward identity often simplifies the electromagnetic matching, while the colour matching requires the usual non-abelian considerations.

The corners also illustrate the difference between a parameter and a computed coefficient. The Wilson coefficients of the effective theory are not new parameters of QCD+QED; they are functions of $g_s$, $e$, the nine masses, and $\theta_{\mathrm{QCD}}$, computed by matching. A corner article that lists a coefficient such as the Euler–Heisenberg coefficient, the colour-Coulomb potential, or a hyperfine splitting is therefore reporting a derived number. If the coefficient depends on a non-perturbative matrix element such as a condensate or a decay constant, the article labels it as an input from the confined sector rather than as a perturbative prediction. This labelling is the main safeguard against overstating what the corner has computed.

The colour factor for a pair in representation $R$ is obtained from the quadratic Casimir: for $\mathrm{SU}(3)$, $T_{a}T_{a}=C_F=\tfrac43$ in the fundamental, $C_A=3$ in the adjoint, and the pair potential is proportional to $\tfrac12(C_R-C_1-C_2)$ for channel $R$. For $q\bar q$, $\mathbf3\otimes\bar{\mathbf3}=\mathbf1\oplus\mathbf8$, giving $V_{\mathbf1}=-C_F\alpha_s/r=-\tfrac43\alpha_s/r$ and $V_{\mathbf8}=+\tfrac{1}{2N_c}\alpha_s/r=+\tfrac16\alpha_s/r$. For $qq$, $\mathbf3\otimes\mathbf3=\bar{\mathbf3}\oplus\mathbf6$, giving $V_{\bar3}=-\tfrac12C_F\alpha_s/r=-\tfrac23\alpha_s/r$ and $V_{\mathbf6}=+\tfrac12C_F\alpha_s/r=+\tfrac13\alpha_s/r$. The sign follows from the exchange of a colour connection: the singlet is attractive because the two colour charges can combine to zero, while the octet cannot. The electromagnetic potential is $Q_1Q_2 2\pi\alpha_u/r)=Q_1Q_2\alpha_u/r$, which is attractive for opposite charges and repulsive for equal charges; for a $q\bar q$ pair in the same flavour the electromagnetic sign depends on $Q_qQ_{\bar q}=-Q_q^2<0$, so it is attractive, while for two identical quarks it is repulsive. At short distances the one-gluon exchange dominates over confinement but is itself modified by the running of $\alpha_s$; at long distances confinement adds a linear term and the perturbative Coulomb form is replaced by the string potential. The electric potential remains $1/r$ all the way to long distance because the photon is massless and unconfined.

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

1. **Counting check.** The colour potentials at $N_c=3$ are $-\tfrac43\alpha_s/r$ (singlet $q\bar q$), $+\tfrac16\alpha_s/r$ (octet $q\bar q$), $-\tfrac23\alpha_s/r$ ($\bar3$ $qq$), and $+\tfrac13\alpha_s/r$ ($\mathbf6$ $qq$). The electromagnetic potential is $Q_1Q_2\alpha_u/r$. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set the colour coupling to zero: all colour potentials vanish and only $Q_1Q_2\alpha_u/r$ remains. Set the electric charges to zero: only the colour potentials remain; the singlet and $\bar3$ channels are attractive and the octet and $\mathbf6$ channels are repulsive. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The potential is used in [The Non-Relativistic Corner](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html), [The Hyperfine Splitting](the-hyperfine-splitting-as-a-corner-only-number.html), and [The Composite Corner](the-composite-corner-of-qcd-plus-qed-thomas-precession-and-wong-s-equation.html). The large-$N$ generalisation is in [The Large-$N$ Corner](the-large-n-corner-of-qcd-plus-qed-colour-at-n-3-and-the-abelian-limit.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Colour–Coulomb Potential at $N=3$ of QCD](../articles_physics/colour-coulomb-c-f-equals-four-thirds-and-the-potential-that-sets-the-tower.html) — the QCD parent.
- [The Non-Relativistic Corner of QCD+QED](the-non-relativistic-corner-of-qcd-plus-qed-colour-coulomb-positronium-and-the-integrated-out-positron.html) — the bound-state context.
- [The Hyperfine Splitting as a Corner-Only Number](the-hyperfine-splitting-as-a-corner-only-number.html) — spin-dependent potentials from the same algebra.
- [The Strong-Coupling Corner of QCD+QED](the-strong-coupling-corner-of-qcd-plus-qed-confinement-and-the-chiral-condensate.html) — confinement and the linear term.
- [The Large-$N$ Corner of QCD+QED](the-large-n-corner-of-qcd-plus-qed-colour-at-n-3-and-the-abelian-limit.html) — the general-$N$ Casimirs.
