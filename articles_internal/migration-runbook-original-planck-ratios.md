# __Migration to Original Planck Ratios: The Runbook__

**This file is the procedure, the decisions and the traps. It is not a log.** The dated, pass-by-pass record — 29
sections, 19 of them passes, every queue as it was measured — is in
`migration-runbook-original-planck-ratios-history.md`, beside this file and out of every scanner's scope by the same
`migration-` name this file carries. A **status** number here is a reading with a date, a command and a digest;
the numbers inside the rules are definitions and worked examples, and they do not move. Where a § named here is not in
this file, it is in the history file.

## The state today — 2026-12-08, `a8d822329f54`

Four instruments, four readings, and no one of them is "the status". The mistake this note was written to stop is
quoting one as if it were the other three: a page passes the sweep while carrying $k_B$, because the sweep has never
seen $k_B$.

| instrument | command | reading |
|---|---|---|
| the units sweep | `migration_sweep.py --all` | **2 895 files, 0 failing, 0 hard**; `word` 8, `mixed` 592, `angle` 77, `markup` 0, `hbar` 0, `empty` 0; 691 files carry the sentence, 34 are exempt |
| the gate | `migration_gate.py FILE` | **passes on 24 of the 33 pages the last pass touched**; the 9 that fail are 7 archive drafts whose cross-links name slugs that do not exist and the two index pages, every one failing before that pass and with fewer hits after it; it is not run on this note or the history file, which quote the banned shapes |
| the $c$ census | `migration_c_scan.py --all` | **open 134 files / 641 letters / 204 named / 437 work**; medium 214 (4 497 letters excused), name 542, ghost 58, field 45, record 41, stated 9, exempt 4 (2026-12-08, digest `a8d822329f54`) |
| the constants census | `migration_constants_scan.py --all` | 860 files: **`\hbar` 196, `k_B` 10, `\epsilon_0` 33, `\mu_0` 12, `G` 140**, `h?` 4 644 (a read, not a queue) |

**The units gate is closed, and it is the gate the migration was chartered to close.** No unit token, no bare unit, no
hybrid unit, no per-unit symbol, no quotient over a Planck unit, no `\hbar`, no plain `h` in an action position, and no
odd `$` in 2 895 files.

**The letter $c$ is not closed, and the number is not a queue of 436.** Most of what the census calls work is a name —
a cosine, a coefficient, a colour index, `\check c`, `\det c`, `(a,b,c)` — and the census cannot tell a coefficient
from a speed on the same page. Its unit is the **page**, and each page is a read (§*One letter, six jobs, decided per
site*). The census is also **not monotone under conversion**: its file column can rise on a pass that removes work,
because the letters are the evidence it classifies a page by.

**What remains, in the order a session should take it.**

| # | remaining | size today | what it needs |
|---|---|---|---|
| 1 | **the letter $c$, page by page** | 134 open files / 437 working sites (2026-12-08, digest `a8d822329f54`), and by the reads of that pass almost all of it is a name: the colour index, the coefficient $c$ of $f/A+c$ and $c\ln(s/\mu^{2})+d$, `(a,b,c)`, the charm letter, the article titles that contain the letter, the symbol-table cells, the $c=1$ declarations, and the medium family by the verdict table's own row. The path-integral family's fourteen files and the published pages of the same pass are converted and were never *in* this queue | a sentence per page: the letter is the vacuum anchor and goes, or it is a name and is named where it is used. No rule reaches the `$c=1$` pages or the symbol-table cells. The archive drafts were read outside the queue because the $c(M)$ appendix classifies each of them `name` — a page is filed by one letter of its appendix, and the queue could not have found them |
| 2 | **the mass shell and the action constant still printed** | **10 sites in 4 pages, every one read and kept**: `\vec B=\vec v\times\vec E/c^{2}` in the moving-charge exercise and its twin (6), the `E^{2}=p^{2}c^{2}+m^{2}c^{4}` and `\omega^{2}/c^{2}` halves of one `\iff` chain plus an `\vec E/c` unit remark on the Maxwell page (3), the eigenvalues `\pm E/c` on the Lorentz-force page (2), `(\vec E/c)\sin\omicron` in the duality rotation on the nilpotent-ladder page (1). Two further families are the **record** and are never converted: the SI forms the units note quotes in order to argue against them, and the four old conversions the vacuum-value note exists to retract | a one-line change per site, each with one display for context (§*The residual no instrument reads* in the history). The shape `mc^2` is invisible to a scan that excludes a `c` preceded by a letter — the same blind spot as `\textmu` |
| 3 | **the `mixed` rows** | 592, review-level | a reader's pass, last and not first. `mixed` fires on every table of exponents; it is where a surviving count of an old unit hides |
| 4 | **the pages written with the `c`-explicit clock** | 4 drafts and 2 index pages: the BMT draft (`ic\,e_t`, `-c^{2}` norm, `F(V)=-P(VF)/c`, `F_{tk}=E_{\imath}/c`, `\alpha+\beta c^{2}=1`), *Exercise: Thomas Precession* and *Exercise: the Relativistic Doppler Effect* (`\omega r'_t/c`, `ic\,e_t`, `d/dt'=c\,d/dr'_t`), *Noether's Theorem*, and `physics.md` with its twin (38 and 34 gate hits, `\hbar` and `h/2\pi` in comments and displays) | **a whole-page pass, not a find-and-replace**: the clock `r'_t=c\,t'` is one object with the four-velocity and the phases that carry it, and a page converted in part is a wrong page (§*What was withdrawn* in the history). The Doppler pair and the Thomas exercise were reverted twice for exactly this |
| 5 | **the tooling and the reports** | `migration_convert.py`, `migration-reports/` | a decision, not a task: `git add -f` them, or accept that a clone cannot reproduce these numbers (§*Commit*) |
| — | ~~the three subject pairs~~ | closed 2026-12-07 | all six files pass the sweep; the open question is whether the author accepts the rewritten theses (§*Three pairs that are not migration work*) |

The `angle` column (77) is `rad` and `sr`, kept on purpose; the `word` column (8) is prose — the barn of the
pole-and-barn paradox, "a meter of the content", "in second [order]". Neither is a queue.

**A zero is a snapshot, and this file's numbers are one day's.** Re-run the four commands at the head of every session;
two notes in earlier passes were being edited while they were migrated, and one page changed under the conversion
twice. An item carried forward without a digest and a count is a rumour — that rule cost two passes (§*The sixteenth
pass* in the history file).

## What each instrument can see, and its blind spot

The instruments are not interchangeable, and the census is not a gate.

| instrument | what it sees | blind to |
|---|---|---|
| `migration_sweep.py` | a $\mathrm{...}$ unit token, a bare unit after math, a hybrid unit, a unit word, a unit in a header or caption, a per-unit symbol, a quotient over a Planck unit, `\hbar`, the plain `h` action, an emptied `\frac`, the `$` parity | the letter $c$ (`AUX = {"c"}` makes it invisible), a unit spelled as a name, a wrong exponent behind nine zeros, invalid TeX that renders red |
| `migration_gate.py` | nine shapes, per page, on one file | damage that is not a shape: a span that is now wrong rather than banned |
| `migration_c_scan.py` | the letter $c$, into roles (`open`, `medium`, `name`, `ghost`, `field`, `record`, `stated`, `exempt`) | a coefficient from a speed in the same span; a page that leaves a role because the conversion removed its evidence |
| `migration_constants_scan.py` | `k_B`, `\epsilon_0`, `\mu_0`, `G`, `\hbar`, bare `h` | a constant the pattern does not spell (`8\pi G` was invisible for five passes), and **it ignores the `<!-- migration: dimensional audit -->` marker**: its 196 `\hbar` files are almost all `articles_internal/audits/` records that the sweep exempts, so the two readings of `\hbar` never agree and neither is wrong |
| `migration_c_twin_diff.py` | a parent against its `_simplified` twin | the archives, which have no twins by construction |

**The sweep cannot see damage that is not a shape**, and no pair is done at nine zeros: the zeros are necessary and
never sufficient (§*F. What the sweep cannot see*). The check that closes the arithmetic is the page's own.

## The index

| part | section |
|---|---|
| the authority | *Read These First* |
| the operation | *The Core Operation* · *The Five Replacements* · *A Limit Is a Ratio: $\varepsilon_{\mathrm{cls}}$* · *The Velocity Corner Is $v$: $\beta = v/c$* · *The Four Deletions* |
| the shapes | *The Shapes a Unit Takes* · *The Conversion Entries* · *The Sentence, Once* · *Three Worked Cases* · *What Is Left Alone* · *One letter, six jobs, decided per site* · *The Unit of Each Object* |
| the steps | *Per-Article Steps* · *Check* · *Calibration* · *Done Means* · *Commit* |
| the open decision | *Three pairs that are not migration work* |
| the decisions in force | *The naming: $c_0$ is the vacuum speed, and being $1$ it is almost never printed* · *The field strength is a medium object, and its $c$ is not a defect* · *`\epsilon_r` and `\mu_r` are the relative doublet, and it is now retired* · *E. The constant is the claim — no exemption, the constant is $1$* · *G. Out of scope, fixed* · *The constant the census could not see: `G`, 1 site to 143* · *D6. One internal page prescribes the opposite, and it is a blocker* · *D7. The redirect table: what was fabricated, and the check that closes it* · *No public article points into `articles_internal` — 2026-12-06* |
| the traps | *KaTeX is not a gate, and the house style already renders red* · *F. What the sweep cannot see, so no pair is done at nine zeros* · *The residual no instrument reads* · *The nine defects, and none of them was visible to an instrument* · *The two defects no census reads* · *The thirteen false alarms, named* · *The blind spot this pass found: powers outside 2–5* · *The numbers that are not conversion* · *The twins: one still prints the old form* · *The repair pass, 2026-12-08 — the rule that ate the letter inside groups* · *Corrections found while running this note* · *Instrument note: the hyphen* |

## Read These First

- [Physics Units and the Original Planck Units](../articles_physics/physics-units-and-the-original-planck-units.html) — **the authority.** §*The Physics Dimensions*, §*The Original Planck Units: The 1899 Set* (the rule, the scales, the conversion entries), and the object table that gives the Planck unit of every object the corpus writes.
- [Common Elements Conventions](../articles_physics/common-elements-conventions.html) — the glyphs, the operators, the four-vector components.
- [Migration Shards: Step One](migration-shards.html) — the shard assignment and the census.

**If anything below contradicts the units article, the units article wins.** Report the contradiction rather than choosing.


## The Core Operation

**Every quantity written in a unit of measurement is replaced by its value in the Original Planck Units. The number changes; the unit disappears. This is a multiplication, not a deletion.**

$$
\text{value in Planck units}=\bigl(\text{value in the SI unit}\bigr)\times\bigl(\text{entry for that unit}\bigr)
$$

**A unit is never simply struck out.** Deleting $\mathrm{TeV}$ from $6.2\ \mathrm{TeV}$ leaves $6.2$, which is wrong by $10^{16}$; the correct result is $2.026\times10^{-16}$. Deleting $\mathrm{kg}$ from $1.78\times10^{-24}\ \mathrm{kg}$ leaves $1.78\times10^{-24}$, which is wrong by $10^{7}$; the correct result is $3.263\times10^{-17}$. **The number and the unit are one object; converting it produces a different number.**

**The exact conversions, and the arithmetic worked out:**

| before | multiply by | after |
|---|---|---|
| $0.5\ \mathrm{m}$ | $2.468\,312\times10^{34}$ | $1.234\,156\times10^{34}$ |
| $1.78\times10^{-24}\ \mathrm{kg}$ | $1.833\,009\times10^{7}$ | $3.262\,755\times10^{-17}$ |
| $3.356\times10^{-24}\ \mathrm{s}$ | $7.399\,816\times10^{42}$ | $2.483\,4\times10^{19}$ |
| $300\ \mathrm{K}$ | $2.815\,830\times10^{-33}$ | $8.447\,489\times10^{-31}$ |
| $6.2\ \mathrm{TeV}$ | $3.267\,634\times10^{-17}$ | $2.025\,933\times10^{-16}$ |
| $246\ \mathrm{GeV}$ | $3.267\,634\times10^{-20}$ | $8.038\,380\times10^{-18}$ |
| $958\ \mathrm{MeV}$ | $3.267\,634\times10^{-23}$ | $3.130\,393\times10^{-20}$ |
| $130.2\ \mathrm{MeV}$ | $3.267\,634\times10^{-23}$ | $4.254\,460\times10^{-21}$ |
| $13.6\ \mathrm{eV}$ | $3.267\,634\times10^{-29}$ | $4.443\,982\times10^{-28}$ |
| $1\times10^{-10}\ \mathrm{J}$ | $2.039\,497\times10^{-10}$ | $2.039\,497\times10^{-20}$ |
| $1\ \mathrm{C}$ | $2.127\,073\times10^{17}$ | $2.127\,073\times10^{17}$ |

**A compound unit converts once, as a whole.** $3\times10^{8}\ \mathrm{m\,s^{-1}}$ is $3\times10^{8}\times2.468\,312\times10^{34}\times7.399\,816\times10^{42}=5.479\,4\times10^{85}$, which is $v$ in Planck units — though in that case $v/c$ was already a number and the article probably meant $\beta$. $1\ \mathrm{kg\,m\,s^{-1}}$ uses the momentum scale $p_P=16.355\,21$. **A unit of a compound dimension has its own row in the object table; use it, do not multiply two rows unless the object is genuinely a product.**

**A letter is already converted.** $m$, $r$, $E$, $q$, $T$, $t$ carry no unit and need no arithmetic: $m$ is the mass in Planck masses. Only a number followed by a unit is converted.

**A number with no unit is already converted.** $\alpha=1/137$, $v/c$, $m_e/m_p$, an angle, an efficiency: leave them.


## The Five Replacements

The units are built on five constants, so those constants read $1$ and are deleted from every display:

| delete | because | example |
|---|---|---|
| $c$ | the speed anchor | $E=mc^{2}\to E=m$; $r_s=2GM/c^{2}\to r_s=2M$ |
| $G$ | $G=l_Pc^{2}/m_P$ | $F=GMm/r^{2}\to F=Mm/r^{2}$ |
| $h$ | the action anchor | $E=hf\to E=f$; $\lambda=h/(mc)\to\lambda=1/m$ |
| $k_B$ | $k_B=E_P/T_P$ | $E=k_BT\to E=T$ |
| $\epsilon_0$ | the charge anchor | $F=q_1q_2/(\epsilon_0r^{2})\to F=q_1q_2/r^{2}$ |

Nothing is set to one by hand. An equation that keeps one of these has not been migrated.

**$\hbar$ is a sixth replacement and not a sixth constant** — it is $h/2\pi$ — and this note never listed it. The authority anchors on $h$ and states no $\hbar$: $m_P=\sqrt{hc/G}$, and a spin-$\tfrac12$ state carries $S_z=h/(4\pi)$ (§*The Unit of Each Object*). Measured: 487 files carry $\hbar$ or $h/2\pi$, 2711 occurrences, and 282 files fail on nothing else. The convention, decided and recorded here because the authority is silent:

| write | because |
|---|---|
| $h=1$ | the action anchor |
| $\hbar=1/2\pi$, printed | $\hbar=h/2\pi$ with $h=1$ — never $\hbar=1$ |
| $2\pi\hbar\to1$ | the turn and the constant cancel where they stand |
| $\hbar c\to1/(2\pi)$ | $c=1$ |
| $\hbar/2\to1/(4\pi)$ | the spin quantum |

Fold the turn into its own expression. A blind substitution leaves $2\pi\cdot1/(2\pi)$ printed in a display, which is the same quantity written worse. This is the one replacement in the note that cannot be made by search and replace.

**$h$ goes too, and that is the correction this session was called for.** The table above gives $h=1$ and the substitution
$E=hf\to E=f$, but for twenty sessions the instrument read only `\hbar` while the doctrine said "the corpus works with
$h=1$". **Both halves of a two-letter convention were therefore stated and only one was enforced**: 590 files print `h` in
a position where it is the constant, 4 146 raw occurrences, of which 2 705 are already read as `\hbar` or its unfolded
$h/2\pi$ and **568 in 129 files are new**. A page can print `\frac{h}{4\pi}` twenty-three times — the spin quantum — and
pass every check, which is exactly what `exercise-spin-precession-in-a-magnetic-field` did until this session.

The sweep now has the shape **`action`** for the plain letter, and it reads only the positions where `h` can be the
constant: a numerator over $\pi$ (`\frac{h}{4\pi}`), a product with $c$, $\nu$ or $f$ (`hc`, `h\nu`, `hf_{\mathrm{frq}}`),
and `2\pi h`. **Every other `h` is a letter of the algebra and is left alone** — the biquaternion component $h$ and
$h'_{\imath}$, the metric $h_{ij}$, the Lie algebra $\mathfrak h$, the field $h$ of the one-loop pages. The measured
consequence: 590 files carry the regex, 129 carry a hit the `hbar` shape had not already claimed, and the 461-file
difference is pages whose only $h$ is $\hbar$'s own numerator.

| write | because | check |
|---|---|---|
| $\frac{h}{4\pi}\to\frac{1}{4\pi}$ | the spin quantum is $\hbar/2=h/4\pi$ | the page's $\pm$ column, which survives a $2\pi$ error |
| $\frac{h}{2\pi}\to\frac{1}{2\pi}$ | $\hbar$ is a number now | the same page's $\omega$ entry |
| $hc\to1$ | $h=c=1$ | the exponent that loses its denominator |
| $h\nu\to\nu$, $hf\to f$ | $E=h\nu$ | the energy entry, unchanged |
| a limit $h/2\pi\to0$ | $\varepsilon_{\mathrm{cls}}\equiv\frac{h/(2\pi)}{S}\to0$ | the page's own definition of the action it divides by |
| a sentence that *varies the constant* | **write it in words** — "vary the constant down" | no letter is sent to zero, because $\hbar=1/(2\pi)$ is a value |
| $v/c$ or $(v/c)^{2}$ | $v$ or $v^{2}$ | $c=1$, so the quotient prints a division by one (§*The Velocity Corner Is $v$*) |

**A limit is a ratio and not a value, and this is the one substitution that is not arithmetic.** "It exists at
$h/2\pi=0$" is a classical limit written as a value of the constant; with $\hbar=1/(2\pi)$ the constant cannot be varied,
so the statement becomes "it exists as $\varepsilon_{\mathrm{cls}}\to0$", where
$\varepsilon_{\mathrm{cls}}=(h/2\pi)/S=\lambda_m/(2\pi L)$ is the action in units of the quantum, or the wavelength in
units of the length (§*A Limit Is a Ratio*). The same holds for every semiclassical "$\hbar\to0$" in the corpus: **the
letter is a bookkeeping device in the limit and a value everywhere else**, and what the limit varies is the quotient, not
the constant. Where the sentence is about varying the constant — the algebra carrying no $\frac{h}{2\pi}$ to spend, a
mass diverging as the constant falls — the letter is not a limit at all and the sentence is rewritten in words.

