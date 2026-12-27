# __Registers: Tensor Products, Partial Trace and Entanglement__

## Introduction

Let $A_1,\dots,A_n$ be finite-dimensional unital complex $\mathrm{C}^{*}$-algebras with canonical positive traces $\tau_i$. A **register** of $n$ factors is the tensor product
$$
A_1\otimes\cdots\otimes A_n,
$$
with the tensor-product involution and the trace $\tau=\tau_1\otimes\cdots\otimes\tau_n$. This article defines the register algebra, tensor powers, the partial trace, reduced states, product and entangled states, and purifications. The measurement and channel theory is [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html) and [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html); the general-dimension Schmidt decomposition is the physics-owned [Bipartite Entanglement, Schmidt Decomposition and Reduced States](../articles_physics/bipartite-entanglement-schmidt-decomposition-and-reduced-states.html), cited only; the biquaternion instance is [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html).

## The Register Algebra

**Definition.** The algebra of a register of $n$ factors is the $n$-fold tensor product
$$
A^{\otimes n}=A_1\otimes_{\mathbb C}\cdots\otimes_{\mathbb C}A_n,
$$
where each tensor product is the algebraic tensor product completed by the unique $\mathrm{C}^{*}$-norm; since the algebras are finite-dimensional it is the algebraic tensor product. For $A=M_d(\mathbb C)$,
$$
A^{\otimes n}\cong M_{d^{n}}(\mathbb C);
$$
more generally, if $A_i\cong\bigoplus_jM_{d_{ij}}(\mathbb C)$, the tensor product is the direct sum of the matrix algebras of the products of the block sizes.

**Proposition.** $A^{\otimes n}$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with the involution
$$
(a_1\otimes\cdots\otimes a_n)^{*}=a_1^{*}\otimes\cdots\otimes a_n^{*}
$$
and the canonical trace $\tau=\tau_1\otimes\cdots\otimes\tau_n$; the tensor product of canonical traces is canonical.

*Proof.* The algebraic tensor product of finite-dimensional $\mathrm{C}^{*}$-algebras is a $\mathrm{C}^{*}$-algebra under the spatial (unique) norm, the involution is an anti-automorphism, and positivity of the trace factors gives $\tau(a^{*}a)=\tau_1\otimes\cdots\otimes\tau_n(a^{*}a)>0$ for $a\ne0$ by positivity of the GNS inner product on each factor.

**Conventions.** A **state of the register** is a state of $A^{\otimes n}$ in the sense of [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html). The factor $A_i$ sits in $A^{\otimes n}$ as the subalgebra $A_i\otimes1\otimes\cdots\otimes1$; its projections and its trace are extended by tensoring with the other order units. The $n$-fold tensor power of a single algebra $A$ is written $A^{\otimes n}$.

## The Partial Trace

**Definition.** Let $A,B$ be finite-dimensional unital complex $\mathrm{C}^{*}$-algebras with their canonical traces $\tau_A,\tau_B$. The **partial trace** over $B$ is the linear map
$$
\tau_B:A\otimes B\to A,\qquad \tau_B(a\otimes b)=\tau_B(b)\,a.
$$

**Proposition.** The map $\tau_B$ is well defined, linear, and satisfies
$$
\tau_A\bigl(\tau_B(z)\bigr)=\tau_{A\otimes B}(z),\qquad z\in A\otimes B.
$$
It is the unique map with these properties.

*Proof.* The elements $a\otimes b$ span $A\otimes B$ over $\mathbb C$ and are linearly independent in the tensor basis, so the formula defines a linear map. On a simple tensor the identity reads $\tau_A(a)\tau_B(b)=\tau_{A\otimes B}(a\otimes b)$, and linearity extends it. Uniqueness holds because the trace functional is non-degenerate on the product basis (or because $\tau_A$ is faithful).

**Proposition (reduced state).** If $\rho$ is a state of $A\otimes B$, then
$$
\rho_A=\tau_B(\rho)
$$
is a state of $A$.

*Proof.* Positivity: for $a\in A^{+}$, $\tau_A(a\,\tau_B(\rho))=\tau_{A\otimes B}((a\otimes1)\rho)\ge0$ since $\rho\ge0$ and $a\otimes1\ge0$; as $\tau_A$ is faithful and $a$ varies over $A^{+}$, $\tau_B(\rho)\ge0$. Normalisation: $\tau_A(\tau_B(\rho))=\tau_{A\otimes B}(\rho)=1$.

