# __The Nielsen Identity and the Gauge Dependence of the Effective Action of the Standard Model__

----> <a href="../articles_physics_simplified/the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** $\Gamma$ is gauge-dependent. At the broken vacuum the gauge dependence has four parameters to depend on, and the minimum it locates is the vacuum. Why is the vacuum's *value* not gauge-dependent, and what is?

**The answer.**

$$
\boxed{\;\zeta\frac{\partial\Gamma}{\partial\zeta}=\mathcal{F}[\phi_{c}]\,\frac{\delta\Gamma}{\delta\phi_{c}},
\qquad\text{so}\qquad
\frac{d\,\Gamma|_{\mathrm{stat}}}{d\zeta}=0\ \text{ while }\ \frac{d\,\phi_{c}|_{\mathrm{stat}}}{d\zeta}\neq0;\;}
$$

the value at the stationary point is gauge-independent and the location is not.

**Three statements.** The identity is a Ward identity of the gauge-fixed functional: the derivative with respect to the gauge parameter is proportional to the equation of motion, with a coefficient that is a functional of the classical field. At a stationary point the right side vanishes, so the effective potential's value at its minimum is invariant while the field value at which it is attained moves. And the physical parameters do not inherit the dependence because they are read from observables — poles and residues and cross sections — and not from the potential's coefficients; the cost is that the only gauge-invariant reading of the potential is its value at the minimum.

**The scope.** Below $M_{\mathrm{VR}}$, at the broken vacuum, one loop and the leading tower term, in the $R_{\xi}$ class with four parameters $\zeta_{W},\zeta_{Z},\zeta_{A},\zeta_{g}$ or one common $\zeta$.

**Position.** The fifth and last article of the chain, after [the subtraction](the-subtraction-and-the-nineteen-parameters-what-the-counterterms-do-not-add.html). The background-field resolution is [the background-field article](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html)'s, and the fixing is [Fixing the Representative](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html)'s.

## Why $\Gamma$ Is Gauge-Dependent

**The argument in one paragraph.** $\Gamma$ is the Legendre transform of $W$, and $W$ is computed with a fixed action — the density plus the fixing plus the ghosts. The fixing is not gauge-invariant, so the fixed action is not, so $W$ depends on the fixing's parameter, so $\Gamma$ does. The dependence is not a mistake: it is what makes the integral defined.

**Why the dependence cannot simply cancel.** In an amplitude it does cancel, between the longitudinal vector, the Goldstone and the ghost. In $\Gamma$ the cancellation is incomplete because $\Gamma$ is a functional of the classical field and not an on-shell object: off the stationary point the three contributions do not cancel, and their sum is the $\zeta$-dependence.

**Why the broken phase is the hard case.** A theory with one gauge parameter has a one-dimensional family of gauges and the identity can be checked by hand. This phase has four — the strong sector's one, and three for the electroweak factor when the neutral mixing is given its own parameter rather than shared with $\mathrm{SU}(2)$ — and a computation that varies one while holding the others fixed is varying along a curve in a four-dimensional space. The identity holds along each direction, and the directions do not commute in their effect on $\Gamma$: which is why a one-parameter check is a check of one line and not of the space.

## The Identity, and What It Is

**The form.** For a gauge-fixed functional with a parameter $\zeta$ and a condition $G_{a}$,

$$
\zeta\frac{\partial\Gamma}{\partial\zeta}
=\mathcal{F}[\phi_{c}]\,\frac{\delta\Gamma}{\delta\phi_{c}},
$$

where $\mathcal{F}$ is the variation of the gauge-fixing and ghost sector under the parameter's change, contracted with the field's variation. The right side is proportional to the classical equation of motion, which is the whole content: **the gauge dependence is confined to the directions in which the action is not stationary.**

**Why this is a Ward identity and not a new theorem.** It follows from the same source as the Slavnov–Taylor identity — the invariance of the measure under a change of the gauge-fixing functional — with the parameter's derivative as the variation. [The Schwinger–Dyson article](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html) supplies the general identity; the Nielsen form is its derivative with respect to $\zeta$.

**What the identity says at the stationary point.** If $\delta\Gamma/\delta\phi_{c}=0$ then $\partial\Gamma/\partial\zeta=0$ *along the solution*, and the derivative of the value is the value of the derivative: the potential's depth at its minimum does not depend on the gauge. That is the theorem the article exists for.

**What it does not say.** It does not say that $\Gamma$ is gauge-independent. It does not say that the location is gauge-independent — the total derivative of the location is not zero, because the equation $\delta\Gamma/\delta\phi_{c}=0$ depends on $\zeta$ through $\Gamma$'s second derivative. And it does not say that a truncated $\Gamma$ satisfies it: a truncation that drops a term which is not proportional to the equation of motion breaks the identity at the truncation order.

