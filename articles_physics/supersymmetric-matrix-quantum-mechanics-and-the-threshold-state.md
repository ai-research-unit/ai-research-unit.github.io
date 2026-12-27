# __Supersymmetric Matrix Quantum Mechanics and the Threshold State__

----> <a href="../articles_physics_simplified/supersymmetric-matrix-quantum-mechanics-and-the-threshold-state_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A supersymmetric matrix model is a quantum mechanics whose variables are the entries of matrices and whose Hamiltonian is the square of a supercharge. The model of BFSS type has nine bosonic Hermitian matrices, sixteen fermionic matrices and the gauge group $\mathrm{SU}(N)$; its Hamiltonian is the quantum mechanics whose threshold bound state is the question. The present article is definition-level: the supercharge and its Hamiltonian, gauge invariance, the index count and the threshold-state questions. The corpus's *Fredholm Theory* (its *Fredholm Operators and the Index*), *Representations of Lie Algebras* and *Invariant Theory* supply the index and the gauge-invariant ring; the supersymmetry and the matrix model are imported.

## The Supercharge and Its Hamiltonian

The supersymmetric quantum mechanics of a finite-dimensional bosonic space $\mathbb R^n$ and a real supercharge $Q$ has the Hamiltonian $H=Q^2$ on the Hilbert space $L^2(\mathbb R^n)\otimes\mathbb C^{2^{m}}$ (the fermionic Fock space of $m$ modes). The supercharge
$$
Q=\sum_{j=1}^n\gamma^j\Bigl(-i\partial_{xj}+W_j(x)\Bigr)
$$
with $\gamma^j$ the Clifford generators $\{\gamma^j,\gamma^k\}=2\delta^{jk}$ gives $H=-\partial^2+(\nabla W)^2+\text{fermionic}$; the index of $Q$ is the Witten index, the trace of the fermion parity on the ground states. The construction is the standard supersymmetric quantum mechanics (cited); the Clifford module is the corpus's *Clifford Algebras* and its modules.

For the matrix model the bosonic variables are nine Hermitian matrices $X^i$ in $\mathfrak{u}(N)$ (or $\mathfrak{su}(N)$),
$$
X^i=X^{i\,a}T^a,\qquad i=1,\dots,9,
$$
and the supercharge is built from the matrix derivative and the commutator term. Its Hamiltonian is
$$
H=\frac{1}{2g^2}\operatorname{Tr}\Bigl(-[X^i,X^j]^2+\text{fermionic terms}\Bigr)\ \ge 0 ,
$$
the bosonic potential being the sum of the squares of the commutators (standard literature, BFSS; cited). The flat directions $[X^i,X^j]=0$ make the model a gauge theory of $N$ D-particles; the gauge group is $\mathrm{SU}(N)$, acting by simultaneous conjugation $X^i\mapsto U X^i U^\dagger$.

## Gauge Invariance

The physical Hilbert space is the gauge-invariant subspace: the states are the polynomials in the matrix entries that are invariant under the conjugation, tensored with the fermionic variables. The ring of such invariants is the invariant ring of *Invariant Theory* for the adjoint representation; the representations involved are those of *Representations of Lie Algebras* for $\mathfrak{su}(N)$. The gauge constraint is the Gauss law, the vanishing of the total charge; the states of the quantum mechanics are the gauge-invariant states, of which the trace of a product of matrices is the basic example.

## The Index Count

The Witten index of the model is the index of the supercharge on the gauge-invariant subspace:
$$
\mathcal I=\operatorname{tr}_{\text{gauge-inv}}(-1)^F .
$$
The index is computed by the path-integral or by the heat-kernel, and in the $\mathrm{SU}(N)$ model it is the coefficient of the identity in the representation ring (standard literature, cited). The index is the Fredholm index of the operator $Q$ of *Fredholm Operators and the Index* (a section of *Fredholm Theory*): the non-zero part of the spectrum cancels in pairs and the index counts the unpaired ground states. The article does not compute the index; it records its definition and its role.

## The Threshold State

A **threshold bound state** is a normalisable state of zero energy — a ground state at the threshold of the continuous spectrum — that is annihilated by the supercharge and is an $\mathrm{SU}(N)$ singlet. In the matrix model the threshold state is the normalisable zero-energy state of the supergravity multiplet sector; whether such a state exists and whether it is unique are the questions. The standard literature has the existence statements for the low ranks and the partial arguments for general $N$ (cited); the general existence and uniqueness are stated here as questions.

## What the Article Does Not Claim

The article states the model at the level of definitions. It does not compute the index, does not prove or disprove the existence or uniqueness of the threshold state, and does not make the reduction to the supergravity limit. The BFSS-type model is quoted from the standard literature; the corpus has no supersymmetry elsewhere and this is the article that supplies the definition.

## Summary

The supersymmetric matrix quantum mechanics of BFSS type has nine bosonic matrices, sixteen fermionic ones, the gauge group $\mathrm{SU}(N)$ and the Hamiltonian $H=Q^2$ from a supercharge $Q$. The physical states are gauge-invariant; the index is the Witten index, the Fredholm index of $Q$. The threshold bound state's existence and uniqueness are questions.

## Summary of Notation

| symbol | meaning |
|---|---|
| $X^i$ | nine bosonic Hermitian matrices |
| $N$ | rank of the gauge group |
| $Q$ | supercharge |
| $H=Q^2$ | Hamiltonian |
| $\mathcal I$ | Witten index |
| $g$ | coupling |

## Further Reading

- Tom Banks, Willy Fischler, Stephen Shenker and Leonard Susskind, *M-Theory as a Matrix Model: A Conjecture*, Physical Review D (1997), for the model.
- Bernard de Wit, Jens Hoppe and Hermann Nicolai, *On the Quantum Mechanics of Supermembranes*, Nuclear Physics B (1988), for the matrix quantum mechanics.
- Edward Witten, *Constraints on Supersymmetry Breaking*, and the supersymmetric-quantum-mechanics literature, for the index.
