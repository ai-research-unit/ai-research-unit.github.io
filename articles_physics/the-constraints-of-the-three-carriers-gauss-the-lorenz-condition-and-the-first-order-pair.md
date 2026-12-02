# __The Constraints of the Three Carriers: Gauss, the Lorenz Condition, and the First-Order Pair__

----> <a href="../articles_physics_simplified/the-constraints-of-the-three-carriers-gauss-the-lorenz-condition-and-the-first-order-pair_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Before anything is quantised, the functional of 1.1 is a classical object with a phase space. How large is that phase space, and which of its directions are real? The answer is the constraint inventory, and it is the last thing in the category that is derived from the functional alone.

**The answer.** The photon has a **first-class pair**: Gauss's law and the vanishing momentum of the scalar potential. The fermion has a **second-class** constraint on a bilinear momentum, because its kinetic term is first order. The scalar has **no constraint** at all, because its kinetic term is second order and its Legendre transform is invertible. Two first-class, two second-class, none — and the three answers are the three carriers' whole structural difference.

**Why the distinction is the article's subject.** First-class constraints generate gauge transformations and remove *two* phase-space directions each; second-class constraints remove *one* each and change the bracket. The photon's pair therefore removes four directions and leaves two polarisations; the fermion's pair removes two and leaves two; the scalar's none removes nothing and leaves two. The count of on-shell modes — six in all — is the constraint inventory read off, and 1.4 does that reading.

**Why no $\hbar$ appears.** Nothing in this article is quantised. A constraint is a statement about the rank of a matrix of second derivatives of the Lagrangian; the rank is a property of the functional, and the functional contains no $\hbar$. That the constraint structure *determines* the statistics after promotion is 2.2's subject and not this one's. Here the constraints are classical.

**Standing.** The Lagrange formulation with the corpus's measure and the corpus's sign conventions. The Dirac–Bergmann algorithm is standard and is used, not derived. Where a step is a choice — the gauge-fixing condition, in particular — the article says so.

## The Method

**The Legendre transform.** For a field $\phi$ with Lagrangian density $\mathcal{L}$, define the momentum $\pi=\partial\mathcal{L}/\partial\dot\phi$. If the map $\dot\phi\mapsto\pi$ is invertible, the Hamiltonian is $\mathcal{H}=\pi\dot\phi-\mathcal{L}$ and there are no constraints. If it is not, the image of the map is a proper submanifold of momentum space, and the equations defining that submanifold are the **primary constraints**.

**The consistency requirement.** A primary constraint must be preserved in time: $\dot\chi=\{\chi,H\}\approx0$. If this is not identically satisfied, it produces a **secondary** constraint. The process iterates until it closes. The symbol $\approx$ means "on the constraint surface" and is the whole of the Dirac notation.

**The classification.** A constraint is **first class** if its bracket with every other constraint vanishes weakly; otherwise it is **second class**. The classification is computed from the bracket matrix $C_{ab}=\{\chi_a,\chi_b\}$: first class iff the row is zero on the surface, second class iff $C$ is invertible on the surface.

**The counting formula.** With $N$ canonical pairs, $F$ first-class and $S$ second-class constraints, the number of physical degrees of freedom is

$$
\tfrac12\bigl(2N-2F-S\bigr) .
$$

The factor of two on $F$ is the statement that each first-class constraint removes a coordinate *and* its conjugate, because the gauge orbit it generates is two-dimensional in phase space. The formula is the one the three carriers' counts below instantiate.

**Why the algorithm and not the equations of motion.** The equations of motion tell a reader which configurations are solutions; the algorithm tells him which configurations are *independent*. A gauge theory has infinitely many descriptions of one solution, and only the algorithm counts the descriptions. That is why the photon's second polarisation is not visible in the field equation and is visible here.

## The Photon

**The momentum.** The field term $-\tfrac14\tilde F\tilde F^{\natural}$ contains $\dot{\tilde A}$ only through the electric part of $\tilde F$. Writing $\tilde F=\vec E+i\vec B$ in the corpus's decomposition, the Lagrangian density is $\tfrac12(\vec E^{2}-\vec B^{2})$, and the momentum conjugate to $\tilde A$ is

$$
\tilde\pi=\vec E .
$$

**The primary constraint.** The momentum conjugate to the scalar potential $\tilde A_t$ is

