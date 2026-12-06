# __Migration to Original Planck Ratios: The Runbook__

Internal working note, 2026-12-06. The operating document for the agents who run the migration.

**One instruction governs every page of this work.** *Physics Units and the Original Planck Units*, §*The Original Planck Units: The 1899 Set*, states the rule in bold: **the letter is the ratio, and no denominator is written.** The migration applies that rule to the corpus. It never restates it, never decorates it, and never prints the quotient it forbids.

## 1. What Is Being Done

**One sentence.** Every dimensional quantity in the corpus becomes the pure number it already is in the Original Planck Units, and every unit of measurement is deleted.

**The convention is not introduced by this work.** The corpus already claims it. $m$ is the mass in Planck masses, $r$ the length in Planck lengths, $E$ the energy in Planck energies, $q$ the charge in Planck charges, and the same for time and temperature. The choice of units performed the division once; the letter carries the result; nothing else is written.

**Therefore there is no object called "the ratio $E/E_P$".** There is $E$, and $E$ is a number. An agent who writes $m/m_P$, or heads a column $E/E_P$, or builds a table of ratios, has printed the denominator the units have already divided by. That is not a smaller defect than a stray kilogram; it is the same defect wearing the other mask, and the units article names it in the same paragraph that names the kilogram:

> Writing $m/m_P$ would print the denominator the units have already divided by, and writing $m$ in kilograms would print a quantity the units have already removed.

**What a migrated article contains.** Letters that are numbers. Numbers that are numbers of Planck units, with the dimension named in words once where a reader needs it. No metre, second, kilogram, kelvin, coulomb, joule, pascal or electronvolt. No $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$ anywhere in a display. No sentence explaining the convention, because the convention is the corpus's and is stated once, in the units article.

**The acceptance test.** A reader who has read the units article meets no quantity in the migrated article whose unit is not already the Planck unit of its dimension, and no quotient telling him what that unit is.

**What this work does not do.** It puts no head-matter on an article, and no declaration: the units article says the reminder sentence is "not stamped at the head of every article". It puts no SI column, no conversion table and no table of ratios on an article. It changes no claim, no symbol, and no conclusion.

## 2. What a Migrated Article Looks Like

**One table row, before and after.** The table of §*The Fine Tuning, Stated Exactly* prints a cutoff and the shift it produces:

| | $\Lambda$ | $\Lambda^{2}$ | $\delta m_H^{2}$ |
|---|---|---|---|
| before | $1\ \mathrm{TeV}$ | $1.00\times10^{6}\ \mathrm{GeV^{2}}$ | $1.58\times10^{4}\ \mathrm{GeV^{2}}$ |
| after | $3.268\times10^{-17}$ | $1.068\times10^{-33}$ | $1.687\times10^{-35}$ |

**The caption names the dimension, in words, once:** "$\Lambda$, $\Lambda^{2}$ and $\delta m_H^{2}$, in Planck units." The column headers then carry the letters and nothing else. **No header carries a division, and the caption does not either.**

**One display, before and after.** The Schwarzschild radius, with the constants set by the units rather than by hand:

$$
r_s=2GM/c^{2}\qquad\longrightarrow\qquad r_s=2M .
$$

For ten solar masses the article prints $M=3.646\times10^{38}$ and $r_s=7.291\times10^{38}$. The metre value, $2.954\times10^{4}$, is in the commit and not on the page. **Nothing was set to one:** the units were built on $G$ and $c$, so those constants read $1$ and are absent from the display. An article that keeps $G$ or $c$ here has copied the SI form.

**One sentence, before and after.** "New physics at $1\ \mathrm{TeV}$ costs nothing" becomes "new physics at $3.268\times10^{-17}$ Planck energies costs nothing" — or, where the article has already named the scale in its caption, "new physics at $3.268\times10^{-17}$ costs nothing". **The number is the quantity; the words name the unit. There is no third thing called the ratio.**

## 3. The Numbers the Work Needs

**The five constants, and their one trap.** CODATA 2019; $c$, $h$ and $k_B$ exact, $G$ measured, $\epsilon_0$ **unrationalized**:

| | |
|---|---|
| $c$ | $299\,792\,458\ \mathrm{m\,s^{-1}}$ |
| $h$ | $6.626\,070\,15\times10^{-34}\ \mathrm{J\,s}$ |
| $G$ | $6.674\,30\times10^{-11}\ \mathrm{m^{3}\,kg^{-1}\,s^{-2}}$ |
| $k_B$ | $1.380\,649\times10^{-23}\ \mathrm{J\,K^{-1}}$ |
| $\epsilon_0$ | $1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$ |

**$\epsilon_0$ here is $4\pi$ times the SI permittivity,** because the corpus's Coulomb law is $F=q_1q_2/(\epsilon_0r^{2})$ with no factor in front. Take a rationalized $\epsilon_0$ from a table and every charge in the article is wrong by $\sqrt{4\pi}$, with nothing on the page to show it.

**The scales, computed, never copied.** The units article's §*The 1899 Set* is the authority for these and for their values; this table exists only so an agent can check a computation without opening a second page.

| Scale | Value |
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

**The trap is $E_P$ in $\mathrm{GeV}$, and it has already cost one pass its correctness.** The textbook Planck energy is $1.22\times10^{19}\ \mathrm{GeV}$, built on $\hbar$. This corpus is built on $h$, so its Planck energy is $\sqrt{2\pi}$ times larger, $3.060\times10^{19}\ \mathrm{GeV}$. The two differ by a factor $2.5066$ that no dimensional check can see: both are energies, both give a pure number, and one of them is wrong. A value computed against $1.22\times10^{19}$ is wrong, always, and it is the defect that makes a migrated article quietly false.

**A number that names the Planck scale may be the reduced one.** $1.22\times10^{19}\ \mathrm{GeV}$ is the reduced Planck mass in $\mathrm{GeV}$; in this set it is $0.3987$ Planck energies and not $1$. Convert it faithfully, record it in the report, and leave the editorial question — whether the article should say $1$ — to the author. **Do not replace $1.22\times10^{19}$ with $3.060\times10^{19}$:** they are two cutoffs a factor $\sqrt{2\pi}$ apart, and choosing between them is a physics decision, not a migration step.

**The conversion entries, and the units article already publishes them.** $1\ \mathrm{m}=2.468\,313\times10^{34}$, $1\ \mathrm{s}=7.399\,815\times10^{42}$, $1\ \mathrm{kg}=1.833\,009\times10^{7}$, $1\ \mathrm{K}=2.815\,830\times10^{-33}$, $1\ \mathrm{J}=2.039\,497\times10^{-10}$, $1\ \mathrm{C}=2.127\,073\times10^{17}$, $1\ \mathrm{GeV}=3.267\,635\times10^{-20}$, all in Planck units of their dimension. **These are multipliers, applied to a value, and they are not a notation.** A page does not print them; an agent uses them and forgets them.

**Every value is computed, never typed.** One script, one run, and every number in the article comes out of it:

```python
import math
c, h, G, kB = 299_792_458.0, 6.626_070_15e-34, 6.674_30e-11, 1.380_649e-23
eps0 = 1.112_650e-10                      # unrationalized: 4*pi*8.8541878128e-12
eV   = 1.602_176_634e-19

lP = math.sqrt(h*G/c**3);  tP = lP/c;  mP = math.sqrt(h*c/G)
EP = mP*c*c;               TP = EP/kB; qP = math.sqrt(eps0*h*c)
pP = mP*c;                 FP = c**4/G; AP = pP/qP

PER = {"m": lP, "s": tP, "kg": mP, "J": EP, "K": TP, "C": qP}
EVP = {"eV": 1.0, "keV": 1e3, "MeV": 1e6, "GeV": 1e9, "TeV": 1e12}

def n(value, unit):            # a length, time, mass, energy, temperature or charge
    return value / PER[unit]   # -> the number the article prints

def e(value, unit="GeV"):      # an energy in eV multiples
    return value * EVP[unit] * eV / EP

print(f"E_P = {EP/eV/1e9:.6e} GeV    1 GeV = {e(1):.6e}    1 TeV = {e(1,'TeV'):.6e}")
print(f"1 kg = {n(1,'kg'):.6e}   1 m = {n(1,'m'):.6e}   1 s = {n(1,'s'):.6e}")
print(f"246.22 GeV = {e(246.22):.6e}   173 GeV = {e(173):.6e}")
print(f"electron = {n(9.109_383_701_5e-31,'kg'):.6e}   Compton = {n(2.426_310_238e-12,'m'):.6e}")
```

