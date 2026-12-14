# __The Running of the Two Couplings: Thresholds and the Piecewise Coupling__

----> <a href="../articles_physics_simplified/the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** In QCD+QED both couplings run, with opposite signs at one loop: $\alpha_s$ is asymptotically free and grows in the infrared, while $2\pi\alpha_u$ is screened and grows in the ultraviolet. Across each charged-fermion threshold the active flavour content changes and the beta coefficients jump, so each coupling is piecewise: within an interval between thresholds it obeys the one-loop (or higher-order) RG equation with fixed $b_0$ and $b_{\mathrm{em}}$, and at each threshold the couplings are matched continuously. For QCD+QED the piecewise structure runs from $m_t$ down through $m_b$, $m_\tau$, $m_c$, the hadronic scale $\Lambda_{\mathrm{QCD}}$, $m_\mu$, $m_e$; there are no electroweak thresholds (no $W,Z$, Higgs or neutrinos).

**The one-line statement.** $\alpha_s^{-1}(\mu_2)=\alpha_s^{-1}(\mu_1)+\frac{b_0}{2\pi}\ln(\mu_2/\mu_1)$ with $b_0=\tfrac{11}{3}N_c-\tfrac23n_f$; $\alpha_u^{-1}(\mu_2)=\alpha_u^{-1}(\mu_1)-\frac{b_{\mathrm{em}}}{2\pi}\ln(\mu_2/\mu_1)$ with $b_{\mathrm{em}}=\tfrac43\sum_{\text{active}}N_cQ_i^2$; the coefficients change at the fermion thresholds, the couplings are continuous.

**Where this sits.** This is the running counterpart of [The Threshold Scales of QCD+QED](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) and [The Decoupling Corner](the-decoupling-corner-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html); it is the QCD+QED version of the Standard Model piecewise-coupling article.

## The Two RG Equations

**QCD.** For $n_f$ active quark flavours (Dirac, in the fundamental with $N_c=3$),
$$
\mu\frac{\mathrm d\alpha_s}{\mathrm d\mu}
=-\frac{b_0(n_f)}{2\pi}\alpha_s^2+\cdots,
\qquad
b_0(n_f)=\frac{11}{3}N_c-\frac23n_f=11-\frac23n_f.
$$
At one loop the solution is
$$
\alpha_s^{-1}(\mu_2)
=\alpha_s^{-1}(\mu_1)+\frac{b_0(n_f)}{2\pi}\ln\frac{\mu_2}{\mu_1},
$$
so for increasing $\mu$ (with $b_0>0$) $\alpha_s$ decreases (asymptotic freedom); for decreasing $\mu$ it grows until $\mu\sim\Lambda_{\mathrm{QCD}}$, where perturbation theory breaks down.

**QED.** For the active charged fermions (quarks with colour multiplicity $N_c=3$, and charged leptons with $N_c=1$),
$$
\mu\frac{\mathrm d(2\pi\alpha_u)}{\mathrm d\mu}
=+\frac{b_{\mathrm{em}}}{2\pi}(2\pi\alpha_u)^{2}+\cdots,
\qquad
b_{\mathrm{em}}=\frac43\sum_{\text{active}}N_cQ_i^2
=\frac43\left(3\sum_{\text{active quarks}}Q_q^2+\sum_{\text{active leptons}}Q_(2\pi\alpha_u)^{2}\right).
$$
At one loop
$$
\alpha_u^{-1}(\mu_2)
=\alpha_u^{-1}(\mu_1)-\frac{b_{\mathrm{em}}}{2\pi}\ln\frac{\mu_2}{\mu_1},
$$
so for increasing $\mu$ $2\pi\alpha_u$ grows (screening); for decreasing $\mu$ it decreases.

**Threshold matching.** At a threshold $\mu=M$ where a fermion decouples, the coupling in the effective theory below $M$ is matched to the full theory above $M$:
$$
\alpha_s^{(n_f-1)}(M)
=\alpha_s^{(n_f)}(M)\left[1+\frac{\alpha_s^{(n_f)}(M)}{6\pi}\ln\frac{\mu}{M}+\cdots\right]_{\mu=M}
=\alpha_s^{(n_f)}(M)+\cdots
$$
so at leading order the couplings are continuous at $M$; the finite matching constants enter at higher order, and the beta coefficient changes for $\mu<M$ because the heavy loop no longer contributes. Similarly for $2\pi\alpha_u$: continuous at $M$, with the heavy fermion's $N_cQ^2$ removed from the active sum below $M$. The logarithmic matching term is the finite part of the decoupling relation; the physical statement is that the piecewise one-loop couplings join continuously (up to perturbative matching) at each threshold.

