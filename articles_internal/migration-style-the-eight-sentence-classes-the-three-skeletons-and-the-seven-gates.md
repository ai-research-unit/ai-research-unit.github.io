# __Migration Style: The Eight Sentence Classes, the Three Skeletons and the Seven Gates__

## Status

Internal working note, 2026-12-05. Companion to [Migration Standard](migration-standard-approximations.html) and [Migration Primordial](migration-primordial-approximations.html), which move articles between places; this note moves prose between kinds. The two are independent: a file can keep its address and change its prose, and a file can be re-parented and keep its prose.

**Not applied.** No article has been migrated under this style. The note is a specification and a measurement, and its claims are checkable against any single article without touching the corpus.

**Not in a menu.** The note is reachable by URL and by the notes that cite it, as the two migration notes are; placement of a specification is not itself a specification.

**Scope.** Every article of `articles_physics`, `articles_maths`, `articles_internal` and `articles_external`. The style is about the relation between a sentence and its object, so it is indifferent to subject matter, to length, and to whether the article is a derivation, a chart or a ledger.

**The claim in one sentence.** An article's prose is accounting when its sentences are about the article, the corpus, the block or the reader, and physics when its sentences are about a density, a phase, a stress, a rank or a number; the migration is a classification, and classification is a decision procedure, not a taste.

**What the style does not touch.** The logic, the equations, the honesty sections, the scope exclusions, the transcription labels and the non-uniqueness statements. Those are content. The style relocates them; it never removes them, and a note that removes them has broken the style rather than applied it.

## The One Test

A sentence is classified by deleting it and asking what happens to the article's content.

$$
\text{class}(s)=
\begin{cases}
P & \text{if deleting } s \text{ removes no claim about an object},\\
I & \text{if } s \text{ counts articles, blocks or slots of the corpus},\\
H & \text{if the subject of } s \text{ is a reader, an expectation or a surprise},\\
N & \text{if } s \text{ fixes a symbol and carries no claim},\\
A & \text{if } s \text{ names what the action does not supply},\\
L & \text{if } s \text{ names where a statement stops holding},\\
Q & \text{if } s \text{ names a number or an exact identity},\\
M & \text{otherwise}.
\end{cases}
$$

**The order of the cases is load-bearing.** The predicates are not exclusive: "the two-fluid model is the scalar column, and a reader who expects one fluid per spin will not find it" is both $H$ and $A$. The procedure is a chain of tests with a catch-all, so it assigns one class to every sentence — it is total — and the first matching case wins, so overlapping sentences are resolved by position in the chain and not by argument. A migration that reorders the cases changes verdicts on the overlaps; the chain above puts the accounting tests before the content tests, which is what makes the deletion test decisive.

**The catch-all is $M$, and it is the only class that can carry an article.** An article whose sentences are all $P$, $I$, $H$, $N$ and $A$ has no mechanism, and no quantity to state it with; it is a placement note wearing an article's title. The diagnostic is the count of $M$ sentences, and the count of $Q$ sentences is the check on the $M$ ones: a mechanism with no number is a paragraph.

## The Four Dispositions

Triage assigns one disposition to each article before any sentence is touched. The dispositions are the four ways an article can fail to be one mechanism.

| Disposition | The test | The action | The file afterwards |
|---|---|---|---|
| **rewrite** | the article states one identifiable mechanism | phases F2 to F6 on it | keeps its address, keeps its equations, changes its prose |
| **merge** | two articles derive the same mechanism | the stronger absorbs the other's unique sentences | one stays, the other is archived and its links re-pointed |
| **ledger** | the article's content is counts, status, audit or roadmap | its sentences are poured into the category's ledger | the article leaves; the ledger gains a table |
| **leave** | the article is already $M$-dominant, or is a table, an inventory or a notation reference | nothing | the disposition and its reason are recorded |

**"Leave" is a decision and needs its reason written down.** A table of symbols is $N$ by construction and is not defective; an article of evaluated displays is $Q$-dominant and is not defective. Without the recorded reason, the next pass re-triages the same article and calls it a defect.

