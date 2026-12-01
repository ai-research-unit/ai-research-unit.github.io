# __The Coefficient Across $\mathrm{SU}(n)$: A Table at Seven Group Ranks__

----> <a href="../articles_physics_simplified/the-coefficient-across-su-n-a-table-at-seven-group-ranks_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Declare the same content at every rank — one carrier $\mathbb{C}^{n}$, $n$ Dirac fermions in the fundamental, one real adjoint scalar, one coupling — and the coefficient is $\frac{17}{6}n$. The table of seven ranks is the article: it makes the formula's linearity visible, it puts the corpus's $\frac{34}{3}$ in a row that can be checked against six others, and it shows the one rank where the formula's own value is not a coefficient at all.

**Why this article is not redundant with [the assembly](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html).** The assembly tests the formula against seven *contents*, each chosen to isolate an input. This article walks one content family across seven *groups*, so that the group dependence alone is isolated. The two ladders fail differently: an error in a coefficient fails the assembly's rows in a pattern, an error in the group dependence fails this table's spacing.

**The standing.** Standard theory. The $\mathrm{SU}(n)$ family is a diagnostic construction and not a claim that the universe has seven phases; there is one phase, at $n=4$, and the other six rows exist so that the fourth can be checked.

## The Uniform Content

**The declaration, once.** At every rank:

| slot | content |
| --- | --- |
| group | $\mathrm{SU}(n)$, one simple factor, one coupling |
| gauge sector | the adjoint, $n^{2}-1$ generators |
| fermions | $n$ Dirac fields in the fundamental, $T_R=\frac12$ |
| scalars | one real adjoint scalar, $T_Sn_s=T(\text{adjoint})=n$ |

**Why this content and not another.** Because it is the corpus's content at $n=4$ with the rank left free. The fermion number is tied to the rank ($N_f=n$) and the scalar is the adjoint, which is what the phase has: four Dirac in the quartet and one Hermitian $4\times4$. Holding those two choices fixed and varying $n$ is the only family that answers the question "what would the coefficient be if the group were bigger", and it is the family in which every term is $\propto n$.

**The arithmetic, once.** With $C_A=n$, $T_RN_f=\frac{n}{2}$ and $T_Sn_s=n$,

$$
b_{0}=\frac{11}{3}n-\frac{4}{3}\cdot\frac{n}{2}-\frac{1}{6}\cdot n
=\left(\frac{11}{3}-\frac{2}{3}-\frac{1}{6}\right)n
=\frac{17}{6}\,n .
$$

**The bracket is the whole content.** $\frac{11}{3}-\frac{2}{3}-\frac{1}{6}=\frac{22-4-1}{6}=\frac{17}{6}$: per unit of rank, the gauge term $\frac{11}{3}n$ less $\frac23n$ for the fermions and $\frac16n$ for the scalar. The uniformity is not a symmetry of nature; it is a consequence of a content whose every input is proportional to the rank.

## The Table

**Seven ranks, three columns of content, one of answer.**

| $n$ | $C_A=n$ | $T_RN_f=\frac{n}{2}$ | $T_Sn_s=n$ | $b_{0}=\frac{17}{6}n$ | decimal |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $2$ | $2$ | $1$ | $2$ | $\frac{17}{3}$ | $5.667$ |
| $3$ | $3$ | $\frac32$ | $3$ | $\frac{17}{2}$ | $8.5$ |
| $4$ | $4$ | $2$ | $4$ | $\frac{34}{3}$ | $11.333$ |
| $5$ | $5$ | $\frac52$ | $5$ | $\frac{85}{6}$ | $14.167$ |
| $6$ | $6$ | $3$ | $6$ | $17$ | $17$ |
| $10$ | $10$ | $5$ | $10$ | $\frac{85}{3}$ | $28.333$ |

**The spacing.** Each rank is $\frac{17}{6}=2.8333$ above the previous, and the table's decimals show it: $5.667$, $8.5$, $11.333$, $14.167$, $17$, $28.333$ — a constant step until the gap between $6$ and $10$, which is four steps of $\frac{17}{6}$ and lands at $17+4\cdot\frac{17}{6}=\frac{85}{3}$ ✓. A reader checking the table with a difference column has checked every row against the formula at once.

