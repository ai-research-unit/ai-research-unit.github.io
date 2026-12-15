# __The Direction of the Running: What the Sign of $b_0$ Says, and What It Does Not__


----> <a href="../articles_physics_simplified/the-direction-of-the-running-what-the-sign-of-b-zero-says-and-what-it-does-not_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The sign of $b_0$ fixes the *direction* of the running and nothing else. Positive $b_0$ means $g$ falls as the scale rises — asymptotic freedom — and equivalently that it grows as the scale falls. Negative $b_0$ means the opposite. Neither sign says whether the theory confines, where the coupling becomes strong, or what the spectrum is. This article states the direction, works out why the sign comes out as it does from the competition between the gauge sector and the matter, and then draws the boundary of the inference sharply, because the boundary is where the corpus's most quoted sentence lives.

**Why the article exists.** "Asymptotically free, therefore not confining" and its converse appear in several articles, and the inference is not one step. [The primordial coupling](the-primordial-coupling.html) asserts the first for $\mathrm{SU}(4)$; [the asymptotic-freedom article](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) works the $\mathrm{SU}(3)$ case where the same sign produces confinement. A reader is entitled to see the two reconciled rather than asserted, and to see which of them follows from $b_0$ alone.

**The standing.** A sign, three coefficients, and one inequality. Nothing here is beyond the one-loop formula; the limits of the inference are the article's real content.

## The Sign, From the Formula

**The one-line statement.** With $\mu\,dg/d\mu=dg/d\ln\mu=-\frac{g^{3}}{16\pi^{2}}b_0$,

$$
b_0>0\iff\frac{dg}{d\ln\mu}<0\iff\frac{dg^{2}}{d\ln\mu}<0,
$$

and the reverse for $b_0<0$. The first line is asymptotic freedom; the second is the behaviour the older literature calls infrared slavery, meaning the coupling grows toward long distances. Written for $g^{2}$ directly, the ladder is

$$
\mu\frac{dg^{2}}{d\mu}=2g\,\mu\frac{dg}{d\mu}=-\frac{b_{0}}{8\pi^{2}}g^{4},
$$

the same statement with the loop factor $1/8\pi^{2}=0.01266$ made explicit.

**Where the sign comes from.** $b_0=\frac{11}{3}C_A-\frac43T_RN_f-\frac16T_Sn_s$ is a ledger with one positive entry and two negative ones. The positive entry is the gauge sector's antiscreening: the gluon's own loop and the ghost's make the vacuum *magnify* the charge seen from far away, so the effective coupling grows at long distance. The negative entries are the matter's screening: a fermion or scalar loop polarises the charge away, as in electrodynamics.

**Who wins.** The gauge term is proportional to $C_A$ — the adjoint Casimir, $N$ at $\mathrm{SU}(N)$ — and does not care how much matter there is. The matter terms grow with the content. A group with large $C_A$ and little matter is asymptotically free; enough matter turns the sign around. The edge is

$$
N_f<\frac{11}{2}C_A-\frac14T_Sn_s ,
$$

derived in [the assembly article](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). The number depends on the scalar content, and the corpus's two cases differ: $21$ Dirac flavours at $\mathrm{SU}(4)$ with the Hermitian $\mathbf{15}\oplus\mathbf{1}$ ($T_Sn_s=4$), $22$ at $\mathrm{SU}(4)$ with no scalars, and $16.5$ at $\mathrm{SU}(3)$ with none -- the last being the textbook value, and the one that is not comparable to the first two without the parenthetical.

**The five cases the corpus uses.**

| theory | content | $b_0$ | direction |
| --- | --- | --- | --- |
| primordial $\mathrm{SU}(4)$ | 4 Dirac, one Hermitian $\mathbf{15}\oplus\mathbf{1}$ | $+\frac{34}{3}$ | asymptotically free |
| $\mathrm{SU}(3)$, 6 Dirac | quarks | $+7$ | asymptotically free |
| $\mathrm{SU}(2)_L$ | 6 Dirac doublets, one complex doublet | $+\frac{19}{6}$ | asymptotically free |
| $\mathrm{U}(1)_Y$ | hypercharge-weighted, GUT normalisation | $-\frac{41}{10}$ | not asymptotically free |
| $\mathrm{U}(1)_{\mathrm{em}}$ | one Dirac | $-\frac43$ | not asymptotically free |

