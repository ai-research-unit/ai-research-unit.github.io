# __Which Terms Survive, and What Invariance Cannot Decide: A Linear Condition and the Coefficients It Leaves Open__

----> <a href="../articles_physics_simplified/which-terms-survive-invariance-as-a-linear-condition-on-a-density_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Once a carrier is accepted and a pairing is chosen, the set of candidate terms is fixed by the carrier, and the *subset* that survives is fixed by invariance. **Admissibility is therefore a computation and not a preference**: for each candidate the group's infinitesimal action is applied to it, and the term is kept exactly when the result vanishes. There is no third step and no judgement call — and the second half of the claim is what the filter leaves behind. Invariance is a filter and not a selector: it fixes the *shape* of the admitted space and never the point inside it, so every coefficient, sign and normalisation in the corpus is either **forced by the basis**, **fixed by a requirement outside invariance**, or **declared**. **The third category is the large one, and a corpus that does not label it is claiming more than it has.**

**Why the corpus needs this stated once.** The strong sector says of the gluon mass that it is "not admitted, because it is not invariant". The primordial sector says of a quartic that it is "a declared choice of coefficients and not a symmetry the group supplies". **Those two sentences are the same filter, used in opposite directions** — one to exclude a term, one to exclude a claim about a term. Neither sector states the filter; each states its own use of it. This article states both halves: the condition and its cokernel. **A filter that says *these terms* and omits *in these ratios we have chosen* has hidden half its output.**

**What it inherits.** The pairing and the trace are settled in [the section's hub](the-invariant-density-which-pairing-the-action-can-integrate.html), and the hub's own "why the quadratic and nothing else" is this filter applied to the curvature alone, closing on dimension. **This article generalises the filter to any term and leaves the counting to [the closure article](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html).** What is here is the condition itself, its three verdicts, the four things it cannot reach, and the rule for reporting what remains.

**What it is not.** It is not a list of the corpus's choices — those are made at the point of use, in the sector articles. **It is the rule for how they must be made and reported**, and the corpus's own best sentence about it is the one this article generalises: "That is a declared choice of coefficients and not a symmetry the group supplies."

## The Candidate Space

**A candidate term is built from the field and its derivatives, contracted with the invariants of the carrier and the pairing.** Three ingredients and no others:

- **the field and its derivatives**, in the carrier's own tensor algebra;
- **the pairing**, which is what turns a product of fields into a number — the trace for a matrix-valued field, the scalar part or the Hermitian form for an element, per the hub;
- **the group's invariants**, which is where the contraction is chosen among the possible ones.

**The group enters twice, and both entries are its own.** **First in the candidate space**: $d_{abc}$ exists for $\mathrm{SU}(3)$ and $\mathrm{SU}(4)$ and vanishes for $\mathrm{SU}(2)$, so $\operatorname{tr}F^3$ is a candidate for one group and not another, with no change to the carrier. **Then in the condition**: the transformation law whose action is tested is the group's, so the verdict is the group's too. **A group therefore decides both which terms are put to the test and which of them pass** — which is the sense in which invariance is the group's filter and not a filter the group merely happens to satisfy.

**The candidates are graded by dimension and by derivative order, and both gradings are finite at each degree.** A term of dimension $d$ with $k$ derivatives and $p$ fields satisfies $d=k+p\,\delta$, where $\delta$ is the field's dimension. **The grading is what makes the candidate set a set and not a stream**: at each dimension there are finitely many ways to contract the available objects, and the list can be written down and closed. The closing is the next article's subject; the existence of a finite list is this one's premise.

**Two terms that differ by a total derivative are one term.** The action of a total divergence is a boundary term and does not vary; the corpus's actions are densities on a domain with the boundary term dropped. **So the candidate space is the space of densities modulo total derivatives**, and a term that is a total derivative is a candidate of dimension $d$ with no content. This is why the $\theta$ term survives as a term and does nothing classically, and it is the same fact that condition 2 of [Helmholtz](two-filters-that-never-meet-invariance-and-helmholtz.html) reports from the equation side.

## The Condition

**Let $T$ be a candidate and let $\tilde g(\alpha)$ be a one-parameter family in the group, with generator $\tau_\alpha$.** The infinitesimal action on $T$ is a derivation, and the condition is

$$
\delta_\alpha T=0\quad\text{for every }\alpha .
$$

**Nothing more.** The term is admitted when its variation under every generator vanishes, and rejected when one generator's variation is nonzero. **The test is linear in $T$**, which is why it can be run term by term and why a sum of admitted terms is admitted: the condition is a set of linear equations on the coefficients of the candidate space, and the admitted terms are its kernel.

**Read as a subspace statement.** The variations $\delta_\alpha$ span a subspace $V$ of the space of candidates' images; the admitted terms are those annihilated by all of $V$ — the kernel of the map $T\mapsto(\delta_\alpha T)_\alpha$. **Admissible terms form a linear subspace**, and the practical question *which terms may I write* becomes *what is the kernel of this finite matrix of linear conditions*. The matrix's rank is the obstruction, and it is computable.

**Why invariance is the right condition, in one line.** A local transformation is a redundancy and not a change — the hub's argument — so a density that moved under it would make the action depend on the description, and the stationarity condition would select a representative rather than a field. **The condition on the density is the exact shadow of that requirement.**

## Three Verdicts, and the Corpus's Standard Examples

**Every candidate falls in one of three classes, and the corpus has a canonical example of each.**

**Admitted.** The curvature's square, $-\tfrac12\operatorname{tr}\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}$, is invariant because the trace is cyclic — the hub's one-line computation. The Dirac pair, $\bar\Xi(i\gamma_{\imath} D_{\imath}-m)\Xi$, is invariant because $\bar\Xi$ carries the conjugate representation and the two factors' transformations cancel. **Both are admitted at unit or at a constant local multiplier**, the distinction being [Helmholtz's](two-filters-that-never-meet-invariance-and-helmholtz.html).

