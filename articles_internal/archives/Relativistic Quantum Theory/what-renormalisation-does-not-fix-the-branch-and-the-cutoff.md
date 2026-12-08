# __What Renormalisation Does Not Fix: the Branch and the Cutoff__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="what-renormalisation-does-not-fix-the-branch-and-the-cutoff_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Renormalisation fixes the divergences and the running, and fixes **neither** the Landau pole, **nor** the quartic's triviality, **nor** the massive branch's non-renormalisability. The three are the model's limits, and the article states them as limits rather than as defects.

**Why the list is an article.** Because a reader who has just seen seven counterterms and a running coefficient may conclude that the model is "fully renormalised and therefore complete". It is neither. The counterterms make the amplitudes finite; they do not make the theory exist at all scales, and the three limits are where the existence fails.

**Why the three are different in kind.** The Landau pole is a *coupling* limit, and it is a statement about the running's reciprocal solution. The quartic's triviality is a *vacuum* limit, and it is a statement about the potential's stability. The massive branch is a *structural* limit, and it is a statement about which terms the functional can absorb. The three fail differently and the article keeps them apart.

**What the article does not do.** It does not compute the two-loop running and it does not prove triviality beyond the one-loop argument. It states the three limits, computes the Landau pole's scale, and says what each limit means.

**Standing.** The running of 6.2, the counterterms of 6.1, and the branch of 8.1.

## The Landau Pole

**The origin.** The one-loop solution of 6.2 is $q^{2}(\mu)=q^{2}(\mu_0)/[1-bq^{2}(\mu_0)\ln(\mu/\mu_0)/8\pi^{2}]$. The denominator vanishes at

$$
\mu_L=\mu_0\exp\Bigl(\frac{8\pi^{2}}{b\,q^{2}(\mu_0)}\Bigr).
$$

**The scale.** With $b=\tfrac53$ and $q^{2}/4\pi\approx1/137$ at the electron's mass, $\mu_L\sim3.3\times10^{20}$. The number is enormous and finite, and the article states both.

**Why the pole is not a physical prediction.** Because the one-loop solution is an approximation, and the pole's position is outside the approximation's validity. The pole's *existence* is robust — every non-asymptotically-free theory has one — and its *position* is not.

**Why the pole is nevertheless a limit.** Because the model cannot be extended past $\mu_L$ without new physics. The statement is not "the theory predicts a disaster at $3.3\times10^{20}$"; it is "the theory is an effective theory below a scale, and the scale is computable". The two statements are different, and the second is the honest one.

**What would remove the pole.** Asymptotic freedom, which the model does not have. A larger group with a negative coefficient would do it; the model's $U(1)$ has a positive one (6.2). So the pole is a consequence of the abelian move, and 1.1's absences are its cause.

## The Quartic's Triviality

**The statement.** The quartic's beta function is positive, $\beta(\varpi)>0$, so a nonzero quartic at one scale requires a Landau pole of its own, and the only consistent continuum theory has $\varpi=0$.

**Why the statement is called triviality.** Because the only non-trivial continuum limit is the free one. A theory with a nonzero quartic cannot be extended to arbitrarily short distances without the coupling diverging, and the divergence means the theory is an effective theory.

**What the model does with it.** It treats $\varpi_{\mathrm{cpl}}$ as an effective coupling (1.2). The treatment is the standard one, and the article's job is to say that the model does not escape it.

**Why the quartic is not the article's main worry.** Because $\varpi_{\mathrm{cpl}}$ is unmeasurable in practice. The triviality is a statement about the model's ultraviolet completion, and the completion is unknown. The article records the statement and does not pretend to resolve it.

**What the triviality shares with the Landau pole.** Both are the statement that a positive beta function's reciprocal solution cannot be extended. The quartic's and the charge's are the same phenomenon with different couplings, and the article's pairing is the statement of that.

## The Massive Branch

**The statement.** With $m_1\neq0$, the longitudinal part of the photon's propagator survives, the theory is not renormalisable, and no counterterm of 6.1's list absorbs the divergence.

**Why the longitudinal part survives.** Because the Ward identity fails (5.1). The massive Proca field's current is not conserved, so $k_\mu\Pi^{\mu\nu}\neq0$, and the longitudinal divergence is not transverse.

