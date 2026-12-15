# __Assembling the Coefficient: A Check Ladder That Is Not Self-Certifying__


----> <a href="../articles_physics_simplified/assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The three terms are added, and then the sum is confronted with seven contents whose coefficients are known from outside this section. The ladder is the article: a formula that reproduces seven independent answers has passed seven tests, and a reader can locate any disagreement in one row.

**Why a ladder and not a proof.** No finite list of checks proves a formula. What the list does is make each *kind* of error visible: a wrong sign fails the QED row, a wrong gauge coefficient or ghost sign fails the pure-Yang–Mills row, a wrong factor of two fails the super-Yang–Mills row, a wrong scalar convention fails the Standard Model row, a wrong normalisation fails the abelian row, and a wrong adjoint index fails the primordial row. Six independent failure modes, seven rows, and each row is a different combination of inputs.

**The standing.** Standard theory, assembled and checked. Every row's target value is either measured (QED's $-\frac43$), exact (super-Yang–Mills's $3C_A$), or textbook (QCD's $7$ at six flavours, the Standard Model's $\frac{19}{6}$ and $-\frac{41}{10}$). None is derived from this corpus, which is the point: the checks would be worthless if they were.

## The Assembly

**The three terms, with the primordial content.** With $C_A=4$, four Dirac fermions in the quartet, and one Hermitian $4\times4$ scalar of index $4$:

$$
b_{0}=\frac{11}{3}\cdot4-\frac{4}{3}\cdot\frac{1}{2}\cdot4-\frac{1}{6}\cdot4
=\frac{44}{3}-\frac{8}{3}-\frac{2}{3}
=\frac{34}{3}=11.333 .
$$

**The same sum in decimals, and why the decimal form is untrustworthy.** $14.667-2.667-0.667=11.333$. The three decimal terms are individually rounded, so a reader who adds them gets $11.333$ or $11.334$ depending on the order; the exact form $\frac{34}{3}$ is the answer and the decimal is a display. Every table in this section quotes both, and the exact form is the one to compare.

**The bracket the answer sits in.** Pure Yang–Mills at $\mathrm{SU}(4)$ gives $\frac{44}{3}=14.667$; adding the fermions gives $\frac{44}{3}-\frac83=12$; adding the scalar gives $\frac{34}{3}=11.333$. The two intermediate values are components, not candidates: a note that quotes $12$ has forgotten the scalar, and a note that quotes $14.667$ has forgotten the matter.

**The sign, once more, because it is the result.** $b_0>0$: the phase is asymptotically free. The margin is the ratio $\frac{44}{3}/(\frac{8}{3}+\frac{2}{3})=\frac{44}{10}=4.4$: the gauge term exceeds the matter terms by a factor four and a half.

## The Seven Checks

**Each row is a different combination.**

| content | $C_A$ | fermions | scalars | $b_0$ | source of the target |
| --- | --- | --- | --- | --- | --- |
| pure Yang–Mills, $\mathrm{SU}(3)$ | $3$ | none | none | $11$ | known exactly; lattice and two-loop agreement |
| QCD, $N_f=6$ | $3$ | $6$ Dirac, $T_R=\frac12$ | none | $7$ | textbook; the $N_f=5$ form, $\frac{23}{3}$, is the measured running at $M_Z$ |
| QED, one Dirac | $0$ | $1$ Dirac, $T_R=1$ | none | $-\frac43$ | measured vacuum polarisation |
| Standard Model $\mathrm{SU}(2)$ | $2$ | $6$ Dirac doublets | one complex doublet | $\frac{19}{6}$ | textbook |
| Standard Model $\mathrm{U}(1)_Y$, $\frac35$ normalisation | $0$ | the fifteen Weyl per generation | one doublet | $-\frac{41}{10}$ | textbook |
| super-Yang–Mills | $N$ | one adjoint Weyl | none | $3C_A$ | exact (NSVZ) |
| the primordial phase, $\mathrm{SU}(4)$ | $4$ | $4$ Dirac in the quartet | one Hermitian $4\times4$ | $\frac{34}{3}$ | from the six rows above |

**What each row would catch.**

| row | if it fails, the error is |
| --- | --- |
| pure Yang–Mills | the gauge coefficient, or the ghost's sign |
| QCD | the fermion coefficient, or the $N_f$ counting |
| QED | the overall sign of the matter term |
| Standard Model $\mathrm{SU}(2)$ | the complex-scalar convention $T_Sn_s=1$ |
| Standard Model $\mathrm{U}(1)$ | the normalisation of an abelian charge |
| super-Yang–Mills | the half-Dirac value of one Weyl field |
| the primordial phase | the adjoint index $T=C_A$ rather than the dimension |

**The QCD row in numbers.** $\frac{11}{3}\cdot3-\frac43\cdot\frac12\cdot6=11-4=7$. The zero of this line is at $N_f=\frac{11C_A}{4T_R}=16.5$, which is the textbook edge of asymptotic freedom for three colours; a reader who obtains $11-\frac23N_f$ has the same answer written with $T_R$ absorbed, and the two forms are the two normalisations of the same arithmetic.

**The Standard Model's two rows in numbers.** $\mathrm{SU}(2)$: $\frac{22}{3}-4-\frac16=\frac{19}{6}=3.1667$. $\mathrm{U}(1)$ with the grand-unified normalisation: $\frac35\left[-\frac23\cdot10-\frac16\cdot1\right]=\frac35\cdot\left(-\frac{41}{6}\right)=-\frac{41}{10}=-4.1$, where $10=\sum_{\text{Weyl}}Y^{2}$ over three generations and $1=\sum_{\text{real}}Y^{2}$ for the Higgs. The same content in the ordinary normalisation gives $-\frac{41}{6}$; the ratio $\frac35$ is the normalisation and nothing else.

**The super-Yang–Mills row in numbers.** $C_A$ for the gauge sector, one adjoint Weyl fermion: $\frac{11}{3}C_A-\frac43\cdot C_A\cdot\frac12=\frac{11}{3}C_A-\frac23C_A=3C_A$. The exact NSVZ beta function has this as its one-loop term, which makes this row the only one whose target is known to all orders in the same theory.

**The primordial row, both routes.** $-\frac43\cdot\frac12\cdot4=-\frac83$ counting Dirac fields; $-\frac23\cdot8\cdot\frac12=-\frac83$ counting Weyl fields. The scalar: $-\frac16\cdot4=-\frac23$. Total $\frac{44}{3}-\frac83-\frac23=\frac{34}{3}$.

## What the Ladder Does Not Establish

**It does not test two loops.** A coefficient can pass all seven rows and be wrong at the next order, because the two-loop coefficient is a different function of the same inputs. [The second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) is where that is treated; the one-loop ladder says nothing about it.

**It does not test the truncation.** $b_0$ is the first term of a series whose next term is suppressed by one power of $\alpha$ — a suppression that weakens as $\ln\mu$ grows, so a line stretched over many decades is not the truncation the matching value was quoted at. A reader who uses the one-loop line over fourteen decades has used a truncation, and [the primordial coupling article](the-primordial-coupling.html) states the cost of that use in as many words.

**It does not test the content.** Every row takes its content as given. Whether the phase has four Dirac fermions is a declaration; whether the coefficient of four Dirac fermions is right is what the ladder tests. The two questions are separate and [the census articles](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html) carry the first.

**It does not survive a change of content silently.** $N_f$ changes at a threshold, so the coefficient is piecewise: above the top quark's mass $N_f=6$, below it $N_f=5$, and so on. A single $b_0$ is a statement about one interval, and a running that crosses a threshold must change its coefficient there. [The heavy-sector article](the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html) treats the matching; this article's contribution is the warning that each row is a coefficient for one interval, and that a row's content is not a statement about every scale.

**It does not license running a group below its own boundary.** The primordial coefficient is the coefficient of $\mathrm{SU}(4)$ *above* $M_{\mathrm{VR}}$; below that scale the operative group is the Standard Model's, and continuing the $\mathrm{SU}(4)$ line downward is counterfactual. [The primordial coupling article](the-primordial-coupling.html) uses the line that way deliberately, to locate an artefact, and says so; a reader who takes the extrapolation for physics has misread the article and not the formula.

## The Edge of Asymptotic Freedom, at Every Rank

**The condition.** $b_0>0$ reads, for $T_R=\frac12$,

$$
N_{f}<\frac{11}{2}C_{A}-\frac{1}{4}T_{S}n_{s} .
$$

| group | $C_A$ | $T_Sn_s$ of one adjoint | edge in $N_f$ (Dirac) |
| --- | --- | --- | --- |
| $\mathrm{SU}(2)$ | $2$ | $2$ | $10.5$ |
| $\mathrm{SU}(3)$ | $3$ | $3$ | $15.75$ |
| $\mathrm{SU}(4)$ | $4$ | $4$ | $21$ |
| $\mathrm{SU}(5)$ | $5$ | $5$ | $26.25$ |
| $\mathrm{SU}(6)$ | $6$ | $6$ | $31.5$ |
| $\mathrm{SU}(10)$ | $10$ | $10$ | $52.5$ |

**The corpus's row in the table.** $\mathrm{SU}(4)$ with one adjoint scalar tolerates $N_f<21$ Dirac fermions; the phase has four. The margin is a factor of five, which is the quantitative form of the qualitative statement that the phase is comfortably asymptotically free.

**The scalar's effect on the edge.** Each unit of $T_Sn_s$ lowers the edge by $0.25$ Dirac fermions. A single adjoint scalar therefore costs a quarter of a flavour — small, and exactly the kind of statement that a table makes checkable and a sentence does not.

## Checks

1. **The assembly.** $\frac{44}{3}-\frac83-\frac23=\frac{34}{3}$; the decimals $14.667-2.667-0.667=11.333$ agree to the digits quoted.
2. **The seven rows** of the ladder, each recomputed from its own content and compared with a target that does not come from this section.
3. **The QCD edge.** $N_f=16.5$ at $C_A=3$, $T_R=\frac12$: the zero of $11-\frac23N_f$ and the textbook value.
4. **The Standard Model's pair.** $\frac{19}{6}$ and $-\frac{41}{10}$, with $-\frac{41}{6}$ in the ordinary normalisation and the $\frac35$ as the only difference.
5. **Super-Yang–Mills.** $3C_A$ against the NSVZ exact coefficient.
6. **The edge table.** $21$ at $\mathrm{SU}(4)$ with the adjoint scalar; the formula and the row agree.
7. **The two routes to $-\frac83$** and the two routes to $\frac{34}{3}$.

## Summary

The coefficient of the corpus's phase is $\frac{34}{3}$, and it is not the interesting part of the article: the interesting part is that the same three-term formula reproduces eleven, seven, $-\frac43$, $\frac{19}{6}$, $-\frac{41}{10}$, $3C_A$ and $\frac{34}{3}$ from seven contents, each check constraining a different input.

The ladder has three limits, and they are the article's honest boundary: it says nothing about two loops, nothing about the truncation, and nothing about whether the content is the right content. It also has two warnings that matter more than the rest — $b_0$ is piecewise, so a running that crosses a threshold must change it, and no line may be continued below the group it belongs to.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| the ladder | the seven contents whose coefficients are independently known |
| $N_{\text{edge},f}$ | $\frac{11}{2}C_A-\frac14T_Sn_s$ at $T_R=\frac12$ |
| NSVZ | the exact all-orders beta function of super-Yang–Mills |
| $-\frac{41}{6}$, $-\frac{41}{10}$ | the hypercharge coefficient in ordinary and grand-unified normalisation |

## Further Reading

- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The formula being assembled.
- [The Fermion and Scalar Loops](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html). The two matter terms and the four failure signatures.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). What the ladder cannot test.
- [The Coefficient Across $\mathrm{SU}(n)$](the-coefficient-across-su-n-a-table-at-seven-group-ranks.html). Seven ranks of the same assembly.
- [The Primordial Coupling](the-primordial-coupling.html). What $\frac{34}{3}$ does, and the artefact it produces.
- [The Heavy Sector Below Its Threshold](the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.html). Why $b_0$ is piecewise.
