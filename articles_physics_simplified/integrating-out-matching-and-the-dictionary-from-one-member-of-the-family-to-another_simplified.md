# __Integrating Out, Matching and the Dictionary: From One Member of the Family to Another (simplified)__

----> <a href="../articles_physics/integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A member of the effective-Lagrangian family can be *derived* rather than postulated, by two operations in a fixed order — integrate out the field whose scale lies outside the regime, then match the remaining coefficients on observables to a stated order (running being a third operation, not part of either) — and, dually, a change of *variables* is a change of representation licensed exactly when it commutes with the operations of the method: $D(O[S])=O(D[S])$ and $D(T[S])=T(D[S])$ for every operation $O$ and truncation $T$.

## The Load-Bearing Ideas

### 1. Integrating out produces a local series with free coefficients

$$
e^{\,iS_{\mathrm{eff}}[\Xi]}=\int\mathcal{D}\chi\,e^{\,iS[\Xi,\chi]},
$$

where $\chi$ is the field removed (its characteristic scale lying beyond the regime) and $\Xi$ the field kept. Three structural features: the result is local to the order at which it is computed — a series of local operators in the kept field ordered by the removed field's scale, which is how the integration generates a member of the family rather than a non-local object (a reader who finds a non-local term has computed at too low an order, or integrated out a field that is not actually heavy in the regime); the result is a series, not a closed form, truncated like every other series in the method; and it is exact only in the limit of infinite separation of scales — at finite separation each operator carries a residual dependence on the removed scale, and that residue is what matching removes. So the two operations are not independent: the residue of the first is the input of the second.

### 2. Matching fixes the coefficients by equality of observables — and it is a counting problem

$$
\Gamma_{\mathrm{parent}}^{(n)}\Big|_{\text{to order }k}=\Gamma_{\mathrm{reduced}}^{(n)}\Big|_{\text{to order }k}\qquad\text{for a sufficient set of }n.
$$

"A sufficient set" is the crux: enough quantities to fix every coefficient and no more. A mismatch means the reduced density is underdetermined (a coefficient survives free) or overconstrained (the reduction is inconsistent and one of the two densities is wrong) — both detectable before any diagram is computed. Three points of method, each a common source of a finite error: on-shell and off-shell matching are equivalent when done consistently (off-shell is usually simpler, on-shell needs fewer conditions but must be aligned with the kinematics order by order — mixing the two in one calculation is a standard error); matching is order by order and the orders must be aligned, since misaligning them gives an answer wrong by a finite amount that looks entirely reasonable; and matching is done at one label, the same on both sides — using the coefficient at another label requires the running.

The corpus's own count is four: its threshold matching fixes four quantities and reads every mass from the vacuum that made it, four being as many conditions as the application can supply at that label.

### 3. There is a second route to the same member, and where both exist they must agree

$$
\text{top-down: }\text{parent}\to\text{integrate out}\to\text{match}
\qquad\qquad
\text{bottom-up: }\text{symmetries}\to\text{the most general list}\to\text{measure}
$$

The bottom-up route is licensed by the theorem about lists — the most general density consistent with the symmetries reproduces the low-energy limit of every parent sharing those symmetries, the parent entering only through coefficient values — so a list written from symmetry alone is a legitimate member rather than a guess at one. Where both routes exist they must agree, and the agreement is the strongest check the corpus has: a measured and a computed coefficient are two determinations of one number, and a disagreement is an error in the parent, the matching, or the measurement, not something resolved by preferring either. The routes differ in cost and not in status: top-down pays for a parent and returns a reason with the number; bottom-up pays one measurement per coefficient and returns the number alone.

### 4. Running is a third operation, and it carries no freedom

The coefficients depend on the label at which the truncation was made, $\mathcal{L}_{\Lambda}=\sum_{d_{i}\le d_{\max}(\Lambda)}g_{i}(\Lambda)\mathcal{O}_{i}[\Xi]$, and each absorbs the effect of the operators discarded at that truncation — so a coefficient quoted without its scale is incomplete in the way a length without units is. This is a consequence of truncating, not of diverging: two readers truncating the same exact density at two degrees write two different lists of coefficients, both correct, both describing the same physics; nothing has diverged, each has folded a different set of operators into the numbers kept. The scale is the price of keeping a finite list, paid whether or not an integral is infinite.

| step | what is done | what is free | what is not free |
|---|---|---|---|
| define | express the density in parameters at a chosen scale | the scale and the scheme | that a choice must be made |
| fix | determine the parameters from chosen conditions | which observables, at which kinematics | that enough conditions are needed to fix every coefficient |
| evolve | compute the change of the parameters with the scale | nothing | the evolution, which is determined |

