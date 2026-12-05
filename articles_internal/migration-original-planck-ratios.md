# __Migration to Original Planck Ratios: Step One, the Procedure__

## Status and Scope

Internal working note, 2026-12-05. **Step one only.**

**The scope.** This note is the procedure for one operation on one article: replace every dimensional quantity by the ratio to the original Planck scale of its own dimension  -  $m$ by $m/m_P$, $r$ by $r/l_P$, $\nu$ by $\nu\,l_P$, and so for every dimension. It stops there. It does not collapse a ratio to a bare symbol, does not declare an article to be *in Planck units*, and does not drop an SI column.

**The ratio must stay visible because this step does not spend the declaration.** The corpus's units conventions admit a named unit declaration (the fold and exclusive declaration of *Physics Units and the Original Planck Units*, §*The Original Planck Units*), and this step does not use it: the collapse to a bare symbol is the step that spends the declaration, and the declaration is not taken until then. The reasoning is stated once in *Physics Units and the Original Planck Units*, §*The Original Planck Units*, under *The rule*, and is not repeated here.

**The plan.** The procedure is applied to a few articles, its doubtful cases are recorded, and only then is the propagation decided. The protocol is at the end.

## The Operation

**The substitution is uniform and it changes no equation.** Every symbol that carries a dimension is divided by the scale of that dimension, and every constant *with a dimension* is replaced by its residue from *Physics Units and the Original Planck Units*, §*The Original Planck Units*, under *The residues*. Dimensionless constants are already pure numbers and are left as they are; the special cases below name them.

**Two operations and no others follow the substitution.** The exact scale identities of §*The Original Planck Units*, such as $l_P/m_P=G/c^{2}$, to cancel a constant against a scale; and the rearrangement needed to put the equation in ratio form. No term is dropped, and no form is simplified beyond what those two require. The Schwarzschild example below performs both, and it is the example that fixes what "no algebra" is allowed to mean here.

**The ratio is a name.** $\dfrac{m}{m_P}$ is read *the mass in Planck masses* and is written in full. It is never collapsed to a bare $m$ in this step, and never evaluated to a decimal inside an equation.

**Everything the operation needs is stated once, elsewhere.** The constants, the scales, the rule, the residues, the conversion factors and the rest-frame interlock are in *Physics Units and the Original Planck Units*, §*The Original Planck Units*; the dimension table is in its §*The Physics Dimensions*, and the glyph catalogue is in *Common Elements Conventions*. This note does not repeat them; it applies them and reports what the application finds.

## The Claim Being Tested

**For every quantity of theoretical physics there is a Planck scale of the same dimension, so every dimensional quantity becomes a pure number.** If that is true, step one cannot fail on a physics ground; it can fail only on a bookkeeping ground, and a bookkeeping failure is worth recording.

## The Procedure

**Seven steps. The first is classification, and it is the hard one; the rest are mechanical.**

1. **Classify every symbol.** Read the article's symbol table and mark each symbol as dimensional, dimensionless, or a constant. This is not conversion; it is the decision of what each symbol *is*, and it is where the procedure can go wrong.
2. **Build the substitution list.** One row per dimensional symbol from the dimension table of §*The Physics Dimensions*, and one row per constant from the residue table of §*The Original Planck Units*.
3. **Substitute in every display.** Replace each symbol by its ratio, keep the ratio visible, replace each dimensional constant by its residue, and keep the $2\pi$ written out. Then use the two operations above and nothing else.
4. **Convert every table.** Multiply each value by its conversion factor, name the scale in the column header, and keep the SI column beside it.
5. **Convert the prose.** A value with a unit becomes a ratio plus the scale name: "the mass is $9.1\times10^{-31}\ \mathrm{kg}$" becomes "the mass is $4.185\times10^{-23}$ Planck masses".
6. **Scan for unit tokens.** Both scans, given under *The Audit*. The count must be zero.
7. **Record the doubtful cases.** Every symbol that did not fall cleanly into step 1, every reading that could go two ways, every sentence whose meaning changed.

**The rule for a doubtful symbol.** If it has a dimension, it takes a ratio; if it has none, it does not. There is no third case. A symbol that seems to fall in a third case was misclassified in step 1, and the fix belongs in step 1, not later.

## Worked Examples

**Four cases, each chosen for a different failure mode.** Each one tests a part of the procedure the others do not.

### A Display Where a Scale Ratio Cancels the Constants

