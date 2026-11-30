# __The Lagrangian Method: From a Truncated Effective Lagrangian to the Feynman Diagram__

----> <a href="../articles_physics_simplified/the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** A situation in this corpus begins with a truncation: the density for the fields it contains, cut at a stated degree. From that truncation one method returns diagrams. The method has one input and four stages, and the stages are not alternatives. Stage $0$ supplies the input by writing the truncated density; stage $1$ defines the integral; stage $2$ solves its quadratic part exactly; stage $3$ expands the rest; stage $4$ contracts the expansion into graphs. This article states the method once and names it, so that the articles of the corpus that carry its stages can be read as one machine. The density is an effective Lagrangian at a stated cutoff, and the method that works with it is an effective field theory; the vocabulary is fixed in its own section below.

**And the input is never one density but a family.** The density stage $0$ supplies is a member of a family, labelled by a truncation scale and ordered by the degrees of its operators. Two things follow at once, and the section depends on both. The method's input is always *a family read at a stated member*, never *the* density. And the family has a direction: raising the label restores operators, lowering it discards them, and the discarded part carries an error that must be quoted. **A reader who takes the density as a single object will read every later stage as exact**, and will have no place to put the error bar; a reader who takes it as a family sees where the error bar comes from — it is the size of the first member not read. The family is what makes a truncated list an *approximation* rather than an arbitrary subset, and the difference is the difference between a calculation and an assertion.

**And the method stops in three places, each located.** The quadratic part may not be invertible, and then there is no propagator until a representative is fixed. The series may be asymptotic, and then a fixed-order truncation is an approximation whose error grows past an optimal order. And the coupling may be large, and then the expansion parameter is of order one and the route says nothing. **Each is a boundary and not a refutation**: the method computes each order exactly and never computes the sum exactly, and a boundary that is known is a computation with a stated domain.

**Why it is worth stating once.** The corpus already contains every part. The [functional integral](the-functional-integral-in-biquaternionic-form.html), the [generating functional](the-generating-functional-and-the-effective-action-in-biquaternionic-form.html), the [Wick theorem](the-wick-theorem-in-biquaternionic-form.html), the [$S$-matrix](the-s-matrix-in-biquaternionic-form.html) and the [LSZ reduction](the-lsz-reduction-formula-in-biquaternionic-form.html) each have their own article, their own derivation and their own declared gap, and [The Quantisation Hub](the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html) lists them in the order in which the operation is performed. The hub is the index of the parts. What no article states is the machine they compose: the split of one density into a quadratic and a polynomial part, the inversion of the first into the propagator, the expansion of the second into vertices, and the contraction of both into diagrams. That chain begins before the hub's list, at the density, and ends after it, at the amputated amplitude. A reader who begins at the $S$-matrix does not know that the vertex was fixed two stages earlier, in the split of the density. A reader who begins at the Gaussian does not know that its inverse is what the diagrams call the propagator.

**The strongest objection, named at the start.** *This is standard field theory, restated, and the algebra adds nothing.* The objection is right about derivation and wrong about content. This section derives nothing. The quantisation is a postulate of Dirac's, stated once in [The Lagrangian and the Second Quantisation](the-lagrangian-and-the-second-quantisation.html) and imported here. What the section adds is three things. It states the order. It states, at every stage, what the algebra fixes and what it merely transcribes. And it states the three places where the route fails, each with the object that repairs it, and the one operation that is not a failure. A method whose limits are located is a different object from a method whose limits are unstated.

**A second objection, against the family.** *If the density is a family, the theory is not defined.* The objection mistakes definiteness for completeness. The theory at a stated member is perfectly definite: finitely many operators, finitely many coefficients, finitely many diagrams at each order. What is indefinite is only the claim that this member is the last one — and that claim is not made. The family is how the method says *this is the theory I am using, and here is what I am not using*.

**The classical counterpart, and the model for this section.** [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html) states the classical arrow once: five steps, one per slot, with each step's failure named. The five steps were extracted from five derivations written independently, and the extraction is what makes them a skeleton rather than an imposition. This section has the same shape for the quantum arrow: four stages, one per object, with the failures named in the sections that follow. The two sections are the two halves of one sentence — the same density can be read classically or quantumly, and the reading is an order.

**Position.** The last section but one of *Biquaternion Universe Action*. It follows the promotion, because it uses the action quantum, which the reading order forbids earlier, and because it uses the commutator the promotion introduces. It precedes the two categories that apply it — the primordial and Standard-Model effective field theories — each of which is one member of the family written out in full.

**What it does not do.** It does not re-derive the functional integral, the Wick theorem, the determinant, the $S$-matrix or the LSZ formula. Each has its article, cited at the stage that uses it. It does not claim that the corpus quantises: the import is stated. It adds no field, no coupling and no prediction.

