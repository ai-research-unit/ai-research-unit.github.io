# __Fourier Analysis on $\mathbb{R}^{3}$__

## Introduction

On $\mathbb{R}^{3}$ the Fourier transform pairs $x=(x_{1},x_{2},x_{3})$ with $\xi=(\xi_{1},\xi_{2},\xi_{3})$ through $x\cdot\xi$, and the spherical symmetry of the space gives the spherical-harmonic decomposition of functions and the radial transform with the sinc kernel. This article treats the transform on $L^{1}$, the Schwartz class, Plancherel, and the spherical and radial theory. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *Fourier Analysis on Euclidean Spaces*.

## The Fourier Transform on $L^{1}$

**Definition.** For $f\in L^{1}(\mathbb{R}^{3})$,
$$
\widehat{f}(\xi)=\int_{\mathbb{R}^{3}}f(x)e^{-2\pi i\,x\cdot\xi}\,dx,\qquad \xi\in\mathbb{R}^{3}.
$$

**Properties.** $\lVert\widehat{f}\rVert_{\infty}\le\lVert f\rVert_{1}$; $\widehat{f}$ is continuous and vanishes at infinity (Riemann–Lebesgue); $\widehat{f*g}=\widehat{f}\,\widehat{g}$; for $A\in\mathrm{GL}_{3}(\mathbb{R})$, $\widehat{f\circ A}(\xi)=\lvert\det A\rvert^{-1}\widehat{f}(A^{-\mathsf T}\xi)$; the rotations $R\in\mathrm{SO}(3)$ commute with the transform.

**Inversion and the product formula.** If $f,\widehat{f}\in L^{1}$ then $f(x)=\int\widehat{f}(\xi)e^{2\pi i x\cdot\xi}d\xi$ a.e.; $\int f\widehat{g}=\int\widehat{f}g$.

**The derivative rules.** $\widehat{\partial_{i}f}(\xi)=2\pi i\xi_{i}\widehat{f}(\xi)$; $\widehat{x_{i}f}=-(2\pi i)^{-1}\partial_{\xi_{i}}\widehat{f}(\xi)$; under the transform the Laplacian $\Delta$ becomes multiplication by $-4\pi^{2}\lVert\xi\rVert^{2}$.

## The Schwartz Class, the Gaussian and the Topology

**The Schwartz class.** $\mathcal{S}(\mathbb{R}^{3})$, smooth with all derivatives decaying faster than any power of $\lVert x\rVert$, is stable under the transform; the Gaussian $g(x)=e^{-\pi\lVert x\rVert^{2}}$ satisfies $\widehat{g}=g$; the Hermite functions products $h_{m}(x_{1})h_{n}(x_{2})h_{p}(x_{3})$ are eigenfunctions with eigenvalues $(-i)^{m+n+p}$.

**Plancherel.** The transform extends to a unitary operator on $L^{2}(\mathbb{R}^{3})$: $\lVert\widehat{f}\rVert_{2}=\lVert f\rVert_{2}$; the inversion holds in $L^{2}$ and $\mathcal{F}^{2}f(x)=f(-x)$, $\mathcal{F}^{4}=I$.

**The spherical harmonics.** The space $L^{2}(S^{2})$ of functions on the unit sphere decomposes as $\bigoplus_{l\ge0}\mathcal{H}_{l}$, where $\mathcal{H}_{l}$ is the space of spherical harmonics of degree $l$, of dimension $2l+1$; the spherical harmonics are the eigenvectors of the spherical Laplacian, with eigenvalue $-l(l+1)$. Every $f\in L^{2}(\mathbb{R}^{3})$ expands in spherical harmonics with radial coefficients:
$$
f(r,\omega)=\sum_{l,m}f_{l,m}(r)Y_{l}^{m}(\omega).
$$

**The transform on the spherical harmonics.** The Fourier transform acts on each degree $l$ as a scaled radial transform with the Bessel function $J_{l+1/2}$:
$$
\widehat{f}_{l,m}(\rho,\eta)=\sum_{m'}Y_{l}^{m'}(\eta)\,(-i)^{l}\,(2\pi)\rho^{-1/2}\int_{0}^{\infty}f_{l,m}(r)\,J_{l+1/2}(2\pi r\rho)\,\sqrt{r}\,dr.
$$

**The radial transform and the sinc.** For a radial $f(x)=f_{0}(r)$,
$$
\widehat{f}(\xi)=\frac{4\pi}{\lVert\xi\rVert}\int_{0}^{\infty}f_{0}(r)\,\frac{\sin(2\pi r\lVert\xi\rVert)}{4\pi r\lVert\xi\rVert}\cdot 4\pi r^{2}\,dr=\frac{2}{\lVert\xi\rVert}\int_{0}^{\infty}f_{0}(r)\sin(2\pi r\lVert\xi\rVert)\,r\,dr,
$$
the **sinc kernel**; for the radial part of the Laplacian, $\Delta f=f_{0}''+\frac{2}{r}f_{0}'$, and $u(x,t)=(4\pi t)^{-3/2}e^{-\lVert x\rVert^{2}/4t}$ solves the heat equation.

**Summary.** On $\mathbb{R}^{3}$ the Fourier transform is unitary on $L^{2}$, commutes with rotations, and decomposes along the spherical harmonics $Y_{l}^{m}$ of $S^{2}$; on radial functions it reduces to a one-variable transform with the sinc kernel, and the Laplacian becomes the multiplication by $-4\pi^{2}\lVert\xi\rVert^{2}$.