**The precision rule.** A number carries the significant figures of the value it replaces: three at least in a table, and never more than the source states. $1\ \mathrm{TeV}$ becomes $3.3\times10^{-17}$ in prose and $3.268\times10^{-17}$ in a table.

**The SI value leaves the page and goes in the commit.** It is the audit trail: the reader gets the number, the reviewer gets the arithmetic.

## 4. The Defects on Record

**A pass over 48 articles was run on 2026-12-06 and reverted across 540 files.** All five defects below are in that diff, and every one of them is still available to repeat.

**Defect 1 — a display half-converted.** The left side carried $\mathrm{GeV^{2}}$, the right side a pure number, and the Planck energy in $\mathrm{GeV}$ stood inside the display that claimed to be converted. **A display is migrated whole or not at all.** A half-converted display is worse than an unconverted one because it looks finished.

**Defect 2 — the prose stopped meaning anything.** "New physics at $8.191\times10^{-17}$ costs nothing" replaced "new physics at $1\ \mathrm{TeV}$ costs nothing". The number was wrong (§3) and the sentence was unreadable either way, because nothing on the page said what the quantity was. **The dimension is named in words, once, and the number is the number.**

**Defect 3 — a regex edited algebra.** $E/(mc^{2})$ became $E/(m^{2})$: the $c$ was deleted and its exponent orphaned on the $m$. The result has the right dimension and the wrong expression, which is the worst combination. **No rewrite is applied by pattern.** Each display is read, rewritten by hand, and dimensioned on both sides.

**Defect 4 — 48 articles in one commit.** The rollback cost the corpus and could not be taken in pieces. **One article pair per commit, always.**

**Defect 5 — the Planck energy taken from the wrong convention.** Every energy in that pass was divided by $1.22\times10^{19}\ \mathrm{GeV}$ instead of $3.060\times10^{19}$. The error is $\sqrt{2\pi}$, uniform, and invisible to every check that looks at dimensions. It is the reason §3 gives the scale twice, in joules and in $\mathrm{GeV}$, and the reason the script computes it.

## 5. The Per-Article Procedure

**Nine steps, each leaving an artifact.** The artifacts are the report; without them the work cannot be reviewed and cannot be redone.

**Step 0 — read the pair, edit nothing.** `articles_physics/<slug>.md` and `articles_physics_simplified/<slug>_simplified.md`. Record the claim, the symbol table, the displays, the tables, every number in prose, and the links.

**Step 1 — classify every letter.** From the article's own symbol table: dimensional with its dimension, dimensionless, or a constant. A letter used in two senses is a block, §8.

**Step 2 — declare the field's dimension, or stop.** For a field, read it from the kinetic term: $\int d^{4}r\,\partial\Xi\,\partial\Xi$ is dimensionless, so $[\Xi]=\mathrm{L}^{-1}$. A field entering linearly and homogeneously cancels every scale, so the equation fixes nothing and the kinetic term must. No kinetic term and no statement of the dimension: blocked before any edit.

**Step 3 — compute every number the article prints.** One row per value: as printed, its scale from §3, its number from the script. This table is the commit message and the report; it never enters the article.

**Step 4 — rewrite each display by hand.** §6. After each one, write the dimension of the left side and of the right side in the notes; they must agree, and both must be pure unless the display is an identity between two numbers of one dimension. **A display you cannot dimension on both sides is a display you have not understood.**

**Step 5 — rewrite the tables.** Numbers in the cells, the dimension named in words in the caption, the unit tokens and the SI column gone. **No column header carries a division.**

**Step 6 — rewrite the numbers in prose.** The number, and the dimension named in words at first use. Never a bare mantissa where a physical thing is meant and never a quotient.

**Step 7 — run the gate.** §7, both files, zero hard hits, then KaTeX. Nothing is committed while it fails.

**Step 8 — write the report and commit.** §9.

**The pair is one unit of work.** The simplified mirror is rewritten from its own sentences, not copied: the number has to read at that register. Both files go in one commit, so a revert is atomic per article.

## 6. Rewriting a Display, by Category

**Seven cases cover the corpus. Each carries the trap it hides.**

**A law loses its constants.** With $c=G=h=k_B=\epsilon_0=1$, $r_s=2GM/c^{2}$ is $r_s=2M$, $E=mc^{2}$ is $E=m$, $E=k_BT$ is $E=T$. Nothing is set to one by hand; the units were built on the constants, so the constants read $1$ and are absent. **Trap:** keeping $G$ or $c$ in the display means the SI form was copied and the units are hidden behind the letters.