## What the Sign Buys

**One: the direction, and with it the end of the line where the pole sits.** Integrating the one-loop equation gives

$$
\frac{1}{g^{2}(\mu)}=\frac{1}{g^{2}(\mu_0)}+\frac{b_0}{8\pi^{2}}\ln\frac{\mu}{\mu_0},
$$

so for $b_0>0$ the reciprocal $1/g^{2}$ decreases as $\mu$ *decreases* and the line crosses zero somewhere below $\mu_0$: the coupling diverges in the infrared extrapolation. For $b_0<0$ the same line crosses zero above $\mu_0$: the Landau pole is in the ultraviolet. The sign of $b_0$ therefore decides not only which way the coupling goes but which end of the line is a boundary. [The pole article](the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine.html) computes both ends for the corpus's numbers.

**Two: the existence of a perturbative window at high energy.** Positive $b_0$ means that at sufficiently high scales the coupling is small and the loop expansion improves with energy. That is what makes a computation at $M_X$ or $m_P$ legitimate while one at the phase boundary is only barely so. The corpus uses this in the opposite direction from the usual worry: its least trustworthy scale is the *lowest* one.

**Three: a one-line answer to "does the force get stronger or weaker?"** — which is what "asymptotically free" is for, and all it is for.

## What the Sign Does Not Buy

**One: confinement.** This is the inference to refuse. $b_0<0$ does not imply confinement — electrodynamics has $b_0=-\frac43$ and does not confine — and $b_0>0$ does not forbid it: $\mathrm{SU}(3)$ has $b_0=7$ and confines. Confinement is a statement about the spectrum and the potential between static charges at long distance; it requires the coupling to become strong *and* the dynamics to do something at strong coupling. The coefficient says only that the coupling grows in the infrared; what it grows into is not in the coefficient.

The confusion is easy to see once stated: $\mathrm{SU}(3)$ is asymptotically free *and* confining because the same sign does both jobs at the two ends of the line. So "asymptotically free" cannot be the reason a theory fails to confine, and it cannot be the reason it confines either — it is a statement about the ultraviolet end only.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Two: the scale at which the coupling becomes strong.** The line's slope is $b_0/8\pi^{2}$ and its intercept is a measurement. The sign fixes the slope's sign; the intercept fixes where the line hits a given value. Neither alone gives a scale. That is why the corpus's $5.56\times10^{-19}$ pole is a computation from an imported $g_4^{2}(M_X)$ and not a consequence of $b_0>0$.

**Three: the absence of a fixed point at two loops.** $b_0>0$ says the one-loop line runs to zero; a two-loop term can produce a fixed point at $g^{*2}=-16\pi^{2}b_0/b_1$ if $b_1$ has the opposite sign, and [the second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) computes where those sit in the corpus's groups. The one-loop sign is not the whole flow.

**Four: anything about the mass spectrum, the phase structure, or the potential.** $b_0$ is a property of the gauge sector's vacuum polarisation. The corpus's phase ends at $M_{\mathrm{VR}}$ because a scalar potential's minimum moves, which is a fact about $V(\Xi)$, not about the running.

## The Corpus's Two Sentences, Reconciled

**"Asymptotically free, therefore no confinement above $M_{\mathrm{VR}}$."** The inference is valid here, but not because asymptotic freedom forbids confinement. It is valid because the phase *ends* — at $M_{\mathrm{VR}}$ the group and the content change, so the $\mathrm{SU}(4)$ line is not the theory's line below that scale — and because at the boundary the coupling is small: $g_4^{2}=0.730$, so $g_4^{2}/16\pi^{2}=0.0046$ and one-loop perturbation theory is good to a few per cent. Two facts, neither of them the sign alone: the boundary exists, and the coupling is small there. [The pole article](the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine.html) makes the second quantitative.

**"$\mathrm{SU}(3)$ confines."** True, and it is a statement about the low-energy theory, not about $b_0=7$. The corpus quotes it as the contrast case: the same arithmetic, a different fate, because the theory exists at the scale where the coupling is strong.

## Checks

