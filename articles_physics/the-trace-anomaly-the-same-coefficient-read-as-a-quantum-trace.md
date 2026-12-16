# __The Trace Anomaly: The Same Coefficient Read as a Quantum Trace__


----> <a href="../articles_physics_simplified/the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The energy-momentum trace of a gauge theory is not zero in the quantum theory even when it is zero classically. It is proportional to the logarithmic derivative of the coupling:

$$
\Theta_{\imath,\imath}\supset\frac12\frac{d\ln g}{d\ln\mu}\,F_{a,\imath\jmath}F_{a,\imath\jmath}
=-\frac{b_0g^{2}}{32\pi^{2}}F_{a,\imath\jmath}F_{a,\imath\jmath},
$$

so the *same* $b_0$ that fixes the direction of the running fixes the size of the conformal anomaly. The object multiplying $F^{2}$ is half the derivative of $\ln g$ — the running rate itself, scaled — and no new coefficient is introduced by the anomaly. Read in units of the gauge Lagrangian density $-\frac14F^{2}$ the coefficient is $+\frac{b_0g^{2}}{8\pi^{2}}$ — which is also $d\ln g^{-2}/d\ln\mu$, the logarithmic rate at which the inverse coupling runs. Two names — asymptotic freedom and the trace anomaly — for one number, evaluated at one coupling.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Why the article exists.** [Minimal coupling and the total action](minimal-coupling-and-the-total-action-with-the-primordial-model.html) uses this identity in one sentence — "the same number that makes the primordial force asymptotically free makes it trace-anomalous" — as the reason the primordial phase gravitates differently from the broken one. That sentence is doing real work and deserves its own derivation, its normalisation stated, and its numerical size fixed: $0.105$ for the primordial content at $M_X$, against $0.67$ for $\mathrm{SU}(3)$ at $3.27\times10^{-20}$. The vacuum ledger the anomaly sits in belongs to [The Primordial Vacuum](the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html) and is not repeated here; what this article adds is the identity with the running rate, the arithmetic of the normalisation, and the flavour correction that moves QCD's comparison number from $0.56$ to $0.67$.

**The standing.** The anomaly's existence is a theorem; its coefficient is $b_0$ by that theorem. The article's contributions are the normalisation ledger, the numbers in the corpus's two phases, and the boundary of what the number says.

## The Relation and the Normalisation

**The theorem.** A classical theory with no dimensionful parameter has a traceless energy-momentum tensor. The quantum theory does not: the renormalisation that makes the coupling finite introduces a scale, and the trace acquires

$$
\Theta_{\imath,\imath}=\frac12\frac{d\ln g}{d\ln\mu}F_{a,\imath\jmath}F_{a,\imath\jmath}+\sum_{f}m_f\bar q_fq_f ,
$$

the first term the gauge anomaly and the second the explicit breaking by masses. In the primordial phase the fermions are massless above $M_{\mathrm{VR}}$, so the second term is absent. That does not make the trace the anomaly alone: the scalar sector contributes a classical trace of its own, and [the minimal-coupling article](minimal-coupling-and-the-total-action-with-the-primordial-model.html) shows it to be the whole of the classical trace above $M_{\mathrm{VR}}$, the fifteen gauge fields and the eight Weyl fields each contributing nothing because they are massless. At the conformal point — $\xi_{1}=\frac16$, $\xi_{2}=0$, potential quartic — that classical scalar trace vanishes on shell, and the anomaly is what remains at nonzero field strength. That is the precise form of the two phases' "different gravitating objects".

**The algebra, with the $4\pi$ made explicit.** With $dg/d\ln\mu=-\frac{g^{3}}{16\pi^{2}}b_0$ and $\frac12\frac{d\ln g}{d\ln\mu}=\frac{1}{2g}\frac{dg}{d\ln\mu}$,

