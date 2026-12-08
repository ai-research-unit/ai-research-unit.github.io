# __Migration Potent: The Tag, the Arrow and the Two Letters It Frees__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Executed in two runs, with four corrections on the record.** The physics and mathematics corpora first, then `articles_internal/` on the author's instruction; `articles_external/` stayed out of scope. The first run tagged by rule and had to be undone: of $6\,996$ plain tags, $3\,904$ sat in paragraphs that mention no idempotent, and the tree was rebuilt from `HEAD` with stage C alone (§14).

*What the file is for.* It gives the potent family one glyph family with the kind in the subscript, releases $\Upsilon$ and $\nu$ for the wave-number pass, and lists the twelve checks that close a batch.

*The reader's contract, in five lines.*

1. **One glyph family, and the kind is in the subscript.** $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{nil}}$ are one letter in two kinds: $\Pi$ takes every capital layer, with the tilde in the quaternion and biquaternion layers and none in the tilde-free ones.
2. **No third letter and no invented glyph.** The tilde marks the quaternion and biquaternion layers only, so a tilde on a plain capital of the complex layer is false by the case rule the pass enforces.
3. **Nine families, and nothing outside them.** The roots, the arrow-over-tilde rule, the sector labels and the superscripts are not touched, and three sites stay untagged: the canonical momentum, the direction vector and the vector part of the general nilpotent.
4. **A plain capital is tagged only when its sentence says it is an idempotent** — citing $\Pi^2=\Pi$, an ideal, a Peirce family or a sign pair. A paragraph that mentions a projector is not a licence.
5. **A batch closes on the twelve checks of §13**, each run with `--include='*.md'`; a glyph that exists because the plan invented it is the one error no pattern check finds.

## 1. The Brief

This file is the whole instruction for one editing pass. It is written for an agent that has not read the corpus and has not read the conversation in which the scheme was chosen. Everything it needs is here, and the places where it must not improvise are marked.

**The pass in one sentence.** Give every special element of the **potent** family its kind in the subscript — $\mathrm{id}$ for the idempotent, $\mathrm{nil}$ for the nilpotent — on one glyph family, so that $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{nil}}$ are one letter in two kinds, and $\Upsilon$ and $\nu$ leave the special-element roster.

**Why.** Two reasons, in order of weight. First, the idempotent and the nilpotent are the two ends of one Peirce structure and the corpus writes them with two unrelated glyphs, $\tilde\Pi$ and $\tilde\Upsilon$, so a display such as $\mathcal{B}(\vec u)=(\tilde\Pi_+,\vec\Upsilon_{-+},\vec\Upsilon_{+-},\tilde\Pi_-)$ has to be explained in prose. Second, the letter $\nu$ is needed for the wave number $\nu_m=mc/h$, and it cannot be freed while it is a nilpotent.

**Who reads this.** A sub-agent working in `/home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit`. The main agent continues another discussion meanwhile; the sub-agent must not wait for it and must not ask it questions it can answer from this file. If something is genuinely undecided, the sub-agent records it in its report under §*Questions left open* and continues with the rest.

**Read first, in this order.** `articles_physics/special-element-conventions.md`, `articles_maths/special-element-and-peirce-conventions.md`, `articles_physics/physics-units-and-common-elements-conventions.md`, `articles_physics/algebra-and-element-conventions.md` §*The Centre and the Vector Subspace*, `articles_maths/index-and-notation-conventions.md` §*The Subscripts*. That is about 900 lines and it is not optional: the pass rewrites the sentences those five files state.

**What the pass is not.** It is not a change of algebra and not a change of prose style. It does not touch the roots ($\tilde{Ζ}$ and its cases), the arrow-over-tilde rule, the sector-label rule, the superscripts, or any sentence that is not about a glyph of the nine families listed in §*The Map*. It does not rename a physical object.

**Scope, in one line.** Two directories and no others: `articles_physics/` and `articles_maths/`. `articles_internal/` carries $472$ accented sites and `articles_external/` carries $2$; both were out of scope in the first run, because their conventions are not the two corpora's conventions and this pass does not define what a glyph means there. `articles_internal/` was opened afterwards, on the author's instruction, and the next paragraph governs it. `articles_external/` stays out of scope, and a run that reaches it has gone wrong.

**Scope, second run: the internal corpus.** The author opened `articles_internal/` in a second pass, after the two corpora were closed, and the pass ran there with three differences from the rules above. The counts are measured, not estimated: $92$ `.md` files in the directory and its two subdirectories, `internal-summary/` and `structure/`; $297$ sites of `\tilde\Pi`, $95$ of `\vec\Upsilon`, $20$ of `\tilde\nu`, and $60$ of `\vec\pi` that are **not** sites at all.

| site | count | result |
|---|---:|---|
| `\tilde\Pi` | $297$ | `\tilde\Pi_{\mathrm{id}}` |
| `\vec\Upsilon` | $95$ | `\vec\Pi_{\mathrm{nil}}` |
| `\tilde\nu` in `internal-summary-of-the-biquaternion-operators.md` | $12$ | `\tilde\Pi_{\mathrm{nil}}`, the capital because the layer is $\mathbb{B}$ and not $\mathbb{H}$ |
| `\vec\pi` | $60$ | untouched: the Goldstone field, exactly as in the two corpora |
| plain `\Pi` | $169$ | $48$ tagged on a per-file whitelist, the rest listed in `migration-potent-exclusions.md` |

The $169$ plain capitals are the reason step 4 needs a whitelist and not a rule. Four files carry a true idempotent and were tagged: `the-particle-roster-of-the-complex-octonionic-chain-algebra.md` (a primitive idempotent of $\mathrm{Cl}(6)$, $22$ sites), `left-right-symmetric-fermions-…-bioctonions.md` (central idempotents $\Pi_{1,2}$ and the chain idempotent $\Pi_{\mathrm{ch}}$, $13$ sites, with `C_\Pi` left as the label it is), `the-operator-strata-two-levels-two-readings.md` ($7$ sites), `structure-SU2-meaning.md` ($6$ sites). The others are other objects: the charge-conjugation matrix of `the-non-hermitian-adjoint-outside-the-connection sector.md` ($31$ sites, $\bar A=\Pi A^*\Pi^{-1}$ with $\Pi^2=\pm1$), the time component of the canonical momentum `\Pi_t` of `the-eikonal-limit-…-inventory.md` ($28$ sites), the plane label `\Pi_a` of the two `structure-SU4-*` files ($36$ sites), the bulk pressure of the Israel–Stewart line in `internal-summary-of-the-biquaternion-universe-relativistic-quantum-thermodynamics.md` ($4$), the vacuum polarisation `\Pi'_{ZZ}` of `internal-summary-of-the-electroweak-interaction.md` ($4$), the signed permutation matrix of the two `structure-SU?-worked-cases.md` ($4$), the transverse-traceless projector `\Pi_{ij}` of `internal-summary-of-the-biquaternion-universe-gravity-and-cosmology.md` ($6$), and the module label `V_\Pi` ($2$).

**Two warnings that belong to this directory and to no other.** It is **gitignored** — `.gitignore` reads *Internal review work - confidential, never published, never committed* — so `git checkout --` restores almost nothing there; copy the tree to a temporary directory before the pass. Two files are tracked anyway, `left-right-symmetric-fermions-from-complex-split-biquaternions-and-bioctonions.md` and `the-particle-roster-of-the-complex-octonionic-chain-algebra.md`, and those two do come back from `HEAD`. And `articles_external/` stays out of scope: its two sites were not opened. One substitution changes in that tree: `GLYPH['nu']` is `Pi` and not `pi`, because every `\tilde\nu` it carries is the nilpotent of $\mathbb{B}$; the quaternion nilpotent of $\mathbb{H}$ is not written in that tree at all.

## 2. The Two Principles

**The kind is in the subscript.** An element of the potent family carries $\mathrm{id}$, $\mathrm{nil}$ or, in a later pass, $\mathrm{rt}$, once, as the first word of its subscript. Nothing else in the corpus carries one of those three words.

**The layer is in the case.** The case rule of the convention is untouched, because it is what tells the reader which algebra he is in. The tag is added beside it and never replaces it.

| layer | idempotent | nilpotent |
|---|---|---|
| $\mathbb{B}$, $\mathbb{B}_{\mathrm{spl}}$ | $\tilde\Pi_{\mathrm{id}}$ | $\tilde\Pi_{\mathrm{nil}}$ |
| $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ | $\tilde\pi_{\mathrm{id}}$ | $\tilde\pi_{\mathrm{nil}}$ |
| $\mathbb{C}$, $\mathbb{C}_{\mathrm{dln}}$ | $\Pi_{\mathrm{id}}$ | $\Pi_{\mathrm{nil}}$ |
| $\mathbb{C}_{\mathrm{spl}}$, reduced $\mathbb{B}$ | $\Pi_{\mathrm{id},\pm}$ | $\Pi_{\mathrm{nil}}$ |
| pure (no scalar part) | does not exist | $\vec\Pi_{\mathrm{nil}}$, $\vec\pi_{\mathrm{nil}}$ |

The division of labour is the point, and it is three-way. The **accent** says whether the layer is quaternionic: a tilde for the quaternion and biquaternion layers, nothing for the complex, split-complex and dual ones, an arrow for a pure element in any of them. The **case** says whether the algebra has a complex or a quaternionic factor: the capital $\Pi$ for the biquaternion and the tilde-free layers, the lower-case $\pi$ for the quaternion layers. The **tag** says the kind and nothing else. Before the pass one letter carried the layer and a second letter carried the kind, which is why each family needed a letter of its own and why $\tilde\Upsilon$ had to be unrelated to $\tilde\Pi$.

**There is no third letter, and the tilde is the quaternion mark.** The nilpotent is written with $\Pi$ in the capital and $\pi$ in the lower case, and nothing else; the old $\Upsilon$ is released. The accent follows the same rule as for every other special element and is not free: **the tilde marks the quaternion and biquaternion layers and is written nowhere else**, so the complex, split-complex and dual layers carry the plain capital, $\Pi_{\mathrm{nil}}$, beside the plain idempotent $\Pi_{\mathrm{id}}$ and the sign pair $\Pi_{\mathrm{id},\pm}$. A tilde on $\Pi_{\mathrm{nil}}$ in a tilde-free article is a false tag of exactly the kind this pass exists to remove, and no pattern check catches it, because the glyph is well formed.

**The arrow is the third accent and it replaces the tilde.** A pure nilpotent is $\vec\Pi_{\mathrm{nil}}$ or $\vec\pi_{\mathrm{nil}}$ and never carries both; the arrow is not a layer mark and says nothing about the algebra.

**One consequence the sub-agent must enforce.** The arrow-over-tilde rule of `algebra-and-element-conventions` says that a pure element carries the arrow and drops the tilde. Under the tag the arrow falls on the nilpotent and never on the idempotent: **$\vec\Pi_{\mathrm{id}}$ and $\vec\pi_{\mathrm{id}}$ do not exist**, and a file that writes one is wrong. This replaces the old sentence "an idempotent has no arrowed form at all", which was true only while the two kinds had different letters.

## 3. Where the Sub-agent Must Not Improvise

Six decisions are made in this file and are not re-opened by the sub-agent. A seventh is added for the case that this file does not cover.

**1. The scheme.** The two kind words are $\mathrm{id}$ and $\mathrm{nil}$, in upright roman, first in the subscript. The letters are as the layer table gives them. No fifth tag, no new letter, no `\mathrm{idp}`.

**2. The three exception lists.** The momentum list, the direction list and their meaning columns are closed. A site on a list keeps its bare glyph; a site not on a list takes the tag. Adding a name to a list is not the sub-agent's decision, because the list was built by reading the articles and not by pattern.

**3. The plain capitals.** Never by rule, only by whitelist, and the whitelist only from the audits of §*The Plain Capitals Are Not One Family*. A plain $\Pi$ whose meaning is not one of the six whitelisted meanings is left alone and recorded.

**4. What is out of scope.** The roots, the arrow on an element that is neither idempotent nor nilpotent, the sector rule, the two-letter coordinates, and every label the pass does not name. A file that is wrong about one of these is wrong in a way this pass does not repair.

**5. The prose.** The pass changes a glyph and the sentences that name it. It does not rewrite a paragraph, reorder a display, or merge two sections.

**6. The order.** Steps 0 to 5 and stages A to D. The order exists because step 4 is unsafe before step 2, and because the conventions must state the rule before the articles follow it.

**7. The case this file does not cover.** Stop that file, write the site and the question into the report under §*Questions left open*, and continue with the next file. Do not guess, and do not invent a rule and apply it in one article, because a rule applied once is a rule the corpus does not have.

## 4. The Map

Nine families, and every site belongs to one of them. The pass is run in two parts, and the split is the most important thing in this file: **the accented families are mechanical, the plain capitals are not.**

### Part one, mechanical: the six accented families

A tilde on $\Pi$, $\pi$, $\Upsilon$ or $\nu$, and an arrow on $\Upsilon$ or $\nu$, are unambiguous. They are idempotents and nilpotents and nothing else anywhere in the two corpora, and the substitution is safe over the whole tree.

| before | after | layer | sites |
|---|---|---|---:|
| $\tilde\Pi$ | $\tilde\Pi_{\mathrm{id}}$ | $\mathbb{B}$, $\mathbb{B}_{\mathrm{spl}}$ | $9\,985$ |
| $\tilde\pi$ | $\tilde\pi_{\mathrm{id}}$ | $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ | $932$ |
| $\tilde\Upsilon$ | $\tilde\Pi_{\mathrm{nil}}$ | $\mathbb{B}$, $\mathbb{B}_{\mathrm{spl}}$ | $113$ |
| $\vec\Upsilon$ | $\vec\Pi_{\mathrm{nil}}$ | pure, $\mathbb{B}$ | $3\,144$ |
| $\tilde\nu$ | $\tilde\pi_{\mathrm{nil}}$ | $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ | $310$ |
| $\vec\nu$ | $\vec\pi_{\mathrm{nil}}$ | pure, $\mathbb{H}$ | $54$ |
| | | | $14\,538$ |

