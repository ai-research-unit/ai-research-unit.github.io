# __Two Filters That Never Meet: Invariance and Helmholtz's Conditions (simplified)__

----> <a href="../articles_physics/two-filters-that-never-meet-invariance-and-helmholtz.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Not every equation is some action's Euler–Lagrange equation, and the test that decides is a finite list of algebraic and differential identities on the equation itself — Helmholtz's conditions — while the filter that decides which terms a density may contain is invariance; the two are about different objects, an equation and a term, they are decided by different mathematics, and neither constrains the other, so "the viscous term has no action" and "not admitted, because it is not invariant" are not one sentence.

## The Load-Bearing Ideas

### 1. The two questions, side by side

| | invariance | Helmholtz |
|---|---|---|
| about | a term $T$ in a density | an equation $E$ |
| asks | does $\delta_{\alpha}T=0$ for every generator? | is $DE=(DE)^{\dagger}$ in the $L^{2}$ pairing? |
| mathematics | linear algebra on the candidate space | differential identities on the linearisation |
| depends on the group | yes, essentially | no, not at all |
| answer | admitted, not admitted, admitted after breaking | variational at unit multiplier, at a multiplier, not at all |
| failure means | the term is absent | no density produces this equation |

The rows that matter are the fourth and the last: the second filter has no group in it, and the two failures mean different things — a term's absence and an equation's non-existence are not the same absence, and the corpus's shorthand uses one phrase for both. The confusion is natural because both filters produce the phrase "there is no action for that", but one means the density cannot contain this term and the other means the equation cannot be the variation of any density — and the corpus's cleanest case shows the difference, since a viscous fluid has no gauge group at all, so the phrase as applied to viscosity cannot be the first filter's at any group.

### 2. The test is self-adjointness of the linearisation

