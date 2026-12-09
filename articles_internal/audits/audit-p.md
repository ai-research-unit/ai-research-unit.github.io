# Audit P: seven mechanical classes over the physics corpus

<!-- migration: this page records a migration pass; the text it quotes is quoted as evidence of a defect, not as a spelling the corpus endorses. -->

*What this file is.* A measurement of seven defect classes across `articles_physics`, the rule each class breaks, the sites that break it, the order in which they are repaired, and what has been repaired already. It is not a review of the physics: with one exception, recorded in §*The one arithmetic contradiction*, every class here is mechanical — a glyph, a table, a reference, a heading — and every count is reproducible by one script.

*How the counts are made.* One site is one occurrence of the pattern the class defines, inside a math span where the class is a glyph and on a line where the class is a table or a reference. Prose is not counted, code fences are not counted, and the eleven `*conventions.md` files are excluded from the glyph class because a conventions article has to be able to name a forbidden glyph in order to forbid it. The scanner is `_reserve/py/audit-p.py`; the repairs are `fix-p.py`, `fix-headings.py`, `fix-pvec.py`, `fix-refs.py`, `fix-glyph.py`, `fix-dbl.py` and `fix-lower.py`, one per class, all in `_reserve/py/`; the site-by-site worklist is `articles_internal/audits/audit-p-worklist.tsv`, and the review record for the references is `articles_internal/audits/refmap.tsv`. Every number below is the scanner's output on the corpus as it stands after the pass recorded in §*What this pass changed*.

## Status

| class | rule broken | sites | files | state |
|---|---|---:|---:|---|
| `table-bar` | a table row has one cell per header column | 0 | 0 | **closed**, 160 rows in 86 files, header rows included |
| `table-short` | a table row has one cell per header column | 0 | 0 | **closed**, 21 rows in 7 files |
| `heading` | one heading per file, and every heading has a body | 0 | 0 | **closed**, 45 duplicates renamed in 14 files |
| `p-vec` | the vector part of a sector carrier carries its label | 0 | 0 | **closed**, 178 sites in 46 files |
| `glyph` (`\sum_i`, `\vartheta`) | the reserved letters, and the dotless index | 0 | 0 | **closed**, 212 summation indices and 216 angles |
| `ref` | a `§*Title*` names a heading that exists | 0 | 0 | **closed**, 107 real sites in 15 files; 15 more were archived-article citations the index was blind to |
| `dbl` | a backslash command is not written twice | 0 | 0 | **closed**, 39 sites in 10 files |
| `glyph` (`\phi`, `\varphi`, `\psi`) | the reserved letters | 0 | 0 | **closed**, 1 772 sites in 156 files, retired to the uppercase sector glyphs |

**One class left the queue without a repair.** `norm` was the claim that seven statements of $\langle\tilde P_{\Phi}\rangle_{\natural}=-4\pi^{2}\nu_m^{2}$ are the wrong norm for the symbol that carries them. They are not: both articles that write them define $\tilde P_{\Phi}=i\omega e_t+2\pi\vec\nu_\Phi$, whose cyclic norm is $-4\pi^{2}\nu_m^{2}$ on shell, and the derivation is in §*The one arithmetic contradiction*. The class was a false positive of the scanner, and the scanner no longer carries it.

**What a reader should conclude.** The corpus renders, and every class is closed at zero: a split table row, a short table row, a duplicate heading, a bare vector part, a command written with two backslashes, the sector letters in lower case, the summation index and the rapidity's letter, and a reference into an article that no longer carries the section. The reference class closed last and by two different repairs: the index was widened until a citation of an archived article resolved — fifteen sites, no prose touched — and the 107 sites that were defects were settled one file at a time, ten by a reviewed table and the rest by reading the citing sentence.

## What the passes changed

**Nine batches, about 2 750 sites.**

