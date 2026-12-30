# __Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement__

## Introduction

A **register** of $n$ binary factors is the tensor power $A^{\otimes n}$ of the reduced biquaternion algebra $A=\mathbb C\oplus\mathbb C$. By the real splitting of the tensor products, $A^{\otimes n}\cong\mathbb C^{2^{n}}$ (*Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts*): the register is the commutative algebra of the $2^{n}$ "atomic" idempotents (the corners $f_\sigma$, $\sigma\in\{0,1\}^{n}$), and its states are the **probability distributions on the Boolean cube** $\{0,1\}^{n}$. This article develops the registers: the tensor products, the partial trace, the marginals, the product states, the absence of entangled states and the replacement of the GHZ/W/tangle apparatus by classical perfect correlations.

**The results.**
1. **The register.** $A^{\otimes n}\cong\mathbb C^{2^{n}}$, with the $2^{n}$ atomic idempotents $f_\sigma$ (the corners of the Peirce families: $f_\sigma=\bigotimes_{j=1}^{n}\Pi_{\mathrm{id},\sigma_j\sigma_j}$); the trace is $\tau(\breve Q)=\sum_\sigma\breve Q_\sigma$ in the atomic coordinates; the states are the probability vectors $(p_\sigma)_{\sigma}$ on the cube.
2. **The partial trace.** For a subset $S\subset\{1,\dots,n\}$: $\operatorname{tr}_{S^{c}}(\breve Q)_{(\sigma_S)}=\sum_{\sigma_{S^{c}}}\breve Q_{(\sigma_S,\sigma_{S^{c}})}$: the **marginal** on the cube of $S$; $\tau_{S}(\operatorname{tr}_{S^{c}}\breve Q)=\tau(\breve Q)$; $\operatorname{tr}_{S^{c}}(1)=2^{|S^{c}|}\,1_{S}$.
3. **The marginals.** The marginal of a state is the marginal distribution of the Boolean cube; the family of marginals of a distribution is consistent (the marginal of a marginal is a marginal); the full set of $1$-factor marginals is the family of the $n$ bias parameters $p_j=P(\sigma_j=1)$.
4. **The product states.** $\rho=\bigotimes_j\rho_j$ is a product state iff its distribution is a product distribution $p_\sigma=\prod_jp_j(\sigma_j)$; the product state is determined by the $n$ factor states; $\tau(\otimes\rho_j)=\prod_j\tau(\rho_j)$.
5. **The tensor product of states is a state.** If $\rho_j$ are states then $\otimes_j\rho_j$ is a state; the product states are the extreme points of the set of states with given marginals? — the product states form a subset of the state set of dimension $n$ inside the simplex of dimension $2^{n}-1$.
6. **The absence of entangled states.** Every state of the register is a probability distribution on the cube; for every state there exist product states whose convex hull contains it (the simplex of the cube is the convex hull of the $2^{n}$ point masses, which are product states); hence **no state is entangled**: the set of separable states is the whole state set.
7. **The rank-one (pure) states.** The pure states are the point masses $\delta_\sigma$ (the atomic idempotents $f_\sigma$): $2^{n}$ of them, all product states; a pure state of the register is a product of pure factor states.
8. **The GHZ/W states.** The GHZ and W superpositions do not exist in the register: there is no superposition of the atomic idempotents (the algebra is commutative and the states are probability vectors, not vectors of a Hilbert space); the **classical replacement** is the perfectly correlated distribution $\tfrac12(\delta_{00\cdots0}+\delta_{11\cdots1})$, whose marginals are uniform and whose pairwise correlations are perfect.
9. **The tangle (concurrence).** The tangle of a $2$-factor state is identically $0$: with the concurrence $C(\rho)$ defined from the $4$ atomic coordinates, every distribution of two bits has $C=0$ (the rank of the $2\times2$ probability matrix is at most $2$ and the separable decomposition is explicit); no monogamy can hold with a zero quantity.

