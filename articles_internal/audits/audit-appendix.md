# __Audit: Appendix Bookkeeping — Where the Edit Leaks Into the Article__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Internal note, measured 2026-11-29, not an article.** It is not in a menu, it is not built, and it is not published: `articles_internal/` sits outside git and outside the site. The measurement is `python3 _reserve/py/audit-appendix.py`; it exits 1 when a published corpus holds a violation, so it can be run before a build.

## 1. The Rule

**An appendix may carry physics. It may not carry the edit.**

An appendix is a **section of the argument**: a convention check, a derivation, a symbolic verification, a table of constants, a proof that a sign is what the text says it is. These earn their place because a reader can check them against the article's own displays.

Bookkeeping is a **section about the argument's history**: a response to a referee, a verdict on a reviewer's points, a disposition table of findings, a revision log, a sentence about what an earlier draft got wrong. It fails the same test from the other side — **the reader cannot check it**, because the draft it refers to does not exist for them. All it can do is tell them the text in front of them is a correction of something they will never see.

**The test, in one line.** *Would this paragraph still make sense if the article had never had an earlier version and had never been reviewed?* If yes, it is an appendix. If no, it is bookkeeping.

**Why the test is not a matter of taste.** Three reasons, in order of weight:

1. **A claim must stand alone.** An article's status is not raised by its own admission that it used to be wrong; a reader who needs the correction needs the corrected statement, which the article already gives.
2. **A revision log dates the article and orphans the reader.** "Six claims of the first version are corrected here" invites the reader to look for a first version that is not published and will not be.
3. **The corpus already has a place for the record.** `articles_internal/audits/` is where review work lives — 44 files, none of them built into the site. The record is not destroyed by being moved there; it is filed where it can be read by the person who needs it and ignored by the person who does not.

**What the rule does not forbid.** It does not forbid the words *reviewed*, *checked*, *verified*, or *referee* in every context. It forbids the article **speaking about its own editing**: *the referee expected*, *the reviewer's bottom line*, *an earlier draft claimed*, *this appendix*, *not borne out*.

## 2. The Measurement

```
python3 _reserve/py/audit-appendix.py            # one row per article
python3 _reserve/py/audit-appendix.py --fine     # one line per hit, with advice
python3 _reserve/py/audit-appendix.py --corpus maths
```

The script reads every `##`/`###` section of every article in `articles_physics/` and `articles_maths/`, and classifies:

| class | what it looks for | sets exit 1? |
|---|---|---|
| `meta-appendix` | an appendix whose title or **opening sentence** names the editing | yes |
| `meta-heading` | a heading naming a review, referee, revision history, or editorial note | yes |
| `meta-section` | a short section that opens by talking about the review | yes |
| `meta-table` | a table headed *finding / severity / disposition*, or *point / verdict* | yes |
| phrase violations | *the referee*, *the reviewer*, *was reviewed*, *disposition*, *first/second report*, *the draft*, *this appendix*, *not borne out* | yes |
| advisories | *an earlier draft*, *severity*, TODO/FIXME, placeholders | no |

**The opening-sentence rule is the one that matters.** An appendix titled *Convention Check* is physics by name; if its first sentence is "the referee is right to want the sign checked", it is bookkeeping wearing a physics title, and it is reported. Title alone would have passed it.

**Measured state, 2026-11-29:** 16 violations in 1 article, 4 advisories in 4 articles, out of 3,468 published articles. The violation count is concentrated because the failure is not diffuse: it happens when one article is revised in public, and then it happens many times inside that one file.

**After the cleanup of the same day: 0 violations, 2 advisories, and the 2 advisories are the word *severity* used as ordinary English. The script exits 0.**

## 3. Findings — Violations, All Now Removed

**All 16 were in one article**, `articles_physics/su4-fluid-equations-from-the-primordial-action.md`, grouped into **five sites**. All five were fixed on 2026-11-29; the article's word count fell from 9,789 to 8,700 and no result was lost. The dispositions below are what was done, not what was proposed.