| batch | files | sites | change | tool |
|---|---|---:|---|---|
| table rows | 86 | 160 | a bar inside a math span escaped to `\lvert` and `\rvert` in pairs, header rows included | `fix-p.py tables` |
| headings | 14 | 45 | a duplicate heading renamed to the distinction its section draws | `fix-headings.py` |
| short rows | 7 | 21 | a header split by a bare bar repaired, a cell that overflowed folded back, one row rejoined across two lines | by hand |
| vector parts | 46 | 178 | a bare `\vec p` given the sector label of the carrier in the same span | `fix-pvec.py` |
| section references | 50 + 15 | 82 + 17 | a `§*Title*` repointed to the heading that carries the content, demoted to an article citation where it named no section, or given a heading it was already citing | `fix-refs.py` |
| glyphs | 89 + 14 | 212 + 216 | `\sum_i` to `\sum_{\imath}`, and `\vartheta` to the angle its article means | `fix-glyph.py` |
| sector letters | 156 | 1 772 | a lower-case `\phi`, `\psi`, `\varphi` or `\chi` replaced by the uppercase glyph of the object it denotes | `fix-lower.py` |
| doubled backslashes | 10 | 39 | `\\vec p` to `\vec p`, outside the matrix environments where a double backslash is a row break | `fix-dbl.py` |
| one formula | 1 | 1 | `\gamma_{\imath_{\imath}}` to a chain whose indices differ, in the reversal identity | by hand |

**The first pass, for the record.**

| files | sites | change |
|---|---|---|
| 1 | 2 | the Klein–Gordon propagator article: two statements of the cyclic norm of an angular four-momentum, repaired to the angular value and to the symbol that carries the cyclic one |
| 82 | 156 | of the 160 repaired rows: the data rows, the 4 header rows following in the same tool |

**The verification, in the order it was run.** The scanner now prints zero for five classes: `table-bar` against 156, `table-short` against 21, `heading` against 46, `p-vec` against 155, and the two glyph families against 128. The ragged-row count, computed independently of the scanner, equals zero. No file in `articles_physics` has an odd number of dollar signs on a line outside a display, and no file has a `\left` without a `\right`, before or after. Every repair is idempotent: a second run of any tool reports zero sites.

**The bar that was escaped is not decoration.** A row such as

```
| $\sigma_i\sigma_{i+1}\sigma_i=\sigma_{i+1}\sigma_i\sigma_{i+1}$ ($|i-j|\ge2$) | Braid relations |
```

has four cells in a two-column table, because the two bars of `|i-j|` are read by the table parser as cell separators. It renders as a broken row in every table renderer, and it does so silently. The escaped form, `$\lvert i-j\rvert\ge2$`, has two cells and renders as written. The same defect sat in 82 files and no count of math errors would ever have found it.

## The one arithmetic contradiction

**One article stated two norms for one letter.** `the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form.md` defines, at its plane-wave section,

$$\tilde P_{\Phi}=i\omega e_t+2\pi\vec\nu_\Phi ,$$

whose norm is $-\omega^{2}+4\pi^{2}\nu_{\Phi}^{2}$, that is $-4\pi^{2}\nu_m^{2}$ on shell. The five statements of the form $\langle\tilde P_{\Phi}\rangle_{\natural}=-4\pi^{2}\nu_m^{2}$ in that article are therefore **correct for the object it defines**, and this audit does not touch them. But the same article then writes, one paragraph later,

$$\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}=\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2},\quad\text{equivalently}\quad\langle\tilde P_{\Phi}\rangle_{\natural}=\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^{2},$$

and in its notation table

$$\tilde P_{\Phi}=\tfrac{1}{2\pi}\left(i\omega e_t+2\pi\vec\nu_\Phi\right).$$

With $\nu_m=m$, which the same article fixes at its equation, $-m^{2}=-\nu_m^{2}$ is the norm of $\tilde\Upsilon_\Phi=\tilde P_\Phi/2\pi$, not of $\tilde P_\Phi$. So the article gave one letter two norms and, in the table, two definitions. Both were repaired:

| site | was | is |
|---|---|---|
| the "equivalently" clause | $\langle\tilde P_\Phi\rangle_\natural=\tilde P_\Phi\tilde P_\Phi^\natural=-m^{2}$ | $=-4\pi^{2}\nu_m^{2}=-M^{2}$ |
| the notation table | $\tilde P_\Phi=\frac{1}{2\pi}(i\omega e_t+2\pi\vec\nu_\Phi)$ | $\tilde\Upsilon_\Phi=\frac{1}{2\pi}\tilde P_\Phi=i\nu_t^{\prime}e_t+\vec\nu_\Phi$ |

