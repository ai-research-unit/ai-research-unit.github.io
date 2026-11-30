# __Integrating Out, Matching and the Dictionary: From One Member of the Family to Another__

----> <a href="../articles_physics_simplified/integrating-out-and-matching-from-one-effective-field-theory-to-another_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** A member of the family of [the parameterised action](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) can be *derived* from another member, rather than postulated beside it, by two operations performed in a fixed order. First the field whose scale lies outside the regime of interest is integrated out. Then the coefficients of what remains are fixed by requiring that it reproduce the parent's observables to the required order. The first operation alone gives a density with undetermined coefficients; the second alone gives coefficients with no origin; together they define what it means for one rung to stand on another. **A third operation, running, moves the coefficients between labels, and it is not part of either.**

**And the same question can be asked of the variables instead of the scale.** Any application of the method may choose to write the density in a different set of variables, and such a choice is a change of *representation*, not a change of theory. It is legitimate exactly when it commutes with the operations of the method — the four stages, the truncation, and the reduction between rungs — and it is the burden of a representation change to show that it does. Where the commutation holds, the change is a rewriting and the results carry over. Where it fails, one of two things is true, and telling them apart is the scientific content of the change: a *constraint*, in which case the failure is a prediction, or a *mistake*, in which case it is an error.

**Why the two halves belong in one article.** They are the two reductions the method performs between theories — one by scale, one by field — and they are the same question asked twice: *when may a result computed in one description be used in another?* The first half answers it with a count of conditions and an equality of observables; the second answers it with a commutation condition and a Jacobian. **An article that stated only the first would leave the corpus's every transcription unlicensed** — the corpus is a transcription of standard field theory into the biquaternion algebra, and every one of its articles is a change of representation — and an article that stated only the second would have no reduction to license.

**Why this is the section's load-bearing article.** Without it, every rung of the corpus is an independent postulate that happens to agree with its neighbours, and the agreement is a coincidence. With it, the rungs are a chain, and the chain is checkable: the derived coefficients are computed from the parent and compared with the measured ones, and the comparison is the falsifiable content of the reduction. [Matching at $M_{\mathrm{VR}}$](matching-at-m-c.html) is the corpus doing exactly this at its own threshold, and the count of conditions it performs is the craft this article states in general.

**The strongest objection, and the answer to each half.** *If the reduced density is derived, it says nothing the parent does not.* That is right, and it is the point. A derived rung is not new physics; it is the parent's physics re-expressed in a parameter that is actually small in the regime. What it buys is calculability, not content. Any difference between the two is an error in one of them, and finding that error is the use of the reduction. And *if two densities are related by a field redefinition, the difference between them is unobservable, so nothing needs to be proved*: the premise is true only for redefinitions of a particular form, and the form is exactly what the commutation condition identifies. A general redefinition changes the measure, and the measure's change is an observable contribution. Asserting invariance without the condition is how an anomaly is missed.

**Position.** After [the expansion parameter](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html), whose grading it changes, and last in the section before [the limits](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) that close it. It is the article that pairs with the fourth stage: the stages produce diagrams, this produces the density the diagrams are drawn from, and it licenses every other article's transcription.

## Integrating Out

**Split the fields into the ones kept and the ones removed, the removed ones being those whose characteristic scale lies beyond the regime.**

$$
e^{\,iS_{\mathrm{eff}}[\Xi]}=\int\mathcal D\chi\;e^{\,iS[\Xi,\chi]} .
$$

**Three features of the operation are structural, and each is a statement about the method.**

- **The result is local, to the order at which it is computed.** The integral produces a series of local operators in the kept field, ordered by the removed field's scale. This is the mechanism by which integrating out generates a member of the family instead of a non-local object. A reader who finds a non-local term has computed at too low an order, or has integrated out a field that is not actually heavy in the regime.
- **The result is a series, not a closed form.** Each power of the removed field's coupling produces operators of increasing degree in the kept field, and the series is truncated like every other series in the method.
- **The result is exact only in the limit of infinite separation of scales.** At finite separation, each operator carries a residual dependence on the removed scale, and that dependence is what matching removes. The two operations are therefore not independent: the residue of the first is the input of the second.

