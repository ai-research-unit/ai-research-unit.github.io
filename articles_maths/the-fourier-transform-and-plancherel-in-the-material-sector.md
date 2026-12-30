# __The Fourier Transform and Plancherel in the Material Sector__

## Introduction

The material sector of the reduced biquaternion algebra is the plane $\mathbb R^{2}$ with the idempotent coordinates $(x_+,x_-)$. This article develops the Fourier transform on it, the Plancherel theorem, the convolution and the transform of the quadratic forms.

**The results.**
1. **The Fourier transform.** For $f\in L^{1}(A^{-})$: $\hat f(\xi)=\int_{\mathbb R^{2}}e^{-i(x_+\xi_++x_-\xi_-)}f(x)\,dx_+dx_-$; with the normalization $2\pi$: $\hat f(\xi)=(2\pi)^{-1}\int e^{-i\langle x,\xi\rangle}f$ (the two-variable transform).
2. **The inverse.** $f(x)=(2\pi)^{-1}\int e^{i\langle x,\xi\rangle}\hat f(\xi)\,d\xi$; the inverse transform is the transform with the opposite sign divided by $2\pi$.
3. **Plancherel.** For $f\in L^{2}$: $\|\hat f\|_2=\|f\|_2$ with the $(2\pi)^{-1}$ normalization; the transform extends to a unitary $L^2(A^{-})\to L^2(A^{-})$.
4. **The convolution.** $\widehat{f*g}=\hat f\,\hat g$ with $(f*g)(x)=\int f(x-y)g(y)\,dy$; the product $\widehat{fg}=(2\pi)^{-1}\hat f*\hat g$.
5. **The derivative.** $\widehat{\partial_\pm f}(\xi)=i\xi_\pm\hat f(\xi)$; the d'Alembertian $\widehat{\Box f}=-\xi_+\xi_-\hat f$; the wave equation transforms to the algebraic equation $\xi_+\xi_-\hat f=0$ supported on the cross.
6. **The transform of the quadratics.** $\hat N$ and $\hat E$ are the distributions supported on the axes and the origin: the Fourier transform of $x_+x_-$ is the distribution $\propto\partial_{\xi_+}\partial_{\xi_-}\delta$; of $x_+^2+x_-^2$ the distribution $\propto(\partial_{\xi_+}^2+\partial_{\xi_-}^2)\delta$.
7. **The strata.** The null cone $\mathcal N$ is the union of the axes; the transform of a function supported on $\mathcal N$ is the transform of the sum of the two one-variable distributions: $\hat f(\xi)=\hat f_+(\xi_+)+\hat f_-(\xi_-)$ (modulo the normalizations).
8. **The idempotent coordinates.** $\xi_\pm$ are the dual idempotent coordinates; the Fourier transform is the coordinatewise transform: $\hat f(\xi_+,\xi_-)=\mathcal F_+f_+(\xi_+)+\mathcal F_-f_-(\xi_-)$ for the separated functions.
9. **The uncertainty.** The support of $f$ and of $\hat f$ cannot both be small: $\mu(\operatorname{supp}f)\,\mu(\operatorname{supp}\hat f)\ge(2\pi)^{2}$ (the two-variable Donoho–Stark bound, the one-variable bound $2\pi$ applied twice); the equality holds at the indicators of the subgroups.
10. **The interpretation.** The Fourier transform on the material plane is the two-variable transform in the idempotent coordinates; Plancherel holds with the $(2\pi)^{-1}$ normalization; the derivative becomes the multiplication by the dual coordinate; the d'Alembertian becomes the multiplication by $-\xi_+\xi_-$.

**The warning.** The normalization $(2\pi)^{-1}$ appears once in the transform, not twice: $\hat f=(2\pi)^{-1}\int e^{-i\langle x,\xi\rangle}f$ and $f=(2\pi)^{-1}\int e^{i\langle x,\xi\rangle}\hat f$; the Plancherel is then exactly $\|\hat f\|_2=\|f\|_2$.