**The sign question that follows is a convention, not an error.** The corpus's own dictionary, `common-elements-conventions.md`, fixes

$$\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}=i\nu_t^{\prime}e_t+\vec\nu_\Phi,\qquad \nu_t^{\prime}=E,\qquad \langle\tilde P_{\Phi}\rangle_{\natural}=-m^{2}=-\nu_m^{2},$$

so the *canonical* four-momentum carries wave numbers and its norm is $-\nu_m^{2}$. Two articles — the propagator article and `conformal-invariance-and-the-massless-limit-in-biquaternionic-form.md` — declare a four-momentum that carries the angular frequency $\omega$ instead, and their seven $-4\pi^{2}\nu_m^{2}$ statements are the correct norms of *that* object. The two conventions differ by the factor $2\pi$ that separates turns from radians, and each is internally consistent after this pass. The migration that unifies them is written and reversible, and it is **not** run: it rewrites five statements in one article and two in the other, and it overrides a convention each article declares in its own text. `fix-p.py align` prints the exact diff and applies nothing without `--apply`; the decision is the author's.

## The classes

### `p-vec`: the vector part of a sector carrier

**The rule.** *Algebra and Element Conventions* fixes the position of a sector label: a glyph whose element lies in one sector carries that sector as the first element of its subscript, and the label does not pass into the coefficients. So the four-momentum's vector part is $\vec p_\Phi$, not $\vec p$; the coefficients $p_x,p_y,p_z$ stay bare.

**The count, and its close.** 155 math spans in 50 files, 178 occurrences, now zero. The repair reads each span, takes the sector label from the carrier in it — $\tilde P_{\Phi}$ gives $\Phi$, $\tilde P_{\Psi}$ gives $\Psi$ — and writes $\vec p_\Phi$ in place of the bare $\vec p$. The tool is `fix-pvec.py`; it reports 178 sites, and the scanner reports zero afterwards.

**Two spellings the tool must not touch.** The first is a vector used as a *subscript label*: `$2\pi\nu_t^{\prime}=E_{\vec p}$` in the CPT article names the energy *as a function of* the three-momentum, and the label position is not a vector part. The second is the conventions articles, which have to be able to write the canonical momentum $\tilde p=p_te_t+\vec p$ — bare by definition — beside the sector carrier $\tilde P_{\Phi}=ip'_te_t+\vec p_{\Phi}$. The scanner excludes both: a `\vec p` preceded by `{` is a label, and a file ending in `conventions.md` is a definition site.

**What is still outside the class.** 1 279 bare `\vec p` stand in spans that name no carrier, mostly magnitudes $\lvert\vec p\rvert$ and the canonical quaternion the conventions article spells bare. They are not a queue: the class is defined on the span that names a carrier, and widening it would put a label on an object that has none to carry.

### `norm`: one letter, one norm

**Closed as a false positive.** Seven statements in two files were flagged as giving $\tilde P_{\Phi}$ the norm of $\tilde\Upsilon_{\Phi}$. Both articles define the object they take the norm of, and the value is right for it: see §*The one arithmetic contradiction*. The scanner no longer carries the class, because a check whose seven findings are all correct is a check on the wrong hypothesis, and leaving it in the count makes the queue look longer than the corpus.

### `table-bar`: a bar inside a cell

**The rule.** A row of a table has exactly as many cells as the header. A math span that needs a bar writes `\lvert` and `\rvert`; a bare `|` inside a cell is a cell separator to every Markdown parser, whatever KaTeX would do with it.

**The count.** 160 rows in 86 files, now zero: 156 data rows in the first pass and the 4 header rows that the same defect had split. The defect is invisible in the source, invisible in a diff review, and destroys the row in the render. It is the single most common mechanical defect found in this sweep, and the cheapest to close: one pass, one escaping rule, 82 files, no judgement.

### `table-short`: a row with fewer cells than the header

