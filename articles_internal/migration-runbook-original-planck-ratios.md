# __Migration to Original Planck Ratios: The Runbook__

Internal working note, 2026-12-06. **This is the operating document for the agents who run the migration.** It replaces *Migration to Original Planck Ratios: Step One, the Procedure*, which argued the convention and never said how to execute it.

**Read §1 to §4 once. Read §5 to §9 every time you take an article.** Sections 2 and 6 are the ones that prevent the failure already on record.

## 1. The Job

**The end state.** A corpus in which no dimensional quantity survives and no scale is printed. Every number in a migrated article is a pure number; every letter names a quantity of one dimension and stands for its value in the Planck unit of that dimension.

**The convention, in one line.** The corpus is written in the original Planck units of 1899, so the division by the Planck unit was performed by the choice of units and is never printed. The letter $m$ is the mass in Planck masses before anything is edited; the migration removes the units in which that ratio was quoted, not the ratio.

**The invariant, and it is the whole acceptance test.** No dimensional quantity in the algebra; no printed scale; no unit token outside a sentence that names the unit.

**What it does not do.** It introduces no head-matter and no per-article declaration. The units are the convention the corpus is written in, not a setting an article adopts.

**Six forms, and their verdicts.** Every expression an article contains falls in one of these rows, and no other.

| Form | Verdict |
|---|---|
| $m$, $E$, $r$, $t$, $T$, $q$ | the convention: the letter is already the ratio |
| $m/m_P$, $E/E_P$, $r/l_P$ | **correct arithmetic, failed migration**: it prints the denominator the convention has already divided by |
| $E/m_P$, $m/E_P$ | **wrong**: the dimensions do not meet, $E/m_P$ leaving $\mathrm{L}^{2}\mathrm{T}^{-2}$ and $m/E_P$ its inverse |
| $l_P^{2}\Box_\Phi$, $\dfrac{1}{l_P}\lambda$ | **wrong**: a scale printed on an operator or on a letter |
| $\alpha$, $v/c$, $m_e/m_p$, an angle, an efficiency | already a number: leave it alone |
| $9.109\,384\times10^{-31}\ \mathrm{kg}$ | **wrong**: a value in a unit of measurement |

**The second and third rows are why this is not a search and replace.** The second is invisible to a token scan. The third is invisible to arithmetic, because $E_P=m_Pc^{2}$ makes $E/m_P$ and $E/E_P$ give the same digits — the dimension is the test, never the number.

## 2. The Failure on Record

**A migration of 48 articles was run and reverted across 540 files on 2026-12-06.** It was reverted because of four defects, and all four are still available to repeat. Read them before the first edit.

**Defect 1 — two systems in one display.** The file printed

$$
\delta m_H^{2}=\frac{2.489}{16\pi^{2}}\left(1.22\times10^{19}\right)^{2}=1.577\times10^{-2},
$$

with the left side in $\mathrm{GeV}^{2}$ and the right side a pure number. The $1.22\times10^{19}$ is $E_P$ in $\mathrm{GeV}$ and was left standing inside a display that claimed to be converted. **A display is migrated whole or not at all;** a half-converted display is worse than an unmigrated one, because it looks finished.

**Defect 2 — the prose stopped meaning anything.** "New physics at $8.191\times10^{-17}$ costs nothing" replaced "new physics at $1\ \mathrm{TeV}$ costs nothing". The number is correct and the sentence is unreadable, because nothing on the page says what $8.191\times10^{-17}$ is. **§4 is the fix and it is mandatory:** every ratio a reader meets carries its name.

**Defect 3 — a regex edited algebra.** $E/(mc^{2})$ became $E/(m^{2})$: the $c$ was deleted, the power that belonged to the $c$ was orphaned on the $m$, and the result has the right dimension and the wrong expression. **No numeric or symbolic rewrite is applied by pattern. Each display is read, rewritten by hand, and its dimension checked on both sides.**

**Defect 4 — 48 articles in one commit.** The rollback cost the whole corpus and could not be taken in pieces. **One article pair per commit, always.**

