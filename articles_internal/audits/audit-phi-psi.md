# Audit: the sector glyphs $\Phi$ and $\Psi$

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*What this file is.* The reservation of the two sector letters, the sites that break it, the glyph each site takes, and the order in which the sites are repaired. It is a measurement and a plan, not a rule: where a count disagrees with the conventions articles, the count is evidence and the rule is a claim.

*How the counts are made.* One site is one occurrence inside a math span. Prose is not counted, and a token inside `\mathrm{…}`, `\text{…}` and their kin is not counted. Each occurrence is filed by position: **subscript**, where the letter labels a carrier read on that sector; **base**, where it stands on its own; **lowercase**, which is a site wherever it stands. The scanner is `_reserve/py/audit-phi-psi.py`; the repair tool is `_reserve/py/fix-phi-psi.py`.

## Status

**The repair closed at zero and regressed; phase 7 is open. Six of the seven phases below are closed, the encoding pass and the 2026-12 regression are not.**

| phase | scope | state |
|---|---|---|
| 0 | the conventions articles | **done**, 8 edits |
| 1 | the six primordial and standard-model files, 96 sites | **done**, zero |
| 2 | the rest of physics, 430 sites | **done**, zero outside the whitelist; **re-closed 2026-11-30** after the corpus grew |
| 3 | mathematics, 1 160 sites in 220 files | **done**, zero |
| 4 | the `\Xi` to `Ξ` encoding, 7 226 sites | **not started**, waits on nothing now |
| 5 | the internal articles, 290 sites in 51 files | **done**, zero |
| 6 | the two root digests, 234 sites in 2 files | **done 2026-11-30**, zero |
| 7 | the 2026-12 regression, 1 772 lower-case sites in 156 files | **open**, see §*Phase 7* |

**What a reader should conclude.** Every block reads zero. The scanner prints `base=0 lower=0 sub=45 975` for the whole corpus on 2026-11-30, against 3 338 base and 453 lowercase at the start: 3 338 base sites and 453 lowercase sites are gone, no article and no digest carries one, and the 105 base and 32 lowercase letters the scanner still finds are the whitelisted rule statements and sector nouns. The articles were reopened once by their own growth — §*The batch after the close* records the sixty articles written after this table and the 205 sites they carried — and the digests were reopened by the same growth, from 221 sites to 234. The blocks were closed in the order the plan fixed — physics, mathematics, internal, digests — and §*The digest batch* records the last one. What remains is the encoding pass of phase 4, which changes no letter but its encoding.

## The batch after the close: sixty new articles, 28 files, 205 sites

**The audit closed physics, and the corpus kept writing.** Sixty physics articles were added after the article pass, and twenty-eight of them were drafted in the received notation: 205 sites, 188 lowercase and 17 base, in files the scanner had never seen. The measurement that closed phase 2 was true of a corpus of 834 files and false of a corpus of 894. **A corpus that grows reopens a phase, and the only defence is to re-run the scanner before quoting the table.**

**The families, and what each became.** Every file was read before it was edited, and no two files took the same label without the same object behind it.

| object | sites | files | target |
|---|---:|---:|---|
| the real scalar φ of the thermal block | 56 | 4 | $\xi_{\mathrm{scl}}$ |
| the components φ of the condensate $\Xi$ | 53 | 6 | $\Xi_i$ |
| the off-block triplet φ of the $\mathrm{SU}(3)$ block | 24 | 1 | $\Xi_{\mathrm{ofb}}$, $J_{\mathrm{ofb}}$ for its source |
| the mode amplitude φ of the eikonal chart | 6 | 1 | $\Xi_{\mathrm{mdl}}$ |
| the Dirac and Pauli spinor ψ | 16 | 4 | $\tilde\Xi_{\mathrm{sp}}$ |
| the spin-one order parameter ψ | 20 | 2 | $\Xi_{\mathrm{wfn}}$ |
| the canonical real scalar φ of the tree-level block | 11 | 3 | $\xi$ |
| the Rayleigh dissipation function $\Phi_{\mathrm{dis}}$ | 12 | 1 | $\digamma_{\mathrm{dis}}$ |
| the classical flow $\Phi_t$ | 2 | 1 | $\digamma_{\mathrm{evl},t}$ |
| the off-block source $J_{\varphi}$ | 1 | 1 | $J_{\mathrm{ofb}}$ |
| the electric scalar potential $q\varphi$ | 1 | 1 | $q\,\omicron_{\mathrm{pot}}$ |
| the sector noun in prose, three sentences | 3 | 3 | whitelisted by line, as a rule mention |

**Three labels were added, and each was checked free first.** $\mathrm{ofb}$ the off-block block of a condensate, $\mathrm{dis}$ a Rayleigh dissipation function, $\mathrm{mdl}$ the complex bookkeeping form of one real mode. $\mathrm{evl}$ already carried the evolution family, $\mathrm{wfn}$ the wave function, $\mathrm{scl}$ the central scalar and $\mathrm{sp}$ the Dirac field, and the batch repaired into them rather than beside them.

**Two of the repairs were not substitutions.** The $\mathrm{SU}(3)$ block's $\varphi$ is an off-block triplet and its $J_{\varphi}$ an off-block source, so the two take one label and two glyphs; the electroweak article's $\varphi$ is the doublet's modulus and became the same $\xi_{\mathrm{scl}}$ the scalar block already writes. The Pauli Hamiltonian's $q\varphi$ is the vector potential's partner, not a field, and took $\omicron_{\mathrm{pot}}$. **Each file carries one translation note in prose, naming the received letter where it is first used**, as phase 1 fixed.

**The batch closed on the audit's own acceptance test.** The scanner prints `base=0 lower=0` for `articles_physics`, the 28 files render 1 724 math spans through KaTeX with no failure, and the double-subscript scan finds none — one `\tilde\Xi_{\mathrm{sp}}_{\uparrow}` was produced by the merge and repaired to `\tilde\Xi_{\mathrm{sp},\uparrow}` before the file was closed, which is the defect the acceptance list predicts and the glyph count cannot see.

**What remains is what the audit already owed.** The digests read 234 sites, not 221, because eleven comment lines came in with the new articles; that growth is what the phase-6 batch closed, and phase 4 stays pending behind it. The `\Xi` count of phase 4 has grown with the new articles, from 5 817 to 7 226, and none of them is repaired here.

## The rule

**The two uppercase letters are the two sectors and nothing else.** The material sector is $\Phi$, the informational one $\Psi$, and the pair is the whole of the sector vocabulary.

**They occur in two positions and no others.** As a subscript on a carrier read on that sector — $\mathbb{B}_{\Phi}$, $\tilde Q_{\Psi}$, $\tilde\nabla_{\Phi}$, $\lambda_{\Phi}$ — and as a bare noun naming the sector in a sentence. A base $\Phi$ or $\Psi$ that names an object is a defect, whatever the object is called in the received literature.

**Lowercase $\phi$, $\varphi$ and $\psi$ is a violation in every role**, including the role of a sector token and the role of a sector subscript. The case is the whole signal, and only the uppercase is a sector.

**The case rule is stated in three forms and all three bind.** The LaTeX token is `\Phi` and `\Psi`, always capitalised, never `\phi`, `\varphi` or `\psi`. The Unicode character is U+03A6 and U+03A8, never U+03C6, U+03D5 or U+03C8. A subscript that names a sector is the same two capital letters, $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$, never their lowercase. There is no context — a heading, a table cell, a figure label, a translation note — in which the lowercase designates a sector, and no context in which a capital designates anything else.

**A field is never written with either letter.** The field family is $\xi$ real, $\Xi$ complex, $\tilde\xi$ quaternion-valued and $\tilde\Xi$ algebra-valued, with the case carrying the coefficient and the tilde the vector part; a field that stays in the centre takes the case alone, $\Xi=\xi_{\mathrm{scl}}e_t$. A subscript may be added to any member of the family to name the particular field. An object that is not a field and not a sector takes the fallback $\digamma$ with a sense label, or a named glyph fixed where it is introduced.

**The standard notation is not an exception.** Where the received symbol was $\Phi$ or $\Psi$ — the Higgs doublet, the Newtonian potential, the Dirac spinor, the cyclotomic polynomial, a root system, a Schwartz function — the corpus glyph is written and the received symbol is recorded once as a translation note at the point of first use.

## The measurement

Measured on 2026-11-29, at the close of this batch:

| | start of the audit | close of the article pass | now (2026-11-30) |
|---|---:|---:|---:|
| occurrences inside math spans | 46 836 | 47 946 | 46 112 |
| sector subscripts, legal | 43 045 | 46 241 | 45 975 |
| base, a site | 3 338 | 1 349 | 0 |
| lowercase, a site | 453 | 356 | 0 |
| **patch sites, whitelist removed** | **3 658** | **1 705** | **0** |

**Three columns, and the third is the only one that is a verdict.** The first two are a census of a corpus at two moments; the third is the corpus read again after the reports of every phase were written, and it is the state the article now describes. The subscript row falls from the middle column because two digest lines gave up their $\Phi$ for the plain letter of a root system, which is the only place in the corpus where a repair has ever *reduced* the legal count.

**The last row of the middle column was 1 450 until the root digests were measured, and that is the second time this audit has found its own scope too narrow.** `physics.md` and `maths.md` sit at the repository root and are neither physics nor mathematics as the collections are enumerated: they are the two master digests, an annotated index of every article with a long comment on each, and the comments carry the received letters 255 times. A scan that walks `articles_*` and stops has missed them.