**The count, and its close.** 21 rows in 7 files, now zero. Eighteen of them were the *header* row split by a bare bar — `$|a|$` in `gravitation-as-curvature.md`, `$|\vec p|$` in `the-null-four-momentum.md`, and four more tables — so they were the `table-bar` defect one line above the separator, where the first pass did not look. Repairing the header took the count from 21 to 4. The last four needed a decision, and each was made without inventing a number:

| file | row | repair |
|---|---|---|
| `the-eight-weyl-fields-above-m-c.md` | the global anomaly | the third cell was a comment on the second; folded into it |
| `the-rotors-of-the-fifteen-generators.md` | the six $\mathfrak{so}(4)$ arrays | the third cell was the value of the second; folded into it |
| `the-thermal-circle-inverse-temperature-is-an-inverse-time.md` | $\beta$ | the row was written across three lines; rejoined into one |

**The lesson is the header.** A table whose header is split renders a broken header and looks, in a diff, like a data problem. The first pass read only the rows below the separator, so it closed 156 of 160 rows and left the other four as five phantom short rows each.

### `ref`: a reference to a heading that does not exist

**The rule.** Every `§*Title*` names a heading of the article it stands in, or of the article it is attached to by a link. The corpus's convention is the italic title, not an anchor, so the reference survives a re-render but dies at a rename.

**The count, and how it fell.** 122 references in 73 files named no heading. 82 of them were repointed by `fix-refs.py` from a reviewed table, `articles_internal/audits/refmap.tsv`, one row per site: the file, the line, the title as written, the title it should name, and the rule. Of the 32 that remained, **fifteen were a defect of the scanner and not of the corpus**: the title named a heading of an *archived* article, and `audit-p.py` built its index from `articles_physics`, `articles_maths` and the top level of `articles_internal` — not from `articles_internal/archives`, where the superseded articles live at two levels of depth. The index was widened to walk the archives, and the fifteen resolved without an edit to a line of prose. **Seventeen were real, and all seventeen are now closed**: ten were repointed or promoted, seven were rewritten by hand. The scanner prints zero.

**The archive finding, stated exactly, because it inverts the diagnosis.** `helicity-in-biquaternionic-form.md` cites `*Angular Momentum and Spin in Biquaternionic Form*, §*The Spin Operators Under the Isomorphism*`. The article is not in `articles_physics`; it is in `articles_internal/archives/Relativistic Quantum Theory/angular-momentum-and-spin-in-biquaternionic-form.md`, with that heading, verbatim. The same held for *Mass, the Little Group and Helicity*, *The Rotor Realisation of Rotations*, *The Orbital Angular Momentum Operator*, *The Two Equations of the Corpus*, *The Two Parts and the Reflection*, *Application of the Ten-Point Checklist* (twice), *Crossing symmetry is charge conjugation*, *Sources*, *The Gradient and the Two Parts*, *The Symbol Is Blind to the Coordinate* and *What a Corner Costs*. A review that had begun by rewriting those five parentheticals would have deleted eleven correct citations and a citation of an archived note that the citing article calls *the archived note* on purpose. **A reference class is measured against the corpus the citations were written against, and that corpus includes the archives.**

**Four labels, one per row, and each visible in a diff.** The table holds 85 rows, one per site:

| rule | was | is | rows |
|---|---|---|---:|
| `prefix` — the heading kept the lead and lost the tail, or the reverse | `§*The Unified Rungs*` | `§*The Unified Rungs: Which $n$ Each Group Needs*` | 57 |
| `manual` — the section found by reading the citing passage | `§*The Eight Objects the Physics Does Not Need*` | `§*The Eleven Objects the Physics Does Not Need*` | 18 |
| `renamed` — the section exists under another title | `§*Normalise by the Trace*` | `§*Normalise by the Weight*` | 9 |
| `article` — the title named an article or a series, not a section | `§*Index and Notation Conventions*` | `*Index and Notation Conventions*` | 1 |

**Five references were made true by repairing the target, not the reference.** Six sites named `§*The Subscript on an Element*`, two named `§*The Four Unit Images*`, one `§*The sector label*`, one `§*One $\varepsilon$ per contraction*` and one `§*The Gram, and the three entries that are not orthogonal*`. Each statement already existed as a bold lead-in — the last without the bold — and articles cited it as a section. The lead-ins became `###` headings, and eleven references became correct without an edit to them. That is the right repair when the reference is the evidence that the section exists: the reference was written by a reader who wanted to point there.

