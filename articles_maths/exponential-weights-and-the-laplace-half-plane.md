# __Exponential Weights and the Laplace Half-Plane__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The scalar weight
$$
\theta\longmapsto\tau\bigl(e^{-\theta X}\bigr)
$$
is the algebraic shadow of a partition function. This article computes it for a generator of the congruence Lie algebra, describes its growth, and shows that its Laplace transform converges on a half-plane, not on a strip of the kind that a KMS state produces. The result is a statement about a linear functional and a one-parameter subgroup; no state, positive cone, Gibbs weight or entropy is assumed.

**Conventions.** $(A,\sigma)$ is a finite-dimensional complex algebra with involution, $A^{\pm}$ its sectors, and $\tau$ a linear functional on $A$ with $\tau(1)=1$ (a trace or a normalized scalar coordinate). The functional is not assumed positive and is not a state. $X$ is a traceless generator of the congruence Lie algebra; in the biquaternion instance $X\in\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=A^{-}_{\mathrm{tr}}\oplus A^{+}_{\mathrm{tr}}$. The Laplace variable is written $s\in\mathbb C$ to distinguish it from the modular period $\beta$ of the informational theory.

## The Weight from the Eigenvalues

**Proposition (normal form of the weight).** Let $\mu_1,\dots,\mu_m$ be the eigenvalues of $X$, with algebraic multiplicities $m_k$. Then
$$
\tau\bigl(e^{-\theta X}\bigr)=\sum_{k=1}^{r}p_k(\theta)\,e^{-\theta\mu_k},
$$
where $p_k$ is a polynomial of degree at most $m_k-1$ arising from the Jordan blocks of $X$. If $X$ is diagonalizable, $p_k$ is constant.

*Proof.* Put $X$ in Jordan normal form. The exponential of a Jordan block $\mu I+N$ with $N^{m}=0$ is $e^{\theta\mu}\sum_{j=0}^{m-1}\theta^{j}N^{j}/j!$; applying the linear functional $\tau$ and collecting the powers of $\theta$ gives the displayed form. $\square$

**The four biquaternion cases.** For a $2\times2$ traceless generator $X$ with eigenvalues $\pm\mu$ and $\mu^{2}=\Delta=-\det X$, the normalized weight $\tau(e^{-\theta X})$ is:

| class | $\Delta$ | eigenvalues | $\tau(e^{-\theta X})$ |
|---|---|---|---|
| elliptic | $-\lambda^{2}<0$ | $\pm i\lambda$ | $\cos(\theta\lambda)$ |
| hyperbolic | $+\lambda^{2}>0$ | $\pm\lambda$ | $\cosh(\theta\lambda)$ |
| parabolic | $0$ | $0,0$ with Jordan block | $1$ |
| loxodromic | non-real | $\pm\mu$ | $\cosh(\theta\mu)$ |

The parabolic case is constant because the nilpotent part is traceless; on the trace functional only the scalar part contributes. The elliptic weight is bounded and oscillatory. The hyperbolic weight grows like $\frac12e^{\lvert\theta\rvert\lambda}$. The loxodromic weight has both growth and oscillation.

**Proposition (growth bound).** Put
$$
\lambda_+=\max_k\bigl(-\operatorname{Re}\mu_k\bigr).
$$
Then there is a constant $C>0$ and a polynomial $P$ such that
$$
\left\lvert\tau\bigl(e^{-\theta X}\bigr)\right\rvert\le C\,P(\lvert\theta\rvert)\,e^{\lambda_+\theta}
$$
for all $\theta\ge0$. In particular the weight has exponential growth at rate at most $\lambda_+$ and never grows faster than the largest real part of the spectrum of $-X$.

*Proof.* Immediate from the normal form: each term is a polynomial times $e^{-\theta\operatorname{Re}\mu_k}\le e^{\lambda_+\theta}$, and a finite sum is bounded by the largest term times the sum of polynomial coefficients. $\square$

## The Laplace Transform and the Half-Plane

