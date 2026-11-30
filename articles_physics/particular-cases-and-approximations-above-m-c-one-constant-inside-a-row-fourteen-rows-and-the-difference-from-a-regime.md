# __Particular Cases and Approximations Above $M_{\mathrm{VR}}$: One Constant Inside a Row, Fourteen Rows, and the Difference From a Regime__

----> <a href="../articles_physics_simplified/particular-cases-and-approximations-above-m-c-one-constant-inside-a-row-fourteen-rows-and-the-difference-from-a-regime_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The Complete Lagrangian Density of the Primordial Model](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) carries fifteen constants and eleven rows. **Which of them may be given a value, what does each value do, and what is the difference between taking a value and taking a regime?**

**The answer.**

$$
\boxed{\;\text{one constant multiplies a piece inside a row, fourteen are rows, and one of the fifteen can be zeroed without deleting anything.}\;}
$$

**Of the fifteen constants, exactly one — $g_{4}$ — sits inside rows $1$, $2$ and $3$ rather than being the coefficient of a row. The other fourteen are the coefficients of eight rows.** That single fact decides which particular cases exist, which of them shorten the expression, and why the force-free case is the only one that leaves the eleven rows standing.

**The scope.** This article is **above VR only**. The group is $\mathrm{SU}(4)$ and the vacuum is $\Xi=0$; $M_{\mathrm{VR}}$ is the energy of *Biquaternion Universe Vacuum Restructuring (VR)*, where the vacuum is taken and masses appear. **Nothing here takes a vacuum, and nothing here reads a mass off a condensate.**

## Two Kinds of Statement

**A particular case fixes a value inside the written expression.** It selects one point of the parameter space and reads the expression there. **An approximation names a regime** and says what the expression becomes in it.

**The two differ in what they are allowed to drop, and the difference is testable.**

| | particular case | approximation |
|---|---|---|
| what it fixes | one value of one constant | a regime — a scale, a ratio, a truncation |
| what it deletes | only rows whose coefficient is the value it fixes | terms, by an ordering or a cut |
| truncation error | **none**; the value is exact | a remainder, stated as a power of the small parameter |
| can it create a row | no | no |
| what it preserves | the field list | the field list, usually |

**A case is exact and an approximation is not.** Setting $\lambda_{1}=0$ is a value, and the expression at that value is the expression — there is no remainder. **Taking $p^{2}/M^{2}\ll1$ is a regime**, and what is dropped is precisely the part that makes the remainder small. **A reader may verify which one he is reading by asking what is missing and why**: in a case nothing is missing that the constant did not carry, and in an approximation something is missing that a ratio made small.

**The corpus keeps the two apart because they are answerable to different checks.** A case is checked by substitution and by counting the rows that survive; **an approximation is checked by an error bar**, and by whether the neglected term is the one the next order would restore.

## Where Each of the Fifteen Sits

**The fifteen constants are one coupling, two masses, four quartics and eight Yukawa numbers**, and their placement in the row list is not uniform.

| constant | block | how it occurs | rows |
|---|---|---|---|
| $g_{4}$ | gauge | **inside** the curvature and the two covariant derivatives | $1$, $2$, $3$ |
| $\mu_{\Xi}$ | scalar mass | coefficient of a monomial | $4$ |
| $\mu_{s}$ | scalar mass | coefficient of a monomial | $5$ |
| $\lambda_{1}$, $\lambda_{2}$, $\lambda_{3}$, $\lambda_{4}$ | quartic | coefficient of a monomial, one each | $6$, $7$, $8$, $9$ |
| $y$, $y'$ | Yukawa | coefficient of a bilinear, eight real numbers | $10$, $11$ |
| $\zeta$ | fixing | coefficient of the fixing row, outside the eleven | gf |
| $\theta_{4}$ | topological | multiplies no row | none |

**Rows $1$, $2$ and $3$ have coefficient $1$ each.** Their kinetic terms are canonically normalised by construction, and $g_{4}$ enters as the factor of the interaction pieces *inside* them: the commutator in $F$, and the connection term in each covariant derivative. **So $g_{4}$ is the only constant that does not own a row.**

