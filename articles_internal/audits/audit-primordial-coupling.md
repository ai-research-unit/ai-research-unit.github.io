# __Audit: The Primordial Coupling — One Scalar Factor of Two, and What Moves With It__

*Status of this file.* **A review, not an edit.** No article was modified and no menu entry was touched. Every number below was recomputed from the article's own inputs, $M_X=3.73\times10^{-5}\ \mathrm{J}=2.3281\times10^{5}\ \mathrm{GeV}$ and $g_4^{2}(M_X)=0.730$, and a maximum of a hundred elements was recomputed per claim.

*What the file is for.* It records what two independent reviews of `articles_physics/the-primordial-coupling-g4-as-a-boundary-condition-and-what-runs-above-m-c.md` got right, what they missed, and what this audit corrects in its own earlier reading. **The article's headline coefficient is wrong by a factor of two in one term**, and the error is invisible to the comparison the article uses to check itself.

*The reader's contract, in five lines.*

1. **One finding is substantive: the scalar term counts thirty-two real components where the field has sixteen.** Everything else in this file is either a consequence of that or presentational.
2. **The article's own table states the contradiction.** The column that says "sixteen real" sits beside arithmetic that charges the term for thirty-two.
3. **The conclusion of the article survives, every qualitative claim survives, and every number downstream moves.** $b_0$ becomes $26/3$, the pole becomes $885\ \mathrm{MeV}$, and a second article must be patched with it.
4. **Two reviews missed the finding, and each missed it differently.** One praised the scalar table as the article's best contribution; the other rewrote the QCD sentence while keeping the coefficient that the sentence is supposed to produce.
5. **Nothing here is applied without the author's decision.** §11 lists the five decisions.

## 1. The Verdict

**The article is sound in structure and wrong in one coefficient.** Its ledger, its conventions block, its pole discipline and its separation of import from computation are all correct and worth keeping as they stand. Its scalar term is charged for a complex adjoint where the field is one real adjoint, so $b_0=8$ should be $b_0=26/3=8.667$.

**The error is a factor of two in the third term and it propagates to five places in this article and to three other files.** The direction of every qualitative claim is unchanged: $b_0>0$, asymptotic freedom, weak coupling at the transition, no confinement, pole as artefact. The magnitudes are not.

**Why it survived two reviews.** The article checks itself against QCD, and QCD has no scalar. Every cross-check in the piece — $b_0$ against $11-\tfrac23N_f$, the four thirds, the eight thirds — is a fermion check. **A term that only a scalar can exercise was never exercised.**

## 2. The Finding: the Scalar Term Counts Thirty-Two Where the Field Has Sixteen

**The formula the article uses is the complex-scalar form, and the field it feeds is real.** Line 68 and line 71 of the article read

$$
b_0=\frac{11}{3}C_{A}-\frac{4}{3}T_{R}N_{f}-\frac{1}{3}T_{S}N_{s},
$$

with "$T_{S}N_{s}$ the total Dynkin index of the scalars counted as complex fields" and $N_{s}=1$ adjoint. **One complex adjoint is two real adjoints.** $\Xi$ is one.

### 2.1 The three warrants

**Warrant one, the article's own table.** The row reads "the scalar | $T_{S}=4$ | $\mathbf{15}\oplus\mathbf1$, sixteen real | $-\tfrac43=-1.333$". **The two middle columns disagree with each other.** Sixteen real components is $\tfrac16\times4=\tfrac23$; thirty-two is $\tfrac13\times4=\tfrac43$. The table prints the count of one and the term of the other.

**Warrant two, the corpus's own formula article.** `the-heavy-sector-below-its-threshold-decoupling-matching-and-the-one-loop.md`, §4.3, gives

$$
b=\tfrac{11}{3}C_2(G)-\tfrac{4}{3}T_F n_f-\tfrac{1}{6}T_S n_s,
$$

"with $n_f$ and $n_s$ the number of Dirac fermions and **real** scalars in the representation". **The corpus already owns the real-scalar convention, and the article under review uses the other one without converting.**

**Warrant three, the benchmarks, and the reason the article's own checks could not catch this.** The two conventions are the same convention whenever the multiplet has an even number of real components, because then $n_s$ real is $\tfrac{n_s}{2}$ complex and the arithmetic coincides. **Every standard benchmark is of that kind**, which is exactly why the error survived three cross-checks:

