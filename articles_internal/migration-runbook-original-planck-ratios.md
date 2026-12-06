# __Migration to Original Planck Ratios: The Runbook__

Internal working note, 2026-12-06. Instructions for the agent doing the migration. One article pair at a time.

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

**The five exact conversions, and the arithmetic worked out:**

| before | multiply by | after |
|---|---|---|
| $0.5\ \mathrm{m}$ | $2.468\,312\times10^{34}$ | $1.234\,156\times10^{34}$ |
| $1.78\times10^{-24}\ \mathrm{kg}$ | $1.833\,009\times10^{7}$ | $3.262\,755\times10^{-17}$ |
| $3.356\times10^{-24}\ \mathrm{s}$ | $7.399\,816\times10^{42}$ | $2.483\,4\times10^{19}$ |
| $300\ \mathrm{K}$ | $2.815\,830\times10^{-33}$ | $8.447\,489\times10^{-31}$ |
| $6.2\ \mathrm{TeV}$ | $3.267\,634\times10^{-17}$ | $2.025\,933\times10^{-16}$ |
| $246\ \mathrm{GeV}$ | $3.267\,634\times10^{-20}$ | $8.038\,380\times10^{-18}$ |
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

**Their numeric values in SI go the same way.** $c=299\,792\,458\ \mathrm{m\,s^{-1}}$ becomes $c=1$, not $2.998\times10^{8}$ and not $1$ with the unit left standing.

## The Four Deletions

**1. Per-unit symbols go.** $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$, $p_P$, $F_P$, $A_P$ from every display. The letter already is the number of them. $l_P^{2}\Box_\Phi\to\Box_\Phi$. $\dfrac{1}{l_P}\lambda\to\lambda$. $m/m_P\to m$.

**2. Denominators go.** Never write a quotient over a Planck unit. $m/m_P$, $E/E_P$, $r/l_P$, $Q/Q_P$ are wrong: they print the division the units already performed. Write $m$, $E$, $r$, $Q$.

**3. SI columns go.** A table column in kilograms, metres, seconds or $\mathrm{GeV}$ is converted cell by cell with the Core Operation, and the column header loses its unit.

**4. Unit words go.** "in kilograms", "a few metres", "electronvolts", "solar masses": converted the same way, and the word removed from the sentence.

## The Shapes a Unit Takes

**A token scan finds the first shape and misses the other four.** Look for all five, in this order.

| shape | looks like | where |
|---|---|---|
| a $\mathrm{...}$ token | $\mathrm{GeV}$, $\mathrm{kg}$, $\mathrm{m\,s^{-1}}$ | inside math, the obvious one |
| a bare unit after math | `$420$ MeV`, `$1.57\times10^{-27}$ kg` | $174$ occurrences, $17$ files |
| a hybrid unit | `GeV$^{-2}$`, `m$^{-3}$`, `kg m$^{-1}$ s$^{-1}$` | $32$ occurrences, $8$ files |
| a unit word | "in kilograms", "a few metres", "electronvolts" | prose, no token present |
| a unit in a header or caption | `(GeV$^2$)`, "in $\mathrm{GeV^{2}}$" | table headers, captions, figure labels |

**And a sixth that carries no unit at all:** a per-unit symbol printed on an operator — $l_P^{2}\Box_\Phi$, $l_P^{4N}$, $l_P^{-2N}$. $l_P^{-2N}$ is a power of a conversion factor, not a number. It is the migration's own backlog left inside a display, and no sweep for units will see it.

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

**$\mathrm{MeV}$ is $3.267\,634\times10^{-23}$, $\mathrm{keV}$ is $3.267\,634\times10^{-26}$, $\mathrm{eV}$ is $3.267\,634\times10^{-29}$.** Never divide by a remembered number; multiply the $\mathrm{GeV}$ entry by the power of ten.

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

**An article with no dimensional quantity takes no sentence.** The trigger is the first number of Planck units, not the first word of the file.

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

**Dimensionless things.** $\alpha$, $\beta=v/c$, $m_e/m_p$, an angle, a $g$ factor, an efficiency, a cross-section ratio. $v/c$ keeps its quotient: both letters are the same dimension, so it is a ratio of two speeds and not a Planck-unit division.

**References, titles, quotations, links, the argument, the order, the conclusions.** The article reads as it did. The migration changes what is printed, never what is claimed.

## The Unit of Each Object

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

```
python3 articles_internal/migration_sweep.py articles_physics/<slug>.md
node /tmp/ktx/check2.js articles_physics/<slug>.md
```

Zero hard hits, `checked N spans, 0 failed`. The sweep reads five shapes: a $\mathrm{...}$ unit token, a unit after a number with no wrapper ($420\ \mathrm{MeV}$ written $420$ MeV), a hybrid unit written $m$**$^{-3}$**, a unit word in prose, and a quotient over a Planck unit. It prints every hit with its line and why it is a hit; a hit is a question, so read it and dismiss the collisions in the commit.

**The sweep cannot see** a per-unit symbol on an operator, a column headed "length in metres" with the numbers already converted, a number whose dimension is named nowhere, or a wrong Planck energy. Those are found by reading the article's symbol table against the object table above.

**Read the finished article once, as a reader.** Is every quantity a number? Does the first number of Planck units have the sentence? Does any sentence still say metres, seconds, kilograms, electronvolts?

## Done Means

**A file is migrated when all six hold. Any one failing means it is not.**

- No $\mathrm{...}$ unit token, no bare unit after math, no hybrid unit, no unit word, no unit in a header or caption.
- No per-unit symbol in a display: no $l_P$, $t_P$, $m_P$, $E_P$, $T_P$, $q_P$, $p_P$, $F_P$, $A_P$.
- No quotient over a Planck unit: no $m/m_P$, $E/E_P$, $r/l_P$, $Q/Q_P$.
- Every quantity is a number; every rewritten display dimensions on both sides.
- The sentence appears once, at the first number of Planck units, and nowhere else — or the article carries no dimensional quantity and takes none.
- Both files of the pair, one commit, sweep `CLEAN`, KaTeX $0$ failed.

**A file that fails one of these is not migrated, whatever else was done to it.** The remaining shape is named in the report and left for the next pass; it is never left unnamed.

## Commit

One article pair per commit, on branch `migrate/ratios`.

```
Migrate <slug> to original Planck ratios

<one sentence: what the article argued in units and now argues in numbers.>

Units converted: <n>.  Constants replaced: <list>.  Sentence placed: <§>.
Sweep: 0 0 0 0 0.  KaTeX N/0.  Blocked: <what|none>.

Values replaced (audit trail, not published):
  1 TeV -> 3.267 634e-17      0.5 m -> 1.234 156e34
  1.00e6 GeV^2 -> 1.067 7e-33  1.78e-24 kg -> 3.262 8e-17
```

**Report** one file per article at `articles_internal/migration-reports/<slug>.md`: the value list, the sweep output, the collisions, the blocks.

## Order

Pilot three first, one commit each: `the-hierarchy-problem-and-naturalness` (units, constants and tables all present), `frame-and-metric-conventions` (symbolic), `introduction-to-the-biquaternion-universe` (two tokens, prose). Then the 27 articles over 40 units, then the 112, the 250, the 656.

**Exempt:** [Physics Units and the Original Planck Units](../articles_physics/physics-units-and-the-original-planck-units.html) (its SI values are the definitions), `articles_external/`, `articles_internal/archives/`, `articles_internal/audits/`.