### Site 1 — the status note (L5), 1 hit

> "Status of this revision. … **Six claims of the first version are corrected here**, each at the section named: (i) … (vi) …"

**Done.** Split the block. **Kept** the scope sentences — fluid-like chart, not a hydrodynamic limit, not a derivation of Euler's equations, the scare quotes, the internal frame derivative, the momentum balance — under the heading **What this chart is, and is not.** **Deleted** the ten-item revision list (two passes, items (i)–(x)). Each correction is stated in its section, in the corrected form; the list added the one thing a published article must not add, which is the shape of the error it replaced. 361 words became 89.

### Site 2 — a comparison to the draft (L130), 1 hit

> "…so the 'one object' thesis is **stronger than the draft claimed**, not weaker."

**Done.** The clause is gone and the finding stands: *"Written consistently, the two transports are literally the same term, which is the 'one object' thesis."* The physics — that the two transports are the same term — is untouched.

### Site 3 — Appendix A, the framing (L337–339), 4 hits

Title: *Convention Check of the Two Transport Terms* — **physics**. Opening: *"The referee, and any careful reader, is right to want the sign and the $i$ checked once, explicitly…"* — **bookkeeping**. Also *"this appendix"*, twice.

**Done.** **Kept the appendix**, which is the kind the rule permits: four steps, a stated convention, the $i$ and the sign settled against displays the reader can see. **Deleted the addressee.** It now opens *"The sign and the $i$ of the two transport terms are checked once, explicitly, against the stated conventions, in four steps."* The two later references were rewritten to speak of the check and the factor, not of a version that got them wrong: "the first version's $+ig_{4}f_{abc}A_bj_c$ … an artefact, now corrected" became "**Writing $+ig_{4}f_{abc}A_bj_c$ keeps the commutator's $i$ while using the structure-constant form**, and that is the only 'factor $-i$' there is"; and the closing "The 'factor $-i$' of the first version does not exist" was deleted, since the step has already shown it.

### Site 4 — Appendix B, one sentence (L391), 2 hits

> "**The referee's concern, resolved.** The referee expected $h_{4\Sigma}$ *not* to carry $\mu_{s}$… It does not: …"

**Done.** **Kept the verification**, which is symbolic and checkable. The two sentences are now mathematics: *"**A natural expectation, and why it fails.** $h_{4\Sigma}$ might be expected not to carry $\mu_{s}$, on the ground that $\mu_{s}(\operatorname{tr}\Xi)^{2}$ 'contributes only diagonally.' **It does carry it:** $\partial^{2}u_{1}^{2}/\partial\rho_{i}\partial\rho_{j}=2$ for every $i,j$…"* The $\sqrt3$, the sixteen entries and the conclusion are unchanged; only the authority went. The closing "the only thing it was missing was the statement of the basis, now added" also went — the basis is simply stated above.

### Site 5 — Appendix C entire (L395–420), 8 hits

Title: *Response to the Referee*. Three tables: a verdict table of twelve points, a *Second report* block of five, and a closing paragraph on *"the reviewer's bottom line"*.

**Done.** **Deleted the section in full** — 494 words, the verdict table, the second-report block and the closing paragraph on the reviewer's bottom line. The record is filed as **`articles_internal/audits/audit-su4-fluid-referee.md`**, with a header saying what it is, why it was removed, and which sections now carry each adopted point. Nothing a reader needs was in it: every row's "where addressed" already named the section that states the corrected result.

**The one row that needed checking** was *"4b. Hessian off-diagonal should not carry $\mu_{s}$ — not borne out"*, the only place the verdict appeared. The argument is complete in Appendix B — the symbolic Hessian, the Gram factors and the sixteen entries — so the row was redundant, and the article's Appendix B now makes the argument without the verdict. **No claim depended on the deleted table.**

## 4. Findings — Advisories