$$
\frac{1}{2g}\frac{dg}{d\ln\mu}=-\frac{b_0g^{2}}{32\pi^{2}},
$$

so

$$
\Theta_{\imath,\imath}=-\frac{b_0g^{2}}{32\pi^{2}}F^{2}
=\left(\frac{b_0g^{2}}{8\pi^{2}}\right)\left(-\frac14F^{2}\right)
=\frac{b_0g^{2}}{8\pi^{2}}\,\mathcal L_{\text{gauge}} .
$$

The factor four is the one between $F_{a,\imath\jmath}F_{a,\imath\jmath}$ and its Lagrangian density. Every author who writes $\Theta\supset cF^{2}$ and every author who writes $\Theta\supset c'\mathcal L$ is quoting the same physics; the corpus quotes the coefficient of the *density*, $\frac{b_0g^{2}}{8\pi^{2}}$, because that is the normalisation-independent statement and because it also equals a running quantity:

$$
\frac{b_0g^{2}}{8\pi^{2}}=g^{2}\frac{d}{d\ln\mu}\frac{1}{g^{2}}=\frac{d\ln g^{-2}}{d\ln\mu}.
$$

A reader with the $\frac{1}{32\pi^{2}}$ convention who wants the corpus's number multiplies by four; the physics is unaffected and the arithmetic is one line.

**The sign, read physically.** For $b_0>0$ and $F^{2}>0$ the coefficient of $F^{2}$ is negative, so the anomaly *lowers* the trace by $\frac{b_0g^{2}}{8\pi^{2}}$ of the classical field trace $-\frac14F^{2}$. Split as a vacuum piece — the only split in which a trace fixes an energy density, since a vacuum has $p=-\rho$ and therefore $\Theta=4\rho$ — the anomaly's contribution to the vacuum energy is $\rho_{\mathrm{anom}}=\frac14\Theta<0$. It lowers the vacuum energy, by $\frac{b_0g^{2}}{8\pi^{2}}$ of the classical magnitude, and that is the sign the $\mathrm{SU}(3)$ vacuum has: its energy density is negative, which is the statement that its bag constant is positive. A strongly coupled gauge field deepens the vacuum; a weakly coupled one barely moves it.

## The Numbers, in the Corpus's Two Theories

**At the primordial matching scale.** $b_0=\frac{34}{3}$ and $g_4^{2}(M_X)=0.730$:

$$
\frac{b_0g_4^{2}}{8\pi^{2}}=\frac{11.3333\times0.730}{78.957}=0.1048 ,
$$

and the coefficient of $F^{2}$ is $-\frac{0.1048}{4}=-0.0262$.

**At the $\mathrm{SU}(3)$ scale.** Here the flavour count must match the scale, and this is where a factor of two in the literature comes from. At $3.27\times10^{-20}$ only three flavours are active, so $b_0=11-\frac23\times3=9$, and with $g_s^{2}(3.27\times10^{-20})\approx5.91$,

$$
\frac{b_0g_s^{2}}{8\pi^{2}}=\frac{9\times5.906}{78.957}=0.673 .
$$

At $M_Z$ with five flavours, $b_0=\frac{23}{3}$ and $g_s^{2}=1.483$, giving $0.144$. The often-quoted $0.56$ is $b_0=7$ — six flavours — evaluated with the $3.27\times10^{-20}$ coupling, and it mixes two scales' content; the correct three-flavour value at that scale is $0.67$. The comparison the corpus needs is unaffected in direction and affected by about $20\%$ in size.

**Electrodynamics, for scale.** $b_0=-\frac43$ and $e^{2}=0.0917$: $\left|b_0g^{2}/8\pi^{2}\right|=1.5\times10^{-3}$. The anomaly exists there and is seventy times smaller than the primordial one, which is why nobody quotes it.

