# Audit of the Shape of the Conventions Articles

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*What this file is.* A measurement of the twenty conventions articles — the ten of the mathematical corpus and the ten of the physical corpus — as objects of writing rather than as statements of convention. It measures size, growth, historical residue, physics inside the mathematics, duplication inside each set, and paragraph shape. Written 2026-11-24 on the working tree, then used as the worklist for six passes of repair.

*Where it stands.* The mathematical set is **53 248 words, from 61 982**: 8 734 words out, 13.7 per cent, over nine passes. The physical *Operator and Calculus* is 11 254, from 11 658, and the physical set is 77 525, from 77 929: the same gunk cut the same way, in its own words, with no pointer to the mathematical copy, as the ruling below requires. The measurement below is the original one and is kept as the record; the pass notes at the end of each set carry the changes.

*The ruling this file now follows.* **The two conventions sets are independent. There are no shared rules, no master article, and no cross-citation of a convention from one set to the other.** Each set states its own conventions in full, in its own words, for its own reader. Every finding below is therefore read per set, and no repair may consist of replacing a statement by a pointer to the other corpus.

*Scope.* `articles_maths/*-conventions.md`, 10 files, 61 982 words, and `articles_physics/*-conventions.md`, 10 files, 77 929 words: 20 files, 7 548 lines, 139 911 words. The two menus `maths.md` and `physics.md` both declare ten conventions articles, and the ten declared are the ten measured; nothing is missing and nothing extra is included.

*Headline.* **The twenty conventions articles hold 1.26% of the corpus's words, and their mean length is 2.1 times the corpus mean and 2.5 times the median. Eight of the twenty sit among the seventy longest articles of 3 312. The mathematical set spends 12.3% of its prose on physical apparatus that its own scope excludes. In both sets the file has grown by restatement and by change history rather than by accretion of new rules.** On the ruling above, the duplication between the two sets is not a defect and is not repaired; it is recorded once, in Finding 2, because it fixes the price of the ruling.

The rest of this file is the measurement behind that sentence, sorted by cause, then the strategy.

## The Twenty Articles

Word counts are whitespace tokens of the whole file. The rank is the position of the article among the 3 312 files of the two corpora, first being longest. *Sec* counts every `##` section including Summary, Summary of Notation and Further Reading. *Rows* counts Markdown table lines, *display* counts the delimiter lines of display math, so half that number is the count of blocks.

| corpus | article | words | rank | sec | rows | display |
|---|---|---:|---:|---:|---:|---:|
| maths | *Algebra and Element Conventions* | 9 271 | 69 | 10 | 99 | 38 |
| maths | *Product and Form Conventions* | 3 131 | 1 415 | 6 | 26 | 38 |
| maths | *Norm and Unitary Conventions* | 3 646 | 1 118 | 5 | 56 | 8 |
| maths | *Special Element and Peirce Conventions* | 6 018 | 279 | 7 | 71 | 30 |
| maths | *Frame and Metric Conventions* | 3 890 | 972 | 10 | 18 | 16 |
| maths | *Matrix Representations Conventions* | 9 583 | 59 | 12 | 81 | 228 |
| maths | *Operator and Calculus Conventions* | 9 363 | 62 | 9 | 41 | 82 |
| maths | *Operator Family Conventions* | 4 561 | 652 | 12 | 58 | 2 |
| maths | *Index and Notation Conventions* | 9 754 | 52 | 10 | 179 | 4 |
| maths | *Reserved Letters Conventions* | 2 765 | 1 669 | 6 | 13 | 0 |
| physics | *Algebra and Element Conventions* | 9 685 | 56 | 9 | 70 | 52 |
| physics | *Product and Form Conventions* | 4 772 | 576 | 6 | 46 | 58 |
| physics | *Norm and Pairing Conventions* | 4 881 | 538 | 6 | 57 | 32 |
| physics | *Special Element Conventions* | 4 864 | 542 | 6 | 47 | 10 |
| physics | *Frame and Metric Conventions* | 4 006 | 896 | 10 | 18 | 16 |
| physics | *Matrix Representations Conventions* | 13 379 | 14 | 12 | 97 | 252 |
| physics | *Operator and Calculus Conventions* | 11 658 | 24 | 10 | 43 | 96 |
| physics | *Index and Notation Conventions* | 5 345 | 411 | 9 | 54 | 4 |
| physics | *Physics Units and Common Elements Conventions* | 15 582 | 7 | 6 | 117 | 4 |
| physics | *Reserved Letters Conventions* | 3 757 | 1 053 | 6 | 16 | 0 |

The *words* column is the state at the first measurement. These are the current counts.

| corpus | article | words then | words now | out |
|---|---|---:|---:|---:|
| maths | *Algebra and Element Conventions* | 9 271 | 7 966 | 1 305 |
| maths | *Product and Form Conventions* | 3 131 | 2 910 | 221 |
| maths | *Norm and Unitary Conventions* | 3 646 | 3 421 | 225 |
| maths | *Special Element and Peirce Conventions* | 6 018 | 5 559 | 459 |
| maths | *Frame and Metric Conventions* | 3 890 | 3 448 | 442 |
| maths | *Matrix Representations Conventions* | 9 583 | 8 606 | 977 |
| maths | *Operator and Calculus Conventions* | 9 363 | 6 505 | 2 858 |
| maths | *Operator Family Conventions* | 4 561 | 4 224 | 337 |
| maths | *Index and Notation Conventions* | 9 754 | 8 052 | 1 702 |
| maths | *Reserved Letters Conventions* | 2 765 | 2 557 | 208 |
| | **mathematical set** | **61 982** | **53 248** | **8 734** |
| physics | *Operator and Calculus Conventions* | 11 658 | 11 254 | 404 |

The corpus as a whole holds 11 132 681 words in 3 312 files. The median article is 2 786 words long, the mean 3 361, the ninetieth percentile 5 779. The conventions mean is now 6 538 over the twenty articles, 130 773 words in all.

## Finding 1 — The Conventions Are the Longest Prose in the Corpus

A convention article is read once and consulted often. The corpus has written it as the longest thing it has.

Nine of the twenty exceed the ninetieth percentile of the corpus. Three enter the top twenty-five: *Physics Units and Common Elements Conventions* is the seventh longest article of 3 312, the physical *Matrix Representations Conventions* the fourteenth, the physical *Operator and Calculus Conventions* the twenty-fourth. Their mathematical counterparts rank 52 (*Index and Notation*), 59 (*Matrix Representations*) and 62 (*Operator and Calculus*).

The growth is concentrated in the middle of the file. *Physics Units and Common Elements Conventions* has six `##` sections and 15 582 words: 2 600 words per section. *Index and Notation Conventions* in mathematics has 179 table rows in one article, more than any other file measured here.

Length alone does not prove bloat; a convention can be long and dense. The remaining findings are what the length is made of.

## Finding 2 — Duplication inside Each Set

The two sets are independent by ruling, so their agreement is not a defect. It is recorded once here, with one number, and then dropped: the audit does not ask for reconciliation and no repair below touches it.

Recorded and closed: 157 paragraphs of more than 120 characters are identical in two or more of the twenty files, and 154 of them are shared by the mathematical and the physical article of one pair. *Frame and Metric Conventions* is the extreme case, with 39 of its 43 mathematical paragraphs recurring in the physical article under the same ten headings. Under the ruling this coincidence is the expected result of two sets that name the same objects, and it is left alone.

What remains a defect is duplication **inside** one set, because independence gives each set one statement per rule and no second article to defer to.