**A derivative is already per Planck length.** With $r$ in Planck lengths, $\partial/\partial r$ and $\partial^{2}/\partial r^{2}$ are pure, so the d'Alembertian needs no factor. **Trap:** $l_P^{2}\Box_\Phi$ is the same defect as $l_P^{2}m$ for $m$ — the scale was absorbed when the coordinate was chosen.

**A field's dimension is declared once, in prose, and the display carries none.** The canonical scalar is $[\Xi]=\mathrm{L}^{-1}$; the article says so where the field is introduced and thereafter prints $\Xi$ bare.

**The dispersion box takes a wave number, and the turn is a conversion.** The letter in $(\Box_\Phi-\kappa_m^{2})\Xi=0$ is the angular wave number, not the mass. For the electron $m=1.669\,758\times10^{-23}$ and $\kappa_m$ is a full turn times that. **Trap:** writing $(\Box_\Phi-m^{2})\Xi$ loses the turn; the digits look right and only the row is wrong, so no check catches it.

**A measure, an operator and a correlator carry no factor.** $d^{4}r$ is a four-volume in Planck units, $\Box_\Phi-\kappa_m^{2}$ an inverse length squared, $\Xi$ an inverse length; the product is a number, and the amplitude is a number of Planck units of the amplitude's dimension, named once in the sentence that quotes it. **Trap:** the old notation put $l_P^{4N}$, $l_P^{-2N}$ and $l_P^{-N}$ in front and cancelled the leftover on the left. Here nothing is printed, so nothing cancels.

**A numeric table becomes a table of numbers.** Every cell is multiplied by its column's entry from §3; the caption names the dimensions in words; the SI column is deleted. **Trap, and it is Defect 1:** one half-converted row is worse than an unconverted table.

**A number in prose becomes a number.** $2.818\times10^{-15}\ \mathrm{m}$ is $6.9556\times10^{19}$ Planck lengths; $3.484\times10^{-12}\ \mathrm{MeV}$ is $1.1384\times10^{-34}$ Planck energies; $9.109\,384\times10^{-31}\ \mathrm{kg}$ is $1.669\,758\times10^{-23}$ Planck masses. **Trap, and it is Defect 2:** a number whose dimension is named nowhere is unreadable, and naming it twice is noise.

## 7. The Gate

**One command per file, and no commit while it fails.**

```
python3 articles_internal/migration_gate.py articles_physics/<slug>.md
python3 articles_internal/migration_gate.py articles_physics_simplified/<slug>_simplified.md
```

| check | catches |
|---|---|
| 1 unit tokens | any $\mathrm{kg}$, $\mathrm{GeV}$, $\mathrm{cm}$ left in the file |
| 2 bare unit | a unit printed after a number or after a display, outside math; the old scan missed this and certified converted articles that were not |
| 3 printed scale | $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$, $p_P$, $A_P$, $F_P$ inside a display |
| 4 printed denominator | $m/m_P$ and its kin: the quotient the convention does not print |
| 5 mixed display | a display holding both a unit and a number (Defect 1) |
| 6 algebra suspects | a quotient by a square, an orphan power, $\hbar$, $h/2\pi$, an empty denominator |
| 7 dead links | a relative link whose `.md` is not on disk |

**A hit is a question, not a verdict.** `$\mathrm{C}$` is also a counting constant, `$N$` a number, `$T$` a temperature letter. Read every hit, dismiss the symbol collisions in the report, and the surviving count must be zero.

**The gate is narrower than the criterion, and the gap is where an article passes while being wrong.** Four defects carry no token: a printed scale on an operator, a column headed "length in metres", a number whose dimension is named nowhere, and a wrong Planck energy. The first is check 3, the second and third are the hand pass, the fourth is §3 obeyed. **The hand pass reads the symbol table row by row:** every row naming a dimensional quantity must come out as a number of Planck units, computed by the script.

**Then KaTeX.** `node /tmp/ktx/check2.js <file>` prints `checked N spans, 0 failed`. Anything else is a hard failure.

**The gate is for the corpus, not for the notes.** It fails on this runbook and on the audit records by design, because they quote the defects they forbid.

## 8. When the Article Blocks

