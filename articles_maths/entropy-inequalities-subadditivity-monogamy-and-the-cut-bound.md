# __Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound__

## Introduction

Let $A_1,\dots,A_n$ be finite-dimensional unital complex $\mathrm{C}^{*}$-algebras with their canonical traces, and let $\rho$ be a state of a tensor product of some of them. This article states the entropy inequalities of the finite-dimensional theory: subadditivity, the Araki–Lieb inequality, strong subadditivity, the pure-pair monogamy statement and the cut bound. The entropy is [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html); the tensor products and partial traces are [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html); the biquaternion instance is [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html).

## Subadditivity and Mutual Information

**Theorem (subadditivity).** For every state $\rho_{AB}$ on $A\otimes B$,
$$
S(\rho_{AB})\le S(\rho_A)+S(\rho_B).
$$

*Proof.* Define the **mutual information**
$$
I(A:B)=S(\rho_A)+S(\rho_B)-S(\rho_{AB}).
$$
Then $I(A:B)=D(\rho_{AB}\|\rho_A\otimes\rho_B)$: expanding the logarithm of the product state gives $-\tau(\rho_{AB}\log\rho_A\otimes1)=S(\rho_A)$ and similarly for $B$, hence $D=\tau(\rho_{AB}\log\rho_{AB})+\tau(\rho_A\log\rho_A)+\tau(\rho_B\log\rho_B)=S(A)+S(B)-S(AB)$. Nonnegativity of $D$ gives the result.

**Theorem (Araki–Lieb).** For every state $\rho_{AB}$,
$$
\bigl|S(\rho_A)-S(\rho_B)\bigr|\le S(\rho_{AB}).
$$

*Proof.* Purify $\rho_{AB}$ on $A\otimes B\otimes C$ and use that for a pure global state the entropy of a factor equals that of its complement (the Schmidt decomposition, stated in the physics-owned [Bipartite Entanglement, Schmidt Decomposition and Reduced States](../articles_physics/bipartite-entanglement-schmidt-decomposition-and-reduced-states.html)); then apply subadditivity to the complements $AC$ and $BC$.

**Theorem (strong subadditivity).** For every state $\rho_{ABC}$ on $A\otimes B\otimes C$,
$$
S(\rho_{ABC})+S(\rho_B)\le S(\rho_{AB})+S(\rho_{BC}).
$$

*Proof.* This is the Lieb–Ruskai theorem. It is equivalent to the monotonicity of the Umegaki relative entropy under the partial trace, and the proof is the same as in the matrix case.

**Definition.** The **conditional entropy** of $A$ given $B$ is
$$
S(A\mid B)=S(\rho_{AB})-S(\rho_B);
$$
it satisfies the chain rule $S(AB)=S(A)+S(B\mid A)$ but can be negative, unlike the classical conditional entropy.

**Example (negative conditional entropy).** Let $A=B=M_2(\mathbb C)$, let $v_0,v_1$ be the standard basis vectors of $\mathbb C^2$, and let $\rho_{AB}$ be the maximally entangled pure state $\frac12\sum_{i,j=0}^{1}v_iv_j^{*}\otimes v_iv_j^{*}$. Then $S(\rho_{AB})=0$ and $S(\rho_B)=\log2$, so $S(A\mid B)=-\log2$.

## Monogamy

**Proposition (monogamy of a pure pair).** If $\rho_{AB}$ is a pure state of $A\otimes B$ and $\rho_{ABC}$ is any extension of it on $A\otimes B\otimes C$, then
$$
\rho_{ABC}=\rho_{AB}\otimes\rho_C.
$$
In particular the pair $AB$ has no correlation with $C$.

*Proof.* Write $\rho$ for $\rho_{ABC}$ and $p$ for the rank-one projection of $\rho_{AB}$. Then
$$
0=\tau_{ABC}\bigl(((1-p)\otimes1_C)\rho\bigr)=\tau_{AB}\bigl((1-p)\rho_{AB}\bigr)=\tau_{AB}((1-p)p)=0.
$$
Since $1-p\ge0$ and $\rho\ge0$, faithfulness gives $((1-p)\otimes1_C)\rho=0$, so $\rho=(p\otimes1_C)\rho(p\otimes1_C)=p\otimes\rho_C$.

**Remark (quantitative monogamy).** For two-level factors there is the quantitative Coffman–Kundu–Wootters inequality for the squared concurrence, proved in the biquaternion instance in [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html); it is a theorem about two-level reductions and does not extend as a single inequality to arbitrary dimensions. The general statement above is the qualitative monogamy that holds for every finite-dimensional $A$.

## The Cut Bound

Let a register consist of $n$ sites $A_1\otimes\cdots\otimes A_n$, and let $X$ be a subset of the sites. Write $\partial X$ for the bonds crossing the cut between $X$ and its complement.

**Definition.** A state of the register is **cut-factorized** across the cut if every bond crossing the cut carries a single maximally entangled pure state of the two site algebras and no other correlation is present; equivalently, after pairing the crossing sites, the state is a tensor product, one factor per crossing bond, of a maximally entangled pure state and an arbitrary state of the unmatched sites.

**Proposition (cut bound).** Suppose every site algebra is a matrix algebra $M_{d_i}(\mathbb C)$. For a cut-factorized state across the cut,
$$
S(\rho_X)\le\sum_{i\in\text{crossing bonds}}\log d_i,
$$
with equality when every crossing bond contributes its maximal entropy $\log d_i$.

*Proof.* A maximally entangled state of a bond with endpoints $i\in X$ and $j\notin X$ has reduced state on the $i$-th endpoint equal to the maximally mixed state of $M_{d_i}(\mathbb C)$, of entropy $\log d_i$, and contributes $\log d_i$ to the entropy of $X$; the state on the unmatched sites is uncorrelated. Entropy is additive on tensor products, and at most $|\partial X|$ bonds cross the cut.

**The bound is not universal.** For an unrestricted state of the register the dimension bound is
$$
S(\rho_X)\le\log\dim X,
$$
where $\dim X=\tau(1_X)=\prod_{i\in X}d_i$ (equivalently $\sum_i\log d_i$ for matrix factors), and for a pure global state the Schmidt bound is $\min\{\log\dim X,\log\dim X^{c}\}$. The linear-in-boundary cut bound is a consequence of the assumed cut-factorization, not of the algebra alone.

## Summary

Subadditivity reads $S(AB)\le S(A)+S(B)$ and is equivalent to the nonnegativity of the mutual information $I(A:B)=D(\rho_{AB}\|\rho_A\otimes\rho_B)$. The Araki–Lieb inequality is $|S(A)-S(B)|\le S(AB)$ and strong subadditivity is $S(ABC)+S(B)\le S(AB)+S(BC)$. A pure pair factorizes from every extension, which is the general qualitative monogamy; the quantitative inequality is specific to two-level factors. A cut-factorized state obeys the linear-in-boundary bound $S(\rho_X)\le\sum_{i\in\partial X}\log d_i$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $I(A:B)$ | mutual information |
| $S(A\mid B)$ | conditional entropy |
| $\partial X$ | bonds crossing the cut of $X$ |
| $\dim X$ | $\tau(1_X)$, the trace of the order unit of $X$ |

## Further Reading

- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The entropy and its monotonicity.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). The partial trace.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The instance.
