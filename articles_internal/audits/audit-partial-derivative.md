# __Audit: The Partial Derivative, and the Mark That Must Not Stand on It__

*Status.* One rule, one scan, one worklist. **A partial derivative in this corpus is a fraction that names its variable, or a slash that names it; the $\partial$ itself never carries a low mark.** The rule is stated in [Operator and Calculus Conventions](../../articles_physics/operator-and-calculus-conventions.html) and is broken **$3373$ times in $329$ of the corpus's $3661$ articles** as this audit is written. This note quotes the rule, explains what each broken form destroys, classifies the six shapes the defect takes, counts them by collection and by article, ranks the articles, and gives the repair and the gate. **It edits no article but itself.**

## 1. The Rule

**The first clause.** *"Every partial derivative is written explicitly with $\partial$ followed by its variable, and no subscript is ever attached to the $\partial$ of a derivative."* The sentence stands in the paragraph that fixes what a low mark means, and it is there to stop one ambiguity at its source: the mark below a letter in this corpus is a component or a label, and a derivative is not either.

**The second clause, which closes the obvious loophole.** *"The derivative with respect to a coordinate is written with its parameter named, $\partial/\partial r'_t$ for the fourth slot and $\partial/\partial r_x$, $\partial/\partial r_y$ or $\partial/\partial r_z$ for the three space slots; a parameter is never left under the $\partial$, so none of the abbreviated spellings occurs, and the rule admits no exception for a derivative, neither on a free index nor on any other."* So the compact derivative with the *variable* in the slot is as forbidden as the compact derivative with a *direction* in it, and the sentence says so before a reader can invent the exception.

**The exemption, and how narrow it is.** *"A subscript on an operator names its degree, its place, its argument or its sector. … It does not forbid a low mark on an operator that differentiates nothing: the chain boundary is $\partial_n:C_n\to C_{n-1}$, with the degree in the low slot."* A $\partial$ that **names** a degree, a sector or a named derivation may carry a mark. A $\partial$ that **differentiates a field against a coordinate** may not. The two cases are told apart by the object, not by the glyph.

**The sum clause, which the compact form breaks a second time.** *"The shorthand $\vec e_{\imath}\partial/\partial r_{\imath}$ is not used, because it repeats the index without summing it; the same holds for every contraction of a basis vector, a gamma or a field component with a derivative. The index is named under the $\sum$, and so is the set it runs over."* Every compact derivative in the corpus repeats an index, and a repeated index is either summed — in which case the sum and its set must be spelled — or it is not, in which case the display is wrong. There is no third reading.

**The covariant clause.** *"These studies do not use the covariant index conventions, and they print no contravariant index at all: a raised index is not allowed anywhere in the series, because the one metric is the identity. Subscripts are not coordinate indices or derivatives, partial derivatives are written with explicit operators."* The compact $\partial_{\mu}$ of the textbook is the notation this clause names and refuses, and it is refused for a reason that has teeth: with a unit metric there is nothing to raise with, so the raised partner of a compact derivative does not exist in this corpus at all.

**The shape the rule produces, in four varieties.**

$$
\frac{\partial X}{\partial r_{\imath}},
\qquad
\frac{\partial^{2}X}{\partial {r'_{t}}^{2}},
\qquad
\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}},
\qquad
\frac{\partial}{\partial r_{\mu}}\frac{\partial\mathcal L}{\partial\bigl(\partial X/\partial r_{\mu}\bigr)} .
$$

The first is a derivative, the second a second derivative, the third a **weighted divergence** — the sum named, the set named, the sign vector carried — and the fourth is the Euler–Lagrange combination of a derivative with a derivative *of a jet variable*. The last one looks nested and is not: the inner $\partial X/\partial r_{\mu}$ is the **name of the variable** the Lagrangian is differentiated against, so it is a fraction and stays one.

**The slashed form is the same rule, not an exception.** In running prose and in a table cell the corpus writes $\partial/\partial r'_{t}$; in a display it writes the fraction. Both name the variable; neither marks the $\partial$. The corpus uses the slashed form $6524$ times and breaks the rule $3373$ times, so **the rule is kept more often than broken** and the defect is a habit in a region of the corpus, not a policy.

## 2. Why It Is Not a Typography Defect

**Four costs, and each one is paid in physics rather than in appearance.**