Define the one-sided Laplace transform of the weight by
$$
Z_{\mathrm{mat}}(s)=\int_{0}^{\infty}e^{-s\theta}\,\tau\bigl(e^{-\theta X}\bigr)\,d\theta ,
\qquad s\in\mathbb C.
$$

**Theorem (half-plane of convergence).** If the weight has exponential rate $\lambda_+$ as above, then the integral converges absolutely in the half-plane $\operatorname{Re}s>\lambda_+$ and defines an analytic function there. It diverges for $\operatorname{Re}s<\lambda_+$. On the line $\operatorname{Re}s=\lambda_+$ convergence depends on the polynomial and oscillation factors.

*Proof.* For $\operatorname{Re}s>\lambda_+$, the bound of the growth proposition gives
$$
\left\lvert e^{-s\theta}\tau(e^{-\theta X})\right\rvert
\le C P(\theta)e^{-(\operatorname{Re}s-\lambda_+)\theta},
$$
which is integrable on $[0,\infty)$ because the exponential decay beats every polynomial. For $\operatorname{Re}s<\lambda_+$, the terms with $-\operatorname{Re}\mu_k=\lambda_+$ grow exponentially faster than $e^{\operatorname{Re}s\theta}$, so the integrand is not integrable along a subsequence. Analyticity in $s$ follows from dominated convergence on each compact subset of the half-plane. $\square$

**Exact biquaternion transforms.** With the normalized weight above:

- hyperbolic:
$$
Z_{\mathrm{mat}}(s)=\int_0^\infty e^{-s\theta}\cosh(\theta\lambda)\,d\theta
=\frac{s}{s^{2}-\lambda^{2}},\qquad \operatorname{Re}s>\lambda;
$$
- elliptic:
$$
Z_{\mathrm{mat}}(s)=\int_0^\infty e^{-s\theta}\cos(\theta\lambda)\,d\theta
=\frac{s}{s^{2}+\lambda^{2}},\qquad \operatorname{Re}s>0;
$$
- parabolic:
$$
Z_{\mathrm{mat}}(s)=\frac1s,\qquad \operatorname{Re}s>0;
$$
- loxodromic:
$$
Z_{\mathrm{mat}}(s)=\frac{s}{s^{2}-\mu^{2}},\qquad \operatorname{Re}s>\lvert\operatorname{Re}\mu\rvert.
$$

The hyperbolic transform has poles at $s=\pm\lambda$; the rightmost pole at $s=\lambda$ determines the exponential growth rate of the weight. The elliptic transform is bounded and oscillatory and its abscissa is $0$.

## Why There Is No Strip

A **strip** is the domain of analytic continuation of a KMS correlation function in the complex flow parameter: a state $\omega$ and a modular flow $\alpha_t$ make $t\mapsto\omega(a\alpha_t(b))$ analytic in a horizontal strip $0<\operatorname{Im}t<\beta$, with boundary values related by the KMS condition. That strip has a finite width because a state and a positive cone exist, and the width is the inverse temperature.

Here the object is different in three ways:

1. The variable is the real flow parameter $\theta$ (rapidity), not the complex modular time $t$; the Laplace transform is one-sided and its domain is a half-plane in the Laplace variable $s$.
2. There is no state $\omega$ and no positive cone on $A^{-}$; the functional $\tau$ is only a linear functional, and no KMS boundary condition is imposed.
3. The complexified parameter $\theta\mapsto\theta+i\phi$ may be used formally, but without a periodic identification there is no closed strip: the hyperbolic flow has no period, and the elliptic flow is periodic in real time but carries no state.

A strip could be written for a formal complexification of a weight, but its width would be fixed by the spectrum of the generator, not by a temperature. The Laplace half-plane is the correct domain for the material weight.

## The Legendre Transform

