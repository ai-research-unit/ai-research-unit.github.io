# __The Path Integral and the Klein–Gordon Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-path-integral-and-the-klein-gordon-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Rewriting the companion's functional integral in the polar chart $(\varrho,\theta_{\mathrm{pha}},\varepsilon)$ changes three things and no value: the measure gains a radial Jacobian at every point, the exponent splits into a scale part and a phase part with no cross term, and stationarity in the scale and in the angle reproduces the polar pair — the amplitude equation and the transport equation — as the two saddles of one integral.

**Symbols:** $\varrho\ge0$ the scale, $\theta_{\mathrm{pha}}$ the phase, $\varepsilon=\pm1$ the rotor's sign; $\mathcal{D}\tilde\Xi$ the measure; $S[\tilde\Xi]$ the action; $\nu_m=mc/h$; $\Box_\Phi$ the d'Alembertian; $S_E$ the Euclidean action; $g_{ab}$ the parameter metric; $\alpha$ the Gaussian coefficient; $\mathcal{F}$ the Fresnel factor $\sqrt{\pi/\alpha}$.

## The Load-Bearing Ideas

### 1. The word, the sign, and the measure

On a central field only one block of the metric survives: the boost has neither rapidity nor axis and is $e_t$, the rotor has neither angle nor axis and is the sign the branch of the modulus deposits, and what survives is $\varrho$, $\theta_{\mathrm{pha}}$ and $\varepsilon$ — the chart holding the angle at $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ and depositing the half turn in the rotor's sign, so the triple is a bijection onto the central field. Nothing in the exponent prefers a sign: the action depends on $\varrho$, $\partial\varrho$, $\partial\theta_{\mathrm{pha}}$ and $\varrho^2$, and on $\varepsilon$ not at all, so the two signs of one configuration carry the same weight.

At one point the complex field is two real numbers and the chart is the polar map of the plane, so $\mathcal{D}\tilde\Xi=\prod_x\varrho(x)d\varrho(x)d\theta_{\mathrm{pha}}(x)$ — the Jacobian is the product of the radial factor over the points, with no derivative, no dependence on the angle, no dependence on the other point of any pair. The polar measure is a functional of the scale alone, invariant under a central phase because $\varrho$ is, positive because $\varrho>0$, and it does not couple scale to angle. On a lattice the product is finite — an ordinary change of variables in $\mathbb{R}^{2N}$ with Jacobian $\prod_ir_i$ — but in the continuum it is formal: $\prod_x\varrho(x)=\exp(\int d^4x\ln\varrho(x)\delta^{(4)}(0))$, divergent at every point and requiring a subtraction.

### 2. The exponent splits, and the scale enters twice

The weight's bracket is a sum of a scale part, $(\partial_{r_t^{\prime}}\varrho)^2-|\nabla\varrho|^2-\nu_m^2\varrho^2$, and a phase part, $\varrho^2((\partial_{r_t^{\prime}}\theta_{\mathrm{pha}})^2-|\nabla\theta_{\mathrm{pha}}|^2)$, with no cross term: no term of the exponent contains $\theta_{\mathrm{pha}}$, so the angle is a cyclic coordinate at every point. The scale enters twice, and the second time is the coupling — as its own gradient and as the weight $\varrho^2$ of the phase's square, that weight being the density.

### 3. The two saddles are the companion's pair

Varying $\varrho$ gives $\Box_\Phi\varrho=\varrho[4\pi^2\nu_m^2-(\partial_{r_t^{\prime}}\theta_{\mathrm{pha}})^2+|\nabla\theta_{\mathrm{pha}}|^2]$ — the amplitude equation rearranged — and varying $\theta_{\mathrm{pha}}$ gives $\vec\nabla_\Phi\cdot(\varrho^2\vec\nabla_\Phi\theta_{\mathrm{pha}})-\frac{\partial}{\partial r_t^{\prime}}(\varrho^2\frac{\partial\theta_{\mathrm{pha}}}{\partial r_t^{\prime}})=0$ — the transport equation, the divergence of the density times the phase gradient, and that product is the current. The pair is therefore the two saddles, one statement and not two: the variational companion derives the pair from one functional and exhibits two equations, the integral exhibits the same pair as stationary conditions. The check is exact in one direction: on one interior point of a chain with two links, weights $w_1=0.83$ and $w_2=1.47$, link phases $-0.61$ and $0.29$ and fixed endpoints $0.11$ and $-0.74$, the integral of the weight over the interior angle evaluates to $0.867685832861$ by quadrature and the stationary value times the Fresnel factor $\sqrt{\pi/\alpha}$ to the same figure, a relative agreement of $1.2\times10^{-13}$, with the stationary point satisfying the discrete divergence condition to $4\times10^{-16}$ against a link current of $0.28$.

### 4. The phase is a constraint and not a field

Because the exponent is quadratic in $\partial\theta_{\mathrm{pha}}$ and free of $\theta_{\mathrm{pha}}$, the angle's integral is a Gaussian whose saddle is the transport equation — so the phase is a constraint and not a field. What the constraint is not: it is the divergence of a current, not the vanishing of a field, so it removes one function of four variables and leaves the amplitude free; and the count matches the companion's, one complex field against two real ones with one constraint. A central source, inserted as $J^*\varrho e^{i\theta_{\mathrm{pha}}}$ plus its conjugate, multiplies the phase's exponential and so enters the constraint.