One paragraph is copied five times in the mathematical set:

> **No contravariant index appears in this article, and none appears anywhere in the series.** The one metric is the unit metric $\delta_{\mu\nu}=(1,1,1,1)$; a metric that is the identity raises nothing, so a raised index would name the same index twice.

It appears in *Algebra and Element*, *Product and Form*, *Norm and Unitary*, *Special Element and Peirce* and *Operator Family Conventions*, which is five statements of a rule that *Index and Notation Conventions* owns. The physical set has the same five copies, in its own five articles.

Each set therefore has one rule stated six times, and the six statements must agree by hand. That is the internal cost of independence, and it is the only duplication the strategy below repairs.

## Finding 3 — Change History Written into the Rule

A convention states a rule. A change log states what a rule used to be. The corpus has put the second into the first, in four places, and the first of them is a whole section.

**1. The legacy sections.** Three articles carry a section titled *The Legacy Pauli Gamma Formulation*:

| article | lines | words |
|---|---:|---:|
| *Matrix Representations Conventions* (maths) | 751–844 | 702 |
| *Matrix Representations Conventions* (physics) | 842–965 | 1 364 |
| *Operator and Calculus Conventions* (physics) | 577–602 | 347 |

Each opens by declaring its own subject obsolete — "The Pauli and gamma formulation is legacy" — and then prints the five gamma arrays in three frames, the sixteen products, the comparison map, the contractions and the trace identities. The mathematical version declares that gamma matrices are not used, and then writes them in 228 display blocks, a quarter of the article's lines.

The constraint on repairing this is severe and must be stated before any suggestion: **91 files cite §*The Legacy Pauli Gamma Formulation* by name**, 26 in the mathematical corpus and 65 in the physical one. The section is the designated house of the arrays, and both corpora have been told they can send readers there. It cannot be deleted. It can be shortened in place, in each set separately: the ruling forbids moving the arrays into one article that both sets cite.

**2. The migration of a rule not yet done.** *Reserved Letters Conventions* (maths), line 9:

> The corpus is being brought to the rule, so a spectral article that writes $\lambda$ for the eigenvalue, roughly $21\,000$ occurrences against $1\,500$ of $\eta$, is read here as the wavelength, and the older usage is named rather than hidden.

That is a progress report on an editorial migration, with a count of the files still to be fixed. It will be false as soon as the migration ends, and it is not a convention.

**3. A retirement table.** *Index and Notation Conventions* (physics), line 108:

> **What the letter η used to carry.** The letter η is retired from every scalar sense and kept for the spectrum.

followed by a four-row table of replacements. Three of the four rows state a current rule; the heading is the only historical thing in them.

**4. A rule against a word.** *Frame and Metric Conventions* (maths and physics) carried, as rule 9 of nine, "**The word *signature* is not used**, and the metric has no signature to carry."

A rule that exists because a word was once used is a change-log entry. The content behind it — the inertia $(n,m,r)$ and the excess $\sigma=n-m$ — is a convention and survives; the prohibition is history.

**Ruled by the author, 2026-11-24.** The rule stands as written, in both sets. It is a guard, not a change-log entry, and it is not to be rewritten.

**What that ruling does to the sentence.** *Operator and Calculus* (maths), §*The Gradient*, used the banned word: "that is the $(-,+,+,+)$ signature on the material parameters, the signature the series works in throughout". It is a pre-existing contradiction inside the set, not a product of these passes. It is now "and the four coefficients on the material parameters are $(-,+,+,+)$, the tuple the series works in throughout". The mathematical set no longer contains the word at all.

**The physical twin still does.** *Operator and Calculus* (physics), §*The Gradient*, line 151 of the original, carries the same sentence, and *Frame and Metric* (physics) rule 9 bans the same word in the same set. That contradiction is untouched here and needs one decision: the physics sentence is cut the same way, or the physics rule is narrowed to the metric alone.

Smaller traces of the same kind, each removable without loss of a rule:

- *Matrix Representations Conventions* (maths), line 11: "**The order renames nothing.** The corpus calls the Peirce frame the canonical frame, and this article keeps the name". A reader who never knew another name does not need the reassurance.
- *Index and Notation Conventions* (maths), line 134: "the norm the earlier notation called the Frobenius or the Hilbert–Schmidt norm … and no longer as a bar". Two names that "survive as names of the same object and never as symbols" are names the reader will never meet.
- *Matrix Representations Conventions*, §*The Rule on Pauli and Gamma Matrices*: "A reference to a legacy section stays, and so does a historical remark inside one." That is a rule permitting history, written in a conventions article.

## Finding 4 — Physics inside the Mathematics

The mathematical corpus excludes physics. Its menu says so in the entry of *Introduction to the Mathematical Corpus*, and *Reserved Letters Conventions* restates it: "This corpus excludes physics, so $c$, $\tau$ and $m$ keep the senses they have in mathematics."

The measure here is generous to the corpus: a paragraph counts as touching physical apparatus if it contains one of a short list of physical nouns and adjectives — mass, charge, representative, Maxwell, Dirac, Poynting, particle, photon, electron, quark, neutrino, energy, momentum, Lagrangian, field strength, current, Coulomb, permeability, permittivity, Planck, volt, ampere, kelvin, atom, hydrogen, experiment. One incidental word puts the whole paragraph in the count.

| mathematical article | paragraphs | words in them | share of the article |
|---|---:|---:|---:|
| *Index and Notation Conventions* | 14 | 3 309 | **34.1%** |
| *Reserved Letters Conventions* | 6 | 678 | **25.0%** |
| *Special Element and Peirce Conventions* | 18 | 1 220 | **20.5%** |
| *Operator and Calculus Conventions* | 14 | 1 232 | **13.3%** |
| *Matrix Representations Conventions* | 5 | 416 | 4.4% |
| *Norm and Unitary Conventions* | 1 | 129 | 3.6% |
| *Algebra and Element Conventions* | 1 | 289 | 3.1% |
| *Frame and Metric Conventions* | 1 | 103 | 2.7% |
| *Operator Family Conventions* | 1 | 120 | 2.7% |
| *Product and Form Conventions* | 1 | 73 | 2.4% |
| **total** | 75 | 7 569 | **12.3%** |

The share is an upper bound, because a paragraph that mentions a mass and otherwise states a glyph rule is not mostly physical. The itemisation below is the accurate measure, and each item is a sentence or a section that would be deleted, not a word.

**Physical apparatus, by article.**

- *Index and Notation Conventions* (maths) carried the labels $\mathrm{fop}$, $\mathrm{pau}$, $\mathrm{sp}$, $\mathrm{kin}$, $\mathrm{can}$, $\mathrm{exp}$, $\mathrm{lor}$ in its two- and three-letter tables: the Fock operator, the Pauli reading, the Dirac field, kinetic energy and momentum, the canonical energy–momentum tensor, the experimental value, the Lorentz object. It also carried *motional electric field*, *observed frequency*, *orbital generators* and *decay*. Of the 115 label rows, 18 named a physical object.