The freedom in the third step is zero, and that is the content of the operation: once the density is fixed and the conditions chosen, the motion is computed, not selected. The requirement that no observable depend on the scale,

$$
\Lambda\frac{\mathrm{d}}{\mathrm{d}\Lambda}\mathcal{O}=0\quad\Longrightarrow\quad\Lambda\frac{\mathrm{d}g_{i}}{\mathrm{d}\Lambda}=\beta_{i}(g),
$$

is what converts a family of arbitrary numbers into a prediction: the value at one scale fixes the value at every other, and the $\beta_{i}$ (the beta functions) are computed, not chosen. The cancellation is exact only where the truncation is exact: in a truncated density it holds to the truncation's order with a remainder the size of the discarded operators, so the running of a truncated density is itself a truncated statement and must be reported with the same error — a reader quoting a $\beta$ function to more orders than his truncation supports has quoted an artefact.

The three operations answer three different questions: integrating out says *which operators appear*, matching *what their coefficients are at one label*, running *how those coefficients change with the label*. They must be consistent — matching at one label then running to another must agree with matching directly at the second, a nontrivial check on the whole reduction. Running is used in both directions: raising the scale restores the ignored higher-degree operators, lowering it discards the irrelevant ones and shifts the coefficients to compensate; the upward direction is where the list grows and rungs are compared, the downward direction where the reduction is performed and thresholds appear.

A general member carries an infinite tower — each degree brings its coefficients, each order its counterterms, no coefficient determined by the method but each determined everywhere once determined somewhere. A renormalisable theory is the member whose label can be sent to infinity at fixed predictions, where finitely many coefficients absorb everything and the tower's contributions vanish with $Q/\Lambda$: a property of one member, not of the family. A member whose label cannot be removed is not worse; its label is a physical scale and its predictions carry $Q/\Lambda$ as a parameter.

### 5. Renormalisation is not a failure — the distinction must be stated

A failure is a place where the method stops applying *even when performed perfectly*: an uninvertible kernel, a non-convergent series, a coupling of order one. The scale is not such a place — it is where the method applies and must be performed. If the cancellation is implemented correctly the result is finite, scale-independent, and the method proceeds with no residual limitation; if incorrectly, the result is wrong, and that is an arithmetic error, not a boundary. The only genuine limitation nearby belongs to the truncation (the truncated $\beta$ functions), a property of the finite list. Treating the scale as a breakdown leads to the belief that the method is valid only when the answers are finite, which is false: the operation is required in every finite theory as much as in any other.

What the reduction buys is three things and no fourth: fewer fields (every diagram containing the removed field disappears); a different grading (naturally graded by a parameter small in the low regime, so the reduced rung can be *more* accurate than the parent at low energy despite fewer terms); and a finite coefficient count at each order, each measured or computed, whose agreement on a quantity *not* used in matching is the falsifiable content of the construction. It buys no new physics: it re-expresses the parent's statements where they are calculable.

### 6. Every statement about representation follows from the invariance of the integral