**Why no counterterm absorbs it.** Because the only local term with the right structure is a mass term, and the mass term is already in the functional. The divergence is proportional to $m_1^{2}k^{\mu}k^{\nu}/k^{2}$, which is non-local, and no local counterterm can cancel a non-local divergence.

**What the branch would need.** A Higgs mechanism, which the model does not have (1.1's absences). The mechanism would give the longitudinal mode a mass and restore the Ward identity in the broken phase. Without it, the branch is not a consistent quantum theory.

**Why the branch is nevertheless in the menu.** Because it is the model's *other* possibility, and 1.1's decision to exclude it is a decision that needs its alternative stated. The article's placement in "The Branch Not Taken" is the statement that the exclusion is a choice with a cost, and the cost is non-renormalisability.

## What Renormalisation Does Fix

**The divergences.** All seven, by the seven counterterms (6.1).

**The running.** The one-loop coefficient and the thresholds (6.2).

**The finite parts, given a scheme.** The scheme is the choice, and the choice fixes the finite parts.

**The predictions, given the parameters.** The loops, the effective action, the potential and the anomaly are all computable, and their coefficients are the model's predictions.

**What it does not fix, restated.** The existence of the theory at all scales, the quartic's continuum limit, and the massive branch's consistency. The three are the model's boundaries, and the article's four-item list of fixes is the model's interior.

## The Three Limits in One Table

**The table.**

| limit | what fails | what would fix it | where it comes from |
|---|---|---|---|
| the Landau pole | the coupling's continuation | asymptotic freedom | the abelian move |
| the quartic's triviality | the continuum limit | a non-trivial UV fixed point | the quartic's positive beta function |
| the massive branch | renormalisability | a Higgs mechanism | the massless decision |

**Why the table is the article's summary.** Because each row is a limit, a fix, and a cause. The causes are all in 1.1's absences, and the fixes are all in the display. So the model's limits are the *price* of its scope, and the price is stated in one table.

**What the table does not say.** It does not say the model is wrong. It says the model is an effective theory with three boundaries, and a theory with boundaries is a normal theory. The Standard Model has the same boundaries in the same places, and the model's are its own because its scope is its own.

**What a reader should do with the table.** Use it to place any claim. A claim that the model "predicts" something beyond the Landau pole is a claim outside the table's first row; a claim that the model "explains" the quartic's value is a claim outside the second; a claim that the massive branch "works" is a claim outside the third. The table is the check.

## The Landau Pole, Computed

**The scale's formula.** From 6.2's solution, $\mu_L=\mu_0\exp(8\pi^{2}/(bq^{2}(\mu_0)))$. With $b=\tfrac53$ and $\alpha(\mu_0)=1/137$, the exponent is $8\pi^{2}/(\tfrac53\cdot4\pi/137)=8\pi\cdot137\cdot3/(20)\approx517$, so $\mu_L\sim e^{517}\mu_0$.

**The number.** $e^{517}$ is about $10^{224}$, so with $\mu_0$ the electron's mass the pole is at $10^{224}$ times that, which is far beyond any scale of interest. The number is enormous and the exponent is the reason: the one-loop running is logarithmic, so a large exponent is needed for the coupling to reach its pole.

**The two-loop correction.** At two loops the coefficient changes and the pole's position moves, but not its existence. The existence is a property of the positive beta function's sign, and the sign is one-loop-exact for a non-asymptotically-free theory.

**The effective-theory reading.** Below $\mu_L$ the model is a consistent effective theory; above it, the coupling's reciprocal solution fails and new physics must intervene. The reading is the standard one, and the article's statement is that the model's $\mu_L$ is computable and enormous.

**The comparison with QED.** QED has the same pole at a similar scale, and the model's is lower by the ratio of the coefficients' logarithms. The pole is not a defect of the model; it is a feature of every $U(1)$ theory, and the article's honesty is to say so.

**What the pole does not mean.** It does not mean the model predicts a disaster. The Landau pole is a statement about the *perturbative* solution's range, and the theory's non-perturbative completion may be perfectly consistent. The article states the perturbative limit and does not claim more.

## Triviality, Written Out

**The one-loop beta function.** For a single real scalar with quartic $\lambda$, $\beta(\lambda)=3\lambda^{2}/(16\pi^{2})+\cdots$, positive. For the model's complex scalar the coefficient differs by a factor but the sign is the same.

**The solution's pole.** $\lambda(\mu)=\lambda(\mu_0)/[1-3\lambda(\mu_0)\ln(\mu/\mu_0)/(16\pi^{2})]$, which diverges at a Landau pole of its own.

**The triviality statement.** A nonzero $\lambda$ at one scale requires a pole at another, so the only theory that extends to arbitrarily short distances is $\lambda=0$. That is the statement that the continuum limit is free.

**The lattice's confirmation.** Lattice calculations of the Higgs sector find an upper bound on the Higgs mass from triviality, and the bound is the statement's numerical face. The model's quartic has the same structure, and the bound's existence is the same.

**What the model does.** It treats the quartic as an effective coupling. The treatment is the standard one, and the article's job is to say that the model does not escape the standard limitation.

**Why the quartic's triviality is less pressing than the charge's pole.** Because the quartic's coupling is unmeasurable and its effects are small. The charge's pole is at a scale where the model's predictions would fail; the quartic's is at a scale where the model has nothing to say.

## The Massive Branch's Failure, Written Out

**The Proca propagator.** $-i(g^{\mu\nu}-k^{\mu}k^{\nu}/m_1^{2})/(k^{2}-m_1^{2})$, whose longitudinal piece is $k^{\mu}k^{\nu}/(m_1^{2}k^{2})$. The piece is non-local in the massless limit, and its $1/m_1^{2}$ is the statement that the longitudinal mode's couplings do not decouple.

**The one-loop divergence.** The longitudinal part of the vacuum polarisation is proportional to $m_1^{2}k^{\mu}k^{\nu}/k^{2}$, which is not a polynomial in $k$. No local counterterm can cancel a non-polynomial divergence, and the theory is not renormalisable.

**The power counting.** The Proca propagator's longitudinal piece scales as $k^{0}$ at large $k$ rather than $k^{-2}$, so the loops' divergences are worse by powers. The theory's degree of divergence grows with the loop order, and the counterterm list does not close.

**The Higgs comparison.** With a Higgs mechanism the longitudinal mode is the Goldstone's, the gauge is restored in the broken phase, and the Ward identity returns. The mechanism's absence is the branch's failure, and 8.1's article is the branch's classical statement.

**The branch's value.** It is the model's *other* possibility, and the article's placement in "The Branch Not Taken" is the statement that the massless decision is a decision. A decision without its alternative is a prejudice, and the branch is the alternative's statement.

**What the branch would predict if it worked.** A third polarisation, a modified Coulomb potential and a different running. The predictions are computable in the classical theory, and their quantum version is not, and the article's table records the difference.

## The Three Limits in One Paragraph

**The unity.** Each limit is a coupling's or a parameter's value at which the model's description fails: the charge's at $\mu_L$, the quartic's at its pole, the vector mass's at any nonzero value. The three are different in kind and the same in form — a value at which a description stops — and the article's table is their map.

**The cause.** All three come from 1.1's absences: the abelian move gives the positive beta function, the single-species move gives the quartic's isolation, and the massless decision gives the branch's exclusion. The limits are the absences' shadows, and the shadows are the price of the scope.

**The remedy.** Each limit's remedy is a structure the display has: asymptotic freedom from a non-abelian group, a UV fixed point from a different matter content, a Higgs from a scalar sector with a potential. The remedies are the display's, and the model's limits are the display's structures' absence.

## Summary

Renormalisation fixes the divergences, the running, the finite parts and the predictions. It does not fix the Landau pole, the quartic's triviality, or the massive branch's consistency. The three limits come from the three absences, and the fixes would come from the display. The model is an effective theory with three boundaries, and the article's table is the map of them.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mu_L$ | the Landau pole's scale |
| $\beta(\varpi)$ | the quartic's beta function |
| $m_1$ | the vector mass of the other branch |
| $\varpi_{\mathrm{cpl}}$ | the quartic coupling |

## Further Reading

- *The Running of the Charge and the Two Thresholds*, the solution whose pole this article locates.
- *The Counterterm Inventory: Seven, One Identity, and One Protected Zero*, what renormalisation does fix.
- *The Proca Equation: Massive Spin 1 in Biquaternionic Form*, the branch this article's third row names.
- *The Model: One Lagrangian, Three Carriers, and One Charge*, the absences that cause the three limits.
