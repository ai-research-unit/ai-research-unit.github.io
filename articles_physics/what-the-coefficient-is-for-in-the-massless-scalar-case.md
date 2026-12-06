# __What the Coefficient Is For in the Massless-Scalar Case: Dimensional Transmutation Without an Input Scale__

----> <a href="../articles_physics_simplified/what-the-coefficient-is-for-in-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A coefficient is a number in a computation. What does the case's coefficient *buy*?

**The answer.**

$$
\boxed{\;\text{two runnings, one scale: }b_{0}=\tfrac{34}{3}\text{ runs }\alpha_{4}\text{ and changes nothing else; the quartics run }A\text{, and }A\text{ converts dimensionless couplings into }\phi_{*};\ \text{there is no input scale to convert.}\;}
$$

**The three statements.** First, the gauge coefficient does what it does in the parent: it makes $\alpha_{4}$ fall,
it gives nine e-folds of perturbative coupling, and it supplies no mass. Second, the quartic coefficients do what
no gauge coefficient can: their one-loop sum $A$ appears in the denominator of an exponent, and the exponent turns
four dimensionless quartics into a dimensionful amplitude. Third, because the case deleted both mass parameters,
that exponent is the *only* route from the action to a mass — there is no input scale for the running to be
measured against, so the transmuted scale is not a ratio but the scale itself.

**What is sharper here than in the sibling case.** The massless-traceless case still had $\mu_{s}$, one dimensionful
parameter in a spectator. Its transmutation was therefore "the condensate's scale relative to a scale the action
already had". Here there is nothing: the parent's dimensionful inventory is $\mu_{\Xi}$, $\mu_{s}$ and the
renormalisation scale $\mu$, and the case sets the first two to zero. The generated $v$ is the only scale in the
phase, and $\mu$ is a regulator's bookkeeping, not a physical input.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, one loop, leading log. The exponent is quoted
with $c$ kept; the size is not quoted, because it is the couplings' and the couplings are the parent's.

**Position.** The transmutation article of *Biquaternion Universe Primordial Model Massless-Scalar*. A connector
between the coefficient article and the effective-theory article: it says what the arithmetic of the coefficient
is *for*, without repeating either computation.

## Why a Scale Must Be Generated

**The classical statement.** The potential is homogeneous of degree four,
$V_{0}(\kappa\Xi)=\kappa^{4}V_{0}(\Xi)$, and the kinetic term is homogeneous of degree two in the derivative and
the field together. So the classical action has no dimensionful coupling at all, and a classical solution comes in
a one-parameter family with a free amplitude: $\phi\mathsf U_{\mathrm{dir}}$ is a solution for every $\phi$ whenever $\mathsf U_{\mathrm{dir}}$ is a
stationary direction.

**The inventory of dimensionful objects.** There are exactly three candidates in the parent: $\mu_{\Xi}$, $\mu_{s}$
and the renormalisation scale $\mu$. The first two are set to zero by the case's definition; the third is not a
physical parameter but the point at which the subtracted couplings are quoted. So the case's classical theory has
*no* dimensionful parameter at all, and the question "what is the amplitude" has no classical answer even in
principle.

**The consequence for every derived quantity.** A mass, a condensate, a decay rate with dimensions, a temperature —
each requires a scale. In the parent the scale could be smuggled in through $\mu_{\Xi}$ or $\mu_{s}$; here it
cannot, so any dimensionful output is a statement about the loop. That is what makes the case the sharpest
statement of the mechanism in the corpus, and it is why the effective-theory article, not this one, carries the
category's central result.

**The one thing the classical theory does have.** A direction, or rather a set of them: the stationary points of
$f(\mathsf U_{\mathrm{dir}})$ on the bounded cone. So the classical theory can answer "which shape" and cannot answer "how big". The
loop answers both, and the two answers come from the same coefficient.

## Dimensional Transmutation

**The mechanism, once.** A dimensionless coupling that runs generates a scale by integrating its beta function:

$$
\Lambda=\mu\exp\Bigl(-\int^{g}\frac{dg'}{\beta(g')}\Bigr).
$$

