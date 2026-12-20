# __Harmonic Analysis on $\mathbb{C}^{3}$__

## Introduction

This article treats harmonic analysis on the abelian group $\mathbb{C}^{3}\cong\mathbb{R}^{6}$: the Fourier transform on $L^{1}(\mathbb{C}^{3})$, convolution, the Paley–Wiener theorem, spherical harmonics on $S^{5}$, and the radial Fourier transform. The space is *The Complex Three-Dimensional Space*; the topology is *The Topology of $\mathbb{C}^{3}$*; the analysis is *Analysis on $\mathbb{C}^{3}$*. The general theory is *Harmonic Analysis on $\mathbb{R}^{n}$*, *The Fourier Transform* and *The Paley–Wiener Theorem*.

**The transform is the six-dimensional real Fourier transform.** As a real vector space $\mathbb{C}^{3}\cong\mathbb{R}^{6}$ with the inner product $\operatorname{Re}H(Q,V)$; the characters are $Q\mapsto e^{2\pi i\operatorname{Re}H(Q,V)}$, and the Laplacian is $\Delta=4\sum_{j}\partial_{Q_{j}}\partial_{\bar Q_{j}}$.

## The Fourier Transform and Convolution

**The Fourier transform on $\mathbb{C}^{3}$ is the transform on $\mathbb{R}^{6}$ under the identification of coordinates.**

**Definition.** For $f\in L^{1}(\mathbb{C}^{3})$,
$$
\hat f(V)=\int_{\mathbb{C}^{3}}f(Q)\,e^{-2\pi i\operatorname{Re}H(Q,V)}\,dQ,
$$
where $dQ$ is Lebesgue measure on $\mathbb{R}^{6}\cong\mathbb{C}^{3}$.

**Theorem (the basic properties).** $\hat f$ is bounded, continuous and vanishes at infinity; $\widehat{f*g}=\hat f\hat g$ for $f,g\in L^{1}$; if $\hat f\in L^{1}$ then $f(Q)=\int\hat f(V)e^{2\pi i\operatorname{Re}H(Q,V)}\,dV$ at every Lebesgue point; and the Plancherel theorem holds:
$$
\int_{\mathbb{C}^{3}}\lvert f(Q)\rvert^{2}\,dQ=\int_{\mathbb{C}^{3}}\lvert\hat f(V)\rvert^{2}\,dV.
$$

*Proof.* In the real coordinates $(x_{1},y_{1},x_{2},y_{2},x_{3},y_{3})$ the pairing $\operatorname{Re}H(Q,V)$ is the Euclidean inner product, so these are the standard theorems of Fourier analysis on $\mathbb{R}^{6}$.

**Remark (the complex-linear reading).** The character factorises as
$$
e^{2\pi i\operatorname{Re}H(Q,V)}=\prod_{j=1}^{3}e^{\pi i(Q_{j}\bar V_{j}+\bar Q_{j}V_{j})},
$$
so the transform is the tensor product of the three two-dimensional real transforms.

## The Paley–Wiener Theorem

**Entire functions of exponential type are the Fourier transforms of distributions supported in compact sets.**

**Theorem (Paley–Wiener).** Let $K\subset\mathbb{C}^{3}$ be compact convex and let $f$ be a distribution supported in $K$. Then $\hat f(V)$ extends to an entire function of $V\in\mathbb{C}^{3}\otimes\mathbb{C}$ of exponential type satisfying
$$
\lvert\hat f(V)\rvert\le C(1+\lVert V\rVert)^{N}e^{2\pi h_{K}(\operatorname{Im}V)},
$$
where $h_{K}$ is the support function of $K$. Conversely every entire function satisfying such an estimate is the Fourier transform of a distribution supported in $K$.

*Proof.* For smooth compactly supported $f$, the integral defining $\hat f$ converges uniformly for complex $V$ and $\lvert e^{-2\pi i\operatorname{Re}H(Q,V)}\rvert\le e^{2\pi h_{K}(\operatorname{Im}V)}$, giving the estimate; the converse is the Paley–Wiener theorem in $\mathbb{R}^{6}$.

## Spherical Harmonics and the Laplacian

**The Laplacian splits into a radial part and the spherical Laplacian; the harmonics of degree $\ell$ on $S^{5}$ have dimension $\binom{\ell+5}{5}-\binom{\ell+3}{5}$.**

**Theorem (the polar decomposition).** Writing $Q=r\theta$ with $r=\lVert Q\rVert$ and $\theta\in S^{5}$,
$$
\Delta=\frac{\partial^{2}}{\partial r^{2}}+\frac{5}{r}\frac{\partial}{\partial r}+\frac{1}{r^{2}}\Delta_{S^{5}}.
$$
The eigenfunctions of $\Delta_{S^{5}}$ are the spherical harmonics of degree $\ell\ge0$, with eigenvalue $-\ell(\ell+4)$; the space $\mathcal H_{\ell}$ of degree-$\ell$ harmonics has dimension
$$
\dim\mathcal H_{\ell}=\binom{\ell+5}{5}-\binom{\ell+3}{5}.
$$

*Proof.* The polar decomposition of the Laplacian in $\mathbb{R}^{6}$ gives the displayed formula with coefficient $5=r^{-1}(n-1)$; a homogeneous harmonic polynomial of degree $\ell$ restricts to an eigenfunction with eigenvalue $-\ell(\ell+n-2)=-\ell(\ell+4)$, and its dimension is the number of degree-$\ell$ monomials in six variables minus the number of those divisible by $\lVert x\rVert^{2}$.

**Remark (the radial transform).** For a radial $f(Q)=f_{0}(r)$, the Fourier transform depends only on $s=\lVert V\rVert$ and is given by the Hankel transform
$$
\hat f(V)=2\pi\int_{0}^{\infty}f_{0}(r)\,J_{2}(2\pi rs)\,r^{5}\,dr,
$$
where $J_{2}$ is the Bessel function of order $2$ and the factor $r^{5}$ is the measure of the sphere $S^{5}$.

## Summary

- $\mathbb{C}^{3}\cong\mathbb{R}^{6}$ with the inner product $\operatorname{Re}H$; the Fourier transform is the six-dimensional transform, with convolution, inversion and Plancherel.
- The Paley–Wiener theorem identifies Fourier transforms of compactly supported distributions with entire functions of exponential type bounded by the support function.
- $\Delta=\partial_{r}^{2}+\frac{5}{r}\partial_{r}+r^{-2}\Delta_{S^{5}}$; spherical harmonics of degree $\ell$ have eigenvalue $-\ell(\ell+4)$ and dimension $\binom{\ell+5}{5}-\binom{\ell+3}{5}$.

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the real coordinates.
- [Analysis on $\mathbb{C}^{3}$](analysis-on-c3.html), for the Laplacian and holomorphic functions.
- [The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$](the-unit-sphere-and-the-hopf-fibration-on-c3.html), for the sphere $S^{5}$.
- *Harmonic Analysis on $\mathbb{R}^{n}$*, for the general theory.
