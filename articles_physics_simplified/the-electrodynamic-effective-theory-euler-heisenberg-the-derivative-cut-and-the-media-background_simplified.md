# __The Electrodynamic Effective Theory: Euler–Heisenberg, the Derivative Cut, and the Media Background (simplified)__

----> <a href="../articles_physics/the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Integrating out the charged fermion at the scale $m_e$ produces the Euler–Heisenberg density

$$
\boxed{\;
\mathcal L_{\mathrm{EH}}=\frac{2(2\pi\alpha_u)^{2}}{45m^{4}}\Bigl(4F^{2}+7G^{2}\Bigr),
\qquad
F=\tfrac12\bigl(\vec B^{2}-\vec E^{2}\bigr),\quad G=\vec E\cdot\vec B,
\qquad
B_{\mathrm c}=\frac{m^{2}}{e/(2\pi)}=5.12\times10^{-44}
\;}
$$

with $m$ the electron's mass: two structures, $F^{2}$ and $G^{2}$ squared, coefficient $(2\pi\alpha_u)^{2}/m^{4}$ and ratio $4:7$, giving vacuum birefringence and the critical field. The charged scalar gives a quarter of the fermion's coefficient and the same ratio.

## The Load-Bearing Ideas

### 1. The cut and the counting

The derivative cut says that below a scale the heavy field is not a degree of freedom but a coefficient; the expansion parameter is $p/\Lambda$ with $\Lambda=m_e$, and the cut keeps dimension-four terms plus inverse powers of the heavy mass from matching. A local operator of dimension $d$ carries a coefficient of dimension $4-d$ made of the heavy mass and the coupling, so it is suppressed by $(p/\Lambda)^{d-4}$ relative to the dimension-four terms:

| operator | dimension | coefficient | suppression |
|---|---|---|---|
| $F^{2}$ | $4$ | normalisation | none; the Maxwell term |
| $F^{4}$ | $8$ | $(2\pi\alpha_u)^{2}/m^{4}$ | $(p/m_e)^{4}$ |
| $F^{2}G^{2}$ | $8$ | $(2\pi\alpha_u)^{2}/m^{4}$ | $(p/m_e)^{4}$ |
| $F^{6}$ | $12$ | $(2\pi\alpha_u)^{3}/m^{8}$ | $(p/m_e)^{8}$ |

The Euler–Heisenberg operators are dimension eight, hence suppressed by $(p/m_e)^{4}$, which is why they are the first corrections rather than the leading terms. The lightest charged species sets the cut; above the muon its box contributes too, and the coefficient becomes a sum over species lighter than the scale weighted by $Q_f^{4}/m_f^{4}$ — dominated by the electron, the muon's weight being $(m_e/m_\mu)^{4}=(1.670\times10^{-23}/3.453\times10^{-21})^{4}=5.5\times10^{-10}$, nine orders smaller, the tau's smaller still. The cut is a rewriting, not a truncation: the heavy loop is solved once and stored in coefficients matched below $\Lambda$.

### 2. Euler–Heisenberg

The one-loop fermion determinant, expanded in powers of the field, gives

$$
\mathcal L_{\mathrm{EH}}=\frac{2(2\pi\alpha_u)^{2}}{45m^{4}}\Bigl(4F^{2}+7G^{2}\Bigr)
=\frac{2(2\pi\alpha_u)^{2}}{45m^{4}}\Bigl[(\vec E^{2}-\vec B^{2})^{2}+7(\vec E\cdot\vec B)^{2}\Bigr],
$$

The proper-time representation writes the determinant's trace logarithm as

$$
\ln\det(\mathbf D-m)
=-\int_0^\infty\frac{\mathrm ds}{s}\,e^{-sm^{2}}\,
\operatorname{tr}e^{s\,\frac{i}{2}S_{\imath\jmath}F_{\imath\jmath}},
$$