Four of these have exceptions and they are listed in §*The Three Exceptions*: $\tilde\pi$ as the canonical momentum, $\vec\nu$ as a direction or a frequency four-vector, and $\vec\Upsilon$ as the vector part of a general nilpotent. The exceptions are cleared before the mechanical pass runs.

### Part two, adjudicated: the plain capitals

| before | after | sites | safe? |
|---|---|---:|---|
| $\Pi$ | $\Pi_{\mathrm{id}}$ | $8\,118$, internal included | **no** |
| $\Pi_\pm$ | $\Pi_{\mathrm{id},\pm}$ | $347$, counted inside the row above | yes, inside the whitelist |
| $\Upsilon$ | $\Pi_{\mathrm{nil}}$, or $\vec\Pi_{\mathrm{nil}}$ where pure | $105$ | **no** |

These are not one family. §*The Plain Capitals Are Not One Family* gives the evidence and the method. The sub-agent builds a file whitelist and never runs a substitution over the tree for these two.

**Three spellings, counted once.** Every glyph of these families is written in one of three ways: $\tilde\Pi$, $\tilde \Pi$ with a space, and $\tilde{\Pi}$ with braces. The spaced form is $44$ sites, $38$ of them $\tilde \Pi$ and $6$ of them $\vec \Upsilon$, and the braced form is $216$ across the six accented families. A pattern written for one spelling silently misses the others, and the braced form is the one that hides, because `\tilde{\Pi}` reads to a careless pattern as a plain $\Pi$. The numbers above come from the single pattern `\\(tilde|vec)\s*\{?\\<letter>\}?(?![A-Za-z])`, which catches all three; the plain-$\Pi$ figure of $8\,118$ also counts the $184$ braced or spaced accented sites that begin with that letter, so the truly plain count is about $7\,934$. The sub-agent re-measures with that pattern and does not trust any other.

## 5. The Plain Capitals Are Not One Family

This section exists because a blanket rule for the plain $\Pi$ would corrupt the physics corpus. The audits below are complete for the forms they name; each is a `grep` the sub-agent can repeat.

### The plain $\Pi$ in the physics corpus

$992$ sites in $64$ distinct forms. Six meanings besides the idempotent:

| meaning | form | in the corpus |
|---|---|---|
| Vacuum polarization | $\Pi_{ZZ}$, $\Pi_{WW}$, $\Pi_{VV'}$, $\Pi_{\mu\nu}$, $\Pi_{00}$, $\Pi_{0\nu}$ | $\Pi_{ZZ}(0)=M_Z^2$ and $\Pi_{WW}(0)=M_W^2$; `electroweak-precision-observables-the-oblique-parameters-s-t-u.md` |
| Transverse projector | $\Pi_{ij}$, $\Pi_{i\eta}$, $\Pi_{jl}$ | $\Pi_{ij}=\delta_{ij}-u_{\Phi,i}u_{\Phi,j}$ |
| Canonical momentum | $\Pi_t$, and $\Pi$ itself | $\Pi_t:=\partial S/\partial t+ϙ\digamma_{\mathrm{pot}}$ |
| Bulk viscosity | $\Pi$, $\tau_\Pi$ | $\tau_\Pi\dot\Pi+\Pi=-\zeta\theta$; `causal-dissipative-fluid-physics-in-biquaternionic-form.md` |
| Twistor function | $\Pi$ | $\Pi=G\kappa_0-\kappa_1+2iaG$; `the-algebrodynamical-programme-nonlinear-cauchy-riemann-conditions-self-quantized-charge-and-induced-causal-geometry.md` |
| A change of frame, a matrix | $C_{\Pi}$ | its columns are the four Peirce units; `operator-family-conventions.md` (mathematical) |

### The plain $\Pi$ in the mathematical corpus

$7\,623$ sites, of which $5\,523$ are the sign pair ($\Pi_+$, $\Pi_-$, $\Pi_\pm$ in two spellings). The idempotent is the overwhelming majority, and two other meanings still exist:

| meaning | form | in the corpus |
|---|---|---|
| Pontryagin space | $\Pi_\kappa$ | $23$ sites; `pontryagin-spaces.md`, `spectral-theory-on-krein-spaces.md` |
| A plane | $\Pi_{\vec n}$ | $14$ sites; `the-p-degenerate-sector-of-the-quaternion-algebra.md` |

### The plain $\Upsilon$

$104$ sites, measured: $14$ in physics and $90$ in mathematical. Three readings, and only one is the nilpotent. The plan's first figure of $83$, with $16$ and $67$, ran low on both corpora; and the pattern that produced it ended in `(?![A-Za-z_])`, which is also the defect of check 10 as first drafted: it cannot see `\Upsilon_{12}`, so it reports $27$ and $72$ where a bare `\Upsilon` reports $14$ and $90$. **The counting pattern must be the bare letter, with the two accents subtracted**, and that is what check 11 does.

| meaning | form | in the corpus |
|---|---|---|
| The $\Upsilon$ meson, a hadron | $\Upsilon$, the $\Upsilon$ spectrum | physics; a hadron mass, a decay constant, or the $\Upsilon$ spectrum |
| A coordinate of the nilpotent | $\Upsilon_t$, $\Upsilon_x$, $\Upsilon_\mu$ | $\Upsilon_\mu=\nu_\mu+i\nu'_\mu$ |
| The nilpotent of the tilde-free layers | $\Upsilon_{12}$, $\Upsilon_{21}$ | $89$ of the $90$ mathematical and $9$ of the $14$ physics sites, in eleven files; the largest are the split-complex square-root file ($32$), `two-sided-operators-on-the-n-regular-sector.md` ($22$), `the-classes-of-element-of-the-complex-algebra.md` ($16$) and the two special-element files ($15$ and $7$) |

**The third reading changes the letter and keeps the accent.** A nilpotent of a tilde-free layer becomes $\Pi_{\mathrm{nil}}$ and a Peirce unit $\Pi_{\mathrm{nil},ij}$: the letter moves from $\Upsilon$ to $\Pi$ and **no tilde is added**, because the layer has none. The coordinate $\Upsilon_\mu$ becomes $\Pi_{\mathrm{nil},\mu}$, the coordinate letter carrying the glyph's letter and not its tag. Only the meson survives as $\Upsilon$. A plain $\Upsilon$ in a biquaternion article is the pure nilpotent and becomes $\vec\Pi_{\mathrm{nil}}$, with the arrow it should have had. The mapping is not one function over the tree, which is why step 4 reads one file at a time.

### The method the sub-agent uses

1. Build the candidate list: every file with a plain $\Pi$ or a plain $\Upsilon$, with the enclosing heading of each site.
2. Classify each site into *idempotent or nilpotent* or *another object*. The test is the surrounding sentence, not the glyph: an idempotent satisfies $\Pi^2=\Pi$, generates an ideal, sits in a Peirce family or a sign pair, or is a projector, a vacuum, a state, or a coordinate of one of those.
3. Write the *another object* list into `_reserve/migration-potent-exclusions.md`, one line per file and meaning, with the form.
4. Run the plain substitution only on the whitelist, and record the exclusion list in the report of §*The Report*.

A file that contains both readings is split by hand, site by site. The physics articles that contain both are the ones in the exclusion table plus `special-element-conventions.md` and the units conventions; in those, the idempotent sites are only in the tables and in the sentences about the Peirce pair.

**A count the sub-agent must reproduce before starting part two.** `grep -rl '\\Pi_{k=' articles_physics/*.md articles_maths/*.md | wc -l` must be $0$: the corpus writes the product with $\prod$, $1\,420$ times, and a plain $\Pi$ that is a product sign would be a new defect.

## 6. The Subscript Grammar

Four slots, in a fixed order: **sector, kind, sign, index**. The separators are commas. No sector label is written on a potent glyph anywhere in the corpus today, so the kind is in practice the first slot; the sector is named first so that the rule agrees with `physics-units-and-common-elements-conventions.md` §*The Observables, the States and the Quantum Objects*, which puts the sector before the role.

This is not a new grammar. `index-and-notation-conventions` already says the label comes first and an index already in the field follows it after a comma, $T_{\mathrm{em},\mu\nu}$ and $\tilde S_{\Psi,\mathrm{tot},\eta}$. The kind is a label of that kind, and the tag changes nothing about the rule.

| before | after |
|---|---|
| $\tilde\Pi$ | $\tilde\Pi_{\mathrm{id}}$ |
| $\tilde\Pi_1$ | $\tilde\Pi_{\mathrm{id},1}$ |
| $\tilde\Pi_+,\ \tilde\Pi_-$ | $\tilde\Pi_{\mathrm{id},+},\ \tilde\Pi_{\mathrm{id},-}$ |
| $\tilde\Pi_\pm$ | $\tilde\Pi_{\mathrm{id},\pm}$ |
| $\tilde\Pi_{1,2}$ | $\tilde\Pi_{\mathrm{id},1,2}$ |
| $\tilde\Pi_{1,\pm1}$ | $\tilde\Pi_{\mathrm{id},1,\pm1}$ |
| $\tilde\Pi_{s_{\mathrm{tot}}}$ | $\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}}}$ |
| $\tilde\Pi_{-\vec u}$ | $\tilde\Pi_{\mathrm{id},-\vec u}$ |
| $\tilde\Pi_{\mathrm{sym}}$ | $\tilde\Pi_{\mathrm{id,sym}}$ |
| $\tilde\Pi_{\mathrm i}$ | $\tilde\Pi_{\mathrm{id},\mathrm i}$ |
| $\vec\Upsilon_{-+}$ | $\vec\Pi_{\mathrm{nil},-+}$ |
| $\vec\Upsilon_x$ | $\vec\Pi_{\mathrm{nil},x}$ |
| $\tilde\nu^{2}=0$ | $\tilde\pi_{\mathrm{nil}}^{2}=0$ |
| $\vec\Upsilon^{*}$ | $\vec\Pi_{\mathrm{nil}}^{*}$ |
| $\Pi_\pm$ | $\Pi_{\mathrm{id},\pm}$ |

Four rules, and the fourth is what the four contrasts above are for.

**A bare word in upright roman is merged inside the kind's own group.** $\tilde\Pi_{\mathrm{sym}}$ becomes $\tilde\Pi_{\mathrm{id,sym}}$, one `\mathrm{}` group with one comma. It does not become $\tilde\Pi_{\mathrm{id},\mathrm{sym}}$.

**A label that is itself a macro or a nested group stays in its own slot after the comma.** $\tilde\Pi_{\mathrm i}$ is the initial projection, and the roman `i` is an object name, so it becomes $\tilde\Pi_{\mathrm{id},\mathrm i}$ and not $\tilde\Pi_{\mathrm{id,i}}$; the same holds for $\tilde\Pi_{\mathrm x}$ and $\tilde\Pi_{\mathrm z}$. A nested content is copied verbatim, $\tilde\Pi_{s_{\mathrm{tot}}}\mapsto\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}}}$.

**A numeric or sign label is not merged**, because the comma has to be read: $\tilde\Pi_{\mathrm{id},1}$ and not $\tilde\Pi_{\mathrm{id,1}}$.

**The superscript is not touched.** $\tilde\nu^{2}=0$ becomes $\tilde\pi_{\mathrm{nil}}^{2}=0$; the tag goes in the subscript and the power stays where it was. The same for $^{*}$, $^{\natural}$ and $^{\star k}$.

**Already-tagged sites are skipped.** If the first word of a `\mathrm{}` subscript is already `id` or `nil` the glyph is left alone, so the pass is idempotent and can be run twice.

## 7. The Coordinates

The three conventions say that the coordinates carry the letter of the glyph, so the coordinates move with it. This is the part of the pass that a substitution over the glyph cannot do, and it is small enough to list.

$$
\tilde\Pi_{\mathrm{id}}=\Pi_{\mathrm{id},t}e_t+\Pi_{\mathrm{id},x}\vec e_x+\Pi_{\mathrm{id},y}\vec e_y+\Pi_{\mathrm{id},z}\vec e_z,
\qquad
\Pi_{\mathrm{id},\mu}=\pi_{\mathrm{id},\mu}+i\pi'_{\mathrm{id},\mu},
$$

$$
\tilde\Pi_{\mathrm{nil}}=\Pi_{\mathrm{nil},t}e_t+\Pi_{\mathrm{nil},x}\vec e_x+\Pi_{\mathrm{nil},y}\vec e_y+\Pi_{\mathrm{nil},z}\vec e_z,
\qquad
\Pi_{\mathrm{nil},\mu}=\pi_{\mathrm{nil},\mu}+i\pi'_{\mathrm{nil},\mu},
\qquad
\vec\Pi_{\mathrm{nil}}=\vec\pi_{\mathrm{nil}}+i\vec\pi'_{\mathrm{nil}},
$$

$$
\tilde\pi_{\mathrm{id}}=\pi_{\mathrm{id},t}e_t+\pi_{\mathrm{id},x}\vec e_x+\pi_{\mathrm{id},y}\vec e_y+\pi_{\mathrm{id},z}\vec e_z,
\qquad
\tilde\pi_{\mathrm{nil}}=\pi_{\mathrm{nil},t}e_t+\pi_{\mathrm{nil},x}\vec e_x+\pi_{\mathrm{nil},y}\vec e_y+\pi_{\mathrm{nil},z}\vec e_z.
$$

