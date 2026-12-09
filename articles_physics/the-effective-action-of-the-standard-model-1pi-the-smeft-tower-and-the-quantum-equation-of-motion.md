# __The Effective Action of the Standard Model: 1PI, the SMEFT Tower and the Quantum Equation of Motion__

----> <a href="../articles_physics_simplified/the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The broken phase has a density, a generating functional and a connected functional. What is its effective action, and where does the SMEFT tower sit in it?

**The answer.**

$$
\boxed{\;\Gamma[h_{c}]=S^{(4)}[h_{c}]+S^{(6)}[h_{c}]+\cdots+\frac{1}{2\pi}\Gamma_{1}[h_{c}]+\cdots,
\qquad
\text{the tower is the derivative series, the loop series is the other one, and both are }\Gamma;\;}
$$

and the quantum equation of motion is $\delta\Gamma/\delta h_{c}=0$ — the statement that the vacuum of the quantum theory is where the effective action is stationary, which is a different equation from the classical one and agrees with it at tree level.

**Three statements, and the first is the article's closure.** The SMEFT tower and the loop expansion are two expansions of one object in two independent parameters — $1/\Lambda$ and $\frac{1}{2\pi}$ — and neither orders the other; a dimension-six operator can be tree-level, and a one-loop term can be dimension four. The effective potential is $\Gamma$ at constant field, and stability, metastability and the position of the vacuum are its properties and not the classical potential's. And the nineteen parameters are $\Gamma$'s inputs at a scale, not constants: the flow of $\Gamma$ under a change of scale is the renormalisation group, and the number stays nineteen while the numbers change.

**The scope.** Below $M_{\mathrm{VR}}$, at the broken vacuum, to one loop and to the first terms of the derivative expansion, with the tower truncated at dimension six where an example is needed.

**Position.** The third article of the chain, after [the connected functional](the-connected-functional-of-the-standard-model-the-propagator-table-and-the-tree-level-amplitude.html). The general object is [The Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html)'s, the potential is [The Effective Potential and the Coleman–Weinberg Mechanism](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html)'s, and the tower is [the SMEFT particular case](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html)'s.

## What $\Gamma$ Adds to the Density

**The Legendre transform, and the three objects it produces.** $\Gamma[h_{c}]=W[\tilde J]-\langle\tilde J,h_{c}\rangle$ at $\tilde J$ the source for which the classical field is $h_{c}$. Its derivatives are the 1PI correlators: $\Gamma^{(2)}$ the inverse propagator, $\Gamma^{(3)}$ the one-particle-irreducible three-point function, and so on. The three objects a reader needs from it are the effective potential, the anomalous dimensions and the equation of motion, and the first is the article's subject and the third is its closing section.

**Why the transform is taken at fixed source and not at fixed field.** The two are the same statement read in two directions, and the direction matters at a broken vacuum: the source is what makes the classical field unique, the Legendre transform is what makes $\Gamma$ a function of the field, and the quantum equation of motion is the statement that $\Gamma$'s stationary point is the vacuum *in the presence of a source that is then removed*. A transform taken at fixed field without removing the source describes a constrained system and not the vacuum.

**The convexity, and what it means here.** $\Gamma$ is convex in the real form, which at this rung means convex in the four real components of the doublet. The classical potential is not convex everywhere — its quartic grows but the quadratic can be negative at the origin — and the difference is the one-loop term's. A reader who tests convexity against the classical potential is testing the wrong object.

**What $\Gamma$ does not change.** It does not change the content, the group, the fixing or the ghosts. It is a functional of the same fields, computed with the same measure, and its additional structure is the dependence on the classical field at every scale.

## The Tower and the Loop Series: Two Expansions, One Object

**The identity, stated once and used three times.**

$$
\Gamma=\underbrace{\sum_{d\ge4}S^{(d)}}_{\text{derivative expansion, }1/\Lambda}
+\underbrace{\frac{1}{2\pi}\Gamma_{1}+\Bigl(\frac{1}{2\pi}\Bigr)^{2}\Gamma_{2}+\cdots}_{\text{loop expansion}} .
$$

