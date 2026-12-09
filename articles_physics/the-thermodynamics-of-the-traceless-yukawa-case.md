# __The Thermodynamics of the Traceless-Yukawa Case: The Parent's Bath and the Traceless Yukawa__

----> <a href="../articles_physics_simplified/the-thermodynamics-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The thermodynamic description is built from the fluid's densities and from the fermionic bath. What does the deletion change in the bath, in the stress tensor and in the equation of state?

**The answer.**

$$
\boxed{\;\text{the bath, the stress and the trace identity are the parent's; the Yukawa's contribution to the equation of state is one structure's instead of two, and the trace direction carries no fermionic degrees of freedom.}\;}
$$

**The two statements.** The first is a non-change: the thermodynamic construction is a functional of the action's stress tensor, and the deletion changes one term of the fermionic stress while leaving the scalar's and the gauge's alone. The second is the case's one physical consequence: the trace direction's degeneracy count is the scalar's, because no fermion species couples to it.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$, in the parent's bath. The thermodynamics is the parent's.

**Position.** The thermodynamic stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A connector.

## The Bath

**What the bath is.** The parent's thermal state is specified by the four label pressures $p_{k}$ and one temperature, with the trace of the stress tensor supplying the relation among them. The state is not derived from the action alone: the temperature is an input, and the article's title says so.

**What the case's bath is.** The same, because the state's specification is a property of the fluid's chart and of the Hamiltonian's structure, not of a Yukawa coefficient. The four label pressures exist because the chart has four densities; they exist in the case for the same reason.

**What the deletion does to the bath's content.** The bath's species list is the field content: fifteen connections, eight Weyl fields, one Hermitian scalar. The list is unchanged. What changes is one coupling between a species and a scalar direction.

## The Stress Tensor

**The classical stress.** It is the Noether stress of the action plus the improvement the parent uses. The scalar's and the gauge's parts are the parent's; the fermion's part contains the mass matrix.

**The fermion's part.** Its mass-dependent term is proportional to the mass matrix's invariants — $\operatorname{tr}M^{2}$ and the higher ones — with $M=y\Xi_{0}$. The trace part of the parent's mass matrix is absent, so the fermion's contribution to the stress is the traceless one's.

**The trace identity.** The classical trace of the stress is proportional to the potential's departure from scale invariance plus the mass terms. The case's identity is the parent's with one substitution, and the substitution changes no coefficient of the identity's structure: the trace is still the potential's plus the masses'.

**The quantum trace.** The anomaly's contribution is the parent's, because the content is. The case adds no anomalous term, since a Yukawa coefficient does not enter the trace anomaly's coefficient.

## The Equation of State

**The Yukawa's contribution.** In the parent, the fermionic contribution to the equation of state is a function of the two mass structures: the traceless one and the trace one. In the case it is a function of the traceless one alone.

**What that means numerically.** The pressure's fermionic term is a sum over the mass eigenvalues of a standard function. On the reference direction the eigenvalues are $-3yv$ and $+yv$ three times, so the sum is one heavy term and three light ones — the same structure [the effective-theory article](the-effective-theory-of-the-traceless-yukawa-case.html) computes at one loop, read at finite temperature.

**What it does not mean.** It does not mean the equation of state is the parent's with a small correction. The trace structure's contribution is absent, not small: at $\operatorname{tr}\Xi\neq0$ the parent's fermionic pressure has a term the case does not have at all.

**Where the two coincide.** At $\operatorname{tr}\Xi=0$ the two mass structures coincide — the trace term vanishes and the matrix term is traceless — so the case's equation of state equals the parent's on the traceless surface. That is the same coincidence the mass ratio records at $\tau=0$, seen at the level of the bath.

## The Trace Direction's Degeneracy

**The statement.** The trace direction is one real scalar with no fermionic partner. Its degeneracy count in the bath is the scalar's, and its coupling to the connection is through commutators, which vanish on the identity.

**What that implies for the bath's bookkeeping.** A species count that includes fermions coupled to each scalar direction would overcount the trace direction by the fermion's degeneracy. The case's count does not: the trace direction's fermionic multiplicity is zero, because its coupling is zero.

**The contrast with the parent.** In the parent the trace direction couples to fermions through $y'$, so it has a fermionic multiplicity like any other direction. The case's bath is therefore not the parent's bath with a parameter set to zero: one direction's species content is different, and the difference is a count and not a coupling.

## The Fermionic Pressure, Written

**The pressure is a sum over the mass eigenvalues, and the sum is the case's whole content.** For a fermion line with two helicities and mass $m_{i}$,

$$
p_{\xi}=T\sum_{\imath=1}^{4}2\int\frac{d^{3}k}{(2\pi)^{3}}\;\ln\Bigl(1+e^{-\beta\sqrt{k^{2}+m_{i}^{2}}}\Bigr),
\qquad \beta=\frac{1}{T},
$$

with $m_{i}$ the eigenvalues of $y\Xi_{0}$. The four-term sum is one heavy term and three light ones on the reference direction, and no fifth term exists for the trace direction.

**The relativistic limit.** For $m_{i}\ll T$ the logarithm expands to $\frac{7\pi^{2}}{360}T^{4}$ per helicity plus $-\frac{m_{i}^{2}T^{2}}{24}$, so the pressure is

$$
p_{\xi}\;\simeq\;\frac{7\pi^{2}}{45}T^{4}-\frac{2T^{2}}{24}\sum_{\imath}m_{i}^{2}
=\frac{7\pi^{2}}{45}T^{4}-\frac{T^{2}}{12}\operatorname{tr}\mathbb M^{2},
$$

and $\operatorname{tr}\mathbb M^{2}=12y^{2}v^{2}$ on $D$. The leading term is the count of eight states; the correction is the mass matrix's second invariant, which is the same object the one-loop potential's divergent part carries.

**The non-relativistic limit.** For $m_{i}\gg T$ the pressure is Boltzmann-suppressed, $p_{\xi}\propto T^{4}\sum_{\imath}d_{i}(m_{i}/T)^{2}K_{2}(m_{i}/T)$, and the heavy line's term carries $e^{-3yv/T}$ against the light lines' $e^{-yv/T}$. The ratio of the two exponentials is $e^{-2yv/T}$ — the mass *difference*, not the mass ratio, because a Boltzmann factor is exponential in the mass and not in a power of it.

**Why the exponents matter for the case's number.** The number $3$ is a ratio of masses; $27$ is a ratio of fourth powers; and $e^{-2yv/T}$ is neither. A reader who finds a $27$ in a Boltzmann suppression has confused the quartic invariant with the exponential. The case's arithmetic appears in three different shapes at three different places, and they are all the same $3$ at bottom.

## The Four Pressures, Tabulated

**The bath's bookkeeping, written as a table.** The four label pressures are the diagonal entries of the stress in the eigenvalue frame, and each receives the contributions of the species that couple to that label.

| label | scalar's contribution | gauge's contribution | fermion's contribution |
| --- | --- | --- | --- |
| $k=1$ | $\rho_{1}$'s potential and kinetic terms | the connection's, through $[t_{a},\Xi]$ | $m_{1}^{2}$-dependent, with $m_{1}=-3yv$ on $D$ |
| $k=2,3,4$ | the same, with $\rho_{k}$ | the same | $m_{k}^{2}$-dependent, with $m_{k}=+yv$ on $D$ |

**Which column the deletion moves.** The third, and only its first column's entry: the fermion's contribution per label is the mass matrix's diagonal entry, and the parent's has an extra $y'(\operatorname{tr}\Xi)$ on every label. So the case's table differs from the parent's by a term that is the *same* on all four labels.

**Why that matters.** A term common to all four label pressures shifts the total pressure and not the pressure differences. The equation of state's *differences* — the ones that decide whether the fluid is isotropic and how the labels equilibrate — are untouched; only the overall normalization moves, and only off the traceless surface.

**The check.** Set $t=0$: the common term vanishes and the two tables coincide. Set $y'=0$ in the parent instead and keep $y\Xi$: the common term is $4\cdot\tfrac{y}{4}\operatorname{tr}\Xi=y\operatorname{tr}\Xi$ on every label, which is the naive reading's table and not the case's.

## The Trace Identity, Written

**The classical identity.** For a theory with a scalar potential and mass terms,

$$
T^{\mu}_{\ \ \mu}=4V-\sum_{\phi}\phi\frac{\partial V}{\partial\phi}+\text{mass terms},
$$

and for the case the sum runs over the scalar's components and the fermion's mass term. The fermion's contribution is $\bar\xi\mathbb M\xi$, which is the same bilinear the fluid article writes.

**The quantum correction.** The trace anomaly adds $\frac{\beta(g_{4})}{2g_{4}}F^{2}$ plus the Yukawa sector's contribution, and the gauge part is the parent's because $\beta$ is. The Yukawa sector's part is proportional to the anomalous dimension of the mass operator, which is one number in the case instead of a two-by-two matrix.

**What the identity does not say.** It does not say the trace vanishes. It says the trace is the departure from scale invariance, and the case's departure is the parent's minus the trace-Yukawa term. The identity is therefore a third place — after the mass matrix and the potential — where the deletion's effect is a single subtracted term.

**The one-direction statement.** Evaluated on a background that moves only $t$, the classical identity's fermion term is zero and the identity reduces to the scalar's: $T^{\mu}_{\ \ \mu}=4V-t\,\partial_{t}V$, with $\partial_{t}V$ the quantity the chain article computes. So the trace direction's thermodynamics is the potential's, exactly as its force is.

## The Three Limits of the Bath

**The bath has three regimes, and the case's content sits in one of them.**

| regime | condition | the fermionic pressure | where the case's number appears |
| --- | --- | --- | --- |
| relativistic | $T\gg3\lvert y\rvert v$ | eight states' Stefan–Boltzmann value | nowhere: the mass matrix's trace corrects at $T^{2}$ |
| split | $\lvert y\rvert v\ll T\ll3\lvert y\rvert v$ | three light states plus a Boltzmann-suppressed heavy one | the mass ratio, as an exponential |
| non-relativistic | $T\ll\lvert y\rvert v$ | four Boltzmann-suppressed states | the ratio of exponentials, $e^{-2\lvert y\rvert v/T}$ |

**Why the middle regime is the case's.** Because it is the only one where the four eigenvalues are visibly unequal: in the relativistic limit they are all light and the matrix enters only through its second invariant; in the deep non-relativistic limit all four are frozen and the pressure is exponentially small. The middle regime is where one line is heavy and three are light — the spectrum the reference direction produces.

**What the table says about the deletion.** The trace structure's contribution would add a common mass to all four states, shifting the crossover temperature of all four together. The case's crossover is one line's, and the three light lines' crossover is the other's: the bath has two scales, not one, and the gap between them is $2|y|v$.

**The honest limit.** None of the three regimes is derived from the action's parameters alone, because the temperature is an input. The table classifies the possible baths; it does not choose among them.

## What the Article Does Not Do

**It does not solve the thermodynamics.** The bath's specification, the temperature and the equation of state's derivation are the parent's.

**It does not compute a free energy.** The free energy's fermionic term is named and its structure stated.

**It does not supply a temperature.** The action does not supply one, and the case does not either.

## Checks

1. The bath's specification — four label pressures and one temperature — is the parent's.
2. The species list is unchanged: fifteen connections, eight Weyl fields, one Hermitian scalar.
3. The scalar's and gauge's stress are the parent's; the fermion's mass term carries $\Xi_{0}$.
4. The classical trace identity is the parent's with one substitution.
5. The quantum trace anomaly is unchanged, because the content is.
6. The fermionic pressure is one structure's, not two.
7. At $\operatorname{tr}\Xi=0$ the case's equation of state equals the parent's.
8. The trace direction's fermionic multiplicity is zero, because its coupling is zero.

## Summary

The case's thermodynamics is the parent's: the same bath, the same four label pressures, the same trace identity and the same quantum anomaly. The one change is in the fermionic contribution to the equation of state, which is one structure's instead of two, and in the trace direction's degeneracy, which has no fermionic part because the direction couples to no fermion. At $\operatorname{tr}\Xi=0$ the two theories' equations of state coincide, for the same reason their mass ratios do at $\tau=0$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $p_{k}$ | the four label pressures |
| $T^{\mu}_{\ \nu}$ | the stress tensor |
| $M$ | $y\Xi_{0}$, the mass matrix in the fermionic stress |
| degeneracy | the species count a direction carries in the bath |

## Further Reading

- [The Effective Theory of the Traceless-Yukawa Case](the-effective-theory-of-the-traceless-yukawa-case.html). The same mass structure at one loop.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