The sites, measured:

| coordinate | sites | note |
|---|---:|---|
| $\Upsilon_t$ | $5$ | coordinate of the biquaternion nilpotent |
| $\Upsilon_x$, $\Upsilon_y$ | $604$ | **all but a handful are the Peirce units** $\vec\Upsilon_x,\vec\Upsilon_y$ and are covered by the arrow pass |
| $\nu_t$ | $36$ | coordinate of the quaternion nilpotent |
| $\nu_x$ | $9$ | coordinate, and a component of the direction $\vec\nu$ in two physics files |
| $\nu_y$ | $3$ | coordinate |
| $\nu_z$ | $4$ | coordinate |
| $\nu'_\mu$ | $2$ | the imaginary part of the coordinate |
| $\Pi_t$, $\Pi_x$, $\Pi_y$, $\Pi_{\mu}$ | $50$, $35$, $32$, few, mathematical mostly | coordinate of the idempotent — **except** $\Pi_t$ the canonical momentum, see §*The Three Exceptions* |

Two of these are traps.

**$\Upsilon_x$ is almost always the Peirce unit, not a coordinate.** The check is the arrow: $\vec\Upsilon_x$ is the unit and takes the arrow pass; $\Upsilon_x$ alone, with no arrow, appearing beside $\Upsilon_t$ in a four-term sum, is the coordinate.

**$\Pi_t$ is the momentum in the kinematics articles.** $\Pi_t:=\partial S/\partial t+ϙ\digamma_{\mathrm{pot}}$ and $\Pi_t/c$ are the time component of the canonical momentum, in the same articles that write $\vec\pi$ for its vector part. The coordinate of the idempotent is $\Pi_t$ in a display that also carries $\Pi_x,\Pi_y,\Pi_z$ and a $\Pi_\mu$. Read the display, not the glyph.

## 8. The Conventions, File by File

The conventions are rewritten **by hand and first**, before any article. They are the definition, and an article edited before them would disagree with its own definition for the length of the batch. Eighteen convention files exist, nine in physics and nine in mathematical, and thirteen of them carry a glyph of the nine families. The other five are named at the end of this section, with the reason they are not opened.

### General instructions for every convention file

1. **State the tag where the kind is defined, not in an appendix.** Each special-element file gains one short subsection, §*The Potent Tag*, before or inside §*The Idempotent Convention*, and the two sections then use it.
2. **Rewrite the case-rule tables.** Their `Symbol` column takes the tagged glyph; their `Role` column keeps its wording and loses the sentence that distinguishes the kind by a letter. A row that said *the biquaternion layer writes $\tilde\Upsilon$* now says *the same letter, the kind in the tag*.
3. **Rewrite the coordinate displays** of §*The Coordinates*, since they are the definition the articles copy.
4. **Rewrite the summary tables** at the end of each file, `Summary of Notation` and the prose `Summary`. A file whose summary is stale fails the check.
5. **Do not change the algebra, the numbers, the references, or the wording of a theorem.** The only words that change are those that name a glyph or distinguish two kinds by a letter.
6. **Keep the register of the file.** These files are written in short declarative sentences; a rewritten paragraph keeps that register. No new emphasis, no new bold beyond the existing use for a definition.
7. **A row that says "where no tilde is written" carries the tag.** The tag replaces the tilde distinction; it does not sit beside it. The pre-pass tables of the tilde-free layers read $\Pi$ and $\Upsilon$, and they are now $\Pi_{\mathrm{id}}$ and $\Pi_{\mathrm{nil}}$, with $\Pi_{\mathrm{id},\pm}$ for the pair of idempotents. The nilpotent row keeps the words *where no tilde is written*, because in those layers no tilde is written: only the letter changes. A table left in the pre-pass form is not a harmless survivor: it is the instruction the articles follow, so a file whose tables and prose still say $\Pi$ will grow new $\Pi$ long after the pass. This was the defect the review found in `physics/special-element-conventions.md`, whose three rows contradicted the mathematics file that had already been migrated. Check every table row, every case-rule sentence and every "Summary of Notation" row for the untagged spelling before the file is called finished.

### physics/special-element-conventions.md — 198 lines, $93$ sites

The primary file of the physics corpus, and the order of work is the order of its sections.

**§The Special Elements: Root, Idempotent and Nilpotent, first paragraph.** The sentence `A root $\tilde{Ζ}$, an idempotent $\tilde\Pi$ or a nilpotent $\tilde\nu$ is not a different kind of object from a generic $\tilde Q$` becomes `A root $\tilde{Ζ}$, an idempotent $\tilde\Pi_{\mathrm{id}}$ or a nilpotent $\tilde\Pi_{\mathrm{nil}}$ is not a different kind of object from a generic $\tilde Q$: the glyph records what the element is known to be, at the point of use`. The point of the sentence is unchanged and its three examples now show one letter in two kinds.

**§The Potent Tag, a new subsection, placed immediately after that paragraph.**

> ### The Potent Tag
>
> The idempotent and the nilpotent are the two ends of one Peirce structure, and the tag says which end. The **potent family** is the idempotents and the nilpotents together, and a member carries its kind as the first word of its subscript: $\mathrm{id}$ for the idempotent, $\mathrm{nil}$ for the nilpotent. The case and the accent stay the letter's, as §*The Idempotent Convention* and §*The Nilpotent Convention* fix them: the tilde marks the quaternion and biquaternion layers and nobody else, the capital marks the algebras with a complex or quaternionic factor, and the tilde-free layers write the plain capital.
>
> | layer | idempotent | nilpotent |
> |---|---|---|
> | $\mathbb{B}$, $\mathbb{B}_{\mathrm{spl}}$ | $\tilde\Pi_{\mathrm{id}}$ | $\tilde\Pi_{\mathrm{nil}}$ |
> | $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ | $\tilde\pi_{\mathrm{id}}$ | $\tilde\pi_{\mathrm{nil}}$ |
> | $\mathbb{C}$, $\mathbb{C}_{\mathrm{dln}}$ | $\Pi_{\mathrm{id}}$ | $\Pi_{\mathrm{nil}}$ |
> | $\mathbb{C}_{\mathrm{spl}}$, reduced $\mathbb{B}$ | $\Pi_{\mathrm{id},\pm}$ | $\Pi_{\mathrm{nil}}$ |
>
> The **roots are outside the family** in this pass and keep the glyphs of §*The Root Convention*. A pure member carries the arrow and no tilde, by §*The Centre and the Vector Subspace* of *Algebra and Element Conventions*, so the pure nilpotent is $\vec\Pi_{\mathrm{nil}}$ or $\vec\pi_{\mathrm{nil}}$; an idempotent has no pure form, and $\vec\Pi_{\mathrm{id}}$ and $\vec\pi_{\mathrm{id}}$ do not exist. The subscript is read sector, kind, sign, index, so a member of a sign pair is $\tilde\Pi_{\mathrm{id},+}$ and a numbered member is $\tilde\Pi_{\mathrm{id},1}$, and a role label in upright roman is merged with the kind, $\tilde\Pi_{\mathrm{id,sym}}$.

**§The Root Convention, second paragraph.** `beside the idempotent $\tilde\Pi$ (§*The Idempotent Convention*) and the nilpotent $\tilde\nu$ (§*The Nilpotent Convention*)` becomes `beside the idempotent $\tilde\Pi_{\mathrm{id}}$ and the nilpotent $\tilde\Pi_{\mathrm{nil}}$, both of §*The Potent Tag*`. Then add: `The root is outside the potent family and carries no tag.` The root table itself does not change.

**§The Idempotent Convention.** Five edits.

1. The definition: `An **idempotent** of the algebra is an element $\tilde\Pi$ with $\tilde\Pi^2 = \tilde\Pi$` becomes `... an element $\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}^2 = \tilde\Pi_{\mathrm{id}}$`. The Hermitian sentence takes the same glyph, $\tilde\Pi_{\mathrm{id}}^{*} = \tilde\Pi_{\mathrm{id}}$.
2. The case rule: the four glyphs take the tag, and the closing sentence `The series works in $\mathbb{B}$ and writes $\tilde\Pi$ throughout; the other glyphs are the mathematical corpus's, and the layer fixes the glyph` becomes `The series works in $\mathbb{B}$ and writes $\tilde\Pi_{\mathrm{id}}$ throughout; the other glyphs are the mathematical corpus's, and the layer fixes the case while the tag fixes the kind`.
3. The minimal left ideal: `A non-zero idempotent $\tilde\Pi$ generates the **minimal left ideal** $\mathbb{B}\tilde\Pi$` takes the tag in both places.
4. The coordinates display: rewrite to the $\tilde\Pi_{\mathrm{id}}=\Pi_{\mathrm{id},t}e_t+\cdots$ form of §*The Coordinates* above, and the same for $\tilde\pi_{\mathrm{id}}$.
5. The subscripts paragraph: `A pair is $\tilde\Pi_1, \tilde\Pi_2$` becomes `A pair is $\tilde\Pi_{\mathrm{id},1}, \tilde\Pi_{\mathrm{id},2}$`, `$\tilde\Pi_3, \tilde\Pi_4$` likewise, `$\tilde\Pi_{1,2}(\vec u)$` becomes `$\tilde\Pi_{\mathrm{id},1,2}(\vec u)$`, and the complete-pair sentence gives `$\tilde\Pi_{\mathrm{id},+}$` and `$\tilde\Pi_{\mathrm{id},-}$`. Add one sentence: `A role label is merged with the kind, $\tilde\Pi_{\mathrm{id,sym}}$ and $\tilde\Pi_{\mathrm{id,singlet}}$.`

**The idempotent table.** Four rows, rewritten:

| Symbol | Role |
|---|---|
| $\Pi_{\mathrm{id}}$ | An idempotent of the complex or dual layer, where no tilde is written |
| $\Pi_{\mathrm{id},\pm}$ | A complete sign pair of idempotents of the split-complex or reduced biquaternion layer, where no tilde is written |
| $\tilde\pi_{\mathrm{id}}$ | An idempotent of the quaternion or split-quaternion layer, in the mathematical corpus |
| $\tilde\Pi_{\mathrm{id}}$ | An idempotent or a pure state of the biquaternion or split-biquaternion layer, and the minimal left ideal $\mathbb{B}\tilde\Pi_{\mathrm{id}}$ it generates |

**§The Nilpotent Convention.** Six edits.

1. The opening: `the lower-case $\tilde\nu$ of the quaternion and split-quaternion layers and the upper-case $\tilde\Upsilon$ of the biquaternion and split-biquaternion layers` becomes `the lower-case $\tilde\pi_{\mathrm{nil}}$ of the quaternion and split-quaternion layers and the upper-case $\tilde\Pi_{\mathrm{nil}}$ of the biquaternion and split-biquaternion layers`. **The sentence that says the capital is an upsilon and not a $Y$ is deleted**, because the capital is no longer a letter of its own; in its place: `The kind is in the tag and the layer is in the case; the letter is the letter of the idempotent.`
2. The definition: `an element $\tilde\nu$ whose square vanishes, $\tilde\nu^2 = 0$` takes $\tilde\pi_{\mathrm{nil}}$ in both places.
3. The Peirce relation in the same paragraph: `$\mathbb{B}\vec\Upsilon_2 = \mathbb{B}\tilde\Pi_1$` becomes `$\mathbb{B}\vec\Pi_{\mathrm{nil},2} = \mathbb{B}\tilde\Pi_{\mathrm{id},1}$`.
4. The coordinates display: the $\Upsilon_\mu=\nu_\mu+i\nu'_\mu$ form becomes $\Pi_{\mathrm{nil},\mu}=\pi_{\mathrm{nil},\mu}+i\pi'_{\mathrm{nil},\mu}$ with the scalar part $\Pi_{\mathrm{nil},t}$ and the vector part $\vec\Pi_{\mathrm{nil}}$, and the quaternion line becomes $\tilde\pi_{\mathrm{nil}}=\pi_{\mathrm{nil},t}e_t+\cdots$ with real $\pi_{\mathrm{nil},\mu}$.
5. The subscripts paragraph: `$\tilde\nu_1, \tilde\nu_2$` becomes `$\tilde\pi_{\mathrm{nil},1}, \tilde\pi_{\mathrm{nil},2}$`.
6. The paragraph that says the standard pair carries the arrow: `$\vec\Upsilon_1 = \tfrac12(i\vec e_x - \vec e_y)$` and `$\vec\Upsilon_2 = \tfrac12(i\vec e_x + \vec e_y)$` become `$\vec\Pi_{\mathrm{nil},1}=\tfrac12(i\vec e_x-\vec e_y)$` and `$\vec\Pi_{\mathrm{nil},2}=\tfrac12(i\vec e_x+\vec e_y)$`; the sentence `the pair is written $\vec\Upsilon_1, \vec\Upsilon_2$ and never $\tilde\Upsilon_1, \tilde\Upsilon_2$` becomes `the pair is written $\vec\Pi_{\mathrm{nil},1}, \vec\Pi_{\mathrm{nil},2}$ and never $\tilde\Pi_{\mathrm{nil},1}, \tilde\Pi_{\mathrm{nil},2}$`, which is now a statement about the arrow alone.

**The nilpotent table.** Four rows, and the tilde-free row keeps its plain capital:

