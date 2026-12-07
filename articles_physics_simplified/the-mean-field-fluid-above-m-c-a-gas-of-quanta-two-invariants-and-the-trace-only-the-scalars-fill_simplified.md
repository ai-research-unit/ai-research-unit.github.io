# __The Mean-Field Fluid Above $M_{\mathrm{VR}}$: A Gas of Quanta, Two Invariants and the Trace Only the Scalars Fill (simplified)__

----> <a href="../articles_physics/the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the mean-field corner the fluid is a gas of quanta and not a condensate: the trace identity is exact for any scalar configuration, $p=\varepsilon/3$ holds exactly for a thermal bath of quanta, and the trace of the stress is filled by the scalars alone — so a non-zero trace says the scalars are out of their vacuum.

$$
\varepsilon-3p=4V-\sum_i\dot\Xi_i^2,\qquad \text{a gas of quanta: } p=\frac{\varepsilon}{3},\qquad g_*=30+16+\tfrac78\cdot16=60,\qquad \frac{1}{N}=25\%
$$

Three statements of three different kinds: the identity is exact and holds for any configuration of the scalar sector; the equation of state is exact for one distribution — a thermal bath — and is not a function of the state's density alone; the counting is arithmetic and separates the phase's $62$ degrees of freedom from its thermal weight $60$.

One convention, fixed once: $\rho$ is the label, an eigenvalue of $\Xi$, while $\varepsilon$ is the energy density of the stress — the corpus uses $\rho$ for both and this article does not, because a reader who confuses them will read the trace identity as a statement about eigenvalues.

## The Load-Bearing Ideas

### 1. The trace identity, and what fills it

$$
\varepsilon=\tfrac12\sum_i\dot\Xi_i^2+V,\qquad p=\tfrac12\sum_i\dot\Xi_i^2-V,\qquad\Longrightarrow\qquad \varepsilon-3p=4V-\sum_i\dot\Xi_i^2,
$$

the computation being two lines: $\varepsilon-3p=(\tfrac12\dot\Xi^2+V)-3(\tfrac12\dot\Xi^2-V)=4V-\dot\Xi^2$ for one field, with $\dot\Xi$ the field's time derivative and $V$ the potential. The four is the number of dimensions and not a normalisation: the trace of $\mathrm{diag}(1,1,1,-1)$ contracted with a stress whose spatial part is $p$ and temporal part $\varepsilon$ is $\varepsilon-3p$.

Two readings, and the article needs both. For a bath of quanta the left side vanishes, because a massless gas has $\varepsilon=3p$ as the trace of a conformal theory's stress is zero, so the right side must vanish too — a statement about the average and not about each configuration. For a single coherent mode it does not: a field oscillating in its potential has $\dot\Xi^2\ne4V$ in general, so the trace is non-zero — a condensate's stress is not conformal, which is why the broken phase has a trace and the symmetric one does not.

| sector | classical trace | why |
|---|---|---|
| fifteen connections, massless | zero | scale invariance of the dimension-four kinetic term |
| eight Weyl fields, massless | zero | scale invariance, no mass term |
| sixteen scalars | $4V-\sum\dot\Xi^2$ | the potential has a scale |

Only the scalars fill it, and this is the sharp statement: the fifteen massless connections have a traceless classical stress and the sixteen massless Weyl fields have one too, so the classical trace is the scalar sector's and nothing else's. In the symmetric phase the scalar's trace is zero at the vacuum and non-zero for a configuration, which makes the trace a scalar-sector thermometer — a non-zero trace is a statement that the scalars are out of their vacuum; and if the scalar sector is at its vacuum the trace is zero at tree level and equal to the anomaly at one loop.

### 2. The gas of quanta, and its equation of state

For a thermal bath at temperature $T$ far above the masses, every degree of freedom is relativistic and the stress is the equilibrium one:

$$
p=\frac{\varepsilon}{3},\qquad \varepsilon=\frac{\pi^2}{30}g_*T^4,\qquad g_*=30+16+\tfrac78\cdot16=60 .
$$

The $30$, the $16$ and the $16$ are the phase's own counts — fifteen massless vectors at two polarisations, sixteen real scalars, eight Weyl fields at two states each — and the $7/8$ is the fermionic weight: the thermal weight is $60$ and the degrees of freedom are $62$, and the difference of two is $16/8$ and not $62-60$ by coincidence.

