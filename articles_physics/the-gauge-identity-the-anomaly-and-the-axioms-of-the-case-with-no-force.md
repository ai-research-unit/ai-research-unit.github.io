# __The Gauge Identity, the Anomaly and the Axioms of the Case With No Force: Fifteen Abelian Ward Identities__

----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-the-case-with-no-force_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The parent has a Slavnov–Taylor family, an anomaly count and an axiom list. What becomes of each when the algebra is abelian and the charges are zero?

**The answer.**

$$
\boxed{\;\text{fifteen abelian Ward identities, each true and each constraining a zero charge; the anomaly absent twice over; and one axiom changed — the group.}\;}
$$

**Two statements.** The identities do not degenerate to nothing; they degenerate to *fifteen independent, exactly true statements*, and the interesting content is that what they constrain is zero. And the anomaly is absent for two independent reasons, not one: there is no triangle, because there is no fermion–connection vertex, and the abelian anomaly would vanish anyway, because the charges are zero.

**The scope.** Above $M_{\mathrm{VR}}$, at $g_{4}=0$, in the Faddeev–Popov gauge. The BRST construction is [the BRST article](brst-symmetry-in-biquaternionic-form.html)'s and the anomaly count is [the anomaly article](anomalies-and-anomaly-cancellation.html)'s; this article states the case's instance of both and reads the axiom list at the value.

**Position.** The identity shelf of *Biquaternion Universe Primordial Model Force-Free*. It is a shelf and not a stage: nothing is computed here that the promotion and the chain have not already supplied, and the section's work is to state what the symmetries *say* when the force is gone.

## The Fifteen Identities

**What a Ward identity is here.** A statement that a correlation function with a longitudinal connection insertion vanishes, up to the contact terms the fixing generates. For an abelian connection the identity is linear and exact:

$$
k_{\imath}\,\Gamma^{\imath}_{a}(k;\dots)=\text{(contact terms)} ,
$$

one for each $a=1,\dots,15$, with no summation over labels and no structure constants.

**Why they are fifteen and independent.** The fifteen generators commute, so the fifteen identities do not mix. In the parent the Slavnov–Taylor family is a coupled system, because the identity for one label involves the others through $f_{abc}$; at the value the system decouples into fifteen separate statements.

**What they constrain.** The current that would couple to $A_{a,\imath}$. That current is built from the fermion and scalar vertices carrying a connection, and every one of those is proportional to $g_{4}$. So each identity constrains a charge that is identically zero, and each holds trivially:

$$
k_{\imath}\Gamma^{\imath}_{a}=0\quad\text{because}\quad J^{\imath}_{a}=0 .
$$

**Why this is not a tautology worth skipping.** The identity's *form* is a statement about the measure: it says the longitudinal mode decouples, and that is what makes the thirty-mode count right. A theory in which the identity failed would have a longitudinal mode with a coupling; this one has the identity and no coupling, and both facts come from the same place.

**The comparison with the parent, in one line.** The parent's family is non-abelian, coupled and constrains non-zero charges; the case's is abelian, decoupled and constrains zeros. The degeneration is exact, not approximate: it happens because $f_{abc}=0$, and $f_{abc}$ is not small.

## The Abelian BRST Complex

**The operator.** The nilpotent BRST charge is built from the fifteen abelian generators, and its action on the fields is the abelian one.

$$
sA_{a,\imath}=\partial_{\imath}c_{a},\qquad sc_{a}=0,\qquad s\bar c_{a}=B_{a},\qquad sB_{a}=0 ,
$$

with the fifteen ghosts free. Nilpotency is immediate: $s^{2}A_{a,\imath}=\partial_{\imath}(sc_{a})=0$.

**Why the complex is trivial.** The cohomology of the abelian complex is the cohomology of fifteen copies of the free Maxwell system. The physical states are the transverse ones, and the ghosts generate nothing — which is the algebraic face of the field-independent determinant: a ghost that generates nothing multiplies every correlator by a constant.

**What the parent's complex had that this one does not.** A non-trivial cohomology in the ghost number's higher degrees, because the non-abelian complex mixes labels. The case's complex has fifteen independent copies, so its cohomology is the product of fifteen copies of the abelian one, and no mixing statement is available.

