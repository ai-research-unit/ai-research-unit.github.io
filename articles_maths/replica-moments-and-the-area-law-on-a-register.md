# __Replica Moments and the Area Law on a Register__

## Introduction

Let $A=A_1\otimes\cdots\otimes A_n$ be a register of finite-dimensional matrix algebras with canonical trace, and let $\rho$ be a state of $A$. For a subset $S$ of the factors, the reduced state $\rho_S$ has eigenvalues $\lambda_1,\dots,\lambda_r$ and moments
$$
Z_k=\operatorname{tr}\bigl(\rho_S^k\bigr)=\sum_{i=1}^r\lambda_i^k .
$$
This article defines the moments and the Rényi entropies, proves the replica identity that realizes $Z_k$ as the expectation of the cyclic permutation of $k$ copies of the global state, and states the cut bound—the finite-dimensional area law—with its cut-factorization hypothesis. The entropies and the inequalities are in [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html) and [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html); the registers and the partial trace are in [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html); the composition counts are in [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html). The replica index is written $k$ here to avoid a collision with the number of factors $n$.

## Moments and Rényi Entropy

**Definition.** For a state $\rho_S$ on $A_S$ with eigenvalues $\lambda_1,\dots,\lambda_r\ge0$, $\sum_i\lambda_i=1$, the **moments** are
$$
Z_k=\operatorname{tr}(\rho_S^k)=\sum_{i=1}^r\lambda_i^k,\qquad k=0,1,2,\dots
$$
with the convention $0^0=0$ on the support of $\rho_S$. Thus $Z_1=1$, $Z_2=\operatorname{tr}(\rho_S^2)$ is the purity, and $Z_0$ is the rank of $\rho_S$ under that convention.

**The Rényi entropies.** For $k>0$, $k\ne1$,
$$
S_k(\rho_S)=\frac{1}{1-k}\log Z_k,
$$
and the von Neumann entropy is the limit
$$
S(\rho_S)=\lim_{k\to1}S_k(\rho_S)=-\operatorname{tr}\bigl(\rho_S\log\rho_S\bigr)=-\sum_i\lambda_i\log\lambda_i .
$$
The base of the logarithm is fixed once for the article; in nats $S(\rho_S)=-\sum\lambda_i\ln\lambda_i$, and in bits it is divided by $\ln2$. The limits are $S_\infty=-\log\lambda_{\max}$ and $S_0=\log\operatorname{rank}\rho_S$, and $S_k$ is nonincreasing in $k$.

**Moments are equivalent to the spectrum.** If $\rho_S$ has rank $r$, the numbers $Z_1,\dots,Z_r$ are the power sums of the eigenvalues. Newton's identities recover the elementary symmetric functions $e_1,\dots,e_r$, hence the characteristic polynomial $\prod_{i=1}^r(t-\lambda_i)$, hence the multiset of eigenvalues. Conversely the eigenvalues determine all moments. The moments are therefore the same data as the spectrum; the von Neumann entropy is a nonlinear function of that data, not a moment itself. In particular $Z_1=1$ carries no information about the state, and $Z_2$ is not the entropy.

**Example (two-level family).** Let $\rho_A$ have eigenvalues $\cos^2\theta$ and $\sin^2\theta$. Then
$$
Z_k=\cos^{2k}\theta+\sin^{2k}\theta,\qquad
S_k=\frac{1}{1-k}\ln\bigl(\cos^{2k}\theta+\sin^{2k}\theta\bigr).
$$
At $\theta=\pi/4$ the marginal is maximally mixed, $Z_k=2^{1-k}$ and $S_k=\ln2$ for every $k$; at $\theta=0$, $Z_k=1$ and $S_k=0$; and $S_1=h(\cos^2\theta)$ is the binary entropy. The purity is $Z_2=\cos^4\theta+\sin^4\theta$ and $S_2=-\ln Z_2$.

## The Replica Identity

**Theorem (replica identity for a pure global state).** Let $\rho_{AB}$ be a pure state of $A\otimes B$, a rank-one Hermitian idempotent, and let $\rho_A=\operatorname{tr}_B\rho_{AB}$. In a declared matrix display choose a unit vector representative $v=\sum_{a,b}c_{ab}\,v_a\otimes w_b$, so that $\rho_{AB}=vv^*$. Let $\mathsf C_k$ be the cyclic permutation of the $k$ copies of $A$,
$$
\mathsf C_k\bigl(v_{a_1}\otimes\cdots\otimes v_{a_k}\bigr)
 =v_{a_k}\otimes v_{a_1}\otimes\cdots\otimes v_{a_{k-1}},
$$
acting as the identity on the $k$ copies of $B$. Then for every integer $k\ge1$,
$$
\operatorname{tr}(\rho_A^k)
 =\operatorname{tr}\bigl(\rho_{AB}^{\otimes k}\,
   (\mathsf C_k\otimes\mathrm I_B^{\otimes k})\bigr).
$$

