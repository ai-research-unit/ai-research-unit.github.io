# __The Running of the Higgs Quartic: The Gauge and Scalar Contributions Without a Top Loop__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-running-of-the-higgs-quartic-the-gauge-and-scalar-contributions-without-a-top-loop_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** In the bosonic electroweak model the Higgs quartic runs under the scalar and gauge contributions only. The Standard Model terms proportional to the top Yukawa $y_t$ are absent, as are all colour terms. Since $y_t$ is the source of the negative term that drives the Standard Model quartic toward instability at high scales, the bosonic quartic remains positive and grows toward a Landau pole instead of crossing zero.

**The answer.** With $t=\ln\mu$,

$$
\boxed{\;
16\pi^2\frac{d\lambda}{dt}
=24\lambda^2-\left(9g^2+3g_{\mathrm Y}^2\right)\lambda
+\frac{3}{8}\left[2g^4+\left(g^2+g_{\mathrm Y}^2\right)^2\right],\;}
$$

together with

$$
16\pi^2\frac{dg}{dt}=-\frac{43}{6}g^3,\qquad
16\pi^2\frac{dg_{\mathrm Y}}{dt}=+\frac{1}{6}g_{\mathrm Y}^3 .
$$

There is no $+12\lambda y_t^2-6y_t^4$ term and no colour term.

## The Beta Function

The quartic beta function has three bosonic pieces:

1. **Scalar loop:** $24\lambda^2$. This is the quartic part of the one-doublet beta function; it is positive and drives $\lambda$ upward at large $\lambda$.
2. **Gauge-scalar mixing:** $-(9g^2+3g_{\mathrm Y}^2)\lambda$. The gauge-boson loops renormalise the scalar wave function and the quartic.
3. **Gauge quartics:** $\frac{3}{8}[2g^4+(g^2+g_{\mathrm Y}^2)^2]=\frac{3}{8}[3g^4+2g^2g_{\mathrm Y}^2+g_{\mathrm Y}^4]$. These come from the $W$ and $Z$ loops and are positive.

The parent Standard Model adds $+12\lambda y_t^2-6y_t^4$ from the top quark (with colour multiplicity three already included in the top coefficient). Both terms are absent here. There is no bottom, charm or other Yukawa contribution because there are no Yukawa couplings at all.

## Numerical Running

At a reference scale where

$$
\lambda\simeq0.129,\qquad g\simeq0.652,\qquad g_{\mathrm Y}\simeq0.357,
$$

the gauge and scalar terms give

$$
16\pi^2\beta_g\simeq-1.984,\qquad
16\pi^2\beta_{g_{\mathrm Y}}\simeq0.00761,\qquad
16\pi^2\beta_\lambda\simeq0.1068,
$$

i.e.

$$
\beta_g\simeq-0.0126,\qquad
\beta_{g_{\mathrm Y}}\simeq4.8\times10^{-5},\qquad
\beta_\lambda\simeq6.8\times10^{-4}.
$$

The $\mathrm{SU}(2)_L$ coupling decreases with scale (the bosonic contribution is asymptotically free; the coefficient $-43/6$ is pure gauge $-22/3$ plus scalar $+1/6$). The hypercharge coupling increases slowly (scalar trace $+1/6$). The quartic increases: the scalar and gauge-quartic terms outweigh the negative gauge-scalar mixing at the reference point.

## The Trajectory

There are two qualitatively different regimes:

- **Small $\lambda$.** The gauge-quartic term $\frac{3}{8}[3g^4+2g^2g_{\mathrm Y}^2+g_{\mathrm Y}^4]>0$ keeps $16\pi^2\beta_\lambda$ positive even when $\lambda$ is tiny. At $\lambda=0$ the gauge-boson loops generate a positive quartic.
- **Large $\lambda$.** The $24\lambda^2$ term dominates and $\lambda$ grows rapidly toward a Landau pole.

Consequently, for a positive starting value the bosonic quartic never runs negative in the one-loop approximation: there is no top-driven instability. The price is a Landau pole at very high scale, where the one-loop description breaks down and new physics or strong coupling is required. The absence of the top loop also means there is no scale at which the quartic crosses zero and no metastability window of the Standard Model type.

## The Origin of the Terms

The one-loop beta function of the quartic is obtained from the divergent parts of the one-loop four-point Higgs amplitude and the Higgs wave-function and mass renormalisations. The scalar contribution $24\lambda^2$ comes from the box, triangle and bubble diagrams with four external Higgs legs and internal Higgs/Goldstone lines; in the normalization $V=\lambda(H^\dagger H-v^2/2)^2=\lambda(H^\dagger H)^2+\cdots$, the scalar term is twice the value for a single real scalar theory, reflecting the four real components of the doublet. The gauge-scalar term $-(9g^2+3g_{\mathrm Y}^2)\lambda$ comes from the diagrams with external Higgs legs attached to gauge-boson loops and from the gauge corrections to the Higgs wave function and vacuum expectation value. The gauge-quartic term $\frac{3}{8}[2g^4+(g^2+g_{\mathrm Y}^2)^2]$ comes from the pure gauge loops with the Higgs quartic generated by the gauge interactions; it is positive because the gauge-boson loops generate a positive $h^4$ term in the effective potential.

