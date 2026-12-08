# __The Diagram and the Cross Section of the Traceless-Yukawa Case__

----> <a href="../articles_physics_simplified/the-diagram-and-the-cross-section-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** At the level of individual diagrams and their cross sections, what does the case's vertex list look like, and which diagrams die?

**The answer.**

$$
\boxed{\;\text{the parent's vertex list minus the trace-Yukawa vertex: the surviving Yukawa vertex is momentum-independent and carries }\Xi_{0},\text{ and every diagram with the deleted vertex is identically zero rather than cancelled.}\;}
$$

**The difference from a cancellation.** A cancelled diagram is a sum of two contributions that annihilate. A diagram with a zero vertex is zero before any sum is formed: the vertex is zero for every external momentum, every polarization and every value of $y$. There is nothing to add and nothing to tune.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$, tree level and the parent's loop order. The rules and the worked diagrams are the parent's.

**Position.** The diagram stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*. A connector: it states the section's content in the case's terms.

## The Vertex List

**The surviving vertices.**

| vertex | structure | momentum dependence |
| --- | --- | --- |
| $AAA$ | $f_{abc}$ with three momenta | one momentum per leg |
| $AAAA$ | $f_{abe}f_{cde}$ and its permutations | none |
| $\bar\xi A\xi$ | $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}$ | none |
| $A\Xi\Xi$ | $[t_{a},\cdot]$ and one momentum | one momentum |
| $AA\Xi\Xi$ | $[t_{a},[t_{b},\cdot]]$ | none |
| $\Xi^{4}$ | the four quartics | none |
| $\bar\xi\xi\Xi$ | $y\,\Xi_{0}$ | none |

**The deleted vertex.** $y'(\operatorname{tr}\Xi)\mathbb 1$ in the fermion–fermion–scalar channel. It is absent, and with it the vertex's momentum dependence, which was also none. The case's Yukawa vertex and the deleted one differ in their matrix structure and not in their kinematics.

**The Yukawa vertex in detail.** Write the scalar's fluctuation in the generator basis, $\delta\Xi=\sum_{a}\delta\Xi_{a}t_{a}+\delta t\,\mathbb 1$, with $\operatorname{tr}t_{a}=0$ and $\operatorname{tr}t_{a}t_{b}=\tfrac12\delta_{ab}$. Because $t_{a}$ is traceless, $(t_{a})_{0}=t_{a}$, so the vertex for the traceless direction $a$ is

$$
-i\,y\,(t_{a})_{ij},
$$

a matrix in the quartet indices $i,j$ and a number in the leg index $a$. The vertex for the trace direction is the same expression with $\mathbb 1$ in place of $t_{a}$,

$$
-i\,y\,\bigl(\mathbb 1_{0}\bigr)_{ij}=-i\,y\,\bigl(\mathbb 1-\tfrac14\operatorname{tr}(\mathbb 1)\mathbb 1\bigr)_{ij}=0 .
$$

So the sixteenth scalar leg has a vertex that is not small and not cancelled: it is zero, and it is zero because the identity has no traceless part.

## The Diagrams That Die

**The rule.** A diagram dies iff it contains at least one trace-Yukawa vertex. At tree level the class is: the exchange of a trace quantum between two fermion lines, and the emission or absorption of a trace quantum by a fermion line.

**The one-loop class.** The same vertex inside a loop; a trace quantum attached to a fermion propagator in a self-energy or a vertex correction. All of them are zero by the same line.

**What does not die.** A trace quantum attached to two scalars or to two connections is present, because those vertices are the parent's and do not involve the Yukawa block. So the trace direction appears in the diagram set — on scalar and gauge lines — and only disappears from fermion lines.

**The parent's three worked diagrams.** The kaon, the proton chain and the gluon exchange are built from the gauge and Yukawa vertices and from no trace-Yukawa vertex, so all three survive with $\Xi_{0}$ in their Yukawa insertions. Their cross sections are the parent's, evaluated with the case's mass matrix.

## The Cross Sections

**The statement.** The case's cross sections are the parent's with one vertex removed and one structure substituted. No new cross section appears, and none is recomputed here.

**What changes numerically.** Every amplitude with a Yukawa insertion carries $y\Xi_{0}$ where the parent carries $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. On the reference direction that is $yvD$ in place of $y(t-3v)$ and $y(t+v)$ on the diagonal — the substitution [the solutions article](the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html) reads as the fork.

**What does not change.** The gauge amplitudes, the quartic amplitudes and the phase space are the parent's. The kinematic factors are untouched, because the deleted vertex was momentum-independent and its removal changes no propagator.

**The polarization count again.** A cross section with a scalar in the final state sums over sixteen polarizations in the parent and over fifteen in the case, because the sixteenth leg's coupling to fermions is zero. This is a statement about the sum, not about a cancellation inside it.

## The Vertex in the Flavour Basis, and What It Says

**The vertex is diagonalisable, and that is the whole of its simplicity.** In the flavour basis where $\Xi_{0}$ is diagonal, the surviving vertex is a diagonal matrix of couplings: $(y\Xi_{0})_{ii}$ with no off-diagonal entries. So the Yukawa interaction does not mix flavour at the vertex; it weights each flavour by its eigenvalue. That is why the four masses are the four diagonal entries and not the roots of a quartic.

**Where mixing would have to come from.** From a background that does not commute with the flavour basis — a $\Xi_{0}$ with off-diagonal entries. The vertex then has off-diagonal couplings, and the propagator's diagonalisation is a rotation in flavour space. The case permits this; the reference direction does not exercise it, and the number is the diagonal case's.

**The trace leg, in this basis.** The identity matrix is proportional to the unit in *every* basis, so its traceless part vanishes in every basis. There is no basis in which the sixteenth leg couples: the vanishing is basis-independent, which is a stronger statement than a vanishing in one frame.

**Why this matters for diagrams.** A reader who draws the vertex as a blob with a flavour index may think the trace leg is one column of the matrix. It is not a column: it is the projection of the unit, which is zero. So the vertex list has fifteen entries and not sixteen, and the sixteenth is not "the smallest" — it is absent.

## The Diagrams That Die, Enumerated

**Tree level, $2\to2$.** Four topologies carry a trace leg at tree level: the $s$-channel annihilation of a fermion pair into a trace quantum that materialises as two scalars, the $t$- and $u$-channel exchanges of a trace quantum between two fermion lines, and the emission of a trace quantum in a $2\to3$ process. Each is zero, and each is zero at the vertex and not in the sum.

**One loop.** The trace quantum appears inside the fermion self-energy, inside the vertex correction, and in the box with two fermion lines. All three are zero for the same reason, and the zero survives renormalisation because the counterterm for the deleted structure is absent too.

**The class that survives.** A trace quantum attached to two scalars, to two connections, or to one of each. These are not Yukawa diagrams at all; they are the quartic and the $A\Xi\Xi$ vertices, and they are the parent's.

**The count at one loop.** The parent's one-loop $2\to2$ fermion set has, per topology, the two Yukawa structures and the gauge exchange; the case's has the one Yukawa structure and the gauge exchange. The ratio of the Yukawa diagram counts is one half per topology, and the ratio of the amplitudes is not one half, because the structures are different operators.

## The Trace Quantum's Only Route into a Fermion Process

**Two steps, and both are allowed.** A fermion pair cannot produce a trace quantum directly, but it can produce two traceless scalars, and two traceless scalars can scatter into a trace quantum through $\lambda_{3}$ or $\lambda_{4}$. The process $\xi\xi\to\Xi_{0}\Xi_{0}\to\Xi_{\mathrm{tr}}$ therefore exists at order $y^{2}\lambda$.

**Its order.** Two Yukawa vertices and one quartic: $y^{2}\lambda$, one power of the quartic beyond the leading Yukawa process. It is a different process at a different order, and calling it "the trace emission" would conflate it with the absent elementary vertex.

**Why the distinction is worth the paragraph.** The absent vertex and the allowed loop are the case's version of a distinction the corpus draws repeatedly: a vanishing *coupling* and a vanishing *amplitude* are different objects. The elementary trace emission is absent at every order in $\lambda$; the two-step process is present at order $y^{2}\lambda$; and a reader who measures the latter and reports the former has measured something else.

## The Substitution Rule, Stated as a Prescription

**The prescription, in three lines.** Take the parent's diagram; replace every Yukawa insertion $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$ by $y\Xi_{0}$; delete every diagram containing a trace-Yukawa vertex. Nothing else changes.

**Why a prescription is enough.** Because the deleted vertex is momentum-independent and the surviving one differs only in its matrix structure, no propagator, no momentum routing and no symmetry factor changes. A prescription that touched kinematics would need a recomputation; this one does not.

**The one place the prescription needs care.** The polarisation sum. Replacing $\Xi$ by $\Xi_{0}$ inside an amplitude is not the same as replacing the sum over sixteen polarisations by a sum over fifteen, and the two operations must be done together: the amplitude uses $\Xi_{0}$, and the completeness relation is the traceless one. Doing one without the other double-counts or under-counts the trace direction by exactly one polarisation.

## The Phase Space, and the One Place the Spectrum Enters

**A cross section is a squared amplitude times a phase-space volume, and the case's spectrum enters only through the volume.** For a two-body final state,

$$
\Phi_{2}=\frac{1}{8\pi}\frac{2\lvert\mathbf p\rvert}{\sqrt{s}},
\qquad
\lvert\mathbf p\rvert=\frac{\sqrt{\lambda(s,m_{1}^{2},m_{2}^{2})}}{2\sqrt{s}},
$$

with $\lambda$ the Källén function. The amplitude carries the vertex's matrix element; the volume carries the masses.

**Where the masses come from.** From the propagator's poles, which are the eigenvalues of $y\Xi_{0}$: one at $3|y|v$ and three at $|y|v$ on the reference direction. So a final state with a lepton line has a larger threshold than one with a quark line, and the difference is $2|y|v$ — the same gap the thermodynamic article's middle regime turns on.

**What the case's phase space is not.** It is not the observed phase space: the observed masses are built below the rung, and above it the masses are the field-dependent ones. A reader who computes a cross section on $D$ and compares it with a measurement has compared a phase's kinematics with a low-energy one, which is the same mixing the mass-matrix article warns against for the ratio.

**Why the article states it at all.** Because the spectrum appears in exactly two places in a calculation — the propagator's poles and the phase-space volume — and both trace back to $\Xi_{0}$'s eigenvalues. A reader who has followed the vertex list to this point has the whole of the case's kinematic dependence in two formulas, and neither involves $t$.

**The check on the statement.** Set $y=0$ and the poles coincide at zero: the phase space is the massless one and the vertex is absent. The case's spectrum and its vertex appear and disappear together, because they are the same coefficient's two appearances.

## What the Article Does Not Do

**It does not restate the parent's rules.** The three-momentum structure of $AAA$, the algebra of the quartic and the spinor conventions are the parent's.

**It does not compute a cross section.** The article classifies diagrams and states the substitution. A reader who wants a differential cross section reads it from the parent's worked diagrams.

**It does not call the vanished diagrams "forbidden".** They are not forbidden by a conservation law; they are zero because a coupling is zero. The distinction matters if a reader looks for a selection rule to explain them.

## Checks

1. The surviving Yukawa vertex is momentum-independent and carries $\Xi_{0}$.
2. The trace-Yukawa vertex is $-iy\operatorname{tr}(\mathbb 1\Xi_{0})=0$ in the quartet index.
3. A diagram with a zero vertex is zero before any sum is formed, so it is not a cancellation.
4. The five connection vertices, the quartic and the surviving Yukawa vertex are the parent's.
5. The parent's three worked diagrams survive, with $\Xi_{0}$ in their Yukawa insertions.
6. The scalar sum runs over fifteen polarizations on fermion lines and sixteen on scalar and gauge lines.
7. No propagator changes, because the deleted vertex was momentum-independent.
8. No cross section is recomputed; the parent's stand with the substitution.

## Summary

The case's diagram set is the parent's with one vertex removed. The surviving Yukawa vertex is momentum-independent and carries the projector; the deleted vertex is zero, so every diagram containing it is identically zero rather than cancelled. The five connection vertices, the quartic and the surviving Yukawa vertex are unchanged, the parent's three worked diagrams all survive, and the cross sections are the parent's with $y\Xi_{0}$ in place of $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. The only count that moves is the scalar polarization sum on fermion lines: fifteen of sixteen.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Xi_{0}$ | the projector carried by the surviving Yukawa vertex |
| $t_{a}$ | the fifteen generators, $\operatorname{tr}t_{a}t_{b}=\tfrac12\delta_{ab}$ |
| $\delta\Xi_{a}$, $\delta t$ | the fifteen traceless and one trace scalar fluctuations |
| $f_{abc}$ | the structure constants of the five gauge vertices |

## Further Reading

- [The Applications of the Traceless-Yukawa Case](the-applications-of-the-traceless-yukawa-case.html). The same content at the level of processes.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
