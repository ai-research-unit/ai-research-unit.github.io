# __The Mean-Field Fluid Above $M_{\mathrm{VR}}$: A Gas of Quanta, Two Invariants and the Trace Only the Scalars Fill__

----> <a href="../articles_physics_simplified/the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The gap equation](the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n.html) has a trivial saddle, so the mean-field phase is a gas and not a condensate. What are that gas's fluid variables, what equation of state does it have, and what fills the trace of its stress?

**The answer.**

$$
\boxed{\;\varepsilon_{\mathrm{den}}-3p=4V-\sum_{i}\dot\Xi_{i}^{2},\qquad \text{a gas of quanta: } p=\frac{\varepsilon_{\mathrm{den}}}{3},\qquad g_{*}=30+16+\tfrac{7}{8}\cdot16=60,\qquad \frac{1}{N}=25\%.\;}
$$

Three statements of three different kinds. The **identity** is exact and holds for any configuration of the scalar sector. The **equation of state** is exact for one distribution — a thermal bath — and it is not a function of the state's density alone. **The counting** is arithmetic and it separates the phase's $62$ degrees of freedom from its thermal weight $60$.

**The article's thesis.** In the mean-field corner the fluid is a gas, and a gas is the one case where the equation of state is supplied: $p=\varepsilon_{\mathrm{den}}/3$ for a bath of quanta, exactly, because the trace vanishes. Everything else the fluid article would want — four pressures, three sound speeds, a stratification — is absent, and its absence is the symmetric phase's.

**One convention, fixed once.** $\rho$ is the **label**, an eigenvalue of $\Xi$, as in [the parent chart](su4-fluid-equations-from-the-primordial-action.html); $\varepsilon_{\mathrm{den}}$ is the **energy density** of the stress. The corpus uses $\rho$ for both and this article does not, because the identity below relates $\varepsilon_{\mathrm{den}}$ to $p$ and a reader who confuses $\rho$ with $\varepsilon_{\mathrm{den}}$ will read the trace identity as a statement about eigenvalues.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, $62$ degrees of freedom. **The mean field's error is $1/N=25\%$** and it is the corner's; no loop integral is evaluated here beyond the count, because the zero-point sum is open.

**Position.** Third article of this series: [the action](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html) writes the functional, [the gap equation](the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n.html) solves it, and this one reads the thermodynamics.

The received letters, recorded once. The literature writes the sixteen scalar components φ; this article writes the components $\Xi_i$ of the condensate $\Xi$.

## The Trace Identity, and What Fills It

The identity, for the scalar sector, in the homogeneous case.

$$
\varepsilon_{\mathrm{den}}=\tfrac12\sum_{i}\dot\Xi_{i}^{2}+V,
\qquad
p=\tfrac12\sum_{i}\dot\Xi_{i}^{2}-V,
\qquad
\Longrightarrow\qquad
\varepsilon_{\mathrm{den}}-3p=4V-\sum_{i}\dot\Xi_{i}^{2}.
$$

The computation is two lines and it is worth doing, because the corpus quotes the result: $\varepsilon_{\mathrm{den}}-3p=(\tfrac12\dot\Xi^{2}+V)-3(\tfrac12\dot\Xi^{2}-V)=4V-\dot\Xi^{2}$ for one field. The four is the number of dimensions and not a normalisation: the trace of $\mathrm{diag}(1,1,1,-1)$ contracted with a stress whose spatial part is $p$ and temporal part $\varepsilon_{\mathrm{den}}$ is $\varepsilon_{\mathrm{den}}-3p$.

Two readings of the identity, and the article needs both.

For a bath of quanta it vanishes. A massless gas has $\varepsilon_{\mathrm{den}}=3p$ because the trace of a conformal theory's stress is zero; so the identity's left side is zero and its right side must be too, which is a statement about the average and not about each configuration.

For a single coherent mode it does not. A field oscillating in its potential has $\dot\Xi^{2}\ne4V$ in general, so the trace is non-zero; **a condensate's stress is not conformal**, and that is why the broken phase has a trace and the symmetric one does not.