The Standard Model adds the top-Yukawa terms $+12\lambda y_t^2-6y_t^4$ (with the colour factor three included in the top contribution) and the Yukawa contributions of the other fermions. The $+12\lambda y_t^2$ term is positive and the $-6y_t^4$ term is negative; at the physical top Yukawa $y_t\approx0.99$ the negative term dominates at high scale and drives $\lambda$ toward zero and then negative, producing the metastability of the Standard Model vacuum. In the bosonic model $y_t=0$ and there are no Yukawa couplings at all; both terms are absent and the quartic has no negative fermionic contribution.

The gauge beta functions are also purely bosonic:

$$
16\pi^2\frac{dg}{dt}=-\frac{43}{6}g^3,
\qquad
16\pi^2\frac{dg_{\mathrm Y}}{dt}=+\frac{1}{6}g_{\mathrm Y}^3.
$$

The $\mathrm{SU}(2)_L$ coefficient $-43/6$ is the sum of the pure Yang–Mills term $-22/3$ and the complex scalar doublet contribution $+1/6$ (for one complex doublet with four real components in the fundamental representation); the Standard Model would add the fermion contribution $+4/3$? With the colour and generation content the net is $-19/6$. The hypercharge coefficient $+1/6$ comes from the scalar hypercharge trace; the fermions would contribute a negative term and change the sign to $+41/6$ in the Standard Model. The bosonic traces are computed with the hypercharge assignments of the doublet $Y=1/2$ and the gauge generators normalized so that $\mathrm{tr}\,T_{a}T_{b}=\frac12\delta_{ab}$; the scalar contribution to the hypercharge beta function is $+\frac{1}{6}$ for one complex doublet.

## Solving the Running Numerically

At the reference scale chosen in the article, $\lambda\simeq0.129$, $g\simeq0.652$, $g_{\mathrm Y}\simeq0.357$, the one-loop coefficients evaluate to

$$
16\pi^2\beta_g\simeq-1.984,\qquad
16\pi^2\beta_{g_{\mathrm Y}}\simeq0.00761,\qquad
16\pi^2\beta_\lambda\simeq0.1068,
$$

so $\beta_g\simeq-0.0126$, $\beta_{g_{\mathrm Y}}\simeq4.8\times10^{-5}$ and $\beta_\lambda\simeq6.8\times10^{-4}$. The negative $\beta_g$ means $g$ decreases with increasing scale: the bosonic electroweak $\mathrm{SU}(2)_L$ coupling is asymptotically free in this category because the scalar screening is weaker than the gauge antiscreening. The hypercharge coupling increases slowly because the scalar screening dominates. The quartic increases because at $\lambda=0.129$ the positive scalar and gauge-quartic terms exceed the negative gauge-scalar mixing.

The one-loop equations can be integrated from the electroweak scale to high scales. Since $g$ decreases logarithmically and $g_{\mathrm Y}$ grows slowly, the gauge quartics decrease in the ultraviolet, while the $24\lambda^2$ term grows; for any positive initial $\lambda$ the quartic turns upward and eventually diverges at a Landau pole. The scale of the pole depends on the initial value: a larger $\lambda$ reaches the pole sooner. For a small initial $\lambda$, the gauge-quartic term keeps $\lambda$ from running negative and pushes it upward; there is no trajectory that crosses zero from positive to negative because the quadratic term in $\beta_\lambda$ is positive and the gauge-quartic term is positive at $\lambda=0$. Thus the bosonic quartic is globally stable in the one-loop approximation for positive initial values, and the only ultraviolet fate is strong coupling at the Landau pole.

## The Landau Pole and the Limits of the One-Loop Description

The Landau pole occurs when $\lambda$ becomes of order $16\pi^2/24\sim 4\pi$, at which point the one-loop expansion breaks down and higher-loop terms become comparable. In the bosonic model there is no top quark to induce a zero crossing before the pole; the pole is the only high-scale event. The gauge couplings themselves have Landau poles or asymptotically free behaviour depending on the sign of their beta functions, but the quartic pole is typically the first encountered in the ultraviolet if $\lambda$ is not very small. A UV completion requires new physics above the pole scale, or the bosonic model is an effective theory valid only below it.

The absence of the top loop also removes the Standard Model's near-critical balance between the negative top contribution and the positive scalar/gauge contributions. In the Standard Model the top loop makes the quartic decrease at intermediate scales and allows a second minimum at very large field values; in the bosonic model the quartic is monotonic upward and the potential is stable. The price is that the model cannot be extrapolated to arbitrarily high scales without a Landau pole; the bosonic electroweak model is therefore a consistent effective quantum field theory up to the strong-coupling scale, with no top-driven instability.