## The Threshold Bookkeeping

**QCD coefficients.**
$$
\begin{array}{c|c|c}
\text{Active }n_f & \text{Threshold crossing} & b_0=11-\tfrac23n_f\\ \hline
6 & \text{above }m_t & 7\\
5 & m_b<\mu<m_t & 23/3\\
4 & m_c<\mu<m_b & 25/3\\
3 & \Lambda_{\mathrm{QCD}}<\mu<m_c & 9
\end{array}
$$
Below $\Lambda_{\mathrm{QCD}}$ the perturbative colour coupling is replaced by the hadronic effective theory; the $n_f=3$ running stops being the appropriate description. (If one formally continued below $m_s$ etc., $b_0$ would increase further: $n_f=2$: $29/3$, $n_f=1$: $31/3$, $n_f=0$: $11$; these are the quenched/pure-gauge values, not the physical description below confinement.)

**QED coefficients.** Each active quark contributes $N_cQ_q^2$ to the sum; each active lepton contributes $Q_(2\pi\alpha_u)^{2}$. The per-species values are: up-type quark $N_cQ^2=3\cdot\tfrac49=\tfrac43$; down-type quark $3\cdot\tfrac19=\tfrac13$; charged lepton $Q^2=1$. Going upward through the thresholds:
- above $m_t$ (six quarks, three leptons): quark sum $3\cdot\tfrac43+3\cdot\tfrac13=5$; lepton sum $3$; total sum $8$, $b_{\mathrm{em}}=\tfrac43\cdot8=\tfrac{32}{3}$.
- below $m_t$ (top removed): quark sum $5-\tfrac43=\tfrac{11}{3}$; total sum $\tfrac{11}{3}+3=\tfrac{20}{3}$; $b_{\mathrm{em}}=\tfrac{80}{9}$.
- below $m_b$ (bottom removed): quark sum $\tfrac{11}{3}-\tfrac13=\tfrac{10}{3}$; total sum $\tfrac{10}{3}+3=\tfrac{19}{3}$; $b_{\mathrm{em}}=\tfrac{76}{9}$.
- below $m_\tau$ (tau removed): total sum $\tfrac{10}{3}+2=\tfrac{16}{3}$; $b_{\mathrm{em}}=\tfrac{64}{9}$.
- below $m_c$ (charm removed): quark sum $\tfrac{10}{3}-\tfrac43=2$; total sum $2+2=4$; $b_{\mathrm{em}}=\tfrac{16}{3}$ (active: $u,d,s$ and $e,\mu$).
- below $m_\mu$ (muon removed): total sum $2+1=3$; $b_{\mathrm{em}}=4$ (active: $u,d,s$ and $e$ in the perturbative parton bookkeeping; below $\Lambda_{\mathrm{QCD}}$ the light quarks are confined into hadrons and the matching to the hadronic photon coupling is non-perturbative).
- below $m_e$ (electron removed): the electron's $\tfrac43$ contribution is removed; the effective theory with hadrons and photons below $m_e$ contains the Euler–Heisenberg operators with no active charged fermion (the hadronic contributions are encoded in the chiral Lagrangian's electromagnetic matching).

**Table of piecewise coefficients.**

| Energy interval | Active quarks | Active leptons | $b_0$ | $b_{\mathrm{em}}$ |
|---|---:|---|---:|---:|
| $\mu>m_t$ | 6 | $e,\mu,\tau$ | $7$ | $32/3$ |
| $m_b<\mu<m_t$ | 5 | $e,\mu,\tau$ | $23/3$ | $80/9$ |
| $m_\tau<\mu<m_b$ | 4 | $e,\mu,\tau$ | $25/3$ | $76/9$ |
| $m_c<\mu<m_\tau$ | 4 | $e,\mu$ | $25/3$ | $64/9$ |
| $\Lambda_{\mathrm{QCD}}<\mu<m_c$ | 3 | $e,\mu$ | $9$ | $16/3$ |
| $m_e<\mu<m_\mu$ | (hadrons) | $e$ | — | $4$ (perturbative parton bookkeeping) |
| $\mu<m_e$ | (hadrons) | none | — | no active charged fermion; Euler–Heisenberg |