*Proof.* With the unit vector representative $v=\sum_{a,b}c_{ab}\,v_a\otimes w_b$ and $\rho_{AB}=vv^*$,
$$
(\rho_A)_{aa'}=\sum_b c_{ab}\,\overline{c_{a'b}} .
$$
Then
$$
\operatorname{tr}(\rho_A^k)
 =\sum_{a_1,\dots,a_k}(\rho_A)_{a_1a_2}(\rho_A)_{a_2a_3}\cdots(\rho_A)_{a_ka_1}
 =\sum_{a_1,\dots,a_k}\sum_{b_1,\dots,b_k}
 c_{a_1b_1}\overline{c_{a_2b_1}}\,c_{a_2b_2}\overline{c_{a_3b_2}}\cdots
 c_{a_kb_k}\overline{c_{a_1b_k}} .
$$
On the other hand, in the same display the tensor power $\rho_{AB}^{\otimes k}$ has coefficients indexed by $(a_1,b_1),\dots,(a_k,b_k)$; the cyclic permutation acts on the $A$ slots by
$$
\mathsf C_k\bigl(v_{a_1}\otimes\cdots\otimes v_{a_k}\bigr)
 =v_{a_k}\otimes v_{a_1}\otimes\cdots\otimes v_{a_{k-1}},
$$
and the contraction of the $k$ copies of the coefficient representative and its conjugate, after relabelling the dummy indices $a_i$, gives the same sum
$$
\sum_{a_1,\dots,a_k}\sum_{b_1,\dots,b_k}
 c_{a_1b_1}\overline{c_{a_2b_1}}\,c_{a_2b_2}\overline{c_{a_3b_2}}\cdots
 c_{a_kb_k}\overline{c_{a_1b_k}},
$$
which is the same sum. $\square$

**Remarks.**
1. The reverse cyclic permutation gives the same value because the trace is cyclic; the convention for $\mathsf C_k$ only fixes the order of indices.
2. In the algebra language, with $\rho_{AB}$ the pure state (a rank-one Hermitian idempotent in the algebra of $V_A\otimes V_B$), the identity reads
   $$
   \operatorname{tr}(\rho_A^k)=\operatorname{tr}\bigl(\rho_{AB}^{\otimes k}\,\mathsf C_k\bigr),
   $$
   where $\mathsf C_k$ permutes the $A$ tensor slots and acts trivially on the $B$ slots. The cyclic permutation is a unitary in the algebra of the $k$-fold tensor power.
3. For a mixed global state $\rho_{AB}$, purify it on $V_A\otimes V_B\otimes V_C$ and apply the pure identity to $A$ versus $BC$; the reduced state on $A$ is unchanged, so the moments and the Rényi entropies are the same.
4. The identity is exact for every integer $k\ge1$. For a noninteger $k>0$, $Z_k$ is defined directly by the eigenvalues as $\sum_i\lambda_i^k$; the Rényi entropy $S_k$ is defined for all real $k>0$, $k\ne1$, and the limit $k\to1$ gives the von Neumann entropy. No analytic continuation of a $k$-sheeted cover is needed in finite dimension; the "replica trick" of quantum field theory is this identity followed by an analytic continuation.

**The biquaternion normalization.** In the biquaternion model the state is an element $\tilde\rho$ of $\mathbb B^{\otimes n}$ with $2^n\operatorname{Sc}(\tilde\rho)=1$, and the moments are $Z_k=2^n\operatorname{Sc}(\tilde\rho_S^k)$; the factor $2^n$ is the trace normalization of the matrix model and is not part of the entropy definitions. The formula of the theorem is unchanged once $\rho_A$ is identified with its matrix image.

## The Area Law on a Chain

**Set-up.** Let a register be a chain of $n$ two-level factors, $A_1\otimes\cdots\otimes A_n$ with each $A_i\cong M_2(\mathbb C)$, and let $X$ be a subset of the sites. Write $\partial X$ for the set of bonds crossing the boundary of $X$ in the chain, and $\lvert X\rvert$ for the number of sites in $X$.

**Definition (cut-factorized).** A state $\rho$ is **cut-factorized** across the cut $X\mid X^c$ if each bond crossing the cut carries a single maximally entangled pure state (a Bell pair) and no other correlation is present; equivalently, after pairing the sites across the cut, $\rho$ is a tensor product of Bell pairs, one per crossing bond, and a state on the unmatched sites.

**Theorem (area-law bound for cut-factorized states).** If $\rho$ is cut-factorized across the cut, then
$$
S(\rho_X)\le\lvert\partial X\rvert\ln2 .
$$
Equality holds when every crossing bond carries a Bell pair. For factors of possibly different dimensions $d_i$, the bound is
$$
S(\rho_X)\le\sum_{\text{bonds }(i,j)\in\partial X}\min\{\log d_i,\log d_j\},
$$
and in the equal two-level case this is $\lvert\partial X\rvert\ln2$.