**The first two columns do not cover the same set of files, and that is the finding of the article pass.** The start column measured the two public collections, physics and mathematics, enumerated with `listdir`. The middle column measured five blocks, because the internal articles were added in phase 5 and the two root digests in phase 6: 2 620 subscripts, 102 base and 188 lowercase sites in the internal block, and 419 subscripts, 87 base and 168 lowercase in the digests, none of which any earlier count had seen. Both of those blocks are closed in the third column, which is why it prints zero for them and zero for the digests. Read down the base and lowercase rows for the repair, and read the subscript row as a census, not as progress.

**This file is excluded from the site rows of every column.** It states the rule, so it writes the letters the rule is about, and counting them would make the table move every time a sentence was added to it. It is whitelisted whole for that reason, and the whitelist census below is stated without it — forty entries, thirty-nine of them counted. Its legal sector subscripts stay in the census row, like every other article's.

**The whitelist is 137 sites outside this file, and it is closed.** It is a file, `_reserve/phi-psi-whitelist.txt`, with forty entries: twenty-two conventions articles and audits named whole and eighteen single lines elsewhere. A whole-file entry suppresses only the base and the lowercase sites of that file; the legal sector subscripts of a conventions article are still counted, because a rule article writes $\mathbb{B}_{\Phi}$ as often as any other. The same is true of a line entry: it drops the base and the lowercase of that line and keeps its subscripts. 105 base letters that name the sector as a noun, and 32 lowercase letters that a rule statement must print in order to forbid them: seventy-six sites in physics, fifty-one in mathematics, five in the internal block, five in the two digests — the two heads that restate the convention, the restated convention at `physics.md:104`, and the sector noun at `physics.md:1934`. Every one was read before it was whitelisted: a rule statement that names the sector, or prints the forbidding letter, is legal; anything else is a site.

| file | base | lowercase |
|---|---:|---:|
| *Reserved Letters Conventions* (physics) | 18 | 13 |
| *Operator and Calculus Conventions* (physics) | 16 | 0 |
| *Algebra and Element Conventions* (physics) | 8 | 0 |
| *Physics Units and Common Elements Conventions* | 4 | 0 |
| *Index and Notation Conventions* (physics) | 2 | 2 |
| *The Three Wave Numbers of a Particle* | 2 | 0 |
| *The Thermal Circle* | 2 | 0 |
| *The Derivative, the Field and the Transform* | 2 | 0 |
| *The Spin-One Fluid* | 1 | 0 |
| *The Quantum Stress Tensor of the Biquaternion Scalar Field* | 1 | 0 |
| *The Carrier Roster* | 1 | 0 |
| *Criterion for a Fluid Equation* | 1 | 0 |
| *Reserved Letters Conventions* (maths) | 18 | 10 |
| *Operator and Calculus Conventions* (maths) | 10 | 0 |
| *Algebra and Element Conventions* (maths) | 6 | 0 |
| *Index and Notation Conventions* (maths) | 0 | 7 |
| *The Eikonal Limit* (internal) | 3 | 0 |
| *Audit: Nu*, line 57 (internal) | 2 | 0 |
| `maths.md`, line 43 | 2 | 0 |
| `physics.md`, line 101 | 2 | 0 |
| **total** | **101** | **32** |

**By block**, as measured today:

| block | files with sites | base | lowercase | sites |
|---|---:|---:|---:|---:|
| the six primordial and standard-model files | 0 | 0 | 0 | **0** |
| the rest of physics | 0 | 0 | 0 | **0** |
| mathematics | 0 | 0 | 0 | **0** |
| the internal articles | 0 | 0 | 0 | **0** |
| the two root digests | 0 | 0 | 0 | **0** |

**The shape of the residue, and that it is empty.** Every block is closed and its remaining letters are rule mentions, whitelisted by file and by line. Mathematics was a pure base problem: every base letter there named an object, and no lowercase survived outside the whitelist. The internal block was the opposite — 188 of its 290 sites were lowercase, because its articles were written in the received notation and carried the scalar $\phi$, the spinor $\psi$ and the angles $\varphi$ straight through. The digests went last and went the same way: they copy the articles, so every letter the articles carried was carried twice, and the copy was repaired only after the article it copied.

## What the conventions say now

Twelve articles carry the rule, and they agree.

| article | states |
|---|---|
| *Reserved Letters Conventions* (physics) | the two sectors, uppercase only, the two positions, no lowercase, the field family $\xi$/$\Xi$ |
| *Reserved Letters Conventions* (maths) | the same eight glyphs, the same two positions |
| *Index and Notation Conventions* (physics) | the lowercase is not available for anything; a sector is a subscript |
| *Index and Notation Conventions* (maths) | the Dirac field is $\tilde\Xi_{\mathrm{sp}}$ everywhere |
| *Operator and Calculus Conventions* (physics) | $\tilde\nabla_{\Phi}$ and $\Box_{\Phi}$ are sector subscripts; a field is $\tilde\Xi_{\Psi}$ |
| *Operator and Calculus Conventions* (maths) | a field is $\tilde\Xi$; $\Phi$ and $\Psi$ are sectors |
| *Algebra and Element Conventions* (physics and maths) | the two sector tokens are $\Psi$ and $\Phi$, informational and material |
| *Special Element and Peirce Conventions* (maths) | the Dirac spinor is $\tilde\Xi_{\mathrm{sp}}$; a spinor tuple is its Peirce coordinates |
| *Product and Form Conventions* (maths) | a scalar field is $\tilde\Xi$ |
| *Physics Units and Common Elements Conventions* | the sector subscripts |
| the two *Summary of Notation* tables | the sectors, with the no-object-use clause |

**Two of them state the encoding of the field glyph, and they differ by corpus.** The physics convention writes the complex field as the Unicode `Ξ`, U+039E, and never as `\Xi`; the mathematics convention writes `\Xi`. The two render identically. A physics article that writes `\Xi` for the field has written the wrong source glyph and is a separate repair: **5 817 `\Xi` in the physics corpus**, against 10 130 Unicode `Ξ`.

## Where the corpus stands, and the strategy to clean it

**One table, three blocks, one rule.** The corpus is 3 652 articles in three collections; the two letters appear 47 946 times inside math spans at the close of the article pass, and 46 241 of those were legal sector subscripts that must not be touched. The repair is therefore not a text substitution at scale: it is one judgement per site — 3 658 at the start, none today — each about what one letter in one article means.

| block | files | sites left | shape of the residue |
|---|---:|---:|---|
| physics, the six primordial and standard-model files | 6 | **0** | closed |
| physics, the rest | 828 | **0** | closed; 73 rule mentions whitelisted |
| mathematics | 2 639 | **0** | closed; one label chosen per file |
| the internal articles | 179 | **0** | closed; 51 files repaired, no new glyph invented |
| the two root digests | 2 | **0** | closed; 232 copies of article prose repaired line by line |
| **total** | **3 652** | **0** | |

**One block is out of scope, and the boundary is stated here so that no later batch mistakes it for a residue.** `articles_external` holds 1 610 files — the received papers, transcribed — and 1 144 sites inside them. They are not the corpus's prose: they are the sources the corpus reads, and their letters are the authors'. A quotation keeps its source's notation, and a corpus article that quotes one writes the translation in its own sentence beside the quotation block. The audit measures them, records the number, and does not repair them. **If that decision is ever reversed, it is a separate audit with its own convention, not a phase of this one.**

**The strategy has five rules, and they have not changed since the first file.**

1. **Walk every directory.** `os.walk`, not `listdir`. The internal block was invisible for three phases because the scanner enumerated two collections by name, and 933 sites sat outside every count. The count is only as good as the walk that produced it.
2. **Read the file before the edit.** The letter is not a symbol with a fixed meaning; it is whatever the file says it is. A batch replace across files merges objects that the corpus needs kept apart, and it does so silently, because the file still renders and still scans clean.
3. **Choose the smallest glyph that is already true.** A sector stays a sector; a field takes the field family; an angle takes $\theta$ and an existing angle label; anything else takes $\digamma$ and a new label. The internal block needed no new glyph at all for its angles — only the labels that already existed.
4. **Verify the label is free, in the whole corpus, before writing it.** `grep -rho '{\\mathrm{LABEL}[,}]' articles_*`. Seven labels were refused this way after being drafted, and every refusal saved a collision.
5. **Close the file, and only then the batch.** A file is closed when `sites_in` prints zero for it, the dollar parity is even, no math span has an unbalanced brace, and no label slot is followed by a second underscore. The batch is closed when every file in it is closed; the count is re-measured from scratch, not incremented.

**The order that remains is two steps, and both are short.** The root digests first, because they copy the articles and a digest repaired before its article is repaired twice — the article pass is the reason the digest can now be finished by copying instead of by guessing. Phase 4, the `\Xi` encoding, last, because it touches the same lines as the glyph repairs and would have to be redone if it ran first. The order was fixed at the start of the audit and has not been revised: physics, mathematics, internal, digests, encoding. Three of the five are closed, and the fourth is 41 lines into its 121.

**What would go wrong if the order were reversed.** The `\Xi` sweep rewrites every field occurrence in physics; running it before the mathematics and internal repairs would move every line those repairs then edit, and the whitelist line numbers would all be stale. The whitelist is keyed by line, and any sweep that changes line counts invalidates it. **Re-measure the whitelist after any global rewrite.**

## Phase 2, closed: physics, 430 sites

**The nine objects, and what each became.** Every file now scans zero except the whitelist files.

