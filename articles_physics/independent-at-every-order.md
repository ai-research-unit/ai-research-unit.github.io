# Independent at Every Order

----> <a href="../articles_physics_simplified/independent-at-every-order_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Six of the nine limits of the category are unchanged by the deletion, and the way the count is usually
reported treats them as six of a kind: the corner is read somewhere the deleted row does not reach, and the row is
invisible there. But a verdict can be right for a reason that survives raising the order and right for a reason that does
not. Which of the six is which? And if one of them is unchanged identically while the others are unchanged at the order
they print, is the difference worth stating?

**The answer.**

$$
\boxed{\;\det\bigl(iD\!\!\!/\,+y\Xi_{0}\bigr)=F\bigl[\Xi_{0}\bigr],\qquad \partial_{t}F=0\ \text{at fixed }\Xi_{0}\ \text{at every order},\qquad\text{while the other five are unchanged at the order they print: corner 9 is the strongest of the six, not the weakest.}\;}
$$

**The claim.** Corner 9, the homogeneous limit, is the strongest of the six unchanged corners, not the weakest. Its
object is the fermion functional, whose argument is built from $\Xi_{0}$ and from the gauge field and from nothing else,
so its derivative in the trace coordinate at fixed $\Xi_{0}$ vanishes identically. The vanishing is not a property of a
truncation: every diagram at every loop order carries $\Xi_{0}$ on its fermion lines, and no order can produce a
$t$-dependence that the argument does not have. The other five are unchanged because the deleted constant does not occur
in the object at the order computed, and raising the order is exactly the operation that can put it there. The ordering
of the six by this criterion is the article's point.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The value is zero, so a *row is deleted* — not a value inside a row,
and not a limit; the trace direction is where that row acted. $D=\operatorname{diag}(-3,1,1,1)$ is a reference direction
in field space and not a vacuum expectation value. The statement is about the fermionic part of the effective action and
about the constant-background limit; it does not compute a mass and does not settle the fork over which operator the
fermion loop uses.

**Position.** The particular-cases shelf of *Biquaternion Universe Primordial Model Traceless-Yukawa*: the ordering of
the six corners the deletion cannot reach. One of the six articles this approximation now carries, and the companion to
[The Deleted Row Is Invisible Where the Numbers Are Taken](the-deleted-row-is-invisible-where-the-numbers-are-taken.html),
which gives the six their common verdict, and to [The Potential the Row Never Entered](the-potential-the-row-never-entered.html),
which is corner 7's object stated at one loop.

## Two Kinds of Unchanged

**The distinction.** Say a corner is *unchanged at the order* when its object, as the corpus computes it, contains no
occurrence of the deleted constant; and *unchanged identically* when the object contains no occurrence of the direction
the deleted constant multiplies. The first is a statement about a truncated expression, and a truncation is a choice: the
next order is a different object, and it may contain what the last one did not. The second is a statement about the
functional, and there is no next order to change it.

**Why the distinction is not pedantry.** The category's own bookkeeping supplies the witness. The gauge coupling's
one-loop coefficient is $b_{0}=34/3$ in both models, and the reason is that every term of $b_{0}$ counts a
representation; but the coefficient's *next* order contains $\operatorname{tr}(Y^{\dagger}Y)$, which is a Yukawa
invariant, and the corpus says so in as many words: the Yukawa enters at two loops, and there the case has one structure
where the parent had two. So corner 1's "unchanged" is true at the order it quotes and false one order later. That is
not an error in the corner; it is what an order-bound verdict is.

**The consequence for the six.** If a verdict of the first kind is reported as though it were of the second, the six look
interchangeable. They are not: one of them is of the second kind, and the article's job is to show which and to say why
the difference is a strengthening rather than a technicality.

## The Five, and the Order They Are Read At

**The objects.** Each of the five computes something whose Yukawa content stops where the corpus's computation stops.

