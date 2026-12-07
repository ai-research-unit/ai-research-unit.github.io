# The Approximations of the Primordial Degenerate-Scalar Case

Internal working note. No menu links it and no sitemap lists it. Sixth of the set: the parent's *The Approximations
of the Primordial Phase*, then the force-free, traceless-Yukawa, massless-traceless and massless-scalar notes, and
this one.

The case is $\mu_{s}=0$ with $\mu_{\Xi}\neq0$. Row $5$ is deleted and row $4$ is kept: ten rows, seven types, nine
constants, blocks $1+1+4+3$, the ledger $15=10+5\to14=9+5$. The spectrum is sixteen at $\mu_{\Xi}$, and the
quadratic form is $\mathrm{O}(16)$-symmetric.

**This is the only case of the set in which the deleted row comes back.** Deleting $\mu_{\Xi}$ leaves no way to
recover it, but $\mu_{s}$ is regenerated at one loop as a coefficient,
$\mu_{s}^{\lambda}\propto\lambda_{1}+10\lambda_{3}+12\lambda_{4}$, and the ratio
$\mu_{s}/\mu_{\Xi}$ has an inhomogeneous flow — so $\mu_{s}=0$ is not a fixed line. That single fact reorganises
the nine limits, and it is the reason this note is not a variant of the massless-traceless one.

## 1. What this case is and what follows from it

**The deletion.** $\mu_{s}$ owns row $5$, $(\operatorname{tr}\Xi)^{2}$. Deleting it does three things: it removes the
trace's tree mass $\mu_{\Xi}+4\mu_{s}$ down to $\mu_{\Xi}$, which merges the two thresholds of the parent into one;
it removes the tree split $4\mu_{s}$ entirely; and it leaves the surviving quadratic $\mu_{\Xi}\operatorname{tr}\Xi^{2}$
invariant under all sixteen rotations, so the tree is accidentally $\mathrm{O}(16)$-symmetric.

**The accidental symmetry is the case's question.** The parent's symmetry is $\mathrm{U}(4)$, acting as
$\mathbf{15}\oplus\mathbf{1}$; $\mathrm{O}(16)$ is larger and is not gauged. The case asks whether the loop respects
it. The answer is no, and the reason is structural: $\mathrm{O}(16)$ acts irreducibly on the sixteen, but every
$\mathrm{U}(4)$-invariant one-loop correction is block-diagonal with two values, so the mass matrix is
$\mu_{\Xi}\mathbb{1}_{16}$ plus a correction that splits the blocks. The gauge piece separates them by $4g_{4}^{2}$
times the parent's coefficient, because the $\mathbf{15}$ carries $C_{2}(\mathbf{15})=4$ and the singlet carries
$C_{2}(\mathbf{1})=0$. **This cannot be tuned away without tuning $g_{4}$.**

**The tuning surface.** The scalar piece can be tuned away by one condition,
$\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$. So the honest answer is: not in the full model, and in the
quartic-only slice only on a surface.

**The regeneration.** Dividing the loop's split by four gives the trace mass the loop writes,
$\mu_{s}^{\lambda}=\frac{\mu_{\Xi}}{16\pi^{2}}(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1)(\lambda_{1}+10\lambda_{3}+12\lambda_{4})$,
of order $6\times10^{-4}\mu_{\Xi}$ at $\lambda_{i}\sim0.1$. The deleted row comes back as a coefficient, not as a
row. **A small nonzero split is exactly what "not radiatively natural" means**, and the two statements — the split
is small, the split is not zero — are compatible.

**The value-not-limit rule.** $\mu_{s}=0$ is exact, so no statement about the case carries an error bar in
$\mu_{s}$; a limit reading would attach one. Everything below respects it. The distinction matters more here than in
the sibling cases, because here the value is *not* preserved by the loop: a limit reading would also have to say what
happens to the error bar as $\mu_{s}\to0$, and there is no such error bar to transport.

