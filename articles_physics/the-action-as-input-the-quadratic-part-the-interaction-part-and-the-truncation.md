# __The Action as Input: The Quadratic Part, the Interaction Part, and the Truncation__

----> <a href="../articles_physics_simplified/the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The first operation of the Lagrangian method is a truncation, not a computation. For the situation at hand — the fields it contains, the group they carry, the derivative order the density may reach — one writes down every term the filters admit up to a stated degree: the kinetic terms, the mass terms, the fixing terms, the ghost terms, every interaction monomial, and the source. The list is finite because the degree bound cuts it, and the cut is the truncation. It is then grouped by degree in the field. What is cut is cut at a stated degree, and its size is stated with it.

**Only the sum is physical.** This is the article's central sentence and the section's. The density $\mathcal L$ is the theory. The split into $\mathcal L_{2}$ and $\mathcal L_{\ge3}$ is the bookkeeping that organises perturbation theory, and the bookkeeping is not unique. It moves under field redefinitions, and it moves under a change of the point about which the field is expanded. Two physicists with the same theory and different expansion points write different $\mathcal L_{2}$'s and compute the same physics. A diagram is a statement about a split; a statement about a split is a statement about the theory only through the sum it came from.

**Why the stage deserves an article.** The stage looks trivial — *write the Lagrangian* — and it is where the method's physics is decided. A term cut from the list is a propagator or a vertex that never appears, and no later stage recovers it; a coefficient misread here is a wrong vertex at every order. The stage has one rule — write every term the filters admit up to the stated degree — and two traps: believing that the grouping is a statement about the theory instead of about the calculation, and forgetting that the cut is an approximation whose error must be quoted.

**And the cut is made by a number that orders it.** The diagram sum is a formal series, and a series is truncated only by a number that orders it: a grading assigns to each coupling a power of the ordering parameter and to each diagram the sum of its vertices' powers. Two truncations in different parameters generally do not commute, so the order in which they are applied is part of the calculation and must be declared. A result quoted without its grading cannot be compared with any other result, because the comparison is a comparison of two different truncations that have been given the same name.

**And the finite list is chosen, not given.** Once derivatives are allowed, the terms a symmetry admits are infinite; a calculation keeps finitely many. The passage from the infinite list to the finite one is a decision, made from the accuracy the answer must reach, the scale at which the observable is measured, and the label at which the family is read. That decision is what makes the calculation an approximation with a stated error rather than a truncated formula with an unstated one: one inequality, keep the operator whose estimated contribution $\lvert g_i\rvert(Q/\Lambda)^{d_i-4}$ reaches the required accuracy.

**The strongest objection.** *If the split is arbitrary, the diagrams are arbitrary.* The answer is the sentence above, read as a theorem of the method: a change of split changes which diagrams one draws and not what their sum is, because the sum is the density's. [The Leading Order](the-leading-order-tree-diagrams-as-the-stationary-phase-of-the-path-integral.html) makes the same point from the other side, where the sum of the tree diagrams is the solution of the equation the unsplit density defines.

**Position.** The first article of the section *The Lagrangian Method*, and stage $0$ of the chain that [the hub](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) states. It carries three things the stage alone would not: the list and its filters, the grading that truncates the series the list generates, and the rule that prunes the list to a stated accuracy. The first is what stage $0$ writes; the other two decide what it is handed and how much of it is kept, and neither produces an object, which is why neither is a stage.

## The Input Is a Truncated List, Not an Order

**A situation is specified before anything is computed.** The specification has three parts, and each part narrows the list.

| the part | what it fixes | where the corpus states it |
|---|---|---|
| the field content | which carriers are present, hence which degrees appear | [The Carrier Roster](the-carrier-roster-three-spins-and-no-fourth.html) |
| the group | which representations exist and which terms survive invariance | [What a Group Can Accept](what-a-group-can-accept-a-carrier-must-transform-in-a-representation.html) |
| the derivative order | how many derivatives a term may carry | [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html) |

**The list is what the filters leave after the degree bound, and the filters run in one order.** The carrier roster comes first, because a field must exist before a group can act on it. The group comes second, because invariance is a condition on terms built from fields. The derivative and dimension bounds come third, because they need a field content to count. What the three leave is a finite candidate space, and the truncation is a choice inside it: the degree at which the list stops.

**The truncated list is a list of monomials, not a formula.** Every term is a monomial in the fields and their derivatives times a coefficient. That is what makes the next two stages possible: a monomial has one degree, so it goes into one of the two groups, and it has one coefficient, so it becomes one vertex.

## The List Is Constrained, and Then Cut