| article | line | what | advice |
|---|---|---|---|
| `the-charge-theorem-…-weak-pair.md` | 193 | "Twenty-two was **an earlier draft's** error" | **fixed:** "**Twenty-two is sometimes quoted**, from a $10^{15}$ GeV proton-decay bound that this sector does not carry" |
| `the-hermitian-pair-of-operators-…-hermitian-adjoint.md` | 70 | "**An earlier draft** of *Hermitian Algebras* claimed…" | **fixed:** "The claim that $\mathrm{Sd}_x$ is $\sigma$-semilinear in $y$ is false" — the counterexample follows and does the work |
| `the-gap.md` | 17 | "in increasing order of **severity**" | physics — no action |
| `principal-ideal-domains.md` | 158 | "the failures, in increasing order of **severity**" | physics — no action |

**Why these are advisories and not violations.** *Severity* is ordinary English for a ranking of failures, and both uses are that. *An earlier draft* is a violation only when the draft is unpublished; when it names another article in the corpus, the sentence is a correction whose provenance happens to be visible, and the fix is a citation rather than a deletion. The script cannot tell the two apart, so it reports and leaves the judgement — which is the right division of labour for a rule this narrow.

## 5. The Case That Produced This Audit

The article that prompted the rule was mine: `the-fluid-equations-of-the-case-with-no-force-…-continuities.md` carried an **Appendix A: A Review of This Article** — a 2,091-word record of three review rounds, sixteen findings, severities, dispositions, and a table of what a rewrite had broken. It was written in good faith and it is indefensible as an article: it told every reader that the text was a third revision, it named the bookkeeping of an edit the public cannot see, and it put the article's own quality control ahead of its claim.

**Removed 2026-11-29.** One sentence of it was worth keeping and was kept, restated as physics rather than as a review finding: the helicity identification is an identification and not a derivation, and what *is* derived is that the term is a total derivative, enters no equation, and splits into fifteen abelian Chern–Simons terms at $g_{4}=0$ — now a closing paragraph of §*Helmholtz, Restored in the Ordinary Sense*. Everything else was the edit talking about itself.

**The lesson, and it is the reason this note exists.** The same material is legitimate and useful in `articles_internal/audits/` — this file is an example of it. **The failure was not writing the review; it was filing it in the article.**

## 6. The Removal Procedure

For each violation, in this order:

1. **Identify what is physics.** The result, the sign, the factor, the count, the verification.
2. **Restate it without the addressee.** No referee, no reviewer, no draft, no "as noted above in review". A claim, its convention, and its check.
3. **Move the record.** Copy the disposition table and the reports it answers into `articles_internal/audits/audit-<slug>.md`, with the date and the command that measured the state. The internal note keeps the history; the article keeps the claim.
4. **Delete the section from the article**, and delete any cross-reference to it.
5. **Re-run** `python3 _reserve/py/audit-appendix.py`; the article must leave the violation list.
6. **Re-run the structure lint** of the article (balanced displays, no unpaired dollar signs, table columns), because deleting a section is the kind of edit that breaks a table's last row.

**The check that closes it.** After the removal, the article must pass the one-line test of §1 in reverse: *can a reader who has never seen a draft follow every sentence?* If a sentence survives only because of something that happened before publication, it is still bookkeeping, wherever it sits.

## 7. Standing Use

- **Before a build:** `python3 _reserve/py/audit-appendix.py` must exit 0 for `articles_physics` and `articles_maths`.
- **After any review round:** the review's own record goes to `articles_internal/audits/`, never into the article.
- **When adding an appendix:** it must pass §1's test before it is written, not after.

**Measured 2026-11-29, before:** 16 violations, 1 article, 5 sites; 4 advisories, 4 articles, 2 of which need no action. **After:** 0 violations and 2 advisories, both the physics use of *severity*; `audit-appendix.py` exits 0 on both corpora. **The corpus was otherwise clean throughout** — 3,467 published articles carried no bookkeeping at all, which is the evidence that the rule is the corpus's own practice and that the exception was recent and mine.
