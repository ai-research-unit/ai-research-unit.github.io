# __Gauge, Frame and Total Derivative: The Moves That Change No Theory__

----> <a href="../articles_physics_simplified/gauge-frame-and-total-derivative-the-moves-that-change-no-theory_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Two of the six moves change no theory: the gauge and the frame, `[G]`, and the declared addition, `[A]`. The first is a choice of how the same content is written; the second adds a line that no derivation produces. They are grouped because they are the two ways a display can change while the physics does not, and they are separated at the end of the article because only one of them is a choice.

**The test, and it is falsifiable.** *A reader who finds an observable depending on one of these moves has found a bookkeeping term.* That is the whole criterion, and it cuts both ways: a claimed gauge dependence in an observable is a mistake in the observable, and a claimed observable built out of a gauge parameter is a mistake in the claim.

**Why the moves need an article of their own.** They are mistaken for physics often enough that the mistake has a shape. A gauge-fixing parameter appears in a propagator and a reader concludes that the theory has one more parameter; a boundary term is dropped and a reader concludes that a total derivative is negligible; a $\theta$ line is written and a reader concludes that it was derived. Each of the three is answered here once, so that no case article has to answer it again.

## The Gauge, `[G]`

**What a gauge choice does to the density.** It adds a gauge-fixing row and, for a non-abelian group, a ghost row. Neither is an invariant of the group; both are artefacts of the quantisation, and both carry the gauge parameter $\zeta$.

**Does `[G]` change a row count?** It changes the **ghost and gauge-fixing sector**, and it changes it in two distinct ways. *A change of gauge within a group* changes the rows' coefficients and not their number: Landau, Feynman and $R_\xi$ gauges differ in what multiplies the fixing row, and the ghost sector's size is the group's dimension in every one of them. *A change of group* changes the number of ghost rows, because the ghost sector is sized by the adjoint, and a smaller group has a smaller adjoint. The **physical sector does not change in either case**: no invariant row is added, struck or rescaled, and the vertex census of the physical fields is untouched.

**What this licenses.** A case may be stated in any gauge, and the physical ledger it reports must be the same in all of them. A case that reports a different physical row count in two gauges has made an error in one of the two, and the comparison between them is the check.

**The parameter that is not a parameter.** $\zeta$ multiplies a row and no observable depends on it. It is therefore not in the parameter list, and a ledger that counts it has counted the gauge, not the theory. The corpus's displays are written in unitary gauge, where no ghost row appears and the would-be Goldstones are eaten into the longitudinal polarisations — which is why the ghost sector is invisible in the printed counts and reappears the moment a reader changes gauge.

## The Frame, `[G]`

**What a frame change does.** $\partial\to\nabla$ and $\mathrm{d}^{4}r_\Phi\to\mathrm{d}^{4}r_\Phi\sqrt{|g|}$. The density is unchanged, because a density is a scalar; the measure is not, and the difference is a boundary term.

**Why gravity is therefore not a corner.** No ratio among the approximation coordinates switches a frame off. The frame is a rewriting, and a rewriting is not a regime: a theory in a curved frame has the same rows and the same parameters as the same theory in a flat one, plus a boundary term that is not a row of the density. The corpus treats the frame as a representative branch of the same display and not as a ninth corner, and that placement is a consequence of this article's distinction and not of convenience.

**The boundary term is the whole content of the move.** A total derivative integrates to a surface term. It can carry energy off the surface, it can be used to move a term between the density and its boundary, and it changes no equation of motion in the bulk. A reader who drops it silently has changed the boundary value problem, not the theory.

## The Addition, `[A]`

**What it is.** A row that no derivation produces and the display must nevertheless contain. The corpus has exactly one: the $\theta$ line, which is a total derivative in one gauge and a row in another, and which is declared rather than derived.

**Why it is not a case.** A case deletes; an addition inserts. It is recorded under `[A]` precisely because a reader who audits the display's arithmetic will find a row the count does not explain, and the label is what explains it. An addition that is not labelled is indistinguishable from an error.

**Why the label is not a licence to add freely.** The test of `[A]` is that the row is topological or declared at the head of the theory: it must be a term whose coefficient no symmetry of the display fixes, and its absence must leave the physics unchanged except for the one effect it names. A row that fails either condition was derived and its author has mislabelled a derivation as an addition.

## The Two Moves in One Table

| move | what changes | what does not | the test |
|---|---|---|---|
| `[G]`, a gauge within a group | the fixing row's coefficient, the gauge parameter | every physical row, every parameter | no observable depends on $\zeta$ |
| `[G]`, a change of group | the size of the ghost sector | the physical sector | the two physical ledgers agree |
| `[G]`, the frame | the measure, and a boundary term | the density, every count | the bulk equations are unchanged |
| `[A]` | one row, declared | every derived count | the row is topological or unfixed by symmetry |

**Read the third column as the audit's protection.** Each of these moves can be performed by accident — a normalisation that changes gauge, a measure dropped, a total derivative assumed negligible — and the third column is what catches the accident, because it is the part of the ledger that must not move.

## Summary

The gauge and the frame are choices and change no theory; the declared addition inserts one row and is labelled. The gauge can change the ghost sector's size, by changing the group, and cannot change the physical sector. The test of all three is that no observable depends on them. The corpus writes in unitary gauge, which is why the ghost sector is absent from its printed counts.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| `[G]` | the gauge choice or the frame; a rewriting, not a regime |
| `[A]` | the declared addition; a row no derivation produces |
| $\zeta$ | the gauge parameter; multiplies a row and no observable |
| ghost sector | rows sized by the adjoint, present away from unitary gauge |
| boundary term | the integral of a total derivative; not a row of the density |
| unitary gauge | the gauge of the corpus's displays; no ghost rows |

## Further Reading

- [The Case as a Named Deletion](the-case-as-a-named-deletion-the-row-numbered-display-and-the-six-step-audit.html), where the moves are labelled and the audit is defined.
- [Specialisation, Restriction and Unification](specialisation-restriction-and-unification-three-moves-that-change-the-theory-and-no-count.html), the three moves that do change the theory.
- [The Large-Coupling Corner](../articles_internal/archives/Approximations/the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html), where the $\theta$ row is the reason the corner has one row more than the origin.
- [The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html), a case that must be a specialisation because no value performs it.
- [Ostrogradsky, or Why No Rung Goes Past Two Derivatives](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html), why the display's rows stop at second order regardless of frame.
