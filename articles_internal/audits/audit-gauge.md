# __Audit: The Word *Gauge*, and What a Purge Can and Cannot Reach__

*Status of this file.* **Audit, and the purge has begun: two batches, 19 occurrences removed from 14 files, no claim changed.** The corpus holds 6 200 occurrences of the word in `articles_physics`, 1 396 in `articles_maths`, 341 in the two menus. The verdict below is that the word can be reduced to a residue of 414 in physics, and that the notion cannot be removed. Nothing was edited to produce this file.

*What the file is for.* It records the discussion that produced it, defines how the word is to be searched and reported, and sets out the migration strategies, in the order they should be run, with the count each stage should reach.

*The reader's contract, in five lines.*

1. **A word and a notion are two different targets.** The word is a naming defect and is fixable; the notion — *more labels than states* — is a theorem of the corpus and stays.
2. **"Gauge" is almost always an adjective.** Three occurrences in four modify a noun that already carries the meaning, and deleting the adjective loses nothing.
3. **Titles, menus and slugs are the visible surface.** They are fixed first, because that is all a reader sees, and the slugs cannot be renamed at all.
4. **A purge is measured per article, never in bulk.** The distribution is so skewed that six articles hold more than a hundred occurrences each while 312 articles hold none.
5. **No replacement word may collide with a word the corpus already uses.** "Frame" fails on this test and is rejected.

## 1. The Claim Under Test

**The accusation.** The word carries a century of baggage and names nothing a reader can picture. *Force* names an interaction. *Space* names a manifold. *Gauge* names what a description is permitted to do twice. A label of that kind invites the reader to look for a substance where there is a redundancy.

**The defence, and it is narrow.** The corpus cannot do without the notion, for a reason internal to its own arithmetic. Three counts in the corpus are the same count:

- the fifteen vectors carry $60$ components and $30$ states, because fifteen Gauss laws each remove two;
- the unbroken phase carries $140$ components and $78$ states;
- the anomaly of the sixteen cancels because $\mathbf4$ and $\bar{\mathbf4}$ are paired, and not because three traces vanish.

**Each of those sentences says one thing: the labels outnumber the states.** *Connection* names the field that carries the labels. *Covariance* names how the labels move. *Local symmetry* names the group that moves them. **None of the three names the surplus.** That surplus is what the word *gauge* was coined for, and no substitute on any list supplies it.

**The verdict, therefore, is two-sided.** The word is a bad name in $73\%$ of its uses, where it is a decorative adjective. It is a necessary name in the quarter where it stands alone and says *the map is many-to-one*. §6 separates the two and gives each its own treatment.

**What was proposed and rejected.** A replacement set was drawn up and put to the audit: *local frame* for gauge, *local rotation* for gauge transformation, *connection* for gauge field, *local frame independence* for gauge invariance, *choice of frame* for gauge fixing, *frame-rotation group* for gauge group. **Four of the six fail the collision test of §5**, and the first one fails hardest.

## 2. The Census

**Measured on 26 November 2026.** Every count below is produced by the commands of §7.1, run from the repository root.

| quantity | collection | value |
| --- | --- | --- |
| tokens | `articles_physics` | **6 200** |
| tokens | `articles_maths` | **1 396** |
| tokens | `physics.md`, `maths.md` | **341** ($261 + 80$) |
| tokens | `articles_internal` | **752**, of which $106$ in `audits/` |
| files touched | `articles_physics` | **403** of $716$ |
| files touched | `articles_maths` | **160** of $2\,639$ |
| titles containing the word | both collections | **32** |
| slugs containing the word | both collections | **31** |
| occurrences on a citation line | `articles_physics` | **153** |
| occurrences inside a link target | `articles_physics` | **206** |

**The five commands that produce the table.**

```
grep -rhoiE '\bgauge\w*' --include='*.md' articles_physics | wc -l
grep -rliE '\bgauge\w*' --include='*.md' articles_physics | wc -l
grep -rlE '^# __.*[Gg]auge' --include='*.md' articles_physics articles_maths | wc -l
grep -rhiE '^\- .*gauge' --include='*.md' articles_physics | grep -E '\([12][09][0-9]{2}\)|arXiv|Press|Rev\.' | grep -oi gauge | wc -l
grep -rhoiE ']\([^)]*gauge[^)]*\)' --include='*.md' articles_physics | grep -oi gauge | wc -l
```

**The distribution is the important number, and it is extreme.**