**Not admitted.** A mass term for a connection,

$$
m^2\sum_a\sum_{\imath} A_{a,\imath}A_{a,\imath},
$$

fails: the inhomogeneous part of $A\mapsto\tilde gA\tilde g^{-1}+\tilde g\partial\tilde g^{-1}$ makes the variation nonzero. **The corpus's sentence is exact and its consequence is a measurement**: "the gluon is therefore massless by what the action permits and not because its mass happens to be small." [The next article](one-obstruction-four-groups-the-gauge-mass-that-is-never-admitted.html) shows the argument is one argument and not four.

**Admitted only after a change of the field's status.** The same mass term becomes admissible when the symmetry is broken or when the field is shifted: the Stueckelberg shift $A_{\imath}\mapsto A_{\imath}-\tfrac1g\partial_{\imath}\vartheta$ restores a symmetry that the mass term alone destroys, and the Higgs insertion gives the mass through a scalar's expectation. **The verdict is not reversed; the candidate is changed**, and the change is what the corpus means by *symmetry breaking*.

**And one candidate that is admitted and does nothing.** The $\theta$-term $\theta\sum F\tilde F$ is invariant, since $\tilde F$ transforms as $F$ does and the contraction is a singlet; it is a total derivative, so it is admitted with no classical effect. **Admitted and inert is a fourth class**, and it is the one that makes the distinction between *allowed* and *doing something* necessary.

## What the Filter Does Not Reach

**Four things invariance cannot decide, and each must be handed to another article.**