$$
\tilde\pi_t=\frac{\partial\mathcal{L}}{\partial\dot{\tilde A}_t}=0 ,
$$

because no term contains $\dot{\tilde A}_t$. This is a primary constraint: $\chi_1\equiv\tilde\pi_t\approx0$.

**The secondary constraint.** Preserving $\chi_1$ gives $\{\chi_1,H\}=\tilde\nabla\cdot\vec E-\rho\approx0$, which is **Gauss's law**. It is a constraint and not an equation of motion, because it contains no time derivative of $\vec E$: it restricts the initial data.

**Why there is no tertiary constraint.** Preserving Gauss gives an identity, because $\tilde\nabla\cdot\dot{\vec E}=\tilde\nabla\cdot(\tilde\nabla\times\vec B-\vec J)$ and both terms vanish by the curl's divergence and by current conservation. The algorithm closes after two constraints.

**The algebra.** With $\chi_1=\tilde\pi_t$ and $\chi_2=\tilde\nabla\cdot\vec E-\rho$,

$$
\{\chi_1(\vec r),\chi_2(\vec r')\}=0 ,
$$

because $\chi_1$ has no spatial dependence to differentiate and $\chi_2$ has no momentum dependence except through $\vec E$, whose bracket with $\tilde\pi_t$ vanishes. Both constraints are therefore **first class**, and the pair is the article's first-class pair.

**What the pair removes.** Two first-class constraints remove four phase-space directions: the two components of $\tilde A_t$ and its momentum, and the longitudinal component of $\vec A$ together with the corresponding electric field. Four of the six components of $(\vec A,\vec E)$ are gone, and two transverse polarisations remain.

**The gauge fixing, and why it is a choice.** The first-class pair leaves the gauge free. Fixing it requires a condition, and the corpus's articles use two: the **Lorenz condition** $\tilde\nabla\cdot\tilde A=0$, which is covariant and leaves a residual freedom, and the **Coulomb condition** $\vec\nabla\cdot\vec A=0$, which is not covariant and fixes the gauge completely at each time. Both are choices, and neither is forced by the functional. The residual freedom of the Lorenz condition is the subject of 3.8's gauge parameter, and the fact that a *choice* exists is what $\xi$ measures.

## The Fermion

**Why the transform is singular.** The fermion's kinetic term is first order: $\bar\psi i\tilde\nabla_{\mathrm{gco}}\psi$ contains $\bar\psi i\gamma^{0}\dot\psi$ and no $\dot{\bar\psi}$. The momentum conjugate to $\psi$ is therefore

$$
\tilde\pi_\psi=\frac{\partial\mathcal{L}}{\partial\dot\psi}=i\bar\psi\gamma^{0} ,
$$

which is a **bilinear in the field** and not a function of $\dot\psi$ at all. The map $\dot\psi\mapsto\tilde\pi_\psi$ is not invertible — it has no dependence on $\dot\psi$ — and the Legendre transform fails.

**The primary constraints.** The momentum conjugate to $\bar\psi$ vanishes identically, $\tilde\pi_{\bar\psi}\approx0$, and the momentum conjugate to $\psi$ is fixed by the field itself, $\tilde\pi_\psi-i\bar\psi\gamma^{0}\approx0$. These are the primary constraints of the first-order system.

**The secondary constraints and the closure.** Preserving them in time produces the Dirac equation's spatial part as a further constraint, and the algorithm closes on a set whose bracket matrix is invertible. The set is therefore **second class**, and the number of constraints is even, as it must be for an invertible antisymmetric matrix.

**What second class means here.** The constraints do not generate gauge transformations — there is no gauge freedom in the Dirac field — and they do not pair into first-class partners. They remove one phase-space direction each, and the total removal halves the eight real components of $(\psi,\bar\psi)$ to four, which the Dirac equation then halves again to two on shell. That last halving is not a constraint; it is the equation of motion, and 1.4 counts it.

**The bracket, and the sign.** Because the constraints are second class, the Poisson bracket must be replaced by the **Dirac bracket**

$$
\{F,G\}_{\mathrm D}=\{F,G\}-\{F,\chi_a\}(C^{-1})^{ab}\{\chi_b,G\} ,
$$

which agrees with the Poisson bracket on the constraint surface and has vanishing brackets with the constraints everywhere. The Dirac bracket of two fermion fields is an **anticommutator's classical shadow**: its value is fixed by $C^{-1}$, and the sign of $C^{-1}$ is where the fermionic sign comes from. 2.2 computes it; 2.3 promotes it. This article records only that the sign is a property of the second-class matrix and not of the promotion rule.

## The Scalar

**Why there is no constraint.** The scalar's kinetic term is second order: $(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)^{\natural}(\tilde\nabla_{\mathrm{gco}}\tilde\Xi)$ contains $\dot{\tilde\Xi}^{\natural}\dot{\tilde\Xi}$, so the momentum is

$$
\tilde\pi_{\Xi}=\dot{\tilde\Xi}^{\natural}+\frac{2\pi iq}{h}\tilde A_t\tilde\Xi^{\natural} ,
$$

which is linear in $\dot{\tilde\Xi}$ and invertible. No primary constraint arises, and therefore no secondary one either.

**What that means physically.** The scalar's two real components are both dynamical, and there is no gauge freedom in the scalar sector. The phase symmetry is a *global* symmetry of the scalar's action when $\tilde A$ is held fixed, and its gauging is what the covariant derivative does; but the gauged scalar alone has no first-class constraint, because the gauge field is the only carrier with one.

**The count.** $N=2$ real canonical pairs per complex component times two components — four pairs — and no constraints, so four degrees of freedom, which is two complex or four real field components. On shell the Klein–Gordon equation halves that to two, which is the particle and the antiparticle. The half is again the equation of motion, not a constraint.

## The Inventory

**The table.**

| carrier | primary | secondary | class | phase-space directions removed | on-shell modes |
|---|---|---|---|---|---|
| photon | $\tilde\pi_t\approx0$ | Gauss | first | $4$ | $2$ |
| fermion | $\tilde\pi_{\bar\psi}\approx0$, $\tilde\pi_\psi-i\bar\psi\gamma^{0}\approx0$ | the spatial Dirac equation | second | $4$ | $2$ |
| scalar | none | none | — | $0$ | $2$ |

**Why the photon's removal is four and the fermion's is four.** The photon's two first-class constraints remove two directions each; the fermion's four second-class constraints remove one each. The arithmetic agrees at four, and the *reason* does not: the photon's four are gauge, the fermion's four are not. That the numbers agree is a coincidence of this model and not a theorem.

**What the table is not.** It is not a list of particles. It is a list of the independent directions in each carrier's phase space, and the on-shell column is the count after the equations of motion have also been applied. 1.4 does that application and gets six.

## Why This Matters for the Statistics

**The structural distinction.** The photon's constraints are first class and the fermion's are second class. That distinction is computed from the bracket matrix, before any promotion, and it is the distinction that survives into the quantum theory as the distinction between a commutator and an anticommutator.

**The mechanism, stated without proof.** A first-class constraint is removed by gauge fixing; a second-class constraint is removed by the Dirac bracket; the Dirac bracket's matrix $C^{-1}$ is antisymmetric and its entries carry the fermion's sign. 2.2 computes the sign and 2.3 promotes the bracket. So the chain is:

$$
\text{first order}\;\Rightarrow\;\text{second class}\;\Rightarrow\;\text{Dirac bracket}\;\Rightarrow\;\text{anticommutator} .
$$

**What the chain does not say.** It does not say that "fermions are second class". It says that *this* fermion, with *this* first-order kinetic term, has a second-class constraint set. A fermion written with a second-order kinetic term — a dressed propagator, say — would have a different constraint structure. The correlation is exact in this model and is not a general law of nature.

**Why the corpus writes it as a correlation.** Because the correlation is what the algebra supplies: the biquaternion fermion's kinetic term is first order by construction (1.1's pairing), so its constraint set is second class by construction, so its bracket is a Dirac bracket by construction. The chain is a chain of *this* algebra's properties, and that is a stronger statement than a correlation.

## The Derivation, Step by Step

**Step one: Legendre-transform the photon.** The canonical momenta are $\tilde\pi_i=\tilde E_i$, and $\tilde\pi_0=0$. The vanishing of $\tilde\pi_0$ is the primary constraint.

**Step two: evolve the primary constraint.** Its time derivative must vanish, and the requirement gives Gauss's law. The two together are first class: their brackets with each other and with the Hamiltonian vanish weakly, and the gauge transformations they generate are the $U(1)$'s.

**Step three: fix the gauge.** A first-class constraint needs a gauge condition to be removed. The Lorenz condition is a covariant choice, and the pair (Gauss, Lorenz) is second class — but the pair is a *gauge-fixed* system, and the gauge choice's covariance is the reason it is preferred.

**Step four: Legendre-transform the fermion.** The momentum conjugate to $\psi$ is $i\psi^{\dagger}$, which contains no time derivative of $\psi$. So the map from velocities to momenta is not invertible, and the fermion has primary constraints.

**Step five: evolve them.** The evolution gives the spatial Dirac equation and its conjugate, and the four constraints form a second-class set whose matrix is invertible. The fermion's constraints are second class from the start, and the article's contrast with the photon is that difference.

**Step six: Legendre-transform the scalar.** The momentum is $\dot{\tilde\Xi}^{\natural}$, the map is invertible, and there are no constraints. The scalar is the model's only unconstrained carrier, and its regularity is the reason it is the calibration case.

**Why the three cases are the three constraint types.** First class (photon), second class (fermion), none (scalar). The classification is Dirac's, and the model contains one example of each. That completeness is why the article can be a survey and not a list.

## Objections

**"Why does the fermion have constraints at all?"** Because its kinetic term is first order. A first-order Lagrangian's momenta are the fields themselves, so the map from velocities to momenta is not invertible and constraints follow. The constraint is the price of the first-order form, and the first-order form is what makes the fermion's bracket symmetric (2.2).

**"Is the Lorenz condition a constraint or a gauge choice?"** Both: it is a condition imposed on the gauge field, and it is second class with Gauss's law. The distinction between "constraint" and "gauge choice" is a distinction of origin, not of mathematical type, and the article uses "constraint" for the mathematical type.

**"Why not use the Coulomb gauge?"** Because it breaks covariance. The Lorenz condition keeps the Lorentz symmetry manifest, and the price is that the constraint pair is second class rather than the physical modes being explicit. Both choices give the same physics, and 3.8's theorem is the statement.

**"Does the scalar really have no constraints?"** In the ordinary second-order form, no. In a first-order form it would have some, and the article's choice of form is the standard one. The constraint count depends on the form, and the physics does not.

**"What happens in the massive branch?"** The Proca field's primary constraint is second class with Gauss's law, the gauge freedom is gone, and the count is three modes. 8.1's article is the branch's constraint analysis, and the article's photon row is the massless case.

## Against the Display

**The display's constraint structure.** The Standard Model's non-abelian gauge fields have first-class constraints whose algebra is the gauge group's, and the ghosts the BRST procedure introduces are the non-abelian price. The model's abelian constraints need no ghosts, and the absence is the abelian move's simplification.

**What the model's three cases teach.** That the constraint type is determined by the kinetic term's order and the gauge symmetry's presence, and that the model contains all three cases in three carriers. A reader who understands the three rows understands Dirac's classification, and the model is the smallest example that exhibits all of it.

**What the display adds.** The Higgs mechanism's conversion of first-class constraints into second-class ones, and the ghosts' cancellation of the non-abelian anomalies. Both are outside the model's scope, and both are the display's structures that 1.1's absences remove.

## Summary

The photon's first-class pair removes four phase-space directions and leaves two polarisations; the fermion's second-class set removes four and leaves two; the scalar's regular transform removes none and leaves two. The count is the Dirac–Bergmann formula applied three times, and no step uses $\hbar$. The first-class/second-class distinction is the structural difference between the carriers, and it is where the two statistics come from — but that derivation is 2.2's, and this article stops at the bracket.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\pi$, $\tilde\pi_t$ | canonical momenta of the vector and its temporal part |
| $\chi_a$ | a constraint |
| $\approx$ | equality on the constraint surface |
| $C_{ab}=\{\chi_a,\chi_b\}$ | the constraint matrix |
| $\{F,G\}_{\mathrm D}$ | the Dirac bracket |
| $F$, $S$ | numbers of first- and second-class constraints |
| $\tilde\Xi$ | the scalar; $\psi$ the fermion; $\tilde A$ the photon |

## Further Reading

- *Six Modes: The Degree Count as a Statement About Phase Space*, the on-shell count this inventory produces.
- *The Dirac Bracket on the Constrained Carriers: What the Constraint Removes*, the computation of $C^{-1}$ and its sign.
- *The Bracket from the Green Functions: Peierls on Three Carriers*, the covariant construction of the same brackets.
- *Canonical Quantization of the Biquaternion Maxwell Field*, the gauge-fixing conditions in their own article.
