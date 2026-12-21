# __The Running of the Charge: The Thresholds and the Piecewise Coupling (simplified)__


----> <a href="../articles_physics/the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The $\beta$ function integrates to $1/\alpha_u$ linear in $\ln\mu$, with slope $-\frac{2}{3\pi}\sum_fQ_f^{2}$ over the species lighter than the scale; each threshold bends the line and the coupling is piecewise, running from $\alpha_u^{-1}(0)=861.023$ to $\alpha_u^{-1}(m_Z)=803.946$:

$$
\boxed{\;
\alpha_u^{-1}(\mu)=\alpha_u^{-1}(\mu_0)
-\frac{2}{3\pi}\sum_{f:\,m_f<\imath}Q_f^{2}\ln\frac{\mu}{m_f},
\qquad
\alpha_u^{-1}(0)=861.023,\quad
\alpha_u^{-1}(m_Z)=803.946
\;}
$$

## The Load-Bearing Ideas

### 1. The solution

The $\beta$ function is $\beta(\alpha_u)=\frac{2}{3\pi}\sum_fQ_f^{2}\,\alpha_u^{2}$, so

$$
\frac{1}{\alpha_u(\mu)}=\frac{1}{\alpha_u(\mu_0)}
-\frac{2}{3\pi}\sum_fQ_f^{2}\ln\frac{\mu}{\mu_0},
\qquad
\frac{\mathrm d(1/\alpha_u)}{\mathrm d\ln\mu}
=-\frac{1}{\alpha_u^{2}}\frac{\mathrm d\alpha_u}{\mathrm d\ln\mu}
=-\frac{2}{3\pi}\sum_fQ_f^{2}.
$$

The coefficient comes from the polarisation: its finite part is $\Sigma(k^{2})=\frac{2\pi\alpha_u}{3\pi}(\ln(k^{2}/m^{2})-\frac53)$ at large $k^{2}$, the renormalised charge is the propagator's residue at zero momentum, and the residue's scale dependence is the logarithm's derivative. One unit-charge species contributes $\frac{2}{3\pi}$ to $\beta/\alpha_u^{2}$; the factor two is what distinguishes the self-energy's $\frac{2\pi\alpha_u}{3\pi}$ from the running's $\frac{4\pi\alpha_u}{3\pi}$, and it is the same factor in every abelian calculation. Since the right-hand side is constant between thresholds, the derivative integrates to a straight line. The linearity is the one-loop approximation's; a two-loop term adds $\ln\ln\mu$, smaller by one power of $2\pi\alpha_u$, so a line between two scales is good to the per-mille. The inverse decreases, so $2\pi\alpha_u$ grows with the scale: screening, the same sign as the polarisation's positive spectral density, which screens at long distance and anti-screens at short, making the short-distance charge larger. The sign is a prediction, not a convention: the opposite sign would need a negative spectral density.

### 2. The species and their charges

Each species contributes only above its mass, because below it the loop is integrated out into a local coefficient; the criterion is not "the species exists" but "the scale can resolve its loop". The nine charged species are

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| species | mass | $Q_f$ | $Q_f^{2}$ |
|---|---|---|---|
| $e$ | $1.6698\times10^{-23}$ | $-1$ | $1$ |
| $\mu$ | $3.4526\times10^{-21}$ | $-1$ | $1$ |
| $\tau$ | $5.8066\times10^{-20}$ | $-1$ | $1$ |
| $u$ | $\sim7.1888\times10^{-23}$ | $+\tfrac23$ | $\tfrac49$ |
| $d$ | $\sim1.5358\times10^{-22}$ | $-\tfrac13$ | $\tfrac19$ |
| $s$ | $\sim3.0389\times10^{-21}$ | $-\tfrac13$ | $\tfrac19$ |
| $c$ | $4.1499\times10^{-20}$ | $+\tfrac23$ | $\tfrac49$ |
| $b$ | $1.3659\times10^{-19}$ | $-\tfrac13$ | $\tfrac19$ |
| $t$ | $5.6432\times10^{-18}$ | $+\tfrac23$ | $\tfrac49$ |