| theory | $b_0$ | $g^{2}$ | $\frac{b_0g^{2}}{8\pi^{2}}$ |
| --- | --- | --- | --- |
| primordial $\mathrm{SU}(4)$ at $M_X$ | $\frac{34}{3}$ | $0.730$ | $0.105$ |
| $\mathrm{SU}(3)$ at $3.268\times10^{-20}$, 3 flavours | $9$ | $5.91$ | $0.673$ |
| $\mathrm{SU}(3)$ at $M_Z$, 5 flavours | $\frac{23}{3}$ | $1.483$ | $0.144$ |
| $\mathrm{U}(1)_{\mathrm{em}}$ at low energy | $-\frac43$ | $0.0917$ | $1.5\times10^{-3}$ |

## What the Number Says, and What It Does Not

**Says: the phase is trace-anomalous in proportion to how strongly it runs.** The anomaly is the quantum violation of scale invariance, and its coefficient is the running coefficient. In the primordial phase that coefficient is $0.105$ — small, but nonzero, and it is the *whole* of the quantum trace, in the sense that nothing else quantum survives at nonzero field strength: the fermions are massless and the scalar's classical trace vanishes at the conformal point. The quantum trace is therefore present above $M_{\mathrm{VR}}$, and it is small by the same factor that makes the phase perturbative — which is a different statement from saying that the phase's trace is zero. It is zero at the vacuum, where $V(0)=0$ and $F=0$; it is not zero in a configuration with a field strength.

**Says: the anomaly is scheme-independent, because $b_0$ is.** [The second-coefficient article](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) proves that $b_0$ and $b_1$ do not depend on the renormalisation scheme; the anomaly's coefficient therefore does not either, even though the trace operator itself mixes under renormalisation.

**Does not say: that the vacuum has a source.** At the perturbative vacuum $F=0$, so the anomaly vanishes there. [The broken-vacuum article](the-broken-vacuum-the-matrix-direction-id-the-negative-minimum-and-the-classical-source.html) makes this the centre of its ledger: the anomaly is not a vacuum energy, and the phase distinction is the vacuum stress, not the trace. A reader who takes "the anomaly is where mass comes from" as a statement about the vacuum has moved one step past what the formula says.

**Does not say: where the mass comes from, by itself.** In $\mathrm{SU}(3)$ the anomaly's contribution to the nucleon mass is $\frac{1}{2g}\frac{dg}{d\ln\mu}\langle G^{2}\rangle$ with the Euclidean sign convention for $\langle G^{2}\rangle$, and the numerical statement involves a matrix element — [the hadron-structure article](hadron-structure-from-qcd-the-bound-state-problem.html) carries that ledger. The coefficient $0.67$ is the size of the running's contribution per unit field strength, not a mass fraction.

**Does not say: there is a mass gap.** An anomaly is an operator statement about a trace; a gap is a spectral statement. They are related in $\mathrm{SU}(3)$ by dynamics, not by the formula.

## Checks

1. **The algebra.** $\frac{1}{2g}\frac{dg}{d\ln\mu}=-\frac{b_0g^{2}}{32\pi^{2}}$ ✓, since $\frac{d\ln g}{d\ln\mu}=-\frac{b_0g^{2}}{16\pi^{2}}$.
2. **The factor of four.** $-\frac{b_0g^{2}}{32\pi^{2}}F^{2}=\frac{b_0g^{2}}{8\pi^{2}}\left(-\frac14F^{2}\right)$ ✓.
3. **The identity.** $\frac{d\ln g^{-2}}{d\ln\mu}=g^{2}\frac{d(g^{-2})}{d\ln\mu}=g^{2}\frac{b_0}{8\pi^{2}}$ ✓ — the same expression ✓.
4. **The primordial number.** $11.3333\times0.730/78.957=0.1048$ ✓.
5. **$\mathrm{SU}(3)$ at $3.27\times10^{-20}$.** $b_0=9$, $9\times5.906/78.957=0.673$ ✓; the five-flavour value at $M_Z$ is $0.144$ ✓.
6. **Electrodynamics.** $\frac43\times0.0917/78.957=1.5\times10^{-3}$ ✓.
7. **The sign.** $b_0>0$ gives a positive coefficient of the Lagrangian density, the bag-constant sign for a positive field energy ✓.
8. **The scheme.** $b_0$ is scheme-independent; hence the anomaly's coefficient is ✓.

