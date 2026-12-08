# __Audit: The Two Primordial Notes, Cases and Approximations__


*Conventions.* We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.
*Status.* Internal review record, version 6, written 2026-12-04 on the working tree. Not an article. It records the
state of the two notes, what was wrong in earlier drafts, what was repaired, and which claims are the notes' own and
not the corpus's.

*Why version 6.* Version 5 presented $v/c\to0$ as one ratio read from two sides. It is two limits: on a
configuration (the velocity of a solution, which is §6's static row) and on a population (the speed $\sqrt{T/m}$, the
mirror of §4.3). §6.1 separates them, and both the note's §7.1 and this audit now say that $v/c\to0$ is written twice
with two different verdicts.

*Why version 5.* Version 4 audited nine corners and thirteen failed candidates with no velocity row. The
non-relativistic limit $v/c\to0$ was present only as a refused requirement in §9 and as the static slice in §6; it is
now the thirteenth count in §7, with §7.1 stating the reason and the phase's clock. §6 records the change.

*Why version 4.* Version 3 gave the large-coupling corner the endpoint $\infty$, with $\alpha_{4}$ as the
parameter. Every corner now ends at $0$ and the fifth is written $1/g_{4}\to0$. §4 records the change.

*Why version 3.* Versions 1 and 2 audited **three** notes, because the approximation material had been split across
`approximations-of-the-primordial-phase.md` and a second file, `further-limits-of-the-primordial-phase.md`. That
split was wrong: the corpus has one article on the approximations of this phase, and the material belongs in one file.
The second file is deleted and its content is merged into §4, §5, §6, §7, §8 and §11 of the surviving note. §7 records
the merge.

## 1. The State of the Two Notes

| note | lines | tables | md5 | sections |
|---|---:|---:|---|---|
| `tree-of-cases-from-primordial-model.md` | $606$ | $7$ | `dcbb4e96` | $1$–$7$, Summary, Notation, Further Reading |
| `approximations-of-the-primordial-phase.md` | $602$ | $13$ | `d21023fc` | $1$–$11$, Summary, Notation, Further Reading |

Counts taken with `wc -l` and `md5sum` on the tree above. A reader who finds a different number is reading a later
tree.

**Structural checks, both notes.** No line carries an unpaired dollar sign; every table is rectangular within itself;
every `§n.m` reference resolves to a heading in the same file.

**Cross-links.** The case note links the approximations note; the approximations note links the case note and this
audit. One file each way, and no third note.

## 2. The Single Approximation Article

The merged note runs in eleven sections, and the merge is the point of version 3.

| § | what it holds |
|---|---|
| $1$ | the definition: a case assigns a value, an approximation is a limit in a ratio; the endpoint table ($0$, $\infty$, $1$) and the convention that every corner is written with endpoint $0$ |
| $2$ | the corpus's five limits, written with ratio, endpoint and the phase's own value |
| $3$ | the five one by one, $3.1$–$3.5$ |
| $4$ | four further limits that pass the test: decoupling, split scalar, thermal, constant background |
| $5$ | the budget: nine corners, one number, two error bars |
| $6$ | four that pass in form and are unlicensed: fugacity, static, ultralocal, sudden |
| $7$ | thirteen that fail by a count, and §7.1 on the non-relativistic corner |
| $8$ | the four failures — one-sided, void, swallowed, reversed — applied to the nine |
| $9$ | the six requirements the phase fails |
| $10$ | where the phase is the better side |
| $11$ | the master table, nine corner rows plus two marked non-corner rows for $v/c\to0$, all ending at $0$ |
| $7.1$ | the non-relativistic corner: why it is the mirror of §4.3, the three counts, the clock |

**The count discipline.** The title says five; §4 adds four; §5, §8 and §11 say nine. No sentence lets nine read as a
corpus count, and §11's note says rows $1$–$5$ are the corpus's.

## 3. What Was Recomputed