**Ordering note.** The physical mass ordering is $m_c\simeq4.2479\times10^{-20}<m_\tau\simeq5.8164\times10^{-20}<m_b\simeq1.3724\times10^{-19}<m_t\simeq5.653\times10^{-18}$. Between $m_\tau$ and $m_b$ the active quarks are four ($u,d,s,c$) and the active leptons are three ($e,\mu,\tau$), giving $b_0=25/3$ and $b_{\mathrm{em}}=76/9$; between $m_c$ and $m_\tau$ the active quarks are also four but the active leptons are only two ($e,\mu$), giving the same $b_0=25/3$ and the smaller $b_{\mathrm{em}}=64/9$. The tau changes the electromagnetic beta coefficient only.

**Running values (illustrative).** At $\mu=m_Z$ (below $m_t$, active 5 quarks and 3 leptons) $\alpha_s(m_Z)\simeq0.118$, $\alpha_u^{-1}(m_Z)\simeq128$ (in the $\overline{\mathrm{MS}}$ scheme with the top decoupled; standard values). At low energy $\alpha_u^{-1}(0)\simeq861.023$; between $m_e$ and $m_\mu$ the effective $2\pi\alpha_u$ runs with $b_{\mathrm{em}}$ including $e$ and light partons/hadrons. For $\alpha_s$, the low-energy value at $\mu\sim3.2676\times10^{-20}$ is large ($\sim0.3$–$0.5$), and below $\Lambda_{\mathrm{QCD}}$ the perturbative coupling is no longer the right variable.

**Why piecewise works.** In the effective theory below each threshold, the heavy fermion is absent and its effects are local operators and matching constants; the RG equation with the reduced active content is correct to the accuracy of the matching. Since the thresholds are separated in scale ($m_e\ll\Lambda\ll m_c<m_\tau<m_b<m_t$), the logarithms $\ln(m_{i+1}/m_i)$ are large only where the couplings run significantly; the piecewise treatment resums them.

## Checks

**Signs.** QCD: $b_0>0$, $\alpha_s$ decreases with $\mu$ (asymptotic freedom); QED: $b_{\mathrm{em}}>0$, $2\pi\alpha_u$ increases with $\mu$ (screening). The solutions above have the correct signs.

**Coefficients at endpoints.** Above $m_t$: $b_0=11-\tfrac23\cdot6=7$; $b_{\mathrm{em}}=\tfrac43(5+3)=\tfrac{32}{3}$. Below $m_t$: $b_0=\tfrac{23}{3}$; $b_{\mathrm{em}}=\tfrac{80}{9}$. Each threshold change is additive: going upward adds a quark, so $\Delta b_0=-\tfrac23$ and $\Delta b_{\mathrm{em}}=+\tfrac43N_cQ^2$; going downward reverses these signs.

**Continuity at thresholds.** Matching at leading order makes $\alpha_s,2\pi\alpha_u$ continuous at $\mu=M$; only the slopes (beta coefficients) jump; higher-order matching constants are finite and perturbative.

**Absence checks.** No $W/Z$ thresholds, no Higgs threshold, no neutrino thresholds (neutrinos absent); no scalar; no CKM. The only thresholds are the nine charged-fermion masses and $\Lambda_{\mathrm{QCD}}$.

## Summary

The two couplings of QCD+QED run piecewise with opposite signs: $\alpha_s^{-1}(\mu_2)=\alpha_s^{-1}(\mu_1)+\frac{b_0}{2\pi}\ln(\mu_2/\mu_1)$ with $b_0=11-\tfrac23n_f$ (asymptotic freedom), and $\alpha_u^{-1}(\mu_2)=\alpha_u^{-1}(\mu_1)-\frac{b_{\mathrm{em}}}{2\pi}\ln(\mu_2/\mu_1)$ with $b_{\mathrm{em}}=\tfrac43\sum_{\text{active}}N_cQ_i^2$ (screening). At each charged-fermion threshold the active content changes, the beta coefficient jumps (each added quark contributes $-\tfrac23$ to $b_0$ and $+\tfrac43N_cQ^2$ to $b_{\mathrm{em}}$; each added charged lepton contributes $+\tfrac43$ to $b_{\mathrm{em}}$), and the couplings are matched continuously. The piecewise values range from $b_0=7$, $b_{\mathrm{em}}=32/3$ above $m_t$ to $b_0=9$, $b_{\mathrm{em}}=16/3$ between $\Lambda_{\mathrm{QCD}}$ and $m_c$, then $b_{\mathrm{em}}=4$ between $m_e$ and $m_\mu$, and no active charged fermion below $m_e$ where Euler–Heisenberg applies. No electroweak, scalar or neutrino thresholds occur.

