# __The Diagram and the Cross Section of the Degenerate-Scalar Case: Equal Scalar Propagators and the $\mathrm{O}(16)$ Limit__

----> <a
href="../articles_physics_simplified/the-diagram-and-the-cross-section-of-the-degenerate-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What do the Feynman rules produce when every scalar propagator has the same mass, and what
does a cross section look like in the $\mathrm{O}(16)$ limit?

**The answer.** The parent's diagrams with one scalar mass. No vertex is added, no vertex is removed, and no
propagator is massless: the sixteen scalar propagators are equal, there is no distinct trace propagator, and
the infrared problem that the massless leaves carry is absent. A cross section is the parent's with the
kinematics of one mass and the group factor of one trace.

**Why "the $\mathrm{O}(16)$ limit" is the right name.** At the level of the diagrams, the equal masses make the
free theory $\mathrm{O}(16)$-symmetric. The vertices are not, so the limit is a limit of the *free* theory and
of the sums that only probe masses. A diagram with one quartic vertex is not $\mathrm{O}(16)$-symmetric, and
that is the boundary of the name: the article uses it for the propagator-level statement and refuses it for the
vertex-level one.

**The scope and the position.** Above $M_{\mathrm{VR}}$, tree level unless stated. Tenth article of
*Biquaternion Universe Primordial Model Degenerate-Scalar*, and a connector: it cites the parent's rules and
LSZ article, names the two absences, and hands the loop-level splitting to *The Effective Theory*.

## The Rules and What They Produce

**The propagators.** Fifteen massless connection propagators, eight massless fermion propagators, sixteen
scalar propagators with mass $\mu_{\Xi}$, and fifteen ghosts. The scalar's is one function, repeated:
$i/(k^{2}+\mu_{\Xi}+i\epsilon)$.

**The vertices.** The seven types of the parent, with the parent's couplings: $AAA$, $AAAA$, $\bar\xi A\xi$,
$A\Xi\Xi$, $AA\Xi\Xi$, $\Xi\Xi\Xi\Xi$ and $\bar\xi\xi\Xi$. A vertex with scalar legs carries the group factor of
the corresponding matrix structure; nothing about the vertex reads $\mu_{s}$.

**The diagrams that simplify.** Any diagram whose scalar lines are all internal sums over the sixteen with one
denominator, so the sum reduces to a trace. A four-scalar contact diagram does not simplify, because the quartic
vertex's group factor depends on which quartic it is.

**The diagrams that vanish.** A diagram with a scalar line carrying zero momentum does not vanish — it is
regular, because the mass is nonzero. A diagram in which the trace is treated as a distinct exchanged particle
has no counterpart: there is no such particle, so there is no diagram. The distinction is worth stating because
the two look alike in a list of channels and are different: one is regular, the other is absent.

## The Two Absences

**No massless scalar.** In the massless-scalar and massless-traceless leaves, the scalar propagator is singular
at $k^{2}=0$ and the infrared behaviour needs a regulator or a resummation. Here every scalar is massive, so the
soft region is regular and the standard perturbative expansion applies.

**No trace particle.** In the parent the trace is a distinct mass eigenstate, and a diagram may exchange it.
Here
it is a component with the same mass, so a diagram that exchanged it is the same diagram with a different index
sum, not a different diagram. The absence is a relabelling, and the relabelling is exact.

**Why both absences are predictions.** A reader could take them as gaps in the case's coverage. They are not:
the
deletion predicts that the soft region is regular and that the trace is not a separate channel. Both statements
are checkable in the rules, and both are consequences of one deleted coefficient.

## Cross Sections

**The phase space.** With one scalar mass, the two-body phase space is the standard massive one, and a process
with $n$ scalars in the final state has the standard $n$-body measure with one mass. There is no threshold at
zero and no collinear singularity from a massless scalar.

**The amplitude.** The parent's amplitude with the substitution of one mass. In the cases where the parent's
amplitude is a sum of two terms with $m_{15}$ and $m_{\mathrm{tr}}$, the case's amplitude is the sum of the two
group factors times one propagator, which is a single term.