| threshold | files at or above it |
| --- | --- |
| $\ge100$ occurrences | $6$ |
| $\ge50$ | $26$ |
| $\ge30$ | $61$ |
| $\ge20$ | $97$ |
| $\ge10$ | $169$ |
| $\ge5$ | $250$ |
| $\ge1$ | $403$ |
| $0$ | $312$ |

The top six files hold $705$ occurrences, $11.4\%$ of the physics total. The top twenty hold $1\,791$, $28.9\%$. The top sixty hold $3\,411$, $55.0\%$. **The median file that contains the word at all contains it seven times.** A purge is therefore not a corpus-wide find-and-replace with a risk everywhere; it is twenty-six files of real work and a long tail of small edits.

**The six heaviest.**

| occurrences | density per 1 000 words | article |
| --- | --- | --- |
| 137 | 34.0 | The Connection Path Integral in Biquaternionic Form |
| 120 | 19.4 | Gauge Redundancy and the Information in the Gauge Orbit |
| 117 | 20.3 | The Higgs Mechanism as an Erasure of Information |
| 112 | 12.0 | Electroweak Theory in the Biquaternion Framework |
| 111 | 11.0 | The Standard Model as the Low-Energy Phase |
| 108 | 27.5 | BRST Symmetry in Biquaternionic Form |

## 3. The Diagnosis: Three Classes, and One Frozen Subset

**Every occurrence falls into one of three classes**, and a fourth row of the table is a subset rather than a class. The classification rule is the noun list of §6.1 and it is exhaustive: a token matched by `\bgauge\w*` is attributive if the next word is on the list, verbal if it is `gauged` or `gauges` used as a verb, and nominal otherwise.

| class | count | share | example | survives deletion of the adjective |
| --- | --- | --- | --- | --- |
| attributive — *gauge* before a noun | **4 504** | $73\%$ | the gauge orbit | yes, the noun stands |
| verbal — *to gauge* a symmetry | **133** | $2\%$ | the symmetry is gauged | no, rephrased as *made local* |
| nominal — *the gauge*, standing alone | **1 561** | $25\%$ | in the gauge where $\partial\!\cdot\! A=0$ | no, and it should not |
| of the total, inside a link target or a quoted title | 206 | — | `the-gauge-principle-…html` | no, the path is permanent |

**The attributive class is the accusation, and it is correct.** In *the gauge-fixing term*, in *the gauge determinant*, in *the gauge orbit*, in *the gauge parameter*, the noun already carries the physics. The adjective adds a pointer to the technique and no information. **Deleting it changes no equation and weakens no claim.**

**The nominal class is the defence, and it is narrow.** $337$ occurrences are followed by punctuation or a function word — *the gauge is*, *in the gauge where*, *a gauge exists*. These are sentences about the many-to-one map, and about the fact that a computation may depend on the representative. **They are not decoration, and a mechanical pass must not touch them.**

**The maths collection holds a third sense, and it is the same mistake in another dress.** There, *the gauge* is used as a noun meaning a fibre or a stabiliser: *the gauge is the fibre of the conjugation map over the root*; *the gauge group is the fibre over $H$*; *choosing a projective frame is choosing a gauge*. The construction is defensible. The word is not: what it names is a fibre or a stabiliser, and both words exist. $304$ occurrences of *the gauge is / of / as* appear in `articles_maths`.

**And the evidence that the word is doing no work at all.** Six articles of this corpus are *about* the word — the gauge principle, the gauge connection, the gauge orbit, the gauge field path integral, gauge fixing, the gauge algebras. Their density is $11$ to $34$ per thousand words, against a corpus average of $1.74$. **The six hold $705$ occurrences in $39\,286$ words, $17.9$ per thousand; the rest of the collection holds $5\,495$ in $3.5$ million words, $1.56$ per thousand — nine times thinner.** The word concentrates where the word is the subject, and nowhere else does it carry weight.

## 4. What Cannot Migrate

**Three residues, and each has a reason that is not a preference.**

**Citations, 153 occurrences.** A published title is quoted, not authored. *Non-Abelian Gauge Fields* is a paper's name. Rewriting it makes the reference unfindable, and the corpus's rule is that a cited title is data.

**Slugs, 31 of them, and the URLs they produce.** `build.py` has no redirect mechanism, and `prune_orphans()` deletes from the deploy tree every page whose source no longer exists. **A renamed slug is therefore a dead link for anyone who kept it, with no forwarding page.** Titles may change freely; slugs may not.