**Defect 5 — the wrong Planck energy, and it is the one that still looks right.** The same pass turned $1\ \mathrm{TeV}$ into $8.191\times10^{-17}$, which is $1\ \mathrm{TeV}$ divided by $1.22\times10^{19}\ \mathrm{GeV}$. That is the textbook Planck energy, and it is $\sqrt{2\pi}$ times too small for this corpus, because the corpus builds its units from $h$ and the textbook value is built from $\hbar$. The correct ratio is $3.268\times10^{-17}$, and the wrong one differs by a factor $2.5$ that no dimensional check will ever find. **The scale is $3.060\times10^{19}\ \mathrm{GeV}$; if a number in your notes came from $1.22\times10^{19}$, it is wrong.**

## 3. The Numbers

**The five constants the units are built from,** CODATA 2019, with $c$, $h$ and $k_B$ exact by definition and $G$ measured:

| Constant | Value |
|---|---|
| $c$ | $299\,792\,458\ \mathrm{m\,s^{-1}}$ |
| $h$ | $6.626\,070\,15\times10^{-34}\ \mathrm{J\,s}$ |
| $G$ | $6.674\,30\times10^{-11}\ \mathrm{m^{3}\,kg^{-1}\,s^{-2}}$ |
| $k_B$ | $1.380\,649\times10^{-23}\ \mathrm{J\,K^{-1}}$ |
| $\epsilon_0$ | $1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$ |

**$\epsilon_0$ is the unrationalized one, and this is the single most likely place to import a wrong number.** It is $4\pi$ times the SI permittivity, because the corpus's Coulomb law is $F=q_1q_2/(\epsilon_0r^{2})$ with no factor in front. A rationalized $\epsilon_0$ from a table gives a charge unit that is wrong by $\sqrt{4\pi}$ and no display will tell you.

**The scales follow from the constants, and the corpus reads $h$ where other tables read $\hbar$:**

| Scale | Definition | Value |
|---|---|---|
| $l_P$ | $\sqrt{hG/c^{3}}$ | $4.051\,351\times10^{-35}\ \mathrm{m}$ |
| $t_P$ | $l_P/c$ | $1.351\,385\times10^{-43}\ \mathrm{s}$ |
| $m_P$ | $\sqrt{hc/G}$ | $5.455\,512\times10^{-8}\ \mathrm{kg}$ |
| $E_P$ | $m_Pc^{2}$ | $4.903\,170\times10^{9}\ \mathrm{J}$ |
| $T_P$ | $E_P/k_B$ | $3.551\,351\times10^{32}\ \mathrm{K}$ |
| $q_P$ | $\sqrt{\epsilon_0hc}$ | $4.701\,297\times10^{-18}\ \mathrm{C}$ |
| $p_P$ | $m_Pc$ | $16.355\,21\ \mathrm{kg\,m\,s^{-1}}$ |
| $F_P$ | $c^{4}/G$ | $1.210\,256\times10^{44}\ \mathrm{N}$ |
| $A_P$ | $p_P/q_P$ | $3.478\,873\times10^{18}\ \mathrm{Wb\,m^{-1}}$ |

**$E_P=3.060\,318\times10^{19}\ \mathrm{GeV}$ is the number most conversions need, and it is the one that caused Defect 1.** Every $\mathrm{GeV}$, $\mathrm{TeV}$ and $\mathrm{MeV}$ in the corpus divides by a power of it.

**Ratio equals value divided by scale, and nothing else.** 1 TeV is $1.602\,177\times10^{-7}\ \mathrm{J}$, so $1\ \mathrm{TeV}/E_P=3.267\,635\times10^{-17}$; $1\ \mathrm{kg}/m_P=1.833\,009\times10^{7}$; $1\ \mathrm{m}/l_P=2.468\,313\times10^{34}$; $1\ \mathrm{K}/T_P=2.815\,830\times10^{-33}$; $1\ \mathrm{C}/q_P=2.127\,073\times10^{17}$.

**Every value is computed, never typed.** Copy this once per session and use it for every row of §5 step 3. If a number in the article cannot be produced by this script, it is not migrated yet.

