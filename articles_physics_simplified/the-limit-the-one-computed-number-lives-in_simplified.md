# __The Limit the One Computed Number Lives In__ (simplified)

----> <a href="../articles_physics/the-limit-the-one-computed-number-lives-in.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The phase's single computed quantum number, $0.0570\lambda_1^{2}$ on $\rho^{4}\ln\rho^{2}$, lives in the homogeneous limit $\partial^{2}/m^{2}\to0$. That limit keeps $V(\rho)$ to all orders and drops only $Z(\rho)$, the field-dependence of the kinetic normalisation. It is not the derivative cut: the cut counts dimension and so keeps $Z(\rho)$, while the homogeneous limit counts derivatives per field and so drops it. Inside the limit the coefficient is exact, because a constant background is exactly the assumption of the Hessian. The limit's error on the coefficient is nowhere stated.

$$
\boxed{\;V_{\mathrm{eff}}(\rho)=V(\rho)+0.0570\,\lambda_1^{2}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}
+O\!\left(\frac{\partial^{2}}{m^{2}}\right),
\qquad
\text{keep }V(\rho)\text{ to all orders},\ \text{drop }Z(\rho)\;}
$$

## The Load-Bearing Ideas

### 1. Two limits, two axes

| | derivative cut | homogeneous limit |
|---|---|---|
| small parameter | $p/\Lambda$ | $\partial^{2}/m^{2}$ |
| counts | mass dimension | derivatives per field |
| keeps | operators of dimension $\le4$ | $V(\rho)$ to all orders |
| drops | operators above dimension four | $Z(\rho)$'s field dependence |

### 2. One limit's kept term is the other's dropped term

$Z(\rho)$ is a dimensionless function multiplying the dimension-four operator $(\partial\rho)^{2}$. The cut counts dimension, so it keeps $Z(\rho)$ in full. The homogeneous limit counts derivatives, so it drops $Z(\rho)$'s field dependence and keeps its value at the background. Neither is a correction to the other.

### 3. What $Z(\rho)$ does

$$
\Gamma[\rho]=\int d^{4}x\left[-V_{\mathrm{eff}}(\rho)+\tfrac12 Z(\rho)(\partial\rho)^{2}
+W(\rho)(\partial\rho)^{4}+\cdots\right].
$$

$Z$ makes the kinetic term non-canonical: the speed of a small fluctuation depends on where the background sits. At a constant background every derivative vanishes; the limit reads the potential there and restores the kinetic term at the next order with $Z$ evaluated at the background.

### 4. The number comes from a Hessian

At $\Xi_{0}=(\rho/2)\mathbb{1}$ the functional determinant is a finite determinant of $M^{2}_{ij}=\partial^{2}V/\partial\chi_{i}\partial\chi_{j}$. The identity commutes with all fifteen generators, so the vector and ghost masses are $\rho$-independent and contribute nothing. The sixteen scalars do:

$$
V_{1}\supset\frac{9}{16\pi^{2}}\lambda_{1}^{2}\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}
=0.0570\,\lambda_{1}^{2}\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}.
$$

The doublet gives $3\lambda^{2}/16\pi^{2}$, so the matrix's coefficient is three times a doublet's at equal coupling.

### 5. Exact inside, unpriced outside

Inside the limit the coefficient is exact: no term of the same order has been dropped. Outside it, $Z(\rho)$ and higher-derivative operators contribute, and the full coefficient is $0.0570\lambda_1^{2}$ plus corrections of order $\partial^{2}/m^{2}$. The corrections' size is not stated.

### 6. The one number whose approximation is not priced

Every other corner prints its remainder: $1.85\%$ for the loop, $25\%$ and a warning for the mean field, $(E/\Lambda)^2$ unpaid for the cut, a bound for the strong-coupling corner. The homogeneous limit prints the number and no remainder.

### 7. What the gap does and does not license

It does not license "$0.0570$ is exact in the phase"; it licenses only "$0.0570$ is exact in the limit". The difference between those sentences is the article's point. Filling the gap would need the $O(\partial^{2}/m^{2})$ correction at a physically relevant background, which the corpus does not have.

### 8. The rule, applied term by term

Keep what is a function of $\rho$ at zero derivative; drop what multiplies a derivative. So $V_{\mathrm{eff}}$ stays to all orders, $Z(\rho)$ stays as a number and loses its field dependence, $W(\rho)(\partial\rho)^{4}$ goes, and the Hessian's eigenvalues stay — they are $\rho$-dependent numbers, not spacetime derivatives.

### 9. The identity background is what makes the number small

$\Xi_{0}=(\rho/2)\mathbb{1}$ commutes with all fifteen generators, so the vector mass matrix vanishes and the gauge and ghost determinants are $\rho$-independent. At a generic Cartan background the gauge determinant would contribute its own $\rho^{4}\ln\rho^{2}$, and the coefficient would no longer be $9\lambda_{1}^{2}/16\pi^{2}$.

### 10. The error has a shape, if not a size

A fluctuation of wavenumber $k$ compares $Zk^{2}\rho^{2}$ with $m^{2}\rho^{2}$, so the limit's error is $(k/m)^{2}=(2\pi\varepsilon_{\mathrm{ad}})^{2}$ — the adiabatic ratio squared, times $4\pi^{2}$. The shape gives the domain: safe for $\lambda\gg\bar\lambda_C$, failed at $\lambda\sim\bar\lambda_C$. The size is unstated because neither $\lambda$ nor $\mu_\Xi$ is fixed.

### 11. Where the number is used

The sign flip at $y=2.449\sqrt{\lambda_{1}}$ uses a ratio of log coefficients; the mass spectrum uses the Hessian at a point; the vacuum-energy shift uses the constant term. All three are exact inside the limit. So the corpus's reliance on $0.0570$ is a reliance on an exact statement whose distance from the physical configuration is unstated — not on an unpriced approximation.

## What Is Not Claimed

- It is not claimed that the limit is wrong or that the coefficient is unreliable; it is claimed that its distance from the physics is unstated.
- It is not claimed that the derivative cut and the homogeneous limit are the same move; they truncate orthogonal axes and keep opposite terms.
- It is not claimed that $0.0570$ includes the fermion determinant; the Yukawa contributes a separate coefficient, computed elsewhere.
- It is not claimed that the kinetic term is discarded; the homogeneous limit drops only its field-dependence, not the term.

## Five-Sentence Summary

1. The phase's one computed quantum number is $0.0570\lambda_1^{2}$ on $\rho^{4}\ln\rho^{2}$.
2. It is computed in the homogeneous limit, which keeps the potential to all orders and drops only the field-dependence of the kinetic normalisation.
3. That is not the derivative cut: the cut keeps $Z(\rho)$ because it is dimension four, and the homogeneous limit drops it because it carries derivatives.
4. The coefficient is exact inside the limit, because the constant background is the assumption of the Hessian.
5. The limit's error on the coefficient is nowhere stated, which makes it the one number in the phase whose approximation is not priced.

## One-Sentence Version

The phase's one computed number is exact inside a homogeneous limit that keeps the whole potential and drops only the field-dependence of the kinetic term, and the corpus never states how far that limit is from the physics.

## What This Simplification Omits

- The derivation of the Hessian's diagonalisation, the table of contributions, the comparison with the ultralocal candidate, and the notation table.

Kept: the two-axes table; the kept-term/dropped-term inversion; the definition of $Z$; the $9/16\pi^{2}$ arithmetic and the factor three; exact-inside/unpriced-outside; the missing remainder.
