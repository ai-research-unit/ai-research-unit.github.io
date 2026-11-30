# __The Action as Input: The Quadratic Part, the Interaction Part, and the Truncation (simplified)__

----> <a href="../articles_physics/the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Stage $0$ of the Lagrangian method is a truncation and not a computation: one writes every term the filters admit up to a stated degree, groups the list by degree in the field as $\mathcal{L}=\mathcal{L}_{0}+\mathcal{L}_{1}+\mathcal{L}_{2}+\mathcal{L}_{\ge3}$ with only $\mathcal{L}_{2}$ (the quadratic part — kinetic, mass, fixing) and $\mathcal{L}_{\ge3}$ (every interaction monomial) doing operative work, and cuts the list by one inequality $\lvert g_{i}\rvert(Q/\Lambda)^{d_{i}-4}\ge\epsilon$ — because only the sum is physical: the split into quadratic and interaction parts is bookkeeping that moves under field redefinitions and changes of expansion point, while the density does not.

## The Load-Bearing Ideas

### 1. The input is a truncated list of monomials, not an order

A situation is specified before anything is computed, in three parts that each narrow the list: the field content (which carriers exist, hence which degrees appear), the group (which representations exist and which terms survive invariance), and the derivative order (how many derivatives a term may carry). The filters run in that order — a field must exist before a group can act on it; invariance is a condition on terms built from fields; the derivative and dimension bounds need a field content to count — and what they leave is a finite candidate space, the truncation being the choice of the degree at which the list stops.

The truncated list is a list of monomials, not a formula: every term is a monomial in the fields and their derivatives times a coefficient. That is what makes the later stages possible — a monomial has one degree, so it goes into one of the two groups, and one coefficient, so it becomes one vertex.

The constraints are what make the collection a scientific step: field content, symmetry (a set of linear conditions whose kernel is the admitted set) and the derivative/dimension bound (which turns the infinite list into a finite one). The count proves finiteness and not uniqueness. And every coefficient has one of exactly three sources, which are three different kinds of statement and not three degrees of confidence:

| source | what it means | the corpus's case |
|---|---|---|
| forced by the basis | the normalisation of a square fixes it | the $\tfrac12$ of a kinetic term, the $\tfrac14$ of a curvature square |
| required from outside invariance | a sign, fixed by positivity | the sign that makes the energy bounded below |
| declared | a choice among survivors, labelled as a choice | the quartics of the primordial potential, with the odd-power one set to zero |

The filter that is not applied is renormalisability. It is a theorem about one special list, not a condition a density must meet; applied as a rule it would delete every operator above the marginal degree and with them the finite corrections a measurement at finite accuracy can see. What replaces it is the degree bound, set by the size of the first term omitted. A renormalisable theory is then a special case of the family — the case in which coefficients above the marginal degree are zero at the label in use and stay negligible at every scale the application reaches — a strong and useful accident that nothing in the filters produces. Nothing in stages $1$–$4$ changes when the bound is raised: a list carrying degree-six operators is as finite as one stopping at four.

### 2. The grouping, and why only the sum is physical

$$
\mathcal{L}=\mathcal{L}_{0}+\mathcal{L}_{1}+\mathcal{L}_{2}+\mathcal{L}_{\ge3},
$$

with $\mathcal{L}_{0}$ a constant (a vacuum energy, carried elsewhere as an additive $\Lambda$ and called "not part of the action problem"), $\mathcal{L}_{1}$ a term linear in the field (a source, carried in the generating functional as $\frac{2\pi}{h}\int J\Xi$, and a tadpole that a chosen expansion point removes), $\mathcal{L}_{2}$ the Gaussian hence the propagator, and $\mathcal{L}_{\ge3}$ the vertices. The two groups that matter are $\mathcal{L}_{2}$ and $\mathcal{L}_{\ge3}$; the other two are bookkeeping. The grouping is a reorganisation and not a truncation — nothing is deleted, since a constant and a source are not physics at the level of diagrams, whereas a dropped term would be a missing propagator or vertex showing up as a wrong answer at the first order that needed it.

The grouping is not the expansion parameter. The split is by field degree; the expansion is by coupling. A quartic monomial is of degree four and of order one in its coupling, and the method uses the second number.