The two sums are over independent parameters. A term of the derivative series is a local operator of dimension $d$ with a coefficient of dimension $4-d$; a term of the loop series is a nonlocal functional at fixed dimension. Neither sum orders the other, and the corpus's counts keep them apart: eleven rows and seven vertex types for the density, one loop order for the determinants, and the tower's coefficients for the corrections.

**Three consequences, each a place the corpus can be misread.**

- **The dimension-four truncation is not the classical limit.** Truncating the tower is a statement about $1/\Lambda$; truncating the loop series is a statement about $\frac{1}{2\pi}$. The density is the leading term of the first and the zeroth term of the second, so "the classical theory" is a point in a two-dimensional grid and not a line.
- **A dimension-six operator is not evidence of new physics at low energy.** It is the first term of an expansion whose coefficients are the heavy fields' effects; a tree-level dimension-six operator and a one-loop dimension-four operator can be of the same size at a scale where $\frac{1}{2\pi}\,g^{2}\sim v^{2}/\Lambda^{2}$, and that coincidence is the reason the two expansions are made separately.
- **The tower is coupling-blind.** [The SMEFT particular case](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) shows that the tower's member list does not depend on the couplings; it depends on the fields and the symmetries, which is why it is a statement about $\Gamma$ and not about a model's parameter values.

**Where the two series meet in a number.** The one-loop coefficient of a dimension-four term's running is the same object as the leading term of the loop series; the coefficient of a dimension-six operator's running is a two-loop statement. That pairing is the reason the corpus writes the beta functions and the anomalous dimensions in one article and the tower in another: they are different sums over the same object.

## The Effective Potential, and the Vacuum

**The reduction.** At constant classical field the derivative series collapses to the first term, and $\Gamma$ becomes $-\int d^{4}x\,V_{\mathrm{eff}}(h_{c})$ — a function of the field's value and not of its derivatives. The classical part is the potential of the density; the one-loop part is

$$
V_{1}=\frac{1}{64\pi^{2}}\operatorname{STr}\Bigl[M^{4}\bigl(\ln\frac{M^{2}}{\mu^{2}}-\frac{3}{2}\bigr)\Bigr],
$$

with one factor of $1/64\pi^{2}$ per real bosonic degree of freedom and minus one per fermionic one, exactly as at the primordial rung. The coefficient of the logarithm is the scheme-independent part; the constant and the $-\tfrac32$ are absorbed into $\mu$.

**What circulates in the loop at this rung.** The five propagator types of the previous article contribute: the massive vectors with three polarisations each, the photon with two, the Goldstones, the ghosts with a minus sign, and the physical scalar. The doublet's coefficient is the standard $3\lambda^{2}/16\pi^{2}$ at leading order in the quartics, and the top quark's contribution is the large one in practice — the reason the electroweak vacuum's stability is a question about $y_{t}$ and $\lambda$ and not about the gauge couplings.

**Stability, metastability and the vacuum's position are $V_{\mathrm{eff}}$'s.** The classical potential's minimum is at $v/\sqrt2$ by construction; the quantum vacuum is where $V_{\mathrm{eff}}$ is stationary, and the two differ. Three statements follow:

- **The position moves.** $\delta\Gamma/\delta h_{c}=0$ is not $\partial V/\partial h=0$; the difference is the one-loop term's derivative, which is nonzero wherever the masses depend on the field.
- **Stability is a statement about the potential's shape at the minimum**, and it can fail at large field even when it holds at $v$ — the top quark's negative contribution grows like $y_{t}^{4}$ and the scalar's positive one like $\lambda^{2}$, so the sign of the coefficient can change with the scale.
- **Metastability is the statement that the minimum is a local one** and that the tunnelling rate to the deeper minimum is small against the age of the universe. It is a statement about $V_{\mathrm{eff}}$ over a range of field values, and hence about the tower as well, because the range is where the truncation must hold.

**What the potential is not.** It is not a function of the gauge parameter. $\Gamma$ is gauge-dependent unless the background-field method is used, and the potential's value at its minimum is the one gauge-invariant reading — the subject of [the last article](the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model.html) of this chain.

## The Quantum Equation of Motion

**The equation, and the difference from the classical one.**

$$
\frac{\delta\Gamma}{\delta h_{c}}=0
\qquad\text{against}\qquad
\frac{\delta S}{\delta h}=0 .
$$

