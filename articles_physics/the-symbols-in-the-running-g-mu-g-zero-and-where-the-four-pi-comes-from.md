# __The Symbols in the Running: $g$, $\mu$, $g_0$, and Where the $4\pi$ Comes From__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The running of a gauge coupling is the statement

$$
\mu\frac{dg}{d\mu}=\frac{dg}{d\ln\mu}=-\frac{g^{3}}{16\pi^{2}}b_{0},
$$

and three things in that line need naming: $g$, the coupling; $\mu$, the scale at which it is defined; and the $16\pi^{2}$, which is where every loop's factor of $4\pi$ has piled up. The coefficient $b_0$ is a pure number from the group and the content, and [the coefficient section](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html) derives it. This article is about the rest of the line — and about the one object in the story that does not run at all, the bare coupling $g_0$.

**The derivative is not a quantity.** $\mu\,dg/d\mu$ is the derivative of $g$ with respect to the logarithm of the scale. It is a rate, not a fourth symbol beside $g$ and $\mu$; the literature gives it a letter and a name, and this article does not need either. What is physical is $g(\mu)$ — a number at each scale — and $g_0$, the bare parameter, which is scale-independent. Both are stated below; the letter is demoted to the closing remark, along with the other symbol the literature adds to a coupling.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Why the article exists.** Every number in this section is one of these symbols evaluated: the slope $b_0/8\pi^{2}=0.1435$, the line from $1/g_4^{2}=1.370$ at $M_X$ to $6.036$ at $m_P$, the pole at $5.55\times10^{-19}$. A reader who does not know which of these symbols is a measurement can read the corpus's numbers as predictions of the model rather than of the line, and there is one more distinction that is easy to lose and is worth an article: the *bare* coupling $g_0$ does not run at all, and each force has its own.

**The standing.** Definitions, units, one sign convention, and the arithmetic of $16\pi^{2}$. Nothing here is beyond the one-loop formula.

## $g$: the coupling

**Where it sits.** The coupling multiplies every interaction vertex. It enters through the covariant derivative

$$
D_{\imath}=\partial_{\imath}-igA_{\imath,a}T_{a},
$$

so the gauge field $A_{\imath,a}$ couples to whatever carries the charge with strength $g$: $g_4$ for the primordial $\mathrm{SU}(4)$, $g_s$ for $\mathrm{SU}(3)$, $g_2$ and $g_1$ for the Standard Model's two factors. Nothing else in the Lagrangian carries a strength for the gauge force — the kinetic term's coefficient is fixed by gauge invariance — so $g$ is the whole of the force's parameter.

**Its dimensions.** In four dimensions $g$ is dimensionless, which is why no Standard Model gauge coupling carries a mass scale. In $d=4-2\epsilon$ it is not, once the kinetic term is written $\frac14F_{a,\imath\jmath}F_{a,\imath\jmath}$: the gauge field has dimension $1-\epsilon$, so $D_{\imath}=\partial_{\imath}-igA_{\imath}$ forces $[g]=\epsilon$. That $\epsilon$-dependence is not a detail — it is what makes the coupling run, and it is why the coefficient is defined in dimensional regularisation rather than in a cutoff, as [the beta-function article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) argues. (The other normalisation, $\frac{1}{4g^{2}}F^{2}$, keeps $g$ dimensionless in $d$ dimensions and puts the $\mu^{\epsilon}$ into the relation between the bare and renormalised couplings instead; the physics is the same and the two are related by rescaling the field.)

**The values, in the corpus's cases.**

| coupling | value | where |
| --- | --- | --- |
| $g_4$ | $0.854$ | primordial, at $M_X$ |
| $g_s$ | $2.43$ | $\mathrm{SU}(3)$ at $3.268\times10^{-20}$ |
| $g_2$ | $0.0735$ (amplitude $\hat g_2=0.653$) | $\mathrm{SU}(2)_L$ at $M_Z$; $\hat g_2=2\sqrt2\pi g_2$ |
| $e$ | $0.03408$ | $\mathrm{U}(1)_{\mathrm{em}}$ at low energy; rationalized amplitude $\hat e=2\sqrt2\pi e=0.3028$ |

**One parameter, not a function.** $g$ in the Lagrangian is a number. The function $g(\mu)$ is what the renormalisation group produces out of it, and the two are distinguished by the argument: $g$ is a parameter, $g(\mu)$ is a value at a scale. When a paper says "the strong coupling is large" it means $g_s(\mu)$ at hadronic scales; when it says "the strong coupling is a parameter of QCD" it means $g_s$. Both statements are true and they are about different objects.

## $\mu$: the renormalisation scale