**The immediate corollary, and its cost.** The minimum's location — the number a reader calls $v$ — is gauge-dependent, and the curvature at the minimum is too. So a computation of $v$ or of $m_{h}$ from a truncated potential inherits the gauge dependence at the truncation order, and the dependence is a diagnostic: a result that moves when $\zeta$ moves by an amount larger than the truncation error is a result the truncation does not support.

## The Four Parameters

**Why there are four and not one.** The fixing of the full group has one parameter per simple or Abelian factor, and the electroweak factor's mixing means the neutral sector can be given its own. The corpus's apparatus article counts four gauge parameters or one common $\zeta$; the difference is whether one varies along the diagonal of a four-dimensional space or along a general direction.

**Three statements about the four.**

- **The identity holds in each direction.** Varying $\zeta_{W}$ with the other three fixed gives the identity with $\mathcal{F}$ the $W$ sector's.
- **A common $\zeta$ is a curve, not a point.** The one-parameter family that the corpus writes is the diagonal; a general variation is a path in four dimensions, and the identity along the diagonal is the diagonal's.
- **The strong sector's parameter is separate.** $\zeta_{g}$ does not enter the electroweak identity, because the QCD fixing is independent of the electroweak one. A computation that varies a common $\zeta$ varies both, and its $\zeta$-dependence is the sum of two independent dependencies.

**What the four do to the determinants.** The Goldstone and ghost masses are $\zeta M^{2}$, one $\zeta$ per factor; the vector propagators' longitudinal parts carry the same $\zeta$; and the physical scalar's mass carries none. So the $\zeta$-dependence of $V_{\mathrm{eff}}$ is a sum of terms, one per factor, each proportional to the corresponding equation of motion.

## The Value against the Location

**The theorem, restated with its objects.** Write $V_{\mathrm{eff}}(\phi_{c};\zeta)$ for the potential and $\phi_{*}(\zeta)$ for its minimum. Then

$$
\frac{d}{d\zeta}V_{\mathrm{eff}}\bigl(\phi_{*}(\zeta);\zeta\bigr)
=\frac{\partial V_{\mathrm{eff}}}{\partial\zeta}\Big|_{\phi_{*}}
+\frac{\partial V_{\mathrm{eff}}}{\partial\phi_{c}}\Big|_{\phi_{*}}\frac{d\phi_{*}}{d\zeta}
=0+0,
$$

the first term by the identity and the second by stationarity. The value is invariant and the location is not, and the second zero is the one that makes the first visible.

**Three consequences, in the order a computation meets them.**

- **The vacuum energy is a physical number.** A cosmological-constant computation in this phase must produce a gauge-independent number, and the identity is the reason it can: the depth of the minimum is invariant even though the potential is not.
- **The order parameter is not.** $v$ is $\phi_{*}$, and a computation that reports $v$ from a truncated potential must report the $\zeta$ at which it was computed and the size of the $\zeta$-variation as an error bar.
- **The curvature inherits the location's dependence.** $m_{h}^{2}=V_{\mathrm{eff}}''(\phi_{*})$ is a second derivative at a moving point, and its gauge dependence is the location's plus the second derivative's. The pole mass is not: it is read from the propagator, which is where the physical mass lives.

**Why the pair is not a paradox.** A function can have a stationary value that does not move while the point where it is stationary does: the family $V(\phi;\zeta)=\tfrac12(\phi-\zeta)^{2}$ has value zero at every $\zeta$ and location $\zeta$. The gauge-dependent potential is the same phenomenon with a physical meaning attached to the value and none to the location.

## The Identity's Mechanism at One Loop

**Why the identity holds, seen from the potential.** At one loop $V_{\mathrm{eff}}$ is a sum over the spectrum's masses, and of the five types only three depend on $\zeta$: the Goldstone's and the ghost's masses are $\zeta M^{2}$, and the vector's longitudinal part carries the same $\zeta$. So

$$
\frac{\partial V_{1}}{\partial\zeta}
=\sum_{\imath\in\{\xi,c,W_{L}\}} n_{i}\,\frac{\partial m_{i}^{2}}{\partial\zeta}\,\frac{m_{i}^{2}}{32\pi^{2}}\Bigl(\ln\frac{m_{i}^{2}}{\mu^{2}}-1\Bigr),
\qquad
\frac{\partial m_{\xi}^{2}}{\partial\zeta}=\frac{\partial m_{c}^{2}}{\partial\zeta}=M^{2},
$$

