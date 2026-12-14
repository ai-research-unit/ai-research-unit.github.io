# __The Running of the Two Couplings: Thresholds and the Piecewise Coupling (simplified)__

----> <a href="../articles_physics/the-running-of-the-two-couplings-thresholds-and-the-piecewise-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Both couplings run with opposite signs — $\alpha_s$ with $b_0=11-\tfrac23n_f$ (asymptotic freedom) and $2\pi\alpha_u$ with $b_{\mathrm{em}}=\tfrac43\sum_{\text{active}}N_cQ_i^2$ (screening) — and their one-loop coefficients change at each charged-fermion threshold while the couplings stay continuous.

## The Load-Bearing Ideas

### 1. The two one-loop RG equations
$$
\mu\frac{d\alpha_s}{d\mu}=-\frac{b_0(n_f)}{2\pi}\alpha_s^2,
\qquad b_0=11-\frac23n_f,
$$
$$
\alpha_s^{-1}(\mu_2)=\alpha_s^{-1}(\mu_1)+\frac{b_0}{2\pi}\ln\frac{\mu_2}{\mu_1};
$$
$$
\mu\frac{d2\pi\alpha_u}{d\mu}=+\frac{b_{\mathrm{em}}}{2\pi}(2\pi\alpha_u)^{2},
\qquad b_{\mathrm{em}}=\frac43\sum_{\text{active}}N_cQ_i^2,
$$
$$
\alpha_u^{-1}(\mu_2)=\alpha_u^{-1}(\mu_1)-\frac{b_{\mathrm{em}}}{2\pi}\ln\frac{\mu_2}{\mu_1}.
$$
QCD: $\alpha_s$ decreases with increasing $\mu$; QED: $2\pi\alpha_u$ increases with increasing $\mu$.

### 2. Threshold matching
At each threshold $M$ the couplings are matched continuously; the heavy fermion's contribution is removed below $M$ and the beta coefficient changes. Each added quark contributes $\Delta b_0=-\tfrac23$ and $\Delta b_{\mathrm{em}}=+\tfrac43N_cQ_q^2$; each added charged lepton contributes $\Delta b_{\mathrm{em}}=+\tfrac43$ and no $b_0$. (Up-type quarks: $N_cQ^2=4/3$; down-type: $1/3$.)

### 3. Piecewise table (physical ordering)
| Interval | Active quarks | Active leptons | $b_0$ | $b_{\mathrm{em}}$ |
|---|---|---:|---:|---:|
| $\mu>m_t$ | 6 | 3 | 7 | $32/3$ |
| $m_b<\mu<m_t$ | 5 | 3 | $23/3$ | $80/9$ |
| $m_\tau<\mu<m_b$ | 4 | 3 | $25/3$ | $76/9$ |
| $m_c<\mu<m_\tau$ | 4 | 2 | $25/3$ | $64/9$ |
| $\Lambda_{\mathrm{QCD}}<\mu<m_c$ | 3 | 2 | 9 | $16/3$ |
| $m_e<\mu<m_\mu$ | hadrons | $e$ | — | $4$ (parton bookkeeping) |
| $\mu<m_e$ | hadrons | none | — | Euler–Heisenberg |

Illustrative values: $\alpha_s(m_Z)\simeq0.118$, $\alpha_u^{-1}(m_Z)\simeq128$ ($\overline{\mathrm{MS}}$, top decoupled), $\alpha_u^{-1}(0)\simeq861.023$. Below $\Lambda_{\mathrm{QCD}}$ the perturbative colour description is replaced by the hadronic theory.

### 4. Checks and absence
Signs: QCD decreases with $\mu$, QED increases. Endpoints: above $m_t$, $b_0=7$, $b_{\mathrm{em}}=\tfrac43(5+3)=32/3$; below $m_t$, $b_0=23/3$, $b_{\mathrm{em}}=80/9$. Matching continuous at thresholds. No $W/Z$, Higgs or neutrino thresholds; only the nine charged-fermion masses and $\Lambda_{\mathrm{QCD}}$.


