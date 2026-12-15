# __What the Coefficient Is For in the Bosonic Electroweak Model: The Running of $g$ and $g_{\mathrm Y}$ and the Stability of the Potential__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/what-the-coefficient-is-for-in-the-bosonic-electroweak-model-the-running-of-g-and-g-y-and-the-stability-of-the-potential_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The one-loop coefficients of the bosonic electroweak model answer two questions: how the gauge couplings and the Weinberg angle run, and whether the scalar potential remains stable. Because there are no spin-half fields, the top-Yukawa term that destabilizes the Standard Model potential is absent; the bosonic quartic beta is positive and the potential stays stable, with a triviality Landau pole far in the ultraviolet.

**The answer.** With $t=\ln\mu$,

$$
16\pi^2\frac{dg}{dt}=-\frac{43}{6}g^3,\qquad
16\pi^2\frac{dg_{\mathrm Y}}{dt}=+\frac16g_{\mathrm Y}^3,
$$

$$
\frac{d\sin^2\theta_W}{dt}
=2\sin^2\theta_W\cos^2\theta_W
\,\frac{\frac{43}{6}g^2+\frac16g_{\mathrm Y}^2}{16\pi^2}>0 .
$$

The quartic obeys the bosonic beta function; for $\lambda>0$ at the matching scale it remains positive under the one-loop running. There is no instability scale.

## The Running of $g$ and $g_{\mathrm Y}$

Integrating the gauge beta functions,

$$
\frac{1}{g^2(\mu)}=\frac{1}{g^2(\mu_0)}+\frac{43}{48\pi^2}\ln\frac{\mu}{\mu_0},
$$

$$
\frac{1}{g_{\mathrm Y}^2(\mu)}=\frac{1}{g_{\mathrm Y}^2(\mu_0)}-\frac{1}{96\pi^2}\ln\frac{\mu}{\mu_0}.
$$

The first says $g$ decreases toward the ultraviolet: the pure $\mathrm{SU}(2)_L$ self-coupling dominates the scalar screening. The second says $g_{\mathrm Y}$ increases very weakly: with no fermion hypercharge trace the abelian Landau pole is exponentially far away.

The Weinberg angle runs through the ratio $g_{\mathrm Y}/g$. At a scale with $g\simeq0.652$, $g_{\mathrm Y}\simeq0.357$,

$$
\frac{d\sin^2\theta_W}{dt}\simeq0.0069,
$$

so $\sin^2\theta_W$ grows toward the ultraviolet, as in the parent electroweak theory but with the smaller hypercharge coefficient.

## The Quartic and Stability

The scalar potential in the broken normalisation is

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4
=\frac{\lambda}{4}\bigl((v+h)^2-v^2\bigr)^2
$$

with $\lambda=m_h^2/(2v^2)$. The one-loop effective potential adds the standard Coleman–Weinberg terms from the scalar, $W$, $Z$ and photon loops. The stability question is whether $\lambda(\mu)$ crosses zero at any scale. The one-loop beta function is

$$
16\pi^2\beta_\lambda
=24\lambda^2-\bigl(9g^2+3g_{\mathrm Y}^2\bigr)\lambda
+\frac38\left[2g^4+\bigl(g^2+g_{\mathrm Y}^2\bigr)^2\right].
$$

For $\lambda\simeq0.129$, $g\simeq0.652$, $g_{\mathrm Y}\simeq0.357$ the three terms are approximately $+0.400$, $-0.544$ and $+0.251$, summing to $+0.107$, so $\beta_\lambda>0$. Since the beta function is positive, a positive $\lambda$ stays positive as the scale increases; there is no zero crossing and no metastability.

The absence of the term $-6y_t^4$ is decisive. In the Standard Model the top loop drives $\lambda$ negative at a scale around $3.2676\times10^{-10}$–$3.2676\times10^{-8}$; here there is no top loop, no spin-half field and no Yukawa coupling. The gauge terms alone cannot overpower $24\lambda^2$ for the physical $\lambda$ in this range.

## Triviality

Although the potential is stable, the positive quartic beta means $\lambda$ grows toward the ultraviolet. Solving the dominant scalar term gives

$$
\frac{1}{\lambda(\mu)}\simeq\frac{1}{\lambda(\mu_0)}-\frac{24}{16\pi^2}\ln\frac{\mu}{\mu_0},
$$

so a Landau pole appears at