*Proof.* A Bell pair with one endpoint in $X$ and one outside has reduced state $\tfrac12\mathrm I_2$ at its endpoint, of entropy $\ln2$, and contributes $\ln2$ to $S(\rho_X)$; a Bell pair with both endpoints in $X$ or both outside contributes $0$ to the entropy of the block containing both? A pair with both endpoints in $X$ is in a pure state and contributes $0$ to $S(\rho_X)$; a pair with neither endpoint in $X$ does not involve $X$. Since the state is a tensor product over the crossing pairs and the unmatched sites, entropy is additive, and the number of crossing pairs is $\lvert\partial X\rvert$. For unequal dimensions, the reduced state of the larger endpoint of a maximally entangled pair of rank $r=\min(d_i,d_j)$ has rank $r$ and entropy $\log r$. $\square$

**The hypothesis is essential; the bound is not universal.** For an unrestricted state of $n$ two-level factors,
$$
S(\rho_X)\le\lvert X\rvert\ln2,
$$
since $\rho_X$ is a state of $M_{2^{|X|}}(\mathbb C)$; for a pure global state the Schmidt bound is
$$
S(\rho_X)\le\min\{\lvert X\rvert,\lvert X^c\rvert\}\ln2 .
$$
The maximally mixed state on $X$ saturates the first; a maximally entangled pure state across the cut saturates the second. Both bounds grow with the volume of the smaller side, not with the boundary. The linear-in-boundary bound is a consequence of cut-factorization, not of the algebra and not of a local Hamiltonian. In the finite-dimensional setting here there is no geometry, no cutoff length and no spectral gap; "area law" is a name for the cut-factorized bound, and the statement that ground states of gapped local Hamiltonians obey an area law is a separate theorem of mathematical physics not used here.

**GHZ and W are not cut-factorized.** For the three-site chain and the cut $\{A\}\mid\{B,C\}$, neither the GHZ state nor the W state is a Bell pair across the cut tensored with a state on the unmatched site (for GHZ the pair $BC$ is uncorrelated and the single site is maximally mixed; for W the pair is correlated with $A$). The cut bound therefore does not apply to them; their entropies $S(\rho_A)=\ln2$ and $h(1/3)$ are volume/Schmidt values, not the cut bound. This is the same warning as in [Entropy Inequalities](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html).

## Distinctions: Parameters, Rank and Entropy

**Not a parameter count.** For a block of $m$ two-level sites, the reduced state has $4^m-1$ real parameters; the reduction from $n$ sites discards $4^m(4^{n-m}-1)$ real parameters, as computed in [Multi-Factor Registers](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html) and [Registers of Two-Level Factors](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). These numbers are exponential in the block size (or in the register size) whereas the area-law bound is linear in the boundary. The coincidence of the words "count" and "bound" is not a mathematical identification: one counts parameters of a state, the other bounds an entropy.

**Not a tensor rank.** For a bipartite pure state with coefficient matrix $C$ (the flattening), $\operatorname{rank}\rho_A=\operatorname{rank}C$, and
$$
S(\rho_A)\le\ln\operatorname{rank}\rho_A,
$$
with equality exactly when all nonzero eigenvalues of $\rho_A$ are equal. The flattening rank is an integer and satisfies $2^{S(\rho_A)}\le\operatorname{rank}\rho_A$; the rank and the entropy are distinct functions, as worked in [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html). The moments $Z_k$ are power sums of the eigenvalues, not ranks; $Z_0$ is the rank only under the convention $0^0=0$, and $Z_1=1$ for every state.

**Not the two-error bound.** The two-error parameters and the counting entropy of [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html) are different objects: the two-error bound concerns the counting of tensor-rank errors of a slice, while the moments here are traces of powers of a reduced state. No equality between them is asserted.

## Summary

| object | statement |
|---|---|
| moment | $Z_k=\operatorname{tr}(\rho_S^k)=\sum_i\lambda_i^k$ |
| Rényi entropy | $S_k=\frac{1}{1-k}\log Z_k$, $S_1=-\sum_i\lambda_i\log\lambda_i=\lim_{k\to1}S_k$ |
| replica identity | $\operatorname{tr}(\rho_A^k)=\operatorname{tr}(\rho_{AB}^{\otimes k}(\mathsf C_k\otimes\mathrm I_B^{\otimes k}))$ for a pure state $\rho_{AB}$ |
| mixed global state | purify and apply the pure identity to $A$ versus $BC$ |
| area-law bound | $S(\rho_X)\le\lvert\partial X\rvert\ln2$ for cut-factorized states on a two-level chain |
| general factor dimensions | $S(\rho_X)\le\sum_{\partial X}\min\{\log d_i,\log d_j\}$ |
| volume bound (unrestricted) | $S(\rho_X)\le\lvert X\rvert\ln2$; pure Schmidt bound $\min(\lvert X\rvert,\lvert X^c\rvert)\ln2$ |
| parameter count | reduced state $4^m-1$ parameters; discarded $4^m(4^{n-m}-1)$ |

## Further Reading

- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The von Neumann entropy and the relative entropy.
- [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The entropy inequalities and the cut bound.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). Reduced states and the partial trace.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The parameter count and the corner reduction.
- [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html). The counts and the obstructions.
- [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html). The two-error parameters and the counting entropy.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The physics replica and area-law section and the numerical checks.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The biquaternion cut bound.