## 2. The nine at the value

| # | corner | the small parameter | at $\mu_{s}=0$ | what becomes of the parameter |
|---|---|---|---|---|
| 1 | classical, $\varepsilon_{\mathrm{cls}}\to0$ | $\varepsilon_{\mathrm{cls}}$ | formula untouched, question made vacuous | $\mathrm{O}(16)$ is exact at tree, so the case's question is answered "yes" for the wrong reason — **§3** |
| 2 | short-wavelength, $\varepsilon_{\mathrm{ad}}\to0$ | $\varepsilon_{\mathrm{ad}}=\bar\lambda_{C}/\lambda$ | one number instead of two | sixteen components share one mass, so the corner prints one value sixteen times — **§4** |
| 2 | low-energy, $p/\Lambda\to0$ | $p/\Lambda$ | one relevant row survives | the surviving dimension-two operator is the $\mathrm{O}(16)$-invariant one — **§4** |
| 3 | mean-field, $1/N\to0$ | $1/N$ | untouched | $N=4$ is the group's, and the group has not moved |
| 4 | strong-coupling, $1/g_{4}\to0$ | $1/g_{4}$ | grows, and cannot be tuned | the split's gauge piece is $\propto g_{4}^{2}$, so the quartic tuning stops mattering — **§5** |
| 6 | decoupling, $E/\mu_{\Xi}\to0$ | $E/\mu_{\Xi}$ | two thresholds at one energy | the two-step order was fixed by $\operatorname{sign}\mu_{s}$, and there is no sign — **§6** |
| 6 | trace-mode, $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})\to0$ | the mass ratio | **identically one** | the corner is at the opposite end from its endpoint: no separation — **§6** |
| 7 | high-temperature, $\mu_{\Xi}/T\to0$ | $\mu_{\Xi}/T$ | untouched, and already computed | the single-step $g_{*}$ is the thermodynamics article's, and it is this corner's verdict — **§7** |
| 8 | homogeneous, $\partial^{2}/m^{2}\to0$ | $\partial^{2}/m^{2}$ | one number at tree, two at loop | the parameter is split by the object the case computes — **§6** |
| — | the phase's count | — | forty-six of sixty-two, unchanged | the count answers to $\mu_{\Xi}$ alone — **§8** |

**What the table shows.** Three of the nine are untouched in their parameter (4, and in form 1 and 8); two change
because a *value* becomes one of two things rather than because anything is deleted (2, 9); two stop being numbers
altogether (6, 7); one grows without bound (5); one changes which row survives (3). Compare the massless-traceless
note, where six of the nine changed *kind*: here only two do, and that is the signature of a case whose deletion is a
magnitude rather than a mass.

## 3. The classical corner: two articles, and one claim taken back

**A claim this note withdrew.** An earlier draft of this note proposed three articles here, the first being that
$\mathrm{O}(16)$ is exact at tree "because the order is zero and not because it is protected". On re-reading
*Origin of the Model: The Degenerate-Scalar Value* that claim had to be withdrawn: the origin article already prints
both halves of it — "the accidental symmetry is exact for the mass matrix and approximate for the potential", and
"the degeneracy is a statement about one point and not a symmetry of the model". The corner has no independent
verdict to add, and by the rule of §7 it earns no article. **What survives is the two things the origin's sentence
does not mention**, and they are what the corner's one article is about.

**(a) The corner cannot see what decides its own question.** The case asks whether the loop respects $\mathrm{O}(16)$.
The split is generated by $\mathrm{U}(4)$ with a logarithm, and the gauge piece's coefficient $4g_{4}^{2}$ is what
makes it unstoppable. **Neither the logarithm nor $4g_{4}^{2}$ exists at tree.** So the corner does not merely fail
to compute the split; it deletes both things that decide it, and what remains — the quartics' tuning surface
$\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$ — is the *less* decisive of the two routes, because the gauge piece
cannot be tuned away without tuning $g_{4}$. **A classical reading therefore overestimates how recoverable the
symmetry is, by exactly the gauge sector's contribution.** The guard: the corner's answer ("the symmetry holds") and
the case's answer ("it does not") differ, and they differ by the two terms the corner cannot write.