**Scale names are not units, and a scale name stays.** The per-unit symbols are the lowercase ones —
$\ell_P$, $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $p_P$, $q_P$, $F_P$, $A_P$, and the capitalised $S_{\mathrm{P}}$,
$B_{\mathrm{P}}$, $H_{\mathrm{P}}$ that name a unit — and each is deleted with the quantity it divides.
$M_X$, $M_Z$, $M_{\mathrm{VR}}$ and $M_P$ are not units: they are names of scales, and they stay, because
the corpus uses them as labels and a page that prints $M_{\mathrm{VR}}$ beside a number is naming a place,
not measuring a length. Two consequences, both measured:

- **$M_P$ is the reduced Planck mass.** The corpus writes $M_P=1.22\times10^{19}\ \mathrm{GeV}$, which under
  $h=1$ is $1/\sqrt{2\pi}=3.987\times10^{-1}$ and **not** $1$; the unit is $m_P=\sqrt{hc/G}=3.060\,318\times10^{19}\ \mathrm{GeV}$.
  A page that prints $M_P$ in GeV converts the value to $0.399$; a page that writes $M_P$ bare keeps the letter.
  Writing $M_P=1$ is wrong twice over — wrong value and wrong object — and three sites in
  `the-symbols-in-the-running` were corrected for it (`e91180c`).
- **$M_X$, $M_Z$, $M_{\mathrm{VR}}$, $M_P$ are not touched by the sweep** for that reason. `M_{\mathrm{P}}`
  is excluded explicitly in `SYMBOL`; the exclusion is a rule, not a convenience.

**Their numeric values in SI go the same way.** $c=299\,792\,458\ \mathrm{m\,s^{-1}}$ becomes $c=1$, not $2.998\times10^{8}$ and not $1$ with the unit left standing.


## A Limit Is a Ratio: $\varepsilon_{\mathrm{cls}}$

**The corner the constant names is one ratio, read on three objects.** $\varepsilon_{\mathrm{cls}}=(h/2\pi)/S$ is the
action in units of the quantum; read on a wavelength it is $\lambda_m/(2\pi L)$, the wavelength in units of the length;
read on a phase it is the phase's own angle per radian. Every page that used to print $h/2\pi\to0$, $\hbar\to0$ or
$h\to0$ for this corner now prints $\varepsilon_{\mathrm{cls}}\to0$, and the value of the constant stays $1/(2\pi)$
where it is spent (§*C*).

**The rewrite, measured.** Four hundred and forty-two sites in one hundred and thirty-three files — the two menus and
this note included:

| written before | written now | sites |
|---|---|---|
| $h/2\pi\to0$, $h/2\pi=0$, $\frac{h}{2\pi}\to0$, $\frac{h}{2\pi}=0$ | $\varepsilon_{\mathrm{cls}}\to0$, $\varepsilon_{\mathrm{cls}}=0$ | 237 |
| $\hbar\to0$, $\hbar=0$ | $\varepsilon_{\mathrm{cls}}\to0$, $\varepsilon_{\mathrm{cls}}=0$ | 11 |
| $h\to0$, $h\to0^{+}$ | $\varepsilon_{\mathrm{cls}}\to0$ | 120 |
| $\lim_{h\to0}$, $\big|_{h\to0}$ | $\lim_{\varepsilon_{\mathrm{cls}}\to0}$, $\big|_{\varepsilon_{\mathrm{cls}}\to0}$ | 5 |
| a table cell naming the coordinate "$h/2\pi$" | $\varepsilon_{\mathrm{cls}}$ | 21 |
| "sends $h/2\pi$ to zero", "the coordinate is $\hbar$", "Case $2$ is written $h\to0$" | "sends $\varepsilon_{\mathrm{cls}}$ to zero", or the sentence in words | 48 |

**Four things stay, and each is a rule.** (1) **A value is not a limit.** $\hbar=1/(2\pi)$ printed where it is spent —
a commutator's prefactor, an energy's $\frac{h}{4\pi}\omega$, the spin quantum — is class C's work and keeps its number.
(2) **A field is not the constant.** The informational sector's $h\to0_{\pm}$ in
[the-informational-sector](../articles_physics/the-informational-sector-in-the-primordial-model-the-grading-the-gelfand-route-and-the-three-densities.html)
is a component of a field, and it is the one `h→0` left in the physics corpus. (3) **A quotation is not a use.** Where the
page reports what another text writes — "Case $2$ is written as the constant sent to zero throughout the section, and this
corpus cannot perform that operation" — the notation is given in words, so that the sentence's own argument survives.
(4) **A name is not a number.** $\varepsilon_{\mathrm{cls}}$ is an index, not a fourth independent corner; the
[four-corners article](../articles_physics/four-corners-on-four-coordinates-the-only-category-without-a-composite.html)
prints it as the first coordinate and says the first and the third read one parameter.

**The check, one line.** `grep -rcE 'h/2\\pi\\to0|h/2\\pi=0|\\hbar\\to0|\\hbar=0'` over the two physics trees
returns zero on every line, and over `articles_internal/` it returns the runbook's own quotes. `h\to0` returns one hit,
the informational field above. The sweep cannot enforce this rule — $\varepsilon_{\mathrm{cls}}$ is not a unit and not an
$\hbar$ — which is why the classes moved when the sites went: the instrument saw the old writing as a value of the
constant and does not see the new one at all.


## The Velocity Corner Is $v$: $\beta = v/c$

**With $c=1$ the quotient prints a division by one, so the division goes.** The Planck velocity is
$l_P/t_P=1$, and the letter $v$ in this corpus is already the speed in units of it; $\beta=v/c$ **is** $v$, and
$(v/c)^{2}$ is $v^{2}$. The ruling deletes no symbol, only a division nobody performs: `$v/c\to0$` is `$v\to0$`, and the
menus already print the corners that way. Like the $\varepsilon_{\mathrm{cls}}$ pass this is invisible to the sweep —
`AUX = {"c"}` in `migration_sweep.py` makes $c$ a symbol the instrument does not count (§*F*) — so the instrument is a
`grep`, not the report.

**The rewrite, measured.** Six hundred and forty-seven tokens in one hundred and eighty-six files before the pass,
twelve after: **six hundred and thirty-five removed**, on six hundred and forty-four lines, each line checked for an
unchanged brace balance and an even `$` count. The forms:

| written before | written now | sites |
|---|---|---|
| `v/c` in prose, tables, headings and corner lists | `v` | 449 |
| `v/c^{2}`, the Thomas rate $\tfrac12 av/c^{2}$ | `v` | 15 |
| `\frac{v}{c}`, `\frac{\vec v}{c}`, `\frac{v_b}{c}` | `v`, $\vec v$, $v_b$ | 50 |
| `v_b/c`, `v_{\mathrm{rel}}/c`, `v_{\mathrm{frt}}/c`, `v_{b_i}/c` | the same letter without the divisor | 32 |
| `v_1v_2/c^{2}`, `v_bv/c^{2}`, `\frac{\vec v_1\cdot\vec v_2}{c^2}` (velocity addition) | `v_1v_2`, `v_bv`, $\vec v_1\cdot\vec v_2$ | 11 |
| `\lvert\vec v\rvert/c`, `\lvert\vec v_i\rvert/c` | `\lvert\vec v\rvert`, $\lvert\vec v_i\rvert$ | 6 |
| `v^{2}/c^{2}`, `v^{4}/c^{4}`, `v_a^{2}/c^{2}` — squared ratios, exponents equal | `v^{2}`, $v^{4}$, $v_a^{2}$ | 42 |
| `d(v/c)` | `dv` | 2 |