| corner | the object | the order it is read at | what raising the order would meet |
| --- | --- | --- | --- |
| 1, classical | the remainder $\alpha_{4}/\pi$ and the scalar's $9\lambda_{1}^{2}$ | one loop | $\operatorname{tr}(Y^{\dagger}Y)$ at two loops: witnessed by the corpus |
| 2, short-wavelength | the eikonal phase and the scalars' length ratio | the tree eikonal | not computed in the corpus |
| 3, low-energy | the dimension-four display | dimension four | the induced tower at dimension six: not computed here |
| 4, mean-field | the quantum potential the corner drops | no order: the expansion does not improve | nothing, and that is the corner's own warning |
| 5, strong-coupling | the instanton weight | the leading semiclassical term | the fluctuation determinant: not computed |

**What the table's third column is.** It is where each verdict stops, not a claim about what the next order contains. For
four of the five the corpus does not compute the next order, and the article does not invent one; what it can say is
that each verdict is indexed by an order and would have to be re-earned at the next. The first row is the one where the
corpus has done the work, and it shows the re-earning is not a formality: a quantity that is Yukawa-free at one loop is
Yukawa-carrying at two.

**The fourth row's special weakness.** The mean-field corner is not even indexed by an order in the useful sense. Its
parameter is $1/N=25\%$ and its next term $1/N^{2}=6.25\%$, a quarter of the leading one: no higher order makes the
expansion small, so its "unchanged" cannot be strengthened — it is unchanged at the order it has, and that is the last.

## The Sixth: A Function of $\Xi_{0}$ Alone

**The functional.** The fermion integral is a determinant, and the determinant's argument is the case's operator:

$$
\Gamma_{\mathrm{f}}=-i\frac{h}{2\pi}\,\operatorname{tr}\ln\bigl(iD\!\!\!/\,+y\Xi_{0}\bigr).
$$

The only places the scalar enters are the mass insertion $y\Xi_{0}$ and, through the covariant derivative, the
commutator $[t_{a},\Xi_{0}]$; the trace direction enters neither, because $[t_{a},\mathbb 1]=0$.

**The derivative.** Hold $\Xi_{0}$ and the gauge field fixed and differentiate in $t$. The argument does not move, so

$$
\frac{\partial\Gamma_{\mathrm{f}}}{\partial t}\Big|_{\Xi_{0}}=0,
$$

for every background, every $y$, and — this is the point — every order. The logarithm is expanded in the usual way, the
trace over the fermion lines is taken, and each term is a function of the same argument. A diagram cannot produce a
dependence on a variable that no vertex and no propagator carries.

**Why no order can spoil it.** At one loop the statement is the sum over the four eigenvalues, all functions of $v$ and
not of $t$. At two loops the diagrams have two Yukawa insertions and one gauge insertion, and every Yukawa insertion is
$y\Xi_{0}$; the gauge insertion brings $[t_{a},\Xi_{0}]$. Neither brings $t$. The same at every order, for a structural
reason: the deletion acts on the direction $\mathbb 1$, and the fermion sector depends on the scalar only through the
orthogonal complement.

**What the corner's object is.** The homogeneous limit keeps the potential to all orders in the field and drops only the
field-dependence of the kinetic normalisation, so it is the one corner whose object is not truncated in the direction that
matters: the limit and the derivative in $t$ commute. That is the precise sense in which corner 9's invariance is a
property of the functional and not of an order.

## Where a Diagram Could Find the Trace

**The three places, exhausted.** A diagram is built from propagators, vertices and counterterms, and a dependence on $t$
has to come from one of them. In the case none can carry it, and it is worth listing the three rather than asserting the
conclusion.

| where $t$ could enter | the parent | the case |
| --- | --- | --- |
| the propagator | $(iD\!\!\!/\,+y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1)^{-1}$ | $(iD\!\!\!/\,+y\Xi_{0})^{-1}$ |
| the Yukawa vertex | $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$, whose trace part is $4y't\,\mathbb 1$ | $y\Xi_{0}$, traceless |
| the gauge vertex | $[t_{a},\Xi]=[t_{a},\Xi_{0}]$, since $[t_{a},\mathbb 1]=0$ | $[t_{a},\Xi_{0}]$ |
| the counterterms | from the same two- and three-point functions | from the same two- and three-point functions |