```python
import math
c, h, G, kB = 299_792_458.0, 6.626_070_15e-34, 6.674_30e-11, 1.380_649e-23
eps0 = 1.112_650e-10                      # unrationalized: 4*pi*8.8541878128e-12
eV   = 1.602_176_634e-19
lP = math.sqrt(h*G/c**3); tP = lP/c;  mP = math.sqrt(h*c/G)
EP = mP*c*c;              TP = EP/kB; qP = math.sqrt(eps0*h*c)
pP = mP*c;                FP = c**4/G; AP = pP/qP

SCALE = {"m": lP, "s": tP, "kg": mP, "J": EP, "K": TP, "C": qP}

def ratio(value, unit):
    """a value in the named SI unit -> the pure number the article prints"""
    return value / SCALE[unit]

def energy(value, unit="GeV"):
    """an energy in eV, keV, MeV, GeV or TeV -> the ratio E/E_P"""
    step = {"eV": 1.0, "keV": 1e3, "MeV": 1e6, "GeV": 1e9, "TeV": 1e12}[unit]
    return value * step * eV / EP

print(f"E_P in GeV {EP/eV/1e9:.6e}   1 TeV -> {energy(1,'TeV'):.6e}   246.22 GeV -> {energy(246.22):.6e}")
print(f"electron -> {ratio(9.109_383_701_5e-31,'kg'):.6e}   Compton -> {ratio(2.426_310_238e-12,'m'):.6e}")
```

**The precision rule.** A ratio carries the same number of significant figures as the value it replaces, at least three in a table, and never more than the scale itself is known to. A source that says $1\ \mathrm{TeV}$ gives $3.3\times10^{-17}$; a table that says $1.00\times10^{6}$ in $\mathrm{GeV}^{2}$ gives three figures.

**The SI value does not go in the article.** It goes in the commit message and the report, as the audit trail. A reader who finds a kilogram or a metre inside a migrated article has found an unfinished article.

## 4. The Presentation Contract

**A ratio with no name is a number nobody can use.** This is Defect 2, and it is fixed by one device applied consistently.

**The landmark table.** An article that quotes more than three dimensional values opens its first numeric section with one small table naming, in words, each scale its prose will use. Ratios only, no units:

| name | ratio |
|---|---|
| the electroweak scale, $v$ | $8.046\times10^{-18}$ |
| the top mass, $m_t$ | $5.653\times10^{-18}$ |
| the Planck scale | $1$ |
| new physics at 1 TeV | $3.268\times10^{-17}$ |

The prose then says "at the electroweak scale" and "at 1 TeV", never a bare mantissa where a physical thing is meant. The reader who wants the number has the table; the reader who wants the argument has a word.

**Naming the unit beside a number is not a defect; it is the convention working.** The line is drawn by the presence of a number: "the mass is $1.669\,758\times10^{-23}$ Planck masses" is correct, because the number is the ratio and the unit says which dimension it counts. "The mass is one Planck mass" is a defect, because the unit has taken the number's place.

**A table header names the dimension, the cells carry the numbers.** `| $\Lambda$ | $m_{\tilde t}$ (kg) |` becomes `| $\Lambda/E_P$ | $m_{\tilde t}/m_P$ |` — or, once the landmark table has fixed the names, `| $\Lambda$ | $m_{\tilde t}$ |` with the ratio stated in the caption. A column headed "length in metres" is a defect with no unit token in it.

**The SI column is a scaffold and it comes down.** It checks the arithmetic while the article is being migrated and it does not survive.

**A migrated article reads as it did.** Same claims, same order, same conclusions, same citations, same length within ten per cent. The migration changes what is printed, never what is argued. **If a rewrite changes a sentence's meaning, the article is blocked (§8), not improved.**

## 5. The Per-Article Procedure

**Nine steps, and every one of them leaves an artifact.** The artifacts are what the report is assembled from, and they are why the work is auditable.

**Step 0 — Read the article whole, and edit nothing.** Both files of the pair: `articles_physics/<slug>.md` and `articles_physics_simplified/<slug>.md`. Write down: the claim, the symbol table, the list of displays, the list of tables, every number in prose, and the links. If the article is longer than four hundred lines, read it in two passes rather than skimming once.