| object | files | target |
|---|---:|---|
| the Newtonian potential, $\Phi=-GM/r$ | 4 | $\xi_{\mathrm{grv}}$ |
| the path-integral integration field, $\int\mathcal D\Phi$ | 8 | $\Xi$ |
| the Dirac spinor column, $\Psi=(\xi,\upsilon_{\mathrm{spr}})$ | 12 | $\tilde\Xi_{\mathrm{sp}}$, $\Xi_{\mathrm{sp}}$ where the article counts components |
| the Newman–Penrose scalars, $\Phi_{00}$ and its kin | 1 | $\digamma_{\mathrm{npo},00}$ |
| the real scalar of the broken phase, $\phi$ | 22 | $\xi_{\mathrm{scl}}$, $\Xi$ where the field is complex |
| the fermion field, $\psi_f$ | 30 | $\tilde\Xi_f$ |
| the constraint functions of the Dirac–Bergmann algorithm | 1 | $\digamma_{\mathrm{cns},a}$ |
| the representation map $\Psi:G\to V$ | 1 | $\digamma_{\mathrm{rep}}$ |
| the azimuthal coordinate, $\vec e_\phi$ and $\partial_\phi$ | 3 | $\theta_{\mathrm{azm}}$ |

**Two repairs inside Phase 2 were not glyph repairs.** A stray sector token in *Physics Units* was a mis-placed subscript and became $\vec s_{\Psi,\Phi}$, which is legal. A $\Phi$ in *Power Counting on a Frame* was the azimuthal coordinate of the Schwarzschild line element, not the Higgs doublet: the display carried both objects under one letter, and the coordinate was renamed first.

## Phase 3, done: mathematics, 1 160 sites in 220 files

**One letter, many objects, and no batch replace.** The same $\Phi$ is the evolution family, the adjugate involution, the sesquilinear form, the Gram matrix, the cyclotomic polynomial, a root system, a Schwartz function and a calibration form, often in neighbouring articles. Every file is read first; the label is chosen from what the file says the letter is, never from the letter.

**The first tranche: forty-four articles and one conventions article, 1 916 sites.** Three heaviest forms, then three batches of twelve, then the four stragglers. The last batch is below the second; the first two are the record.

| file | sites | target |
|---|---:|---|
| *Hermitian Forms on a Sesqualgebra* | 162 | $\digamma_{\mathrm{sesq,l}}$, $\digamma_{\mathrm{sesq,r}}$ |
| *The Transposition of the Two Sides in $M_2(\mathbb{C})$* | 127 | $\digamma_{\mathrm{trs}}$ |
| *The Evolution Operator* | 106 | $\digamma_{\mathrm{evl}}(t,s)$ |
| *Cyclotomic Fields* | 75 | $\digamma_{\mathrm{cpt},n}$ |
| *The Koopman Operator* | 73 | $\digamma_{\mathrm{koop}}$ |
| *Matrix Rings and the Adjoint* | 73 | $\digamma_{\mathrm{hrm}}$ |
| *Mixed Inner Conjugation and Hermitian Adjoint* | 72 | $\digamma_{\mathrm{cnj}}$ |
| *Involutions of the Bounded Operators* | 72 | $\digamma_{\mathrm{met}}$ |
| *The Involution on the Flow Operator* | 70 | $\digamma_{\mathrm{koop}}$ |
| *The Fourier Transform on a Gelfand Triple* | 55 | $\digamma_{\mathrm{tsp}}$, $\digamma_{\mathrm{tsp}}'$ for the dual |
| *Adelic Analysis* | 55 | $\digamma_{\mathrm{sch}}$ |
| *The Clifford Algebra as a Lie Algebra* | 54 | $\digamma_{\mathrm{clf}}$ |
| *The Sesquilinear Structure of the Endomorphism Algebra* | 52 | $\digamma_{\mathrm{sesq}}$ |
| *Derivations of a Sesqualgebra* | 48 | $\digamma_{\mathrm{drv}}$ |
| *Root Systems and Classification* | 46 | $\digamma_{\mathrm{rtsys}}$ |
| *The Signed Two-Sided Operator on a Topological Vector Space* | 45 | $\digamma_{\mathrm{tsd},a,b}$ |
| *Ordinary Differential Equations* | 45 | $\digamma_{\mathrm{fnd}}(t)$, $\digamma_{\mathrm{ifn}}(t)$ |
| *The Flow Operator* | 43 | $\digamma_{\mathrm{koop}}$ |
| *The Dimension of the Quaternion Julia Sets* | 41 | $\digamma_{\mathrm{prj}}$ |
| *The Signed Two-Sided Operator on a Linear Space* | 38 | $\digamma_{\mathrm{tsd},a,b}$ |
| *Riemann Boundary-Value Problems* | 36 | $\digamma_{\mathrm{slv}}$, the sectionally regular solution |
| *Quaternion Harmonic Analysis* | 36 | $\digamma_{\mathrm{qtr},k}$, the four terms of the transform |
| *$G_2$ and $\mathrm{Spin}(7)$ Manifolds* | 36 | $\digamma_{\mathrm{cal}}$, $\digamma_{\mathrm{dlu}}$ its dual |
| *Linear Algebraic Groups* | 34 | $\digamma_{\mathrm{rtsys}}$, $\digamma_{\mathrm{rtsys}}^\vee$ the coroots |
| *Matrix Representation of Operators on the Biquaternion Algebra* | 33 | $\digamma_{\mathrm{ope}}$, $\digamma_{\mathrm{ope}}'$ the second operand |
| *Operators on a Symmetry Group* | 32 | $\digamma_{\mathrm{bmp},a,b}$, the two-sided group action |
| *Stochastic Partial Differential Equations* | 29 | $\digamma_{\mathrm{igr}}$, the Hilbert–Schmidt integrand |
| *The Dirac–Kähler Equation* | 27 | $\tilde\Xi_{\mathrm{dkl}}$ with $\Xi_{\mathrm{dkl},H}$ its components |
| *The Family of Two-Sided Operators on a Clifford Algebra* | 25 | $\digamma_{\mathrm{tsd},x}$ |
| *Matrix Equations over the Reduced Biquaternions* | 24 | $\digamma_{\mathrm{mtx}}$, $\digamma_{\mathrm{row},M}$ the row form |
| *Involutions of the Endomorphism Algebra* | 24 | $\digamma_{\mathrm{hrm}}$ |
| *The Signed Two-Sided Operator on a Complex Vector Space* | 23 | $\digamma_{\mathrm{tsd},a,b}$, the third of the family |
| *Semiclassical Analysis* | 22 | $\digamma_{\mathrm{smc},t}$, the Hamiltonian flow it carries |
| *Profinite Groups and the Krull Topology* | 21 | $\digamma_{\mathrm{frtn}}(G)$, the Frattini subgroup |
| *Hermitian Modules and the Hyperbolic Witt Group* | 20 | $\digamma_{\mathrm{hrm},\pm}$ |
| *JB\*-Algebras and the Gelfand–Naimark Theorem* | 20 | $\digamma_{\mathrm{jbi}}$, the isometric isomorphism |
| *The Gradient as the Riesz Representative* | 18 | $\digamma_{\mathrm{rzz}}$, the Riesz map |
| *The Geodesic Flow Operator* | 18 | $\digamma_{\mathrm{koop}}$ |
| *Four-Dimensional Rotations* | 18 | $\digamma_{\mathrm{rotn},(\tilde q,\tilde p)}$ |
| *The Symmetric and Antisymmetric Parts at $n=4$* | 17 | $\digamma_{\mathrm{symm},A,B}$ |
| *Tensor Products of Sesqualgebras* | 17 | $\digamma_{\mathrm{tsq}}$ |
| *Hermitian Solutions of the Pair Matrix Equation* | 17 | $\digamma_{\mathrm{mtx}}$ |
| *Fredholm Theory* | 17 | $\digamma_{\mathrm{frd}}(X,Y)$, the Fredholm operators |
| *Operator and Calculus Conventions* (maths) | 18 | $\tilde\Xi_{\mathrm{sp},L}$, $\tilde\Xi_{\mathrm{sp},R}$ |

**Four decisions, and they are the precedent for the rest.**

*A mathematics article may need a field glyph.* The Dirac–Kähler equation is an equation for a field, so its letter is not a $\digamma$ at all: the multivector field is $\tilde\Xi_{\mathrm{dkl}}$ and its sixteen components are $\Xi_{\mathrm{dkl},H}$. The rule that mathematics takes $\digamma$ holds for objects, not for fields.

*A field-family glyph in mathematics is not a sector mark.* $\tilde\Xi_{\mathrm{dkl}}$ carries the material-sector subscript nowhere; the subscript it carries is $\mathrm{dkl}$, a label. A reader who sees $\Xi_{\mathrm{dkl}}$ must not read the second subscript as a sector.

*Two operands of one sense take a prime, not a second label.* In $\langle\digamma_{\mathrm{ope}},\digamma_{\mathrm{ope}}'\rangle_{\mathcal{A}}=\operatorname{tr}(\digamma_{\mathrm{ope}}^{*}\digamma_{\mathrm{ope}}')$ the two entries are the same kind of thing, so they share a label and differ by the prime. A second label such as $\mathrm{ope,b}$ would say the pair is a labelled family, which it is not. The same choice is made for the coroots $\digamma_{\mathrm{rtsys}}^\vee$ and the dual $\digamma_{\mathrm{tsp}}'$.

*A label that is taken cannot be stretched.* $\mathrm{cmp}$ was written first for the four terms of the quaternionic transform, then found to mean a component in two physics articles; the terms became $\mathrm{qtr}$. $\mathrm{clb}$ was refused for the $G_2$ form because it is the Clebsch potential in physics, and $\mathrm{iso}$ was refused for the JB\* isomorphism because it is the maximal isotropic plane. **Grep the label before the edit, not after.** Six labels were refused on this ground in this batch: $\mathrm{cmp}$, $\mathrm{clb}$, $\mathrm{iso}$, $\mathrm{frt}$ (front velocity), $\mathrm{flw}$ (the flow field) and $\mathrm{rot}$.

**The second tranche, the twelve heaviest files that remained at that count, 178 sites — all closed in the batch that followed.**

