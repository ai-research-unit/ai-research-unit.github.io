# __Entanglement Distillation and Secret-Key Agreement__

----> <a href="../articles_physics_simplified/entanglement-distillation-and-secret-key-agreement_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A bipartite state can be entangled without its entanglement being usable: the maximally entangled state is the resource, and a general entangled state may or may not be convertible into a supply of it by local operations and classical communication. *Entangled Subsystems in the Biquaternion Framework* and *Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound* fix the states and the bipartite structure. The present article writes the two questions that follow — distillation and secret-key agreement — and the criterion that separates the two regimes.

## Local Operations and Classical Communication

The **local operations and classical communication** (LOCC) class consists of all protocols in which the two parties act on their own registers by local quantum channels and exchange classical messages. A channel is local if it is $\Phi=\Phi_A\otimes\Phi_B$ with each factor CPTP; the classical communication adds the maps of *The Holevo Bound and Accessible Information in Biquaternionic Form*. The operations of the class cannot create entanglement: the entanglement measure is monotone under them.

The **distillable entanglement** $E_D$ of a bipartite state is the rate at which maximally entangled states $|\Phi^+\rangle^{\otimes n}$ can be extracted from $n$ copies of the state by LOCC, in the asymptotic limit. The reverse rate, the entanglement cost, is the rate at which maximally entangled states are spent to prepare the state. Both are standard notions (cited).

## The PPT Criterion and the Partial Transpose

For a bipartite state $\rho$ on $H_A\otimes H_B$, the **partial transpose** $\rho^{T_B}$ is the matrix obtained by transposing the $B$ factor in a product basis,
$$
(\rho^{T_B})_{ij,kl}=\rho_{il,kj}.
$$
The **PPT criterion** (Peres–Horodecki; standard literature, cited) states that if $\rho$ is separable then $\rho^{T_B}\ge0$; for $2\times2$ and $2\times3$ systems the converse holds, while in higher dimensions there are PPT states that are entangled. A positive partial transpose is therefore a necessary condition for separability and not a sufficient one, and the gap between the two is the home of the bound-entangled states.

## Bound Entanglement

A state is **bound entangled** when it is entangled but no maximally entangled state can be distilled from any number of its copies; the first examples are the PPT-entangled states in $3\times3$ and $2\times4$ systems (Horodecki; standard literature, cited). Bound entanglement is the obstruction to the naive reading "entanglement = resource": the state carries entanglement, and the LOCC class cannot convert it to the maximally entangled resource. The corpus's *Quantum Channels and the Reversible–Irreversible Dichotomy* fixes the operations in which the examples are written.

## Secret-Key Agreement

A secret-key agreement protocol extracts, from a shared state and classical communication over an authenticated public channel, a string that the two parties know and an eavesdropper does not. For a quantum channel $\mathcal N$, the **secret-key rate** is the rate at which the key can be produced from $n$ copies of $\mathcal N$, maximised over the input states and the protocol. The relative-entropy reading of the rate is the standard formula (Devetak–Winter; standard literature, cited): the rate is the relative entropy of the conditioned state after the attack, and the corpus's *Quantum Relative Entropy and Data Processing in the Biquaternion Framework* supplies the $D(\rho\|\sigma)$ of that formula. The equivalence of the quantum-capacity and the secret-key capacity problem is the standard result of that literature (cited).

## The Channel Family and the Questions

The corpus's covariant qubit channels of *Covariant Qubit Channels* are the family in which the examples are computed: depolarising, dephasing and amplitude-damping channels. The questions are stated, not settled:

- Which entangled states are distillable, in general? The question is open in every dimension except the characterised cases ($2\times2$, $2\times3$, and some higher-dimensional families).
- Is every PPT state in the bipartite setting non-distillable, and does the converse hold? The first is true for the examples quoted; the converse is open.
- What is the exact secret-key rate for the general quantum channel?
- How does the bound-entangled part of the state behave under the relative-entropy reading?

## Summary

LOCC cannot create entanglement; distillation and secret-key agreement ask for the rate at which the resource is extracted. The PPT criterion detects entanglement in the low-dimensional cases and fails to separate bound entanglement in general. Bound entanglement is the known gap between entanglement and resource; the secret-key rate has the relative-entropy form. The four questions above are open.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\rho$, $\rho^{T_B}$ | bipartite state and its partial transpose |
| $E_D$ | distillable entanglement |
| $\mathcal N$ | quantum channel |
| $D(\rho\|\sigma)$ | relative entropy of the corpus's relative-entropy article |

## Further Reading

- Asher Peres, *Separability Criterion for Density Matrices*, Physical Review Letters (1996), and Michał Horodecki, Paweł Horodecki and Ryszard Horodecki, *Separability of Mixed States: Necessary and Sufficient Conditions*, for the PPT criterion.
- Paweł Horodecki, *Separability Criterion and Inseparable Mixed States with Positive Partial Transposition*, for bound entanglement.
- Ignacio Devetak and Andreas Winter, *Distillation of Secret Key and Entanglement from Quantum States*, for the secret-key rate.
