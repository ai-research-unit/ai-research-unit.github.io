# __The Spectrum and the Symmetric Functions on the Two Sectors__

## Introduction

For every element $\tilde Q$ of the biquaternion algebra the spectrum is the root set of one quadratic polynomial. Its two coefficients are the scalar part and the quaternionic norm. This article compares the polynomial and its roots on the Hermitian and anti-Hermitian sectors; the sectors differ in whether the root set lies on the real or the imaginary axis.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the characteristic quadratic and its roots | [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html) |
| the spectrum of a biquaternion | [Comparison of Spectral Theory](comparison-of-spectral-theory.html) |
| norms and invertibility | [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html) |
| the norm of the quaternionic product | [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |

## The Characteristic Quadratic

Write $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and put $B^2=Q_x^2+Q_y^2+Q_z^2$. The characteristic quadratic is

$$
p_Q(\eta)=\eta^2-2Q_t\eta+N(\tilde Q),
$$

where $N(\tilde Q)=Q_t^2+B^2$ is the quaternionic norm. Let $B$ be a square root of $B^2$. The roots are

$$
\eta_\pm=Q_t\pm iB.
$$

They satisfy

$$
\eta_++\eta_-=2Q_t=2\,\mathrm{Sc}\,\tilde Q,\qquad
\eta_+\eta_-=N(\tilde Q).
$$

Thus the two symmetric functions of the spectrum are the doubled scalar part and the quaternionic norm. The scalar part is additive; the norm is multiplicative.

## The Spectrum on $\mathbb{B}_\Psi$

For $\tilde Q=q_te_t+i\vec q'\in\mathbb{B}_\Psi$ with $q_t\in\mathbb{R}$ and $\vec q'\in\mathbb{R}^3$, one has $Q_t=q_t$ and $B^2=-\lvert\vec q'\rvert^2$. Choose $B=i\lvert\vec q'\rvert$. Then

$$
\eta_\pm=q_t\pm i(i\lvert\vec q'\rvert)=q_t\mp\lvert\vec q'\rvert\in\mathbb{R}.
$$

So the spectrum of a Hermitian element is real. It is a double root exactly when $\vec q'=0$, and $0$ is an eigenvalue exactly when $N(\tilde Q)=q_t^2-\lvert\vec q'\rvert^2=0$. An element of $\mathbb{B}_\Psi$ is invertible exactly when $q_t^2\ne\lvert\vec q'\rvert^2$.

## The Spectrum on $\mathbb{B}_\Phi$

For $\tilde Q=iq'_te_t+\vec q\in\mathbb{B}_\Phi$ with $q'_t\in\mathbb{R}$ and $\vec q\in\mathbb{R}^3$, one has $Q_t=iq'_t$ and $B^2=\lvert\vec q\rvert^2$. Choose $B=\lvert\vec q\rvert$. Then

$$
\eta_\pm=iq'_t\pm i\lvert\vec q\rvert=i(q'_t\pm\lvert\vec q\rvert)\in i\mathbb{R}.
$$

So the spectrum of an anti-Hermitian element is purely imaginary. It is a double root exactly when $\vec q=0$, and $0$ is an eigenvalue exactly when $N(\tilde Q)=-q'_t{}^2+\lvert\vec q\rvert^2=0$. An element of $\mathbb{B}_\Phi$ is invertible exactly when $q'_t{}^2\ne\lvert\vec q\rvert^2$.

## The Shared Functions

The two functions

$$
\tilde Q\longmapsto 2\,\mathrm{Sc}\,\tilde Q,\qquad
\tilde Q\longmapsto N(\tilde Q)=Q_t^2+B^2
$$

are defined on the whole algebra and restrict to both sectors. On $\mathbb{B}_\Psi$ they are the sum and product of two real roots; on $\mathbb{B}_\Phi$ they are the sum and product of two purely imaginary roots.

The Cayley–Hamilton identity reads

$$
\tilde Q^2-2(\mathrm{Sc}\,\tilde Q)\tilde Q+N(\tilde Q)e_t=0
$$

on the whole algebra and on each sector. It is the algebraic source of the two spectral functions.

## Limits

The spectrum is the algebraic eigenvalue spectrum of a biquaternion. It is not a physical frequency, energy or mass; the article uses no physical interpretation and no probability measurement.

## Summary

On both sectors the characteristic quadratic is $\eta^2-2Q_t\eta+N(\tilde Q)=0$ with roots $\eta_\pm=Q_t\pm iB$, sum $2\,\mathrm{Sc}\,\tilde Q$ and product $N(\tilde Q)$. On $\mathbb{B}_\Psi$ the roots are real, $t\mp\lvert\vec q'\rvert$; on $\mathbb{B}_\Phi$ they are purely imaginary, $i(q'_t\pm\lvert\vec q\rvert)$. The double root locus is the scalar axis on $\mathbb{B}_\Psi$ and the scalar line on $\mathbb{B}_\Phi$; the zero eigenvalue locus is the respective null cone.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tilde Q=Q_te_t+\vec Q$ | general element |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$ |
| $p_Q(\eta)$ | characteristic quadratic |
| $\eta_\pm$ | its two roots |
| $N(\tilde Q)$ | quaternionic norm |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The polynomial, roots and discriminant.
- [Comparison of Spectral Theory](comparison-of-spectral-theory.html). The comparison of spectral notions across the algebras.
- [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html). The norm and its zero set.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The two sectors.