**Convention.** For a register of $n$ factors and a subset $S$ of the factors, $\rho_S$ denotes the partial trace over the complementary factors. For $S=\{i\}$ it is the **reduced state** of factor $i$.

## Product, Separable and Entangled States

**Definition.** A state $\rho$ of $A\otimes B$ is **product** if $\rho=\rho_A\otimes\rho_B$ for states $\rho_A,\rho_B$; it is **separable** if it is a convex combination of product states; and it is **entangled** if it is not separable.

**Proposition.** A state $\rho$ of $A\otimes B$ is product if and only if $\rho_{AB}=\rho_A\otimes\rho_B$ where $\rho_A,\rho_B$ are its partial traces; equivalently, if and only if it has no correlations in the algebraic sense: $\tau_{AB}(\rho(a\otimes b))=\tau_A(\rho_Aa)\tau_B(\rho_Bb)$ for all $a,b$.

*Proof.* The forward implication is the multiplicativity of the tensor trace. Conversely, if the displayed factorisation holds for all $a,b$, the two states agree on the spanning set of pure tensors, hence on $A\otimes B$.

**Proposition (pure product criterion).** Let $\rho$ be a pure state of $A\otimes B$. Then $\rho$ is product if and only if its reduced state $\rho_A$ is pure.

*Proof.* If $\rho=\rho_A\otimes\rho_B$ with $\rho$ pure, both factors are pure. Conversely, let $\rho_A$ be pure with projection $p$, so $\rho_A=p$. Then
$$
0=\tau_{AB}\bigl(((1-p)\otimes1)\rho\bigr)=\tau_A\bigl((1-p)\rho_A\bigr)=\tau_A((1-p)p)=0.
$$
Since $\rho\ge0$ and $(1-p)\otimes1\ge0$, faithfulness gives $((1-p)\otimes1)\rho=0$, so $\rho=(p\otimes1)\rho(p\otimes1)=p\otimes\rho_B$ with $\rho_B=\tau_A(\rho)$ a state.

**Remark.** For a general pure bipartite state the reduced states $\rho_A$ and $\rho_B$ have the same nonzero spectrum; this is the Schmidt decomposition, which is stated and proved in the physics-owned article and is used here only as a citation. The **entanglement entropy** of a pure state is $S(\rho_A)$; the criterion above says that it vanishes exactly on product states.

## Purification

**Proposition (purification).** Let $\rho$ be a state of $A$. There are a finite-dimensional $\mathrm{C}^{*}$-algebra $B$ and a pure state $vv^{*}$ of $A\otimes B$, whose unit vector representative $v$ lies in a representation of $A\otimes B$, with reduced state $\rho$ on $A$.

*Proof.* Write the spectral resolution $\rho=\sum_{k=1}^{r}p_ke_k$ with $e_k$ orthogonal minimal projections. Take $B=M_r(\mathbb C)$ with its matrix trace, let $v_1,\dots,v_r$ be its standard basis vectors and put
$$
v=\sum_{k=1}^{r}\sqrt{p_k}\,e_k\otimes v_k\in A\otimes B.
$$
Then $v$ is a unit vector in a representation where each $e_k$ is rank one, the rank-one Hermitian idempotent $\rho_{AB}=vv^{*}$ is pure, and tracing out $B$ gives $\sum_kp_ke_k=\rho$.

**Corollary.** Every state of every finite-dimensional $\mathrm{C}^{*}$-algebra has a purification, and the purifying algebra can be chosen to be a matrix algebra $M_r(\mathbb C)$ with $r$ at most the number of spectral terms of $\rho$.

## Summary

A register is a tensor product of finite-dimensional $\mathrm{C}^{*}$-algebras with the tensor-product trace. The partial trace $\tau_B$ is the unique linear map with $\tau_B(a\otimes b)=\tau_B(b)a$, and it sends states to states. Product, separable and entangled states are defined by the convex structure of the state set; a pure bipartite state is product if and only if its reduced state is pure. Every state has a purification on $A\otimes M_r(\mathbb C)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A^{\otimes n}$ | $n$-fold tensor power |
| $\tau_B$ | partial trace over $B$ |
| $\rho_A=\tau_B(\rho)$ | reduced state |
| $\rho\otimes\sigma$ | product state |
| $vv^{*}$ | pure state |
| $S(\rho_A)$ | entanglement entropy of a pure state |

## Further Reading

- [Bipartite Entanglement, Schmidt Decomposition and Reduced States](../articles_physics/bipartite-entanglement-schmidt-decomposition-and-reduced-states.html). The general-dimension Schmidt theorem, physics-owned and cited only.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). The order of the factors.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The instance.