**Every other constant of the eleven owns one.** A row whose coefficient is zero is not a row, so fixing any of the fourteen to zero **deletes the rows it owns** and nothing else.

**Two constants sit outside the eleven and behave differently again.** $\zeta$ multiplies the gauge-fixing row, which is a row but not a physical one; $\theta_{4}$ multiplies a total derivative and therefore no row at all.

## What Zeroing a Coefficient Does

**Run down the fourteen and read the deletion.**

| value fixed | rows deleted | interaction types lost | what remains |
|---|---|---|---|
| $\mu_{\Xi}=\mu_{s}=0$ | $4$, $5$ | the scalar two-point insertion | sixteen massless scalars with quartics |
| $\lambda_{1}=\dots=\lambda_{4}=0$ | $6$–$9$ | $\Xi\Xi\Xi\Xi$ | two-mass scalars, free apart from the Yukawa |
| $y=y'=0$ | $10$, $11$ | $\bar\xi\xi\Xi$ | sixteen massless fermions, no mass reachable at any value |
| $g_{4}=0$ | **none** | $AAA$, $AAAA$, $\bar\xi A\xi$, $A\Xi\Xi$, $AA\Xi\Xi$ | the same eleven rows, with three interiors emptied |

**The first three rows of that table are ordinary cases**, and each shortens the display by deleting rows. **The fourth is the anomaly**, and it is the reason this article exists: five of the seven interaction types die while all eleven rows survive.

**The deletion is exact in every row of the table.** No value leaves a term behind with a small coefficient, and none drops a term whose size is unknown. **That is what makes these cases and not approximations**, even where the row count falls by four.

**What a case may not do is stated once and applies throughout.** A case cannot create a row: the census that produced the eleven was taken with $\mathrm{SU}(4)$ gauged and with the same field content, **so a term absent from the ledger is absent at every value of every constant.** A reader who wants a Proca mass, or a bare fermion mass, is asking for a longer ledger and not for a value.

## The One Case That Empties the Force

**$g_{4}=0$ is the case with no force, and it is worked in full one category below**, under *Biquaternion Universe Primordial Model Force-Free*, in [the article on it](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html). **Three of its results belong here, because they are what the placement of $g_{4}$ buys.**

**First, the row list cannot shrink.** $g_{4}$ multiplies pieces inside three rows, so its value empties those pieces and leaves the rows. **Eleven rows before, eleven after**, and no rearrangement of the display changes that.

**Second, the simplification is a factorisation.** The case separates into four blocks — the fifteen abelian connections, the sixteen Weyl fields, the scalar potential, the Yukawa coupling — and **only the Yukawa block carries two different fields.** The gauge block and the fermion block hold no parameter at all, so all fourteen remaining constants sit in two blocks instead of four.

**Third, the algebra changes and the content does not.** The structure constants leave the curvature, the local symmetry becomes fifteen commuting phase rotations, and global $\mathrm{SU}(4)$ survives and keeps the quartet index contracting in rows $2$, $3$, $10$ and $11$.

**The count, for reference.** Seven interaction types become two, fifteen constants become fourteen, four constant blocks become three, and the eleven rows are untouched.

## The Four Absences, Which Are Approximations

**The other half of this section's name, and the half that is not a case.**

**No electroweak sector.** The phase has one simple group and no second factor, **so there is no $W$, no $Z$ and no photon in it.** Acquiring one means acquiring a second factor — that is a change of group and not a value.

**No strong sector.** One simple group admits no separate eight-dimensional factor: $\mathfrak{su}(4)$ has no $\mathfrak{su}(3)$ ideal, **so no eight of the fifteen is a sector of its own.** Reaching $\mathrm{SU}(3)$ means taking a vacuum, and that is [*Biquaternion Universe Vacuum Restructuring (VR)*](../physics.html)'s business and not this band's.

**No flavour mixing beyond one matrix.** The eight Yukawa numbers are two matrices on the copy index and the corpus writes the tie $y'=\tfrac14y$. **Acquiring a second independent matrix is a change of ledger**, since the census admits one bilinear per structure type.

