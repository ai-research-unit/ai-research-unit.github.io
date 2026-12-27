# __Biquaternion Replica Moments and the Area Law__

## Introduction

For a state $\tilde\rho$ of the biquaternion register $\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C)$ and a block $X$ of sites, the moments of the reduced state are
$$
Z_k=\operatorname{tr}\bigl(\rho_X^k\bigr)=\sum_{i}\lambda_i^k,
\qquad k=1,2,\dots,
$$
where $\rho_X$ is the $2^m(\mathbb C)$-matrix image of the reduced biquaternion state and $\lambda_i$ are its eigenvalues. This article is the biquaternion specialisation of [Replica Moments and the Area Law on a Register](replica-moments-and-the-area-law-on-a-register.html); the moments, the Rényi entropies, the replica identity and the area-law hypothesis are stated and proved there and are cited, not reproved. It records the biquaternion normalization, the cyclic permutation in the biquaternion register, the worked one-parameter family, and the cut bound with the cut-factorization hypothesis. The biquaternion entropy inequalities are in [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html), which carries the cut bound but no replica section; this article supplies the replica specialisation.

All states are normalized by $2^n\,\mathrm{Sc}(\tilde\rho)=1$ on a register of $n$ factors; on a block of $m$ sites the normalization is $2^m\,\mathrm{Sc}(\tilde\rho_X)=1$. Entropies are in nats unless bits are stated; the base conversion is $S_{\text{bit}}=S_{\text{nat}}/\ln2$.

## Moments and Rényi Entropies

**Definition.** For a state $\rho_X$ of $M_{2^m}(\mathbb C)$,
$$
Z_k=\operatorname{tr}(\rho_X^k),\qquad
S_k(\rho_X)=\frac{1}{1-k}\log Z_k\quad(k\ne1),
$$
with the limit
$$
S_1(\rho_X)=\lim_{k\to1}S_k(\rho_X)=-\operatorname{tr}(\rho_X\log\rho_X).
$$
Thus $Z_1=1$, $Z_2$ is the purity, $S_\infty=-\log\lambda_{\max}$, and $S_0=\log\operatorname{rank}\rho_X$ under the convention $0^0=0$ on the support.

**Biquaternion normalization.** In the element convention of [Tensor Products of Biquaternion Algebras](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html), the trace on $\mathbb B^{\otimes m}$ is $2^m\,\mathrm{Sc}$, so
$$
Z_k=2^m\,\mathrm{Sc}\bigl(\tilde\rho_X^k\bigr).
$$
The factor $2^m$ is the trace normalization and is not an entropy; it is fixed by the matrix image.

**Moments and spectrum.** As in the general article, the moments $Z_1,\dots,Z_r$ are the power sums of the $r$ nonzero eigenvalues; Newton's identities recover the characteristic polynomial and hence the spectrum. The moments and the spectrum are the same data; the von Neumann entropy is a nonlinear function of that data, not a moment.

## The Replica Identity in the Biquaternion Register

**Theorem (replica identity, specialisation).** Let $\tilde\rho$ be a pure state of $\mathbb B^{\otimes n}$ (a rank-one Hermitian idempotent), and let $X$ be a block of $m$ sites. Let $\mathsf C_k$ be the cyclic permutation of the $k$ copies of the block $X$ in the $k$-fold tensor power $\bigl(\mathbb B^{\otimes n}\bigr)^{\otimes k}$, acting as the identity on the $k$ copies of the complement. Then
$$
Z_k=2^{nk}\,\mathrm{Sc}\bigl(\tilde\rho^{\otimes k}\,\mathsf C_k\bigr),
\qquad k=1,2,\dots
$$
where $2^{nk}\,\mathrm{Sc}$ is the trace on the $k$-fold tensor power of the $n$-factor register.

*Proof.* Identifying the biquaternion register with its matrix image $M_{2^n}(\mathbb C)$, the identity is the general replica identity
$$
\operatorname{tr}(\rho_X^k)=\operatorname{tr}\bigl(\rho^{\otimes k}\mathsf C_k\bigr)
$$
of [Replica Moments and the Area Law on a Register](replica-moments-and-the-area-law-on-a-register.html), and the trace on $\bigl(\mathbb B^{\otimes n}\bigr)^{\otimes k}$ is $2^{nk}\,\mathrm{Sc}$. $\square$

**Remarks.**
1. The circular permutation is an element of the algebra of the $k$-fold tensor power; in the biquaternion model it is the unitary that permutes the $k$ copies of the block $X$ in the module $(\mathbb C^2)^{\otimes n k}$.
2. For a mixed global state, purify it on an ancilla and apply the identity to the purification; the moments of $\rho_X$ are unchanged.
3. For integer $k$ the identity is exact. For noninteger $k>0$, $Z_k$ is defined by the eigenvalues and the Rényi entropy is $S_k=\frac{1}{1-k}\log Z_k$; the $k\to1$ limit is the von Neumann entropy. No analytic continuation of a $k$-sheeted cover is required in finite dimension.

