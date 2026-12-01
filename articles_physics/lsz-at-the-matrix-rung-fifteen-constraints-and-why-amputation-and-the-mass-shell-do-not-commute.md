# __LSZ at the Matrix Rung: Fifteen Constraints and Why Amputation and the Mass Shell Do Not Commute__

----> <a href="../articles_physics_simplified/lsz-at-the-matrix-rung-fifteen-constraints-and-why-amputation-and-the-mass-shell-do-not-commute_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The reduction formula is general and the scalar rung is worked. What happens to it at the matrix rung, where the field is a connection and fifteen first-class constraints stand between the field and its physical states?

**The answer.**

$$
\boxed{\;\text{amputate-then-constrain}\neq\text{constrain-then-amputate},
\qquad
\Pi_{\mathrm T}K\neq K\,\Pi_{\mathrm T}\ \text{off shell},
\qquad
\text{so the residue is taken after the projection and not before.}\;}
$$

**Three statements.** The fifteen Gauss laws are first-class constraints, each removing one canonical pair, so a connection's sixty components carry thirty physical modes and an external leg at this rung is a transverse mode of two polarisations — fifteen generators against two each. The amputation operator is the quadratic kernel, which is singular along the gauge orbit, so amputation in the unconstrained space is not defined and amputation in the fixed space is gauge-dependent. And the projection onto the constraint surface does not commute with the kernel off shell, so the two orders differ by terms that vanish only at the pole; the reduction is well defined, but only in one order, and the order is the article's subject.

**The scope.** Above $M_{\mathrm{VR}}$, at $\Xi=0$, at the matrix rung — the fifteen connections of $\mathrm{SU}(4)$ — with the tree-level apparatus and one loop where the residue needs it. The scalar and spin reductions are [the general article's](the-lsz-reduction-formula-in-biquaternionic-form.html) and are not repeated.

**Position.** The fourth and last article of the pack, and the one the pack exists for. [The LSZ article](the-lsz-reduction-formula-in-biquaternionic-form.html) states the gap in one sentence — *the vector and matrix rungs' reductions are not written, and at the matrix rung the reason is structural* — and this article is that sentence developed. It sits in the pack and not in the general case because the obstruction is a model's: the broken phase's constraints are eaten.

## The Gap, Quoted and Located

The general article's own sentence is the specification: the four operations — transform each leg, amputate it by the wave operator, put every external momentum on the mass shell, divide by $\sqrt Z$ per leg — act on whatever the rung's field is, and the residue is a matrix in the internal space as soon as the field carries an index. It then says what it does not do: *the vector and matrix rungs' reductions are not written, and at the matrix rung the reason is structural: the fifteen Gauss laws mean that not every external leg is a physical state, so the amputation and the on-shell condition do not commute with the constraint.*

**Why the sentence is a specification and not an apology.** Every clause names an object this article must produce. *The fifteen Gauss laws*: the temporal component of the Yang–Mills equation, which carries no second time derivative and therefore constrains the canonical data. *Not every external leg is a physical state*: the counting, sixty components against thirty modes. *Amputation and the on-shell condition do not commute with the constraint*: an ordering statement, which is the only part of the sentence that needs an argument rather than a count.

## The Counting: Sixty, Fifteen, Thirty, Two

**The count, in one ladder.** A connection carries four components per generator, so $4\times15=60$. Each of the fifteen Gauss laws is first class — it generates one gauge transformation — and each first-class constraint removes one canonical pair, so the constraints remove $2\times15=30$ and leave $30$. Thirty modes over fifteen generators is two per generator, and the two are the transverse polarisations.

$$
60\ \text{components}\;\xrightarrow{\;15\ \text{first-class constraints},\;1\ \text{pair each}\;}\;30\ \text{modes}\;=\;15\times2 .
$$

**What the count is and is not.** It is not a statement about asymptotic states: above $M_{\mathrm{VR}}$ nothing confines, and a coloured state is as asymptotic as a colourless one. It is a statement about the *external leg* of a reduction: the leg is the field's residue at the pole, and the residue lives on the constraint surface because the constraint is an identity of the theory and not a property of a particular process. A leg that is not transverse is not a leg.

**The second constraint, which only this rung has.** The Gauss law is $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath t}=g_{4}j_{a,t}$, and its right side is nonzero when there are sources. In an $n$-point amplitude the external legs *are* the sources, so the constraint must be imposed with the external charges included: the fifteen equations relate the external colour to the field's longitudinal part. At the Abelian rung this is one equation and it decouples; here the fifteen are coupled through the covariant derivative, and the constraint on a multi-leg amplitude is not fifteen copies of one condition.

**The third thing the count does not say.** It does not say that the amplitude is a number. The residue is a matrix in the internal space — the little group's two polarisations times the colour index — and the matrix is the object the reduction returns. A reader who expects a scalar function of the Mandelstam variables at this rung is expecting the scalar rung's answer.

## Why the Two Orders Differ

