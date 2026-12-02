# __Six Modes: The Degree Count as a Statement About Phase Space__

----> <a href="../articles_physics_simplified/six-modes-the-degree-count-as-a-statement-about-phase-space_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The model has **six** on-shell modes: two photon polarisations, two fermion states, two scalar states. The number is not obtained by counting fields — the fields have ten real components between them — and it is not obtained by counting equations. It is obtained by applying the constraints of 1.3 and the free equations of motion, in that order, and the arithmetic is $2+2+2$.

**Why the count is the category's gate.** Everything in §3 is built on a mode expansion: one creation operator per mode, one Fock space per carrier, one propagator per carrier. If the count were wrong, the Fock spaces would have the wrong number of species and every amplitude in §4 would be built on a different theory. So the count is the single check that the classical half (1.1–2.4) and the quantum half (§3) describe the same object.

**Why "six" and not "ten".** The ten is the naive count: four components of the vector, four of the Dirac spinor, two of the complex scalar. Each carrier's ten is reduced: the vector by a first-class pair and a gauge choice, the spinor by a second-class set and the Dirac equation, the scalar by the Klein–Gordon equation. The three reductions are different in kind, and the article's job is to keep them separate.

**What a mode is.** A mode is one independent solution of the free field equation with a definite momentum, normalised so that its coefficient is a creation or annihilation operator after promotion. "Independent" means "not related to another by the equation, the constraints, or a gauge transformation". The count below is a count of such solutions at fixed momentum.

**Standing.** Free fields only. The interactions of §4 do not change the count of asymptotic states; they change which states are connected, and that is a different question. Where a count depends on the mass, the article says so and gives both branches.

## The Photon

**The field equation.** $\tilde\nabla_\Phi\tilde F^{\natural}=0$, which in the corpus's decomposition is $\Box\tilde A-\tilde\nabla_\Phi(\tilde\nabla_\Phi^{\natural}\tilde A)=0$ in the Lorenz gauge. A plane wave $\tilde A=\epsilon\,e^{ik\cdot r}$ solves it iff $k^{2}=0$ and $k\cdot\epsilon=0$.

**The two conditions.** $k^{2}=0$ is the masslessness; $k\cdot\epsilon=0$ is the transversality, and it is the Lorenz condition's content. The second condition removes one of the four components of $\epsilon$, leaving three.

**The third removal.** A gauge transformation $\tilde A\mapsto\tilde A+\tilde\nabla_\Phi\Lambda$ with $\Lambda\propto e^{ik\cdot r}$ shifts $\epsilon\mapsto\epsilon+ik$. Two polarisations differing by a multiple of $k$ describe the same field. So the three remaining components are counted modulo the one direction $k$, and the count is **two**.

**Why the count is two for every massless vector.** The little group of a null momentum is the two-dimensional Euclidean group $E(2)$, and a massless vector's polarisation transforms in its two-dimensional representation. For a *massive* vector the little group is $\mathrm{SO}(3)$ and the count is three. The difference is the whole content of the massive branch's extra mode, and it is where 8.1's cost is first visible.

**The two polarisations, named.** Choose $k$ along $\hat z$. Then $\epsilon_\pm=(\hat x\pm i\hat y)/\sqrt2$ are the two helicity states, and they are the two circular polarisations. No longitudinal $\epsilon_z$ survives: it is gauge-equivalent to zero. The statement "the photon has two polarisations" is therefore the statement that the longitudinal direction is a gauge orbit.

## The Fermion

**The field equation.** $(i\tilde\nabla_{\mathrm{gco}}-2\pi\nu_{1/2})\psi=0$, the Dirac equation. A plane wave $u(p)e^{-ip\cdot r}$ solves it iff $(\slashed p-m_{1/2}c)u=0$ in the corpus's units, with $\slashed p=\gamma^{\mu}p_{\mu}$.

**The halving.** The Dirac equation is a matrix equation: four equations for the four components of $u$. But $\slashed p$ has rank two on the mass shell, because $(\slashed p)^{2}=p^{2}=m^{2}c^{2}$ and $\slashed p$ has eigenvalues $\pm mc$. So the equation's solution space is **two-dimensional**: two independent spinors $u_1,u_2$.

**The two states.** They are the two spin projections along a chosen axis, or equivalently the two helicities $\pm\tfrac12$. The count does not depend on the mass: a massless fermion also has two, because the massless little group $E(2)$ has a two-dimensional spin-$\tfrac12$ representation. This is the one place where the massless and massive counts agree.

**The antiparticle is not a third and fourth mode.** The Dirac equation's negative-frequency solutions $\propto v(p)e^{+ip\cdot r}$ are a second two-dimensional space, and after promotion they become the antiparticle's creation operators. The count of *modes* is two; the count of *species* is four — particle up, particle down, antiparticle up, antiparticle down — because each mode has both a positive- and a negative-frequency branch. The distinction between modes and species is the distinction 1.4 must keep straight: **two modes, four species**.