Three operations move the split, each a real computation rather than a pathology: a field redefinition ($\tilde\Xi\mapsto\tilde\Xi+\alpha\tilde\Xi^{3}$ makes a quartic term contribute to the quadratic part); a change of expansion point (expanding the quartic about a constant background turns a quartic term into a mass term — the operation performed whenever the corpus breaks a symmetry); and a change of the vacuum (a shift by the expectation value, the previous operation with the shift fixed by a condition). Because each leaves $\mathcal{L}$ unchanged, the sum of the diagrams is unchanged too, though the diagrams themselves differ: a mass insertion in one split is a four-point vertex in another, and the two computations agree order by order in their own couplings because they are the same Feynman–Dyson series of the same integral.

### 3. The worked case: the quartic about a background gives a $3:1$ mass ratio

With $\mathcal{L}_{\mathrm{int}}=-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$, expand about a constant background $\varrho_{0}e_{t}$ with fluctuation $\xi$, so that in the one-component chart $N=\varrho_{0}^{2}+2\varrho_{0}\mathrm{Sc}(\xi)+\mathrm{Sc}(\xi^{*}\xi)$ and

$$
N^{2}=\varrho_{0}^{4}+4\varrho_{0}^{3}\mathrm{Sc}(\xi)+4\varrho_{0}^{2}\bigl(\mathrm{Sc}(\xi)\bigr)^{2}+2\varrho_{0}^{2}\mathrm{Sc}(\xi^{*}\xi)+\cdots
$$

The two quadratic terms, with the fluctuation written as a radial part $u$ and a transverse part $w$, combine to

$$
-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}\supset-\frac{3\varpi_{\mathrm{cpl}}}{2}\varrho_{0}^{2}u^{2}-\frac{\varpi_{\mathrm{cpl}}}{2}\varrho_{0}^{2}w^{2},
$$

so the radial direction acquires three times the mass the transverse directions acquire. The ratio $3$ is exact — recomputed symbolically on the one-component chart, giving the coefficient ratio $3$ — and it is the same $3:1$ the symmetry-breaking articles use. What this shows about the split: the quartic monomial sat in $\mathcal{L}_{\ge3}$ before the expansion and contributes to $\mathcal{L}_{2}$ after it; nothing about the theory changed, the propagator changed because it is the inverse of whatever $\mathcal{L}_{2}$ the split selected. A reader who believed the split was a fact about the theory would conclude the background had created a mass; the mass was in the quartic and the split moved it.

### 4. Each rung is a truncation

| rung | $\mathcal{L}_{2}$ | $\mathcal{L}_{\ge3}$ | vertex types |
|---|---|---|---|
| central scalar, quartic | the free Klein–Gordon density, $-\mathrm{Sc}(\partial\tilde\Xi^{*}\partial\tilde\Xi)-4\pi^{2}\nu_{m}^{2}\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ | $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$ | one, the four-point |
| QED | free Dirac plus free Maxwell; no fixing, no ghost, because the QED article stops at the classical action | $\frac{2\pi q}{h}\mathrm{Sc}[\tilde\Xi^{*}\tilde A_{\Phi}\tilde\Xi]$ | one, the fermion–photon |
| Yang–Mills | the quadratic connection density plus fixing plus ghost term | the three- and four-gluon terms and the ghost–gluon term, all from the commutator in the curvature | four, with the ghost |

Each row is a truncation and not a derivation. The QED row shows why the truncation is a stage: the classical article collects three terms and stops, while stage $0$ must add the fixing term and the ghost term, because without them $\mathcal{L}_{2}$ is not invertible and stage $2$ has nothing to invert. The fixing and the ghost are not physics added to QED; they are the price of writing its quadratic part as an invertible operator.

### 5. The gradings, and the rule that prunes

A grading assigns each coupling a power of the ordering parameter and each diagram the sum of its vertices' powers:

$$
\text{order of a diagram}=\sum_{i}\nu_{i}V_{i},\qquad \nu_{i}\ \text{the power carried by}\ g_{i}.
$$

It is homogeneous in each coupling — the order depends only on vertex content, not topology, so truncation can be decided combinatorially before any integral — and it is a choice: equal weights or unequal are both legitimate, and which is useful depends on whether the resulting parameter is small in the regime of interest, an empirical question about the application.

