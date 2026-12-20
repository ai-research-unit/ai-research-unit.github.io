# __Hadron Structure from QCD: the Bound-State Problem (simplified)__

----> <a href="../articles_physics/hadron-structure-from-qcd-the-bound-state-problem.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The proton's mass is not a sum of quark masses but the matrix element of the trace anomaly — $m_p=\frac{1}{2m_p}\langle p|\sum_{\imath}\varepsilon_{\imath}T_{\imath\imath}|p\rangle$ — and because that trace is proportional to a coefficient that gives a scale like $e^{-2\pi/b_0\alpha_s}$, no finite order of perturbation theory can produce it.

$$
\sum_{\imath}\varepsilon_{\imath}T_{\imath\imath}=\frac{\beta_{g_s}}{2g_s}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}=-\frac{b_0\alpha_s}{8\pi}\sum_{a,\imath,\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}+\sum_fm_f\bar{q}_fq_f,
$$

with $T_{\imath\imath}$ the energy–momentum tensor's diagonal, $G_{a,\imath\jmath}$ the gluon field strength, $\beta_{g_s}$ the beta function, $b_0=11-\frac23N_f$, $m_f$ the quark masses and $\bar{q}_fq_f$ the quark bilinears. The first term is the anomaly and survives the chiral limit; the second vanishes with the masses.

Standing: everything below is standard theory in the corpus's coordinates — standard input, not a framework result.
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. The counting problem

Adding the current masses of the two up quarks and the down quark, $\overline{\mathrm{MS}}$ at $6.535\times10^{-20}$, gives $2m_u+m_d=2(7.058\times10^{-23})+1.526\times10^{-22}=2.938\times10^{-22}$, which is $8.99/938.27=0.96\%$ of the proton's $3.067\times10^{-20}$. Adding the strange quark does not help: $m_u+m_d+m_s=3.263\times10^{-21}$ is still $10.7\%$, and the proton carries no net valence strangeness.

The constituent quark model escapes by renaming: it assigns each quark about $M_N/3=1.023\times10^{-20}$ and then obtains $M_N=3\times1.023\times10^{-20}$ — exact arithmetic and empty, because the constituent mass was defined by dividing the nucleon mass by three; the independent handle is the magnetic moment, which gives $336/2.16=156$, so $99.4\%$ of a constituent quark's mass is not the quark's mass but its share of the strong field.

### 2. The mass is the anomaly, and where it sits

Classically, for massless quarks, $\sum_{\imath}\varepsilon_{\imath}T_{\imath\imath}=0$ — a traceless conserved tensor means invariance under dilatations — and the invariance is exact classically and not a symmetry of the world, since the proton has a mass.

Quantum mechanically the regularised trace is not zero and is fixed by the same coefficient that governs the running, so the mass is a property of a *state*, not of a term in a Lagrangian — which is exactly why the Lagrangian's parameters do not add up to it. The decomposition, in the standard relativistic normalisation:

| Piece | Value | Share of $m_p$ |
|---|---|---|
| light-quark sigma term $\sigma_{\pi N}$ | $\approx1.466\times10^{-21}$ | $4.8\%$ |
| strange sigma term $\sigma_s$ | $\approx1.301\times10^{-21}$ | $4.3\%$ |
| remainder: gluon field energy and anomaly | $\approx2.786\times10^{-20}$ | $90.9\%$ |

The quark-mass contribution is thus about $9\%$, not $1\%$ — and the difference is informative, since $\sigma_{\pi N}/(m_u+m_d)\approx6.4$ on the chiral inputs ($45/7.0$) or $6.6$ on the $\overline{\mathrm{MS}}$ sum ($45/6.83$), because the matrix element $\langle\bar{q}q\rangle$ is enhanced by the strong field. One per cent, five per cent and nine per cent are all right, answering three different questions about the same proton.

### 3. Why no finite order can produce it

Dimensional transmutation turns the dimensionless coupling into a scale, $\Lambda=\mu\exp[-2\pi/(b_0\alpha_s(\mu))]$ with $b_0=9$ at three flavours, and the analytic structure of that formula is the point: $e^{-c/\alpha_s}$ with $c=2\pi/b_0$ vanishes at $\alpha_s=0$ faster than any power.

The test: imitating the exponential by $\alpha_s^{10}$ needs a coefficient of $1.7\times10^{4}$ at $\alpha_s=0.30$, $3.0\times10^{5}$ at $0.20$, $1.7\times10^{6}$ at $0.15$ and $9.3\times10^{6}$ at $0.10$ — growing without bound as the coupling falls, by a factor of thirty when $\alpha_s$ halves from $0.20$ to $0.10$. That divergence is the definition of an essential singularity, and its consequence is exact: the Taylor series of $e^{-c/\alpha_s}$ about $\alpha_s=0$ is identically zero, so the perturbative expansion of the mass is zero at every order.