| theory | content | $\tfrac16$ with $n_s$ real | $\tfrac13$ with $N_s$ complex | separates? |
|---|---|---|---|---|
| $\mathcal N=2$ SYM, $\mathrm{SU}(4)$ | vector, $1$ Dirac adjoint, $2$ real adjoint | $8$ | $8$, at $N_s=1$ | no: $2$ real $=1$ complex |
| $\mathcal N=4$ SYM, $\mathrm{SU}(4)$ | vector, $2$ Dirac adjoint, $6$ real adjoint | $0$ | $0$, at $N_s=3$ | no: $6$ real $=3$ complex |
| the SM's $\mathrm{SU}(2)$ | $6$ Dirac doublets, one doublet | $\tfrac{19}{6}$ | $\tfrac{19}{6}$ | no: $2$ real $=1$ complex |
| one real adjoint and nothing else, $\mathrm{SU}(4)$ | vector $+$ one real adjoint | $14$ | $13\tfrac13$ | **yes** |
| the model | vector, $8$ Dirac fundamental, one real adjoint | $\tfrac{26}{3}$ | $8$ | **yes** |

**The separating case is the model's own situation, not a textbook one.** A Hermitian matrix has sixteen real components and nothing pairs them, so its screening is that of sixteen real scalars and not of a complex field. **The last row of the table is the article's content read both ways**, and it differs by $\tfrac23$ — the factor of two in one term, which is the whole finding.

**The physical warrant is one sentence.** Screening is linear in the number of real components; a complex field is two real ones; charging sixteen real components at the complex rate charges thirty-two.

**The signs are right in the article, and only the factor is wrong.** Antiscreening from the adjoint, screening from fermions and scalars: the article states that pattern correctly at line 71. What it gets wrong is the size of the third term, which is the one term the pattern cannot check.

### 2.2 The repair, in two lines

Either keep $\tfrac13 T_SN_s$ and write $N_s=\tfrac12$ for one real adjoint, which is correct and unreadable, or adopt the corpus's $\tfrac16$ form:

$$
b_0=\frac{11}{3}C_{A}-\frac{4}{3}T_{R}N_{f}-\frac{1}{6}T_{S}n_{s},\qquad n_{s}=1 \text{ real adjoint},
$$

$$
b_0=\frac{44}{3}-\frac{16}{3}-\frac{2}{3}=\frac{26}{3}=8.667 .
$$

**The second form is the one to take**, because it is the form the heavy-sector article already states, and because it makes the "real components" column of the scalar table the natural one rather than a warning label.

### 2.3 The three-row table shifts by one row

**The article's three rows are all correct and all misassigned.** Recomputed with $\tfrac16$:

| scalar sector | real components | $n_s$ | scalar term | $b_0$ |
|---|---|---|---|---|
| the Hermitian $\mathbf{15}\oplus\mathbf1$, the model's | $16$ | $1$ | $-\tfrac23$ | $\tfrac{26}{3}=8.667$, **the model's** |
| a complex $\mathbf{15}\oplus\mathbf1$ | $32$ | $2$ | $-\tfrac43$ | $8$ |
| a complex matrix with a two-valued label | $64$ | $4$ | $-\tfrac83$ | $\tfrac{20}{3}=6.667$ |

**The article's first two rows are the second and third rows of the correct table.** Its "$8$" is what a complex multiplet gives; its "$\tfrac{20}{3}$" is what $64$ real components give; its "$4$" is what $128$ real components give, a field the algebra does not have. The table is not fabricated — it is shifted by exactly one doubling, which is the same statement as the factor of two in §2.

**And the "each doubling costs $\tfrac43$" sentence is wrong in the same way.** The steps are $-\tfrac23\to-\tfrac43\to-\tfrac83$, so the first doubling costs $\tfrac23$ and the second costs $\tfrac43$. **Each doubling doubles the term**; only the second step happens to equal the number the article quotes for both.

## 3. What Moves

**One coefficient, eleven numbers.** All recomputed, all from the same imported $\alpha_4(M_X)$.