**The collection is not "anything goes", and the constraints are what make it a scientific step.** Three bounds and one classification do the work.

**The bounds are field content, symmetry and derivative order.** The field content fixes which monomials exist at all. Symmetry is a set of linear conditions on their coefficients, and its kernel is the admitted set. The derivative order and the dimension bound the search, and the bound is what turns an infinite list into a finite one. [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html) states the three and records what the count does not close: it proves finiteness and not uniqueness.

**The classification is of the coefficients, and it has exactly three sources.** Every coefficient in the list is forced by the basis, required from outside invariance, or declared. The three are not degrees of confidence; they are three different kinds of statement, and conflating them is what makes a theory unfalsifiable in the part where it is physics.

| source | what it means | the corpus's case |
|---|---|---|
| forced by the basis | the normalisation of a square fixes it | the $\tfrac12$ of a kinetic term, the $\tfrac14$ of a curvature square |
| required from outside invariance | a sign, fixed by positivity | the sign that makes the energy bounded below |
| declared | a choice among survivors, labelled as a choice | the quartics of the primordial potential, with the odd-power one set to zero |

**A "collection" that skipped the classification would be a list of numbers with no ledger.** [What Invariance Cannot Decide](which-terms-survive-invariance-as-a-linear-condition-on-a-density.html) is the article that keeps the three apart, and this stage inherits its verdicts rather than re-arguing them.

## The Filter That Is Not Applied

**A reader coming from the older literature expects a fourth filter, and this stage does not apply it.** The filter is renormalisability: keep only the terms whose divergences can be absorbed by the terms already written. It is a theorem about one special list, not a condition a density must meet. Applied as a rule it would delete every operator above the marginal degree, and delete with them the finite corrections those operators carry — the corrections a measurement at a finite accuracy can see.

**What replaces it is the degree bound, and the bound is a statement about accuracy.** Every term the symmetries admit is written down, and the bound says where the writing stops. The bound is set by the size of the first term omitted, as [term selection](#the-rule) computes it, and not by any property of the terms themselves.

**A renormalisable theory is then a special case of the family, not a different kind of density.** It is the case in which the coefficients above the marginal degree are zero at the label in use and stay negligible at every scale the application reaches. That is a strong and useful accident, and it is an accident: nothing in the filters produces it. A census that stops at degree four is a choice of label, and a choice that must be declared as one.

**Nothing in the stages changes when the bound is raised.** Stage $2$ inverts a quadratic operator and stage $3$ expands a polynomial; a list carrying operators of degree six is as finite as a list stopping at four, and the four stages treat the two identically. What changes is the counterterms: each order in the expansion brings the operators of that order, the list does not close at any finite degree, and it does not need to. That is the sense in which [Integrating Out, Matching and the Dictionary](integrating-out-and-matching-from-one-effective-field-theory-to-another.html) runs infinitely many coefficients rather than repairing a breakdown.

## The Grouping into Two Parts

**The grading is by degree in the field, and the two operative groups are degree two and degree three or more.** Written in full, the density grades as

$$
\mathcal L=\mathcal L_{0}+\mathcal L_{1}+\mathcal L_{2}+\mathcal L_{\ge3},
$$

and the four groups have four different jobs.

| group | degree | what it is | where it goes |
|---|---|---|---|
| $\mathcal L_{0}$ | $0$ | a constant, a vacuum energy | a number: the gravity article carries it as an additive $\Lambda$ and calls it "not part of the action problem" |
| $\mathcal L_{1}$ | $1$ | a term linear in the field | the source $J$, and a tadpole that a chosen expansion point removes |
| $\mathcal L_{2}$ | $2$ | kinetic, mass, fixing | the Gaussian, hence the propagator |
| $\mathcal L_{\ge3}$ | $\ge3$ | every interaction monomial | the vertices |

**The two groups that matter are $\mathcal L_{2}$ and $\mathcal L_{\ge3}$, and the other two are bookkeeping.** $\mathcal L_{1}$ is not an interaction: a linear term is a source, and the generating functional carries it in the exponent as the source term $\frac{2\pi}{h}\int J\Xi$. $\mathcal L_{0}$ is a number: it shifts the action by a volume and enters neither a propagator nor a vertex, and whether it is carried is the cosmological-constant question and not this section's. The plan's two-way split is therefore the operative one, and the grading above says where the two omitted groups went.

**The grouping is a reorganisation and not a truncation.** Nothing is deleted. $\mathcal L_{2}+\mathcal L_{\ge3}$ is $\mathcal L$ minus a constant and a source, and a constant and a source are not physics at the level of the diagrams. If a term were dropped, a propagator or a vertex would be missing, and the missing object would show up as a wrong answer at the first order that needed it.

**The grouping is not the same as the expansion parameter.** The split is by field degree; the expansion is by coupling. A quartic monomial is of degree four and of order one in its coupling, and the method uses the second number. This is the one place where a reader who thinks of "orders" as field degree goes wrong, and it is stated again in [the vertex stage](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html).

## Only the Sum Is Physical

**The split is not invariant, and three operations move it.** Each is a real computation, not a pathology.

**A field redefinition moves it.** Redefine $\tilde\Xi\mapsto\tilde\Xi+\alpha\tilde\Xi^{3}$ and a quartic term contributes to the quadratic part. The density is unchanged as a functional of the new field; the grouping is not.

**A change of expansion point moves it.** Expand the quartic about a constant background and a quartic term becomes a mass term. This is the operation the corpus performs whenever it breaks a symmetry, and it is the clearest case: the same density, a different $\mathcal L_{2}$, and a different propagator.

**A change of the vacuum moves it.** A shift of the field by its expectation value is the previous operation with the shift fixed by a condition rather than chosen.

**What the invariance of the sum buys.** Because every one of the three leaves $\mathcal L$ unchanged, the sum of the diagrams is unchanged too. The diagrams themselves are different. A mass insertion in one split is a four-point vertex in another, and the two computations agree order by order in their own couplings because they are the same Feynman–Dyson series of the same integral.

**The statement to keep.** Only the full sum $\mathcal L$ is physical. The split into $\mathcal L_{2}$ and $\mathcal L_{\ge3}$ is the bookkeeping that organises perturbation theory, and it moves under field redefinitions and changes of expansion point. A reader who forgets this will read a diagram as a fact about the theory rather than as a term in a series about a chosen split.

## The Split Moves: The Quartic about a Background

**The worked case is the corpus's own quartic.** [The Lagrangian and the Interacting Scalar Field](the-lagrangian-and-the-interacting-scalar-field.html) writes

$$
\mathcal L_{\mathrm{int}}=-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2},\qquad N=\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde\Xi\bigr),
$$

