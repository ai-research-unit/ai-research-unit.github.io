# __The Second Coefficient: Why $b_0$ and $b_1$ Are Scheme-Independent__

----> <a href="../articles_physics_simplified/the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The first two coefficients of the beta function are the same in every mass-independent scheme, and the third is not. This article proves the first statement in four lines, states where it fails, gives the known values of $b_1$ at the contents the corpus uses, and then — the reason the article exists — says precisely what the corpus's "two per cent" two-loop estimate is and is not.

**Why the corpus needs it.** [The primordial coupling article](the-primordial-coupling.html) quotes a two-loop correction of about two per cent and derives it from a heuristic: a ten-per-cent coupling times a ratio of coefficients. That number is a calibration — ten per cent at QCD's coupling, scaled to the primordial one — and an order-of-magnitude expectation, not a computation; the difference between the two is the subject of this article's last two sections. A reader who takes the heuristic for a computation will believe the one-loop line is accurate to a part in fifty over fourteen decades; a reader who takes it for nothing will believe the truncation is unquantified. Both are wrong.

**The standing.** Standard theory. The scheme-independence theorem is textbook; the values of $b_1$ are textbook; the honest labelling of an estimate is the corpus's own.

## The Series

**The definition.** With $\beta_{g}=\mu\,dg/d\mu$ and $a\equiv g^{2}/16\pi^{2}$,

$$
\beta_{g}=-g\,a\left(b_{0}+b_{1}a+b_{2}a^{2}+\cdots\right),
$$

or, in the form the corpus quotes,

$$
\beta_{g}=-\frac{g^{3}}{16\pi^{2}}b_{0}-\frac{g^{5}}{(16\pi^{2})^{2}}b_{1}-\frac{g^{7}}{(16\pi^{2})^{3}}b_{2}-\cdots .
$$

The two forms are the same series; the second makes the loop counting explicit, the first makes the scheme argument short.

**Why a series at all.** The beta function is the residue of a pole, and the pole at two loops is a sum of diagrams whose number grows; the series is the loop expansion of that residue. Its coefficients are the only quantities in the running that do not depend on the scale, since every scale dependence has been absorbed into the couplings.

**In terms of $2\pi\alpha_u$.** With $2\pi\alpha_u=g^{2}/4\pi$,

$$
\beta_{2\pi\alpha_u}\equiv\frac{d2\pi\alpha_u}{d\ln\mu}=-\frac{b_{0}}{2\pi}(2\pi\alpha_u)^{2}-\frac{b_{1}}{8\pi^{2}}(2\pi\alpha_u)^{3}-\cdots ,
$$

which is the form in which the two-loop fixed point is read below.

## The Scheme Argument, in Four Lines

**A change of scheme is a redefinition of the coupling.** Two mass-independent schemes are related by a series with no dimensionful parameter:

$$
g'=g\left(1+\kappa_{1}a+\kappa_{2}a^{2}+\cdots\right),
\qquad a=\frac{g^{2}}{16\pi^{2}} .
$$

**The chain rule.** Since $g'$ is a function of $g$ and both run with $\mu$,

$$
\beta'(g')=\frac{dg'}{dg}\,\beta(g)=\left(1+3\kappa_{1}a+\cdots\right)\left(-g\,a\,b_{0}-g\,a^{2}b_{1}-\cdots\right).
$$

**The expansion, collecting $a^{2}$.** The bracket multiplies out to

$$
\beta'(g')=-g\,a\,b_{0}-g\,a^{2}\left(b_{1}+3\kappa_{1}b_{0}\right)+\cdots ,
$$

so the second coefficient has apparently shifted by $3\kappa_{1}b_{0}$.

**And the shift cancels when the answer is written in terms of $g'$.** Inverting the redefinition, $g=g'(1-\kappa_{1}a'+\cdots)$, so the *first* term also acquires an $a'^{2}$ piece:

$$
-g\,a\,b_{0}=-g'\,a'\,b_{0}+3\kappa_{1}g'\,a'^{2}b_{0}+\cdots .
$$

Adding the two, the $\kappa_{1}b_{0}$ terms cancel exactly:

$$
\boxed{\;\beta'(g')=-g'\,a'\,b_{0}-g'\,a'^{2}b_{1}+\cdots\;}
$$

**What the cancellation means.** The coefficient $b_{1}$ is unchanged, and $b_{0}$ was unchanged at the previous order by the same mechanism one order down. The mechanism is not an accident of the first two orders: it is that a scheme change is a coordinate change on the space of couplings, and the first two coefficients of a vector field's expansion at a zero are coordinate-invariant in the sense that the *location* and the *slope ratio* are, while the next coefficient is not.