**What promotion does to the two.** The two solutions become $a_\uparrow,a_\downarrow$ and their conjugates $a^{\dagger}_\uparrow,a^{\dagger}_\downarrow$ on the particle side, and $b_\uparrow,b_\downarrow$ on the antiparticle side. The anticommutator's sign is 2.2's business; the *number* of operators is this article's, and it is four per momentum because each of the two modes has two frequency branches.

## The Scalar

**The field equation.** $(\Box+4\pi^{2}\nu_0^{2})\tilde\Xi=0$, the Klein–Gordon equation. The field is complex, so it has two real components, and each satisfies the same equation.

**The count.** A plane wave $\tilde\Xi=\xi\,e^{-ip\cdot r}$ solves it iff $p^{2}=m_0^{2}c^{2}$. There is no constraint on $\xi$: one complex amplitude per momentum. So the count is **two real** degrees of freedom, which is the particle and the antiparticle.

**Why the particle and the antiparticle are the two.** The complex field's real and imaginary parts are the two, and the phase symmetry rotates one into the other with charge $q$ and $-q$. After promotion the two become $a$ and $b^{\dagger}$, which is the same structure as the fermion's but with a *commutator* instead of an anticommutator. The count is two for both; the statistics differ; 2.3 is where the difference enters.

**Why the quartic does not change the count.** The quartic is an interaction. It changes the energy of a configuration, not the number of independent free solutions. The count of asymptotic modes is a property of the quadratic part, and that is a general fact about perturbation theory around a free theory.

## The Assembly

**The table.**

| carrier | real field components | reduced by | on-shell modes | species after promotion |
|---|---|---|---|---|
| photon | $4$ | first-class pair, gauge, $k^{2}=0$ | $2$ | $2$ |
| fermion | $4$ (complex, $8$ real) | second-class set, Dirac equation | $2$ | $4$ (with antiparticle) |
| scalar | $2$ | Klein–Gordon equation | $2$ | $2$ |
| **total** | **$14$** | — | **$6$** | **$8$** |

**Why the total is six and not eight.** The "species" column counts operators per momentum including the antiparticle halves; the "modes" column counts independent solutions of the field equation. The two counts answer different questions: modes are what the field has, species are what the Fock space is built from. Both are correct, and the article uses "modes" for the first throughout.

**The arithmetic in one line.** Two from the vector, two from the spinor, two from the scalar: $2+2+2=6$. The equation is trivial; the content is in the three reductions, and each reduction is a different piece of structure — a gauge orbit, a matrix rank, and a wave equation.

## What the Count Predicts

**Six creation operators per momentum.** §3 must produce exactly six: $\epsilon_\pm$ for the photon, $u_{1,2}$ for the fermion, and the scalar's single complex amplitude with its conjugate. If any Fock-space article produced a different number, the classical and quantum halves would describe different theories, and the category would be inconsistent.

**The check, stated as a test.** Take the mode expansion of 3.1–3.7, apply the equal-time bracket of 2.1, and count the independent operator-valued coefficients. The count must be six. This is the category's own consistency check, and it is the reason 1.4 exists as an article rather than as a remark in 3.1.

**What the count does not predict.** It does not predict the masses, the charge, or the couplings. It predicts the *number* of species and nothing about their values. A reader who expects a degree count to fix a mass has confused the count with the dynamics.

## The Other Branch

**The count with a massive vector.** Set $m_1\neq0$. The little group becomes $\mathrm{SO}(3)$, the longitudinal polarisation becomes physical, and the count is $3+2+2=7$.

**Why the extra mode is the branch's cost.** The third polarisation is the one the Higgs mechanism would eat in the display. In the model there is no Higgs, so the third polarisation is simply there, and it is the mode whose scattering violates unitarity at high energy in the absence of a completion. 8.1 says so in its own article; this article records only that the count changes by one.

**Why the massless count is the one the category uses.** Because the photon is massless by 1.1's decision. The count of six is therefore a consequence of the branch, not an independent fact, and a reader who wants the seven must change the branch and accept its cost.

## The Derivation, Step by Step

**Step one: count the photon's components.** The four-potential has four components. The Gauss constraint removes one, the Lorenz condition removes one, and the residual gauge freedom removes one more. One component remains, and one component of a massless vector is two polarisations.

**Step two: count the fermion's components.** The Dirac spinor has four complex components, eight real. The two second-class constraints remove four real, the Dirac equation halves the rest, and two real remain: the two spin states.

**Step three: count the scalar's components.** A complex scalar has two real components. The Klein–Gordon equation is second order, so each component has two initial data, four in all; the equation's on-shell condition halves them, and two real remain: the particle and the antiparticle.

**Step four: sum.** Two from the photon, two from the fermion, two from the scalar. Six.

