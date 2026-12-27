# __Biquaternion Multi-Factor Registers: The Chain, the Central Involution and the Cut Bound__

## Introduction

The $n$-factor biquaternion register is
$$
\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C),
\qquad
S^{\otimes n}=(\mathbb C^2)^{\otimes n}\cong\mathbb C^{2^n},
$$
with Hermitian slice of real dimension $4^n$ and states normalized by $2^n\,\mathrm{Sc}(\rho)=1$. This article is the biquaternion specialisation of [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html) and [Quantitative Monogamy on a Two-Level Marginal: The Bloch-Ball Form and the Cut Bound](quantitative-monogamy-on-a-two-level-marginal-the-bloch-ball-form-and-the-cut-bound.html); the general statements and proofs are there and are cited, not repeated. It records the factorwise structure at $n$ biquaternion factors, the real splitting and the central involution, the chain and its bond cuts, and the cut bound with its hypothesis. The $n=2$ source is [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html) and [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html).

The warning of the two-factor article continues to hold at every $n\ge2$: $\mathbb B^{\otimes n}$ is a full matrix algebra of degree $2^n$, not a biquaternion algebra; the biquaternion reading stops at $n=1$. The algebra is simple and has no sector decomposition; only the total star and the parity of the corner collapse survive on the complex tensor product.

## The Register and the Total Star

**Algebra and trace.** $\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C)$ has complex dimension $4^n$ and real dimension $2\cdot4^n$; the trace is $\operatorname{tr}=\operatorname{tr}_{\mathbb B}^{\otimes n}=2^n\,\mathrm{Sc}$ in the element scalar convention of [Tensor Products of Biquaternion Algebras](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). The Hermitian slice has real dimension $4^n$, and the state space has real dimension $4^n-1$.

**Total star.** The involution
$$
\sigma_{\mathrm{tot}}(x_1\otimes\cdots\otimes x_n)=x_1^*\otimes\cdots\otimes x_n^*
$$
descends to the complex tensor product and is the Hermitian adjoint of the matrix model; its fixed space is $\mathbb B_\Psi^{\otimes_{\mathbb R}n}=\mathrm{Herm}(M_{2^n}(\mathbb C))$.

**Non-descent of a partial star.** For any proper nonempty subset $I$ of the factors, the partial star acting by $*$ on the factors in $I$ and by the identity on the others does not descend. The proof is the quotient relation $i\otimes e_t=e_t\otimes i$: applying the partial star to the first factor of a two-factor block gives $-i\otimes e_t$, whose class is $-2i$ times the identity, not zero. This is the general proposition of [Multi-Factor Registers](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html) in the biquaternion quotient; no per-factor Hermitian label exists on $\mathbb B^{\otimes n}$.

**Corner collapse.** With $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$ where $\mathbb B_\Psi$ is Hermitian and $\mathbb B_\Phi$ is the anti-Hermitian material sector, a decomposable tensor with $k$ material factors has total-star sign $(-1)^k$. The $2^n$ corner sign patterns collapse to the two eigenspaces
$$
\bigoplus_{k\ \mathrm{even}}C_k=\mathrm{Herm}\bigl(M_{2^n}(\mathbb C)\bigr),
\qquad
\bigoplus_{k\ \mathrm{odd}}C_k=\operatorname{anti\text{-}Herm}\bigl(M_{2^n}(\mathbb C)\bigr),
$$
each of real dimension $4^n$. The two spaces are real subspaces, not ideals; the corner collapse is the vector-space parity rule and not a sector decomposition.

## The Real Splitting and the Central Involution

**The real algebra.** Over $\mathbb R$,
$$
\mathbb B^{\otimes_{\mathbb R}n}
 \cong \prod_{2^{n-1}}M_{2^n}(\mathbb C),
$$
a direct sum of $2^{n-1}$ copies of $M_{2^n}(\mathbb C)$ read as real algebras. The complex tensor product is the single summand in which the central scalars of all factors agree.

**Central elements and central involutions.** Write $i$ for the central scalar $iI_2$ in each factor. For each pair of distinct slots $a,b$ define
$$
J_{ab}=e_t\otimes\cdots\otimes i\otimes\cdots\otimes i\otimes\cdots\otimes e_t
$$
with $i$ in slots $a$ and $b$ and $e_t$ in the others. Then $J_{ab}$ is central and
$$
J_{ab}^{2}=i^{2}\otimes i^{2}\otimes e_t^{\otimes(n-2)}=e_t^{\otimes n},
\qquad
J_{ab}\ne\pm e_t^{\otimes n},
$$
so $J_{ab}$ is a central involution of the real tensor product. On the complex tensor product the central scalars are identified, so $J_{ab}$ takes the value $i^{2}=-1$: every pair involution is frozen at $-1$ on the complex summand. The $n-1$ independent central bits of the real splitting are not hidden; they are fixed at the values imposed by the identification of the central scalars. This is the $n$-factor form of the two-factor computation of [Tensor Products of Biquaternion Algebras](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html).

**The element $i^{\otimes n}$.** The product $i^{\otimes n}$ of all $n$ central scalars is central and satisfies
$$
\bigl(i^{\otimes n}\bigr)^{2}=(-1)^{n}e_t^{\otimes n}.
$$
Hence $i^{\otimes n}$ is an involution only when $n$ is even; when $n$ is odd its square is $-e_t^{\otimes n}$, so it is a central complex structure and not an involution. On the complex tensor product it takes the value $i^{n}$, which is $(-1)^{n/2}$ for even $n$ and $-i$ or $i$ for odd $n$. The central involutions that are frozen at $-1$ on the complex summand are the pair involutions $J_{ab}$; the notation $J=i^{\otimes n}$ is correct as an involution only at $n=2$, and for general even $n$ its value on the complex summand is $(-1)^{n/2}$, not always $-1$. This is the precise statement behind the phrase "central involution" in the multi-factor biquaternion register.