## Extended Review: Derivation, Limits, and Consistency

The two couplings run with their own beta functions and their own thresholds. Between heavy-fermion masses the running is logarithmic with a fixed active species count; at a threshold the coefficient steps and the coupling is matched continuously, giving a piecewise coupling across the mass scales.

This article positions QCD+QED among its neighbouring theories rather than deriving a new term. The comparison is made at the level of field content, gauge group, parameter count, symmetries, and anomaly structure. The full category has gauge group $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, eight gluons and one photon, nine charged Dirac species, and twelve parameters. Deleting the colour sector gives the QED case with one photon and the same charged fermions; deleting the electromagnetic sector gives QCD with the octet and six quarks; deleting both interactions leaves the free layer. Restoring the weak and scalar content gives the Standard Model, the parent, which is not modified by this comparison.

The map between theories is most clearly written as a table of inclusions and limits. Each row records gauge fields, fermion species, continuous parameters, and surviving quantum numbers. A limit that sends a coupling to zero removes interactions but may leave discrete labels such as colour multiplicity or electric charge; a deletion that removes a field also removes its kinetic term, ghosts, and topological angle. The distinction between a coupling limit and a field deletion matters for the anomaly and the parameter count, and the article keeps the two operations separate.

Structural comparisons explain which features are shared and which are inherited from the parent. The non-abelian curvature, asymptotic freedom of the colour coupling, the theta vacuum, confinement, and the colour axial anomaly belong to the colour factor. The abelian curvature, screening, the photon gas, positronium, and the electromagnetic axial anomaly belong to the electromagnetic factor. The quark carries both colour and electric charge, so it couples the two sectors in its covariant derivative and loop contributions; the charged lepton carries only electric charge. The absence of mixed gauge self-coupling follows from the product structure of the group and the tracelessness of the colour generators.

The comparison must also respect the global and information-theoretic structure. Colour is confined in the infrared, so physical states are colour singlets and partonic colour information is lost in hadronisation; electric charge is a superselection quantum number and remains visible through the long-range photon field. The theta angle is a parameter of the colour topological sector; the abelian theory has no corresponding physical angle. Because the retained fermions are vector-like, discrete symmetries are simpler than in the parent with chiral weak couplings, and there is no flavour-mixing matrix. These statements are consequences of the field list, not additional assumptions.

Comparisons among theories are most reliable when they are made term by term rather than by analogy. The QCD+QED density has five blocks: two curvature squares, two covariant Dirac terms, and the theta term. Every neighbouring theory is obtained by deleting a subset of these blocks and their associated fields and parameters. The Standard Model adds the weak and scalar blocks; the QED case deletes the colour curvature and theta; pure QCD deletes the photon curvature and the lepton Dirac term; the free layer deletes the interaction terms by setting both couplings to zero and dropping theta. A table of blocks makes clear which features are inherited and which are genuinely new.

Structural comparisons must also account for the global form of the gauge group and for the matter representations. The colour group acts only on quarks; the electromagnetic group acts on quarks and charged leptons with different charges; the two groups commute, so the gauge group is a direct product. The quark representation is the tensor product of a colour triplet and a one-dimensional electric-charge representation, while the lepton is a colour singlet. This product structure is why the colour and electric currents can both be constructed from the same quark field and why the mixed gauge self-couplings are absent. It also explains why the anomaly cancellation is flavour-by-flavour for the vector currents and why the axial anomaly has separate colour and electromagnetic pieces.