The grading of the list (by degree in the field, for the split) and the grading of the series (by power of the coupling, for the truncation) are distinct: the first decides which diagrams exist, the second which are kept. Confusing them produces the classic error of calling a change of split a change of order. A third grading belongs to effective field theory — the power counting, $\text{order of }\mathcal{O}_{i}=d_{i}-4$ with contribution $\sim(Q/\Lambda)^{d_{i}-4}$ ($Q$ the scale of the observable, $\Lambda$ the label). It grades the *list* rather than the diagrams, and differs from the other two in three ways: it orders the list not the series (it decides which terms exist to be drawn); its small parameter is a regime rather than a theory ($Q/\Lambda$ is small in a regime, while a coupling is small or large independently of the kinematics); and the application supplies it ($\nu_{i}$ is bookkeeping, $d_{i}-4$ is fixed by dimension). The two gradings multiply and neither replaces the other — the scale ratio enters *inside* the coupling grading through the estimated size of the coefficient.

In practice the grading is a vector, $\varepsilon=\{\varepsilon_{1},\varepsilon_{2},\dots\}$ with $p=\sum_{a}p_{a}\varepsilon_{a}$, so a multi-parameter truncation is a region and not a threshold: "the leading order" is a corner of an order lattice, and saying it without saying which corner has said nothing. The parameters are independent as bookkeeping but not as physics, so a term can otherwise be counted twice, and the error is the first term outside the region — a boundary, whose size must be estimated *on that boundary*, not at the origin.

The central statement of the article: truncating in one parameter and then in another generally gives a different result from truncating in the other order, $T_{1}^{(n)}T_{2}^{(m)}\neq T_{2}^{(m)}T_{1}^{(n)}$. Each truncation discards terms, and a term inside the retained region for one ordering may lie outside it for the other, the simplest instance being a residue of order $\varepsilon_{1}^{n+1}\varepsilon_{2}^{0}$ that one ordering keeps and the other drops. Three consequences: the order of operations must be declared as the grading is; the residue is content, not error — a real contribution one ordering keeps, frequently the most interesting object in the calculation and invisible when the ordering is left implicit; and commutativity is a special case that must be proved, not a default. Composition obeys $T_{1}^{(n)}T_{2}^{(m)}=\sum_{p_{1}\le n,\,p_{2}\le m}\text{terms}+\text{remainder}$ with remainder $O(\varepsilon_{1}^{n+1})+O(\varepsilon_{2}^{m+1})+\text{cross terms}$, and composing three or more multiplies the orderings, which is why a systematic study is a lattice of corners rather than a list of paths.

The rule takes three numbers — $\Lambda$ (the label, a choice squeezed from both sides), $Q$ (the scale of the observable, from the kinematics) and $\epsilon$ (the accuracy the answer must reach, from the question):

$$
\text{keep }\mathcal{O}_{i}\iff\lvert g_{i}\rvert\Bigl(\frac{Q}{\Lambda}\Bigr)^{d_{i}-4}\ge\epsilon,
$$

with $g_{i}$ the coefficient at $\Lambda$ and $d_{i}$ the degree. The left side is the estimated contribution relative to the leading one. The rule reproduces the three regimes as a consequence — for $d_{i}<4$ the ratio is raised to a negative power so the contribution grows as $Q/\Lambda$ falls and the term cannot be cut; for $d_{i}=4$ the contribution is $\lvert g_{i}\rvert$, independent of the ratio; for $d_{i}>4$ it falls and the term is cut once the ratio is small enough — and it implies closure under lowering the degree: if two operators carry coefficients of one order, the lower-degree one has the larger contribution whenever $Q<\Lambda$, so the rule never retains a term while cutting a lower-degree term of the same class. The rule is a comparison of sizes, not a bound on error; it does not say what the sum of the cut terms is. A degree-zero operator is kept by the rule and then divides out, multiplying $Z[J]$ by a phase that cancels in every normalised correlator.

The estimate of a coefficient is $g_{i}(\Lambda_{i})\sim1$ at the label $\Lambda_{i}$ where the operator is generated, in the units that label supplies; corrections multiply it: a loop-generated operator costs $\frac{1}{16\pi^{2}}\approx6.3\times10^{-3}$ per loop; a coupling at each vertex of its generator costs one power per vertex; and a strongly coupled generator costs $4\pi$ per loop instead of $1/16\pi^{2}$, the two differing by $64\pi^{3}\approx2.0\times10^{3}$, so an estimate using the weak factor is wrong by three orders of magnitude. The estimate fails in three ways: when $Q/\Lambda$ is near one nothing is suppressed and the list is not an approximation of anything; when a coefficient is small for no visible reason the smallness is either symmetry-protected (the rule is right) or a fine-tuning (the selection is right and the model is the puzzle); and when the generating sector is strongly coupled the loop factor is $4\pi$. It is the one place in the method where a number is assumed rather than derived.