**Step 1 — Classify every letter.** One line per letter, from the article's own symbol table: **dimensional** with its dimension, **dimensionless**, or a **constant**. This is the step that goes wrong. A letter that the article uses in two senses is a block, and §8 says so.

**Step 2 — Declare the field's dimension, or stop.** If the article carries a field, read its dimension from the kinetic term: $\int d^{4}r\,\partial\Xi\,\partial\Xi$ is dimensionless in the action's units, so $[\Xi]=\mathrm{L}^{-1}$. A field entering linearly and homogeneously cancels every scale put on it, so the equation does not fix the dimension and the kinetic term must. **No kinetic term and no statement of the dimension means the article is blocked before any edit.**

**Step 3 — Build the number table.** One row per dimensional value the article prints: as printed, its SI value, its scale, its ratio computed by the §3 script. This note is the only place SI appears, and it is the source of the commit message.

**Step 4 — Rewrite the displays, one at a time.** Use §6. After each display, write the dimension of the left side and of the right side in your notes; they must be the same, and both must be dimensionless unless the display is an identity between two numbers of one dimension, in which case both sides carry that one dimension. **A display you cannot dimension on both sides is a display you have not understood.**

**Step 5 — Rewrite the tables.** Every numeric column becomes a column of ratios, with the dimension in the header and the unit named once in the caption or the landmark table. Delete the SI column.

**Step 6 — Rewrite the numbers in prose.** A first mention carries the ratio and the scale's name; a repeated mention carries the name alone. Add the landmark table if the article quotes more than three dimensional values.

**Step 7 — Run the gate.** §7, both files, zero hard hits, then KaTeX. Do not proceed while it fails.

**Step 8 — Write the report and commit.** §9.

**The pair is one unit of work.** The simplified mirror is rewritten from its own sentences, not copied from the full article: the ratio form has to read at that register. Both files go in one commit, so a revert is atomic per article.

## 6. Rewriting a Display, by Category

**Seven cases cover the corpus. Each is stated with the trap it hides.**

**A law loses its constants.** Because $c=G=h=k_B=\epsilon_0=1$ in these units, $r_s=2GM/c^{2}$ is $r_s=2M$, $E=mc^{2}$ is $E=m$, and $E=k_BT$ is $E=T$. Nothing is set to one by hand; the units were built on the constants, so the constants read $1$ and are absent. **Trap:** an article that keeps $G$ or $c$ in the display has copied the SI form and hidden the units behind the letters.

**A derivative is already per Planck length.** With $r$ in Planck lengths, $\partial/\partial r$ is dimensionless and a second derivative is too, so the d'Alembertian needs no factor. **Trap:** $l_P^{2}\Box_\Phi$ is the same defect as $l_P^{2}m$ for $m$ — the scale was absorbed when the coordinate was chosen, and printing it again is a failure.

**A field's dimension is declared once and the display carries none.** The canonical scalar is $[\Xi]=\mathrm{L}^{-1}$, so its number is $\Xi$ in units of $1/l_P$; the article says so once, in the sentence that introduces the field, and thereafter prints $\Xi$ bare.

**The box takes a wave number, and the turn is a conversion.** The letter in $(\Box_\Phi-\kappa_m^{2})\Xi=0$ is the angular wave number in Planck units, not the mass ratio. $\kappa_m$ is a full turn times $m$: for the electron $m=1.669\,758\times10^{-23}$ and $\kappa_m=1.049\,140\times10^{-22}$. **Trap:** writing $(\Box_\Phi-m^{2})\Xi$ loses the turn and cannot be repaired by inspection, because the digits look right and only the row is wrong.

**A measure, an operator and a correlator carry no factor.** Each $d^{4}r$ is a four-volume in Planck units, each $\Box_\Phi-\kappa_m^{2}$ is an inverse length squared in Planck units, each field is an inverse length; the product is a pure number and the amplitude is a number of Planck units of the amplitude's dimension, named once in the sentence that quotes it. **Trap:** the old notation put $l_P^{4N}$, $l_P^{-2N}$ and $l_P^{-N}$ in front and cancelled the leftover power on the left. Here there is nothing to cancel because there is nothing printed.