**Where it fails, and why exactly there.** At third order the same computation produces a residual $\kappa_{1}$-dependent term, because the shift from $\beta$'s third term, from the first term's expansion to third order, and from the second term's expansion to second order no longer align: three contributions, two cancellations. Hence $b_{2}$ is scheme-dependent, and so is every statement built on it — the location of a Landau pole in a named scheme, the value of $\Lambda_{\mathrm{QCD}}$, and the size of a "two-loop correction" quoted without a scheme.

## The Values

**Pure Yang–Mills.** $b_{0}=\frac{11}{3}C_{A}$ and

$$
b_{1}=\frac{34}{3}C_{A}^{2},
$$

the coefficient of the two-loop vacuum polarisation in a theory with no matter. At $\mathrm{SU}(3)$ that is $102$ and at $\mathrm{SU}(4)$ it is $\frac{544}{3}=181.333$.

**QCD with $N_f$ Dirac flavours.** With $T_R=\frac12$,

$$
b_{1}=\frac{34}{3}C_{A}^{2}-\frac{20}{3}C_{A}T_{R}N_{f}-4C_{F}T_{R}N_{f}
=102-\frac{38}{3}N_{f}\quad\text{at }\mathrm{SU}(3),
$$

so $b_{1}=26$ at $N_f=6$, $38.667$ at $N_f=5$, and $b_{1}=0$ at $N_{f}=\frac{102\cdot3}{38}=8.0526$.

**Super-Yang–Mills.** The exact NSVZ beta function is

$$
\beta_{g}=-\frac{3C_{A}g^{3}}{16\pi^{2}}\cdot\frac{1}{1-\dfrac{C_{A}g^{2}}{8\pi^{2}}}
=-\frac{3C_{A}g^{3}}{16\pi^{2}}-\frac{6C_{A}^{2}g^{5}}{(16\pi^{2})^{2}}-\cdots ,
$$

so $b_{0}=3C_{A}$ and $b_{1}=6C_{A}^{2}$. This is the only case in which both coefficients are known from an exact expression, and it is the check that fixes the normalisation of $b_1$: a reader who obtains $3C_A^2$ or $12C_A^2$ has the $16\pi^2$ bookkeeping wrong.

**What the corpus does not quote.** The two-loop coefficient of the primordial phase needs the adjoint scalar's two-loop contribution, which this article does not compute; the value quoted for QCD has no scalar, and the value for pure Yang–Mills has no matter. That omission is stated rather than papered over, and it is the reason the corpus's two-loop number is an estimate.

## The Conformal Window

**The two-loop zero.** Solving $\beta_{2\pi\alpha_u}=0$ at two loops,

$$
2\pi\alpha_u^{*}=-\frac{4\pi b_{0}}{b_{1}},
$$

which is positive and physical exactly when $b_{0}$ and $b_{1}$ have opposite signs. With $b_{0}=11-\frac23N_{f}$ and $b_{1}=102-\frac{38}{3}N_{f}$ at $\mathrm{SU}(3)$:

| $N_f$ | $b_{0}$ | $b_{1}$ | $2\pi\alpha_u^{*}$ |
| --- | --- | --- | --- |
| $6$ | $7$ | $26$ | none (both positive: asymptotically free, and free in the infrared) |
| $9$ | $5$ | $-12$ | $5.236$ |
| $12$ | $3$ | $-50$ | $0.754$ |
| $16$ | $+\frac13$ | $-\frac{302}{3}$ | $0.0416$ |

**The window's edges.** $b_{1}=0$ at $N_{f}=8.0526$ and $b_{0}=0$ at $N_{f}=16.5$: between them the two-loop line is asymptotically free in the ultraviolet and has an infrared fixed point, which is the perturbative form of the Banks–Zaks window. The upper edge is exact at one loop and the lower edge's *location* is a two-loop, scheme-independent statement; that the window's true lower edge sits there is not — the boundary of the conformal window is set by the onset of chiral symmetry breaking, a strong-coupling question that the vanishing of $b_1$ estimates and does not fix. The window's existence is one of the few qualitative facts about a strongly coupled theory that perturbation theory settles; its exact width is not among them.

**Why the corpus cares and does not use it.** The primordial phase has $N_f=4$ and one scalar at $\mathrm{SU}(4)$: $b_0=\frac{34}{3}$, far from any zero, and the window plays no role. It is included because a reader who has $b_1$ will ask, and because the window is the cleanest demonstration that $b_1$ is *used* rather than merely quoted.

## The Two-Loop Estimate, Labelled

**What the corpus says.** The primordial coupling's two-loop correction is estimated at "about two per cent" from a calibration: at $\alpha_s\approx0.3$ the known QCD two-loop correction is about ten per cent, the relative size of the second term scales with $2\pi\alpha_u$, and so at $\alpha_4(M_X)=0.058$ it is $10\%\times0.058/0.3\approx2\%$. Read in the $\pi$ normalisation the same estimate is $b_1a/b_0$ with $a=\alpha_u/2\approx0.0046$ and $b_1/b_0$ of order five: about two per cent at the matching scale, growing logarithmically upward. The numerator $0.058$ is the coupling, the denominator $0.3$ is QCD's coupling where the ten per cent is measured, and neither is a fitted constant.