**What it is.** $\mu$ is the energy (or momentum) scale at which the coupling is defined: the subtraction point. It has the dimensions of energy, and "the coupling at $3.27\times10^{-17}$" means $g(\mu)$ at $\mu=3.27\times10^{-17}$ in the scheme the calculation uses.

**What it is not.** It is not a physical observable, and it is not the energy of a collision. A cross section computed to all orders does not depend on $\mu$; at finite order it does, and the residual dependence is the truncation error — which is why a calculation quotes a scale and a band, and why [the truncation article](the-content-meter-and-the-size-of-the-truncation.html) treats $\mu$-dependence as a diagnostic. Nor is $\mu$ a scheme: $\overline{\mathrm{MS}}$ and momentum subtraction can be evaluated at the same $\mu$ and differ.

**Why the physics is $\mu$-independent anyway.** The coupling's running cancels the logarithms of the Green's function it multiplies. That cancellation is the content of the renormalisation group: $\mu$ is inserted so that a truncated series can be written at all, and every statement about physics is a statement about the combination.

## The Rate: $dg/d\ln\mu$

**What the derivative says.** $dg/d\ln\mu$ is the change in the coupling per factor of $e$ in the scale — read aloud, *if the scale rises by a factor $e$, by how much does $g$ change?* It is dimensionless in four dimensions because $g$ is. Writing it as $\mu\,dg/d\mu$ is the same number with the logarithm undone, and the two forms are used interchangeably below.

**The sign convention, stated once.** With $d g/d\ln\mu=-\frac{g^{3}}{16\pi^{2}}b_0$, a positive $b_0$ makes the derivative negative, so the coupling falls as the scale rises. A large part of the literature writes the right-hand side with the opposite sign, absorbing it into $b_0$; the physics is identical and the numbers are not. The corpus fixes this convention in [the beta-function article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) and never uses another, so every $b_0$ it quotes — $\frac{34}{3}$, $7$, $-\frac43$, $\frac{19}{6}$, $-\frac{41}{10}$ — is in this one.

**What the exponent of $g$ says.** The one-loop term is odd in $g$ — $g^{3}$ — and the two-loop term is $g^{5}$. That is not an accident of notation: the derivative is odd in the coupling because the coupling can be taken negative without changing the physics (only $g^{2}$ enters the action), so $dg/d\ln\mu$ changes sign with $g$. The odd powers are the whole of the statement, and a truncation at $g^{3}$ is one term of an odd series.

**Why the power is $g^{3}$ and not $g$.** The one-loop divergent part of a three-point function is $\frac{g^{2}}{16\pi^{2}}\frac{1}{\epsilon}$ times a group factor, so the counterterm multiplying the vertex is $1+\frac{g^{2}}{16\pi^{2}}\frac{1}{\epsilon}$; the coupling it renormalises shifts by $g$ times that counterterm, i.e. by $\frac{g^{3}}{16\pi^{2}}\frac{1}{\epsilon}$. A shift in $g$ proportional to $g^{3}$ — with the $\ln\mu$ of the dimensional-regularisation bookkeeping beside it — is a derivative of the size above. The power comes from one coupling per vertex and one factor of $g^{2}$ per counterterm, not from counting legs. That is [the beta-function article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html)'s argument, and it fixes the exponent before any coefficient is computed.

## Where the $16\pi^{2}$ Comes From

**The count.** A loop integral in $d$ dimensions carries

$$
\int d^{d}k\,,
$$

and the angular integration in $d=4$ supplies $2\pi^{2}$, the radial measure $k^{3}dk$, and the normalisation of the loop measure. The combination that survives every logarithm is

$$
\frac{1}{(4\pi)^{2}}=\frac{1}{16\pi^{2}} .
$$

So each loop contributes one factor $1/16\pi^{2}$, and the normalisation of the right-hand side is the statement *one loop*. This is why the coefficient's natural companion is $16\pi^{2}$ and not $\pi$ or $4\pi$: it is the measure's, not the group's.

**Where the $4\pi$ alone appears.** In the coupling's own definition it does not. It appears when a calculation is reorganised so that the expansion parameter is $g^{2}/16\pi^{2}$ — the loop factor — which is the natural small number of a loop expansion:

$$
\frac{g_4^{2}}{16\pi^{2}}\bigg|_{M_X}=\frac{0.730}{157.91}=0.0046 .
$$

Four per mille per loop at the matching scale, and $0.0011$ at the Planck scale. Every "the expansion is good to a few per cent" in this corpus is a statement about this number times a coefficient ratio, and [the content-meter article](the-content-meter-and-the-size-of-the-truncation.html) does the multiplication.

