# __Fourier Analysis on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ the Fourier transform pairs $x=(x_{1},\dots,x_{4})$ with $\xi=(\xi_{1},\dots,\xi_{4})$ through $x\cdot\xi$; the symmetry group is $\mathrm{O}(4)$, whose unit sphere is $S^{3}$, so functions decompose in the spherical harmonics on $S^{3}$ (of dimensions $(l+1)^{2}$) with a radial transform of Bessel type. This article treats the transform on $L^{1}$, the Schwartz class, Plancherel, and the radial and spherical theory. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *Fourier Analysis on Euclidean Spaces*.

## The Fourier Transform on $L^{1}$

**Definition.** For $f\in L^{1}(\mathbb{R}^{4})$,
$$
\widehat{f}(\xi)=\int_{\mathbb{R}^{4}}f(x)e^{-2\pi i\,x\cdot\xi}\,dx,\qquad \xi\in\mathbb{R}^{4}.
$$

**Properties.** $\lVert\widehat{f}\rVert_{\infty}\le\lVert f\rVert_{1}$; $\widehat{f}$ is continuous and vanishes at infinity; $\widehat{f*g}=\widehat{f}\,\widehat{g}$; for $A\in\mathrm{GL}_{4}(\mathbb{R})$, $\widehat{f\circ A}(\xi)=\lvert\det A\rvert^{-1}\widehat{f}(A^{-\mathsf T}\xi)$; the rotations $R\in\mathrm{O}(4)$ commute with the transform.

**Inversion and the derivative rules.** If $f,\widehat{f}\in L^{1}$, $f(x)=\int\widehat{f}(\xi)e^{2\pi i x\cdot\xi}d\xi$ a.e.; $\widehat{\partial_{i}f}(\xi)=2\pi i\xi_{i}\widehat{f}(\xi)$; $\widehat{x_{i}f}=-(2\pi i)^{-1}\partial_{\xi_{i}}\widehat{f}$; the Laplacian becomes multiplication by $-4\pi^{2}\lVert\xi\rVert^{2}$: the transform diagonalises $\Delta$.

**The x-space and ξ-space.** The transform is symmetric between position and frequency; the product $x\cdot\xi$ is the Euclidean pairing of $\mathbb{R}^{4}$; the reflection $\mathcal{F}^{2}f(x)=f(-x)$ uses the central inversion of $\mathbb{R}^{4}$.

## The Schwartz Class, the Gaussian and Plancherel

**The Schwartz class.** $\mathcal{S}(\mathbb{R}^{4})$, smooth with all derivatives decaying faster than any power of $\lVert x\rVert$, is stable under $\mathcal{F}$; the Gaussian $g(x)=e^{-\pi\lVert x\rVert^{2}}$ satisfies $\widehat{g}=g$; the products of four Hermite functions $h_{m_{1}}(x_{1})\cdots h_{m_{4}}(x_{4})$ are eigenfunctions with eigenvalues $(-i)^{m_{1}+\dots+m_{4}}$.

**Plancherel.** The transform extends to a unitary operator on $L^{2}(\mathbb{R}^{4})$: $\lVert\widehat{f}\rVert_{2}=\lVert f\rVert_{2}$ and the inversion holds in $L^{2}$; $\mathcal{F}^{4}=I$.

**The heat and Schrödinger kernels.** The heat kernel $(4\pi t)^{-2}e^{-\lVert x\rVert^{2}/4t}$ solves $\partial_{t}u=\Delta u$ and is self-reciprocal up to scaling; the fundamental solution of the Laplacian in $\mathbb{R}^{4}$ is $\frac{1}{4\pi^{2}\lVert x\rVert^{2}}$, whose Fourier transform is $-\frac{1}{4\pi^{2}\lVert\xi\rVert^{2}}$ up to a constant.

## Spherical Harmonics on $S^{3}$ and the Radial Case

**The spherical harmonics.** $L^{2}(S^{3})$ decomposes as $\bigoplus_{l\ge0}\mathcal{H}_{l}$, where $\mathcal{H}_{l}$ is the space of spherical harmonics of degree $l$ on $S^{3}$, of dimension $(l+1)^{2}$; the spherical Laplacian acts with eigenvalue $-l(l+2)$. The functions are the restrictions to $S^{3}$ of the harmonic homogeneous polynomials of degree $l$ in four variables (the space of dimension $\binom{l+3}{3}-\binom{l+1}{3}=(l+1)^{2}$).

**The transform in spherical harmonics.** Each spherical harmonic degree $l$ is preserved by $\mathcal{F}$ (up to the factor $(-i)^{l}$) and the radial coefficient transforms with the Bessel function $J_{l+1}$:
$$
\widehat{f}_{l,m}(\rho,\eta)=(-i)^{l}\,\frac{2\pi}{\rho}\int_{0}^{\infty}f_{l,m}(r)\,J_{l+1}(2\pi r\rho)\,r\,dr.
$$

**The radial transform.** For a radial $f(x)=f_{0}(r)$,
$$
\widehat{f}(\xi)=\frac{4\pi^{2}}{\lVert\xi\rVert}\int_{0}^{\infty}f_{0}(r)\,J_{1}(2\pi r\lVert\xi\rVert)\,r^{2}\,dr;
$$
the radial Laplacian is $\Delta f=f_{0}''+\frac{3}{r}f_{0}'$; the radial measure is $4\pi^{2}r^{3}dr$ (the area of $S^{3}$ is $2\pi^{2}$).

**Summary.** On $\mathbb{R}^{4}$ the Fourier transform is unitary on $L^{2}$, commutes with $\mathrm{O}(4)$, and decomposes along the spherical harmonics on $S^{3}$ of dimensions $(l+1)^{2}$ with radial transforms involving $J_{l+1}$; the Laplacian becomes $-4\pi^{2}\lVert\xi\rVert^{2}$ and the Gaussian is self-reciprocal.