| Symbol | Role |
|---|---|
| $\tilde\Pi_{\mathrm{nil}}$ | A nilpotent of the biquaternion or split-biquaternion layer, and the minimal left ideal $\mathbb{B}\tilde\Pi_{\mathrm{nil}}$ it generates |
| $\Pi_{\mathrm{nil}}$ | A nilpotent of the complex, split-complex or dual layer, with the plain capital and no tilde |
| $\tilde\pi_{\mathrm{nil}}$ | A nilpotent of the quaternion or split-quaternion layer |
| $\vec\Pi_{\mathrm{nil}}$, $\vec\pi_{\mathrm{nil}}$ | A pure nilpotent, written with the arrow and without the tilde by the priority rule of *Algebra and Element Conventions*, §*The Centre and the Vector Subspace* |
| $\vec\Pi_{\mathrm{nil}}$, $\vec\pi_{\mathrm{nil}}$ | A pure nilpotent, written with the arrow and without the tilde by the priority rule of *Algebra and Element Conventions*, §*The Centre and the Vector Subspace* |

**§The Spinor Convention, both definitions.** `S_\pm(\vec u)=\mathbb{B}\tilde\Pi_\pm(\vec u)` becomes `S_\pm(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}(\vec u)`, and `\tilde\Pi_\pm(\vec u)=\tfrac12(e_t\pm i\vec u)` becomes the same glyph. In the elementary-spinor paragraph, `$d_0\tilde\Pi_+(\vec u)+d_1\nu(\vec u)$` becomes `$d_0\tilde\Pi_{\mathrm{id},+}(\vec u)+d_1\vec\pi_{\mathrm{nil}}(\vec u)$`. The bare $\nu(\vec u)$ is the companion nilpotent of the ideal, pure, and it must not survive the pass: after the wave-number migration the bare $\nu$ is the wave number, so a bare $\nu$ here would become a false statement about a frequency.

**§Summary and §Summary of Notation.** Both carry the six glyphs and both are rewritten to the tagged forms. The sentence `a root $\tilde{Ζ}$, an idempotent $\tilde\Pi$ and a nilpotent $\tilde\nu$ or $\tilde\Upsilon$ are generic elements whose glyph records what they are known to be` becomes `a root $\tilde{Ζ}$, an idempotent $\tilde\Pi_{\mathrm{id}}$ and a nilpotent $\tilde\Pi_{\mathrm{nil}}$ or $\tilde\pi_{\mathrm{nil}}$ are generic elements whose glyph records what they are known to be`. The summary table rows follow.

### maths/special-element-and-peirce-conventions.md — 330 lines, $159$ sites

The primary file of the mathematical corpus and the harder of the two, because it states the Peirce convention as well.

**§The Special Elements, opening.** The same rewrite as the physics file, with $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{nil}}$. Add the §*The Potent Tag* subsection verbatim from the physics file except for one clause, which is added here and not there: `In the general Peirce convention the glyph is read for an arbitrary associative algebra with unit, and the tag applies there too: the family is $\Pi_{\mathrm{id},1},\dots,\Pi_{\mathrm{id},n}$ and a Peirce unit is $\Upsilon_{\mathrm{nil},ij}$.`

**§The Root Convention.** The pointer sentence takes the tag; the root table does not change; add `The root is outside the potent family and carries no tag.`

**§The Idempotent Convention.** The definition, the case rule, the coordinates, the subscripts paragraph and the table, as in the physics file, with two additions that exist only here.

- The sentence `The same splitting of the identity is written $\tilde\pi_{1,2}$ in $\mathbb{H}_{\mathrm{spl}}$` becomes `written $\tilde\pi_{\mathrm{id},1,2}$`.
- The reduced-biquaternion sentence keeps $\Pi_\pm$ in the prose and becomes `$\Pi_{\mathrm{id},\pm}$` in the formula; the Peirce indices $\mathbb{B}_{\sigma\tau}=\{\breve Q:\Pi_\sigma\breve Q\Pi_\tau=\breve Q\}$ become `$\Pi_{\mathrm{id},\sigma}\breve Q\Pi_{\mathrm{id},\tau}$`, and the sentence must say that the sign is the sign of the member and not a second kind.

**§The Nilpotent Convention.** The six edits of the physics file, plus three that exist only here.

- The mixed Peirce component: `where it spans a mixed Peirce component it is written $\tilde\Upsilon_{ij}$` becomes `$\tilde\Pi_{\mathrm{nil},ij}$`.
- `The standard pair of nilpotents is the two off-diagonal Peirce units ... $\vec\Upsilon_1$ and $\vec\Upsilon_2$` becomes `$\vec\Pi_{\mathrm{nil},1}$` and `$\vec\Pi_{\mathrm{nil},2}$`.
- The sentence `$\mathbb{B}\vec\Upsilon_2 = \mathbb{B}\tilde\Pi_1$` becomes `$\mathbb{B}\vec\Pi_{\mathrm{nil},2}=\mathbb{B}\tilde\Pi_{\mathrm{id},1}$`.

**§The General Peirce Convention.** Twelve sites and the second most delicate part of the file, because the glyph there is the layer-free one.

- The family paragraph: `A family $\Pi_1,\dots,\Pi_n$ is **complete, orthogonal and idempotent** when $\Pi_i^2=\Pi_i$, $\Pi_i\Pi_j=0\ (i\ne j)$, $\sum_i\Pi_i=1$` becomes `$\Pi_{\mathrm{id},1},\dots,\Pi_{\mathrm{id},n}$` with $\Pi_{\mathrm{id},i}^2=\Pi_{\mathrm{id},i}$ and so on. The sentence `The subscripts are numeric, 1-based, and the family is unordered` stays, with one addition: `and the kind precedes them, so the first subscript of a family member is the tag`.
- The decomposition: `A_{ij}=\Pi_iA\Pi_j` becomes `A_{ij}=\Pi_{\mathrm{id},i}A\Pi_{\mathrm{id},j}`. **The components $A_{ij}$ are not touched**: they are components and not elements.
- The basis and the representative: `E_{ii}=\Pi_i` becomes `E_{ii}=\Pi_{\mathrm{id},i}`; the representative $E_{ij}\mapsto t_it_j^{-1}E_{ij}$ is untouched.
- The table of the invertibles: the row `Diagonal unit | The idempotent, $\Pi_i$` becomes $\Pi_{\mathrm{id},i}$; the row `Off-diagonal unit, abstract algebra | The nilpotent glyph, $\Upsilon_{ij}$` (becomes $\tilde\Pi_{\mathrm{nil},ij}$, not $\Upsilon_{\mathrm{nil},ij}$) becomes $\Upsilon_{\mathrm{nil},ij}$; the row `Several units in one component | $\Upsilon_{ij,1},\dots$` becomes $\Upsilon_{\mathrm{nil},ij,1},\dots$.
- The symbols table: `$\Pi_i$` becomes `$\Pi_{\mathrm{id},i}$`, `$\Upsilon_{ij}$` becomes `$\tilde\Pi_{\mathrm{nil},ij}$`.

**§The Biquaternion Peirce Convention.** Thirty-one sites.

- The family: `$\tilde\Pi_1,\tilde\Pi_2$` becomes `$\tilde\Pi_{\mathrm{id},1},\tilde\Pi_{\mathrm{id},2}$`; the sentence `The family is arbitrary: this convention fixes no pair, and no pair is preferred` is unchanged and now reads cleanly, because one letter no longer suggests a kind.
- The canonical frame: `$\tilde\Pi_\pm=\tfrac12(e_t\pm i\vec e_z)$ and $\vec\Upsilon_\pm=\tfrac12(i\vec e_x\pm\vec e_y)$` becomes `$\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec e_z)$` and `$\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec e_x\pm\vec e_y)$`. **Add one sentence**: `The frame writes the pair with the signs and the Peirce articles write it with the numbers, $\vec\Pi_{\mathrm{nil},\pm}$ and $\vec\Pi_{\mathrm{nil},1,2}$; the tag makes the two writings visibly the same pair, which the two letters did not.`
- The decomposition and the basis: `A_{ij}=\tilde\Pi_i\mathbb{B}\tilde\Pi_j` becomes the tagged form; `$\tilde\Pi_1\in A_{11}$, $\tilde\Pi_2\in A_{22}$` become tagged; `$\tilde\Upsilon_{12}\in A_{12}$, $\tilde\Upsilon_{21}\in A_{21}$` become `$\tilde\Pi_{\mathrm{nil},12}$` and `$\tilde\Pi_{\mathrm{nil},21}$`; the representative $\tilde\Upsilon_{ij}\mapsto t_it_j^{-1}\tilde\Upsilon_{ij}$ follows.
- The coordinates display: `\tilde Q=\tilde Q_{11}\tilde\Pi_1+\tilde Q_{12}\tilde\Upsilon_{12}+\cdots` becomes the tagged form. The coordinates $\tilde Q_{ij}$ are not touched.
- The table of the invertibles: all six rows take the tag; the row `Quaternion or split-quaternion layer | $\tilde\pi_1,\tilde\pi_2$ and $\tilde\nu_{12},\tilde\nu_{21}$` becomes `$\tilde\pi_{\mathrm{id},1},\tilde\pi_{\mathrm{id},2}$ and $\tilde\pi_{\mathrm{nil},12},\tilde\pi_{\mathrm{nil},21}$`; the row `Complex, split-complex or dual layer | $\Pi_1,\Pi_2$ and $\Upsilon_{12},\Upsilon_{21}$` becomes `$\Pi_{\mathrm{id},1},\Pi_{\mathrm{id},2}$ and $\Upsilon_{\mathrm{nil},12},\Upsilon_{\mathrm{nil},21}$`.
- The symbols table: three rows, the same treatment.

**§The Spin and Spinor Convention.** `$\tilde S_k=\tfrac12 i\vec e_k$` is **not** in the family and is untouched. The carriers `$S_\pm(\vec u)=\mathbb{B}\tilde\Pi_\pm(\vec u)$` and the idempotents `$\tilde\Pi_\pm(\vec u)=\tfrac12(e_t\pm i\vec u)$` take the tag. The companion in `$d_0\tilde\Pi_+(\vec u)+d_1\nu(\vec u)$` becomes `$d_1\vec\pi_{\mathrm{nil}}(\vec u)$`, for the reason given for the physics file.

**§Summary and §Summary of Notation.** Sixteen sites each. Rewrite both; the prose summary repeats the case rule in the sentence `The glyph is $\Pi$ in the tilde-free layers, $\tilde\pi$ in the quaternion and split-quaternion layers, $\tilde\Pi$ in the biquaternion and split-biquaternion layers`, which becomes `The case gives the layer and the tag gives the kind: $\Pi_{\mathrm{id}}$ and $\Pi_{\mathrm{nil}}$ in the tilde-free layers, $\tilde\pi_{\mathrm{id}}$ and $\tilde\pi_{\mathrm{nil}}$ in the quaternion and split-quaternion layers, $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{nil}}$ in the biquaternion and split-biquaternion layers.`

### physics/physics-units-and-common-elements-conventions.md — 292 lines, $26$ sites

This file is a catalogue, so it is edited row by row and the rows are the definition of the dimension.

**§The Layer Glyphs, the row of $\tilde\Pi$.** Becomes `$\tilde\Pi_{\mathrm{id}}$`, with the formula `$\Pi_{\mathrm{id},t}e_t+\vec\Pi_{\mathrm{id}}$, with $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$`, the space `$\mathbb{B}$; $\mathbb{B}_{\Psi}$ when $\tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}}$`, and the meaning cell `A Hermitian idempotent is a pure state; $\mathbb{B}\tilde\Pi_{\mathrm{id}}$ is the minimal left ideal, the state module. The retarded pure state of the moving-charge exercise is $\tilde\Pi_{\mathrm{id}}(\vec u_R)=\tfrac12(e_t+i\vec u_R)$`.

**The row of $\tilde\pi$ is split into two rows.** This is the most important single edit in the file, because the row is the only place in the corpus where two meanings share a glyph and the row currently records the doubling without a mark.

| Symbol | Name | Formula | Dimension | Space | Meaning |
|---|---|---|---|---|---|
| $\tilde\pi_{\mathrm{id}}$ | Idempotent of the quaternion and split-quaternion layers | $\tilde\pi_{\mathrm{id},1,2}=\tfrac12(1\pm\vec e_y)$; $\tilde\pi_{\mathrm{id}}=\pi_{\mathrm{id},t}e_t+\vec\pi_{\mathrm{id}}$ | $1$ | The quaternion and split-quaternion layers | The idempotent pair of the two layers, the kind in the tag and the layer in the case. It is never the canonical momentum, which is the bare $\tilde\pi$, and never the Goldstone field, which is the pure element $\vec\pi$ |
| $\tilde\pi$ | Canonical momentum | $\tilde\pi_\eta=(p_\eta-\varkappa A_\eta)e_t$, with the scalar part constrained or central | $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$ | $\mathbb{B}$ | The canonical momentum of the canonical-quantization, Landau-level and quantum-gravity articles, $[\tilde\pi_x,\tilde\pi_y]=i\hbar\varkappa B_z e_t$. Untagged, because it is not a potent element, and the bare glyph now means this and nothing else |

**The rows of $\tilde\nu$ and $\tilde\Upsilon$.** Two rows become three, because the pure nilpotent is no longer a footnote of the table:

| Symbol | Name | Formula | Dimension | Space | Meaning |
|---|---|---|---|---|---|
| $\tilde\pi_{\mathrm{nil}}$ | Nilpotent of the quaternion layer | $\pi_{\mathrm{nil},t}e_t+\vec\pi_{\mathrm{nil}}$, with $\tilde\pi_{\mathrm{nil}}^2=0$ | $1$ | The null cone, in neither sector | The same letter as the idempotent, the kind in the tag |
| $\tilde\Pi_{\mathrm{nil}}$ | Nilpotent of the biquaternion layer | $\Pi_{\mathrm{nil},t}e_t+\vec\Pi_{\mathrm{nil}}$, with $\tilde\Pi_{\mathrm{nil}}^2=0$ | $1$ | The null cone, in neither sector | The same letter as the idempotent, the kind in the tag |
| $\vec\Pi_{\mathrm{nil}}$ | Pure nilpotent of the biquaternion layer | $\vec\Pi_{\mathrm{nil},1}=\tfrac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},2}=\tfrac12(i\vec e_x+\vec e_y)$ | $1$ | The null cone | The standard Peirce pair; the arrow and no tilde, by the priority rule |