| file | sites | first reading |
|---|---:|---|
| *The Signed Adjoint Two-Sided Operator on a Topological Vector Space* | 16 | $\digamma_{\mathrm{tsd},a,b}$, the fourth of the family |
| *The Involution and the Dual Pairing* | 16 | an involution, likely $\digamma_{\mathrm{met}}$ or $\mathrm{cnj}$ |
| *Introduction to the Operators of the Biquaternion Algebra in $M_2(\mathbb{C})$* | 16 | an operator, to be read |
| *The Rotor as a Square Root of a Rotation* | 15 | $\digamma_{\mathrm{rotn}}$ or a new label |
| *The Carriers, the Representation, the Spin and the Closure* | 15 | a representation, to be read |
| *The Adjoint of the Left Multiplication on a Complex Vector Space* | 15 | an adjoint, likely $\digamma_{\mathrm{met}}$ |
| *Operator Chirality on the Biquaternion Algebra in $M_2(\mathbb{C})$* | 15 | a chirality operator, to be read |
| *The Signed Adjoint Two-Sided Operator on a Linear Space* | 14 | $\digamma_{\mathrm{tsd},a,b}$ |
| *The Involution on the Endomorphism Ring of a Module* | 14 | an involution, to be read |
| *The Functional Calculus of a Self-Adjoint Element* | 14 | a functional calculus, to be read |
| *Split-Complex Elementary Functions* | 14 | a function, to be read |
| *Partial Differential Equations* | 14 | an operator or a solution, to be read |

**The tail was 208 files and 982 sites, one to thirteen each**, and it was worked in fifteen batches of fourteen and fifteen, heaviest first, a scan after every batch and a re-read of any file the scanner refused. It was not the twelve objects this section once expected. It was sixty-three, and the ones that had to be read with the file open were the ones whose letter the received literature also uses: the cyclotomic $\Phi_n$, whose $n$ is a subscript the label must not swallow; the Coxeter matrix and the Cartan matrix, both $\Phi$ in different files; the conditional distribution $\Phi$ of the central limit theorem, which is not a map at all; the row $\psi$ of the spinor coordinates, whose index is the frame; and the Cayley map, the Fierz aggregate and the adjugate involution, each of which already had a neighbour in the same file carrying the same letter.

## Phase 5, done: the internal articles, 290 sites in 51 files

**The internal block was never measured until now.** It is 179 files in five directories — the root, `structures`, `audits`, `archives`, `internal-summaries-physics` — and the first scan returned 933 sites in 70 files: 181 base, 752 lowercase. The lowercase share is the mark of a different history: these articles were drafted in the received notation of the papers they audit, and the received $\phi$, $\varphi$, $\psi$ were never translated. Physics prose, mathematics prose and the internal note sit in the same corpus and obey the same rule.

**The first tranche: eighteen files; the block fell from 933 sites to 290.** The heaviest first; every one re-scanned to zero, dollar parity even, no unbalanced brace.

| file | sites | target |
|---|---:|---|
| *Structure SU(2), Worked Cases* | 79 | $\theta_{\mathrm{axr}}$ the rotation angle, $\theta_{\mathrm{rpd}}$ the rapidity |
| *Flavour Research* | 66 | $\theta_{\mathrm{flv}}$ the alignment angle, $\theta_{\mathrm{phs},r}$ the Fourier phases |
| *Audit: Lagrangian Existence* | 53 | $\digamma_{\mathrm{scf}}$ the scalar, $\digamma_{\mathrm{fer}}$ the Dirac field, $\digamma_{\mathrm{hgg}}$ the sQED doublet, $\digamma_{\mathrm{stt}}$ the state |
| *Structure $\mathcal N=2$* | 51 | $\Xi_{\mathrm{chf}}$ the chiral superfield, $\digamma_{\mathrm{scf}}$ and $\digamma_{\mathrm{fer}}$ its components |
| *Structure SU(3), Worked Cases* | 49 | $\theta_{\mathrm{rpd}}$ the boost, $\theta_{\mathrm{axr},ab}$ the plane angles, $\theta_{\mathrm{phs}}$ the Cartan phases |
| *How Takabayasi Built the Dirac Fluid* | 39 | $\digamma_{\mathrm{fer}}$, the Dirac field |
| *Structure $U(2)$, Worked Cases* | 36 | $\theta_{\mathrm{axr}}$ |
| *Flavour: Two Coordinates of One Vector* | 36 | $\theta_{\mathrm{flv}}$, $\theta_{\mathrm{phs},r}$; the flavon $\Xi_{\mathrm{flv}}$ and its parts $\Xi_{\mathrm{flv},(0)}$, $\Xi_{\mathrm{flv},(8)}$ |
| *The Eikonal Limit* | 35 | $\digamma_{\mathrm{pot}}$, the scalar potential |
| *Structure $\mathcal N=1$* | 29 | $\Xi_{\mathrm{chf},i}$, $\digamma_{\mathrm{scf},i}$, $\digamma_{\mathrm{fer},i}$ |
| *Structure $\mathrm{SO}(4)$, Two Jacobi Functions* | 25 | the Euler angles, to be read |
| *Structure $\mathrm{SO}(n)$ over the Reals* | 22 | $\theta_{\mathrm{axr}}$ and its primes; the $G_2$ form is $\digamma_{\mathrm{g2f}}$ |
| *Structure SU(2), Meaning* | 22 | $\theta_{\mathrm{axr}}$ |
| *Structure SU(4), Worked Cases* | 21 | $\theta_{\mathrm{axr},ab}$, $\theta_{\mathrm{phs}}$ |
| *Audit: Contravariant* | 18 | to be read |
| *Structure $U(2)$, Meaning* | 17 | $\theta_{\mathrm{axr}}$ |
| *Structure of the Lie Correspondence, $\mathfrak{so}(n)$* | 15 | $\digamma_{\mathrm{dyn}}$ the Dynkin series, $\theta_{\mathrm{axr}}$ on the plane |
| *The Alternating Form $\omega$* | 15 | $\vartheta_{\mathrm{stt}}$, the state |
| *Structure $\mathcal N=3$* / *$\mathcal N=4$* | 12 / 7 | the same three targets as $\mathcal N=1$ |

**Three decisions specific to this block.**

*The angle labels already exist, and the internal block must use them.* The corpus writes an angle as $\theta$ with a label, and the labels are already fixed: $\theta_{\mathrm{axr}}$ for a rotation angle about an axis (1 338 uses), $\theta_{\mathrm{rpd}}$ for a rapidity (3 494), $\theta_{\mathrm{pha}}$ and $\theta_{\mathrm{phs}}$ for a phase. An internal article that writes $\varphi$ for a rotation angle is not inventing a notation, it is failing to adopt one. **The internal block is therefore the one block where the repair is a substitution into an existing convention rather than a new label.**

*A state is $\vartheta_{\mathrm{stt}}$, not a $\Psi$.* The ket of the multi-qubit article, the spinor of the alternating-form article and the ket of the Lagrangian audit are the same object and take the same glyph, already used 76 times in physics.

*A field is the field family, in internal prose too.* The chiral superfield is $\Xi_{\mathrm{chf}}$, its scalar component is $\digamma_{\mathrm{scf}}$, its fermion component is $\digamma_{\mathrm{fer}}$ — the same two labels the physics block uses for the scalar and the Dirac field, so a reader who learns them in physics reads the internal block without a table.

**The second tranche, the twelve heaviest that remained at that count, 152 sites.**

| file | sites | first reading |
|---|---:|---|
| *Structure $\mathrm{SO}(4)$, Two Jacobi Functions* | 25 | the three Euler angles, $\theta_{\mathrm{axr}}$ and two primes |
| *The Multi-Qubit Extension* | 24 | $\vartheta_{\mathrm{stt}}$, the state |
| *Audit: Contravariant* | 18 | to be read |
| *The Eight Families* | 14 | to be read |
| *Structure $\mathrm{SO}(4)$, Biquaternion Letters* | 12 | to be read |
| *The Rotation Factor in the Complexified Defining Representation* | 10 | to be read |
| *Expressing Lie Algebras via Biquaternions* | 10 | to be read |
| *Structure of the Lie Correspondence, $\mathfrak{su}(n)$* | 9 | to be read |
| *The Polar Word and the General Solution* | 9 | to be read |
| *Internal Summary: Physics of the Electroweak Interaction* | 9 | to be read |
| *Structure of the Lie Correspondence, $\mathfrak{so}(n)$ over $\mathbb{C}$* | 5 | to be read |
| *Structure $\mathrm{SO}(n)$ over the Complexes, in Physics* | 7 | to be read |

**The last 39 files carried 138 sites**, one to four each, and the block read zero when the fortieth was closed. The block closed with no glyph invented: every angle it carried became $\theta$ with an existing label, every state $\vartheta_{\mathrm{stt}}$, every field the family — the point of the block was that a translation exists, not that a notation had to be grown for it.

## The tool

```
python3 _reserve/py/audit-phi-psi.py                      totals and budget
python3 _reserve/py/audit-phi-psi.py FILE                 every site of one file
python3 _reserve/py/fix-phi-psi.py FILE --phi LABEL [--psi LABEL] [--dry-run]
python3 _reserve/py/fix-phi-psi.py FILE --lower-phi S --lower-varphi S --lower-psi S
```

**The scanner reads the whitelist, and only the scanner does.** `sites_in(path)` applies `_reserve/phi-psi-whitelist.txt`; `sites(text)` does not. A whole-file entry keeps that file's legal sector subscripts in the count and drops its base and lowercase sites, so a conventions article still contributes its $\mathbb{B}_{\Phi}$ to the 44 206. A `path:line` entry drops the sites of one line. Adding a whitelist line is a decision that the line states the rule; it is never a way to silence a site that the author did not want to repair.