**The corpus's own instance is the heavy sector.** [The Heavy Sector Below Its Threshold: Decoupling, Matching, and the One Loop](the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html) integrates out the states above the threshold and states the one-loop residue that the integration leaves. The article is the model for this one, and it is cited rather than repeated.

## Matching

**The coefficients produced by the integration are not yet the coefficients of the reduced density. Matching fixes them by equality of observables.**

$$
\Gamma_{\mathrm{parent}}^{(n)}\Big|_{\text{to order }k}
=
\Gamma_{\mathrm{reduced}}^{(n)}\Big|_{\text{to order }k}
\qquad\text{for a sufficient set of } n .
$$

**"A sufficient set" is the crux, and it is a counting problem.** Matching must be done on enough quantities to fix every coefficient of the reduced density, and no more. Counting the coefficients and counting the conditions is the whole craft; a mismatch means the reduced density is either underdetermined — a coefficient survives free — or overconstrained — the reduction is inconsistent and one of the two densities is wrong.

**Three points of method, each of which is a common source of a finite error.**

- **On-shell and off-shell matching are equivalent when done consistently.** Off-shell matching is usually simpler; on-shell matching needs fewer conditions but must be aligned with the kinematics order by order. Mixing the two in one calculation is a standard error.
- **Matching is order by order, and the orders must be aligned.** A coefficient matched at one order in the parent must be matched at the corresponding order in the reduced density. Misaligning the orders produces an answer that is wrong by a finite amount and looks entirely reasonable.
- **Matching is done at a label, and the label must be the same on both sides.** The coefficient fixed here is the coefficient at this label; using it at another label requires the running of §*Running Is a Third Operation and Not Part of These Two*.

**The count in the corpus is four.** [Matching at $M_{\mathrm{VR}}$](matching-at-m-c.html) fixes four quantities at the threshold and reads every mass from the vacuum that made it. The number four is the "from above" side of the squeeze in [the parameterised action](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html): it is as many conditions as the application can supply at that label.

## The Other Route to the Same Member

**A member of the family can also be reached without a parent, and the section must say so.** The route of this article is *top-down*: a parent is known, a field is removed, and the coefficients are computed. The other route is *bottom-up*: the symmetries and the field content are written down as the most general density at a label, and every coefficient is measured. The bottom-up route needs no parent and predicts no coefficient.

$$
\text{top-down: } \text{parent}\to\text{integrate out}\to\text{match}
\qquad\qquad
\text{bottom-up: } \text{symmetries}\to\text{the most general list}\to\text{measure}
$$

**The bottom-up route is licensed, and the licence is a theorem about lists.** The most general density consistent with the symmetries reproduces the low-energy limit of every parent that shares those symmetries, the parent entering only through the coefficient values. That statement is [the name of the family](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html), and it is what makes a list written from symmetry alone a legitimate member rather than a guess at one.

**Where both routes exist they must agree, and the agreement is the strongest check the corpus has.** A coefficient measured bottom-up and computed top-down are two determinations of one number; a disagreement is an error in the parent, in the matching, or in the measurement, and it is not resolved by preferring either. The check is not optional because the two routes are not equivalent in what they can be asked: only the top-down route can say *why* a coefficient has the value it has.

**The two routes differ in cost and not in status.** Top-down pays for a parent and returns a reason with the number. Bottom-up pays one measurement per coefficient and returns the number alone. [Term Selection](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) states which coefficients either route must supply for a stated accuracy, and the count is the same for both.

**This article states the top-down route because it is the one the corpus's chain performs.** The sections that apply the method to a complete Lagrangian use both: a census written from symmetry is bottom-up by construction, and a rung derived from the rung above it is top-down. The two are the same family read from two ends.

## Running Is a Third Operation and Not Part of These Two

**The reduced density's coefficients depend on the label at which the truncation was defined, and their dependence is fixed by the requirement that observables be independent of it.** The scale enters with the truncation, and it enters whether or not anything diverges: the corpus's density at a truncation is

$$
\mathcal L_\Lambda=\sum_{d_i\le d_{\max}(\Lambda)} g_i(\Lambda)\,\mathcal O_i[\Xi] ,
$$