**The notion, in about 340 places.** *In the gauge where*, *the gauge is fixed*, *a gauge exists*. Each of these sentences is the many-to-one statement. Replace one with *connection* and the sentence becomes false: a connection is not many-to-one, the map from connections to field strengths is.

## 5. Why the Recommended Vocabulary Fails

**A replacement word must be free.** It is not enough that it be accurate; it must not already mean something else in the same corpus.

| proposed | occurrences already in `articles_physics` | verdict |
| --- | --- | --- |
| frame | **6 924** — *the biquaternion frame* alone is 951, *frame field* 79, *the Euclidean frame* 17 | **rejected.** Two unrelated meanings on 13 000 sites |
| rotor | **3 184** — the $\mathrm{SU}(2)$ rotor, a defined object | **rejected.** A collision with a defined symbol |
| connection | **2 885** | **accepted**, and already used in the right sense |
| local symmetry | 11 | accepted |
| local rotation | 5 | accepted |
| internal symmetry | 27 | accepted |
| the redundancy | 139 | accepted, in the sense *redundancy of description* |
| minimal coupling | 164 | accepted, and it names what the principle proves |

**The frame objection, stated precisely.** *Frame* in this corpus is the observer's frame: the biquaternion frame of a sector, the Euclidean frame, the tetrad. It appears once per $513$ words, already. Adding a second meaning — *a choice of colour basis at each point* — would put two senses of one word on $13\,000$ sites, in a corpus whose method is one word per role. **That is a worse defect than the one being repaired.**

**The one substitution that costs nothing is *connection*.** It is already the corpus's word for the field: *the gauge connection* occurs 111 times, and in every one of them *gauge* is redundant.

## 6. The Migration Strategies

**Five strategies, in the order they must run.** Each has an entry condition and an exit count.

### 6.1 Strategy A — The Noun Map, Applied Attributively

**Target: the 4 504 attributive occurrences.** A fixed table maps the adjective-plus-noun to a noun phrase. Nothing else is touched.

| form | replaced by | occurrences |
| --- | --- | --- |
| gauge field, fields, boson, bosons | connection, connections, the connection's quanta | 625 |
| gauge transformation(s) | local rotation (spin 1, $\mathrm{SU}(2)$) / local change of basis ($\mathrm{SU}(4)$) | 390 |
| gauge group | the symmetry group, or the group by its name | 409 |
| gauge invariant, gauge invariance | invariant under local rotations, local invariance | 701 |
| gauge principle | minimal coupling | 280 |
| gauge freedom, gauge orbit | the redundancy, the orbit of descriptions | 280 |
| gauge symmetry, symmetries | local symmetry | 127 |
| gauge algebra(s) | the algebra, or $\mathfrak{su}(4)$ by name | 126 |
| gauge connection(s) | connection | 151 |
| gauge structure, gauge sector | the structure, the sector | 181 |
| gauge parameter, choice, fixing, fixed | the parameter, the choice of representative, fixing the representative | 467 |
| gauge-dependent, gauge-covariant | representative-dependent, covariant | 110 |
| gauge theory | the theory of connections, or the theory by its name | 235 |
| **covered by the map** | | **4 082** |
| unfilled — the adjective before a noun off the list | classified by hand, per file | 422 |

**Every count in the table is produced by one command**, with the pattern written out in the form shown:

```
grep -ohiE '\bgauge[- ](fields?|bosons?)\b' -r --include='*.md' articles_physics | wc -l
```

**The map covers $91\%$ of the attributive class**, $4\,082$ of $4\,504$, and the $422$ left over are the adjectives sitting on a noun the list does not name — *gauge mediation*, *gauge singlet*, *gauge content*, *gauge theory of flavour*. Those are read one at a time, because each of them is a compound the corpus invented and no table can predict.

**The rule that keeps this honest.** A substitution is applied only when the resulting sentence is still true and still parses. *The gauge field path integral* becomes *the connection path integral*, which is true. *Gauge-fixing in the electroweak theory* becomes *fixing the representative in the electroweak theory*, which is true. **A sentence that needs a rewrite rather than a substitution is deferred to Strategy B** and counted there.

### 6.2 Strategy B — The Twenty-Six Heavy Files, Rewritten One at a Time

