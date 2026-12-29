# __The Normaliser of a Declared Context: Which Evolutions Keep the Axis__

----> <a href="../articles_physics_simplified/the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A $*$-unitary evolution $\tilde X\mapsto\tilde U\tilde X\tilde U^{*}$ carries the chosen context $\mathbb{A}_{\vec u}$ to another context. Which $\tilde U$ leave the axis in place?

**The answer.** $\tilde U$ commutes with $i\vec u$ (up to the exchange of the two idempotents). The normaliser is the diagonal phases together with the swap of the two projectors; for $n$ qubits, the tensor products and the permutations of the atoms. **Stability is commutation, not selection**: the algebra supplies the condition on the dynamics, and no mechanism that makes a dynamics satisfy it (O21).

## 1. The Action of an Evolution on Contexts

**The transport.** For every $*$-unitary $\tilde U$ and every axis $\vec u$, $\tilde U\mathbb{A}_{\vec u}\tilde U^{*}=\mathbb{A}_{R\vec u}$, where $R\in SO(3)$ is the rotation induced by $\tilde U$ on the Hermitian directions. The axis family is one $*$-unitary conjugacy class (article A1); the evolution moves within it.

**The condition.** $\mathbb{A}_{\vec u}$ is preserved exactly when $\tilde U\in N(\mathbb{A}_{\vec u})$: the normaliser. Conjugation by a scalar phase, and the diagonal phases that fix the two projectors, belong to it; so does the exchange of the two projectors. **The normaliser is the diagonal torus $\mathbb{T}^2$ together with the exchange $\mathbb{Z}_2$.**

## 2. What the Normaliser Contains

**Diagonal phases.** $\tilde U=d_+\tilde\Pi_++d_-\tilde\Pi_-$ with $|d_\pm|=1$ fixes each projector and conjugates the nilpotents by the relative phase. The Peirce basis is preserved up to the phase gauge of article A7.

**The exchange.** The unitary that exchanges the two projectors (with the corresponding signs on the nilpotents) leaves the set $\{\tilde\Pi_+,\tilde\Pi_-\}$ fixed and so preserves $\mathbb{A}_{\vec u}$. It is the discrete part, matching the orientation bit.

**For $n$ qubits.** The normaliser of $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}$ is the product of the one-qubit normalisers together with the permutations of the $2^n$ atoms: local phases and the symmetric group.

## 3. The Hamiltonian Condition

**Block-diagonal.** A Hamiltonian $H$ (Hermitian) generates a flow that preserves the context exactly when $H$ commutes with $i\vec u$: in the Peirce basis $H$ is block-diagonal, $H=h_{++}\tilde\Pi_++h_{--}\tilde\Pi_-+h_{\mathrm{off}}$ with no off-diagonal part coupling the two values. Equivalently $H$ is a linear combination of $e_t$ and $i\vec u$ plus terms in the diagonal corners. The condition is a linear condition on the dynamics.

**What it is not.** It is not a condition on the state; it is not a mechanism. **Selection without an environment.** The algebra supplies a condition on the Hamiltonian — commutation with the declared observable — and it supplies no environment, no pointer-basis selection and no reason for the Hamiltonian to satisfy the condition. That is O18 (the Hamiltonian is imported) and O21 (a generic evolution moves the axis).

## 4. O18 and O21, Restated

**O18.** The algebra selects no time and no Hamiltonian; the stability condition is a condition *on* an imported $H$, not a derivation of one.

**O21.** A generic $*$-unitary evolution moves the axis: the normaliser is lower-dimensional in the unitary group, so the set of evolutions preserving the context is a proper submanifold. There is no classical sector invariant under a generic evolution.

**The physics reading.** "A pointer basis that survives the dynamics" would require either an environment (decoherence, not in $\mathbb{B}$) or a superselection rule (a central split, O2, absent). The normaliser is the honest statement of what stability means in the algebra: commutation, not selection.

## 5. What This Article Does Not Claim

It does not claim einselection or a pointer basis. It does not claim that any physical Hamiltonian satisfies the condition, or that the dynamics selects the axis. It does not claim a scale or a time; no new obstruction number is introduced.

## Summary

- $\tilde U\mathbb{A}_{\vec u}\tilde U^{*}=\mathbb{A}_{R\vec u}$; the context is preserved exactly when $\tilde U$ is in its normaliser.
- The normaliser is the diagonal phases ($\mathbb{T}^2$) together with the exchange of the two projectors ($\mathbb{Z}_2$).
- For $n$ qubits: tensor products of the one-qubit normalisers together with permutations of the $2^n$ atoms.
- A Hamiltonian preserves the axis iff it commutes with $i\vec u$: block-diagonal in the Peirce basis (O18).
- Stability is commutation, not selection; a generic evolution moves the axis (O21).

## Summary of Notation

| symbol | meaning |
|---|---|
| $N(\mathbb{A}_{\vec u})$ | the normaliser of the context in the $*$-unitary group |
| $\mathbb{T}^2$ | the diagonal phases $\tilde U=d_+\tilde\Pi_++d_-\tilde\Pi_-$ |
| $\mathbb{Z}_2$ | the exchange of the two projectors |
| $[H,i\vec u]=0$ | the Hamiltonian condition |

## Further Reading

- [The Classical Domain Is Not Primitive: A Declared-Context Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-is-not-primitive-a-declared-context-dictionary-for-copenhagens-formal-skeleton.html)
- [What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions](what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html), O18 and O21
- [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html)
- [The Chosen Axis: One Direction, One Involution, One Bit](the-chosen-axis-one-direction-one-involution-one-bit.html)
