# __Reduced Biquaternion Spectral Points and the Restriction Order__

## Introduction

A **spectral point** of the reduced biquaternion register is a real invariant of the tensors that is monotone under the restriction (the flattening), multiplicative under the tensor product and additive under the direct sum. This is the order-theoretic reading of the entropy and of the rank. This article develops the spectral points, the restriction order, the entropy as a spectral point, and the vanishing of the entanglement-like invariants.

**The results.**
1. **The objects.** The reduced register $A^{\otimes k}$; the restriction: $T'$ is a restriction of $T$ if $T'$ is a flattening or a partial trace of $T$; the order $T'\preceq T$.
2. **The spectral points.** $\varphi$ on the tensors with: $\varphi(T\otimes T')=\varphi(T)\varphi(T')$ (multiplicative); $\varphi(T\oplus T')\le\varphi(T)+\varphi(T')$ (subadditive); $T'\preceq T\Rightarrow\varphi(T')\le\varphi(T)$ (monotone); $\varphi\ge0$; $\varphi\ne0$.
3. **The entropy is a spectral point.** $\varphi(T)=2^{H(T)}$ with $H$ the entropy of the normalized coordinate distribution: the tensor power's entropy is additive ($H(T^{\otimes n})=nH(T)$ for the product distributions); the restriction decreases the entropy (the data processing); the direct sum is subadditive: $2^{H(T\oplus T')}\le2^{H(T)}+2^{H(T')}$ for the normalized weights.
4. **The rank is a spectral point.** $\varphi(T)=R(T)$, the support size: multiplicative under $\otimes$ and subadditive under $\oplus$.
5. **The restriction order.** The order $\preceq$ on the tensors: the flattening and the partial trace generate the preorder; the equivalence classes are the tensors with the same ranks of all the flattenings — the order is coarser than the rank: $T'\preceq T$ implies all the spectral points are monotone.
6. **The monotone invariants.** The spectral points are the monotones of the resource theory of the restriction (the "no-signaling" resource, *Reduced Biquaternion Resource Theories*); the entropy and the rank are the basic ones.
7. **The entanglement-like invariants.** The mutual information $E(T)=H(p^{\mathrm{red}})-H(p)$ is not zero in general: for a state on two factors it is the mutual information $I(1:2)=H_1+H_2-H\ge0$; the **entanglement entropy** $E_{\mathrm{ent}}$ (the entropy of the reduced state of a global pure state) is zero: the pure states are the point masses, so $E_{\mathrm{ent}}=H(\text{marginal})=0$.
8. **No equality of the entanglement entropy.** The entanglement entropy is identically zero; hence no equality of it can hold (the statement: every equality of the entanglement entropies is trivial $0=0$).
9. **The spectral points of the two-factor register.** The entropy $H(p)$, the mutual information $I$, the max-norm $\max_\sigma p_\sigma$ and the rank (the support size); the inequalities: $I\le\min(H_1,H_2)$ and $H\le\log_2|\operatorname{supp}p|$.
10. **The interpretation.** The spectral points are the monotone, multiplicative, subadditive invariants of the reduced register; the entropy and the rank are the two basic ones; the restriction order is the order of the partial trace and the flattening; the entanglement entropy vanishes identically.

**The warning.** In the reduced register the "entanglement entropy" is identically zero (the pure states are point masses), so the spectral-point theory of this register is the *classical* theory: the entropy and the rank, together with the monotones built from them.

**The boundaries.** The tensors: *Reduced Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum*; the entropy inequalities: *Reduced Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound*; the general theory: *Spectral Points and the Restriction Order*.

**Notation.** $\varphi$ a spectral point; $T\preceq T'$ the restriction order; $H$ the entropy; $R$ the rank; $E_{\mathrm{ent}}$ the entanglement entropy.

## The Spectral Points

**Definition (spectral point).** $\varphi:[0,\infty)^{\text{tensors}}$, $\varphi\ge0$, $\varphi\ne0$, multiplicative under $\otimes$, subadditive under $\oplus$, monotone under $\preceq$.

**Theorem (the entropy is a spectral point).** For the normalized tensor (a state): $\varphi=2^{H}$ is multiplicative on the products, subadditive on the mixtures, and monotone under the partial trace.

*Proof.* $H(p\otimes q)=H(p)+H(q)$; $2^{H(\sum\lambda_ip_i)}\le\sum\lambda_i2^{H(p_i)}\le\sum_i2^{H(p_i)}$ (the convexity of $2^H$ is the log-sum inequality); the data processing.

**Theorem (the rank is a spectral point).** $R$ is multiplicative under $\otimes$ ($R(T\otimes T')=R(T)R(T')$ for the diagonal tensors) and subadditive under $\oplus$ ($R(T\oplus T')\le R(T)+R(T')$).

*Proof.* The support of the tensor product is the product of the supports (*Reduced Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum*); the support of the direct sum.

## The Restriction Order

**Definition (the order).** $T'\preceq T$ iff $T'$ is obtained from $T$ by the flattening and the partial trace.

**Theorem (the monotonicity).** Every spectral point is monotone under $\preceq$; the order implies: $R(T')\le R(T)$, $H(T')\le H(T)$ for the normalized tensors.

*Proof.* The partial trace is a channel; the flattening is a projection onto a subset of the coordinates.

**Theorem (the equivalence classes).** $T\sim T'$ iff all the flattening ranks coincide: the equivalence classes of the order are the classes of the rank vectors $(R_S)_S$.

*Proof.* The order is generated by the flattenings; the flattening ranks are the full invariants of the order.

## The Vanishing of the Entanglement Entropy

**Theorem (the pure states are point masses).** In the reduced register every pure state is $\delta_\sigma$; the marginals of $\delta_\sigma$ are the point masses $\delta_{\sigma_S}$, $\delta_{\sigma_{S^{c}}}$; hence $H(p^S)=0$ and $E_{\mathrm{ent}}=H(p^S)=0$.

*Proof.* The states are the convex combinations of the atomic idempotents; the pure states are the extreme points, the atomic idempotents.

**Theorem (no equality of the entanglement entropy).** Every identity of the form $E_{\mathrm{ent}}(T_1)=E_{\mathrm{ent}}(T_2)$ or $E_{\mathrm{ent}}(T)+f(T)=g(T)$ involving $E_{\mathrm{ent}}$ is trivial ($0=0$ or $f=g$).

*Proof.* $E_{\mathrm{ent}}\equiv0$.

**Theorem (the mutual information is not the entanglement).** The mutual information $I(X:Y)$ does not vanish in general; $I=0$ iff $p=p^X\otimes p^Y$.

*Proof.* The formula $I=H(p^X)+H(p^Y)-H(p)$; the product characterization.

## Summary

| object | reduced |
|---|---|
| spectral point | monotone, multiplicative, subadditive invariant |
| entropy | $2^H$ is a spectral point |
| rank | support size; spectral point |
| restriction order | flattening and partial trace |
| equivalence classes | the rank vectors $(R_S)_S$ |
| entanglement entropy | identically zero; no nontrivial equality |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\varphi$ | spectral point | this article |
| $\preceq$ | the restriction order | this article |
| $E_{\mathrm{ent}}$ | the entanglement entropy | this article |

## Further Reading

- [Reduced Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum](reduced-biquaternion-asymptotic-tensor-rank-and-the-asymptotic-spectrum.html), for the rank.
- [Reduced Biquaternion Resource Theories](reduced-biquaternion-resource-theories.html), for the monotones.
- [Spectral Points and the Restriction Order](spectral-points-and-the-restriction-order.html), for the general theory.