The identity behind it is that the running coupling depends on $\mu$ only through $\Lambda/\mu$, so a change of
$\mu$ can be absorbed into a change of $\Lambda$. Nothing in the argument refers to a mass; the scale appears
because the theory's only dimensionful bookkeeping object, $\mu$, cannot drop out of a running coupling.

**The case's version.** With the one-loop potential $V_{\mathrm{eff}}=\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$, the
stationary point is

$$
\ln\frac{\phi_{*}^{2}}{\mu^{2}}=-\frac12-\frac{f}{A}-c,
\qquad
\phi_{*}^{4}=\mu^{4}\exp\Bigl(-1-2\Bigl(\frac{f}{A}+c\Bigr)\Bigr),
\qquad
V_{\mathrm{eff}}(\phi_{*})=-\frac{A}{2}\phi_{*}^{4},
$$

with $B=Ac$. The coefficient $A$ plays the rôle $b_{0}$ plays in QCD: it is the denominator of the exponent, and
it is itself a sum of couplings over $64\pi^{2}$.

**The check.** $\partial_{\phi}V_{\mathrm{eff}}=\phi^{3}[4(f+A\ln)+2A]=0$ gives the displayed logarithm, and the
second derivative at the point is $8A\phi_{*}^{2}>0$ for $A>0$. So the stationary point is a minimum, its depth is
$-\tfrac12A\phi_{*}^{4}<0$, and the vacuum has been lowered below the symmetric point by a loop effect — the case's
version of "the loop generated the vacuum", not "the loop corrected it".

**The exponent's two parts.** $f/A$ is a ratio of a quartic to a coupling-squared, of order $1/\lambda$; $c$ is a
weighted mean of $\ln k_{i}$, of order the logarithm of a coupling. So the exponent is dominated by $f/A$ and
carries a logarithmic correction from $c$ — which is why dropping $c$ is a stated approximation and not a
simplification. The article never writes $e^{-f/A}$ without saying that it has dropped $c$.

**Why the exponent is a fourth power.** $\phi_{*}^{4}$, not $\phi_{*}$, because the potential is quartic: the
one-loop logarithm's coefficient carries dimensions of $\phi^{4}$, and the stationary condition is homogeneous of
degree four. A reader who quotes $\phi_{*}\propto\mu e^{-f/(4A)}$ has taken a fourth root of the displayed formula
and must remember the $-1$ and the $-2c$ in the exponent.

## The Running Face

**The gauge running.** With $b_{0}=\tfrac{34}{3}$ and $\alpha_{4}(M_{\mathrm{VR}})=0.058$,

$$
\frac{1}{\alpha_{4}(\mu)}=\frac{1}{0.058}+\frac{34/3}{2\pi}\ln\frac{\mu}{M_{\mathrm{VR}}},
$$

which gives $\alpha_{4}=0.0135$ at $M_{P}$ and nine e-folds of perturbative coupling between $M_{\mathrm{VR}}$ and
the Planck scale. The number is the parent's and the case changes nothing in it: no representation moved, so the
coefficient did not.

**The quartic running.** The four $\beta_{\lambda_{i}}$ are the parent's, and their one-loop form is a sum of
squares of quartics and Yukawas minus the gauge contribution. Their sum at a direction is what $A(\mathsf U_{\mathrm{dir}})$
measures, so the running of the quartics and the coefficient of the potential are the same object read at fixed
$\phi$ and at fixed $\mu$.

**The two faces of one logarithm.** $\ln(\phi^{2}/\mu^{2})$ is read two ways: at fixed $\phi$ as $\mu$ varies, it
is the running that makes the coupling a function of scale; at fixed $\mu$ as $\phi$ varies, it is the potential
that makes the amplitude a function of coupling. The case's central sentence is that these are one logarithm, and
therefore that the running and the vacuum are one computation.

**What the running does not do.** It does not choose the direction: $b_{0}$ is a number and the direction is
$\mathsf U_{\mathrm{dir}}$'s. It does not fix the amplitude either, in the sense of giving a number: it gives the amplitude as an
exponential of the couplings, and the couplings are inputs. The case predicts a *relation*, not a value.

## The Size of the Effect