**The group factor.** A cross section summed over the sixteen scalar species carries the trace of the identity
on the sixteen, which is $16$. A cross section distinguishing the fifteen from the trace carries
$\operatorname{tr}\mathbf{15}=15$ and $\operatorname{tr}\mathbf{1}=1$, and the two are equal per component. This
is the quantitative content of "the $\mathrm{O}(16)$ limit": the sums that only count components see sixteen
equal contributions.

**What a cross section cannot show.** It cannot show a trace–fifteen mass difference at tree level, because
there is none. It cannot show a decay of the trace into two fifteen-components, because the channel is
kinematically closed at zero splitting. And it cannot show the one-loop splitting, which requires the
mass-matrix correction and appears in the propagators, not in the tree rules.

## LSZ and the Matrix Rung

**The amputation.** The LSZ construction removes the external propagators and puts the external states on the
mass shell. At the matrix rung the case has fifteen constraints from the Gauss law, and the corpus's LSZ article
shows why amputation and the mass shell do not commute in the presence of those constraints.

**What changes here.** The constraints are the parent's, because the gauge sector is the parent's. The mass
shell is simpler: one mass for the sixteen, so the on-shell condition is $k^{2}+\mu_{\Xi}=0$ for every external
scalar, with no second sheet and no second threshold.

**What does not change.** The order of amputation and constraint solving, and the residue factors. A reader who
wants the matrix-rung construction in full is referred to the parent's article; the case's only difference is
the single mass shell.

## The Propagator's Index Structure

**One matrix, not two functions.** The sixteen scalar propagators are the entries of a $16\times16$ matrix,
$D_{ab}(k)=i\delta_{ab}/(k^{2}+\mu_{\Xi}+i\epsilon)$ at tree level. It is proportional to the identity on the
internal space, which is the sharpest possible statement of the degeneracy: the propagator has one eigenvalue
with multiplicity sixteen, and a basis of internal states is not needed to write it.

**What the identity buys in a sum.** A closed scalar line joining two vertices with group factors
$M^{(1)}_{ab}$ and $M^{(2)}_{ba}$ gives $\operatorname{tr}(M^{(1)}M^{(2)})$ times the single propagator, and
every index sum becomes a trace. The four possible quartic structures give four different traces, so the trace
rule converts the index algebra into a small table and nothing more.

**Where the identity fails.** At one loop the mass matrix is no longer proportional to the identity: it is
$\mu_{\Xi}\mathbb 1$ plus a term proportional to the projector onto the trace direction. So the propagator
becomes $i[P_{15}/(k^{2}+m_{15}^{2})+P_{1}/(k^{2}+m_{1}^{2})]$, two functions and not one, and the trace rule
splits into a fifteen part and a one part. The tree rule is exact for the tree and for the tree only.

**The self-energy's structure.** The one-loop self-energy inherits the same decomposition, so
$\Sigma_{ab}=\Sigma_{15}P^{15}_{ab}+\Sigma_{1}P^{1}_{ab}$; the two functions differ by the split and coincide at
the symmetric point of the tuning surface. That is the diagrammatic statement of *The Effective Theory*'s mass
matrix, and it is why the article can speak of "the propagator" in the singular at tree level and must speak of
two at one loop.

## Counting the Sixteen in a Loop

**The closed loop.** A closed scalar loop with no quartic insertion costs a factor sixteen: sixteen components
circulate, each contributing the same integral. This is the factor that makes the free determinant a sixteenth
power and the one-loop vacuum energy sixteen times a single scalar's — the diagrammatic origin of the
thermodynamic count.

**A loop with one quartic vertex.** The factor is not sixteen. The quartic vertex contracts four of the
sixteen indices through the tensor $V_{abcd}$, and the trace of that tensor over the circulating index is what
the loop computes; for $\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}$ the trace is proportional to the identity's,
for $\lambda_{1},\lambda_{3},\lambda_{4}$ it is not. So "sixteen times a single scalar" is a rule about the
quadratic part and about $\lambda_{2}$'s contribution, and a reader who applies it to a diagram with a
$\lambda_{1}$ vertex gets the wrong symmetry factor.

**The failure's size.** The correction is not small in the counting: $\lambda_{1}$'s contribution to the loop is
of the same order as $\lambda_{2}$'s, and the two differ by the index structure and not by a numerical
coefficient. That is why the effective-theory article computes $V_{abcc}$ explicitly instead of multiplying a
single-scalar result by sixteen.

