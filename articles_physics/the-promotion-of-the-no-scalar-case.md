# __The Promotion of the No-Scalar Case: Fifteen Vectors, Eight Weyl Fields and the Ghost–Fermion Determinant__

----> <a
href="../articles_physics_simplified/the-promotion-of-the-no-scalar-case_simplified.html">Simplified version
of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What does the case become when the density is read as a path integral: what are its states,
its measures and its determinants?

**The answer.**

$$
\boxed{\;\text{fifteen vector operators}\times2+\text{eight Weyl operators}\times2=46\ \text{states},\quad
\text{fifteen ghosts},\quad
\det(iD)\ \text{the only matter determinant}.\;}
$$

The promotion is the parent's with the scalar removed. Fifteen connections become fifteen vector operators with
two transverse polarisations each; eight Weyl fields become eight Weyl operators with two states each; fifteen
ghosts remain, because the gauge orbit is the parent's. There is no scalar measure, no scalar determinant and no
scalar Fock space.

**What "promotion" means.** The density describes a force; the path integral describes a quantum theory. The
promotion is the dictionary between them: the fields become operators, the sources become insertions, the
integration over the fields becomes an integration over configurations, and the gauge orbit — which the density
did not need to care about — becomes the central technical problem.

**Position.** Seventh article of *Biquaternion Universe Primordial Model No-Scalar*. It states the Fock space,
the gauge-fixing term, the ghosts and the fermion determinant, and defers the Faddeev–Popov derivation to [the
Yang–Mills path integral
article](../articles_physics/the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html)
and the machinery to the parent's machinery article.

## The Fock Space

**The gauge sector.** Each of the fifteen connections has two transverse polarisations on shell, so the free
gauge Fock space is $15\times2=30$ states. The counting is on shell: the four components of $A_{a,\imath}$ reduce
to two after the equation of motion and the gauge condition, and the two are the helicities $\pm1$.

**The fermion sector.** Each of the eight Weyl fields has one helicity state and its antiparticle, so the free
fermion Fock space is $8\times2=16$ states. In the Dirac reading, four Dirac fields with two spin states and two
charge states give sixteen as well.

**The total.** $30+16=46$. The parent's total is $62$: the same forty-six plus sixteen scalar states. The
difference is exactly the scalar's sixteen real components, which is the same sixteen that the counts of the
origin article removed.

**What is not in the count.** Ghosts are not states: they are the measure's device for cancelling the
longitudinal and timelike gauge polarisations, and they have no on-shell particle interpretation. The scalar's
sixteen are not states either, and in this case they are not even a cancelled sector: the sector is absent.

## The Gauge-Fixing Term

**The term.**

$$
\mathcal L_{\mathrm{gf}}=-\frac{1}{2\zeta}\sum_{a}\Bigl(\sum_{\imath}\partial_{\imath}A_{a,\imath}\Bigr)^{2}.
$$

It is the Lorenz-type condition implemented quadratically, with the parameter $\zeta$; $\zeta=1$ is the Feynman
representative. It is the parent's term, with the parent's parameter, and it carries no dynamics: it is
quadratic in $A$, has no derivatives of the field strength, and vanishes on the constrained surface.

**Why it is needed.** The connection's quadratic kernel is not invertible: the gauge orbit is its kernel. The
fixing term adds a positive-definite piece along the orbit, so the kernel becomes invertible and the propagator
exists. That is a statement about the path integral and not about the force: the fixing term is not a term of
the density and is not varied when the equations are derived.

**What it costs.** The fixing breaks the local invariance, and the breaking is not physical: the ghosts restore
it. The parameter $\zeta$ drops out of every physical quantity, and the article uses $\zeta=1$ whenever a
propagator is written.

## The Ghosts

**The fields.** Fifteen $c_{a}$ and fifteen $\bar c_{a}$, anticommuting scalars in the adjoint; the ghost term is

$$
\mathcal L_{\mathrm{gh}}=\sum_{a}\bar c_{a}\Bigl(\sum_{\imath}\partial_{\imath}D_{\imath}\Bigr)c_{a}
=\sum_{a}\bar c_{a}\Bigl(\square c_{a}-g_{4}\sum_{b,c}f_{abc}\partial_{\imath}(A_{b,\imath}c_{c})\Bigr).
$$

It is the parent's, unchanged: the gauge orbit is the parent's and the structure constants are the parent's, so
the ghost sector is the parent's.

**What they do.** The ghost loop cancels the two unphysical gauge polarisations in every gauge-invariant
quantity, order by order. That is the content of the Ward–Slavnov–Taylor identity, and it is why the ghost
determinant multiplies the gauge determinant with a negative sign in the exponent.

