# __The Free Gases: Three Statistics and One Temperature (simplified)__

----> <a href="../articles_physics/the-free-gases-three-statistics-and-one-temperature.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free layer's gas has three statistics and one temperature. The partition function factorises over the
modes, and the equation of state and the entropy are exact.

## The Load-Bearing Ideas

### 1. The partition function

$$
\ln Z=\mp\sum_k\ln\left(1\mp e^{-\beta\omega_k}\right).
$$

The sum is over the free modes; the upper sign is for bosons, the lower for fermions.

### 2. The three statistics

$$
n_k=\frac{1}{e^{\beta\omega_k}-1}\ \text{(Bose)},\qquad
n_k=\frac{1}{e^{\beta(\omega_k-\mu)}+1}\ \text{(Fermi)},\qquad
n_k=e^{-\beta\omega_k}\ \text{(Maxwell–Boltzmann)}.
$$

### 3. One temperature

The free Hamiltonian is a sum, so the thermal state is one exponential and the temperature is one.

### 4. The KMS condition

$$
\langle A(t)B\rangle=\langle BA(t+i\frac{h}{2\pi}\beta)\rangle .
$$

The free field satisfies it; it is the definition of the thermal state.

### 5. The equation of state

For massless bosons,

$$
P=\frac{\pi^2}{90}gT^4,\qquad
\varepsilon_{\mathrm{den}}=\frac{\pi^2}{30}gT^4,\qquad
P=\frac13\varepsilon_{\mathrm{den}} .
$$

### 6. The entropy

$$
S=-\frac{\partial F}{\partial T},\qquad
F=-T\ln Z .
$$

The entropy is exact for the free gas.

### 7. The ledger

| column | the free gas |
|---|---|
| partition function | factorised |
| statistics | three |
| temperature | one |
| equation of state | exact |
| collision term | zero |

### 8. The radius

Inside are the partition function, the statistics and the entropy; outside are the collision term and the transport
equation.

## What the Article Does Not Do

It does not add a collision term or a chemical potential for a conserved charge.

## The Checks

The partition check: factorised. The statistics check: three. The temperature check: one. The KMS check: satisfied.
The equation-of-state check: $P=\varepsilon_{\mathrm{den}}/3$.

## The Bottom Line

Three statistics, one temperature, no collision term.