The first includes every loop and every tower term; the second is its leading term. At the classical level the two coincide, and the coincidence is the statement $\Gamma_{\mathrm{tree}}=S$. Beyond it, the quantum equation of motion is the statement that the vacuum expectation value is where the *quantum* action is stationary — and it is the equation that a computation of $v$ from the parameters must solve, rather than the classical equation with the parameters' measured values inserted.

**Three consequences.**

- **The vacuum expectation value is an output.** $v$ is measured at $5.65\times10^{-18}$ per component; in $\Gamma$'s language it is the solution of $\delta\Gamma/\delta h_{c}=0$, and a computation that inserts $v$ into the classical potential and calls the result the vacuum energy is inserting an output as an input.
- **The curvature at the solution is the mass.** $\Gamma^{(2)}$ at the stationary point is the inverse propagator, so the physical scalar's mass is the second derivative of $V_{\mathrm{eff}}$ at the minimum and not the coefficient of $h^{2}$ in $V$. The difference is the one-loop correction to the mass, and it is the reason the measured mass is a check on the loop expansion.
- **The tower enters the equation.** A dimension-six operator contributes to $\delta\Gamma/\delta h_{c}$ with a coefficient $C/\Lambda^{2}$, so the vacuum's position carries a $v^{2}/\Lambda^{2}$ correction — a statement about the tower that no dimension-four computation can make.

## The Flow of $\Gamma$: The Nineteen Parameters at a Scale

**The statement.** $\Gamma$ depends on a scale $\mu$, and the dependence is not a pathology: it is the statement that the parameters are the values of the coefficients at $\mu$, and that a change of $\mu$ moves them while leaving the physics alone. The nineteen parameters of the density are $\Gamma$'s inputs at $M_{Z}$ or at any other scale, and the flow is the renormalisation group's.

**What flows, and what does not.**

- **The couplings flow.** Three gauge couplings, the quartic and the Yukawa couplings: each has a beta function, and the gauge couplings' are the coefficients $b_{0}$ of the groups.
- **The fields' normalisations flow.** The anomalous dimensions $\gamma$ rescale the fields, and the statement is that $\Gamma$'s dependence on $\mu$ is a sum of the coefficients' running and the fields' rescaling — that sum is the Callan–Symanzik equation.
- **The count does not flow.** Nineteen at one scale is nineteen at another: the anomalous dimensions change the values and not the list, which is the content of [the subtraction article](the-subtraction-and-the-nineteen-parameters-what-the-counterterms-do-not-add.html). The one number that does not flow at all is the coefficient of the $\theta$ term, and the reason is that $\theta$ is a phase and not a coupling.

**The trace anomaly, read here.** The trace of the stress is the variation of $\Gamma$ under a scale change, and it is nonzero at one loop with a coefficient fixed by the beta functions. In this phase the coefficient is the Standard Model's — the same $b_{0}$'s that the running has — and the corpus's conformal-anomaly article states it in the framework's terms. The statement worth carrying is that the anomaly is not an extra term in $\Gamma$; it is $\Gamma$'s response to a change of scale, and it vanishes only if every beta function does.

## What This Article Does Not Do

**It does not compute the electroweak vacuum's stability.** The two-loop and three-loop terms matter for the top quark's contribution at large field, and this article's loop series stops at one loop. The statement it makes is structural: the question is a question about $V_{\mathrm{eff}}$, and $V_{\mathrm{eff}}$ is $\Gamma$ at constant field.

**It does not derive the tower's coefficients.** A coefficient is a matching computation against a heavy field, and the corpus's matching article is the place for it; here the tower is the derivative series and the coefficients are its parameters.

**It does not resolve the gauge dependence.** $\Gamma$ at a general gauge depends on $\zeta$; the resolution is the Nielsen identity and the background-field route, and it is [the last article](the-nielsen-identity-and-the-gauge-dependence-of-the-effective-action-of-the-standard-model.html)'s subject.

## The Potential's Two Regimes, and Where the Instability Lives