**What they are not.** They are not physical particles, they are not in the Fock space, and their determinant is
not a matter determinant. They are the measure's factor, and the article counts them as fifteen and does not
count them as states.

**Why they are unchanged.** Because the ghost term is built from the gauge orbit alone: the structure constants,
the covariant derivative and the adjoint index are the same in the case and in the parent. No scalar enters the
ghost term in the parent, so none is removed here.

## The Fermion Determinant

**The object.**

$$
Z_{f}=\det\bigl(iD\bigr)=\det\Bigl(i\sum_{\imath}\varepsilon_{\imath}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\Bigr),
$$

the determinant of the Dirac operator in the fundamental. It is the case's only matter determinant and the only
place the fermions enter the path integral beyond their sources.

**Why it is central.** The chain of *The Chain* integrates the fermion determinant and nothing else; the
one-loop coefficient's fermion term is its logarithm's quadratic part; the anomaly is its variation under a
chiral rotation; and the instanton's zero modes are its kernel's dimension. Four of the case's articles are, at
bottom, statements about this one object.

**What it is not.** It is not a ratio with a scalar determinant, because there is no scalar determinant; it is
not multiplied by a Yukawa matrix, because there is no Yukawa; and it is not accompanied by a scalar zero-mode
problem, because there is no scalar zero mode. The case's determinant is a single Dirac determinant, and that
simplicity is structural.

**Its sign and its phase.** The determinant's phase is the theta angle's, and the axial rotation that removes
$\theta_{4}$ is a rotation of this object's phase. In the case every fermion is massless, so the rotation is
free and the phase is unobservable; that is the promotion's version of the theta term's removal.

## The Jacobian's Chain, in One Place

**The starting integral.** $\int\mathcal D A\,\mathcal D\xi\,\mathcal D\bar\xi\;e^{iS[A,\xi,\bar\xi]}$, over the
fifteen connections and the eight Weyl fields, with the gauge orbit's volume divided out.

**The insertion.** The Faddeev–Popov identity inserts $1=\int\mathcal D\omega\,\delta\bigl(F(A^{\omega})\bigr) \det\bigl(\delta F/\delta\omega\bigr)$
and splits the orbit's volume off. The result is

$$
Z=\int\mathcal D A\,\mathcal D\xi\,\mathcal D\bar\xi\;\delta\!\left(\sum_{\imath}\partial_{\imath}A_{a,\imath}\right)
\det\!\Bigl(\sum_{\imath}\partial_{\imath}D_{\imath}\Bigr)e^{iS},
$$

with the delta functional replaced by the Gaussian fixing term and the determinant written as the ghost integral.

**The four factors.** The promoted theory's measure is a product of four: the gauge kinetic determinant
$\det(\square)^{-1/2}$'s transverse part, the ghost determinant $\det(\partial D)$ with a positive exponent, the
fermion determinant $\det(iD)$, and the fixing term's Gaussian. The parent's product has a fifth factor, the
scalar's determinant, and a sixth, the scalar–gauge mixing's; both are absent here.

**Why the list matters.** Each factor is a functional of the connection alone, and each has a known one-loop
logarithm: the gauge and ghost ones give the $11/3\cdot4$, the fermion one gives the $-4/3\cdot\tfrac12\cdot4$.
The coefficient is the sum of the three, and the case's list of three is why its number is twelve.

**What is not a factor.** The Jacobian of the fermion's field redefinition, the measure's overall normalisation,
and the gauge orbit's volume are constants or are divided out; they do not enter the physics and the article
does not count them.

## The Sources

**The two blocks.** $J_{a,\imath}$ couples to the connection and $\eta_{f},\bar\eta_{f}$ to the fermions. A scalar
source would couple to $\Xi$; the case has none, so the promoted theory's source vector has two blocks where the
parent's has three.

**What the sources are for here.** They are this article's link to *The Chain*: the measure written above is the
$Z$ whose sources they are, and the chain's three functionals are read off it. The promotion states the measure
and the sources; the chain states what the functionals do with them.

**What is absent.** A scalar source would make $\Gamma$'s one-point function a scalar tadpole, and a scalar
background would make the effective potential a function of that background. The case's tadpoles are the gauge
and fermion ones, and its effective action has no background to vary: the negative result of *The Effective
Theory* begins here, in the measure.

## The Gauge Orbit's Volume

**The assumption.** The Faddeev–Popov procedure assumes that the gauge condition $F(A)=0$ meets each orbit
exactly once. For the Lorenz condition this is true perturbatively and false for large fields: the Gribov copies
are configurations that satisfy the condition and are gauge-equivalent.

