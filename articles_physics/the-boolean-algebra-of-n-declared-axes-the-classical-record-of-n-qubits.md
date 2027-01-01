# __The Boolean Algebra of n Declared Axes: The Classical Record of n Qubits__

----> <a href="../articles_physics_simplified/the-boolean-algebra-of-n-declared-axes-the-classical-record-of-n-qubits_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** One chosen axis gives one bit (article A2). What is the classical record of $n$ qubits?

**The answer.** Choose an axis on each factor and take the tensor product of the contexts:
$$
\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}.
$$
Its $2^n$ product idempotents are the atoms of a finite Boolean algebra. The diagonal Peirce part of the $n$-fold Peirce basis is that Boolean algebra; the dephasing channel onto it is the product of the one-qubit channels; its state space is the probability simplex with $2^n$ vertices. **It is the finite Boolean skeleton of a classical record of $n$ bits** — finite, not $C(X)$.

## 1. The Tensor Product of Contexts

**The algebra.** $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)\cong\mathbb{C}\oplus\mathbb{C}$; the tensor product of $n$ copies is $\mathbb{C}^{2^n}$, with basis the $2^n$ products of one-qubit idempotents
$$
\tilde\Pi_{\epsilon_1}\otimes\cdots\otimes\tilde\Pi_{\epsilon_n},\qquad \epsilon_j\in\{+,-\}.
$$
These are the atoms: they are self-adjoint idempotents, they sum to the identity, and any two distinct ones multiply to zero. **A finite Boolean algebra with $2^n$ atoms.**

**The copy.** The context is chosen: each axis is a point of $\mathbb{RP}^2$, so the family of copies is $(\mathbb{RP}^2)^n$. The atoms can be permuted by the normaliser (article A8): the symmetric group $S_{2^n}$ acts on the $2^n$ atoms. **The copy is chosen by the axes.**

## 2. The Diagonal Peirce Part

**The $n$-fold Peirce basis.** Each factor has its four corners (article A5); the $n$-fold Peirce decomposition has $4^n$ corners, and the tensor product of the diagonal corners is the diagonal Peirce part:
$$
\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\subset\mathbb{B}^{\otimes n}.
$$
The state's diagonal coordinates in the $n$-fold Peirce basis are the $2^n$ Born weights $p_{\epsilon_1\cdots\epsilon_n}$; the off-diagonal corners are the coherences. **The classical record is the diagonal part; the coherence is the rest.**

**The dephasing channel.** $\Xi_{\vec u_1}\otimes\cdots\otimes\Xi_{\vec u_n}$ projects onto the diagonal Peirce part; it is the product of the one-qubit dephasing channels. Its image is the simplex of $2^n$ components.

## 3. The Simplex and the Counts

**The state space.** The states of the context are the convex hull of the $2^n$ atoms: a simplex with $2^n$ vertices, the probability law $(p_{\epsilon_1\cdots\epsilon_n})$ with $\sum p=1$. The Born weight on an atom is $2^n\,\mathrm{Sc}\bigl((\tilde\Pi_{\epsilon_1}\otimes\cdots\otimes\tilde\Pi_{\epsilon_n})\tilde\varpi\bigr)$ with the $n$-factor normalization $2^n\,\mathrm{Sc}\,\tilde\varpi=1$; no new probability rule is introduced.

**The counts.** The copy count is $(\mathbb{RP}^2)^n$; the atom count is $2^n$; the corner count of the $n$-fold Peirce decomposition is $4^n$; the complex dimension of the diagonal context is $2^n$. **All finite.**

## 4. Finiteness and the Record Space

**Finitely many points.** $\mathbb{C}^{2^n}$ is a finite Boolean algebra: its Gelfand spectrum is $2^n$ points. A classical record space of a macroscopic apparatus is a continuum or at least a large Boolean lattice; passing to one requires a limit, a field-theoretic local algebra or an adjoined classical factor.

**The finite record.** The finite Boolean algebra supplies the skeleton: a finite classical record with $2^n$ atoms.

## 5. What This Article Does Not Claim

It does not claim that $\mathbb{C}^{2^n}$ is $C(X)$ for a connected record space. It does not claim a macroscopic apparatus, a scale, a dynamics or an outcome rule. An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), takes this finite record as the only record space available and proposes that a record is an excitation the declared channel leaves fixed and that has no lower level carrying its quantum numbers; it adds neither a scale nor an outcome rule. It does not claim that the symmetric group is a physical symmetry; it is the atom permutations of the normaliser.

## Summary

- $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}$; the $2^n$ product idempotents are the atoms of a finite Boolean algebra.
- The diagonal Peirce part of the $n$-fold Peirce basis is the classical record; the dephasing channel onto it is the product of the one-qubit channels.
- The state space is the probability simplex with $2^n$ vertices.
- The copy count is $(\mathbb{RP}^2)^n$; the atom count $2^n$; the corner count $4^n$; the complex dimension $2^n$.
- It is a finite Boolean record: finitely many points and $2^n$ atoms.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}$ | the $n$-qubit context, $\cong\mathbb{C}^{2^n}$ |
| $\tilde\Pi_{\epsilon_1}\otimes\cdots\otimes\tilde\Pi_{\epsilon_n}$ | the $2^n$ atoms |
| $p_{\epsilon_1\cdots\epsilon_n}$ | the $2^n$ Born weights, the simplex coordinates |
| $\Xi_{\vec u_1}\otimes\cdots\otimes\Xi_{\vec u_n}$ | the product dephasing channel |

## Further Reading

- [The Classical Domain as a Declared Context: A Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton.html), §*Many qubits*
- [The Declared Context Is the Reduced Biquaternion Algebra](the-declared-context-is-the-reduced-biquaternion-algebra.html)
- [The Normaliser of a Declared Context: Which Evolutions Keep the Axis](the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html)
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html)
- [The Boolean Algebra of $n$ Declared Axes](../articles_maths/the-boolean-algebra-of-n-declared-axes.html), the algebraic counterpart.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the record criterion proposed on this finite record, and the macroscopic limit it does not supply.