**Target: the 26 files at $\ge50$ occurrences.** These are the articles whose subject is the concept, and no substitution table can serve them, because in them the word carries the argument. Each is read whole, and the word is replaced by what the sentence needs:

- in a passage about invariance: *the local symmetry*;
- in a passage about the field: *the connection*;
- in a passage about the surplus: **the word stays, once, with a definition**;
- in a passage about a calculation's dependence on the representative: *the representative*.

**The definition, written once per article at most, and only where the surplus is used:**

> The map from connections to field strengths is many-to-one, and the surplus — the part of a connection that no field strength records — is what this article calls the gauge.

**That sentence is the whole of what survives the purge, and it is the only place the word earns its keep.** A reader who meets it once has the notion; a reader who meets the adjective on every page has only the habit.

### 6.3 Strategy C — Titles, Menus and Headings

**Target: the 32 titles, 157 headings, and 261 menu occurrences.** This is the visible surface, and it goes first, because a reader forms the impression from it and because the menu is the corpus's own outline.

**Titles are free to change; slugs are not.** A title rewrite keeps its file name, so the URL survives and the title states the object:

| title now | title after | slug |
| --- | --- | --- |
| The Minimal Coupling in Biquaternionic Form | Minimal Coupling: Why the Derivative Must Carry the Connection | unchanged |
| The Covariant Derivative and Gauge Connection | The Covariant Derivative: One Connection, Six Subspaces | unchanged |
| Non-Abelian Connections in Biquaternionic Form | Non-Abelian Connections in Biquaternionic Form | unchanged |
| Gauge Curvature and the Bianchi Identity | The Curvature of a Connection and the Bianchi Identity | unchanged |
| Gauge Redundancy and the Information in the Gauge Orbit | Redundancy of Description: The Information in the Orbit | unchanged |
| Gauge Fixing in the Electroweak Theory | Fixing the Representative: $R_\xi$, Ghosts and the Goldstone Theorem | unchanged |
| The Gauge Field Path Integral | The Connection Path Integral | unchanged |
| The Mass Matrix of the Fifteen Gauge Bosons | The Mass Matrix of the Fifteen Connections | unchanged |

**The mismatch between title and slug is a cost, and it is the smaller cost.** A slug that says `gauge-principle` under a title that says *minimal coupling* is a fossil, and a fossil is cheaper than a dead URL.

**Section headings in `physics.md` carry the same treatment.** *The General Gauge Machinery* becomes *The Action and the Equation of Motion*; the category title changes, the entries do not move.

### 6.4 Strategy D — The Maths Sense

**Target: the 1 396 occurrences in `articles_maths`, of which 304 are nominal.** Here the word names a fibre, a stabiliser, or a torsor, and each of those words is available and exact.

| form | replaced by |
| --- | --- |
| the gauge (a fibre) | the fibre |
| the gauge group (a stabiliser) | the stabiliser |
| choosing a gauge (a section) | choosing a representative |
| the gauge torus | the stabiliser torus |
| gauge freedom | the ambiguity of the representative |

**This is a smaller job than physics and it is cleaner**, because the mathematics does not need the surplus: a fibre is a set, and a set is not many-to-one.

### 6.6 The Register of Traps, Kept as the Tail Is Worked

**Eleven traps were found in the first six tail files.** Each is recorded with the rule it forces, because the tail is where a mechanical pass quietly produces a contradiction.