## Summary

The trace anomaly is $\Theta_{\imath,\imath}\supset\frac{1}{2g}\frac{dg}{d\ln\mu}F^{2}=-\frac{b_0g^{2}}{32\pi^{2}}F^{2}$, which in units of the gauge Lagrangian density is $\frac{b_0g^{2}}{8\pi^{2}}$ — the same number as $d\ln g^{-2}/d\ln\mu$. The primordial phase's value is $0.105$ at $M_X$; $\mathrm{SU}(3)$'s is $0.673$ at $3.27\times10^{-20}$ with the three flavours that are active there; electromagnetism's is $1.5\times10^{-3}$.

The anomaly is the quantum breaking of scale invariance, its coefficient is the running coefficient, and it is scheme-independent because that coefficient is. What it is not is a vacuum source — it vanishes at $F=0$ — nor a mass fraction, nor a mass gap. The one coefficient is read twice, and both readings are the same number at the same coupling.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Theta_{\imath,\imath}$ | the trace of the energy-momentum tensor |
| $\frac{1}{2g}\frac{dg}{d\ln\mu}$ | the anomaly's coefficient; $-\frac{b_0g^{2}}{32\pi^{2}}$ |
| $\frac{b_0g^{2}}{8\pi^{2}}$ | the coefficient in units of $-\frac14F^{2}$; equals $d\ln g^{-2}/d\ln\mu$ |
| $0.105$, $0.673$, $0.144$ | primordial at $M_X$; $\mathrm{SU}(3)$ at $3.27\times10^{-20}$ (3 flavours); $\mathrm{SU}(3)$ at $M_Z$ (5 flavours) |

## Further Reading

- [Minimal Coupling and the Total Action](minimal-coupling-and-the-total-action-with-the-primordial-model.html). The phase distinction the anomaly sits inside.
- [The Broken Vacuum](the-broken-vacuum-the-matrix-direction-id-the-negative-minimum-and-the-classical-source.html). Why the anomaly is not a vacuum source.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). The scheme-independence inherited by the anomaly.
- [The Symbols in the Running](the-symbols-in-the-running-g-mu-g-zero-and-where-the-four-pi-comes-from.html). $g$, $\mu$, the loop factor, and the bare coupling.
- [Hadron Structure from QCD](hadron-structure-from-qcd-the-bound-state-problem.html). The anomaly's matrix element, and the mass fraction.

## A Remark on $\beta$ and $\alpha$

The anomaly's coefficient is written above as $\frac{1}{2g}\frac{dg}{d\ln\mu}$, which is the running rate divided by $g$ — the derivative itself, not a name for it. The literature usually writes the same object as $\frac{\beta(g)}{2g}$ and calls it the anomaly's beta-function coefficient; that is the same expression with one letter substituted, and the corpus's earlier articles use it. The article's point stands in either notation: the anomaly is the same $b_0$ that sets the direction of the running, read as a trace rather than as a flow.

With $\alpha=g^{2}/4\pi$ the coefficient reads $\frac{b_0\alpha}{2\pi}$ — the form the corpus and the QCD literature usually quote — and the coefficient of $F^{2}$ reads $-\frac{b_0\alpha}{8\pi}$. The numbers are unchanged, because $\Theta$ is: $0.105$ at $M_X$, $0.67$ at $3.27\times10^{-20}$, $0.144$ at $M_Z$. That is the point of the rescaling — it moves factors of $4\pi$ between the coupling and its normalisation, and leaves every physical coefficient where it was.