### 5. The scale's integral, and the exact change of variables

At fixed angle the scale's integral is Gaussian, its coefficient being the phase's squared gradient minus $\nu_m^2$; the radial domain is automatic, the chart's integral over $\varrho\ge0$ with weight $\varrho$ agreeing with the Cartesian integral over the whole plane because the polar map is onto the half-line. Once the angle is summed the scale's integral is not Gaussian, because the coefficient of $\varrho^2$ is the phase's squared gradient, integrated over, so the effective action for the scale is not quadratic.

A change of variables in a Gaussian changes three things — the measure (Jacobian $\prod\varrho$), the quadratic form (the parameter metric, determinant $\prod\varrho^2$), and the Fresnel factor — and all three cancel, checked twice. As an integral: the two-site Euclidean Gaussian with $A=\begin{pmatrix}1.7&0.4\\0.4&1.1\end{pmatrix}$ evaluates to $5.771698480169$ in Cartesian variables, which is $\pi^2/\det A$, and to the same figure in the chart with the measure $r_1dr_1d\theta_1r_2dr_2d\theta_2$, a relative agreement of $3.7\times10^{-15}$. As a determinant: on three sites with random scales and angles, the determinant of the polar second variation divided by $\prod r_i^2$ times the Cartesian determinant is $1.000000000000000$. The pointwise version is $|\partial\xi|^2=(\partial\varrho)^2+\varrho^2(\partial\theta)^2$, exact for the analytic derivative and to the second order of the difference scheme for a finite one.

### 6. The nodes are invisible

The chart needs $\varrho>0$, and on the centre $\varrho=0$ is exactly the nodal set; but the polar measure carries the factor $\varrho$, so the neighbourhood of a node contributes nothing and the chart's failure costs nothing. What is lost is differentiability and not the integral: the action is undefined at a node because the phase of zero is undefined, and the current vanishes there.

### 7. The Euclidean chart, and what the reading adds

With $ir_t^{\prime}=c\tau$ the bracket becomes four squares, $S_E=\frac12\int d^4r_E[(\partial_{c\tau}\varrho)^2+|\nabla\varrho|^2+\varrho^2((\partial_{c\tau}\theta_{\mathrm{pha}})^2+|\nabla\theta_{\mathrm{pha}}|^2)+4\pi^2\nu_m^2\varrho^2]$, every one positive, so convergence is term by term and this is the sharpest form of the companion's positivity statement. The mass is the only term that can change sign: for $\nu_m^2<0$ the last term is negative, the radial integral grows at large $\varrho$ uniformly in the angle because no other term contains $\theta_{\mathrm{pha}}$ — the tachyon. The marginal case is visible here and not in Cartesian form: at $\nu_m^2=0$ the constant mode has no restoring term in either variable, and the radial weight $\varrho d\varrho$ leaves the integral of that mode unresolved.

The semiclassical word: the saddle is the classical field and the second variation is the parameter metric, the chart's determinant being the Cartesian one times the Jacobian's square — the cancellation at the level of the fluctuation operator — and the Fresnel phase being the same constant counted the same way, the chart not changing it. The ledger: the chart adds the radial Jacobian, the identification of the two saddles with the polar pair, the phase as a constraint, the nodes' invisibility as a consequence of the Jacobian, the Euclidean four squares with tachyon and marginal case in one term each, the known exactness of the change of variables, and the placement table explaining why the field chart carries the scale twice where the single-particle chart carries it once — and it adds no new value, no continuum measure, no regularisation, no interaction, and no fermionic-statistics question, which is absent for a scalar.

## Five-Sentence Summary

1. On a central field the polar chart is a scale, an angle and a sign, with the sign weighted equally and the measure carrying a radial Jacobian at every point.
2. The exponent splits into scale and phase parts with no cross term, and the scale enters twice, through its gradient and through the density weighting the phase's square.
3. Varying the scale and the angle gives the amplitude and transport equations, so the polar pair are the two saddles of one integral.
4. The phase is a Gaussian constraint rather than a field, and the change of variables is exact through the cancellation of Jacobian, metric determinant and Fresnel factor.
5. The Euclidean chart is four positive squares with the tachyon and marginal case in the mass term alone.

## One-Sentence Version

The polar chart turns the Klein–Gordon functional integral into a radial-Jacobian measure times an exponent whose two saddles are the amplitude and transport equations, without changing its value.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the detailed placement table.

Kept: the claim; the symbol list; the surviving word with the bijection and the sign's equal weight; the measure with its lattice exactness and continuum divergence display; the scale and phase split with the twice-entering scale; both saddle equations with the rearrangement and the current reading; the chain check with all its parameters, $0.867685832861$, $1.2\times10^{-13}$, $4\times10^{-16}$ and $0.28$; the phase-as-constraint argument with the count and the source remark; the scale's Gaussian and its non-Gaussianity once the angle is summed; the three-factor cancellation with both checks, $5.771698480169$, $3.7\times10^{-15}$ and $1.000000000000000$; the pointwise identity; the nodes' invisibility; the Euclidean four squares, the tachyon and the marginal case; the semiclassical determinant and Fresnel remarks; and the full ledger of what is added and not added.