**The fixing.** The gauge-fixing fermion carries $\zeta$, and the $\zeta$ dependence cancels in the cohomology, as it must. No Gribov ambiguity arises: the abelian gauge orbit is a convex set and the fixing selects one point per orbit, so the case's measure is not the parent's and its ambiguity problem is absent by construction rather than by approximation.

## The Anomaly, Absent Twice

**First reason: no triangle.** The anomaly is the failure of a classical symmetry at one loop, and it is computed from a triangle of fermions with three connection insertions. The case has no fermion–connection vertex, so there is no triangle to compute. This is the stronger reason: the object does not exist.

**Second reason: zero charges.** Even if a triangle were drawn, its value is proportional to the sum of the cubes of the charges of the fermions circulating in it, and every charge is zero. So the anomaly coefficient is zero a second time, independently of the first.

**Why the doubling matters.** Either reason alone would do, and a reader who gives only the first has not noticed that the case's content is vector-like and its charges are zero. The second reason is a statement about the content; the first is a statement about the vertices. Both are true, and they are not the same statement.

**What the parent's four conditions become.** [The anomaly article](anomalies-and-anomaly-cancellation.html) counts four conditions the parent's content satisfies — the cubic cancellation from the $\mathbf4\oplus\bar{\mathbf4}$ pairing among them. At the value the count is *vacuous*, not violated: the conditions still hold of the content, and there is nothing for them to act on. A vacuous truth is a different thing from a false one, and the article says which it is.

**The $\theta_{4}$ angle.** It survives as a parameter, multiplying a total derivative and no row, and it enters the exponent as a phase $e^{i\theta_{4}n}$ of the winding sectors. Above $M_{\mathrm{VR}}$ it is removable by the axial rotation of the sixteen, so it is present in the action and absent from the physical list — a statement the parent makes and the case inherits unchanged, since the rotation is a property of the content.

## The Axioms, Read at the Value

**What the axioms are.** The Osterwalder–Schrader conditions on the Euclidean correlation functions: a specification of what kind of object the measure is. They are stated once, in the parent's identity article, and the case reads them rather than re-deriving them.

| axiom | at $g_{4}=0$ |
| --- | --- |
| the group | $[\mathrm{U}(1)]^{15}$ locally, $\mathrm{SU}(4)$ globally — **the one axiom that changes** |
| the content | unchanged: fifteen, eight, one |
| reflection positivity | holds; the abelian action is positive on the physical subspace |
| the mass gap | nothing to gap: the connection and fermion sectors are massless and free |
| clustering | holds trivially, the sectors being free in the gauge part |

**The one axiom that changes is the group**, and it is stated first because it is the only one that moves. Fifteen commuting generators in place of one simple factor; the rank is fifteen instead of three; the representations of the carriers are unchanged, because they are the same vector spaces with a smaller algebra acting.

**The mass gap needs the most care.** In the parent the gap is a question about a confining theory. Here the gauge sector is massless and free, so there is no gap in it and no question of one — the statement is not "the gap is zero" but "the sector is a free massless theory, and a gap is not the kind of thing it has". The matter sector has the scalar masses, which are parameters and not a dynamical gap.

**Reflection positivity is the axiom worth checking.** A free theory satisfies it because the action is positive on the physical subspace, and the abelian connection's action is exactly that. The case's positivity is therefore not inherited by argument from the parent's; it is the free theory's, and it holds for the simplest possible reason.

## The Identity on a Two-Point Function

**The sharpest place to put a Ward identity is the vacuum polarisation**, because there the identity's content is one tensor equation and the answer is checkable.

**The identity.** For each label, transversality of the two-point function:

$$
k_{\imath}\,\Pi^{\imath\jmath}_{ab}(k)=0 .
$$

**The case's polarisation is zero, not merely transverse.** The polarisation is a loop of charged fields with two connection legs. At the value there is no such loop, because a connection leg carries $g_{4}$, so

$$
\Pi^{\imath\jmath}_{ab}(k)=0\quad\text{for every }a,b .
$$

**Why the identity is satisfied in the strongest possible way.** A transverse tensor is annihilated by $k_{\imath}$; the zero tensor is annihilated by everything. So the identity is not a constraint the case's polarisation happens to obey — it is vacuous in the technical sense, and the vacuity is a computation and not a guess.