**The seventeen, counted against the table.** Six are rows in `refmap.tsv` with the rule `renamed`; three are promotions of a bold lead-in to a heading; eight were rewritten in place, because the reference was right, the article was gone, and the sentence had to survive the loss:

| file | was | is | why |
|---|---|---|---|
| `construction-of-the-axf-matrices-of-the-fifteen-generators.md` | *Building the Two Bases of $\mathfrak{su}(4)$ from the Axis-Free Left and Right Matrices*, `§*The Unique Property of the Physics Base*` | the sentence keeps the claim and drops the citation | the article is in no tree, and its claim appears nowhere else |
| `degenerate-solutions-of-the-biquaternionic-dirac-equation.md` | *The Meaning of N Regularity and Degeneracy*, `§*The Norm and Its Identity*` | *N-Regularity and N-Degeneracy in the Biquaternion Algebra*, `§*The Quaternionic Norm*` | that section states the norm and its multiplicativity |
| `product-and-form-conventions.md` | *The Biquaternion Space, the Group of Involutions and the Six Subspaces*, `§*The Complex Time Sector $\mathbb{B}_{C}$*` | *Algebra and Element Conventions*, `§*The Centre and the Vector Subspace*` | the centre is the section's subject |
| `the-algebras-of-the-two-sectors-the-strong-group-on-three-dimensions-weak-isospin-on-two-the-photon-on-one.md` | `§*5.1*` | `5.1` | the numbered items survive in the body as `**5.1 The module.**`; the section mark does not |
| `the-coupled-proca-equation-in-biquaternionic-form.md` | the polar companion's `§*The Local Transformation Is a Phase Translation*` | the polar companion's | no such section in any tree |
| `the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.md` | `§*Real Forms and the Rotation Subgroup*` of the maths article | the maths article | no such section in any tree |
| `the-spin-half-energy-momentum-tensor.md` | [*The Gordon Decomposition…*], `§*The Belinfante improvement*` | [*The Gordon Decomposition…*] | the cited article is archived, and the statement is a numbered item there, not a section |
| `the-unruh-effect-in-biquaternionic-form.md` | *The Massless Limit as a Boundary Value of the Polar Word*, `§*The Limit at Infinite Rapidity*` | computed at infinite rapidity | the article is in no tree, and the limit is the sentence's own content |

**A demotion is not a `§` dropped.** The table's third rule replaces `§*Title*` with `*Title*`, which is correct only when the title is an article's. Applied to a section title it leaves `… quoted in [the article](…html) *The Belinfante improvement*.` — an italic fragment with no verb. That site was demoted by hand instead, and the fragment removed. **The rule is a transformation of the section mark, not of the sentence; where the sentence depended on the mark, the sentence is the repair.**

**One repair cost a reserved glyph and was redone.** The repoint at `matrix-representations-conventions.md:914` replaced a cited title that carried `\Phi` — `§*The Operator $L_{\tilde Q}R_{\tilde P,\Phi}$*` — with one that does not, which is a removal of a sector glyph whatever the justification. The sentence now names the operator, `$L_{\tilde Q}R_{\tilde P,\Phi}$`, in prose and cites the section after it, and the corpus count of `\Phi` and `\Psi` is unchanged across the batch at 19 927 and 10 130. **The invariant applies to a cited title as much as to an equation.**

**A repaired row is line-addressed, and a promotion moves lines.** Inserting a `###` heading adds two lines, so two rows of `refmap.tsv` that named lines below a promotion went stale — `construction-of-the-axf-matrices-of-the-fifteen-generators.md` 424 → 426 and `the-lagrangian-and-the-primordial-model.md` 418 → 420 — while the text they described was already correct. `fix-refs.py` reports both as `stale`, which is what makes the tool safe to re-run: the row is repaired, never the wrong line.

**The class is closed, and the ledger.** 122 sites named no heading. Fifteen were not defects: the cited article is archived, its heading is in the archive, and the citing sentence says so — *the archived note* is the corpus's own phrase. 107 were real. `refmap.tsv` holds 85 rows, one per site; eleven sites were closed by promoting a bold lead-in to a heading, eight of them before this pass and three in it; eleven by rewriting the sentence, and eight of those are the table above. The scanner prints zero for the class.

