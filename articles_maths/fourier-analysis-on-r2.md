# __Fourier Analysis on $\mathbb{R}^{2}$__

## Introduction

On $\mathbb{R}^{2}$ the Fourier transform pairs the coordinates $x=(x_{1},x_{2})$ with the frequencies $\xi=(\xi_{1},\xi_{2})$ through the scalar product $x\cdot\xi=x_{1}\xi_{1}+x_{2}\xi_{2}$. Because $\mathbb{R}^{2}=\mathbb{R}\times\mathbb{R}$, the transform is the tensor product of two one-dimensional transforms, and rotations act on it in a simple way. This article treats the transform on $L^{1}$, the Schwartz class, Plancherel's theorem and the radial case. The space is *The Real Vector Space $\mathbb{R}^{2}$*; the general theory is *Fourier Analysis on Euclidean Spaces*.

## The Fourier Transform on $L^{1}$

**Definition.** For $f\in L^{1}(\mathbb{R}^{2})$,
$$
\widehat{f}(\xi)=\int_{\mathbb{R}^{2}}f(x)\,e^{-2\pi i\,x\cdot\xi}\,dx,\qquad \xi\in\mathbb{R}^{2}.
$$

**Properties.** $\widehat{f}$ is bounded with $\lVert\widehat{f}\rVert_{\infty}\le\lVert f\rVert_{1}$, continuous, and tends to $0$ at infinity (Riemann–Lebesgue). If $f,g\in L^{1}$ and $h=f*g$ is the convolution, then $\widehat{h}=\widehat{f}\,\widehat{g}$; if $f(x)$ is replaced by $f(-x)$ then $\widehat{f}(\xi)$ is replaced by $\widehat{f}(-\xi)$.

**Linear changes.** For $A\in\mathrm{GL}_{2}(\mathbb{R})$, $\widehat{f\circ A}(\xi)=\lvert\det A\rvert^{-1}\widehat{f}(A^{-\mathsf T}\xi)$; for the dilation $\delta_{a}f(x)=f(ax)$, $\widehat{\delta_{a}f}(\xi)=a^{-2}\widehat{f}(\xi/a)$. In particular the **rotations** $R\in\mathrm{O}(2)$ commute with the transform: $\widehat{f\circ R}=\widehat{f}\circ R$.

**Inversion.** If $f,\widehat{f}\in L^{1}$, then $f(x)=\int\widehat{f}(\xi)e^{2\pi i x\cdot\xi}d\xi$ almost everywhere. The **product formula** $\int f\widehat{g}=\int\widehat{f}g$ holds for $f,g\in L^{1}$.

## The Schwartz Class and the Gaussian

**The Schwartz class.** $\mathcal{S}(\mathbb{R}^{2})$ is the space of smooth functions all of whose derivatives decay faster than any power of $\lVert x\rVert$. It is stable under $\partial_{x_{i}}$, multiplication by $x_{i}$ and the Fourier transform; $\widehat{\partial_{i}f}(\xi)=2\pi i\xi_{i}\widehat{f}(\xi)$ and $\widehat{x_{i}f}=-(2\pi i)^{-1}\partial_{\xi_{i}}\widehat{f}$.

**The Gaussian.** $g(x)=e^{-\pi\lVert x\rVert^{2}}$ satisfies $\widehat{g}=g$; more generally $\widehat{e^{-\pi a\lVert x\rVert^{2}}}=a^{-1}e^{-\pi\lVert\xi\rVert^{2}/a}$ for $a>0$. The Hermite functions products $h_{m}(x_{1})h_{n}(x_{2})$ (with $h_{m}$ the one-dimensional Hermite functions) form an eigenbasis of the transform on $\mathcal{S}(\mathbb{R}^{2})$, with eigenvalue $(-i)^{m+n}$; the **Hermite expansion** is the spectral decomposition.

**The tensor product.** If $f(x_{1},x_{2})=g(x_{1})h(x_{2})$, then $\widehat{f}(\xi_{1},\xi_{2})=\widehat{g}(\xi_{1})\widehat{h}(\xi_{2})$; since these products are total in $\mathcal{S}(\mathbb{R}^{2})$, the transform on the plane is the tensor square of the one-dimensional transform.

## Plancherel and the Radial Case

**Plancherel.** The transform extends from $\mathcal{S}(\mathbb{R}^{2})$ to a unitary operator on $L^{2}(\mathbb{R}^{2})$:
$$
\lVert\widehat{f}\rVert_{2}=\lVert f\rVert_{2},\qquad \int_{\mathbb{R}^{2}}f\,\overline{g}=\int_{\mathbb{R}^{2}}\widehat{f}\,\overline{\widehat{g}},
$$
and the inversion formula $f(x)=\int\widehat{f}(\xi)e^{2\pi i x\cdot\xi}d\xi$ holds in $L^{2}$, with $\widehat{\widehat{f}}(x)=f(-x)$. The operator has order $4$ up to the reflection: $\mathcal{F}^{4}=I$.

**The radial functions.** If $f(x)=f_{0}(\lVert x\rVert)$ is radial, then $\widehat{f}$ is radial and
$$
\widehat{f}(\xi)=2\pi\int_{0}^{\infty}f_{0}(r)\,J_{0}(2\pi r\lVert\xi\rVert)\,r\,dr,
$$
with $J_{0}$ the Bessel function of order $0$; this is the **Hankel transform** of order $0$. Radially, the Fourier transform reduces to a one-variable transform of Bessel type; the Gaussian corresponds to the self-reciprocal radial function.

**The uncertainty and the Laplacian.** The uncertainty principle holds in the form $\lVert x f\rVert_{2}^{2}\,\lVert\xi\widehat{f}\rVert_{2}^{2}\ge(4\pi)^{-2}\lVert f\rVert_{2}^{4}$ per coordinate. Under the transform the Laplacian $\Delta=\partial_{1}^{2}+\partial_{2}^{2}$ becomes multiplication by $-4\pi^{2}\lVert\xi\rVert^{2}$, and the heat equation $\partial_{t}u=\Delta u$ is solved by convolution with the Gaussian kernel $(4\pi t)^{-1}e^{-\lVert x\rVert^{2}/4t}$.

**Summary.** On $\mathbb{R}^{2}$ the Fourier transform is the tensor square of the one-dimensional transform; it maps $L^{1}$ to continuous bounded functions, preserves the Schwartz class and is unitary on $L^{2}$; rotations commute with it and on radial functions it is the Hankel transform with Bessel kernel $J_{0}$.