**(b) One number, two objects.** In the parent and in the other categories $\alpha_{4}/\pi=1.85\%$ at $M_{X}$ is the
remainder on a classical result. Here the case holds *both* kinds of object at once, and they are different
objects: the spectrum has a legitimate classical value — sixteen at $\mu_{\Xi}$ — and there $\alpha_{4}/\pi$ is an
honest remainder; the split has no classical value whatever, and there $\alpha_{4}/\pi$ is the entirety of the
effect. So the same number is a correction to one object and the constitution of another, in the same category, at
the same order. **This is why the case needs one article here where the massless-scalar case needed its "one point
eight five per cent of nothing"**: there nothing had a classical value, and here half of it does.

**Why this corner is two articles and not three, while the massless-scalar corner was three.** There the origin
article prints the *fact* that the dilatation is exact classically and anomalous at one loop, but not the corner's
*conclusion* — that $\varepsilon_{\mathrm{cls}}\to0$ therefore deletes the case's only mechanism. The inference is the article, and it is
not printed anywhere. Here the origin article prints the fact *and* the nuance that goes with it ("not a symmetry of
the model"), so the inference is printed too. **The rule is the same in both notes; the corpus's coverage is what
differs.**

## 4. Two corners that change by collapsing, not by vanishing

**Corner 2, short-wavelength.** $\varepsilon_{\mathrm{ad}}=\bar\lambda_{C}/\lambda$ with
$\bar\lambda_{C}=\frac{1}{4\pi}\pi mc$. In the parent the sixteen split into two Compton wavelengths, fifteen at
$\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_{s}$, so the corner prints two numbers and its identity
$\varepsilon_{\mathrm{ad}}=1/(\gamma\beta)$ holds twice. At $\mu_{s}=0$ all sixteen share one mass, so the corner prints **one
number sixteen times**. Nothing is absent: every component has a length, and the identity holds everywhere. The
deletion is visible as a *collapse of a dispersion*, and that is the only way it is visible at all in this corner.
**The guard: do not write that the corner is unaffected.** It is affected in the one way a corner can be affected
without losing its subject — its output goes from a two-valued function to a constant.

**Corner 3, low-energy.** Rows $4$ and $5$ are the only rows of operator dimension two. The parent has two
relevant parameters; the deletion leaves one. **But the count is not the claim**, because the massless-traceless
case deletes the other dimension-two row and arrives at the same count, nine marginal and one relevant: the count
cannot tell the two cases apart. What distinguishes them is *which* operator survives. Here it is
$\mu_{\Xi}\operatorname{tr}\Xi^{2}$, which is the $\mathrm{O}(16)$-invariant one; there it was
$(\operatorname{tr}\Xi)^{2}$, which is only $\mathrm{U}(4)$. So the claim is: **the accidental symmetry of this case
is a property of the cut and not of the algebra** — the ceiling admits exactly one relevant operator, and in this
case that operator happens to be the symmetric one. A reader who thought $\mathrm{O}(16)$ came from the group has
the wrong source; it comes from which row the ceiling left standing.

## 5. The strong-coupling corner: largest where the formula fails

**What the corpus already prints, and what it does not.** *The One-Loop Coefficient of the Degenerate-Scalar Case*
already states that the ratio's gauge part "is nonzero for $g_{4}\neq0$" and that "its vanishing is a tuning rather
than a symmetry". So the article here cannot be "the gauge piece resists tuning" — that sentence exists. **What the
corner adds is the clash between the answer's size and the answer's validity, and nothing else.**

**The size.** The split's gauge contribution is $4g_{4}^{2}$ times the parent's coefficient, so at $1/g_{4}\to0$ it
dominates the bracket against the quartic sum $8(\lambda_{1}+10\lambda_{3}+12\lambda_{4})$. The corner is where the
tuning surface that a reader can reach without measuring a coupling stops being the relevant route.

**The validity.** $4g_{4}^{2}$ is a one-loop coefficient, legitimate at $g_{4}^{2}\ll1$. At $1/g_{4}\to0$ the
expansion that produced it has failed, so the formula that says the gauge piece dominates is the formula that is
least usable there. **The corner holds two true statements that pull apart**: the symmetry's gauge source is largest
exactly where the computation of it is least trustworthy.

**Why that is one article and not two.** Either statement alone misleads — "the gauge piece dominates" invites the
conclusion that $\mathrm{O}(16)$ is hopelessly broken, "the expansion fails" invites the conclusion that no statement
exists. The article's content is that they are the same corner, and its shelf is *The One-Loop Coefficient* because
that is where the coefficient's own range of validity is stated.

**What the corner does not do.** It does not compute a split at strong coupling, and it does not claim
$\mathrm{O}(16)$ is restored anywhere. It locates the corner where the case's tunable route is absent, which is a
statement about the condition and not about the value.

## 6. Three corners whose parameter stops being an ordinary number

**Corner 6, decoupling, and the sign that the loop supplies.** In the parent the sixteen sit at $\mu_{\Xi}$ fifteen
times and at $\mu_{\Xi}+4\mu_{s}$ once, so decoupling happens in two steps and **the order of the steps is fixed by
the sign of $\mu_{s}$** — a number the corpus never supplies. At $\mu_{s}=0$ both thresholds are $\mu_{\Xi}$: one
step, no order to fix. The corner's parameter is defined everywhere and its structure has collapsed.

**What the loop does to it is the article.** The regenerated $\mu_{s}^{\lambda}$ is proportional to
$\lambda_{1}+10\lambda_{3}+12\lambda_{4}$, so the loop supplies a *sign* — determined by the quartics' combination —
and with it re-separates the merged threshold by $4\mu_{s}^{\lambda}$. **So the question "which of the trace and the
fifteen decouples first?", which the parent could not answer because nobody measured $\mu_{s}$'s sign, is answered
in this case by the quartics.** That is a statement about the model that no other category can make, and it is the
corner's own result rather than the effective theory's, which states only that the split regenerates.

**Corner 7, trace-mode.** The parameter $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})$ is the fifteen's mass over the trace's. At
$\mu_{s}=0$ it is exactly **one**: maximal separation failure, the opposite end of the ray the parent's corner
approaches. The Born–Oppenheimer split the corner names has nothing to separate, and the corner is not
"approximately valid" — it is exactly as far from valid as a ratio of masses can be.