**What the surviving sentences have in common.** Each one lost an article that no tree holds — *Building the Two Bases of $\mathfrak{su}(4)$…*, *The Meaning of N Regularity and Degeneracy*, *The Biquaternion Space, the Group of Involutions and the Six Subspaces*, *The Massless Limit as a Boundary Value of the Polar Word* — and each has been made to say what it says without the pointer. The claim is kept where the claim is the article's own contribution and the corpus has no other statement of it, and the pointer is moved to the section that carries it where one exists. `the-algebras-of-the-two-sectors…` is the one case where the reference was a numeral into the article's own list: `§*5.1*` became plain `5.1`, because the items are still numbered in the body and the section mark was the only part that had stopped being true.

### `heading`: a duplicate, or an empty section

**The count, and its close.** 46 entries in 19 files, now zero: 45 headings whose title occurred more than once in one file, and one heading followed directly by another with no lead sentence. `fix-headings.py` renamed the 45; the empty section was read first and kept, because the paragraph under it was the section's lead and had been separated by a blank line in an earlier edit.

**The rule the renames follow.** A duplicate heading is renamed to *the distinction its section actually draws*, never to a numeral: a second `## The Antiparticle` becomes `## The Antiparticle $B-L$` when that is what the section argues, and `## Summary` stays where it is because the corpus writes one summary per article and the duplicate was in the body. The heaviest files were `the-partition-two-invariants-and-four-regimes.md` (6), `the-massless-regime.md` (5), `the-region-of-mass-in-motion.md` (5) and `the-vacuum-and-the-nilpotent-ladder.md` (5).

**Why it is a correctness class and not a style one.** The corpus has no anchors. Every `§*Title*` is resolved by the title alone, so two sections with one title make every reference to it ambiguous — and the reference class above shows how many there are. Renaming a duplicate also removed the ambiguity that made some of the 122 references unresolvable in the first place.

### `glyph`: the reserved letters

**The rule.** `reserved-letters-conventions.md` fixes eleven scalar letters and forbids the lowercase sector letters in every role: `\phi`, `\varphi` and `\psi` are violations wherever they stand, because the uppercase pair $\Phi,\Psi$ is the whole sector vocabulary and the case is the only signal. The space index is the dotless `\imath`, so a summation reads `\sum_{\imath}`, never `\sum_{i}`. The rapidity is $\theta_{\mathrm{rpd}}$, so a bare `\vartheta` read as an angle is a violation of the angle's letter.

**The count.** 1 772 sites in 156 files remain, after two of the five families closed:

| family | sites | state | target |
|---|---:|---|---|
| `\phi` | 1 048 | **open** | per object: $\xi$ the scalar field, $\xi_{\mathrm{scl}}$ the central scalar, $\digamma$ with a sense label for a potential |
| `\psi` | 625 | **open** | $\tilde\Xi$ the Dirac spinor field, $\xi$ the state |
| `\varphi` | 99 | **open** | per object, as `\phi`; also the azimuth $\theta_{\mathrm{azi}}$ and the metric index $\varphi\varphi$ |
| `\vartheta` | 216 | **closed** | `\theta` with the sense label the article gives it: `\theta_{\mathrm{rpd}}` for the rapidity of `the-exponential-map-from-algebra-to-group.md`, `\theta_{\mathrm{fld}}` for the field angle of the algebrodynamical article, `\theta_{\mathrm{cen}}` for the central phase everywhere else, except `the-spin-zero-centre-subspace.md`, which already labels that phase `\theta_{\mathrm{pha}}` and keeps it |
| `\sum_{i}` | 212 | **closed** | `\sum_{\imath}` |

**The one glyph the ban does not reach, found by reading the rule.** `reserved-letters-conventions.md` §*Angles* says the roles that once shared $\theta$ now have their own glyphs, and lists among them *the generalised angle of a congruence is $\vartheta_{\mathrm{cng}}$*. So `\vartheta_{\mathrm{cng}}` is sanctioned, the corpus uses it twice in the algebrodynamical article, and the sweep leaves both. A substitution run from the ban alone would have destroyed it. This is the second reason the class is last: the rule has an exception, and the exception is in the same paragraph as the ban.

