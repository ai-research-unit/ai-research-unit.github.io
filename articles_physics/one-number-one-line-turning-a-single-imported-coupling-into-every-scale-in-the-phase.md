# __One Number, One Line: Turning a Single Imported Coupling into Every Scale in the Phase__

----> <a href="../articles_physics_simplified/one-number-one-line-turning-a-single-imported-coupling-into-every-scale-in-the-phase_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** One value of a coupling at one scale, plus the one-loop coefficient, determines the coupling at every other scale in the phase — exactly, in the sense that the truncated equation is solved exactly once its inputs are fixed. The integrated solution is linear in $1/g^{2}$, so a single point and a slope fix a straight line, and the line is the consequence. This article performs that step for the corpus — $1/g_4^{2}$ from $1.370$ at $M_X$ to $5.904$ at the Planck scale — and states precisely what one such value does and does not license.

**What "one value" is, in the corpus's case.** It is worth being exact, because the phrase "one measurement" would overstate it. For the primordial phase the anchored value is $g_4^{2}(M_X)=0.730$, and it is not measured: it is $\alpha_s(M_Z)=0.1179$, extrapolated over three decades of Standard-Model running to $\alpha_s(M_X)=0.0581$, and then identified with the primordial coupling by the model's matching hypothesis. One number in that chain is data; the value on the line is two steps from it. [The primordial coupling article](the-primordial-coupling.html) gives the chain, with the status of each quantity, in §*Where the Two Numbers Come From*. Nothing below depends on how the anchor was obtained — only on the fact that it is one number — but the ledger should not be read as an empirical claim about the primordial force.

**Why the article exists.** The corpus's most quoted primordial number is where this line lands at $M_P$, and that number is easily misread as a prediction of the model. It is a prediction *given* the import, and the structure of the given-ness is the whole difference between a theory and an extrapolation. [The symbols article](the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html) defines the quantities; this one does the integral and draws the ledger of what the answer depends on.

**The standing.** Standard one-loop running. The corpus's contribution is the bookkeeping: which of the two numbers is imported, which is computed, how far the import is from a measurement, and how an error in it propagates into the computed values.

## The Equation and Its Solution

**The differential equation.** From $\mu\,dg/d\mu=-\frac{b_0}{16\pi^{2}}g^{3}$, separate the variables in $g^{-2}$:

$$
\frac{d(g^{-2})}{d\ln\mu}=2\frac{b_0}{16\pi^{2}}=\frac{b_0}{8\pi^{2}},
$$

so

$$
\boxed{\;\frac{1}{g^{2}(\mu)}=\frac{1}{g^{2}(\mu_0)}+\frac{b_0}{8\pi^{2}}\ln\frac{\mu}{\mu_0}\;}
\qquad\text{equivalently}\qquad
g^{2}(\mu)=\frac{g^{2}(\mu_0)}{1+\frac{b_0g^{2}(\mu_0)}{8\pi^{2}}\ln\frac{\mu}{\mu_0}} .
$$

**Why the reciprocal is the right variable.** $g$ itself solves a nonlinear equation; $1/g^{2}$ solves a linear one. In $1/g^{2}$ the running is a straight line with slope $b_0/8\pi^{2}$, and "one imported value" becomes "one point on a line".

**A subscript that does not mean "bare".** In the boxed equation $\mu_0$ is the *reference* scale — the point at which the line is anchored, a choice — and $g(\mu_0)$ is the coupling there. Neither is the bare coupling $g_0$, which is a different object: the unrenormalised parameter of the bare Lagrangian, constant in $\mu$ and never measured. The zero subscript here means "reference", not "bare", and the collision is conventional rather than meaningful. [The Symbols in the Running](the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html) defines the bare coupling and the identity that relates it to $g(\mu)$. The two forms above are the same statement, and the first is the one to use when a difference of scales is wanted.

**Two properties that follow immediately, and are worth naming.**

- *The slope is exact at one loop.* $b_0/8\pi^{2}$ is a rational number fixed by the group and the content — $0.14354$ for the primordial content — and no measurement enters it. The line's *direction and steepness* are computed; only its *height* is imported, and in the primordial case that height is itself an extrapolation.
- *The absolute error in $1/g^{2}$ is conserved.* If the import is uncertain by $\delta$ in $1/g^{2}$, the prediction is uncertain by the same $\delta$ at every scale, because the slope carries none. Since $1/g^{2}$ is larger at high scales, the *relative* error in $g^{2}$ shrinks as the scale rises — the opposite of the usual intuition about extrapolation, and worth stating because the corpus's longest extrapolation is also its most precise.

## The Corpus's Line

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The two endpoints.** $M_X=7.61\times10^{-15}$ with $g_4^{2}(M_X)=0.730$, so $1/g_4^{2}(M_X)=1.370$; and $M_P=3.99\times10^{-1}$. The slope is