| quantity | value | source |
|---|---|---|
| $\alpha_{4}/\pi$ at $M_{X}$ | $1.846\%$ | $0.058/\pi$ |
| $\alpha_{4}/\pi$ at $M_{P}$ | $0.430\%$ | $0.0135/\pi$ |
| $1/\alpha_{4}$ at $M_{X}$, $M_{P}$ | $17.24$, $74.07$ | $1/0.058$, $1/0.0135$ |
| their ratio | $4.30$ | the note prints $4.3$ |
| e-folds between the scales | $31.59$ | $\ln(1.22\times10^{19}/2.33\times10^{5})$ |
| running slope | $1.799$ per e-fold | $57$ units over $31.59$; exact from $b_{0}=\tfrac{34}{3}$ gives $1.804$ |
| $e^{-2\pi/\alpha_{4}}$ at $M_{X}$, $M_{P}$ | $8.96\times10^{-48}$, $7.42\times10^{-203}$ | the note prints $9.0$ and $7.4$ |
| $(E/\Lambda)^{2}$ at $\Lambda=M_{X}$ | $3.65\times10^{-28}$ | the derivative-cut error |
| massless components | $46$ of $62$ | $15$ connections and $8$ Weyl, two each, plus $16$ scalars |
| $1/N$, $1/N^{2}$ at $N=4$ | $0.25$, $0.0625$ | the mean-field ledger |

Every row checks. The printed slope $1.804$ is the exact-$b_{0}$ value; the $1.799$ from the rounded endpoints is the
roundabout route, and the note's figure stands.

## 4. Findings Repaired

Severity: **A** = was wrong and is repaired; **B** = an extension, labelled as such; **C** = structural.

| # | site | finding | what the note now says |
|---|---|---|---|
| A1 | §2, row $2$ | WKB was written $\varepsilon_{\mathrm{ad}}=\lambda\lvert\partial^{2}S\rvert/\lvert\partial S\rvert^{2}$, which has the dimension of an inverse action. | $\varepsilon_{\mathrm{ad}}=\dfrac{1}{2\pi\nu_{\Phi}L}=\dfrac{h}{2\pi pL}\to0$, equivalently $L\to\infty$ at fixed $\nu_{\Phi}$. |
| A2 | §3.2 | $\varepsilon_{\mathrm{ad}}=1/(\gamma\beta)$ was asserted; it holds only when the amplitude's length is the reduced Compton wavelength. | The derivation is printed: $\varepsilon_{\mathrm{ad}}=\bar\lambda_{C}/\bar\lambda=mc/p=1/(\gamma\beta)$, stated as a coincidence at one scale. |
| A3 | §4.1 | "Exactly the no-scalar case" is false: integrating out the scalars induces $\bar\xi\xi\bar\xi\xi$ and mixed operators at dimension six. | Endpoint is the case **plus the induced tower**, and the sentence that separates the axes: a case deletes rows and nothing appears, a corner deletes a field and its tower appears. |
| A4 | §7 | Classical relativity was listed as a metric limit; in this corpus it is the name of the tree-level corner. | The row says it is not a separate corner and points at §3.1. |
| A5 | §7 | $N_{f}=8$ used the Weyl count where the corpus counts Dirac fields. | Four Dirac, eight Weyl, both printed. |
| A6 | §4.4 | "A truncation the corpus has never declared" is too strong; the derivative expansion *is* declared. | What is undeclared is the **error** on $0.0570\lambda_{1}^{2}$. |
| C1 | whole file | The material was split across two files, one of them a continuation with its own title, summary and notation. | One file, eleven sections, one summary, one notation table, one Further Reading. |
| C2 | §4 | The three admission questions were defined only in the deleted file. | Stated at the head of §4 as a numbered list. |
| C3 | §6, §7 | Those sections were the deleted file's §3 and §5. | Renumbered into the single note, with every internal reference rewritten. |
| C4 | Further Reading | A bullet pointed at the deleted file. | Removed; the bullet now points at this audit. |
| C5 | §1, §2, §3.5, §5, §8, §11, Summary | The large-coupling corner was written $\alpha_{4}\to\infty$ with endpoint $\infty$, the only row not ending at $0$, and the note built a four-versus-one asymmetry on that. | Written $1/g_{4}\to0$ with endpoint $0$; the asymmetry is restated as what it is — not an endpoint difference but the absence of a series to truncate. §5 of this audit says why. |

## 5. The Endpoint Convention, and What It Does Not Hide

| | version 3 | version 4 |
|---|---|---|
| the corner's limit | $\alpha_{4}\to\infty$ | $1/g_{4}\to0$ |
| its endpoint | $\infty$ | $0$ |
| the phase's own value | $\alpha_{4}=0.058$ to $0.0135$ | $1/g_{4}=1.17$ to $2.43$, order one |