Their squared charges sum to $3+3\cdot\tfrac49+3\cdot\tfrac19=3+\tfrac43+\tfrac13=\tfrac{14}{3}$, the number the census article computes from the charge matrix. The slope is that sum times $\frac{2}{3\pi}$, and the sum is scale-independent only when every species is active, which happens only above the top.

### 3. The thresholds and the staircase

The slope changes at every $2m_f$, and the coupling is continuous across the changes up to matching corrections. In units of $\frac{2}{3\pi}$ the slope is the active charge sum:

| range | active species | $\sum Q_f^{2}$ | slope magnitude |
|---|---|---|---|
| $\mu<m_e$ | none | $0$ | $0$ |
| $m_e<\mu<m_\mu$ | $e$ | $1$ | $0.212$ |
| $m_\mu<\mu<m_\tau$ | $e,\mu$ | $2$ | $0.424$ |
| $m_\tau<\mu<m_t$ | the eight below the top | $\tfrac{38}{9}=4.22$ | $0.896$ |
| $\mu>m_t$ | all nine | $\tfrac{14}{3}=4.67$ | $0.990$ |

The line steepens at every step, each species adding its $Q_f^{2}$ and none removed. The light quarks' thresholds sit where the perturbative treatment of the strong interaction fails, so the table lumps them: nine steps exist but only these four are clean. At a threshold the heavy species is removed and its effect put into the coupling's finite part, so that the two descriptions agree:

$$
\frac{1}{\alpha_{\text{light}}(m_f)}
=\frac{1}{\alpha_{\text{heavy}}(m_f)}+\delta_f,
\qquad
\delta_f=-\frac{2}{3\pi}Q_f^{2}\ln\frac{m_f}{\mu_{\text{ref}}}+\cdots,
$$

the matching constant being the finite part the removed logarithm leaves behind; the ellipsis covers the two-loop and scheme-dependent pieces.

### 4. The values and the arithmetic

$\alpha_u^{-1}(0)=861.022\,576$ from the atomic measurements and $\alpha_u^{-1}(m_Z)=803.946(9)$ from the electroweak fit: a difference of about nine over fourteen orders of magnitude. The conventional split is the article's one arithmetic check:

| source | $\Delta(2\pi\alpha_u)$ | contribution to $\alpha_u^{-1}$ |
|---|---|---|
| leptons | $0.03142$ | $4.31$ |
| hadrons | $0.02766$ | $3.79$ |
| top | $-0.00006$ | $-0.01$ |
| sum | $0.05902$ | $8.09$ |

The fractions give $8.09$ and the endpoints need $9.09$; the per-species logarithms give leptons $4.84$ (electron $2.57$, muon $1.43$, tau $0.84$) and hadrons $4.25$, summing to $9.09$ with no residual, and that is the split the formula produces:

$$
\alpha_u^{-1}(m_Z)=861.023-9.09=803.934 .
$$

Between the charm and the $Z$ the light quarks contribute an input, a measured dispersion integral, whose error fills the $(9)$ in $803.946(9)$. The prediction and the fit agree, testing the charge table: a missed species would show as a wrong slope, most cleanly between the muon and the charm.

### 5. The pole and the scheme

Setting $1/\alpha_u(\mu)=0$ gives

$$
\mu=\mu_0\exp\frac{3\pi}{4\pi\alpha_u(\mu_0)\sum_fQ_f^{2}} .
$$

For one unit-charge fermion, $3\pi\times861.023/2=645.8$ and $645.8/\ln10=280.5$, so the pole is at $e^{645.8}=10^{280.5}$ times the reference scale. The number is not a prediction but a statement that the one-loop formula cannot be trusted there: the coupling becomes strong before the pole and the expansion fails, so the zero is where the formula's error is infinite. It depends on $1/\sum Q^{2}$, moving down as species are added, and on the scheme through the two-loop coefficient it omits — a bookmark for where perturbation theory stops. The formula is in a mass-independent scheme with decoupling at the thresholds: the one-loop coefficient $\frac{2}{3\pi}\sum Q^{2}$ is scheme-independent, while the two-loop coefficient and the matching constants $\delta_f$ are not, so a scheme change shifts the intercept between thresholds and leaves the slope. What is invariant is the relation between two scales at one loop: $\alpha_u^{-1}(\mu_2)-\alpha_u^{-1}(\mu_1)$ is fixed by the species between them, and no scheme can change it at leading order.