**The patcher merges the subscript.** `\Phi_{a,b}` becomes `\digamma_{\mathrm{LABEL},a,b}` and never the label slot followed by a second underscore, which KaTeX rejects as a double subscript. The merge is the reason the tool exists: a text replace of the token alone produces a file that renders wrongly and scans clean.

**The patcher chooses the glyph as well as the label.** `--phi-glyph Xi` makes a field article write $\Xi_{\mathrm{LABEL}}$ instead of $\digamma_{\mathrm{LABEL}}$; `--lower-glyph theta` makes an angle article write $\theta_{\mathrm{LABEL}}$, and `--lower-phi`, `--lower-varphi` and `--lower-psi` give the three lowercase tokens independent senses, which is what a file needs when $\varphi$ is an angle and $\phi$ is a phase in the same display. `--lower-glyph vartheta` is the state. The default stays $\digamma$: a run with no glyph flag can only substitute the fallback.

**The patcher leaves sector subscripts alone.** It reads the same span and subscript map as the scanner, so `\tilde\nabla_{\Phi}` is never touched. It prints the count, re-scans the file through `sites_in`, and exits non-zero if any site survives outside the whitelist.

**The patcher applies its edits from the end of the file backwards, in one sorted order.** An earlier version applied the Phi edits and the Psi edits in two passes of opposite direction, and a line carrying both letters was corrupted. Any hand-written patcher for this audit must sort its edit list.

**Three defects in the tool were found by using it, and each is now checked.** A `--lower GLYPH` run whose argument was the glyph name rather than the sense produced `\digamma_{\mathrm{phi}}` in 32 places: the label slot is the sense, and a label that equals the letter it replaced is always a mistake. The verification step read `sites(text)` rather than `sites_in(path)` and failed a correctly repaired file that carried a whitelisted mention. And a whole-file whitelist entry initially suppressed the legal subscripts of the same file, which made the corpus total fall by 1 448 for no repair. **Read the count before and after; a total that moves by more than the batch is a tool fault, not a repair.**

## The glyphs that are taken

**The field family.** $\xi$ real, $\Xi$ complex, $\tilde\xi$ quaternion-valued, $\tilde\Xi$ algebra-valued. A named field is the same letter with a label.

**The labels in use, and what they already mean.**

| label | meaning | sites |
|---|---|---:|
| $\mathrm{scl}$ | the central scalar value, $\Xi=\xi_{\mathrm{scl}}e_t$ | 425 |
| $\mathrm{pot}$ | a potential — **two objects already**: the Hopf potential, and an angle between boost directions | 201 |
| $\mathrm{fop}$ | the field operator | 147 |
| $\mathrm{rep}$ | the representing function | 118 |
| $\mathrm{neu}$ | the neutrino field | 84 |
| $\mathrm{alt}$ | the alternative of a pair | 82 |
| $\mathrm{scp}$ | a scalar partner | 70 |
| $\mathrm{map}$ | a map, $\digamma_{\mathrm{map}}$ | 7 970 |
| $\mathrm{prm}$ | a parameter, $\digamma_{\mathrm{prm}}$ | 43 |
| $\mathrm{tst}$ | a test function, $\digamma_{\mathrm{tst}}$ | 8 |
| $\mathrm{sp}$ | the Dirac field, $\tilde\Xi_{\mathrm{sp}}$, and the spinor reading | 117 |
| $\mathrm{Hig}$ | the Higgs doublet, $\Xi_{\mathrm{Hig}}$ | 35, added by this repair |
| $\mathrm{dbl}$ | the restructuring's doublet, $\Xi_{\mathrm{dbl}}$ | 3, added by this repair |
| $\mathrm{ofb}$ | the off-block block of a condensate, $\Xi_{\mathrm{ofb}}$, and its source $J_{\mathrm{ofb}}$ | added after the close |
| $\mathrm{dis}$ | a Rayleigh dissipation function, $\digamma_{\mathrm{dis}}$ | added after the close |
| $\mathrm{mdl}$ | one real mode's complex bookkeeping form, $\Xi_{\mathrm{mdl}}$ | added after the close |

**Added by Phase 5, the internal block.** The angle labels are not new: $\theta_{\mathrm{axr}}$, $\theta_{\mathrm{rpd}}$, $\theta_{\mathrm{pha}}$ and $\theta_{\mathrm{phs}}$ already carried 8 200 sites, and the internal articles are repaired into them. The new labels are $\mathrm{scf}$ the scalar field, $\mathrm{fer}$ the Dirac or Weyl field, $\mathrm{hgg}$ the sQED doublet, $\mathrm{stt}$ the state behind $\vartheta$, $\mathrm{chf}$ the chiral superfield behind $\Xi$, $\mathrm{dyn}$ the Dynkin series, $\mathrm{g2f}$ the $G_2$ three-form, $\mathrm{flv}$ the flavon and the alignment angle of the same subject — $\Xi_{\mathrm{flv}}$ the field and $\theta_{\mathrm{flv}}$ the angle, one label because they are one object. Each was checked free before use.

**Added by Phase 3, second and third batches, and verified free before use.** $\mathrm{smc}$ a Hamiltonian flow; $\mathrm{frtn}$ a Frattini subgroup; $\mathrm{jbi}$ an isometric isomorphism; $\mathrm{rzz}$ a Riesz map; $\mathrm{rotn}$ a rotation action; $\mathrm{symm}$ a symmetrised operator; $\mathrm{tsq}$ a tensor-product map.

**Added by Phase 2 and Phase 3, and verified free before use**: $\mathrm{grv}$ the Newtonian potential; $\mathrm{cns}$ a constraint function; $\mathrm{npo}$ the Newman–Penrose scalar; $\mathrm{sesq}$, $\mathrm{sesq,l}$, $\mathrm{sesq,r}$ a sesquilinear form and its two sides; $\mathrm{trs}$ the transposed reading; $\mathrm{evl}$ the evolution family; $\mathrm{cpt}$ the cyclotomic polynomial; $\mathrm{koop}$ the composition group; $\mathrm{hrm}$ a Hermitian form matrix; $\mathrm{cnj}$ a twisted inner conjugation; $\mathrm{met}$ a metric operator; $\mathrm{tsp}$ a test-function space; $\mathrm{sch}$ a Schwartz–Bruhat function; $\mathrm{clf}$ a bivector embedding; $\mathrm{drv}$ a derivation; $\mathrm{rtsys}$ a root system; $\mathrm{tsd}$ a two-sided multiplication; $\mathrm{fnd}$ a fundamental matrix and $\mathrm{ifn}$ its inverse; $\mathrm{prj}$ a projection; $\mathrm{qtr}$ the four terms of a quaternionic transform; $\mathrm{cal}$ a calibration form and $\mathrm{dlu}$ its dual; $\mathrm{slv}$ a sectionally regular solution; $\mathrm{bmp}$ a two-sided group action; $\mathrm{igr}$ a stochastic integrand; $\mathrm{ope}$ an operator on an algebra; $\mathrm{mtx}$ a matrix unknown; $\mathrm{row}$ a row form; $\mathrm{dkl}$ the Dirac–Kähler field. **Still free, checked**: $\mathrm{grm}$, $\mathrm{ivl}$, $\mathrm{rst}$, $\mathrm{cpl}$, $\mathrm{sym}$, $\mathrm{frd}$.

**Refused in this batch, having been read first**: $\mathrm{iso}$ (the maximal isotropic plane), $\mathrm{frt}$ (a front velocity), $\mathrm{flw}$ (the flow field $\xi_{\mathrm{flw}}$), $\mathrm{rot}$ (136 uses, a rotation angle and a rotor both), $\mathrm{sym}$ (62, a symmetry), $\mathrm{clb}$ (the Clebsch potential), $\mathrm{cmp}$ (a component). A refusal is cheaper than a collision and is recorded here so the next batch does not retry it.

**Taken for another sense, and not to be reused**: $\mathrm{evo}$ is the evolution angle $\theta_{\mathrm{evo}}$; $\mathrm{adj}$ the adjoint generator $\tilde S_{\Psi,\mathrm{adj}}$; $\mathrm{cyc}$ the cyclic sum $\sum_{\mathrm{cyc}}$; $\mathrm{root}$ and $\mathrm{rts}$ a dimension; $\mathrm{wgn}$ the Wigner angle $\theta_{\mathrm{wgn}}$; $\mathrm{flw}$ the flow field $\xi_{\mathrm{flw}}$; $\mathrm{trp}$ the transport $\varsigma_{\mathrm{trp}}$ — which is why the transposition is $\mathrm{trs}$ and not $\mathrm{trp}$.

**The collisions that must not be made.** $\Xi_H$ is the Hermitian polar factor, not the Higgs. $\xi_{\mathrm{pot}}$ is already two objects. $\digamma_{\mathrm{rot}}$ and $\digamma_{\mathrm{frm}}$ are the rotation and the form companion. A label is written once at the introduction of the object, added to the article's symbol table, and checked against the other labels of the same article with `grep -o '{\\mathrm{<label>}[,}]'`.

## The order of work

**Phase 0, done.** Eight conventions edits: the six articles that taught the opposite rule, and the two *Reserved Letters* articles, which now state the two positions, the no-lowercase rule and the field family in one paragraph each.

**Phase 1, done.** The six primordial and standard-model files: 96 sites, now zero. The Higgs doublet is $\Xi_{\mathrm{Hig}}$, the multiplet components are $\Xi_i$, the real scalar is $\xi_{\mathrm{scl}}$, the fermion is $\tilde\Xi_f$ (or $\xi_f$, where the primordial block writes its Weyl fields that way), and the restructuring's doublet is $\Xi_{\mathrm{dbl}}$. Each article carries a one-sentence translation note, in prose, naming the received letters.

