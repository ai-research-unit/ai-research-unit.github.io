# __The Constraints of the Three Carriers: Gauss, the Lorenz Condition, and the First-Order Pair (simplified)__

----> <a href="../articles_physics/the-constraints-of-the-three-carriers-gauss-the-lorenz-condition-and-the-first-order-pair.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The three carriers give one example of each constraint type: the photon's constraints are **first class**, the fermion's are **second class**, and the scalar has **none**.

**Symbols:** $\tilde\pi$ a canonical momentum; $\chi$ a constraint; $C_{ab}=\{\chi_a,\chi_b\}$ the constraint matrix; "first class" = brackets vanish on the constraint surface; "second class" = the matrix is invertible.

## The Load-Bearing Ideas

### 1. What a constraint is

A constraint is a relation among the canonical variables that must hold but that the Lagrangian does not solve for you. It arises because the map from velocities to momenta is not invertible: the Lagrangian is singular.

### 2. The photon's pair

The momentum conjugate to $A_0$ vanishes — that is the primary constraint. Requiring it to stay zero gives Gauss's law. The two are first class: their brackets with each other vanish on the surface, and they generate the gauge transformations.

### 3. Why first class needs a gauge choice

A first-class constraint does not reduce the physical degrees of freedom by itself; it signals a redundancy. To remove it you must also choose a condition — the Lorenz condition is the covariant choice — and only then do the two together become second class.

### 4. The fermion's pair

The fermion's kinetic term is first order, so the momentum conjugate to $\psi$ is built from $\psi^{\dagger}$ and contains no time derivative. The map is singular, and the primary constraints are second class: their bracket matrix is invertible, proportional to $\gamma^{0}$.

### 5. Why the fermion has no gauge freedom

Because its constraints are second class. There is no redundancy to remove, so no gauge condition is needed and no gauge parameter appears in its propagator. The photon has one; the fermion does not.

### 6. The scalar is unconstrained

Its kinetic term is second order and its momentum map is invertible. It is the only carrier with no constraints, and that regularity is why it is the calibration case for everything else.

### 7. What the constraint type determines

Whether you need a Dirac bracket (second class) or a gauge choice (first class), whether the propagator carries a gauge parameter, and whether the promotion produces a commutator or an anticommutator.

### 8. The three types, in one line each

First class: a redundancy, removed by a choice. Second class: an invertible matrix, removed by a bracket. None: a regular system, removed by nothing.

## The Dirac–Bergmann Algorithm, in Words

**Step one.** Compute the canonical momenta and find the primary constraints: the equations that do not determine a velocity.

**Step two.** Require each primary constraint to be preserved in time. The requirement either gives a new (secondary) constraint or fixes a Lagrange multiplier.

**Step three.** Repeat until the algorithm closes. The set of constraints you end with is the theory's constraint structure.

**Step four.** Classify: compute the bracket matrix. If it is invertible, the set is second class and the Dirac bracket exists. If it is singular, the set is first class and the singular vectors are the gauge generators.

**The photon's run.** Two constraints, first class, gauge freedom. **The fermion's run.** Four constraints, second class, no gauge freedom. **The scalar's run.** No constraints at all.

## What This Does Not Show

It does not show that the constraint structure is unique: a different Lagrangian form for the same physics can have a different constraint set, and the physics is the same. It does not compute the brackets' values beyond the fermion's matrix. And it does not prove that the model's three cases exhaust Dirac's classification — they illustrate it, three cases out of three.

## If You Remember One Thing

The photon's constraint is a redundancy you remove by choosing; the fermion's is a matrix you remove by inverting. That is the whole difference between the two statistics.