- **The overall coefficient.** Invariance is linear, so it fixes the *ratio* structure of the admitted space and never the scale: if $T$ is admitted, so is $cT$ for any $c$. The scale is fixed by normalisation — the hub's $\tfrac12$ and $\tfrac14$ — or by a measurement.
- **The sign.** $T$ and $-T$ are both admitted; the sign is fixed by positivity, which is a Euclidean statement and not an invariance statement.
- **The choice among admitted terms of different content.** When several invariants survive at one dimension, invariance admits all of them and selects none. **That is exactly the SU(4) potential**: four quartics written, the fifth set to zero, of which the sector's own article says it is "a declared choice of coefficients and not a symmetry the group supplies". §*The Three Sources of a Coefficient* and §*The Rule* are where that is handled.
- **Whether an action exists at all.** The filter runs on candidates that are already densities. Whether the resulting *equation* comes from a density is [Helmholtz's question](two-filters-that-never-meet-invariance-and-helmholtz.html), and it is asked of the equation and not of the term.

**The boundary stated once.** **Invariance is a filter on a space of candidates and not a generator of that space.** It can say no; it cannot say *and there is nothing else*. The space is the carrier's and the pairing's, and the filter is the group's — three different sources for the three different parts of the sentence *this term may appear*.

## The Three Sources of a Coefficient

**Every number in a density comes from one of three places, and the three are not interchangeable.**

| source | example | how it is known |
|---|---|---|
| **the basis** | $\tfrac12$ in the element form, $\tfrac14$ in the component form | forced by $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ |
| **a requirement outside invariance** | the overall sign | fixed by positivity, a Euclidean statement |
| **a declaration** | the fifth quartic set to zero; the relative size of the symmetric quartic | chosen, and to be labelled as chosen |

**The first is arithmetic and can be checked.** The hub does it: a basis whose arrays carry two different trace norms forces a rescaling per array, and the $\tfrac12$ and $\tfrac14$ follow from the normalisation and from nothing else. **A coefficient from this source is not a choice**, and any article that reports it as one is under-claiming.

**The second is a requirement and can be argued.** The sign of the curvature's square is not free once the density is to have one sign; the hub shows the printed sign and the Hermiticity type are one statement. **A coefficient from this source is a consequence of a stated requirement**, and it must be reported with the requirement attached.

**The third is a declaration and cannot be derived.** It is the residue, and it is where the corpus's honest labelling matters.

## The Residue, Made Explicit: The Primordial Potential

**The corpus's own case, and the sentence that sets the standard.** The $\mathrm{SU}(4)$ scalar is the whole matrix, and the trace is the only contraction available; keeping it "adds one quadratic, two cubics and three quartics". The potential of the sector "**writes four of the five quartics and sets the last to zero**": $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$ is the one that needs an odd power of the matrix, and the sector uses $\Xi$ only through $\Xi^2$ and $\operatorname{tr}\Xi$. **Then the sentence**: "That is a declared choice of coefficients and not a symmetry the group supplies; two of the four written carry the trace, and that is the honest price of a field that is not constrained."

**Three things that sentence does, and the third is the one to imitate.**

- **It names the omitted term.** Not *some quartics are omitted*, but which one.
- **It gives the reason for the omission.** The odd power is not built from the objects the rest of the potential uses.
- **It classifies the omission as a declaration and denies it the status of a symmetry.** The group admits the term; the corpus declines it.

**Why the classification is not pedantry.** If the omission were reported as invariance, a reader would infer that a different potential is impossible. **It is possible, and the corpus has simply not written it** — which is a statement about the corpus's choice and not about the group's content, and the difference is the difference between a physics claim and an editorial one.

**And the count that makes the omission visible.** The sector states the arithmetic: one quadratic, two cubics, three quartics, five quartics after the trace is kept, four written. **A declaration is only visible against a count**, which is why this article follows [the closure article](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html) in the section and not the reverse.

## The Sign, and Why It Belongs to a Requirement

**$T$ and $-T$ are both invariant.** The filter cannot choose between them, so the sign has a source outside it. **In this corpus that source is positivity**: the Hamiltonian bounded below, or $e^{-S_E}$ convergent on the Euclidean section. **The sign is therefore fixed by a statement about energy and not by a statement about symmetry.**

**The consequence for how displays are read.** The hub's warning applies: **the printed sign and the Hermiticity type are one statement**, so a density copied without its convention line is not a weaker claim but an ambiguous one. **A sign that has lost its convention is worse than a sign that has lost its derivation**, because the derivation can be redone and the convention cannot be recovered from the display.

**A second consequence, and it is where sign errors become count errors.** The relative sign of the kinetic and potential terms is what makes the potential's minimum a vacuum rather than a maximum, and it is the same positivity requirement. **So one requirement fixes two signs at two places**, and an article that fixes one without the other will disagree with the sector it is read beside.

## The Normalisation, and the Two Ways It Can Be Wrong

**A normalisation forced by the basis is not a choice; a normalisation copied across bases is an error.** The hub's statement is exact: $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ gives $\tfrac12$ in the element form and $\tfrac14$ in the component form, and **a basis whose arrays carry two trace norms forces a rescaling per array** — the fourteen at norm two, the corner at twelve, with a factor of six between the families.

**The failure mode is arithmetic and not conceptual.** A coefficient carried from the element form into the component form without the basis change is off by the trace norm, and the error is invisible in a display that does not print the convention. **This is why the section's hub ends with a notation table rather than a summary** — the table is where the conventions are fixed, and a display is read against it or not at all.

**The second failure mode is a count presented as a normalisation.** "A display that lists the three frame directions and the sum as four items has sixteen arrays and fifteen generators, and no normalisation can repair a count." **A normalisation moves numbers; it does not move the number of objects**, and confusing the two is the error the primordial article names in that sentence.

## The Rule

**Four clauses, and they are the article's deliverable.**

1. **A forced coefficient is reported as forced, with the basis statement that forces it.**
2. **A coefficient fixed by a requirement is reported with the requirement** — positivity, boundedness, convergence — and not with the word *natural*.
3. **A declared coefficient is reported as declared, together with the count that shows it is a choice** — *four of five*, *one of two*, *this one and not that one*.
4. **No coefficient is reported with no source at all.** A number in a display without one of the three sources is an unclassified claim, and the classification is part of the claim.

**Why the rule is not stylistic.** The corpus's claims are meant to be separable into what follows from the algebra, what follows from a requirement, and what is chosen. **A coefficient with no source breaks the separation**, and a reader cannot then tell whether a disagreement with observation is a failure of the framework or of a convention. **The labelling is what makes the corpus falsifiable in the part where it is a physics claim.**

## What This Article Does Not Say

**It does not say declarations are bad.** A corpus must declare: the alternative is to write every admitted term with an undetermined coefficient, which is a Lagrangian with free parameters and no predictions. **Declaring is how a finite potential is stated**, and the primordial sector's four-of-five is a legitimate physics choice.

**It does not say invariance is weak.** It says invariance is a filter, whose output is a space and not a point. **A filter that leaves a five-dimensional space of quartics has done its job**: it has excluded every non-invariant quartic, which is the whole of what it promises.

**And it does not reopen the earlier articles.** The carrier, the acceptance and the admissibility are decided; **this article is about the residue they leave**, and the residue is where a corpus's honesty is visible.

## What the Algebra Supplies Here

| The article needs | Where it comes from |
|---|---|
| a finite candidate space | the carrier's dimension and the pairing's density type — the roster and the hub, not the group |
| the group's action on a term | the group's representation on the carrier; the algebra supplies the carrier and the trace, the group supplies the transformation |
| cyclicity, so that $\operatorname{tr}\sum F_{\imath\jmath}F_{\imath\jmath}$ is invariant | the associativity of $\mathbb{B}$: $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ is the matrix trace of the regular representation |
| the forced $\tfrac12$ and $\tfrac14$ | $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ on the fourteen and $12$ on the corner — the array's own norm, computed once |
| the reality type of each admitted term | the Hermiticity of the sector the term is built on: anti-Hermitian on $\mathbb{B}_{\Phi}$, Hermitian on $\mathbb{B}_{\Psi}$ |
| **nothing about scale, sign or selection** | **not supplied.** Invariance is linear; the scale, the sign and the choice among surviving invariants come from normalisation, positivity and declaration |

**The last row is the article's point.** The algebra supplies the basis that *forces* two coefficients and the sectors that *type* every term; it supplies no reason to prefer one admitted invariant to another, and the corpus's sentence about the primordial quartics — *a declared choice and not a symmetry the group supplies* — is the honest form of that gap.

## Summary

With a carrier accepted and a pairing chosen, the candidate terms are graded finitely by dimension and derivative order, and pairs differing by a total derivative are one term. **A candidate is admitted exactly when its variation under every generator vanishes** — a set of linear conditions, so the admitted terms form a subspace, its rank is the obstruction, and admissibility is a computation.

The corpus's standard examples fill the classes. **Admitted**: the curvature's square, by cyclicity; the Dirac pair, by the conjugate representation. **Not admitted**: a connection's mass term, by the inhomogeneous part of the transformation — which is why the gluon's masslessness is a consequence of the action and not a measurement. **Admitted only after a change of status**: the same mass term under the Stueckelberg shift or the Higgs insertion — the candidate changes and the verdict is not reversed. **Admitted and inert**: $\theta\sum F\tilde F$, invariant and a total derivative.

Invariance fixes the ratio structure of the admitted space and not its scale, not its sign, and not the choice among several surviving invariants. **It is a filter and not a generator**: it can exclude, and it cannot assert that nothing else exists, because the candidate space is the carrier's and the pairing's and not the group's.

**Every coefficient in a density comes from one of three sources: the basis** (the $\tfrac12$ and $\tfrac14$, forced by $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$), **a requirement outside invariance** (the sign, fixed by positivity), **or a declaration** (the fifth quartic set to zero, the relative weights among admitted terms). **The three are not interchangeable, and invariance supplies none of them.** The corpus's own case is the primordial potential: five quartics after the trace is kept, four written, the odd-power one set to zero, and the sector's sentence — "that is a declared choice of coefficients and not a symmetry the group supplies" — is the standard this article generalises. **A declaration is only visible against a count**, which is why the closure article precedes this one.

The sign is fixed by positivity and not by symmetry, and since the printed sign and the Hermiticity type are one statement, **a sign without its convention is ambiguous rather than merely underived**. The normalisation is forced by the basis and fails by being carried across bases, and it must not be confused with a count: a normalisation moves numbers, not objects.

**The rule: a forced coefficient is reported as forced, a required one with its requirement, a declared one with the count that shows the choice, and none with no source at all.** The labelling is what makes the corpus's claims separable into what follows, what is required and what is chosen — and that separation is what makes the physics part falsifiable.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $T$ | A candidate term in the density |
| $\tilde g(\alpha)$, $\tau_\alpha$ | A one-parameter group element and its generator |
| $\delta_\alpha T$ | The infinitesimal variation of the candidate under $\tau_\alpha$ |
| $d$, $k$, $p$ | Dimension, derivative count and field count of a candidate |
| $\delta$ | The field's dimension |
| $V$ | The span of the variations; the admitted terms are its kernel |
| $\theta\sum F\tilde F$ | The admitted, inert topological term |
| $t_a$ | Normalised generators, $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ |
| $\tfrac12$, $\tfrac14$ | The element-form and component-form coefficients, forced by the basis |
| $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$ | The fifth quartic, set to zero; a declared omission |
| $\theta_4$ | A declared free parameter, dimension four and inert |
| $n_a$ | The array's own trace norm; two on the fourteen, twelve on the corner |

## Further Reading

- [The Invariant Density: Which Pairing the Action Can Integrate](the-invariant-density-which-pairing-the-action-can-integrate.html), the pairing, the forced coefficients, and this filter applied to the curvature alone.
- [One Obstruction, Four Groups: The Gauge Mass That Is Never Admitted](one-obstruction-four-groups-the-gauge-mass-that-is-never-admitted.html), the exclusion, stated once for four sectors.
- [The Closure of the Term List: Dimension, Locality and the Count That Ends the Search](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html), the finite candidate list, and the count against which a declaration is visible.
- [Two Filters That Never Meet: Invariance and Helmholtz's Conditions](two-filters-that-never-meet-invariance-and-helmholtz.html), what the filter cannot decide about the equation it produces.
- [The Lagrangian and the Primordial Model](the-lagrangian-and-the-primordial-model.html), the four-of-five quartics and the sentence this article generalises.
- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html), the sector sentence this article generalises.
- [Norm and Pairing Conventions](norm-and-pairing-conventions.html), the trace norms that force the rescaling.