**Three blocks. All three are recorded; none is worked around.** The article stays as it is, the block goes in the report, the next article is taken.

**The field's dimension is undeclared and unreadable.** Without it every correlator, amplitude and vertex is unconvertible, and converting the rest leaves the article half-migrated.

**The display is malformed in the source.** Ragged matrix rows, a bracket closing nothing, a sum of objects of different rank. The migration rewrites numbers; it cannot repair algebra, and a migrated broken display hides the break under new notation.

**The letter carries two objects.** A mass in one display, a wave number in the next. The recurring case is $m$ inside $\Box_\Phi-m^{2}$. The notation is repaired before the migration, not during it.

**No fourth block.** An article that does not fit the three is a defect in this runbook: record it and report it, do not invent a rule the next agent will contradict.

## 9. Commit, Report, Rollback

**Branch.** `migrate/ratios`, cut from the current head. No other campaign runs alongside it.

**One article pair per commit**, in this form:

```
Migrate <slug> to original Planck ratios

<one sentence: what the article argued in units and now argues in numbers.>

Gate: units 0, bare 0, scale 0, denominator 0, mixed 0, algebra 0, links 0, KaTeX N/0.
Collisions dismissed: <list, or none>.  Blocked: <what, or none>.

Values replaced (audit trail, not published):
  1 TeV -> 3.267 635e-17      1.00e6 GeV^2 -> 1.067 7e-33
  1.58e4 GeV^2 -> 1.686 7e-35   1.22e19 GeV (E_P) -> 3.060 318e19
```

**Report.** One file per article at `articles_internal/migration-reports/<slug>.md`, built from the §5 artifacts: the classification, the value table, the seven gate results, the collisions dismissed, the blocks, and one paragraph on what was hard. A reviewer reads this instead of the diff.

**A tag per finished bucket,** so a bucket can be reverted as a unit: `ratios/<bucket>-done`.

## 10. Work Order

**Measured 2026-12-06.** Cost is unit tokens plus numeric mantissas in the full article; the simplified mirror is about half.

| bucket | articles |
|---|---:|
| no token, no number | $656$ |
| 1–10 | $250$ |
| 11–40 | $112$ |
| 41–100 | $22$ |
| over 100 | $5$ |

**The five heavy ones:** `the-three-wavenumbers-of-a-particle` $382$, `hadron-structure-from-qcd-the-bound-state-problem` $154$, `the-landau-pole-triviality-and-vacuum-stability` $123$, `an-introduction-to-flavour` $96$, `the-duration-of-the-primordial-phase` $89$.

**Pilot first, three articles, one commit each, reviewed before anything else is touched:** `the-hierarchy-problem-and-naturalness` (all five defects live here), `frame-and-metric-conventions` (symbolic, no numbers), `introduction-to-the-biquaternion-universe` (two tokens, prose). If the pattern is wrong it is wrong on three articles.

**Then the heavy tail,** then the 112, then the 250, then the 656. The 27 articles over 40 carry most of the risk and little of the count; settling the pattern on them first is what keeps the other thousand cheap.

**Exempt, and written down so the exemption is not mistaken for unfinished work.**

- `physics-units-and-the-original-planck-units` — the definitional source. Its SI values are the definitions, and its conversion entries are what every other article multiplies by.
- `articles_external/` — other authors' conversions.
- `articles_internal/archives/` — a record of a former tree.
- `articles_internal/audits/` — records of passes already run. Repairing a link is allowed; rewriting their numbers is not.

## 11. What the Reviewer Checks

**The report, then three spot reads, then the gate output. Not the diff.**

1. Does the article still argue what it argued?
2. Is every number the number of Planck units of its dimension, with the dimension named in words once?
3. Does any display, table or sentence print a quotient over a Planck unit?
4. Is any display half-converted?
5. Do the numbers reproduce from the §3 script — in particular, did any of them come from $1.22\times10^{19}$?

**A bucket is done when every article on it is committed, every report written, every gate green, and `git status` clean.**

## Further Reading

- *Physics Units and the Original Planck Units* — §*The 1899 Set*, where the rule and the scales are stated; §*The Physics Dimensions*, the five dimensions; and the object table, which gives the Planck unit of every object the corpus writes.
- *Common Elements Conventions* — the glyph catalogue, the operators, the four-vector components.
- *Migration Shards: Step One* — the shard assignment and the census this work order is drawn from.