and the coefficients $g_i(\Lambda)$ are not the coefficients of anything else. Each one absorbs the effect of the operators that were discarded at that truncation, so a coefficient quoted without its scale is an incomplete statement in the same way that a length quoted without units is incomplete.

**This is a consequence of truncating, not of diverging.** Two readers who truncate the same exact density at two different degrees write two different lists of coefficients, both correct, both describing the same physics. Nothing has diverged; the difference is that each has folded a different set of operators into the numbers he keeps. The scale is the price of keeping a finite list, and the price is paid whether or not an integral is infinite.

**The corpus's own truncations are of exactly this kind.** [Ostrogradsky, or Why No Rung Goes Past Two Derivatives](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html) states that the corpus's rungs stop at two derivatives; that statement is a truncation, and the coefficients of the rung are understood at the rung's scale. [Power Counting on a Frame](power-counting-on-a-frame.html) states the degrees that the truncation orders.

**The operation has three steps, and only the first two carry freedom.**

| step | what is done | what is free | what is not free |
|---|---|---|---|
| **define** | express the density in parameters at a chosen scale | the scale, and the scheme: which conditions are imposed | that a choice must be made |
| **fix** | determine the parameters from chosen conditions | which observables, at which kinematics | that enough conditions are needed to fix every coefficient |
| **evolve** | compute the change of the parameters with the scale | nothing | the evolution, which is determined |

**The freedom in the third step is zero, and that is the content of the operation.** Once the density is fixed and the conditions are chosen, the way the coefficients move with the scale is computed, not selected. The requirement that no observable depend on the scale,

$$
\Lambda\frac{\mathrm d}{\mathrm d\Lambda}\,\mathcal O=0
\quad\Longrightarrow\quad
\Lambda\frac{\mathrm d g_i}{\mathrm d\Lambda}=\beta_i(g) ,
$$

is what converts a family of arbitrary numbers into a prediction: the value at one scale fixes the value at every other. **The $\beta$ functions are computed, not chosen**: they follow from the cancellation, once the density is fixed and the conditions are chosen. [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html) states the shell integration that produces them and the fixed points of the resulting flow.

**The cancellation is exact only where the truncation is exact.** In a truncated density the cancellation holds to the truncation's order, and the remainder is of the size of the discarded operators. The running of a truncated density is therefore itself a truncated statement, and it must be reported with the same error as everything else — the size of the first omitted term. A reader who quotes a $\beta$ function to more orders than his truncation supports has quoted an artefact.

**The three operations answer three different questions, and the difference is worth a table.**

| operation | the question it answers |
|---|---|
| integrating out | which operators appear |
| matching | what their coefficients are at one label |
| running | how those coefficients change with the label |

**The three must be consistent.** Matching at one label followed by running to another must agree with matching directly at the second. That consistency is a nontrivial check on the whole reduction. **The operation is used twice, and the two uses are the same operation applied in opposite directions.**

| use | the question | what the coefficients absorb |
|---|---|---|
| raising the scale | what happens as the truncation is lifted | the ignored operators of higher degree, which are restored |
| lowering the scale | what happens as the regime is approached | the operators that become relevant, which are integrated out |

**Both are consistent with the ordering of the truncation.** Raising $\Lambda$ restores operators; lowering it discards the irrelevant ones and shifts the coefficients to compensate. The only difference between the two uses is which end of the family is being described, and confusing them produces the standard error of treating the scale as if it had a single direction. **The upward direction is where the list grows and the corpus's rungs are compared; the downward direction is where the reduction of §*Integrating Out* is performed and the corpus's thresholds appear.**

**The general member carries an infinite tower, and the three steps are what make it usable.** Each degree brings its coefficients and each order in the expansion brings its counterterms; no coefficient is determined by the method, and each is determined everywhere once it is determined somewhere. **A renormalisable theory is the member whose label can be sent to infinity at fixed predictions**, where the finitely many coefficients absorb everything and the tower's contributions vanish with the ratio $Q/\Lambda$. That is the property the older literature read as a selection principle, and it is a property of one member and not of the family. A member whose label cannot be removed is not a worse member; it is a member whose label is a physical scale, and whose predictions carry the ratio $Q/\Lambda$ as a parameter.