**What the real algebra carries that the complex algebra does not.** The real algebra carries the factor stars and the $2^{n-1}$ central idempotents; the complex algebra carries only the total star and one central scalar. A state of the complex algebra is a state of one summand; lifting it to the real algebra requires choosing the summand, that is, fixing the frozen central bits.

## The Chain and Its Cuts

**Sites and bonds.** Let the $n$ factors be arranged as a chain with sites $1,\dots,n$ and bonds between consecutive sites. A **block** $X\subseteq\{1,\dots,n\}$ has boundary $\partial X$, the set of bonds with exactly one endpoint in $X$; for a contiguous interval $\partial X$ has at most two bonds, and for the whole chain it is empty.

**Reduced state.** For a state $\rho$ of $\mathbb B^{\otimes n}$ and a block $X$ of $m$ sites, the reduced state $\rho_X$ is the partial trace over the complement; it is a state of $\mathbb B^{\otimes m}\cong M_{2^m}(\mathbb C)$ normalized by $2^m\,\mathrm{Sc}(\rho_X)=1$. Its state space has real dimension $4^m-1$, and the reduction discards
$$
4^n-4^m=4^m(4^{n-m}-1)
$$
real parameters, exactly as in [Multi-Factor Registers](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html).

**Cut-factorized states.** A state of the chain is **cut-factorized** across the cut $X\mid X^c$ if each bond crossing the cut carries a single Bell idempotent of [Biquaternion Registers](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html) and no other correlation is present; equivalently, after pairing the sites across the cut, the state is a tensor product of Bell idempotents, one per crossing bond, and a state on the unmatched sites.

**The cut bound.** For a cut-factorized state,
$$
S(\rho_X)\le\lvert\partial X\rvert\ln2,
$$
with equality when every crossing bond carries a Bell idempotent. This is the specialisation of the general cut bound of [Quantitative Monogamy on a Two-Level Marginal](quantitative-monogamy-on-a-two-level-marginal-the-bloch-ball-form-and-the-cut-bound.html) and [Replica Moments and the Area Law on a Register](replica-moments-and-the-area-law-on-a-register.html) to $d=2$; the proof is the additivity of entropy over the Bell pairs.

**The bound is not universal.** For an unrestricted state of $n$ biquaternion factors,
$$
S(\rho_X)\le\lvert X\rvert\ln2,
$$
and for a pure global state,
$$
S(\rho_X)\le\min\{\lvert X\rvert,\lvert X^c\rvert\}\ln2.
$$
The maximally mixed state on $X$ saturates the first and a maximally entangled pure state across the cut saturates the second. The linear-in-boundary bound requires cut-factorization; it is not a consequence of the biquaternion algebra. The GHZ and W three-factor states of [Biquaternion Three-Factor Registers: GHZ, W and the Tangle](biquaternion-three-factor-registers-ghz-w-and-the-tangle.html) are not cut-factorized across any nontrivial cut and therefore do not satisfy the hypothesis; their entropies are Schmidt/volume values.

**Comparison with the parameter count.** The reduced state of a block of $m$ sites has $4^m-1$ real parameters; the discarded count is $4^m(4^{n-m}-1)$. The entropy bound $\lvert\partial X\rvert\ln2$ counts bits across the boundary and is linear in the chain length for an interval; the parameter counts are exponential in the block size. They are different quantities, as recorded in [Registers of Two-Level Factors](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html) and [Replica Moments and the Area Law on a Register](replica-moments-and-the-area-law-on-a-register.html).

## Summary

| object | biquaternion $n$-factor form |
|---|---|
| algebra | $\mathbb B^{\otimes_{\mathbb C}n}\cong M_{2^n}(\mathbb C)$, complex dimension $4^n$ |
| state normalization | $2^n\,\mathrm{Sc}(\rho)=1$ |
| total star | fixed space $\mathrm{Herm}(M_{2^n}(\mathbb C))$, real dimension $4^n$ |
| partial star | does not descend; only the total star survives |
| corner collapse | $2^n$ patterns collapse to Hermitian/anti-Hermitian by parity $(-1)^k$ |
| real splitting | $\mathbb B^{\otimes_{\mathbb R}n}\cong\prod_{2^{n-1}}M_{2^n}(\mathbb C)$ |
| pair central involution | $J_{ab}=i$ in slots $a,b$; $J_{ab}^2=e_t^{\otimes n}$, $J_{ab}=-1$ on the complex summand |
| element $i^{\otimes n}$ | $(i^{\otimes n})^2=(-1)^n e_t^{\otimes n}$; involution only for even $n$ |
| state space | real dimension $4^n-1$ |
| block of $m$ sites | reduced state dimension $4^m-1$; discarded $4^m(4^{n-m}-1)$ |
| cut bound | $S(\rho_X)\le\lvert\partial X\rvert\ln2$ for cut-factorized states; not universal |

## Further Reading

- [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html). The general statements and proofs.
- [Quantitative Monogamy on a Two-Level Marginal: The Bloch-Ball Form and the Cut Bound](quantitative-monogamy-on-a-two-level-marginal-the-bloch-ball-form-and-the-cut-bound.html). The general cut bound and the CKW inequality.
- [Replica Moments and the Area Law on a Register](replica-moments-and-the-area-law-on-a-register.html). The replica identity and the area-law hypothesis.
- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). The two-factor real splitting and the central involution.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The Bell idempotents and the two-factor registers.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The parameter count.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The biquaternion cut bound and its worked cuts.
