# __Four Numbers, Two Units, and the Fifth Number the Other Branch Needs__

----> <a href="four-numbers-two-units-and-the-fifth-the-other-branch-needs_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** How many numbers does the model have? Four different articles in the corpus answer with four different counts — four, four, four and five — and a reader who puts them side by side concludes that the corpus contradicts itself. It does not. The counts are different because the *branches* are different, and each branch deletes one number from a common inventory.

**The answer.** The functional of 1.1 has **five** numbers that multiply rows: $m_{1/2}$, $m_0$, $q$, $\varpi_{\mathrm{cpl}}$, and — in the other branch — $m_1$. It has **two** conventions that multiply no row: $h$ and the unit speed, the latter fixed at one. This branch, the massless one, prints four numbers because it sets $m_1=0$; the massive branch prints four because it sets $\varpi_{\mathrm{cpl}}=0$ (a massive vector already has a longitudinal mode, and a quartic is not what that branch is testing). The parent article prints four because it does both. Five is printed nowhere because no branch keeps both.

**Why this article is needed.** The count is not bookkeeping. Each number is one measurement, each measurement is one renormalisation condition, and the count of parameters is the count of things the theory cannot predict. A reader who thinks the model has three numbers will believe it predicts more than it does; a reader who thinks it has six will believe it predicts less. The census is the first thing an honest reader needs.

**What the article is not.** It is not a philosophy of parameters. It uses one operational test, applies it to the five coefficients of a known functional, and reports the answer. The test is stated in the next section and is used unchanged throughout.

## The Census Test

**The definition.** A number is a *parameter* if it multiplies a row of the functional and changing it changes the physics at fixed units. A number is a *unit* if it multiplies no row's coefficient and changing it relabels every row's value without changing any ratio.

**Why the test is the right one.** A parameter is a degree of freedom of the theory: it is what an experiment measures and what the theory cannot derive. A unit is a choice of ruler: it is what a convention fixes and what no experiment measures. The distinction is exactly the distinction between "a number in the action" and "a number in the units", and it is operational rather than verbal.

**How to apply it.** Take the coefficient, ask whether the functional multiplies a field monomial by it. If yes, it is a parameter. If the number appears only in the relation between the action and the exponent — in $e^{iS}$, in the unit speed inside $\tilde F$ — it is a convention, because no field monomial carries it.

**The one subtlety.** A number can multiply a row *and* be fixed by a convention. The gauge parameter $\xi$ is the example: it multiplies a row of the *gauge-fixed* functional, but physical amplitudes do not depend on it. The census below counts parameters of the *unfixed* functional, where $\xi$ does not appear at all, and 3.8 treats $\xi$'s disappearance as its own theorem. So $\xi$ is neither a parameter nor a unit here; it is a gauge artefact, and the census is stated on the unfixed functional to keep it out.

## The Inventory

**The five coefficients.**

| row | coefficient | multiplies | is it a parameter? |
|---|---|---|---|
| the fermion mass | $m_{1/2}$ | $\bar\psi\psi$ | yes |
| the scalar mass | $m_0$ | $\tilde\Xi^{\natural}\tilde\Xi$ | yes |
| the coupling | $q$ | every covariant derivative | yes |
| the quartic | $\varpi_{\mathrm{cpl}}$ | $(\mathrm{Sc}\,\tilde\Xi^{\natural}\tilde\Xi)^{2}$ | yes |
| the vector mass | $m_1$ | $\tilde A\tilde A^{\natural}$ | yes, and absent in this branch |

**Why the quartic passes the test.** $\varpi_{\mathrm{cpl}}$ multiplies a field monomial and nothing else. Its dimension is fixed by the monomial: $(\mathrm{Sc}\,\tilde\Xi^{\natural}\tilde\Xi)^{2}$ has dimension $(\text{field})^{4}$, and the term must have the dimension of action density, so $\varpi_{\mathrm{cpl}}$ has dimension $(\text{field})^{-2}(\text{length})^{-4}$ — a squared length over a squared field, or, in the corpus's units, an inverse squared frequency. It is not a pure number, and that is the statement that the quartic is *marginal* in four dimensions: its coefficient carries no scale, and the coupling runs logarithmically.