**And the loop moves it by a part in a thousand.** With $\mu_{s}^{\lambda}/\mu_{\Xi}\sim6\times10^{-4}$ the ratio
becomes $1-4\mu_{s}^{\lambda}/\mu_{\Xi}\approx1-2.4\times10^{-3}$. So the corner's parameter is $1$ at tree, and at
one loop it has moved in the third decimal, in the direction of the corner but not within its reach. **This is the
one case where the corner's distance from its endpoint is a computed number**, and the number says the corner will
never be approached in this category. **The guard: do not write $\mu_{s}/\mu_{\Xi}$, the solutions article's
deformation parameter, which is also zero here; the corner's parameter is its reciprocal-like combination and it is
one, not zero. The two are distinct and confusing them inverts the article.**

**Corner 9, homogeneous.** $\partial^{2}/m^{2}$ needs a mass. At tree all sixteen have $\mu_{\Xi}$, so the parameter
is one number and the corner is healthy — the first category of the set where it is. At one loop the masses split:
fifteen at one value and one at another, differing by the split the case computes. So $\partial^{2}/m^{2}$ is one
number at the level where the case knows nothing and two numbers at the level where it knows everything, and the two
differ by exactly the case's answer. **The corner's parameter is split by the object the corner is used to
organise.** The guard: the difference is small ($\sim10^{-3}$ relative), so this is not a failure of the corner — it
is a statement about which of the two numbers a reader means when quoting it.