### 6. Additional review points
- Between thresholds each coupling runs logarithmically with a coefficient fixed by the active quark and lepton species.
- For colour, $b_0(N_f)=11-\tfrac23N_f$; adding a quark above its mass decreases $b_0$ by $\tfrac23$.
- For electromagnetism, $b_{\mathrm{em}}=\tfrac43[N_c\sum Q_f^2+\sum Q_(2\pi\alpha_u)^{2}]$ over active species; adding a charged fermion increases it.
- At each mass threshold the heavy fermion is integrated out and the coupling is matched continuously, changing the slope of the piecewise curve.
- Beyond leading order the finite matching terms depend on the renormalisation scheme, while physical observables do not.

### Why this article is longer than a bare definition

The full article writes the piecewise one-loop running, derives the coefficient steps at quark and lepton thresholds, explains continuity and matching, and distinguishes scheme-dependent finite terms from physical predictions.


### 7. Key checks and limits

**Derivation snapshot.** The one-loop running in a segment with $N_f$ active quark flavours and $N_\ell$ active charged leptons is $\alpha_s(\mu)^{-1}=\alpha_s(M)^{-1}+\tfrac{b_0(N_f)}{2\pi}\ln(\mu/M)$ with $b_0(N_f)=11-\tfrac23N_f$, and $2\pi\alpha_u(\mu)^{-1}=2\pi\alpha_u(M)^{-1}-\tfrac{b_{\mathrm{em}}(N_f,N_\ell)}{2\pi}\ln(\mu/M)$ with $b_{\mathrm{em}}=\tfrac43[N_c\sum_{f\,\mathrm{active}}Q_f^2+\sum_{\alpha\,\mathrm{active}}Q_(2\pi\alpha_u)^{2}]$. At a fermion mass $m$, the heavy fermion is integrated out for $\mu<m$ and its contribution is removed from the coefficient; the coupling is matched continuously at $\mu=m$ (up to finite threshold corrections in a specified scheme), so the piecewise curve is continuous but its slope changes.

**Counting check.** Each segment has a fixed $N_f$ and $N_\ell$; $b_0$ decreases by $\tfrac23$ when a quark is added above its mass, and $b_{\mathrm{em}}$ increases by $\tfrac43N_cQ_f^2$ or $\tfrac43Q_(2\pi\alpha_u)^{2}$ when a charged fermion is added. The coupling is continuous at the threshold.

**Limit check.** With all six quarks active $b_0=7$; below the charm or bottom thresholds the active $N_f$ is smaller and $b_0$ is larger. With all charged leptons active the lepton term is $3$ inside the bracket; below $m_\tau$ it is $2$, below $m_\mu$ it is $1$, and below $m_e$ it is $0$.


**Place in the category.** The coefficients are computed in The One-Loop Coefficient, and the threshold scales are described in The Threshold Scales. The matching to effective theories is in The Effective Theory. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The colour coupling obeys $\alpha_s^{-1}(\mu_2)=\alpha_s^{-1}(\mu_1)+\frac{b_0}{2\pi}\ln(\mu_2/\mu_1)$ with $b_0=11-\tfrac23n_f$, so it is asymptotically free. The electromagnetic coupling obeys $\alpha_u^{-1}(\mu_2)=\alpha_u^{-1}(\mu_1)-\frac{b_{\mathrm{em}}}{2\pi}\ln(\mu_2/\mu_1)$ with $b_{\mathrm{em}}=\tfrac43\sum_{\text{active}}N_cQ_i^2$, so it is screened and increases with energy. Each charged-fermion threshold removes a species and changes the coefficient: a quark contributes $-\tfrac23$ to $b_0$ and $+\tfrac43N_cQ^2$ to $b_{\mathrm{em}}$, a charged lepton only $+\tfrac43$ to $b_{\mathrm{em}}$. The couplings are matched continuously at each threshold. There are no electroweak, Higgs or neutrino thresholds.

## The One-Sentence Version
$\alpha_s$ and $2\pi\alpha_u$ run piecewise with opposite signs, their beta coefficients jumping at each charged-fermion threshold while the couplings remain continuous.

## What This Simplification Omits
The explicit higher-order matching constants, the threshold-by-threshold numerical running, the scheme dependence, and the discussion of light-quark/hadronic matching are compressed. The full article contains the table and checks.
