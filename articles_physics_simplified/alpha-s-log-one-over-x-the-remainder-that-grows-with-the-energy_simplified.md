# __$\alpha_s\ln(1/x)$: The Remainder That Grows With the Energy__ (simplified)

----> <a href="../articles_physics/alpha-s-log-one-over-x-the-remainder-that-grows-with-the-energy.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Corner 4, coordinate $\varepsilon_{\mathrm{ad}}=\lambda/(2\pi L)\to0$, produces a logarithm $\ln(1/x)$ that multiplies the one-loop coefficient: the expansion is in $\alpha_s\ln(1/x)$, not in $\alpha_s$. At $x=10^{-4}$ the product is $1.09$, greater than one, so the remainder outgrows the leading term; the crossing is at $x=2.1\times10^{-4}$, and the leading-log resummation gives a growth of about $200$.

$$
\boxed{\;\alpha_s\ln\frac1x=0.1179\times9.21=1.09\ \text{at }x=10^{-4};\qquad
\alpha_s\ln\frac1x=1\ \text{at }x=2.1\times10^{-4}\;}
$$

## The Corner in Brief

| item | answer |
|---|---|
| corner | 4, the short-wavelength limit |
| coordinate | $\varepsilon_{\mathrm{ad}}=\lambda/(2\pi L)\to0$ |
| term exploited | the one-loop kernel's weight times $\ln(1/x)$ |
| number printed | $1.09$ at $x=10^{-4}$; crossing $x=2.1\times10^{-4}$ |
| refused | fixed order at small $x$, a small coupling that is not small |

## The Load-Bearing Ideas

### 1. The coefficient's logarithm
The one-loop weight multiplies $\alpha_s$ and $\ln(1/x)$. The correction's size is the product, not the coupling.

### 2. Why the logarithm appears
Soft and collinear emission both grow logarithmically with $1/x$; the coefficient counts the growth per logarithm.

### 3. The remainder grows
The $n$-th term carries $(\alpha_s\ln(1/x))^n/n!$. When the product exceeds one, terms grow before they shrink and the remainder is larger than the leading term.

### 4. The terms at $x=10^{-4}$
$1.09$, then $0.59$, then $0.21$: they fall slowly, and the first is bigger than one.

### 5. The crossing
$1/0.1179=8.48$, so $x=e^{-8.48}=2.08\times10^{-4}$. Below it, fixed order is not an expansion.

### 6. The resummation
$\exp(2\sqrt{(4\alpha_sN_c/\pi)\ln(1/x)})$: with $\alpha_s\approx0.2$ at the small-$x$ scale, $4N_c\alpha_s/\pi=0.764$, times $9.21$ is $7.04$, the square root is $2.65$, twice it is $5.31$, $e^{5.31}=202$.

### 7. What the growth is not
It is the growth of the cross section's logarithm, not of a particle number, and it is not a prediction at $x\to0$ where its own coupling is large.

### 8. What the corner refuses
Fixed order below the crossing, the reading of $\alpha_s$ as small when the product is not, and the resummation's continuation past its validity.

### 9. Where the expansion stops
The ladder's $n$-th rung carries $(\alpha_s\ln(1/x))^n/n!$, so at $x=10^{-4}$ the terms are $1$, $1.09$ and $0.59$: the
series stops improving at the second term. The boundary is $\alpha_s\ln(1/x)=1$, which is the energy at which the corner
stops being a corner and becomes a resummation.

## Five-Sentence Summary

1. In corner 4 the expansion parameter is $\alpha_s\ln(1/x)$, not $\alpha_s$.
2. At $x=10^{-4}$ the product is $1.09$: the remainder exceeds the leading term.
3. The crossing is at $x=2.1\times10^{-4}$, below which fixed order fails.
4. The leading-log resummation grows by about $200$ over four decades.
5. The corner refuses fixed order, the small-coupling reading, and the resummation's overextension.

## One-Sentence Version

The short-wavelength corner's one-loop coefficient multiplies $\ln(1/x)$ into a product that passes one at $x=2.1\times10^{-4}$, so the remainder grows with the energy and only a resummation survives.

## What This Simplification Omits

- The one-loop coefficient's derivation, the particular cases, the six-item checks, the notation table and the further reading.

Kept: the product as the expansion parameter; the growth's origin; the terms' sizes; the crossing; the resummation's size; and the refusals.