and the sum is over the three fields whose masses the fixing moves. Two of the three enter with opposite signs — the ghost's loop carries a minus from the Berezin measure — and the vector's longitudinal part enters with the coefficient that makes the three combine. The identity's content is that this sum equals $\mathcal{F}\,\partial V_{1}/\partial\phi_{c}$, and the nontrivial part is the cancellation of the logarithms.

**What the cancellation requires.** The three masses are not equal — the Goldstone's and the ghost's are $\zeta M^{2}$, the vector's transverse part is $M^{2}$ — so the logarithms do not cancel term by term. They cancel after the sum is rewritten as a derivative with respect to the field, because each $m_{i}^{2}$ is proportional to $h^{2}$ and the $\zeta$-derivative is proportional to the same $h^{2}$. That is the mechanism: **the $\zeta$-dependence is a function of the field's value and not of the field's configuration**, and a function of $h^{2}$ can always be written as $\partial V/\partial h$ times a coefficient.

**Where the mechanism fails, and why the failure is informative.**

- **At a truncation.** A potential truncated at one loop retains the logarithms but not the next order's, so the three terms cancel only up to the truncation's own error — which is what makes the $\zeta$-variation an error bar rather than a null result.
- **Off the constant background.** Away from constant $h$ the masses are operators and the cancellation becomes a statement about the determinant's variation, which is the full identity and not the potential's special case.
- **With a non-linear gauge.** The sum over the three acquires further terms, and the identity still holds while the interpretation as "the Goldstone cancels the longitudinal vector" becomes approximate.

**Why this section is worth the space.** Because the identity is usually stated as a theorem and never as a mechanism, and a reader who has only the theorem will not know which three fields to differentiate. The mechanism names them: the Goldstone, the ghost and the vector's longitudinal part, with the ghost's sign from the measure.

## Why the Physical Parameters Do Not Inherit the Dependence

**The route out.** The nineteen parameters are not read from the potential's coefficients. They are read from observables: the gauge couplings from cross sections, the masses from poles, the mixing angles from asymmetries, the quartic from the Higgs mass and $v$. Every one of those is a residue or a pole or a cross section, and every one is gauge-independent at the order at which it is computed, because the $\zeta$-dependence cancels in the amplitude.

**The three-step reading.**

- **The pole is invariant.** The position of the propagator's pole is a physical mass; the $\zeta$-dependent pieces cancel between the vector, the Goldstone and the ghost before the pole is read.
- **The residue is invariant.** The wavefunction renormalisation that defines the residue carries its own $\zeta$-dependence, and the product is invariant.
- **The potential's coefficients are not.** A coefficient of $V_{\mathrm{eff}}$ is a bookkeeping device at a truncation order, and the identity's failure at that order is its error bar.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The cost, stated plainly.** The only gauge-invariant reading of the potential is its value at the minimum. The position, the curvature and every coefficient are gauge-dependent at the truncation order, so a statement of the form "the potential's minimum is at $8.04\times10^{-18}$" is a statement about a gauge and a truncation, and a statement of the form "the depth is $X$" is not. That asymmetry is the price of using a truncated effective potential at all.

**What a reader should do with a truncated potential.** Compute the observable, not the coefficient; vary $\zeta$ and quote the variation as the truncation error; and if the variation is large, compute at the next order rather than at another gauge.

## The Background-Field Route

**The alternative, and what it buys.** If the fixing is imposed on the background field rather than on the fluctuating one, $\Gamma[A]$ is invariant under the background gauge transformation — the symmetry is not broken by the fixing because the fixing is written in terms of a field that transforms. The invariance is [the background-field article](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html)'s, and it is what makes $\Gamma$ a gauge-invariant functional of one argument.

**What it costs.** The background-field effective action is not the same functional as the ordinary one: it is invariant but it computes the 1PI functions of the fluctuation in a special gauge, and the relation between the two is a gauge transformation at one loop and a more complicated statement beyond. The Ward identity $Z_{g}=Z_{B}^{-1/2}$ — the coupling's renormalisation equal to minus half the background field's — is the background-field method's one-loop gift, and it is why the method is used for the beta functions and not for the potential.

**The two routes, compared.**

| | ordinary $\Gamma$ | background-field $\Gamma$ |
|---|---|---|
| gauge dependence | present, controlled by the Nielsen identity | absent by construction |
| the potential | a function of the field and of $\zeta$ | a function of the background field |
| best for | the vacuum's depth, the tower | the beta functions, the anomalous dimensions |
| the identity | the Nielsen identity | the Ward identity $Z_{g}=Z_{B}^{-1/2}$ |