**The warning.** "Entanglement" is a property of the convex structure of the states relative to the product states: here the simplex of the cube is the convex hull of the point masses and every point mass is a product state, so the separable set is the whole state set; the perfect correlations of the classical distribution $\tfrac12(\delta_{00}+\delta_{11})$ are the exact classical shadow of the GHZ correlations and carry no entanglement.

**The boundaries.** The tensor products: *Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts*; the registers of two-level factors: *Registers of Two-Level Factors: the Peirce Families and the Partial Trace of a Reduced Register*; the entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the general theory: *Registers, Tensor Products and Entanglement*.

**Notation.** $\sigma\in\{0,1\}^{n}$; $f_\sigma$ the atomic idempotents; $\operatorname{tr}_{S^{c}}$ the partial trace; $p_\sigma$ the atomic probabilities; $\delta_\sigma$ the point mass.

## The Register and its Coordinates

**Theorem (the register is $\mathbb C^{2^{n}}$).** $A^{\otimes n}\cong\mathbb C^{2^{n}}$ with the atomic idempotents $f_\sigma=\bigotimes_{j=1}^{n}\Pi_{\mathrm{id},\sigma_j\sigma_j}$, $\sigma\in\{0,1\}^{n}$; $f_\sigma f_\tau=\delta_{\sigma\tau}f_\sigma$, $\sum_\sigma f_\sigma=1$.

*Proof.* The real splitting of the tensor product of the reduced biquaternion algebras (*Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts*); the product of the idempotents is the tensor product of the products.

**Theorem (the trace and the states).** $\tau(\breve Q)=\sum_\sigma\breve Q_\sigma$ in the coordinates $\breve Q=\sum_\sigma\breve Q_\sigma f_\sigma$; the states are the probability vectors $(p_\sigma)$ on the cube; the pure states are the $2^{n}$ point masses $\delta_\sigma$; the uniform state is $2^{-n}1$.

*Proof.* $\tau(\Pi_{\mathrm{id},\pm\pm})=1$ gives $\tau(f_\sigma)=1$; the cone is the orthant in the atomic coordinates; the slice $\tau=1$ is the simplex of the cube.

## The Partial Trace and the Marginals

**Definition (the partial trace).** For $S\subset\{1,\dots,n\}$: $\operatorname{tr}_{S^{c}}\breve Q=\sum_{\sigma_{S^{c}}}\breve Q_{(\sigma_S,\sigma_{S^{c}})}f_{\sigma_S}^{S}$ in the atomic coordinates, an element of $A^{\otimes S}$.

**Theorem (the properties).** $\operatorname{tr}_{S^{c}}$ is linear and trace-preserving: $\tau_S(\operatorname{tr}_{S^{c}}\breve Q)=\tau(\breve Q)$; $\operatorname{tr}_{S^{c}}(1)=2^{|S^{c}|}1_{S}$; $\operatorname{tr}_{S^{c}}\circ\operatorname{tr}_{T^{c}}=\operatorname{tr}_{(S\cup T)^{c}}$ for $S\subset T$; the partial trace of a product is the product of the traces: $\operatorname{tr}_{S^{c}}(\breve Q_S\otimes\breve R_{S^{c}})=\breve Q_S\,\tau_{S^{c}}(\breve R_{S^{c}})$.

*Proof.* Summing over the atomic coordinates; the counts $2^{|S^{c}|}$; the iterated sums; the multiplicativity of the sum over a product.

**Corollary (the marginals).** The marginal distribution of a state on $S$ is $p^S_{\sigma_S}=\sum_{\sigma_{S^{c}}}p_{(\sigma_S,\sigma_{S^{c}})}$; it is a probability vector on $\{0,1\}^{|S|}$; the marginals are consistent; the one-factor marginals are the $n$ biases.

*Proof.* The partial trace in the atomic coordinates is the marginal sum.

## The Product States and the Absence of Entanglement

