# __The Lamb Log: $2\pi\alpha_u\log(m/\Delta E)$, the Scaling $(2\pi Z\alpha_u)^5$ and the Beta Inherited Unchanged__ (simplified)

----> <a href="../articles_physics/the-lamb-log-the-scaling-z-alpha-to-the-fifth-and-the-beta-inherited-unchanged.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Lamb shift scales as $(2\pi Z\alpha_u)^{5}m_e$ with a coefficient containing $\ln(1/(2\pi\alpha_u)^{2})=9.84$; the reduction moves the logarithm's argument from $m_e/\mu$ to $m_e/\Delta E$ and leaves the running charge's coefficient $b=\frac{2}{3\pi}\sum_fQ_f^{2}$ unchanged.


We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.
$$
\boxed{\;
\Delta E_{\mathrm{Lamb}}=C\,(2\pi Z\alpha_u)^{5}m_e\ln\frac{1}{(2\pi\alpha_u)^{2}},
\qquad
\ln\frac{1}{(2\pi\alpha_u)^{2}}=9.84,
\qquad
C\simeq0.042,
\qquad
\frac{\mathrm d(2\pi\alpha_u)}{\mathrm d\ln\mu}=b\,(2\pi\alpha_u)^{2}
\;}
$$

## The Load-Bearing Ideas

### 1. Two scales in one diagram

The vertex loop runs from the atomic scale to the electron mass: above the electron mass the electron is not non-relativistic, and below the atomic scale the external momentum is no longer small compared with the loop momentum. The momentum integral therefore produces the logarithm of the ratio, and the ratio is $m_e/((2\pi\alpha_u)^{2}m_e)=1/(2\pi\alpha_u)^{2}$.

$$
\ln\frac{1}{(2\pi\alpha_u)^{2}}=\ln(137.036^{2})=9.84,
\qquad
(2\pi Z\alpha_u)^{2}m_e=8.8880\times10^{-28}\ \text{is the atomic scale}.
$$

This is the largest logarithm in atomic physics, and it is why a one-loop effect becomes a $10^{-34}$ effect.

### 2. The scaling

$(2\pi Z\alpha_u)^{5}=$ one power of $2\pi\alpha_u$ (the loop) times $(2\pi Z\alpha_u)^{4}$ (the relativistic structure, the wavefunction at the origin squared). So the Lamb shift is two orders in $2\pi\alpha_u$ below the fine structure, and one order times the logarithm below it. The scale is $(2\pi Z\alpha_u)^{5}m_e=1.3801\times10^{-34}$.

**The two bookkeepings.** For hydrogen $Z=1$ and $(2\pi Z\alpha_u)^{5}=(2\pi\alpha_u)^{5}$; the same shift is often written $2\pi\alpha_u(2\pi Z\alpha_u)^{4}m_e$, which coincides at $Z=1$. For general $Z$ the two differ by one power: $Z^{5}$ against $Z^{4}$. The article uses $(2\pi Z\alpha_u)^{5}$ and states the coincidence.

### 3. The coefficient

The one-loop calculation gives a rational number times $1/\pi$ in front of the logarithm. The article quotes the combination the measurement fixes:

$$
C=\frac{5.7011\times10^{-35}}{1.3801\times10^{-34}\times9.84}=\frac{0.413}{9.84}=0.042,
$$

and does not decompose it into rational part and $1/\pi$, because that decomposition is scheme-dependent at the level of the finite pieces while the product is not. Without the logarithm the coefficient would have to be $0.413$, ten times any rational number times $1/\pi$ the calculation produces: the logarithm is load-bearing, not decorative.

### 4. The inherited beta

$$
\beta(2\pi\alpha_u)=b(2\pi\alpha_u)^{2},
\qquad
b=\frac{2}{3\pi}\sum_fQ_f^{2},
\qquad
b(2\pi\alpha_u)^{2}\Big|_{m_e}=1.13\times10^{-5}.
$$

The vertex's ultraviolet logarithm $2\alpha_u\ln(m_e/\mu)$ has its coefficient tied by the Ward identity to the wavefunction renormalisation, whose scale dependence is the same $b$. The reduction moves the argument — $\ln(m_e/\mu)\to\ln(m_e/\Delta E)$ — and not the slope, the sign or the species count. The corner has evaluated the same running between two different scales.

### 5. The series' parameter

The leading-logarithm approximation is the first term of a series in $2\pi\alpha_u\ln(1/(2\pi\alpha_u))=0.036$. That is not negligible: the next-to-leading logarithm is the origin of the $9.1649\times10^{-37}$ remainder of the three-term bookkeeping. The article states the series and does not resum it; the resummation is the renormalisation-group improvement of the bound-state calculation, which the corner does not make.

### 6. Why the fine structure is not a logarithm

The Dirac equation sums the relativistic structure exactly, so the fine structure has no logarithm: it is a $5.3911\times10^{-34}$ effect from $(2\pi Z\alpha_u)^{4}$, while the Lamb shift is a $5.3911\times10^{-35}$ effect from $2\pi\alpha_u(2\pi Z\alpha_u)^{4}\ln(1/(2\pi\alpha_u))$. Their ratio is $1/(2\pi\alpha_u\ln(1/(2\pi\alpha_u)))$, which is the arithmetic of why the Lamb shift was harder to find than the fine structure.

### 7. The power counted

$(2\pi Z\alpha_u)^{5}$ is one power of $2\pi\alpha_u$ for the loop and four for the Coulomb wavefunction's normalisation and the energy's scale. For hydrogen the number is $(2\pi\alpha_u)^{5}m_e$ times a coefficient of order $0.04$ after the logarithm, and the logarithm $\ln(1/(2\pi\alpha_u)^{2})=9.84$ is what makes the effect measurable at all.

## What the Article Does Not Claim

- It does not derive the beta function; the running article does.
- It does not resum the logarithms.
- It does not decompose $C$ into its rational and $1/\pi$ parts.
- It does not claim $(2\pi Z\alpha_u)^{5}$ and $2\pi\alpha_u(2\pi Z\alpha_u)^{4}$ are the same at $Z\neq1$.

## Five-Sentence Summary

1. The Lamb shift's logarithm is the ratio of the electron mass to the atomic scale, $\ln(1/(2\pi\alpha_u)^{2})=9.84$.
2. Its scale is $(2\pi Z\alpha_u)^{5}m_e=1.3801\times10^{-34}$ and its coefficient $C=0.041$.
3. The running charge's coefficient $b=2/(3\pi)\sum Q^{2}$ is inherited unchanged: only the log's argument moves.
4. The series parameter $2\pi\alpha_u\ln(1/(2\pi\alpha_u))=0.036$ is what makes the next-to-leading logarithm the $9.1649\times10^{-37}$ remainder.
5. The fine structure has no logarithm because the Dirac equation sums the relativistic structure exactly.

## One-Sentence Version

The Lamb shift is $2\pi\alpha_u(2\pi Z\alpha_u)^{4}m_e$ times a logarithm of $1/(2\pi\alpha_u)^{2}$ whose slope is the inherited beta coefficient $b=2/(3\pi)\sum Q^{2}$, evaluated between the electron mass and the atomic scale.

## What This Simplification Omits

- The conventions preamble, the three-term bookkeeping it refers back to, the chain's four links, the applications (measurability, fine structure, proton radius), the fifteen-item checks list, the notation table and the further reading.

Kept: the two scales and the logarithm; the scaling and the hydrogen coincidence; the coefficient and its arithmetic; the inherited beta; the series parameter and the remainder; the fine structure's contrast.
