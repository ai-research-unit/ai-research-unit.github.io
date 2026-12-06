# __The Thermodynamics of the Massless-Scalar Case: A Radiation-Like Sixteen and No Trace Bath (simplified)__

----> <a href="../articles_physics/the-thermodynamics-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One bath, $g_{*}=60$, $w=\tfrac13$ exactly, with no gap and no crossover. The one-loop masses make
sixteen thresholds, so the condensation is a staircase at $T\sim\phi_{*}$ — and $\phi_{*}$ is the loop's output, not
an input.

## The Load-Bearing Ideas

### 1. The count

| species | states | mass at tree level | mass at the minimum |
|---|---|---|---|
| connections | $30$ | $0$ | $0$ at the identity, $g_{4}v$ otherwise |
| scalars | $16$ | $0$ | $\sqrt{h_{i}^{\mathrm{eff}}}\,\phi_{*}$ |
| Weyl fields | $16$ | $0$ | $\phi_{*}(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}}_{*})$ |

$$
g_{*}=30+16+\tfrac78\cdot16=60 .
$$

The menu's $64$ is an erratum. The count equals the sibling's high-temperature value, because no field moved; what
differs is that here it never drops, since nothing has a mass to drop below.

### 2. One bath

Every scalar has $\omega=\lvert\mathbf k\rvert$, so every weight is $e^{-\beta\lvert\mathbf k\rvert}$: nothing to
equilibrate against anything, and the sibling's slow $\lambda_{3}^{2}$-suppressed exchange is absent. The bath
equilibrates at the radiation rate $\propto\lambda^{2}T$.

### 3. Exact radiation

$$
\rho=\frac{\pi^{2}}{30}\,g_{*}T^{4},\qquad p=\frac{\rho}{3},\qquad \rho-3p=0 .
$$

Not asymptotically: exactly. That is the finite-temperature form of the vanishing classical trace. The vacuum
energy is $-\tfrac12A\phi_{*}^{4}$: negative and loop-generated, so setting it to zero by hand would discard the
case's scale.

### 4. The staircase

Below condensation the masses $m_{i}=\sqrt{h_{i}^{\mathrm{eff}}}\,\phi_{*}$ give sixteen thresholds spread over the
Hessian's spectrum:

$$
g_{*}(T)=\sum_{\text{light}}g_{i}\,f\!\left(\frac{m_{i}}{T}\right),\qquad w\to0 ,
$$

with $f\to1$ above a threshold and $f\simeq(m/T)^{2}e^{-m/T}$ below. The transition is barrier-less (the symmetric
point is a local maximum at one loop), so the order parameter moves continuously: no latent heat at leading order.
The released energy is $\tfrac12A\phi_{*}^{4}$, a fraction $\approx15A/\pi^{2}$ of the bath's energy at
$T\sim\phi_{*}$ — not a small perturbation.

### 5. No $T_{c}$ from the action

The crossover is at $T\sim\phi_{*}$ and $\phi_{*}$ is the transmutation's output. A treatment that takes $T_{c}$ as
an input has imported the scale the case exists to generate.

## What This Simplification Omits

- The checks list, the notation table, the spinodal and latent-heat discussion beyond the one line, the Debye and
  daisy corrections, and further reading.

Kept: the count with the erratum; the single bath; the exact radiation EOS and the vacuum energy; the sixteen-tread
staircase with its released fraction; and the refusal of an input $T_{c}$.