**No scale.** $\mu_{\Xi}$ is a coefficient and not a vacuum expectation, and **$M_{\mathrm{VR}}$ enters the expression nowhere.** Acquiring a scale means acquiring a condensate, which is a vacuum and belongs to VR.

**Each of the four is an approximation in the only sense that matters here: none of them can be reached by a value.** A reader who asks which constant to fix in order to obtain a $W$ has asked for something the expression does not contain at any point of its parameter space. **That is the test that separates the two halves of this section**, and it is why the four absences are listed as absences rather than filed as cases.

## The Ledger of Cases

**Which values are worth taking, and what each is worth.**

| case | exact? | shortens the display? | changes the algebra? | written? |
|---|---|---|---|---|
| $g_{4}=0$ | yes | no, eleven rows stay | yes, abelian | **yes**, one category below |
| $\lambda_{k}=0$ | yes | yes, four rows | no | open |
| $y=0$ | yes | yes, two rows | no | open |
| $\mu_{\Xi}=\mu_{s}=0$ | yes | yes, two rows | no | open |
| $\zeta$ any value | yes | no | no | not worth taking: unobservable |
| $\theta_{4}$ any value | yes | no | no | not worth taking: total derivative |

**The last two rows are cases that cost an article nothing and buy nothing**, and the corpus says so rather than writing them. **$\zeta$ is a gauge choice and $\theta_{4}$ multiplies an exact form**, so no observable depends on either, and a value of either is a convention and not a case.

**The middle three are open and each is a short article**, and none of them is a force-free statement: they remove an interaction and keep the force.

## Checks

1. $15=1+2+4+8$: one coupling, two masses, four quartics, eight Yukawa numbers.
2. $g_{4}$ appears inside rows $1$, $2$, $3$; those rows have coefficient $1$; hence $g_{4}$ owns no row.
3. $\mu_{\Xi}$, $\mu_{s}$ own rows $4$, $5$; $\lambda_{1}$–$\lambda_{4}$ own rows $6$–$9$; $y$, $y'$ own rows $10$, $11$.
4. Zeroing an owned coefficient deletes its rows; zeroing $g_{4}$ deletes none.
5. $7=5+2$: the five types fed by the covariant derivative die at $g_{4}=0$, the two unfed types survive.
6. The four absences are unreachable by any value, which is the case-approximation test applied to each.

## Summary

**One constant of fifteen sits inside a row and fourteen own rows.** That placement decides everything in this section: $\mu_{\Xi}$, $\mu_{s}$, the four quartics and the eight Yukawa numbers delete their own rows when set to zero, and $g_{4}$ empties three rows' interiors and deletes nothing.

**A particular case is a value and an approximation is a regime**, and the test is the truncation error: a case has none and an approximation has one. **The four absences of the phase — no electroweak sector, no strong sector, no flavour mixing beyond one matrix, no scale — are approximations in this sense**, because no value of any constant reaches them.

**The no-force case is the anomaly in the ledger**: the only case that keeps all eleven rows, the only one that changes the local algebra, and the only one whose simplification is a factorisation rather than a deletion. **It is worked one category below**, and this article supplies the placement argument the case rests on.

## Summary of Notation

| symbol | meaning |
|---|---|
| particular case | a value assigned to one constant inside the written expression; exact; deletes only rows that constant owns |
| approximation | a regime, with a truncation error and a dropped term |
| $g_{4}$ | the one gauge coupling; inside rows $1$, $2$, $3$; owns no row |
| $\mu_{\Xi}$, $\mu_{s}$ | coefficients of rows $4$, $5$ |
| $\lambda_{1}$–$\lambda_{4}$ | coefficients of rows $6$–$9$ |
| $y$, $y'$ | coefficients of rows $10$, $11$; eight real numbers |
| $\zeta$ | coefficient of the gauge-fixing row; no observable depends on it |
| $\theta_{4}$ | multiplies a total derivative; owns no row |

## Further Reading

- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html)
- [The Audit Above $M_{\mathrm{VR}}$](the-audit-above-m-c-every-constant-against-every-piece.html)
- [The Coefficients Above $M_{\mathrm{VR}}$](the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html)
- [The Particular Case With No Force](the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html)
