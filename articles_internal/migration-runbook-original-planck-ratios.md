# __Migration to Original Planck Ratios: The Runbook__

Internal working note, 2026-12-06. Instructions for the agent doing the migration. One article pair at a time.

## The Five Replacements

The corpus works in the Original Planck Units of 1899. In those units five constants are the number one. **Delete them from every display and every sentence:**

| delete | because | example |
|---|---|---|
| $c$ | the speed anchor | $E=mc^{2}\to E=m$; $r_s=2GM/c^{2}\to r_s=2M$ |
| $G$ | $G=l_Pc^{2}/m_P$ | $F=GMm/r^{2}\to F=Mm/r^{2}$ |
| $h$ | the action anchor | $E=hf\to E=f$; $\lambda=h/(mc)\to\lambda=1/m$ |
| $k_B$ | $k_B=E_P/T_P$ | $E=k_BT\to E=T$ |
| $\epsilon_0$ | the charge anchor | $F=q_1q_2/(\epsilon_0r^{2})\to F=q_1q_2/r^{2}$ |

Nothing is set to one by hand. The units were built on these constants, so they read $1$ and are absent. An equation that keeps one has not been migrated.

## The Four Deletions

**1. Unit tokens go.** $\mathrm{m}$, $\mathrm{s}$, $\mathrm{kg}$, $\mathrm{K}$, $\mathrm{C}$, $\mathrm{J}$, $\mathrm{N}$, $\mathrm{Pa}$, $\mathrm{W}$, $\mathrm{Hz}$, $\mathrm{m\,s^{-1}}$, $\mathrm{GeV}$, $\mathrm{TeV}$ and all their kin — inside math and in prose. A number is not followed by a unit, ever.

**2. Planck symbols go.** $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$, $p_P$, $F_P$, $A_P$ from every display. The letter already is the number of them. $l_P^{2}\Box_\Phi\to\Box_\Phi$. $\dfrac{1}{l_P}\lambda\to\lambda$. $m/m_P\to m$.

**3. Denominators go.** Never write a quotient over a Planck unit. $m/m_P$, $E/E_P$, $r/l_P$, $Q/Q_P$ are wrong: they print the division the units already performed. Write $m$, $E$, $r$, $Q$.

**4. SI columns go.** A table column in kilograms, metres, seconds or $\mathrm{GeV}$ is deleted, not converted beside the numbers.

## Nothing Dimensional Survives

**The completion criterion of the whole migration, stated flatly.** When the migration is finished, the corpus contains no dimensional quantity of any kind: not a metre, a second, a kilogram, a kelvin, a coulomb, a joule, a newton, a pascal, a watt, a hertz, an electronvolt or any multiple of one, and not any other unit of measurement that appears in the text. A quantity that carries a unit is not migrated, whatever else has been done to the article.

**What is left in the corpus, measured 2026-12-06, in `articles_physics/`:**

| token | count | token | count | token | count |
|---|---:|---|---:|---|---:|
| $\mathrm{GeV}$ | $426$ | $\mathrm{eV}$ | $69$ | $\mathrm{cm}$ | $8$ |
| $\mathrm{kg}$ | $253$ | $\mathrm{K}$ | $63$ | $\mathrm{fm}$ | $6$ |
| $\mathrm{TeV}$ | $229$ | $\mathrm{J}$ | $54$ | $\mathrm{Pa}$ | $4$ |
| $\mathrm{MeV}$ | $200$ | $\mathrm{C}$ | $50$ | $\mathrm{W}$ | $2$ |
| $\mathrm{m}$ | $176$ | $\mathrm{keV}$ | $14$ | $\mathrm{N}$ | $2$ |
| $\mathrm{s}$ | $143$ | $\mathrm{Hz}$ | $5$ | $\mathrm{nm}$ | $1$ |

**$190$ files carry at least one of them, in `articles_physics/` alone.** The file count is the progress measure of the campaign: it falls by one per article pair converted, and the migration is not finished while it is above zero.

**A dimensional quantity takes three shapes, and all three are deleted.**