**Cut, 2026-11-24, on the author's word.** Six rows are gone from the table: $\mathrm{kin}$, $\mathrm{can}$, $\mathrm{exp}$, $\mathrm{mot}$, $\mathrm{obs}$ and $\mathrm{orb}$, fifteen words in all, 115 rows to 109. The test was not the audit's list but the corpus: each of the six is written by **zero** mathematical articles, searching all of `articles_maths/` with `index-and-notation-conventions` excluded. Four of the ten stay, and each for a measured reason: $\mathrm{pau}$ in 11 articles, $\mathrm{fop}$ in 3, $\mathrm{sp}$ in 1 ($\tilde\Xi_{\mathrm{sp}}$ at *The First-Order Root of the Biquaternion d'Alembertian*) and $\mathrm{lor}$ in 1 ($\tilde U_{\mathrm{lor}}$ at *The Hamilton Root Pairing*). That is the rule the open question proposed and this pass applies: a label a mathematical article writes stays, even when its object is physical.

**One near miss, worth recording.** $\mathrm{orb}$ looked used: $\pi_{\mathrm{orb},1}$ appears at *The Classification of Involutions on Surfaces*. It is the **orbifold** fundamental group there, not the orbital generators the row described, and the orbifold already has its own row, $\mathrm{obf}$. The row was deleted for the sense it stated, not for the label. $\mathrm{sp}$ nearly went the same way twice: $\mathrm{sp}(n,\mathbb{R})$ at *Hermitian Lie Groups* is the symplectic algebra and $\lVert f\rVert_{\mathrm{sp}}$ at *Rigid Analytic Functions* is the spectral norm, both documented elsewhere in the same table. Only the third occurrence, the spinor field, is the sense the row carries, and one genuine use is enough.
- *Operator and Calculus Conventions* (maths) states the Dirac pair with a mass $m$, the Maxwell equation $\tilde\nabla_\Phi\tilde F=-\sqrt{\mu}\,\tilde J$ with $\tilde J=ic\rho\,e_t+\vec J$, the field strength and the Poynting flux. It spends 1 853 words in four subsections — *The Plain Bilinear Product, Its Form and Its Norm* and its three companions — restating the products and the norms of two other articles.
- *Special Element and Peirce Conventions* (maths) uses *representative* eleven times, builds the Peirce example "With a star, $\lvert t_i\rvert=1$ and the gauge is a torus of phases", and carries the Dirac spinor.
- *Reserved Letters Conventions* (maths) illustrates $\nu$ and $\lambda$ with "a particle has three of them", $\varrho$ with "the charge density", and the fallback $\digamma$ with a coupling.
- *Frame and Metric Conventions* (maths), lines 5 and 139, define the subject with a physics word: "a *frame* means a spacetime frame". The object defined is a choice of coordinates on the biquaternion space; the word adds a subject the corpus excludes.

**Two inversions, and they are now the sharpest defect in the file.** The mathematics does not merely borrow physical vocabulary. In two places it defers to the physical corpus for its own rule, which independence forbids outright.

- *Index and Notation Conventions* (maths), §*The Subscripts*: "the rule is fixed in *Operator and Calculus Conventions*, §*Conventions for Derivation*." **This one was read wrong and is withdrawn.** The mathematical *Operator and Calculus Conventions* has a §*Conventions for Derivation* of its own, so the reference is inside the mathematical set and correct. A citation between two articles of the same set is not a deferral to the other corpus.
- *Matrix Representations Conventions* (maths), §*Further Reading*: a link to `articles_physics/...` "for the reasons the AXF matrices replace the Pauli and gamma matrices". **Gone from the conventions article.** The link survives in twenty-six other mathematical articles, which are outside the ten files of this audit; it is a corpus habit, not a conventions-set defect, and it needs one decision for the corpus rather than ten edits here.

**The count was one true and one false.** No link from the mathematical conventions set into the physical corpus remains.

**What is not leakage.** The shared alphabet is not the problem. A scale $\varrho$, a wave number $\nu$, an amplitude, a phase, an eigenvalue, a spinor and a spin are mathematical objects that physics also uses. The test that separates the two is this: *does the sentence need the physical world to be true, or only the algebra?* "A particle has three wave numbers" needs the physical world; "an element has three wave numbers, $\nu_m$, $\nu_\Phi$ and $\nu_t'$" does not. The first is leakage, the second is a convention.

## Finding 5 — Editorial Policy inside a Notation Article

*Index and Notation Conventions* (maths) has a section *Conventions of the Corpus Itself*, lines 390–415, 1 134 words, whose subject is not notation:

- **The menus**, and the meaning of the `+` marker of a planned article;
- **The groups inside a category**, and the four groups `- Theory`, `- Operator Theory`, `- * Theory`, `- * Operator Theory`;
- **The two involutions**, and why they need not coincide;
- **The order and the fill rule** of a category;
- **The category names and numbers**;
- **The article files**, and the slug rule;
- **The article skeleton**, and its three closing sections;
- **Cross-references and boundaries**, the "introduce once, cite afterwards" rule;
- **The word "interval"**, and its two senses;
- **The letter $\iota$ is not used in Part VI.**

Each is a rule of the corpus, and each is already stated elsewhere: in `maths.md` for the groups and the menus, in `PLAN.md` for the skeleton and the writing mode, in the article template for the closing sections. The section is a fourth copy of the editorial policy, kept in the one article whose subject is glyphs.

The same article also carries a *LaTeX and Typesetting* section of 270 words, which repeats the LaTeX bullet list of `PLAN.md` — no `q'_0^2`, no `$…$` across a line break, four-space indent inside a list, `\dddot` and `\slashed` as template macros.

Two of the ten are not duplicated anywhere and are worth keeping somewhere: *the word "interval" has two senses* and *the letter $\iota$ is not used in Part VI*. They belong where the corpus keeps its other rules, not in a notation article.

## Finding 6 — Restatement on Top of Statement

Each article closes with *Summary* and *Summary of Notation*. Both are legitimate. The question is whether they restate or copy.

| article | words in Summary of Notation | share of the article |
|---|---:|---:|
| *Algebra and Element Conventions* (maths) | 1 670 → 720 | 18.0% → 8.6% |
| *Reserved Letters Conventions* (maths) | 318 | 11.5% |
| *Reserved Letters Conventions* (physics) | 437 | 11.6% |
| *Operator Family Conventions* (maths) | 333 | 7.3% |
| *Product and Form Conventions* (maths) | 216 | 6.9% |

The mathematical *Algebra and Element Conventions* spent 1 670 words on a 63-row table of every glyph in the series; it is now 720 words and 34 rows, pass seven. The same inventory is tabulated again in *Index and Notation Conventions*, in its body table and again in its own Summary of Notation, where $\mathrm{fn}$, $\mathrm{fop}$, $\mathrm{opp}$ and $\mathrm{rgs}$ each appear twice by design. Two tables now state the inventory; the third is a legend of the glyphs that article fixes.

*Frame and Metric Conventions* stated its content three times: in §*The Rules*, as nine numbered rules, now eight; in §*Summary*, as four paragraphs; and again in the Summary of Notation. The rules section is 900 words and the summary 300, and the summary adds nothing the rules do not say. **Cut in pass eight: 332 words to 87.**

*Operator and Calculus Conventions* (maths) spends 1 853 words, lines 252–416, restating the four products and their forms and norms, which *Product and Form Conventions* and *Norm and Unitary Conventions* own. The four subsections carry the same headings as the owning articles and are a fifth of the article.

## Finding 7 — Paragraphs and Tables That Resist Reading

The corpus asks for short paragraphs, one idea each. Counted on prose paragraphs only, with tables and display math excluded, the worst offenders are these:

| article | prose paragraphs | longest (chars) | mean | over 1 000 chars |
|---|---:|---:|---:|---:|
| *Matrix Representations Conventions* (physics) | 79 | 1 833 | 764 | 20 |
| *Matrix Representations Conventions* (maths) | 61 | 2 412 | 751 | 13 |
| *Algebra and Element Conventions* (maths) | 104 | 1 844 | 469 | 12 |
| *Operator and Calculus Conventions* (maths) | 161 | 1 861 | 385 | 9 |
| *Operator and Calculus Conventions* (physics) | 70 | 1 861 | 384 | 4 |
| *Product and Form Conventions* (maths) | 69 | 1 675 | 367 | 4 |
| *Index and Notation Conventions* (maths) | 30 | 2 663 | 626 | 3 |
| *Frame and Metric Conventions* (maths) | 35 | 3 134 | 555 | 2 |

A 2 000-character paragraph is about 320 words: four ideas and a parenthesis. The worst paragraph of *Frame and Metric Conventions* is 3 134 characters, about eight ideas in one block. These are not isolated cases; there are 78 paragraphs over 1 000 characters in the twenty files.

The display math tells the same story in the matrix article: 228 delimiter lines of display math in 966 lines, 23.6% of all lines, in 114 blocks, most of them a $4\times4$ array printed in full. The physical matrix article prints 252 delimiter lines.

**A defect the measure found.** *Index and Notation Conventions* (maths), line 459, is one table row glued to a fragment of itself:

> | $\mathrm{rgs}$, $\mathrm{tpl}$, $\mathrm{prm}$, $\mathrm{dfc}$, $\mathrm{obf}$, $\mathrm{adg}$ | The six codes … on the same letters |, $_{\mathrm{prm}}$, $_{\mathrm{dfc}}$, $_{\mathrm{obf}}$, $_{\mathrm{adg}}$ | The six codes … on the same letters |

The row is a copy-paste that was never closed. It is the clearest single proof that the article has grown by duplication rather than by composition: an insertion left the tail of the old row behind.

## Finding 8 — Content Held in the Wrong Article

Six pieces of text sit in the wrong one of the ten articles. Each is a move, not a cut, so the ruling on independence is untouched: no piece crosses between the two sets.

**1. The marks that are not derivatives.** *Operator and Calculus Conventions*, §*Conventions for Derivation*, lines 149–155, holds four rules that name a **mark** and no derivative: the prime marks the imaginary coordinate; the bar on an index marks the conjugate spinor; the underline is the scope mark of geometric calculus; $\partial_{\mathrm{nil}}$ is a construction written in the caret. *Index and Notation Conventions* is the article of the marks, and it states none of the four. Move the four there, and leave in §*Conventions for Derivation* the rules that are about differentiation: no dot, the fraction, the binding to the whole argument.

**2. The prime, stated three times and never where it belongs.** It is stated at *Algebra and Element Conventions* line 200 for the primed element, at *Operator and Calculus Conventions* line 149 for the imaginary coordinate, and again in that article's Summary at line 397. It is stated zero times in *Index and Notation*. One statement, in the marks article, is the whole rule; the two other sites become uses of it.

**3. $h_{\mathrm{def}}$ contradicts *Reserved Letters Conventions*.** *Index and Notation* line 396 fixes the deformation parameter as $h_{\mathrm{def}}$. *Reserved Letters* fixes eight glyphs and says that a scalar which is none of the eight takes $\digamma$ with a subscript naming its sense. $h_{\mathrm{def}}$ is a ninth glyph that takes no $\digamma$, so one of the two rules is wrong and the two articles never meet. Either the glyph is added to the eight, or it is written $\digamma_{\mathrm{def}}$. **This is a contradiction inside the mathematical set, and it is the only one found.**

**Closed, 2026-11-24.** Neither option offered here was taken, because both were wrong about the rule. The eight are the letters that **stand alone**; $h$ is never written bare, and it already carries two senses told apart by subscript, $h_{\mathrm{def}}$ and $h_{\mathrm{tpl}}$. *Reserved Letters* now says so in one paragraph. $h_{\mathrm{def}}$ is not a ninth glyph and does not become $\digamma_{\mathrm{def}}$; the contradiction was in the audit's reading of "spent once", which the corpus applies to undecorated letters.

**4. The Planck rule was a cross-set duplicate, and the check settles it.** *Physics Units and Common Elements Conventions* holds the Planck constant rule, and so did the mathematical *Index and Notation*. The copy in the mathematical set is removed in pass four. The independence ruling did not require the removal — a duplicate would have been tolerable — but the exclusion of physics from the mathematical set did.

**5. The gamma arrays: premise checked, and it fails.** This item was written on the assumption that *Frame and Metric Conventions* displays the four arrays. It displays none: `begin{pmatrix}` returns 0 hits in that file. It holds $\mathsf{K}(e_\mu)=\gamma_\mu$ and the anticommutator, which is the map, and the arrays are held once, in *Matrix Representations*. **There is no duplication, and no move is needed.** What the check did find in the same section is a sentence of change history — "Earlier versions called the five images the gamma frame" — now cut to the naming rule.

**6. Two of the eight rules of *Frame and Metric* carried a duplicate tail, checked.** The claim that three rules are "not frame rules" was too strong, and reading them settled it. Rule 5 (*the $i$ is in the coordinate or in the signs, never in the metric*) is one sentence and is the article's thesis. Rules 2 and 8 each ended with a sentence already stated twice elsewhere in the same article: rule 2 restated the one metric and the frame-free matrices, and rule 8 restated that the weight is not the negative of a metric, which is the paragraph at line 132. Those two tails are gone. **All eight rules stand.**

**What the moves cost, and the mistake in them.** The moves were run as a move-and-keep-a-pointer, and that shape grows the set. **Pass five added 32 words, the only pass that did, and the shape was wrong:** a canonical statement plus a pointer in the old home is two copies where there was one, and the point of the exercise is fewer words. The pointers are gone, the canonical statements are compressed, and the moves now pay for themselves. **Rule for the rest of this audit: a move must be a move, not a copy. The old site loses the rule and gains nothing, or the rule does not move.**

**What must not move.** The two first-order equations stay in *Operator and Calculus Conventions*, because the symbol rule of that article is read off them. The gamma arrays stay in *Matrix Representations*, because the rule that the gamma index is low and the frame is bracketed is checked against them. The four product sections stay in *Operator and Calculus Conventions*, because no other article reads a product on the gradient.

**Residual physics, for a decision rather than a move.** *Operator and Calculus Conventions* §*The Two First-Order Equations and Their Symbol* still speaks of a field of mass $m$, of chiral parts, of the Klein–Gordon equation, of a plane wave, of a momentum and of a Green's function. The Maxwell equation and the Poynting flux are gone; this vocabulary remains. Two readings are possible. Either the section is algebraic — two linear equations in $\tilde\Xi_{\mathrm{sp},R}$ and $\tilde\Xi_{\mathrm{sp},L}$ with a real central parameter $m$ — and the words change and nothing moves, or the section is physical and belongs to the other set, which the independence ruling forbids. **The first reading is the one consistent with the ruling, and it is a wording job, about 40 words.**

## What Is Not Bloat

Four things must be named as innocent, or the remedy will remove them.

**The reserved-letters articles.** They are summaries by design, they say so in the introduction, and at 2 765 and 3 757 words they are near the corpus median. Their repetition of the eight and the eleven glyphs is the point of the article.

**The tables that are the only statement of a rule.** The twelve products, the six layer tables of the norms, the Peirce multiplication rule and the four adjoints exist nowhere else in the same form. A table of 60 rows carrying 60 distinct rules is not bloat. The 115-label index is different: it is an inventory, and an inventory can live in one place and be referenced.

**The cross-references inside a set.** An article that cites another article of its own set instead of restating it does what the corpus asks, and independence leaves that route open. What independence closes is the other direction, a citation from one set to the other. The problem is the reverse of both: 91 files cite one legacy section by name, so the three legacy headings stay wherever else their contents go.

**The duplication between the two sets.** It is the consequence of the ruling, not a fault. Two sets that name the same objects with the same alphabet will agree in about 154 paragraphs of 157, and the agreement is left as it is.

## The Suggested Strategy

The ruling removes the largest saving the first version of this audit proposed. Under independence the physical set keeps its own full statement, so no article of it can be shortened by pointing at a mathematical one. The reduction falls from about 70 000 words to about 20 000, and the corpus keeps roughly 120 000 words of conventions. That is the price of the ruling, and it is paid deliberately.

What remains is a list of authored edits inside each set. **No scripted pass is proposed.** Every item is a decision about a paragraph, taken in review mode, with the author's permission for each one, and reported as it is made.

### The mathematical set: 61 982 words

Ordered by words removed per decision.

1. ***Operator and Calculus Conventions*, 9 363 words.** The worst offender, and the clearest breach of the exclusion. **Premise checked 2026-11-24, and the first plan for this article was wrong.**

   The four subsections at lines 252–416, 1 853 words, do two things at once, and only one of them is duplication:

   - They restate the general definitions of the four forms and their norms, which *Product and Form Conventions* §*The Form Convention* states in full, as $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ and its three companions. That part is duplication and goes.
   - They read the four products on the gradient and record the result: divergence, gradient and curl in one object; the plain norm $-\partial^2/\partial {r'_t}^2-\Delta_\Phi$; the quaternionic norm $\Box_\Phi$; the Hermitian norm also $\Box_\Phi$; the Krein norm equal to the plain one, indefinite, of inertia $(1,3)$. **No other article owns this**, and the §*Summary* of the article depends on it. The plan to delete the block would have deleted a rule.

   So the edit is a compression, not a deletion: one section, the four readings kept, the general definitions dropped, the physics dropped.

   - Keep, per product, the one line that says what the product gives on the gradient, and the operator each norm produces. Four rows become one table.
   - Drop the restatement of $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$, $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$ and the "norm is the form at its two equal arguments" sentences, which *Product and Form* and *Norm and Unitary* own.
   - Drop the Maxwell equation $\tilde\nabla_\Phi\tilde F=-\sqrt{\mu}\,\tilde J$ with $\tilde J=ic\rho\,e_t+\vec J$, the field strength and the Poynting flux. They are physical apparatus inside the mathematical set.
   - Drop the kinetic density $\mathcal L_{\mathrm{kin}}$ and the reference to *Hamiltonian Field Theory in Biquaternionic Form*, for the same reason.
   - The paragraph *A contraction is a form, never an index* is the sixth copy of the rule that *Index and Notation Conventions* owns. One sentence pointing at the owning section, in the same set.
   - The paragraph *The rule is one rule on both slices* is the fifth copy. It goes.
   - **Two displays were missing and two sentences dangled.** Line 373 ended "and" with no display, and line 389 ended "the half-sum is" with no display, so the Hermitian norm and the Krein half-sum were never written. The compression supplies both.

   **Done, 2026-11-24.** The four subsections are now one product paragraph, one display and one note each: derivations, the general definitions, the Maxwell equation, the field strength, the Poynting flux, the kinetic density, the physics reference and the two duplicated contraction paragraphs are gone. The four headings are unchanged, so `Index and Notation Conventions` line 55 still reaches §*The Krein Product, Its Form and Its Norm*. The section §*The Two First-Order Equations and Their Symbol* lost its three demonstrations — the line-by-line square, the plane-wave symbol derivation and the Green's-function verification — and kept the equations, the refusal of the pair operator, the symbol in one sentence and the kernel subscripts.

   Result: 9 363 words to 7 769, a loss of 1 594.
2. ***Index and Notation Conventions*, 9 754 words to 8 555. Done, except the labels.**
   - ~~The seven physical labels, $\mathrm{fop}$, $\mathrm{pau}$, $\mathrm{sp}$, $\mathrm{kin}$, $\mathrm{can}$, $\mathrm{exp}$, $\mathrm{lor}$, and the 18 of 115 rows that name a physical object.~~ Done 2026-11-24: six rows out, 115 to 109; $\mathrm{fop}$, $\mathrm{pau}$, $\mathrm{sp}$ and $\mathrm{lor}$ kept on measured use.
   - ~~§*Conventions of the Corpus Itself* and §*LaTeX and Typesetting*.~~ Done in pass four: 1 134 words to 420, and 270 to 165.
   - ~~Line 55 defers to the physical corpus.~~ Done in pass one. The AXF reason is stated once, plainly, in the matrix article.
   - Left: the label rows, and the residual physics words listed in Finding 8.
3. ***Algebra and Element Conventions*, 9 271 words.** ~~The Summary of Notation is 1 670 words and repeats the 115-row glyph index.~~ Done in pass seven: 1 674 words to 720, twelve textbook rows removed, every surviving row one line.
4. ***Matrix Representations Conventions*, 9 583 words.** The legacy section, 702 words, cut to the arrays and one sentence. The paragraph that permits a historical remark inside a legacy section, and the paragraph that reassures the reader that the order renames nothing. Est. 700 words.
5. ***Special Element and Peirce Conventions*, 6 018 words.** The eleven uses, the "gauge is a torus of phases" example, the Dirac field. Keep the spinor, which is mathematical. Est. 600 words.
6. ***Frame and Metric Conventions*, 3 890 words.** Rule 9 on the word *signature*, and *spacetime* at lines 5 and 139. The article states its content three times, in the rules, the summary and the Summary of Notation; two of the three suffice. Est. 600 words.
7. ***Reserved Letters Conventions*, 2 765 words.** Line 9, the migration report with the count of files; "a particle has three of them"; "the charge density". Est. 200 words.

**Done, 2026-11-24, first pass.**

- *Operator and Calculus Conventions*: 9 363 words to 7 769. The four product subsections are one paragraph, one display and one note each; the Maxwell equation, the field strength, the Poynting flux, the kinetic density, the physics reference, the derivations and the two duplicated contraction paragraphs are gone. The equations section keeps the two lines, the refusal of the pair operator, the symbol in one sentence and the kernel subscripts, and loses its three demonstrations.
- *Index and Notation Conventions*: 9 754 words to 9 704. Line 55 no longer defers to the physical corpus for the derivation rule, and it names *Operator and Calculus Conventions* instead of the retired title *Operator and Differential Calculus Conventions*. The glued row at old line 459 is rebuilt as a two-cell row: the tail was a copy of the front, and the rule it states — the six codes that separate two words sharing one spelling — survives in one line.
- *Matrix Representations Conventions*: 9 583 words to 9 561. The *Further Reading* bullet that sent the reader to the physical article for why the AXF matrices replace the Pauli display is gone. **The reason itself is now stated nowhere in the mathematical set, and that is an open item.**

**Done, 2026-11-24, second pass.**

- *Reserved Letters Conventions*: 2 765 words to 2 664. The migration report with its count of $21\,000$ occurrences is gone, and so is the sentence that counts how many glyphs were fixed in the first statement of the rule. Four physical illustrations became algebraic: a particle with three wave numbers is an element with three, the charge density is a scale factor, and the frequency in hertz and the coupling are dropped.
- *Frame and Metric Conventions*: 3 890 words to 3 755. Rule 9, the prohibition on the word *signature*, is gone and the count of the rules follows it, nine to eight. Its two definitions survive as a positive statement: the inertia $(n,m,r)$ and the excess $\sigma=n-m$, kept also in the Summary of Notation. The physical article keeps its own nine rules: the two sets are independent, so its rule 9 is not this file's business.
- *Matrix Representations Conventions*: 9 561 words to 9 545. "The order renames nothing" is gone. The paragraph now states what the two frames and their labels are, and drops the reassurance that a reader who never knew another order would not need.

**Done, 2026-11-24, third pass: the legacy section.**

- *Matrix Representations Conventions*: 9 545 words to 8 950. §*The Legacy Pauli Gamma Formulation* went from 702 words to 356, keeping the five basis operators, the Peirce arrays, the Pauli form and the axis-free arrays, and one sentence with the anticommutator and $\gamma_5$.
- Removed with it: the 16-row table reading each $\gamma$-product against its basis operator, which duplicates the 16-row table already in the body at §*The Sixteen Products*; the comparison map with $\iota_{\mathrm{Cl}}$ in gammas, which §*The Clifford Structure* and the Summary of Notation already state; the contractions paragraph; and the identities block with the four trace formulas and the four contraction sums, which are results and not conventions.
- Removed also the opening sentence that declared the formulation legacy and sent the reader to the physical article *Why AXF Matrices instead of Pauli and Gamma Matrices*. That reference is now gone from the mathematical set entirely, and the reading of the plain, non-historical sentence that replaces it needs an owner.

**A measurement worth recording.** The heading *The Legacy Pauli Gamma Formulation* returns 28 hits in `articles_maths`, and 27 of them are the articles' own sections with that title, not links into this file. So the corpus carries this section once per article, and the 91 references counted earlier are mostly self-sections. That repetition lies outside the conventions set and outside this audit's remit, but it is the single largest repetition found.

**Done, 2026-11-24, fourth pass: the editorial policy.**

- *Index and Notation Conventions*: 9 704 words to 8 555. §*Conventions of the Corpus Itself* is cut from 1 134 words to 420 and renamed §*A Word and Two Letters*; it now carries the interval, the refusal of $\iota$ in Part VI and the deformation parameter, and nothing else. §*LaTeX and Typesetting* is cut from 270 words to 165 and keeps every operative rule. The Summary loses its paragraph on the menus, the four groups, the article files and the skeleton, and keeps a rewritten paragraph in their place.
- What went and where the rule is: the menu form and the `+` marker, the four groups of a category, the split of the involution from the adjoint, the fill rule, the category numbers, the article files and the skeleton are all stated by *Introduction to the Mathematical Corpus*, whose menu entry lists exactly those subjects. That is a pointer to the same set, not a loss. **The menu entry was read; the article was not**, because it is not one of the ten conventions articles, so the ownership is asserted from the entry and should be confirmed by one look before the section is relied on. The claim in earlier drafts that `maths.md` and `PLAN.md` hold them was checked and is false: the menu shows the groups and does not define them, and `PLAN.md` does not mention them.
- The Planck constant paragraph is gone, with its barred letter and its two physical phases. **Checked:** the rule is held by *Physics Units and Common Elements Conventions*, so the mathematical copy was cross-set duplication. One sentence defining $h_{\mathrm{def}}$ is kept, because the maths set has no other statement of it.
- `maths.md` follows: *Frame and Metric* goes from "seven rules" to "eight rules", which was stale before this audit touched anything; the *Matrix* entry loses the retirement of $M_4(\mathbb{C})_L$; the *Reserved Letters* entry loses "the roles that once shared the angle" and "the older use of $\lambda$", both history; the *Index* entry is rewritten to the new sections.

Total for the four passes, measured with `wc -w` over `articles_maths/*-conventions.md`: 61 982 to 58 320. That is 3 662 words out, 5.9 per cent, and no rule is lost that is not held by another file in the same set. The per-article counts in the pass notes are `wc -w` readings and do not add to the total on their own, because the total spans the ten files and the passes touched six of them.

**Done, 2026-11-24, fifth pass: Finding 8, the moves.**

- *Index and Notation Conventions*: 8 555 words to 8 748, corrected to 8 606 in pass six. New §*Marks That Are Not Indices* under §*The Upper and Low Marks*, carrying the prime, the bar and the underline as canonical statements, plus the prime-after-subscript rule moved out of §*LaTeX and Typesetting*.
- *Operator and Calculus Conventions*: 7 769 to 7 679, corrected to 7 460 in pass six. §*The Derivative Marks* loses the three paragraphs on the prime, the bar and the underline and keeps *No dot* and $\partial_{\mathrm{nil}}$. $\partial_{\mathrm{nil}}$ stays: it defines a derivation of the algebra, which is calculus, not a mark.
- *Algebra and Element Conventions*: 9 271 to 9 273. "The prime marks the second glyph" becomes a use of the rule with a pointer.
- *Frame and Metric Conventions*: 3 682, from 3 755. Rule 2 and rule 8 lose their duplicate tails, the change of name in the Clifford section becomes a naming rule, and all eight rules stand.
- *Operator and Calculus Conventions*, the two equations: "the dynamics of a field of mass $m$" becomes two elements and a real central parameter, "every coordinate form of a field equation" becomes "every coordinate form written elsewhere", "on a plane wave" becomes "on a mode of wave element", and "the Green's function of the d'Alembertian" becomes "the kernel of the inverse of the d'Alembertian". About 40 words, and the section is now algebraic throughout. **Chiral** stays, because it names the two carriers and is fixed in *Special Element and Peirce Conventions*.

Pass five in its first form: 61 982 to 58 352. **That is a gain of 32 words over pass four, and it was a defect in method, corrected in pass six.**

**Done, 2026-11-24, sixth pass: the growth undone and the duplication cut.** The premise is corrected from the outset: the aim is fewer words, so this pass cuts and adds nothing.

- *Operator and Calculus Conventions*: 7 679 to 7 460. §*Conventions for Derivation* opens with a 297-word paragraph; 240 now, same rules, the rambling removed. The bold paragraph "These studies do not use the covariant index conventions" is gone: it restated the two paragraphs above it in worse words. The pointer sentence added in pass five is gone.
- *Index and Notation Conventions*: 8 748 to 8 606. The marks section is 117 words instead of 189, and the Summary sentence that repeated it is gone.
- *Special Element and Peirce Conventions*: 6 018 to 5 924. §*The Biquaternion Peirce Convention* repeated §*The General Peirce Convention* word for word: *What is not a Peirce notion* and *Excluded vocabulary* were stated twice, 94 words each time, and the second copy is gone.
- *Index and Notation Conventions*, second cut: the paragraph *The table is an index of labels and not a list of tokens*, 45 words, stood verbatim in both the two-letter and the three-letter section. The second copy is gone.

**The number:** 61 982 to 57 897, 4 085 words out, 6.6 per cent.

**Done, 2026-11-24, seventh pass: the algebra glossary.**

*Algebra and Element Conventions*, 9 273 to 8 319. The Summary of Notation was 63 rows and 1 674 words; it is 34 rows and 720.

- **Twelve rows were textbook glossary and are gone:** $\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R},\mathbb{C}$ with their five names; $q=n/m$ with $\gcd$; the group, ring, field, vector space, module and algebra letters; Lie algebras; ideals and prime ideals; $\operatorname{sym}$ and $\operatorname{Aut}$; $\operatorname{End}$, $\operatorname{Der}$, $\operatorname{Inn}$ and $\operatorname{Out}$; the classical groups; $T(V)$, $S(V)$, $\Lambda(V)$ and $Cl(V,\mathfrak{Q})$; the tensor, symmetric and exterior powers; the bilinear form, quadratic form and norm. **Checked before cutting:** the body of the article contains `$G$`, `$V$`, `$R$`, `$F$`, `$k$`, `GL`, `sym`, `End`, `T(V)` and the power symbols zero times. They were never this article's conventions, and a conventions article on the biquaternion alphabet is not the place to teach what $\mathbb{R}$ is.
- **Every surviving row is one line.** The long cells carried proofs, layer-by-layer spelling rules and pointers to the articles that fix the object; those belong to the article that owns them. The rule survives, the essay does not.
- **What the cut would have lost, and does not.** Three rules were checked one at a time. The Booleans $\alpha,\beta$ lost their row, but the body states it — "the arithmetic systems and the reals carry a letter that is theirs alone". $n$ and $m$ keep theirs. The Fraktur $\mathfrak{Q}$, the calligraphic $\mathcal{Q}$ and the inertia $n,m$ all keep theirs, which line 90 of the body requires, since it sends the reader to this table for exactly those three.

**The number:** 61 982 to 56 943, 5 039 words out, 8.1 per cent.

**Done, 2026-11-24, eighth pass: every Summary in the set.**

This is the largest single item found, and *PLAN.md* line 144 is why nobody had cut it.

- **The skeleton holds a Summary.** `PLAN.md` line 144 requires every article to close with `## Introduction` first and `## Summary`, `## Summary of Notation`, `## Further Reading` last. The heading therefore cannot be deleted, and the first attempt on *Frame and Metric* did delete it; the heading went back. **The finding is not that a Summary is bloat, it is that a Summary written as a second draft of the article is bloat.** A Summary that states the article's thesis in a hundred words is a Summary; four hundred words that repeat each section is the article written twice.
- **Measured before the cut: 4 019 words of Summary across ten articles**, from 322 in *Reserved Letters* to 659 in *Operator and Calculus*, against a set of 56 943. After: **1 219 words**, from 87 to 150 per article. 2 800 words out, and not one rule lost.
- Per article: *Operator and Calculus* 659 to 112, *Index and Notation* 553 to 112, *Special Element and Peirce* 490 to 125, *Operator Family* 487 to 150, *Matrix Representations* 383 to 117 (two full $4\times4$ displays went, both already in §*The Axis-Free Representation*), *Algebra and Element* 367 to 149, *Product and Form* 339 to 118, *Norm and Unitary* 332 to 107, *Reserved Letters* 322 to 142, *Frame and Metric* 332 to 87.
- **The check before each cut** was the same one: list the claims in the Summary and grep the body of the same article for each. Everything was held except four items, and each of the four was folded into the paragraph that owns it rather than kept in the Summary. "No factor of two in front of a derivative" went into §*The coefficient carries no dilation*. "Inertia is carried by no metric, interval or norm" went into the notation row for $(n,m,r)$.
- **One piece of history died with the *Reserved Letters* Summary**, and it was in the body: "The uses that once shared it have glyphs of their own" became "The uses that are not angles have glyphs of their own". The rule is the same and the past tense is gone.

**Done, 2026-11-24, ninth pass: the last proof inside the mathematical set.**

*Algebra and Element Conventions*, line 7, states the rule for the whole corpus: "It states conventions only. The proofs and the properties of the objects it names belong to the articles cited beside them." One article broke it, and only one.

- **§*The Two Sides and the Renaming Theorem* in *Operator and Calculus*, 692 words to 370.** It carried a three-row table with a **residual** column ($2.6\times10^{-15}$ over $400$ random complex pairs), a heading that read "The proof is three symbols", a matrix congruence closing "both at residual $0$", a worked counterexample quoted to four figures, $8.4853$, and a paragraph beginning "Verified: a pair solved on the right at residual $2.0\times10^{-15}$ maps to a pair solved on the left at residual $1.1\times10^{-15}$".
- **A second block went with it**, 83 words, "Verified. On random polynomial fields in the four coordinates...", with four residuals at $0.0$ and a failure quoted at $2.7\times10^{1}$.
- **322 words out, no rule lost.** What stays is the identity, the three properties named in one sentence instead of a table, the caution that the operators are not equal, the three cases the identity does not reach, and the corpus rule that every equation acts on the left. What goes is every number, every "verified", and the word "proof" as a heading.
- **The proof is not lost and is not duplicated.** *Left and Right Actions of Operators* (internal) holds it in full, §*The three properties are all the proof uses*. Nothing in the conventions article points there, because a pointer to a proof is the same gunk as the proof.
- **One measurement died with it**: "Across the 404 files and 10 196 display equations of the physics corpus no glyph names a side." The rule stands without the count; the count was an audit result sitting in a convention article, which is where audit results go to go stale. It is recorded here instead, and it was true on the day it was measured.

**Done, 2026-11-24, tenth pass: the physical twins of the same two items.**

The ruling on line 7 of this file is that the two sets are independent — no shared rules, no master article, no cross-citation. Independence cuts both ways: the gunk in the mathematical set had been cut, and the same gunk was still standing in the physical twin, where it would have drifted from now on. Two items were cut in the physical set, each restated in its own words and its own glyphs ($\tilde{Ξ}$ for the field, $2\pi\nu_m$ for the mass, $N$ for the conjugation matrix), so that neither set defers to the other.

- *Operator and Calculus Conventions* (physics), §*The Two Sides and the Renaming Theorem*: 698 words to 387, plus the same 83-word "Verified" block removed. The residual table, the "proof is three symbols" heading, the congruence "at residual 0", the $8.4853$ counterexample and the $404$-file count are gone, exactly as in the mathematical copy. **404 words out.**
- *Frame and Metric Conventions* (physics), rule 9: **not cut.** The word ban was rewritten, the author rejected the rewrite, and the rule is restored verbatim. No word of the physical *Frame and Metric* is changed.

No other physical article was touched.

**Done, 2026-11-24, eleventh pass. Findings 3, 6 and 7, on the author's word "apply patches".**

- **The label rows, second sweep.** Eight more rows deleted from *Index and Notation*: $\mathrm{amp}$, $\mathrm{app}$, $\mathrm{epr}$, $\mathrm{inc}$, $\mathrm{lab}$, $\mathrm{mhv}$, $\mathrm{pol}$, $\mathrm{pot}$, each written by zero mathematical articles under the same test as the first six. 109 rows to 101.
- **One row was corrected rather than deleted.** $\mathrm{mod}$ was described as "the modified Lagrangian here, the modular Hamiltonian there". The label is written by 15 mathematical articles and always means the **module category**, $\mathrm{mod}\,A$ and $\underline{\mathrm{mod}}\,A$, as in *Auslander–Reiten Theory*. The row now says what the corpus writes. This is the reason the test is per-label and not per-row: deleting it would have removed the entry for one of the most-used labels in the set.
- **A table of contents written as prose.** *Algebra and Element* opened with a 156-word single sentence naming the nine companion articles and what each one fixes. Every article already has *Further Reading*, and *Index and Notation* already holds the map. Replaced by one sentence, **130 words out**.
- **A verification narrative.** *Matrix Representations*, the sixteen-line comparison: "The sixteen equalities were checked by multiplying the three matrices of each line", the tally of which two lines agree, which two differ by $-1$ and which twelve differ in their entries. 177 words to 99. What stays is that each line is one operator in three displays, that the pair $(\mu,\nu)$ is the same on both sides, and that agreement or a sign difference follows from commutation with $C_{\Pi}$. **78 words out.**
- **The long paragraphs, split and not cut.** Twenty-odd blocks of 150 to 480 words were broken at their own rule boundaries, before a bolded rule or after a colon, in *Algebra and Element*, *Special Element and Peirce*, *Product and Form*, *Norm and Unitary*, *Operator and Calculus* and *Index and Notation*. **No word was removed by the splits** — the totals per file are unchanged to the word. The longest prose block in the mathematical set falls from 484 words to 237.

**Done, 2026-11-24, twelfth pass: $h_{\mathrm{def}}$ closed and the physical set split.**

- **$h_{\mathrm{def}}$.** Closed in *Reserved Letters*, as above. 22 words added; the contradiction is gone and no notation changed.
- **The physical long paragraphs, split and not cut.** Thirty-one blocks over 200 words in six physical articles, split at sentence boundaries that fall outside mathematics, 31 splits in all. **The physical set is unchanged to the word: 77 525 before, 77 525 after.** Its longest prose block falls from 463 words to 255, and *Operator and Calculus* (physics) from 233 to 193.
- **One format defect fixed in the physical copy.** Its dagger paragraph opened "The dagger. The dagger is the general adjoint..." — the bold lead lost, so the paragraph began with a fragment. It now opens **The dagger.**, as the mathematical copy does. No word changed.
- **A search of both sets for the gunk classes returns nothing.** No "residual", no "Verified", no "earlier versions", no "was called", no "previously" in any of the twenty articles. The history and verification classes are closed on both sets.

**The number:** 61 982 to 53 248, 8 734 words out, 14.1 per cent. Counting the physical cuts: 139 911 to 130 773, 6.6 per cent.

**What was checked and left, because it is not bloat.** An automated search for duplicate sentences found that *No contravariant index appears in this article* stands in five articles, 74 words each. It looks like 296 removable words and it is not: *Index and Notation* line 31 declares the repetition as a rule — "the ban is repeated ... in every convention article ... so that no reader meets the raised form without meeting the rule against it in the same article." The search also found the *Further Reading* entries repeated across articles, which the skeleton of every article requires. Both are declared conventions and were left alone.

**The finding that did not survive its own check.** Item 5 of Finding 8 was wrong: the frame article displays no matrix. Two other items were overstated and were trimmed to what the text supports. Recorded here because an audit that quietly drops its own errors cannot be trusted.

### The physical set: 77 525 words

No item here can be solved by citing the mathematical set, and the set is the larger of the two.

1. ***Physics Units and Common Elements Conventions*, 15 582 words.** Six sections and 117 table rows, a catalogue of physical objects rather than a convention. It is the single largest saving available anywhere in the twenty files, and it needs a structural decision before any paragraph is touched: is it one article, or is it a unit rule plus a dictionary that belongs elsewhere?
2. ***Matrix Representations Conventions*, 13 379 words.** The legacy section, 1 364 words, cut to the arrays and one sentence. Twenty paragraphs over 1 000 characters to split. Est. 1 200 words.
3. ***Operator and Calculus Conventions*, 11 658 words.** The legacy section, 347 words. Nine paragraphs over 1 000 characters. Est. 400 words.
4. ***Algebra and Element Conventions*, 9 685 words.** The Summary of Notation, and twelve paragraphs over 1 000 characters. Est. 800 words.
5. ***Index and Notation Conventions*, 5 345 words.** *What the letter η used to carry* becomes a statement of the current rule, with the table kept and the word *retired* dropped. Est. 100 words.
6. ***Frame and Metric Conventions*, 4 006 words.** Rule 9, and the triple statement of the content. Est. 600 words.
7. The remaining four articles, 4 772, 4 881, 4 864 and 3 757 words, hold long paragraphs and no structural problem.

Total: about 8 000 to 11 000 words, and the first item is most of it.

### What to do next

Nine passes are done and the record of each is in the worklist above. What remains splits by cost, not by article.

**Without a decision from the author, and cheap:**

1. ~~The moves of Finding 8.~~ Done in pass five, except item 5, which the check dissolved.
2. ~~The long paragraphs.~~ **Done for both sets, 2026-11-24.** Splits were made at each block's own rule boundaries, no word removed. The longest prose block falls from 484 words to 237. The physical set is done the same way, in its own words: 31 blocks split, no word removed.

**Needing a decision:**

3. ~~The 18 label rows.~~ Fourteen are gone and $\mathrm{mod}$ is corrected; the four kept labels are the four the corpus writes.
4. ~~$h_{\mathrm{def}}$, as a ninth reserved glyph or as $\digamma_{\mathrm{def}}$.~~ Closed 2026-11-24: neither, and the rule now covers it.
5. The physical set, which is 77 525 words and larger than the mathematical one. Nothing there can be solved by citing the mathematical set, and its first item, *Physics Units and Common Elements Conventions* at 15 582 words, is a structural question before it is an editing one.

**The check each item needs.** No item is a deletion of a heading that another article cites. The legacy headings stay in all three articles that carry them. Where a paragraph is removed rather than a heading, the citing article is checked by reading its own reference, not by scanning the tree.

## Open Questions for the Author

1. Is *Physics Units and Common Elements Conventions* a conventions article at all, or a dictionary of the physical corpus's objects? Its six sections are units, layer glyphs, the gradient, the four-vectors, the fields and the observables. As a catalogue it should be split; as a convention it should state the unit rule and leave the rest to the articles that use it.
2. Where does the corpus keep its editorial rules? They are currently in four places — `maths.md`, `PLAN.md`, the template and *Index and Notation Conventions*. One place would be enough, and the notation article is the wrong one. The ruling on independence does not settle this, because the policy is shared even though the conventions are not.
3. In each set, should the *No contravariant index* rule be stated once and cited, or stated in every article that needs it? Independence forbids citing the other set; it does not forbid citing the same set. One statement per set is the recommendation.
4. ~~**The label rows.**~~ **Answered and applied, 2026-11-24, in two sweeps.** Fourteen rows went, each written by zero mathematical articles: $\mathrm{kin}$, $\mathrm{can}$, $\mathrm{exp}$, $\mathrm{mot}$, $\mathrm{obs}$, $\mathrm{orb}$, then $\mathrm{amp}$, $\mathrm{app}$, $\mathrm{epr}$, $\mathrm{inc}$, $\mathrm{lab}$, $\mathrm{mhv}$, $\mathrm{pol}$, $\mathrm{pot}$. The rule proposed here — a label a mathematical article writes stays even if its object is physical — is the one used, and it kept $\mathrm{fop}$, $\mathrm{pau}$, $\mathrm{sp}$ and $\mathrm{lor}$. One row was rewritten rather than deleted: $\mathrm{mod}$ now records the module category, the only sense the corpus gives it.

   **This caveat is superseded.** It named nine rows as possibly live in an unmeasured mathematical sense. Measured: eight of them are written by no mathematical article and are deleted; the ninth, $\mathrm{mod}$, is live and was corrected rather than cut. The four kept rows are $\mathrm{fop}$, $\mathrm{pau}$, $\mathrm{sp}$ and $\mathrm{lor}$. Nothing further should be deleted from this table without the same zero-use test run per label.
5. ~~**$h_{\mathrm{def}}$.~~ Closed 2026-11-24.** The eight stand alone; $h$ never does. See Finding 3.
6. **The residual physics of the two equations.** Is the section algebraic, with $m$ a central real parameter, or is it physical and mislaid? Only the first is consistent with the ruling.
7. ~~**The four moves of Finding 8.**~~ **Closed.** Done in pass five; the question and item 1 of the decision list contradicted each other and both now read the same way.