**Why the argument is closed and not inductive.** The propagator and the vertices are the only carriers, and each is a
function of $(D,\Xi_{0})$ in the case; the counterterms are computed from the divergences of the same diagrams, so they
inherit the same arguments. A closed fermion loop is a trace of a product of these objects, and a product of functions of
$(D,\Xi_{0})$ is a function of $(D,\Xi_{0})$. There is no step at which $t$ could be introduced, which is why the verdict
does not need an induction on the loop order: the space of diagrams is generated by objects that do not contain $t$, and
generation cannot add a variable.

**What the parent's column shows.** The row's trace part is a vertex proportional to the identity with coefficient
$4y't$. That single vertex is enough to make every diagram a function of $t$, and it is the reason the parent's fermion
loop tilts the trace direction while the case's does not. The difference is one vertex, not one order: no amount of
additional loops in the case can manufacture the vertex it does not have, and no order in the parent can remove the vertex
it does.

**What the counterterm row is for.** A reader might suspect that renormalisation reintroduces $t$, since the
wave-function and mass counterterms are polynomials in the couplings and the background. They are, but they are computed
from the same functional: the mass counterterm's background dependence is the one the two-point function has, and that
two-point function is built from the same propagator and vertices. So the renormalised $\Gamma_{\mathrm{f}}$ is as
$t$-independent as the bare one, and the statement survives the renormalisation without a separate argument.

## What Would Demote It

**The dependence the claim has.** Corner 9's all-orders verdict is a statement about the functional with argument
$y\Xi_{0}$. It is not a statement that follows from the deletion alone, and the difference matters because the corpus
leaves a fork open about which operator the one-loop potential uses — $\operatorname{tr}(y\Xi_{0})^{4}$ or
$\operatorname{tr}(y\Xi)^{4}$ — and does not settle it.

| if the fermion operator is | its argument is | the loop's dependence on $t$ | corner 9's verdict |
| --- | --- | --- | --- |
| $y\Xi_{0}$, as the chain article states | $\Xi_{0}$, traceless | none, at any order | first of the six |
| $y\Xi$, the fork's other reading | $\Xi_{0}+t\mathbb 1$ | every order, through the identity | order-bound, like the five |

**Why the article states the dependence.** Because the alternative is to write "the case deletes a row, so corner 9 is
invariant at every order", which is a non sequitur: the deletion removes the row, and what makes the loop blind is that
the surviving structure is traceless. The pair of facts is what the claim needs, and a reader who wants to test
the claim has to check the pair — the deletion in the row count, the tracelessness in the operator — not one of them.

**What this does not do.** It does not resolve the fork, and it does not weaken the verdict under the reading the corpus
uses. Under that reading the argument is $\Xi_{0}$ by construction, the vertex table's second row has no identity term,
and the conclusion follows. The article's contribution to the fork is only this: whichever way it is settled, the two
answers differ by corner 9's place in the list, so the fork is not a bookkeeping detail — it decides whether the strongest
of the six is strong at all.

## Which Derivative Is Held Fixed

**Two derivatives.** Writing the same functional in the variables $(\Xi,t)$ gives it a $t$-dependence, because
$\operatorname{tr}\Xi_{0}^{4}=\operatorname{tr}\Xi^{4}-4t\operatorname{tr}\Xi^{3}+6t^{2}\operatorname{tr}\Xi^{2}+\dots$
is how the traceless invariants look once the trace is separated. So the naive derivative $\partial_{t}$ at fixed $\Xi$
is not zero, and a reader who takes it would conclude that the fermion loop tilts the trace direction.

**Which one is physical.** The derivative at fixed $\Xi_{0}$ is the physical one, because $\Xi_{0}$ is what the fermion
couples to. The other is a rewriting of the same function in coordinates that mix the two, and its non-zero value is the
statement that the traceless invariants, expressed in $\Xi$, contain the trace.