- **A token in math.** $6.2\ \mathrm{TeV}$, $1.78\times10^{-24}\ \mathrm{kg}$, $e\cdot\mathrm{cm}$, $\mathrm{rad\,s^{-1}}$, $1.39\times10^{-14}\ \mathrm{Pa}$.
- **A unit written as a word.** "in kilograms", "a few metres", "electronvolts", "solar masses", "light-years". These are the same defect and are not caught by a token scan. The words are ambiguous — "second" is also an ordinal, "mass" is also a property — so no regex finds them; read for them.
- **A unit in a heading.** A column headed "(kg)", a table caption reading "in $\mathrm{GeV^{2}}$", a section titled "the TeV window", a figure label.

**The one exception, and it is outside the corpus.** `physics-units-and-the-original-planck-units` prints units because they are its subject: it defines the five dimensions with their SI units, states the conversions, and gives the value of every Planck scale. Its units are the definitions the rest of the corpus converts against, so deleting them would delete the scale every article divides by. Every other file in `articles_physics/` and `articles_physics_simplified/` ends at zero.

**A symbol that looks like a unit and is not.** $p_{\mathrm{cm}}$ is the centre-of-mass momentum; $\mathrm{cm}$ there is a subscript, not a centimetre. $\mathrm{T}$ in a dimension table is a temperature dimension; $\mathrm{C}$ alone may be a counting constant; $\mathrm{rad}$ is a radian, which is a number and carries nothing. Read the hit before deleting it.

**The sweep is one command, and it is the campaign's scoreboard:**

```
python3 articles_internal/migration_sweep.py            # census
python3 articles_internal/migration_sweep.py --files    # file, kind, line numbers
python3 articles_internal/migration_sweep.py --json     # for a report or a diff
```

It scans both trees, exits $0$ only when the corpus is clean, and prints three numbers: **token total**, **word units**, and **collisions dismissed**. It excludes the definitional article by name and nothing else.

**It reads the words as well as the tokens.** `$1.78\times10^{-24}$ kg` is caught; "the mass is 1.78 in kilograms" is caught too, because the second shape is the one no token scan has ever seen. A word counts only next to a numeral or a quantifier, so "in kilograms" is a hit and "the Gram matrix", "Coulomb's law", "Gauss's law", "Fermi surface" and "a second look" are not.

**It dismisses what looks like a unit and is not:** any token in a subscript or an exponent ($p_{\mathrm{cm}}$, $n_{\mathrm{dyn}}$, $\mathrm{H}_{\mathrm{hvs}}$), a dimension letter in a table, and a bare $\mathrm{C}$ that counts something. Every dismissal is printed with its reason, so the number is auditable and not a silent filter.

**Today it reads $2071$ tokens in $331$ files and $75$ word units in $45$ files, with $316$ collisions dismissed.** Both numbers must reach zero. Run it at the end of every bucket, and paste the three numbers into the bucket's tag message.

## The Sentence, Once

**The first time the convention is used in an article, write this sentence.** No migration is complete without it, and it is written once:

> We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Where it goes.** At the first display or table in which a letter stands for a number of Planck units — the point where a reader first needs to know what the letters count. Not at the article's head: it belongs to the passage where the convention bites, and it is written there once.

**How it varies.** The five clauses are fixed; only the voice may change — "We work in…" in a first-person article, "This article works in…" in an impersonal one. Do not add examples to it, do not append the scales, and do not repeat it in the next section.

**An article with no dimensional quantity takes no sentence.** Pure algebra, pure geometry, a piece of the algebra of biquaternions: nothing is a number of Planck units, so the convention is not in use and the sentence would claim a thing the article does not do. The trigger is the first letter that is a number of Planck units, not the first word of the file.

## Converting a Number

**Multiply by the entry, delete the unit.** The entries are the units article's and exact:

| value | multiply by | value | multiply by |
|---|---|---|---|
| $1\ \mathrm{m}$ | $2.468\,313\times10^{34}$ | $1\ \mathrm{J}$ | $2.039\,497\times10^{-10}$ |
| $1\ \mathrm{s}$ | $7.399\,815\times10^{42}$ | $1\ \mathrm{C}$ | $2.127\,073\times10^{17}$ |
| $1\ \mathrm{kg}$ | $1.833\,009\times10^{7}$ | $1\ \mathrm{GeV}$ | $3.267\,635\times10^{-20}$ |
| $1\ \mathrm{K}$ | $2.815\,830\times10^{-33}$ | $1\ \mathrm{TeV}$ | $3.267\,635\times10^{-17}$ |

**The scales:**

| scale | value |
|---|---|
| $l_P$ | $4.051\,351\times10^{-35}\ \mathrm{m}$ |
| $t_P$ | $1.351\,385\times10^{-43}\ \mathrm{s}$ |
| $m_P$ | $5.455\,512\times10^{-8}\ \mathrm{kg}$ |
| $E_P$ | $4.903\,170\times10^{9}\ \mathrm{J}=3.060\,318\times10^{19}\ \mathrm{GeV}$ |
| $T_P$ | $3.551\,351\times10^{32}\ \mathrm{K}$ |
| $q_P$ | $4.701\,297\times10^{-18}\ \mathrm{C}$ |

**$E_P=3.060\,318\times10^{19}\ \mathrm{GeV}$, not $1.22\times10^{19}$.** The second is the reduced Planck mass, built on $\hbar$; this corpus is built on $h$, so its Planck energy is $\sqrt{2\pi}$ times larger. Every energy divided by $1.22\times10^{19}$ is wrong by $2.5066$ and no dimension check sees it. A page citing $1.22\times10^{19}$ as a cutoff converts faithfully to $0.3987$.

**$\epsilon_0=1.112\,650\times10^{-10}\ \mathrm{F\,m^{-1}}$ is unrationalized** — $4\pi$ times the SI value. Take a rationalized one and every charge is wrong by $\sqrt{4\pi}$.

**Significant figures.** Three in a table, the source's count in prose, never more. $1\ \mathrm{TeV}\to3.3\times10^{-17}$ in prose, $3.268\times10^{-17}$ in a table.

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