**The slot is already taken.** A low mark means a component or a label: $A_{\imath}$ is a component of a connection, $T_{\imath\jmath}$ a component of a stress, $\tilde R_{\Phi}$ a sector. A compact derivative spends that slot on a **direction**, so one shape means two things on facing lines. The collision is not hypothetical. Written as a compact derivative, $\partial_{\imath}A_{\imath}$ reads as a pair of components multiplied; the corpus's rule would read the same glyph as a component of $A$ times something that is not a component. The reader supplies the divergence, the notation says otherwise, and the ambiguity is invisible because both spellings fit the glyph.

**The sum is hidden, which is the second violation.** Every compact instance carries an implied repetition, and the corpus bans implicit summation in a sentence of its own. A one-glyph derivative is therefore two defects at once: an index that names no set, and a repeat that is never summed. The practical damage is that **a count and a formula stop being comparable** — the row counts of the density articles are spelled out index by index, while a derivative inside a row is not, so a question like "how many rows carry a time derivative" cannot be answered by reading or by searching.

**The weight is hidden, and that changes the sign.** With the unit metric and the plain weight $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$,

$$
\sum_{\imath}\varepsilon_{\imath}\frac{\partial^{2}}{\partial r_{\imath}^{2}}
=\frac{\partial^{2}}{\partial {r'_{t}}^{2}}-\Delta_{\Phi}
=-\Box_{\Phi},
$$

since the corpus's operator is $\Box_{\Phi}=\Delta_{\Phi}-\frac{\partial^{2}}{\partial {r'_{t}}^{2}}$. **Read as a compact $\partial_{\imath}\partial_{\imath}$ a reader supplies the unit metric and gets $\frac{\partial^{2}}{\partial {r'_{t}}^{2}}+\Delta_{\Phi}$**: the relative sign between the time and the three space second derivatives is flipped, which is the difference between a wave operator and a sum of four Laplacians. **This is a physics error and not a formatting one**, and it is the one this audit found in the primordial action article: the sentence *"$\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}$ is the d'Alembertian"* was wrong twice over — the sign, and the fact that the weighted sum is the negative of the corpus's $\Box_{\Phi}$ rather than the operator itself. The repair is the display above, and the sentence had to change its meaning to accommodate it.

**The variable can be a time, and then a $c$ is hidden.** The fourth material coordinate is the length $r'_{t}=ct'$, and the derivative against it is $\frac{\partial}{\partial r'_{t}}$, which is what every display in the corpus uses. A compact derivative written with $t'$ in the slot differentiates against a **time**, and

$$
\frac{\partial}{\partial t'}=c\,\frac{\partial}{\partial r'_{t}} :
$$

the two differ by one power of $c$ and by one power of $L\,T^{-1}$ in the dimension. **The corpus forbids natural units, so $c$ is never one and the factor cannot be dropped.** A display whose derivative is against $t'$ while its measure is $d^{4}r_{\Phi}$, four lengths, is off by $c$ per derivative — and the compact form does not say which variable it meant, so the error cannot be seen at the point where it is made.

**A fifth cost, bookkeeping rather than physics.** A search cannot separate the two uses of the slot. "Find every place a density differentiates against the temporal coordinate" and "find every place the ı-component of a connection appears" are the same query against the compact form, and neither is answerable. The corpus is large enough — $3661$ articles — that this is the cost that matters for maintenance.

## 3. The Six Shapes

**Five are defects and one is legal, and they are told apart by what stands in the slot.**

| # | shape | instance | what it destroys | repair |
|---|---|---|---|---|
| 1 | direction index | the compact derivative with $\imath$ or $\jmath$ in the slot | a direction in a component slot; the repeat unsummoned | $\frac{\partial X}{\partial r_{\imath}}$, with $\sum_{\imath}$ and $\varepsilon_{\imath}$ when it repeats |
| 2 | four-direction index | the compact derivative with $\mu$ or $\nu$ in the slot | the same, on the broken-phase side where the four directions are written $\mu,\nu$ | $\frac{\partial X}{\partial r_{\mu}}$ |
| 3 | variable in the slot | the compact derivative with $t'$, $r'_t$, $R_t$ or a bare $x$ | a parameter left under the $\partial$, and, for $t'$, a hidden $c$ | $\frac{\partial X}{\partial r'_{t}}$, or $\frac{1}{c}\frac{\partial X}{\partial r'_{t}}$ for a time derivative |
| 4 | divergence inside a product or a square | $\sum$ of $\varepsilon_{\mathrm{sgn}}$ times the compact derivative of $V_{\imath}$; or a fixing term squared | the sum and the weight hidden **inside** a bracket | $\sum_{\imath}\varepsilon_{\imath}\frac{\partial V_{\imath}}{\partial r_{\imath}}$; $\bigl(\sum_{\mu}\varepsilon_{\mu}\frac{\partial A_{a,\mu}}{\partial r_{\mu}}\bigr)^{2}$ |
| 5 | second derivative | the compact derivative squared with the variable in the slot; and $\partial_{xx}u$ | a power and a slot on one glyph, with the letter repeat unsummoned | $\frac{\partial^{2}u}{\partial {r'_{t}}^{2}}$, $\frac{\partial^{2}u}{\partial x^{2}}$ |
| — | **label (legal)** | $\partial_{n}$, $\partial_{n+1}$, $\partial_{\mathrm{nil}}$ | nothing: the mark names a degree, a sector or a named derivation | **keep** |

**Shape 1 is most of the work.** The single token with $\imath$ in the slot occurs $1630$ times: seventy-two per cent of the direction class and forty-eight per cent of every violation in the corpus. **Shape 3 is the one that hides a unit**, and it is the one a mechanical substitution gets wrong most often.

**Shape 6 is the exemption and must not be swept.** The chain boundary $\partial_n:C_n\to C_{n-1}$ carries its degree by rule, and the dual-number derivation $\partial_{\mathrm{nil}}$ names its sector; those are $228$ instances, almost all in `articles_maths`, and a sweep that ignores the exemption will corrupt them. **The test is the object**: if the $\partial$ differentiates a field against a coordinate, no mark; if it names a degree or a derivation, a mark is correct.

## 4. The Scan

**The classifier, so that the numbers can be reproduced.** Every article is matched against

```
\\partial\s*_(\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|[A-Za-z])
```

and the token in the slot is sorted into three classes: **label** ($\mathrm{nil}$, $n$, $n+1$, $n-1$), which is legal; **direction** ($\imath$, $\jmath$, $\mu$, $\nu$, $i$, $j$, $k$, $\kappa$, $\lambda$, $\rho$, $\sigma$, $\alpha$, $\beta$, $x$, $y$, $z$); and **variable** (everything else — $t'$, $r'_t$, $r'_t$ with braces, $r_k$, $R_t$, $t$, $xx$). **Directions and variables are violations; labels are not.** No article writes a bare unicode `∂`, so the match is complete for the corpus as it stands.

| collection | articles | with a violation | direction | variable | label (legal) |
|---|---|---|---|---|---|
| `articles_physics` | $844$ | $263$ | $2016$ | $938$ | $5$ |
| `articles_maths` | $2639$ | $19$ | $36$ | $74$ | $220$ |
| `articles_internal` | $178$ | $47$ | $211$ | $98$ | $3$ |
| **total** | $3661$ | $329$ | $2263$ | $1110$ | $228$ |

**$3373$ violating occurrences in $329$ articles.** The physics collection carries $88\%$ of them in $31\%$ of its articles, and the maths collection is where the legal label form lives: it holds almost every one of the $228$ legitimate marks and only $110$ violations.

**The heaviest articles.** The column counts violating occurrences, so an article that carries many legal label marks is not ranked by them: `the-boundary-operator-of-a-simplex` in `articles_maths` carries $46$ compact marks, of which $38$ are the chain boundary $\partial_n$ and only $8$ are violations.

| violations | direction | variable | article |
|---|---|---|---|
| $68$ | $31$ | $37$ | `the-lagrangian-and-the-klein-gordon-equation-in-polar-variables` |
| $66$ | $16$ | $49$ | `the-lagrangian-and-the-klein-gordon-equation` |
| $55$ | $55$ | $0$ | `the-spin-one-fluid` |
| $55$ | $48$ | $7$ | `audit-lagrangian-existence` |
| $49$ | $48$ | $1$ | `the-quantum-stress-tensor-of-the-biquaternion-scalar-field` |
| $46$ | $29$ | $17$ | `the-spin-zero-fluid` |
| $43$ | $40$ | $3$ | `the-primordial-force-law-and-the-two-wong-terms` |
| $43$ | $16$ | $27$ | `relativistic-mechanics-from-the-dirac-wave` |
| $40$ | $5$ | $35$ | `the-lagrangian-and-the-coupled-schrodinger-equation` |
| $39$ | $14$ | $25$ | `the-lagrangian-and-the-coupled-klein-gordon-equation-in-polar-variables` |
| $38$ | $25$ | $13$ | `the-spare-derivative-in-the-polar-chart` |
| $37$ | $37$ | $0$ | `the-lagrangian-and-the-stueckelberg-mechanism` |
| $37$ | $37$ | $0$ | `the-lagrangian-and-linearised-gravity` |
| $36$ | $36$ | $0$ | `the-lagrangian-and-the-spin-one-fluid` |
| $34$ | $34$ | $0$ | `su4-fluid-equations-from-the-primordial-action` |

**The distribution says what kind of problem this is.** The median affected article carries **six** occurrences; $124$ carry three or fewer; $118$ carry ten or more; $28$ carry thirty or more; and the ten heaviest carry $503$, which is fifteen per cent of the total. **So the defect is a habit spread over a third of the physics corpus and not a blemish in a handful of files**, and no single repair closes it. The habit has a source: the fluid, Lagrangian and stress articles were transcribed from a literature that writes $\partial_{\mu}$, $\partial_{i}$ and $\partial_{t}$ as a matter of course, and the transcription kept the notation of the source rather than the notation of the corpus.

## 5. The Articles That Deviate

**Priority 1: the conventions articles themselves.** A rule that its own examples break will keep being broken, and this corpus has that defect in the worst possible place.

- **[Index and Notation Conventions](../../articles_physics/index-and-notation-conventions.html), the list of low marks.** The sentence *"A coefficient is low: $A_{\imath}$, $x_{\imath}$, $p_{\imath}$, $k_{\imath}$, $j_{\imath}$, $F_{\imath\jmath}$, $T_{\imath\jmath}$, $\epsilon_{L,\imath}$, `\partial_{\imath}`"* offers the forbidden form as an **example of a legal low mark**. Every other entry in that list is a component; this one is a derivative, and it teaches the defect as the rule. **This is the single most damaging instance in the corpus** and the first repair.
- **[Operator and Calculus Conventions](../../articles_physics/operator-and-calculus-conventions.html), the notation tables.** Seventeen instances in the file that states the rule. Two tables — the operator table and its summary — write the gradient as $-i\,e_t$ times the compact derivative against $r'_t$ plus a sum of $\vec e_{\imath}$ times the compact derivative against $r_k$, and the text repeats the second. **Two defects in one token**: the parameter left under the $\partial$, which the second clause forbids by name, and an index $k$ that is not one of the four declared letters at all.
- **[Common Elements Conventions](../../articles_physics/common-elements-conventions.html).** Two instances, both in table cells.
- **The maths twin of the operator file.** Twenty instances on the maths side of the same article.

**Priority 2: the fluid cluster.** `the-spin-one-fluid`, `the-spin-zero-fluid`, `the-lagrangian-and-the-spin-zero-fluid`, `the-lagrangian-and-the-spin-one-fluid`, `su4-fluid-equations-from-the-primordial-action`, `the-charged-schrodinger-fluid`, `the-lagrangian-and-the-charged-spin-zero-fluid`, `the-spin-zero-fluid` in its charged and uncharged forms. These are the articles where the compact derivative is densest, and they are also the articles whose results — a stress tensor, a continuity equation, a conservation law — are the ones the weight $\varepsilon_{\mathrm{sgn}}$ changes sign in.

**Priority 3: the Lagrangian cluster.** `the-lagrangian-and-the-klein-gordon-equation` and its polar and non-quantum variants, `the-lagrangian-and-the-coupled-schrodinger-equation`, `the-lagrangian-and-linearised-gravity`, `the-lagrangian-and-the-stueckelberg-mechanism`. The two heaviest articles in the corpus are here.

**Priority 4: the stress and polar-chart articles**, and **priority 5: the internal audits** — forty-seven of them, including audits that review the very articles above.

**Priority 0, done.** [The Complete Action of the Primordial Model](../../articles_physics/the-complete-action-of-the-primordial-model-the-integral-of-the-density.html) and [The Complete Action of the Standard Model](../../articles_physics/the-complete-action-of-the-standard-model-the-integral-of-the-density.html) were repaired first: zero violations each, with the two quoted mentions of the forbidden form the only survivors, both inside sentences that ban it. They are the worked example of §6.

## 6. The Repair

**Three shapes are mechanical, given the variable.** A direction or a variable in the slot becomes a fraction whose denominator names the coordinate: the token in the slot moves to the denominator, and the differential operator stays a $\partial$. In the corpus's letters the four denominators are $r'_t$ and $r_x,r_y,r_z$, so where a sum needs one letter for all four, $r_{\imath}$ stands for the direction and $r_{t}$ for the length $r'_t$ — **the index names a direction and renames no coordinate**, which is the one new piece of notation the repair introduces.

**Shape 4 is not mechanical.** The sum has to go **inside** the bracket, and the weight with it. A substitution that moves the token produces a sum outside a square, which is a different expression:

$$
-\frac{1}{2\zeta}\sum_{a}\Bigl(\partial_{\imath}A_{a,\imath}\Bigr)^{2}
\;\longrightarrow\;
-\frac{1}{2\zeta}\sum_{a}\Bigl(\sum_{\imath}\varepsilon_{\imath}\frac{\partial A_{a,\imath}}{\partial r_{\imath}}\Bigr)^{2} ,
$$

and the same holds for a ghost row, where the derivative meets a product and the product must stay inside:

$$
-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\,\partial_{\imath}\bar c_{a}D_{\imath}c_{a}
\;\longrightarrow\;
-\sum_{a}\sum_{\imath}\varepsilon_{\imath}\,\frac{\partial}{\partial r_{\imath}}\bigl(\bar c_{a}D_{\imath}c_{a}\bigr) .
$$

**The Euler–Lagrange form is its own case.** It carries a derivative of a derivative and a sum, and the inner fraction is a **variable name** and not a derivative:

$$
\frac{\delta S}{\delta\tilde{Ξ}(r)}
=\frac{\partial\mathcal L}{\partial\tilde{Ξ}}
-\sum_{\mu}\varepsilon_{\mu}\frac{\partial}{\partial r_{\mu}}\frac{\partial\mathcal L}{\partial\bigl(\partial\tilde{Ξ}/\partial r_{\mu}\bigr)}
=0 .
$$

Read the second term right to left: differentiate the density against the jet variable $\partial\tilde{Ξ}/\partial r_{\mu}$, then differentiate the result against the coordinate, then weight and sum. **Three operations and one glyph in the compact spelling**, which is why the compact spelling hides the weight and produces the wrong sign in the temporal term.

**The repair can change a sentence and not only a formula.** This is the lesson of the primordial article. The careless version of the repair — swapping the glyph and leaving the words — would have kept *"the weighted sum is the d'Alembertian"*, which is false: the weighted sum is $-\Box_{\Phi}$. **A repair is finished when the sentence around the formula is re-read**, and the acceptance test is the dimension check and the sign check, not the diff.

**The order of work.** The conventions articles first, because they are what a future writer copies; then one article per pass, with the KaTeX check after each; then the remaining audits, which are notes and carry no published formula. **Per article the cost is small** — the median is six occurrences — and the risk is concentrated in shape 4, which needs the bracket read rather than the token substituted.

## 7. The Gates

**Detection is one pattern and one allow-list.** The classifier of §4 is the detector; the acceptance criterion is **zero matches in the direction and variable classes**, and the only permitted exemptions are

- the label class, which is legal by the exemption of §1 and must be counted rather than matched;
- this audit and any article that quotes the defect in order to ban it, whose instances sit in code spans and are listed file by file in the gate's allow-list.

**A gate belongs at build time.** `build.py` already calls `run_convention_check()`, and that function runs `_reserve/convention_check.py` if the file exists; it does not exist. **A partial-derivative check is the natural first occupant** — a scan over `articles_*`, a printed count by collection, and a non-fatal report in the build log, in the same advisory spirit as the existing convention report. **The build files are not to be modified without explicit approval**, so this audit proposes the gate and does not install it.

**Two properties of the detector worth stating.** It is **conservative**: anything not on the legal list is counted, so an unusual but legitimate derivation would be reported and must be added to the allow-list by hand rather than silently accepted. And it is **complete for the corpus as it stands**, because no article writes the unicode `∂` and every compact derivative uses the macro — a future article that writes the glyph directly would escape both the detector and this count.

## 8. What This Audit Does Not Do

**It does not sweep.** The repair of $3373$ occurrences across $329$ articles is a decision the owner of the corpus makes, article by article or batch by batch; this note supplies the rule, the classification, the ranking and the gate, and edits nothing.

**It does not reopen the rule.** A case can be made that $\partial_{\imath}$ is a *name* of an operator, and the exemption for a low mark on an operator arguably covers it. **The corpus has already ruled the other way**, twice and explicitly: the second clause says a parameter is never left under the $\partial$ and the rule "admits no exception for a derivative", and the covariant clause refuses the notation as a whole. This audit takes the conventions as given; a change of the rule would be an edit of the conventions article and a separate decision with its own argument.

**It does not repair the conventions tables in passing.** They are the first item of the worklist precisely because they are the one place where a repair has to be agreed before it is made: a table that states the gradient's four terms is a definition, and a definition changed by a sweep is a definition nobody reviewed.

## Summary

1. **The rule.** No subscript on a $\partial$ that differentiates; the variable is named, in a fraction or after a slash.
2. **The exemption.** A $\partial$ that names a degree, a sector or a derivation may carry a mark: $\partial_n$, $\partial_{\mathrm{nil}}$.
3. **The second violation.** Every compact form also repeats an index without summing it, which the corpus forbids in a sentence of its own.
4. **The physics costs.** A flipped sign between the time and space second derivatives, a hidden $c$ when the variable is $t'$, and a slot that means two things at once.
5. **The count.** $3373$ occurrences, $329$ articles, `articles_physics` holding $88\%$ of them; $228$ legal label marks, almost all in `articles_maths`.
6. **The shape of the problem.** A median of six per affected article and the heaviest ten holding fifteen per cent: a habit, not a handful of files.
7. **The first repair.** The conventions articles, and above all the one line that offers the forbidden form as an example of a legal low mark.
8. **The gate.** One regex, an allow-list, and a non-fatal report from the hook `build.py` already calls.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\partial$ | the differential operator, written without a low mark whenever it differentiates a field against a coordinate |
| $\frac{\partial X}{\partial r_{\imath}}$ | the derivative of $X$ against the material coordinate the direction $\imath$ names, $r'_{t}$ or $r_{x},r_{y},r_{z}$; the slashed $\partial X/\partial r_{\imath}$ is the same object in prose |
| $\frac{\partial^{2}X}{\partial {r'_{t}}^{2}}$ | the second derivative; the power stands on the fraction's denominator, never on the $\partial$ |
| $\sum_{\imath}\varepsilon_{\imath}$ | the sum over the four directions with its set named and the plain weight carried; the weight is what the compact form hides |
| $\partial_{n}$ | the chain boundary, $C_n\to C_{n-1}$: the degree in the slot, legal by the exemption |
| $\partial_{\mathrm{nil}}$ | the derivation of the dual numbers, named by its sector: legal by the same exemption |
| $\Box_{\Phi}$, $\Delta_{\Phi}$ | the d'Alembertian $\Delta_{\Phi}-\frac{\partial^{2}}{\partial {r'_{t}}^{2}}$ and the spatial Laplacian; the weighted sum of four second derivatives is $-\Box_{\Phi}$ |
| $\varepsilon_{\mathrm{sgn}}$ | the plain weight $(1,-1,-1,-1)$, a sign vector of the product that rides on a contraction |
| $r$ | the point the fields are read at, four material lengths; $x$ names one space coordinate and never the point |

## Further Reading

- [Operator and Calculus Conventions](../../articles_physics/operator-and-calculus-conventions.html), where the rule is stated and where two of its own tables break it.
- [Index and Notation Conventions](../../articles_physics/index-and-notation-conventions.html), whose list of low marks contains the defect.
- [Frame and Metric Conventions](../../articles_physics/frame-and-metric-conventions.html), for the unit metric that makes a raised index impossible and the weight a sign vector.
- [The Complete Action of the Primordial Model](../../articles_physics/the-complete-action-of-the-primordial-model-the-integral-of-the-density.html), the worked example of the repair, where the d'Alembertian sentence had to change.
- [The Complete Action of the Standard Model](../../articles_physics/the-complete-action-of-the-standard-model-the-integral-of-the-density.html), the same repair on the broken-phase side.
- [Audit: The SI Base Dimensions](audit-SI.html), the audit that this note follows in form: one rule, one scan, one worklist.