Given $E_{a}(\xi,\partial_{\imath}\xi,\partial_{\imath}\partial_{\jmath}\xi)=0$ with $a=1,\dots,N$, the question is not whether a solution can be found — every equation has solutions — but whether $E_{a}=\delta S/\delta\xi_{a}$ for some $S=\int d^{4}r\,\mathcal{L}$ with $d^{4}r=d^{4}x=c\,d^{4}r_{\Phi}$ the older measure (the frame article's $1/c$ is in the measure), where $\delta/\delta\xi_{a}$ is the variational derivative. With $u_{a}$ a variation, $DE$ the linearisation, and the pairing $\langle u,v\rangle=\int d^{4}r\sum_{a}u_{a}v_{a}$, the test is

$$
E\text{ is variational at unit multiplier}\iff DE=(DE)^{\dagger},
$$

the adjoint taken in that pairing for all $u,v$ of compact support; the adjoint moves every derivative by integration by parts and changes its sign once per derivative, which is why the conditions below are differential identities and not algebraic ones. If $E=\delta S/\delta\xi$ then $DE$ is the Hessian of $S$, and a Hessian is symmetric because mixed partials commute; the converse is Helmholtz's theorem, and it is the direction that is not obvious — a self-adjoint linearisation can be integrated along a path in field space, and the integrability of that path integral is the self-adjointness. The theorem is local: it produces a local density when the equation is local and the multiplier is a function of the fields, and the corpus's word "action" means a local density.

### 3. Three checkable conditions for a second-order system

Define the mass matrix $\Lambda_{ab}=\partial E_{a}/\partial(\partial_{\imath}\partial_{\jmath}\xi_{b})$ (symmetrised in $\imath,\jmath$), $A_{ab}=\partial E_{a}/\partial(\partial_{\imath}\xi_{b})$ and $B_{ab}=\partial E_{a}/\partial\xi_{b}$; then $E$ is variational at unit multiplier exactly when, for every $a,b$ and every direction $\imath$,

1. symmetry of the mass matrix, $\Lambda_{ab}=\Lambda_{ba}$;
2. the damping condition, $A_{ab}+A_{ba}=2\,\partial_{\imath}\Lambda_{ab}$;
3. the curl condition, $B_{ab}-B_{ba}=\frac12\partial_{\imath}(A_{ab}-A_{ba})$.

The first says the highest-derivative coefficient is symmetric, as a Hessian's is; the second says the first-order-in-velocity part is the total derivative of the mass matrix, a term removable by a total derivative and unable to survive as genuine damping; the third says the algebraic part is a gradient up to the antisymmetric piece the first-order part may carry. These constrain no solution but the form of the equation, so a single counterexample settles the question with no search over candidate Lagrangians — the test is finite, and it is a differentiation. In the field case $d/dt$ becomes $\partial_{\imath}$ summed over four directions, the total derivative a four-divergence, and the list is unchanged: a field equation and a mechanical equation are graded by the same list.

### 4. Damping: the failure, the escape, and why the escape is not taken

For $E=m\ddot\xi+\gamma\dot\xi+k\xi=0$ with $m,k>0$ and $\gamma\ge0$, the mass matrix $\Lambda=m$ is symmetric, so condition 1 holds, while $A=\gamma$ makes condition 2 read $\gamma+\gamma=2\frac{d}{dt}m=0$, which fails for every $\gamma\ne0$: the term that makes the equation dissipative is precisely the term the condition excludes, and the failure is one line, exact. In words, a first-order term in the equation comes from a first-order term in the density, and a first-order term in a density is a total derivative unless something breaks the integration by parts; in one variable there is nothing to contract with, so a damping that survives the integration by parts is not the variation of anything.

The escape: multiply the equation by a nowhere-zero $\mu(t)$; condition 2 becomes $2\mu\gamma=2\dot\mu m$, so $\dot\mu=(\gamma/m)\mu$ and $\mu=e^{\gamma t/m}$ — the Caldirola–Kanai Lagrangian

$$
\mathcal{L}=\tfrac12e^{\gamma t/m}\bigl(m\dot\xi^{2}-k\xi^{2}\bigr),
$$

whose Euler–Lagrange equation is $e^{\gamma t/m}(m\ddot\xi+\gamma\dot\xi+k\xi)=0$, the damped equation; so a multiplier exists and it is a function of the time alone. The corpus does not take it for three reasons, of which only the third is decisive: the Lagrangian is explicitly time-dependent, so the energy it defines is not conserved and the Hamiltonian is not the physical energy; the multiplier depends on absolute time and not on the state; and the escape does not survive the field case — when the damping is a spatial operator, the multiplier condition 2 demands is $\hat\mu=\exp\bigl(\frac1m\int^{t}\hat\gamma\,dt'\bigr)$ with $\hat\gamma$ an operator on the spatial dependence, which is not a function of the event and is not local, so a multiplier nonlocal in space repairs the equation only by an action nonlocal in space. This separates Rayleigh's function from viscosity: a damping algebraic in the velocity, $\mathcal{R}=\frac12\gamma\dot\xi^{2}$ with force $\partial\mathcal{R}/\partial\dot\xi$, can be absorbed by a time-only multiplier; a damping that is a spatial operator, the $\nu\nabla^{2}\vec v$ of viscosity, cannot be absorbed by any local multiplier, because the operator it must invert is the Laplacian.

### 5. The multiplier is where the corpus's criterion is stricter

Helmholtz allows a multiplier: $E$ is variational up to a multiplier when there is an invertible matrix $M_{ab}$ of functions on the jet with $M_{ab}E_{b}=\delta S/\delta\xi_{a}$. The fluid block's criterion asks a strictly narrower question — is this equation the Euler–Lagrange equation of *this* coordinate, at multiplier one? — and three grades follow: at unit multiplier and a named coordinate the equation is that coordinate's momentum balance; at a nonzero multiplier Helmholtz passes and the criterion fails, so the equation is variational but not as that coordinate's momentum and carries no conjugate charge; with no multiplier and no $S$ neither passes. The middle grade is the interesting one and the corpus meets it twice: the Caldirola–Kanai oscillator, and the combination of the criterion article, where the real part of the field equation multiplied by the conjugate is a genuine equation and not one coordinate's variation. A multiplier destroys the current reading, because it multiplies the current by a matrix that is not the identity, so the object whose divergence vanishes is no longer the momentum of the named coordinate: at multiplier one the equation's own left side is the divergence, at any other multiplier it is a linear combination of divergences. So the criterion implies Helmholtz at unit multiplier, but not conversely — it is strictly stronger, and every failure of Helmholtz is a failure of the criterion while not every failure of the criterion is a failure of Helmholtz.

### 6. The interaction is one-way, and passing Helmholtz is not having an admitted term

A group cannot manufacture a density: invariance is a condition on a density and not a construction of one, so if the linearisation is not self-adjoint no group's invariance requirement can create an action. As a containment, the variation map takes densities onto the variational equations; invariance selects a subspace of the densities and Helmholtz characterises the image, and narrowing the domain cannot enlarge the image — so a non-variational equation is non-variational in every sector, and the group does not bound what Helmholtz can accept.

The converse error is that a carrier can pass the second filter and carry no admitted term: a massless abelian vector before gauge fixing has a quadratic kernel satisfying Helmholtz, and the kernel is not invertible — the gauge orbit being a flat direction — and non-invertibility is not non-existence of an action but the absence of a propagator, a different diagnosis with a different repair. A non-invertible kernel is repaired by a term (gauge fixing, or ghosts) added to an action that exists; a non-variational equation is repaired by nothing, because the obstruction is in the equation's structure. Hence four grades must be kept apart: variational at unit multiplier and invertible (Klein–Gordon, Proca); variational but not invertible (Maxwell, Yang–Mills); variational at a constant local multiplier (Dirac, with $\gamma_{0}$, which is the $\bar{\tilde\Xi}$ multiplier); and not variational at any local multiplier (the viscous term). Only the fourth is Helmholtz's veto — the second is gauge degeneracy, the third a change of pairing — and reading the second as the fourth is why gauge fixing must not be described as repairing a missing action.

## What the Article Does Not Claim

- It does not claim the filters are unrelated in practice: they are sequential in the construction and independent in their verdicts — a term failing invariance is absent, and the resulting equation is what Helmholtz then grades.
- It does not claim Helmholtz is the tighter filter: in the corpus it vetoes exactly one thing, the viscous term, and passes every carrier used, while invariance excludes far more (every gauge mass, every non-invariant contraction, every wrong reality type) — the emphasis is not that one is deep and the other shallow.
- It does not settle whether the viscous equations might become variational in an enlarged setting — a nonlocal action, an operator multiplier, hidden degrees of freedom are all outside the corpus's definition of action as a local density.
- It does not decide sign, normalisation, stability, a single-history reading of dissipation, or uniqueness of the multiplier; a variational equation has infinitely many actions differing by a constant, a total derivative and a positive factor, and any constant multiple of an admissible multiplier is admissible.
- It does not claim global existence: Helmholtz's conditions are local integrability conditions, like a closed form that is not exact, and a reader applying them to a patched object such as a connection on a nontrivial bundle must state which patch — the corpus's actions are global by construction, so the local theorem suffices here.

## Five-Sentence Summary

1. Invariance asks whether a term is allowed inside a density; Helmholtz asks whether an equation comes from any density at all, testing the self-adjointness of the equation's linearisation in the field pairing.
2. For a second-order system that test is three conditions — symmetric mass matrix, first-order part equal to the total derivative of the mass matrix, algebraic part a gradient up to the antisymmetric piece.
3. The damped oscillator fails the second condition for every $\gamma\ne0$, and the Caldirola–Kanai multiplier $e^{\gamma t/m}$ repairs only algebraic damping, leaving viscosity, a spatial operator, with no local multiplier and hence no local action.
4. The corpus's criterion is Helmholtz at multiplier one and one coordinate, so it is strictly stronger, and the grades — unit multiplier, nonzero multiplier, no multiplier, and separately non-invertibility — must not be conflated.
5. The interaction is one-way: invariance selects a subspace of densities and Helmholtz characterises their image, so no group can manufacture a density, while passing Helmholtz does not mean an admitted term exists.

## One-Sentence Version

Invariance and Helmholtz answer different questions about different objects — a term's place in a density and an equation's provenance from any density — and neither constrains the other, which is why the viscous term's failure is a failure of self-adjointness, group-blind and final, and not a statement about symmetry.

## What This Simplification Omits

- The framing about the corpus's most-quoted and most-used sentences, the note on what the corpus adds to Helmholtz and why the article sits where it does, the pairing's provenance in the algebra, the composition paragraph ordering the filters, the summary of notation, the summary, and the further reading.

Kept: the six-row side-by-side table with both critical rows and the viscous-fluid argument; the problem statement, the self-adjointness criterion, the Hessian and converse-theorem argument and the locality remark; all three conditions with their readings and the mechanical-to-field transcription; the damped oscillator's exact failure, the integration-by-parts explanation, the Caldirola–Kanai multiplier with all three reasons and the operator multiplier, and the Rayleigh-versus-viscosity separation; the multiplier definition and all three grades, the two meetings of the middle grade and the current argument; the containment argument, the non-invertibility-versus-non-existence distinction with its two repairs, and all four grades; and all five disclaimers.