**What it is not.** It is not a computation: no diagram was evaluated, the scalar's two-loop term is absent, and the coefficient $b_1$ of the primordial content is not quoted anywhere in the corpus. A reader who wants the number to two digits must evaluate the two-loop vacuum-polarisation topologies with the adjoint scalar — the four listed below — in a stated scheme, and match at a stated scale.

**What it is good for.** Three things, and they are worth stating because a heuristic with a stated purpose is not a defect. It says the truncation error at $M_X$ is small compared with the one-loop term. It says the error grows with $\ln\mu$ at a rate that the same heuristic estimates. And it says the qualitative conclusions — the sign, the monotonicity, the absence of a Landau pole above the phase boundary — do not depend on the second term, because a few per cent cannot change a sign or move a zero by a factor.

**How to make it a computation.** The three steps, in order, so that the gap is visible rather than described: evaluate the two-loop vacuum polarisation with a real adjoint scalar (the diagrams are the gauge-gauge, gauge-ghost, gauge-fermion and gauge-scalar two-loop topologies); extract the pole in a stated scheme; and add $-\frac{g^5}{(16\pi^2)^2}b_1$ to the running with $b_1$ in that scheme. Nothing in this list is beyond a standard calculation; all of it is beyond a footnote, which is why the corpus's number stays a heuristic until someone does it.

## Checks

1. **The cancellation.** $\left(1+3\kappa_{1}a\right)\left(-b_{0}-b_{1}a\right)$ plus the $g\to g'$ inversion's $+3\kappa_{1}b_{0}a^{2}$: the $a^{2}$ terms cancel identically.
2. **The pure Yang–Mills value.** $\frac{34}{3}C_A^{2}$: $102$ at $\mathrm{SU}(3)$, $181.333$ at $\mathrm{SU}(4)$.
3. **The QCD values.** $26$ at $N_f=6$; $38.667$ at $N_f=5$; zero at $8.0526$.
4. **The NSVZ check.** $b_{0}=3C_A$, $b_{1}=6C_A^{2}$, from the exact expression's expansion.
5. **The fixed point.** $2\pi\alpha_u^{*}=-\frac{4\pi b_{0}}{b_{1}}$: $0.754$ at $N_f=12$, $5.236$ at $N_f=9$.
6. **The window's edges.** $8.0526$ and $16.5$.
7. **The heuristic's order.** $a(M_X)=0.058/4\pi=0.0046$; with $b_1/b_0\approx5$ — QCD's own ratio at five flavours — $b_{1}a/b_{0}\approx0.023$: some two per cent, which is the estimate's content.

## Summary

$b_0$ and $b_1$ are scheme-independent because a scheme change is a coordinate change on the coupling space and the first two coefficients of the expansion at a zero survive it; $b_2$ does not, and neither does any quantity built on it.

The values are known: $\frac{34}{3}C_A^2$ for pure Yang–Mills, $102-\frac{38}{3}N_f$ for QCD, $6C_A^2$ for super-Yang–Mills. At two loops the running acquires a fixed point $2\pi\alpha_u^{*}=-4\pi b_0/b_1$, and the window between $8.0526$ and $16.5$ flavours is where it is physical.

The corpus's "about two per cent" is an order-of-magnitude estimate, not a computation: no primordial $b_1$ is quoted, no diagram was evaluated, and the qualitative conclusions do not depend on it. The article's contribution is to say so in the same place where it gives the values that would make it a computation.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $b_0,b_1,b_2$ | the coefficients of $\beta_{g}=-g\,a(b_0+b_1a+b_2a^{2}+\cdots)$ |
| $a$ | $g^{2}/16\pi^{2}$ |
| $\kappa_{1}$ | the first coefficient of a scheme change, $g'=g(1+\kappa_{1}a+\cdots)$ |
| $2\pi\alpha_u^{*}$ | the two-loop fixed point, $-4\pi b_{0}/b_{1}$ |
| NSVZ | the exact super-Yang–Mills beta function |

## Further Reading

- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). $b_0$ itself.
- [Assembling the Coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). What the one-loop ladder cannot test.
- [The Primordial Coupling](the-primordial-coupling.html). The article whose two-loop estimate this one labels.
- [Asymptotic Freedom and the Running of the Strong Coupling](asymptotic-freedom-and-the-running-of-the-strong-coupling.html). $b_1$ in QCD, with measured numbers.
- [The Renormalization Group in Biquaternionic Form](the-renormalization-group-in-biquaternionic-form.html). Fixed points, of which $2\pi\alpha_u^{*}$ is the two-loop instance.