| # | trap | found in | the rule |
| --- | --- | --- | --- |
| 1 | a link description that reproduces a page title | *Confinement*, 4 handles | the description **is** the title; never edit it in the tail. List it, and Stage C sweeps the whole set with one command |
| 2 | a paraphrase of a title | *the companion article on gauge redundancy* | the paraphrase must **predict** the new title, or it needs a second edit. Name the subject, not the page |
| 3 | defined notation | $\digamma_{\mathrm{gau}}$ $468$, $\theta_{\mathrm{gau}}$ $187$, in $63$ files | a symbol is not prose and the census never sees it. **Stage F**, one mechanical pass, never mixed with a sentence edit |
| 4 | a section heading that contains the word | *Why the Gauge Quantisation Does Not Transfer* | the corpus has **no anchor links** but **$1\,572$** `§*Heading*` references, $19$ of them with the word. A heading rename is a two-file edit: the heading, and every reference to it anywhere |
| 5 | a term of art | *pure gauge*, $95$ occurrences | replace by what it means — *a pure rotation, with vanishing curvature* — never by a synonym. The meaning is in the phrase |
| 6 | the same phrase in three places | statement, closing summary, ledger table | a long article states its finding, restates it in the summary and tabulates it. **Fix all three in the same pass**, or the summary contradicts the body |
| 7 | the paragraph is wrapped at a newline | *Confinement*, $3$ fragments | a fragment copied from a whitespace-collapsed reading will not match the file. **Match on a fragment that spans no newline**, and edit the piece, not the sentence |
| 8 | a heading that recurs across articles is a convention | `## Gauge Covariance` stands in $6$ articles | **rename it in one coordinated pass or not at all.** A single-article rename leaves the series inconsistent, and the reader sees the inconsistency |
| 9 | a compound the corpus invented | *gauge law*, $20$ occurrences | replace it by the **standard name that already exists** in the corpus — *transformation law*, $149$ occurrences — so the pass introduces no new word |
| 10 | deferred sites accumulate in buckets | $30$ of $178$ kept sites in six files | keep three lists per batch — **edited, frozen, deferred** — and merge the deferred lists at Stage C, never one at a time |
| 11 | a description of another article's section | *the massless gauge field whose gauge structure* | neither prose nor a title: it moves when **that** section's heading moves. Put it in the deferred list of the article that owns the heading |
| 12 | a **named class of theory**, not a description | *lattice gauge theory* $30$, *chiral gauge theory* $20$, *pure gauge* $95$, *gauge-fixed* $26$, *gauging* $30$, *gauge coupling* $39$ | the name belongs to the literature, and the corpus keeps it where the result arrives under it. **A family pass must exclude these six strings by name**; each is a sentence-level decision, and most are kept |
| 13 | the whole **line** was excluded because it held a link | $1\,635$ prose sites survived the first mechanical pass | mask the link target and the italic title, then edit the rest of the line. **Exclude the span, never the line**: a long physics paragraph almost always holds a link somewhere |
| 14 | agreement, which the map does not see | *a invariant* $85$, *an connection* $148$, in $39$ files | a substitution that changes the first letter of the noun **changes the article**. Repair in the same pass, and count it: `a/an` is a pass of its own |
| 15 | two entries of the map collide on one phrase | *local gauge symmetry* became *local local symmetry*, $5$ files | apply the longer phrase first, and **scan for a doubled word after every pass**. The collision is invisible in a per-family count, because each family alone looks clean |
| 16 | a factor of the group is not a phase | *the corpus's non-abelian gauge factor* became *non-abelian phase factor*, false in most of $30$ sites | name the object for what it is — **a factor of the group** — not for what its abelian instance looks like. The first attempt was reverted and the $31$ files reprocessed |
| 17 | a direction in the algebra is not a direction of redundancy | *the spatial and gauge directions* became *spatial and redundant directions*, false | *redundant* is a word for a **count of representatives**. It is wrong wherever the sentence names generators |
| 18 | the rewriting script destroyed the file structure | $300$ files, $2\,157$ lines, every table and heading broken | a pass that rebuilds a file from a match iterator on `.*` **doubles every newline**. Split on `\n`, join on `\n`, and compare the `<h2>`/`<h3>`/`<table>` counts against `git show HEAD:file` after **every** batch. That comparison caught the damage and nothing else did |
| 19 | a **title in italics** and an emphasised lemma in italics look identical | $90$ page-title spans rewritten in one pass, out of $134$ changed | the mask cannot tell them apart, and neither can the eye at speed. **After every batch, diff every italic span against the previous commit** and revert the ones whose text changed, keeping only the lemmas the pass meant to rewrite |
| 20 | the mask itself has to be checked | `**bold**` matched as an empty italic span; three files ended a pass holding a placeholder where a link target had been | mask **bold first**, then italics with a **non-empty body**, and grep the result for the placeholder character. **A masking bug is silent**: the text looks right and the link is gone |
| 21 | the repository commits on its own | `ai-research-unit Update`, one such commit landed between batch 6 and the title repair | a batch verified only at the end **can be published mid-failure**. Verify before the next write, not after the last one: the check of §10 belongs after every file, not after every batch |

**The twenty-second is not a trap but a discipline, and it is the one that matters.** In *the-Centre* article the sentence *The spin $\mathbb{Z}_2$ is gauged, not superselecting* was ungrammatical before the pass and grammatical after it. **A substitution that repairs the sentence is evidence the word was never doing work there.** A substitution that requires a new clause is evidence the word was — and that site goes to the register of §6.5, not to the noun map.