**Exercises:** substitution in a display that carries constants. The Schwarzschild radius is $r_s=2GM/c^{2}$.

**The substitution uses an exact ratio of scales,** $l_P/m_P=G/c^{2}$, so

$$
r_s=\frac{2GM}{c^{2}}=2M\,\frac{l_P}{m_P}\qquad\Longrightarrow\qquad \frac{r_s}{l_P}=2\,\frac{M}{m_P}.
$$

**What the case shows.** The constants did not have to be set to one by hand; the ratio of two scales removed them. The residues of $c$ and $G$ are both $1$, and the remaining $2$ is not a residue but the coefficient of the law.

**The numbers.** For ten solar masses, $M/m_P=3.646\times10^{38}$ and $r_s/l_P=7.291\times10^{38}$; multiplying by $l_P$ returns $2.954\times10^{4}\ \mathrm{m}$.

### A Display Where the Action Anchor Cancels

**Exercises:** the bookkeeping of the action anchor, and the error of inserting a $2\pi$ that belongs to the other Planck set. The Compton length is $\lambda_m=1/\nu_m=h/(mc)$, and the wave number is $\nu_m=mc/h$.

**The substitution divides $h$ by the action anchor, which is the same $h$, and divides $mc$ by $m_Pc$:**

$$
\frac{\lambda_m}{l_P}=\frac{h/(mc)}{l_P}=\frac{h}{h}\cdot\frac{m_Pc}{mc}=\frac{m_P}{m}.
$$

**The wave number is the exact reciprocal.** Since $m_Pc\,l_P=h$,

$$
\nu_m l_P=\frac{mc}{h}l_P=\frac{m}{m_P}.
$$

**What the case shows.** No residue appears in either direction, and the product is $1$ because it is $1$, not because two $2\pi$'s cancelled. The common error runs the other way here: an author who has internalised the reduced set inserts a $2\pi$ at one of the two lines and the pair stops being reciprocal. The residue $1/(2\pi)$ appears only where a display is written through $h/(2\pi)$, and *The residues* of *Physics Units and the Original Planck Units* says where that is.

### A Display With No Numbers

**Exercises:** the classification of a field, and a substitution that has nothing to multiply. The Klein-Gordon equation is $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=0$, the field written $\xi$ as the real scalar of the field family and never as a capital resolved against the element $X$, with $\Box_\Phi$ in $\mathrm{m^{-2}}$ and $\nu_m=mc/h$ in $\mathrm{m^{-1}}$.

**Step one classifies three symbols, and the field is the one that needs the judgement.** $\Box_\Phi$ carries $\mathrm{L}^{-2}$ and $\nu_m$ carries $\mathrm{L}^{-1}$. The field enters linearly and homogeneously, so the equation does not fix its dimension: a scale on $\xi$ multiplies both terms and cancels. $\xi$ therefore takes no scale here, and the two terms of the sum must share one dimension, which they do.

**The substitution divides each symbol by the scale of its own dimension.** The scales are the box scale $\Box_P=1/l_P^{2}$ and the wave-number scale $\nu_P=1/l_P$, so

$$
\frac{\Box_\Phi}{\Box_P}-4\pi^{2}\Bigl(\frac{\nu_m}{\nu_P}\Bigr)^{2}=0 ,
\qquad \Box_P=\nu_P^{2}=\frac{1}{l_P^{2}} .
$$

**The two scales are equal — both are $1/l_P^{2}$ — so one scale serves both terms and cancels:**

$$
\frac{\Box_\Phi}{\Box_P}-4\pi^{2}\Bigl(\frac{\nu_m}{\nu_P}\Bigr)^{2}
=\Bigl(l_P^{2}\Box_\Phi-4\pi^{2}(\nu_m l_P)^{2}\Bigr)=0 .
$$

**The middle expression is the definition of the ratio, not the equation.** $l_P^{2}\Box_\Phi$ *is* $\Box_\Phi/\Box_P$ and $\nu_m l_P$ *is* $\nu_m/\nu_P$; the parenthesis is dimensionless and the scale inside it cancels between its two terms. A display that stops at the parenthesis has left a dimensionful scale in an equation claimed to be dimensionless, which is the same error as writing $m$ where $m/m_P$ is meant; the tilde is the letter that removes it.

**What the case shows.** No value changes, because there is no value. The substitution is dimensional, not numeric, and the equation's shape is recovered rather than altered: the scale appears twice with opposite powers and leaves. Step four of the procedure does not apply, and applying it would be an error.