The same shows in the scale's instability: at three scales with higher-order couplings $0.45$, $0.30$ and $0.22$ the values $2\pi/(b_0\alpha_s)=1.551$, $2.327$, $3.173$ give $\Lambda=6.929\times10^{-21}$, $6.379\times10^{-21}$ and $5.462\times10^{-21}$ — disagreeing because a $26\%$ excess in the coupling at $3.268\times10^{-20}$ becomes a $49\%$ excess in $\Lambda$, the exponent carrying $1/\alpha_s$.

What this forbids is stated plainly: no calculation at any finite order can produce a proton mass, not because the calculation is hard but because the answer is not in the space of functions finite-order perturbation theory spans. What it does not forbid is a numerical evaluation of the path integral, since the path integral is not an expansion in $\alpha_s$ — that is the lattice, and it is the only route to the number that does not begin by assuming the answer is perturbative.

### 4. The chiral limit is the diagnostic

Sending $m_u,m_d\to0$ at fixed $\Lambda$ gives an exact $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ broken to the diagonal $\mathrm{SU}(2)_V$, hence three massless pions, and the breaking is measured by the Gell-Mann–Oakes–Renner relation $m_\pi^2f_\pi^2=-(m_u+m_d)\langle\bar{q}q\rangle$; with $m_\pi=4.562\times10^{-21}$, $f_\pi=3.006\times10^{-21}$ and the quark masses it gives $(-\langle\bar{q}q\rangle)^{1/3}=9.372\times10^{-21}$ — the standard range, and the consistency the relation expresses.