## The Worked One-Parameter Family

Let $\rho_A$ be the one-qubit marginal of the biquaternion two-factor family with eigenvalues $\cos^2\theta$ and $\sin^2\theta$. Then
$$
Z_k=\cos^{2k}\theta+\sin^{2k}\theta,
\qquad
S_k=\frac{1}{1-k}\ln\bigl(\cos^{2k}\theta+\sin^{2k}\theta\bigr),
$$
and $S_1=h_{\mathrm{nat}}(\cos^2\theta)$. At $\theta=\pi/4$ the marginal is maximally mixed, $Z_k=2^{1-k}$ and $S_k=\ln2$ for every $k$. At $\theta=0.4$, $S_1=0.4255547593$ nats and the purity is $Z_2=\cos^4(0.4)+\sin^4(0.4)$; the values agree with [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The two-qubit Bell idempotents have $\rho_A=\tfrac12\mathrm I_2$, hence $Z_k=2^{1-k}$ and $S_k=\ln2$ for all $k$; the maximally entropic reduced state of a two-level factor has $S=\ln2$.

## The Area Law on the Biquaternion Chain

**Set-up.** Let the $n$ biquaternion factors form a chain and let $X$ be a block of $m$ sites. Write $\partial X$ for the crossing bonds. A **cut-factorized** state is a tensor product of Bell idempotents, one per crossing bond, and a state on the unmatched sites.

**Theorem (cut bound, biquaternion form).** If $\tilde\rho$ is cut-factorized across $X\mid X^c$, then
$$
S(\rho_X)\le\lvert\partial X\rvert\ln2,
$$
with equality when every crossing bond carries a Bell idempotent (equivalently, a maximally entangled pair).

*Proof.* Each crossing Bell idempotent contributes $\ln2$ to the reduced entropy of $X$; each internal or external Bell pair contributes $0$; entropy is additive over tensor products. $\square$

**The hypothesis is essential.** For an unrestricted state of $n$ biquaternion factors,
$$
S(\rho_X)\le\lvert X\rvert\ln2,
$$
and for pure global states,
$$
S(\rho_X)\le\min\{\lvert X\rvert,\lvert X^c\rvert\}\ln2.
$$
The first is the dimension bound on $M_{2^{\lvert X\rvert}}(\mathbb C)$ and the second is the Schmidt bound. Neither is linear in the boundary in general. The cut bound is a statement about cut-factorized states; the biquaternion algebra does not make it universal. The GHZ and W states of [Biquaternion Three-Factor Registers: GHZ, W and the Tangle](biquaternion-three-factor-registers-ghz-w-and-the-tangle.html) are not cut-factorized across any nontrivial cut, so the bound is not applicable to them; their one-qubit entropies are $\ln2$ and $h_{\mathrm{nat}}(2/3)$ respectively.

**Not a parameter count.** The reduced state of a block of $m$ sites has $4^m-1$ real parameters; the reduction discards $4^m(4^{n-m}-1)$, as in [Multi-Factor Registers](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html) and [Registers of Two-Level Factors](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The entropy bound $\lvert\partial X\rvert\ln2$ is linear in the number of crossing bonds for an interval; the parameter counts are exponential in $m$ or in $n$. The two quantities are not equal and do not bound each other.

## Summary

| object | biquaternion form |
|---|---|
| moment | $Z_k=\operatorname{tr}(\rho_X^k)=2^m\,\mathrm{Sc}(\tilde\rho_X^k)$ |
| Rényi entropy | $S_k=\frac{1}{1-k}\log Z_k$, $S_1=-\operatorname{tr}(\rho_X\log\rho_X)$ |
| replica identity | $Z_k=2^{nk}\,\mathrm{Sc}(\tilde\rho^{\otimes k}\mathsf C_k)$ for pure $\tilde\rho$ |
| one-parameter family | $Z_k=\cos^{2k}\theta+\sin^{2k}\theta$; $S_1=h_{\mathrm{nat}}(\cos^2\theta)$ |
| cut bound | $S(\rho_X)\le\lvert\partial X\rvert\ln2$ for cut-factorized states |
| unrestricted bounds | $S(\rho_X)\le\lvert X\rvert\ln2$; pure Schmidt $\min(\lvert X\rvert,\lvert X^c\rvert)\ln2$ |
| parameter count | reduced state $4^m-1$; discarded $4^m(4^{n-m}-1)$ |

## Further Reading

- [Replica Moments and the Area Law on a Register](replica-moments-and-the-area-law-on-a-register.html). The general statement and the proof of the replica identity.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The biquaternion cut bound and the three-factor examples.
- [Biquaternion Multi-Factor Registers: The Chain, the Central Involution and the Cut Bound](biquaternion-multi-factor-registers-the-chain-the-central-involution-and-the-cut-bound.html). The chain and the block cuts.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The Bell idempotents and the two-factor registers.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The parameter count.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The physical replica section and the numerical values.
