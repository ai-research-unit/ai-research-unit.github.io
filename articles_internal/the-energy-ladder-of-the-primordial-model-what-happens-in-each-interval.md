# Internal Note: The Energy Ladder of the Primordial Model

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Answer

**Three intervals and one point.** The scale axis carries four gauge groups but only three intervals: $\mathrm{SU}(4)$ above $M_{\mathrm{VR}}$, the Standard Model's group between $M_{W}$ and $M_{\mathrm{VR}}$, and $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ below $M_{W}$. The fourth group — $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$, of dimension fifteen and rank five — occupies a single *point* at $M_{\mathrm{VR}}$ and no interval at all, because rank is monotone downward under breaking and the interval below it has rank four. Nothing can be an effective field theory over an interval it does not fill.

**Why the point matters physically.** A reader who takes the point for an interval computes the wrong number of gapless vectors — nine instead of twelve — and the wrong hypercharge. The bookkeeping of this note exists to prevent that one substitution.

## The Energy Levels, Named

Seven energy levels, strictly descending, each with a different status. *How it is fixed* says whether the level is an input, a consequence, or a measurement.

**Every entry is an energy.** None of them is a mass. The symbol $M$ is the corpus's letter for an energy level, and the column on the left of each row says which level it is; the value is in Planck energies. The conversion that would let a reader call these masses — setting the speed one and reading $Mc^{2}$ as $M$ — is not used here, and no row is named for a mass.

| symbol | energy name | value | what sits at that energy | how it is fixed | status |
| --- | --- | --- | --- | --- | --- |
| $M_{\mathrm{P}}$ | Planck energy | $0.3921$ | the reference ceiling | — | reference |
| $M_{\mathrm{VR}}$ | restructuring energy | $8.169\times10^{-15}$ | where $\mathrm{SU}(4)$ breaks | $\alpha_4=\alpha_s$ (the two couplings meet); kaon requires $\gtrsim7.6135\times10^{-15}$ | matched |
| $M_{X}$ | sextet energy | $7.6135\times10^{-15}$ | where the six leptoquark vectors sit | $4g_4v_C$ (coupling times condensate) | chosen |
| $v_{C}$ | condensate energy | $2.222\times10^{-15}$ | the vacuum value of $\Xi$ | $M_X/(4g_4)$ | follows |
| $v$ | electroweak vacuum energy | $8.0383\times10^{-18}$ | the Higgs's vacuum value | $G_F$, the Fermi constant | measured |
| $M_{W}$ | $W$ threshold energy | $2.6141\times10^{-18}$ | where electroweak breaking sits | $v=(\sqrt{2}G_F)^{-1/2}$ | measured |
| $\Lambda_{\mathrm{QCD}}$ | confinement energy | $9.8028\times10^{-21}$ | where $\alpha_s$ reaches order one | $\alpha_s(\Lambda_{\mathrm{QCD}})=1$ | measured |

**Two rows are easy to confuse.** $v$ is the Higgs vacuum value and $v_C$ is the condensate; they are different objects and differ by a factor of about three hundred.

**Read the middle four rows together.** They are the only entangled ones: $v_C$ follows from $M_X$ once $g_4$ is known; $M_X$ is chosen inside a bound; and the bound carries the mixing coefficient $C$. The two rows below are measurements of the Standard Model and are not free. The two rows above are the ceiling and the ceiling's first step down.

**The factor the corpus's shorthand hides.** Between $M_X$ and $v_C$ sits $4g_4=3.41$. The relation is $M_X=4g_4v_C$, not $M_X=v_C$. A condensate whose vectors sit below the energy at which the coupling was matched is the ordinary case, not a contradiction.

## The Intervals, and Their Groups

Four groups, three intervals and one point. *What the group is* names each one, because three are familiar and one is not.