**"Merge" is decided by the spec line, not by the title.** Two articles about vorticity may carry different mechanisms, and two articles with unrelated titles may carry one. The test is the mechanism field of the spec line, compared as a phrase: same object, same operation, same output.

## The Three Skeletons

The skeleton is chosen by disposition **rewrite** and by nothing else. Blocks are content-typed; a block with nothing to put in it is deleted, and a missing block is a finding, not a gap to fill with prose.

| Skeleton | For | Blocks, in order |
|---|---|---|
| **Derivation** | an article that produces an equation or a result | the claim with its display · the mechanism in three to five sentences · the one step that makes it credible · the magnitude or exact identity · where it fails · what would falsify it · what is assumed and what is derived · notation |
| **Object** | an article that states a chart, an algebra or a set of definitions | the claim with its display · what the object is · what it costs · the loci where it fails · what it does not claim · what is assumed and what is derived · notation |
| **Ledger** | the single inventory of a category | status · the table of what exists · what changed and when · the open questions |

**Three rules hold for every skeleton.** The claim and its display come before any prose about the article. The failure block sits in the middle of the article and is never deferred to the summary. Notation is one block at the end and may be a link instead of a restatement.

**The blocks that do not survive any skeleton** are *Position*, *What This Article Adds and What It Relabels*, *The Programme*, the roadmap paragraph, and every sentence of the form "this article states". Placement is the menu's; the addition ledger is the corpus's and belongs in one place; a roadmap is a promise, and the skeleton states the itinerary instead.

**The honesty blocks survive and are renamed.** *What Is Established and What Is Interpretation*, *What the Article Does Not Claim* and the transcription sentences are class $A$ and $L$; they are the skeleton's *what is assumed* block. A reader who deletes them as provenance has removed the only place where the article says which of its statements the action supplies and which it imports.

## The Eight Classes, and What Each Becomes

The table is the whole of the style, and its rows stand in the chain's order. The last column is the destination, and there are only four: a block of the article, the notation block, the category ledger, or nothing.

| Class | Signature | Becomes |
|---|---|---|
| $P$ | "**Position.** A methodological article of the generalities group, beside ..." | deleted |
| $I$ | "the first of the twenty-six that read the one element" | moved to the ledger; the article names the object instead |
| $H$ | "a reader who expects one spin fluid per field will find ..." | converted: the frame goes, the fact stays as an $M$ or $A$ sentence |
| $N$ | "the corpus writes $\digamma_{\mathrm{dis}}$" | moves to notation, one occurrence |
| $A$ | "the temperature is supplied, not derived" | moves to the *what is assumed* block |
| $L$ | "at $\nu_m=0$ the word has no value" | moves to the failure block |
| $Q$ | "$0.4472\,c$", "$\varepsilon_{\mathrm{den}}-3p=4V-\sum\dot\Xi^{2}$" | stays; one per block at least |
| $M$ | "the density is the field's own scale" | stays; it is the article |

**$H$ is the class that is never simply deleted, and the reason is that $H$ carries facts.** "A reader who expects one spin fluid per field will find one per choice of three" states underdetermination, which is a property of the equations: the field equation does not fix the conserved density, the Gordon split, or the spin transport. The rewrite is mechanical — drop "a reader who expects", name the three things the equation does not fix — and the sentence changes from $H$ to $A$ without losing a word of content.

**$I$ is the class that costs the corpus its worst defects, and the reason is that a count is a function of the corpus and the corpus moves.** One fluid article published *thirty-five* in its introduction, *twenty-six* and then *twenty-five* in the same paragraph, and *thirty-six* in its summary, against a menu that enumerates the same block at eight, nine and nineteen; and the thermodynamics ledger publishes its own disagreement, twenty-two rows against a section of twenty. The repair is structural: the count lives in the ledger, and the article says what the object is.

**$P$ is the only class whose destination is nothing, and $P$ is also the smallest.** Most of what reads as placement is $I$ or $H$ when it is examined, which is why the style forbids deleting a sentence on its tone: the class decides the destination, not the register.