| derivative | what is held fixed | its value on the fermion functional | what it means |
| --- | --- | --- | --- |
| $\partial_{t}$ at fixed $\Xi_{0}$ | the fermion's own variable | $0$ at every order | the trace direction is fermion-blind |
| $\partial_{t}$ at fixed $\Xi$ | the matrix | non-zero | the cross terms of $\operatorname{tr}\Xi_{0}^{4}$ |
| $\partial_{t}$ at fixed $v$ | the reference direction | the tree tilt | the quartic's, and not the loop's |

**Why this belongs to the claim.** The all-orders statement is about one of these three derivatives and is false for
another. "The fermion loop is independent of $t$" without a named derivative is a sentence a reader could refute in one
line; the precision is what makes the all-orders claim a claim.

## Why the Limit Cannot Interfere

**The corner's parameter.** The homogeneous limit sends $\partial^{2}/m^{2}\to0$. It is a truncation in the *derivative*
expansion: the terms it drops carry derivatives of the background, and the terms it keeps are the algebraic ones. So the
corner's small parameter indexes how many derivatives of the field are retained, not how many powers of the field.

**The claim's operation.** Corner 9's invariance is a derivative in field space at fixed $\Xi_{0}$: $\partial_{t}$ of the
potential, evaluated at a background. It is not a derivative in the expansion's parameter and not a derivative of the
background.

**Why the two do not interact.** A truncation in $\partial^{2}$ removes terms that vanish when the background is constant;
those terms carry no algebraic dependence on $\Xi$ at all, so removing them cannot change $\partial_{t}V$. Conversely,
$\partial_{t}V$ carries no derivative of the field, so the limit's parameter cannot appear in it. The two operations
therefore act on disjoint parts of the effective action, and the verdict is the same before and after the limit — at
every order in the limit's parameter, because no order of that parameter can reintroduce an algebraic term the potential
does not have.

**What would break the argument.** A limit that also truncated the potential in powers of the field — a polynomial
approximation, say — would make $\partial_{t}V$ a derivative of a truncated function, and the verdict would become
order-bound in the field expansion. The homogeneous corner is not that: it keeps $V$ complete. That is the structural
reason it is the one corner of the six whose object is not truncated in the direction the deletion acts on, and the reason
the phrase "at every order" is available here and nowhere else in the list.

## The Ordering of the Six

**The ranking, and what supports it.** Corner 9 is first, and the reason is the one above: its invariance is a property
of the functional. The other five are unchanged at the order they print, and no criterion the corpus supplies orders
them among themselves; the article does not invent one. What it can say is that corner 4 is the weakest of the five,
because its own expansion does not improve with order, so its verdict is not indexed by an order at all.

| place | corner | why it is unchanged | can a higher order threaten it? |
| --- | --- | --- | --- |
| first | 9, homogeneous | the object is a function of $\Xi_{0}$; the derivative vanishes identically | no: no order carries $t$ |
| then | 1, 2, 3, 5 | the deleted constant is absent from the object at the order quoted | yes, in principle; witnessed for 1 |
| last | 4, mean-field | the object is a group count, and the corner's expansion does not improve | no order exists at which to ask |

**What the ordering is worth.** It tells a reader which of the six verdicts may be quoted without an order qualifier.
Five of them may not: they are true sentences about expressions, and the expressions change. One of them may: it is a
true sentence about the model. That is a difference in kind between the six, and it is the reason the note's flat list of
six is a list and not an explanation.

**The correction it carries.** The companion article groups corner 9 with the corners read at the origin: it computes the
constant background, and the number $84y^{4}v^{4}$ is read on the reference direction at $t=0$. The grouping gets the
verdict right and the reason wrong. The corner needs no particular $t$, because its object has no $t$ in it; a reader who
carries away "corner 9 is unchanged because the numbers are read at the origin" has carried away a reason that would not
survive moving the background, and this is the one corner where moving it changes nothing.