**The one place a lone $4\pi$ is physical.** The boundary between weak and strong is $g^{2}\sim4\pi$ — the point at which the loop-expansion parameter $g^{2}/16\pi^{2}$ reaches $1/4$ and the series stops converging. That is a convention, and it is the one this section uses, which is why [the pole article](the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine.html) measures the distance to strong coupling in units of $1/g^{2}=1/4\pi$ rather than $1/g^{2}=0$. (In a large-$N$ theory the equivalent landmark is the 't Hooft coupling $\lambda=g^{2}N\sim4\pi$, i.e. $g^{2}\sim4\pi/N$; at $\mathrm{SU}(4)$ the two conventions differ by a factor of four, and the corpus quotes the $g^{2}\sim4\pi$ one throughout.)

**The arithmetic worth remembering.** $\frac{b_0}{8\pi^{2}}=\frac{34/3}{8\pi^{2}}=0.14354$: the slope of $1/g^{2}$ against $\ln\mu$. And the conversion in the other direction, $8\pi^{2}=78.96$, is the number a reader needs to check any line in this section.

## $g_0$: the bare coupling, which does not run

**The distinction.** The Lagrangian's coupling is not the renormalised one. In dimensional regularisation,

$$
g_0=\mu^{\epsilon}Z_g\,g(\mu),
$$

with $g_0$ the bare parameter, $Z_g$ the renormalisation constant and $\epsilon=(4-d)/2$. The defining property of $g_0$ is

$$
\mu\frac{dg_0}{d\mu}=0 :
$$

the bare coupling is constant in $\mu$. That is the whole content of the renormalisation group, and it is worth saying in the order that makes it obvious: $g_0$ is the constant, $g(\mu)$ is the function, and the derivative above is what the requirement $\mu\,dg_0/d\mu=0$ forces on $g(\mu)$. The derivative is therefore not an independent input, and not a quantity of its own — it is the rate at which the function must move to keep the constant still.

**Each force has its own.** There is no single bare coupling of nature:

| force | group | bare | renormalised | $b_0$ |
| --- | --- | --- | --- | --- |
| strong | $\mathrm{SU}(3)$ | $g_{s,0}$ | $g_s(\mu)$ | $7$ (six Dirac) |
| weak | $\mathrm{SU}(2)_L$ | $g_{2,0}$ | $g_2(\mu)$ | $\frac{19}{6}$ |
| hypercharge | $\mathrm{U}(1)_Y$ | $g_{1,0}$ | $g_1(\mu)$ | $-\frac{41}{10}$ in the GUT normalisation |
| primordial | $\mathrm{SU}(4)$ | $g_{4,0}$ | $g_4(\mu)$ | $\frac{34}{3}$ |

Four parameters, four coefficients, four running lines. A grand unified embedding would relate them at a matching scale; the Standard Model and the primordial model do not.

**"Constant" needs three qualifications.** It is constant in $\mu$, not in the cutoff or the scheme: change the scheme and $g_0$ changes, so $g_0$ is a bookkeeping device and not a measurement. It is per-force. And it is not the physical coupling, which is always $g(\mu)$ at a specified $\mu$, inferred from data plus a choice of scheme.

**The primordial case.** The corpus works entirely with $g_4(\mu)$, running by $\mu\,dg_4/d\mu=-\frac{g_4^{3}}{16\pi^{2}}\cdot\frac{34}{3}$; $g_{4,0}$ appears only in the identity above, which is where the coefficient comes from in the first place.

**Which of them is "the constant".** Two different constancies are in play and only one of them is a constant of nature. $g_0$ is constant in $\mu$ but changes with the scheme, so it is a bookkeeping device; the value $g(\mu)$ at any fixed $\mu$ is what a measurement returns, and it is a constant only once the scale and the scheme are named. There is no single number "the primordial coupling" that is both scale-free and measurable.

## Checks

1. **Units.** $g$ dimensionless in four dimensions; $\mu$ in energy; $dg/d\ln\mu$ dimensionless; $b_0/8\pi^{2}$ dimensionless ✓.
2. **The exponent.** The derivative is odd in $g$: $g^{3}$ at one loop, $g^{5}$ at two ✓.
3. **The loop factor.** $1/(4\pi)^{2}=1/16\pi^{2}$ per loop ✓.
4. **The slope.** $\frac{34/3}{8\pi^{2}}=0.14354$ ✓.
5. **The expansion parameter.** $g_4^{2}/16\pi^{2}=0.0046$ at $M_X$, $0.0011$ at $m_P$ ✓.
6. **The values.** $g_4(M_X)=\sqrt{0.730}=0.854$; $g_s(3.27\times10^{-20})=\sqrt{5.906}=2.43$; $e=\sqrt{1/861.023}=0.03408$ ✓ with $e^{2}=\alpha_u=1/861.023$; the rationalized amplitude coupling is $\hat e=2\sqrt2\pi e=0.3028$.
7. **The bare coupling.** $\mu\,dg_0/d\mu=0$ by construction; $g_0=\mu^{\epsilon}Z_gg$ ✓.
8. **Four forces, four coefficients.** $7$, $\frac{19}{6}$, $-\frac{41}{10}$, $\frac{34}{3}$ ✓.

## Summary

The running's line has three parts: $g$, the dimensionless strength of the force in four dimensions and a dimension-$\epsilon$ object in $d=4-2\epsilon$; $\mu$, the energy at which it is defined and not an observable; and $16\pi^{2}$, which is $1/(4\pi)^{2}$ per loop from the momentum measure. The left-hand side is the derivative $dg/d\ln\mu$ — a rate, dimensionless and odd in $g$, and not a quantity of its own.

$g_0$ is the bare coupling: constant in $\mu$, one per force, scheme-dependent, and never measured. Its constancy is what produces the running of $g(\mu)$, and the coefficient $b_0$ is the residue of that requirement.

## Summary of Notation

| symbol | meaning | units | primordial value |
| --- | --- | --- | --- |
| $g$ | the gauge coupling, $D_{\imath}=\partial_{\imath}-igA_{a,\imath}T_{a}$ | dimensionless in $4d$ | $g_4=0.854$ at $M_X$ |
| $\mu$ | renormalisation scale, the subtraction point | energy | $M_X=7.61\times10^{-15}$ |
| $dg/d\ln\mu$ | the rate; $=\mu\,dg/d\mu$ | dimensionless | $-\frac{g_4^{3}}{16\pi^{2}}\frac{34}{3}$ |
| $b_0$ | the one-loop coefficient | dimensionless | $\frac{34}{3}$ |
| $\frac{b_0}{8\pi^{2}}$ | the slope of $1/g^{2}$ against $\ln\mu$ | dimensionless | $0.14354$ |
| $g_0$ | the bare coupling, $\mu\,dg_0/d\mu=0$ | — | $g_{4,0}$ |

## Further Reading

- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). Why the derivative is the residue of a pole, and the corpus's sign convention.
- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). Where $b_0$ comes from.
- [The Direction of the Running](the-direction-of-the-running-what-the-sign-of-b-zero-says-and-what-it-does-not.html). What the sign of $b_0$ means.
- [One Number, One Line](one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase.html). What the running does with a single number.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). $b_1$, and why both coefficients are scheme-independent.