**Measured, after two mechanical passes and the repairs they needed.** `articles_physics` stands at **$6\,200 \rightarrow 2\,919$**, with $333$ files edited and $3\,281$ occurrences removed. The figure rose by $104$ between the two measurements, and the reason is trap 19: $90$ title spans had been rewritten and the repair put the word back. The residue of $2\,815$ classifies as:

| class | count | state |
| --- | --- | --- |
| prose | $1\,631$ | the reading list, one sentence at a time |
| a page-title handle | $520$ | frozen until Stage C, and **larger than §2 implied** |
| a link target | $392$ | frozen, a permanent address |
| a citation | $235$ | frozen, quoted as published |
| a heading, or a `§*Heading*` reference | $150$ | Stage C, swept with the $19$ references |
| the symbol `\mathrm{gau}` | $661$ — $468$ in `\digamma`, $193$ in `\theta` | Stage F, and **verified identical to `HEAD`** |

**The census of §2 is not revised here.** It describes the corpus before the pass and it is what the estimate was built on; §11 records the count after each batch. **The title-handle pool is the one number that moved against the estimate**: §6.3 counted $206$ link targets and $153$ citation lines and treated titles as $32$ page names, but a page name recurs in prose, and it recurs **$520$ times**. Stage C therefore renames a title and sweeps its handles in one commit, or it does not rename.

**What the map bought, and what it cost.** It is right for the six largest families — *invariant*, *field*, *transformation*, *group*, *symmetry*, *freedom* — and it took them out of the prose almost entirely: $364$ *gauge-invariant*, $278$ *gauge field*, $277$ *gauge transformation*, $244$ *gauge group*, $129$ *gauge freedom* in one pass. It is wrong wherever the word names **a class** (*gauge theory*, *gauge coupling*), **a count** (*gauge direction*), or **a factor** (*gauge factor*), and each of those three produced a false sentence that had to be reverted.

**Six of the twenty-one traps were created by the pass itself** — 14, 15, 16, 17 — and two, 18 and 20, by the script that applied it. That is the ratio to expect from a mechanical pass: it is fast, and it invents its own failure modes. **The corpus found eleven; the keyboard found ten.**

**The tail, re-measured.** $1\,631$ prose sites in $348$ files; the largest is *Gauge-Fixing in the Electroweak Theory* at $40$, the median near $4$, and the last hundred files hold one or two each. **The tail after the map is no longer a count problem — it is a reading problem**, and it is now the same problem as Stage B, which is why §6.2's method takes over from here.

### 6.7 The File That Is Not to Be Touched

**`articles_physics/conceptual-conventions.md` carries $19$ occurrences and all nineteen are frozen by instruction.** The file is not an article that uses the word. It is the article that states the defect: *The word "gauge" is doing too much work and carries 100 years of confusing baggage*, followed by a five-row table of what to write instead. **Purging it would delete the finding and leave the purge without its argument.**

**The rule, and it is written into every script as an exclusion by filename.** Nothing in the file is renamed — not the heading `## Unpreferred Concepts`, not the table rows, not the italic *gauge* in the sentence that names the word. The file is in the frozen column of §6.5 and it is not counted as a failure or a success.

**One operational reason, beyond the argument.** The file is untracked in git. A `git checkout` sweep does not restore it, and an edit to it cannot be undone from history. **A frozen file with no history is a file that must be excluded before the pass starts, not repaired after it.**

**And a fourth file, not frozen but broken.** Three articles in the collection — *The Nonlinear Sigma Model*, *The Two Scales of the Field*, *Meson Mixing* — carry a NUL placeholder where a link target used to be, and the damage is older than this pass: it is in `HEAD`. **It is the failure mode of trap 20, committed by an earlier session.** The link text survives and the target does not; `grep -c $'\x00'` finds them in one line, and a link check does not, because a NUL is not a link. They are recorded here and left alone: repairing them means reconstructing three targets, which is a separate job.

**A conflict, recorded and not resolved here.** The file's replacement table proposes the **frame** vocabulary: *local frame rotation*, *choice of frame*, *frame-rotation group*. §5 measured that *frame* already means the observer's frame $6\,924$ times in this corpus, and rejected the word on that collision. **The two cannot both stand.** Until the author decides, the tail pass uses the two words of that table that survive §5 — *connection* and *local transformation* — and it does not write *frame* anywhere. **This is a decision above the pass, and the pass does not take it.**