$$
\frac{b_0}{8\pi^{2}}=\frac{34/3}{8\pi^{2}}=0.14354 .
$$

**The interval.** $\ln\frac{M_P}{M_X}=\ln\left(5.24\times10^{13}\right)=31.59$, so the shift is

$$
\frac{b_0}{8\pi^{2}}\ln\frac{M_P}{M_X}=0.14354\times31.59=4.534 ,
$$

and

$$
\frac{1}{g_4^{2}(M_P)}=1.370+4.534=5.904
\qquad\Longrightarrow\qquad
g_4^{2}(M_P)=0.1694,\qquad g_4(M_P)=0.412 .
$$

That is the computation behind the corpus's Planck-scale number: one imported value, one rational slope, one logarithm.

**An intermediate scale, as a check — and as a warning.** At $3.27\times10^{-13}$, inside the phase and above the matching point, $\ln(3.27\times10^{-13}/7.61\times10^{-15})=3.759$ and the shift is $+0.540$, so $1/g_4^{2}(3.27\times10^{-13})=1.910$ and $g_4^{2}=0.524$: smaller than at $M_X$, as $b_0>0$ requires, and monotone, which is the whole of the one-loop statement. Continuing the same line to $3.27\times10^{-17}$ gives $1/g^{2}=0.587$ and $g_4^{2}=1.704$ — arithmetic that is correct and physics that is not, because $3.27\times10^{-17}$ lies two and a half decades below $M_{\mathrm{VR}}$. The number is quoted here only to be labelled: below the boundary the line has no referent, which is the subject of the next section.

**The line read backwards.** The same equation locates where $1/g^{2}$ would vanish: $\ln\frac{\mu}{M_X}=-\frac{8\pi^{2}}{b_0}\cdot\frac{1}{g_4^{2}(M_X)}=-9.541$, giving $\mu=5.56\times10^{-19}$. [The pole article](the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine.html) is about why that number is arithmetic and not a scale of nature; here it is only the statement that the line is straight and can be continued in both directions.

## What One Imported Number Buys

**The whole line, and therefore every ratio.** Given $g^{2}(\mu_0)$ — whatever its provenance — the ratio $g^{2}(\mu_1)/g^{2}(\mu_2)$ is fixed for any pair of scales, because the intercept cancels. A theory with a known $b_0$ and one anchored value therefore has *relative* predictions everywhere, and absolute predictions everywhere once the one number is chosen.

**Not a second independent number.** The anchor fixes the height and nothing else. A second measurement at another scale either agrees with the line — a check of $b_0$ — or disagrees, which means the content or the truncation is wrong. That is the sense in which the running *tests* the content: [the content-meter article](the-content-meter-and-the-size-of-the-truncation.html) quantifies how much a second measurement would discriminate.

**Not the truth of the line outside the phase.** The line is the asymptotic one-loop line of the phase in which $b_0$ was computed. Below $M_{\mathrm{VR}}$ the group is different and the line is not the theory's; the corpus's $5.56\times10^{-19}$ pole is exactly a continuation into a region where the line has no referent.

## The Error Ledger

**The import.** A one-per-cent error on $g_4^{2}(M_X)=0.730$ is $0.0073$, which is $0.0137$ in $1/g^{2}$ (since $\delta(1/g^{2})=\delta g^{2}/g^{4}$, and here $g^{4}=0.533$). Carried to the Planck scale, $1/g^{2}=5.904\pm0.014$, so $g_4^{2}(M_P)=0.1694\mp0.0004$: the relative error has fallen from one per cent to a quarter of one per cent. This is the ledger of the *truncation*; it does not include the larger uncertainties of provenance — the three decades of extrapolation and the matching hypothesis — which are not statistical and are recorded in [the primordial coupling article](the-primordial-coupling.html).

**The slope.** $b_0$ is exact at one loop given the content, so the slope carries no error of its own — but it carries the *content's* uncertainty, which is the subject of [the content-meter article](the-content-meter-and-the-size-of-the-truncation.html): a doubling of the scalar index shifts $b_0$ by $\frac23$ and $1/g^{2}(M_P)$ by $0.267$, which is twenty times the import's one-per-cent error. The content, not the measurement, is the dominant uncertainty.

**The truncation.** The two-loop term adds $\frac{2b_1}{(16\pi^{2})^{2}}g^{2}$ to the slope of $1/g^{2}$; over the same interval its relative size is $\frac{b_1}{b_0}\frac{g^{2}}{16\pi^{2}}$, which at $g^{2}=0.730$ is $1.7$ to $7.4$ per cent. [The truncation article](the-content-meter-and-the-size-of-the-truncation.html) works the bracket.