The exponential growth rate defines the convex function
$$
\Lambda(\theta)=\log\left\lvert\tau\bigl(e^{-\theta X}\bigr)\right\rvert,
\qquad
\Lambda^{*}(s)=\sup_{\theta\in\mathbb R}\bigl(s\theta-\Lambda(\theta)\bigr).
$$
For the hyperbolic weight $\Lambda(\theta)=\log\cosh(\theta\lambda)$, the supremum is finite exactly for $\lvert s\rvert\le\lambda$, where
$$
\Lambda^{*}(s)=\frac{s}{\lambda}\operatorname{artanh}\frac{s}{\lambda}
+\frac12\log\left(1-\frac{s^{2}}{\lambda^{2}}\right),
$$
with the continuous value $\log 2$ at $s=\pm\lambda$; outside $[- \lambda,\lambda]$ it is $+\infty$. This is a convex function on its finite domain. It is a would-be potential, not a free energy: no state, partition function or entropy is attached to it. For the elliptic weight the corresponding transform is finite on a different interval and is tied to the oscillation frequency, not to a temperature.

## Biquaternion Reading

In $\mathbb B$, a rotation generator $X=\vec u\in A^{-}_{\mathrm{tr}}$ gives the bounded elliptic weight $\cos(\theta\lambda)$; a boost generator $X=i\vec u\in A^{+}_{\mathrm{tr}}$ gives the hyperbolic weight $\cosh(\theta\lambda)$ with $\lambda=1$ after normalization; a mixed generator gives a loxodromic weight. The half-plane of the boost weight is $\operatorname{Re}s>1$, and its pole at $s=1$ is the rapidity growth rate. The rotation weight converges for $\operatorname{Re}s>0$ and has no real pole. The sign of the exponent and the position of the pole are the biquaternion form of the difference between the compact rotation class and the hyperbolic boost class.

## Boundary

No partition function of a state is claimed. The integral $Z_{\mathrm{mat}}(s)$ is an analytic transform of a scalar weight, not a trace over a positive cone. The symbol $s$ is the Laplace conjugate of the flow parameter; it is not the modular period $\beta$, and it is not a temperature. No Gibbs state, entropy or KMS condition is defined on the material sector.

## Summary

For a traceless congruence generator $X$ with eigenvalues $\mu_k$, the weight $\tau(e^{-\theta X})$ is a finite sum of polynomials times $e^{-\theta\mu_k}$. In the biquaternion cases it is $\cos(\theta\lambda)$ for an elliptic generator, $\cosh(\theta\lambda)$ for a hyperbolic generator, $1$ for a parabolic generator and $\cosh(\theta\mu)$ for a loxodromic generator. Its one-sided Laplace transform converges absolutely on a half-plane $\operatorname{Re}s>\lambda_+$ and has no finite-width KMS strip: no state and no positive cone are present. The rightmost pole of the hyperbolic transform is the growth rate $\lambda$, and the Legendre transform of the logarithmic weight is a convex would-be potential, not a free energy.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tau$ | linear functional with $\tau(1)=1$, not assumed positive |
| $X$ | traceless congruence generator |
| $\mu_k$ | eigenvalues of $X$ |
| $\lambda_+$ | growth rate $\max_k(-\operatorname{Re}\mu_k)$ |
| $s$ | Laplace variable conjugate to the flow parameter |
| $Z_{\mathrm{mat}}(s)$ | one-sided Laplace transform of $\tau(e^{-\theta X})$ |
| $\Lambda^{*}(s)$ | Legendre transform of the logarithmic weight |

## Further Reading

- [KMS-type Analytic Identities without Positivity](kms-type-analytic-identities-without-positivity.html). The formal analytic identity that remains when positivity is removed.
- [Rapidity as the Material Thermal Parameter](rapidity-as-the-material-thermal-parameter.html). The real flow parameter and its relation to the informational period.
- [The Imaginary-Time Direction and the Heat Semigroup](the-imaginary-time-direction-and-the-heat-semigroup.html). The continuous-spectrum side of the material flow.
- [Biquaternion Material Exponential Weights and the Laplace Half-Plane](biquaternion-material-exponential-weights-and-the-laplace-half-plane.html). The biquaternion instance with explicit eigenvalues.
- [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html). The KMS strip and the thermal circle of the informational sector.