**The exponent's order of magnitude.** With $A$ of order $10^{-2}$ and $f$ of order $10^{-1}$ to $1$, $f/A$ is of
order $10$ to $10^{2}$, so $\phi_{*}/\mu$ is between $e^{-3}$ and $e^{-25}$. The hierarchy is large for small
quartics and modest for larger ones, and the case quotes no number because the number is the couplings'.

**The comparison with QCD.** QCD's $\Lambda=\mu\exp(-8\pi^{2}/b_{0}g^{2})$ is an exponential in $1/\alpha$; this
case's is an exponential in $f/A$, a ratio of two order-one couplings times $64\pi^{2}$. The mechanisms are the
same — a running dimensionless coupling traded for a scale — and the exponents are of different kinds: one is
driven by a gauge coupling's smallness, the other by a quartic's ratio to its own square.

**The comparison with the Standard Model.** The Standard Model's electroweak scale is an input: the Higgs mass
parameter is put in and the vacuum expectation value follows. Here nothing is put in, so the comparison is not
"the same number, differently derived" but "a number where the Standard Model has a parameter". A reader looking
for a prediction of $v$ in GeV will not find one, and should not: the case predicts the *form* of $v$ in terms of
the quartics.

**What a reader should not conclude.** That the hierarchy is natural, or that it is a solution of the hierarchy
problem. It is a consequence of scale invariance plus the loop, and its size is an input. The neighbouring-objects
article refuses that name explicitly, and this article does not use it.

## Dimensional Transmutation, Step by Step

**Step one: the classical flatness.** $V_{0}$ is homogeneous of degree four, so $\phi=0$ is stationary for every
$\mathsf U_{\mathrm{dir}}$ and every amplitude is degenerate. There is no classical scale.

**Step two: the loop's logarithm.** The one-loop potential adds $\phi^{4}A\ln(\phi^{2}/\mu^{2})$, which breaks the
degeneracy in $\phi$: the logarithm is not homogeneous, because $\mu$ is in it.

**Step three: the stationary point.** $\partial_{\phi}V_{\mathrm{eff}}=0$ gives
$\ln(\phi_{*}^{2}/\mu^{2})=-\tfrac12-f/A-c$. The amplitude is now fixed *relative to $\mu$*, i.e. the classical
degeneracy is broken by the regulator's scale.

**Step four: the trade.** The dependence on $\mu$ is unphysical, so it must cancel against the $\mu$ dependence of
the couplings. That cancellation is the renormalisation-group invariance of $\phi_{*}$, and it is what makes
$\phi_{*}$ a physical scale rather than a bookkeeping artefact.

**Step five: the direction.** At fixed $\phi_{*}$ the depth is $-\tfrac{A}{2}\phi_{*}^{4}$, so the direction is
chosen by maximising $A\phi_{*}^{4}$, i.e. by the rule of the effective-theory article. The scale and the shape are
chosen by the same coefficient at the same order, which is why the case cannot separate them.