**Phase 2, done.** The rest of physics: 430 sites, whitelist zero. One file at a time; the Newtonian articles first, because $\Phi$ there is a potential and the neighbour glyph $\varphi$ is an azimuthal coordinate in the same display; then the path integral, then the Dirac articles, then Newman–Penrose. A file is finished when the scanner prints zero for it.

**Phase 3, done.** All 220 mathematics files read zero outside the whitelist. The last 166 files were worked in batches of fourteen and fifteen, two calls to a batch: one to read the sites with their spans, one to patch them with an explicit label per file, then the scanner on every file of the batch and a re-read of any file it refused. **No cross-file replace.** The letter names a different object in almost every file, and a batch replace across two files is a corruption, not a repair. The tail was not twelve files of one object as this section once guessed: it was 63 families — the cyclotomic $\Phi_n$, the Coxeter matrix, the Cayley map, the Fierz aggregate, the conditional distribution $\Phi$ of the central limit theorem, the row $\psi$ of the spinor coordinates — each with its own label, and several of them met in a single file.

**Phase 5, done.** All 179 internal files read zero, the audits and the digests of the block included. The block was measured late, and that is the lesson of the batch: a corpus is not three collections because its directories say three. `articles_internal` holds 179 files, five directories deep, and 933 sites that no earlier count covered. **A phase is not closed until every directory has been walked with `os.walk`, not `listdir`.**

**Phase 6, done.** The root digests: 234 sites in 92 comment lines of `physics.md` and `maths.md`, repaired after the blocks they index and after the article of every line was closed. The comment under each link restates the article, and the article's formula is what the comment now says. The section below carries the count, the three ways a mechanical copy goes wrong, the dozen objects that cover each half, and the seven sites the count cannot see.

**Phase 4, pending: the encoding.** Normalise `\Xi` to `Ξ` in the physics corpus, 7 226 sites, after the glyph repairs and not before: the two touch the same lines.

## Phase 6, closed: the two root digests, 234 sites in 2 files

**The digests are copies, and a copy inherits the defect.** `physics.md` and `maths.md` are the master indexes: one `<a>` per article, and under it a comment that restates the article — its objects, its displays, its claims. The comments were written by copying the article's own opening paragraph, so every illegal letter the article carried is in the digest too, and the digests are the files an outside reader meets first. The batch closed on 2026-11-30 with 234 sites in 92 comment lines — 123 in `physics.md` and 111 in `maths.md`, seven of them named rather than used — and the scanner reads zero on both.

| file | sites | base | lowercase | lines |
|---|---:|---:|---:|---:|
| `physics.md` | 123 | 39 | 84 | 57 |
| `maths.md` | 111 | 18 | 93 | 35 |

**An earlier pass had moved 41 of the 121 lines, and it worked because the copy was verbatim.** Eight in `maths.md` and thirty-three in `physics.md` carried one kind of letter and the article behind them carried one label. A second pass moved two more, at `maths.md:1608` and `1 788`, where `\Gamma_{\Phi}` and `W_{\Phi}` were a pin group and a reflection group of a root system $R$ and became `\Gamma_R` and `W_R`: eight occurrences in subscripts, the only repairs in the audit that lowered the legal subscript count rather than the site count. What was left was the part a rule cannot do.

**The dictionary is the git history, not the current file.** A digest written before its article was repaired copies the article's *former* letter, and a reader who compares the two files today sees only the letters the article kept. The map was recovered per file from the oldest blob against `HEAD`: `hyperbolic-rotations` gives `\phi` to `\theta_{\mathrm{hpa}}` at 160 occurrences against 134, `four-dimensional-rotations` gives `\phi` to `\digamma_{\mathrm{map}}` and `\Phi` to `\digamma` 18 of 18, `hermitian-forms-on-a-sesqualgebra` gives `\Psi` to `\digamma_{\mathrm{sesq,l}}`, `\Phi` to `\digamma_{\mathrm{sesq,r}}` and `\varphi` to `\ell` 48 of 48, and `m2c-defining-representation-operators` gives `\phi` to `\digamma_{\mathrm{map}}` 126 of 127. The same instrument answers the one question the scanner cannot: which of the article's *current* letters was the digest's letter before the repair.

**The copy is not verbatim, and the letter is not always the one the article repaired.** The digest line abbreviates, so the formula in the comment and the formula in the article differ in more than the letter: the article may have repaired the object by *renaming it to a plain letter* rather than by giving it a label. The replaced `\varphi` of the hyperbolic angle is `\theta` in *Polar Decomposition of Split-Complex Numbers*, whose `q'_{\log}` it also is; the replaced `\varphi` of the scalar functional is `\ell` in *Hermitian Forms on a Sesqualgebra*; the replaced `\psi` of the Dirac spinor is `\Xi_{\mathrm{wfn}}` in *Spinor Adjoints and the Dirac Adjoint*. A copy of the article's *label* is therefore the wrong rule for these lines; the rule is a copy of the article's *formula*, and where the article renamed, the digest renames too.

**A label cannot be predicted from the article's inventory, and the attempt fails in a specific way.** Running the dominant label of the linked article over its own digest line produced three classes of error in `maths.md` alone, each caught before it was written: an angle turned into an operator (`\exp(\phi j)` became `\exp(\digamma_{\mathrm{map}}j)` at line 5 522), a row vector turned into an operator (`\psi=(X_{k1},\dots,X_{kn})` became `\digamma_{\mathrm{map}}` at line 7 775), and a two-sided index turned into an operator (`T_{u,\phi}` became `T_{u,\digamma_{\mathrm{map}}}` at line 5 694). **The article's inventory says what the article uses, never what the digest's letter means.** Each site is read in its own span, and the three errors are the three shapes that reading catches.

**The families are small, and that is what made the tail finishable.** The 89 lines carry a dozen recurring objects, not 89. In the mathematics digest: the spinor, which the articles write `\Xi_{\mathrm{wfn}}` with its own index (`\psi_k` becomes `\Xi_{\mathrm{wfn},k}`, six lines), the scalar functional of a Hermitian form, `\ell`; the structure isomorphism of the two-sided operators, `\Xi`; the splitting map of the two halves, `\digamma_{\mathrm{dcm}}`; the eigenvector matrix of the inverse problem, `\digamma_{\mathrm{mtx}}`; the automorphism `\digamma_{\mathrm{map},c}`; and the hyperbolic angle, `\theta` in the split-complex family, `\theta_{\mathrm{hpa}}` in *Hyperbolic Rotations* and `\theta_{\mathrm{rpd}}` in the reduced-biquaternion one. In the physics digest: the spinor field, `\tilde\Xi`, with its own refinements (`\tilde\Xi_f`, `\tilde\Xi_{\mathrm{sp},R/L}`, `\tilde\Xi_{\mathrm{dkl}}`) and the fluid spinor `\Xi_{\mathrm{wfn}}`; the Higgs multiplet `\Xi_{\mathrm{Hig}}`, `\omicron_{\mathrm{hgs}}` and the coupling `\varpi_{\mathrm{cpl}}`; the electric potential `\omicron_{\mathrm{pot}}`; the real scalar `\xi_{\mathrm{scl}}` and the velocity potential `\xi_{\mathrm{pot}}`; the flux `\digamma_{\mathrm{flx}}`; the gauge multiplet `\Xi`; and Liu's s-vector spinor `u`, which the article itself keeps as `u`. One line per family, then the family's remaining lines are a copy of the first.

**A paraphrase is read, and the reading is recorded on the line.** Where no article span scored above 0.45, no automatic substitution was allowed and the site was decided from the object: `the-electroweak-symmetry-group-and-the-hypercharge-assignment` [2 888] writes the hypercharge of the doublet, and the article's label is `Y_{\tilde\omicron_{\mathrm{hgs}}}`; `no-confinement-above-m-c` [1 934] says the group is broken by the sector, a bare noun, and keeps `\Phi`; the source's differential `d\eta=\Phi\,dZ\,\xi` [3 438] is the corpus's `dF=L\,dZ\,R`; the paper's product `\tilde F=-i\boldsymbol\varphi` [3 833] is the corpus's `\tilde F=i\vec E-c\vec B`; and the residual `-\sigma_{\mathrm{dsp}}^{2}\alpha_{\mathrm{src}}^{2}\psi/(2r^{4})` [5 009] is the article's `\Xi_{\mathrm{wfn}}` on its own line 134.

**Seven sites in the digests are named rather than used, and they are whitelisted.** The head of each digest restates the convention — `maths.md:43` and `physics.md:101`; `physics.md:104` restates it again with both letters; and `physics.md:1934` names the sector as a noun in a sentence. They are `path:line` entries in `_reserve/phi-psi-whitelist.txt`, which is where the audit expects a rule to be.

**One defect of the earlier digest pass was found by this batch and repaired with it.** Fifty-two double subscripts stood in `physics.md` — `\tilde\nabla_\digamma_{\mathrm{mix}}`, `\vec h_\digamma_{\mathrm{cb}}`, `\partial_t\digamma_{\mathrm{...}}` — each a label written after an unbraced subscript, which scans clean and renders wrongly; the repair is `_{\digamma_{\mathrm{...}}}`. **The check that finds them is not the scanner**: the glyph count returns zero on a broken formula.

**The digest's mathematics lives in HTML comments, and a checker that strips comments tests nothing there.** The batch was verified with a comment-inclusive render (`katex.renderToString`, `throwOnError`), and it found three defects the edit had introduced — `\gamma^\mu` followed by `u` merging into `\muu` twice, and `U_\digamma_{\mathrm{map}}` as a double subscript — all three fixed before the file was accepted. **Twenty-two spans still fail and all of them predate the batch**: `\x27` for a prime in `maths.md:7723`, `7 726` and `7 803`, a doubled `\mathcal \mathcal{T}` at `maths.md:8 672`, backslashes eaten by the generator at `physics.md:1 531`, `1 533`, `1 534`, `1 539` and `1 540` (`lpha`, ` heta`, ` o`), `-\ϙ` at `physics.md:4 270`, and `\slashed` at `physics.md:3 143`, which the site defines. They are HTML-escaping debris, not letters, and they are a separate repair.

