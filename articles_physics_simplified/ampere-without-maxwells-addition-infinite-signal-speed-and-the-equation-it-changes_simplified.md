# __Ampère Without Maxwell's Addition: Infinite Signal Speed and the Equation It Changes__

----> <a href="../articles_physics/ampere-without-maxwells-addition-infinite-signal-speed-and-the-equation-it-changes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The double limit leaves electrostatics and magnetostatics with no displacement current: infinite signal speed, no waves, and an Ampère law whose divergence forces $\nabla\!\cdot\!\mathbf j=0$. The equation it changes is the continuity equation, and Maxwell's addition is exactly the repair.

$$
\boxed{\;
\nabla\!\cdot\!\mathbf E=\frac{\rho}{\epsilon_0},
\qquad
\nabla\times\mathbf B=\mu_0\mathbf j,
\qquad
\nabla\!\cdot\!\mathbf B=0,
\qquad
\nabla\times\mathbf E=0,
\qquad
\nabla\!\cdot\!\mathbf j=0\ \text{required}
\;}
$$

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. Only one of the two collapses touches the field

$\varepsilon_{\mathrm{cls}}\to0$ changes the matter's currents and not the field's equations: the photon is classical at every value of the action constant. The $v\to0$ collapse does everything. The magnetic field is order $v$ relative to the electric one and its time derivative order $(v)^{2}$, so Faraday's law becomes $\nabla\times\mathbf E=0$ and Ampère's law loses its displacement current, which is of the same order.

### 2. The equation that changes

$$
\nabla\!\cdot\!(\nabla\times\mathbf B)=0=\mu_0\nabla\!\cdot\!\mathbf j
\quad\Longrightarrow\quad
\partial_t\rho+\nabla\!\cdot\!\mathbf j=0\ \text{only if}\ \partial_t\rho=0.
$$

The corner's Ampère law does not approximate Maxwell's; it *asserts* that the current is divergenceless. The continuity equation is the equation it changes, and the displacement current is the term that restores it, since $\nabla\!\cdot\!\epsilon_0\partial_t\mathbf E=\partial_t\rho$.

### 3. Infinite signal speed, no waves

The equations are elliptic: $\nabla^{2}\phi=-\rho/\epsilon_0$ has no $\partial_t^{2}$ term and no propagating solutions. The Coulomb and Biot–Savart fields respond instantaneously, and the Liénard–Wiechert retardation, the $t-r$ argument, becomes $t$. The limit of infinite signal speed is singular: hyperbolic becomes elliptic.

### 4. Where it is exact, and where it fails

| statement | corner | validity |
|---|---|---|
| DC circuit | Kirchhoff's node law | error $\sim(v)^{2}\sim10^{-23}$ for a drift velocity of $3.3\times10^{-12}$ |
| magnetostatics | Biot–Savart | same |
| charging capacitor | $\nabla\!\cdot\!\mathbf j\neq0$ | no solution; the displaced term is the repair |
| antenna | no radiation | the $v^{3}$ field is omitted |

The capacitor is the cleanest counterexample, and it is a counterexample to the field equation, not to the circuit approximation.

### 5. Two different errors

A quasi-static problem with slow time dependence has $\partial_t\rho\neq0$ and needs the displacement current even though the field it produces is numerically tiny. The corner's failure there is not the smallness of the term's field but the inconsistency of the equation that sources it. The article separates the two errors because they are different: one is a truncation, the other is a contradiction.

### 6. The structural point

The corner's field sector is not Maxwell's with a small correction; it is a different system with a different character. The difference is visible in the equation's type and in the identity that fails, and that is why the double limit is a corner and not an approximation.

## What Changes

| equation | corner's form | consequence |
|---|---|---|
| Gauss | $\nabla\cdot\mathbf E=\rho/\epsilon_0$ | unchanged |
| Ampère | $\nabla\times\mathbf B=\mu_0\mathbf j$ | no displacement current |
| continuity | $\nabla\cdot\mathbf j=0$ | steady currents only |
| wave equation | Poisson's | no signal speed |

### 7. The infinite speed's structure

An elliptic equation needs a boundary condition and no initial condition, so the field at a time is fixed by the sources at that same time. The absence of an initial condition is the infinite speed stated as a boundary-value problem's structure, not as a large number.

## What the Article Does Not Claim

- It does not claim the corner is inconsistent; the inconsistency appears only when $\partial_t\rho\neq0$.
- It does not claim the field sector is affected by $\varepsilon_{\mathrm{cls}}\to0$.
- It does not derive Maxwell's equations.
- It does not claim the displacement current is numerically large; it claims it is structurally necessary.

## Five-Sentence Summary

1. The double limit leaves electrostatics and magnetostatics, with the displacement current dropped because it is order $(v)^{2}$.
2. The equations are elliptic: infinite signal speed, no waves, instantaneous Coulomb and Biot–Savart fields.
3. Taking the divergence of Ampère's law forces $\nabla\!\cdot\!\mathbf j=0$, so the continuity equation fails whenever charge accumulates.
4. Maxwell's displacement current is exactly the term that restores continuity.
5. The corner is the DC circuit theory, exact to $(v)^{2}\sim10^{-23}$, and its cleanest failure is the charging capacitor.

## One-Sentence Version

Dropping the displacement current leaves an elliptic field theory with infinite signal speed whose Ampère law forces a divergenceless current — changing the continuity equation — and Maxwell's addition is the term that puts charge conservation back.

## What This Simplification Omits

- The conventions preamble, the order counting's detail, the solutions' derivations, the circuit and magnet applications, the chain's three links, the fifteen-item checks list, the notation table and the further reading.

Kept: the one-collapse observation; the continuity identity; the elliptic character and the absent waves; the validity table; the two-different-errors distinction; the structural point.