## The Chain in One Display

The input: one density, truncated at a stated degree.

$$
S[\Xi]=\int\mathrm{d}^{4}r\;\mathcal L(\Xi,\partial\Xi),\qquad \mathcal L=\mathcal L_{2}+\mathcal L_{\ge3}.
$$

**The density is cut, and the cut is an input.** No concrete $\mathcal L$ is complete: the filters of [stage $0$](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) bound the list by a derivative and dimension bound, and the bound is a choice. What the method requires is not completeness but a *declared* incompleteness — which terms were cut, how large they are in the expansion parameter, and in which regime the estimate holds. A density supplied without those three statements is not an input; it is an assertion, and no later stage can supply the error bar it lacks.

Stage $1$ defines the object every later stage works on,

$$
Z[J]=\int\mathcal D\Xi\;\exp\Bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\Bigr),\qquad
\theta_{\mathrm{act}}=\frac{2\pi}{h}\mathrm{Re}\,S,\qquad
\theta_{\mathrm{src}}=\frac{2\pi}{h}\int J\Xi ,
$$

and all physics is a derivative of $Z[J]$ with respect to the source.

Stage $2$ splits and factorises. The quadratic part is integrated exactly, and its inverse is the propagator,

$$
Z[J]=e^{\,iS_{\mathrm{int}}[\delta/i\delta J]}\,Z_{0}[J],\qquad
Z_{0}[J]=\bigl(\det W\bigr)^{-1/2}\exp\Bigl(-\tfrac12\int J\Delta J\Bigr),\qquad
\Delta=iW^{-1},
$$

where $Z_{0}$ and $\Delta$ in the second line are written in the units $\frac{2\pi}{h}=1$ that the rest of the section uses.

Stage $3$ expands the rest. One monomial of $\mathcal L_{\ge3}$ is one vertex, and the functional derivatives bring down fields that Wick's theorem pairs,

$$
e^{\,iS_{\mathrm{int}}[\delta/i\delta J]}=\sum_{n\ge0}\frac{1}{n!}\bigl(iS_{\mathrm{int}}\bigr)^{n},
\qquad
\text{one monomial}\;\longrightarrow\;\text{one vertex at one point.}
$$

Stage $4$ collects. The terms are the diagrams, and the diagrams are read by four rules.

| stage | the job | the object built | the article that derives it |
|---|---|---|---|
| $0$ | state the truncation, group the list | $\mathcal L=\mathcal L_{2}+\mathcal L_{\ge3}$ | [The Action as Input](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) |
| $1$ | define what is computed | $Z[J]$ | [the Gaussian stage](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html) |
| $2$ | invert the quadratic part | $\Delta$, the propagator | [the Gaussian stage](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html) |
| $3$ | expand the polynomial part | one vertex per monomial | [the vertex stage](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html) |
| $4$ | contract and read | diagrams, the $S$-matrix | [The Feynman Rules and the Diagram Expansion](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html) |

**The stages form one order and not a preference.** Stage $2$ follows stage $0$, because it inverts the part that stage $0$ isolated. Stage $3$ follows stage $2$, because it expands the exponential whose action on the Gaussian is now known. Stage $4$ follows stage $3$, because a contraction needs a series to contract. Any other order either inverts what is not there or expands what has not been defined.

## What the Process Is Called

**The chain has no single canonical name, and the absence is why it is often mistaken for four techniques.** Each name below denotes one part. The whole is the composite, and the composite is what a physicist means by doing perturbation theory.

| name | what it denotes | the scope it names |
|---|---|---|
| perturbative quantum field theory | expand in a small parameter | the whole enterprise |
| Feynman–Dyson expansion, Dyson series | the expansion of $Z[J]$ or of the $S$-matrix in powers of the coupling | the series |
| path-integral perturbation theory, functional methods | Gaussian integration plus the expansion of $e^{iS_{\mathrm{int}}}$ | the route |
| Feynman diagram expansion | Wick contraction into graphs | the output |
| weak-coupling expansion | the parameter is $g$, $\lambda$ or $y$ | the regime of validity |
| loop expansion | the same diagrams grouped by powers of the action quantum | an equivalent organisation, and not a second expansion |
| deriving the Feynman rules | the step from $\mathcal L$ to propagators and vertices | the practical recipe |

**The closest single label is *perturbative quantum field theory*, and the closest label for the manipulation is *path-integral perturbation theory*.** The output is the *Feynman diagram expansion*. The section uses the first as the name of the method and the third as the name of its result.