| energy band ($Q$ is an energy; the ladder is plotted against it) | gauge group | what the group is | dim (number of generators) | rank (diagonalisable generators) | gapless vectors | gapped vectors |
| --- | --- | --- | --- | --- | --- | --- |
| $Q>M_{\mathrm{VR}}$ | $\mathrm{SU}(4)$ | the primordial force: one simple group, one coupling | $15$ | $3$ | $15$ | $0$ |
| $Q=M_{\mathrm{VR}}$ (a point) | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ | the left–right symmetric group, arriving at the breaking | $15$ | $5$ | — | — |
| $M_{\mathrm{VR}}>Q>M_{W}$ | $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | the Standard Model's group, with $\mathrm{SU}(2)_L$ restored | $12$ | $4$ | $12$ | $9$ |
| $M_{W}>Q$ | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ | the strong force and electromagnetism: what is left | $9$ | $3$ | $9$ | $12$ |

**Two words, used throughout.** A vector is *gapless* if its dispersion relation has no energy gap above the vacuum, *gapped* if it has one. These are the energy-language equivalents of massless and massive, and this note uses the energy words.

**Where each count comes from.** Dimension fifteen at the top is $\mathrm{SU}(4)$'s. Dimension fifteen at the point is $8+1+3+3$ — a coincidence of counting, not a containment. Dimension twelve below is $8+3+1$: the right-handed factor loses two generators and the mixing takes one. Dimension nine at the bottom is $8+1$: the weak factor has collapsed to the photon's single generator.

**The rank ledger is $3\to5\to4\to3$ and the dimension ledger is $15\to15\to12\to9$.** The rank rising at the point is not an error: it is the certificate that the weak factors are not inside $\mathrm{SU}(4)$. A subalgebra never outranks its algebra, so a rank-five group cannot be a subgroup of a rank-three one, and the six weak generators must *arrive* rather than *emerge*. That is the corpus's six-for-six swap, and the rank count is the arithmetic that forces it.

**What this note adds.** The corpus states every one of these facts somewhere, but nowhere in one place, and in three places the shorthand "$M_X=M_{\mathrm{VR}}=8.169\times10^{-15}$" obscures that three different scales are in play. This note assembles the ladder, states what happens physically in each interval, fixes the group bookkeeping, verifies the one-loop coefficient against three benchmark theories, and records four corrections — two to its own earlier draft and two to sentences in the corpus.

## Interval I: Above $M_{\mathrm{VR}}$

**The group.** $\mathrm{SU}(4)$, simple, dimension fifteen, rank three. One coupling, $g_4$, and therefore one force. This is the primordial force, and the name matters: it is neither the strong force nor the electroweak force, because neither $\mathrm{SU}(3)_c$ nor $\mathrm{SU}(2)_L$ exists yet. Both are assembled at the restructuring.

**The coupling.** $\alpha_4(M_{\mathrm{VR}})=0.058$ by the matching to $\alpha_s$, so $g_4=0.854$. Running upward it falls — the theory is asymptotically free — to $\alpha_4(M_{\mathrm{P}})=0.0135$. The coefficient is $b_0=34/3$, the one-loop beta coefficient; §*What Is Established, and What Is Not* records the check that fixes it.

**The vectors.** Fifteen, all gapless, all degenerate. Degeneracy is the content of the statement that there is one coupling: no direction in the fifteen is preferred, and the vacuum at the origin is invariant under all of $\mathrm{SU}(4)$.

**The scalar, and its potential.** One field, $\Xi$: a Hermitian $4\times4$ matrix with sixteen real components. It transforms as $\mathbf{15}\oplus\mathbf{1}$ — the adjoint of $\mathrm{SU}(4)$ plus a singlet, which is exactly how a Hermitian $4\times4$ matrix splits. Its potential is

$$
V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^{2}
+\lambda_{1}\operatorname{tr}\Xi^{4}
+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}
+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}
+\lambda_{5}\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi .
$$

Each of its six parameters has a name and a job:

| parameter | multiplies | what it controls |
| --- | --- | --- |
| $\mu_{\Xi}$ | $\operatorname{tr}\Xi^{2}$ | the quadratic term; **its sign decides whether the vacuum is at the origin** |
| $\lambda_{1}$ | $\operatorname{tr}\Xi^{4}$ | the leading quartic; sets the splitting between directions |
| $\lambda_{2}$ | $(\operatorname{tr}\Xi^{2})^{2}$ | the standard $(\phi^{2})^{2}$ quartic |
| $\lambda_{3}$ | $(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ | mixes the trace direction into the quartic |
| $\lambda_{4}$ | $(\operatorname{tr}\Xi)^{4}$ | the pure trace quartic |
| $\lambda_{5}$ | $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ | the term added last; **decides whether the condensate is traceless** |

**The fifth quartic.** $\lambda_5$ is even under $\Xi\to-\Xi$, so no symmetry removes it, and setting $\lambda_5=0$ is a declaration rather than a consequence. It matters because it decides whether the *condensate* is traceless — not whether the *origin* is stable.

**The vacuum.** $\langle\Xi\rangle=0$. Its stress is zero identically, its trace is zero, and it carries no classical source. The only source is quantum: the zero-point sum over fifteen gauge fields, eight Weyl fields and sixteen real scalars. That is the article [The Primordial Vacuum](../articles_physics/the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html), and its point is that a vacuum with no classical source and no stress is not the same object as the broken vacuum below.

**What is not there.** Nothing is gapped. There is no scale in the algebra — no energy, no length, no time direction — and the interval therefore contains no hierarchy: every field is gapless and the only dimensionful quantity is the renormalisation point. This is why the model cannot predict $M_{\mathrm{VR}}$ from above; the number has to come from the matching, which is below.

## The Point at $M_{\mathrm{VR}}$

**The event.** $\mu_\Xi$ crosses zero and becomes negative. The origin becomes a maximum; the minimum moves to a nonzero matrix $\Xi=v_C D$, where $D$ is the *direction*, $\operatorname{diag}(-3,1,1,1)$, and $v_C$ is the *magnitude*. The direction is forced by the lepton-line declaration, not by the potential; the magnitude $v_C$ is the only free number.

**The group at the point.** $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$: dimension $8+1+3+3=15$, rank $2+1+1+1=5$. This is the standard left–right symmetric group, not the Pati–Salam group, and the dimension matching $\mathfrak{su}(4)$ is a coincidence of counting rather than a containment.

**Why it has no interval.** Rank is monotone downward under breaking. $\mathrm{SU}(4)$ has rank three; the group below has rank four; the point has rank five. A rank-five group cannot be the group of an interval whose neighbours have rank three and four, so whatever raises the rank to five at $M_{\mathrm{VR}}$ must lower it at $M_{\mathrm{VR}}$. The width is zero and no field is needed to say so. The corpus's own mechanism for the width — *the same vacuum that produces it gives the right-handed bosons an energy gap* — fails on the scalar census, and the width survives its failure.

**The six-for-six swap.** Of the fifteen generators of $\mathrm{SU}(4)$, nine survive into the kernel — eight of $\mathrm{SU}(3)_c$ and one of $B-L$ — and six leave as the sextet, which is lifted to $M_X=7.6135\times10^{-15}$. Six *arrive* as the weak pair, three for $\mathrm{SU}(2)_L$ and three for $\mathrm{SU}(2)_R$. The bookkeeping is

$$
\underbrace{15}_{\mathfrak{su}(4)}
=\underbrace{9}_{\text{kernel}}+\underbrace{6}_{\text{sextet, leaves}},
\qquad
\underbrace{15}_{G_{\mathrm{int}}}
=\underbrace{9}_{\text{kernel}}+\underbrace{6}_{\text{weak, arrives}} .
$$

The total number of vector fields therefore **rises** from fifteen to twenty-one across the point. Six vector fields that did not exist above it exist below it. This is the corpus's postulate — the weak factors arrive beside the primordial force rather than emerge from it — and the rank ledger is what makes the postulate unavoidable rather than optional.

**The Goldstone count, and its gap.** Nine generators are broken at the point: six from $\mathrm{SU}(4)\to\mathrm{U}(3)$, two from $\mathrm{SU}(2)_R\to\mathrm{U}(1)$, one from the abelian mixing that leaves hypercharge. Nine Goldstones are therefore eaten. The corpus's scalar content supplies six, from the six real directions of $\Xi$ that the sextet eats. The remaining three require a field the corpus postulates — a right-handed doublet, transforming as $(\mathbf4,\mathbf1,\mathbf2)$, supplies them. The census is $16=6+10$ for the matrix alone and $20=9+11$ once that doublet is added. The doublet carries an $\mathrm{SU}(2)_R$ index, which does not exist above $M_{\mathrm{VR}}$, so it is stage content and changes no running: $b_0$ stays $34/3$.

**The energies produced.** $M_X=4g_4v_C$ with $v_C=2.2285\times10^{-15}$ and $g_4=0.854$, hence $7.6135\times10^{-15}$. The relation is not $M_X=v_C$: the factor $4g_4=3.41$ is the coupling's, and it is the factor the corpus's shorthand drops.

## Interval II: $M_{\mathrm{VR}}>Q>M_{W}$

**The group.** $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, dimension $8+3+1=12$, rank $2+1+1=4$. This is the interval the corpus means when it says "the Standard Model holds", and it is the one over which an effective field theory exists.

**What is gapless.** Twelve vectors: eight gluons, three weak, one hypercharge. The $B-L$ boson is no longer a separate direction — it has mixed with the third right-handed generator to become hypercharge, $Y=\tfrac12(B-L)+T_{3R}$, which is the abelian mixing that ate the ninth Goldstone.

**What is gapped.** Nine vectors. Six are the sextet at $M_X=7.6135\times10^{-15}$, which is *below* $M_{\mathrm{VR}}$ and therefore lies inside this interval, not above it. Three are the right-handed $W_R^\pm$ and $Z_R$ at the restructuring scale. Their being gapped is what makes the interval's group twelve-dimensional rather than fifteen.

**The couplings.** $\alpha_s(M_{\mathrm{VR}})=0.058$, running down to $\alpha_s(M_Z)=0.1179$ at the $Z$ pole. The strong coupling is the one that grows, and by the bottom of the interval it is the largest coupling in the theory. $\alpha_4$ no longer exists as a separate object: below the restructuring the primordial coupling has been distributed into the three factors.

**The fermions.** Chiral, and this is the interval where chirality has content: left-handed doublets under $\mathrm{SU}(2)_L$, right-handed singlets. Above the point the eight Weyl fields per generation were in $(\mathbf4,\mathbf2,\mathbf1)\oplus(\bar{\mathbf4},\mathbf1,\mathbf2)$ and the group acted on all of them symmetrically; below it the two chiralities carry different quantum numbers.

**What the interval does not contain.** No leptoquark exchange below $7.6135\times10^{-15}$, so the $K_L\to\mu e$ process that bounds the sextet is a bound on an energy inside this interval and not on the interval's upper end. That distinction is the one the corpus loses when it writes $M_X=M_{\mathrm{VR}}$.

## Interval III: $M_{W}>Q$

**The event.** The electroweak vacuum value $v=8.0383\times10^{-18}$ breaks $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y\to\mathrm{U}(1)_{\mathrm{em}}$. Three Goldstones are eaten and become the longitudinal modes of $W^\pm$ and $Z$.

**The group.** $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$, dimension $8+1=9$, rank $2+1=3$. The rank falls by one because a rank-two factor has become a rank-one factor.

**What is gapless.** Nine: eight gluons and the photon. Everything else is gapped — the twelve gapped vectors are the sextet, the right-handed triplet, and $W^\pm$, $Z$.

**Confinement.** The strong coupling reaches order one at $\Lambda_{\mathrm{QCD}}\approx9.8028\times10^{-21}$ and colour confines. The corpus's confinement articles make a narrower and more careful claim: the *primordial* phase never confines, because the coupling that would have to reach order one there, $\alpha_4$, would do so only at about $5.5549\times10^{-19}$, four decades below the restructuring and in a theory where $\mathrm{SU}(4)$ is not a symmetry at all. Both conditions fail — the scale is outside the phase, and the phase does not exist there.

**What is not there.** No $B-L$, no right-handed charged current, no leptoquark. The interval is the Standard Model and the model adds nothing to it.

## The Two Ledgers

The ladder is easiest to check as two sequences, with the reason for each step named.

| step | rank | dimension | why the rank moves | why the dimension moves |
| --- | --- | --- | --- | --- |
| $Q>M_{\mathrm{VR}}$ | $3$ | $15$ | — | — |
| the point | $5$ | $15$ | six weak generators arrive | six leave as six arrive |
| $M_{\mathrm{VR}}>Q>M_{W}$ | $4$ | $12$ | $\mathrm{SU}(2)_R\to\mathrm{U}(1)$ | the right-handed factor loses two generators, the mixing takes one |
| $M_{W}>Q$ | $3$ | $9$ | $\mathrm{SU}(2)_L\to\mathrm{U}(1)_{\mathrm{em}}$ | the weak factor collapses to one generator |

**The dimension is not monotone at the point and the rank is not monotone overall.** Dimension holds at fifteen across the point because six generators leave as six arrive; rank rises to five and then falls. Neither sequence can be read as "the group shrinks", which is why the corpus's phrase "the group changes from $\mathrm{SU}(4)$ to $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$" is a summary of two operations and not one.

**The check that the point is real.** If the stage were an interval, the gapless-vector count below it would be fifteen minus the six eaten by the sextet, or nine. The interval's count is twelve, and twelve is nine plus the three weak generators that arrived. A reader who takes the stage for the interval will compute nine and will be wrong by exactly the number of arriving generators.

## What Is Established, and What Is Not

Two checks that pass, one census that closes, and one mechanism that is narrowed to a theorem rather than derived. Items 1 and 2 were errors in an earlier draft of this note and are recorded as corrections, in the corpus's own style.

**1. The beta-function coefficient is correct, and this note first asserted otherwise.** The corpus uses $b_0=34/3$ throughout and it is right. The one-loop coefficient is

$$
b_0=\tfrac{11}{3}C_2(G)-\tfrac43 T_F n_f-\tfrac16\sum_s T(R_s),
$$

where $C_2(G)$ is the quadratic Casimir of the group, $n_f$ counts Weyl fermions, $T_F$ is their index, and the sum runs over real scalars with index $T(R_s)$. The weights are **per field, not per component**: a real scalar in $R$ contributes $\tfrac16 T(R)$, a complex one $\tfrac13 T(R)$, a Weyl fermion $\tfrac23 T(R)$. Three benchmarks fix the convention: QCD with six Dirac quarks gives $11-4=7$; the Standard-Model $\mathrm{SU}(2)$ with twelve Weyl doublets and one complex Higgs doublet gives $\tfrac{22}{3}-4-\tfrac16=\tfrac{19}{6}$; and $\mathcal N=4$ super-Yang–Mills gives $\tfrac{44}{3}-\tfrac{32}{3}-4=0$.

At the corpus's content the arithmetic is

$$
\underbrace{\tfrac{44}{3}}_{\text{gauge}}-\underbrace{\tfrac83}_{\text{eight Weyl}}-\underbrace{\tfrac23}_{\text{one real adjoint scalar}}=\tfrac{34}{3}.
$$

The trap is the scalar term. $\Xi$ is sixteen real components, but they are **one real field in the adjoint** (fifteen components) plus one singlet, and the adjoint index $T=4$ already carries the dimension. Counting the fifteen components again as fifteen separate adjoint fields gives $15\cdot\tfrac16\cdot4=10$ and $b_0=2$ — a factor-fifteen double count. The correct double count is also excluded: $\tfrac16\cdot16$. Check 4 of [The One-Loop Coefficient](../articles_physics/the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html) states the first exclusion; the second is the one a reader is most likely to make, and it is stated here.

**One genuine arithmetic slip, in an illustration and not in the result.** [The Scalar Content](../articles_physics/the-scalar-content-one-matrix-and-ten-survivors.html) states that doubling the count gives thirty-two real components with $b_0=8$ and sixty-four with $b_0=\tfrac{20}{3}$. The scalar terms $-\tfrac43$ and $-\tfrac83$ are right; the sums are not. They are $\tfrac{32}{3}$ and $\tfrac{28}{3}$. The quoted values are lower by exactly $\tfrac83$, which is the fermion term subtracted twice. The article is now corrected; the slip was in an illustration and never reached $b_0$.

**2. Three numbers for one bound, now resolved by naming the coefficient.** The kaon null result gives

$$
M_X>\frac{\Lambda\,g_4}{\sqrt2}\,C=8.8552\times10^{-15}\,C,
$$

with $\Lambda=1.4672\times10^{-14}$ the kaon matrix element and $C$ the generation mixing. Unit mixing is $8.8552\times10^{-15}$; the corpus's adopted $7.6135\times10^{-15}$ is $C=0.86$, and the round $8.169\times10^{-15}$ is $C=0.92$. These were being read as three different floors and are one formula. This note originally recorded the $233$ as "fourteen per cent below its own bound", which was the error of comparing a $C=0.86$ number against a $C=1$ bound. The articles now print $C$ explicitly.

**3. The Goldstone census, closed by a stage field.** Nine generators are eaten at the point and the matrix supplies six. The missing three are Goldstones of the $\mathrm{SU}(2)_R$ that arrives there, and a $(\mathbf4,\mathbf1,\mathbf2)$ doublet supplies them. The doublet carries a weak index, which does not exist above $M_{\mathrm{VR}}$, so it is stage content and **does not enter $b_0$**: the running stays $34/3$ and the pole stays at $5.5549\times10^{-19}$. This note's earlier claim that adding the doublet moved $b_0$ to $11$ (then $10$) was wrong on both counts — it double-counted a stage field into the ultraviolet running. The census is $20=9+11$, and the corpus now states why that number costs no coupling.

**4. The dynamics, partly closed by a theorem.** Nothing derives why the condensate forms, why it carries a weak index, or why that index splits into two chiral factors. But one thing is now ruled out rather than merely unstated: the screening $\mathrm{SU}(4)$ coupling is never strong inside its own phase, so the transition cannot be a strong-coupling chiral condensate. It is potential-driven or ultraviolet-driven, and the trigger is postulated. That is a theorem from $b_0>0$, not a gap.

## What the Ladder Is Good For

Three uses, and each is a question the corpus can now answer in one line.

**Which force is operative at a given temperature.** Above $8.169\times10^{-15}$ the primordial force; between $8.169\times10^{-15}$ and $2.6141\times10^{-18}$ the strong force and the electroweak force with $\mathrm{SU}(2)_L$ restored; below $2.6141\times10^{-18}$ the strong force and electromagnetism. At $3.2676\times10^{-17}$ the universe is a factor $250$ below the restructuring and the primordial force has long since broken.

**Whether a given field is gapped.** A field is gapped if its energy lies below the interval's top and above its bottom. The sextet at $7.6135\times10^{-15}$ is gapped in interval II; the $W_R$ triplet at $8.169\times10^{-15}$ is gapped at the boundary; and in interval I nothing is gapped at all.

**Whether a computed number can be trusted.** Every number in the ladder descends from $\alpha_4=0.058$. That number is imported, not derived, so the ladder is arithmetic on an import. The imports are honest because the corpus says so, and the coefficient behind them, $b_0=34/3$, is correct per field.

## Where the Rest Is

The scales and their statuses: [The Threshold Scales](../articles_physics/the-threshold-scales.html). The matching that fixes the coupling: [Matching at $M_{\mathrm{VR}}$](../articles_physics/matching-at-m-c.html). The sextet energy and its bound: [The Six Leptoquarks](../articles_physics/six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html). The condensate's magnitude and the $4g_4$ factor: [The Lagrangian and the Sixteen Kinetic Term](../articles_physics/the-lagrangian-and-the-sixteen-kinetic-term-and-yukawa-coupling.html). The zero-width stage and the scalar census: [The Rank-Five Stage](../articles_physics/the-rank-five-stage-the-left-right-group-at-m-vr-its-zero-width-and-the-scalar-census-it-costs.html). Why rank five cannot be reached from inside $\mathfrak{su}(4)$: [Rank Five From Three](../articles_physics/rank-five-from-three-the-weak-factors-as-a-condensate-index.html). The breaking that supplies the kernel: [The Restructuring of the Primordial Model](../articles_physics/the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html). The vacuum above: [The Primordial Vacuum](../articles_physics/the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html). The running and the pole: [No Confinement Above $M_{\mathrm{VR}}$](../articles_physics/no-confinement-above-m-c.html) and [The Pole at Seventeen GeV](../articles_physics/the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine.html). The scalar content: [The Scalar Content](../articles_physics/the-scalar-content-one-matrix-and-ten-survivors.html).