**§The Layer Glyphs, the scope paragraph.** The sentence `a pure element written with an arrow, $\vec Q$, $\vec q$, $\vec u$, $\vec U$, $\vec{Ζ}$, $\vec\Upsilon$, $\vec\pi$` becomes `..., $\vec{Ζ}$, $\vec\Pi_{\mathrm{nil}}$, $\vec\pi$`, and the sentence after it gains a clause: `the arrowed list is short, because the arrow falls on the nilpotent of the same letter as the idempotent, $\vec\Pi_{\mathrm{nil}}$ beside $\tilde\Pi_{\mathrm{id}}$, and the reader is told the kind twice rather than told it by a letter`.

**§The Common Elements, the sector paragraph.** The sentence `The sector precedes the role and the index, so $\tilde S_{\Psi,\mathrm{tot},\eta}$ and $\tilde J_{\Phi,\nu}$` gains one clause: `and the potent tag is a label of the same kind, so a sector, if one were ever written on a potent glyph, would precede the tag: the order is sector, kind, sign, index`.

**§The Observables, the States and the Quantum Objects, the row of $\tilde{\mathcal E}_{\Psi}$.** The meaning cell ends `a rank-one effect is the idempotent $\tilde\Pi$`, which becomes `a rank-one effect is the idempotent $\tilde\Pi_{\mathrm{id}}$`.

**§The Most Common Quaternions and Biquaternions.** Three sites; the glyphs take the tag and no dimension changes.

### physics/algebra-and-element-conventions.md — 446 lines, $6$ sites

**§The Centre and the Vector Subspace, the pure glyphs.** `the pure nilpotent is $\vec\Upsilon$ in the biquaternion layer and $\vec\nu$ in the quaternion layer` becomes `the pure nilpotent is $\vec\Pi_{\mathrm{nil}}$ in the biquaternion layer and $\vec\pi_{\mathrm{nil}}$ in the quaternion layer`. The pure root $\vec{Ζ}$ and $\vec\zeta$ are untouched.

**The same section, the arrow-over-tilde paragraph.** Three sentences change and one must be replaced.

- `a pure root is $\vec{Ζ}$ and a pure nilpotent is $\vec\Upsilon$ (or $\vec\zeta$ and $\vec\nu$ in the quaternion layer)` becomes `..., a pure nilpotent is $\vec\Pi_{\mathrm{nil}}$ (or $\vec\pi_{\mathrm{nil}}$ in the quaternion layer)`.
- `never $\tilde{Ζ}$ or $\tilde\Upsilon$` becomes `never $\tilde{Ζ}$ or $\tilde\Pi_{\mathrm{nil}}$`.
- `The special conventions that write the root $\tilde{Ζ}$ or the nilpotent $\tilde\Upsilon$ name the general element of that class` becomes `... or the nilpotent $\tilde\Pi_{\mathrm{nil}}$ ...`.
- `no glyph of the corpus carries both: the general element is $\vec Q$ and not an arrowed $\tilde Q$, and an idempotent has no arrowed form at all` becomes `no glyph of the corpus carries both: the general element is $\vec Q$ and not an arrowed $\tilde Q$, and the arrow falls on one tag only — $\vec\Pi_{\mathrm{nil}}$ and $\vec\pi_{\mathrm{nil}}$ are written and $\vec\Pi_{\mathrm{id}}$ and $\vec\pi_{\mathrm{id}}$ are not`. The replacement is not optional: without it the file contradicts the scheme, and the contradiction is exact, because the old sentence forbids an arrowed $\Pi$ while the new scheme writes one.

### maths/algebra-and-element-conventions.md — 385 lines, $19$ sites

The same two paragraphs as the physics file, with the split-biquaternion and split-quaternion layers added to every clause, and then the notation table.

**§The Summary of Notation, four rows.** `$\tilde\nu$ | A nilpotent of the quaternion or split-quaternion layer` becomes `$\tilde\pi_{\mathrm{nil}}$`; `$\tilde\Upsilon$` becomes `$\tilde\Pi_{\mathrm{nil}}$`; `$\Upsilon$` becomes `$\Pi_{\mathrm{nil}}$`; the row `$\vec{Ζ}$, $\vec\Upsilon$ | A pure root of $1$ and a pure nilpotent ...; $\vec\zeta$ and $\vec\nu$ in the quaternion and split-quaternion layers` becomes `$\vec{Ζ}$, $\vec\Pi_{\mathrm{nil}}$ | ...; $\vec\zeta$ and $\vec\pi_{\mathrm{nil}}$ in the quaternion and split-quaternion layers`.

### maths/matrix-representations-conventions.md — 965 lines, $125$ sites

The largest site count outside the two special-element files, and the file that fixes the canonical frame.

**§The Peirce Frame, $28$ sites.** The four-element basis `(\tilde\Pi_+,\vec\Upsilon_+,\vec\Upsilon_-,\tilde\Pi_-)` becomes `(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})`. The products `\vec\Upsilon_+\vec\Upsilon_-=\tilde\Pi_-` and `\vec\Upsilon_-\vec\Upsilon_+=\tilde\Pi_+` become `$\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-}$` and `$\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+}$`. The squares $\vec\Upsilon_\pm^2=0$ become $\vec\Pi_{\mathrm{nil},\pm}^2=0$.

**§The Switch Between the Two Frames, $64$ sites.** The change of frame uses the four units; every glyph takes the tag, and **$C_{\Pi}$ is a matrix and does not**: its label names the change and not an element, and it is entered in the exclusion list of §*The Plain Capitals Are Not One Family*.

**§The Two Tensor Factors, §The Bridge to the $4\times4$ Displays, §Summary, §Summary of Notation.** The glyphs take the tag; the arrays, indices and labels do not.

### physics/matrix-representations-conventions.md — 1117 lines, $136$ sites

The same as the mathematical file, section by section, plus one that exists only here.

**§The Legacy Pauli Gamma Formulation, $8$ sites.** The Peirce pair appears in the gamma display. The glyphs take the tag and **the display is not rearranged**: a gamma array is read as it stands, and $\gamma_5$ keeps its index, which belongs to that display.

**§The $M_4(\mathbb{C})$ Pauli Representation and §The Pauli Form, $6$ sites.** The glyphs take the tag; the matrices $M_4$ do not.

### maths/norm-and-unitary-conventions.md and physics/norm-and-pairing-conventions.md, $2$ sites each

One sentence each, §*The Unitary Convention*: `beside the root $\tilde{Ζ}$, the idempotent $\tilde\Pi$ and the nilpotent $\tilde\nu$` becomes `beside the root $\tilde{Ζ}$, the idempotent $\tilde\Pi_{\mathrm{id}}$ and the nilpotent $\tilde\pi_{\mathrm{nil}}$`. Nothing else in either file.

### maths/index-and-notation-conventions.md — 468 lines, $5$ sites

**§The Subscripts.** The sentence `as in $\tilde\Pi_+$ and $\tilde\Pi_-$` becomes `as in $\tilde\Pi_{\mathrm{id},+}$ and $\tilde\Pi_{\mathrm{id},-}$`; the table row `a sign | $\tilde\Pi_\pm$` becomes `a sign | $\tilde\Pi_{\mathrm{id},\pm}$`; the reduced-biquaternion sentence keeps $\Pi_\pm$ in the prose and takes `$\Pi_{\mathrm{id},\pm}$` in the formula. **Add one sentence to the paragraph on the label**, because this file is where the rule lives: `The potent tag is the leading label of a potent glyph, and it precedes the sign and the index for the reason every label does: $\tilde\Pi_{\mathrm{id},1}$ and not $\tilde\Pi_{1,\mathrm{id}}$.`

### physics/index-and-notation-conventions.md — 152 lines, $7$ sites

The same sentence and the same addition, in §*The Subscripts*. In §*The Labels* the sentence `the truncated pair $\vec\Upsilon_1,\vec\Upsilon_2$` becomes `the truncated pair $\vec\Pi_{\mathrm{nil},1},\vec\Pi_{\mathrm{nil},2}$`, and it is worth one clause: `the pair is written with the arrow and the tag, and the letters $a$ and $a^{*}$ are the abstract ladder, which is not an element`.

### maths/operator-family-conventions.md — 252 lines, $11$ sites

**§The Change $C_{\Pi}$, $7$ sites.** The matrix $C_{\Pi}$ keeps its glyph throughout: it is a change of frame, its columns are the four Peirce units, and the label names the change. Add one sentence at its first use: `The label is the frame and not an element: the matrix stays $C_{\Pi}$, and $C_{\Pi_{\mathrm{id}}}$ is not written.`

**§$L$, $R$, $LR$, $\Theta$, $2$ sites, and the two summaries, $2$ sites.** The glyphs take the tag.

### physics/operator-and-calculus-conventions.md — $3$ sites

**§The Legacy Pauli Gamma Formulation.** The Peirce pair in the gamma display takes the tag, and the display is not rearranged, as in the matrix file.

### The five files with no potent glyph

`frame-and-metric-conventions.md` and `product-and-form-conventions.md` in both corpora, and `maths/operator-and-calculus-conventions.md`, carry none of the nine families and are not opened. Their checks are the corpus-wide checks and not edits. The sub-agent verifies the emptiness before skipping a file: `grep -c '\\Pi\|\\pi\|\\Upsilon\|\\nu' <file>` is not the test, because it counts $\pi$ the constant; the test is the pattern of §*Checks Before a Batch Is Closed*, check 1 and check 2.

## 9. The Three Exceptions

Each is cleared before the mechanical pass runs, and each is cleared in a named file list, not by a rule.

### The canonical momentum

$\tilde\pi$ is the mechanical momentum in seven physics articles. These sites keep the bare glyph and are skipped by the pass:

| article | sites |
|---|---:|
| `physics/landau-levels-in-biquaternionic-form.md` | $53$ |
| `physics/physics-units-and-common-elements-conventions.md` | $4$ |
| `physics/the-kinetic-momentum-a-bracket-that-does-not-close.md` | $3$ |
| `physics/quantum-gravity-in-the-biquaternion-framework-the-two-sided-obstruction-and-the-modular-temperature.md` | $2$ |
| `physics/the-fourier-transform-and-the-coupled-klein-gordon-equation-in-biquaternionic-form.md` | $2$ |
| `physics/the-vacuum-state-and-the-casimir-effect-in-biquaternionic-form.md` | $1$ |

**Correction, measured.** This table first carried a seventh row, `special-element-conventions.md`, with three sites. Those three sites do not exist and never did: the file writes `$\tilde\pi$` twice, both times for the **idempotent** of the quaternion layer, in its own case rule and in its own notation table. They are tagged, and the file is not an exception. The row was removed. The units file carries four and not three.

The forms in use are $\tilde\pi_\eta=(p_\eta-\varkappa A_\eta)e_t$ and $[\tilde\pi_x,\tilde\pi_y]=i\hbar\varkappa B_z e_t$. The dimension is $\mathrm{M}\,\mathrm{L}\,\mathrm{T}^{-1}$, so the tag would be not merely wrong but false.

In `landau-levels-in-biquaternionic-form.md` the two readings coexist in one article: the momentum is the great majority of the $53$ sites and the idempotent occurs in the discussion of the algebra. The file is edited site by site, and the test is the dimension and the commutator, not the position in the sentence.

### The direction vector

$\vec\nu$ is a direction or a frequency four-vector in eight physics articles, and it is not the pure nilpotent. It is renamed in step 2, before $\nu$ is freed:

| article | sites | meaning | new glyph |
|---|---:|---|---|
| `physics/the-dirac-maxwell-correspondence-in-biquaternionic-form.md` | $10$ | spin axis, and $\vec\nu=\mathrm{grad}\sqrt\epsilon/\sqrt\epsilon$ | $\vec u_{\mathrm{sp}}$, $\vec G$ |
| `physics/the-neutron-in-biquaternionic-form.md` | $3$ | the unit direction of $\sigma=\tilde\Pi_{\mathrm{id},+}(\vec\nu)$ | $\vec u_{\mathrm{ls}}$ |
| `physics/the-proton-in-biquaternionic-form.md` | $2$ | the same | $\vec u_{\mathrm{ls}}$ |
| `physics/the-electro-gravimagnetic-field-and-the-magnetic-charge-mass-hypothesis.md` | $2$ | a direction | $\vec u_{\mathrm{eg}}$ |
| `physics/the-dirac-equation-in-biquaternionic-form.md` | $1$ | spin axis | $\vec u_{\mathrm{sp}}$ |
| `physics/shock-electromagnetic-waves.md` | $1$ | a direction | $\vec u_{\mathrm{sh}}$ |
| `physics/radiation-from-accelerated-charges-in-biquaternionic-form.md` | $1$ | a direction | $\vec u_{\mathrm{rad}}$ |
| `physics/maxwells-equations-in-the-biquaternionic-formulation.md` | $1$ | the frequency four-vector $\vec\nu$ of the characteristic equation | $\tilde\Omega$ |

The letter $\vec u$ is the corpus's unit vector, written in $3\,404$ displays, so a unit direction is $\vec u$ with a role subscript and no new letter is invented. The one non-unit case is the logarithmic derivative, written $\vec G$ because $G$ is already the exponent of $\epsilon=\exp(2G)$ in that same article. The Maxwell case is separate: $\nu_\tau$ and $\vec\nu$ there are the frequency four-vector of Alexeyeva's characteristic equation, $\nu_\tau^2(\nu_\tau^2/c^2-\lVert\vec\nu\rVert^2)^2=0$, not a direction, and it becomes $\tilde\Omega$.

