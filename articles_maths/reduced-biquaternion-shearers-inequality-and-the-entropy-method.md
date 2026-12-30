# __Reduced Biquaternion Shearer's Inequality and the Entropy Method__

## Introduction

**Shearer's inequality** bounds the entropy of a distribution by the entropies of its marginals: for a family of subsets $\mathcal S$ of the factor set such that every factor belongs to at least $k$ of the subsets, $H(p)\le\tfrac1k\sum_{S\in\mathcal S}H(p^S)$. On the reduced biquaternion register (*Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*) the inequality is the **entropy method** of the combinatorics of the Boolean cube. This article develops Shearer's inequality, its equality cases, the entropy method, and the applications to the counting and to the Loomis–Whitney inequality.

**The results.**
1. **Shearer's inequality.** For $\mathcal S$ a family of subsets of $\{1,\dots,n\}$ with every factor in at least $k$ members: $H(p)\le\tfrac1k\sum_{S\in\mathcal S}H(p^S)$ for every distribution $p$ on the cube; the proof by the subadditivity and the induction on the family.
2. **The equality.** The equality holds iff for every $S$ the conditional entropies coincide: $H(X_S\mid X_{S^{c}})$ additive; in particular for the product distributions the inequality is an equality? — for a product distribution $H(p^S)=\sum_{j\in S}H(p_j)$ and the sum is $kH(p)$: equality.
3. **The independent-set form.** For the subsets $\mathcal S$ of the $n$ factors with every factor in at least $k$: $H(p)\le\tfrac1k\sum H(p^S)$; the **Loomis–Whitney** case: the family of the $n$ coordinate hyperplanes of the cube (each factor in $n-1$ members): $H(p)\le\tfrac1{1}$? — for the cube $\{0,1\}^{n}$ with the family of the complements of single factors (each factor in $n-1$), $H(p)\le\tfrac1{n-1}\sum_jH(p^{[n]\setminus j})$.
4. **The weighted form.** For the weights $w_S\ge0$ with $\sum_{S\ni j}w_S\ge1$ for every $j$: $H(p)\le\sum_Sw_SH(p^S)$; the Shearer case $w_S=1/k$.
5. **The entropy method.** The method: to bound the size of a combinatorial set $A\subset\{0,1\}^{n}$, put the uniform distribution on $A$ and apply Shearer to its marginals; the bound $|A|\le\prod_S|A^S|^{w_S}$.
6. **The Loomis–Whitney inequality.** For $A\subset\{0,1\}^{n}$: $|A|^{n-1}\le\prod_{j=1}^{n}|A^{[n]\setminus j}|$ (with the projections $A^S$); the proof by Shearer with $w=1/(n-1)$.
7. **The applications.** The vertex-isoperimetric type bounds; the count of the subsets of the cube with restricted projections; the entropy-method bound on the number of the independent sets.
8. **The non-Shannon case.** The reduced register is classical: all the Shannon inequalities hold; the non-Shannon inequalities of the quantum/entropy cone do not arise here (the classical entropy cone is the Shannon cone for $n\le3$; for $n\ge4$ the Shannon cone is not complete).
9. **The matrix form.** For the joint distributions on the register: the submodularity $H(X)+H(Y)\ge H(X\cup Y)+H(X\cap Y)$; the conditional forms.
10. **The interpretation.** Shearer's inequality is the subadditivity of the entropy applied to the overlapping marginals; the entropy method is the counting of the strings by the entropy of their projections.

**The warning.** Shearer's inequality is an inequality for the Shannon entropy of the register; it is not the statement about the "quantum" entropies (the subadditivity in the matrix case would need the strong subadditivity and is a different inequality).

**The boundaries.** The registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the entropy inequalities: *Reduced Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound*; the general theory: *Shearer's Inequality and the Entropy Method*.

**Notation.** $p$ a distribution on $\{0,1\}^{n}$; $\mathcal S$ a family of subsets; $k$ the covering multiplicity; $p^S$ the marginal; $H$ the Shannon entropy.

## Shearer's Inequality

**Theorem (Shearer).** If every factor $j$ belongs to at least $k$ members of $\mathcal S$, then $H(p)\le\tfrac1k\sum_{S\in\mathcal S}H(p^S)$.