## Additional Structural Notes

## Integrating the One-Loop Equations

The one-loop running of $g$, $g_{\mathrm Y}$ and $\lambda$ can be integrated numerically from the electroweak scale. Because $16\pi^2\beta_g=-43g^3/6$, the $\mathrm{SU}(2)_L$ coupling decreases logarithmically with scale; because $16\pi^2\beta_{g_{\mathrm Y}}=+g_{\mathrm Y}^3/6$, the hypercharge coupling increases slowly. The quartic equation has the scalar term $24\lambda^2$ which grows quadratically, the gauge-scalar term which is negative linear in $\lambda$ and the positive gauge-quartic term. For a positive initial $\lambda$ the quartic initially increases at the reference point; at very small $\lambda$ the gauge-quartic term keeps the beta positive; at large $\lambda$ the scalar term dominates and drives a Landau pole. There is no sign change of $\lambda$ anywhere in the positive domain, unlike the Standard Model where the top-Yukawa term $-6y_t^4$ can drive $\lambda$ negative at high scale. The gauge couplings also have their own high-scale behaviour; the quartic Landau pole typically occurs first if $\lambda$ is not tiny, and beyond it the one-loop description fails. The bosonic running is therefore stable in the sense that the potential remains bounded below for positive boundary values, with the only ultraviolet limitation being the strong-coupling Landau pole. The absence of the top loop and of colour terms is the structural reason for this behaviour, and the four bosonic parameters plus the beta coefficients determine the trajectory completely.

## Checks on the Running Quartic

First, $16\pi^2\beta_\lambda=24\lambda^2-(9g^2+3g_{\mathrm Y}^2)\lambda+\frac38[2g^4+(g^2+g_{\mathrm Y}^2)^2]$. Second, there is no $+12\lambda y_t^2-6y_t^4$ term and no colour term. Third, $16\pi^2\beta_g=-43g^3/6$ consists of the gauge $-22/3$ plus scalar $+1/6$ contribution, with no fermion $+4$. Fourth, $16\pi^2\beta_{g_{\mathrm Y}}=+g_{\mathrm Y}^3/6$ comes from the scalar hypercharge trace only. Fifth, numerically at the reference point $\beta_g\simeq-0.0126$, $\beta_{g_{\mathrm Y}}\simeq4.8\times10^{-5}$ and $\beta_\lambda\simeq6.8\times10^{-4}$. Sixth, for $\lambda>0$ the quartic stays positive and grows toward a Landau pole, with no top-driven instability. These checks confirm that the running of the Higgs quartic in the bosonic electroweak model is controlled by the scalar and gauge contributions alone and that its ultraviolet behaviour is stable and strongly coupled rather than metastable.

## Checks

1. $16\pi^2\beta_\lambda=24\lambda^2-(9g^2+3g_{\mathrm Y}^2)\lambda+\frac{3}{8}[2g^4+(g^2+g_{\mathrm Y}^2)^2]$.
2. No $+12\lambda y_t^2-6y_t^4$ and no colour terms.
3. $16\pi^2\beta_g=-43g^3/6$: gauge $-22/3$ plus scalar $+1/6$; no fermion $+4$.
4. $16\pi^2\beta_{g_{\mathrm Y}}=+g_{\mathrm Y}^3/6$: scalar trace only.
5. Numerical at reference point: $\beta_g\simeq-0.0126$, $\beta_{g_{\mathrm Y}}\simeq4.8\times10^{-5}$, $\beta_\lambda\simeq6.8\times10^{-4}$.
6. $\lambda>0$ stays positive; grows to a Landau pole; no top-driven instability.

## Summary

The bosonic Higgs quartic beta function contains the scalar $24\lambda^2$, the gauge-scalar term $-(9g^2+3g_{\mathrm Y}^2)\lambda$ and the positive gauge-quartic term $\frac{3}{8}[2g^4+(g^2+g_{\mathrm Y}^2)^2]$. The top-Yukawa and colour terms of the Standard Model are absent.

At the reference point the quartic beta is positive. For positive initial $\lambda$ the coupling stays positive and grows toward a Landau pole; there is no top-driven instability. The $\mathrm{SU}(2)_L$ coupling decreases and the hypercharge coupling increases slowly.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\lambda$ | Higgs quartic |
| $g,g_{\mathrm Y}$ | Gauge couplings |
| $t$ | $\ln\mu$ |
| $\beta_x$ | $16\pi^2\,dx/dt$ |

## Further Reading

- [The One-Loop Coefficient of the Bosonic Electroweak Model](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html). The full beta functions.
- [What the Coefficient Is For in the Bosonic Electroweak Model](what-the-coefficient-is-for-in-the-bosonic-electroweak-model-the-running-of-g-and-g-y-and-the-stability-of-the-potential.html). The running and stability.
- [The Stability of the Higgs Potential](the-stability-of-the-potential-the-bosonic-one-loop-effective-potential.html). The effective potential.