The remaining $\vec\nu$ sites are the pure quaternion nilpotent of the conventions and take the tag: `maths/special-element-and-peirce-conventions.md` $4$, `maths/algebra-and-element-conventions.md` $3$, `physics/special-element-conventions.md` $2$, `physics/algebra-and-element-conventions.md` $2$.

### The vector part of the general nilpotent

The conventions write the general nilpotent's vector part as $\vec\Upsilon=\vec\nu+i\vec\nu'$ and the pure nilpotent as $\vec\Upsilon$ with the same glyph. That collision exists today and the pass carries it forward unchanged: both become $\vec\Pi_{\mathrm{nil}}$.

It is recorded because it is the one place where the tag does not improve matters. A fourth tag, $\vec\Pi_{\mathrm{nil},\mathrm{vp}}$, is the fix and the pilot does not take it: a pass that adds one distinction at a time is checkable and a pass that adds two is not. The sub-agent records the sites it sees in the report and does not invent the fourth tag.

## 10. The Order of Substitutions

Five steps, and the order is not free.

**Step 0, freeze.** `git status` and commit or stash. The pass rewrites $462$ files and no per-file diff is worth reading afterwards.

**Step 1, the conventions.** The thirteen files of §*The Conventions, File by File*, by hand. This is the only step done by hand and it is the longest. A convention file is finished when its two tables, its two summaries and its coordinate displays agree with each other and with §*The Two Principles*.

**Step 2, the exceptions.** The momentum list, the direction list and the coordinates of §*The Coordinates*, by explicit edit list.

**Step 3, the six accented families.** The script below, over the whole tree except the seven momentum files. Safe because a tilde or an arrow on one of the four letters has one meaning everywhere once step 2 is done.

**Step 4, the plain capitals.** The whitelist only, built as §*The Plain Capitals Are Not One Family* prescribes. Two rules and not one. A plain $\Pi$ keeps its letter and gains the tag, $\Pi_{\mathrm{id}}$, and its accent, if it has one, is the layer's. A plain $\Upsilon$ that is a nilpotent goes onto the $\Pi$ family **and takes the accent of its layer, not one chosen by the script**: $\Pi_{\mathrm{nil}}$ in a tilde-free article, $\vec\Pi_{\mathrm{nil}}$ where the element is pure. A plain $\Upsilon$ that is the meson or a symbol name in prose is left alone, which is why the step needs the whitelist and a reader.

**Step 5, the audit.** §*Checks Before a Batch Is Closed*.

### The script

Validated on the two Stage B articles and on a synthetic line that carries every hard form. It handles the three spellings, `\tilde\Pi`, the spaced `\tilde \Pi` and the braced `\tilde{\Pi}`, the single-token subscript, the balanced nested subscript, the upright label, the already-tagged site and the superscript.

```python
import re, pathlib

KIND  = {'Pi': 'id', 'pi': 'id', 'Upsilon': 'nil', 'nu': 'nil'}
GLYPH = {'Pi': 'Pi', 'pi': 'pi', 'Upsilon': 'Pi', 'nu': 'pi'}
# the family is six sites and not eight: \vec\Pi and \vec\pi are not sites
SITES = [('Pi', 'Pi', 'id', ('tilde',)), ('pi', 'pi', 'id', ('tilde',)),
         ('Upsilon', 'Pi', 'nil', ('tilde', 'vec')), ('nu', 'pi', 'nil', ('tilde', 'vec'))]

def read_sub(s, i):
    r"""s[i] == '_'. Return (content, end): balanced {...} or a single token."""
    j = i + 1
    if j < len(s) and s[j] == '{':
        depth, k = 0, j
        while k < len(s):
            if s[k] == '\\':
                k += 2
                continue
            if s[k] == '{':
                depth += 1
            elif s[k] == '}':
                depth -= 1
                if depth == 0:
                    return s[j + 1:k], k + 1
            k += 1
        raise ValueError('unbalanced subscript at %d' % i)
    m = re.match(r'\\?[A-Za-z0-9+\-]+', s[j:])
    if not m:
        return None, i
    return m.group(0), j + m.end()

def first_word(sub):
    r"""The first word of a \mathrm{...} subscript, or None. 'id,sym' gives 'id'."""
    m = re.match(r'\s*\\mathrm\{([A-Za-z]+)(?=[,}])', sub)
    return m.group(1) if m else None

def unbrace(text, letter):
    r"""\tilde{\Pi} to \tilde\Pi, so the three spellings meet one rule."""
    return re.sub(r'\\(tilde|vec)\s*\{\\%s\}' % letter,
                  lambda m: '\\' + m.group(1) + '\\' + letter, text)

def convert(text, letter, kind, glyph, accents, optional=False, emit=None):
    r"""optional: a site with no accent is a site too. emit: the accent written in
    place of the one matched, '' for none. Step 4 is the only caller that sets either."""
    alt = '|'.join(accents)
    pat = re.compile((r'(?:\\(%s)\s*)?\\%s(?![A-Za-z])' if (optional or emit is not None)
                      else r'\\(%s)\s*\\%s(?![A-Za-z])') % (alt, letter))
    out, i = [], 0
    while True:
        m = pat.search(text, i)
        if not m:
            out.append(text[i:])
            return ''.join(out)
        out.append(text[i:m.start()])
        accent = emit if emit is not None else ('\\' + m.group(1) if m.group(1) else '')
        j, sub = m.end(), None
        if j < len(text) and text[j] == '_':
            sub, j = read_sub(text, j)
            if sub is None:
                out.append(m.group(0))
                i = m.end()
                continue
        if sub is None:
            out.append('%s\\%s_{\\mathrm{%s}}' % (accent, glyph, kind))
        elif first_word(sub) in ('id', 'nil'):
            out.append('%s\\%s_{%s}' % (accent, glyph, sub))       # idempotent run
        else:
            w = re.match(r'\s*\\mathrm\{([A-Za-z]+)(?=[,}^])', sub)
            if w:
                tail = sub[w.end():]
                if tail.startswith('}'):
                    tail = tail[1:]
                out.append('%s\\%s_{\\mathrm{%s,%s}%s' % (accent, glyph, kind, w.group(1), tail) + '}')
            else:
                out.append('%s\\%s_{\\mathrm{%s},%s}' % (accent, glyph, kind, sub))
        i = j

for root in ('articles_physics', 'articles_maths'):
    for path in pathlib.Path(root).glob('*.md'):
        text = path.read_text()
        new = text
        for letter, glyph, kind, accents in SITES:
            for a in accents:
                new = unbrace(new, letter)
            new = convert(new, letter, kind, glyph, accents)
        if new != text:
            path.write_text(new)

# step 4, one whitelisted file at a time and never over the tree. WHITELIST is built
# by hand from §*The Plain Capitals Are Not One Family*, one line per file and family.
for path in WHITELIST:
    p = pathlib.Path(path)
    t = p.read_text()
    # a plain capital is plain only if step 3 has already cleared the accented sites
    assert not re.search(r'\\(?:tilde|vec)\s*[{]?\\Upsilon(?![A-Za-z])', t), path
    # the accent is the file's, and the caller sets it: '' in a tilde-free article,
    # '\\vec' where the element is pure. The script never chooses one.
    t = convert(t, 'Upsilon', 'nil', 'Pi', ('tilde',), optional=True, emit=ACCENT[path])
    t = convert(t, 'Pi', 'id', 'Pi', ('tilde',), optional=True)
    p.write_text(t)
```

**Three defects of the first draft of this script, fixed above, and each of them cost a run.**
The first draft matched `(?:(?:\\tilde|\\vec)\s*)?\\%(letter)` with the accent optional, so a run over $\nu$ rewrote every plain $\nu$ in the corpus, `$\nu_t$` and `$\nu_\pm$` included. The accent is not optional and it is not free: the table of six sites above is the whole family.
The first draft also matched a trailing `\}?`, so at a site like `{e_t+\vec\Upsilon}` it ate the closing brace of the enclosing group and the file went unbalanced; the brace belongs to the group and not to the site.
The first draft read an already-tagged subscript by testing `sub.startswith('\\mathrm{') and sub.endswith('}')`, which is false as soon as the subscript continues after the word, `\mathrm{id},\pm`. A re-run then produced `_{\mathrm{id},\mathrm{id},\pm}`. The test is the first word, and the guard is that the first word is `id` or `nil`.

Two smaller ones. The loop over the tree was `pathlib.Path('.').glob('articles_physics/*.md articles_maths/*.md')`, which expands nothing, so the draft ran over zero files and printed no error. And a plain $\Pi$ or $\Upsilon$ is not a site: `\vec\pi` names the Goldstone field and `\vec\Pi` names nothing in this pass, so neither is in `SITES`. A run with `('pi', 'pi', 'id', ('tilde', 'vec'))` tags 60 Goldstone fields in one go.

The script is still not a release. Three things it does not do, and the sub-agent must do them outside it. It does not skip the seven momentum articles, so `landau-levels-in-biquaternionic-form.md` must be excluded from the glob. It has no plain-capital mode by default: step 4 calls the same function with `optional=True`, once with `emit=None` for the $\Pi$ family, which keeps the letter it finds, and once with `emit='\\tilde'` for the $\Upsilon$ family, which changes the letter as well as adding the tag. It runs on one whitelisted file at a time, and the file is named by hand. And it does not touch the coordinate letters, which need the same treatment applied to $\Upsilon_t$ and $\nu_t$ with the letter changed on the right-hand side.

**The self-test output below includes the two plain-capital sites, `$\Pi_\pm$` and `$\Pi\bar\Pi=\Pi$`, which the script above does not touch.** They are in the line because it is also the record of the step-4 table; a run of the script above leaves them as they are, and that is correct.

Its self-test is one line, and it is the check that the pass has not broken the grammar:

```
in :  $\tilde\Pi_{s_{\mathrm{tot}}}$, $\tilde\Pi_{\vec u_x}$, $\tilde\Pi_{\mathrm{sym}}$, $\tilde\Pi_{\mathrm i}$, $\tilde\Pi_{1,\pm1}$, $\tilde\Pi_{-\vec u}$, $\tilde\Pi_\pm$, $\tilde\Pi_1$, $\tilde\Pi$, $\tilde \Pi$, $\vec \Upsilon_{x}$, $\vec\Upsilon_{-+}$, $\tilde\nu^{2}=0$, $\vec\Upsilon^{*}$, $\tilde\pi_{1,2}$, $\Pi_\pm$, $\Pi_1$, $\Pi$, $\Pi\bar\Pi=\Pi$, $\tilde{\Pi}$, $\vec{\nu}$
out:  $\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}}}$, $\tilde\Pi_{\mathrm{id},\vec u_x}$, $\tilde\Pi_{\mathrm{id,sym}}$, $\tilde\Pi_{\mathrm{id},\mathrm i}$, $\tilde\Pi_{\mathrm{id},1,\pm1}$, $\tilde\Pi_{\mathrm{id},-\vec u}$, $\tilde\Pi_{\mathrm{id},\pm}$, $\tilde\Pi_{\mathrm{id},1}$, $\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}$, $\vec\Pi_{\mathrm{nil},x}$, $\vec\Pi_{\mathrm{nil},-+}$, $\tilde\pi_{\mathrm{nil}}^{2}=0$, $\vec\Pi_{\mathrm{nil}}^{*}$, $\tilde\pi_{\mathrm{id},1,2}$, $\Pi_{\mathrm{id},\pm}$, $\Pi_{\mathrm{id},1}$, $\Pi_{\mathrm{id}}$, $\Pi_{\mathrm{id}}\bar\Pi_{\mathrm{id}}=\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}$, $\vec\pi_{\mathrm{nil}}$
```

Three of the outputs are decisions and not mechanics, and the sub-agent must read them before running anything over the tree: $\tilde\Pi_{\mathrm{id},\mathrm i}$ keeps the roman `i` in its own slot, $\Pi_{\mathrm{id}}\bar\Pi_{\mathrm{id}}$ puts the tag on the conjugate as well as on the glyph it conjugates, and $\tilde\Pi_{\mathrm{id,sym}}$ merges a bare word while $\tilde\Pi_{\mathrm{id},\mathrm i}$ does not.

The plain capitals take a second table, because their letter is kept and not changed. Run against a whitelisted file only:

```
# a tilde-free file, ACCENT[path] = ''
in :  $\Pi_{12}$, $\Pi$, $\Upsilon_{12}$, $\Upsilon$
out:  $\Pi_{\mathrm{id},12}$, $\Pi_{\mathrm{id}}$, $\Pi_{\mathrm{nil},12}$, $\Pi_{\mathrm{nil}}$
```

The two lines differ in two things: the accent, which step 3 requires and step 4 supplies, and the letter of the $\Upsilon$ family, which becomes $\Pi$ in both steps. There is no output line of this file in which a nilpotent is written $\Upsilon_{\mathrm{nil}}$: that glyph is not in the roster. A bare $\Upsilon$ becomes $\tilde\Pi_{\mathrm{nil}}$ only because on the right of that line it is a nilpotent; the same glyph is the $\Upsilon$ meson in the electroweak articles and a symbol name in two others, which is why the step-4 run needs the whitelist and not the tree.

## 11. The Pilot

Four stages. A stage is closed only when its check passes, and the check is run before the next stage opens.