**The loop expansion is not a second expansion.** It groups the same diagrams by the number of closed loops instead of by the power of the coupling. The two groupings are different, and truncating at fixed loop order is not the same as truncating at fixed coupling order. [The Leading Order](the-leading-order-tree-diagrams-as-the-stationary-phase-of-the-path-integral.html) states where the equivalence holds and where it stops.

## The Input Is an Effective Lagrangian

**The input has a name in the literature, and the method is the one that goes with it.** A density cut at a stated degree, carrying every term the symmetries admit below that degree, is an *effective Lagrangian*. The method that computes with it is an *effective field theory*. The name is not decoration: it is the reason the cut is legitimate, and it is the reason the coefficients are not predictions; §*The Name of the Family* states the theorem behind it and the one property the name does not bring.

**Five words change, and nothing else does.**

| the corpus's word | the literature's word | what it denotes |
|---|---|---|
| the density cut at a stated degree | the effective Lagrangian | the input of stage $0$ |
| the label $\Lambda$ | the cutoff | the member of the family that is read |
| $g_i(\Lambda)$ | the Wilson coefficient | a coefficient, a function of the label |
| the degree $d_i$ | the power counting | the exponent that sizes a term |
| the ratio $Q/\Lambda$ | the expansion parameter of the effective theory | the small number the truncation is ordered by |

**The stages are unchanged under the name, and this is the section's point.** Nothing in stages $1$ to $4$ refers to a scale ratio: they invert an operator, expand a polynomial, and contract fields. What the name adds is a statement about the *input* — that it is the most general density consistent with the symmetries, cut where the accuracy requires — and one decision the stages do not contain. That decision is which of the admitted terms to keep for a stated accuracy, and it is [term selection](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html).

**Two expansions are at work and they are not the same.** The *series* is the expansion of the exponential in the coupling, and it is what stages $3$ and $4$ truncate. The *family* is the expansion of the density in the ratio of the observable's scale to the cutoff, and it is what stage $0$ truncates. A calculation that declares one and not the other is ordered in one direction only, and [the expansion parameter](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) shows why the two orderings do not commute.

**The applications live outside this section, and the plan says where.** Two categories carry a complete Lagrangian written at a stated label: *Biquaternion Universe Primordial Model Effective Field Theory* (PMEFT) and *Biquaternion Universe Standard Model Effective Field Theory* (SMEFT). They are read after this section, because each is one member of the family of §*The Family and Its Label* written out in full. This section states the method those two sections apply, and it takes no example from either.

## Why the Split Is the Right Organisation

Four facts do the work, and each has one consequence.

| fact | consequence |
|---|---|
| $\mathcal L_{2}$ is quadratic in the field | its integral is Gaussian and exact, so the propagator is exact to all orders |
| $\mathcal L_{\ge3}$ is polynomial in the field | its monomials are local, so a vertex sits at one point |
| each factor of $S_{\mathrm{int}}$ costs one power of the coupling | the number of vertices is the order, so the series organises itself |
| the expansion parameter is the coupling, not the field degree | a quartic is one vertex at order $\lambda$, not fourth order |

**The third row is the one usually misstated.** The split is by field degree; that is what makes stage $2$ Gaussian and stage $3$ polynomial. The expansion is by coupling. These are two gradings of one density, and the method works because they need not agree: one quartic monomial, of fourth degree, is one vertex, of first order in its coupling.

**The first row is the one usually overclaimed.** The Gaussian is exact, and exactness here means exact per mode. The operator is inverted exactly. What the infinite product of eigenvalues means is the regularisation's business, and [The Functional Determinant](the-functional-determinant-in-biquaternionic-form.html) says what that business is. Stage $2$ never approximates the quadratic part. That is the whole reason for isolating it.

**The second row is what makes the diagrams drawable.** A non-local interaction — an operator of infinite order, a term with a denominator of derivatives — has no single point at which to put a vertex. The corpus's filters exclude such terms before stage $0$ begins, by the locality bound of [The Closure of the Term List](the-closure-of-the-term-list-dimension-locality-and-the-count-that-ends-the-search.html).

## The Family and Its Label

**Stage $0$ is handed a member, and the member has to be chosen; this section states the family it is chosen from and the sense in which two members are the same theory.** The density at a label $\Lambda$ is the list of operators whose degree does not exceed the label's bound.

$$
\mathcal L_\Lambda=\sum_{d_i\le d_{\max}(\Lambda)} g_i(\Lambda)\,\mathcal O_i[\Xi] ,
\qquad d_1\le d_2\le\cdots
$$

**The label is part of the definition, not a cut imposed from outside.** "The density" of an application is always "the family at this label, truncated at this degree". Symmetry and the field content fix which operators *may* appear; they do not fix how many, because the admitted set is infinite once derivatives are allowed. The label is what turns an infinite admissible set into a finite list, and it is the reason the list can be written at all.