$$
\ln\frac{\Lambda_{\mathrm L}}{\mu_0}\sim\frac{16\pi^2}{24\lambda(\mu_0)} .
$$

This is the bosonic triviality scale; it is exponentially large and is a statement about the one-loop truncation, not a physical instability. The gauge terms slow the growth but do not remove the pole.

## Integrating the Running Couplings

The one-loop beta functions are

$$
16\pi^2\frac{dg}{dt}=-\frac{43}{6}g^3,
\qquad
16\pi^2\frac{dg_{\mathrm Y}}{dt}=+\frac16g_{\mathrm Y}^3,
\qquad
t=\ln\frac{\mu}{\mu_0}.
$$

They are separable and integrate directly. For $g$,

$$
\frac{d}{dt}\frac{1}{g^2}
=-\frac{2}{g^3}\frac{dg}{dt}
=\frac{43}{48\pi^2},
$$

so

$$
\frac{1}{g^2(\mu)}=\frac{1}{g^2(\mu_0)}+\frac{43}{48\pi^2}\ln\frac{\mu}{\mu_0}.
$$

The inverse coupling grows with the logarithm, so $g(\mu)$ decreases toward the ultraviolet. This is asymptotic freedom of the $\mathrm{SU}(2)_L$ factor, driven by the negative pure-gauge coefficient $-\tfrac{22}{3}$; the scalar doublet contributes only $+\tfrac16$, so it does not overcome the antiscreening. For the hypercharge coupling,

$$
\frac{d}{dt}\frac{1}{g_{\mathrm Y}^2}
=-\frac{2}{g_{\mathrm Y}^3}\frac{dg_{\mathrm Y}}{dt}
=-\frac{1}{48\pi^2},
$$

so

$$
\frac{1}{g_{\mathrm Y}^2(\mu)}
=\frac{1}{g_{\mathrm Y}^2(\mu_0)}-\frac{1}{48\pi^2}\ln\frac{\mu}{\mu_0}.
$$

The inverse hypercharge coupling decreases very slowly; $g_{\mathrm Y}$ grows toward the ultraviolet and would reach a Landau pole at an exponentially large scale. The coefficient $+1/6$ is much smaller than the Standard Model value $+41/6$ because the fermion hypercharge trace is absent. The numerical running is therefore weak for hypercharge and stronger (negative) for the $\mathrm{SU}(2)_L$ coupling.

The running of the Weinberg angle is obtained from the ratio $x=g_{\mathrm Y}/g$:

$$
\sin^2\theta_W=\frac{g_{\mathrm Y}^2}{g^2+g_{\mathrm Y}^2}
=\frac{x^2}{1+x^2},
\qquad
\tan\theta_W=x.
$$

Differentiating with respect to $t$,

$$
\frac{d\sin^2\theta_W}{dt}
=2\sin^2\theta_W\cos^2\theta_W
\frac{d\ln x}{dt},
$$

and

$$
\frac{d\ln x}{dt}
=\frac{\beta_{g_{\mathrm Y}}}{g_{\mathrm Y}}-\frac{\beta_g}{g}
=\frac{1}{16\pi^2}
\left(\frac16 g_{\mathrm Y}^2+\frac{43}{6}g^2\right).
$$

Thus

$$
\frac{d\sin^2\theta_W}{dt}
=\frac{2\sin^2\theta_W\cos^2\theta_W}{16\pi^2}
\left(\frac{43}{6}g^2+\frac16g_{\mathrm Y}^2\right)>0.
$$

At the physical point $g\simeq0.6517$, $g_{\mathrm Y}\simeq0.3574$, $\sin^2\theta_W\simeq0.2312$, $\cos^2\theta_W\simeq0.7688$, the coefficient is

$$
\frac{d\sin^2\theta_W}{dt}
\simeq\frac{2\cdot0.2312\cdot0.7688}{157.914}
\left(\frac{43}{6}\cdot0.4248+\frac16\cdot0.1277\right)
\simeq0.0069.
$$

The angle grows toward the ultraviolet because $g$ decreases faster than $g_{\mathrm Y}$ increases. In the parent Standard Model the hypercharge coupling grows much faster because of the fermion trace, and the running of $\sin^2\theta_W$ has a different sign at low scales before the top Yukawa and QCD effects modify the picture; here the running is purely bosonic and positive.

## The Quartic, Stability and Triviality

The quartic beta function is

