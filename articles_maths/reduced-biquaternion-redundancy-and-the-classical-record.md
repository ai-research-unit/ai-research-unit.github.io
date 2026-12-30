# __Reduced Biquaternion Redundancy and the Classical Record__

## Introduction

A state of the register $A^{\otimes n}\cong\mathbb C^{2^{n}}$ holds a **record** when many independent fragments carry the same information about the outcome of a measurement. In the reduced algebra every state is classical, so the record is the full distribution itself: this article develops the **redundancy** of the record (the number of fragments determining the outcome), the "Darwinism" of the classical information, and the count of the fragments.

**The results.**
1. **The fragments.** The register is carved into $m$ fragments $F_1,\dots,F_m$ (a partition of the $n$ factors); the fragment $F_j$ has the marginal $p^{F_j}$; the classical record of the outcome is the whole distribution $p$.
2. **The record states.** A record state is a distribution with a sharp value of the "pointer" (an idempotent-based observable $\sum_j e_j\otimes 1_E$); here the pointer is the idempotent of the factor or of the whole.
3. **The redundancy.** $R_\delta=\lceil n(1-\delta)/2\rceil$: the number of disjoint fragments of size $n/2$? — the number of fragments of size $\ge n(1-\delta)/2$? — the standard definition: the largest number of disjoint fragments, each holding information within $\delta$ of the full: here, for the classical copy distribution, $R=n$ (each factor alone determines the outcome).
4. **The classical Darwinism.** In the reduced algebra the information is perfectly redundant: for the copy distribution $\tfrac12(\delta_{0\cdots0}+\delta_{1\cdots1})$ every fragment determines the shared outcome; the mutual information $I(S:\text{rest})$ saturates the cut bound for all $S$.
5. **The fragment bound.** For the copy states the conditional entropy $H(\text{rest}\mid S)=0$: each fragment determines the rest; the redundancy is $n$; the number of fragments $m\le n$.
6. **The decoherence-free (non-disturbing) property.** The idempotent measurement is non-disturbing: the record is not altered by its readout; the pointer states are the atomic idempotents.
7. **The non-Darwinist case.** A product state carries no shared information: the redundancy is $0$; the mutual information between a fragment and the rest vanishes.
8. **The branching.** The classical "branching" of the outcome: the copy distribution is the equal mixture of the two branches $\delta_{0\cdots0}$ and $\delta_{1\cdots1}$; each branch is a pure product state; the branching is the classical decomposition of the mixture.
9. **The observation.** An observer reading a fragment learns the pointer exactly (zero conditional entropy), the state is undisturbed, and the redundancy $n$ is stated.
10. **The interpretation.** Darwinism in the reduced algebra is the classical redundancy of the bits; no "quantum Darwinism" is needed: the pointer is already classical, and the fragments are independent copies.

**The warning.** The redundancy is defined by the conditional entropy of the outcome given the fragment; for the classical copy distribution it is $n$, for the product state $0$; the bound $R\le n$ follows from the number of factors.

**The boundaries.** The registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the multi-factor registers: *Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound*; the general theory: *Quantum Darwinism and the Redundancy of the Classical Record*.

**Notation.** $n$ factors; $m$ fragments; $R$ redundancy; $I(S:\text{rest})$; the copy distribution $\tfrac12(\delta_{0\cdots0}+\delta_{1\cdots1})$.

## The Fragments and the Redundancy

**Definition.** A fragment $F_j$ is a subset of the factors; the partition $F_1\cup\cdots\cup F_m=\{1,\dots,n\}$; the redundancy $R$ is the number of disjoint fragments determining the pointer.

**Theorem (the copy state is perfectly redundant).** For $p=\tfrac12(\delta_{0\cdots0}+\delta_{1\cdots1})$: every factor determines the pointer ($H(\text{pointer}\mid\sigma_j)=0$); $R=n$; $I(S:\text{rest})=1$ bit for every non-empty proper $S$.

*Proof.* The conditional distribution of the pointer given any factor is a point mass; the mutual information equals the entropy $1$ bit; the cut bound $I\le\min(|S|,|S^{c}|)=1$ for $|S|=1$.

**Theorem (the product state is not redundant).** For a product distribution: $I(S:\text{rest})=0$; $R=0$.

*Proof.* The marginals are independent: the mutual information vanishes.

## The Fragments and the Bounds

**Theorem (the bound on the redundancy).** $R\le n$; the redundancy is maximal for the copy state; $R\le m$ for $m$ fragments; the fragments of size $\ge n(1-\delta)/2$ number at most $2/(1-\delta)$.

*Proof.* The number of disjoint non-empty fragments is at most $n$; the bound on the size.

**Theorem (the pointer readout is undisturbed).** The measurement of the pointer is the idempotent measurement; it leaves every state unchanged; the state after the readout equals the state before.

*Proof.* The commutativity; the idempotent basis is the pointer basis.

## The Branching

**Theorem (the branching).** The copy state is the mixture $\tfrac12(\delta_{0\cdots0}+\delta_{1\cdots1})$ of the two pure product states; the branches are the atomic idempotents; the mixture is the classical decomposition.

*Proof.* The distribution on the two atoms.

**Theorem (the consistency).** The redundancy of the mixture equals the redundancy of the branches' support: the branches share the same pointer values on every factor.

*Proof.* The two branches are the all-zero and all-one configurations.

## Summary

| object | reduced |
|---|---|
| fragments | subsets of the $n$ factors |
| redundancy | $R=n$ for the copy state; $0$ for a product state |
| pointer | the atomic idempotent |
| readout | the idempotent measurement; undisturbed |
| branching | the mixture of the two pure product states |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $R$ | redundancy | this article |
| $I(S:\text{rest})$ | mutual information across the cut | *Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound* |

## Further Reading

- [Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement](reduced-biquaternion-registers-tensor-products-partial-trace-and-the-absence-of-entanglement.html), for the registers.
- [Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound](reduced-biquaternion-multi-factor-registers-the-chain-the-central-involution-and-the-cut-bound.html), for the cut bound.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html).
