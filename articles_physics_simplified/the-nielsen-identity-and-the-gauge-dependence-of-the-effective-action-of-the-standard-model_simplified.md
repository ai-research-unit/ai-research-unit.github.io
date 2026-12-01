# __The Nielsen Identity and the Gauge Dependence of the Effective Action of the Standard Model (simplified)__

----> <a href="../articles_physics/the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** $\Gamma$ is gauge-dependent because the fixing is, and here the dependence has four parameters. The Nielsen identity confines it to the equation of motion, so the potential's value at its minimum is invariant while the location and the curvature move; the physical parameters escape the dependence because they are read from poles and cross sections, and the cost is that the potential's value is its only gauge-invariant reading.

## The Load-Bearing Ideas

### 1. The identity

$$
\zeta\frac{\partial\Gamma}{\partial\zeta}=\mathcal{F}[\phi_{c}]\,\frac{\delta\Gamma}{\delta\phi_{c}} .
$$

The right side is the equation of motion, so the gauge dependence lives only where the action is not stationary. At a stationary point it vanishes, and the potential's depth is gauge-independent. It is a Ward identity — the derivative of the Slavnov–Taylor one with respect to the gauge parameter — and it fails for a truncated $\Gamma$ at the truncation order.

Why it holds at all: the fixing is not gauge-invariant, the fixed action is not either, and the parameter's derivative of the resulting $\Gamma$ is a variation of the fixing functional — so the identity is the Slavnov–Taylor identity differentiated with respect to that parameter, not a new theorem. What it does not say is as important: $\Gamma$ is not gauge-independent, the location is not, and a truncation that drops a term not proportional to the equation of motion breaks the identity at its own order.

### 2. Value against location

$$
\frac{d}{d\zeta}V_{\mathrm{eff}}\bigl(\phi_{*}(\zeta);\zeta\bigr)
=\underbrace{\frac{\partial V_{\mathrm{eff}}}{\partial\zeta}\Big|_{\phi_{*}}}_{0\ \text{by the identity}}
+\underbrace{\frac{\partial V_{\mathrm{eff}}}{\partial\phi_{c}}\Big|_{\phi_{*}}}_{0\ \text{by stationarity}}\frac{d\phi_{*}}{d\zeta}=0 .
$$

The value is invariant, the location is not, and the curvature inherits the location's dependence. So the vacuum energy is physical, $v$ and $m_{h}^{2}$ computed from a truncated potential are not — and the $\zeta$-variation is the truncation's error bar.

The pair is not a paradox, and one line shows it: $V(\phi;\zeta)=\tfrac12(\phi-\zeta)^{2}$ has value zero at every $\zeta$ and location $\zeta$. The gauge-dependent potential is that example with a physical reading attached to the value and none to the location. Three consequences follow in the order a computation meets them: the vacuum energy is physical and so is a gauge-independent number in this phase; $v$ is not, so a truncated computation of $v$ must report the $\zeta$ it used and the size of the variation; and $m_{h}^{2}=V_{\mathrm{eff}}''$ inherits the location's dependence, while the pole mass — read from the propagator — does not.

### 3. Why there are four parameters

One per factor of the group, with the neutral sector able to carry its own; the corpus's one common $\zeta$ is the diagonal of a four-dimensional space, and the identity holds in each direction. The strong sector's parameter is independent of the electroweak ones.

The count is one per simple or Abelian factor, with the neutral sector able to carry its own: three for the electroweak factor and one for the strong sector, or a single common $\zeta$ which is the diagonal of that four-dimensional space. The identity holds in each direction, and the directions do not commute in their effect on $\Gamma$ — which is why varying a common $\zeta$ is a statement about the diagonal and not about the space.

### 4. The mechanism at one loop

Only three masses move with $\zeta$: the Goldstone's and the ghost's ($\zeta M^{2}$) and the vector's longitudinal part. The $\zeta$-derivative of $V_{1}$ is a sum over those three, and the logarithms cancel only after the sum is written as $\partial V_{1}/\partial h$ times a coefficient — because each $m_{i}^{2}\propto h^{2}$.

At a truncation the cancellation is only up to the truncation's error, and that is why the $\zeta$-variation is an error bar. **The identity names which three fields to differentiate.**

The arithmetic is worth keeping: $\partial m_{\xi}^{2}/\partial\zeta=\partial m_{c}^{2}/\partial\zeta=M^{2}$, the ghost's loop enters with a minus from the Berezin measure, and the vector's longitudinal part enters with the coefficient that makes the three combine. The three masses are not equal — the Goldstone's and the ghost's are $\zeta M^{2}$, the transverse vector's is $M^{2}$ — so the logarithms do not cancel term by term; they cancel because each $m_{i}^{2}\propto h^{2}$, so the sum is $\partial V_{1}/\partial h$ times a coefficient.

### 5. Why the nineteen parameters escape

They are not read from the potential's coefficients. Couplings come from cross sections, masses from poles, angles from asymmetries — and the $\zeta$-dependence cancels in the amplitude between the longitudinal vector, the Goldstone and the ghost. The cost: the potential's coefficients are bookkeeping at a truncation order, and the only gauge-invariant reading of the potential is its value at the minimum.

Three readings follow and they are the section's point. Couplings come from cross sections, masses from poles, angles from asymmetries — none of them from a coefficient of $V_{\mathrm{eff}}$ at a truncation order. The $\zeta$-dependence cancels in an amplitude between the longitudinal vector, the Goldstone and the ghost. And what does not cancel is a diagnostic rather than an error: a quantity that moves with $\zeta$ by more than the truncation error is a quantity the truncation does not support.

### 6. The background-field trade

| | ordinary $\Gamma$ | background-field $\Gamma$ |
|---|---|---|
| gauge dependence | controlled by Nielsen | absent by construction |
| good for | the vacuum's depth, the tower | beta functions, anomalous dimensions |
| identity | Nielsen | $Z_{g}=Z_{B}^{-1/2}$ |

The mistake the article prevents: using one and quoting the other's invariance.

## What to Remember

$\zeta\,\partial_{\zeta}\Gamma\propto\delta\Gamma/\delta\phi_{c}$; the depth is invariant, the location is not; observables are invariant, coefficients are not; and the background field buys invariance by changing which object is being computed.