### 6. The direction of the running

$\beta(\alpha_u)=\frac{2}{3\pi}\sum Q^{2}\alpha_u^{2}$ is positive, so $2\pi\alpha_u$ grows with the scale and $\alpha_u^{-1}$ falls: every matter loop screens, and the short-distance charge is larger than the long-distance one. The $\frac{2}{3}$ is the fermion loop's trace — the polarisation's $\frac{2\pi\alpha_u}{3\pi}$ times the two powers of the coupling that $\beta$'s definition adds — and a charged scalar contributes a quarter of it, $\frac{1}{6\pi}$, with the same sign. Nothing in the category antiscreens: antiscreening needs a loop that carries the charge it corrects, the abelian structure constant is zero, and the three-gauge vertex therefore does not exist.

The non-abelian coefficient is the same calculation with one term added: in the normalisation $\beta(g)=-b_0g^{3}/(16\pi^{2})$, $b_0=\frac{11}{3}C_{\mathrm A}-\frac43T_{\mathrm R}n_f=11-\frac{10}{3}=7.67$ at $n_f=5$, $C_{\mathrm A}=3$ and $T_{\mathrm R}=\frac12$, positive, hence asymptotic freedom. The abelian coefficient has no $C_{\mathrm A}$ term, so the matter term survives alone and enters with the opposite sign, which is why QED's line has the opposite slope to QCD's; $C_{\mathrm A}=0$ is the whole difference. A charged vector boson is the one species that would contribute with the opposite sign; the category has none, since the vector is neutral by the census rule, so adding fermions or scalars only steepens the positive coefficient and lowers the Landau pole. The sign is a property of the field content, not of the approximation.

## What the Article Does Not Claim

- It does not compute the hadronic piece, which is an input and the dominant uncertainty.
- It does not go beyond one loop: it integrates the coefficient the regulator slot fixed.
- It does not treat the Landau pole as a physical scale, only as where the expansion stops.
- It does not print a scheme's intermediate values, only the slope and the two-scale relation.

## Five-Sentence Summary

1. The $\beta$ function $\frac{2}{3\pi}\sum_fQ_f^{2}\alpha_u^{2}$ integrates to $1/\alpha_u$ linear in $\ln\mu$, with the constant slope $-\frac{2}{3\pi}\sum_fQ_f^{2}$.
2. Each species contributes above its threshold, the active squared charges summing to $\tfrac{14}{3}$ when all nine are active.
3. The staircase changes the slope $0\to0.212\to0.424\to0.896\to0.990$, with matching constants keeping the coupling continuous.
4. The values run from $861.023$ to $803.946$; the per-species logarithms sum to $9.09$ and $861.023-9.09=803.934$.
5. The Landau pole at $e^{645.8}=10^{280.5}$ times the reference scale is the expansion's artefact, and the one-loop two-scale relation is scheme-independent.

## One-Sentence Version

Integrating the one-loop $\beta$ function gives $1/\alpha_u$ as a straight line in $\ln\mu$ with slope $-\frac{2}{3\pi}\sum_fQ_f^{2}$ over the active species, bent at each threshold and running from $861.023$ to $803.946$, with the Landau pole only a bookmark for where perturbation theory fails.

## What This Simplification Omits

- The conventions preamble (metric with four $+1$, weight $\varepsilon=(1,-1,-1,-1)$, $e^{2}=\alpha_u=1/861.023$, the angle $2\pi\,S$, the zero-momentum definition and mass-independent scheme), the checks list, the summary, the notation table and the further reading.

Kept: the $\beta$ function, the solution and its derivative; the coefficient's origin in the polarisation's $\frac{2\pi\alpha_u}{3\pi}$ with the factor two; the linearity, two-loop bend and sign argument; the nine-species table and the $\tfrac{14}{3}$ sum; the four-row staircase with its slopes and the $\delta_f$ matching relation; the values, the step table, the $0.05902$ fractions, the $4.84+4.25=9.09$ logarithms, the $803.934$ endpoint and the hadronic uncertainty; the pole formula and the $645.8$, $10^{280.5}$ numbers with the scheme-invariance statement; and the direction of the running with the screening argument and the $C_{\mathrm A}$ contrast.