**Nothing in the three steps changes with the kind of member.** Defining, fixing and evolving are performed on a renormalisable theory and on a truncated one in the same way; what changes is the number of coefficients carried and whether the label has a limit. A reader who expects a different operation for the second kind is looking for a difference the method does not make.

## Why Renormalisation Is Not a Failure

**A failure is a place where the method stops applying even when performed perfectly. The scale is not such a place.** The method's genuine boundaries are stated [in the section's closing article](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html): a kernel that cannot be inverted, a series that does not converge, and a coupling that is of order one. Every one of the three is a place where the method stops applying *even when performed perfectly*; the scale is a place where the method applies and must be performed. Filing the two together makes the method look fragile in a way it is not, and it hides the one operation that a reader must be able to carry out before the boundaries can even be stated.

- If the cancellation is implemented correctly, the result is finite and scale-independent and the method proceeds. There is no residual limitation: the operation is complete.
- If it is implemented incorrectly, the result is wrong. That is an arithmetic error, and an arithmetic error is not a boundary of the method.

**The only genuine limitation nearby belongs to the truncation, not to the operation.** The $\beta$ functions of a truncated density are themselves truncated, and that limitation is a property of the finite list. **This distinction is worth stating plainly because the opposite reading is common.** Treating the scale as a breakdown leads to the belief that the method is valid only when the answers are finite, which is false: the operation is required precisely because the coefficient is a function of the scale, and it is required in every finite theory as much as in any other.

## What the Reduction Buys

**Three things, and no fourth.**

1. **Fewer fields.** The removed field no longer appears, and every diagram containing it disappears with it.
2. **A different grading.** The reduced density is naturally graded by a parameter appropriate to the low regime, so the truncation can be taken in a parameter that is small there. This is the point of the reduction, and it is why the reduced rung can be *more* accurate than the parent at low energy even though it contains fewer terms.
3. **A finite coefficient count at each order, each of which is either measured or computed.** The two must agree, and the agreement on a quantity not used in matching is the falsifiable content of the whole construction.

**What it does not buy is new physics.** The reduction makes no statement the parent does not make; it re-expresses those statements where they are calculable.

## The Invariance of the Integral

**Every statement about representation follows from one line: the functional integral is invariant under a change of integration variable, up to its Jacobian.**

