# __One Identity and Four Sector Invariants__

## Introduction

A single algebraic identity — invariance of the scalar part and the quaternionic norm under a $*$-unitary similarity — has four readings, one for each of the two functions on each of the two sectors. This article states the identity and its proof in the pure algebra. It uses the word *conservation* only as the name of the pattern “fixed by a named group action”; it proves no physical conservation law.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the norm and its multiplicativity | [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |
| norms and unitary conventions | [Norm and Unitary Conventions](norm-and-unitary-conventions.html) |
| the two sectors | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four forms | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the informational series | [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) |
| the material series | [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) |

## The Identity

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

## The Four Sector Readings

The identity gives two functions on each of the two sectors:

| sector | function | pure-mathematics reading |
|---|---|---|
| $\mathbb{B}_\Psi$ | $2\,\mathrm{Sc}$ | doubled scalar part; additive and fixed by $\mathrm{Ad}_{\tilde U}$ |
| $\mathbb{B}_\Psi$ | $N$ | quaternionic norm; multiplicative and fixed by $\mathrm{Ad}_{\tilde U}$ |
| $\mathbb{B}_\Phi$ | $2\,\mathrm{Sc}$ | doubled scalar part; its scalar coordinate is $iq'_t$ and is fixed by $\mathrm{Ad}_{\tilde U}$ |
| $\mathbb{B}_\Phi$ | $N$ | quaternionic norm with inertia $(3,1)$, fixed by $\mathrm{Ad}_{\tilde U}$ |

Equivalently, the one identity $\tilde U^{*}\tilde U=e_t$ fixes the two symmetric functions of the characteristic quadratic on both sectors. The word *conservation law* may be used for any one of these rows only after the group action $\mathrm{Ad}_{\tilde U}$ and the fixed function have been named. Nothing physical is asserted by the table.

## The Relation to the Two Forms

On $\mathbb{B}_\Psi$, $2\,\mathrm{Sc}$ is the scalar coordinate $q_t$ duplicated, and $N$ is the Lorentz quadratic $q_t^2-\lvert\vec q'\rvert^2$. On $\mathbb{B}_\Phi$, $2\,\mathrm{Sc}$ is $2iq'_t$ and $N$ is $-q'_t{}^2+\lvert\vec q\rvert^2$. The identity says that the same two algebraic functions — the additive scalar coordinate and the multiplicative norm — are the two invariant readings on each sector. The central $i$ exchanges the sectors and negates $N$ and the imaginary scalar coordinate, which is the sign relation of the exchange article.

## The Group and Its Limits

The condition $\tilde U\tilde U^{*}=e_t$ defines a group under multiplication. Its elements preserve both the star and the norm. The identity $\mathrm{Ad}_{\tilde U}$ preserves the four quantities above but does not preserve every function of the coordinates; it is a subfamily of the larger unit-norm congruence group treated in the similarity article.

## Limits

The article proves an algebraic invariance statement. It assumes no physical action, no dynamical law, no Noether theorem and no physical conservation law. “Conservation” is only a name for invariance under the named group $\{\tilde U:\tilde U\tilde U^{*}=e_t\}$.

## Summary

For $\tilde U\tilde U^{*}=e_t$ in the finite-dimensional algebra $\mathbb{B}$, one has $\tilde U^{*}\tilde U=e_t$ and $\mathrm{Ad}_{\tilde U}(\tilde Q_1)=\tilde U\tilde Q_1\tilde U^{*}$ fixes $2\,\mathrm{Sc}\,\tilde Q_1$ and $N(\tilde Q_1)$ for every $\tilde Q_1$. On the two sectors this gives four invariant readings: the scalar coordinate and the norm on each sector. The statement is pure algebra; the physical interpretation is not part of this series.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathrm{Ad}_{\tilde U}$ | $\tilde Q_1\mapsto \tilde U\tilde Q_1\tilde U^{*}$ |
| $\tilde U^{*}\tilde U=\tilde U\tilde U^{*}=e_t$ | $*$-unitarity |
| $2\,\mathrm{Sc}$ | doubled scalar part |
| $N$ | quaternionic norm |

## Further Reading

- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html). Multiplicativity and level sets of $N$.
- [Norm and Unitary Conventions](norm-and-unitary-conventions.html). The unitary group and its conventions.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The two symmetric functions.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The sectors on which the four readings live.