**The kernel is singular, and that is the first obstruction.** The amputation operator is the quadratic kernel $K$, whose inverse is the propagator. On the full sixty-dimensional space $K$ has a kernel: the gauge directions, along which the quadratic form vanishes identically, because a pure gauge configuration has $F=0$ and the density is quadratic in $F$. So $K^{-1}$ does not exist on the full space, and "amputate by the wave operator" is undefined until a gauge is fixed.

**The fixing makes it defined and gauge-dependent.** With the fixing, $K_{\zeta}$ is invertible, its inverse is the propagator with the longitudinal part $\zeta$-dependent, and the residue of that inverse at a pole carries $\zeta$. On the transverse subspace the $\zeta$-dependence cancels against the ghost; off it, the longitudinal pole sits at $p^{2}=\zeta M^{2}$, and at $M=0$ — this phase — every pole coincides with the transverse one, so the cancellation is not visible as a separation of poles but only as a cancellation of residues.

**The projection does not commute with the kernel.** Write $\Pi_{\mathrm T}$ for the projector onto the transverse subspace. Off shell,

$$
\Pi_{\mathrm T}K\neq K\,\Pi_{\mathrm T},
$$

because $K$ carries the background connection and the mass terms, and neither preserves the transverse subspace at a generic momentum. The two orders therefore differ by a term proportional to the longitudinal projector, and that term is finite off shell and vanishes on shell — which is exactly the sense in which the operations *do not commute with the constraint*: the difference is a contact term supported at the pole.

**The consequence, stated as a prescription.** The reduction at this rung is

1. **fix** — one parameter $\zeta$, the Faddeev–Popov insertion, the ghosts carried;
2. **amputate** — with the fixed inverse, leg by leg, in the fixed space;
3. **project** — onto the constraint surface, with the external charges included in the Gauss law;
4. **residue** — at the physical pole, on the projected object, and divide by $\sqrt Z$ per leg.

Step 2 followed by step 3 is not the same as step 3 followed by step 2, and the difference is a term that survives step 4 only if the projection is taken first. That is why the order is a prescription and not a convention.

**Why the scalar rung never sees this.** A scalar has no constraint: $K$ is invertible, $\Pi_{\mathrm T}$ is the identity, and the two orders coincide trivially. The obstruction is created by the constraint and by nothing else, which is why it does not appear in the worked reduction and why it is not a defect of the general formula.

## What an Amplitude at This Rung Can Be

**A matrix, on thirty modes, with the constraint satisfied by the external charges.** The reduction returns $\mathcal{M}_{a_{1}\cdots a_{n}}^{\;\;\,\lambda_{1}\cdots\lambda_{n}}(p_{1},\dots,p_{n})$ — one colour index and one polarisation index per leg — contracted with the external polarisation vectors, and defined only for external data that satisfy the fifteen Gauss laws with the external charges included.

**Four things it can be.**

- **A tree amplitude from the seven vertex types.** The three-connection, four-connection, fermion–connection, the two scalar–connection vertices, the scalar self-coupling and the Yukawa: the reduction's output is a sum of diagrams built from these, and the seven are [the apparatus article's](the-tree-level-quantum-apparatus-above-m-vr-seven-vertices-sixteen-scalar-propagators-and-no-loop-to-use-them-in.html).
- **A colour-ordered object.** The fifteen generators' algebra lets the amplitude be decomposed in a basis of traces, and the decomposition is exact at tree level; the coefficient of each trace is the kinematic part, and it is the kinematic part that the reduction produces most directly.
- **A gauge-invariant object on the transverse data.** The $\zeta$-dependence cancels in the projected residue, so the amplitude is a function of the transverse polarisations and of the momenta and of nothing else.
- **A one-loop object with the same structure.** The loop corrections change the residue's value and not its index structure, and the divergences are absorbed by the eleven rows — [the counterterm section](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html) says why no twelfth structure appears.

**Three things it cannot be.**

- **A single scalar function.** The residue is a matrix; a scalar answer exists only after contraction with specified external polarisations, and the contraction is part of the process and not of the reduction.
- **Defined without the constraint.** An amplitude with a longitudinal external leg is not a gauge-invariant object; it is a gauge artifact whose value depends on $\zeta$, and no choice of $\zeta$ makes it physical.
- **A limit of the scalar answer.** Setting the colour indices to a singlet does not reduce this reduction to the scalar one: the constraint survives the singlet projection, because the Gauss law is an equation for the field and not for the colour of the state.

## Why the Obstruction Is This Model's

**The broken phase eats its constraints.** Below $M_{\mathrm{VR}}$ the electroweak group is broken, three of the four generators' would-be Goldstones are eaten, and the corresponding constraints are solved by the longitudinal components of the $W$ and $Z$. An external leg there is a massive vector with three polarisations and no constraint to satisfy, so the reduction is the scalar reduction with a different little group.

**Above $M_{\mathrm{VR}}$ nothing is eaten.** The group is unbroken, the fifteen connections are massless, and all fifteen constraints stand. There is no Higgs mechanism to convert a constraint into a longitudinal mode, which is why the matrix rung is the corpus's only unbroken non-Abelian rung and why its reduction is the one that has to be written rather than quoted.