**Step five: check against the fields' degrees of freedom.** A massless vector in four dimensions has $4-2=2$; a massive spinor has $2s+1=2$; a complex scalar has $2$. The count agrees, and the agreement is the check.

**Step six: state what the count is a count of.** Not particles, not fields, not charges: of the independent initial data on the constraint surface. The count is a statement about phase space, and the article's title is that statement.

**Why the count is the model's simplest invariant.** Because it does not depend on the couplings, the masses or the scheme. It depends on the field content and the constraints, and those are fixed by 1.1. The six is the model's most robust number.

## Objections

**"Why not count the antiparticles separately?"** Because a mode's two polarisations are one particle's, and the antiparticle is the same mode's negative-frequency part. Counting the antiparticle separately would double every row and give twelve, which is a count of *states* and not of *modes*. The article's six counts modes.

**"Is the photon's count two or three?"** Two on shell, three off shell in a covariant gauge. The article counts on-shell modes, and the third component is the gauge artefact that 3.8's propagator carries and the Ward identity removes.

**"Does the scalar's count include the antiparticle?"** Yes. A complex scalar's two real components are the particle and the antiparticle, and the article's "two" is the pair. A real scalar would give one, and the model's scalar is complex because it is charged.

**"Why does the fermion's count not include the four spinor components?"** Because the components are a description and the modes are the physics. The four components describe two modes, and the article counts the modes.

**"Could a massive photon's count be three?"** Yes. The massive branch's third polarisation is the extra mode, and 1.4's count is for the taken branch. The branch's difference is one mode, and it is the same difference as 8.1's.

## Against the Display

**The display's count.** The Standard Model's mode content is much larger: eight gluons (sixteen modes), three weak bosons (nine with the massive ones' three each), the photon (two), the Higgs (one), and forty-five fermion modes. The count is the display's content's arithmetic.

**What the model's six means.** That the model is the smallest theory with one gauge field and two matter carriers. Its six is the minimum for a theory with a photon, a charged fermion and a charged scalar, and the minimum is what the category's scope selects.

**What the six does not mean.** That the model has six particles. It has a photon, an electron-like fermion with its antiparticle, and a scalar with its antiparticle, which is a different count of *names*. The six is the modes' count, and the two counts are related but not equal.

**Why the mode count is the right comparison.** Because it is scheme-independent and theory-independent: any theory's mode content is a number, and the numbers can be compared. The article's comparison is therefore a genuine measurement of scope, and it is the sharpest one the category has.

## The Count in the Other Branch

**Seven modes.** The Proca field's third polarisation is one extra mode, and it is the branch's only addition at this level.

**What the extra mode costs.** It makes the longitudinal propagator singular in the massless limit, and 6.5's non-renormalisability is the consequence. The mode is not free: it comes with a breakdown.

**Where the mode goes in the display.** The Higgs mechanism gives the third polarisation to the vector and removes the Goldstone scalar from the physical spectrum. The count is preserved, and the bookkeeping moves a mode from one column to another.

**Why the count matters for the branch.** It is the sharpest statement of what the massless decision buys: one fewer mode, one fewer divergence, one renormalisable theory.

## Where the Six Appears Later

**The Fock space.** Six sets of ladder operators, and the statistics of each set is decided by the carrier.

**The phase space.** Twelve dimensions per momentum, which is the measure's exponent in the path integral.

**The trace.** The partition function's logarithm counts the modes, and the thermodynamics articles read the count off the free energy.

**The propagator table.** Three propagators, each carrying its carrier's mode count in its numerator's trace: two for the photon's transverse projector, four spinor components for the fermion, one for the scalar.

**The renormalisation.** Six modes mean six field normalisations in principle, and the constraints reduce them to three.

## Summary

Six modes: two photon polarisations from a first-class pair and a gauge orbit, two fermion states from a rank-two Dirac equation, two scalar states from a complex Klein–Gordon field. Fourteen real components reduce to six by three different mechanisms, and the count is the gate between the classical and the quantum halves of the category. The massive branch has seven, and the extra one is its third polarisation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\epsilon_\pm$ | the two transverse polarisations |
| $\slashed p=\gamma^\mu p_\mu$ | the Dirac slash |
| $u_{1,2}$ | the two positive-frequency spinors |
| $v_{1,2}$ | the two negative-frequency spinors |
| $\nu_0,\ \nu_{1/2}$ | $m_0c/h$, $m_{1/2}c/h$ |
| mode | one independent solution at fixed momentum |
| species | one operator per momentum, antiparticle included |

## Further Reading

- *The Constraints of the Three Carriers: Gauss, the Lorenz Condition, and the First-Order Pair*, where the reductions begin.
- *The Free Theory* of §3, where the six become six operators.
- *The Proca Equation: Massive Spin 1 in Biquaternionic Form*, the branch with seven.
- *The Mode Expansion*, the corpus's general treatment of the construction.