### A Table Where Every Row Must Reproduce the Division

**Exercises:** the table audit. An SI table of electron quantities becomes a table of ratios.

| Quantity | Ratio to its scale | Value | SI value |
|---|---|---|---|
| Mass | $m/m_P$ | $1.669\,758\times10^{-23}$ | $9.109\,384\times10^{-31}\ \mathrm{kg}$ |
| Compton length | $\lambda_m/l_P$ | $5.988\,892\times10^{22}$ | $2.426\,310\times10^{-12}\ \mathrm{m}$ |
| Compton time | $t/t_P$ | $5.988\,892\times10^{22}$ | $8.093\,300\times10^{-21}\ \mathrm{s}$ |
| Rest energy | $E/E_P$ | $1.669\,758\times10^{-23}$ | $8.187\,106\times10^{-14}\ \mathrm{J}$ |
| Rest temperature | $T/T_P$ | $1.669\,758\times10^{-23}$ | $5.929\,897\times10^{9}\ \mathrm{K}$ |
| Wave number | $\nu_m l_P$ | $1.669\,758\times10^{-23}$ | $4.121\,484\times10^{11}\ \mathrm{m^{-1}}$ |

**What the case shows.** Every converted row must equal the SI value times the conversion factor, and equal the direct division. The mass, the energy, the temperature and the wave number are one number here, which is the rest-frame interlock of §*The Original Planck Units*; the reduced set would have put the wave number at that number over $2\pi$. The two routes are the audit; when they disagree, the factor was applied to the wrong unit.

## Special Cases of Application

**Edge cases of the rule, not conventions.** Each is a decision about *applying* the substitution, so it belongs here.

**An already dimensionless quantity is untouched.** The fine-structure constant, a velocity ratio the article already writes as $v/c$, an angle in radians, a mass ratio such as $m_e/m_p$, the argument of an exponential or a logarithm, and any ratio of two like quantities are numbers already. Dividing them by a scale would be an error.

**A counting unit is a number.** $\mathrm{mol}$ appears in a few articles. Amount of substance is a count of entities, so one mole is $6.022\,140\,76\times10^{23}$ entities, a pure number. No Planck scale exists for it and none is needed; the symbol is removed by multiplication by Avogadro's number.

**An angle is a ratio of lengths.** Radians are dimensionless and stay; degrees are multiplied by $\pi/180$ and then left alone.

**A product or power of units converts factor by factor.** $\mathrm{kg\,m\,s^{-1}}$ becomes the product of a mass ratio and a velocity ratio; $\mathrm{GeV^{4}}$ becomes the fourth power of an energy ratio; $\mathrm{eV\,cm^{-3}}$ becomes an energy ratio times an inverse volume ratio. The scale table of §*The Original Planck Units* applies to each factor.

**A pure number stays a pure number.** $4\pi$, $\sqrt{2}$, $\alpha$, and the group constants of the corpus's tables carry no dimension and take no scale.

**A constant that is already a ratio needs nothing.** Where an article writes $\alpha$ or $m_e/m_p$ directly, step one passes over it.

## The Audit

**The rest-frame interlock of §*The Original Planck Units* must hold, and both scans must return zero.** A zero scan without the interlock is not yet a proof, and the interlock without a zero scan is not a conversion.

**The first scan finds a markup token,** $\mathrm{kg}$, $\mathrm{eV}$, $\mathrm{J}$, $\mathrm{cm}$ and the like:

```
grep -nE '\\mathrm\{(kg|g|mg|km|cm|mm|nm|fm|s|ms|ns|K|J|eV|keV|MeV|GeV|TeV|Hz|MHz|GHz|mol|C|V|W|N|Pa)\}' ARTICLE.md
```

**The second scan finds a bare word after a display,** as in `$m = 1.67\times10^{-27}$ kg`:

```
grep -nE '\$\s+(kg|GeV|MeV|TeV|keV|eV|cm|km|mm|Hz|MHz|GHz|mol|J|K|s)\b' ARTICLE.md
```

**The second scan is the one that is easy to forget, and it catches real cases.** A check of the corpus found an article whose units were all markup tokens except one bare `kg` after a display; the first scan alone would have certified it as converted.