**Step six: the spectrum.** Every mass is a curvature of $V_{\mathrm{eff}}$ at $\phi_{*}\mathsf U_{\mathrm{dir}}_{*}$: gauge
$g_{4}\phi_{*}$, fermion $\phi_{*}(y\,u_{\mathrm{eig},i}+(y'-\tfrac14y)\operatorname{tr}\mathsf U_{\mathrm{dir}}_{*})$, scalar
$\sqrt{h_{i}^{\mathrm{eff}}}\,\phi_{*}$. So every mass in the phase is a multiple of the one transmuted scale, and
the ratios are the coefficients'.

**The summary of the six steps.** No input scale; a logarithm; a stationary point; a trade of $\mu$ for the
couplings; a direction rule; and a spectrum proportional to the result. The case's whole mass story is these six
steps, and the only step that is a computation rather than a statement is the third, which is why the
effective-theory article is the category's centre.

## The Two Things the Coefficient Is Not

**It is not a mass.** $A$ has dimensions of a coupling squared; a mass is $\sqrt{h}\phi_{*}$. The distinction
matters because $A$ appears in the exponent that produces the mass, and a reader who treats $A$ as a mass term
will mis-scale every formula by $16\pi^{2}$.

**It is not a prediction.** $A$ is a function of the couplings and of the direction; a prediction would be a number.
The case predicts the *structure* — that the scale is exponential in $f/A$, that the direction minimises
$f/A+c-\ln A$, that every mass is a curvature times that scale — and leaves the numbers to the parent's couplings.

## What the Article Does Not Do

It does not compute $A$, $c$, or the direction; those are the coefficient and effective-theory articles'. It does
not perform the two-loop resummation of the exponent. It does not quote a value of $v$ and does not claim to solve
the hierarchy problem. It does not use the broken-phase $v^{2}=\mu_{\Xi}/(14\lambda_{1}+24\lambda_{2})$, which needs
a $\mu_{\Xi}$ this case does not have.

## Checks

1. Three dimensionful candidates in the parent — $\mu_{\Xi}$, $\mu_{s}$, $\mu$ — and the case sets the first two to
   zero.
2. $V_{0}$ is homogeneous of degree four; $\phi\mathsf U_{\mathrm{dir}}$ is a solution for every $\phi$ when $\mathsf U_{\mathrm{dir}}$ is stationary.
3. $\partial_{\phi}V_{\mathrm{eff}}=0$ gives $\ln(\phi_{*}^{2}/\mu^{2})=-\tfrac12-f/A-c$, and the second derivative
   is $8A\phi_{*}^{2}>0$ for $A>0$.
4. $\phi_{*}^{4}=\mu^{4}e^{-1-2(f/A+c)}$; a reader who quotes $e^{-f/(4A)}$ has dropped the $-1$ and the $-2c$.
5. $b_{0}=\tfrac{34}{3}$ is the parent's and the quartic betas are the parent's.
6. Every mass in the phase is a curvature of $V_{\mathrm{eff}}$ times $\phi_{*}$.
7. $A$ is not a mass and not a prediction.

## Five-Sentence Summary

1. The case has no dimensionful parameter: $\mu_{\Xi}=\mu_{s}=0$ and $\mu$ is a regulator's bookkeeping, so every
   scale must come from the loop.
2. The quartic coefficient $A$ is the denominator of the transmutation exponent,
   $\ln(\phi_{*}^{2}/\mu^{2})=-\tfrac12-f/A-c$, and $\phi_{*}^{4}=\mu^{4}e^{-1-2(f/A+c)}$.
3. The stationary point is a minimum with depth $-\tfrac12A\phi_{*}^{4}$ when $A>0$, so the loop generated the
   vacuum rather than corrected it.
4. The gauge running $b_{0}=\tfrac{34}{3}$ is the parent's and buys nine e-folds; the quartic running buys the
   scale, and the two runnings are one logarithm read two ways.
5. $A$ is not a mass and not a prediction: the case predicts the form of $v$ in terms of the quartics, and every
   mass is a curvature of $V_{\mathrm{eff}}$ times that $v$.

## One-Sentence Version

With no input scale at all, the quartic coefficient is the denominator of the exponent that makes one, and every
mass in the phase is a curvature of the one-loop potential times the scale so made.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A(\mathsf U_{\mathrm{dir}})$ | the one-loop coefficient, $(\operatorname{tr}H^{2}+3g_{4}^{4}\sum w^{2}-4\sum m_{F}^{4})/64\pi^{2}$ |
| $c(\mathsf U_{\mathrm{dir}})$ | $B/A$, the weighted mean of $\ln k_{i}$ |
| $\phi_{*}$ | the generated amplitude, $v$ |
| $\mu$ | the renormalisation scale, not a physical input |

## Further Reading

- [The One-Loop Coefficient of the Massless-Scalar Case](the-one-loop-coefficient-of-the-massless-scalar-case.html). The arithmetic of $A$ and the inherited $\tfrac{34}{3}$.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). The direction rule and the spectrum.
- [The Primordial Coupling: $b_{0}=\tfrac{34}{3}$, Asymptotic Freedom, and $\alpha_{4}$ Falling to $0.0135$](the-primordial-coupling.html). The gauge running.
- [No Confinement Above $M_{\mathrm{VR}}$: Nine E-Folds of Perturbative Coupling](no-confinement-above-m-c.html). What the running buys.
- [The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form](the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html). The mechanism in the corpus's language.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