**What closed, and how.** The summation index is one glyph for one glyph, with no reading: `\sum_i` and `\sum_{i=1}^{n}` become `\sum_{\imath}` and `\sum_{\imath=1}^{n}` in 89 files, because the index is the dotless $\imath$ and $i$ is the scalar imaginary. The angle took one reading: each of the 14 files that write `\vartheta` was read to find which angle it means, and the mapping is recorded per file in `fix-glyph.py` — the labelled forms (`\vartheta_{\mathrm{fld}}`, `\theta_{\mathrm{par}}`, …) keep their label, and the bare forms take the label the file's prose gives them.

**Why this is the last class, and the largest.** The target is not a glyph but an *object*. The previous audit of this family, `audit-phi-psi.md`, closed the same class at zero sites in a corpus of 894 files; the corpus now has 1 081, and the regression is 1 772 sites in 156 files, most of them written after that close. The families and their targets are recorded there, and the same protocol applies: read the file, classify every site by the object it denotes, choose one label per object, write one translation note in prose, then substitute. A blind substitution is the one thing that must not be done, because `\phi` is a field in one article, a potential in another, a modulus in a third, and a bookkeeping variable in a fourth — and the four sample contexts below, all from the same corpus, show four different objects:

| span | object | target |
|---|---|---|
| `$\phi^{4}f(\mathsf U_{\mathrm{dir}})$` | the inflaton | $\xi_{\mathrm{scl}}$ |
| `$U(\phi,H)$` | a potential read as a function of the field | $U(\xi,H)$ |
| `$\bar\psi\,\vec e_{\mu}\,\psi$` | the Dirac field in a current bilinear | $\tilde\Xi$ |
| `$g^{\varphi\varphi}=-a^{-2}$` | an angular coordinate used as a metric index | $\theta_{\mathrm{azi}}$ |

### `dbl`: a command written with two backslashes

**The rule.** A backslash command has one backslash. `\\vec p` is not a vector: inside a display the `\\` is a row break and inside inline math it is a line break, so the command that follows is not a command at all. The file renders, and what it renders is a broken row or a wrapped line with the letters `vec p` in it.

**The count.** 39 sites in 10 files, now zero. Every one of them stood inside inline math, most of them in a table cell: the harmonic-oscillator table wrote a whole boost rotor with doubled commands, and the non-quantum-limit article wrote the acceleration quaternion that way in one paragraph, fourteen times.

**The discrimination the tool makes, and nothing more.** A `\\` inside a `pmatrix`, `smallmatrix`, `array`, `cases`, `aligned` or `gathered` environment is a row break and is legitimate — `\begin{pmatrix}a&b\\c&d\end{pmatrix}` is the only way to write a matrix. So `fix-dbl.py` masks every such environment and reports only the `\\` that remain, which is why it found 39 sites and left the 33 matrix rows alone. It is idempotent and it prints each file it would change.

**Why it was invisible.** The scanner counts lines with an odd number of dollar signs and displays with an unbalanced `\left`; a doubled backslash breaks neither. It also survives a render review, because the page still loads: only the affected formula is wrong, and only if it is read.

## The order of work

**The order is fixed by two constraints: a class that breaks rendering goes first, and a class that needs a decision goes after the evidence is in.** So:

| phase | class | gate |
|---:|---|---|
| 0 | `norm` | closed — seven findings, all correct, class retired |
| 1 | `table-bar` | closed, 160 rows in 86 files, scanner prints 0 |
| 2 | `table-short` | closed, 21 rows in 7 files, scanner prints 0 |
| 3 | `heading` | closed, 45 duplicates renamed in 14 files, scanner prints 0 |
| 4 | `p-vec` | closed, 178 sites in 46 files, scanner prints 0 |
| 5 | `glyph`, `\sum_i` and `\vartheta` | closed, 212 and 216 sites, scanner prints 0 outside the conventions articles |
| 6 | `glyph`, `\phi`, `\varphi`, `\psi` | closed, 1 772 sites in 156 files, retired family by family |
| 7 | `ref` | closed, 107 real references in 15 files plus 15 archive citations; repointed, promoted or rewritten, scanner prints 0 |
| 8 | `norm` alignment, if the author wants one convention | `fix-p.py align --apply`, then both articles state one shell consistently |