*Proof.* Induction on $|\mathcal S|$: take a subset $S$ and the restriction of the family to $S^{c}$; the subadditivity $H(X_1,\dots,X_n)\le H(X_S)+H(X_{S^{c}})$ and the induction on the family restricted to $S^{c}$ with the multiplicity $k-1$ for the factors? — the standard proof orders the factors and charges each conditional entropy to one set containing the factor.

**Theorem (the weighted form).** If $\sum_{S\ni j}w_S\ge1$ for every $j$ then $H(p)\le\sum_Sw_SH(p^S)$.

*Proof.* Charging the chain rule: $H(p)=\sum_jH(X_j\mid X_{<j})\le\sum_j\sum_{S\ni j}w_SH(X_j\mid X_{<j})\le\sum_Sw_SH(p^S)$ by the conditioning decreasing the entropy.

**Theorem (the equality).** Equality holds iff for every factor the conditional entropy $H(X_j\mid X_{<j})$ equals the sum of the conditional entropies $\sum_{S\ni j}w_SH(X_j\mid X_{<j})$: the marginals are conditionally independent given the earlier factors (the product case).

*Proof.* The chain of inequalities of the weighted proof.

## The Entropy Method and the Applications

**Definition (the entropy method).** For a set $A\subset\{0,1\}^{n}$ with the uniform distribution: $\log_2|A|=H(p)\le\sum_Sw_S\log_2|A^S|$.

**Theorem (Loomis–Whitney).** $|A|^{n-1}\le\prod_{j=1}^{n}|A^{[n]\setminus j}|$.

*Proof.* Shearer with the family of the complements of the factors, the multiplicity $n-1$, and $\log_2|A^S|\le\log_2$ of the projection.

**Theorem (the vertex bound).** For $A$ with the projections of sizes $K_j$: $|A|\le\prod_jK_j^{1/(n-1)}$.

*Proof.* The Loomis–Whitney inequality with the projections.

**Theorem (the conditional forms).** For the three-factor case: $H(XYZ)\le\tfrac12[H(XY)+H(XZ)+H(YZ)]$ (Shearer with the pairs).

*Proof.* Shearer with the family of the three pairs, the multiplicity $2$.

## The Non-Shannon Case and the Matrix Form

**Theorem (the Shannon cone).** In the reduced register every inequality among the entropies of the marginals is a Shannon inequality (the submodularity and the subadditivity); for $n\ge4$ the Shannon cone is strictly larger than the entropy cone; the reduced register realizes the Shannon cone as the closure of the entropies of the distributions on the cube.

*Proof.* The Shannon inequalities hold for every distribution; the realization by the distributions on the cube.

**Theorem (the submodularity).** $H(X)+H(Y)\ge H(X\cup Y)+H(X\cap Y)$ for the sets of variables; the equivalent conditional form $H(X\setminus Y\mid Y)\ge H(X\setminus Y\mid Y\cup Z)$.

*Proof.* The chain rule and the conditioning.

## Summary

| object | reduced |
|---|---|
| Shearer | $H(p)\le\frac1k\sum_SH(p^S)$ |
| weighted | $H(p)\le\sum_Sw_SH(p^S)$ for $\sum_{S\ni j}w_S\ge1$ |
| equality | product distributions |
| entropy method | $|A|\le\prod_S|A^S|^{w_S}$ |
| Loomis–Whitney | $|A|^{n-1}\le\prod_j|A^{[n]\setminus j}|$ |
| three factors | $H(XYZ)\le\frac12[H(XY)+H(XZ)+H(YZ)]$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathcal S$ | the family of subsets | this article |
| $k$ | the multiplicity | this article |
| $A^S$ | the projection of $A$ | this article |

## Further Reading

- [Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement](reduced-biquaternion-registers-tensor-products-partial-trace-and-the-absence-of-entanglement.html), for the marginals.
- [Reduced Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](reduced-biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html), for the Shannon inequalities.
- [Shearer's Inequality and the Entropy Method](shearers-inequality-and-the-entropy-method.html), for the general theory.