**What follows for the field strength's normalisation.** With $\Pi=0$ the renormalisation constant $Z_{3}$ is exactly one, so the field strength is not renormalised and no charge renormalisation occurs. In the parent $Z_{3}\ne1$ and the charge's running is partly the field's rescaling; the case has neither, and the beta function's zero has this as its two-point face.

**The contrast worth stating.** A reader who knows that Ward identities force the vertex and self-energy renormalisations to coincide may expect an analogue here. The case's version is degenerate: the vertex has no object to renormalise (there is no vertex), the fermion self-energy has none either (no fermion–connection coupling), and $Z_{3}=1$ exactly. Three equalities, all of them $1=1$.

## The Axial Current and What Survives

**The axial current exists.** The eight Weyl fields carry a global axial charge, and the current $j^{\imath}_{5}=\sum_{\imath}\left(\bar\xi_{i}\,\vec e_{\imath}\,\xi_{i}\,\vec e_z\vec e_{\mathrm{spt}(\imath)}\right)$ is a composite of matter fields alone.

**Its divergence has a matter piece.** The classical divergence is proportional to the fermion mass terms, which come from the Yukawa coupling to $\Xi$, and at one loop the divergence acquires the matter sector's anomaly. The gauge contribution to that divergence is what vanishes:

$$
\partial_{\imath}j^{\imath}_{5}=\text{(the Yukawa's term)}+\text{(the connection's term)}\longrightarrow\text{(the Yukawa's term)}+0 .
$$

**What is absent and what is not.** The *gauge* anomaly is absent twice over, as the section above says. The *matter* anomaly is present: the axial divergence contains the scalar's contribution, and it is the parent's. So the case's anomaly statement splits cleanly, and the split is the same one the regulator article makes for the trace anomaly.

**Why the distinction is easy to lose.** "The anomaly is absent" is a sentence about one triangle — the one with three connection legs — and a reader who generalises it to all anomalies deletes a piece of physics the case still has. The case's anomaly freedom is the gauge sector's, and the article says so in the paragraph that states the absence.

**The $\theta_{4}$ angle in this language.** The axial rotation that would remove $\theta_{4}$ is a symmetry of the content, and its anomaly is the matter's, so the rotation removes the angle at the cost of moving matter phases that are unobservable. $\theta_{4}$ is therefore removable and its removal is consistent: the parent's statement read at the value.

## The Axioms, One at a Time

The table above states the verdicts; the reasons differ, and each is worth its sentence.

**The group.** $\mathrm{SU}(4)$ acts globally and $[\mathrm{U}(1)]^{15}$ locally. The change is not a deformation: the fifteen generators are a basis of the same Lie algebra, and the local action is that algebra with all brackets set to zero. The carriers' representations are untouched, because a representation is a map from the algebra to operators and removing the brackets changes the map's kernel and not its image.

**The content.** Fifteen, eight, one: unchanged, and unchanged for the reason the category repeats — the value is a value.

**Reflection positivity.** For the free abelian connection the Euclidean action $\tfrac14\sum_{a}F_{a}^{2}$ is a sum of squares, so the reflection-positive structure is the Gaussian one and holds on the physical subspace. In the biquaternion chart the relevant bilinear is not positive definite, and the corpus's answer is the Hermitian GNS construction: positivity is replaced by a modular structure and the axiom is read in that form. The case inherits the reading and does not need it, since the free theory's positivity is the ordinary one.

**The mass gap.** The connection sector is free and massless, so its spectrum is a continuum from zero and no gap exists. The correct statement is not that the gap vanishes but that the sector is not the kind of object that has one. The matter masses come from the condensate's couplings and sit below $M_{\mathrm{VR}}$; above it they are parameters and not a dynamical gap.

**Clustering.** For the free connection it holds by the Riemann–Lebesgue statement: the two-point function's Fourier transform is a measure with no atom at zero momentum, so distant regions decorrelate. The matter sector's clustering is the interacting theory's question and is not settled here, which is why the table says "trivially" only of the gauge part.

**The honest boundary.** The article does not prove that the interacting matter sector satisfies the axioms. It proves that the gauge sector does, exactly, and that the matter sector's axioms are the parent's question. A reader who wants the whole theory's axiom check will not find it in a case that is exact only where it is free.

## What the Symmetry Statement Is For

**The mode count.** The fifteen identities are why each label's connection has two transverse polarisations and not four. The count $2\times15=30$ is the identity's physical content, and it is why the promotion's state count is thirty rather than sixty.

**The absence of screening.** A charge is screened by vacuum polarisation; with no polarisation there is no screening, so no length scale is generated and the connection's long-distance behaviour is the free one at every scale. That is the Ward identity read as a fact about forces: the identity says the longitudinal mode decouples, and decoupling at every scale is the absence of a screening mass.

**The absence of a charge.** The identity's right-hand side is the current, and the current is zero. The symmetry is exact and its charge is zero, and the two statements are one statement seen from the algebra and from the content.

**One sentence for the section.** The symmetry survives, the charge does not, and the identities are what keeps the first while recording the second.

**What the shelf does not claim.** That the identities are a discovery. They are the abelian degeneration of a family the parent states, and the article's contribution is to say precisely what the degeneration is — fifteen independent, exactly true statements about zero charges — rather than to leave the reader with "the non-abelian machinery collapses".

## What the Shelf Refuses

**Not "the identities are trivial, so nothing is said".** The identities are the statement that the longitudinal mode decouples, and that statement is what the mode count rests on.

**Not "de-gauging breaks the symmetry".** It removes the charges; the local redundancy survives as a redundancy of the description and not as a force.

**Not "the anomaly is cancelled".** There is nothing to cancel — twice over.

**Not "the axioms fail".** One changes and the rest hold; the failure of an axiom would be a different claim, and none is made.

## Checks

1. Fifteen Ward identities, one per label, decoupled because the generators commute.
2. Each constrains a zero charge, because every connection vertex is proportional to $g_{4}$.
3. The identities' form is the statement that the longitudinal mode decouples.
4. The BRST operator is the abelian one; $s^{2}=0$ immediately.
5. The cohomology is fifteen copies of the free Maxwell cohomology; the ghosts generate nothing.
6. No Gribov ambiguity arises for an abelian orbit.
7. The anomaly is absent for two independent reasons: no triangle, and zero charges.
8. The parent's four conditions are vacuous, not violated.
9. $\theta_{4}$ survives as a total derivative, removable by the axial rotation.
10. The one axiom that changes is the group; reflection positivity holds as the free theory's.
11. The vacuum polarisation is zero, so the Ward identity holds vacuously and $Z_{3}=1$ exactly.
12. The axial current survives and its divergence keeps the Yukawa's term; only the connection's term vanishes.
13. Reflection positivity is the free theory's, and the biquaternion chart's positivity is read through the Hermitian GNS form.
14. No gap is claimed either way: the gauge sector is not the kind of object that has one.
15. The interacting matter sector's axioms are the parent's question and are not settled here.

## Summary

The fate of the parent's symmetry apparatus at the value is exact and small. The Slavnov–Taylor family becomes fifteen decoupled abelian Ward identities, each true and each constraining a zero charge; the BRST complex is the abelian one, with fifteen free ghosts generating nothing and no Gribov ambiguity; the anomaly is absent twice over, once because there is no vertex to make a triangle and once because the charges are zero; $\theta_{4}$ survives as a removable total derivative; and of the axioms only the group changes, from a simple factor to fifteen commuting generators. De-gauging does not break the symmetry — it removes the charges, and what remains is a redundancy of the description rather than a force.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $s$ | the nilpotent BRST operator |
| $c_{a},\bar c_{a},B_{a}$ | ghosts and the multiplier |
| $\theta_{4}$ | the vacuum angle, a removable total derivative |
| $J^{\imath}_{a}$ | the current that would couple to $A_{a,\imath}$, zero here |

## Further Reading

- [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html). The construction this article specialises.
- [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html). The parent's four conditions, vacuous here.
- [The Feynman Rules at $g_{4}=0$](the-feynman-rules-at-g-four-zero-two-vertex-types-fifteen-free-ghosts-and-no-ward-identity.html). The apparatus these identities sit on.
- [Biquaternion Universe Primordial Model Force-Free](../physics.html). The category.