**The one-loop potential, written as a function of the field and the scale.** At constant background $h_{c}$ the masses are $M_{W}(h)=gh/2$, $M_{Z}(h)=\sqrt{g^{2}+g'^{2}}\,h/2$, $m_{t}(h)=y_{t}h/\sqrt2$, $m_{h}^{2}(h)=\mu^{2}+3\lambda h^{2}$, and the potential is

$$
V(h)=\frac{\mu^{2}}{2}h^{2}+\frac{\lambda}{4}h^{4}
+\frac{1}{64\pi^{2}}\Bigl[\sum_{\imath} n_{i}\,m_{i}^{4}(h)\Bigl(\ln\frac{m_{i}^{2}(h)}{\mu_{*}^{2}}-c_{i}\Bigr)\Bigr],
$$

with $n_{i}$ the degrees of freedom — six for the $W$ pair, three for the $Z$, twelve for the top's colour and spin, one for the scalar — and $c_{i}$ a scheme-dependent constant whose value is not the statement: the coefficient of the logarithm is scheme-independent, the constant is not, and the two are separated for that reason. The two regimes are the two signs of the bracket: **at small $h$ the top's $-12\,m_{t}^{4}$ dominates and the potential is pushed down, at large $h$ the scalar's $+m_{h}^{4}$ and the logarithm dominate and it is pushed up, and in between it can do either** depending on the running couplings.

**Why the top dominates at small field and the scalar at large field.** The top's contribution is negative and grows like $h^{4}\ln h$; the scalar's is positive and grows the same way, but the top's coefficient goes like $y_{t}^{4}$ while the scalar's goes like $\lambda^{2}$, so the crossing is at the field where $\lambda$ has fallen to the order of $y_{t}^{2}$ — and the running makes $\lambda$ fall as $h$ rises, because $y_{t}$'s contribution to $\beta_{\lambda}$ is negative. That is the whole mechanism of the instability: not a large correction, but a coefficient that changes sign along the flow.

**The instability scale, as a definition and not a number.** $\mu_{*}$ is where $\lambda(\mu_{*})=0$. Below it the origin is unstable and the vacuum sits at $v$; at it the quartic vanishes and the potential's shape is set by the one-loop term alone; above it the potential decreases and the electroweak vacuum is metastable rather than stable. The three statements are about $V_{\mathrm{eff}}$'s shape and not about $V$'s, and the scale is a property of the running and not of the potential at one field value.

**The one-loop beta function, in the form that makes the sign visible.**

$$
16\pi^{2}\beta_{\lambda}=24\lambda^{2}-6y_{t}^{4}+\tfrac{3}{8}\bigl(2g^{4}+(g^{2}+g'^{2})^{2}\bigr)+\cdots,
$$

with the top's term the negative one and the gauge terms positive but smaller. The competition is between $24\lambda^{2}$ and $6y_{t}^{4}$, and at the measured values $y_{t}\approx0.94$ and $\lambda\approx0.13$ the second wins at every scale above the top's mass — which is why the statement "the vacuum is metastable" is a statement about measured parameters and not about the theory's structure.

**What the section does not do.** It does not compute $\mu_{*}$, because that needs the two-loop running of three couplings and the three-loop top mass relation, and it does not claim that the metastability is a problem: a metastable vacuum with a lifetime long against the age of the universe is a consistent world, and the corpus's position is that the question is empirical.

## The Matching at $M_{\mathrm{VR}}$

**Why this article and not the subtraction's.** The matching is a statement about $\Gamma$ and not about a subtraction constant: it is the condition that the same physics computed on the two sides of the boundary gives the same $\Gamma$, order by order. A subtraction absorbs a divergence at a fixed scale; a matching imposes an equality between two theories' $\Gamma$'s at the scale where both are valid.

**The condition, in one line.** At $\mu=M_{\mathrm{VR}}$,

$$
\Gamma_{\mathrm{PMEFT}}[\phi;\mu]=\Gamma_{\mathrm{SM}}[\phi;\mu]\Big|_{\phi=\phi(\Xi)},
$$

with $\phi(\Xi)$ the map from the primordial sixteen to the broken phase's fields. The equality is not an identity — the two sides are functionals of different fields — and it is imposed on the physical amplitudes, which is the only place the two functionals can be compared.

**What is matched, and what is not.**

- **The couplings are matched.** The $\mathrm{SU}(3)$ coupling below is the primordial $g_{4}$ evaluated at the boundary, up to a finite threshold correction; the electromagnetic coupling is a combination of $g_{4}$ and the mixing the breaking introduces.
- **The masses are matched.** The $W$ and $Z$ masses are $v$ times the broken-phase couplings, and $v$ is not a primordial parameter: it is generated by the restructuring and is therefore an output of the boundary condition, not an input to it.
- **The tower's coefficients are matched.** A dimension-six coefficient is the residue of a heavy primordial field's exchange, so the tower's data are the primordial spectrum's. That is the sense in which the tower is coupling-blind and still carries the ultraviolet's information.

**What the matching does to the count.** It does not change the nineteen. The nineteen are the broken phase's coefficients at a scale; the matching fixes their values at one scale and the running carries them to another. A matching that appeared to add a twentieth would be a coefficient of a structure the broken phase's list lacks, which is [the subtraction article](the-subtraction-and-the-nineteen-parameters-what-the-counterterms-do-not-add.html)'s closure argument applied across the boundary.

**Why the two chains are one chain and not two.** The primordial pack's effective action and this one are the same functional evaluated on two sides of one energy, and the matching is the seam. A reader who reads only one side sees a theory with a boundary condition unexplained; a reader who reads both sees one theory with a phase transition in the middle and a matching condition at it.

**The error the matching prevents.** Carrying a number across $M_{\mathrm{VR}}$ without the condition — a coupling, a mass, a $b_{0}$ — is the commonest error available to a reader of the two categories, and it is invisible in either category alone. The primordial article's matching section and this one are the same warning stated from two sides.

## Checks

1. **The two series are independent.** $d$ and the loop order are separate labels; $\Gamma_{\mathrm{tree}}=S$ identifies the leading term of each and orders nothing else. $\checkmark$
2. **The potential's coefficient is the doublet's.** $3\lambda^{2}/16\pi^{2}$ at leading order in the quartics, with the top quark's $y_{t}^{4}$ the large correction. $\checkmark$
3. **The equation of motion is $\Gamma$'s.** $\delta\Gamma/\delta h_{c}=0$ reduces to $\delta S/\delta h=0$ at tree level and differs at one loop by the determinant's derivative. $\checkmark$
4. **The mass is the curvature.** $\Gamma^{(2)}$ at the stationary point is the inverse propagator, so $m_{h}^{2}=V_{\mathrm{eff}}''$ and not the coefficient of $h^{2}$ in $V$. $\checkmark$
5. **The count does not flow.** Nineteen coefficients at every scale; the anomalous dimensions change values, and $\theta$ does not flow at all. $\checkmark$

## Summary

The Standard Model's effective action is the density plus two independent series, the derivative one and the loop one, and the SMEFT tower is the first. At constant field it becomes the effective potential, and the vacuum — its position, its curvature and its stability — is $V_{\mathrm{eff}}$'s and not the classical potential's. The quantum equation of motion $\delta\Gamma/\delta h_{c}=0$ is the equation the vacuum expectation value solves, so $v$ is an output and the scalar's mass is a curvature. And the nineteen parameters are $\Gamma$'s inputs at a scale: they flow, the count does not, and the trace anomaly is $\Gamma$'s response to the scale rather than a term added to it.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Gamma_{1}$ | the one-loop term, $\tfrac12\operatorname{STr}\ln K$ |
| $S^{(d)}$ | the dimension-$d$ term of the derivative series |
| $V_{\mathrm{eff}}$ | $\Gamma$ at constant field, per unit volume |
| $\Lambda$ | the tower's scale |
| $\gamma$ | the anomalous dimension of a field |

## Further Reading

- [The Connected Functional of the Standard Model](the-connected-functional-of-the-standard-model-the-propagator-table-and-the-tree-level-amplitude.html), for the five propagators the loop runs on.
- [The Effective Potential and the Coleman–Weinberg Mechanism](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html), for the potential and the radiative minimum.
- [A Particular Case of the SMEFT Lagrangian](a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html), for the tower as the derivative series.
- [The Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), for the Legendre transform and the 1PI set.
- [The Conformal Anomaly](the-conformal-anomaly-in-biquaternionic-form.html), for the trace of the stress as $\Gamma$'s scale response.