**They are repaired last, and never first.** A digest repair that runs before the article repair is thrown away: the next regeneration of the comment copies the article's letters again. The order is article, then digest, then a diff of the digest against the article to confirm the same substitutions landed in both.

**The comment is not the article, and one reading is not enough.** The digest line for an article abbreviates it, so a letter that the article uses for one object may appear in the comment for two. Each digest site is checked against the article it belongs to, and the article's label is copied — never chosen afresh. Where the digest and the article disagree, the article wins and the digest line is corrected to match.

**A regeneration is better than a repair if the generator exists.** The digests contain, for each article, a title and a comment; both are derivable from the article's front matter. **No generator is in `_reserve/py` today**, so the repair was manual and line-keyed; if one is written, it is written to produce the substituted form directly, and the 234 sites disappear with the regeneration rather than being edited twice.

**What `_reserve/py` does have is a reader's aid, and it is not a patcher.** `align-digest-sites.py` prints, for every math span of a digest line that still carries a letter, the closest span of the article behind it, with the similarity score. `python3 _reserve/py/align-digest-sites.py maths.md --min 0.45` is the first call of every batch. It writes nothing, and the score is a hint: 1.00 means the comment quotes the article and the repair is a copy; 0.7 with the letter in the same place means the article renamed the object and the digest must rename too (`\Gamma_{\Phi}` against `\Gamma_R`, `\psi\mapsto R\psi` against `v\mapsto RvR^{-1}`); below 0.45 the comment is a paraphrase and the line is read in the article, not aligned.

## Phase 7, open: the 2026-12 regression, 1 772 lower-case sites

**The audit closed at zero on 2026-11-30 and the corpus regressed to 1 772.** `_reserve/py/audit-p.py` prints `glyph 1 772 sites in 156 files` for the lower-case letters alone; the base sites are still zero. The count is 1 772 and not 1 773 because the summation family was re-closed in the same pass.

### The invariant

**The upper case is not in scope and is never touched.**

| glyph | role | rule |
|---|---|---|
| `\Phi` | the material sector | never edited, in any position — bare, as a subscript `\mathbb{B}_{\Phi}`, `\tilde Q_{\Phi}`, `P_{\Phi}`, `\nu_{\Phi}`, in a compound label `_{\Phi,\Psi}`, `_{\Phi}^{\natural}` |
| `\Psi` | the informational sector | the same, `\mathbb{B}_{\Psi}`, `\tilde\Xi_{\Psi}`, `\mathcal S_{\Psi}` |
| `\Xi`, `\tilde{Ξ}` | the generic field, and the Dirac field | never edited, and never renamed by this pass |
| `\varphi` inside `\mathrm{…}`/`\text{…}` | a label fragment | not a site |

**Measured on entry and on exit:** `\Phi` 19 923, `\Psi` 10 130, `\Xi` 9 968, all three **± 0** against the committed baseline. A batch that moves any of these three counts is reverted.

### The measurement

One site is one occurrence of `\phi`, `\varphi` or `\psi` inside a math span, matched as `\phi(?![A-Za-z])`. A `*conventions.md` file is exempt: it must print the letters it forbids. 21 such sites sit in three conventions documents and are outside the 1 772.

**The seven buckets.** The classifier reads the span the site stands in; the buckets sum to 1 772 exactly.

| bucket | sites | files | the object | target |
|---|---:|---:|---|---|
| **A** | 522 | 56 | the amplitude of the sector element — `\phi_{*}\mathsf U_{\mathrm{dir}}`, `\phi^{4}`, `V_{\mathrm{eff}}(\phi)` | `\xi` |
| **E** | 448 | 50 | the Dirac field — `\bar\psi\psi`, `\psi^{\dagger}`, `D_\mu\psi` | `\tilde{Ξ}` |
| **B** | 46 | 10 | the functional dummy — `\mathcal D\phi`, `\phi_{\mathrm{cl}}`, `\Gamma[\phi]`, `J\phi` | `\xi` |
| **G** | 99 | 17 | `\varphi`, four objects: a phase difference, an azimuth, a scalar potential, a field mode | by sense |
| **C** | 19 | 9 | a quoted mainstream formula — `\nabla^{2}\phi=-\rho`, `\phi=(q/4\pi r)e^{-r/\lambda_{D}}`, `\vec E=\nabla\phi`, `\phi=\sqrt{\rho}\,e^{2\pi iS}` | by sense, formula kept |
| **F** | 177 | 42 | the NRQCD Pauli spinor — `\psi^{\dagger}(iD_{0}+…)\psi`, `\{\psi_{a},\psi_{b}^{\dagger}\}=0` | `\tilde{Ξ}_{\mathrm{sp}}` |
| **H** | 461 | 80 | residual `\phi`: `\dot\phi` in the cosmology action, `e\phi\ll T`, `h_{i}\phi^{2}`, `\phi=0` | by sense, mostly A or C |

### The glyph each object takes

A target is taken from a sense that already has one. Where no sense exists, the letter is a rare one with a long subscript, never a reserved letter rented for a second use.

| object | target | precedent |
|---|---|---|
| the real scalar field, the amplitude, the functional dummy | `\xi`, `\xi_{*}` | 380 × `\xi_{\mathrm{scl}}`, the conventions' generic field |
| the Dirac field | `\tilde{Ξ}` | 5 507 × `\tilde{Ξ}` in the corpus |
| the Pauli or NRQCD spinor | `\tilde{Ξ}_{\mathrm{sp}}` | phase 0 of this audit, "the Dirac and Pauli spinor ψ → `\tilde\Xi_{\mathrm{sp}}`" |
| a phase difference | `\Delta\theta_{\mathrm{pha}}`, `\cos\theta_{\mathrm{pha}}` | 846 × `\theta_{\mathrm{pha}}`; the angle is `\theta` with a sense label |
| an azimuth | `\theta_{\mathrm{azm}}` | 214 × `\theta_{\mathrm{azm}}` |
| an electrostatic or scalar potential | `\omicron_{\mathrm{pot}}` | this audit, "the electric scalar potential $q\varphi$ → `q\,\omicron_{\mathrm{pot}}`" |
| a potential read as a field | `\xi_{\mathrm{pot}}` | 198 × `\xi_{\mathrm{pot}}` |
| an order parameter, a condensate component, a mode | `\Xi_{\mathrm{wfn}}`, `\Xi_{\mathrm{mdl}}`, `\Xi_{i}` | phase 0 of this audit |

**A quoted formula is rewritten, not exempted, and the formula is kept.** `\nabla^{2}\phi=-\rho` becomes `\nabla^{2}\xi_{\mathrm{pot}}=-\rho`: the equation is the same equation, the letter is the corpus's, and the passage still reports the mainstream result. What a quotation may not do is spend a sector letter.

**One label per sense, and the sense is checked in the file.** A file that already writes `\tilde{Ξ}` for its Dirac field takes `\tilde{Ξ}` and not `\tilde{Ξ}_{\mathrm{sp}}`; a file that writes `\xi_{\mathrm{pot}}` takes `\xi_{\mathrm{pot}}` and not `\xi`. The file is read before it is edited, and no two files take the same label without the same object behind it.

### The rules applied

**1 772 sites in 156 files, 177 rows, thirteen rules.** A row is a file-and-rule pair, so the rows outnumber the files: 136 files needed one rule, 19 needed two, one needed three, and 136 + 38 + 3 = 177. The rows are the decisions; the rules are what they reduce to. A bucket is not a rule: buckets A, B and H all end in `\xi`, and the same file can carry two buckets in two rows. **The 1 772 and the 156 are the corpus measurement; the 177 is bookkeeping, and confusing the two is the error this paragraph exists to prevent.**

| rule | target | sites | files |
|---|---|---:|---:|
| `phi2xi` | `\xi` — the real scalar field, the amplitude, the functional dummy | 1 010 | 87 |
| `psi2dirac` | `\tilde{Ξ}` — the Dirac field | 533 | 55 |
| `psi2pauli` | `\tilde{Ξ}_{\mathrm{sp}}` — the NRQCD and Pauli spinor | 92 | 10 |
| `varphi2xi` | `\xi` — a field mode | 53 | 10 |
| `phi2pot` | `\xi_{\mathrm{pot}}` — a potential | 21 | 5 |
| `varphi2phase` | `\theta_{\mathrm{pha}}` — a phase or a phase difference | 20 | 3 |
| `varphi2spup` | `\tilde{Ξ}_{\mathrm{sp,up}}` — the upper component of a spinor | 12 | 1 |
| `varphi2scl` | `\Xi_{\mathrm{scl}}` — the trace part of the field | 11 | 1 |
| `phi2ang` | `\theta_{\mathrm{sep}}` — the angle between two directions | 7 | 1 |
| `phi2spup` | `\tilde{Ξ}_{\mathrm{sp,up}}` — the upper component of a spinor | 6 | 1 |
| `phi2hgs` | `\omicron_{\mathrm{hgs}}` — the scalar doublet | 4 | 1 |
| `varphi2azm` | `\theta_{\mathrm{azm}}` — an azimuth | 2 | 1 |
| `varphi2pot` | `\omicron_{\mathrm{pot}}` — the electrostatic potential | 1 | 1 |

**The pass is closed on 2026-12-08, and the scanner prints `glyph 0 sites in 0 files`.** The rows were applied as one table rather than six sweeps, because every row is a decision about an object and the objects do not group by glyph.