**Six units are invisible to both scans, in both forms.** $m$, $W$, $N$, $Pa$, $C$ and $V$ are omitted from every list because each collides with a symbol: $m$ is the mass and the metre, $C$ is a counting constant, and $W$, $N$, $Pa$ and $V$ are short words that also name objects. So $10^{-3}$ m and $\mathrm{m}$ both pass, and so does $\mathrm{Pa}$. Those six are read by hand in step 6, and the hand pass is checked against the article's own list of dimensions rather than left to attention.

**Both scans over-report, and that is intended.** $\mathrm{T}$ and $\mathrm{m}$ also name a matrix and a symbol; those hits are read by hand and dismissed. Every other hit is a unit that survived, and a surviving unit is the failure the test looks for.

## The Test Protocol

**Three articles for the first test.** They differ in how much dimensionful content they carry. A fourth candidate, the collision-threshold exercise, is listed because it is the hardest and the most informative; whether it joins this test or waits for the second is decided once the first three are recorded.

| Candidate | What it exercises |
|---|---|
| The hierarchy article | a single ratio already written, plus the Planck scale quoted once |
| The entropy article | a table of dimensionful values, and a temperature column |
| The non-quantum limit | an equation of motion with no numbers, and a limit taken on a ratio |
| The collision-threshold exercise | a numeric computation in $\mathrm{MeV}$ and $\mathrm{kg}$, with a bare unit after a display |

**Why the fourth is the candidate.** It carries threshold energies, masses and a ratio, and it contains both forms of unit token, so it would test the audit as well as the conversion. It is the case most likely to break the procedure, which is why it is named before it is used.

**What to record for each.** The number of displays converted, the number of table rows converted, the unit-token count before and after step 6, the symbols that were doubtful in step 1, and any sentence whose meaning changed.

**What the test decides.** Whether the working table covers the corpus's symbols; whether the residue rule keeps the Compton and Klein-Gordon forms recognisable; whether the prose conversion is mechanical or needs judgement; and whether step two is safe to attempt at all.

**The result is reported in the chat, not written into the article.** The test is evidence for the propagation decision, and the decision is taken on the evidence.

## What This Step Leaves for Later

**The collapse is not here.** Step one leaves the ratio visible: $M/m_P$, not $M$. The article is not declared to be in Planck units, though the corpus now admits that declaration; the declaration belongs to step two.

**No SI column is dropped here.** The SI value stays beside the ratio, because the pair is what makes the conversion checkable.

**The Coulomb fold is not here.** Charge is divided by $q_P$ and nothing more; the residue $\sqrt{\alpha/(2\pi)}$ stays visible, and the fine-structure constant $\alpha$ appears only as its square. Setting $4\pi\epsilon_0$ to one is a separate declaration, admitted from the head of an article and taken in step two or not at all, and it deletes the dimension label of charge without changing any ratio of this step.

**The norm does not change in this step.** The temporal slot is a length because $ct$ is a length and the corpus already writes it that way, not because $c$ is set to one; this step sets nothing to one. The four coefficients of the material position were four lengths before and after.

## Summary

**This note establishes a procedure, not a set of conventions.** The conventions are in *Physics Units and the Original Planck Units*, §*The Original Planck Units*, and are not repeated here.

**Classification comes first.** Deciding what each symbol is, in step 1, is the hard part; steps 2 to 6 are mechanical once it is done.

**Each worked example tests a different failure mode.** A scale ratio that cancels constants, a $2\pi$ residue that must stay written, an equation whose two terms share one scale so the scale cancels, and a table that must reproduce its own division.

**The audit is two scans, a hand pass and the interlock.** A surviving unit token is a failure; six bare units are invisible to the scans and are read by hand; a zero scan without the interlock is not yet a proof.

**The test is three articles, then a decision on propagation;** the fourth candidate is decided with it.

## Further Reading

- *Physics Units and the Original Planck Units*  -  §*The Physics Dimensions* the five dimensions, §*The Original Planck Units* the original set: the constants, the scales, the rule, the residues, the conversion factors and the interlock.
- *Common Elements Conventions*  -  the glyph catalogue, the operators and the observables.
- *Norm and Pairing Conventions*  -  the four norms and the sum of four squares.
- *Audit: The SI Base Dimensions*  -  the dimension-count scan that step one makes unnecessary and step two makes coarser.
- *The Three Wavenumbers of a Particle*  -  $\lambda_m$, $\lambda_\Phi$, $\lambda_t$ and the $2\pi$ bookkeeping used above.
