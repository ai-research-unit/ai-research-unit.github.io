# __Biquaternion Material Exponential Weights and the Laplace Half-Plane__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

For a generator of the biquaternion congruence Lie algebra the scalar weight
$$
\theta\longmapsto\tau\bigl(e^{-\theta X}\bigr)
$$
is computed explicitly in the four generator classes. Its one-sided Laplace transform converges on a half-plane, not on a KMS strip; the half-plane is the analytic domain of the material weight. No state, positive cone, Gibbs state or entropy is assumed.

**Conventions.** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, normalized trace $\tau$ with $\tau(e_t)=1$, central $i$, material slice $\mathbb B_{\Phi}$ with $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$, traceless congruence algebra $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=\mathbb B_{\Phi,\mathrm{tr}}\oplus\mathbb B_{\Psi,\mathrm{tr}}$. The Laplace variable is $s\in\mathbb C$ (not the modular period $\beta$). The weight is a linear-functional transform, not a partition function over a positive cone.

## The Weight in the Four Classes

For a traceless $X$ with eigenvalues $\pm\mu$ (so $\mu^{2}=\Delta=-\det X$), the normalized trace of $e^{-\theta X}$ is
$$
\tau(e^{-\theta X})=\cosh(\theta\mu).
$$
Indeed, $X$ is diagonalisable with eigenvalues $\pm\mu$, and $\tau$ is the normalized trace; the two exponentials contribute $e^{-\theta\mu}+e^{\theta\mu}$ with the normalization $1/2$. In the four classes:

| class | $\Delta=\mu^{2}$ | $\tau(e^{-\theta X})$ | growth as $\theta\to+\infty$ |
|---|---|---|---|
| elliptic | $-\lambda^{2}$ | $\cos(\theta\lambda)$ | bounded, oscillatory |
| hyperbolic | $+\lambda^{2}$ | $\cosh(\theta\lambda)$ | $\frac12e^{\theta\lambda}$ |
| parabolic | $0$ | $1$ | constant |
| loxodromic | non-real | $\cosh(\theta\mu)$ | $e^{\theta\lvert\operatorname{Re}\mu\rvert}$ with oscillation |

**Parabolic case.** For a nilpotent $X$ with $X^{2}=0$ (e.g. $X=\vec e_x+i\vec e_y$), $e^{-\theta X}=e_t-\theta X$. The normalized trace of $X$ vanishes and the normalized trace of $e_t$ is one, so the weight is identically $1$. The nilpotent part is invisible to the trace; this is a special feature of the trace functional, not a thermal statement.

**Explicit representatives.** For $X=\vec e_x$ (elliptic), $\vec e_x^{2}=-e_t$ and the weight is $\cos\theta$. For $X=i\vec e_x$ (hyperbolic), $(i\vec e_x)^{2}=+e_t$ and the weight is $\cosh\theta$. For $X=\vec e_x+i\vec e_y$ (parabolic), the weight is $1$. For $X=(1+i)\vec e_x$ (loxodromic), $X^{2}=-2i e_t$, so $\mu^{2}=-2i$ and the weight is $\cosh(\theta\sqrt{-2i})$.

**Growth bound.** Let $\lambda_+=\max_k(-\operatorname{Re}\mu_k)$ over the eigenvalues of $X$. Then there is a polynomial $P$ and a constant $C$ with
$$
\left\lvert\tau(e^{-\theta X})\right\rvert\le C P(\theta)e^{\lambda_+\theta}\qquad(\theta\ge0).
$$
For the hyperbolic class $\lambda_+=\lambda$; for the elliptic class $\lambda_+=0$; for the parabolic class $\lambda_+=0$; for the loxodromic class $\lambda_+=\lvert\operatorname{Re}\mu\rvert$.

## The Laplace Transform

Define
$$
Z_{\mathrm{mat}}(s)=\int_0^\infty e^{-s\theta}\,\tau(e^{-\theta X})\,d\theta .
$$
By the growth bound, the integral converges absolutely for $\operatorname{Re}s>\lambda_+$ and diverges for $\operatorname{Re}s<\lambda_+$. On the line $\operatorname{Re}s=\lambda_+$ convergence depends on the polynomial and oscillation factors. The exact transforms are:

- elliptic:
$$
Z_{\mathrm{mat}}(s)=\frac{s}{s^{2}+\lambda^{2}},\qquad \operatorname{Re}s>0;
$$
- hyperbolic:
$$
Z_{\mathrm{mat}}(s)=\frac{s}{s^{2}-\lambda^{2}},\qquad \operatorname{Re}s>\lambda;
$$
- parabolic:
$$
Z_{\mathrm{mat}}(s)=\frac{1}{s},\qquad \operatorname{Re}s>0;
$$
- loxodromic:
$$
Z_{\mathrm{mat}}(s)=\frac{s}{s^{2}-\mu^{2}},\qquad \operatorname{Re}s>\lvert\operatorname{Re}\mu\rvert.
$$

The rightmost pole is at $s=\lambda_+$ (elliptic: $s=0$; hyperbolic: $s=\lambda$; parabolic: $s=0$; loxodromic: $s=\lvert\operatorname{Re}\mu\rvert$ with oscillation). The pole gives the exponential growth rate of the weight.

**No strip.** A KMS strip is a horizontal strip in the complex flow parameter $t$ of width $\beta$, with a boundary condition exchanging the order of insertions. It requires a state and a positive cone. Here the variable is the rapidity $\theta$ and the transform is one-sided; its domain is a half-plane in the Laplace variable $s$. There is no state, no positive cone and no KMS boundary condition, so there is no strip of width $\beta$ and no thermal circle. The formal complexification of $\theta$ alone does not create a strip: the hyperbolic flow has no period, and the elliptic flow is periodic but carries no state.

## Legendre Transform

For the hyperbolic weight $\Lambda(\theta)=\log\cosh(\theta\lambda)$,
$$
\Lambda^{*}(s)=\sup_{\theta\in\mathbb R}\bigl(s\theta-\Lambda(\theta)\bigr)
$$
is finite for $\lvert s\rvert\le\lambda$ and equals
$$
\Lambda^{*}(s)=\frac{s}{\lambda}\operatorname{artanh}\frac{s}{\lambda}
+\frac12\log\left(1-\frac{s^{2}}{\lambda^{2}}\right),
$$
with value $\log2$ at $s=\pm\lambda$; outside $[-\lambda,\lambda]$ it is $+\infty$. It is a convex would-be potential, not a free energy; no state or entropy is attached to it.

## Boundary

No partition function of a state is claimed. The integral is the Laplace transform of a linear-functional weight, not a trace over a positive cone. The variable $s$ is conjugate to the flow parameter, not a temperature; no Gibbs state, entropy or KMS condition is defined on $\mathbb B_{\Phi}$.

## Summary

For a traceless generator $X$ with eigenvalues $\pm\mu$ the normalized weight is $\tau(e^{-\theta X})=\cosh(\theta\mu)$; in the four classes it is $\cos(\theta\lambda)$ (elliptic), $\cosh(\theta\lambda)$ (hyperbolic), $1$ (parabolic) and $\cosh(\theta\mu)$ (loxodromic). Its one-sided Laplace transform converges on the half-plane $\operatorname{Re}s>\lambda_+$ with $\lambda_+$ the exponential growth rate, and is $s/(s^{2}\pm\lambda^{2})$ or $1/s$ in the four cases. There is no finite-width KMS strip and no Gibbs weight: the material sector has no positive cone. The hyperbolic transform has poles at $s=\pm\lambda$, the rightmost pole being the rapidity growth rate.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tau$ | normalized trace, $\tau(e_t)=1$ |
| $X$ | traceless congruence generator with eigenvalues $\pm\mu$ |
| $\Delta=\mu^{2}=-\det X$ | generator discriminant |
| $\lambda_+$ | growth rate $\max_k(-\operatorname{Re}\mu_k)$ |
| $s$ | Laplace variable conjugate to rapidity |
| $Z_{\mathrm{mat}}(s)$ | one-sided Laplace transform |
| $\Lambda^{*}(s)$ | Legendre transform of the logarithmic weight |

## Further Reading

- [Exponential Weights and the Laplace Half-Plane](exponential-weights-and-the-laplace-half-plane.html). The general version.
- [Biquaternion Material: The Congruence Group and Generator Classes](biquaternion-material-congruence-group-and-generator-classes.html). The four classes.
- [Biquaternion Material Rapidity and the Thermal Parameter](biquaternion-material-rapidity-and-the-thermal-parameter.html). The rapidity variable.
- [Biquaternion Material: The Signature Obstruction to a Thermal Circle](biquaternion-material-signature-obstruction-to-a-thermal-circle.html). No state or thermal circle.
- [KMS-type Analytic Identities without Positivity](kms-type-analytic-identities-without-positivity.html). The formal analytic identity.