| quantity | article | corrected | note |
|---|---|---|---|
| scalar term | $-\tfrac43=-1.333$ | $-\tfrac23=-0.667$ | the finding |
| $b_0$ | $8$ | $\tfrac{26}{3}=8.667$ | |
| $b_0/2\pi$ | $1.273$ | $1.379$ | |
| $\alpha_4(M_X)$ | $0.0581$ | $0.0581$ | unchanged: it is the import |
| $1/\alpha_4(M_X)$ | $17.21$ | $17.21$ | unchanged |
| a decade above: $1/\alpha$, $\alpha$, $g^{2}$ | $20.15$, $0.0496$, $0.624$ | $20.39$, $0.0490$, $0.616$ | |
| $1/\alpha_4(M_P)$ | $57.44$ | $60.79$ | |
| $\alpha_4(M_P)$ | $0.0174$ | $0.0165$ | |
| $g_4^{2}(M_P)$ | $0.219$ | $0.207$ | |
| $\alpha_4(M_P)/\alpha_4(M_X)$ | $0.300$ | $0.283$ | "under a third" survives |
| $\mu_{\mathrm{pole}}$ | $313\ \mathrm{MeV}$ | $885\ \mathrm{MeV}$ | |
| $\alpha_4$ at $1\ \mathrm{TeV}$ | $0.097$ | $0.103$ | the forbidden extrapolation |
| $b_0$ against QCD's $7$ | $+1$ | $+\tfrac53$ | |
| the shift coefficient $\tfrac{b_0-7}{2\pi}$ | $0.159$ | $0.265$ | §5 |

**The qualitative claims all survive and two of them narrow.** "Under a third of its value at $M_X$" holds at $0.283$ against $0.300$. "More than five decades below $M_{\mathrm{VR}}$" holds at $5.45$ decades against $5.90$. **"A larger coefficient means a faster approach to freedom, and the difference is one part in eight" does not survive**: $1.667/8.667=0.192$, so the difference is one part in five.

## 4. The Downstream Sites

**Three files outside this article carry the old number, and one of them carries it as a table.**

### 4.1 `why-there-is-no-confinement-above-m-c.md`

**It cites $b_0=8$ as a premise and builds a four-row table on the pole.** Recomputed with $b_0=\tfrac{26}{3}$:

| site | article | corrected |
|---|---|---|
| "$b_0=8$, $b_0/2\pi=1.273$" | $1.273$ | $1.379$ |
| $1/\alpha_4$ at $M_{\mathrm{VR}}=2.5\times10^{5}\ \mathrm{GeV}$ | $17.30$ | $17.31$ |
| "the one-loop pole" | $313\ \mathrm{MeV}$ | $885\ \mathrm{MeV}$ |
| "where $\alpha_4=1$" | $686\ \mathrm{MeV}$ | $1.83\ \mathrm{GeV}$ |
| "nearly thirteen e-folds" | $12.73$ | $11.83$ |
| "the ratio is $3.6\times10^{5}$" | $3.6\times10^{5}$ | $1.4\times10^{5}$ |
| "it needs $12.8$ against $6.7$" | $12.8$ | $11.8$ |
| "the factor is $1.9$" | $1.9$ | $1.8$ |
| "the two coefficients are within fifteen per cent" | $15\%$ | about a quarter |

**Its argument is untouched.** The coupling reaches order one at $1.83\ \mathrm{GeV}$, which is still five decades below $M_{\mathrm{VR}}$, so "the phase ends before the growth matters" is as true as before. **The numbers are not.**

### 4.2 `the-scalar-content-one-matrix-and-ten-survivors.md`

Line 151 repeats the error verbatim: "A scalar multiplet of sixteen components contributes $-\tfrac43$ to $b_0$ … Each doubling of the count costs another $\tfrac43$: thirty-two real components would give $b_0=\tfrac{20}{3}$ and sixty-four would give $4$." **Corrected: $-\tfrac23$; thirty-two gives $8$ and sixty-four gives $\tfrac{20}{3}$.**

### 4.3 The menu, `physics.md`

The comment above the entry still describes the article before it was written: "the coefficient the corpus never writes", "the running a gap", "$\alpha_s\approx0.08$ at $250\ \mathrm{TeV}$". **The coefficient is now written, the running is now computed, and $\alpha_s(M_X)=0.058$, not $0.08$.**

## 5. The Matching-Scale Paragraph: Coefficient, Sign, and a Bound That Runs the Wrong Way

**Three things are wrong in one paragraph, and the reviews caught one of them.**

**The coefficient follows $b_0$.** With $b_0=\tfrac{26}{3}$,

$$
\Delta\Bigl(\frac{1}{\alpha}\Bigr)=\frac{\tfrac{26}{3}-7}{2\pi}\ln\frac{M_X}{M_{\mathrm{VR}}}=0.265\,\ln\frac{M_X}{M_{\mathrm{VR}}},
$$

so the article's $0.159$ becomes $0.265$.