and this article asks what the split does when the field is expanded about a constant background. Write the background as $\varrho_{0}e_t$ and the fluctuation as $\xi$, so that $N=\varrho_{0}^{2}+2\varrho_{0}\mathrm{Sc}(\xi)+\mathrm{Sc}(\xi^{*}\xi)$ in the one-component chart. Then

$$
N^{2}=\varrho_{0}^{4}+4\varrho_{0}^{3}\mathrm{Sc}(\xi)+4\varrho_{0}^{2}\bigl(\mathrm{Sc}(\xi)\bigr)^{2}+2\varrho_{0}^{2}\mathrm{Sc}(\xi^{*}\xi)+\cdots
$$

**The quadratic terms were recomputed symbolically, and they split the fluctuation into two masses.** The last two terms are the quadratic ones, and with the background real and the fluctuation written as a radial part $u$ and a transverse part $w$ they combine to give

$$
-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}\;\supset\;-\frac{3\varpi_{\mathrm{cpl}}}{2}\varrho_{0}^{2}\,u^{2}-\frac{\varpi_{\mathrm{cpl}}}{2}\varrho_{0}^{2}\,w^{2},
$$

so the radial direction acquires three times the mass the transverse directions acquire. The ratio $3$ is exact, and it is the same $3:1$ that the symmetry-breaking articles of the corpus use.

**What this shows about the split.** The quartic monomial sat in $\mathcal L_{\ge3}$ before the expansion and contributes to $\mathcal L_{2}$ after it. Nothing about the theory changed. The propagator changed, because the propagator is the inverse of whatever $\mathcal L_{2}$ the split selected. A reader who believed the split was a fact about the theory would conclude that the background had created a mass; the mass was in the quartic and the split moved it.

**The warrant.** The expansion was recomputed with a symbolic algebra on the one-component chart, and the coefficient ratio came out $3$ exactly. The check is small and it is stated because the claim is the article's central one.

## The Truncation at Three Rungs

**The list is different at every rung, and the difference is the whole of the rung's physics: a rung is a truncation.** Three columns show the shape.

| rung | $\mathcal L_{2}$ | $\mathcal L_{\ge3}$ | vertex types |
|---|---|---|---|
| central scalar, quartic | the free Klein–Gordon density, $-\mathrm{Sc}(\partial\tilde\Xi^{*}\partial\tilde\Xi)-4\pi^{2}\nu_m^{2}\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ | $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$ | one, the four-point |
| QED | the free Dirac density plus the free Maxwell density; no fixing, no ghost, because the corpus's QED article stops at the classical action | $\frac{2\pi q}{h}\mathrm{Sc}\bigl[\tilde\Xi^{*}\tilde A_{\Phi}\tilde\Xi\bigr]$ | one, the fermion–photon |
| Yang–Mills | the quadratic connection density plus the fixing term plus the ghost term | the three- and four-gluon terms and the ghost–gluon term, all from the commutator in the curvature | four, with the ghost |

