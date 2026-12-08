# Nine Marginal and One Relevant

----> <a href="../articles_physics_simplified/nine-marginal-and-one-relevant_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The phase's display has eleven rows, nine marginal and two relevant. The case deletes one row. What
happens to the count, and is the answer an accident of which row was deleted or a consequence of the cut?

**The answer.**

$$
\boxed{\;\underbrace{11}_{\text{rows}}\to\underbrace{10}_{\text{rows}},\qquad \underbrace{9+2}_{\text{marginal}+\text{relevant}}\to\underbrace{9+1}_{\text{marginal}+\text{relevant}},\qquad \text{and the cut's second reading is what makes the count exact.}\;}
$$

**The claim.** Rows 4 and 5 are the only rows of operator dimension two, and each carries a coefficient of dimension
two. Delete row 4, the mass term $\operatorname{tr}\Xi^{2}$, and the phase's "nine marginal and two relevant" becomes
nine marginal and **one** relevant, with the row count falling from eleven to ten. That is not a coincidence of
bookkeeping. The cut that produces the display has a second reading — $d_{\mathrm{op}}+d_{\text{coeff}}\le4$ with
$d_{\text{coeff}}\ge0$, i.e. no coefficient of negative mass dimension — and under that reading a marginal row must
be marginal and a relevant row must be exactly the mass rows. The count follows from the ceiling, not from which
row was chosen.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$. The trace mass $\mu_{s}$ is untouched and has no value in
the corpus; the article counts coefficients and computes none of them.

**Position.** First of the low-energy articles, on the shelf *The Applications*, in *Biquaternion Universe Primordial
Model Massless-Traceless*. It sits beside [The Truncated Action Above $M_{\mathrm{VR}}$](../articles_physics/the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html),
whose ledger it counts, and [Two Thresholds Become One](two-thresholds-become-one.html), the other article that
counts what the deletion leaves.

## The Ledger Before and After

**The phase's eleven.** Every row has $d_{\mathrm{op}}+d_{\text{coeff}}\le4$, and the ones that saturate the ceiling
do so in two different ways.

| rows | operator | $d_{\mathrm{op}}$ | $d_{\text{coeff}}$ | total | kind |
|---|---|---|---|---|---|
| $1$ | $F_{\imath\jmath}F_{\imath\jmath}$ | $4$ | $0$ | $4$ | marginal |
| $2$ | $+\sum_{\imath}i\bar\xi\,\vec e_{\imath}\,(D_{\imath}\xi)\,\vec e_{\mathrm{spt}(\imath)}$ | $4$ | $0$ | $4$ | marginal |
| $3$ | $(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ | $4$ | $0$ | $4$ | marginal |
| $4$ | $\operatorname{tr}\Xi^{2}$ | $2$ | $2$ | $4$ | relevant |
| $5$ | $(\operatorname{tr}\Xi)^{2}$ | $2$ | $2$ | $4$ | relevant |
| $6$–$9$ | the four quartics | $4$ | $0$ | $4$ | marginal |
| $10$ | $\bar\xi\Xi\xi$ | $4$ | $0$ | $4$ | marginal |
| $11$ | $(\operatorname{tr}\Xi)\bar\xi\xi$ | $4$ | $0$ | $4$ | marginal |

**The case's ten.** Row 4 is deleted. The arithmetic is $3+1+6=10$: three rows of dimension four with dimensionless
coefficients before the mass pair, the surviving mass row, six rows after it. Nine of the ten have coefficient
dimension zero and one has coefficient dimension two.

| count | the phase | this case |
|---|---|---|
| rows | $11$ | $10$ |
| marginal | $9$ | $9$ |
| relevant | $2$ | $1$ |
| constants | $10$ | $9$ |

**Which row was deleted, and why it matters.** The case is $\mu_{\Xi}=0$, so the deleted row is the one
$\mu_{\Xi}$ owns: $\operatorname{tr}\Xi^{2}$, the mass of the fifteen traceless components. Row 5,
$(\operatorname{tr}\Xi)^{2}$, is owned by $\mu_{s}$ and survives, so the count loses one relevant parameter and not
two. A leaf that deleted row 5 alone would exchange the labels and keep the arithmetic; the corpus's adjacent leaf,
the massless-scalar case, deletes both rows and lands at eight marginal and no relevant parameters.

## What Marginal and Relevant Count

**The two words, defined by the coefficient.** A row is marginal when its coefficient has dimension zero, so the
coefficient is a pure number and the row is scale-invariant at tree level. A row is relevant when its coefficient has
positive dimension, so the coefficient is a mass and the row introduces a scale. In a theory whose only dimensionful
parameter is a mass, "relevant" and "carries a mass" are the same predicate.

**Why the coefficient's dimension is the right axis.** The operator's dimension alone does not classify the row: all
eleven have $d_{\mathrm{op}}\le4$, and six of them have exactly four. The distinction between $\operatorname{tr}\Xi^{2}$
and $\operatorname{tr}\Xi^{4}$ is not the operator's dimension — two against four — but the coefficient's: a mass
against a pure number. Counting operator dimensions alone would call row 4 "irrelevant" in the technical sense and
miss that it is the only source of a tree mass.

**The classical scale invariance.** With row 4 present the phase has two masses and no classical dilatation. With row
4 deleted the fifteen are classically scale-free at the symmetric point; the theory still has $\mu_{s}$ and the
potential still has dimensionful quartics in the trace sector, so the dilatation is not exact. But the fifteen's
sector is marginal, and that is what "nine marginal" records.

| statement | the phase | this case |
|---|---|---|
| every row has $d_{\mathrm{op}}+d_{\text{coeff}}\le4$ | yes | yes |
| the fifteen have a tree mass | yes, $\mu_{\Xi}$ | no |
| the trace has a tree mass | yes, $\mu_{s}$ | yes |
| scale invariance of the fifteen's sector | no | classical, anomalous at one loop |

## Row Four, Not Row Five

**Two masses, two rows, two roles.** $\mu_{\Xi}$ multiplies the invariant $\operatorname{tr}\Xi^{2}$ and gives all
fifteen traceless components a common mass. $\mu_{s}$ multiplies $(\operatorname{tr}\Xi)^{2}$ and gives the trace its
mass, $4\mu_{s}$. The rows are separate because the invariants are separate, and the deletion separates them too.

**The spectrum after the deletion.** Fifteen at $k^{2}=0$ and one at $k^{2}+4\mu_{s}=0$. The fifteen's masslessness
is the row's absence, and the trace's mass is the other row's presence. This is why the case is called
massless-traceless and not massless: the trace is massive at every background, and its mass is the only tree mass the
scalar sector retains.

**The consequence for the count.** A relevant parameter is a mass, so the number of relevant parameters equals the
number of mass rows. The phase has two; the case has one. That sentence is the whole of the counting claim, and it
does not depend on the value of $\mu_{s}$ or on its sign, neither of which the corpus supplies.

## The Cut's Second Reading

**The first reading.** "No operator above dimension four" is the familiar statement of the truncation. Taken
literally as $d_{\mathrm{op}}\le4$, it would exclude $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$,
because a mass term's operator has dimension two and its coefficient has dimension two; the operator alone is not the
thing being bounded.

**The second reading.** The correct ceiling is

$$
d_{\mathrm{op}}+d_{\text{coeff}}\le4,\qquad d_{\text{coeff}}\ge0,
$$

and the second clause is the statement that no coefficient has negative mass dimension. A coefficient of negative
dimension is precisely what a non-renormalisable operator is: it needs a scale to make it dimensionful, and the
theory would have to name that scale.

**Why this makes the count exact.** Among the written rows, only rows 4 and 5 have $d_{\mathrm{op}}=2$; every other
written row has $d_{\mathrm{op}}=4$ and therefore $d_{\text{coeff}}=0$ if it is to stay under the ceiling. So a
dimensionful coefficient can multiply only those two operators, and the relevant rows are exactly the two mass rows.
The second reading is what licenses the inference: it allows a coefficient of positive dimension to sit on a
low-dimension operator, and it forbids the negative-dimension coefficients that would break the pattern. Delete one
mass row and exactly one relevant parameter goes.

| $d_{\mathrm{op}}$ | $d_{\text{coeff}}$ allowed | the kind | written? |
|---|---|---|---|
| $4$ | $0$ only | marginal | rows $1,2,3,6$–$11$ |
| $2$ | $0,1,2$ | relevant when positive | rows $4$ and $5$ |
| $3$ | $0,1$ | would be relevant at $1$ | no: evenness forbids |
| $5$ | $-1$ only | above the cut | four operators, none written |

**Why the phase does not name the scale.** The four operators above the ceiling all have negative coefficient
dimension, and each would require a $\Lambda$. The corpus says in as many words that $\Lambda$ is a scale the phase
does not name and that its two evaluations are the two ends of an ignorance. The second reading is therefore not a
convention: it is the statement that the phase carries no scale of that kind.

**The alternative would be incidental.** If the ceiling were written only on $d_{\mathrm{op}}$, the count would be
an accident of which operators happened to be written, and a deletion could change it unpredictably. Under the second
reading the count is a theorem about the ceiling, and the deletion's effect on it is forced.

## What the Corner Still Says

**The guard.** The low-energy corner's own statement is not weakened. Every row of the case's ten has
$d_{\mathrm{op}}+d_{\text{coeff}}\le4$, so the corner still produces the density, still excludes the Pauli term, the
$\bar\xi\xi\operatorname{tr}\Xi^{2}$ term, the four-fermion term and the $F^{3}$ term, and still owes the unpaid
$(E/\Lambda)^{2}$. What changes is the count of rows and of relevant parameters, and nothing else.

**What changes, exactly.** Eleven rows to ten; two relevant to one; ten constants to nine. The number of marginal
rows is unchanged at nine, because the deleted row was not marginal. A reader who says "the cut lost a row" has the
right number and the wrong kind: the cut lost a relevant row.

| object | the phase | this case | changed? |
|---|---|---|---|
| the ceiling $d_{\mathrm{op}}+d_{\text{coeff}}\le4$ | yes | yes | no |
| the excluded operators above it | four | four | no |
| the unpaid $(E/\Lambda)^{2}$ | yes | yes | no |
| rows | $11$ | $10$ | yes |
| relevant parameters | $2$ | $1$ | yes |

**Why the count is worth an article.** Because it is the one place where the deletion's effect on the operator
ledger can be stated exactly and checked in one line, and because the exactness comes from a clause of the cut that
is easy to overlook. A corpus that counted rows without the second reading would have the right answer for the wrong
reason, and would not know what to say about the next deletion.

## The Neighbouring Leaf

**The same ledger one step away.** The corpus's adjacent leaf, the massless-scalar case, sets $\mu_{\Xi}=\mu_{s}=0$
and deletes both rows. Its count is the check on this article's arithmetic, because it is what a second deletion does
to the same ledger.

| the leaf | rows | marginal | relevant | constants |
|---|---|---|---|---|
| the phase | $11$ | $9$ | $2$ | $10$ |
| this case, $\mu_{\Xi}=0$ | $10$ | $9$ | $1$ | $9$ |
| the massless-scalar case, $\mu_{\Xi}=\mu_{s}=0$ | $9$ | $9$ | $0$ | $8$ |

**What the table shows.** Each deletion removes one relevant parameter and no marginal one, because the deleted rows
are exactly the two relevant rows. The marginal count is nine in all three leaves: the eleven rows are nine marginal
and two relevant, and a deletion of a relevant row cannot touch the other nine. A reader who doubts the second
reading can check it where the prediction differs: with both rows deleted the prediction is zero relevant
parameters, and that is what the adjacent leaf has.

**Why the middle leaf is the harder one to describe.** The double deletion has no mass anywhere in the tree theory,
so its spectrum is sixteen at zero and its decoupling structure is empty. This case has one mass, one threshold, one
spectator, and it is the leaf where the count is neither trivially two nor trivially zero. That is why it is the one
that needs the argument rather than the arithmetic.

**What the comparison costs.** Nothing: it uses the count only, not the spectrum and not any value. It is the cheapest
available check on a claim about dimensions, which is why the article prints it rather than asserting the claim
alone.

## What This Article Adds

The truncated-action article states the phase's ledger and the cut's two readings; the internal note records that the
case's count is nine marginal and one relevant. This article joins them: it prints the before-and-after ledger, shows
that the relevant parameters are exactly the mass rows under the second reading, and explains why the count is
forced rather than incidental. It adds the explicit statement that the low-energy corner's content is untouched, so
that the change of count is not mistaken for a weakening of the truncation.

## Notation

| symbol | meaning |
|---|---|
| $d_{\mathrm{op}}$ | the operator's mass dimension |
| $d_{\text{coeff}}$ | the coefficient's mass dimension |
| marginal | $d_{\text{coeff}}=0$: a pure number, scale-invariant at tree level |
| relevant | $d_{\text{coeff}}>0$: a mass, the only relevant parameter in the phase |
| $\mu_{\Xi}$, $\mu_{s}$ | the two mass rows' coefficients; $\mu_{\Xi}=0$ here |
| $\Lambda$ | the scale the phase does not name |

## Further Reading

- [The Truncated Action Above $M_{\mathrm{VR}}$: Eleven Rows as a Ceiling, Four Operators Above It and Three Kinds of Absence](../articles_physics/the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html). The ledger and the cut's two readings.
- [Two Thresholds Become One](two-thresholds-become-one.html). The other count the deletion changes.
- [The Fields and Admissible Terms of the Massless-Traceless Case](the-fields-and-admissible-terms-of-the-massless-traceless-case.html). The ten-row display.
- [The Density and the Action of the Massless-Traceless Case](the-density-and-the-action-of-the-massless-traceless-case.html). The ten rows at $\mu_{\Xi}=0$ and the trace spectator.
- [The Applications of the Massless-Traceless Case](the-applications-of-the-massless-traceless-case.html). What the surviving rows do.