**The sign is not fixed by the corpus, and the article's own numbers point the other way.** The article writes $+0.11$ for $M_X$ within a factor of two of $M_{\mathrm{VR}}$, which presumes $M_X>M_{\mathrm{VR}}$. But $M_X^{2}=\tfrac12g_4^{2}v_C^{2}=32v^{2}$ gives $M_X=5.66\,v$ while $M_{\mathrm{VR}}>v$, so the ordering is not fixed: if $M_{\mathrm{VR}}$ sits near $v$ then $M_X$ is the larger, and if $M_{\mathrm{VR}}$ is well above $v$ then $M_X$ is the smaller. **The corpus's own numerical table takes the second branch**, putting $M_X=2.33\times10^{5}\ \mathrm{GeV}$ below $M_{\mathrm{VR}}=2.5\times10^{5}\ \mathrm{GeV}$. **The honest form states the magnitude and the direction of growth, not a sign.**

**The "factor of two" is not a worst case but the article's own tightest case.** $M_{\mathrm{VR}}$ is bounded below and not predicted, so $|\ln(M_X/M_{\mathrm{VR}})|$ has no upper bound: at the corpus's pair it is $0.07$, at a factor of two it is $0.69$, and at $M_{\mathrm{VR}}=10M_X$ it is $2.3$, where the shift is $0.61$ in $1/\alpha_4$ or $3.5$ per cent. **So the honest sentence is "a tenth of a per cent at the corpus's own pair, one per cent for a factor of two, a few per cent if $M_{\mathrm{VR}}$ is a decade above $M_X$", and it is smaller than the two-loop term in the first two cases and comparable in the third.**

**This also answers the question the first review asked and could not answer.** Which way does the corpus's choice err? If $M_X<M_{\mathrm{VR}}$ it makes $\alpha_4$ at the matching scale *smaller* than strict matching at $M_{\mathrm{VR}}$ would give, so the phase is very slightly weaker, which is the direction the article already calls conservative. If $M_X>M_{\mathrm{VR}}$ the sign reverses. **Since the sign is not fixed, the sentence should say "of this magnitude, in whichever direction the two scales are ordered", and drop the claim that the shift is one-signed.**

## 6. The Pole Analogy: QCD Has No Ultraviolet Landau Pole

**Both reviews praised this sentence. It is wrong twice.**

The article says the pole "is the same kind of object as the QCD Landau pole at $10^{19}\ \mathrm{GeV}$". The corpus's own asymptotic-freedom article says the opposite of the first half:

> QED has $b_0=-\tfrac43$ … $1/\alpha$ falls steadily and would reach zero at $\exp(3\pi/2\alpha)\approx1.6\times10^{270}\ \mathrm{J}$. That scale is called the Landau pole … **The sign of the beta function decides whether a theory has an ultraviolet problem or an infrared one, and QCD has the second.**

**QCD is asymptotically free, so it has no ultraviolet pole.** Its one-loop line does reach $1/\alpha_s=0$, but downward, at $45\ \mathrm{MeV}$ — that is $\Lambda_{\mathrm{QCD}}$, the infrared end.

**And $10^{19}\ \mathrm{GeV}$ is the Planck scale, not a Landau pole.** The corpus's two pole values are $1.6\times10^{270}\ \mathrm{J}$ for QED and $2.884\times10^{31}\ \mathrm{J}$ for hypercharge, the second being $1.8\times10^{41}\ \mathrm{GeV}$. **$10^{19}\ \mathrm{GeV}$ is $1.6\times10^{9}\ \mathrm{J}$**: two hundred and sixty-one orders below the first and twenty-two below the second. The number in the sentence is the Planck mass wearing the wrong name.

**Two repairs are available and the author should choose.**

- *The QED form.* "The same kind of object as the Landau pole of QED, which the asymptotic-freedom article puts at $1.6\times10^{270}\ \mathrm{J}$": a zero of a truncated line, two hundred and sixty-one orders beyond anything the truncation describes.
- *The QCD infrared form, which is closer in structure.* "The same kind of object as the zero of the QCD line at $45\ \mathrm{MeV}$": a scale where the one-loop solution formally diverges, read as physics only because QCD adds non-perturbative dynamics that this phase does not have. **This one keeps the QCD comparison the article wants and puts the right number on it.**

**The paragraph's conclusion is unaffected.** The pole is arithmetic; the phase ends first; nothing at $885\ \mathrm{MeV}$ is predicted. Only the analogy's warrant is missing.

## 7. The QCD Decomposition Sentence

