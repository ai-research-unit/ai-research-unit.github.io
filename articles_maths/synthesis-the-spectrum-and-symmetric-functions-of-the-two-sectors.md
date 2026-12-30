# __The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors__

## Introduction

For every element $\tilde Q$ of the biquaternion algebra the spectrum is the root set of one quadratic polynomial. Its two coefficients are the scalar part and the quaternionic norm. This article compares the polynomial and its roots on the Hermitian and anti-Hermitian sectors, and then states the one algebraic identity — invariance of the scalar part and the quaternionic norm under a $*$-unitary similarity — and its four sector readings. The sectors differ in whether the root set lies on the real or the imaginary axis, and the one identity fixes the same two functions on both sectors.

The article merges the spectrum article and the one-identity article. The identity is proved in the pure algebra; the word *conservation* is used only as the name of the pattern "fixed by a named group action", and no physical conservation law is proved.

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

## The Discriminant

The characteristic quadratic $p_Q(\eta)=\eta^2-2Q_t\eta+N(\tilde Q)$ has discriminant
$$
\Delta=p_Q=4Q_t^2-4N(\tilde Q)=4(Q_t^2-N(\tilde Q))=-4B^2.
$$
On $\mathbb{B}_\Psi$, where $Q_t=q_t$ and $B^2=-|\vec q'|^2$, this is $\Delta=4|\vec q'|^2\ge0$; on $\mathbb{B}_\Phi$, where $Q_t=iq'_t$ and $B^2=|\vec q|^2$, it is $\Delta=-4|\vec q|^2\le0$. The discriminant vanishes exactly on the double-root locus: the imaginary scalar line $\vec q'=0$ on $\mathbb{B}_\Psi$ and the real scalar line $\vec q=0$ on $\mathbb{B}_\Phi$. On $\mathbb{B}_\Psi$ the sign of $\Delta$ is non-negative and the roots are real; on $\mathbb{B}_\Phi$ it is non-positive and the roots are purely imaginary. This is the discriminant of [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html), computed in the biquaternion coordinates.

## The One Identity

Let $\tilde U\in\mathbb{B}$ satisfy $\tilde U\tilde U^{*}=e_t$. Since $\mathbb{B}$ is finite-dimensional, a right inverse is a two-sided inverse: $\tilde U^{*}\tilde U=e_t$. For every $\tilde Q_1\in\mathbb{B}$,

$$
2\,\mathrm{Sc}(\tilde U\tilde Q_1\tilde U^{*})=2\,\mathrm{Sc}(\tilde Q_1),
\qquad
N(\tilde U\tilde Q_1\tilde U^{*})=N(\tilde Q_1).
$$

**Proof of the first identity.** The scalar part is cyclic, $\mathrm{Sc}(AB)=\mathrm{Sc}(BA)$, and $\tilde U^{*}\tilde U=e_t$:

$$
2\,\mathrm{Sc}(\tilde U\tilde Q_1\tilde U^{*})
=2\,\mathrm{Sc}(\tilde Q_1\tilde U^{*}\tilde U)
=2\,\mathrm{Sc}(\tilde Q_1).
$$

**Proof of the second identity.** The quaternionic norm is multiplicative, $N(AB)=N(A)N(B)$, and $N(\tilde U^{*})=\overline{N(\tilde U)}$. From $\tilde U\tilde U^{*}=e_t$ we get $\lvert N(\tilde U)\rvert^2=1$, hence

$$
N(\tilde U\tilde Q_1\tilde U^{*})=N(\tilde U)N(\tilde Q_1)N(\tilde U^{*})=N(\tilde Q_1).
$$

The map $\mathrm{Ad}_{\tilde U}(\tilde Q_1)=\tilde U\tilde Q_1\tilde U^{*}$ is a $*$-automorphism and a similarity. It preserves the star and therefore both sectors; it also preserves the spectrum, and hence its sum and product.

### The Four Sector Readings

The identity gives two functions on each of the two sectors:

| sector | function | pure-mathematics reading |
|---|---|---|
| $\mathbb{B}_\Psi$ | $2\,\mathrm{Sc}$ | doubled scalar part; additive and fixed by $\mathrm{Ad}_{\tilde U}$ |
| $\mathbb{B}_\Psi$ | $N$ | quaternionic norm; multiplicative and fixed by $\mathrm{Ad}_{\tilde U}$ |
| $\mathbb{B}_\Phi$ | $2\,\mathrm{Sc}$ | doubled scalar part; its scalar coordinate is $iq'_t$ and is fixed by $\mathrm{Ad}_{\tilde U}$ |
| $\mathbb{B}_\Phi$ | $N$ | quaternionic norm with inertia $(3,1)$, fixed by $\mathrm{Ad}_{\tilde U}$ |