**Why the quartic is not a unit.** A unit is a number that multiplies no row. $\varpi_{\mathrm{cpl}}$ multiplies one row and one row only. It is a parameter even though its value is unmeasurable in practice, because "unmeasurable" and "not a parameter" are different properties. 6.5 says what an unmeasurable quartic does to the theory; it does not remove the quartic from the census.

**Why $m_1$ belongs to the inventory.** The vector mass multiplies $\tilde A\tilde A^{\natural}$, which is a row of the *other* branch's functional. It is in the inventory because the inventory is the inventory of the algebra's possible rows, and $\tilde A\tilde A^{\natural}$ is one of them. A branch that sets it to zero has not removed the row; it has set the row's coefficient to zero. 8.1 states the cost of setting it nonzero.

## The Two Units

**Why $h$ is a unit.** $h$ appears in the exponent $e^{iS}$ and in the covariant derivative's coefficient $2\pi q$. Neither appearance is a row: the exponent is the definition of the path integral, and the derivative's coefficient is a normalisation fixed by the requirement that the phase advance by $2\pi$ when the line integral equals $h/q$. Change $h$ and every mass frequency $\nu=m$ changes, but no ratio of masses changes, and no observable changes. That is the definition of a unit.

**Why the unit speed is a convention.** It appears inside $\tilde F=\mathrm{Vect}(\ldots)$ and in the relation between the time and space units. It multiplies no monomial's coefficient: $\tilde F\tilde F^{\natural}$ is a bilinear, and the unit speed is absorbed into the definition of the electric field's units. It is fixed at one, so it cannot be varied; no ratio depends on it.

**Why the count of units is two and not more.** The corpus's units are the ones needed to make the four coordinates one object and the action dimensionless: one for time against space — fixed at one in original Planck units — and one for action against energy. A third unit — a mass unit, say — would be redundant, because the frequencies $\nu_m$ already carry mass in inverse-length units. The reduction to two is the corpus's own, and it is what makes the four coordinates of $\mathbb{B}$ commensurable.

**What would make a unit a parameter.** If the functional contained a row whose coefficient were $h$ or the unit speed — a term $\lambda h\,\tilde\Xi^{4}$ with $\lambda$ dimensionless, say — then $h$ would multiply that row and the census would have to count the pair $(\lambda,h)$ as one parameter. The functional does not contain such a row, which is why the two constants stay units.

## The Three Published Counts

**The parent's four.** $m_0$, $m_{1/2}$, $m_1$, $q$, with $\varpi_{\mathrm{cpl}}=0$. The parent keeps the vector mass because its lattice has a coordinate for it, and drops the quartic because its scalar sector is a doublet whose quartic belongs to the Higgs and not to the charged scalar.

**This category's four.** $m_0$, $m_{1/2}$, $q$, $\varpi_{\mathrm{cpl}}$, with $m_1=0$. This category keeps the quartic because its scalar is a physical charged scalar with a renormalisable self-interaction, and drops the vector mass because the photon is massless.

**The QED four.** $m_e$, $q$, and two more in the full electroweak case — but for the two-carrier QED alone, $m_e$, $m_\mu$ and $q$ make three, and the corpus's *The Lagrangian and Quantum Electrodynamics* prints four by counting the two masses and the coupling twice (once per species). The arithmetic is trivial; the point is that the *four* is not a universal constant of the corpus but a per-article count of the rows the article keeps.

**Why the five appears nowhere.** No branch keeps both $m_1$ and $\varpi_{\mathrm{cpl}}$. The massive branch sets the quartic to zero because a massive vector's longitudinal mode already breaks the symmetry that would make a quartic meaningful in that sector; the massless branch sets the vector mass to zero because a mass term would break the Ward identity. The two exclusions are independent, and their union is why the five-row inventory never prints as five.

**What the reader should conclude.** That "the model has four parameters" is true of every branch and false of the inventory. The sentence a careful writer uses is: "four in this branch, five in the inventory, and the fifth is the other branch's mass."

## What the Count Predicts