**The consequence for the corpus's numbers.** Every amplitude quoted in this phase is quoted as a matrix element between transverse states, and the corpus's cross sections are read from those. The reduction is what makes the reading legitimate; without it the amplitudes are formal expressions whose gauge invariance is assumed rather than shown.

## The Residue's Matrix Structure

**What the reduction returns, index by index.** With $n$ external legs the residue carries, per leg, one polarisation index and one colour index. The polarisation index runs over the two transverse states, so it is a little-group index; the colour index runs over the fifteen, so it is an adjoint index. The object is therefore a tensor in $\bigl(\mathbb C^{2}\bigr)^{\otimes n}\otimes(\mathrm{adj})^{\otimes n}$, and everything the reduction says is stated about that tensor.

**The polarisation sum is where the constraint is felt.** A cross section contracts the residue with the external polarisation vectors and sums over the two transverse states per leg. The sum is $\sum_{\lambda}\epsilon_{\lambda}\epsilon^{*}_{\lambda}=-\eta+P_{\mathrm T}$ in the appropriate signature, and the projection $P_{\mathrm T}$ is the same projector that the constrained amputation uses. That identity is the reason the prescription is consistent: the amplitude is defined on the projected data, and the cross section sums over exactly that data.

**The colour decomposition, and why it is exact at tree level.** A tree amplitude with $n$ external connections decomposes into a basis of single-trace and multi-trace structures with kinematic coefficients, and the decomposition is exact because the only colour structures a tree diagram can produce are the ones the generators' algebra generates. At one loop the double-trace structures appear and the basis grows; the statement of exactness then applies to the basis and not to the number of coefficients.

**What the matrix structure forbids.** A "squared amplitude" that sums over colours without a colour average, a cross section that contracts a longitudinal polarisation, and a symmetry factor read from the scalar rung: three errors, each of which produces a finite and wrong number. The first two are the projection's, and the third is the residue's: the external legs' automorphism is not the internal diagram's.

**The one thing the residue's structure does not say.** It does not say that the amplitude factorises into a colour part times a kinematic part. That factorisation holds for the leading trace at tree level and fails at subleading colour, where the kinematic coefficients of different traces are related by the Ward identity and not by a product. The distinction is the one the corpus's S-matrix article draws between the ordered and the full amplitude.

## Checks

1. **The count closes.** $60$ components, $15$ first-class constraints, $30$ removed, $30$ left, $15\times2$ transverse modes. $\checkmark$
2. **The kernel is singular precisely along the gauge orbit.** $K$ vanishes on pure gauge because $F=0$ there; the fixing makes it invertible and the inverse's longitudinal part is $\zeta$-dependent. $\checkmark$
3. **The commutator is nonzero off shell and zero on shell.** $\Pi_{\mathrm T}K-K\Pi_{\mathrm T}$ is longitudinal and finite at generic momentum, vanishes at the pole. $\checkmark$
4. **The scalar rung is the degenerate case.** $\Pi_{\mathrm T}=\mathbb 1$ and $K$ invertible, so the two orders coincide; the obstruction disappears with the constraint. $\checkmark$
5. **The broken phase has no such obstruction.** Three constraints eaten, three longitudinal modes, no first-class constraint left at the $W$ and $Z$ legs. $\checkmark$

## Summary

At the matrix rung the fifteen Gauss laws are first-class constraints, and they turn the reduction into a constrained operation. The amputation operator is singular along the gauge orbit and needs a fixing; the projection onto the constraint surface does not commute with it off shell; and the two orders differ by a term that survives the residue only if the projection is taken first. What the reduction returns is a matrix on thirty transverse modes, a colour-ordered object, gauge-invariant on the projected data — and never a scalar function, never defined without the constraint, never a limit of the scalar answer. The obstruction is this model's, because the broken phase eats its constraints and this phase has nothing to eat them.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Pi_{\mathrm T}$ | projector onto the transverse (physical) subspace |
| $K$, $K_{\zeta}$ | the quadratic kernel, and its fixed version |
| $a_{1}\cdots a_{n}$ | the colour indices of the external legs |
| $\lambda_{1}\cdots\lambda_{n}$ | the polarisation indices of the external legs |
| $\mathcal{M}$ | the reduced amplitude, a matrix on the external data |

## Further Reading

- [The LSZ Reduction Formula in Biquaternionic Form](the-lsz-reduction-formula-in-biquaternionic-form.html), for the four operations and the sentence this article develops.
- [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html), for the operator whose matrix element the reduction returns.
- [The Tree-Level Field Equations Above $M_{\mathrm{VR}}$](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html), for the Gauss law and the fifteen first-class constraints.
- [The Tree-Level Quantum Apparatus Above $M_{\mathrm{VR}}$](the-tree-level-quantum-apparatus-above-m-vr-seven-vertices-sixteen-scalar-propagators-and-no-loop-to-use-them-in.html), for the seven vertex types the amplitudes are built from.
- [The Effective Action of the Primordial Model](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html), for the counterterm that does not add a row.
