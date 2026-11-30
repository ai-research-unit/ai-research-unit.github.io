# __The Truncated Thermodynamics Above $M_{\mathrm{VR}}$: An Equation of State That Stops and a Surface Tension the Ledger Declares and Does Not Compute (simplified)__

----> <a href="../articles_physics/the-truncated-thermodynamics-above-m-c-an-equation-of-state-that-stops-and-a-surface-tension-the-ledger-declares-and-does-not-compute.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The bulk equation of state is a polynomial that stops at $\rho^4$ — a truncated Lagrangian in the fields being a truncated potential in the densities — while the first operator above the cut is a total derivative in the bulk and a surface tension at a wall, so the cut's own exclusion produces a capillary coefficient the ledger declares without computing.

$$
p(\rho)=p_4(\rho)\ \text{a polynomial, stopping at }\rho^4;\qquad \Delta p=\sigma_{\mathrm{srf}}\,\mathcal{K},\quad \sigma_{\mathrm{srf}}=\int\!\mathrm{d}n\,\kappa\bigl(\partial_n\rho\bigr)^2;\qquad \kappa\ \text{declared, not computed}.
$$

The price of the closure is that the equation of state's accuracy is the cut's accuracy, and the cut's scale $\Lambda$ (the scale the excluded operators would introduce) is not a parameter of the phase — so the thermal error bar is the truncation's unnamed scale wearing a temperature.

## The Load-Bearing Ideas

### 1. A polynomial equation of state

$$
V(\rho)=\mu_{\Xi}\sum_k\rho_k^2+\mu_s\Bigl(\sum_k\rho_k\Bigr)^2+\lambda_1\sum_k\rho_k^4+\dots+\lambda_4\Bigl(\sum_k\rho_k\Bigr)^4,\qquad p=\sum_k\rho_k\frac{\partial V}{\partial\rho_k}-V .
$$

Every term of the cut is a monomial of degree at most four in the fields, and the label densities $\rho_k$ are quadratic in the fields, so the pressure is a polynomial of degree at most four in $\rho$ with no term beyond it: the equation of state is finite, closed and exact for the truncated theory, a stronger statement than any fitted equation of state can make.

The sound speed follows by two derivatives and is a polynomial too,

$$
c_s^2=\frac{\partial p}{\partial\varepsilon}=\frac{p'(\rho)}{\varepsilon'(\rho)},\qquad \varepsilon=V\ \text{(cold)},
$$

with $\varepsilon$ the energy density, so the whole thermodynamic response of the corner is a finite algebraic object — nothing in it is an integral, a fit or a table. And integrability is the test this corner passes best: a fitted equation of state violates "one potential per proper volume" generically, whereas here the potential is the Lagrangian's own $V$, so the Euler, Gibbs–Duhem and Maxwell relations are one polynomial's calculus.

### 2. The capillary term the cut excludes

$$
\mathcal{L}_5=\frac{\kappa}{\Lambda^2}\bigl(\partial_{\imath}\rho\bigr)\bigl(\partial^{\imath}\rho\bigr)\ \Longrightarrow\ p_5=\frac{\kappa}{\Lambda^2}\Bigl(\bigl(\partial\rho\bigr)^2-2\rho\,\partial^2\rho\Bigr),
$$

and the second term is a total derivative in a homogeneous state, so the excluded operator changes the pressure at a boundary and not in the bulk — exactly the truncated fluid's Korteweg stress read as a thermodynamic statement. The surface tension is its integral across the interface,

$$
\sigma_{\mathrm{srf}}=\frac{\kappa}{\Lambda^2}\int\!\mathrm{d}n\,\bigl(\partial_n\rho\bigr)^2,
$$

which is finite, positive for $\kappa>0$, and proportional to the one coefficient the ledger declares without computing — so the corner can say "there is a surface tension" and cannot say "it is this large", a stronger statement than the fluid article's, which has the stress and not the coefficient. The bulk equation of state is untouched by the capillary term, which is why a gas of this phase can be described by $p(\rho)$ alone at leading order and needs a second coefficient only at a wall.

### 3. Their solutions

A homogeneous state: $p=p_4(\rho)$ and $c_s^2=p_4'/\varepsilon'$, both polynomials — exact for the truncated theory, with no $\Lambda$ in the answer at all. An interface: $\Delta p=\sigma_{\mathrm{srf}}\mathcal{K}$ with $\sigma_{\mathrm{srf}}\propto\kappa/\Lambda^2$, so the pressure jump carries the truncated scale explicitly, the one place a thermodynamic observable is proportional to $1/\Lambda^2$. A state at the cut's own energy: here the expansion parameter is $(E/\Lambda)^2$, and $\Lambda$ is not named by the phase, so the corner can compute the answer and cannot state the error — a thermal quantity inherits the truncation's ignorance exactly, the same unnamed scale appearing in the equation of state's correction and in the entropy's.

## Five-Sentence Summary

1. A monomial of degree at most four in the fields is one of degree at most four in the label densities, so the pressure stops at $\rho^4$ and is exact for the truncated theory.
2. The sound speed is a ratio of polynomials, so integrability is automatic and the thermodynamic response is algebraic.
3. The first excluded operator contributes a total derivative in the bulk and a surface tension $\sigma_{\mathrm{srf}}\propto\kappa/\Lambda^2$ at a wall, with $\kappa$ declared and not computed.
4. The bulk equation of state is therefore unaffected, and only the interface carries $1/\Lambda^2$ explicitly.
5. A state at the cut's own energy inherits the unnamed scale, so the error bar is the truncation's rather than a number.

## One-Sentence Version

The truncated theory's thermodynamics closes into a polynomial equation of state with an algebraic sound speed, at the price of an uncomputed capillary coefficient and an unnamed scale in the error.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the boxed claim; the full potential with the Euler-relation pressure; the degree count; the sound-speed ratio with $\varepsilon=V$; the fitted-equation-of-state contrast; the $\mathcal{L}_5$ display with the total-derivative remark; the surface-tension integral with $\kappa>0$; the declared-not-computed statement; the bulk-untouched remark; all three solution cases with $1/\Lambda^2$ and $(E/\Lambda)^2$.