**Two things are held, and each is a reason.** (1) **A medium is not the vacuum.** Twenty tokens in fifteen files sit on
a line that names $\epsilon$, $\mu$ or a medium, where $c=1/\sqrt{\epsilon\mu}$ is the *material* speed and $v/c$ is a
local $\beta$ — the Lorentz-transformation page says so in words ("the rapidity and the boost biquaternion are **local**
quantities"). Collapsing those would delete the argument, so they wait for a ruling, and the sweep cannot see the
difference either way. (2) **A numerator that is not a speed** is not this queue: forty-three tokens in twenty-four files
carry $\lvert E\rvert/c$, $\lvert\vec p\rvert=\lvert E\rvert/c$, $\varepsilon/c^{2}$, $\varrho/c$,
$v_{\mathrm{vev}}/c$, $vL/c^{2}$, $\lvert\xi_{\mathrm{scl}}\rvert^{2}/c^{2}$. They are the same one substitution — put
$c=1$ into a formula — but they belong to the five-constants queue, not to the velocity corner.

**The check, one line.** `grep -rnoE 'v[A-Za-z0-9_{}^\\]*?/c[A-Za-z0-9_{}^\\]*'` over the two physics trees and
`articles_internal/` returns the sixty-three tokens above, the medium lines first. It returns nothing else, and the
sweep's own numbers do not move between the before and after of this pass — a $v/c$ can be removed from a page the
report calls clean, and a page can be called clean while printing it.


## The Four Deletions

**1. Per-unit symbols go.** $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$, $p_P$, $F_P$, $A_P$ from every display. The letter already is the number of them. $l_P^{2}\Box_\Phi\to\Box_\Phi$. $\dfrac{1}{l_P}\lambda\to\lambda$. $m/m_P\to m$.

**2. Denominators go.** Never write a quotient over a Planck unit. $m/m_P$, $E/E_P$, $r/l_P$, $Q/Q_P$ are wrong: they print the division the units already performed. Write $m$, $E$, $r$, $Q$.

**3. SI columns go.** A table column in kilograms, metres, seconds or $\mathrm{GeV}$ is converted cell by cell with the Core Operation, and the column header loses its unit.

**4. Unit words go.** "in kilograms", "a few metres", "electronvolts", "solar masses": converted the same way, and the word removed from the sentence.


## The Shapes a Unit Takes

**A token scan finds the first shape and misses the other five.** Look for all six, in this order.

| shape | looks like | where |
|---|---|---|
| a $\mathrm{...}$ token | $\mathrm{GeV}$, $\mathrm{kg}$, $\mathrm{m\,s^{-1}}$ | inside math, the obvious one |
| a bare unit after math | `$420$ MeV`, `$1.57\times10^{-27}$ kg` | 1541 occurrences, 323 files |
| a hybrid unit | `GeV$^{-2}$`, `m$^{-3}$`, `kg m$^{-1}$ s$^{-1}$` | 73 occurrences, 50 files |
| a unit word | "in kilograms", "a few metres", "electronvolts" | prose, no token present |
| a unit in a header or caption | `(GeV$^2$)`, "in $\mathrm{GeV^{2}}$" | table headers, captions, figure labels |
| a unit in a section heading | "The Bound: Two Hundred and Fifty Teraelectronvolts" | `six-leptoquarks-above-m-c`, §*The Bound* |

**And a seventh that carries no unit at all:** a per-unit symbol printed on an operator — $l_P^{2}\Box_\Phi$, $l_P^{4N}$, $l_P^{-2N}$. $l_P^{-2N}$ is a power of a conversion factor, not a number. It is the migration's own backlog left inside a display, and the sweep sees it only where the letter is printed.

**And an eighth that is not a unit: $\hbar$.** It survives every unit scan because it is a constant and not a dimension, and it is the largest class in the corpus (487 files). It is a shape of the migration in the same sense the per-unit symbols are — a quantity printed in the old alphabet.

**And a ninth that has no number at all: the unit named, not measured.** "The clock is $t'=r'_t/c$ *in seconds*",
"all four *in metres*", "a mass *in kilograms*". There is nothing to multiply; the fix is to name the new unit —
"in Planck times", "in Planck lengths" — or to drop the phrase, since the letter already carries the ratio.
Two pairs were of this kind (`central-forces-and-the-kepler-problem`, `curved-spacetime-and-the-biquaternion-framework`)
and both took the sentence, because a named Planck unit is the reader's first contact with the convention.

**A bare magnitude takes its unit from the nearest antecedent, and moves with it.** "Divergence at $17$" after
"the pole at $17\ \mathrm{GeV}$" is $17$ in GeV; when the antecedent is converted the bare one is converted with it
(`the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen`: "divergence at $5.56\times10^{-19}$", and the
two bare "$0.21$" cells for
$\Lambda_{\overline{\mathrm{MS}}}$). A sweep cannot see this; only the read does.

**A squared or cubed unit uses the squared or cubed entry**, not a multiplied row: $(3.267\,634\times10^{-20})^{2}=1.067\,744\times10^{-39}$ per $\mathrm{GeV^{2}}$.


## The Conversion Entries

The units article's entries, exact, and the only multipliers this work uses:

| unit | entry | unit | entry |
|---|---|---|---|
| $\mathrm{m}$ | $2.468\,312\times10^{34}$ | $\mathrm{J}$ | $2.039\,497\times10^{-10}$ |
| $\mathrm{s}$ | $7.399\,816\times10^{42}$ | $\mathrm{C}$ | $2.127\,073\times10^{17}$ |
| $\mathrm{kg}$ | $1.833\,009\times10^{7}$ | $\mathrm{GeV}$ | $3.267\,634\times10^{-20}$ |
| $\mathrm{K}$ | $2.815\,830\times10^{-33}$ | $\mathrm{TeV}$ | $3.267\,634\times10^{-17}$ |

**The scales, for a unit with no entry:**

| scale | value |
|---|---|
| $l_P$ | $4.051\,351\times10^{-35}\ \mathrm{m}$ |
| $t_P$ | $1.351\,385\times10^{-43}\ \mathrm{s}$ |
| $m_P$ | $5.455\,512\times10^{-8}\ \mathrm{kg}$ |
| $E_P$ | $4.903\,170\times10^{9}\ \mathrm{J}=3.060\,318\times10^{19}\ \mathrm{GeV}$ |
| $T_P$ | $3.551\,351\times10^{32}\ \mathrm{K}$ |
| $q_P$ | $4.701\,297\times10^{-18}\ \mathrm{C}$ |
| $p_P$ | $16.355\,21\ \mathrm{kg\,m\,s^{-1}}$ |
| $F_P$ | $1.210\,256\times10^{44}\ \mathrm{N}$ |
| $A_P$ | $3.478\,873\times10^{18}\ \mathrm{Wb\,m^{-1}}$ |
| $B_P$ | $8.586\,946\times10^{52}\ \mathrm T$ |
| $E_P^{\mathrm{field}}$ | $2.574\,302\times10^{61}\ \mathrm{V\,m^{-1}}$ |

**The field unit is derived, and it is the one entry the note lacked until the twenty-eighth session.** A field is a
force per charge, so $E_P^{\mathrm{field}}=F_P/q_P=2.574\,302\times10^{61}\ \mathrm{V\,m^{-1}}$ and
$B_P=A_P/l_P=F_P/(q_Pc)=8.586\,946\times10^{52}\ \mathrm T$; the two agree with $E_P^{\mathrm{field}}=cB_P$, which is
the same statement as $c=1$. The entries are $\mathrm T=1.164\,547\times10^{-53}$ and
$\mathrm{V\,m^{-1}}=3.884\,376\times10^{-62}$, and **with $c=1$ a magnetic and an electric field convert to the same
number**: the Euler–Heisenberg page's $B_{\mathrm c}=4.4\times10^{9}\ \mathrm T$ is $5.12\times10^{-44}$ and its
$E_{\mathrm c}=cB_{\mathrm c}$ is the same number, while its printed $1.3\times10^{18}\ \mathrm{V\,m^{-1}}$ would
convert to $5.05\times10^{-44}$ — the two disagree at the second digit because the page rounded $cB_{\mathrm c}$ to
$1.3$, and the conversion follows the page's own equality rather than its rounding.

**$\mathrm{MeV}$ is $3.267\,634\times10^{-23}$, $\mathrm{keV}$ is $3.267\,634\times10^{-26}$, $\mathrm{eV}$ is $3.267\,634\times10^{-29}$.** Never divide by a remembered number; multiply the $\mathrm{GeV}$ entry by the power of ten.

**An inverse length is not the reciprocal of the energy entry.** The wave number is one full turn times the mass (the authority's $\kappa_m$ row), so $1\ \mathrm{GeV}^{-1}=4.8706\times10^{18}$, **not** $1/(3.267\,634\times10^{-20})=3.06\times10^{19}$. Inverting the entry is wrong by $2\pi$ on every length, wave number, fermi and momentum transfer. Check against the imported number: $1\ \mathrm{GeV}^{-1}=0.1973\ \mathrm{fm}=0.1973\times2.468\,312\times10^{19}$.

**A rate takes the reciprocal of the time entry.** $1\ \mathrm{s^{-1}}=1/t_P=1.351\,385\times10^{-43}$, while the table's $7.399\,816\times10^{42}$ is for a *duration*. `exercise-the-thomas-precession` is the case: $0.6\ \mathrm{s^{-1}}\to8.11\times10^{-44}$, and the page's own product $0.694\,444\times8.108\times10^{-44}=5.63\times10^{-44}$ is the check on the direction.

**$E_P=3.060\times10^{19}\ \mathrm{GeV}$, not $1.22\times10^{19}$.** The second is the reduced Planck mass, built on $\hbar$; this corpus is built on $h$, so its Planck energy is $\sqrt{2\pi}$ times larger. A page that cites $1.22\times10^{19}$ as a cutoff converts faithfully to $0.3987$ and keeps its meaning.

**$\epsilon_0=1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$ is unrationalized** — $4\pi$ times the SI value.

**Significant figures.** Three in a table, the source's count in prose. $1\ \mathrm{TeV}\to3.3\times10^{-17}$ in prose, $3.268\times10^{-17}$ in a table.

**One script, so no number is typed:**

```python
import math
c, h, G, kB = 299_792_458.0, 6.626_070_15e-34, 6.674_30e-11, 1.380_649e-23
eps0, eV = 1.112_650e-10, 1.602_176_634e-19
lP = math.sqrt(h*G/c**3); tP = lP/c; mP = math.sqrt(h*c/G)
EP = mP*c*c; TP = EP/kB; qP = math.sqrt(eps0*h*c)

def n(v, unit): return v / {"m":lP, "s":tP, "kg":mP, "J":EP, "K":TP, "C":qP}[unit]
def e(v, unit="GeV"):
    return v * {"eV":1.0, "keV":1e3, "MeV":1e6, "GeV":1e9, "TeV":1e12}[unit] * eV / EP

print(f"0.5 m {n(0.5,'m'):.6e}   1.78e-24 kg {n(1.78e-24,'kg'):.6e}")
print(f"6.2 TeV {e(6.2,'TeV'):.6e}   246 GeV {e(246):.6e}   300 K {n(300,'K'):.6e}")
print(f"E_P {EP/eV/1e9:.4e} GeV   1 TeV {e(1,'TeV'):.6e}")
```


## The Sentence, Once

**The first time the convention is used in an article, write this sentence.** No migration is complete without it, and it is written once:

> We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Where it goes.** At the first display or table in which a number of Planck units appears — where a reader first needs to know what the numbers count. Not at the article's head.

**How it varies.** The five clauses are fixed; only the voice may change. Do not add examples to it, do not append the scales, and do not repeat it.

**An article with no dimensional quantity takes no sentence.** The trigger is the first number of Planck units, not the first word of the file. **A mirror can be that article while its full version is not**: the simplified text often drops the only display that carried a number, and then it takes no sentence — `the-glauber-gluon` and `the-wilson-line-as-the-eikonal` are both that case.

**A residual is not a number of Planck units**, and neither is a cell in a table whose header names a *residual*
column: `structure-SU2-worked-cases` prints $3\times10^{-18}$ as a round-off under `| check | residual |`, and takes
no sentence. The same holds for a number preceded by "to", or on a line naming a discrepancy, a match, a tolerance
or an agreement.


## Three Worked Cases

**A table.** $\Lambda=1\ \mathrm{TeV}$, $\Lambda^{2}=1.00\times10^{6}\ \mathrm{GeV^{2}}$, $\delta m_H^{2}=1.58\times10^{4}\ \mathrm{GeV^{2}}$:

| | $\Lambda$ | $\Lambda^{2}$ | $\delta m_H^{2}$ |
|---|---|---|---|
| | $3.268\times10^{-17}$ | $1.068\times10^{-33}$ | $1.687\times10^{-35}$ |

A squared unit uses the square of the entry: $(3.267\,634\times10^{-20})^{2}=1.067\,744\times10^{-39}$ per $\mathrm{GeV^{2}}$. The caption says "in Planck units" once; the headers carry the letter only.

**A display.** $\delta m_H^{2}=\dfrac{2.489}{16\pi^{2}}\Lambda^{2}$ is untouched — $\Lambda$ is already a number. A display holding a unit, a constant or a per-unit symbol is rewritten whole, both sides in the same pass, or neither.

**A sentence.** "New physics at $1\ \mathrm{TeV}$ costs nothing" becomes:

> We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. New physics at $3.268\times10^{-17}$, in Planck units, costs nothing.

Name the dimension once where a reader first meets a number; do not repeat it in every sentence, and never write the quotient.


## What Is Left Alone

**Dimensionless things.** $\alpha$, $m_e/m_p$, an angle, a $g$ factor, an efficiency, a cross-section ratio — and $\beta=v/c$, which **does not stay as a quotient**. The Planck velocity is $l_P/t_P=c_0$, so `v` in these units already stands for $v/c_0=v$: printing $v/c$ prints $(v/c)/1$, the division the units have performed, exactly as $m/m_P$ would. $\beta=v/c\to\beta=v$, and $v/c\to v$ in every form the corpus prints it ($v/c\to0\to v\to0$, the header $\langle v\rangle/c\to\langle v\rangle$, $\omega=cp\to\omega=p$). **The one exception is a named material speed**: where the page sets $c=1/\sqrt{\epsilon\mu}$ for a medium, $c$ is a number that is not $1$ and $v/c$ is a genuine ratio of two different speeds; it survives there and only there, and the page must say which $c$ it means.

**References, titles, quotations, links, the argument, the order, the conclusions.** The article reads as it did. The migration changes what is printed, never what is claimed.


## One letter, six jobs, decided per site

**The letter $c$ has six jobs in this corpus, and the page is decided site by site, not shape by shape.** The table is
the verdict list every read since 2026-12-07 has used, and it is a list of verdicts, not a substitution rule.

| job | shape on these pages | verdict |
|---|---|---|
| the kinetic speed | `m c`, `m c^{2}`, `p^{2}c^{2}+m^{2}c^{4}` | deleted; the mass survives |
| the time coordinate | `r'_{t}=c t'`, `c\tau`, `\partial_{ct}` | `t'`, `\tau`, `\partial_{t}` |
| the divisor | `E/c`, `\omega/c`, `\rho/(m c^{2})`, `Q/c` | the numerator alone |
| the potential's prefactor | `c^{2}a`, `-c^{2}`, `\kappa=8\pi G/c^{4}` | `a`, `-1`, `8\pi G` |
| the medium speed | `1/\sqrt{\epsilon\mu}`, a sound speed | kept, and the page is `medium` |
| a name | `\check c`, `c_5`, `c^{(5)}`, `$c$-number`, the coefficient `c`, `N_c`, the spin `s` | untouched |


## The Unit of Each Object

**The authority's table, one row per object, and the dimension of a field is read from its kinetic term.**

| object | unit | object | unit |
|---|---|---|---|
| position | $l_P$ | energy | $E_P$ |
| time | $t_P$ | temperature | $T_P$ |
| mass | $m_P$ | charge | $q_P$ |
| momentum | $p_P$ | wave number, gradient | $1/l_P$ |
| action, spin | $h$ | curvature, Laplacian | $1/l_P^{2}$ |
| force | $F_P$ | four-volume | $l_P^{4}$ |
| power | $E_P/t_P$ | scalar field | $1/l_P$ |
| velocity | $c$ | spinor field | $l_P^{-3/2}$ |

**A field's dimension comes from its kinetic term.** $\int d^{4}r\,\partial\Xi\,\partial\Xi$ dimensionless gives $[\Xi]=\mathrm{L}^{-1}$; a spinor gives $\mathrm{L}^{-3/2}$. A field entering linearly cancels every scale. **No kinetic term and no stated dimension: stop and record it.**

**The dispersion box takes a wave number, not a mass.** In $(\Box_\Phi-\kappa_m^{2})\Xi=0$, $\kappa_m$ is an angular wave number in Planck units, one full turn times the mass. Do not write $(\Box_\Phi-m^{2})\Xi$.


## Per-Article Steps

1. Read both files: `articles_physics/<slug>.md` and `articles_physics_simplified/<slug>_simplified.md`.
2. List every quantity that carries a unit, and convert it with the script. Keep the list — it is the commit message.
3. Replace each of them in place with its number. Replace the five constants by $1$. Dimension both sides of every rewritten display.
4. Put the sentence of §*The Sentence, Once* at the first number of Planck units.
5. Delete the per-unit symbols and the quotients; convert the tables and drop the unit from the headers.
6. Write the simplified mirror from its own sentences, sentence included.
7. Sweep, then commit.


## Check

**The two commands a page must pass, and what their output means.**

```
python3 articles_internal/migration_sweep.py articles_physics/<slug>.md \
    articles_physics_simplified/<slug>_simplified.md
node /tmp/ktx/check2.js articles_physics/<slug>.md
```

Zero hard hits in both files, `checked N spans, 0 failed` in both. The sweep takes `--all` (whole scope), `--json <path>` (the audit trail), `--strict` (review hits count as failures) and `--scope` (the file list it would read).

**Twelve fields, not five.** A file's counter prints, in this order: `token`, `bare`, `hybrid`, `word`, `header`, `symbol`, `quotient`, `hbar`, `action`, `mixed`, `angle`, `empty`, and then the sentence. A clean file reads `0 0 0 0 0 0 0 0 0 0 0 0`; anything else is read, not accepted, and the `TOTAL` row adds `markup`. Three of the fields are **never a gate**: `mixed` is a net for a bare magnitude in dense prose (609 lines today, every one read and none a unit), `angle` reports `rad` and `sr`, which label a pure number and are kept (77 today), and `empty` reports a `\frac` an edit emptied (0 today). A gate that counted them would fail two thirds of the corpus for being correct.

**The sentence is checked against the file, not the pair.** A mirror that carries no dimensional quantity reports `sentence: absent` and passes.

**The sweep cannot see** a per-unit symbol bound to an operator in a way the pattern misses, a column headed "length in metres" with the numbers already converted, a number whose dimension is named nowhere, a wrong Planck energy, or a wrong turn of $2\pi$ in a wave number. Those are found by reading the article's symbol table against the object table above.

**Read the finished article once, as a reader.** Is every quantity a number? Does the first number of Planck units have the sentence? Does any sentence still say metres, seconds, kilograms, electronvolts?


## Calibration

The sweep is only worth the gate if it is quiet on finished files and loud on broken ones. Both directions have to be tested whenever a detector is touched, and the collisions below have each already been mistaken for a hit — do not "fix" them back in.

**Fixtures that must fail, and the counts they returned when they still carried the shape.** Every page in this
table has since been migrated and now passes, so **the table is a baseline, not a test to run**: re-running it today
returns zeros. Calibrating a new or changed detector therefore needs fixtures cut by hand (they are not in the
repository, and they do not survive a reboot), or the detector is tested against a page whose answer is known and the
result written here.

| shape | article | count it returned, before conversion |
|---|---|---|
| token | [the-three-wavenumbers-of-a-particle](../articles_physics/the-three-wavenumbers-of-a-particle.html) | 222 |
| bare | [the-lamb-shift-in-three-terms](../articles_physics/the-lamb-shift-in-three-terms-uehling-minus-three-point-six-four-eight-seven-times-ten-to-the-minus-thirty-six-vertex-plus-one-point-three-seven-four-four-times-ten-to-the-minus-thirty-four-and-the-sign-of-the-total.html) | 53 |
| hybrid | [fermi-s-constant](../articles_physics/fermi-s-constant-the-dimension-six-coefficient-that-became-a-parameter.html) | 13 |
| word | [the-local-complex-structure-and-the-speed-of-light](../articles_physics/the-local-complex-structure-and-the-speed-of-light.html) | 24 |
| header | [asymptotic-freedom-and-the-running-of-the-strong-coupling](../articles_physics/asymptotic-freedom-and-the-running-of-the-strong-coupling.html) | 3 |
| symbol and quotient | [black-hole-thermodynamics](../articles_physics/black-hole-thermodynamics-in-biquaternionic-form.html) | 22 and 6 |
| $\hbar$ | [the-density-that-does-not-know-h](../articles_physics/the-density-that-does-not-know-h-where-the-quantum-number-enters-a-free-theory.html) | 94 |

**Pairs that must pass:** the five pairs committed on 2026-12-06, listed in the history file. **The four synthetic fixtures the detectors were calibrated on live in `/tmp/fixtures/` and in no repository** — they were re-cut by hand each time a pattern changed, and they will not survive a reboot. Any shape added above needs its exemplar row here before the change is trusted.

**Collisions that are not hits.**

| form | is | rule |
|---|---|---|
| `\text{C}`, `K_{\mathrm{K}}`, `K_{\mathrm{ret}}` | the Coulomb channel, the Keldysh kernel | a single letter in `\text` or in a subscript is a label |
| `\beta(g)`, "kind (c)" | a function argument, an enumeration label | a parenthesised unit takes two characters or more |
| `\mathrm{SU}(3)`, `\mathrm{U}(1)_{\mathrm{em}}` | a group | a model name is not a unit |
| `\mathrm{h.c.}` | hermitian conjugate | not an hour |
| "Gauss law" | a person | the word list carries no eponyms |
| "### 3. Second result" | an ordinal | a capitalised word in a heading is not a duration |
| "a second", "a fermi" | an article, a name | a unit word needs a number or a preposition |

**Hits that look like collisions and are not.** "Two Hundred and Fifty Teraelectronvolts" in a heading is a real unit in a real article; "at a GeV" ×7 in `the-trace-anomaly` were seven real conversions the first version of the sweep could not see, because the eV family in prose was not in its word list.


## Done Means

**A file is migrated when every line below holds. Any one failing means it is not.**

- No $\mathrm{...}$ unit token, no bare unit after math, no hybrid unit, no unit word, no unit in a header, caption or section heading.
- No $\hbar$, and no $h/2\pi$ left unfolded: $\hbar$ reads $1/2\pi$ where it stands alone, and the turn is cancelled where it is printed beside one.
- No limit written as a value of the constant: the classical limit is $\varepsilon_{\mathrm{cls}}\to0$, and a sentence that varies the constant is written in words (§*A Limit Is a Ratio*).
- No $v/c$: the Planck velocity is $c=1$, so the velocity corner prints $v$ (§*The Velocity Corner Is $v$*).
- No per-unit symbol in a display: no $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$, $p_P$, $F_P$, $A_P$.
- No quotient over a Planck unit: no $m/m_P$, $E/E_P$, $r/l_P$, $Q/Q_P$.
- Every quantity is a number; every rewritten display dimensions on both sides.
- The sentence appears once, at the first number of Planck units, and nowhere else — or the article carries no dimensional quantity and takes none.
- Both files of the pair, one commit, sweep `CLEAN` on each separately, KaTeX $0$ failed.

**A file that fails one of these is not migrated, whatever else was done to it.** The remaining shape is named in the report and left for the next pass; it is never left unnamed.

**An internal file has no pair.** Six of the seven apply as written; the seventh becomes "the one file, one commit, sweep
`CLEAN` on it, KaTeX $0$". Nothing else changes — the sentence is still placed once at the first number of Planck units,
and a note with no dimensional quantity still takes none.


## Commit

One article pair per commit; one internal file per commit, the same message with the pair's
second half dropped.

```
Migrate <slug> to original Planck ratios

<one sentence: what the article argued in units and now argues in numbers.>

Units converted: <n>.  Constants replaced: <list>.  Sentence placed: <§>.
Sweep: 0 0 0 0 0.  KaTeX N/0.  Blocked: <what|none>.

Values replaced (audit trail, not published):
  1 TeV -> 3.267 634e-17      0.5 m -> 1.234 156e34
  1.00e6 GeV^2 -> 1.067 7e-33  1.78e-24 kg -> 3.262 8e-17
```

**Report** one file per article at `articles_internal/migration-reports/<slug>.md`: the value list, the sweep output,
the collisions, the blocks. The commit carries the two article files — or the one internal file — and nothing else.

**The reports and the sweep are not in history.** `.gitignore` line 20 excludes `articles_internal/`; this note,
`migration_gate.py` and `migration_sweep.py` are tracked only because they were force-added, and
`migration-reports/` is not. A report that exists on one disk is not an audit trail — `git add -f` the sweep, or accept
that the gate cannot be reproduced from the repository. **Corrected 2026-12-06:** `migration_sweep.py` *is* tracked and
its edits do go into a commit with `git add -f`; the earlier claim that its changes "are not captured by `git add -A`"
is right about `-A` and wrong about the file, because a tracked file ignores `.gitignore`. Only *new* files under
`articles_internal/` are invisible to `-A`.


## Three pairs that are not migration work

**Closed by the conversion of 2026-12-07, and left standing as the record of how the rule was decided.** All six files
pass the sweep today; the theses were rewritten rather than dropped — the primordial page now says in §*Conventions*
that the unit speed and the constant of action are one, and its dimensional check survives because the extra $L/T$ is
the unit velocity. **What is open is not the instrument but the author's assent to the rewrite**, and it is the one
item in this file no agent may close by editing.

**The three physics pairs were pages whose subject is the constant**, and reading them settles that a page whose
thesis *is* the constant cannot be migrated without replacing the thesis:

- **the-complete-action-of-the-primordial-model** (2 files). Its §*Conventions* states the opposite of the migration's
  premise: *"Time, length and mass are kept as three separate dimensions ... and neither $c$ nor $h$ is set to one: a
  shortcut that puts $h$ at $2\pi$ beside $c$ at one is not allowed in this corpus, and a dimension check made with it
  would be checking the shortcut rather than the density."* The article is an argument that the dimensional check must
  be made with the constants **kept**; §2 is that check, 21 $\hbar$ hits and 17 action hits. Under $h=c=1$ the section
  is not a check but a tautology. **This is a contradiction with the units article and it is reported, not resolved.**
- **the-density-that-does-not-know-h** (2 files). Its thesis is *"$\hbar$ is the unit in which the action is counted,
  not a quantity in the action"*, and 93 $\hbar$ hits are the argument. In Planck units the thesis is the definition of
  the unit, so the page needs a new thesis — the one the migration supplies is one sentence long.
- **the-three-wavenumbers-of-a-particle** (2 files). Its thesis is $\nu=p/h$ with the division *load-bearing*: *"the
  division by $h$ is what leaves the count of waves"*, *"why $h$ and not $h/2\pi$"*. Under $h=c=1$ the three wave
  numbers are $p$, $m$, $E$ — one number, not three — and the page's 221 token hits are its tables of $\mathrm{eV}$,
  $\mathrm{K}$ and $\mathrm{kg}$ values. It is the corpus's best candidate for a Planck-units article and it cannot be
  made one by substitution.

**These six files need the author's decision, and the decision is one of three:** rewrite the thesis; keep the page as
an explicitly-marked SI appendix and exclude it by name as §*G* excludes the units article; or fold it into the page
that replaces it. No agent should choose among those three by editing.


## The naming: $c_0$ is the vacuum speed, and being $1$ it is almost never printed

Two schemes were coexisting in the corpus, and they contradicted each other. *Reserved Letters Conventions* said
"the glyph $c$ is the speed of light and nothing else", with $c_{\mathrm{loc}}$ for a local value. The
electromagnetism-in-media family said "$c$ is the speed in the medium, $c=1/\sqrt{\epsilon\mu}$; $c_0$ is the vacuum
value". Both cannot stand. **The second is adopted**, and the first is amended:

| glyph | what it names | value | where it may be printed |
|---|---|---|---|
| $c_0$ | the speed of light in vacuum | $1$ | only where the constant set is declared, and in a clause that defines the ratio $n=c_0/c$. **Never as a factor in an equation.** |
| $c$ | the speed in the medium the formula is written in, $c=c_0/n=1/\sqrt{\epsilon\mu}$ | $1$ in vacuum, otherwise $<1$ | wherever the letter is a speed. In vacuum it is deleted, not printed |
| $c_{\mathrm{loc}}$ | retired. The bare $c$ already is the local value, written $c(\vec r)$ where the medium varies | — | nowhere. 39 sites in four pages renamed |

**Why $c_0$ and not $c=1$.** Three reasons, in order of weight.

1. **Bare $c$ is loaded.** In this corpus $c$ is also a coefficient ($c=49/30$), a central charge, a colour index, a
   component $A^{c}$, a coordinate $(a,b,c)$, and it sits inside every `h.c.`. A page that declares "the speed is $c$"
   is read against six other meanings; $c_0$ is read against none.
2. **The unit is the vacuum value.** The Planck velocity is $l_P/t_P=c_0$. The constant that fixes the unit is the
   vacuum one, and the medium speed is then a ratio to the unit, $c/c_0=1/n$ — which is how the media family already
   writes it. Naming the vacuum value $c$ makes the unit and the ratio the same glyph.
3. **A $1$ is not a factor.** With $c_0=1$, every $c_0$ inside an equation can be deleted. So the correct count of
   $c_0$ is not "small" but **declarative**: the units article, the reserved-letters article, and the one clause of a
   medium page that defines the refractive index. **A $c_0$ inside a formula is a defect of the same kind as a $c$
   inside one**, and the sweep's `c2`/`quo` shapes catch neither.

**What was done this pass.**

| page pair | edit |
|---|---|
| `physics-units-and-the-original-planck-units` (+ mirror) | 45 + 14 sites: every `$c$` of the constant is $c_0$, including the glued forms `m_Pc`, `hc`, `l_Pc^{2}`, `mc^{2}`, `\nu_m=mc/h`; the symbol column of the constants table is $c_0$; one sentence added: "The speed in the set is the vacuum value and is written $c_0$; a speed in a medium is $c=c_0/n$, the only $c$ an equation carries, and because $c_0=1$ the letter $c_0$ is named here and never printed in a formula." |
| `reserved-letters-conventions` (+ mirror) | the section is now *Speed of Light: $c_0$*; the glyph paragraph states $c_0=1$ and that bare $c$ is the medium value; the table row and the two glyph lists say $c_0$; $c_{\mathrm{loc}}$ is gone from the vocabulary |
| `flrw-in-the-frame-route`, `cosmology-in-the-biquaternion-framework…` (+ mirrors) | 39 `c_{\mathrm{loc}}` sites renamed to bare `c`; the display clause `c_{\mathrm{loc}}=c` became nothing, since `c=c` is not a statement |

**The vacuous identity, and the one page that is written in SI.** Four pages of the medium family opened with
"$c_0$ is the vacuum speed of light, $c_0 = 1/\sqrt{\epsilon_0\mu_0}$". With $\epsilon_0=\mu_0=1$ that reads
$c_0=1/1$: it is the SI identity carried into a unit system that has already set both roots to one, and it prints the
number it is supposed to define. All four now read $c_0=1$.

**And the trap beside it: $\epsilon$ and $\mu$ without a subscript are not "relative" anything.** The first repair
said "with $\epsilon_0=\mu_0=1$ so that $\epsilon$ and $\mu$ are relative", which is wrong twice over. It is wrong
because "relative permittivity" is an SI doublet — $\epsilon_{r}=\epsilon/\epsilon_0$ — and this corpus has no
doublet: there is one permittivity, and it is a **ratio to its Planck unit** $\epsilon_{0P}=q_P^{2}/(hc_0)$, exactly as
a length is a ratio to $l_P$ (§*The Unit of Each Object*). It is wrong again because the phrase smuggles a division
back in under a new name, which is the whole thing the migration deletes. The correct sentence is: *the permittivity and
the permeability are ratios to their Planck units, so they are pure numbers; in vacuum both are $1$*, and
$c=1/\sqrt{\epsilon\mu}$ is then a number. **No page may print `relative` as a qualifier on a permittivity, a
permeability or a speed.**
The fifth page of the family, `electromagnetism-in-media-the-local-complex-structure-at-work`, is different in kind:
it quoted $Z_0=\sqrt{\mu_0/\epsilon_0}\approx376.73\ \Omega$ and wrote $n=\sqrt{\epsilon\mu/\epsilon_0\mu_0}$, both
of which are SI. **Converted on this pass.** The page now reads: vacuum is $\epsilon=\mu=1$, $c=1$, $Z=1$; the
refractive index is $n=1/c=\sqrt{\epsilon\mu}$; the group velocity is $1/(n+\omega\,dn/d\omega)$; the reference values
of the carrier normalisation are $\epsilon_\star=\mu_\star=1$ and $Z_\star=1$, and the sentence that said the
normalisation "keeps every quantity in integer SI units" is replaced, because in these units every quantity is a ratio
already and the carrier is a convenience, not a dimensional repair. The symbol table's $\epsilon_0,\mu_0$ row is gone,
$c_0=1/\sqrt{\epsilon_0\mu_0}$ is gone, and the vacuum limit is $c\to1$, $Z\to1$. Two phrases of the page's own
dimension bookkeeping survive unchanged — the homogeneity sentence at the carrier discussion, which is about
integer powers and prints no unit — and they are the only ones.

**A symbol with no row is a symbol the page does not own.** `common-elements-conventions` catalogued $\mu$ and never
$\epsilon$, on the page every medium article reads first. Both now sit in one row, with the statement that each is a
ratio to its Planck unit and each is $1$ in vacuum. The same pass converted the rows whose $c$ is a unit conversion of
a **material-sector** quantity: $\tilde P_\Phi$, $\tilde Q_\Phi$, $\tilde\Upsilon_\Phi$, $\tilde V_\Phi$, the
mass-shell operator and the spin operators now read $p'_t=E$, $\langle\tilde P_\Phi\rangle_{\natural}=-m^2$,
$v'_t=\gamma$, $\langle\tilde V_\Phi\rangle_{\natural}=-1$, $\nu_m=m$, $s=m/(4\pi\nu_m)$. The numerals did not
move: with $m_{P}=\sqrt{2\pi}$-scaled, $1/m_e=5.989\times10^{22}$ and its radian $9.532\times10^{21}$ either way.


## The field strength is a medium object, and its $c$ is not a defect

This was queued as the "field-strength block" — 291 $c\vec B$ sites in 52 files, with 44 of them printing
$i\vec E-c\vec B$ — and queued as *work*. It is not work. The chain settles it:

$$\tilde F=i\vec E-c\vec B,\qquad \vec B=\mu\vec H,\qquad c=1/\sqrt{\epsilon\mu},\qquad Z=\sqrt{\mu/\epsilon}=c\mu ,$$

so $c\vec B=c\mu\vec H=Z\vec H$, and the magnetic half lands in the unit of $\vec E$ only **because** $c$ is there.
The energy density confirms the reading: $W=\frac{\epsilon}{2}\|\tilde F\|^{2}=\tfrac12(\epsilon\vec E^{2}+\mu\vec H^{2})$
holds with $\|\tilde F\|^{2}=\vec E^{2}+c^{2}\vec B^{2}$, and fails without the $c$. $c$ in the field strength is the
medium speed, which is exactly what bare $c$ is licensed to be. **Those 291 sites are correct as they stand, and the
queue item was false work.** The defect was the sentence on the field-strength page that called the field medium-free;
that sentence is gone, and the paragraph now states the chain above and its vacuum limit.

**The vacuum case is a different page, and it was a defect.** $c=1$ makes $\tilde F=i\vec E-\vec B$ and
$\vec N=\vec E+i\vec B$. `the-photon-in-biquaternionic-form` declares the free field ($\epsilon=\epsilon_0$,
$\mu=\mu_0$) and printed the medium form in all nine places; it now prints the vacuum form throughout, with the Hodge
map $\star(\vec E,\vec B)=(\vec B,-\vec E)$ and $\vec B=\vec u_\Phi\times\vec E$. Its twin follows. The rule for the
rest of the family: **a page that sets $\epsilon=\mu=1$ prints the $c$-free form; a page that carries $\epsilon$, $\mu$
prints $c$ and is right.**


## `\epsilon_r` and `\mu_r` are the relative doublet, and it is now retired

Eight files still printed $\epsilon_r=\mu_r=1$ for the vacuum, $N^{2}=\mu_r\epsilon_r$ for the refractive index, and
$\epsilon_r=-1$ for the plasma point. There is no relative permittivity in this corpus, so the subscript named nothing.
All are now $\epsilon$ and $\mu$: the four "vacuum, $\epsilon_r=\mu_r=1$" declarations read "vacuum, $\epsilon=\mu=1$",
the index is $N^{2}=\mu\epsilon$, and the plasma point is $\epsilon=-1$. The Kramers–Kronig pair on the media page used
$\mathrm r$ and $\mathrm i$ for *real* and *imaginary*; since $\mathrm r$ now reads *relative* and means nothing, those
subscripts are written as $\operatorname{Re}\epsilon$ and $\operatorname{Im}\epsilon$.

**Two $\varepsilon_r$ that look like the doublet and are not.** The Hawking-radiation pair prints
$\varepsilon_{r'_t}\varepsilon_r$ and $\varepsilon_r\varepsilon_{r'_t}$: those are metric components on the
$(r'_t,r)$ chart, not permittivities, and they stay.

**The declaration sentence tells you which queue a page is in — that is the useful part.** Sixteen published pages
still open by declaring what bare $c$ means, and the declaration is the test:

- **a page with a medium** ($\epsilon$, $\mu$, $n$, $Z$) declares $c$ as the medium speed and is *correct as it
  stands*; its job is to delete the $c_0$ from its own equations, because $c_0=1$ (media family: `electromagnetism-in-media…`,
  `maxwells-equations-in-the-biquaternionic-formulation`, `exercise-plane-wave-propagation-in-a-medium`, `velocity-space…`);
- **a page with no medium** declares $c_0$, and any bare $c$ in its formulas is residue of the next subsection;
- **a page whose subject is a constant** declares the set once and is the units article.

**The reading.**

| reading | today | target |
|---|---|---|
| $c_0$ sites outside the two declaration pairs | 190 in 52 physics files, 79 of them in four pages | **≤ 10, all declarative** |
| `c_{\mathrm{loc}}` sites | 0 | 0 |
| pages declaring bare $c$ the speed of light | 16, four of them medium pages that are right | **the three that need one** |
| the units pair carrying `$c$` for the constant | 0 | 0 |


## E. The constant is the claim — no exemption, the constant is $1$

**$c=G=h=k_B=\epsilon_0=1$. That is the whole of it.** A page whose *question* is whether a constant is a scale is not
set aside; it is migrated, and the question is answered by the rewrite rather than left standing. Two pages look like
exceptions and are not:

| file | class | before | after |
|---|---|---|---|
| `the-local-thermal-structure-kb-as-the-scale-of-imaginary-time` | B ($\hbar$ 11, tokens 3) | "is $k_B$ a scale of the same kind as $c$?"; $\beta=h/(2\pi k_BT)$ | $k_B=1$, $c=1$; $\beta=1/(2\pi T)$. Both are $1$; what the page proves is that the imaginary direction is the algebra's fixed one and the circumference is $1/(2\pi T)$ |
| `the-thermal-circle-inverse-temperature-is-an-inverse-time` | C ($\hbar$ 12, no token) | $\beta=h/(2\pi k_BT)$ sets the circle | $\beta=1/(2\pi T)$, still an inverse energy, still a circle |

**What the migration owes these pages is one sentence, not one exception.** Where a display said "and $k_B$ is a free
scale", it now says what the number is: $1$, with the period $1/(2\pi T)$ carrying the physics. Nothing is deleted that
the page needed; the constant was a placeholder for the period and the period is still printed.

**The test:** after the rewrite, is every claim still a claim about a ratio? A sentence that said only "the constant
could have been otherwise" is removed — it is false in these units, and leaving it is the one way to fail the migration.
A page that argued the constant *anchors* a direction keeps the argument, with the anchor at $1$.


## G. Out of scope, fixed

[Physics Units and the Original Planck Units](../articles_physics/physics-units-and-the-original-planck-units.html) —
its SI values are the definitions — **and its `_simplified` mirror**, which is the same text simplified; both are now
excluded by name in `EXCLUDED_NAME`, which is why the file count is 2225 and not 2226. `articles_external/`,
`articles_internal/archives/`, `articles_internal/audits/`. Every `migration-*.md`. `migration_sweep.py` and
`migration-reports/` are tooling, not corpus, and are not tracked (`.gitignore` line 20); this note is tracked only
because it was force-added. A report that exists on one disk is not an audit trail.

**Corrected after the tenth pass (2026-12-08): the archives and the audits are in scope.** That pass withdrew the
directory exclusion; `articles_internal/archives/` (610 pages) and `articles_internal/audits/` (61) are read by every
instrument now. The scope today is `articles_physics/`, `articles_physics_simplified/` and `articles_internal/**`,
minus the authority pair, minus `migration-reports/`, minus every `migration-*.md`: **2 934 files**, not 2 225. The
count in the paragraph above is the scope as it stood at the ninth pass. `migration_sweep.py` **is** tracked (see
§*Commit*); what is not tracked is `migration-reports/` and any *new* file under `articles_internal/`.


## The constant the census could not see: `G`, 1 site to 143

**`G` stays, and the corpus itself gives the three reasons.** The 143 below is the tree of 2026-12-06; re-measured
2026-12-08 it reads **140 sites**, and still none of them is a conversion.

`migration_constants_scan.py` reported `G` = **1** for the whole tree, and the fifth pass recorded "`G` 16, untouched"
before that. Both numbers were produced by a pattern that never matched a site:

```
(?:8|16)\s*\\pi\s*\\,?\s*G        the `\\,?` requires a literal backslash and an optional comma
```

`16\pi G` and `8\pi G` — the entire gravitational normalization of the corpus — have a space or nothing between `\pi`
and `G`, so the pattern failed on every one of them, and the census counted only the rarer `G/c`, `G\rho` and
`\frac{G}{n}` shapes. Corrected to `(?:\\,)?`, the same run reads **143 sites in 37 pages**: `1/16\pi G` in the
Einstein–Hilbert action, `1/8\pi G` in the Gibbons–Hawking–York term, `8\pi G T_{\imath\jmath}` in the field equation.

**They are not a queue, and the first reading of them as one was wrong.** A deletion pass was run and then reverted,
because three statements in the corpus make `G` a deliberate symbol and each becomes false without it:

1. *Black Hole Thermodynamics* states the convention in one sentence: "the form with the explicit `1/G` is the one in
   which the geometric coefficient is displayed; every other constant is already `1`, and `G=1` in these units too, so
   the two forms agree."
2. *The Action from the Density* runs a **dimensional ledger** in which `[8\pi G]=L^{2}` and `[16\pi G]=L^{2}`. A pure
   number has no exponent; deleting the letter turns a true dimension statement into a false one.
3. The one-loop pages speak of the **running of `1/G`**, which is a statement about a coupling and has no meaning if
   the letter is gone.

`G` is therefore a bookkeeping symbol on the same footing as the dimension names `M`, `L`, `T` — "each name is the
number one" — and different from `c`, `k_B`, `\epsilon_0` and `\hbar`, whose deletion leaves every sentence intact.
The distinction is the one the units article already draws: *a display that drops a constant is a claim that the
constant is one* — a claim the corpus makes for the speeds and the thermal constants and does not make for `G`.

**What the reverted pass leaves behind.** The census now reads 143 and prints it as a read; the `G` row in the table
of §*What remains* (history file) is restated accordingly. Two sites where `c` sat beside `G` were fixed as `c`-only: `8\pi G/c^{4}`
became `8\pi G`, and the minimal-coupling symbol row lost `$c$` and kept `$G$`. Nothing else changed.


## D6. One internal page prescribes the opposite, and it is a blocker

**A competing convention inside the corpus, and how it was closed.**

`articles_internal/vacuum-value-normalization-energy-mass-wave-number-and-length.md` — 65 open sites, the second
largest — is not a page with a stale $c$. It is **a competing convention**, written out as six rules, and its rule 6
reads *"No constant is set to one. $c$ and $h$ are carried with their units at every step"*. The same page refuses
the electronvolt for both an energy and a mass, quotes energies in joules, times in seconds and masses in kilograms,
and argues that "a hidden $c=1$ has nowhere to hide" is the *virtue* of its scheme.

That is the migration's target inverted. Every one of the 65 sites is load-bearing for the page's own thesis, so
there is no edit that converts the page without deleting its argument; and any agent that reads the corpus for its
conventions can find this page and conclude that $c=1$ is the error. **No $c$, $h$, $G$, $k_B$ or $\epsilon_0$ queue
should run past this file until it is resolved.** The two honest resolutions:

- **mark it superseded** — a header sentence that the Original Planck Units are the corpus convention and that this
  page is the record of the scheme they replaced, with the SI table kept as history; or
- **archive it** — `articles_internal/archives/`, unchanged, with the runbook's §*What Is Left Alone* naming it.

What must not happen is the third option, which is what an automated pass would do: convert its displays to $c=1$
and leave the six rules standing, so that the page contradicts itself in every paragraph.

**Resolved, 2026-12-07 — the first option.** The header sentence is in place: `Status: superseded, and kept as the
record of the scheme it states`, naming the unit speed, the constant of action and Newton's constant as set to one,
the six rules as the *old* rules, and `No queue should migrate this page's displays`. Nothing else on the page was
touched; its 75 counted shapes stand as history. See §*The $c$ queue opened*, which records the wording and why the
third option was refused again.


## D7. The redirect table: what was fabricated, and the check that closes it

**A slug is a name, a name is a claim about identity, and nothing in the build checked the claim.**

`AI_do_not_build.py` carries a `REDIRECTS` table — retired slug to live slug — and `prune_orphans()` treats every
stub it writes as a published page, so nothing in the build could ever notice that a stub pointed nowhere. Eleven
entries did. One hand edit had repointed them at pages that *exist* rather than at the pages their article became,
which is a 404 wearing a move's clothing.

The eleven split three ways when traced to the commit that deleted `the-large-coupling-corner-*` and its siblings:

- **eight are genuine renames** and are kept — the destination had itself been renamed later, so the table needed the
  new name: sixteen Weyl fields to eight, the one-matrix Yukawa sector to the one-number one, the tree-diagram ladder,
  `integrating-out-matching…`, the Gaussian-to-amputated diagram expansion, and
  `which-terms-survive-and-what-invariance-cannot-decide…`;
- **two are articles that were cut, not renamed.** `strong-field-the-non-perturbative-corner` and
  `strong-field-above-m-c-an-empty-corner-…` were made to point at `a-bound-is-not-an-error-bar…` and
  `the-large-coupling-action…`: different subjects, and the stub told the reader the page had moved there. Both
  entries are **deleted**, so the URL 404s honestly;
- **one was the wrong successor.** `the-limits-of-the-expansion…` pointed at `integrating-out-matching…` by adjacency;
  its content is `the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram`. Corrected.

`check_redirects()` now runs at the start of `main()` and of `write_redirects()` and stops the build, naming every
offending entry, when a target has no source or when a source still exists (a stub that would shadow a live page).
That is the whole repair: a table of 36 entries, 0 dead targets, 0 live sources, and a build that refuses the next
one.

**The four renamed slugs added eight entries on 2026-12-07** — the pole, the threshold, the hyperfine and the Lamb
pair, one entry per file in each of `physics` and `physics_simplified` (§*The four slugs*). They are ordinary renames:
the destination exists, the source does not, and `check_redirects()` accepts them without a note. The table now stands
at 44 entries, every one of them checked at the start of `main()`.

**The links the repair exposed.** Two classes of stale slug live in the corpus itself:

| class | occurrences | what they are | decision |
|---|---|---|---|
| `articles_internal/internal-summaries-physics/` provenance lines | 89 | "Source. `articles_physics/<old>.md`" for articles renamed since | a read each; six safe spellings fixed (SO(4), $k_B$, SU(2), $E(2)$, the modular Hamiltonian), twelve title-shortened renames repointed 2026-12-06 (88 sites → 74), the remaining 72 need the page's subject and are listed in `migration-reports/provenance-candidates.md` |
| `articles_internal/audits/` and `archives/` | 98 | deliberate records of old names and old slugs | **left alone**: an audit that rewrites its own evidence is not an audit |

The redirect table and these two classes are one lesson: a slug is a name, a name is a claim about identity, and
nothing in the build checks the claim.


## No public article points into `articles_internal` — 2026-12-06

**An invariant, not a task.**

`articles_physics/`, `articles_physics_simplified/` and `articles_maths/` are the published corpus; `articles_internal/`
is not published, so a public page that links there is a 404 in waiting and a cross-reference the reader cannot follow.
The audit found **447 links in 225 public files, naming 91 internal targets**, and none of the 91 has a public twin —
every one of them is an archive, an internal note or a structure page, so no link could be repointed.

| what the line was | sites | what was done |
|---|---|---|
| a reading-list bullet whose only link was internal | 216 | **the bullet is deleted** — a further-reading entry that points nowhere is not a reading |
| an internal link inside running prose or a table | 221 | **the link is unwrapped**, its text kept: the sentence still says which object it means, and loses only the pointer |
| a bare path in code style, `articles_internal/…md` | 1 | the clause is deleted; the sentence did not need the pointer |
| a link whose text spans a line break | 3 | unwrapped as one phrase, so the source no longer carries a broken link across two lines |

**The rule this leaves behind.** A published article cites published articles. The internal corpus may cite the public one
— that direction is the reason it exists — and the reverse is a defect of the boundary, not a broken link, which is why
neither the sweep nor the gate had ever looked at it.


## KaTeX is not a gate, and the house style already renders red

**Why no session validates with KaTeX, and what it would cost to start.**

`article_template.html` renders client-side with `throwOnError: false` and `errorColor: '#c00'`: invalid TeX is a red
string in the reader's browser, never a build failure, and no script in this repository parses it. A check is possible
(`npx katex@0.16.9`), and run over this pass's 443 changed pages it reports no new failure beyond the classes repaired
above — but its baseline is **751 failing spans at HEAD**, and the largest class is the corpus's own house style:
`v_\imath` fails in KaTeX 0.16.9 while `v_{\imath}` renders, because `\imath` expands through `\html@mathml` and an
unbraced subscript does not take it. `\cir` (e.g. `45^{\cir}`) is undefined in the template and renders red too. Those
are pre-existing and out of this migration's scope, but anyone who proposes "validate with KaTeX" has to fix them
first, or the check is 751 false alarms.


## F. What the sweep cannot see, so no pair is done at nine zeros

The sweep counts shapes. §*The Shapes a Unit Takes* lists nine, and the last three are read-only: the unit named rather
than measured ("in seconds"), the bare magnitude that takes its unit from the antecedent ("divergence at $17$"), and the
chain whose rounding the page owns. A file is done when the sweep prints nine zeros **and** the read against
§*What Is Left Alone*, §*Check* and §*Done Means* passes. The zeros are necessary and never sufficient.

**And the sweep cannot see damage that is not a shape.** One page of the class carried, in the middle of a sentence, a span that
should read `\frac{h}{2\pi}` but whose `\f` had been replaced by a form feed — left by an earlier automated pass. No shape matches it, no
brace is unbalanced, no `$` is odd: it was found by the KaTeX span check and by nothing else, and it is the one case in
the corpus (`grep -rlP '\x0c'` returns that file and three committed archives). A display is checked by being rendered,
not by being counted.

**And the sweep could not see the constant when it was an exponent, a bare divisor, or a coefficient — until the
twenty-third session, which built the three shapes.** `the-klein-gordon-propagator…` had been edited from a two-site
reading and **passed with about twenty $h$'s still in it**, which is the worst kind of pass: it moves the file into
"clean" while the page still divides by the constant. The shapes now read $h^{n}/\pi^{n}$ with exponents matched,
$d^{n}p/h^{n}$, and $h$ alone in a denominator ($\frac{X}{h}$ and $X/h$, exponent included), with the exclusions the
grep could not supply: the quaternion unit ($(j+hk)^{2}$), the Higgs field ($(v+h)^{6}$), $\vec h_\Psi$, and — found
by the renderer, not by design — the numerical step in $\operatorname{Im}f(x+ih)/h$. The corpus gained **1 210
invisible sites** the day the shapes went in. **A class-C page is still not done at nine zeros** without the read of
§*C*, but the instrument no longer reports a page clean while it prints `mc/h`.

**The residual blind spots, named.** Four constants can be hidden in shapes the sweep does not count: a letter
swallowing the constant when the writing is repaired (`\piS`, a double superscript — found by the renderer only, four
cases in one session); the step size $h$ of a numerical derivative, deliberately unread; $\hbar^{L}$ as an order
label, read page by page; and a logarithm's argument, which is the next paragraph. Each is a reason the renderer and
the value scan stay in the gate.

**Four more were added by reading, in the twenty-fourth session, and they share one cause: the shapes are anchored on
a glyph next to the constant.** (1) **The constant times a symbol over $2\pi$**, $\frac{h\,\varepsilon}{2\pi mc}$:
`HBAR` reads `h/2\pi` and `\frac{h}{2\pi}`, and a numerator that continues past a thin space and a letter is neither.
(2) **A numerator holding braces**, $\frac{2\pi\tau_{\mathrm{per}}}{h}$: the denominator rule's class is
`[^{}]{1,40}`, so a subscript inside the numerator hides the site. (3) **The phase-space cell written as a fraction**,
$\int\frac{d^{3}p}{h^{3}}$: the cell rule wants the `p` followed by `/`, and a `\frac` puts `}{` there. (4) **The
inverse square**, $\frac{4\pi^{2}}{h^{2}}$: counted and absent from the corpus, which is worth recording because a
negative is only a measurement once the shape can see it. Three of the four were found on pages the sweep had already
scored to one hit — the reading, not the count, is what found them, and the next session should expect the same until
the four shapes are built.

**Three of those four are now built, and the fourth is measured.** The **constant times a symbol over a multiple of
$\pi$** became the eighth `action` alternative in the twenty-sixth session, on a structural argument rather than a list
of partners: $\frac{h\,N}{4\pi}$, $\frac{h\,\kappa}{4\pi}$ and $\frac{h^{2}\,J}{16\pi^{2}}$ are now counted, and
the rule found 65 lines in 21 files. **A numerator holding braces** is the one that remains, and the Stern–Gerlach pair
measured it without a rule: four sites of $h\,\gamma\,B\,L^{2}/(8\pi m z v^{2})$ that the sweep scored at zero and the
page printed. It stays unbuilt on purpose — the numerator class `[^{}]*` is what keeps the Higgs field out of the
action count, and widening it would trade four real sites for an unknown number of false ones. **The phase-space cell
written as a fraction** is still unbuilt and still unmeasured. **The inverse square** is still absent.

**One site resists every shape by construction, and it is the one to expect.** $h$ glued to a capital letter —
$hN$, $hJ$ — is the constant in `spin-squeezing` and a metric function in `the-kerr-schild-sub-class-and-the-vacuum-wave`,
where $T=\exp(hN_{\tilde{\mathcal L}})$ is a trace-reversal perturbation. The two are the same string and different
objects, so no letter rule can separate them; a count of 165 such lines in 38 files would be two thirds Higgs-gauge
products ($hW$, $hZ$, $hVV$). **This is the clearest case in the corpus for the rule that a shape is a question**: the
sweep must not be taught this one.

**Two false positives read in the twenty-fourth session, one of which changed the rule.** $h\nu\nu$ is the Dirac
Yukawa coupling (the Higgs field and two neutrinos), not $E=h\nu$, and it failed four sites in the `hff-pieces` pair;
the `h\nu` alternative now refuses a following `\nu` and the pair is clean with no edit. $\beta=\frac{2\pi\tau}{h}$
on the thermal circle is not a division by the constant to be deleted but a statement about a period, and it took the
reading to see it. The lesson the class keeps teaching: a shape that fires on a page is a question until the page is
read.

**And the sweep cannot see the constant of action written as text.** `h/2π` and a bare `ħ` are neither `\hbar` nor
`\frac{h}{2\pi}`, so the plainest possible writing of the constant is invisible to the two shapes that exist for it. Four
files carried it, found in the thirtieth session by opening one page and reading its header paragraph: two live notes
(`approximations-of-the-primordial-phase`, `approximations-of-the-standard-model`) that introduced the constant with the
sentence *the corpus writes h/2π for ħ in every article*, and two pages that discuss the constant rather than use it (this
note and `audits/dimensional-sweep-words-5.md`). **`grep -n 'h/2π\|ħ'` is part of the read**, and the reason is structural
rather than incidental: a page whose mathematics is Unicode text has no `$` and therefore no shape of any kind, so every
count in this note is silent about it.

**And the sweep cannot see a dimensionful number whose unit is not written.** A logarithm's argument is the standing
example: `\ln(91.2/0.087)` is two energies with no token and no shape. The check that finds it is a **value scan** — the
old numeral, searched for after the units are gone, in every form it was printed in — and it is the reason a pair is
read once by hand after the instruments print zero.


## The residual no instrument reads — audited and partly converted, 2026-12-08

**A zero on all four instruments is not a finished corpus.** Two shapes survive every detector, because `c` is in the
sweep's `AUX` set and `h` is caught only in the one action position the pattern names. Both are the Core Operation
unperformed: a factor of a constant that is one, printed. The census role excuses both, and the role is a *page*
verdict while the two shapes are *site* facts.

**Eight pages were read and converted in this pass.** Each was edited at the site and re-run; all eight pass with
`0 hard, 0 review`, and none carries the shape afterwards.

| page | what was printed | what it reads now |
|---|---|---|
| `maxwells-equations-in-the-biquaternionic-formulation` | $\alpha^{2}=\tfrac{(2\pi)^{2}E^{2}}{h^{2}}-4\pi^{2}\nu_m^{2}$ and the boxed same with $\omega^{2}/c^{2}$ on the left | $\alpha^{2}=(2\pi)^{2}E^{2}-4\pi^{2}\nu_m^{2}$ and the boxed same. The $c$ stays: the page declares $c=1/\sqrt{\epsilon\mu}$ at line 12 and this section is a medium section, the vacuum limit being §*The Vacuum Limit* |
| `operator-and-calculus-conventions` | $h\,\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}$, $-h^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=E^{2}-\lvert\vec p\rvert^{2}$ | $\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}$, $-\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=E^{2}-\lvert\vec p\rvert^{2}$ |
| `the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form` | $\int\tfrac{d^{4}p}{h^{4}}\bigl(\omega^{2}-\tfrac{(2\pi)^{2}\vec p^{2}}{h^{2}}-4\pi^{2}\nu_m^{2}\bigr)G$, and two more $d^{4}p/h^{4}$ measures | $\int d^{4}p\,(\omega^{2}-(2\pi)^{2}\vec p^{2}-4\pi^{2}\nu_m^{2})G$, and $\int d^{4}p$ at the two others. All three were done: one measure converted and two left is the half-page the freeze exists to prevent |
| `the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule` | $\epsilon=nmc^{2}$ | $\epsilon=nm$ — and it is what makes the next clause true, since $\mathrm dp/\mathrm d\epsilon=v_F^{2}/3$ follows from $p=\tfrac15nmv_F^{2}$ only with $\epsilon=nm$ |
| `exercise-chirality-and-the-weyl-spinors` | $\nu_m=mc$, $iE/c\,e_t$, $-E^{2}/c^{2}+\vec p^{2}=-m^{2}c^{2}$, $E^{2}=\vec p^{2}c^{2}+m^{2}c^{4}$, $\nu_t^{\prime}=E/c$ | $\nu_m=m$, $iE\,e_t$, $-E^{2}+\vec p^{2}=-m^{2}$, $E^{2}=\vec p^{2}+m^{2}$, $\nu_t^{\prime}=E$. The $c(M)$ coefficient matrix and the $\gamma_c$, $S_{cd}$ indices keep their letter: a name and an index, not the speed |
| `the-path-integral-in-biquaternionic-form_simplified` | $h$ and $c$ in the symbol list, $h\operatorname{Sc}(\dots)$, $\varepsilon V/mc^{2}$, $\nu_m=mc$, durations $\varepsilon/c$, $r_t^{\prime}\mapsto-ic\tau$, $(ir_t^{\prime},\dots)\mapsto(c\tau,\dots)$, the limit $h\to0$, $c=1/\sqrt{\epsilon\mu}$ in the open list | the two symbols gone from the list, $\operatorname{Sc}(\dots)$, $\varepsilon V/m$, $\nu_m=m$, the lengths *are* the durations, $r_t^{\prime}\mapsto-i\tau$, $(ir_t^{\prime},\dots)\mapsto(\tau,\dots)$, the limit of large action $S\gg1$, and the speed $1/\sqrt{\epsilon\mu}$ as a value |
| `the-relativistic-particle-in-an-external-field-in-biquaternionic-form_simplified` | $\tilde V_\Phi=\gamma(ice_t+\vec v)$, $\xi=a'_tc$, $\vec v=\vec pc^{2}/E$ | $\gamma(ie_t+\vec v)$, $\xi=a'_t$, $\vec v=\vec p/E$ |
| `the-relativistic-particle-in-biquaternionic-form_simplified` (Standard Model Approximations) | $E=\gamma mc^{2}$ twice, $\mathrm{Lag}=-mc^{2}/\gamma$ | $E=\gamma m$, $\mathrm{Lag}=-m/\gamma$ |

**Two of the audit's own findings were wrong, and the reading is what showed it.**

- `p-t-and-the-representation-labels` prints $\tilde W_{\imath}=h\,\tilde P_{\imath}$ and then says *"$h$ is the
  helicity"*. The letter is a name here; the pattern saw the action constant. **Not a site.**
- `the-effective-potential-and-the-coleman-weinberg-mechanism…` quotes $M_A^{2}=\tfrac{(2\pi)^{2}ϙ^{2}v^{2}}{h^{2}}$ and
  calls it the same statement as $M_A^{2}=2ϙ^{2}\rho$ with $\rho=v^{2}/2$. The two differ by $4\pi^{2}$ unless the
  companion's $ϙ$ carries a $2\pi$, and that convention is not on the page. **Left standing, and it is item 3 below.**

**What remains, measured on 2026-12-08 after the eight conversions.**

| class | size | what it needs |
|---|---|---|
| **the mass shell in an archive draft** | **closed 2026-12-08.** 5 of the 7 drafts converted together with their $c$ (the hydrogen atom, the relativistic particle, Thomson and Compton, zitterbewegung, the external field *simplified*); 2 kept with a reason — the external-field parent is a medium page that declares $c=1/\sqrt{\epsilon\mu}$ and keeps $-m^2c^2$ as the published *Lorentz Force* article does, and the biquaternion one-electron atom is an entrywise comparison of a source's printed system. 12 mass-shell sites remain in 5 files, all read: 4 on the units note that quotes what it argues against, 4 on the external-field parent, 3 on the Maxwell dispersion box, 1 on the one-electron transcription | a reader, not a pattern: $mc^2$ is invisible to a scan whose `c` must not follow a letter, which is how it survived the pass that converted $E=\gamma mc^2$ beside it |
| **the letter $c$ in those same drafts** | **closed on the same pass:** 216 sites read — the relativistic particle (56), the external field (51), Thomson and Compton (41), zitterbewegung (33), the hydrogen atom (28), the biquaternion one-electron atom (7). 5 drafts converted, 2 declared. The census never listed them in `open`: the $c(M)$ appendix that four of them carry files each as `name`, and the symbol-table row for $c=1/\sqrt{\epsilon\mu}$ that the others inherit files them `medium` — the first row false for a free particle in vacuum, the second true only of the one medium page | the page, always. A file is filed by one letter of its appendix, and that letter is not the one the page is about |
| **$h$ printed as the action constant** | 139 sites in 73 files by the pattern ($d^{4}p/h^{4}$, $\dots/h^{2}$, $h\,\tilde\Upsilon$), of which the scanned sample is mostly the Fourier measure of the propagator and the Fourier-transform series | a classification first, because the same pattern also fires on $h$ the Higgs field, $h_{\imath\jmath}$ the graviton perturbation, $h$ the helicity, and $h\,n$ in the Planck and Boltzmann rows. The measure $d^{4}p/h^{4}$ is $d^{4}\nu$ and is the largest clean block |
| **the D6 page** | `vacuum-value-normalization-energy-mass-wave-number-and-length`, 4 sites | nothing: the page's thesis is that no constant is set to one. It is a competing convention and belongs in §*D6*, not in this queue |
| **the six audits** | `audit-h`, `audit-hm`, `audit-k`, `audit-SI-progress`, `dimensional-sweep-words-5`, `audit-lagrangian-existence` | nothing: a record quotes the text it was written against |

**The instruments still cannot see either class**, and no detector is proposed here for the reason the freeze gives: a
pattern that reads $m\,c$ also reads $m_h\,c$, and a pattern that reads $h^{2}$ in a denominator also reads the Higgs
mass. What closed the eight pages was a reader with the page open, which is the only method this file has ever
recorded as working.

**Corpus state at this audit** (2026-12-08, digest `2662b905239a`): 2 893 pages, 34 exempt, `word` 8, `mixed` 592,
`angle` 77, `hbar` 1, and **three pages failing on `markup` alone** —
`the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon` and its `_simplified` twin, 16 and 8 hard hits,
odd `$` in prose, and `articles_internal/dirac-transition.md`, 2 hard hits and the one `hbar`. The first two are broken
delimiters from an edit in the tree; the third was created at 18:22, mid-pass, and all three were left alone because the
file was being written while it was read. The census reads 142 `open` files / 461 working sites, `medium` 218, `name` 539,
`ghost` 58, `field` 45, `record` 41 — and the conversions of this pass moved letters between those buckets without moving
`open` at all: its one added site is the page that appeared while the pass ran.

### The residual after the seventeenth pass — 10 sites in 4 pages, 2026-12-08

The ten mass-shell sites the table above left standing were re-read, and **one of the two declared reasons does not
hold**. The external-field parent was called a medium page because it carried the symbol-table row
$c=1/\sqrt{\epsilon\mu}$; the page carries no $\epsilon$ and no $Z$, and its one $\mu$ is the definition of the
induction against $\vec H$. Its field strength is already written $i\vec E-\vec B$, and by the
foundation article's own rule — *a page whose field is the vacuum one writes $i\vec E-\vec B$ and no $c$* — it is a
vacuum page. The row was inherited, not meant. The page and its twin are converted, 46 and 4 sites, and they pass.

The other declared reason stands: the biquaternion one-electron atom is an entrywise comparison of a source's printed
system, and what it quotes it quotes.

| what is still printed | sites | pages | why it is a queue and not a conversion already made |
|---|---|---|---|
| $\vec B=\vec v\times\vec E/c^{2}$ | 6 | *Exercise: The Electromagnetic Field of a Uniformly Moving Charge* and its twin | one display per page, but deciding whether the corpus's $\vec E$–$c\vec B$ convention wants $\vec v\times\vec E/c$ instead needs the field-strength rule read against the exercise's own answer |
| $E^{2}=p^{2}c^{2}+m^{2}c^{4}$ and $\omega^{2}/c^{2}$ in one $\iff$ chain, plus an $\vec E/c$ unit remark | 3 | *Maxwell's Equations in the Biquaternionic Formulation* | the chain is a medium section that declares $c=1/\sqrt{\epsilon\mu}$; converting the right half without the boxed left half is the half-page the freeze exists to prevent |
| the eigenvalues $\pm E/c$ | 2 | *The Lorentz Force in Biquaternion Form* | the spectrum of a pure electric or magnetic frame; the eigenvalue is a length rate and the page's field strength carries $c$ |
| $(\vec E/c)\sin\omicron_{\mathrm{ang}}$ | 1 | *The Vacuum and the Nilpotent Ladder* | the duality rotation acts on the pair $(\vec E,c\vec B)$ throughout the page |
| $mc_0$, $\nu_m=mc_0/h$ | 3 | *Physics Units and the Original Planck Units* and its twin | the SI forms the note quotes in order to argue against them |
| $E=mc^{2}$, $\nu=E/(c\,h)$ | 4 | *Vacuum-Value-Normalization* (internal) | the four old conversions the note exists to retract |

The last two rows are the record and are never converted. The first four are ten sites and four displays.

## The nine defects, and none of them was visible to an instrument

**Recorded at the twelfth pass (2026-12-09), and not one of them was visible to any instrument.** They are what a
converter produces when it is trusted: a deletion that takes a neighbour with it, a rule that never fires, and text
that is valid markdown, valid ASCII and invalid TeX.

| # | defect | what it produced | how it was caught |
|---|---|---|---|
| 1 | the letter deleted before a relation | `c\neq 1` → $\neq1$, a relation with no left side | reading a converted page |
| 2 | the thin space eaten with the letter | `\varkappa c\,F` → `\varkappaF`, two symbols glued | reading a converted page |
| 3 | only `/c^2` handled, not `/c^4` | `v^4^4`, a double superscript KaTeX rejects | the `^\d\^` pattern |
| 4 | the census's shape regex fixed at `c^2` | `\epsilon_0c^{3}m^{2}` survives on a page the sweep calls clean; 18 pages were reopened and converted | a page that read clean and printed $c$ |
| 5 | an emptied span | `$c^{-3}$` → `$$`, which breaks the `$` parity and the build | the sweep's `markup` column |
| 6 | a garbled character class in the power rule (`[)\}\]],;]` — the class closes early) | the rule matched almost nothing for several rounds; a page of 147 sites read as unconvertible | testing one stubborn page by hand |
| 7 | the trailing-factor deletion firing after a sign macro | `$\pm c$` → `$\pm$` | the `\pm` census of the changed lines |
| 8 | `$c=1$` deleted as a whole span | `$$` in the middle of a sentence: **14 parities in 13 live pages**, found only when the pass was run over the live corpus, and rolled back | the sweep, after the fact |
| 9 | `\mathrm c` — the critical field $F_{\mathrm c}$, the transpose $Q_{\mathrm c}$ | the letter deleted, leaving `\mathrm}`: invalid TeX that KaTeX *silently* renders as a red error and no Python tool sees | a spot-check of one added line |

Defects 6 and 9 are the two the instruments cannot be taught to see: one is a rule that never fires, the other is text
that is *valid markdown, valid ASCII and invalid TeX*. The converter now masks `\mathrm c` before substituting, refuses a
span that is only the declaration, and `damaged()` reports an odd `$` count per line and an argless font macro. The
43 occurrences of defect 9 in four pages were repaired by hand; defect 8's pages were reverted and are listed as work.


## The two defects no census reads

**Two failure modes that survive every counter of $c$.** Both are deletion damage, and damage outlives the letter:
the page reads clean to every instrument and prints red or nonsense to the reader.

- **the parity.** `wave-particle-duality-and-the-galilean-limit_simplified` read
  `($\lvert\nu_{\mathrm s}\rvert\ll2\nu_m, not a limit on a speed)`. The deletion of `$c\to\infty$` had taken the
  closing `$` with it, so the span swallowed the rest of the line and the sentence lost its predicate. **The gate
  passed it** — it checks shapes span by span, and the span is now wrong rather than banned. **The sweep's
  `markup` column caught it**: one odd `$` in prose, the only hard hit in 2 933 files. Repaired.
- **the glue.** `2\piS_{\tilde\Xi}`. Here the gate caught it and the census could not: the census counts `c`, and
  the letter that lost its space was `S`.

Both are the twelfth pass's defects 5 and 2 in a new place. **Deletion damage is what outlives the letter:** the
page reads clean to every counter of `c` and prints red or nonsense to the reader.


## The thirteen false alarms, named

**Recorded at the archive reading pass (2026-12-09).** Naming the artifacts is the only way the gate's number stays
readable; a false alarm left unnamed becomes a queue item in the next pass.

The gate reports **14 hard hits on 11 archive pages**. Thirteen are detector artifacts, and naming them is the only
way the number stays readable:

| class | pages | what the detector matched | what the page says |
|---|---|---|---|
| the decade | higher-spin…, explicit-solutions…, the-dirac-equation… | `0s` after a digit | `1930s`, `1980s` |
| the spin label | the-determination-of-the-possible-spins…_simplified | `2s` | `$2s+1$` |
| the quotient by a square | the-spin-zero-fluid, the pauli exercise, the renormalisation note (×2), the-running-of-the-charge, thomson–compton, zero-divisors, the dirac parent | `/(m\gamma^{2})`, `/(m^{2})`, `/8\pi^{2}/(bq^{2})`, `/(mi\omega)`, `p(x)^{2}`, `\varepsilon/(2m)` | correct algebra: no base lost a square |
| the helicity label | thomson–compton | `\mathrm{h}_{\mathrm{out}}` | the outgoing helicity, not an hour |

The fourteenth was real: `\theta_{\mathrm{pha}}=2\piS_{\tilde\Xi}` — the thin space eaten, the twelfth pass's defect
2 in a new place — repaired to `2\pi S_{\tilde\Xi}`.


## The blind spot this pass found: powers outside 2–5

**A power the census's class does not span is a site no instrument sees.**

The census's `c2` class is `c^{2}`…`c^{5}` by construction. **`at order $c^{0}$`** — the pauli exercise, L194 — is
therefore invisible to the census, and `c^{0}` is not a unit shape, so the sweep does not see it either. It means
*order one*. **One site, left as it stands:** the sentence needs "at order one", not a rule. Its twin `N_c^{0}` on
`the-particular-cases-of-qcd--large-n-c-worked` is a colour power and stays. **The same glyph pattern, the opposite
verdict, and the base decides.**


## The numbers that are not conversion

**A converted page whose arithmetic check still reads the old constant is a page whose check no longer tests the
text.**

Three pages carried verification arithmetic computed with `c=2`: the circulation `\sinh\theta(1)-\sinh\theta(0)` in
the spin-half fluid, and the `c=2` clause in the stress-tensor and fourier-spin-zero checks. They were re-expressed,
not scaled. A converted page whose check still reads `c=2` is a page whose numbers no longer test the text.


## The twins: one still prints the old form

**A pair is one unit of work, and the twin is an oracle only when it is the one that is current.**

`the-first-order-root-of-the-biquaternion-klein-gordon-operator_simplified` still writes
$E^{2}=\vec p^{2}c^{2}+m^{2}c^{4}$ in three places — the mass-shell display, its repeat in the kept-list, and the
symbol line — while the parent writes the shell in frequencies. **A pair is one unit of work**; this is the second
recorded instance of a twin lagging its parent, and the reason the archive queue is counted by page and not by pair.


## The repair pass, 2026-12-08 — the rule that ate the letter inside groups

**Recorded 2026-12-08: a substitution that ate the brace of a subscript, and the guard that now refuses it.**

The commit before this one (`50d073ebd`) removed the letter $c$ with a lookbehind that excluded any Roman letter but
not the brace of a subscript, so the rule fired wherever a group follows a letter: $\varepsilon_{abc}A_c \to
\varepsilon_{ab}A_c$, $S_{c\imath\jmath} \to S_{\imath\jmath}$, $\Theta_{kc} \to \Theta_{k}$, $\{a,b,c\} \to \{a,b,\}$,
and `\text{cyclic}` $\to$ `\text{cycli}`. The loss is silent: the text stays valid markdown, the sweep stays at zero
hard hits, and the group-integrity check that would have seen it did not exist.

**Repair: 403 groups in 109 files** (289 changed lines). Nothing was mass-replayed and nothing was taken from a
revision without proof:

- **349** restored where a recorded parent$\to$child commit shows the group present in the parent and the truncated
  form at the same context in the child — the migration commits only, never an arbitrary old revision;
- **31** restored line-scoped inside the defective commit itself, where the truncated and intact line align one-to-one;
- **13** index sites verified by hand, each against the parent line: the $f_{abc}=\varepsilon_{abc}$ relations, the two
  `iN` rows of the SU(4) comparison, the Riemann identity's `R_{bc}`/`g_{bc}`, the axf pairs, and two `b<c` written
  `b<1`;
- **10** prefix-`c` indices in the Dirac sector, where the letter is the first index and the truncation kept the rest.

**What is deliberately not restored: 4 groups, all `_{c\tau}`** ($\partial_{c\tau}$ in the path-integral page). There
the $c$ is a factor multiplying $\tau$ and one is the correct value; the residual is the signature of a correct
deletion, not of damage.

**The tools now refuse this class.** The removal rule carries a subscript guard (`(?<![_^]\{)`) and an escaped-brace
exclusion, so a letter after `_{`/`^{` or before `\}` is never a speed factor. `convert()` compares the group
multiset of each span before and after and raises on any loss, so a silent truncation fails the run instead of the
reader. The scan's `NOISE` regex (line 134) had a double-escaped class and now matches.

**Verification at `312e79b4a`:** `migration_sweep.py --all` reads **2 905 files, 0 failing, 0 hard**, `token` 0,
`bare` 0, `markup` 0, `empty` 0, `word` 8, `mixed` 593, `angle` 77. The census reads **open 637 files / 1 583 working
sites / 4 364 letters**.

**What this pass did not do, and why.** The 637 open pages are the reading queue the twelfth pass described: matrix
names (`\mathrm{Det}(\mathbf c)`, `c_{00}c_{11}-c_{01}c_{10}`), standalone `$c$` in prose, symbol lists, and the
220-odd pages whose only blocker is `$c=1$` as a whole span. No substitution converts those, and the census that
counts them still carries its own two error classes (12 pages / 12 sites: `\check c`, `c(M)`, `\det c` read as work).
Converting them needs a human sentence, not a rule.




## Corrections found while running this note

None of these changes a rule. Each is a count or a label that the corpus contradicts; the rule was applied as written.

| this note says | measured |
|---|---|
| a bare unit in "$174$ occurrences, $17$ files" | 1541 occurrences, 323 files — corrected in the table above |
| a hybrid unit in "$32$ occurrences, $8$ files" | 73 occurrences, 50 files — corrected in the table above |
| the shards run 27 / 112 / 250 / 656 | 475 failing pairs, and no shard boundary matches a measurement |
| "the other four … all five" shapes | eight, counting the per-unit symbol and $\hbar$ — corrected in place |
| the sweep prints `0 0 0 0 0` | nine fields, so a clean pair prints `0` nine times |
| the sweep's word rule fires on "a meter", "a Gram", "a Fermi sea" | an indefinite article with a singular unit word is an instrument or a name, so it is review, not hard; a capitalised unit word is skipped outright |
| the sweep's hybrid rule fires on "mass$^2$" | a unit token must start a word; `(?<![A-Za-z0-9])` added, and the 13/9/6 real hybrids are unchanged |
| the `symbol` rule reads `S_{\mathrm{P}}` as siemens per Planck | it is the spin vector with a polarisation label; the per-Planck letter set now stops at `R`, and two files left the count |
| "the brace count and the odd-`$` count must not move" | true, and neither was a check until the twenty-fifth session; the odd `$` is now check 11 and 159 sites in 54 files fail it |
| a class-C page is done at nine zeros | not if it prints its own LaTeX: `the-chiral-theory…` passed nine zeros with a doubled `$$` in a paragraph for two sessions |
| the sweep's symbol rule fires on $M_{\mathrm{P}}$ | $M_{\mathrm{P}}$ is a scale name, excluded by rule; the other $X_{\mathrm{P}}$ symbols still fire |
| a converted display chain still balances | it keeps the page's own rounding: $2.33\times10^{5}\times7.19\times10^{-5}=16.75$ printed as $16.8$ becomes $7.61\times10^{-15}\times7.19\times10^{-5}=5.47\times10^{-19}$, and the round $17\ \mathrm{GeV}$ is $5.56\times10^{-19}$; the 0.3 per cent is the page's, not the migration's |
| the sentence is demanded by a file with no unit | the trigger is a hard unit shape, or a Planck number of the form $10^{-18}$ and beyond (or $10^{+30}$ and beyond); $10^{-15}$–$10^{-17}$ are float tolerances (`the-variation-in-frame-letters` was failing on $8.9\times10^{-16}$) |
| "2226 files, 857 failing" beside a table of 1045 pairs | the **internal corpus** (137 files, 68 failing) is inside the file count and outside every pair; the queue table omitted it until this revision |
| a subscript label is a unit | `S_{\text{min}}` is the minimum, not a minute: a `\text{...}` label in a subscript is skipped, and 3 files left the count |
| "`action` reads the constant times a symbol" | only for three partners it named — $c$, $\nu$, $f$. `\frac{h\,N}{4\pi}`, `\frac{h\,\kappa}{4\pi}` and `\frac{h^{2}\,J}{16\pi^{2}}` passed the gate on five pairs, seven files. The rule is now structural (any symbol over a multiple of $\pi$), and it found 65 lines in 21 files |
| a numerator holding a brace is counted | it is not: the class is `[^{}]*`. The Stern–Gerlach pair printed $h\,\gamma\,B\,L^{2}/(8\pi m z v^{2})$ four times at zero hits, and the four were found by reading |
| "markup: 158 sites in 53 files" is the queue | the queue was 158 sites and the class was empty after one pass: 73 joins in 50 files, 3 files repaired by hand. A parity break is a wrap, and a wrap is a join — the count was reading the repair, not the cost |
| a pair's two files print the same formula | the Stern–Gerlach mirror read `\frac{\gamma B}{4\pi}\,z}`: removing the constant took the numerator's $z$ and left the denominator's. A substitution that removes a letter is read against the mirror |
| a clean pair is a migrated pair | `spin-squeezing…` printed $\frac{hN}{4\pi}$ and passed every shape until the eighth alternative existed. **The clean count is only as good as the shapes**, and the seven files this session un-cleaned had been called clean for at least two sessions |
| the denominator rule reads `X/h` | it barred a letter before the slash, so `p/h`, `S/h`, `k/h` — 93 sites in 57 files — were never counted; the bar is now only on `)` |
| `\operatorname{Im}f(x+ih)/h` is the constant in a denominator | it is a numerical step, and the rule deleted it; restored, and a numerator holding `(h` or `+ih)` is no longer read |
| `/h^{2}` and `/h` fold the same way | folding `/h` alone left `v^{2}^{2}`, a double superscript the sweep scored zero; the rule now takes the exponent with the constant |
| `\frac{2\pi}{h}S_W` folds to `2\piS_W` | a control word swallowed the following letter, an undefined sequence the sweep scored zero; a thin space is inserted when the numerator ends in a command and a letter follows |
| `p\frac{2\pi}{h}` folds to `p2\pi` | it does, and it reads as one token; a thin space separates the factors, `p\,2\pi`, and a trailing constant is reordered, `2\pi S` not `S2\pi` |
| "in second order" is a duration | an ordinal; the word rule asks whether the match is clause-final, and 2 pairs left the count |
| a bare unit follows every math span | the unit must not be followed by `_`, `^`, `{` or `$`, which put it inside math; the `m` of `m_{\text{IR}}` and of `$m$` is a mass. An author's initial (`J. Fredsted`) is not a joule, and 3 files left the count |
| "files failing 879" beside a JSON of 855 | the summary counted hard *hits*, one per line, and printed them as files. Four quantities are now printed separately and each file carries `fail` |
| nine zeros means a pair is done | it means the nine shapes and $\hbar$ are gone. `gravitation-as-curvature` passed the sweep and still carried $8\pi G T$, $F=GMm/r^{2}$ and $16\pi G/c^{4}$; the constant read is part of the check, and the screen in §*D4* puts it at of order 1500 files |
| the authority is exempt | only its article name was excluded; its `_simplified` mirror (39 unit shapes, one file) was being counted as work, so it joins `EXCLUDED_NAME` — the scope is 2225 files, and the mirror of a definition is a definition |
| "an equation that keeps $c$ has not been migrated" | true of the *anchor*, not of a letter that names a material speed. `the-lorentz-force-in-biquaternion-form` prints $c=1/\sqrt{\epsilon\mu}$ for a medium and $c_0=1/\sqrt{\epsilon_0\mu_0}$ for vacuum in two rows of its own table; deleting $c$ would assert $\epsilon\mu=1$ for every medium, which is the claim its density section exists to make. The constants deleted there are $c_0$, $\epsilon_0$, $\mu_0$; the letters stay. **The rule as written is too broad; the correct form is "delete $c$ where $c$ is the vacuum anchor".** |
| the same letter can serve both speeds | it should not, and on that page it does: $c$ also sits inside $\gamma=1/\sqrt{1-\vec v^2/c^2}$, where special relativity wants the vacuum speed. Under the page's own convention the two coincide in vacuum and differ in a medium. The migration left it; a future reader should treat the $\gamma$ formulas as vacuum statements. |
| a page's claim survives a unit deletion untouched | three pages needed the claim rewritten, not just the number: `the-newtonian-limit-closing-the-chain` ("it is what makes the chain end at the measured $G$" — with $G=1$ there is no measured $G$, so it ends at the measured potential), `the-lagrangian-and-the-nonlinear-sigma-model` ("real and dimensionful … $f^2$ has dimension of mass squared" → "real, the square of a mass"), and `the-subtraction-and-the-nineteen-parameters` (a count). **The read is for words that assert dimensionfulness or measurement, not only for units.** |
| the classical limit is "$h/2\pi\to0$" | it is $\varepsilon_{\mathrm{cls}}\to0$: $\hbar=1/(2\pi)$ is a value and cannot be varied, so the limit is on the quotient $(h/2\pi)/S$. 442 sites in 133 files rewritten; §*A Limit Is a Ratio* |
| the $\varepsilon_{\mathrm{cls}}$ campaign of `30a036506` is in the corpus | it was reverted. `fd00a73b3` ("Restore the physics corpus to its pre-migration state, keep two articles") set `articles_physics/` and `articles_physics_simplified/` back to `4e16d6a4e` and took 540 files with it, the $\varepsilon_{\mathrm{cls}}$ sites included; the survivors were five sites in `articles_internal/approximation-Quantum-Chromodynamics.md`. Re-applied here to 133 files, and the count of `h/2\pi\to0`, `h/2\pi=0`, `\hbar\to0`, `\hbar=0` in the physics trees is now **zero** |
| `v/c` is a legal quotient when the sweep passes | it is not: $c=1$, so the quotient prints a division by one and $v$ **is** $\beta$. `AUX = {"c"}` in `migration_sweep.py` makes $c$ invisible, so 44 clean pages that print $v/c$ are clean because the instrument is blind. The "184 sites in 44 clean pages" argument for keeping it was circular. 635 taken this session, 63 held with reasons (§*The Velocity Corner Is $v$*) |
| the sweep can check the corner once it is written as $\varepsilon_{\mathrm{cls}}$ | it cannot. The old writing was read as a value of the constant and failed class B or C; the new one is neither a unit nor an $\hbar$, so the check is the one-line grep in §*A Limit Is a Ratio*, and the pair classes move as the sites go |
| the sentence is placed once per pair | once per **file that has a number**. `the-one-loop-coefficient-of-the-case-with-no-force`'s mirror carried no number before the edit and carried $5.56\times10^{-19}$ after it, so the edit created the trigger and the mirror needed its own sentence. The reverse case (mirror has no number, article does) is `the-thermodynamics-of-the-massless-scalar-case`. |
| the mixed-scheme review is a defect | it is a heuristic: a Planck number next to small integers fires it. `the-eight-weyl-fields-above-m-c`'s mirror fires on "$g_*=44$; the electron mass $1.67\times10^{-23}$", where the neighbours are counts of states. Review hits are read and dismissed one at a time, and the dismissal is written in the report. |
| **every prefix of $\mathrm{eV}$ is one decade step** | it is three. $\mathrm{eV}$ is $3.267\,634\times10^{-29}$, $\mathrm{keV}$ $10^{-26}$, $\mathrm{MeV}$ $10^{-23}$, $\mathrm{GeV}$ $10^{-20}$; the note's table lists only $\mathrm{GeV}$ and $\mathrm{TeV}$, and a run at $\mathrm{eV}$ written as $\mathrm{MeV}$ costs $10^{9}$. `structure-so-n-over-the-reals-in-physics` was first written $-4.44\times10^{-19}$ for $13.6\ \mathrm{eV}$ and is now $-4.44\times10^{-28}$; the joules cross-check ($13.6\ \mathrm{eV}=2.179\times10^{-18}\ \mathrm{J}$, $1\ \mathrm{J}=2.039\,497\times10^{-10}$) is what caught it, and every $\mathrm{eV}$-family conversion now carries that check in its report. |
| a unit removed always leaves a number | a radian does not: it is a ratio of two lengths, so `$\theta=0.3$ rad` is `$\theta=0.3$` and the file then measures nothing. `structure-SU4-basis-construction` takes **no** sentence, verified by running the sweep on a copy with the sentence removed (`PASS`, `sentence: absent`). The same holds for degrees, and for any other unit that is a pure ratio. |
| a numerical check's agreement number is a quantity | it is a residual. `exercise-the-electromagnetic-field-of-a-uniformly-moving-charge` prints $|I_1-(\vec u_R\cdot\vec E)^2|\le1.7\times10^{-18}$ and two more bounds over thirty random worldlines, on a line that begins "The three checks just listed gave". The residual window now spans "checks … gave", and the pair closes with no edit; before it, the pair failed on a sentence it does not need. |
| a Planck-scale number calls for the sentence | a *residual* does not. `exercise-the-electromagnetic-field-of-a-moving-charge` prints $7\times10^{-12}$ only as "maximum componentwise discrepancy" and $4\times10^{-18}$ as "matched to"; `the-modular-hamiltonian-in-biquaternionic-form` prints $4\times10^{-39}$ as "vanishes to" and $1.0$ "to $10^{-39}$". The sweep now skips a Planck-scale number whose own line says discrepancy, residual, matched, vanishing, agreement or tolerance, or whose number is preceded by "to". Both sentences were left in place: true of the page, uncalled for by the instrument. |
| a single-letter `\mathrm{}` is a unit | only after a number. `$\mathrm{J}$` is the reflection operator and `$\mathrm{J}_{\mathrm{rfl}}$` its matrix; `$5\,\mathrm{J}$` is joules. The test reads the four characters before the command and accepts a digit, a closing brace or an exponent followed by a space, `\,`, `\;` or `\ `. Six files left the failing set with no edit. |
| a single-letter table header is a unit column | it is a symbol column. `the-conformal-group-in-biquaternionic-form` failed on `| Locus | Condition on $\tilde U_{\mathrm C}$ | Character |`, where the $C$ is the conformal generator. A real unit header is written "(GeV)" or "in GeV", which `HEADER_UNIT` still catches; the last A-class singleton closed with no edit. |
| a plural is a unit | "$\mathfrak{su}(2)$s", "$SO(4)$s" and "two $1$s" are suffixes: glued to the closing delimiter with no space, they continue the word. A unit is spaced ("5\$ GeV") or carries its own prefix ("$\mu$s", which stays hard). 21 bare hits left the count, four files passed with no edit, and two pairs closed — `the-algebras-of-the-two-sectors` and `the-15-axf-matrices` |
| a page about letters migrates like a page about numbers | it does, but the letter's *role* has to be restated. `reserved-letters-conventions` printed "$c$ is the conversion between the temporal slot and the time **in seconds**" and "$c$ appears where a time in seconds is written". With $c=1$ both sentences are false as written, so the section now says $c=1$, $t'=r'_t$ is the identity, and the letter is spent where a *speed* is named. Deleting the unit was not enough; the claim had to move with it. Four of the session's pairs were of this shape — the three "unit named" rows and this one |
| nine zeros means the pair is finished for the reader | it means the nine shapes and $\hbar$ are gone. A wrong exponent passes the sweep unchanged: $-4.44\times10^{-19}$ and $-4.44\times10^{-28}$ are both "a Planck number". The arithmetic cross-check in the report is the only screen, and it is why the reports carry the multiplication rather than only the result. |
| every number is multiplied by its entry | a *rate* is divided. `exercise-the-thomas-precession` prints $0.6\ \mathrm{s^{-1}}$ and the boxed product $0.694\,444\times0.6$; a frequency is $1/t$, so it takes $t_P=1.351\,385\times10^{-43}$, not the time entry $7.399\,816\times10^{42}$. The page's own product is the check: $0.694\,444\times8.108\times10^{-44}=5.630\times10^{-44}$ reproduces the printed $0.4167$. Every $\mathrm{s^{-1}}$, $\mathrm{Hz}$ and $\mathrm{m^{-1}}$ entry in a later page carries the reciprocal and says so in its report. |
| "in seconds" is a unit word and only that | on `the-effective-optical-metric` it names a *coordinate*, and the page exists to distinguish two readings of one form: in the length coordinate ($r'_t$, coefficient $1$) and in the time coordinate ($t'$, coefficient $c^2$). Renaming it "in Planck times" would collapse the distinction. The repair is "in the time coordinate $t'$" at seven sites, and no sentence follows — the file has no dimensional number. The rule is: rename the object the phrase names, and only fall back to a Planck unit when the phrase names a unit and nothing else. |
| a multi-letter `\mathrm{}` in a subscript is a unit | `c_{\mathrm{s}}` is a sound speed and `t_{\mathrm{dyn}}` a dynamical time: a *subscript* names the quantity, so a multi-letter unit word there is review (101 sites, 20 files) and a standalone one is still hard. A single letter in a subscript is still hard when it follows a number or a `}` |
| a Planck-scale number in a table cell calls for the sentence | not when the table's header names the column *residual*. `structure-SU2-worked-cases` prints eight residual cells ($2\times10^{-16}$, $7\times10^{-16}$, and so on) under `| check | residual |`, and one of them, $3\times10^{-18}$, is inside the sweep's exponent window. The sentence trigger now skips any number in a table whose header row carries residual, residue or error; the file has no unit and no $\hbar$, so it leaves the failing set with no edit and becomes the class-S file that closes the class. The rule was tested both ways: a `| particle | mass |` table still demands the sentence. |

| a squared unit is converted with its entry | squared: $7.5\times10^{-5}\ \mathrm{eV^{2}}$ is $7.5\times10^{-5}\times(3.267\,634\times10^{-29})^{2}=8.01\times10^{-62}$, and $2.54\times10^{-47}\ \mathrm{GeV^{4}}$ is $2.54\times10^{-47}\times(3.267\,634\times10^{-20})^{4}=2.896\times10^{-125}$. A reciprocal entry squares the reciprocal, so $\mathrm{TeV^{-2}}$ multiplies by $(3.267\,634\times10^{-17})^{-2}=9.36\times10^{32}$, not by $10^{-34}$ |
| a coefficient in a display is dimensionless | not always. $t=2.42\,g_{*}^{-1/2}(T/1\,\mathrm{MeV})^{-2}\ \mathbf{s}$ carries its second in the trailing unit *and* in the coefficient; deleting the unit and keeping $2.42$ gives a duration $7.4\times10^{42}$ too small. The test is the page's own output: $2.42\times7.399\,816\times10^{42}=1.791\times10^{43}$, and only that value reproduces the printed $5.0\times10^{-18}\ \mathrm{s}$. `forty-six-of-sixty-two` |
| the $4\pi$ of $e^{2}/(4\pi\epsilon_0)$ goes with the charge | it goes with $\epsilon_0$'s *rationalized* form, which the corpus does not use. The authority's law is $F=q_1q_2/(\epsilon_0r^{2})$, no circle constant, and it says a rationalized convention "would rescale $\epsilon_0$ and $q_P$ by a fixed convention factor; that factor is not part of this set". So $e^{2}/(4\pi\epsilon_0)$ becomes $e^{2}$, not $e^{2}/4\pi$ — and the page's own number decides it: keeping the $4\pi$ gives $1.02\times10^{-35}$ where the page prints $8.1\times10^{-37}$, deleting it gives $8.09\times10^{-37}$. `minimal-coupling-and-the-total-action-with-the-standard-model` |
| $M_{\mathrm{Pl}}$ is the mass the page's numbers were computed with | it is the *reduced* one, and under $h=1$ it is not $1$ but $1/\sqrt{2\pi}$. So $(m_p/M_{\mathrm{Pl}})^{2}=5.9\times10^{-39}$ is $m_{p}^{2}=9.39\times10^{-40}$ — the printed value over $2\pi$ — and the two halves of that display then differ by exactly $1/\alpha_u$, which is what makes the pair consistent. A ratio to a scale name is *not* the letter alone: convert the scale. |

| a $1/r$ coefficient survives a change of $r$'s unit | not in value. When $r$ moves from $\mathrm{GeV}^{-1}$ to Planck lengths the length entry is $4.8706\times10^{18}=1/(2\pi\times3.2676\times10^{-20})$, so every coefficient of $1/r$ is divided by $2\pi$: $-0.3563/r$ becomes $-0.0567/r$, and $\tfrac32\alpha_s=0.401$ becomes $0.0638$. The page's own energy is the check — $0.0567/4.8706\times10^{18}=1.164\times10^{-20}=0.356$ GeV — and the same $2\pi$ is the corpus's own convention, since $\alpha_u=1/861.023$ is $\alpha/2\pi$. `the-octet-is-repulsive…` |
| the unit of a field is a unit of its own | it is $F_P/q_P$, a consequence of the force and the charge. So $\mathrm{V\,m^{-1}}$ and $\mathrm{kg\,m\,s^{-3}\,A^{-1}}$ leave not for another abbreviation but for "the Planck field unit", and the magnetic half is that unit over $c$, which is why the two coincide in vacuum. A symbol with a $P$ subscript cannot be used for it: the sweep fires on $E_P$ and on $F_P/q_P$, and it is right to. `the-field-strength-biquaternion…` |
| a table header's unit is the column's unit | the Gell-Mann–Okubo table printed "$m_{\mathrm{exp}}$ (kg)" over $1318$, $1192$, $1115$, $939$ — MeV. The header was wrong in the original, and the migration deletes it rather than repairing it; the MeV path ($1318\ \mathrm{MeV}\to4.307\times10^{-20}$) and the kg path ($2.3495\times10^{-27}$ kg $\to4.3067\times10^{-20}$) then agree, which is how the error was caught. `su3-representations-and-the-gell-mann-okubo…` |
| a table column carries one unit | the same page's other table had three rows in eV and the fourth in joules, under an "$E\ (\mathrm{eV})$" header: $511\ \mathrm{keV}\times\gamma(0.9)=1.172\ \mathrm{MeV}=1.8783\times10^{-13}$ J. Convert each row by the unit it is actually in; the ratio column is the check that it was the last row's unit and not its value. `the-non-relativistic-limit…` |
| a `\mathrm{}` group in a table header is a unit column | only when it is not a subscript. `\mathrm{dyn}` in `n_{\mathrm{dyn}}` is "dynamical", not the dyne, and the header extractor had no subscript exemption although the prose path had one since the eleventh session. Ten files left the failing set on the correction, all of them edits. `su3-representations-and-the-gell-mann-okubo…` |

| a remembered Planck length is the table's | it is not, and this is the session's one real failure. The remembered $l_P$, $t_P$, $m_P$ are the $\hbar$-based ones, smaller by $\sqrt{2\pi}=2.5066$ than the table's ($1\ \mathrm m=2.468\,312\times10^{34}$ not $6.187\,141\times10^{34}$; $1\ \mathrm s=7.399\,816\times10^{42}$ not $1.854\,9\times10^{43}$), and a length *cubed* carries its cube. Five pages were committed with the remembered numbers before the discrepancy was noticed — the correction is one commit and the values in §*The Conversion Entries* never moved. **The energy entries are safe to remember; nothing else is.** |
| a mirror's migrated value is its article's | not when the pair was migrated on one side only. `the-lagrangian-and-the-weak-force_simplified` carried $M_W=1.2878\times10^{-8}$ **J** from a pre-queue commit while its article still read $80.378\ \mathrm{GeV}$ — the same constant in two systems, in one pair. The sweep had been printing it as `bare 8: J` for two sessions and no session opened the pair. **A `bare` hit in a mirror is a disagreement with the article, not a formatting slip.** |
| `\pi` followed by a letter is the gate's business only when it closes a bracket | the rule fires on any letter, so products with a *variable* need the thin space too: `2\pi i\nu`, `2\pi\nu`, `2\pi\,n/\beta`, `4\pi\,M_W/g`. Six occurrences across two table rows of `ai-physics-review` and one display of the weak-force page; the gate is right and the space is the fix. |
| a logarithm's argument is a dimensionful number | and it carries no unit token, so neither instrument sees it. `dimensional-transmutation` prints `\ln(91.2/0.087)=6.95` with the energies bare: the sweep sees no shape and the gate no token, and the pair shipped both on the first pass. **After the units are gone, scan the old numerals by value**; a logarithm takes a ratio, so its value is also the check that the entries are right (`\ln(6.5353e-20/4.6400e-21)=2.6451`, `\ln(2.9801e-18/2.8428e-21)=6.9549`) |
| a field unit is a conversion the note cannot write | it can: a field is a force per charge. $E_P^{\mathrm{field}}=F_P/q_P=2.574\,302\times10^{61}\ \mathrm{V\,m^{-1}}$, $B_P=A_P/l_P=8.586\,946\times10^{52}\ \mathrm T$, and with $c=1$ the two are the same number. The Euler–Heisenberg pair closed on the derivation, not on the sentence the previous session had planned |
| a page with no Planck number needs no sentence | it can, when the pass itself put the ratio there. The Berry-phase article prints no power of ten but printed $\frac{2\pi}{h}$ twelve times; after the pass it prints $2\pi$, and the instrument's rule `needs = any hard shape or a Planck quantity` puts the sentence on it. Its mirror never carried the constant and takes none |
| a symbol slip that carries no unit is out of the instrument's reach | it is, and one had been sitting in four files since an earlier session: `\frac{1}{4\pi}\pi mc`, a momentum printed where a length belongs, produced by taking $\hbar/2\pi$ to $\frac{1}{4\pi}\pi$. Ten occurrences, four files, all now $1/m$. The sweep scores banned tokens and missing sentences; a dimensionally absurd formula with no unit in it scores nothing, so the only check is a side-by-side read of the pair |
| the Compton wavelength is $\bar\lambda_C=\hbar/2\pi mc$ | that formula is smaller than the number printed beside it by $6.3$, i.e. by $2\pi$. The wavelength the page had computed is $h/(mc)$, which in this corpus's units, where $l_Pm_P=2\pi\hbar/c$, is exactly $1/m$: $1/8.17\times10^{-15}=1.23\times10^{14}$, the printed $5.0\times10^{-21}\ \mathrm m$ in Planck units. The page printed a symbol where it had computed a number |
| an illustrative example keeps its numbers through the migration | it does not, and it should not. The mass note's check ran on $c=10\ \mathrm{m/s}$, $m=2\ \mathrm{kg}$, $p=(1,2,3)$ and returned $-400$; in ratios it runs on $3.34\times10^{-8}$, $3.67\times10^{7}$, $(0.0611,0.1223,0.1834)$ and returns $-1.50$. The round number was an artefact of the SI choice, and the check's claim ($E/c\ne m$ when $c\ne1$) survives intact |
| a heading is not a site, only the body is | it is a site. Three of the ten files this session were closed by heading or table work — `plan-of-the-action-category`'s section heading named $\hbar$, two table rows carried $h/2\pi$ — and the sweep scans both. A superseded plan is still a page |
| the frequency unit is the second entry, inverted | it is, and the reciprocal is easy to get wrong in the direction of the exponent: $1\ \mathrm{Hz}=1.351\,385\times10^{-43}$, so $1.76\times10^{11}\ \mathrm{rad\,s^{-1}}=2.38\times10^{-32}$ — a small number, not a large one |
| a power-of-ten number is a number of Planck units | it is not, and the mistake was mine. A regex for any `\times10^{n}` found 365 clean files "carrying a quantity and no sentence"; every one of the nine read was a **residual** — verified to $3.3\times10^{-16}$, preserved to $9\times10^{-16}$, agreement to $3.3\times10^{-4}$ — and the instrument's `has_quantity` already excludes them by context. The true count of files with a Planck-scale literal and no sentence is **nine**, eight residuals and one page failing on its own units. The sentence rule was right; the count was a regex |
| the span checker reads inline code | it does not, and no renderer does. A dollar sign inside backticks is a quotation of the character, and the sweep's masking step strips those spans; the checker stripped fenced blocks only, so the note's own three quotations of the defect were reported as three KaTeX failures. With inline code stripped: 1 749 spans, 0 failed, and the corpus counts unchanged |
| a review-level `mixed` hit is not work | it can be the only shape that sees a dimensionful number. `$10^{2}$ T` on `the-deleted-f-four-tower…` is a tesla and scores `mixed`, while the same page's `$cB_{\mathrm c}=1.3\times10^{18}$ V/m` scores `bare`. Tesla has no entry in §*The Conversion Entries*, so the page waits for a derived field unit rather than closing on the sentence alone |
| a number's unit can sit on its neighbour | "the two numbers `$87$` and `$142$` MeV": the unit closes the second number only, and a string replace of `142 MeV` leaves `87` standing. The sweep's `mixed` row caught the half-converted line and a scan for the old numeral caught the rest. **When a sentence lists numbers and one unit, convert them as a group** |
| a reciprocal unit takes the reciprocal entry | `\mathrm{MeV^{-4}}` coefficients of the Wilson page multiply by `1/(3.267634e-14)^{4}=8.77e53`, not by `1e-56`; the page's own ratio `1.2e8/2.54e-47=4.7e54` is the check. The same rule in reverse for a potential in `\mathrm{GeV^{-1}}`: `4.8706e18` per inverse GeV, because that entry is `1/(2\pi l_P)` |
| a `\mathrm{J}` followed by `(` or `_` is an involution, not a joule | `\mathrm{J}_{0}`, `\mathrm{J}_{J}`, `\mathrm{J}(T)` are the involution of the rotations page, and a joule is never subscripted. The gate masks that form only; measured, eight files carry it and every unsubscripted `\mathrm{J}` in the corpus is a joule. `the-rotations-the-boosts-and-the-groups` |
| `\mu\mathrm{s}` is a unit to the gate and not to the sweep | a unit written as two `\mathrm` groups matches the gate's token rule and not the sweep's, so the two instruments disagree in *opposite* directions on the same file: sweep `PASS`, gate `4` hard. The lifetime `2.1873\ \mu\mathrm{s}` is `4.0572e37`, and it would have shipped. **Read the gate's output, not only its verdict** |
| a radian is one | an angle is a ratio of two lengths, so `0.4162` rad is already the dimensionless number: delete the word and multiply by nothing. Same for `sr`. `the-rotations-the-boosts-and-the-groups` |
| the class table counts hard hits | a shape-sum includes review-level hits, and review is a question, not a number. Switching the table to the hard flag moved class A `66 → 64` at the same corpus (two `word`-only singletons), and B `116 → 114` with two pairs to C (`148 → 150`) — 325 pairs to 323, with 0 files edited. The definition is stated with the number from now on |
| 163 lines in 56 files carry an odd `$` | a display-math span that crosses a line break renders as raw LaTeX and moves no count. Found on the gauge identity, measured corpus-wide, and queued as its own pass — see §*F*. |
| the A band's 16–40 count was 43 | it is 42, and the 41+ band is 26: one pair carries exactly 41 unit occurrences, so the band edge is `>= 41` and the previous table's `16–40` was one pair too wide. |
| "unit shapes 5752" is reproducible | no: the present script gives 5030 over the physics pairs and 736 over the internal corpus for the commit the figure was quoted from ($5766$ together). From this session the number is quoted with its definition — `token+bare+hybrid+word+header+quotient`, physics pairs alone — and the internal corpus is reported separately. |
| an ampere is not an entry | it is derived, and the derivation is the entry: $1\ \mathrm A=1\ \mathrm C/1\ \mathrm s=2.874\times10^{-26}$ from $2.127\,073\times10^{17}$ and $7.399\,816\times10^{42}$. Likewise $1\ \mathrm T=1\ \mathrm{kg}/(1\ \mathrm C\cdot1\ \mathrm s)=1.165\times10^{-53}$, and then $\mathrm{A\,m^{-1}}=1.165\times10^{-60}$, $\mathrm{A\,m^{2}}=1.751\times10^{43}$, $\mathrm{kg\,m^{2}}=1.117\times10^{76}$, $\mathrm{kg\,m^{2}\,s^{-1}}=1.509\times10^{33}$. Check them against the page's own product ($2M_sV$) before trusting any of them. |
| a year is not an entry | either: $1\ \mathrm{yr}=3.1557\times10^{7}\ \mathrm s\times7.399\,816\times10^{42}=2.3355\times10^{50}$. Used once so far ($10^{34}$ yr $=2.335\times10^{84}$, in `fifty-nine-and-one`). Any time the eight entries do not name is a number of seconds. |
| a bold heading is text | the rule covers headings, captions and table headers, so a heading reading "$1$ eV" is migrated like a sentence. `the-corner-with-no-theory` had two such headings ("The electron at one electronvolt"). |
| a ratio of two dimensionful numbers is still a ratio, and the ratio must be preserved | $958/135\to3.1304/4.4113$ keeps $7.10$; $v/c$ keeps $1.98\times10^{-3}$; $M_Z/M_W$ keeps $1.1345$. If a converted ratio moves, an exponent is wrong somewhere. Convert the ratio rather than leaving $958$ bare: a reader cannot tell a mass in MeV from a count. |
| a page's own rounding does not have to close after conversion | and the report says so instead of "fixing" it: $958/\sqrt2=677$ is $0.06\%$ off; the Einstein–de Haas $\delta L/I$ is $5\%$ off its "of order"; $v^{2}/\Lambda$ is $21\%$ off the page's $0.05$ eV. Record the gap; the migration preserves it. |
| $c$ is deleted when it converts two coordinates, kept when it is what the equation is about | `the-einstein-de-haas` writes $r'_t=c\,t$ and $c\,d/dr'_t$ at thirteen sites: with $c=1$, $r'_t$ is the time and the factor is $1$, so it goes. `the-effective-optical-metric` writes $c$ into the metric's null structure, where $c=1$ erases the statement, so it stays. The test is what the page would lose. |
| the one-sided pair has now appeared twice | `the-lagrangian-and-the-weak-force` (J against GeV) and `the-w-and-z-bosons` (mirror $v=3.9449\times10^{-8}$ **J** beside its own $v=246.22\ \mathrm{GeV}$). **Before editing a pair, diff the two files' constants.** A mirror that has been migrated to SI while its article has not is the shape to look for. |
| the class-A 6–15 band is now held shut | its last two pairs are the two held pages (darwin 6 units, `electromagnetism-in-media` 10). The unheld queue's head is the 16–40 band, so a session that opens only 6–15 pages now has nothing to do. |
| a unit can live in the title | `__…the Pole at Twenty-Eight GeV…__` is a level-1 heading, in both files, and **neither instrument reads `#`**: the sweep does not class a title line as `header`, and the gate's `word` shape caught the same string only where the body repeated it. Migrate the title by eye and keep the body's number |
| a page's own conversion table is not converted | "the conversion is `1 MeV = 1.782661921e-30 kg`" is an identity between two old units; in the new system both sides are numbers and the sentence is a tautology. **Delete it** and print the masses directly |
| a cubic unit carries its exponent | `1.34e-82 kg³` → `8.2527e-61`, and the page's cube root checks it: `(8.2527e-61)^(1/3)=9.376e-21` against the converted root `9.3758e-21`. Converting the base and dropping the exponent is invisible in the digits and fatal in the root |
| a Planck anchor need not be 1 | `1.22e19` GeV is `0.3987`, and `1/0.3987=2.508≈√(2π)`: the corpus uses `h=1`, not `ħ=1`, so the mass in `G` is `1/√(2π)` of the energy unit. **A number below one at the Planck scale is a convention; check `√(2π)` before "fixing" it** |
| a prefactor in an exponential is converted, the exponent is not | `M_pole=2.33e5 e^{-9.014}` → `7.6136e-15 e^{-9.014}`, and `e^{645.8}=10^{280.5}` stays whole while `10^{280}` GeV → `3.2676e260`. Split one display into scale and exponent and convert only the scale |
| two units, one scale | `200 MeV` and `0.2 GeV` are the same `Λ_QCD` and both become `6.5353e-21`; `250 TeV` is `M_VR`. The dimensionless form **merges scales a page wrote twice without saying so**, and a mismatch is an error in one entry |
| an SI unit among high-energy units is a stopped conversion | `$1.426\,13\times10^{-25}$ kg` on a page whose every other scale is TeV is the $M_Z$-in-kg fingerprint again: a unit that is not the page's native one is where a pass stopped. Check it against the page's own entry, $1.426\,13\times10^{-25}\times1.833\,009\times10^{7}=2.6141\times10^{-18}$, which is the $W$'s mass, and against $M_{\mathrm{VR}}/m_{\text{composite}}=3125$, the "more than three orders" the page claims |
| a length page checks itself several times over | $\varepsilon=\lambda/(2\pi L)$ converts both lengths and the answer is unchanged; four such ratios on one page (`the-ray-limit…`). **Convert every length on a length page and read the ratios** — one wrong entry fails three of them |
| `rad` is not a unit and is not deleted | a radian is a length over a length, so $3.8\times10^{-11}$ rad is already a pure number. Keep it; the sweep reports it as `angle` (review). **A frequency is the contrast: an inverse time is converted** |
| a reciprocal pair of entries must multiply to one | $\delta\rho=N_cG_Fm^2/(8\sqrt2\pi^2)$ needs $G_F$ in $\mathrm{TeV}^{-2}$ and $m^2$ in mass²: $1.0924e34\times(5.64e-18)^2=0.3478$. **A dimensionless combination of two converted numbers is a test neither number can pass alone** |
| a squared or cubed unit is checked by its own base | $9.47e-50\ \mathrm{kg}^2\to3.1818e-35$ against $m_t^2=3.1842e-35$; $1.34e-82\ \mathrm{kg}^3$ checked by the page's cube root. **Fold the power into the entry and look for the page's own base or root** |
| a table row can mix two units on one line | `$M_W$, $M_Z$ | $80.377$ and $1.62557e-25$ kg`: the conversion says which is which ($M_Z$ = $91.1876$ GeV exactly). **Never assign the unit by position** |
| a page already migrated fixes its neighbours' digits | adopt $G_F\to1.0924e34$, $v\to8.0456e-18$ from the $W/Z$ page rather than recomputing, so companion pages cannot drift |
| prose states a unit as a tolerance | "quoted to the kilogram" is not a shape either instrument sees; it becomes "to four figures" |
| a word that reads as a unit is worth a synonym | "a meter of chiral structure" is a gauge; "a measure of" is correct and unambiguous |
| a mixing factor is not a unit | `$M_X\gtrsim271\,C\ \mathrm{TeV}$` is $271$ TeV times a generation-mixing factor, so it becomes `$M_X\gtrsim8.8553\times10^{-15}\,C$` and $C$ stays outside the number. **Pattern the whole product, not the number and its unit**; a replace of `271 TeV` alone leaves the factor on the wrong side of the number |
| a statement about printed numbers is rewritten, not converted | `$\gamma=5/3$, $10/\gamma=6$, $6/\gamma=3.6$` is a relation among numbers the page prints, so it takes the converted numbers on both sides: `$2.4683\times10^{35}/\gamma=1.4810\times10^{35}$`, `$1.4810\times10^{35}/\gamma=8.8859\times10^{34}$`. Leaving `10` and `6` states a relation the page no longer contains |
| the convention sentence must not land inside a list | on the gauge-groups mirror the first Planck number is inside a list of band descriptions; the first insertion sat between items 1 and 2. **Put it above the structure**, never between two items of it |
| a report quotes hard, and says so | the reports' first drafts quoted the sweep's `TOTAL` row, a shape-sum including review; the table's numbers are hard. `length-contraction` is 15 hard rows and 20 unit sites, `the-relativistic-exchange…` 9 and 20. The pair header now names both |
| §*H* item 3 lists $\beta=v/c\to\beta=v$ inside a $c$-pass | **it is right, and §What Is Left Alone was wrong.** The Planck velocity is $l_P/t_P=c$, so $v$ is already $v/c$ and the quotient prints a division by $1$ — the $m/m_P$ case. The authority's "it removes the units in which they were quoted" says the same thing: the ratio was always there, so the units come off and $\beta=v$ is what is left. The authority page itself still prints $v/c$ twice, which is §*F* again and not an exemption. **The sweep cannot see any of this**: `AUX = {"c"}` in `migration_sweep.py` makes $c$ legal inside a compound unit and invisible alone, so **436 $v/c$ occurrences across 141 files sit inside pages counted clean** — the largest blind spot measured so far, and it belongs in the queue, not in the exemption list |
| `\\,?` in the `action` rule matches an optional thin space | it did not: `\\,?` is "a backslash, then an optional comma", so `h c`, `h f` and `h\nu` written without a thin space were invisible. `(?:\\,)?` is the intended form, and the corpus carried **489** such sites in **158** files. Every action count before this correction is a lower bound |
| `--json OUT` writes the JSON and reports the files | the flag and its value were pushed into the file list: the sweep read OUT as a path, found nothing, and died before writing. They are now lifted before the list is built |
| an `h` before a fixed letter is the action constant | not when the letter is a name. The `h\nu\nu` of `the-hff-pieces` is the **Higgs**–neutrino–neutrino vertex and its title's `hff` is Higgs–fermion–fermion; both were exempted from the plain-$h$ pass and stay as written. A substitution driven by a rule instead of read on the page makes that page say something false |
| a `\frac{h c}{X}` substitution can write `\frac{}{X}` | it can, and the sequence as first written did; the emitting rule now writes `1` when the numerator's remainder is empty, and the brace-balance check on the candidate is what caught it |
| a control word can be followed by a letter | it cannot. `2\pi i` emitted as `2\pii` and `2\pi Q` as `2\piQ` are undefined control sequences, and the renderer refused ten spans before the thin space (`2\pi\,i`) repaired them. **Any automated rewrite over `\pi` must be rendered, not grepped** 

| a class count is quoted without its unit | C is 84 pairs any-side and 66 union **at the same corpus state**. Both were printed as "the class C count", and the difference read as a contradiction for two sessions. A pair counts as *C* if any one of its files has only the constant left (84) or if both do (66); the queue uses the union. Quote the definition or the number means nothing |
| $\nu_m=mc/h$, $h^{2}$, $d^{4}p/h^{4}$ are not shapes | the action rule needs a product or the $\frac{h}{2\pi}$ bracket. `the-klein-gordon-propagator…` was opened as two sites, edited, and **passed the sweep with about twenty $h$'s on the page** — the file moved to clean while it still divided by the constant. It was reverted whole, and the detector is now the next instrument job (§*F*) |
| a page can state the convention wrongly | `the-density-and-the-action-of-qcd…` said "**With $\hbar=c=1$**", which is not this corpus's convention: $h=1$, so $\hbar=1/2\pi$. Its "a reader restoring $\hbar$ multiplies the density by $1/\hbar$" becomes $2\pi$, and the exponent $i/\hbar$ becomes $2\pi i$. **A page's own statement of the units is a site, and the most dangerous one**, because it teaches the reader the wrong factor |
| "the count does not contain $\hbar$ (a unit)" is false after the pass | on the same page's mirror: $\hbar$ is then a number, $1/2\pi$. The clause becomes "the action constant — a number, $1/(2\pi)$ —", and the count still does not contain it |
| a display can be missing the $2\pi$ its prose supplies | `the-klein-gordon…` printed $\theta=p\cdot x/h$ where the prose said "over $h/2\pi$" and the mirror printed $2\pi p\cdot x/h$. $p\cdot x$ has the dimension of action, so $p\cdot x/h$ is off by $2\pi$; under $h=1$ the correct form is $2\pi\,p\cdot x$. Recorded, not repaired with the pair reverted |
| the `h\nu` alternative cannot fire on three field names | it can: `h\nu\nu` in `the-hff-pieces` is the Higgs and two neutrinos, and four sites of the pair were read as the constant times a frequency. The rule now refuses a `\nu` that follows a `\nu`, and the pair is clean with no edit |
| a bulk substitution of $\nu_m=\frac{mc}{h}$ moves pairs | it moves sites. Forty were written and **one** page closed on it (the chiral theory, whose only defect it was); the other thirty-nine sat in pairs failing on something else, which is the difference between 220 sites and 26 pairs |
| $\hbar^{2}$ written as $\frac{h^{2}}{4\pi^{2}}$ is a form that needs no reading | it is, and 180 sites were written blind on that reasoning. The renderer then refused one of the sixty-five files, and the file was already broken — twelve spans of prose carrying inline math inside display blocks — so the bulk pass left a page that the next session must not read as damage |

**What is verified and unchanged.** The eight conversion entries, to six figures: $\mathrm{m}\ 2.468\,312\times10^{34}$, $\mathrm{s}\ 7.399\,816\times10^{42}$, $\mathrm{kg}\ 1.833\,009\times10^{7}$, $\mathrm{K}\ 2.815\,830\times10^{-33}$, $\mathrm{J}\ 2.039\,497\times10^{-10}$, $\mathrm{C}\ 2.127\,073\times10^{17}$, $\mathrm{GeV}\ 3.267\,634\times10^{-20}$, $\mathrm{TeV}\ 3.267\,634\times10^{-17}$. The warning about $E_P$ holds exactly: $3.060\,318\times10^{19}\ \mathrm{GeV}$ is $\sqrt{2\pi}\times1.220\,9\times10^{19}$, so a page citing the reduced value converts to $0.3987$ and keeps its meaning.


## Instrument note: the hyphen (recorded with `the-curved-dirac-operator-and-its-square`)

`in seconds` fired on "in second-hand accounts". The `WORD_CTX` patterns now close a unit word on a hyphen as well as on
a letter, `(?!-?[A-Za-z])`, so compounds (`second-hand`, `metre-stick`) are prose and the prepositions, counts and
numerals still license the unit reading. The corpus prints no compound unit adjectives, so no legitimate site is lost.