The change is one of naming: $g_{4}\to\infty$ and $1/g_{4}\to0$ are one statement, and the second lets every row of
the tables end at the same number. The note now says so in §1 and §2 rather than leaving the reader to wonder why nine
limits share an endpoint.

**What the change must not be read as claiming.** That all nine corridors truncate. Eight do: the small parameter
multiplies a convergent series, and the error is the first neglected term. The fifth does not, at any order — the series
in $g_{4}$ diverges, so no term can be dropped to leave a remainder, and the corner's content is the weight
$e^{-2\pi/\alpha_{4}}=e^{-8\pi^{2}/g_{4}^{2}}$, a function of the small parameter rather than a series in it. The note
states this in §2 and carries it into the notation table's definition of a corner.

| quantity | value at $M_{X}$ | value at $M_{P}$ |
|---|---|---|
| $\alpha_{4}$ | $0.058$ | $0.0135$ |
| $g_{4}=\sqrt{4\pi\alpha_{4}}$ | $0.8537$ | $0.4119$ |
| $1/g_{4}$ | $1.171$ | $2.428$ |
| $e^{-8\pi^{2}/g_{4}^{2}}$ | $8.96\times10^{-48}$ | $7.42\times10^{-203}$ |

The fourth row is the weight, and it agrees with $e^{-2\pi/\alpha_{4}}$ to the digits the note prints. The third row is
the reason the corner is empty in a second sense: its parameter sits at order one throughout the phase, so the corner is
not merely unreached but barely approachable.

## 6. The Thirteenth Count, and the Mirror

| | version 4 | version 5 |
|---|---|---|
| $v/c\to0$ | in §9 as a refused requirement, and in §6 as the static slice | the thirteenth row of §7, a subsection §7.1, §9 with an endpoint, and rows $10$ and $11$ of §11's master table |
| the count of failures | twelve | thirteen |
| the reason given | a count ($46$ of $62$ massless) | the count, the inverted ratio, and the phase's duration |

**Why it looked like an omission.** The corner is real — the corpus's lattice has $v/c$ as a coordinate, and its
non-relativistic end is the Schrödinger and Thomas family — but above $M_{\mathrm{VR}}$ the coordinate's value is at the
far end. The note now carries the symbol in two places, and §7.1 says why they are not the same limit.

### 6.1 One symbol, two limits

$v/c\to0$ is written in two rows of the note because it names two different limits. They differ in what is held fixed,
and therefore in what the corner is a corner *of*.

| reading | what $v$ is | what the limit needs | what is held | where it sits | the phase's verdict |
|---|---|---|---|---|---|
| kinematic | the velocity of a solution | a rest frame, nothing else | the configuration | §6's *static* row | **passes in form**, unlicensed: the backgrounds are static already |
| thermal | $\sqrt{T/m}$, the mean speed of an occupation | a bath with a temperature | the temperature | §7's thirteenth row | **fails by a count**: the inequity points the wrong way |

**Why they are not interchangeable.** A static configuration has $v=0$ at any temperature, and a hot bath has
$v\sim\sqrt{T/m}$ whatever the background does. So the first is available above $M_{\mathrm{VR}}$ at every $T$ and the
second is not available at any $T$ the phase contains. Only the thermal reading is the mirror of §4.3's
$\mu_{\Xi}/T\to0$; the kinematic reading has no mirror, because a solution's velocity is free and a population's is not.

**Both readings are in the master table.** §11 carries them as rows $10$ and $11$, marked $\dagger$ and $\ddagger$ and
excluded from the nine by a note under the table, so a reader who scans only §11 still meets the symbol with both
verdicts attached.

**Why this is not double counting.** The two rows are about different objects — a trajectory and a state — and they
carry different verdicts. The note's §7.1 table states the same distinction for the reader of the article; this table
records it for the reader of the audit, because a symbol listed twice in one note is otherwise the first thing a
referee flags.

**The three counts, and which is the corpus's.** Composition ($46$ of $62$ massless) and the equation of state ($w$
sweeps $[-1,+1]$; $w=\tfrac13$ only under a bath, from the primordial-fluid article) are quotations. The temperature
inequality $T\gtrsim M_{\mathrm{VR}}\gtrsim\mu_{\Xi}$ is arithmetic on two printed numbers, with the sign of the
second unknown.