print(f"1 TeV {e(1,'TeV'):.6e}   1 GeV {e(1):.6e}   E_P {EP/eV/1e9:.4e} GeV")
print(f"1 kg {n(1,'kg'):.6e}   1 m {n(1,'m'):.6e}   1 s {n(1,'s'):.6e}")
print(f"electron {n(9.109_383_701_5e-31,'kg'):.6e}   246.22 GeV {e(246.22):.6e}")
```

## Three Worked Cases

**A table.** $\Lambda=1\ \mathrm{TeV}$, $\Lambda^{2}=1.00\times10^{6}\ \mathrm{GeV^{2}}$, $\delta m_H^{2}=1.58\times10^{4}\ \mathrm{GeV^{2}}$ become

| | $\Lambda$ | $\Lambda^{2}$ | $\delta m_H^{2}$ |
|---|---|---|---|
| | $3.268\times10^{-17}$ | $1.068\times10^{-33}$ | $1.687\times10^{-35}$ |

The caption says "in Planck units" once and names the dimensions in words. Column headers carry the letter only: no $/E_P$, no "(kg)".

**A display.** $\delta m_H^{2}=\dfrac{2.489}{16\pi^{2}}\Lambda^{2}$ is untouched: $\Lambda$ is already a number. A display holding a unit, a constant or a printed scale is rewritten whole — both sides in the same pass, or neither.

**A passage.** Before: "New physics at $1\ \mathrm{TeV}$ costs nothing." After, with the sentence at the first use and the dimension named once:

> We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. New physics at $3.268\times10^{-17}$, in Planck units, costs nothing.

Name the dimension where a reader first meets a number; do not repeat the name in every sentence, and never write the quotient.

## What Is Left Alone

**Dimensionless things.** $\alpha$, $\beta=v/c$, $m_e/m_p$, an angle, a $g$ factor, an efficiency, a cross-section ratio: already numbers. $v/c$ keeps its quotient, because both letters are the same dimension — that is a ratio of two speeds, not a Planck-unit division.

**References, titles, quotations, links, the argument, the order, the conclusions.** The article reads as it did. The migration changes what is printed, never what is claimed.

**An article's own symbol table** is converted like everything else: a row in kilograms becomes a number, with the dimension in words.

## The Unit of Each Object

**A letter is the number of Planck units of its own dimension.** The load-bearing rows of the units article's object table:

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

**A field's dimension comes from its kinetic term.** $\int d^{4}r\,\partial\Xi\,\partial\Xi$ dimensionless gives $[\Xi]=\mathrm{L}^{-1}$; a spinor gives $\mathrm{L}^{-3/2}$. A field entering linearly cancels every scale, so the equation says nothing. **No kinetic term and no stated dimension: stop the article and record it.**

**The dispersion box takes a wave number, not a mass.** In $(\Box_\Phi-\kappa_m^{2})\Xi=0$, $\kappa_m$ is an angular wave number in Planck units, one full turn times the mass. Do not write $(\Box_\Phi-m^{2})\Xi$.

## Per-Article Steps

1. Read both files: `articles_physics/<slug>.md` and `articles_physics_simplified/<slug>_simplified.md`.
2. List every dimensional value and convert it with the script. Keep the list — it is the commit message.
3. Delete the five constants, the Planck symbols and the unit tokens from every display. Dimension both sides of each rewritten display.
4. At the first letter that is a number of Planck units, write the sentence of §*The Sentence, Once* — once, in the article's voice, and nowhere else.
5. Convert the tables, delete the SI columns, name the dimension in words once in the caption.
6. Convert the numbers in prose, naming the dimension at first use.
7. Write the simplified mirror from its own sentences, sentence included.
8. Check, then commit.

## Check

```
python3 articles_internal/migration_gate.py articles_physics/<slug>.md
python3 articles_internal/migration_gate.py articles_physics_simplified/<slug>_simplified.md
node /tmp/ktx/check2.js articles_physics/<slug>.md
```

Zero hard hits and `checked N spans, 0 failed`. Seven checks: unit tokens, a unit after a number, a printed Planck scale, a quotient over a Planck unit, a display mixing a unit with a number, five algebra shapes, dead links. A hit is a question — `$T$` is a temperature letter, `$N$` a count — so read each and dismiss the collisions in the commit.

**The gate cannot see** a scale printed on an operator, a column headed "length in metres", a number whose dimension is named nowhere, or a wrong Planck energy. Those are found by reading the article's symbol table against the table above.

**Check the sentence by hand, in the same pass.** An article that carries a number of Planck units must carry the sentence once; an article that carries none must not carry it. The gate prints `[8] convention sentence: present` or `absent` without failing, because only the reading tells you which it should be.

## Commit

One article pair per commit, on branch `migrate/ratios`.

```
Migrate <slug> to original Planck ratios

<one sentence: what the article argued in units and now argues in numbers.>

Gate: 0 0 0 0 0 0 0, KaTeX N/0.  Collisions: <list|none>.  Blocked: <what|none>.

Values replaced (audit trail, not published):
  1 TeV -> 3.267 635e-17    1.00e6 GeV^2 -> 1.067 7e-33
```

**Report** one file per article at `articles_internal/migration-reports/<slug>.md`: the value list, the gate output, the collisions, the blocks.

## Order

Pilot three first, one commit each: `the-hierarchy-problem-and-naturalness` (units, constants and tables all present), `frame-and-metric-conventions` (symbolic), `introduction-to-the-biquaternion-universe` (two tokens, prose). Then the 27 articles over 40 units, then the 112, the 250, the 656.

**At the end of a bucket run** `python3 articles_internal/migration_sweep.py`; it must report `CLEAN`, with token total and word units both zero.

**Exempt:** `physics-units-and-the-original-planck-units` (its SI values are the definitions), `articles_external/`, `articles_internal/archives/`, `articles_internal/audits/`.