**Why this article does not declare a winner.** The two are tools with different invariances. A computation of the vacuum's depth uses the ordinary $\Gamma$ and the Nielsen identity; a computation of the running uses the background-field $\Gamma$ and the Ward identity. The mistake the article exists to prevent is using one and quoting the other's invariance.

## The Truncation's Error Bar, Made Concrete

**The recipe.** Take a one-loop potential $V_{\mathrm{eff}}(\phi;\zeta)$, find its minimum $\phi_{*}(\zeta)$, compute the physical mass from the propagator at that point, and vary $\zeta$ over a range where the truncation is claimed to hold. The variation of the *mass* is the error bar; the variation of $\phi_{*}$ is not, because $\phi_{*}$ is gauge-dependent by construction and the identity says so.

**A number to calibrate against.** The expected size is the truncation's own small parameter: at one loop the two-loop correction is of order $\alpha/(4\pi)$ times the one-loop term, so a $\zeta$-variation larger than that is a failure of the truncation rather than a physical effect. At this rung $\alpha_{s}(M_{Z})\approx0.118$ gives $\alpha_{s}/\pi\approx0.038$: a $\zeta$-variation of the Higgs mass beyond a few per cent at one loop is a signal that the potential at that order does not support the number.

**Three readings of the same recipe.**

- **A small variation is a consistency check.** It says the truncation's error is under control at the order computed, and it is the only check available without computing the next order.
- **A large variation is a diagnosis, not a result.** It says the coefficient extracted is not a physical quantity at that order, and the remedy is the next loop and not another gauge.
- **A variation that vanishes identically is a warning about the truncation's structure.** It happens when the truncation has dropped a term proportional to the equation of motion, in which case the identity holds artificially and the error bar is understated.

**What the recipe cannot do.** It cannot certify a number that no computation has produced, and it cannot replace the two-loop term. It is a bound, and the corpus's convention is to quote the bound with the number and the gauge at which both were computed.

**The one place the bound bites hardest in this phase.** The triple-Higgs coupling, because it is a coefficient of the potential rather than a pole: the coupling extracted from $V_{\mathrm{eff}}$ at a truncated order inherits the gauge dependence directly, and the observable that measures it — the double-Higgs production cross section — does not. The cross section is the invariant, and the coupling is the bookkeeping.

## Checks

1. **The identity is an equation of motion.** $\zeta\,\partial_{\zeta}\Gamma=\mathcal{F}\,\delta\Gamma/\delta\phi_{c}$; at a stationary point the right side is zero. $\checkmark$
2. **The value is invariant and the location is not.** The total derivative splits into the partial and the stationary term; the first vanishes by the identity and the second by stationarity, while $d\phi_{*}/d\zeta\neq0$. $\checkmark$
3. **The four parameters.** One per factor, the identity in each direction, the common $\zeta$ a curve through the four-dimensional space. $\checkmark$
4. **The pole is physical.** The mass is read from the propagator; the potential's second derivative at a moving point is not the mass. $\checkmark$
5. **The background field trades one invariance for another.** $\Gamma[A]$ invariant, $Z_{g}=Z_{B}^{-1/2}$ at one loop, and the potential best computed the ordinary way. $\checkmark$

## Summary

$\Gamma$ is gauge-dependent because the fixing is, and at the broken vacuum the dependence has four parameters. The Nielsen identity confines the dependence to the equation of motion, so the potential's value at its minimum is invariant while the location and the curvature are not. The physical parameters escape the dependence because they are read from poles, residues and cross sections, at the cost of the potential's value being the only gauge-invariant reading of the potential. And the background-field route trades the Nielsen identity for the Ward identity $Z_{g}=Z_{B}^{-1/2}$: invariant by construction, and better for the running than for the vacuum.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\zeta_{W},\zeta_{Z},\zeta_{A},\zeta_{g}$ | the four gauge parameters, or one common $\zeta$ |
| $\mathcal{F}[\phi_{c}]$ | the fixing sector's variation, contracted with the field |
| $\phi_{*}(\zeta)$ | the minimum's location |
| $A$ | the background field |

## Further Reading

- [The Effective Action of the Standard Model](the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion.html), for the potential and the quantum equation of motion.
- [The Background-Field Method](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html), for the invariant effective action and $Z_{g}=Z_{B}^{-1/2}$.
- [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), for the four parameters and the ghost sector.
- [The Schwinger–Dyson Equations and the Ward–Takahashi Identities](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html), for the identity the Nielsen form differentiates.
- [The Effective Potential and the Coleman–Weinberg Mechanism](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html), for the potential whose gauge dependence this article bounds.