**Why the case inherits the problem.** Because the orbit is the parent's: the same group, the same adjoint, the
same structure constants. The deletion of the scalar does not touch the orbit, so it does not touch the copies.

**What the article does about it.** It states the limitation and confines the promotion to the perturbative
regime, where the slice is a good one and the determinants are the ones written above. A nonperturbative
definition is the lattice's, and the lattice's measure is the one that has no copies.

**Why this is not a defect of the case.** The Gribov problem is the gauge orbit's and not the content's: every
gauge theory in the corpus has it, the parent included. The case's cleaner content does not remove it, and an
article that claimed otherwise would be describing a different theory.

## The Promotion's Two Uses

**Perturbation theory.** The determinants' logarithms give the loop corrections, and the case's loop is the
fermion determinant's plus the gauge and ghost ones. The coefficient, the running, the trace anomaly and the
amplitudes are all read from the promoted theory, and the articles that follow this one do the reading.

**The nonperturbative definition.** The path integral as written is a definition up to the gauge orbit's
treatment; the lattice's is a definition without that caveat. The two agree in the regime where both apply, and
the case's phase is the regime.

**What the promotion is not.** It is not a second theory: it is the density read as a measure, with the same
fields, the same coupling and the same rows. The word *promotion* names the change of reading and not a change
of content.

## The Measure

**What the measure integrates over.** The fifteen connections and the eight Weyl fields with their conjugates,
with the gauge orbit divided out by the chain of the first section. The four factors that chain produces are the
measure's whole content.

**What is absent from the measure.** The scalar's sixteen real components: no $\mathrm d\Xi$, no scalar
Jacobian, no scalar measure factor. The parent's measure has them and their removal is exact, not a limit.

**What the measure is not.** It is not the classical measure: the fermion determinant is a functional of $A$ and
changes the measure's weight, which is the whole content of the one-loop computation. The article states the
measure and does not evaluate it.

## What the Article Does Not Do

It does not perform the Faddeev–Popov derivation, which is [the Yang–Mills path integral
article](../articles_physics/the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html)'s.
It does not compute the determinants, which is *The Machinery*'s and *The Chain*'s. It does not state the Feynman
rules, which is *The Diagram and the Cross Section*'s. And it does not discuss the anomaly's coefficient, which
is *The Gauge Identity, the Anomaly and the Axioms*'s.

## Checks

1. Gauge Fock space: $15\times2=30$.
2. Fermion Fock space: $8\times2=16$; total $46$; the parent's $62$; the difference $16$.
3. Fifteen ghosts, one per generator; they are not states.
4. The fixing term is quadratic, has no field-strength derivative and is not part of the density.
5. The ghost term is the parent's, built from the orbit alone.
6. The fermion determinant is the only matter determinant; no scalar determinant multiplies it.
7. No scalar measure, no scalar Jacobian, no scalar zero-mode problem.
8. The determinant's phase is the theta angle's; the axial rotation is free because the fermions are massless.

## Summary

The promotion of the case is the parent's promotion with the scalar sector removed. The free Fock space is
thirty gauge states plus sixteen fermion states, forty-six in all against the parent's sixty-two; the fifteen
ghosts remain because the gauge orbit is the parent's; the gauge-fixing term is the parent's with the parent's
$\zeta$; and the fermion determinant is the only matter determinant the case has. There is no scalar measure, no
scalar determinant and no scalar Fock space, and the simplification that follows — a single Dirac determinant
with no scalar zero-mode problem — is the one place the case is structurally simpler than its parent.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $46$ | $30$ gauge plus $16$ fermion states |
| $\zeta$ | the gauge-fixing parameter; $\zeta=1$ Feynman |
| $c_{a},\bar c_{a}$ | fifteen ghost pairs, auxiliary |
| $\det(iD)$ | the Dirac determinant, the only matter determinant |
| $\mathrm d\Xi$ | the scalar measure, absent |

## Further Reading

- [The Generating Functional of the Primordial Model: Sources for the Quartet, the Eight and the Fifteen](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html). The sources and the measure.
- [The Machinery Under the Primordial Action: The Trace, the Curvature, the Ghosts and the One-Loop Determinant](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html). The determinants.
- [The Feynman Rules of the Primordial Model: The Vertices of the Fifteen and the Eight](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The rules the promotion produces.
- [The Yang–Mills Path Integral and the Faddeev–Popov Procedure in Biquaternionic Form](the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html). The derivation.
- [The Chain of the No-Scalar Case: The Generating Functional, the Fermion Determinant and the Cross Section](the-chain-of-the-no-scalar-case.html). What the promotion is for.
