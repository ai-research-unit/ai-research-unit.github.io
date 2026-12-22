# __The Informational Sector of the Biquaternions__

## Introduction

This article is the instance of the finite-dimensional theory at the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$. It records the isomorphism $\mathbb B\cong M_2(\mathbb C)$, the sector $\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$, the trace $2\,\mathrm{Sc}$ and the state space, and it points to the twenty-article Informational Theory on Biquaternions series, of which this article is the general-theory upstream. The general definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html).

## The Algebra and Its Sector

The biquaternion algebra is
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),
$$
with the Hermitian conjugation ${}^{*}=\overline{{}^{\natural}}$ (quaternion conjugation composed with coefficient conjugation). Its informational sector is the Hermitian slice
$$
\mathbb B_\Psi=\{\tilde Q\in\mathbb B:\tilde Q^{*}=\tilde Q\}
 =\{q_t e_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\}
 \cong\mathrm{Herm}_2(\mathbb C),
\qquad \dim_{\mathbb R}\mathbb B_\Psi=4.
$$
The positive cone is the Lorentz cone
$$
C=\{\tilde Q\in\mathbb B_\Psi:\tilde Q\ge0\}=\{q_te_t+i\vec q':q_t\ge|\vec q'|\},
$$
the order unit is $e_t$, and the canonical trace is $\tau(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$, which equals the matrix trace of $M_2(\mathbb C)$; $\tau(e_t)=2$ and $\tau(e)=1$ for every rank-one Hermitian idempotent. A state is an element $\tilde\rho\in C$ with $2\,\mathrm{Sc}(\tilde\rho)=1$, equivalently
$$
\tilde\rho=\frac12\bigl(e_t+i\vec r\cdot\mathbf e\bigr),\qquad \vec r\in\mathbb R^3,\quad |\vec r|\le1.
$$
The pure states are the rank-one Hermitian idempotents ($|\vec r|=1$, the Bloch sphere) and the maximally mixed state is $e_t/2$. The entropy is $S(\tilde\rho)=-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$ with $0\le S\le\log2$.

The general definitions, the state space and the entropy are specialised from [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html), [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html) and [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html).

## Minimality

Among the finite-dimensional unital complex $\mathrm{C}^{*}$-algebras, the simple algebras are $M_n(\mathbb C)$; the quantum layer requires $n\ge2$. The smallest such algebra is $M_2(\mathbb C)$, and $\mathbb B\cong M_2(\mathbb C)$ is exactly this minimal complex case. Among the real-type algebras, the smallest with a nontrivial Hermitian sector is $M_2(\mathbb R)$ (the split-quaternion algebra with its positive involution), with a three-dimensional sector. The quaternion algebra $\mathbb H=M_1(\mathbb H)$ has a one-dimensional Hermitian sector and a trivial information theory. The biquaternion algebra therefore is the minimal complex case with a nontrivial informational sector.

## The Biquaternion Series

The twenty articles of the biquaternion informational series are the specialisation of the general finite-dimensional articles at $\mathbb B\cong M_2(\mathbb C)$:

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) — the lead article of the series.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html) — from [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html).
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html) — from [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html).
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html) — from [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html).
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) — from [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html).
- [Biquaternion Accessible Information: The Holevo Bound and Discord](biquaternion-accessible-information-the-holevo-bound-and-discord.html) — from [Accessible Information: The Holevo Bound and Discord](accessible-information-the-holevo-bound-and-discord.html).
- [Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction](biquaternion-information-protocols-no-cloning-teleportation-and-error-correction.html) — from [Information Protocols: No-Cloning, Teleportation and Error Correction](information-protocols-no-cloning-teleportation-and-error-correction.html).
- [Biquaternion Information Thermodynamics: Erasure, Work and the Demon](biquaternion-information-thermodynamics-erasure-work-and-the-demon.html) — from [Information Thermodynamics: Erasure, Work and the Demon](information-thermodynamics-erasure-work-and-the-demon.html).
- [Biquaternion Entropy Rates and Tensor Powers](biquaternion-entropy-rates-and-tensor-powers.html) — from [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html).
- The thermality articles ([Biquaternion Gibbs States and the Modular Hamiltonian](biquaternion-gibbs-states-and-the-modular-hamiltonian.html), [Biquaternion Thermality: KMS States and the Modular Flow](biquaternion-thermality-kms-states-and-the-modular-flow.html), [Biquaternion Temperature as a Period and Thermal Time](biquaternion-temperature-as-a-period-and-thermal-time.html)) are instances of the general thermality articles.
- The nine asymptotic articles are the instances of the finite-dimensional lifts of the classical asymptotic theorems: [Biquaternion Large Deviations and the Rate Function](biquaternion-large-deviations-and-the-rate-function.html), [Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum](biquaternion-asymptotic-tensor-rank-and-the-asymptotic-spectrum.html), [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html), [Biquaternion Description Length and Prefix Codes](biquaternion-description-length-and-prefix-codes.html), [Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html), [Biquaternion Method of Types and the Counting of Errors](biquaternion-method-of-types-and-the-counting-of-errors.html), [Biquaternion Shearer's Inequality and the Entropy Method](biquaternion-shearers-inequality-and-the-entropy-method.html) and [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html), together with the entropy-rates article above.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ | the biquaternion algebra, $\cong M_2(\mathbb C)$ |
| $\mathbb B_\Psi$ | the informational sector, $\cong\mathrm{Herm}_2(\mathbb C)$ |
| $e_t$ | the order unit $1$ |
| $\tau=2\,\mathrm{Sc}$ | the canonical trace, the matrix trace |
| $\tilde\rho=\frac12(e_t+i\vec r\cdot\mathbf e)$ | a state, $|\vec r|\le1$ |
| $S(\tilde\rho)=-2\,\mathrm{Sc}(\tilde\rho\log\tilde\rho)$ | the entropy |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The lead of the biquaternion series.
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The general matrix instance.
- [The Informational Sector of the Quaternions and Split Quaternions](the-informational-sector-of-the-quaternions-and-split-quaternions.html). The real algebras that complexify to $\mathbb B$.