## 7. The corner whose verdict the corpus already prints

**Corner 8, high-temperature, gets no article.** $\mu_{\Xi}/T\to0$ is a real condition here, the sixteen have a real
mass, and $\lambda_{D}\sim1/(g_{4}T)$ exists — so the corner is healthy, unlike in the two massless cases where its
parameter was identically zero. But its verdict is already written, and better than a corner article would write it:
*The Thermodynamics of the Degenerate-Scalar Case* states that "the case's $g_{*}(T)$ is a single-step function where
the parent's is a two-step one", that the step is sixteen units at $T\sim\mu_{\Xi}$, that $g_{*}=30+14+16=60$ above
and $44$ below, and that "the parent's $g_{*}$ has a shoulder that the case's does not". That is the corner's answer
— one bath, one step, no shoulder — printed about the case rather than about a limit, and a corner article would be
a citation wearing a title.

**The rule.** A corner earns an article only if the case does not already print its verdict somewhere. This is the
second application of the rule in the set — the massless-scalar note applied it to its decoupling corner — and it is
worth stating as a rule rather than as two coincidences, because an occurrence-based audit cannot see it: by
occurrence, corner 8 is *untouched*, and untouched has been read as "nothing to say" throughout. It is not
"nothing"; it is "already said".

## 8. The count, taken per approximation

| # | approximation | claims worth an article | # |
|---|---|---|---|
| 1 | classical, $\varepsilon_{\mathrm{cls}}\to0$ | (a) the two things that decide the split — the logarithm and $4g_{4}^{2}$ — do not exist at tree, so the corner cannot see what decides its own question; (b) one number, two objects: $\alpha_{4}/\pi$ is a genuine remainder on the spectrum and the entirety of the split. The tree's $\mathrm{O}(16)$ exactness is **withdrawn** as an article: the origin article already prints it | **2** |
| 2 | short-wavelength, $\varepsilon_{\mathrm{ad}}\to0$ | the corner's output collapses from a two-valued function to a constant, with nothing absent: the deletion is visible as a degeneracy of the corner's own number | **1** |
| 2 | low-energy, $p/\Lambda\to0$ | the surviving relevant operator is the $\mathrm{O}(16)$-invariant one, so the accidental symmetry is a property of the cut and not of the algebra — the count is shared with the massless-traceless case and cannot be the claim | **1** |
| 3 | mean-field, $1/N\to0$ | nothing | **0** |
| 4 | strong-coupling, $1/g_{4}\to0$ | the gauge piece is $\propto g_{4}^{2}$, so the corner's size and its validity pull apart: the gauge source is largest exactly where the formula for it is least usable. "The gauge part resists tuning" is already the one-loop article's and is not the claim | **1** |
| 6 | decoupling, $E/\mu_{\Xi}\to0$ | the two thresholds merge, the two-step order is lost, and the loop supplies the sign from $\lambda_{1}+10\lambda_{3}+12\lambda_{4}$ | **1** |
| 6 | trace-mode, $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})\to0$ | the parameter is identically one: maximal separation failure, and the loop's own value $1-2.4\times10^{-3}$ says it is never approached | **1** |
| 7 | high-temperature, $\mu_{\Xi}/T\to0$ | **nothing new.** The thermodynamics article already prints the single step, the shoulder's absence, and $g_{*}=60\to44$ | **0** |
| 8 | homogeneous, $\partial^{2}/m^{2}\to0$ | one number at tree and two at loop, differing by exactly the split: the corner's parameter is split by the object the case computes | **1** |
| — | the phase's count | forty-six of sixty-two **unchanged**, because the count answers to $\mu_{\Xi}$ alone: four categories, one table, one row | **1** |