**The clock is the note's, and is labelled.** The corpus supplies no temperature and no cosmic time. The note's
inference is radiation domination with $g_{*}=60$ from the content ($15\times2+8\times2\times\tfrac78+16$) and
$t=1/(2H)$:

| $T$ | $t$ | note |
|---|---|---|
| $M_{\mathrm{VR}}=8.169\times10^{-15}$ | $3.7002\times10^{25}$ | the phase's end |
| $M_{X}=7.6135\times10^{-15}$ | $4.2922\times10^{25}$ | six per cent later |
| $0.3268$ | $0.0229$ | the phase's start |

So the whole phase lasts $3.7002\times10^{25}$. It is short *because* it is hot: $t\propto T^{-2}$, so almost
all of the interval is spent in its last decade. A non-relativistic population needs the universe to cool through its
own mass, and the phase ends at $8.169\times10^{-15}$ before that happens inside it. This is an argument the corpus
cannot make, because it has no clock; the note makes it, and says so.

## 7. The Extensions, Labelled

Five claims in the note are the note's and not the corpus's.

**B1. The thermal Debye length.** The corpus says the phase has no Debye length and gives the reason in *The Promotion
of the Case With No Force*: the free connection gas's charges are zero, which is $g_{4}=0$. The inference that at
$g_{4}\neq0$ and $T\gg\mu_{\Xi}$ a mass $m_{D}^{2}\propto g_{4}^{2}T^{2}$ appears is textbook and computed nowhere
above $M_{\mathrm{VR}}$. Unverified, and the note's.

**B2. The split-scalar ratio.** $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})$ is the note's construction; the corpus prints the two
eigenvalues and never takes the split.

**B3. The threshold ordering.** That two decoupling thresholds exist is exact; which comes first depends on
$\operatorname{sign}\mu_{s}$, which the corpus does not fix.

**B4. The swallowed verdict on the mean field.** $1/N=0.25$ against $1/16$ is a quarter — large, not exceeding. The
note says "at the edge" for that reason.

**B6. The phase's duration, $3.7002\times10^{25}$.** The corpus gives no temperature and no cosmic time above
$M_{\mathrm{VR}}$. The number is the note's, from radiation domination, $g_{*}=60$ and $t=1/(2H)$; it is exact enough to
one figure and it is an inference, not a quotation. The corpus statement it leans on is stronger and safer: the action
above $M_{\mathrm{VR}}$ *does not supply a temperature at all*, which the primordial-fluid article states.

**B5. The count of nine.** The corpus says five. §4 adds four, §5 and §11 print nine, and §11 says which rows are the
corpus's. Nine is never a corpus count.

## 8. What the Note Does Not Claim

1. **No case is an approximation.** The one meeting point, decoupling's endpoint, is stated with the tower the corner
   adds, which is why the meeting is not an identity.
2. **No number is a measurement.** $\alpha_{4}$ is a one-loop value at the matching scale; every error bar inherits
   that.
3. **Nothing crosses $M_{\mathrm{VR}}$.** The broken phase's corners are named as refusals and never used.
4. **The four additions do not enlarge the budget.** Five corners become nine; paid error bars stay at one, used twice.

## 9. The Merge

| item | before | after |
|---|---|---|
| files | two: `approximations-of-the-primordial-phase.md` ($294$ lines) and `further-limits-of-the-primordial-phase.md` ($249$ lines) | one: `approximations-of-the-primordial-phase.md` ($602$ lines) |
| titles | two, the second a continuation | one, of the form the corpus uses |
| summaries | two | one |
| notation tables | two, overlapping | one, seventeen rows |
| master tables | two, five rows and eight rows | one, nine rows |
| cross-references | three §refs pointed at "the companion approximations note" | all point inside one file |
| the second file | existed | deleted |

The merge changed no physics. It removed one duplicate summary, one duplicate notation table, one duplicated master
table and three ambiguous cross-references, and it put the four further limits beside the five they extend, which is
where a reader needs them.

## 10. Open

1. The thermal corner's Debye length is the phase's only second length and is currently an inference (B1).
2. If the split-scalar corner is kept, state that its direction depends on $\operatorname{sign}\mu_{s}$ (B2, B3).
3. The constant background is the row worth writing first, since $0.0570\lambda_{1}^{2}$ is already a
   constant-background number and the truncation's error is nowhere numbered.