**Stage A, the thirteen convention files.** By hand, in this order: the two special-element files, the two algebra files, the units file, the two matrix files, the two index files, the two norm files, the operator-family file, the physics operator-and-calculus file. Stage A is closed when four conditions hold: §*The Potent Tag* is stated in both special-element files with the layer table; the $\tilde\pi$ row of the units file is split in two; the sentence that calls the capital an upsilon and not a $Y$ is gone from both corpora; and no table in either corpus writes an untagged $\Pi$, $\Pi_\pm$ or $\Upsilon$ for a member of the potent family, or explains a nilpotent by *where no tilde is written*. Check 11 is that fourth condition.

**Stage B, three articles end to end.**

| article | sites | why |
|---|---:|---|
| `maths/the-peirce-basis-of-the-biquaternion-algebra.md` | $147$ | the Peirce basis, both kinds in one display |
| `physics/the-biquaternion-vacuum-as-a-minimal-idempotent.md` | $179$ | the vacuum ideal, the ladder, both kinds |
| `physics/exceptional-points-and-the-nilpotent-regime-in-the-biquaternion-spectrum.md` | $28$ | the nilpotent normal form, small and sharp |

The exceptional-points article carries one defect that is older than the pass: it writes the biquaternion nilpotent as $\tilde\nu$, $26$ sites, where the case rule asks for the capital. The pass reads the layer from the algebra and not from the glyph there, so those $26$ sites become $\tilde\Pi_{\mathrm{nil}}$ and the article gains no $\tilde\pi_{\mathrm{nil}}$ at all. That article is the whole of the defect: the other $\tilde\nu$ sites of the tree are quaternion-layer or directions.

Stage B is read line by line. The question is not whether the substitution ran but whether the prose still reads: a sentence such as *a non-zero idempotent generates the minimal left ideal* becomes *a non-zero $\tilde\Pi_{\mathrm{id}}$ generates $\mathbb{B}\tilde\Pi_{\mathrm{id}}$*, and the reader must be able to follow it. This stage has been rehearsed once, on copies of the last two articles: brace counts held at $649/649$ and the tag counts matched the site counts.

**Stage C, the accented families over the tree.** Batch by descending site count. The top of the list, with the split of the family inside each file:

| file | total | $\tilde\Pi$ | $\Pi$ | $\Pi_\pm$ | $\tilde\pi$ | $\tilde\Upsilon$ | $\vec\Upsilon$ | $\tilde\nu$ | $\vec\nu$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `maths/the-n-regular-spectrally-regular-sector.md` | $593$ | $316$ | $0$ | $0$ | $0$ | $0$ | $277$ | $0$ | $0$ |
| `maths/square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.md` | $378$ | $0$ | $378$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| `maths/the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.md` | $354$ | $301$ | $53$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| `maths/one-sided-operators-on-the-n-degenerate-sector.md` | $347$ | $197$ | $0$ | $0$ | $0$ | $0$ | $14$ | $136$ | $0$ |
| `maths/ideals-and-peirce-decomposition-of-the-split-complex-algebra.md` | $340$ | $0$ | $340$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| `maths/the-eigenbasis-of-a-spectrally-regular-biquaternion.md` | $321$ | $181$ | $0$ | $0$ | $0$ | $0$ | $140$ | $0$ | $0$ |
| `maths/eigenvalue-decomposition-and-eigenbasis-of-a-split-complex-number.md` | $317$ | $6$ | $274$ | $33$ | $0$ | $0$ | $4$ | $0$ | $0$ |
| `maths/the-jordan-basis-of-a-spectrally-degenerate-biquaternion.md` | $309$ | $162$ | $0$ | $0$ | $0$ | $0$ | $147$ | $0$ | $0$ |
| `maths/eigenvalue-decomposition-and-eigenbasis-of-a-reduced-biquaternion.md` | $304$ | $6$ | $263$ | $30$ | $0$ | $0$ | $5$ | $0$ | $0$ |
| `maths/square-roots-of-one-and-the-idempotents-of-the-split-complex-algebra.md` | $302$ | $0$ | $302$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| `maths/worked-examples-of-an-eigenbasis-of-a-biquaternion.md` | $296$ | $175$ | $0$ | $0$ | $0$ | $0$ | $121$ | $0$ | $0$ |
| `maths/ideals-and-peirce-decomposition-of-the-algebra-of-the-reduced-biquaternions.md` | $277$ | $0$ | $276$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| `maths/m4c-pauli-representation.md` | $255$ | $103$ | $82$ | $0$ | $0$ | $0$ | $70$ | $0$ | $0$ |
| `maths/split-biquaternion-idempotents-and-projections.md` | $229$ | $215$ | $0$ | $0$ | $14$ | $0$ | $0$ | $0$ | $0$ |
| `maths/worked-examples-of-eigenbasis-of-a-split-complex-number.md` | $221$ | $0$ | $218$ | $3$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| `maths/two-sided-operators-on-the-n-degenerate-sector.md` | $217$ | $139$ | $0$ | $0$ | $0$ | $0$ | $4$ | $74$ | $0$ |
| `maths/worked-examples-of-eigenbasis-of-a-reduced-biquaternion.md` | $203$ | $0$ | $200$ | $3$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| `maths/the-special-decomposition-of-a-biquaternion-under-a-peirce-basis.md` | $200$ | $148$ | $0$ | $0$ | $0$ | $0$ | $52$ | $0$ | $0$ |
| `maths/the-polarized-module-of-the-biquaternion-algebra.md` | $199$ | $127$ | $0$ | $0$ | $0$ | $0$ | $72$ | $0$ | $0$ |
| `maths/split-quaternion-idempotents-and-projections.md` | $184$ | $5$ | $1$ | $0$ | $178$ | $0$ | $0$ | $0$ | $0$ |
| `physics/the-biquaternion-vacuum-as-a-minimal-idempotent.md` | $179$ | $157$ | $0$ | $0$ | $0$ | $0$ | $22$ | $0$ | $0$ |
| `maths/the-companion-nilpotents-of-the-biquaternion-algebra.md` | $172$ | $122$ | $0$ | $0$ | $0$ | $0$ | $50$ | $0$ | $0$ |
| `physics/the-wick-theorem-in-biquaternionic-form.md` | $167$ | $35$ | $0$ | $0$ | $0$ | $0$ | $132$ | $0$ | $0$ |
| `maths/m2c-pauli-representation.md` | $167$ | $87$ | $5$ | $0$ | $0$ | $0$ | $75$ | $0$ | $0$ |

The distribution is the argument for the order. The idempotent letter carries $18\,851$ sites and the accented nilpotent $3\,621$, and the exceptions all live in the smaller number.

**Stage D, the plain capitals.** The whitelist, one file at a time, with the exclusion list open beside it. This stage is last because it is the only one that can be wrong in a way no check detects: a wrongly tagged $\Pi$ is syntactically perfect and semantically false.

## 12. Worked Examples

**The exceptional point.**

$$
\mathsf M_2(\tilde Q)\sim\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}
=Q_tI_2+\mathsf M_2(\tilde\Pi_{\mathrm{nil}}),
\qquad
\mathsf M_2(\tilde\Pi_{\mathrm{nil}})=\begin{pmatrix}0&1\\0&0\end{pmatrix},
\qquad
\exp(\tilde\Pi_{\mathrm{nil}})=e_t+\tilde\Pi_{\mathrm{nil}} .
$$

**The two kinds in one display.** This is the display the pass exists for.

$$
\mathcal{B}(\vec u)=\bigl(\tilde\Pi_{\mathrm{id},+},\ \vec\Pi_{\mathrm{nil},-+},\ \vec\Pi_{\mathrm{nil},+-},\ \tilde\Pi_{\mathrm{id},-}\bigr),
\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec a+\vec b),
\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec a-\vec b).
$$

**The minimal left ideal.**

$$
\mathbb{B}\vec\Pi_{\mathrm{nil},2}=\mathbb{B}\tilde\Pi_{\mathrm{id},1},
\qquad
S_\pm(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}(\vec u),
\qquad
\tilde\Pi_{\mathrm{id},\pm}(\vec u)=\tfrac12\bigl(e_t\pm i\vec u\bigr).
$$

**Completeness and the decomposition.**

$$
\tilde\Pi_{\mathrm{id},\pm}(\tilde{Ζ})=\tfrac12\bigl(e_t\pm\tilde{Ζ}\bigr),
\qquad
\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t,
\qquad
\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0 .
$$

**The split-complex pair, where the layer has no tilde.**

$$
\tilde Q=(q-q')\Pi_{\mathrm{id},+}+(q+q')\Pi_{\mathrm{id},-},
\qquad
\Pi_{\mathrm{id},\pm}=\frac{1\pm j}{2},
\qquad
\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0 .
$$

**The ladder.**

$$
\vec b=\alpha\vec\Pi_{\mathrm{nil},1}+\beta\vec\Pi_{\mathrm{nil},2},
\qquad
\vec\Pi_{\mathrm{nil},1}=\tfrac12(i\vec e_x-\vec e_y),
\qquad
\vec\Pi_{\mathrm{nil},2}=\tfrac12(i\vec e_x+\vec e_y).
$$

**The quaternion-layer nilpotent, now on the $\pi$ letter.**

$$
\tilde\pi_{\mathrm{nil}}=\pi_{\mathrm{nil},t}e_t+\pi_{\mathrm{nil},x}\vec e_x+\pi_{\mathrm{nil},y}\vec e_y+\pi_{\mathrm{nil},z}\vec e_z,
\qquad
\tilde\pi_{\mathrm{nil}}^2=0 .
$$

**The canonical momentum, untagged and therefore distinguishable.**

$$
\tilde\pi_\eta=(p_\eta-\varkappa A_\eta)e_t,
\qquad
[\tilde\pi_x,\tilde\pi_y]=i\hbar\varkappa B_z e_t,
\qquad
\tilde\pi\neq\tilde\pi_{\mathrm{id}} .
$$

## 13. Checks Before a Batch Is Closed

Run on the batch, not on the tree, so a stage can be closed before the next opens. Every command prints its offenders and the list must be empty.

**For the internal corpus, run the same block with `articles_internal/` in place of the two directories.** Three expectations change: check 1 must print nothing but the eight `\tilde\nu_m` of the wave-number article, which are not sites; check 2 prints nothing at all, because that tree has no canonical momentum in a `\tilde\pi` and its sixty `\vec\pi` are the Goldstone field, which check 2 does not look at; and check 4 does not apply. Check 9's expectation for that tree is four roots, and the balance check of check 8 must be extended to its two subdirectories.

```sh
# every check carries --include='*.md': articles_physics/ also holds one tracked
# file with no extension, and it is not part of the pass

# 1. the superseded nilpotent glyphs are gone, braced and spaced forms included
grep -rlP --include='*.md' '\\(tilde|vec)\s*[{]?\\(Upsilon|nu)[}]?' articles_physics/ articles_maths/

# 2. no untagged potent glyph survives: the test is what follows the glyph
grep -rlP --include='*.md' '\\tilde\\Pi(?!_[{]?\\mathrm[{])|\\tilde\\pi(?!_[{]?\\mathrm[{])' articles_physics/ articles_maths/
grep -rlP --include='*.md' '\\vec\s*[{]?\\Upsilon|\\vec\s*[{]?\\nu' articles_physics/ articles_maths/
```

The output of check 2 must be **exactly** the six files of §*The canonical momentum* that still carry a bare `$\tilde\pi$`: the five momentum articles and `physics-units-and-common-elements-conventions.md`, where the glyph is the momentum and the units file states the exception. Any other file is a missed site, and any name missing from the output means the momentum exception was destroyed. The draft of this check could not see the seven: it printed nothing and looked like a pass.

```sh
# 3. no double tag. The glyph before the subscript must be a potent letter,
#    because \mathrm{Sd}_{\mathrm{id},\mathrm{id},b,a} is a signed-operator slot
#    pair of the legacy corpus and not a tag
grep -rlP --include='*.md' '(\\(tilde|vec)\s*)?\\(Pi|pi|Upsilon)_[{]?\\mathrm[{(](id|nil)[}]?,?\\mathrm[{(](id|nil)' articles_physics/ articles_maths/

# 4. the momentum exception is intact and untagged (sites, not lines)
grep -o 'tilde\\pi' articles_physics/landau-levels-in-biquaternionic-form.md | wc -l              # 53
grep -o 'tilde\\pi_{\\mathrm{id' articles_physics/landau-levels-in-biquaternionic-form.md | wc -l   # 0

# 5. the arrow never falls on an idempotent, coordinates included
grep -rlP --include='*.md' '\\vec\\Pi_[{]?\\mathrm[{]id|\\vec\\pi_[{]?\\mathrm[{]id' articles_physics/ articles_maths/   # empty

# 6. no braced or spaced accented form survived the unbrace step
grep -rlP --include='*.md' '\\(tilde|vec)\s*[{]\\(Pi|pi|Upsilon|nu)[}]' articles_physics/ articles_maths/   # empty

# 7. the coordinate letters did not inherit the tag they came from
grep -rlP --include='*.md' '\\nu_[{]?\\mathrm[{(](id|nil),?[txyz]?|\\Upsilon_[{]?\\mathrm[{]nil,[txyz]' articles_physics/ articles_maths/   # empty
```

