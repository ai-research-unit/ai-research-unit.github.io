# __The Free Thermal Field: The Matsubara Modes and the Thermal Propagator (simplified)__

----> <a href="../articles_physics/the-free-thermal-field-the-matsubara-modes-and-the-thermal-propagator.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free field at finite temperature is computed in imaginary time. The time is compact, the fields are
periodic or antiperiodic, the Matsubara frequencies are the discrete modes, and the thermal propagator is the Euclidean
inverse.

## The Load-Bearing Ideas

### 1. The imaginary time

$$
\tau\in[0,\beta),\qquad
Z=\int\mathcal D\phi\,e^{-S_E[\phi]}.
$$

The boson is periodic and the fermion antiperiodic.

### 2. The Matsubara frequencies

$$
\omega_n=\frac{2\pi n}{\beta}\ \text{(bosons)},\qquad
\omega_n=\frac{(2n+1)\pi}{\beta}\ \text{(fermions)}.
$$

### 3. The thermal propagator

$$
\Delta(\omega_n,\mathbf k)=\frac{1}{\omega_n^2+\mathbf k^2+m^2}.
$$

### 4. The free energy

$$
\ln Z=-\sum_{\mathbf k}\left[\frac{\beta E_{\mathbf k}}{2}
+\ln\left(1-e^{-\beta E_{\mathbf k}}\right)\right].
$$

The first term is the zero-point energy; the second is the thermal part.

### 5. The KMS periodicity

$$
\Delta(\tau+\beta,\mathbf k)=\pm\Delta(\tau,\mathbf k).
$$

### 6. The continuation

$$
\Delta(t)=-i\,\Delta(\tau\to it).
$$

The continuation gives the real-time propagator.

### 7. The case tree

The bosonic and fermionic Matsubara modes are the two statistics; the four leaves have their own thermal
propagators.

### 8. The ledger

| column | the free thermal field |
|---|---|
| time | imaginary, compact |
| modes | Matsubara |
| propagator | Euclidean inverse |
| free energy | Gaussian integral |
| self-energy | zero |

## What the Article Does Not Do

It does not add an interaction; the propagator is the free one. It does not compute a phase transition.

## The Checks

The periodicity check: periodic or antiperiodic. The frequency check: even or odd. The propagator check: the pole. The
free-energy check: the Gaussian integral. The continuation check: the KMS condition.

## The Bottom Line

One compact time, one Matsubara sum, one thermal propagator.