$$
\int\mathcal{D}\Xi\,e^{\,iS[\Xi]}=\int\mathcal{D}\Xi'\Bigl\lvert\frac{\mathcal{D}\Xi}{\mathcal{D}\Xi'}\Bigr\rvert\,e^{\,iS[\Xi(\Xi')]}.
$$

Two cases. If the Jacobian is trivial (a linear change, or one whose Jacobian is field-independent), only the density changes and the change is an innocent rewriting: the diagram series computed from $S'$ in the primed variables is the same series. If the Jacobian is not trivial, the change contributes a term to the density that must be kept — omitting it is the standard source of an anomaly, and the corpus states its anomalies exactly this way, as a term the transformation produces and the naive transcription drops. The measure is therefore not a technicality: a change preserving the action but altering the measure is not a rewriting, and the alteration is physics.

The most important class is the shift by the equation of motion, $\Xi\to\Xi+\delta\Xi$ with $\delta\Xi\propto\delta S/\delta\Xi$. It changes the density by terms of higher degree (so two densities related by such a shift are not equal); it does not change observables to the order considered (the change in the action is the equation of motion integrated against itself); and the invariance is order by order, not exact — at the next order the shift contributes, and a reader who treats the equivalence as exact will drop a term the next order needs. This is why "the density is an equivalence class" is safe: two representatives give the same observables to the stated order, and the class is the object the method uses; the declared coefficients are declared precisely because they sit in the class's invariant part.

### 7. The commutation condition, and what a failure means

> A change of representation is legitimate if and only if it commutes with the operations of the method.

Concretely, with $D$ the dictionary (the map between representations), for every operation $O$ of the four stages and of the reduction and every truncation $T$,

$$
D\bigl(O[S]\bigr)=O\bigl(D[S]\bigr),\qquad D\bigl(T[S]\bigr)=T\bigl(D[S]\bigr):
$$

computing in the new representation and then translating equals translating and then computing; and truncating before or after the change gives the same result — not automatic, because the degree of an operator is not generally preserved by a nonlinear redefinition. Three tests follow, and all must pass before results are used:

| test | the statement | what a failure means |
|---|---|---|
| completeness | the dictionary is invertible on the relevant space | the representation has lost information |
| innocence | the Jacobian is field-independent, or it is included | a term has been dropped from the density |
| commutation with truncation | the degree is preserved, or its shift is computed | results at a given order are not the same order |

The third test is the one the corpus's transcriptions must pass repeatedly: a nonlinear redefinition can turn an operator of one degree into a sum of higher-degree operators, so a truncation before the change is not the same truncation as after it, and the residue (the migration of operators across the cut) must be computed rather than assumed away.

A failure is not automatically an error; it is one of two things, and distinguishing them is the scientific content of the change. A constraint: the representation fails to commute because the algebra it uses forbids a configuration the original allowed, so the non-commutation is physical and the difference is a prediction — the only route by which a change of representation produces new content. Or a mistake: the dictionary was stated incorrectly (a sign, an ordering, an omitted term, an ignored Jacobian) — overwhelmingly the more common case, and the burden of proof runs toward it. The discipline: attempt to prove commutation; if it holds the representation is a legitimate rewriting; if it fails, assume a mistake until the failure has been shown to be a constraint. A corpus whose transcriptions never test the condition has no way to tell its predictions from its typos — which is why the section's articles each carry a paragraph naming what the algebra supplies and what it merely transcribes: those paragraphs are the commutation test performed article by article.

### 8. The two checks

For the reduction: observable equality to the matched order, for the quantities used in matching *and* — as the real test — for at least one quantity not used. Matching guarantees agreement on the quantities used; agreement on an unused quantity is evidence the reduction is correct rather than merely fitted, and a reduction never tested on an unused observable has not been validated. For the rewriting: commutation, verified on a reference quantity computable in both representations — chosen so that every stage has a nontrivial action, since a quantity computed from the propagator alone tests only the Gaussian and will pass for a dictionary that fails at the vertex or at the symmetry factor. The two checks are the same check at different scales of description.

## What the Article Does Not Claim

- It does not claim a derived rung says anything the parent does not: it buys calculability, not content, and any difference between the two is an error in one of them.
- It does not claim two densities related by a general field redefinition are unobservably different: that holds only for redefinitions of a particular form (those vanishing on the equations of motion), and a general redefinition changes the measure, whose change is an observable contribution — asserting invariance without the condition is how an anomaly is missed.
- It does not claim the scale is a failure of the method, nor that matching is possible without counting conditions.
- It does not claim the algebra supplies the number of conditions or the innocence of the dictionary: the first is a statement about the list, the second is proved article by article.

## Five-Sentence Summary

1. A rung is derived from its parent by integrating out the field beyond the regime, which yields a local series with undetermined coefficients, and then matching those coefficients on observables.
2. The craft is the count — enough conditions to fix every coefficient, no more, at one label, with orders aligned — and running is a third operation whose evolution step carries no freedom.
3. Renormalisation is not a boundary of the method but an operation it requires, and what the reduction buys is fewer fields, a better grading, and a finite coefficient count that can be checked on an unused observable.
4. A change of representation is legitimate iff it commutes with the operations and the truncations, which requires completeness, innocence of the Jacobian, and commutation with truncation.
5. A failure of commutation is either a constraint (a prediction) or a mistake (an error), and the burden of proof runs toward the mistake.

## One-Sentence Version

In biquaternion form one member of the effective-Lagrangian family is derived from another by integrating out a field and matching the coefficients to a label — running being a separate operation with no free step — and every change of representation, including the corpus's own transcription into the algebra, is licensed only where the dictionary commutes with the operations and the truncations.

## What This Simplification Omits

- The introduction's framing of the two halves and the objection/answer pair, the position statement, the discussion of the corpus's own heavy-sector instance, the summary and notation sections, and the further reading.

Kept: the integrating-out display with its three structural features; the matching equality with the counting craft and the three points of method plus the count of four; the two routes with the licensing theorem; the running display, the three-step table, the $\beta$ equation, the truncated-$\beta$ caution, and the two directions of use; the renormalisable-member definition; the failure-versus-operation distinction with the three genuine boundaries; the three things the reduction buys; the invariance of the integral with the two Jacobian cases and the anomaly remark; the equation-of-motion shift with its order-by-order caveat; the commutation condition, its two equations, the three-test table and the constraint/mistake distinction; and the two checks with the choice-of-quantity requirement.