The two numbers should be kept apart and usually are not: the $62$ counts components and answers "how many fields are there", while the $60$ weights them thermally and answers "how much does a bath of them hold" — a reader who substitutes $62$ into the Stefan–Boltzmann formula has counted the fermions as bosons.

The equation of state is exact and it is not a function of the density: $p=\varepsilon/3$ holds for every $T$ in the relativistic regime and says nothing about $\varepsilon$'s value, since the relation between $\varepsilon$ and $T$ needs $g_*$ and the relation between $p$ and the state needs the distribution — so the fluid has an equation of state $p=w\varepsilon$ with $w=\tfrac13$, a line in the $(p,\varepsilon)$ plane and not a curve. That is the mean-field fluid's honest content: a gas at a fixed equation-of-state parameter is the simplest fluid there is, and the corner's claim is precisely that the phase supplies this one and no other.

### 3. Two invariants and the absence of a third

$$
p=-\frac{V}{N}+\text{(kinetic)},\qquad u=\frac{\operatorname{tr}\bar\Xi^2}{N},\quad w=\frac{\bigl(\operatorname{tr}\bar\Xi\bigr)^2}{N^2},
$$

so the effective potential is a function $V(u,w)$ on the two-invariant plane, a configuration is a point and its pressure a derivative — the fluid's state space is two-dimensional at leading order in $1/N$, and the equation of state is a function on that plane: a surface, not a curve.

What collapses it to a curve is the distribution and not the theory: a thermal bath picks a point, a coherent mode picks a trajectory, and the phase itself picks nothing. And the third invariant is absent at leading order and present at the next, the reason being the factorisation — $\operatorname{tr}\Xi^4$ becomes $u^2$ at $O(1/N^0)$ and its deviation is the $1/N$ correction, a third independent combination — so the plane is a leading-order statement and the full state space is larger, and a reader who takes the two-invariant plane as exact has taken the corner for the theory.

### 4. The scale at which the mean field stops being uniform

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

$$
\ell=\frac{1}{\sqrt{\mu_{\Xi}}}\approx1.23\times10^{14},
$$

the scalar's Compton wavelength at $M_{\mathrm{VR}}$: below that scale the mean field's uniformity fails and the gradient expansion is what carries the physics, while above it a gas description with uniform $V(u,w)$ is the right one. The number is read at $M_{\mathrm{VR}}$ and is not a value of $\mu_{\Xi}$ — the corpus has no value for $\mu_{\Xi}$ anywhere — so $\ell$ is an illustration of a formula and not a prediction.

And the comparison with the cut's scale is the closing remark: the derivative cut has a scale $\Lambda$ that the phase does not name, and the mean field has a scale $\ell$ that the phase does not fix either — they are the two ends of the same ignorance, one above and one below, and the fluid is well described only in the window between them.

## Five-Sentence Summary

1. The trace identity $\varepsilon-3p=4V-\sum\dot\Xi_i^2$ is exact and is filled by the scalar sector alone, the connections and Weyl fields being classically traceless.
2. For a thermal bath the trace vanishes and $p=\varepsilon/3$ is exact, a line in the $(p,\varepsilon)$ plane rather than a curve.
3. The thermal weight is $g_*=60$ against $62$ components, the difference being the fermionic $7/8$ weight, and the two numbers must not be substituted for one another.
4. The state space is the two-invariant plane at leading order in $1/N$, a surface whose third direction appears only in the correction.
5. The mean field is uniform above $\ell\approx1.23\times10^{14}$, an illustration rather than a prediction, and the fluid is described only between $\ell$ and the unnamed $\Lambda$.

## One-Sentence Version

The mean-field phase is a relativistic gas with $p=\varepsilon/3$, its trace is the scalars' alone, its thermal weight is $60$ against $62$ components, and its uniformity holds only above a Compton length the corpus cannot evaluate.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph; the received-letter remark.

Kept: the boxed four statements; the $\rho$-versus-$\varepsilon$ convention; both energy and pressure displays with the trace derivation; the four-is-dimensions remark; both readings of the identity; the three-row trace table; the thermometer and one-loop-anomaly statements; the thermal displays with the $30+16+\tfrac78\cdot16$ decomposition; the $62$-versus-$60$ warning; the line-not-a-curve remark; the $V(u,w)$ plane; the distribution-collapses-it argument; the third invariant at $1/N$; $\ell$ with $1.23\times10^{14}$; the no-value-for-$\mu_{\Xi}$ caution; and the two-ends-of-ignorance window.