**Three sites came back, from outside this pass.** *The Complete Lagrangian Density of the Standard Model* and *The Complete Action of the Standard Model* were rewritten in the working tree by another draft — 346 added lines — and the rewrite carried the old `\bar\psi_f`, `(D_{\mu}\psi_f)` and `\sum_{i}` back. The same three tokens were repaired again and the scanner reads zero. This is the reason the close condition is a re-run and not a commit: a file rewritten after the batch is not covered by the batch, and only the scanner says so.

**What moved and what did not.** `\Phi` 19 923 → 19 923, `\Psi` 10 130 → 10 130, `\Xi` 9 968 → 9 979, the glyph `Ξ` 7 041 → 7 695. The eleven added `\Xi` are the trace part of the field in *The Only Ratio the Phase Owns*, eleven sites that became `\Xi_{\mathrm{scl}}`; the 654 added glyphs are the Dirac target. The frozen check is what proves the negative: a rule that removes one `\Phi`, `\Psi`, `\Xi` or `Ξ` is refused before the write, and no rule fired.

**Two defects the batch found, and what they are.**

- **`\bar\psiiL` is a site the scanner cannot see.** *The Noether Current and the Traceless Stress Tensor of Electrodynamics* writes `\bar\psiiL_{e_{\imath}}` once, which is `\bar\psi` followed by `iL` in one token. The token test `\psi(?![A-Za-z])` passes it, because the next character is a letter. The repair matches `\bar\psi` with no lookahead and writes `\bar{\tilde{Ξ}}`, so the site is gone; a scanner that only tests the token will keep missing the family.
- **`\mathrm{pot}` is a sense, not a pattern.** Eight of the eleven files the pattern called a potential carry an integrated field and not a potential — `\phi(x)=A e^{iS}` in the path-integral files, `\langle\tilde J,\phi\rangle` in the primordial generating functional. They take `\xi`, and only five files keep `\xi_{\mathrm{pot}}`. The rule was reassigned after reading the file, which is the whole reason the table is per file and not per pattern.

### The tool

`_reserve/py/fix-lower.py` applies the rows of `lower-map.tsv` (`file`, `rule`, `note`) and nothing else. Three things it does that a substitution does not:

- **A labelled target merges the site's own subscript.** `\phi_{\mathrm{clb}}` under `phi2pot` becomes `\xi_{\mathrm{pot},\mathrm{clb}}`, never `\xi_{\mathrm{pot}}_{\mathrm{clb}}`; the merge is what keeps the display renderable.
- **The barred field takes braces.** `\bar\psi` becomes `\bar{\tilde{Ξ}}` and not `\bar\tilde{Ξ}`, because the second form leaves the bar's argument ambiguous.
- **A frozen letter is checked before the write.** `\Phi`, `\Psi` and the glyphs `Φ`, `Ψ` must be equal before and after; `\Xi` and `Ξ` may grow, since they are the Dirac target, and may never shrink.

It skips a `*conventions.md` file, prints the sites it would change, and is idempotent: a second run prints zero.

## The hazards

- **The sector subscript is 46 038 sites.** Never replace `_\Phi`, `_\Psi`, `_{\Phi}` or `_{\Psi}`; a blind replace of `\Phi` would destroy 99 per cent of all occurrences, legal and illegal together. This is how the first pass of Phase 1 was lost.
- **A subscript written after the letter is part of the site.** `\Phi_{a,b}` is one site whose target needs the double-subscript merge; a token-only replace renders wrongly and scans clean. Seventeen such sites in *The Dirac–Bergmann Algorithm* were caught only by the double-subscript check.
- **A sector letter can hide inside a subscript, and the scanner calls that legal.** The role is decided by position, so `\Gamma_{\Phi}` counts as a sector subscript and is passed. In two digest lines — `maths.md:1608` and `maths.md:1788` — it was not a sector at all: the article writes `\Gamma_R` and `W_R` for the pin group and the reflection group of a root system $R$, and the comment had spent $\Phi$ on both. Eight occurrences, invisible to the site count, repaired by copying the article's plain letter. **The test is the base, not the position**: a subscript is legal when its base is read on that sector ($\mathbb{B}_{\Phi}$, $k_{\Phi}$, $W_{\Phi,t}$, $F_{\Phi,\mathrm{fr},t}$), and illegal when the base is an object the letter merely names ($\Gamma_{\Phi}$ for a group). The corpus today has two such lines and no article with one.
- **A label is itself a subscript, and the letter it replaces may already carry one.** `\Phi^{\alpha,\dagger}_x` is legal; `\digamma_{\mathrm{cnj}}^{\alpha,\dagger}_x` is not, and the scanner and the glyph count are both blind to it, because the letter is gone and the site is closed. The repair is the empty group of *Damaged Formulas*, §17 — `\digamma_{\mathrm{cnj}}^{\alpha,\dagger}{}_x`, and `\digamma_{\mathrm{hrm}}{}_+`, and `\digamma_{\mathrm{map}}{}_-` — never a comma inside the label: `\digamma_{\mathrm{cnj},x}^{\alpha,\dagger}` declares that `x` is part of the label list, which is exactly the two-levels-into-one error §17 names. Sixty-five such sites stood in the corpus after the article pass, in ten files, 20 of them in *The Generalized Bloch Ball for Spin 1 in the Biquaternion Framework*; the re-scan that finds them is `\\digamma_\{\\mathrm\{[a-z0-9]+\}\}(?:\^\{[^{}]*\})?_(?!\{)` over the article, and it must be run per phase, because the glyph count returns zero on a broken formula.
- **A bare sector noun is legal, but only in prose.** "the $\Psi$ slice" written as a noun in a sentence is whitelisted; $\Phi$ standing alone inside a display is a site and is repaired by writing the noun in prose.
- **An internal article is not exempt.** The block that audits the papers quotes their notation, and quoting is not licensing: $\phi$ in a formula is a use whatever the paragraph around it says. The only exemption is a sentence that states the reservation, and it goes on the whitelist by line.
- **The angle glyph is a substitution, not a label.** An internal article's $\varphi$ is the same object as the corpus's $\theta_{\mathrm{axr}}$, and the repair is to write the existing label, not to invent $\digamma_{\mathrm{ang}}$. Four labels cover the block: $\theta_{\mathrm{axr}}$ rotation, $\theta_{\mathrm{rpd}}$ rapidity, $\theta_{\mathrm{pha}}$ and $\theta_{\mathrm{phs}}$ phase.
- **One file may use one glyph for two objects.** $\phi$ was a rapidity in three displays of the SU(3) article and a plane angle in five, and $\varphi$ was an angle and a $G_2$ three-form in the same file. The per-glyph flags cannot split those; the split is made by hand on the line, before the patcher runs.
- **`\phi2` is a site.** `\cosh\tfrac\phi2` has no braces, and a grep for `\phi_{` misses it. The token test is `\phi(?![A-Za-z])`, which is what the scanner uses.
- **A barred field is `\bar\digamma`.** The corpus writes `\bar\digamma_{\mathrm{fer}}` ninety-one times against five of `\bar{\digamma}_{\mathrm{fer}}`; the patcher produces the majority form because it replaces the token in place, and that is the correct outcome.
- **The lowercase rule mentions are legal.** The phrase that forbids $\phi$, $\varphi$ and $\psi$ must print them. The thirty-two whitelisted lowercase sites stay: fifteen in the physics conventions articles, seventeen in the mathematics ones, and none elsewhere.
- **Unicode is a site too.** The scanner reads Unicode $\Phi$, $\Psi$, $\phi$, $\varphi$ and $\psi$; a grep for the LaTeX token alone misses the rest.
- **$\Xi$ is overloaded.** It is the primordial multiplet, the Dirac spinor, the polar factor $\Xi_H$, the quantum channel $\Xi_{\tilde U}$ and the field family. The label separates them; a bare $\Xi$ in an article that already uses it for another object is a collision.
- **One label per sense, and the sense is checked in the file.** `\digamma_{\mathrm{map}}` already carries a specific map in 81 mathematics files; a blanket replace of the offending letter by that label would merge two objects in each of them. The label is chosen per file, not per corpus.
- **A field written $\xi_f$ for a fermion is a separate defect.** The primordial block writes its sixteen Weyl fields $\xi_f$, which spends the real-scalar letter on a spinor; the repair is its own audit, and Phase 1 does not touch it beyond matching the article at hand.
- **$\xi$ as a coupling is a separate defect.** The standard-model minimal-coupling article writes the non-minimal coupling $\xi$, which spends the field letter on a constant; the repair is $\digamma_{\mathrm{cpl}}$, and it is not this audit.

## Acceptance

**Green** when the scanner prints: every file zero outside the whitelist, and inside it nothing but the whitelisted sites — the base letters that name the sector as a noun and the lowercase letters that a rule statement must print in order to forbid them. Today the scanner prints no site to go: the two root digests read zero, against 1 705 when the phase list above was written. **Red** when a base letter in an article's math span names an object, when a lowercase letter stands outside a rule mention, when one label carries two senses in one article, or when a math span has unbalanced braces or a double subscript.

**The rendered check is not optional.** KaTeX accepts `\Xi_{\mathrm{Hig}}`, `\tilde\Xi_{\mathrm{sp},L}`, `\bar{\tilde\Xi}_{f}`, `\xi_{\mathrm{grv}}`, `\digamma_{\mathrm{npo},00}` and `\digamma_{\mathrm{sesq,r}}`; it does not accept an unbraced multi-character subscript, and it does not accept a Unicode $\Phi$ inside `\mathrm`. Every repaired file was checked for dollar parity, brace balance per math span, and the double-subscript shape, a label slot immediately followed by an underscore, before it was closed.