**The coefficients depend on the label, and the dependence is not optional.** A coefficient at one label absorbs the effect of the operators dropped at that label; a coefficient at another label absorbs a different set. The two are not the same number, and a coefficient quoted without its label is an incomplete statement. The translation between labels is performed by [Integrating Out, Matching and the Dictionary](integrating-out-and-matching-from-one-effective-field-theory-to-another.html); this article states that the translation is needed.

## The Name of the Family

**The family has a name in the literature, and the name carries the theorem that licenses it.** A density that is the most general one consistent with the symmetries, cut at a degree, is an *effective field theory*; the label is its *cutoff*; the coefficients $g_i(\Lambda)$ are its *Wilson coefficients*. The theorem behind the name is what makes *most general* do work: the most general Lagrangian consistent with the symmetries of a low-energy theory reproduces the low-energy limit of every parent theory that shares those symmetries, the parent's own dynamics entering only through the values of the coefficients. The list is the symmetries'; the numbers are the parent's.

**The name also settles something the corpus states stage by stage.** A density written this way is not renormalisable in the old sense: once operators of every degree are admitted, the divergences do not close on a finite list, and each order in $1/\Lambda$ brings new coefficients. That is a property of the construction and not a defect of it. The count of coefficients at each order is the count of measurements the application must supply, and this is why §*The Three in One Table* does not file non-renormalisability among the method's boundaries.

**The label is therefore not a regularisation and must not be read as one.** A regularisation is removed at the end of a computation; the label stays, because the coefficients depend on it and the observables do not. Removing it is the operation of running, stated in [Integrating Out, Matching and the Dictionary](integrating-out-and-matching-from-one-effective-field-theory-to-another.html), and it does not remove the family: it moves inside it.

## What "the Same Theory at the Next Order" Means

**The family is ordered, so the next member can be named, and the naming is by agreement on observables.**