The one-loop running in a segment with $N_f$ active quark flavours and $N_\ell$ active charged leptons is $\alpha_s(\mu)^{-1}=\alpha_s(M)^{-1}+\tfrac{b_0(N_f)}{2\pi}\ln(\mu/M)$ with $b_0(N_f)=11-\tfrac23N_f$, and $2\pi\alpha_u(\mu)^{-1}=2\pi\alpha_u(M)^{-1}-\tfrac{b_{\mathrm{em}}(N_f,N_\ell)}{2\pi}\ln(\mu/M)$ with $b_{\mathrm{em}}=\tfrac43[N_c\sum_{f\,\mathrm{active}}Q_f^2+\sum_{\alpha\,\mathrm{active}}Q_(2\pi\alpha_u)^{2}]$. At a fermion mass $m$, the heavy fermion is integrated out for $\mu<m$ and its contribution is removed from the coefficient; the coupling is matched continuously at $\mu=m$ (up to finite threshold corrections in a specified scheme), so the piecewise curve is continuous but its slope changes. For the colour coupling, removing a quark at its threshold increases $b_0$ by $\tfrac23$, so the low-energy running is steeper in $\ln\mu$; for the electromagnetic coupling, removing a charged fermion decreases $b_{\mathrm{em}}$ by $\tfrac43N_cQ_f^2$ or $\tfrac43Q_(2\pi\alpha_u)^{2}$. The matching conditions are scheme-dependent beyond leading order; in minimal subtraction the finite parts are specified by the renormalisation conventions, while physical observables are scheme-independent. The article lists the thresholds in order, writes the piecewise expressions, and explains that the values of $\alpha_s$ and $2\pi\alpha_u$ quoted at a scale refer to the active-species approximation valid at that scale.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The first comparison check is parameter arithmetic. From the Standard Model's nineteen parameters, deleting weak couplings and mixing, the scalar mass and quartic, and treating the nine fermion masses as Dirac parameters leaves twelve: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$. From those twelve, deleting the photon coupling and three charged-lepton masses leaves eight for pure QCD; deleting the colour coupling, theta, and six quark masses leaves ten for the nine-species QED case; deleting both couplings and theta leaves nine masses for the free layer. Every difference must correspond to a deleted term or parameter.

The second comparison check is symmetry and limit structure. Sending weak couplings to zero while retaining the scalar would not give QCD+QED, because the retained scalar would still be present and its loops would contribute; the correct relation is deletion of the weak and scalar fields, not a singular limit leaving them in the spectrum. Similarly, sending $g_s\to0$ while retaining coloured quarks as gauge-singlets is a different bookkeeping from deleting the colour gauge field; the article states which convention is used for $N_c$ in each limit.

The third comparison check is the anomaly and symmetry inventory. The Standard Model's gauge anomalies cancel only with the full chiral content including leptons and quarks and the scalar sector's quantum numbers; QCD+QED is vector-like, so its vector anomalies cancel species by species and its axial anomaly survives. QCD alone has the colour axial anomaly and no electromagnetic one; QED alone has the electromagnetic axial anomaly and no colour one; the free layer has no gauge axial anomaly. This inventory is a precise fingerprint of the field content and an independent check on the inclusion map.

### Worked Checks and Exercises

1. **Counting check.** Each segment has a fixed $N_f$ and $N_\ell$; $b_0$ decreases by $\tfrac23$ when a quark is added above its mass, and $b_{\mathrm{em}}$ increases by $\tfrac43N_cQ_f^2$ or $\tfrac43Q_(2\pi\alpha_u)^{2}$ when a charged fermion is added. The coupling is continuous at the threshold. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** With all six quarks active $b_0=7$; below the charm or bottom thresholds the active $N_f$ is smaller and $b_0$ is larger. With all charged leptons active the lepton term is $3$ inside the bracket; below $m_\tau$ it is $2$, below $m_\mu$ it is $1$, and below $m_e$ it is $0$. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The coefficients are computed in [The One-Loop Coefficient](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html), and the threshold scales are described in [The Threshold Scales](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html). The matching to effective theories is in [The Effective Theory](the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Running of the Charge: The Thresholds and the Piecewise Coupling](../articles_physics/the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html) — the QED parent.
- [The One-Loop Coefficient of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — the one-loop coefficients.
- [The Threshold Scales of QCD+QED](the-threshold-scales-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) — the thresholds.
- [The Decoupling Corner of QCD+QED](the-decoupling-corner-of-qcd-plus-qed-the-electron-threshold-and-the-qcd-scale.html) — matching across thresholds.
- [What the Coefficient Is For in QCD+QED](what-the-coefficient-is-for-in-qcd-plus-qed-asymptotic-freedom-the-running-of-alpha-and-the-scale.html) — running and the generated scale.