## One Worked Example

An opening paragraph, as written, and the same paragraph after classification. The article is [The Vorticity Form and the Irrotational Condition](../articles_physics/the-vorticity-form-and-the-irrotational-condition.html), and the sentences are quoted in the order they stand.

| As written | Class | What it becomes |
|---|---|---|
| "Irrotationality is not an assumption about how fluids behave; it is the statement that three components of the velocity are one datum." | $M$ | stays; it opens the paragraph |
| "A flow whose curl vanishes is the gradient of a scalar, so its three velocity components are the three derivatives of one function." | $M$ | stays |
| "A flow whose curl does not vanish carries two further numbers at each point, and those two numbers have no place in a description that carries only a density and a potential." | $M$ | stays |
| "This article states the obstruction, states the exception, and says which curl is meant." | $P$ | deleted |
| the closing clause naming the Galilean curl as the one the algebra was built for | $M$ | promoted to a sentence of its own |

**What the rewrite adds is one sentence and no content.** The two excess components are where lift, vortex stretching and the cascade live; around a hole the potential is multivalued and its period is the circulation, free for a classical fluid and quantised at $h/m$ for a condensate; and the four-velocity's two-form and the three-velocity's curl differ by $\vec\nabla_\Phi\gamma\times\vec v$, so a flow accelerated from rest is irrotational in one reading and rotational in the other. Each of those sentences exists elsewhere in the same article as an $M$ or an $L$; the rewrite promotes them into the opening and deletes the $P$ sentence that stood in their place.

## The Seven Gates

An article passes when all seven hold, and each gate names the class it tests.

| Gate | Test | Class |
|---|---|---|
| **G1** | the claim and its display appear before any prose about the article | $M$, $Q$ |
| **G2** | every section answers one of: what acts on what, at what magnitude, where it stops, what is assumed | $M$, $Q$, $L$, $A$ |
| **G3** | no sentence has the article, the corpus, the block, the ledger or the reader as its subject | $P$, $I$, $H$ |
| **G4** | no count of articles outside the category ledger | $I$ |
| **G5** | the failure block exists and is not the summary | $L$ |
| **G6** | every number recomputed on at most a hundred elements, and agreeing with the article's own tables | $Q$ |
| **G7** | every link resolves, no truncated sentence, no merged word | mechanical |

**G3 is the gate that a reader can apply without reading the physics, and it is the one that finds the most.** It is a grammatical test on the subject of the sentence, and it needs no judgement about whether a claim is true.

**G6 is the corpus's own rule and it is a gate and not a preference.** A verification sample above the cap is a class $Q$ defect even when the number is right, because the number is not reproducible under the corpus's standard.

**G7 is the only gate that needs no judgement, and it is four searches.**

```
grep -rlnE '\*\*Position\.\*\*|What [Tt]his [Aa]rticle (Adds|Does)' <batch>    # P
grep -rlnE '[Tt]hirty-(five|six|seven|eight|nine)|the (nine|nineteen|sixteen) that' <batch>   # I
grep -rlnE 'thousand random|10\^[0-9]+ random' <batch>                    # Q
grep -rnE '[a-z]{3}\.[a-z]{2,} [a-z]' <batch>                             # truncated or merged word
```

A hit on the first two lines is a classification left undone; a hit on the third is a sample above the cap; a hit on the fourth is damage. None of the four is a matter of taste, and a batch that leaves any of them hit has not finished F4 or F5.

## The Order of a Batch

The phases run F0 to F6, and the order across articles matters for one reason that is a cost and not a taste.

| Phase | The work | The exit |
|---|---|---|
| **F0** | placement to the menu, counts to the ledger, the invariants frozen | one ledger per category, a menu that is authoritative for placement |
| **F1** | triage: one disposition and one reason per article | every article classified |
| **F2** | the spec line: object, mechanism, observable | one line per article; the mechanism noun is an object |
| **F3** | the skeleton | headers match one variant exactly |
| **F4** | the sentences: class, then destination | only $M$, $Q$, $L$, $A$, $N$ remain |
| **F5** | one quantity per block, recomputed within the cap | no block without a number, no agreement failure with the tables |
| **F6** | one-hop links, then dedupe by spec line | no duplicated mechanism, every link resolves |