**Theorem (the product states).** The states of the form $\rho=\otimes_{j=1}^{n}\rho_j$ are exactly the product distributions $p_\sigma=\prod_jp_j(\sigma_j)$; $\tau(\otimes\rho_j)=\prod_j$; the product states form a submanifold of dimension $n$ in the simplex of dimension $2^{n}-1$.

*Proof.* $(\otimes\rho_j)_\sigma=\prod_j(\rho_j)_{\sigma_j}$; the trace of a tensor product is the product of the traces.

**Theorem (no entanglement).** Every state of the register is separable: it is a convex combination of the point masses $\delta_\sigma$, which are product states; the set of separable states equals the whole state set; every pure state is a product of pure factor states.

*Proof.* $p=\sum_\sigma p_\sigma\delta_\sigma$; $\delta_\sigma=\otimes_j\delta_{\sigma_j}$; the pure states are the point masses.

**Corollary (the entanglement entropy vanishes).** For every state and every cut $S|S^{c}$: $S(\rho)=H(p)\le H(p^S)+H(p^{S^{c}})$ with equality iff the state is a product across the cut? — the mutual information $I(S:S^{c})=H(p^S)+H(p^{S^{c}})-H(p)\ge0$, and the entanglement entropy (the von Neumann entropy of the reduced state of a pure state of a bipartite system) is identically $0$ on the pure states.

*Proof.* The pure states are the point masses: their marginals are point masses, of entropy $0$.

## The GHZ/W States and the Classical Replacement

**Theorem (no GHZ/W superposition).** The register has no superposition of the atomic idempotents: every state is a probability distribution; the GHZ and W combinations do not exist.

*Proof.* The algebra is commutative and the states are the points of the simplex; a superposition $\alpha f_{00}+\beta f_{11}$ is not a state, not being of trace $1$ and positive unless one coefficient vanishes.

**Theorem (the classical perfect correlations).** The distribution $p=\tfrac12(\delta_{00\cdots0}+\delta_{11\cdots1})$ is a state; every one-factor marginal is uniform; every pair of factors is perfectly correlated; the entropy is $H(p)=1$ bit while each factor's entropy is $1$ bit and each pair's joint entropy is $1$ bit: $I(\text{any two})=1$ bit.

*Proof.* $\tfrac12(\delta_0+\delta_1)$ is a probability vector; the marginals are uniform; the joint distribution of any pair is $\tfrac12(\delta_{00}+\delta_{11})$, of entropy $1$.

**Corollary (the tangle vanishes).** The tangle (concurrence) of a $2$-factor state is identically $0$; hence no monogamy inequality can be non-trivial, and the monogamy is replaced by the trivial identity $0\le0$.

*Proof.* The concurrence is defined as a function of the state vanishing on the separable states; here all states are separable.

## Summary

| object | reduced |
|---|---|
| register | $A^{\otimes n}\cong\mathbb C^{2^{n}}$, atomic idempotents $f_\sigma$ |
| states | probability vectors on the cube $\{0,1\}^{n}$ |
| partial trace | marginal sum $\sum_{\sigma_{S^{c}}}$ |
| product states | product distributions |
| separable states | the whole state set |
| GHZ/W | absent; the classical $\tfrac12(\delta_{0\cdots0}+\delta_{1\cdots1})$ |
| tangle | identically $0$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $f_\sigma$ | the atomic idempotents | this article |
| $\operatorname{tr}_{S^{c}}$ | the partial trace | this article |
| $p_\sigma$ | the atomic probabilities | this article |
| $\delta_\sigma$ | the point mass state | this article |

## Further Reading

- [Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts](tensor-products-of-reduced-biquaternion-algebras-the-real-splitting-the-algebras-c-2n-and-the-subsystem-cuts.html), for the register algebra.
- [Registers of Two-Level Factors: the Peirce Families and the Partial Trace of a Reduced Register](registers-of-two-level-factors-the-peirce-families-and-the-partial-trace-of-a-reduced-register.html), for the Peirce families and the partial trace.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the entropy.
- [Registers, Tensor Products and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html), for the general theory.