Two senses of "relevant" must be kept apart: a *relevant operator* ($d_{i}\le4$) grows as the label is lowered and may not be cut at all; a *relevant term* satisfies the inequality for this observable and is kept. The first is a property of the operator, the second of the pair (operator, question). The gap is measurable: with $Q/\Lambda=\tfrac12$, a degree-four operator with $\lvert g\rvert=10^{-2}$ contributes $10^{-2}$ while a degree-six operator with $\lvert g\rvert=10^{-1}$ contributes $10^{-1}\times(\tfrac12)^{2}=2.5\times10^{-2}$ — the irrelevant operator contributes more than twice what the marginal one does, so a rule reading "keep degree four and below" would cut the larger term and keep the smaller; the inequality keeps both, and an accuracy of $5\times10^{-2}$ would cut both.

Every term ends in one of three fates: computed (contribution at or above the accuracy, carried through all four stages with its coefficient at the label); cut and sized (below the accuracy, with the estimated size of the largest cut term quoted as the error, in the same units as the answer); or neither (below the accuracy by more than the estimate's own error, where the honest statement is that the calculation is insensitive to it). The second row is the one usually missing — an accuracy of $1\%$ not accompanied by an estimate of the first omitted term is a wish.

The check has three cheap lines before any integral: the accuracy is a number and is the one the answer will be compared with; every retained operator has an estimated contribution at or above it, with the coefficient estimated at its generation label; and the largest cut operator is identified, its contribution estimated, and that estimate attached to the answer.

## What the Article Does Not Claim

- It does not claim the split is unique or physical: it moves under field redefinitions, changes of expansion point and changes of vacuum; only the sum is physical.
- It does not fix a value: a coefficient is measured, computed from a parent by matching, or declared.
- It does not choose the label, make the series converge, or apply when no ratio is small.
- It does not supply an ordering parameter, an accuracy, or a scale from the algebra: the algebra fixes the degrees and the pairing only.
- It does not apply the renormalisability filter, and files non-renormalisability as a property of the construction rather than a failure.

## Five-Sentence Summary

1. Stage $0$ writes every term the filters admit up to a stated degree, with each coefficient accounted as forced, required, or declared.
2. The list is grouped by field degree into a quadratic part and an interaction part, and only the sum is physical, since the split moves under field redefinitions and changes of expansion point.
3. The quartic expanded about a background shows the movement exactly, giving the radial mode three times the transverse mass.
4. The series is truncated by a declared grading, and the list by the single inequality $\lvert g_{i}\rvert(Q/\Lambda)^{d_{i}-4}\ge\epsilon$, which reproduces the three regimes and implies closure under lowering the degree.
5. Two truncations in different parameters do not commute, so the order must be declared and the residue between orderings is content rather than error.

## One-Sentence Version

In biquaternion form the action enters the method as a truncated list of monomials — grouped by field degree for the split, cut by $\lvert g_{i}\rvert(Q/\Lambda)^{d_{i}-4}\ge\epsilon$ for the selection, and truncated only after a declared order of parameters — because only the unsplit sum is physical.

## What This Simplification Omits

- The introduction's framing of the article's position, the detailed discussion of the third grading and of several parameters at once in full, the composition law's consequences for the corpus's reading order, the three fates section's weaker third case, the summary, the summary of notation, and the further reading.

Kept: the three specification parts and the filter order; the monomial character of the list; the three coefficient sources; the renormalisability filter's replacement; the four-group grading with the $\mathcal{L}_{0}$/$\mathcal{L}_{1}$ dispositions; the three operations that move the split; the quartic expansion with the $3:1$ ratio and its symbolic check; the three-rung table with the QED fixing/ghost remark; the diagram grading and its two properties; the list-versus-series distinction; the three differences of the scale grading; the multi-parameter region, the non-commutation theorem with its residue, and the composition law; the inequality with the three regimes and closure; the coefficient estimate with $6.3\times10^{-3}$ and $64\pi^{3}\approx2.0\times10^{3}$; the two senses of relevant with the $2.5\times10^{-2}$ arithmetic; the three fates; and the three-line check.