Equivalently, the one identity $\tilde U^{*}\tilde U=e_t$ fixes the two symmetric functions of the characteristic quadratic on both sectors. The word *conservation law* may be used for any one of these rows only after the group action $\mathrm{Ad}_{\tilde U}$ and the fixed function have been named. Nothing physical is asserted by the table.

### The Relation to the Two Forms

On $\mathbb{B}_\Psi$, $2\,\mathrm{Sc}$ is the scalar coordinate $q_t$ duplicated, and $N$ is the Lorentz quadratic $q_t^2-\lvert\vec q'\rvert^2$. On $\mathbb{B}_\Phi$, $2\,\mathrm{Sc}$ is $2iq'_t$ and $N$ is $-q'_t{}^2+\lvert\vec q\rvert^2$. The identity says that the same two algebraic functions — the additive scalar coordinate and the multiplicative norm — are the two invariant readings on each sector. The central $i$ exchanges the sectors and negates $N$ and the imaginary scalar coordinate, which is the sign relation of the exchange article.

### The Group and Its Limits

The condition $\tilde U\tilde U^{*}=e_t$ defines a group under multiplication. Its elements preserve both the star and the norm. The identity $\mathrm{Ad}_{\tilde U}$ preserves the four quantities above but does not preserve every function of the coordinates; it is a subfamily of the larger unit-norm congruence group treated in the similarity article.

## Limits

The spectrum is the algebraic eigenvalue spectrum of a biquaternion. It is not a physical frequency, energy or mass; the article uses no physical interpretation and no probability measurement. The invariance statement is algebraic: it assumes no physical action, no dynamical law, no Noether theorem and no physical conservation law. "Conservation" is only a name for invariance under the named group $\{\tilde U:\tilde U\tilde U^{*}=e_t\}$. The identity $\mathrm{Ad}_{\tilde U}$ preserves the scalar part and the norm but not every function of the coordinates; it is a subfamily of the larger unit-norm congruence group.

## Summary

On both sectors the characteristic quadratic is $\eta^2-2Q_t\eta+N(\tilde Q)=0$ with roots $\eta_\pm=Q_t\pm iB$, sum $2\,\mathrm{Sc}\,\tilde Q$ and product $N(\tilde Q)$, and discriminant $\Delta=-4B^2$, equal to $4|\vec q'|^2$ on $\mathbb{B}_\Psi$ and $-4|\vec q|^2$ on $\mathbb{B}_\Phi$. On $\mathbb{B}_\Psi$ the roots are real, $q_t\mp|\vec q'|$; on $\mathbb{B}_\Phi$ they are purely imaginary, $i(q'_t\pm|\vec q|)$. The double-root locus is the scalar axis on $\mathbb{B}_\Psi$ and the scalar line on $\mathbb{B}_\Phi$; the zero-eigenvalue locus is the respective N-null cone.

For $\tilde U\tilde U^{*}=e_t$ in the finite-dimensional algebra $\mathbb{B}$, one has $\tilde U^{*}\tilde U=e_t$ and $\mathrm{Ad}_{\tilde U}(\tilde Q_1)=\tilde U\tilde Q_1\tilde U^{*}$ fixes $2\,\mathrm{Sc}\,\tilde Q_1$ and $N(\tilde Q_1)$ for every $\tilde Q_1$. On the two sectors this gives four invariant readings: the scalar coordinate and the norm on each sector. The statement is pure algebra; the physical interpretation is not part of this series.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | general element |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$ |
| $p_Q(\eta)$ | characteristic quadratic |
| $\Delta$ | discriminant $-4B^2$ |
| $\eta_\pm$ | its two roots |
| $N(\tilde Q)$ | quaternionic norm |
| $\mathrm{Ad}_{\tilde U}$ | $\tilde Q_1\mapsto \tilde U\tilde Q_1\tilde U^{*}$ |
| $\tilde U^{*}\tilde U=\tilde U\tilde U^{*}=e_t$ | $*$-unitarity |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The polynomial, roots and discriminant.
- [The Discriminant on the Two Sectors](the-discriminant-on-the-two-sectors.html). The discriminant and its signs.
- [Comparison of Spectral Theory](comparison-of-spectral-theory.html). The comparison of spectral notions across the algebras.
- [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html). The norm and its zero set.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). Multiplicativity and level sets of $N$.
- [Norm and Unitary Conventions](norm-and-unitary-conventions.html). The unitary group and its conventions.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The sectors on which the four readings live.
- [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](the-spectrum-the-symmetric-functions-and-the-one-identity-on-the-two-sectors.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