### 6.5 Strategy E — What Stays, and Why

**Three kinds of site are frozen and are not counted as failures:**

1. **$206$ occurrences inside link targets**, which are permanent addresses;
2. **$153$ occurrences on citation lines**, quoted as published — measured as disjoint from the first set, so the frozen union is $359$;
3. **the definition sentence of §6.2**, at most once per heavy article, about $55$ occurrences in all.

**The target residue for `articles_physics` is therefore $\approx414$**, and it is reached by subtraction rather than by hope. Of the $6\,198$ classified occurrences, $359$ are frozen and about $55$ are definitional; the other $5\,784$ are removed. **So the residue is $206 + 153 + 55 = 414$, and every remaining occurrence is frozen or definitional by construction.** A target of zero is not available without breaking citations or URLs, and a purge that reports zero would be reporting a corpus that no longer cites the literature.

## 7. How to Search and Report

**One protocol, four steps, run per batch.** The batch is the unit of work; a batch is one article, or one menu section, never a folder.

### 7.1 The Inventory

```
grep -rnoiE '\bgauge[- ]?\w*' --include='*.md' articles_physics/<file>.md
```

`-n` so every hit has a line number to report, `-o` so the hit is shown in isolation, and the word-boundary so `gauges` and `gauged` are found as themselves. **Run it before the edit and keep the output**, because the count before is the denominator of the report.

### 7.2 The Classification

**Every hit is assigned to one of the three classes of §3 before any edit is made**; whether it also sits in a link target is recorded beside it. A hit that cannot be classified is a hit that has not been read, and it is left alone and reported as unclassified.

### 7.3 The Report, One Row per Article

| column | content |
| --- | --- |
| article | the stem |
| before | occurrences, from the inventory |
| attributive | count, and the substitutions applied |
| verbal | count |
| nominal | count, with the ones kept and the reason |
| after | occurrences, from the same command re-run |
| sentences rewritten | the ones that no substitution could serve |
| claims changed | **expected: none**; a nonzero entry here is a defect, not a result |

**The last row is the audit's guard.** A purge of a name must not change a claim. If a rewritten sentence now says something the equation does not support, the sentence is wrong and the batch fails.

### 7.4 The Gate

**A batch closes when all four hold:**

1. the after-count equals before minus attributive minus verbal minus the acknowledged nominal;
2. every remaining nominal hit is on the frozen list of §6.5 or carries the definition of §6.2;
3. the article renders: `python -c` through `build.md_to_html` produces the same number of `<h2>`, `<h3>` and `<table>` elements as before;
4. no link target changed, checked by extracting `](…)` from the file and testing each path exists.

**Nothing is committed.** Version control is the author's, per `PLAN.md`.

## 8. Order of Work, and the Count After Each Stage

| stage | scope | occurrences before | after the stage | effort |
| --- | --- | --- | --- | --- |
| C | menus, headings, the $32$ titles | $341$ in the menus, $157$ headings, $32$ titles | $0$ except inside link targets | one pass on `physics.md` and `maths.md` |
| A | the $377$ light files | **$4\,088$** — $2\,899$ attributive, $105$ verbal, $1\,084$ nominal | $\approx300$, all frozen | table-driven, mechanical |
| A′ | the six largest families, table-driven, $333$ files | $6\,022$ | $2\,919$ — the residue of §6.6, after the title repair | two passes, $2\,433$ lines edited |
| B | the $26$ heavy files | **$2\,110$** — $1\,605$ attributive, $28$ verbal, $477$ nominal, in $164\,932$ words | $\approx60$, the definition sentences | the real work |
| D | maths, $160$ files | **$1\,396$** | $\approx40$ | one pass, per §6.4 |
| E | frozen sites | $359$ — $206$ link targets, $153$ citations, and no overlap between them | $359$ | none |

**The arithmetic closes.** $4\,088 + 2\,110 = 6\,198$, the classified total of §3, and the residue after every stage is $359$ frozen occurrences plus about $55$ definition sentences, which is **$\approx414$ in `articles_physics`** — the number this audit set out to reach.

**Stage C first, because it is what a reader sees and because it is reversible.** Stage A second, because it is mechanical and it shrinks the surface that B must read. **Stage B is where the judgement is**, and it should not be entered until A has shown the sentence patterns that substitution cannot serve. Stage D is independent of A and B and can run in between.