**The second review is right that the sentence does not add up, and its replacement keeps the coefficient the sentence is supposed to produce.** Both are now wrong.

**The article's count is wrong.** "Four more Dirac fields" against QCD's six: the model has eight, so there are **two** more. Two Dirac cost $\tfrac43\times\tfrac12\times2=\tfrac43$.

**The article's arithmetic is measured against the wrong total.** With the corrected scalar, the decomposition is

$$
\tfrac{11}{3}\times(4-3)=\tfrac{11}{3}=3.667,
\qquad
-\tfrac{4}{3}\times\tfrac12\times(8-6)=-\tfrac43=-1.333,
\qquad
-\tfrac{2}{3}=-0.667,
$$

$$
\tfrac{11}{3}-\tfrac43-\tfrac23=\tfrac53=1.667,
$$

and $b_0^{\mathrm{model}}-b_0^{\mathrm{QCD}}=\tfrac{26}{3}-7=\tfrac53$, which agrees. **The corrected sentence is "two more Dirac fields cost $\tfrac43$ and the scalar costs $\tfrac23$, netting $+\tfrac53$".** The second review's replacement — two Dirac and the scalar costing $\tfrac83$ and netting $+1$ — reproduces the erroneous $b_0=8$ and must not be used.

## 8. The Two-Loop Estimate Both Reviews Asked For

**The article asserts three times that a scalar doubling is "larger than the two-loop term the article omits", and never gives the term. The corpus supplies the measurement.**

`asymptotic-freedom-and-the-running-of-the-strong-coupling.md` compares one loop against two at the scales where $\alpha_s$ is measured: **ten per cent apart at $3.2\times10^{-10}\ \mathrm{J}$, where $\alpha_s\approx0.3$**, and one per cent at $4.8\times10^{-9}\ \mathrm{J}$. The relative size of the two-loop term is first order in $\alpha$, so at $\alpha_4=0.058$ it is

$$
10\%\times\frac{0.058}{0.3}\approx2\%,
$$

that is about $0.9$ units in $1/\alpha_4(M_P)$ out of the article's $43.6$.

**The scalar doubling is $3.35$ units** — $\tfrac{26/3-8}{2\pi}\ln(M_P/M_X)=0.106\times31.6$ — which is $7.7$ per cent of the change, **about four times the two-loop term.** So the article's claim survives comfortably and can now be stated with the number instead of the adjective:

- "the two-loop correction is about two per cent of the change, and each scalar doubling is about eight per cent";
- "$\alpha_4/\pi=0.018$ at the matching scale, which is why the one-loop expansion is good to a few per cent" — the same estimate, applied to the sentence at line 146 that the second review flagged as asserted.

**This closes both reviews' first item.** Neither could supply the number because neither noticed that the corpus contains the measurement.

## 9. Minor Findings

**Eleven rows under "Ten numbers".** §*The Checks* says "Ten numbers, each recomputed" and tabulates eleven. Neither review counted.

**The unit switch.** $M_X$ is $3.7\times10^{-5}\ \mathrm{J}$ in §*Conventions* and $2.3\times10^{5}\ \mathrm{GeV}$ everywhere else. One conversion line at first use closes it. **Also: two other articles quote this bound differently**, as $3.69\times10^{-5}\ \mathrm{J}$ and as $4.0\times10^{-5}\ \mathrm{J}$ rounded. The article is explicit that it uses $3.73\times10^{-5}\ \mathrm{J}$, which is the honest move; a note that the pole moves by $7$ per cent if the rounded $4.0$ is used would be enough.

**$M_{\mathrm{VR}}\gtrsim10^{5}\ \mathrm{GeV}$ at line 166** is the article's own rounding of a corpus bound that reads $2.5\times10^{5}\ \mathrm{GeV}$. The two uses of the same scale in one article should agree.

**The custodial bullet.** "$\rho=1$ at tree level comes from the two-index structure of $\Xi$" is a claim owned by `custodial-symmetry-and-the-rho-parameter.md`, and that article's own summary is more careful: the algebra supplies the custodial action, and the framework's scalar sector does not supply the field it would act on. **Either cite it or drop the bullet**; as written it is the one sentence in the article with no warrant.

**"The model has one coupling."** Corpus language, in $53$ sites and in an article title, so it should not be changed globally. **One qualifier at first use — "one connection coupling" — costs nothing and removes the reading that the scalar quartic is being denied.**