and expanding the exponential gives a polynomial whose quadratic term is the Maxwell counterterm and whose quartic term is the Euler–Heisenberg density: the $s$-integral of $s^{2}e^{-sm^{2}}$ is $2/m^{6}$ and the trace of four $\sigma$'s supplies the rational coefficient, together producing $\frac{2(2\pi\alpha_u)^{2}}{45m^{4}}$. The $4$ multiplies the Maxwell invariant's square and the $7$ the pseudoscalar's, the ratio being the trace algebra's — four $\gamma$'s give the $4$, the trace with one $\mathsf{V}_{\mathrm{vol}}$ gives the $7$ — and the scalar loop, with no $\mathsf{V}_{\mathrm{vol}}$, gives a quarter with the same ratio, exactly, since its spin sum is one against the fermion's four. With $\alpha_u=1.161410\times10^{-3}$ the prefactor is $\frac{2(2\pi\alpha_u)^{2}}{45}=2.37\times10^{-6}$, so the density is $2.37\times10^{-6}$ times $F^{4}$ in units of $m_e^{4}$; in Planck units, with $m_e^{4}=7.775\times10^{-92}$, the coefficient is $3.07\times10^{85}$. The result is exact because the expansion is in $F/F_{\mathrm c}$ and the two structures are the only gauge-invariant, Lorentz-invariant, parity-even combinations of four field strengths: $F^{3}$ vanishes in four dimensions and the parity-odd $F\tilde F$ is a total derivative.

### 3. The dictionary

Matching reproduces the full Green's functions below the cut; the dictionary has three entries. The light field $A_{\imath}$ keeps its normalisation and its charge, since the heavy loops are already in the coefficients. The coefficients are $(2\pi\alpha_u)^{2}/m^{4}$ times $4$ and $7$: the matching fixes both, the overall normalisation coming from the one-loop determinant and the ratio from the trace algebra, the same ratio for the scalar showing that the trace's structure is spin-independent up to the factor four. The operators are $F^{4}$ and $F^{2}G^{2}$, with $F^{6}/m^{8}$ next, suppressed by two more powers. It contains no shift of the charge: the heavy fermion's contribution is a threshold effect in the running, not in the local coefficients, so integrating it out changes the running below the cut, not the charge at the cut. The $4:7$ is the test, because a calculation with the right overall coefficient but the wrong ratio would still reproduce the trace anomaly's magnitude; only the ratio distinguishes parity-even from parity-odd structure, and neither a scalar-only nor a fermion-only content could fake it.

### 4. The media background

The density is the vacuum's response to a background field, and its form is a medium's constitutive relations. Varying it with respect to the fields gives

$$
D_i=\frac{\partial\mathcal L}{\partial E_i},
\qquad
H_i=-\frac{\partial\mathcal L}{\partial B_i},
$$

so the vacuum is a medium with a field-dependent susceptibility, $(2\pi\alpha_u)^{2}/m^{4}$ times the field squared, which makes it birefringent and the Coulomb field nonlinear. The $7$ in front of $G^{2}$ makes the two polarisations propagate with different indices, the difference being of order $(B/B_{\mathrm c})^{2}$:

$$
\Delta n\simeq\frac{2\pi\alpha_u}{15\pi}\Bigl(\frac{B}{B_{\mathrm c}}\Bigr)^{2}
=1.55\times10^{-4}\Bigl(\frac{B}{B_{\mathrm c}}\Bigr)^{2},
$$

so at the critical field it is $1.5\times10^{-4}$, and at a laboratory field $B=1.16\times10^{-53}$ it is $1.55\times10^{-4}(B/B_{\mathrm c})^{2}=8\times10^{-24}$ — why the effect has not been seen in the laboratory. A dielectric background is the same algebra with the background's $\epsilon$ and $\mu$, the classical optics treated elsewhere.

### 5. The critical field and the boundary