Only the scalars fill it, and this is the sharp statement. The fifteen massless connections have a traceless classical stress, and the eight massless Weyl fields have a traceless one too; so the classical trace is the scalar sector's and nothing else's. In the symmetric phase the scalar's trace is zero at the vacuum and non-zero for a configuration, which makes the trace a scalar-sector thermometer: a non-zero trace is a statement that the scalars are out of their vacuum.

| sector | classical trace | why |
|---|---|---|
| fifteen connections, massless | zero | scale invariance of the dimension-four kinetic term |
| eight Weyl fields, massless | zero | scale invariance, no mass term |
| sixteen scalars | $4V-\sum\dot\Xi^{2}$ | the potential has a scale |

The table is the article's quiet content. A theorist who wants to measure the trace of this phase's stress measures the scalar sector, and if the scalar sector is at its vacuum the trace is zero at tree level and equal to the anomaly at one loop. That is why [the primordial vacuum](the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html) is titled as it is.

## The Gas of Quanta, and Its Equation of State

One distribution, and the equation of state follows exactly.

For a thermal bath at temperature $T$ far above the masses, every degree of freedom is relativistic and the stress is the equilibrium one:

$$
p=\frac{\varepsilon_{\mathrm{den}}}{3},
\qquad
\varepsilon_{\mathrm{den}}=\frac{\pi^{2}}{30}g_{*}T^{4},
\qquad
g_{*}=30+16+\tfrac{7}{8}\cdot16=60 .
$$

The $30$, the $16$ and the $16$ are the phase's own counts — fifteen massless vectors at two polarisations, sixteen real scalars, eight Weyl fields at two states each — and the $7/8$ is the fermionic weight. So the thermal weight is $60$ and the degrees of freedom are $62$, and the difference is not a coincidence: **two**, which is $16/8$.

The two numbers should be kept apart and usually are not. The $62$ counts components and answers "how many fields are there"; the $60$ weights them thermally and answers "how much does a bath of them hold". A reader who substitutes $62$ into the Stefan–Boltzmann formula has counted the fermions as bosons.

The equation of state is exact and it is not a function of the density. $p=\varepsilon_{\mathrm{den}}/3$ holds for every $T$ in the relativistic regime, and it says nothing about $\varepsilon_{\mathrm{den}}$'s value: the relation between $\varepsilon_{\mathrm{den}}$ and $T$ needs $g_{*}$ and the relation between $p$ and the state needs the distribution. So the fluid has an equation of state of the form $p=w\varepsilon_{\mathrm{den}}$ with $w=\tfrac13$, which is a line in the $(p,\varepsilon_{\mathrm{den}})$ plane and not a curve.

That is the mean-field fluid's honest content. A gas at a fixed equation-of-state parameter is the simplest fluid there is, and the corner's claim is precisely that the phase supplies this one and no other.

## Two Invariants and the Absence of a Third

The free energy's plane, and why the equation of state does not live on it.

From [the mean-field action](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html) the effective potential is a function $V(u,w)$ on the two-invariant plane, so a configuration is a point and its pressure is a derivative:

$$
p=-\frac{V}{N}+\text{(kinetic)},\qquad
u=\frac{\operatorname{tr}\bar\Xi^{2}}{N},\quad w=\frac{\bigl(\operatorname{tr}\bar\Xi\bigr)^{2}}{N^{2}} .
$$

So the fluid's state space is two-dimensional at leading order in $1/N$, and the equation of state is a function on that plane — **a surface, not a curve.**

What collapses it to a curve is the distribution and not the theory. A thermal bath picks a point; a coherent mode picks a trajectory; **the phase itself picks nothing**, which is [the corner article](../articles_internal/archives/Approximations/mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html)'s refusal stated in the fluid's variables.

The third invariant is absent at leading order and present at the next, and the reason is the factorisation: $\operatorname{tr}\Xi^{4}$ becomes $u^{2}$ at $O(1/N^{0})$ and its deviation is the $1/N$ correction, which is a third independent combination. So the plane is a leading-order statement and the full state space is larger, and a reader who takes the two-invariant plane as exact has taken the corner for the theory.

## The Scale at Which the Mean Field Stops Being Uniform

One length, and where it comes from.

$$
\ell=\frac{1}{\sqrt{\mu_{\Xi}}}\approx5.0\times10^{-21}\ \mathrm{m},
$$