**The fermion pairing.** "A Weyl field contributes half a Dirac field's screening, and the sixteen Weyl fields are eight Dirac fields once the copies are paired" is correct but leaves the reader to supply $2\times(\mathbf4+\bar{\mathbf4})=8$. **One clause.**

**The $1\ \mathrm{TeV}$ value.** $0.103$ now. It is flagged as not a prediction and appears in running text; either mark it or drop it.

**"The fifteen, the sixteen and the scalar"** at line 13 wants two words of apposition.

**$\zeta$.** The notation row "absent from everything in this article" is a corpus habit and reads as intended once the reader knows $\zeta$ is the fixing parameter. **Parenthetical only.**

## 10. What the Two Reviews Got Right, What They Missed, and Where This Audit Corrects Itself

**Both reviews reached the right verdict on the wrong centre of gravity.** They graded presentation; the article's defect is a coefficient.

| item | first review | second review | this audit |
|---|---|---|---|
| $b_0=8$ | accepted | "all arithmetic checks out" | **$26/3$: the scalar term is doubled** |
| the scalar table | "the article's best original contribution" | "a sharp statement" | right shape, **shifted one row** |
| QCD decomposition | not seen | found the mismatch, repaired it to a wrong total | found, repaired to $\tfrac53$ |
| the pole analogy | "exactly right" | "the right analogy" | **QCD has no UV pole; $10^{19}\ \mathrm{GeV}$ is $M_P$** |
| two-loop size | asked for a number, gave none | asked for a number, gave none | $2\%$, from the QCD article's own comparison |
| matching shift | sign and magnitude both queried | "at most a factor of $2.3$" | coefficient $0.265$; **no sign; the bound runs the other way** |
| "each doubling costs $\tfrac43$" | repeated it | repeated it | $\tfrac23$ then $\tfrac43$ |

**The second review's "at most a factor of $2.3$" is backwards.** It divides $M_X$ by the article's rounded $M_{\mathrm{VR}}\gtrsim10^{5}\ \mathrm{GeV}$, which makes $M_X$ the larger of the two. Two other articles put $M_{\mathrm{VR}}$ above $M_X$, and neither scale is predicted, so the interval has no upper bound. **The shift is not bounded above at all; it grows only logarithmically, which is the fact that makes it tolerable.**

**And this audit corrects its own first reading in two places.** It said the corrected scalar rows give $b_0=26/3,\,22/3,\,14/3$; they give $26/3,\,8,\,20/3$, because the term is subtracted and the step is $\tfrac23$ then $\tfrac43$. It also said the steps in $b_0$ were $\tfrac43$ then $\tfrac83$; they are $\tfrac23$ then $\tfrac43$. **The error in both cases was treating the scalar term as if it had been doubled twice at once, which is the same slip the article makes.** The numbers in §3 and §4 are unaffected: they all follow from $b_0=26/3$.

## 11. Suggested Strategy

**One finding, one order of operations, five decisions.** Nothing below is applied.

**The order, if the finding is accepted.**

1. **This article, §*The Coefficient*.** Change the formula to $\tfrac16T_Sn_s$, $n_s=1$ real adjoint; correct the three-row table to $16/32/64\to26/3,\,8,\,20/3$; correct "each doubling" to the sequence; correct the QCD sentence to two Dirac and $\tfrac53$; correct "one part in eight" to one part in five.
2. **This article, §*The Solution*.** $b_0/2\pi=1.379$; the three-row evaluation table; $\alpha_4(M_P)=0.0165$; the $1\ \mathrm{TeV}$ line to $0.103$.
3. **This article, §*The Pole*.** $885\ \mathrm{MeV}$; the analogy repaired per §6; $M_{\mathrm{VR}}$ corrected to $2.5\times10^{5}\ \mathrm{GeV}$ and the separation restated as five and a half decades.
4. **This article, §*What the Running Says*, §*The Checks*, §*Summary*, §*Summary of Notation*.** The four statements ($0.0165$, $0.283$), eleven rows, the ledger's $\alpha_4(M_P)$, the summary's $0.0165$ and the doubling sentence, $n_s$ in the notation.
5. **This article, §*The Coupling the Model Has*.** The shift coefficient $0.265$, the sign dropped, the magnitude rule of §5.
6. **`why-there-is-no-confinement-above-m-c.md`.** The nine cells of §4.1.
7. **`the-scalar-content-one-matrix-and-ten-survivors.md`,** line 151.
8. **`physics.md`,** the entry's comment.

**The decisions.**