**The boundaries.** The derivative: *The Derivative, Regularity and the d'Alembertian in the Material Sector*; the forms: *The Forms, the Polarizations and the Norms in the Material Sector*; the general theory: *The Fourier Transform and Plancherel in the Material Sector*.

**Notation.** $x=(x_+,x_-)$, $\xi=(\xi_+,\xi_-)$; $\hat f$; $\mathcal F$; $\Box=\partial_+\partial_-$.

## The Transform and Plancherel

**Theorem (the transform and the inverse).** $\mathcal F:L^1(A^{-})\to C_0$; the inverse formula; $\mathcal F^2f(x)=f(-x)$ (the reflection).

*Proof.* Fubini and the one-variable Fourier inversion in each coordinate.

**Theorem (Plancherel).** For $f\in L^{2}$: $\|\hat f\|_2=\|f\|_2$ with the $(2\pi)^{-1}$ normalization; $\mathcal F$ extends to a unitary of $L^{2}(A^{-})$.

*Proof.* The density of the Schwartz functions; the one-variable Plancherel twice.

## The Convolution and the Derivative

**Theorem (the convolution).** $\widehat{f*g}=\hat f\hat g$; $\widehat{fg}=(2\pi)^{-1}\hat f*\hat g$.

*Proof.* Fubini; the Fourier transform of the integral.

**Theorem (the derivative and the d'Alembertian).** $\widehat{\partial_\pm f}=i\xi_\pm\hat f$; $\widehat{\Box f}=-\xi_+\xi_-\hat f$; the wave equation $\Box f=0$ has the transform supported on $\{\xi_+\xi_-=0\}$: the cross of the dual axes.

*Proof.* Integration by parts; the multiplication by the coordinate.

## The Quadratics and the Strata

**Theorem (the quadratics).** $\widehat{x_+x_-}=-(2\pi)\partial_{\xi_+}\partial_{\xi_-}\delta$; $\widehat{x_+^2+x_-^2}=-(2\pi)(\partial_{\xi_+}^2+\partial_{\xi_-}^2)\delta$; the transform of a quadratic is supported at the origin.

*Proof.* The derivative of the exponential; the distributional transform.

**Theorem (the separated functions).** For $f(x_+,x_-)=f_+(x_+)+f_-(x_-)$: $\hat f(\xi)=2\pi[\hat f_+(\xi_+)\delta(\xi_-)+\hat f_-(\xi_-)\delta(\xi_+)]$; the support in the dual cross.

*Proof.* The one-variable transforms and the deltas.

**Theorem (the Donoho–Stark uncertainty).** For $f\ne0$ supported in $T$ and $\hat f$ supported in $\Omega$: $|T|\,|\Omega|\ge(2\pi)^{2}$; the equality holds at the indicators of the subgroups.

*Proof.* The one-variable Donoho–Stark, $|T_1|\,|\Omega_1|\ge2\pi$, applied twice; the two-variable counting.

## Summary

| object | reduced |
|---|---|
| Fourier | $\hat f=(2\pi)^{-1}\int e^{-i(x_+\xi_++x_-\xi_-)}f$ |
| inverse | $f=(2\pi)^{-1}\int e^{i\langle x,\xi\rangle}\hat f$; $\mathcal F^2=$ reflection |
| Plancherel | $\|\hat f\|_2=\|f\|_2$; unitary |
| derivative | $\widehat{\partial_\pm f}=i\xi_\pm\hat f$; $\widehat{\Box f}=-\xi_+\xi_-\hat f$ |
| quadratics | supported at $\xi=0$ (delta derivatives) |
| uncertainty | $|T||\Omega|\ge1$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathcal F$ | the Fourier transform | this article |
| $\xi_\pm$ | the dual idempotent coordinates | this article |

## Further Reading

- [The Derivative, Regularity and the d'Alembertian in the Material Sector](the-derivative-regularity-and-the-dalembertian-in-the-material-sector.html), for the derivative.
- [Reduced Biquaternion Analysis](reduced-biquaternion-analysis.html), for the analysis of the algebra.
- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html), for the general theory.
