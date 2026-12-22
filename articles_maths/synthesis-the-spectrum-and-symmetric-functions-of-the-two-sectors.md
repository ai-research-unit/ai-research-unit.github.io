# __The Spectrum and the Symmetric Functions on the Two Sectors__

## Introduction

For every element $Q$ of the biquaternion algebra the spectrum is the root set of one quadratic polynomial. Its two coefficients are the scalar part and the quaternionic norm. This article compares the polynomial and its roots on the Hermitian and anti-Hermitian sectors; the sectors differ in whether the root set lies on the real or the imaginary axis.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the characteristic quadratic and its roots | [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html) |
| the spectrum of a biquaternion | [Comparison of Spectral Theory](comparison-of-spectral-theory.html) |
| norms and invertibility | [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html) |
| the norm of the quaternionic product | [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |

## The Characteristic Quadratic

Write $Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and put $B^2=Q_x^2+Q_y^2+Q_z^2$. The characteristic quadratic is

$$
p_Q(\eta)=\eta^2-2Q_t\eta+N(Q),
$$

where $N(Q)=Q_t^2+B^2$ is the quaternionic norm. Let $B$ be a square root of $B^2$. The roots are

$$
\eta_\pm=Q_t\pm iB.
$$

They satisfy

$$
\eta_++\eta_-=2Q_t=2\,\mathrm{Sc}\,Q,\qquad
\eta_+\eta_-=N(Q).
$$

Thus the two symmetric functions of the spectrum are the doubled scalar part and the quaternionic norm. The scalar part is additive; the norm is multiplicative.

## The Spectrum on $\mathbb{B}_\Psi$

For $Q=t e_t+i\vec s\in\mathbb{B}_\Psi$ with $t\in\mathbb{R}$ and $\vec s\in\mathbb{R}^3$, one has $Q_t=t$ and $B^2=-\lvert\vec s\rvert^2$. Choose $B=i\lvert\vec s\rvert$. Then

$$
\eta_\pm=t\pm i(i\lvert\vec s\rvert)=t\mp\lvert\vec s\rvert\in\mathbb{R}.
$$

So the spectrum of a Hermitian element is real. It is a double root exactly when $\vec s=0$, and $0$ is an eigenvalue exactly when $N(Q)=t^2-\lvert\vec s\rvert^2=0$. An element of $\mathbb{B}_\Psi$ is invertible exactly when $t^2\ne\lvert\vec s\rvert^2$.

## The Spectrum on $\mathbb{B}_\Phi$

For $Q=ip_0e_t+\vec p\in\mathbb{B}_\Phi$ with $p_0\in\mathbb{R}$ and $\vec p\in\mathbb{R}^3$, one has $Q_t=ip_0$ and $B^2=\lvert\vec p\rvert^2$. Choose $B=\lvert\vec p\rvert$. Then

$$
\eta_\pm=ip_0\pm i\lvert\vec p\rvert=i(p_0\pm\lvert\vec p\rvert)\in i\mathbb{R}.
$$

So the spectrum of an anti-Hermitian element is purely imaginary. It is a double root exactly when $\vec p=0$, and $0$ is an eigenvalue exactly when $N(Q)=-p_0^2+\lvert\vec p\rvert^2=0$. An element of $\mathbb{B}_\Phi$ is invertible exactly when $p_0^2\ne\lvert\vec p\rvert^2$.

## The Shared Functions

The two functions

$$
Q\longmapsto 2\,\mathrm{Sc}\,Q,\qquad
Q\longmapsto N(Q)=Q_t^2+B^2
$$

are defined on the whole algebra and restrict to both sectors. On $\mathbb{B}_\Psi$ they are the sum and product of two real roots; on $\mathbb{B}_\Phi$ they are the sum and product of two purely imaginary roots.

The Cayley–Hamilton identity reads

$$
Q^2-2(\mathrm{Sc}\,Q)Q+N(Q)e_t=0
$$

on the whole algebra and on each sector. It is the algebraic source of the two spectral functions.

## Limits

The spectrum is the algebraic eigenvalue spectrum of a biquaternion. It is not a physical frequency, energy or mass; the article uses no physical interpretation and no probability measurement.

## Summary

On both sectors the characteristic quadratic is $\eta^2-2Q_t\eta+N(Q)=0$ with roots $\eta_\pm=Q_t\pm iB$, sum $2\,\mathrm{Sc}\,Q$ and product $N(Q)$. On $\mathbb{B}_\Psi$ the roots are real, $t\mp\lvert\vec s\rvert$; on $\mathbb{B}_\Phi$ they are purely imaginary, $i(p_0\pm\lvert\vec p\rvert)$. The double root locus is the scalar axis on $\mathbb{B}_\Psi$ and the scalar line on $\mathbb{B}_\Phi$; the zero eigenvalue locus is the respective null cone.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $Q=Q_te_t+\vec Q$ | general element |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$ |
| $p_Q(\eta)$ | characteristic quadratic |
| $\eta_\pm$ | its two roots |
| $N(Q)$ | quaternionic norm |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The polynomial, roots and discriminant.
- [Comparison of Spectral Theory](comparison-of-spectral-theory.html). The comparison of spectral notions across the algebras.
- [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html). The norm and its zero set.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two sectors.