**The moral, in one line.** The extrapolation is not limited by the distance it travels — the logarithm is exact — but by the coefficient's truncation and the content's identity. That is why the corpus states its Planck-scale value as conditional on both, and calls it a computation of the line rather than a prediction of the model.

## Checks

1. **The solution.** Differentiate: $\frac{d(1/g^{2})}{d\ln\mu}=2b_0/16\pi^{2}=b_0/8\pi^{2}$ ✓.
2. **The slope.** $\frac{34/3}{8\pi^{2}}=0.14354$ ✓.
3. **The interval.** $\ln(5.24\times10^{13})=31.59$ ✓.
4. **The shift.** $0.14354\times31.59=4.534$ ✓; $1.370+4.534=5.904$ ✓; $1/5.904=0.1694$ ✓.
5. **Monotonicity.** $g_4^{2}(3.27\times10^{-13})=0.524$, $g_4^{2}(M_X)=0.730$, $g_4^{2}(M_P)=0.169$: falling as the scale rises, as $b_0>0$ requires ✓.
6. **The error.** $\delta(1/g^{2})=\delta g^{2}/g^{4}=0.0073/0.533=0.0137$, conserved along the line ✓; that is $0.23\%$ of $5.904$ ✓.
7. **$\mathrm{SU}(3)$ as the calibration, and its limit.** From $g_s^{2}(M_Z)=1.483$ down to $3.27\times10^{-20}$ the same formula gives $g_s^{2}=6.25$ with three flavours ($b_0/8\pi^{2}=0.1140$) and $3.65$ with six ($0.0887$), against the measured $5.91$: six per cent at one extreme, forty at the other, and the spread is the flavour bookkeeping, which no one-loop line can supply. The formula is calibrated where its content is right and not otherwise ✓.

## Summary

$\mu\,dg/d\mu=-\frac{b_0}{16\pi^{2}}g^{3}$ integrates to a straight line in $1/g^{2}$ with slope $b_0/8\pi^{2}$ and intercept fixed by one measurement. For the primordial phase the slope is $0.14354$ and the line runs from $1.370$ at $M_X$ to $5.904$ at $M_P$, giving $g_4^{2}(M_P)=0.169$; the same line gives $g_4^{2}=0.524$ at $3.27\times10^{-13}$ and $1.70$ at $3.27\times10^{-17}$ (below the boundary, hence arithmetic only), and crosses zero at $5.56\times10^{-19}$.

What one anchored value buys is the whole line and every ratio on it; what it does not buy is the truth of the line outside the phase, the content's identity, or the size of the truncation. The absolute error in $1/g^{2}$ is conserved, so the longest extrapolation is also the most precise in relative terms — and the content, not the measurement, is what limits the answer.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $1/g^{2}(\mu)$ | the linear variable; slope $b_0/8\pi^{2}$ |
| $\frac{b_0}{8\pi^{2}}$ | the slope, $0.14354$ for the primordial content |
| $1.370$, $5.904$ | $1/g_4^{2}$ at $M_X$ and at $M_P$ |
| $\delta(1/g^{2})$ | the import's error, conserved along the line |

## Further Reading

- [The Symbols in the Running](the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html). The quantities being integrated.
- [The Primordial Coupling](the-primordial-coupling.html). The same computation in its model context, with the matching ledger.
- [The Pole at $5.56\times10^{-19}$](the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine.html). The line continued the other way.
- [The Content Meter and the Size of the Truncation](the-content-meter-and-the-size-of-the-truncation.html). The two uncertainties that dominate the import's.
- [Asymptotic Freedom and the Running of the Strong Force](asymptotic-freedom-and-the-running-of-the-strong-coupling.html). The same line, measured.

## A Remark on $\beta$ and $\alpha$

The differential equation at the head of this article is written $\mu\,dg/d\mu=-\frac{b_0}{16\pi^{2}}g^{3}$ and never with a $\beta$. That is not an omission: the object integrated is $1/g^{2}$, and the name of its derivative is not needed to integrate it. The literature calls $\mu\,dg/d\mu$ the beta function; the substitution is one letter in one place, and the corpus's earlier articles make it, which is why a reader coming from them should read their $\beta$ as this derivative.

In the variable $\alpha=g^{2}/4\pi$ the same line reads $1/\alpha(\mu)=1/\alpha(\mu_0)+\frac{b_0}{2\pi}\ln(\mu/\mu_0)$ with slope $1.804$, running from $17.21$ at $M_X$ to $74.19$ at $M_P$; the Planck value $g_4^{2}=0.169$ is $\alpha_4=0.0135$, which is the number the corpus's titles quote, and $g_4^{2}=0.730$ is $\alpha_4=0.058$. The values differ by $4\pi$ and nothing else does: the slope, the shift, the pole and every relative error are the same numbers in either variable.