$B_{\mathrm c}=m^{2}/(e/(2\pi))=5.12\times10^{-44}$ is where the expansion parameter is one and the effective theory stops being an expansion; above it pair production's imaginary part dominates and the real part is no longer the whole story. The number follows from the electron's mass and charge, $B_{\mathrm c}=m_e^{2}/(e/(2\pi))=5.12\times10^{-44}$, the field at which the cyclotron energy equals the rest energy. The theory is exact in the ratio $p/m_e$ and in $F/F_{\mathrm c}$; outside either it is a truncation. It cannot produce pairs (the imaginary part above $2m$), and it omits the hadronic input and gravitational couplings.

### 6. The decay rate of the vacuum, and why statistics is a sign

The effective theory's imaginary part is a decay rate, and the two carriers' series differ by a sign. The scalar's terms are all positive; the fermion's alternate, $(-1)^{n+1}$, because the $n$-pair state costs the anticommutator's sign. In the small-field limit the sums are $\pi^{2}/6$ and $\pi^{2}/12$, a ratio of two — the spin degeneracy — so the alternation changes the series' structure and not its leading coefficient. The scale is $E_c=m^{2}/(q/(2\pi))=5.12\times10^{-44}$ for the electron, and the rate is $e^{-\pi E_c/E}$: non-perturbative, with no power series in the charge. The point for this article is that the decay channel is not a derivative term and is not something the derivative cut can remove.

## What the Article Does Not Claim

- It does not produce pairs: pair production is the imaginary part above $2m$, invisible to the local expansion.
- It does not include the hadronic contribution, which is an input from QCD.
- It does not include gravitational couplings, which the corpus's gravity articles add.
- It does not shift the charge: only the running below the cut changes, not the charge at the cut.
- It does not claim validity outside $p/m_e$ and $F/F_{\mathrm c}$.

## Five-Sentence Summary

1. Below $m_e$ the fermion becomes local coefficients, and the dimension-eight operators $F^{4}$ and $F^{2}G^{2}$ are suppressed by $(p/m_e)^{4}$.
2. The one-loop determinant gives $\mathcal L_{\mathrm{EH}}=\frac{2(2\pi\alpha_u)^{2}}{45m^{4}}(4F^{2}+7G^{2})$, with the $4:7$ ratio from the trace algebra and the scalar a quarter of the fermion.
3. The prefactor is $2.37\times10^{-6}$, or $3.07\times10^{85}$, small because it carries two powers of $2\pi\alpha_u$ and four inverse powers of $m_e$.
4. The matching shifts no charge, and the $4:7$ ratio is the test a scalar-only or fermion-only content could not fake.
5. The predictions are vacuum birefringence, $\Delta n=1.55\times10^{-4}(B/B_{\mathrm c})^{2}$, and the critical field $B_{\mathrm c}=5.12\times10^{-44}$, with pairs and hadrons outside the theory.

## One-Sentence Version

Below the electron mass the category is Maxwell plus $\frac{2(2\pi\alpha_u)^{2}}{45m^{4}}(4F^{2}+7G^{2})$, a two-structure density whose $4:7$ ratio is the trace algebra's, whose predictions are vacuum birefringence and the critical field $5.12\times10^{-44}$, and whose matching shifts no charge.

## What This Simplification Omits

- The conventions preamble (metric with four $+1$, weight $\varepsilon=(1,-1,-1,-1)$, $e^{2}=\alpha_u=1/861.023$, the angle $2\pi S$, background fields and the determinant's logarithm), the checks list, the summary, the notation table and the further reading.

Kept: the cut's counting and the operator table, the species weighting and the muon's $5.5\times10^{-10}$; the Euler–Heisenberg display in both forms, the proper-time formula, the $2/m^{6}$ integral and the $4:7$ trace origin with the scalar quarter; the prefactor and Planck-unit magnitudes; the completeness argument; the dictionary's three entries and the no-charge-shift point; the $D_i$, $H_i$ relations, the birefringence $1.55\times10^{-4}$ and $8\times10^{-24}$ numbers, and the critical field with its cyclotron-energy reading and boundary.