**Nine.** Two on the classical corner, none on the mean-field corner, none on the high-temperature corner because
the corpus already holds that verdict, one on each of the remaining six, and one for the count.

**Why the count is still an article although the number does not move.** Precisely because it does not move. The set
now has four data points: the parent, $46$; the massless-traceless case, deleting row $4$, $61$; the massless-scalar
case, deleting both, $62$; this case, deleting row $5$, $46$. The massless count is $46+15\cdot[\mu_{\Xi}=0]$ and
nothing else. That is a claim, it is checkable, and it says the parent's "Forty-Six of Sixty-Two" is not a measure of
the phase's content but of one coefficient — which is a stronger statement than the two articles that report the
count moving.

## 9. The nine articles

| # | slot | title | slug | the claim |
|---|---|---|---|---|
| 1 | The Effective Theory | *The Corner That Cannot See What Decides Its Question* | `the-corner-that-cannot-see-what-decides-its-question` | the split is decided by a logarithm and by $4g_{4}^{2}$, and neither exists at tree, so the corner deletes both routes to the answer and leaves the weaker tuning; a classical reading overestimates recoverability by exactly the gauge sector's contribution |
| 2 | What the Coefficient Is For | *One Number, Two Objects* | `one-number-two-objects` | $\alpha_{4}/\pi$ is a genuine remainder on the spectrum, whose classical value is $\mu_{\Xi}$, and the entirety of the split, which has none — the same number corrects one object and constitutes another |
| 3 | The Solutions | *The Corner That Prints One Number Sixteen Times* | `the-corner-that-prints-one-number-sixteen-times` | the sixteen share one mass, so $\varepsilon_{\mathrm{ad}}$'s two-valued output collapses to a constant with nothing absent: the deletion is visible as a degeneracy, not an absence |
| 4 | The Applications | *The Relevant Operator the Ceiling Left Standing* | `the-relevant-operator-the-ceiling-left-standing` | the surviving dimension-two row is $\mu_{\Xi}\operatorname{tr}\Xi^{2}$, the $\mathrm{O}(16)$-invariant one, so the accidental symmetry is a property of the cut and not of the algebra |
| 5 | The One-Loop Coefficient | *The Source That Is Largest Where the Formula Fails* | `the-source-that-is-largest-where-the-formula-fails` | the gauge contribution is $\propto g_{4}^{2}$, so the corner's size and its validity pull apart: the symmetry's gauge source is largest exactly where the expansion that computes it has failed |
| 6 | The Applications | *The Sign the Loop Supplies* | `the-sign-the-loop-supplies` | the two thresholds merge and the parent's two-step order, fixed by $\operatorname{sign}\mu_{s}$, is lost; the regenerated $\mu_{s}^{\lambda}\propto\lambda_{1}+10\lambda_{3}+12\lambda_{4}$ supplies a new sign and re-separates them |
| 7 | The Applications | *The Corner That Is Exactly One* | `the-corner-that-is-exactly-one` | the trace-mode ratio is $1$ at the value, the opposite end from its endpoint, and the loop moves it to $1-2.4\times10^{-3}$: the distance from validity is a computed number, and it says the corner is never approached |
| 8 | The Effective Theory | *The Parameter the Answer Splits* | `the-parameter-the-answer-splits` | $\partial^{2}/m^{2}$ is one number at tree and two at loop, differing by exactly the split, so the corner's own parameter is split by the object the corner organises |
| 9 | Neighbouring Objects | *The Count That Answers to One Row* | `the-count-that-answers-to-one-row` | the massless count is $46+15\cdot[\mu_{\Xi}=0]$ across four categories, so the parent's forty-six of sixty-two measures one coefficient and not the phase's content |