**The rule that survives.** For any diagram in which the internal scalar indices are contracted only through
$\delta_{ab}$ — the propagator, the gauge vertex, the Yukawa vertex — the sixteenfold factor is exact. For a
diagram with a quartic scalar vertex it is exact only for the $\mathrm{O}(16)$-invariant combination. The
statement is a statement about which couplings are $\mathrm{O}(16)$-invariant, and the article's "two absences"
are its two physical consequences.

## What the Article Does Not Do

It does not evaluate a cross section. The parent's article gives the amplitudes and the phase space, and the
case's substitution is one mass; a reader who needs a number should take the parent's expression at
$m_{15}=m_{\mathrm{tr}}=\mu_{\Xi}$. It does not treat the one-loop corrections to the external legs, which
require the two-function propagator. It does not discuss the real-emission and virtual corrections that make a
cross section finite, which are the regulator article's. It does not claim that any of the two absences is
observable; they are structural statements about the rules.

## The Sixteenfold Multiplicity in the Plot

**The rate's normalisation.** With sixteen degenerate final states the total rate is sixteen times the
single-species rate at every point of the plot, so the curve's shape is one species' and its height is sixteen
times. The multiplicity is a normalisation and not a shape, and a reader who compares the case's curve with the
parent's should compare shapes and then normalisations.

**The endpoints.** The kinematic endpoints are set by the masses, and with one mass there is one endpoint per
channel. The parent's curve has an extra endpoint at the trace's mass, and the case's does not; the missing
endpoint is the plot's version of the missing threshold.

**What a resolution would need.** To see the parent's second endpoint one needs a bin narrower than
$4\mu_{s}$ in the relevant invariant mass, which for a small deformation is a finer bin than the case's own
structure requires. So the case's plot is the parent's plot at a resolution at which the second endpoint is
inside one bin.

**Why the plot is the right place to say it.** A cross-section plot makes the two statements — multiplicity and
endpoint — visible at once, and the case's plot is the simplest illustration in the corpus of a spectrum that
differs from another by exactly one mass and nothing else.

## Checks

1. Sixteen equal scalar propagators at $\mu_{\Xi}$; no massless scalar; no distinct trace propagator.
2. Seven vertex types, unchanged, with the parent's couplings.
3. A scalar-channel sum factorises into a representation trace times one integral.
4. No soft singularity, because every scalar is massive.
5. Cross sections carry $\operatorname{tr}\mathbf{15}=15$ and $\operatorname{tr}\mathbf{1}=1$, equal per
   component.
6. LSZ's constraints are the parent's and the mass shell is single.

## Summary

The case's diagrams are the parent's with one scalar mass. The sixteen propagators are equal, so a scalar
channel sums to a representation trace times one integral, and no diagram treats the trace as a distinct
particle. Two absences follow: there is no massless scalar, so no soft singularity, and there is no trace
channel, so the parent's trace-exchange diagrams become index relabellings. Cross sections are the parent's with
one mass and the traces $15$ and $1$. The name "the $\mathrm{O}(16)$ limit" is exact for the propagators and
false for a quartic vertex, and the article keeps the two apart.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $i/(k^{2}+\mu_{\Xi}+i\epsilon)$ | the one scalar propagator, sixteen times |
| $\operatorname{tr}\mathbf{15}=15$, $\operatorname{tr}\mathbf{1}=1$ | the group traces a cross section carries |
| $\mathrm{O}(16)$ limit | exact at the propagator level, not at a quartic vertex |
| matrix rung | the LSZ setting with the fifteen Gauss constraints |

## Further Reading

- [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The seven types in full.
- [LSZ at the Matrix Rung](lsz-at-the-matrix-rung-fifteen-constraints-and-why-amputation-and-the-mass-shell-do-not-commute.html). Why amputation and the mass shell do not commute.
- [Three Diagrams of the Primordial Model](three-diagrams-of-the-primordial-model-the-kaon-the-proton-chain-and-a-gluon-exchange.html). Worked examples.
- [The Effective Theory of the Degenerate-Scalar Case](the-effective-theory-of-the-degenerate-scalar-case.html). Where the propagators split.