**What the ordering is not.** It is not a ranking by accuracy: corner 9 is not a better approximation than corner 1. It
is insensitive to the deletion for a reason the others do not have, and that is why the list of six has a first entry.

**Why the middle five are not ranked either.** Ordering them would need a common scale for parameters of different kinds
— $\alpha_{4}/\pi$ is a coupling over $4\pi$, $\partial^{2}/m^{2}$ is a ratio of scales, $1/N$ is a group count — and the
corpus supplies no exchange rate among them. Any ordering the article invented would be an ordering of units. So the
table has three rows and not six, and the two rows it does have are separated by the kind of statement each verdict is,
which is a criterion the corpus does supply.

## What This Article Adds

The internal note says corner 9 is "the strongest of the six, not the weakest", and gives the reason in one sentence:
the fermion term is a function of $\Xi_{0}$ alone, so it is $t$-independent at every order. This article supplies what
the sentence needs to become an argument: the functional, the derivative it is differentiated by, the reason no diagram
can spoil the vanishing, and the corners' own witness that an order-bound verdict does not survive its order.

The second addition is the sharpening of the companion's reason. The companion files corner 9 with the corners read at
$t=0$: the right verdict and the wrong reason, and the correction matters because this is the one case where the
background may be moved and the verdict does not move with it. It is the same correction the trace-direction article makes
about the scalar loop's $0.0570\lambda_{1}^{2}$, immune for the object's sake and not the point's.

The third is the ordering. It does not order the middle five; it separates the one verdict that is a statement about the
model from the five that are statements about expressions, and that separation is what a reader needs before quoting
any of them.

The fourth is the diagram table. Listing the propagator, the Yukawa vertex, the gauge vertex and the counterterms shows
that no carrier of $t$ exists in the case and exactly one does in the parent, and it turns "no diagram can depend on $t$"
from an assertion into an exhaustion. It also makes the claim's dependence explicit: the verdict needs the surviving
structure's tracelessness as well as the row's deletion, and the article says so rather than crediting the deletion alone.

## Notation

| symbol | meaning |
| --- | --- |
| $y$, $y'$ | the traceless Yukawa coupling, and the deleted trace one |
| $\Xi_{0}$, $t$ | the traceless part, and $t=\tfrac14\operatorname{tr}\Xi$ |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, a direction in field space, not a vacuum expectation value |
| $\Gamma_{\mathrm{f}}$ | $-i\frac{h}{2\pi}\operatorname{tr}\ln(iD\!\!\!/\,+y\Xi_{0})$, the fermion part of the effective action |
| $b_{0}$ | $34/3$, the gauge coupling's one-loop coefficient, unchanged in the case |
| $\operatorname{tr}(Y^{\dagger}Y)$ | the Yukawa invariant that enters the two-loop coefficient |

## Further Reading

- [The Deleted Row Is Invisible Where the Numbers Are Taken](the-deleted-row-is-invisible-where-the-numbers-are-taken.html). The six corners and their common verdict, with corner 9 filed among the origin-read.
- [The Potential the Row Never Entered](the-potential-the-row-never-entered.html). Corner 7's object at one loop, and the auditability criterion this article's corner meets at every order.
- [The Chain of the Traceless-Yukawa Case](the-chain-of-the-traceless-yukawa-case.html). The determinant's argument, the two derivatives in $t$, and the statement that the physical one is at fixed $\Xi_{0}$.
- [The Effective Theory of the Traceless-Yukawa Case](the-effective-theory-of-the-traceless-yukawa-case.html). $V_{1}^{\xi}$ as a function of $\Xi_{0}$, and $\partial_{t}V_{1}^{\xi}=0$.
- [The One-Loop Coefficient of the Traceless-Yukawa Case](the-one-loop-coefficient-of-the-traceless-yukawa-case.html). $b_{0}=34/3$ and the two-loop Yukawa term that shows an order-bound verdict's limit.
- [The Limit the One Computed Number Lives In](the-limit-the-one-computed-number-lives-in.html). The homogeneous corner's own article, and why its object is a constant background.