> Two members $\mathcal L_\Lambda$ and $\mathcal L_{\Lambda'}$, with $\Lambda'$ the lower label, agree to order $k$ if every observable computed from either differs by terms of order $k+1$ in the ordering parameter.

**Three consequences, and each is used in a later article.**

- **Agreement is a statement about observables, not about densities.** Two densities that differ by an operator vanishing on the equations of motion agree at every order without being equal. This is why the family is an equivalence class of densities and not a set of them, and it is the content of [the dictionary](integrating-out-and-matching-from-one-effective-field-theory-to-another.html).
- **Agreement is order by order.** Advancing a member is not "adding a term"; it is "restoring a term whose effect was previously estimated as small". The estimate and the term are the same information read twice, and a reader who adds terms without updating the estimate has lost the error bar.
- **Agreement is transitive only within the claimed order.** Two members that both agree with a third to order $k$ need not agree with each other to order $k+1$. The relation is an approximation, and approximations do not compose for free.

## The Three Regimes of an Operator

**The degree of an operator, read against the dimension of the base space, sorts the list into three regimes, and the sort is what gives the family its direction.**

| regime | what it does as the label is lowered | can it be cut |
|---|---|---|
| below the marginal degree | grows | no: relevant operators cannot be dropped at any order |
| at the marginal degree | stationary | no: marginal operators are unsuppressed and their coefficients must be measured |
| above the marginal degree | shrinks | yes: irrelevant operators are cut with a controlled error |

**The sort is a sort of the list and not of the physics.** An irrelevant operator is not "unphysical"; it is an operator whose effect at the label in use is smaller than the error being quoted. Raising the label makes it relevant and it must be restored. This is why the family is a family and not a hierarchy of truths.

**The corpus's own truncations sit at the marginal degree, and the reason is stated in [Ostrogradsky](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html).** A rung stops at two derivatives because the third derivative's operator is irrelevant at the rung's label and would be restored only at a label the corpus does not use. [Power Counting on a Frame](power-counting-on-a-frame.html) states the degrees that make the sort computable.

## Choosing the Label

**Selecting a member is a two-sided decision, and both sides are constraints.**

- **From below.** The label must be high enough that the cut operators are irrelevant *for the observables of interest* — not for all observables, and not in general. An operator cut for being small at one kinematics may be large at another.
- **From above.** The label must be low enough that the retained marginal coefficients are measurable, or at least that their number does not exceed what the application can supply.

**The interval between the two is the domain in which the method is useful.** When the interval is empty — when the label needed for accuracy retains more coefficients than can be measured — the application has no valid member at that location, and the remedy is not a better calculation. It is a different member, or a different grading, or a different method. The boundaries of §*The Three in One Table* name the third response.

**The corpus states the same squeeze in its own terms at the vacuum restructuring.** [Matching at $M_{\mathrm{VR}}$](matching-at-m-c.html) fixes four quantities at one label; the count of conditions there is the "from above" constraint, and the requirement that the matching reproduce the low-energy numbers is the "from below" constraint.

## The Two Constructions of a Member

**A member of the family is reached by one of two routes, and the corpus uses both.**

| route | what it starts from | what it produces | the cost |
|---|---|---|---|
| top-down | a parent theory whose fields and couplings are known | the coefficients, computed order by order | the parent must be known and calculable |
| bottom-up | the symmetries and the field content alone | the list, with every coefficient measured | one measurement per coefficient, at one label |

**The bottom-up route is licensed by the theorem of the previous section.** The list is the symmetries', so nothing is missing from it except the numbers; a reader who writes the most general density and fits it to data is not guessing at the parent, and is not obliged to name one. What the route cannot do is predict a coefficient, and the count of coefficients is therefore the count of measurements the application must supply.

**The top-down route is [integrating out and matching](integrating-out-and-matching-from-one-effective-field-theory-to-another.html) performed in that order.** It produces a number with a reason attached, and it is available only when a parent is. The two routes meet on the same member, and where they meet they must agree: a coefficient that no parent can produce is evidence that the parent is incomplete or that the measurement is wrong, and a coefficient that the data rejects is evidence that the parent is not the right one. The agreement is a check of both, and it is the strongest check the corpus has.

**Neither route is more fundamental, and the difference is what each can be asked.** A reader who wants a number asks the bottom-up route and pays a measurement. A reader who wants the origin of a number asks the top-down route and pays a parent. [Term Selection](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html) is the article that says which coefficients either route must supply, for a stated accuracy.

## The Two Traps

**The first trap is a truncation that is not closed under lowering the degree.** If an operator of degree $d$ is retained, every operator of lower degree permitted by the same symmetry must be retained. A list that keeps a high-degree operator and drops a lower-degree one of the same symmetry class is not a member of the family, and its error estimate is meaningless. The check is a sort of the retained list, and it is trivial to perform.

**The second trap is a coefficient attributed to the wrong label.** A number measured at one label, inserted into a density written at another, is wrong by the running — and the error is finite, not small. The count of coefficients and the count of measurements must be made at the *same* label; the running of [Integrating Out, Matching and the Dictionary](integrating-out-and-matching-from-one-effective-field-theory-to-another.html) is what moves between them.

## What the Method Is Not

**It is not a derivation of the quantisation.** The promotion is a postulate. [The Lagrangian and the Second Quantisation](the-lagrangian-and-the-second-quantisation.html) states it and stops; this section begins after it, and no article below re-derives it.

**It is not a derivation of any particular theory.** The algebra's compact part is $\mathrm{U}(2)$ of dimension four with a two-dimensional module, and the strong and electroweak groups sit outside it. The method runs on whatever density stage $0$ collects. When that density is the Standard Model's, the method is the Standard Model's perturbation theory and the corpus is transcribing; [The Quantisation Hub](the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html) is the ledger of that import.

**It is not exact as a whole.** Stage $2$ is exact and each order is exact; the sum is not. The three boundaries of this section state it with the repair attached, where one exists.

**It is not the only route.** A lattice evaluates the same integral without expanding. The method's claim is not that every question is answered by diagrams; it is that the questions it answers, it answers in one fixed order, with the errors of truncation located.

## The First Boundary: The Quadratic Part Is Not Invertible

**Three places, one per section, and the first is the free theory's own.** A gauge field's quadratic kernel has a zero eigenvalue, and the zero mode is the orbit.** For the connection, the unfixed kernel is $p^{2}\delta_{\imath\jmath}-p_{\imath}p_{\jmath}$, and it annihilates the momentum itself,

$$
\bigl(p^{2}\delta_{\imath\jmath}-p_{\imath}p_{\jmath}\bigr)p_{\jmath}=p^{2}p_{\imath}-p_{\imath}p^{2}=0 ,
$$

so there is no inverse and no propagator. The statement is not numerical: the kernel's spectrum is $\{p^{2},p^{2},0\}$ exactly, since $p^{2}p_{\imath}-p_{\imath}(p\cdot p)=0$ identically, so $p$ is a zero eigenvector for every momentum and the zero is not a coincidence of rounding. Adding $M^{2}\delta_{\imath\jmath}$ moves that eigenvalue to $M^{2}$ and leaves the other two at $p^{2}+M^{2}$, so the deformed kernel is invertible and its smallest eigenvalue is $M^{2}$. The zero mode is the orbit of the local symmetry seen at the level of the free theory.

**The repair is a fixing condition, and the price is two new sectors.** Adding $-\frac{1}{2\zeta}(\partial\cdot A)^{2}$ makes the kernel invertible, and the Faddeev–Popov identity supplies the ghost determinant that keeps unitarity. The resulting propagator is the $R_{\xi}$ family,

$$
\frac{P}{\Pi-M^{2}}+\frac{\zeta L}{\Pi-\zeta M^{2}},
$$

with $\zeta=1$ the Feynman–'t Hooft choice, $\zeta=0$ the Landau choice and $\zeta\to\infty$ the Proca propagator. [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html) states the three and the $\zeta$-pole that the Goldstone and the ghost share; [The Connection Path Integral](the-connection-path-integral-in-biquaternionic-form.html) states the identity; [BRST Symmetry](brst-symmetry-in-biquaternionic-form.html) states why the ghost's minus sign preserves unitarity.

**The boundary is structural and it is not the algebra's.** The kernel is singular because the density is invariant under a local transformation, and that invariance is a property of any transcription. What the algebra adds is the axis of the deformation, not the existence of the zero mode.

| the parameter | the propagator | what it is |
|---|---|---|
| $\zeta=1$ | $\delta_{\imath\jmath}/(\Pi-M^{2})$ | Feynman–'t Hooft, the pole at the physical mass |
| $\zeta=0$ | $P/(\Pi-M^{2})$ | Landau, the transverse part alone |
| $\zeta\to\infty$ | the Proca form | the unitary gauge, the Goldstones removed |

## The Second Boundary: The Series Is Asymptotic

**The expansion in the coupling has zero radius of convergence, and the reason is the growth of the coefficients.** The standard illustration is the integral $\int_{-\infty}^{\infty}\mathrm{d}x\,\exp\bigl(-\tfrac12x^{2}-\lambda x^{4}\bigr)$, whose expansion in $\lambda$ has coefficients $a_{k}=(-1)^{k}(4k-1)!!\sqrt{2\pi}/k!$ growing factorially. Computing them in logarithms to one hundred orders gave $\lvert a_{k}\rvert^{1/k}$ equal to $49.49$, $106.12$, $279.78$ and $571.92$ at $k=10,20,50,100$ — rising like $\frac{16k}{e}$ — so the radius is zero: the coefficients outrun any exponential.

**The consequence is visible in one number.** At $\lambda=0.1$ the exact integral is $2.1497$ and the series' terms are $-0.752$, $1.316$, $-4.343$ and $21.17$, so the partial sums run $1.7546$, $3.0706$, $-1.2721$ and $19.8987$. They do not approach the answer; they leave it, and continue to leave it. A fixed-order truncation is therefore an approximation whose error falls until an optimal order and then grows, and the optimal order is not known without a non-perturbative estimate.

**The honest statement, in one sentence.** The method computes each order exactly and never computes the sum exactly. That is the same sentence as the corpus's general statement about the method, and it is the one a reader should be able to repeat.

**What is not a failure.** The per-order exactness is real: the coefficient at order $n$ is right, and it is right for all $n$ that anyone computes. The series' divergence is a statement about the limit and not about any term.

## The Third Boundary: Strong Coupling

**The expansion parameter is the coupling, so a coupling of order one ends the method.** When $g\gtrsim1$ the terms of the series do not fall, the optimal truncation is at order zero, and the diagrams say nothing. The failure is not a lack of ingenuity; it is the statement that the series was organised by a parameter that is not small.

**Four classes of physics are invisible order by order, and each has a name.** Confinement: the potential between two charges grows with separation, which no finite set of exchanged gluons produces. Chiral symmetry breaking: the pseudoscalar octet's masslessness in the chiral limit is a property of the vacuum and not of any vertex. Instantons and monopoles: solutions of the classical equation that are not connected to the perturbative vacuum and therefore appear in no Taylor coefficient. Phase transitions: a non-analyticity in a parameter, which a power series cannot represent.

**The corpus's position is that these are cited and not derived.** [Hadron Structure from QCD](hadron-structure-from-qcd-the-bound-state-problem.html) states the bound-state gap; [The Skyrme Model and the Topological Baryon](the-skyrme-model-and-the-topological-baryon-in-biquaternionic-form.html) states the topological sector as the corpus's nearest approach to a non-perturbative object; and the strong sector's numbers in the corpus are transcriptions.

**The boundary is the method's, not the algebra's.** Nothing in $\mathbb B$ makes a coupling large or small; the coupling is a coefficient in a density, and the density is physics.

## The Three in One Table

| failure | the symptom | the repair, or the regime | the article that owns it |
|---|---|---|---|
| the quadratic part is not invertible | the kernel has a zero eigenvalue on the orbit | gauge fixing and ghosts; the $R_{\xi}$ family | [$R_{\xi}$](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html) |
| the series is asymptotic | coefficients grow factorially; zero radius | truncate at the optimal order; the error there is of the order of the first omitted term | this article's section on the second failure |
| the coupling is large | the expansion parameter is of order one | a different method; diagrams say nothing | [hadron structure](hadron-structure-from-qcd-the-bound-state-problem.html) |

**The three are independent, and a computation can meet two at once.** QCD at low momentum meets the third and, through its bound states, the third's consequences; QED meets only the second at accessible energies — with a series that is asymptotic like every series in this method — and never the first or the third.

## What the Three Have in Common

**Each is a property of the method and none is a property of the algebra.** That is the article's close and the section's. The zero mode, the factorial growth and the large coupling would be there in any transcription of the same integral, because they are properties of the integral. What the algebra changes is where each one is *read*: the zero mode is the orbit in $\mathbb B_\Phi$, and the coupling is a coefficient in a density built from the corpus's pairings.

**The algebra supplies the grading of the operators, and it does not supply the label.** The degrees are read from the biquaternion structure: the corpus's carriers have dimensions $1$, $2$ and $3$, so the monomials built from them have degrees the algebra fixes. What the algebra does not supply is where the list stops — that is a choice of the application, made against a measurement, and it is the one thing in the family that no derivation produces.

**The ledger, therefore, is not a scoreboard of successes and failures.** It is a list of what each stage reads and what it does not. A reader who wants the corpus's honest position on the method reads this article with the four stages' articles and with §*The Family and Its Label*, and the position is: four stages, one exact inversion, one asymptotic series, three located boundaries, one operation that is not a boundary, and no claim that any of it is derived from $\mathbb B$.

## Summary

**A situation begins with a truncated action, and from that truncation the method returns diagrams in four stages, with stage $0$ supplying the input.** Stage $0$ writes the density cut at a stated degree and groups it into a quadratic part and a polynomial part; what is cut is cut at that degree and its size is stated with it. Stage $1$ defines the generating functional, from whose derivatives every correlator comes. Stage $2$ inverts the quadratic part exactly, and the inverse is the propagator. Stage $3$ expands the polynomial part in the coupling: one monomial is one vertex, and Wick's theorem pairs the fields. Stage $4$ collects the terms into diagrams, reads them by four rules, and turns a correlator into an $S$-matrix element by amputation and the mass shell.

**The name is composite.** Perturbative quantum field theory is the framework, the Feynman–Dyson series is the series, path-integral perturbation theory is the route, and the Feynman diagram expansion is the output. The loop expansion regroups the same diagrams by the action quantum; it is not a second expansion.

**The input is an effective Lagrangian, and the method is the effective field theory built on it.** The cutoff, the Wilson coefficient, the power counting and the ratio $Q/\Lambda$ rename the label, the coefficient, the degree and the small parameter, and no stage changes under the rename. What the name adds is the decision the stages do not contain: which terms to keep for a stated accuracy, made once at stage $0$ and never revisited.

**The order is the content.** The split is by field degree and the expansion is by coupling, so a quartic is one vertex at order $\lambda$. What is cut is cut at a stated degree and carries a stated error.

**The input is a family read at a stated member.** The label is part of the definition; the coefficients depend on the label; and "the same theory at the next order" is an agreement on observables, order by order. The three regimes of an operator give the family its direction: relevant operators cannot be cut, marginal ones must be measured, irrelevant ones are cut with a controlled error. The label is chosen by a two-sided squeeze, and the interval between the two sides is the method's domain of usefulness.

**Two traps: a list not closed under lowering the degree, and a coefficient attributed to the wrong label.** Both are checkable before any integral is evaluated.

**The family is an effective field theory, and the name carries the theorem that licenses it.** The most general density consistent with the symmetries reproduces any parent's low-energy limit, the parent entering only through the coefficients. The label is the cutoff and not a regularisation, and the density is not renormalisable in the old sense: the tower is the price of the label and not a defect of the construction. A member is reached from above or from below, the two routes must agree where both exist, and neither is more fundamental than the other.

**The method stops being an approximation in three places, and each has a location and, where one exists, a repair.** The quadratic kernel may be singular on the orbit, and fixing plus ghosts repairs it. The series may diverge factorially, and there is no repair beyond truncation with a stated error. The coupling may be large, and then the method has nothing to say. **Renormalisation is not among them**: it is an operation the method performs — define, fix, evolve — and its failure mode is an arithmetic error, not a limit.

**Two of the three were illustrated with a computation.** The kernel's zero mode is exact rather than numerical — its spectrum is $\{p^{2},p^{2},0\}$ because $Kp=0$ identically, and the deformation moves the zero to $M^{2}$; and the toy series' coefficients had $\lvert a_{k}\rvert^{1/k}$ rising to $571.92$ at $k=100$, with partial sums that left the exact value $2.1497$.

**All three are properties of the method and not of the algebra.** The corpus's contribution is to read each one in its own terms and to cite the article that owns the repair, and that is what this section claims and no more.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L$, $S$ | the density and the action, $S=\int\mathrm{d}^{4}r\,\mathcal L$ |
| $\mathcal L_{2}$, $\mathcal L_{\ge3}$ | the quadratic part and the rest; the grouping is exact |
| $Z[J]$ | the generating functional with source $J$ |
| $\theta_{\mathrm{act}}$ | the action angle, $\frac{2\pi}{h}\mathrm{Re}\,S$ |
| $W$, $\Delta=W^{-1}$ | the quadratic operator and its inverse, the propagator |
| $S_{\mathrm{int}}$ | $\int\mathcal L_{\ge3}$, the interaction |
| $\mathcal M(\tilde Q_{\Phi})$ | the mass-shell operator, $N(\tilde Q_{\Phi})+m^{2}c^{2}$ |
| $h$, $\nu_m$ | the action quantum and the mass wave number, $\nu_m=\frac{mc}{h}$ |
| $\Lambda$ | the truncation label: the scale at which the family is read, the cutoff |
| $d_i$ | the degree of the operator $\mathcal O_i$ |
| $d_{\max}(\Lambda)$ | the highest degree retained at the label $\Lambda$ |
| $g_i(\Lambda)$ | the coefficient of $\mathcal O_i$ at the label $\Lambda$, the Wilson coefficient |
| $\mathcal O_i[\Xi]$ | an operator built from the fields and their derivatives |
| $\zeta$ | the gauge-fixing parameter, $\xi$ in the older literature |
| $M$, $\Pi$ | the mass and the positive momentum invariant of the $R_{\xi}$ propagator |
| $P$, $L$ | the transverse and longitudinal projectors |
| $a_{k}$ | the $k$-th coefficient of the toy integral's expansion |
| $g$ | a coupling, the expansion parameter |

## Further Reading

- [The Action as Input: The Quadratic Part, the Interaction Part, and the Truncation](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html), stage $0$, and the sense in which only the sum is physical.
- [The Feynman Rules and the Diagram Expansion: From the Gaussian to the Amputated Amplitude](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html), stages $1$ and $2$, and the inversion that defines the propagator.
- [The Feynman Rules and the Diagram Expansion: From the Gaussian to the Amputated Amplitude](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html), stage $3$, and the counting that makes one monomial one vertex.
- [The Feynman Rules and the Diagram Expansion: Propagators, Vertices, Loops and Symmetry Factors](the-feynman-rules-and-the-diagram-expansion-propagators-vertices-loops-and-symmetry-factors.html), stage $4$, and the four reading instructions.
- [Three Diagrams of the Primordial Model: The Kaon, the Proton Chain and a Gluon Exchange](three-diagrams-of-the-primordial-model-the-kaon-the-proton-chain-and-a-gluon-exchange.html), the method's diagrams drawn in the corpus's own strong sector.
- [Fixing the Representative in the Electroweak Theory: $R_{\xi}$ Conditions, Ghosts and the Goldstone Equivalence Theorem](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), the first boundary and its repair.
- [The Connection Path Integral in Biquaternionic Form](the-connection-path-integral-in-biquaternionic-form.html), the Faddeev–Popov identity and the ghost determinant.
- [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html), why the ghost's sign preserves unitarity.
- [Hadron Structure from QCD: The Bound-State Problem](hadron-structure-from-qcd-the-bound-state-problem.html), the third boundary in the corpus's own strong sector.
- [Power Counting on a Frame](power-counting-on-a-frame.html), the degrees that make the sort of the family computable.
- [Ostrogradsky, or Why No Rung Goes Past Two Derivatives](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html), the corpus's rungs as truncations.
- [Matching at $M_{\mathrm{VR}}$: Four Quantities Cross, and Every Mass Comes from the Vacuum That Made It](matching-at-m-c.html), the two-sided squeeze worked at the corpus's own threshold.
- [Integrating Out, Matching and the Dictionary: From One Member of the Family to Another](integrating-out-and-matching-from-one-effective-field-theory-to-another.html), the three operations between members and the condition under which a transcription of this corpus is a rewriting.
- [The Lagrangian and the Second Quantisation: From the Action to the Commutator](the-lagrangian-and-the-second-quantisation.html), the postulate this section imports.
- [Five Steps from a Lagrangian to Fluid Equations](five-steps-from-a-lagrangian-to-fluid-equations.html), the classical counterpart, from which this section takes its shape.