- **D1. The scalar factor.** Accept $b_0=\tfrac{26}{3}$ and the $\tfrac16$ form, or keep $\tfrac13$ and defend $N_s=1$ as one complex adjoint. **The audit recommends acceptance**: the article's own table says sixteen real, the corpus's formula article uses the real-scalar convention, and a single real adjoint is the separating case, at $14$ against $13\tfrac13$. The contrary reading requires the field to be complex, which the scalar-content article explicitly denies.
- **D2. The downstream patch.** Patch the confinement article and the scalar-content article in the same pass, or leave them and record the inconsistency. **The audit recommends patching:** the confinement article cites this one for the number, and a cited number that no longer matches its source is worse than either value alone.
- **D3. The pole analogy.** QED form, or a QCD comparison. **The audit recommends the QED form** at $1.6\times10^{270}\ \mathrm{J}$, because a zero of a truncated line is the object the article needs and QCD's own zero is a *physical* scale — that is precisely what makes it a different kind of object. The QCD comparison is kept as one contrast sentence, at the corpus's own $0.111\ \mathrm{GeV}$. **Applied that way.**
- **D4. The matching paragraph.** State the magnitude without a sign, or fix the ordering of $M_X$ and $M_{\mathrm{VR}}$ in the corpus first. **The audit recommends the magnitude form**, since fixing the ordering is a decision about the model and not about this article.
- **D5. The style items of §9.** Apply or defer.

**What this audit did not do.** It did not compute $b_1$, and it did not claim the two per cent of §8 is anything better than an order-of-magnitude scaling of the corpus's own QCD comparison. It did not resolve $M_X$ against $M_{\mathrm{VR}}$, which is a model question.

## 12. The Checks Run

| check | result |
|---|---|
| $b_0$ with $\tfrac16$, $n_s=1$ real adjoint | $\tfrac{44}{3}-\tfrac{16}{3}-\tfrac23=\tfrac{26}{3}$ |
| the two conventions on every even-count multiplet | identical: $\mathcal N=2\to8$, $\mathcal N=4\to0$, SM $\mathrm{SU}(2)\to\tfrac{19}{6}$, so none of them can catch the error |
| the two conventions on one real adjoint, $\mathrm{SU}(4)$ | $14$ against $13\tfrac13$: the separating case |
| the model read both ways | $\tfrac{26}{3}$ against $8$ |
| $1/\alpha_4$ at $M_{\mathrm{VR}}=2.5\times10^{5}\ \mathrm{GeV}$ | $17.31$ |
| QCD $b_1$ at six flavours, from the calibrated formula | $102-76=26$, matching $102-\tfrac{38}{3}N_f$ |
| $1/\alpha_s(M_X)$ from $\alpha_s(M_Z)=0.1179$, $b_0=7$ | $17.22$, against the imported $17.21$: the $g_4^{2}=0.730$ is that running rounded |
| $b_0/2\pi$ | $1.3793$ |
| $1/\alpha_4(M_P)$ | $17.214+1.3793\times31.59=60.79$ |
| slope between the three evaluation rows | $1.379$ at every step |
| $\mu_{\mathrm{pole}}$ | $2.3281\times10^{5}\,e^{-12.48}=885\ \mathrm{MeV}$ |
| decades from $M_{\mathrm{VR}}=2.5\times10^{5}\ \mathrm{GeV}$ to the pole | $5.45$ |
| scale where $\alpha_4=1$ | $1.83\ \mathrm{GeV}$, $11.76$ e-folds below $M_X$ |
| $\alpha_4$ at $1\ \mathrm{TeV}$ on the extended line | $0.103$ |
| $\alpha_4(M_P)/\alpha_4(M_X)$ | $0.283$ |
| QCD gap | $\tfrac{26}{3}-7=\tfrac53$ |
| shift coefficient | $\tfrac{26/3-7}{2\pi}=0.2653$ |
| two-loop size scaled from the QCD comparison | $10\%\times\tfrac{0.058}{0.3}\approx2\%$ |
| rows in §*The Checks* | $11$ |
| Landau-pole values in the corpus | $1.6\times10^{270}\ \mathrm{J}$ (QED), $2.884\times10^{31}\ \mathrm{J}$ (hypercharge) |
| QCD's one-loop zero | $45\ \mathrm{MeV}$, infrared |

## 13. What Was Applied

**The five decisions were taken and every patch listed in §11 was made. Four files changed: the article, the confinement article, the scalar-content article, and the menu comment.**

