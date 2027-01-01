# __The Normaliser of a Declared Context: Which Evolutions Keep the Axis__

----> <a href="../articles_physics_simplified/the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A $*$-unitary evolution $\tilde X\mapsto\tilde U\tilde X\tilde U^{*}$ carries the chosen context $\mathbb{A}_{\vec u}$ to another context. Which $\tilde U$ leave the axis in place?

**The answer.** $\tilde U$ commutes with $i\vec u$ (up to the exchange of the two idempotents). The normaliser is the diagonal phases together with the swap of the two projectors; for $n$ qubits, the diagonal phases of the $2^n$ atoms and the permutations of the atoms. **Stability is commutation**: the normaliser states when an evolution preserves the declared axis.

## 1. The Action of an Evolution on Contexts

**The transport.** For every $*$-unitary $\tilde U$ and every axis $\vec u$, $\tilde U\mathbb{A}_{\vec u}\tilde U^{*}=\mathbb{A}_{R\vec u}$, where $R\in SO(3)$ is the rotation induced by $\tilde U$ on the Hermitian directions. The axis family is one $*$-unitary conjugacy class (article A1); the evolution moves within it.

**The condition.** $\mathbb{A}_{\vec u}$ is preserved exactly when $\tilde U\in N(\mathbb{A}_{\vec u})$: the normaliser. Conjugation by a scalar phase, and the diagonal phases that fix the two projectors, belong to it; so does the exchange of the two projectors. **The normaliser is the diagonal torus $\mathbb{T}^2$ together with the exchange $\mathbb{Z}_2$.**

## 2. What the Normaliser Contains

**Diagonal phases.** $\tilde U=d_+\tilde\Pi_++d_-\tilde\Pi_-$ with $|d_\pm|=1$ fixes each projector and conjugates the nilpotents by the relative phase. The Peirce basis is preserved up to the phase gauge of article A7.

**The exchange.** The unitary that exchanges the two projectors (with the corresponding signs on the nilpotents) leaves the set $\{\tilde\Pi_+,\tilde\Pi_-\}$ fixed and so preserves $\mathbb{A}_{\vec u}$. It is the discrete part of the normaliser. It is a different action from the orientation reversal of article A7: the normaliser exchange swaps the two projectors, while the orientation reversal fixes them and exchanges the two nilpotents.

**For $n$ qubits.** The normaliser of $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}$ is the diagonal torus $\mathbb{T}^{2^n}$ of phases on the $2^n$ atoms together with the permutation group $S_{2^n}$ of the atoms. The factorwise normalisers (one-qubit phases and exchanges applied factor by factor) form a subgroup; the full normaliser also permutes atoms across factors.

## 3. The Hamiltonian Condition

**Block-diagonal.** A Hamiltonian $H$ (Hermitian) generates a flow that preserves the context exactly when $H$ commutes with $i\vec u$: in the Peirce basis $H$ is block-diagonal, $H=h_{++}\tilde\Pi_++h_{--}\tilde\Pi_-$ with $h_{\pm\pm}\in\mathbb{R}$ and no off-diagonal part coupling the two values. Equivalently $H$ lies in the centraliser $\mathbb{A}_{\vec u}$, the span of $e_t$ and $i\vec u$.

**What the condition concerns.** The condition is on the Hamiltonian, not on the state: it states when an evolution preserves the declared context. The condition is commutation with the declared observable.

## 4. The Normaliser as Stability Condition

A generic $*$-unitary evolution rotates the axis: the normaliser is a lower-dimensional subgroup of the unitary group, so the set of evolutions preserving the context is a proper submanifold. The normaliser is the algebraic form of stability: commutation with the declared observable. The physics reading is that a pointer basis surviving the dynamics corresponds to a Hamiltonian commuting with the axis.

## 5. What This Article Does Not Claim

It does not claim einselection or a pointer basis. It does not claim that any physical Hamiltonian satisfies the condition, or that the dynamics selects the axis. It does not claim a scale or a time.

## Summary

- $\tilde U\mathbb{A}_{\vec u}\tilde U^{*}=\mathbb{A}_{R\vec u}$; the context is preserved exactly when $\tilde U$ is in its normaliser.
- The normaliser is the diagonal phases ($\mathbb{T}^2$) together with the exchange of the two projectors ($\mathbb{Z}_2$).
- For $n$ qubits: the diagonal torus $\mathbb{T}^{2^n}$ and the permutations $S_{2^n}$ of the atoms; the factorwise normalisers form a subgroup.
- A Hamiltonian preserves the axis iff it commutes with $i\vec u$: block-diagonal in the Peirce basis.
- Stability is commutation; a generic evolution rotates the axis.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N(\mathbb{A}_{\vec u})$ | the normaliser of the context in the $*$-unitary group |
| $\mathbb{T}^2$ | the diagonal phases $\tilde U=d_+\tilde\Pi_++d_-\tilde\Pi_-$ |
| $\mathbb{Z}_2$ | the exchange of the two projectors |
| $[H,i\vec u]=0$ | the Hamiltonian condition |

## Further Reading

- [The Classical Domain as a Declared Context: A Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton.html)
- [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html)
- [The Chosen Axis: One Direction, One Involution, One Bit](the-chosen-axis-one-direction-one-involution-one-bit.html)
- [The Normaliser: The Unitaries That Keep One Axis](../articles_maths/the-normaliser-the-unitaries-that-keep-one-axis.html), the algebraic counterpart.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the third stability notion — the normaliser — kept distinct from the fixed points and the stable tower of its record criterion.