**Why the first row is zero and not $\frac{17}{6}$.** At $\mathrm{SU}(1)$ there are no generators: $C_A=0$, the adjoint is empty, and the "fundamental" is the singlet with $T=0$, so $T_RN_f=0$ and $T_Sn_s=0$. The formula's $\frac{17}{6}$ at $n=1$ is the *formal* continuation of a content that does not exist there — an adjoint of index one and a fundamental of index $\frac12$. The row is therefore $0$, and the discrepancy is the table's most instructive entry: a formula evaluated on a content that the group cannot carry gives a number with no referent.

**What the table says about the corpus's row.** $\frac{34}{3}$ at $n=4$: the gauge term $\frac{44}{3}$ is four times one rank's $\frac{11}{3}$, the fermion term $\frac83$ is four times $\frac23$, and the scalar $\frac23$ four times $\frac16$. The row is the family's, and the family is the corpus's content at every rank.

## The Counting, Beside the Coefficient

**The same content, counted.** Degrees of freedom are the other number that grows with the rank, and they grow quadratically:

$$
\text{d.o.f.}=2(n^{2}-1)+4n+n^{2}=3n^{2}+4n-2,
\qquad
g_{*}=2(n^{2}-1)+n^{2}+\tfrac78\cdot4n=3n^{2}+\tfrac72n-2 .
$$

| $n$ | Weyl fields | fermion states | d.o.f. | $g_{*}$ |
| --- | --- | --- | --- | --- |
| $1$ | $2$ | $4$ | $5$ | $4.5$ |
| $2$ | $4$ | $8$ | $18$ | $17$ |
| $3$ | $6$ | $12$ | $37$ | $35.5$ |
| $4$ | $8$ | $16$ | $62$ | $60$ |
| $5$ | $10$ | $20$ | $93$ | $90.5$ |
| $6$ | $12$ | $24$ | $130$ | $127$ |
| $10$ | $20$ | $40$ | $338$ | $333$ |

**Why the two tables grow differently.** $b_0$ is linear in the rank because it is built from indices, and every index in the declared content is $\propto n$. The degree-of-freedom count is quadratic because the adjoint's dimension is $n^{2}-1$: a bigger group has quadratically more gauge fields and only linearly more coefficient. A reader who expects the coefficient to grow like the degrees of freedom has conflated the index with the dimension, which is [the group-theory article](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html)'s warning in table form.

**The $n=4$ row's check.** $3\cdot16+16-2=62$ and $48+14-2=60$: the two numbers the corpus's census and thermal articles carry. They are the same content as the coefficient's row, counted the other way.

**The $\mathrm{SU}(2)$ row's two caveats.** First, the doublet is pseudo-real, so a single Weyl doublet is equivalent to a Majorana doublet — one field, two states — and Witten's global anomaly forbids an odd number of them: the minimal legal content is two Weyl doublets, which is one Dirac field. The declared content — $N_f=2$ Dirac, i.e. four Weyl doublets, eight states — doubles that minimum, exactly as $n=4$ multiplies its own minimum by four. Second, the count of states is sixteen at $n=4$ from eight Weyl fields at two each, and the colour is *not* multiplied in: it lives in $T_R$. At $n=2$ the same convention gives four Weyl fields and eight states.

## Why the Linearity Is an Accident

**One loop only.** $b_0$ is linear in $n$ because three terms happen to be proportional to the rank. The two-loop coefficient is not:

$$
b_{1}=\frac{34}{3}C_{A}^{2}-\frac{20}{3}C_{A}T_{R}N_{f}-4C_{F}T_{R}N_{f}+\cdots
=\frac{34}{3}n^{2}-\frac{10}{3}n^{2}-(n^{2}-1)+\cdots ,
$$

which is quadratic in $n$ with an $n$-independent $+1$ from $C_F=\frac{n^{2}-1}{2n}$; the ellipsis is the adjoint scalar's two-loop term, which no article in this section computes. The family's neat spacing is therefore a one-loop fact, and [the second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) is where the second order is treated.