## A Remark on $\beta$ and $\alpha$

Two symbols of the literature are absent from the body above, and both are absent for the same reason: neither is a quantity.

$\beta(g)\equiv\mu\,dg/d\mu$ is a name for the derivative. Every equation above can be read with the name in place of the symbol — the literature's $\beta(g)=-\frac{g^{3}}{16\pi^{2}}b_0$ is the same line as the body's — and nothing is lost. The name is convenient when the derivative is an object of study in its own right, which is the case in the corpus's earlier articles and in [the beta-function article](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html); it is not needed to state a running, and it invites the misreading that a theory has a "beta function" the way it has a mass. What the theory has is $g(\mu)$, and $g_0$ underneath it.

$\alpha\equiv g^{2}/4\pi$ is a rescaling: every $g^{2}$ in the equations is replaced by $4\pi\alpha$, so that $b_0/8\pi^{2}$ becomes $b_0/2\pi$ and the slope $0.1435$ becomes $1.804$ — multiplied, not divided, by $4\pi$, because the slope is a coefficient of $1/g^{2}$ and $1/g^{2}=1/4\pi\alpha$. The body writes $g$ throughout because $g$ is what the action carries, and because $16\pi^{2}$ stays visible beside it; the corpus's earlier articles write $\alpha$, and the tables that quote $0.058$ or $0.0132$ are quoting $\alpha$ values carried in from them.

Two rescalings, then, and nothing more. Remove both and what remains is the content of the article: one dimensionless coupling per force, one scale, one loop factor, and one bare constant that does not run.

The earlier articles use the rescaled variable because the numbers read more easily: $g_4^{2}(M_X)=0.730$ is $0.058$ as an $\alpha$, and $g_4^{2}(m_P)=0.166$ is $0.0132$. Where this section quotes $0.058$ or $0.0132$ in a table, those are $\alpha$ values carried in from the model articles; the equations here are in $g$, and the conversion is $\alpha=g^{2}/4\pi$ throughout.