**The cost argument.** A wrong skeleton applied to one article costs one rewrite; applied to a batch of $n$ costs $n$ rewrites and $n$ sets of link repairs, and the repairs are the expensive half because a merge changes addresses. So one article is piloted to all seven gates, then three articles of different types fix the block vocabulary, and only then does a batch run. The order is a statement about the price of being wrong, not about the quality of the template.

**Dedupe is the only phase that removes articles.** It runs on the spec lines of a finished batch, and it is the phase that a rewrite makes possible: an article that owns one mechanism cannot be duplicated, and the duplicates surface as two spec lines that agree.

**The count sweep runs last, once per category.** Every class $I$ sentence is collected into the ledger and deleted elsewhere, and the sweep is last because a count is only stable once the merges have stopped.

## The Measurement

The markers below are the four strings that identify the accounting classes without a reader's judgement. They are counted exactly over the physics collection and they were counted on 2026-12-05.

| Marker | Class it finds | Articles |
|---|---|---:|
| `**Position.**` | $P$ | 218 |
| "A reader who" | $H$ | 438 |
| the string "What This Article Adds" or "What This Article Does" | $P$ | 107 |
| an embedded count of the corpus's own articles | $I$ | 29 |
| **the collection** | | **1045** |

**A marker is an upper bound on the class and not the class.** "A reader who" appears in sentences that are $A$ in content and only $H$ in framing, and a sentence can be accounting with no marker at all; the reverse of that, a marker with no accounting, is also possible, since a title can carry the words without the section being placement. So the table is a diagnostic of the load and not a verdict, and the count of $M$ sentences in one article is the only measurement that decides a disposition.

**The five defects the style was written against divide three ways, and the division is the evidence that the classes are the right cut.** Two are $Q$: a verification sample of two thousand and another of twenty thousand, both above the hundred-element cap and both with correct numbers. Two are $I$: a count that disagreed with itself, with its own summary and with the menu's enumeration of the same block, and a class of stale inventory counts that was left unrepaired because it cannot be audited article by article. One is mechanical: a sentence truncated in the middle of a word, which belongs to no class. Four of the five are found by the sentence's subject or by its number, and the fifth is found only by the lint, which the style therefore keeps.

## What This Note Does Not Do

**It does not set the markdown shape of a block.** Whether a block opens with a bolded lead, a display, or a table is the house style's, and this note does not touch it.

**It does not decide the block names of any category.** The skeletons name content types, and a category maps them to its own headings; the fluid block's *The Skeleton* and *The Polar Chart* are that mapping, and they are not restated here.

**It does not propose a change to any menu, any ledger, any build file, or to the plan.** It is a specification of prose and a measurement of four markers.

**It does not claim that every article should pass all seven gates before anything else is written.** An article under construction is allowed to be $M$-dominant and $Q$-poor; the gates are the exit condition of a migration, not the entry condition of a draft.

## Further Reading

[Migration Standard: Where Each Article of the Three Standard Approximation Categories Goes](migration-standard-approximations.html).
[Migration Primordial: Dissolving the Five Approximation Categories](migration-primordial-approximations.html).
[Criterion for a Fluid Equation: One Polar Coordinate's Euler–Lagrange Equation, Not a Combination](../articles_physics/criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination.html).
[Five Steps from a Lagrangian to Fluid Equations](../articles_physics/five-steps-from-a-lagrangian-to-fluid-equations.html).
[The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html).
[The Classical Scalar Fluid](../articles_physics/the-classical-scalar-fluid-a-perfect-fluid-whose-density-is-the-energy-and-whose-flow-is-the-gradient.html).
[The Thermodynamics of a Quantum Fluid: Status of the Derivation](../articles_physics/the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.html).