**A numeric table becomes a table of ratios.** Every cell is divided by the scale of its column, the header names the dimension, the SI column is deleted. **Trap, and it is Defect 1:** one row of a half-converted table is worse than an unconverted table.

**A number in prose becomes a ratio and a name.** $2.818\times10^{-15}\ \mathrm{m}$ is $6.9556\times10^{19}$ Planck lengths; $3.484\times10^{-12}\ \mathrm{MeV}$ is $1.1384\times10^{-34}$ Planck energies; $9.109\,384\times10^{-31}\ \mathrm{kg}$ is $1.669\,758\times10^{-23}$ Planck masses. **Trap, and it is Defect 2:** a ratio with no name in the sentence or in the landmark table is unreadable and is not finished.

## 7. The Gate

**One command per file, and no commit while it fails.**

```
python3 articles_internal/migration_gate.py articles_physics/<slug>.md
python3 articles_internal/migration_gate.py articles_physics_simplified/<slug>_simplified.md
```

**Six checks, each with the defect it catches.**

| check | catches |
|---|---|
| 1 unit tokens | any $\mathrm{kg}$, $\mathrm{GeV}$, $\mathrm{cm}$ left in the file |
| 2 bare unit | a unit printed after a number or after a display, outside math — `$m=1.67\times10^{-27}$ kg`; the old scan missed this and certified a converted article that was not |
| 3 printed scale | $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$, $p_P$, $A_P$, $F_P$ inside a display |
| 4 mixed display | a display holding both a unit token and a ratio — Defect 1, caught mechanically |
| 5 algebra suspects | a quotient by a square, an orphan power, $\hbar$, $h/2\pi$, an empty denominator |
| 6 dead links | a relative link whose `.md` is not on disk |

A hit is a question, not a verdict: `$\mathrm{C}$` is also a counting constant, `$N$` is also a number, `$T$` is also a temperature letter. Read every hit, dismiss the symbol collisions in the report, and the surviving count must be zero.

**The gate cannot see the whole criterion, and the gap is where an article passes while being wrong.** Four defects carry no token: a printed $l_P$ on an operator, a quotient $Q/Q_P$ inside a display, a column headed "length in metres", and a phrase where a number belongs. Checks 3 and 4 catch the first and part of the second; the third and the fourth are found by the hand pass below, which is why step 1 is not optional.

**The hand pass, and it is one pass.** Read the article's symbol table row by row. Every row naming a dimensional quantity must come out as a number of Planck units with the ratio check of §5 step 3 behind it. A zero gate with a symbol table still in dimensions is a failed migration that the gate calls clean.

**The gate is for the corpus, not for this note.** `migration_gate.py` will fail on this runbook and on the audit records, by design: they quote the defects they forbid. Run it on `articles_physics/` and `articles_physics_simplified/` only.

**Then KaTeX.** Every `$…$` and `$$…$$` span must render:

```
node /tmp/ktx/check2.js articles_physics/<slug>.md
```

It prints `checked N spans, 0 failed`. A non-zero count is a hard failure; fix the math, do not retry.

## 8. When the Article Blocks

**Three blocks, and all three are recorded rather than worked around.** A block is a statement about the article. The article stays exactly as it is, the block is written into the report, and the next article is taken.

**The field's dimension is undeclared and unreadable.** A correlator, an amplitude, a vertex function or a functional integral needs the field's dimension. If the kinetic term is there, the dimension follows and there is no block. If it is absent, every display built from the field is unconvertible, and converting the rest would leave the article half-migrated.

**The display is malformed in the source.** Rows of a matrix of different lengths, a bracket that closes nothing, a sum of objects of different rank. The migration rewrites numbers; it does not repair algebra, and a migrated display of a broken one hides the break under new notation.

**The letter carries two objects.** A letter that is a mass in one display and a wave number in the next cannot be given one row in step 1. The recurring case is $m$ inside $\Box_\Phi-m^{2}$. Record it; the article's notation is repaired before the migration, not during it.

**Do not improvise a fourth block.** If an article does not fit the three, it is a defect in this runbook: record the case and report it rather than inventing a rule that the next agent will contradict.

## 9. Commit, Report, Rollback

