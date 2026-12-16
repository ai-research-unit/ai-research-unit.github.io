# __The Regulator and the Subtraction of the Massless-Scalar Case: No Mass Counterterm and the Infrared Regulator (simplified)__

----> <a href="../articles_physics/the-regulator-and-the-subtraction-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The ultraviolet is the parent's: dimensional regularisation, four determinants, the quartic
counterterms. The mass counterterm is *absent* rather than small, because $\operatorname{STr}M^{2}=0$ at a
constant background and because the mass beta functions are proportional to the masses. The sixteen zero modes
are regulated by one common additive shift applied inside the supertrace.

## The Load-Bearing Ideas

### 1. What is regulated

| determinant | fields | status |
|---|---|---|
| $\det(-D^{2}+H)^{-1/2}$ | $16$ scalars | kept |
| $\det(\Delta_{1})^{-1/2}\det(\Delta_{\mathrm{gh}})$ | $15$ connections + ghosts | kept |
| $\det(\mathbf{D}+M)^{+1}$ | $8$ Weyl fields | kept |

Nothing is dropped: $g_{4}\neq0$ and both Yukawa rows are present. What the case deletes is a *term* — the two
scalar masses — and with them every diagram needing a scalar mass insertion.

### 2. The quadratic divergence vanishes

$$
V_{\mathrm{div},1}=-\frac{1}{32\pi^{2}\varepsilon}\operatorname{STr}M^{2}+\text{finite},
\qquad
\operatorname{STr}M^{2}=\operatorname{tr}H+3g_{4}^{2}\sum_{a}w_{a}-4\operatorname{tr}M_{F}^{2}=0 .
$$

The scalar trace cancels against the gauge and fermion traces in a gauge-invariant scheme, so no mass
counterterm is generated — and there is none to generate, since $\beta_{\imath_{\Xi}}\propto\mu_{\Xi}$ and
$\beta_{\imath_{s}}\propto\mu_{s}$ vanish at the origin.

### 3. The counterterm table, with one empty row

Vacuum energy (subtracted), mass (**empty**), quartic (the parent's four), wave function (the parent's), gauge
(the parent's $b_{0}=34/3$). The empty row is the article's point: two independent reasons, the vanishing
supertrace and the zero masses.

### 4. The infrared regulator

$$
\mathcal V_{1}(\epsilon)=\frac{1}{64\pi^{2}}\sum_{i}n_{i}\bigl(m_{i}^{2}+\epsilon\bigr)^{2}
\Bigl(\ln\frac{m_{i}^{2}+\epsilon}{\mu^{2}}-c_{i}\Bigr),
$$

with one $\epsilon$ and the same $n_{i}$ for every term. Applied inside the total,
$\partial\mathcal V_{1}/\partial\epsilon$ is a total derivative in $i$, the limit exists, and it is unambiguous; applied to one
eigenvalue it would give a spurious $\epsilon^{2}\ln\epsilon$ that depends on the choice. The shift preserves
gauge invariance because it acts on the whole $\operatorname{STr}$, and the $\zeta$ dependence cancels among
connection, ghost and longitudinal pieces.

### 5. The order of limits, and what protects zero

The $\epsilon\to0$ limit is taken at $\phi\neq0$, then $\phi\to0$: at a constant background the fluctuations have
$m_{i}^{2}=\phi^{2}h_{i}$, so the propagators are massive and the integrals converge. At $\Xi=0$ the loop still
cannot generate a mass: the potential is $\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$, homogeneous of degree four up to
the log, with no $\phi^{2}$ term; the $\mu^{2}\phi^{2}$ piece is what minimal subtraction removes, and it is not a
mass of the theory.

### 6. What the regulator does not do

It does not add a counterterm the parent lacks, does not use a mass as infrared regulator, does not fix the
finite vacuum energy, and does not choose the subtraction scale: that is $M_{\mathrm{VR}}$, while the generated
$v$ is the case's output.

## What This Simplification Omits

- The checks list, the notation table, the paragraph on the quartic counterterms' provenance and the vacuum
  energy's scheme dependence, and further reading.

Kept: the four determinants; the vanishing supertrace and the empty mass row; the counterterm table; the
regulated sum with the reason for the total-derivative shift and the $\zeta$ cancellation; the order of limits;
the structural protection of zero; and both "does not" statements.