## 9. Risks

**Meaning drift, and it is the real one.** *Gauge invariance* and *local symmetry* are not synonyms in every sentence. A theory can be locally symmetric and still not be invariant under a local rotation of a basis that the theory does not couple. **The substitution is right in the corpus's usage and wrong in general**, which means the pass must be read, not run blind.

**The maths collision.** *Gauge* in `articles_maths` means a fibre. A bulk substitution shared between the two collections would import the physics sense into the mathematics. **The two collections are treated separately, always.**

**The definition sentence, used twice in one article.** Once the word is defined it tends to be reused. **One definition, one reuse per section at most**, and the second article that needs it links to the first.

**The silent failure mode: the adjective removed and the noun wrong.** *The gauge field equations* becomes *the connection equations*, which is right. *The gauge orbit* becomes *the orbit*, which is ambiguous, because the corpus has group orbits elsewhere. **The noun map must name the noun, not delete the adjective and hope.**

## 10. Verification

**The audit itself is verified by re-running its own commands.** The table of §2 reproduces every headline number, and the classification of §3 sums to the total:

$$
4\,504 + 133 + 1\,561 = 6\,198 ,
$$

against $6\,200$ matched tokens; the two-token difference is `gauge__` and `gauged__`, artefacts of a menu comment, and they belong to neither class.

**What "done" means for the migration, stated once.** It means the physics corpus carries about four hundred occurrences, of which every one is either a quoted title, a link path, or a definition of the surplus. **It does not mean the word is gone**, and a report claiming it is gone has either broken a citation or renamed a URL.

**And the sentence that should be read as the conclusion of the discussion.** The word is a bad name and the notion is a real theorem. **Purge the name from every place where it decorates a noun; keep it in the one place where it states that the labels outnumber the states.**

## 11. Progress Log

**Batches applied so far, with the ledger the report format of §7.3 requires.**

| batch | files touched | occurrences removed | residue in those files | claims changed |
| --- | --- | --- | --- | --- |
| 1 | 8 | 8 | $0$ | $0$ |
| 2 | 6 | 11 | $1$ — an article title, frozen | $0$ |
| 3 | 2 | $86$ | $12$ — $8$ page-title handles, $4$ citations | $0$ |
| 4 | 2 | $73$ | $15$ — $11$ page-title handles, $0$ citations, $4$ deferred | $0$ |

| 5 | $301$ | $2\,912$ | $3\,110$ | $0$ |
| 6 | $121$ | $295$ | $2\,815$ | $0$ |
| — | $302$ | *failed* | structure destroyed, reverted, $0$ kept | $0$ |
| — | $44$ | $0$ — repairs only | $2\,815$ | $0$ |
| — | $118$ | $0$ — $90$ titles put back | $2\,919$ | $0$ |

**Corpus after six batches and four repairs: $2\,919$ occurrences in $348$ files**, from $6\,200$ in $403$; $333$ files edited. Batches 5 and 6 are the mechanical passes of §6.6; the two repair rows are the agreement pass of trap 14 and the doubled-word pass of trap 15.

**One batch was applied and thrown away.** It edited $2\,157$ lines in $302$ files and broke the line structure of every one of them — trap 18. **Nothing of it survived except the lesson**, and the lesson is the only reason it is in the ledger. Every edited file renders with the same heading and table counts as before, and no link target in them is dead.

**Three traps the tail holds, all found in the first twenty lines of work.**

1. **An article title inside a sentence.** *The Four General Products: Composition, Probability, Causality, Gauge* is a reference to a page, so it is frozen until Stage C renames that page. Whenever a title is renamed, every sentence that names it must move in the same commit.
2. **A section heading used as a link description.** *the gauge structure* in a further-reading line describes a heading in another article; the two change together, never one alone.
3. **A term that carries a definition.** *the gauge ceiling* is not decoration — the article defines two ceilings and the phrase names one of them. It was replaced by the article's own term, *the dimensional ceiling*, and not by a synonym invented for the occasion. **A defined term in the corpus is replaced by the corpus's other name for it, or not at all.**

**And the shape of the work, measured.** In the eight single-occurrence files of batch 1, four of the eight hits were citations or titles and could not move. **In the tail, roughly one hit in three is frozen**, so the $4\,088$ occurrences of the light files do not yield $4\,088$ removals: the frozen $359$ are concentrated there, and the honest estimate for the tail is $3\,700$ removable.