**The shape of the accident.** Each of the three terms is $\propto n$ for a different reason: the gauge term because $C_A=n$, the fermion term because $T_RN_f=\frac{n}{2}$ with $N_f=n$, the scalar because $T(\text{adjoint})=C_A=n$. Change any of the three declarations — a fixed $N_f$ instead of $N_f=n$, a fundamental scalar instead of an adjoint — and the spacing changes. The family is a diagnostic, not a law.

**What would be linear in a deeper sense.** Nothing at one loop is "deeper": the linearity is a property of the content, and the content is a declaration. The honest statement is that the table's constant step is a check on arithmetic and not a statement about gauge theories.

## What the Table Does Not Say

**It does not say the model has seven versions.** There is one model, at $n=4$. The other six rows exist so that the fourth can be checked against rows whose answers are not already known to the reader.

**It does not derive $N_f=n$.** The fermion number is a declaration at every row, including the primordial one. $\mathrm{SU}(4)$ admits one Dirac field as happily as four, and [the census](the-eight-weyl-fields-above-m-c.html) is where the declaration is defended.

**It does not say the coupling is small.** $b_0>0$ says the coupling falls with scale. Where it has fallen to needs a measured or matched starting value, which is [the primordial coupling article](the-primordial-coupling.html)'s import.

**It does not survive two loops unchanged**, as the previous section showed.

## Checks

1. **The step.** $\frac{17}{6}=2.8333$; each consecutive pair differs by it; $17+4\cdot\frac{17}{6}=\frac{85}{3}$ ✓.
2. **The bracket.** $\frac{11}{3}-\frac23-\frac16=\frac{17}{6}$ ✓, and the three terms are the gauge, fermion and scalar contributions in that order.
3. **The corpus's row.** $n=4$: $\frac{44}{3}-\frac83-\frac23=\frac{34}{3}$ ✓, and $\frac{17}{6}\cdot4=\frac{34}{3}$ ✓.
4. **The degenerate row.** $n=1$: $C_A=T=0$, $b_0=0$, against the formal $\frac{17}{6}$: the table's one inconsistency, explained.
5. **The counting.** $3n^{2}+4n-2$ at $n=4$ gives $62$; $3n^{2}+\frac72n-2$ gives $60$.
6. **The $\mathrm{SU}(2)$ minimum.** Two Weyl doublets, four states, one Dirac; the declared content doubles it.
7. **The two-loop shape.** $b_1\propto n^{2}$ with an $n$-independent piece from $C_F$: the linearity ends at one loop.

## Summary

Seven ranks, one declared content, one line: $b_0=\frac{17}{6}n$, with the corpus's $\frac{34}{3}$ at $n=4$ and a constant step of $\frac{17}{6}$ between neighbouring ranks. The table's value is diagnostic: it isolates the group dependence that [the assembly](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html) cannot, and it makes the index-versus-dimension distinction visible in the contrast between a linear coefficient column and a quadratic count.

Two entries need care and get it. The first row is zero because $\mathrm{SU}(1)$ has no content to evaluate, so the formula's formal $\frac{17}{6}$ there has no referent; and the second row's declared content is twice the parity minimum, exactly as the fourth row's is four times its own.

The linearity is a one-loop accident of a content whose inputs are all proportional to the rank, and it ends at two loops with an $n^{2}$ coefficient.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $n$ | the rank of the group, $\mathrm{SU}(n)$ |
| the declared content | $N_f=n$ Dirac in the fundamental, one real adjoint scalar |
| $\frac{17}{6}$ | the constant step per rank |
| $3n^{2}+4n-2$ | the degrees of freedom of the same content |
| $3n^{2}+\frac72n-2$ | its thermal weight |

## Further Reading

- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The general formula whose family this is.
- [The Group Theory the Coefficient Needs](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html). The index values that make the family linear.
- [Assembling the Coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). The other ladder, across contents rather than ranks.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). Where the linearity ends.
- [The Content Above $M_{\mathrm{VR}}$](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The $n=4$ row's content, in full.
- [The Primordial Coupling](the-primordial-coupling.html). What the $n=4$ row's $\frac{34}{3}$ does.
