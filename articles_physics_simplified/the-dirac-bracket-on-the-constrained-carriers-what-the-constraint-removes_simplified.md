# __The Dirac Bracket on the Constrained Carriers: What the Constraint Removes (simplified)__

----> <a href="../articles_physics/the-dirac-bracket-on-the-constrained-carriers-what-the-constraint-removes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A second-class constraint breaks the Poisson bracket and must be replaced by the **Dirac bracket**. On the fermion the result is matrix-valued, symmetric under exchange, and that symmetry is the entire source of the anticommutator.

**Symbols:** $\chi_a$ constraints; $C_{ab}=\{\chi_a,\chi_b\}$; $(C^{-1})^{ab}$ its inverse; $\{\,,\,\}_{\mathrm D}$ the Dirac bracket.

## The Load-Bearing Ideas

### 1. Why a second-class constraint breaks the bracket

If $\chi\approx0$ but $\{\chi,F\}\neq0$, the bracket is not a bracket on the surface: it does not preserve it. The bracket must be modified to agree with itself on the surface.

### 2. The modification

Subtract the part of the bracket that points off the surface, using the inverse of the constraint matrix as the metric. That is the Dirac bracket, and its three properties — agreement on the surface, antisymmetry, Jacobi — are checked in one line each.

### 3. The fermion's matrix

The constraints are the vanishing of the conjugate momenta, and their bracket is $i\gamma^{0}\delta^{3}$. The inverse exists because $(\gamma^{0})^{2}=1$, and the projected bracket of the fields is $-i\gamma^{0}\delta^{3}$.

### 4. Why the matrix matters

It means the fermion's canonical pair is $(\psi,\psi^{\dagger})$ with a matrix bracket, not $(\psi,\bar\psi)$ with a scalar one. The spinor structure enters the bracket itself, and that structure survives into the anticommutator.

### 5. Where the sign comes from

The fermion's fields are Grassmann-valued, so exchanging them costs an extra minus that cancels the bracket's antisymmetry. The net bracket is symmetric, and a symmetric bracket promotes to an anticommutator. The sign is the bracket's, not the promotion's.

### 6. What the constraint removes

Four of the eight real components. That is a **redundancy**, not a particle: the two spins and the antiparticle are all still there. The Dirac equation then halves the remaining four on shell.

### 7. Why the photon is different

Its constraints are first class, so its matrix is singular and has no inverse. There is no Dirac bracket to construct; the redundancy is removed by a gauge choice instead, and a gauge parameter is the price.

### 8. Why the chain matters

First-order kinetic term, singular momentum map, second-class constraints, matrix bracket with Grassmann symmetry, anticommutator. Each arrow is a computation, and together they derive what is usually postulated.

## The Construction, in Words

**Step one.** Find the second-class set. For the fermion it is four constraints: two primary and two secondary.

**Step two.** Compute the matrix of their brackets. It is off-diagonal in the constraint index and proportional to $\gamma^{0}$ in spinor space.

**Step three.** Invert it. The inverse is $-i\gamma^{0}$ on the opposite block.

**Step four.** Project the field bracket. The result is a matrix-valued delta function, and it agrees with the equal-time limit of the Dirac propagator.

**The check.** If the projected bracket did not agree with the propagator's equal-time limit, the construction would be inconsistent. It does agree, and the agreement is the whole justification.

## What This Does Not Show

It does not tell you that the fermion *must* be quantised with an anticommutator — for that you also need the spin–statistics theorem's necessity argument. It does not handle the photon, whose constraints are of the other type. And it does not remove a particle: a reader who thinks the constraint deletes a component of the electron has confused a redundancy with a degree of freedom.

## If You Remember One Thing

The constraint removes a redundancy and leaves a sign. The redundancy is the spinor's extra description; the sign is the anticommutator. One computation, both results.