Checks 1, 2, 3, 5 and 6 are the ones the first draft got wrong, and they were wrong in the same way: the pattern was written against the site as the author had spelled it in a display, and not against the spellings the corpus uses. Check 2's draft, `grep -rl '\\tilde\\Pi[^_{]'`, misses every single-token subscript, so `$\tilde\Pi_\pm$` and `$\tilde\Pi_1$` pass untouched; the draft of check 1 misses `\vec{\nu}`; check 6's draft used `\s` inside a basic regular expression; checks 2, 5 and 7 need lookahead, which is `-P` and not `-E`; and PCRE rejects `\{` as an escape, so every brace must be written `[{]` or `[}]`. As first written, checks 2 and 5 matched nothing on any input and failed silently. **A check that cannot fail is not a check.** Run each one once on the pre-pass tree, where it must print every offender, before trusting it on the post-pass tree.

Two further checks are scripted, because they are the ones a diff hides.

```sh
# 8. braces balance, per file (one glob per directory: a string with a space expands nothing)
python3 - <<'PY'
import pathlib
for root in ('articles_physics', 'articles_maths'):
    for p in pathlib.Path(root).glob('*.md'):
        t = p.read_text().replace('\\{', '').replace('\\}', '')
        if t.count('{') != t.count('}'):
            print('unbalanced', p, t.count('{') - t.count('}'))
PY

# 9. the roots are untouched: the count must equal the count recorded at step 0
grep -o 'tilde{Ζ}\|tilde\\zeta' articles_physics/*.md articles_maths/*.md | wc -l

# 10. no untagged Upsilon survives: the meson, the census line and the subscript
#     catalogue are the only allowed survivors, and they are named
grep -rlP --include='*.md' '(?<!\\vec)(?<!\\tilde)\\Upsilon(?![A-Za-z_])' articles_physics/ articles_maths/
#     must print only: hadron-structure-from-qcd-the-bound-state-problem.md (the meson),
#     the-axf-matrices-axis-free-integer-entries.md (a census instruction),
#     index-and-notation-conventions.md (a subscript-glyph catalogue)

# 11. no \Upsilon in any subscript either: the letter is out of the roster, so
#     \Upsilon_{\mathrm{nil}} is a defect even though it is well formed
grep -rlP --include='*.md' '\\Upsilon' articles_physics/ articles_maths/
#     the same three files, and no other

# 12. the tilde-free nilpotent carries no tilde: a false tag, and well formed, so
#     no other check sees it. The three files are named because the corpus is not
#     greppable by layer.
grep -c 'tilde\\Pi_{\\mathrm{nil' articles_maths/the-classes-of-element-of-the-complex-algebra.md articles_maths/the-classes-of-element-of-the-split-complex-algebra.md articles_maths/square-roots-of-zero-and-the-nilpotents-of-the-split-complex-algebra.md
#     three zeros
```

Check 8's draft was `pathlib.Path('.').glob('articles_physics/*.md articles_maths/*.md')`, which matches nothing and prints nothing, so it passed on a tree that held five unbalanced files.

Six further checks are read, not scripted.

**Every $\Pi$ in a whitelisted file carries its tag.** A `\Pi` whose subscript does not begin with `\mathrm{id` is either a missed site or a new one, and both are findings.

**No plain $\Pi$ is a product sign.** `grep -rl '\Pi_{k=' articles_physics/ articles_maths/` stays empty.

**No file mixes the two letters for one kind.** A file that writes $\tilde\Pi_{\mathrm{id}}$ in one display and $\tilde\pi_{\mathrm{id}}$ in the next for the same layer is half-edited.

**The conventions agree with the articles.** The two special-element files are the definition. A discrepancy means the conventions were edited last and the articles are wrong.

**The prose is half the pass.** No sentence still says *the idempotent $\tilde\Pi$* where its display writes $\tilde\Pi_{\mathrm{id}}$, and no sentence still calls the capital an upsilon.

**No root was touched.** The count of check 9 is recorded before the pass and compared after it.

## 14. What the First Run Changed Here

Four corrections, each with its evidence, so that a second run does not rediscover them.

**Stage D must not be run by rule, and this file's own step 4 is what tempted the first run into it.** The rule as stated — *a projector, a vacuum, a state, or a coordinate of one of those is an idempotent* — reads as a license to tag every `\Pi` in a paragraph that mentions a projector. It is not. Of $6\,996$ plain tags written by rule, $3\,904$ sat in paragraphs that mention no idempotent at all: the representative propagator $\Pi\equiv-\sum p_\mu p_\mu$, the Pontryagin and Krein space $\Pi_1$, the polarisation operator, the transfer-operator density, the Hutchinson coding map, the Markov projection, and a symbol name in the operator-family conventions. In `time-reversal-and-the-transfer-operator.md` one side of $\Pi^{1/2}P\Pi^{-1/2}$ was tagged and the other was not, so one formula named two things. No check catches that, because every string is well formed. The whole stage was reverted and the tree rebuilt from `HEAD` with stage C only. **A plain capital is tagged when the sentence that contains it says it is an idempotent, citing $\Pi^2=\Pi$, an ideal, a Peirce family, or a sign pair — and not otherwise.**

**The arrow never falls on an idempotent, and that includes the coordinate vector.** This file's own units row, `$\tilde\pi_{\mathrm{id}}=\pi_{\mathrm{id},t}e_t+\vec\pi_{\mathrm{id}}$`, writes the forbidden form: `\vec\pi_{\mathrm{id}}` is the vector part of the coordinates and not an element. The maths special-element file already has it right, `its vector part $\vec\Pi = \vec\pi + i\vec\pi'$`, untagged. Follow the maths file, or write the coordinates out in full.

**The plan invented a third letter, and then a wrong tilde.** The layer table carried $\Upsilon_{\mathrm{nil}}$ for the complex, split-complex and dual layers — a glyph that is not in the roster and that the author had never asked for. The first repair replaced it with $\tilde\Pi_{\mathrm{nil}}$, which is the same mistake in a different glyph: **the tilde marks the quaternion and biquaternion layers only**, so a tilde on the capital of the complex layer is false by the case rule that this pass is supposed to enforce. The correct glyph is the plain capital, $\Pi_{\mathrm{nil}}$. Both errors were well formed and neither was caught by a pattern check; the second was caught by the author reading the convention. The rule is now §*The Two Principles*, the paragraphs **There is no third letter** and **The arrow is the third accent**, checks 11 and 12. **A glyph that exists only because the plan made it up is the one kind of error no pattern check finds.**

**A stale table outranks a migrated article, and the review found one.** The physics special-element file kept three rows in the pre-pass spelling — `| $\Pi$ | ... where no tilde is written |`, `| $\Pi_\pm | ... |`, `| $\Upsilon$ | A nilpotent of the complex, split-complex or dual layer, where no tilde is written |` — and its case-rule sentence and notation row with them, while the mathematics file of the same stage had already been migrated. $68$ article sites then wrote the retired glyph, which is what the review saw. The two files had each been checked against this plan and never against each other. Stage A is finished when the two files agree row for row, and rule 7 of §*General instructions* is the test.

**`\mathrm{Sd}_{\mathrm{id},\mathrm{id},b,a}` is not a double tag.** It is the signed-adjoint operator of the legacy corpus, with the automorphism $\alpha=\mathrm{id}$ in both slots; the subscript is a slot pair, not a kind. A double tag is a kind word repeated on a potent glyph, which is why check 3 names the glyph.

**The plan's counts are approximations and the report's are measurements.** The differences are not small: the momentum table listed a `special-element-conventions.md` row that never existed, and the direction-vector counts missed every `\vec{\nu}` because the pattern required a space. Correct the report, not this file, when they disagree — the numbers here are guides for ordering a batch and nothing else.

## 15. Rollback

The tree carries unrelated modifications, so a rollback is per file:

```sh
git checkout -- articles_physics/the-biquaternion-vacuum-as-a-minimal-idempotent.md
```

A batch is a list of files and its list is in §*The Pilot*, so a stage is undone by `git checkout` over its list and nothing else. The pass never creates or deletes an article, so no rollback loses content. The exclusion list, `_reserve/migration-potent-exclusions.md`, is a working note and is not rolled back.

## 16. What the Pass Frees

Two letters, and the reason is the wave number. $\nu_m=mc/h=4.121484\times10^{11}\ \mathrm{m^{-1}}$ and $\lambda_m=h/mc=2.426310\ \mathrm{pm}$ need a $\nu$ and a $\vec\nu$, and both are occupied by the nilpotent until the pass runs.

$$
\nu_t^2=\nu_\Phi^2+\nu_m^2,
\qquad
\tilde\Xi=\tilde Q\exp\!\left(2\pi i\,(\nu_t t-\vec\nu_\Phi\cdot\vec x)\right),
\qquad
y_i=\frac{\sqrt2\,\nu_{m_i}}{\nu_v},
\qquad
Q=0.666660511 .
$$

The displays above are the post-pass reading, and they are written here in the post-pass glyphs on purpose: $\nu_t$ and $\nu_\Phi$ are wave numbers only because step 2 has already moved the nilpotent's coordinates to $\pi_{\mathrm{nil},t}$ and its vector part to $\vec\pi_{\mathrm{nil}}$.

$\Upsilon$ is freed too, and so are the coordinate letters $\Upsilon_t,\Upsilon_\mu$ and $\nu_t,\nu_\mu$. The wave-number pass needs a free $\nu$ and a free $\vec\nu$; it does not need a free $\Upsilon$, and this file says so because a later reader will ask why both moved.

In one line: $\Pi$ takes the idempotent and the nilpotent of every capital layer, with the tilde in the biquaternion layers and the plain capital in the tilde-free ones, $\pi$ takes the quaternion idempotent and the quaternion nilpotent, $\Upsilon$ and $\nu$ are released, and no new letter is introduced.

## 17. The Report

The sub-agent writes `_reserve/migration-potent-report.md` and it is the deliverable, not a courtesy. It has six sections and it is short.

**1. What was done.** The stages closed, the number of files changed, and the commit range or the list of files when nothing is committed.

**2. The counts.** Before and after, for the nine families, by corpus. A table with the measured numbers, not the numbers of this file.

**3. The exclusions.** The content of `_reserve/migration-potent-exclusions.md`, with the form and the meaning of each excluded site. This is the section a later reader needs most, because a plain $\Pi$ that was left alone and a plain $\Pi$ that was missed look identical in a diff.

**4. The findings.** Every place where this file was wrong, incomplete or ambiguous, with the file and the line. The three found during the writing of this file are recorded as examples of what belongs here: the single-token subscript, the spaced macro `\tilde \Pi`, and the plain $\Pi$ of the physics corpus.

**5. Questions left open.** Nothing that this file answers, and nothing the sub-agent could decide by reading a convention. Only genuine gaps.

**6. What the next pass inherits.** The roots, the fourth tag for the vector part, the lengthening of the one-letter labels $\mathrm{id,i}$, $\mathrm{id,f}$, $\mathrm{id,x}$, $\mathrm{id,z}$, $\mathrm{id,s}$, $\mathrm{id,t}$, and the wave-number pass itself.

## 18. Open Items

**The roots.** $\tilde{Ζ}$, $\tilde\zeta$ and $Ζ$ are the third potent family and the tag would be $\mathrm{rt}$. They are out of the pass for a measured reason: $\tilde{Ζ}$ appears $1\,565$ times and does real work in short displays such as $\tilde\Pi_{\mathrm{id},\pm}(\tilde{Ζ})=\tfrac12(e_t\pm\tilde{Ζ})$, where a tag would lengthen the very line that shows the identity. The pass is reversible, so the roots follow once the other two tags are in place.

**The vector part of the nilpotent.** $\vec\Pi_{\mathrm{nil}}$ carries two meanings, as §*The Three Exceptions* records; a fourth tag is the fix and this pass does not take it.

**The word.** The tag is $\mathrm{id}$ and $\mathrm{nil}$ in upright roman. Whether the second should be spelled $\mathrm{nilp}$ is decided here and nowhere else, because $3\,621$ sites depend on it, and the answer of this file is $\mathrm{nil}$: three letters, the same length as $\mathrm{id}$, and the same number of keystrokes in every display.

**The one-letter labels.** $\tilde\Pi_{\mathrm{id,i}}$ is the initial projection and $\tilde\Pi_{\mathrm{id,f}}$ the final one, and `physics-units-and-common-elements-conventions.md` §*The Observables, the States and the Quantum Objects* says a one-letter label on a shared glyph is a number in disguise. The pass does not lengthen them, because lengthening a label is a change of word and this pass changes kinds. Those labels are named in the report for the next pass.

**The record.** This file is the record of the pass and it is not corpus. When the pass is complete the two special-element files state the rule, and this file is the account of how it was made, in the manner of *Migration: The Trace*.

## Summary

**One glyph family, two tags, two letters freed.** $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{nil}}$ replace a pair of unrelated glyphs, and $\Upsilon$ and $\nu$ leave the roster so that the wave-number pass can write $\nu_m=mc/h=4.121484\times10^{11}\ \mathrm{m^{-1}}$ and $\lambda_m=h/mc=2.426310\ \mathrm{pm}$.

- The scope is two directories, then three: physics and mathematics first, `articles_internal/` afterwards on the author's instruction, `articles_external/` never.
- The internal run is measured: $92$ `.md` files, $297$ sites of `\tilde\Pi`, $95$ of `\vec\Upsilon`, $20$ of `\tilde\nu`, and $60$ of `\vec\pi` that are not sites at all.
- Nine families are in the map and three sites are out: the canonical momentum, the direction vector and the vector part of the general nilpotent. Each is named with its reason, because a site left alone and a site missed look identical in a diff.
- The first run's failure is the lesson: $6\,996$ plain tags by rule, $3\,904$ of them in paragraphs with no idempotent, one formula naming two things, and no check able to see it because every string was well formed.
- Twelve checks close a batch, and two of them exist only because the plan invented a glyph: the tilde on the plain capital of the complex layer, and $\Upsilon$ in a subscript.
- Four items are open: the roots at $1\,565$ occurrences, a fourth tag for the vector part, the one-letter labels, and the word itself — $\mathrm{nil}$ against $\mathrm{nilp}$ on $3\,621$ sites.