$$
16\pi^2\beta_\lambda
=24\lambda^2-\bigl(9g^2+3g_{\mathrm Y}^2\bigr)\lambda
+\frac38\left[2g^4+\bigl(g^2+g_{\mathrm Y}^2\bigr)^2\right].
$$

At the physical point the three terms are approximately $+0.400$, $-0.543$ and $+0.250$, summing to $+0.107$. The beta function is positive; the quartic grows toward the ultraviolet. For small $\lambda$ the scalar term is negligible and the gauge term $\tfrac38[...]$, which is positive, dominates; for large $\lambda$ the $24\lambda^2$ term dominates and is also positive. The negative mixed term can make the beta negative in an intermediate range if $\lambda$ is large compared with the gauge couplings, but the running of $\lambda$ then moves it; at the physical point the net sign is positive. In the Standard Model the top-Yukawa term $-6y_t^4$ is negative and large at low scales, driving $\lambda$ negative and producing the metastability of the vacuum. Here that term is absent, so the potential is stable under one-loop running: for $\lambda(\mu_0)>0$, the beta function does not drive $\lambda$ through zero at any scale in the one-loop approximation. There is no instability scale.

Triviality is the other side of the positive beta. If one ignores the gauge terms, the scalar beta is $16\pi^2 d\lambda/dt=24\lambda^2$, which gives

$$
\frac{1}{\lambda(\mu)}
=\frac{1}{\lambda(\mu_0)}-\frac{24}{16\pi^2}\ln\frac{\mu}{\mu_0}.
$$

The quartic blows up at the Landau scale

$$
\ln\frac{\Lambda_{\mathrm L}}{\mu_0}
\sim\frac{16\pi^2}{24\lambda(\mu_0)}.
$$

For $\lambda\simeq0.129$ this logarithm is about $51$, so $\Lambda_{\mathrm L}$ is exponentially far above the electroweak scale (of order $e^{51}M_Z$ in this crude one-loop estimate). The gauge terms slow the growth and shift the scale, but they do not remove the Landau pole in the one-loop truncation. In the full theory, triviality is the statement that a pure scalar quartic cannot be a fundamental interacting continuum theory without a cutoff; in the bosonic electroweak model it is the only ultraviolet issue, since the gauge couplings are asymptotically free or weakly screening rather than Landau-pole-like at low scales. The Landau pole is not a physical instability of the potential; it is the limit of the one-loop expansion and signals the need for new dynamics or a cutoff at that scale.

The one-loop effective potential adds finite Coleman–Weinberg terms to the tree potential. The dominant heavy-field contributions at large field values come from the $W$, $Z$, Higgs and Goldstone loops; there is no top loop. The resulting potential is stable in the sense that the effective quartic remains positive at the scales where the one-loop expansion is reliable. The detailed field-dependent potential is the subject of [The Stability of the Potential](the-stability-of-the-potential-the-bosonic-one-loop-effective-potential.html).

## What the Running Coefficients Are For

The running coefficients answer three practical questions. First, they determine the values of the gauge couplings and the Weinberg angle at a high scale from their low-scale values; this is needed for matching to a grand-unified or high-scale theory, and it shows that the $\mathrm{SU}(2)_L$ coupling decreases while the hypercharge coupling increases. Second, they determine the stability of the electroweak vacuum: the sign of $\beta_\lambda$ and the absence of the top-Yukawa term imply that the bosonic potential does not develop a second, lower minimum at high field values within the one-loop approximation. Third, they determine the triviality scale of the Higgs sector, which is the scale at which the quartic coupling becomes strong and the perturbative description breaks down.

The absence of spin-half and colour contributions changes all three answers relative to the parent. The $\mathrm{SU}(2)_L$ beta coefficient is $-43/6$ instead of $-19/6$; the hypercharge coefficient is $+1/6$ instead of $+41/6$; the quartic beta lacks the top-Yukawa terms; and there are no QCD corrections to the running of the electroweak couplings above the electroweak scale. The model is therefore a clean testing ground for the pure bosonic running: the signs of the gauge beta functions follow from asymptotic freedom and screening, the Weinberg angle grows toward the ultraviolet, and the potential is stable up to the triviality scale.

## Additional Structural Notes

## Scheme Dependence and Physical Meaning