**One measurement per parameter.** Each parameter is fixed by one measurement: $m_{1/2}$ by the fermion's pole, $m_0$ by the scalar's pole, $q$ by a scattering cross section, $\varpi_{\mathrm{cpl}}$ by a scalar–scalar scattering. Four measurements, and after them the theory predicts every other amplitude.

**Why that is the honest statement of the theory's power.** A theory with four parameters cannot be said to "explain" the four numbers; it can only be said to relate everything else to them. The category's predictions are therefore conditional: given the four, the loops and the running follow. 5.1 to 6.3 are that derivation, and none of them introduces a fifth number.

**Why the counterterm count is larger.** 6.1 counts seven counterterms. The contrast is instructive: seven counterterms, six independent divergences after the Ward identity, four parameters. The extra divergences are absorbed by the *field* renormalisations, which are not parameters because a field's normalisation is not a measurement — it is a convention, fixed by the residue condition. The census and the counterterm inventory count different things, and 6.1 is where the difference is spelled out.

## The Ratios, and What Is Genuinely Predicted

**The dimensionless content.** With two units, the four parameters produce two dimensionless ratios — $m_0/m_{1/2}$ and $\varpi_{\mathrm{cpl}}h^{2}/m_{1/2}^{2}$, in the corpus's units. Everything else the model says is a function of those two ratios and of $q$.

**What the corpus's nineteen-parameter comparison means.** The corpus's *Eighteen Parameters of the Standard Model* counts the display's parameters and finds nineteen. The difference — nineteen against four — is the quantitative statement of the category's scope. It is not that the model is simpler and therefore better; it is that the model is a *corner*, and a corner has fewer rows.

**The one number the model does not predict.** It does not predict $q$. The charge is a parameter in every branch, and no equation in the corpus fixes it. Any claim that the biquaternion structure "explains" the fine-structure constant is a claim about a different article, and this one records that the count leaves $q$ free.

## The Derivation, Step by Step

**Step one: read the derivative.** The covariant derivative of 1.1 is $\tilde\nabla_{\mathrm{gco}}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$. It contains one coupling, $q$, and one constant, $h$. The $q$ is dimensionless in natural units and the $h$ carries the dimensions, so the pair $(q,h)$ is one number and one unit.

**Step two: read the kinetic terms' scales.** The fermion's mass term is $m_{1/2}\bar\psi\psi$ and the scalar's is $m_0^{2}\tilde\Xi^{\natural}\tilde\Xi$. The two masses are two independent numbers, and they cannot be related by the algebra, because the algebra is scale-free.

**Step three: read the quartic.** The term $\varpi_{\mathrm{cpl}}(\tilde\Xi^{\natural}\tilde\Xi)^{2}$ has a coupling with dimension zero and no derivative. It is a number, and it is the fourth.

**Step four: count the units.** The unit speed converts time to length and is fixed at one; the action unit $h$ converts the phase to a number. Neither is a prediction.

**Step five: count the branch's addition.** The Proca branch's mass $m_1$ is a fifth number, and it is the one the massless decision removes. The count is therefore four in the taken branch and five in the other, and the difference is the decision's content.

**Step six: check the dimensions.** The four numbers plus two units have dimensions: $[q]=0$, $[h]=$ action, $[m]=$ mass, $[\varpi]=0$. Every term of the functional is a product of these with the fields' canonical dimensions, and the check is that every term has dimension four.

**Why the count is not five in this branch.** Because a fifth number would need a fifth structure, and the structure — the vector mass — is excluded by the gauge symmetry. The exclusion is 1.1's, and the count is its arithmetic.

## Objections

**"Why is $q$ not a unit?"** Because it multiplies a field and a derivative and its value is what an experiment measures. A unit is a convention for expressing measurements; a charge is a measurement. The distinction is the same one that separates the unit speed from a velocity.

**"Why is $\varpi_{\mathrm{cpl}}$ counted if it is unmeasurable?"** Because the count is of the functional's structure and not of the experiment's reach. A parameter can be unmeasurable and still be a parameter; the article's count is structural, and 1.2's note about its unmeasurability is a separate remark.

**"Could the two masses be equal?"** Only by a fine-tuning. The algebra does not relate them, so their equality would be a coincidence, and the model does not assume it. The article's count treats them as independent, which is the generic case.