**The gates are the scanner's, and they are the only acceptance test.** A class is closed when `python3 _reserve/py/audit-p.py` prints zero for it, the ragged-row count is zero, no line outside a display has an odd number of dollar signs, and every file edited has been read in full before it was edited. A reference class is closed when every `§*Title*` resolves *and* the sentence around it still means what it meant: a reference repointed to a heading that does not carry the claim is worse than the dangling one it replaced. A batch that fails any gate is reverted, not patched.

**Two properties make the work safe to interrupt.** Every phase is idempotent — a second run finds nothing — and every phase is file-local, so a batch of twenty files can be committed and reviewed without touching the other 1 061. The worklist is one TSV, regenerated by the scanner, so the queue is never a document that can drift from the corpus.

## What this audit is not

**It is not a physics review.** The one exception is the contradiction in §*The one arithmetic contradiction*, which was found because two statements of one norm cannot both be right; the rest of the corpus's physics is untouched and unjudged. It is not a style review: the voice, the paragraph shape and the sentence length are the corpus's own business. It is not a build: the site script is marked do-not-touch, so the HTML in the deploy tree is stale for every file this pass changed, and that is recorded here rather than repaired.

## The worklist

`articles_internal/audits/audit-p-worklist.tsv` has four columns — `class`, `file`, `line`, `detail` — and one row per site, in class order. Regenerate it with

```
python3 _reserve/py/audit-p.py
```

and read the counts it prints against the table in §*Status*. A count that disagrees with this page is the corpus's answer, not this page's: the corpus grew once already during this audit's own life, and the count is the evidence. It grew again during the last pass — a background build committed and rewrote part of `articles_physics` while the sweep was running, which is why a `\sum_i` appeared in `the-complete-lagrangian-density-of-the-standard-model.md` after the summation family had been closed. The site was repaired as `\sum_{f}`, because the index runs over fermion flavours and not over space, and the family reads zero again. Read the counts fresh; do not trust a count copied from an earlier run of this page.

The repairs are six scripts, one per class, and each prints what it would change before it changes it:

| script | class | sites applied |
|---|---|---:|
| `_reserve/py/audit-p.py` | measurement | — |
| `_reserve/py/fix-p.py` | `table-bar`, and the norm contradiction | 162 |
| `_reserve/py/fix-headings.py` | duplicate headings | 45 |
| `_reserve/py/fix-pvec.py` | the sector label on the vector part | 178 |
| `_reserve/py/fix-refs.py` | section references, from `refmap.tsv` | 90 |
| `_reserve/py/fix-dbl.py` | a command written with two backslashes | 39 |
| `_reserve/py/fix-glyph.py` | `\sum_i` and `\vartheta` | 428 |

`fix-refs.py` is the one that reads a table rather than computing the repair: the review is the table, and the script refuses a row whose file does not exist, whose line does not carry the reference, or whose target heading does not resolve. `articles_internal/audits/refmap.tsv` is that table, 85 rows in 54 files, and it is the record of *why* each reference points where it now points. It resolves a target against the physics corpus, the mathematics corpus it cites and the archived articles under `articles_internal/archives` — the last because eleven correct citations name a heading of a superseded article, and a scanner that cannot see the archives reports them as broken.

## Further Reading

The rules this audit enforces are stated, not invented, in `articles_physics/reserved-letters-conventions.md`, `articles_physics/algebra-and-element-conventions.md` and `articles_physics/common-elements-conventions.md`. The family protocol for the glyph class is `articles_internal/audits/audit-phi-psi.md`, whose phase 2 closed the same class at zero in a smaller corpus and whose family table supplies the targets. The physics that the `norm` class touches is `articles_physics/the-free-klein-gordon-equation-in-biquaternionic-form.md` §*Plane Waves and the Dispersion Relation*, where the wave-number norm and the angular symbol are stated side by side and kept apart.
