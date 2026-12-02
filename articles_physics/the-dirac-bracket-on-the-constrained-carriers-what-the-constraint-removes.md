# __The Dirac Bracket on the Constrained Carriers: What the Constraint Removes__

----> <a href="../articles_physics_simplified/the-dirac-bracket-on-the-constrained-carriers-what-the-constraint-removes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** When a constraint set is second class, the Poisson bracket is inconsistent and must be replaced by the **Dirac bracket**. The Dirac bracket agrees with the Poisson bracket on the constraint surface, has vanishing brackets with the constraints everywhere, and — on the fermion — produces an antisymmetric matrix whose sign is the sign of the anticommutator after promotion. The constraint removes one redundant component, not one particle, and the sign it leaves behind is the entire difference between the two statistics.

**Why the bracket must change.** A second-class constraint is an equation that the bracket itself violates. If $\chi\approx0$ is a constraint but $\{\chi,\text{anything}\}\neq0$, then the bracket of an observable with $\chi$ is an equation that is not zero on the surface, and the algebra is not the algebra of the surface. The Dirac bracket is the unique modification that restores consistency and preserves the bracket's algebraic properties.

**Why the photon does not need it.** The photon's constraints are first class, so their bracket matrix is singular and cannot be inverted; the Dirac construction does not apply. The photon's constraints are removed by *gauge fixing*, not by a bracket modification. The difference between the two treatments is the difference between first and second class, and it is the same difference that separates the two statistics.

**What the article computes.** The Dirac bracket for the fermion, explicitly: the constraint matrix, its inverse, the projected bracket, and the sign. The sign is the article's real subject, because it is the one piece of the model that survives into the quantum theory as a *qualitative* difference rather than a numerical one.

**Standing.** The constraints of 1.3, in the Dirac–Bergmann form. The computation is standard; what the article adds is the identification of the sign with the fermionic sign, which the corpus's other articles assert and this one derives.

## The Formula

**The definition.** Given second-class constraints $\chi_a$ with invertible matrix $C_{ab}=\{\chi_a,\chi_b\}$,

$$
\{F,G\}_{\mathrm D}=\{F,G\}-\{F,\chi_a\}\,(C^{-1})^{ab}\,\{\chi_b,G\} .
$$

**The three properties, each checked in one line.**

*Agreement on the surface.* If either $F$ or $G$ is a constraint, the first term is the bracket with a constraint, and the second subtracts exactly it. So $\{F,\chi_a\}_{\mathrm D}=0$ identically.

*Antisymmetry.* $C$ is antisymmetric, $C^{-1}$ is antisymmetric, and the two cross terms combine to give antisymmetry.

*Jacobi.* The subtracted term is a projector onto the constraint surface composed with $C^{-1}$, and the composition is a Poisson tensor on the surface; the Jacobi identity follows from the Poisson one.

**What the formula does.** It replaces the bracket by the bracket *pulled back* to the constraint surface. That is the geometric content: the Dirac bracket is the Poisson bracket of the reduced phase space, expressed in the coordinates of the unreduced one.

**Why the formula is well defined.** Because $C$ is invertible. That is the definition of second class, and it is the reason the construction is unavailable for first-class constraints: their $C$ is singular, and there is no $C^{-1}$ to subtract.

## The Fermion, Computed

**The constraint set.** From 1.3: $\chi_1=\tilde\pi_{\bar\psi}\approx0$ and $\chi_2=\tilde\pi_\psi-i\bar\psi\gamma^{0}\approx0$. The two are the primary constraints; the secondary ones are the spatial Dirac equation and its conjugate, and the algorithm closes on a set of four.

**The matrix.** The nonvanishing brackets are between $\chi_1$ and $\chi_2$:

$$
\{\chi_1(\vec r),\chi_2(\vec r')\}=i\gamma^{0}\,\delta^{(3)}(\vec r-\vec r') ,
$$

so $C$ is block off-diagonal with blocks $\pm i\gamma^{0}\delta^{(3)}$.

**The inverse.** $\gamma^{0}$ is its own inverse ($(\gamma^{0})^{2}=1$), so

$$
(C^{-1})^{12}=-i\gamma^{0}\,\delta^{(3)}(\vec r-\vec r') .
$$

The inverse exists and is proportional to $\gamma^{0}$, which is the matrix that will appear in the promoted anticommutator.

**The projected bracket.** For two fermion fields,

$$
\{\psi(\vec r),\bar\psi(\vec r')\}_{\mathrm D}=-i\gamma^{0}\,\delta^{(3)}(\vec r-\vec r') ,
$$

which is the equal-time limit of the Dirac propagator $S(r-r')$ from 2.1. The bracket is now a matrix-valued delta function and not a scalar one.

**What the $\gamma^{0}$ does.** It is the statement that the fermion's canonical pair is not $(\psi,\bar\psi)$ with a scalar bracket but $(\psi,\psi^{\dagger})$ with a matrix one. The matrix structure is the spinor's, and it is what makes the promoted anticommutator matrix-valued rather than scalar.

## The Sign

**Where the sign enters.** The promotion of 2.3 maps $\{\,,\,\}_{\mathrm D}\to\frac{1}{i\hbar}[\,,\,]_{\pm}$. The choice of $\pm$ is not free: the bracket's *symmetry* decides it. A bracket that is antisymmetric under exchange promotes to a commutator; a bracket that is symmetric under exchange promotes to an anticommutator.

**Why the fermion's bracket is symmetric.** The Dirac bracket of two Grassmann-valued fields is symmetric under the exchange of the two fields, because the Grassmann nature supplies a minus sign that the antisymmetry of $C^{-1}$ cancels. That is the sign that the constraint structure produces, and it is the reason the fermion's promotion gives an anticommutator.

**Why the photon's and the scalar's are antisymmetric.** Their fields are ordinary (commuting) numbers, no Grassmann sign is available, and the bracket's antisymmetry survives into the promotion as a commutator.

**The chain, restated.** First-order kinetic term $\Rightarrow$ singular Legendre transform $\Rightarrow$ second-class constraints $\Rightarrow$ Dirac bracket with a Grassmann-compatible symmetry $\Rightarrow$ anticommutator. Each arrow is a computation, and the article has now done all four.

**What the sign is not.** It is not a choice made at promotion. A reader who thinks one *chooses* the anticommutator for fermions has the logic backwards: the constraint structure chooses it, and the promotion follows. 2.3 states the promotion as a postulate but the postulate's *form* is fixed by this article.

## What the Constraint Removes

**The count.** The four second-class constraints remove four of the eight real components of $(\psi,\bar\psi)$, leaving four. The Dirac equation then halves those four to two on shell. So the constraint removes a *redundancy*, and the equation removes a *degree of freedom*; the two removals are different in kind.

**What it does not remove.** It does not remove a particle, a polarisation, or a species. The fermion still has its two spin states and its antiparticle. A reader who says "the constraint removes the fermion's third component" has confused the Dirac spinor's four components with four particles; there is no third component to remove, only a redundant description of the same two.

**Why the redundancy exists.** Because the fermion's kinetic term is first order: a first-order equation for a four-component object has a two-dimensional solution space, and the canonical formalism, which is built for second-order equations, sees four components and needs two constraints to reduce them. The redundancy is the mismatch between the equation's order and the formalism's assumptions.

## The Photon, for Contrast

**Why no Dirac bracket.** The photon's $C$ is singular, so $(C^{-1})$ does not exist and the formula does not apply. The photon's constraints are removed by choosing a gauge — a condition that intersects each gauge orbit once — and the resulting bracket is the Dirac bracket of the *gauge-fixed* system, which is a different construction.

**What the gauge choice costs.** A gauge choice breaks covariance. The Lorenz condition keeps it; the Coulomb condition does not. The price of either is that the bracket is defined only on the gauge slice, and the statement that physical amplitudes do not depend on the slice is 3.8's theorem.

**Why the contrast matters.** The photon's constraint is removed by a *choice* and the fermion's by a *computation*. The first introduces a gauge parameter; the second introduces a sign. Those are the two things the quantum theory inherits, and they are the two things 3.8 and 2.3 respectively handle.

## The Calculation Written Out

**The fermion's constraint matrix.** With $\chi_1=\tilde\pi_{\bar\psi}$ and $\chi_2=\tilde\pi_\psi-i\bar\psi\gamma^{0}$, the only nonvanishing bracket is $\{\chi_1(\vec r),\chi_2(\vec r')\}=i\gamma^{0}\delta^{(3)}(\vec r-\vec r')$. The matrix is $2\times2$ in the constraint index and $4\times4$ in spinor space, and its off-diagonal blocks are $\pm i\gamma^{0}\delta$.

**The inverse.** Because $(\gamma^{0})^{2}=1$, the inverse is $-i\gamma^{0}\delta$ on the opposite off-diagonal block. The inverse's existence is the second-class condition, and its proportionality to $\gamma^{0}$ is the seed of the anticommutator's matrix structure.

**The projected bracket.** Sandwiching the Poisson bracket of two fields between the projector and the inverse gives $\{\psi,\bar\psi\}_{\mathrm D}=-i\gamma^{0}\delta^{(3)}$. The bracket is a matrix-valued distribution, and its matrix is the same $\gamma^{0}$ the Hamiltonian contains.

**The secondary constraints.** Evolving $\chi_1$ and $\chi_2$ gives the spatial Dirac equation and its conjugate, which are second class with the primary ones. The four-constraint set's matrix is block diagonal, and its inverse is the four-block inverse of the primary part, so the projected bracket of the fields is unchanged.

**The check against the propagator.** The equal-time limit of the Dirac propagator's $S(r-r')$ is $-i\gamma^{0}\delta^{(3)}(\vec r-\vec r')$, which is the projected bracket. The agreement is not a coincidence: both are the inverse of the same operator, and the bracket is the operator's antisymmetric part on the equal-time surface.

**The count.** Eight real components, four constraints, four surviving. The four are the spinor's, and the Dirac equation halves them on shell. The constraint removes a redundancy and the equation a degree of freedom, and the two removals are independent.

## Where the Sign Comes From

**The Grassmann sign.** A Grassmann variable's bracket with another is symmetric under exchange, because exchanging two Grassmann objects costs two minus signs and the bracket's antisymmetry costs one. The net is a plus, and the bracket is symmetric.

**The matrix's sign.** The inverse $C^{-1}$ is antisymmetric in the constraint index and proportional to $\gamma^{0}$ in spinor space. The antisymmetry is the bracket's, and the $\gamma^{0}$ is the dynamics'. The two are separate, and only the first decides the statistics.

**The promoted sign.** A symmetric bracket promotes to an anticommutator, and an antisymmetric one to a commutator. The fermion's is symmetric, so its promotion is an anticommutator, and the sign is the bracket's and not the promotion's.

**What would change the sign.** A bosonic field with a symmetric bracket. The model has none, because its bosons' kinetic terms are second order and their fields commute. A theory with a *bosonic* Grassmann field would have one, and such a field is not a boson in the ordinary sense.

## The Reader's Objections

**"Why can't the constraint simply be solved?"** Because solving it — setting $\tilde\pi_{\bar\psi}=0$ — is not a projection onto the constraint surface in the bracket's sense. The Dirac bracket is the unique modification that makes the solved theory's bracket agree with the unsolved one's on the surface, and "substituting zero" does not do that.

**"Why is the constraint's matrix invertible for the fermion and not the photon?"** Because the fermion's constraint set is second class and the photon's is first class. The invertibility is the definition, and the difference is the kinetic term's order: first order for the fermion, second for the photon.

**"Is the Dirac bracket unique?"** Up to the choice of constraint basis, yes. A different basis changes $C$ and $C^{-1}$ by a similarity transformation, and the projected bracket is invariant. The uniqueness is the statement that the bracket is a property of the surface and not of the coordinates.

**"Does the bracket depend on the gauge?"** Not for the fermion, whose constraints leave no gauge freedom. For the photon the bracket is defined after a gauge choice, and 3.8's theorem is the statement that physical quantities do not depend on it.

## The Bracket and the Constraint Surface

**What survives.** Observables that commute with the constraints keep their brackets; the others are not observables. The physical algebra is the constraint's commutant, and the reduction is the statement of that.

**The fermion's case.** Every bosonic bilinear commutes with the constraints, so every meson-like observable survives. The bracket's matrix structure is felt only by the fermion fields themselves.

**The photon's case.** Only gauge-invariant functionals commute with Gauss's law, so the physical algebra is the algebra of field strengths. The potential is not an observable, and the bracket of two potentials is a convention.

**The reduction's order.** Reduce first, then promote — or promote the Dirac bracket with the constraints already imposed. The two orders agree, and the agreement is the statement that the reduction and the quantisation commute.

**The anomaly's warning.** A constraint imposed after quantisation can be violated by an anomaly. The model's constraints are abelian and anomaly-free in the gauge sector, so the two orders agree without qualification.

**The check.** The reduced algebra's dimension must equal the mode count's (six modes, twelve phase-space dimensions). The count agrees, and the agreement is the reduction's arithmetic check.

## Summary

The Dirac bracket projects the Poisson bracket onto the second-class constraint surface. On the fermion it is a matrix-valued delta function proportional to $\gamma^{0}$, it is symmetric under exchange because of the Grassmann sign, and that symmetry is what makes the promotion give an anticommutator. The constraint removes a redundancy and not a particle. The photon's first-class constraint needs a gauge choice instead, and the gauge parameter is the price.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\chi_a$ | a constraint |
| $C_{ab}=\{\chi_a,\chi_b\}$ | the constraint matrix |
| $(C^{-1})^{ab}$ | its inverse, existing iff second class |
| $\{F,G\}_{\mathrm D}$ | the Dirac bracket |
| $\gamma^{0}$ | the matrix appearing in $C^{-1}$ |
| $S(r-r')$ | the Dirac propagator |

## Further Reading

- *The Constraints of the Three Carriers*, where the first- and second-class sets are derived.
- *The Bracket from the Green Functions: Peierls on Three Carriers*, the covariant bracket the Dirac bracket refines.
- *The Promotion: One Substitution, Two Statistics*, where the sign becomes a statistics.
- *The Quantized Dirac Field in Biquaternionic Form*, the promoted anticommutator in its own article.