**Why corner 1 is two articles and not three.** The withdrawn third is described in §3: the origin article prints
the tree's $\mathrm{O}(16)$ exactness *and* its nuance, so no corner article can be built on it. What remains is the
corner's own two: which terms the limit deletes, and what a number's status becomes when half the category has a
classical value.

**Why corner 5 goes to The One-Loop Coefficient.** Its claim is about a coefficient's dependence on $g_{4}$ and the
failure of the expansion that computes it, which is that shelf's subject — and the shelf already holds the case's
flow article, which this one is separated from by being about the *bracket* rather than the *flow*.

**Why corner 2 goes to The Solutions and corner 9 to The Effective Theory.** Corner 2's claim is about the spectrum's
consequences for a length, which is the Solutions shelf's; corner 9's is about the Hessian at a background, which is
the Effective Theory's.

## 10. What this note does not claim

It does not claim the case has no approximations. It has the quartic's smallness, the leading logarithm and the loop
expansion, all inherited; what it lacks is any limit whose small parameter is a mass the case deletes.

It does not claim $\mathrm{O}(16)$ survives anywhere. It survives only on the tuning surface, and in the quartic-only
slice only on $\lambda_{1}+10\lambda_{3}+12\lambda_{4}=0$.

It does not claim a value for $\mu_{s}^{\lambda}$, for $\lambda_{i}$, or for the split at strong coupling. The
regeneration formula needs the quartics and a subtraction point, and the case supplies neither numerically.

It does not claim the loop's sign for the decoupling order is measured. It is determined by the sign of a quartic
combination the corpus does not evaluate; the article states the dependence and not the value.

It does not re-derive the mass matrix, the split or the tuning surface. Those are the effective-theory article's, and
every article above cites them rather than repeating them.

## Notation

| symbol | meaning |
|---|---|
| $\Xi$ | the scalar matrix, sixteen real components, $\Xi=t\mathbb{1}+\Xi_{0}$ |
| $\mu_{\Xi}$ | the surviving scalar mass, row $4$, the same for all sixteen |
| $\mu_{s}$ | the deleted trace mass, row $5$, zero here and regenerated at one loop |
| $\mu_{s}^{\lambda}$ | the regenerated trace mass, $\frac{\mu_{\Xi}}{16\pi^{2}}(\ln\frac{\mu_{\Xi}}{\mu^{2}}-1)(\lambda_{1}+10\lambda_{3}+12\lambda_{4})$ |
| $B_{\lambda}$ | the one-loop split, $4\mu_{s}^{\lambda}$ |
| $\mathrm{O}(16)$ | the accidental symmetry of the surviving quadratic form, not gauged |
| $C_{2}(\mathbf{15}),\ C_{2}(\mathbf{1})$ | the adjoint and singlet Casimirs, $4$ and $0$, the source of the gauge split |
| $g_{*}$ | $30+14+16=60$ above the step, $44$ below |
| $\alpha_{4}$ | $g_{4}^{2}/4\pi=0.0581$ at $M_{X}$; $b_{0}=34/3$ |

## Further reading

- *Origin of the Model: The Degenerate-Scalar Value* — the one deletion, sixteen at $\mu_{\Xi}$, and the accidental
  $\mathrm{O}(16)$.
- *The Effective Theory of the Degenerate-Scalar Case* — the mass matrix, the split, the generated trace mass, the
  matching, and the open check.
- *The One-Loop Coefficient of the Degenerate-Scalar Case* — the ratio's inhomogeneous flow, and that $\mu_{s}=0$ is
  not a fixed line.
- *The Thermodynamics of the Degenerate-Scalar Case* — the single step, $60\to44$, and the absent shoulder.
- *The Solutions of the Degenerate-Scalar Case* — the deformation parameter $\mu_{s}/\mu_{\Xi}$, distinct from the
  trace-mode corner's parameter.
- *The Approximations of the Primordial Phase* — the parent's nine, and the packing rule this note does not inherit.
