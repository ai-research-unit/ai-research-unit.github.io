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

**The copy.** The context is chosen: each axis is a point of $\mathbb{RP}^2$, so the family of copies is $(\mathbb{RP}^2)^n$ modulo the permutations of factors that the normaliser contains. The atoms can be permuted by the normaliser (article A8): the symmetric group acts on the $2^n$ atoms. **The copy is chosen; the algebra of the copy is canonical once the axes are fixed.**

## 2. The Diagonal Peirce Part

**The $n$-fold Peirce basis.** Each factor has its four corners (article A5); the $n$-fold Peirce decomposition has $4^n$ corners, and the tensor product of the diagonal corners is the diagonal Peirce part:
$$
\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\subset\mathbb{B}^{\otimes n}.
$$
The state's diagonal coordinates in the $n$-fold Peirce basis are the $2^n$ Born weights $p_{\epsilon_1\cdots\epsilon_n}$; the off-diagonal corners are the coherences. **The classical record is the diagonal part; the coherence is the rest.**

**The dephasing channel.** $\Xi_{\vec u_1}\otimes\cdots\otimes\Xi_{\vec u_n}$ projects onto the diagonal Peirce part; it is the product of the one-qubit dephasing channels. Its image is the simplex of $2^n$ components.

## 3. The Simplex and the Counts

**The state space.** The states of the context are the convex hull of the $2^n$ atoms: a simplex with $2^n$ vertices, the probability law $(p_{\epsilon_1\cdots\epsilon_n})$ with $\sum p=1$. The Born weight on an atom is $2\,\mathrm{Sc}(\tilde\Pi_{\epsilon_1}\cdots\tilde\Pi_{\epsilon_n}\tilde\varpi)$; no new probability rule is introduced.

**The counts.** The copy count is $(\mathbb{RP}^2)^n$ times the permutations of the factors; the atom count is $2^n$; the corner count of the $n$-fold Peirce decomposition is $4^n$; the real dimension of the diagonal context is $2^n$. **All finite.**

## 4. Why It Is Not $C(X)$

**Finitely many points.** $\mathbb{C}^{2^n}$ is a finite Boolean algebra: its Gelfand spectrum is $2^n$ points. A classical record space of a macroscopic apparatus is a continuum or at least a large Boolean lattice. Passing to a continuum needs a limit, a field-theoretic local algebra or an adjoined classical factor — precisely the primitive-domain adjunction the corpus refuses (O2's remedy and O20).

**No scale, no time, no outcome.** The finite Boolean algebra supplies the skeleton and no scale (O20), no time (O18), no outcome selection (O19). It is the finite classical record, not a macroscopic apparatus.

## 5. What This Article Does Not Claim

It does not claim that $\mathbb{C}^{2^n}$ is $C(X)$ for a connected record space. It does not claim a macroscopic apparatus, a scale, a dynamics or an outcome rule. It does not claim that the symmetric group is a physical symmetry; it is the atom permutations of the normaliser. It announces no new obstruction.

## Summary

- $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}$; the $2^n$ product idempotents are the atoms of a finite Boolean algebra.
- The diagonal Peirce part of the $n$-fold Peirce basis is the classical record; the dephasing channel onto it is the product of the one-qubit channels.
- The state space is the probability simplex with $2^n$ vertices.
- The copy count is $(\mathbb{RP}^2)^n$ times the atom permutations; the atom count $2^n$; the corner count $4^n$.
- It is not $C(X)$: finitely many points, and no scale, time or outcome (O18, O19, O20).

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}$ | the $n$-qubit context, $\cong\mathbb{C}^{2^n}$ |
| $\tilde\Pi_{\epsilon_1}\otimes\cdots\otimes\tilde\Pi_{\epsilon_n}$ | the $2^n$ atoms |
| $p_{\epsilon_1\cdots\epsilon_n}$ | the $2^n$ Born weights, the simplex coordinates |
| $\Xi_{\vec u_1}\otimes\cdots\otimes\Xi_{\vec u_n}$ | the product dephasing channel |

## Further Reading

- [The Classical Domain Is Not Primitive: A Declared-Context Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-is-not-primitive-a-declared-context-dictionary-for-copenhagens-formal-skeleton.html), §*Many qubits*
- [The Declared Context Is the Reduced Biquaternion Algebra](the-declared-context-is-the-reduced-biquaternion-algebra.html)
- [The Normaliser of a Declared Context: Which Evolutions Keep the Axis](the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html)
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html)