The beta functions and the stability statement are formulated in a mass-independent renormalisation scheme, conventionally $\overline{\mathrm{MS}}$. The coefficients of the one-loop beta functions are scheme independent, while the numerical values of the running couplings at a reference scale and the location of the Landau pole are scheme dependent beyond one loop. The absence of the top-Yukawa term in $\beta_\lambda$ and the positive gauge-quartic term are structural features of the bosonic field content, not artefacts of the scheme: they follow from the absence of spin-half fields and colour and from the gauge and scalar loops that are present. The running of $g$ and $g_{\mathrm Y}$ determines the scale dependence of the tree-level masses through $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ once the running of $v$ is included; in the bosonic model the scalar contribution to the gauge beta functions is small, so $g$ is asymptotically free in the one-loop approximation and $g_{\mathrm Y}$ grows slowly. The stability of the potential is the statement that the one-loop quartic never crosses zero for positive boundary values; the price is a Landau pole where the one-loop description ceases to be reliable and a UV completion or cutoff is required. There is no colour or fermion threshold anywhere in this running, and the coefficients are therefore the clean bosonic values displayed in the article.

## Checks on the Running and Stability

First, $16\pi^2\beta_g=-43g^3/6$; $1/g^2$ grows with $\ln\mu$, so $g$ decreases toward the UV. Second, $16\pi^2\beta_{g_{\mathrm Y}}=g_{\mathrm Y}^3/6$; $1/g_{\mathrm Y}^2$ decreases very slowly, so $g_{\mathrm Y}$ grows slowly. Third, $d\sin^2\theta_W/dt>0$ with the coefficient $2s^2c^2(\tfrac{43}{6}g^2+\tfrac16g_{\mathrm Y}^2)/(16\pi^2)\simeq0.0069$ at the physical point. Fourth, $\beta_\lambda>0$ at the physical point with the three terms $+0.400-0.543+0.250=+0.107$; no zero crossing because there is no top-Yukawa term. Fifth, there is no instability scale, and the triviality Landau pole is exponentially far away in the one-loop approximation. Sixth, no spin-half, colour or Yukawa contribution appears in any of the coefficients. These checks confirm that the running and stability statements follow directly from the bosonic beta functions and that the results are consistent with the four-parameter field content.

## Checks

1. $16\pi^2\beta_g=-\frac{43}{6}g^3$; $1/g^2$ grows with $\ln\mu$, so $g$ decreases toward the UV.
2. $16\pi^2\beta_{g_{\mathrm Y}}=+\frac16g_{\mathrm Y}^3$; $1/g_{\mathrm Y}^2$ decreases very slowly.
3. $\frac{d\sin^2\theta_W}{dt}>0$ with coefficient $2s^2c^2(\frac{43}{6}g^2+\frac16g_{\mathrm Y}^2)/(16\pi^2)\simeq0.0069$.
4. $\beta_\lambda>0$ at the physical point; no zero crossing because there is no top-Yukawa term.
5. No instability scale; a Landau pole appears only at exponentially high scale (triviality).
6. No spin-half, colour or Yukawa contribution appears.

## Summary

The bosonic electroweak beta functions make $g$ run down and $g_{\mathrm Y}$ run up very weakly; the Weinberg angle grows toward the ultraviolet. The Higgs quartic beta is positive at the physical point because the top-Yukawa term is absent, so the potential is stable and has no metastability scale.

The only ultraviolet issue is the triviality Landau pole of the quartic at an exponentially high scale. No spin-half or colour contribution enters.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $t=\ln\mu$ | RG time |
| $\theta_W$ | Weinberg angle, $\tan\theta_W=g_{\mathrm Y}/g$ |
| $\lambda$ | Higgs quartic |
| $\Lambda_{\mathrm L}$ | Landau-pole scale |

## Further Reading

- [The One-Loop Coefficient of the Bosonic Electroweak Model](the-one-loop-coefficient-of-the-bosonic-electroweak-model-the-beta-functions-of-g-and-g-y-and-the-higgs-quartic.html). The beta functions used.
- [The Running of the Higgs Quartic](the-running-of-the-higgs-quartic-the-gauge-and-scalar-contributions-without-a-top-loop.html). The quartic running in detail.
- [The Stability of the Potential](the-stability-of-the-potential-the-bosonic-one-loop-effective-potential.html). The one-loop effective potential.
- [What the Coefficient Is For in the Electroweak Model](what-the-coefficient-is-for-in-the-electroweak-model-the-running-of-g-and-g-y-and-the-weinberg-angle.html). The parent running with fermions.