| file | what changed |
|---|---|
| `the-primordial-coupling-g4-as-a-boundary-condition-and-what-runs-above-m-c.md` | $\tfrac16T_Sn_s$ form; $b_0=\tfrac{26}{3}$; the scalar table shifted to $26/3,\,8,\,20/3$; the QCD sentence to two Dirac and $\tfrac53$; one part in five; $b_0/2\pi=1.379$; $\alpha_4(M_P)=0.0165$; the $1\ \mathrm{TeV}$ line to $0.103$ and marked as forbidden; pole at $885\ \mathrm{MeV}$; the analogy repaired; $M_{\mathrm{VR}}$ to $2.5\times10^{5}\ \mathrm{GeV}$; the matching paragraph rebuilt; the two-loop sentence with its number; the J/GeV conversion once; "one connection coupling"; the fermion-pairing clause; the custodial bullet cited; eleven rows; $n_s$ in the notation; the custodial article added to Further Reading |
| `why-there-is-no-confinement-above-m-c.md` | $b_0=\tfrac{26}{3}$, slope $1.379$, strong-coupling scale $1.83\ \mathrm{GeV}$, $11.8$ e-folds, ratio $1.4\times10^{5}$, factor $1.8$, "about a quarter", pole $885\ \mathrm{MeV}$, $1/\alpha_4(M_{\mathrm{VR}})=17.31$, the nine check rows |
| `the-scalar-content-one-matrix-and-ten-survivors.md` | line 151 and the checks row: $-\tfrac23$ for sixteen real, then $8$ and $\tfrac{20}{3}$ |
| `physics.md` | the menu comment rewritten to describe the article as written, with the coefficient, the running and the pole |

**Three of the article's own claims got stronger, not weaker.** The coupling is still under a third at the Planck scale ($0.283$); the pole is still five and a half decades below $M_{\mathrm{VR}}$ ($5.45$); and the scalar doubling is now measured against a two-loop term that the corpus supplies, at four times its size.

**One thing was not changed and should be.** The corpus still quotes $M_{\mathrm{VR}}$ as $2.5\times10^{5}\ \mathrm{GeV}$ in two articles and as $\gtrsim10^{5}$ in the article's own line 166 — which §11 corrected to $2.5\times10^{5}$ — so the bound now agrees everywhere it is used for the pole, but the threshold article remains the owner of the number and has not been reconciled with the leptoquark article's own value.

## 14. A Third Review, and Why the Error Is Attractive

**A third review of the article, read after the patches, again reports $b_0=8$ and again checks the arithmetic against that value.** Its tables reproduce $\tfrac{11}{3}4-\tfrac43\tfrac12 8-\tfrac13 4=8$ and then treat the $8$ as the Hermitian sector's; its own diagnostic table lists "Hermitian $8$, complex $20/3$, doubled $4$", which is the article's table shifted one doubling down. **The coefficient is the one the article now assigns to a complex scalar**, so the review is reading the pre-patch text, and every number it derives — $\alpha_4(M_P)=0.0174$, the pole at $313\ \mathrm{MeV}$, the $0.6\%$ matching shift, $\Delta(1/\alpha)=0.159\ln$ — belongs to that text as well.

**The error is attractive for the reason §1 gives, and it survives a review that is otherwise careful.** A reviewer who recomputes the fermion term, the adjoint term and the QCD comparison correctly has exercised every term except the scalar one, and $\tfrac13$ against $\tfrac16$ is a factor of two that no fermionic cross-check can see. **The test that catches it is the Dynkin index of the $\mathbf{15}$ of $\mathrm{SU}(4)$, which equals $C_A=4$ by coincidence at $N=4$**, so $T_S n_s=4\cdot1=4$ and the term is $\tfrac16\times4=\tfrac23$ and not $\tfrac43$.

**One sentence of that review is a real catch, and the article already carries the repair.** It objects that "four more Dirac fields and the scalar cost $\tfrac83$" is miscounted at eight Dirac fields against QCD's six; the article now says *two* more Dirac fields at $\tfrac43$ and the scalar at $\tfrac23$, subtracting $2$ and netting $+\tfrac53$. **Every other point it raises — the "one connection coupling" qualifier, the $M_X$/$M_{\mathrm{VR}}$ size in three cases, the fermion-pairing clause, the $J$/GeV conversion, the forbidden $1\ \mathrm{TeV}$ extrapolation, the custodial bullet's citation, the $29$ against $31$ triple count — is answered in the text as it now stands or in `audit-generator-convention.md`.**