$$
\int\mathcal D\Xi\;e^{\,iS[\Xi]}
=
\int\mathcal D\Xi'\;\Bigl|\frac{\mathcal D\Xi}{\mathcal D\Xi'}\Bigr|\,e^{\,iS[\Xi(\Xi')]} .
$$

**Two cases, and the whole of the second half of this article is their separation.**

- **The Jacobian is trivial.** For a linear change, or a change whose Jacobian is field-independent, only the density changes, and the change is a rewriting: $S'[\Xi']=S[\Xi(\Xi')]$. The diagram series computed from $S'$ in the primed variables is the same series, and the change is *innocent*.
- **The Jacobian is not trivial.** The change contributes a term to the density, and that term must be kept. Omitting it is the standard source of an anomaly, and the corpus states its anomalies in exactly this way: as a term the transformation produces and the naive transcription drops.

**The measure is therefore not a technicality.** A representation change that preserves the action but alters the measure is not a rewriting, and the alteration is physics. The corpus's own convention that the algebra supplies "the central scalar that makes the cutoff sector-blind" is a statement about the measure, and it is the reason the corpus can compare rungs at all. **This is also the connection between the two halves of the article**: the reduction of §*Integrating Out* is itself performed on the measure, and a change of variables is legitimate exactly when the measure it produces is the one the reduction expects.

## Redefinitions That Vanish on the Equations of Motion

**The most important class is the shift by the equation of motion.**

$$
\Xi\;\to\;\Xi+\delta\Xi,\qquad \delta\Xi\propto\frac{\delta S}{\delta\Xi} .
$$

**Three consequences, and the third is the one usually forgotten.**

- **The shift changes the density**, by terms of higher degree. So two densities related by such a shift are not equal.
- **The shift does not change observables, to the order considered**, because the change in the action is the equation of motion integrated against itself.
- **The invariance is order by order and not exact.** At the next order the shift contributes, and the contribution must be tracked if the order is being advanced. A reader who treats the equivalence as exact will drop a term that the next order needs.

**This is why the corpus's "the density is an equivalence class" claim is safe.** Two representatives of the class give the same observables to the stated order, and the class is the object the method actually uses. [What Invariance Cannot Decide](which-terms-survive-invariance-as-a-linear-condition-on-a-density.html) states the part of the density that no redefinition can remove: the declared coefficients are declared precisely because they sit in the class's invariant part.

## The Commutation Condition

**This is the second half's central statement.**

> A change of representation is legitimate if and only if it commutes with the operations of the method.

**Concretely, for every operation $O$ of the four stages and of the reduction, and for every truncation $T$,**

$$
D\bigl(O[S]\bigr)=O\bigl(D[S]\bigr),
\qquad
D\bigl(T[S]\bigr)=T\bigl(D[S]\bigr),
$$

**where $D$ is the dictionary.** The first says that computing in the new representation and then translating equals translating and then computing. The second says that truncating before or after the change gives the same result — which is *not* automatic, because the degree of an operator is not generally preserved by a nonlinear redefinition.

**Three tests follow, and a change of representation must pass all three before its results are used.**

| test | the statement | what a failure means |
|---|---|---|
| completeness | the dictionary is invertible on the relevant space | the representation has lost information |
| innocence | the Jacobian is field-independent, or it is included | a term has been dropped from the density |
| commutation with truncation | the degree is preserved, or its shift is computed | results at a given order are not the same order |

**The third test is the one that the corpus's transcriptions must pass repeatedly.** A nonlinear redefinition can turn an operator of one degree into a sum of operators of higher degree, and then a truncation taken before the change is not the same truncation as one taken after it. The residue is the migration of operators across the cut, and it must be computed rather than assumed away.

## What a Failure Means

**A failure of the condition is not automatically an error. It is one of two things, and distinguishing them is the scientific content of the change.**

- **A constraint.** The representation may fail to commute because the algebra it uses forbids a configuration the original allowed. Then the non-commutation is a physical statement: the reformulation is not a rewriting, and the difference is a prediction. This is the only route by which a change of representation produces new content.
- **A mistake.** The representation may fail to commute because the dictionary was stated incorrectly — a sign, an ordering, a term omitted, a Jacobian ignored. This is the overwhelmingly more common case, and the burden of proof runs toward it.

**The discipline is therefore: attempt to prove commutation; if it holds, the representation is a legitimate and useful rewriting; if it fails, assume a mistake until the failure has been shown to be a constraint.** A corpus whose transcriptions never test the condition has no way to tell its predictions from its typos.

**The corpus states its own line here, and it is the same line.** The section's articles each carry a paragraph naming what the algebra supplies and what it merely transcribes. Those paragraphs are the commutation test, performed article by article; where an article reports a failure, it reports a constraint and says so.

## The Invariant

**Two checks, one for each half, and each is an equality verified on a reference quantity.**

**For the reduction: observable equality, to the matched order.** For the set of quantities used in matching — and, as the real test, for at least one quantity *not* used — the two densities must give the same result to the claimed order. Matching guarantees agreement on the quantities used; agreement on an unused quantity is evidence that the reduction is correct and not merely fitted. A reduction that has never been tested on an unused observable has not been validated, and the corpus's matching articles state their unused checks where they have them.

**For the rewriting: commutation, verified on a reference quantity.** Choose one observable computable in both representations, compute it both ways, and compare to the claimed order. **The choice of quantity matters, and the reason is structural.** It must be one on which every stage has a nontrivial action, so that a failure in any one of them shows up. A quantity computed from the propagator alone tests only the Gaussian, and will pass for a dictionary that fails at the vertex or at the symmetry factor.

**The two checks are the same check at different scales of description.** The corpus's habit of checking a reduction on a computed number — a ratio, a residue, a coefficient — is both of them at once, and the numbers are quoted so that a reader can repeat the comparison.

## What the Algebra Supplies Here

**The algebra supplies the operators that survive the integration and the dictionary itself; it supplies neither the count nor the innocence.** The monomials built from the corpus's carriers are what the integration produces; which of them appears at which degree is read from the algebra. The map from a biquaternion field to the standard variables is the content of every article in the corpus. **But the number of conditions that must be matched is a property of the reduced density's coefficient count, and whether the map preserves the measure, the degrees and the truncation is not read off the algebra.** The first is a statement about the list; the second is proved, article by article, or it is not proved and the article says so.

## Summary

**A rung is derived from its parent by two operations: integrate out the field whose scale lies beyond the regime, then match the coefficients on observables.** The first gives a local series with undetermined coefficients; the second fixes them; running is the third operation and is not part of either.

**The craft is the count.** Enough conditions to fix every coefficient, no more, at one label, with the orders aligned. Underdetermined and overconstrained are both failures, and both are detectable before any diagram is computed.

**The reduction buys calculability, not content.** Its validation is agreement on a quantity that was not used in matching, and that agreement is the falsifiable statement the construction makes.

**The same member can be reached from below, by symmetry alone, and the two routes must agree where both exist.** The bottom-up route writes the most general density the symmetries admit and measures each coefficient; the top-down route computes them from a parent. The agreement is the strongest check the corpus has, and only the top-down route can say why a coefficient has the value it does.

**Running is an operation in three steps — define, fix, evolve — and its content is that the evolution is determined.** It is not a failure, and the one limitation adjacent to it, that the $\beta$ functions of a truncated density are themselves truncated, belongs to the truncation.

**A change of representation is legitimate exactly when it commutes with the operations of the method and with the truncation.** The invariance of the functional integral up to its Jacobian is the whole content: a trivial Jacobian gives a rewriting, a nontrivial one gives an anomaly that must be kept.

**Redefinitions that vanish on the equations of motion leave observables unchanged order by order, and not exactly.** The density is an equivalence class; the declared coefficients are its invariant part.

**Where commutation fails, the failure is a constraint or a mistake.** Assume the mistake until the constraint is shown, and verify each change on a reference quantity that exercises every stage.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Xi$ | the field kept in the reduced density, and the field in the unprimed representation |
| $\chi$ | the field integrated out |
| $S_{\mathrm{eff}}[\Xi]$ | the density produced by the integration |
| $\Gamma^{(n)}$ | the one-particle-irreducible functional at $n$ legs |
| $\Lambda$ | the truncation label, at which matching is performed, and in loop integrals a momentum cutoff |
| $g_i(\Lambda)$ | the coefficient of $\mathcal O_i$ at the scale $\Lambda$ |
| $d_i$ | the degree of the operator $\mathcal O_i$ |
| $\beta_i$ | the flow of $g_i$, $\Lambda\,\mathrm d g_i/\mathrm d\Lambda$ |
| $\mathcal O$ | an observable, independent of the scale |
| $D$ | the dictionary, the map between the two representations |
| $T$ | a truncation |
| $\Xi'$ | the field in the primed representation |
| $\delta\Xi$ | a shift proportional to the equation of motion |

## Further Reading

- [The Parameterised Action: An Ordered Family of Effective Field Theories](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html), the family between whose members this article moves.
- [The Limits of the Expansion: Gauge Fixing, Asymptotic Series and Strong Coupling](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html), the three boundaries that the operation of §*Running Is a Third Operation and Not Part of These Two* is not.
- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html), the shell integration, the flow and the fixed points.
- [The Heavy Sector Below Its Threshold: Decoupling, Matching, and the One Loop](the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html), the corpus's integration worked at its own threshold, and the downward direction of the scale.
- [Matching at $M_{\mathrm{VR}}$: Four Quantities Cross, and Every Mass Comes from the Vacuum That Made It](matching-at-m-c.html), the count of four conditions, worked.
- [The Feynman Rules and the Diagram Expansion: From the Gaussian to the Amputated Amplitude](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html), the Gaussian that the integration of a heavy field reuses.
- [Term Selection in an Effective Field Theory](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html), the ratio $Q/\Lambda$ and the coefficients it sizes.
- [Which Terms Survive, and What Invariance Cannot Decide](which-terms-survive-invariance-as-a-linear-condition-on-a-density.html), the invariant part of the class.
- [The Lagrangian and the Second Quantisation](the-lagrangian-and-the-second-quantisation.html), the corpus's largest single transcription, and its stated gap.
- [Power Counting on a Frame](power-counting-on-a-frame.html), the degrees by which the family is ordered.