**Each row is a truncation and not a derivation.** The scalar's list is [the interacting scalar article's](the-lagrangian-and-the-interacting-scalar-field.html). The QED list is [the QED article's](the-lagrangian-and-quantum-electrodynamics.html), which states in as many words that it has no fixing term, no ghost term and no vertex, and that the vertex is a quantisation's object. The Yang–Mills list is [the Yang–Mills action article's](the-yang-mills-equation-in-biquaternionic-form.html), with the fixing and the ghosts from [The Connection Path Integral](the-connection-path-integral-in-biquaternionic-form.html).

**The QED row is the one that shows why the truncation is a stage.** The classical article collects three terms and stops. The method's stage $0$ must add the fixing term and the ghost term, because without them $\mathcal L_{2}$ is not invertible and stage $2$ has nothing to invert. The fixing and the ghost are not physics added to QED; they are the price of writing its quadratic part as an invertible operator, and [the boundaries of the method](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) is where that price is named.

## The Grading

**The three lists above are cut, and the cut needs a number that orders what is left; that number is the grading.** A grading assigns to each coupling a power of the ordering parameter, and to each diagram the sum of its vertices' powers.

$$
\text{order of a diagram}=\sum_i \nu_i V_i ,
\qquad \nu_i \text{ the power carried by } g_i .
$$

**Two properties matter, and each is a statement of method.**

- **The grading is homogeneous in each coupling.** The order of a diagram depends only on its vertex content, not on its topology. This is what lets the truncation be decided combinatorially, before any integral is evaluated: a reader can say which diagrams survive a truncation by counting vertices.
- **The grading is a choice.** Nothing forbids assigning the same power to every coupling, and nothing forbids unequal weights. Both are legitimate. Which is *useful* depends on whether the resulting parameter is small in the regime of interest, and that is an empirical question about the application, not a theorem.

**The grading of the list and the grading of the series are distinct, and the distinction is the section's.** [Stage $0$](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) grades the *list* by degree in the field, for the split. This article grades the *series* by power of the coupling, for the truncation. The first decides which diagrams exist; the second decides which are kept. Confusing the two produces the classic error of calling a change of split a change of order.

**The choice of grading is where the corpus's loop expansion and its coupling expansion part company.** The loop number counts internal integrations; the coupling power counts vertices. They are different gradings of the same diagrams, and [the leading order](the-leading-order-tree-diagrams-as-the-stationary-phase-of-the-path-integral.html) states the one case in which they agree.

## The Ratio of Scales Is a Third Grading

**An effective field theory carries a third grading, and the literature's power counting is that one.**

$$
\text{order of }\mathcal O_i=d_i-4,
\qquad
\text{its contribution}\sim\Bigl(\frac{Q}{\Lambda}\Bigr)^{d_i-4},
$$

with $Q$ the scale of the observable and $\Lambda$ the label. It grades the *list* and not the diagrams, and a term is sized by it before any integral is evaluated.

**Three differences separate it from the two gradings above, and each changes how a calculation is written.**

- **It orders the list, not the series.** The coupling grading of this article assigns a power to a vertex and hence to a diagram. The scale grading assigns a power to an operator and hence to a coefficient. The first decides which diagrams are kept; the second decides which terms exist to be drawn.
- **Its small parameter is a regime and not a theory.** $Q/\Lambda$ is small in a regime of a theory. The same density read at another $Q$ has another ordering, and the same diagram has another size. A coupling, by contrast, is small or large independently of the kinematics.
- **The application supplies it.** The powers $\nu_i$ are a choice of bookkeeping, as this article says; $d_i-4$ is fixed by the operator's dimension and by nothing else. The scale ratio is the one grading the algebra fixes the exponents of and the application fixes the value of.

**The two gradings are multiplied and neither replaces the other.** A diagram's size is the product of its vertices' coefficients and of its loop factors, and each coefficient carries the scale ratio of its operator. So the scale grading enters *inside* the coupling grading, through the estimated size of the coefficient, and [term selection](#the-rule) is the article where the multiplication is performed.

**A reader who conflates the two calls a term of higher order when it is only of higher dimension.** A dimension-six operator can be first order in its coupling and second order in the scale ratio at once. Which of the two orders is meant must be said, and saying it is the whole of this article's discipline.

## Several Parameters at Once

**In practice the grading is a vector, and the series is a multiple expansion.**

$$
\varepsilon=\{\varepsilon_1,\varepsilon_2,\dots\},\qquad p=\sum_a p_a\,\varepsilon_a .
$$

**Three consequences, each a statement of method.**

1. **A multi-parameter truncation is a region, not a threshold.** "The leading order" is not a number; it is a corner of an order lattice. A reader who says "leading order" without saying which corner has said nothing.
2. **The parameters are independent as bookkeeping but not as physics.** If a coupling is small because a second parameter is small, the two orders are not independent, and the grading must say which dominates. Otherwise a term can be counted twice — once as a coupling order and once as a parameter order.
3. **The error is the first term outside the region.** With one parameter that is a single number. With several it is a boundary, and its size must be estimated *on that boundary*, not at the origin.

**The corpus's own counting is of the second kind.** [Power Counting on a Frame](power-counting-on-a-frame.html) uses a frame in which a parameter multiplies the monomials, so the order of a term is its degree in that parameter; [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html) uses the dimension bound. The two gradings coexist, and where they disagree the disagreement is a statement about which parameter is smaller in the regime, not about which counting is right.

## Non-Commuting Truncations

**This is the article's central statement, and it is easy to state and easy to overlook.**

> Truncating in one parameter and then in another generally gives a different result from truncating in the other order.

**Formally, if $T_1$ and $T_2$ are the two truncations,**

$$
T_1^{(n)}\,T_2^{(m)}\neq T_2^{(m)}\,T_1^{(n)} .
$$

**The reason is not exotic.** Each truncation discards terms. A term that lies inside the retained region for one order of operations may lie outside it for the other, and the discarded remainder propagates differently through the subsequent stages. The simplest instance is a residue of order $\varepsilon_1^{\,n+1}\varepsilon_2^{\,0}$ that one ordering retains and the other drops.

**Three consequences follow, and each changes how a calculation is written.**

- **The order of operations is part of the method.** It must be declared, exactly as the grading is declared. An undeclared order of truncations is not a calculation; it is a number whose provenance is unknown.
- **The residue is content, not error.** Where the two orderings differ, the difference is a real contribution that one ordering keeps. That residue is frequently the most interesting object in the calculation, and it is invisible whenever the ordering is left implicit. This is why the section treats the non-commutation as a subject rather than as a nuisance.
- **Commutativity is a special case, and it must be proved.** For a pair of parameters the two orderings may agree to the order of interest. That agreement is a result; it is not a default, and a reader who assumes it has assumed the answer.

**The corpus has one worked instance of the residue, and it is the reason the corpus's reading order is stated.** The action quantum enters once, in the promotion stated in [The Lagrangian and the Second Quantisation](the-lagrangian-and-the-second-quantisation.html), and nowhere earlier. That rule is a statement about the order of two truncations: the truncation that defines the classical bracket must be taken before the truncation that counts loops, and reversing them is not the same calculation. [the boundaries of the method](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) is where the reversal becomes visible as the asymptotic boundary.

## The Composition Law

**Two truncations composed give a truncation of the composed order, plus a remainder.**

$$
T_1^{(n)}\,T_2^{(m)}=\sum_{p_1\le n,\ p_2\le m}\text{terms}\;+\;\text{remainder},
\qquad
\text{remainder}=O(\varepsilon_1^{n+1})+O(\varepsilon_2^{m+1})+\text{cross terms}.
$$

**Composing three or more multiplies the number of orderings that must be considered, and the number of possible residues.** This is why a systematic study is organised as a lattice of orderings rather than as a list of cases: the cases are the corners, and the corners are fewer than the paths between them. A study that enumerates paths instead of corners will report the same corner many times and call the repetitions independent checks.

**The corpus's structure follows this law.** The sections are ordered so that each truncation is taken once, in one place, and the articles that follow rely on the order rather than re-taking it. That is why the reading order of the constants is stated as a rule and not as a preference.

## The Rule

**The grading says how the terms are ordered and the composition law says how the orderings compose; the rule says which terms survive at a stated accuracy.** Three numbers enter, and each comes from a different place.

| symbol | what it is | where it comes from |
|---|---|---|
| $\Lambda$ | the label at which the family is read, the cutoff | a choice, constrained from both sides by [the family of actions](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) |
| $Q$ | the scale of the observable | the kinematics of the question |
| $\epsilon$ | the accuracy the answer must reach | the question, stated as a number |

**The rule is one inequality.**

$$
\text{keep }\mathcal O_i
\quad\Longleftrightarrow\quad
\bigl\lvert g_i\bigr\rvert\left(\frac{Q}{\Lambda}\right)^{d_i-4}\ \ge\ \epsilon ,
$$

with $g_i$ the coefficient at $\Lambda$ and $d_i$ the degree of the operator. The left side is the estimated contribution of the term to the observable, relative to the leading one, and the rule keeps the term when that contribution is at least as large as the accuracy required.

**The rule reproduces the three regimes as a consequence, and this is the first check on it.** For $d_i<4$ the ratio is raised to a negative power, so the contribution grows as $Q/\Lambda$ falls: the term is kept at every accuracy and cannot be cut. For $d_i=4$ the contribution is $\lvert g_i\rvert$, independent of the ratio: the term is kept or cut according to a coefficient that no power of the cutoff suppresses. For $d_i>4$ the contribution falls: the term is cut once the ratio is small enough. The three regimes of [the family of actions](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) are the three behaviours of one function, and the article that states them as a table states them here as a limit.

**The rule implies the closure that [the family of actions](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html) demands.** If two operators carry coefficients of one order, the one of lower degree has the larger contribution whenever $Q<\Lambda$, so the rule never retains a term while cutting a lower-degree term of the same class. That is the first trap of the family — a list not closed under lowering the degree — and the inequality closes it without a separate check.

**The rule is a comparison of sizes and not a bound on error.** It says which terms matter. It does not say how much the answer would move if a kept coefficient were wrong, and it does not say what the sum of the cut terms is; that sum is estimated term by term, and the estimate is the article's next subject.

**The constant term is kept by the rule and then divides out.** A degree-zero operator has the largest contribution of all, so no accuracy cuts it. It multiplies $Z[J]$ by a phase, and every correlator normalised by $Z[J]$ is free of it. [Stage $0$](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) says where it goes: into the vacuum energy, not into a diagram.

## The Estimate of a Coefficient

**The estimate is a statement about the label at which the operator is generated, and it has one content: at that label the coefficient is of order one.**

$$
g_i(\Lambda_i)\sim1
\quad\text{in the units }\Lambda_i\text{ supplies},
$$

so a coefficient quoted at a lower label has been reduced by the running and by the loops that generate it. Three corrections are standard, and each multiplies the estimate rather than replacing it.

| correction | the factor | when it applies |
|---|---|---|
| a loop-generated operator | $\frac{1}{16\pi^{2}}\approx6.3\times10^{-3}$ per loop | the operator has no tree-level source in the parent |
| a coupling at each vertex of its generator | one power per vertex | the operator is generated by an interaction of known strength |
| a strongly coupled generator | $4\pi$ per loop instead of $1/16\pi^{2}$ | the sector that generates it is not weakly coupled |

**The estimate fails in three ways, and each is a statement about the application.** When the ratio $Q/\Lambda$ is near one, no power suppresses anything, the rule keeps every term, and the list is not an approximation of anything. When a coefficient is small for no visible reason, the rule cuts a term that a measurement would need; the smallness is then either protected by a symmetry, in which case it is a fact and the rule is right, or it is a fine-tuning, in which case the selection is right and the model is the puzzle. When the generating sector is strongly coupled, the loop factor is $4\pi$ and not $1/16\pi^{2}$, and the two differ by $64\pi^{3}\approx2.0\times10^{3}$: an estimate that used the weak factor is wrong by three orders of magnitude.

**The estimate is the one place in the method where a number is assumed rather than derived.** Every stage of the chain is exact at its order; the estimate is not an order, it is a size. A reader who wants the selection to be a theorem is asking for the coefficients to be computed, and computing them is what [matching](integrating-out-and-matching-from-one-effective-field-theory-to-another.html) does when a parent theory is available. Where no parent is available, the estimate is the only statement that can be made, and it is made explicitly.

## Two Senses of the Word Relevant

**The literature uses one word for two sets, and the two decide different things.**

| sense | what it measures | what it decides |
|---|---|---|
| a relevant operator | whether the term grows as the label is lowered, $d_i\le4$ | whether the term may be cut at all |
| a relevant term | whether the contribution reaches the accuracy, $\lvert g_i\rvert(Q/\Lambda)^{d_i-4}\ge\epsilon$ | whether the term is kept for this observable |

**The first set is a property of the operator; the second is a property of the pair (operator, question).** A relevant operator is retained in every calculation at every accuracy, because its contribution grows as the scale falls. A relevant term need not be a relevant operator, and the gap between the two is where selections go wrong.

**The gap is measurable, and a small case shows its size.** Take $Q/\Lambda=\tfrac12$, one operator of degree four with $\lvert g\rvert=10^{-2}$ and one of degree six with $\lvert g\rvert=10^{-1}$. The degree-four contribution is $10^{-2}$; the degree-six contribution is $10^{-1}\times(\tfrac12)^{2}=2.5\times10^{-2}$. The irrelevant operator contributes more than twice what the marginal one does, so a rule written as *keep the operators of degree four and below* would cut the larger term and keep the smaller. The inequality keeps both, and an accuracy of $5\times10^{-2}$ would cut both.

**The arithmetic is the whole of the argument.** $(\tfrac12)^{2}=\tfrac14$, and $10^{-1}/4=2.5\times10^{-2}$, which exceeds $10^{-2}$.

## The Three Fates of a Term

**Every term of the infinite list ends in one of three states, and a calculation that records only two of them has lost its error bar.**

| fate | the condition | what the calculation carries |
|---|---|---|
| computed | contribution at or above the accuracy | the term, with its coefficient at the label, through all four stages |
| cut and sized | contribution below the accuracy | the estimated size of the largest cut term, quoted as the error |
| neither | contribution below the accuracy by more than the estimate's own error | nothing, and the omission is stated |

**The second row is the one that is usually missing.** The largest cut term is not computed; it is estimated, by the same inequality read with the next degree. Its estimate is the number the answer must be quoted with, and it is quoted in the same units as the answer so that the two can be compared. An accuracy of $1\%$ that is not accompanied by an estimate of the first omitted term is a wish.

**The third row exists because the estimate has its own accuracy.** A term whose estimated contribution is below the accuracy by more than the estimate's own error cannot be sized at all; the honest statement is that the calculation is insensitive to it. This is the weakest of the three and it is stated so that it is not mistaken for the second.

## What the Selection Does Not Do

**It does not fix a value.** A coefficient is measured, or computed from a parent by [matching](integrating-out-and-matching-from-one-effective-field-theory-to-another.html), or declared as a choice in the ledger of [What Invariance Cannot Decide](which-terms-survive-invariance-as-a-linear-condition-on-a-density.html). The selection says which coefficients are needed, never what they are.

**It does not choose the label.** The label is the two-sided squeeze of [the family of actions](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html): high enough that the cut terms are small for the observables of interest, low enough that the retained coefficients can be measured. The selection takes the label and answers a narrower question at it.

**It does not make the series converge.** The selection truncates a series that is asymptotic in general, and it inherits the optimum-order problem of [the boundaries of the method](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html). Adding terms past the optimal order makes the answer worse while making the list longer, and the rule of this article does not detect that; the detection is the limits article's.

**It does not apply when no ratio is small.** If $Q$ is comparable to every scale in the problem, the inequality keeps everything and the calculation has no expansion. That is not a failure of the rule; it is the regime the rule reports.

## The Check

**Three lines are run before any integral is evaluated, and each is cheap.**

1. The accuracy is a number, and it is the one the answer will be compared with.
2. Every retained operator has an estimated contribution at or above it, with the coefficient estimated at its generation label.
3. The largest cut operator is identified and its contribution estimated, and that estimate is attached to the answer.

**The closure of the retained list is implied by the second line** when the coefficients are of one order, by the argument above, and it is worth checking by sorting the list when they are not. A list that keeps a high-degree operator whose coefficient is large and drops a lower-degree one whose coefficient is small is legitimate; a list that does so without the two coefficients estimated is not.

## What the Algebra Supplies Here

**The algebra supplies the degrees and the pairing, and it supplies no grading and no size.** The degree $d_i$ of an operator is read from the dimensions of the carriers and the derivatives: the corpus's carriers have dimensions $1$, $2$ and $3$, so the monomials built from them have degrees the algebra fixes. The pairing is what makes the diagrams computable once the order is fixed. **What the algebra does not supply is the ordering parameter, the accuracy, the scale $Q$ or the estimate of a coefficient.** The powers $\nu_i$ are properties of the density and of the regime, not of the biquaternion structure; the accuracy and the scale are the application's; and the estimate of a coefficient is the only number in the chain that no derivation produces. A reader who expects the algebra to fix the ordering parameter is asking it to fix a physical regime, which is not a mathematical question.

## Summary

**Stage $0$ is a truncation.** For the situation's field content, group and derivative order, one writes down every admitted term up to a stated degree — kinetic, mass, fixing, ghost, interaction, source — and groups the list by degree in the field into the quadratic part and the polynomial part. The list is finite because the degree bound cuts it, and its coefficients are forced, required or declared.

**Only the sum is physical.** The split into $\mathcal L_{2}$ and $\mathcal L_{\ge3}$ is bookkeeping, and it moves under field redefinitions and changes of expansion point. Expanding the corpus's quartic about a constant background moves a quartic monomial into the quadratic part and gives the fluctuation two masses, in the ratio $3:1$; the theory did not change and the propagator did.

**The split is by field degree and the expansion is by coupling.** A quartic is one vertex at order $\lambda$. What is cut is cut at a stated degree and carries a stated error, and the two groups that matter are the quadratic part, which becomes the propagator, and the polynomial part, which becomes the vertices.

**No renormalisability filter is applied, and the degree bound is what stands in its place.** The list is every term the symmetries admit; the bound is where the writing stops, and it is set by the size of the first term omitted. A renormalisable theory is the special case in which the coefficients above the marginal degree vanish at the label and stay negligible at every scale the application reaches.

**A series is truncated only by an ordering parameter, and the grading is a choice that must be declared.** The order of a diagram is fixed by its vertex content, which is what makes the truncation combinatorial; the choice of grading is decided by whether the resulting parameter is small. With several parameters the truncation is a region rather than a threshold, and the error is estimated on the boundary.

**Truncations in different parameters do not commute, and the residue is content.** The order of operations is part of the method; commutativity is a special case to be proved and not a default; and a study is organised as a lattice of orderings, not as a list of paths.

**The ratio of scales is a third grading, and it is the one an effective field theory is organised by.** It orders the list rather than the diagrams, its small parameter is a regime rather than a theory, and it enters inside the coupling grading through the estimated size of a coefficient. Its exponents are fixed by dimension; its value is supplied by the application. **The rule that uses it is one inequality** — keep the operator whose estimated contribution reaches the required accuracy — and it reproduces the three regimes of the family as a consequence and implies the closure under lowering the degree.

**The estimate of a coefficient is order one at its generation label, corrected by a loop factor, by the couplings of its generator, and by the strong coupling where that applies.** It is the one place in the method where a size is assumed rather than derived, and its three failures are named.

**Two senses of relevant must be kept apart: the operator that grows as the scale falls, and the term that matters for this observable.** A term ends in one of three states — computed, cut and sized, or neither — and only the second of them supplies the error bar the answer is quoted with.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L$ | the full density, the theory |
| $\mathcal L_{0},\mathcal L_{1},\mathcal L_{2},\mathcal L_{\ge3}$ | the grading by field degree |
| $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ | the scalar density of the interacting scalar, real and non-negative |
| $\varpi_{\mathrm{cpl}}$ | the quartic coupling, real |
| $\varrho_{0}$, $\xi$ | a constant background and the fluctuation about it |
| $u$, $w$ | the radial and transverse parts of the fluctuation |
| $\kappa=\frac{2\pi\varkappa}{h}$ | the gauge coupling as the Action block writes it |
| $\varepsilon$ | the ordering parameter, or the vector of them |
| $\nu_i$ | the power of $\varepsilon$ carried by the coupling $g_i$ |
| $V_i$ | the number of vertices of type $i$ |
| $T^{(n)}$ | the truncation operator that keeps orders up to $n$ |
| $p$ | the total order of a diagram, $\sum_i\nu_iV_i$ |
| $Q$ | the scale of the observable, whose ratio to $\Lambda$ grades the list |
| $\epsilon$ | the accuracy required of the answer |
| $\mathcal O_i$, $d_i$ | an operator and its mass degree |
| $\Lambda_i$ | the label at which $\mathcal O_i$ is generated |

## Further Reading

- [The Closure of the Term List: Dimension, Locality and the Count That Ends the Search](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html), the bound that makes the list finite.
- [Which Terms Survive, and What Invariance Cannot Decide](which-terms-survive-invariance-as-a-linear-condition-on-a-density.html), the three sources of a coefficient.
- [Power Counting on a Frame](power-counting-on-a-frame.html), the corpus's frame-parameter grading.
- [The Leading Order: Tree Diagrams as the Stationary Phase, and the Ladder to the Observables](the-leading-order-tree-diagrams-as-the-stationary-phase-of-the-path-integral.html), the one case in which the loop grading and the coupling grading agree, and where the scale $Q$ of the question is defined.
- [The Lagrangian and the Interacting Scalar Field](the-lagrangian-and-the-interacting-scalar-field.html), the quartic this article expands, and the reason its coefficient is $\frac{\varpi_{\mathrm{cpl}}}{4}$.
- [The Lagrangian and Quantum Electrodynamics](the-lagrangian-and-quantum-electrodynamics.html), the collection that stops at the classical action and says so.
- [The Feynman Rules and the Diagram Expansion: From the Gaussian to the Amputated Amplitude](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html), the stage that inverts what this one isolated.
- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html), the classical counterpart's step S1, where the same density is read as a fluid's two terms.