the scalar's Compton wavelength at $M_{\mathrm{VR}}$, as [the corner](../articles_internal/archives/Approximations/mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html) states it. Below that scale the mean field's uniformity fails and the gradient expansion is what carries the physics; above it a gas description with uniform $V(u,w)$ is the right one.

The statement is the corner's and it is worth one sentence of caution. The number is the corner's, read at $M_{\mathrm{VR}}$ and not a value of $\mu_{\Xi}$; the corpus has no value for $\mu_{\Xi}$ anywhere, and [the mass content](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html) says so. So $\ell$ is an illustration of a formula and not a prediction.

The comparison with the truncation's scale is the article's closing remark. The derivative cut has a scale $\Lambda$ that the phase does not name; the mean field has a scale $\ell$ that the phase does not fix either. They are the two ends of the same ignorance — one above, one below — and the fluid is well described only in the window between them.

## Checks

1. $\varepsilon_{\mathrm{den}}-3p=(\tfrac12\dot\Xi^{2}+V)-3(\tfrac12\dot\Xi^{2}-V)=4V-\dot\Xi^{2}$ for one homogeneous scalar.
2. The trace's four is the number of dimensions: $\varepsilon_{\mathrm{den}}-3p$ from $\mathrm{diag}(1,1,1,-1)$.
3. $30+16+\tfrac78\cdot16=30+16+14=60$, and $62-60=2=16/8$.
4. Fifteen massless vectors give two polarisations each, hence $30$; eight Weyl fields give two helicities each in four colours, hence $64$.
5. $p=\varepsilon_{\mathrm{den}}/3$ is exact in the relativistic regime and fixes $w$ but not $\varepsilon_{\mathrm{den}}$.
6. At $O(1/N^{0})$ the effective potential depends on $u$ and $w$ only; the deviation is $O(1/N)$.
7. $\ell=1/\sqrt{\mu_{\Xi}}$ is the scale below which the uniform gas description fails.
8. The classical trace vanishes for the connections and the fermions and equals $4V-\sum\dot\Xi^{2}$ for the scalars.

## Summary

The trace identity $\varepsilon_{\mathrm{den}}-3p=4V-\sum\dot\Xi^{2}$ is exact for the scalar sector, and its right-hand side is the only classical contribution: the fifteen massless connections and the eight massless Weyl fields are traceless. So the trace is a scalar-sector quantity, zero at the vacuum and zero for a gas of quanta, non-zero for a coherent mode.

The mean-field fluid is a gas, and a gas is the one case where the equation of state is supplied: $p=\varepsilon_{\mathrm{den}}/3$, with the thermal weight $60$ and the component count $62$ differing by the fermionic $7/8$.

The state space is the two-invariant plane at leading order in $1/N$, and the equation of state lives on it as a surface; a distribution, not the theory, collapses it to a curve — which is the corner's refusal in fluid variables.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\varepsilon_{\mathrm{den}}$, $p$ | the energy density and the pressure; $\rho$ is reserved for the label |
| $4V-\sum\dot\Xi^{2}$ | the scalar sector's classical trace |
| $g_{*}=60$ | the thermal weight: $30$ vectors, $16$ scalars, $\tfrac78\cdot16$ fermions |
| $u$, $w$ | the two invariants on which the free energy depends at leading order |
| $\ell=1/\sqrt{\mu_{\Xi}}$ | the Compton scale at which the mean field's uniformity fails |
| $w=\tfrac13$ | the equation-of-state parameter of a bath of quanta |

## Further Reading

- [The Mean-Field Action Above $M_{\mathrm{VR}}$](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html). The effective potential whose derivatives these pressures are.
- [The Mean-Field Gap Equation Above $M_{\mathrm{VR}}$](the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n.html). Why the saddle is trivial and the phase is a gas.
- [Mean Field Above $M_{\mathrm{VR}}$](../articles_internal/archives/Approximations/mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html). The corner, with the identity and the refusals.
- [The $\mathrm{SU}(4)$ Fluid Equations](su4-fluid-equations-from-the-primordial-action.html). The label chart and the four pressures of the broken phase.
- [The Primordial Vacuum](the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html). The trace's classical zero and its quantum source.