**One article pair per commit. Never a batch.** Defect 4 is the reason, and the reason is that a batch cannot be reviewed, cannot be reverted in pieces, and cannot be spot-checked.

**Branch.** `migrate/ratios`, cut from the current `purge/hats` head. Do not work on `purge/hats` itself and do not interleave with another campaign.

**Message, in this form:**

```
Migrate <slug> to original Planck ratios

<one sentence naming what the article argued in units and now argues
in ratios.>

Gate: units 0, bare 0, scale 0, mixed 0, algebra 0, links 0, KaTeX N/0.
Symbol collisions dismissed: <list, or none>.
Blocked: <what, or none>.

SI values replaced (audit trail, not published):
  1 TeV -> 3.267 635e-17 E_P
  1.00e6 GeV^2 -> 6.709 4e-33 E_P^2
```

**Report.** One file per article at `articles_internal/migration-reports/<slug>.md`, written from the artifacts of §5: the symbol classification, the number table, the six gate results, the collisions dismissed, the blocks, and one paragraph on what was hard. The report is the only thing that makes the batch reviewable later, and it is what a reviewer reads instead of the diff.

**A tag per finished bucket,** so a bucket can be reverted as a unit if its pattern turns out to be wrong: `ratios/bucket-<name>-done`.

## 10. Work Order

**The corpus, measured 2026-12-06.** Cost is unit tokens plus mantissas in the full article; the simplified mirror is usually half of it.

| bucket | articles | what it means |
|---|---:|---|
| no token, no mantissa | $656$ | symbol-table read only, links checked |
| 1–10 | $250$ | one or two tables |
| 11–40 | $112$ | a numeric section |
| 41–100 | $22$ | the article's spine is numeric |
| over 100 | $5$ | `the-three-wavenumbers-of-a-particle` $382$, `hadron-structure-from-qcd` $154$, `the-landau-pole` $123$, `an-introduction-to-flavour` $96$, `the-duration-of-the-primordial-phase` $89$ |

**The heavy tail first.** The $27$ articles over 40 carry most of the risk and little of the count; doing them first means the pattern is settled before it is applied three hundred times. `the-three-wavenumbers-of-a-particle` is the single most consequential article in the set — it defines the three wave numbers the rest of the corpus cites — and it is also the hardest.

**Pilot before the tail.** Three articles, one commit each, reviewed before anything else is touched: `the-hierarchy-problem-and-naturalness` (all four defects live here), `frame-and-metric-conventions` (symbolic, no numbers), `introduction-to-the-biquaternion-universe` (two tokens, prose). If the pattern is wrong, it is wrong on three articles.

**Exempt, and the exemption is written down so it is not mistaken for an unfinished article.**

- `physics-units-and-the-original-planck-units` — the definitional source. Its SI values *are* the definitions; replacing them with the ratio $1$ would delete the article's content and every scale the other articles divide by.
- `articles_external/` — other authors' conversions, out of scope.
- `articles_internal/archives/` — a record of a former tree, not a live article.
- `articles_internal/audits/` — records of passes already run. They are history; repairing their links is allowed, rewriting their units is not.

## 11. What the Reviewer Checks

**Not the diff.** The report, then three spot reads, then the gate output.

1. Does the article still argue what it argued? §4, last paragraph.
2. Does every ratio a reader meets have a name? §4, landmark table.
3. Is any display half-converted? §2, Defect 1.
4. Is the symbol table clean, not just the token count? §7, hand pass.
5. Are the numbers reproducible from the §3 script?

**A bucket is done when every article on it is committed, every report is written, every gate is green, and `git status` is clean.**

## Further Reading

- *Physics Units and the Original Planck Units* — §*The Original Planck Units: The 1899 Set* the scales, §*The Physics Dimensions* the five dimensions, and the object-to-unit table.
- *Common Elements Conventions* — the glyph catalogue, the operators and the four-vector components.
- *Migration Shards: Step One* — the shard assignment and the census this work order is drawn from.
- *The Three Wave Numbers of a Particle* — $\lambda_m$, $\lambda_\Phi$, $\lambda_t$ and the angular wave number used in §6.
