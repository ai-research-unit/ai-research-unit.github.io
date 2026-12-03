# __The Free Fluid's Vector Chart: Vorticity, Stress and the Absent Source (simplified)__

----> <a href="../articles_physics/the-free-fluids-vector-chart-vorticity-stress-and-the-absent-source.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Proca field is a density times a velocity. The vorticity is the field strength, the stress is the Proca
stress, and the source is zero because the charge is zero.

## The Load-Bearing Ideas

### 1. The Proca fluid

$$
A_\mu=\varrho\,u_\mu,\qquad u_\mu u_\mu=-1 .
$$

The density is the modulus; the velocity is the direction.

### 2. The vorticity

$$
\omega_{\mu\nu}=\partial_\mu u_\nu-\partial_\nu u_\mu .
$$

### 3. The field strength

$$
F_{\mu\nu}=\varrho\,\omega_{\mu\nu}
+u_\nu\partial_\mu\varrho-u_\mu\partial_\nu\varrho .
$$

For constant density, $F_{\mu\nu}=\varrho\,\omega_{\mu\nu}$.

### 4. The stress

$$
T_{\mu\nu}=(\epsilon+p)u_\mu u_\nu-p\,\eta_{\mu\nu}+\text{shear},
$$

with $\epsilon=\tfrac12(E^2+B^2+M^2\varrho^2)$ and $p=\tfrac16(E^2+B^2-M^2\varrho^2)$.

### 5. The Euler equation

$$
u_\mu\partial_\mu u_\nu=0 .
$$

The flow is free; the acceleration is zero.

### 6. No source

The display's Lorentz force is $f_\nu=qF_{\nu\mu}u_\mu$. The free layer has $q=0$, so the force is zero.

### 7. The limits

The massless limit fails at the null field; the massive limit is the Proca chart; the non-relativistic limit is the
magnetohydrodynamic chart.

### 8. The ledger

| column | the vector chart |
|---|---|
| decomposition | $A_\mu=\varrho u_\mu$ |
| vorticity | $F_{\mu\nu}/\varrho$ |
| stress | the Proca stress |
| source | zero |
| singular point | the null field |

## What the Article Does Not Do

It does not add a source or a vortex line; the free vector has neither.

## The Checks

The decomposition check: the modulus. The vorticity check: the field strength. The stress check: conserved. The Euler
check: free. The source check: zero.

## The Bottom Line

One density, one velocity, one vorticity, no source.