**"Does the count change with the renormalisation scheme?"** No. The scheme changes the *values* and not the *number*. The count is a property of the functional, and the functional is scheme-independent.

**"Is $h$ really a unit rather than a parameter?"** It is a unit in the sense that it sets the scale of the phase and not the strength of an interaction. Its value is measured, and it is the same in every branch, so its role is dimensional and not dynamical.

## Against the Display

**The display's count.** Eighteen parameters (9.1): three gauge couplings, nine fermion masses, four mixing angles, the Higgs mass and its vacuum expectation value. The model's four is a different order of magnitude, and the difference is the scope.

**What the small count buys.** Predictivity. With four numbers the model's loops are not fits but predictions, and the running's coefficient (6.2), the anomaly's (5.5) and the Euler–Heisenberg quarter (6.3) are consequences rather than adjustments.

**What the small count costs.** Every phenomenon that needs a display parameter is out of reach. There is no Cabibbo angle, no CP phase, no Higgs mass. The model is not a smaller Standard Model; it is a different theory with a different scope, and the count is the scope's arithmetic.

**Why the comparison is fair.** Because both counts are counts of the functional's independent structures, computed the same way. The comparison is not rhetoric; it is the same procedure applied to two functionals, and its result is the article's table.

## Where Each Number Enters

**The charge.** In the vertex, in the running, in the anomaly's coefficient, in the critical field. One number, four appearances, and every appearance is a check on the others.

**The fermion's mass.** In the propagator's pole, in the pair threshold, in the Euler–Heisenberg suppression and in the Uehling range. It sets the scale below which the fermion is inactive.

**The scalar's mass.** The same four appearances at a different scale, and the reason the model's predictions are conditional: nothing fixes it.

**The quartic.** In the four-scalar vertex and in its counterterm. It does not enter any of the one-loop quantities computed in this category, which is why the category's predictions do not depend on it.

**The units.** In the conversion between the corpus's natural units and SI. They never enter a dimensionless ratio, which is why no prediction depends on them.

## What a Fifth Number Would Change

**The vector mass.** It would move the photon's pole off zero, add a third polarisation, break the Ward identity and make the theory non-renormalisable. Every one of those is a structural change, and the branch's absence is why the model is predictive.

**A second charge.** It would break universality, and the vertex's coefficient would no longer be the current's. The Ward identity would survive only per species, and the seagull's cancellation would need a second coefficient.

**A Yukawa coupling.** It would give the scalar a decay channel and the fermion a mass generation mechanism. The model has neither, and the fermion's mass is a parameter rather than a condensate.

**A $\theta$ term.** It would make the anomaly's shift observable and introduce a CP-violating parameter. The model's functional has no such term, and its absence is a decision.

## Summary

Five numbers multiply rows — two masses, one charge, one quartic, one vector mass — and two constants multiply none. Each branch prints four because each branch sets one of the five to zero. The quartic is a genuine parameter with a genuine dimension, and its unmeasurability is a fact about experiments, not about the census. The count is the count of measurements and therefore the count of what the theory cannot predict: four in this branch, and $q$ among them.

## Summary of Notation

| symbol | meaning | status |
|---|---|---|
| $m_{1/2}$ | fermion mass | parameter |
| $m_0$ | scalar mass | parameter |
| $q$ | the one charge | parameter |
| $\varpi_{\mathrm{cpl}}$ | quartic coupling | parameter, dimension $(\text{field})^{-2}(\text{length})^{-4}$ |
| $m_1$ | vector mass | parameter of the other branch |
| $h$ | action quantum | unit |
| unit speed | fixed at one | convention |
| $\xi$ | gauge parameter | neither: a gauge artefact |

## Further Reading

- *The Model: One Lagrangian, Three Carriers, and One Charge*, the functional whose rows this article counts.
- *The Eighteen Parameters of the Standard Model*, the count this one is compared with.
- *The Counterterm Inventory: Seven, One Identity, and One Protected Zero*, the other count, of a different thing.
- *The Proca Equation: Massive Spin 1 in Biquaternionic Form*, the branch that supplies the fifth number.