The nucleon moves almost not at all: $m_N(m_\pi\to0)\approx2.876\times10^{-20}$, about $6\%$ below the physical $3.079\times10^{-20}$, while the pion moves from $4.583\times10^{-21}$ to zero. Feynman–Hellmann makes the movement an identity, $m_N(m_\pi)-m_N(0)=\int_0^{m_\pi^2}\sigma_{\pi N}(m'^2)dm'^2/m'^2=\sigma_{\pi N}$, so a movement of $2.016\times10^{-21}$ says $\sigma_{\pi N}\approx2.016\times10^{-21}$ — not the $1.466\times10^{-21}$ of the mass table, the two being extracted by different routes from overlapping data.

This is the right diagnostic because a bound state whose mass vanished in the chiral limit would be a Goldstone boson, one whose mass did not move would be decoupled from the breaking, and the nucleon is neither. And the two limits must not be confused: $m_q\to0$ at fixed $\Lambda$ makes the pion massless, while $\Lambda\to0$ at fixed $m_q$ is the trivial theory and makes everything massless.

### 5. One route predicts; the others do not

One computation predicts the mass from first principles, one model predicts it approximately, one framework interpolates and cannot predict, and one construction assumes it: lattice QCD gives $3.061\times10^{-20}$ to $\sim1\%$ with one dimensionful scale and the quark-mass ratios; the Skyrme model gives $\sim3.666\times10^{-20}$–$4.216\times10^{-20}$, $20$–$40\%$ high, from $f_\pi$, $e$ and $N_c$; chiral effective theory bridges simulated and physical $m_\pi$ but is fitted; and the constituent model's success is a consistency check on its own bookkeeping.

The lattice wins because it does not truncate the coupling: its approximations are the spacing, the volume and the quark mass, each with a controlled extrapolation and none an expansion in $\alpha_s$ — discretise, Monte Carlo with importance sampling, extrapolate $a\to0$ and $V\to\infty$, extrapolate in the quark masses. Its dimensionless output $m_pa$ needs $a$ fixed by matching some measured dimensionful quantity, and its error budget is about $1\%$ per source — quark-mass ratios and the one scale, spacing, volume ($m_\pi L>4$, under $1\%$), chiral extrapolation, statistics. It reproduces $m_p$ and $m_n$ to about one per cent and the $4.216\times10^{-23}$ splitting — a $0.14\%$ effect — because the two contributions to it are separately computable.

### 6. The spin is a decomposition, not a fact

The angular-momentum sum rule partitions the proton's $\frac12$ as $\frac12=\frac12\delta\Sigma+L_q+J_g$, with $\delta\Sigma=\sum_f(\delta u_f+\delta d_f+\delta s_f)$ the quark-spin fraction, $L_q$ the quark orbital angular momentum and $J_g$ the gluons' total angular momentum.

The numbers at $Q^2\approx3.214\times10^{-39}$: $\delta\Sigma=0.32\pm0.02$ ($32\%$), $J_g\approx0.25$ from DVCS and lattice ($50\%$), $L_q\approx0.09$ by subtraction ($18\%$), summing to $0.50$. The 1988 EMC measurement found $\delta\Sigma=0.12\pm0.09\pm0.14$, consistent with zero; the modern value says quark spin carries about a third.

The decomposition is hard because $L_q$ is not directly measurable — it is a matrix element of an operator whose quark–gluon separation depends on the scheme, and Ji's and Jaffe–Manohar's decompositions attribute different pieces to "orbital" and "spin"; only the sum $\frac12$ is scheme-independent. The axial charges carry the same densities: $g_A=\delta u-\delta d=1.2754$ with $\delta u\approx0.83$, $\delta d\approx-0.45$, $\delta s\approx-0.03$, summing to $0.35$ — consistent with $0.32$ within uncertainty and the different $Q^2$ — and $g_A=1.28$ rather than the constituent value $5/3$ is $23\%$ below it, because the axial charge is renormalised.

The spin analogue of the coupling determination is the Bjorken sum rule, $\int_0^1[g_{1,p}-g_{1,n}]dx=\frac{g_A}{6}[1-\frac{\alpha_s}{\pi}-3.58(\frac{\alpha_s}{\pi})^2-20.2(\frac{\alpha_s}{\pi})^3-\cdots]$, a first moment protected against densities with a purely perturbative coefficient: at the measurement point $Q=5.655\times10^{-20}$ the series sums to $0.867$ and predicts $\Gamma_{p-n,1}=0.184$, against the measured $0.192\pm0.004$ — the difference of $0.008$ being the higher-twist correction of order $\mu_4^2/Q^2$.

### 7. Three grades of "solved"

Numerical — a controlled algorithm reproducing the mass with a stated error — achieved at $\sim1\%$ by the lattice. Structural — the decomposition into terms each computable or measurable — achieved, and it is the informative one, because it says where the mass is: $91\%$ in the gluon field, $9\%$ in the quark mass terms. Analytic — a closed expression in $\Lambda$, $N_c$ and the quark masses — not achieved and not expected, since long-distance QCD has no small parameter, the only known expansions being large $N_c$ (qualitatively right, quantitatively $30\%$ off) and the chiral derivative expansion.

And the structural question the decomposition raises is not closed: the anomaly's matrix element $\langle p|G^2|p\rangle$ is a property of the proton state, which is itself a solution of the theory — so the decomposition is exact and not yet an explanation.

## Five-Sentence Summary

1. The current quark masses account for $0.96\%$ of the proton's $3.067\times10^{-20}$, and the constituent model's success is circular because its mass was defined by dividing the nucleon mass by three.
2. The mass is the matrix element of the trace anomaly, decomposed into $\sigma_{\pi N}$ at $4.8\%$, $\sigma_s$ at $4.3\%$ and $90.9\%$ of gluon field energy.
3. The scale $e^{-2\pi/b_0\alpha_s}$ has an essential singularity, so every order of perturbation theory contributes exactly zero and only the lattice, which does not expand in $\alpha_s$, reaches the number.
4. The chiral limit confirms the picture: the pion goes massless by Gell-Mann–Oakes–Renner while the nucleon moves only $6\%$, which fixes $\sigma_{\pi N}$ through Feynman–Hellmann.
5. The spin is a measured decomposition — $0.32$ from quark spin, $0.25$ from gluons, $0.09$ orbital — and the numerical and structural grades of the bound-state problem are achieved while the analytic grade is not expected.

## One-Sentence Version

The proton's mass is the matrix element of the conformal anomaly, ninety-one per cent gluon field energy, non-perturbative by an essential singularity rather than by difficulty, so it is solved numerically by the lattice and structurally by the decomposition, and analytically not at all.

## What This Simplification Omits

- The introduction's full framing, the neutron–proton splitting's Lagrangian origin, the three-scales table in full, the four-step lattice detail, the lattice error-budget table, the scheme-dependence discussion of the spin decomposition, the ledger of what the framework supplies, the summary, the notation table and the further reading.

Kept: the claim with the full trace decomposition and every symbol; the standing; the $0.96\%$ arithmetic and the $10.7\%$ strange check; the $M_N/3$ Non-Radiality with $156$ and $99.4\%$; the classical tracelessness; the mass-as-matrix-element reading; the three-row decomposition table; the $9\%$-not-$1\%$ point with $6.4$ and $6.6$; dimensional transmutation with $b_0=9$ and the essential singularity; the full implied-coefficient series; the identically-zero Taylor series and the exact consequence; the three $\Lambda$ values with $26\%$ and $49\%$; what is and is not forbidden; GMO with all inputs and the $9.372\times10^{-21}$; the chiral-limit nucleon mass, the $6\%$, the $2.016\times10^{-21}$ and the Feynman–Hellmann identity; the two-limits warning; the four-route comparison; the lattice's four steps, scale fixing, error budget, one per cent and the $4.216\times10^{-23}$ splitting; the spin sum rule with all three shares, the EMC value, the scheme dependence and the axial charges; the Bjorken sum rule with its coefficient and the $0.184$ against $0.192\pm0.004$; and the three grades with $91\%$, $9\%$, $30\%$ and the closing caveat.