1. **The sign.** $b_0>0\Rightarrow dg/d\ln\mu<0$ and $dg^{2}/d\ln\mu<0$ ✓.
2. **The $g^{2}$ form.** $\mu\,dg^{2}/d\mu=2g\,\mu\,dg/d\mu=-b_0g^{4}/8\pi^{2}$ ✓.
3. **The ledger.** $\frac{11}{3}C_A$ against $\frac43T_RN_f+\frac16T_Sn_s$, with $C_A=N$ at $\mathrm{SU}(N)$ ✓.
4. **The edge.** $N_f=\frac{11}{2}C_A-\frac14T_Sn_s$: $16.5$ at $\mathrm{SU}(3)$ with no scalars, $22$ at $\mathrm{SU}(4)$ with none, $21$ at $\mathrm{SU}(4)$ with $T_Sn_s=4$ ✓.
5. **Electrodynamics.** $b_0=-\frac43$, $g^{2}$ rises with energy: $e^{2}$ from $0.0917$ at zero momentum to $0.0975$ at $M_Z$ ✓.
6. **$\mathrm{SU}(3)$.** $b_0=7$, $g_s^{2}$ falls from $5.91$ at $3.27\times10^{-20}$ to $1.48$ at $M_Z$ ✓.
7. **The counterexample pair.** $\mathrm{U}(1)_{\mathrm{em}}$: $b_0<0$, no confinement. $\mathrm{SU}(3)$: $b_0>0$, confinement. Neither sign implies the other property ✓.
8. **The primordial.** $b_0=\frac{34}{3}>0$; $g_4^{2}$ falls from $0.730$ at $M_X$ to $0.166$ at $m_P$ ✓.

## Summary

The sign of $b_0$ fixes the direction of the running and the end of the line at which the coupling diverges; it fixes nothing else. Positive $b_0$ is asymptotic freedom, and it is also the statement that the coupling grows toward the infrared — the same fact read at the other end. Negative $b_0$ is the electrodynamic behaviour, with the divergence in the ultraviolet.

The inference the corpus must not make, and does not make once the two sentences are separated, is from the sign of $b_0$ to confinement or its absence. Electromagnetism and $\mathrm{SU}(3)$ are the two counterexamples and they point in opposite directions; confinement is a statement about strong coupling, and the coefficient only says whether strong coupling is reached.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $b_0>0$ | asymptotic freedom; $g$ falls as $\mu$ rises |
| $b_0<0$ | $g$ rises as $\mu$ rises; Landau pole in the ultraviolet |
| $\frac{11}{2}C_A-\frac14T_Sn_s$ | the flavour edge at which $b_0=0$ |
| $g^{*2}=-16\pi^{2}b_0/b_1$ | the two-loop fixed point, when it exists |
| infrared slavery | the older name for a coupling that grows at long distance; not a synonym for confinement |

## Further Reading

- [The Symbols in the Running](the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html). What $g$, $\mu$ and the loop factor are, and the bare coupling underneath.
- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The three terms whose competition is the sign.
- [Assembling the Coefficient](assembling-the-coefficient-a-check-ladder-that-is-not-self-certifying.html). The flavour edge, at seven contents.
- [The Pole at $5.56\times10^{-19}$](the-pole-at-five-point-five-six-times-ten-to-the-minus-nineteen-and-why-the-phase-does-not-confine.html). Where the divergence sits, and why it is not a scale of the theory.
- [Asymptotic Freedom and the Running of the Strong Force](asymptotic-freedom-and-the-running-of-the-strong-coupling.html). The $\mathrm{SU}(3)$ case, where the same sign confines.

## A Remark on $\beta$ and $\alpha$

This article never used the letter $\beta$. The derivative is written out — $dg/d\ln\mu$ — because the object that appears in the corpus's sentences is the sign of $b_0$, and the sign of a derivative needs no name. The literature's $\beta(g)\equiv\mu\,dg/d\mu$ is that derivative with a letter attached; every statement above translates by substitution, and the letter is deferred here as $\alpha$ is.

Written with $\alpha=g^{2}/4\pi$ instead of $g$, the same equation becomes $\mu\,d\alpha/d\mu=-\frac{b_0}{2\pi}\alpha^{2}$ and its slope $b_0/(2\pi)=1.804$ rather than $b_0/8\pi^{2}=0.1435$. The five $b_0$ values in the table are unchanged, since $b_0$ belongs to the coefficient and not to the variable; and the two measured comparisons become $1/861.023\to1/128.9$ for electromagnetism and $0.47\to0.118$ for $\mathrm{SU}(3)$. Nothing in the argument depends on which variable is used.
