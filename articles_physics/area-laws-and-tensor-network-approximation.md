# __Area Laws and Tensor-Network Approximation__

----> <a href="../articles_physics_simplified/area-laws-and-tensor-network-approximation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A local Hamiltonian on a lattice has a ground state whose entanglement across a cut is expected to grow with the area of the cut and not with the volume of either side. The statement is the **area law**; the approximation class that captures it is the tensor network — matrix-product states in one dimension, projected-entangled-pair states in higher dimension. The corpus's *Replica Moments and the Area Law on a Register* writes the area law for a register and its replica; the present article writes the lattice version, the gap hypothesis, and the approximation question. No theorem is claimed beyond the standard literature.

## The Lattice Hamiltonian and Its Ground State

Let $\Lambda$ be a finite lattice of $N$ sites, each with a local space $\mathbb C^s$, and let
$$
H=\sum_{X\subset\Lambda} \Phi_X
$$
be a local Hamiltonian: $\Phi_X$ acts on the sites of $X$ and the interaction range is bounded. The ground state $|\Omega\rangle$ is a unit vector in $\bigotimes_{x\in\Lambda}\mathbb C^s$; when it is unique it is the eigenvector of the lowest eigenvalue. The reduced state of a region $A\subset\Lambda$ is $\rho_A=\operatorname{tr}_{\bar A}|\Omega\rangle\langle\Omega|$, and the entanglement is $S(\rho_A)$.

## The Area Law

The **area law** is the bound
$$
S(\rho_A)\le c\,\lvert\partial A\rvert ,
$$
where $\partial A$ is the boundary of the region and $c$ a constant independent of the size of $\Lambda$. Without hypotheses the statement fails; under the hypotheses below it is a theorem of the literature. The two standard hypotheses are the **gap** (a uniform spectral gap above the ground state) and the **local dimension and interaction range** bounded independently of the lattice size.

In one dimension the area law is a theorem: a gapped local chain has ground-state entanglement bounded uniformly in the length (Hastings; standard literature, cited). In dimension $d\ge2$ the area law is proved only under additional assumptions, or for specific families (standard literature, cited); whether the gap alone implies it in $d\ge2$ is a question. This article states the question.

## The Matrix-Product State

In one dimension a **matrix-product state** is
$$
|\Psi\rangle=\sum_{i_1,\dots,i_N}\operatorname{tr}\bigl(A^{i_1}\cdots A^{i_N}\bigr)\,|i_1\cdots i_N\rangle ,
$$
with $A^{i}$ matrices of bond dimension $D$. The state has the entanglement bound $S(\rho_A)\le\log D$ across any cut; it is therefore the natural class for a state satisfying the area law. The standard theorem (Verstraete–Cirac; Hastings; Schuch–Wolf–Verstraete–Cirac; standard literature, cited) says that a gapped ground state on a chain is approximable in trace norm by a matrix-product state of bond dimension $\operatorname{poly}(N)$ to accuracy $\varepsilon$. The corpus's *Structured-Read Matrix-Product Circuits: The Model and the Hypotheses* is the circuit-side reading of the same class; the *Spectral Bounds for Matrix Products* supplies the spectral tool.

## The Projected-Entangled-Pair State

In two dimensions the **projected-entangled-pair state** (PEPS) is the tensor network built from local tensors at the vertices, with one virtual leg per lattice edge and a bond dimension $D$ on each leg. The state has the area-law form by construction, with $S(\rho_A)\le c\lvert\partial A\rvert\log D$.

**Question.** Is every gapped ground state in two dimensions approximable in trace norm by a PEPS of bond dimension polynomial in the inverse accuracy and the lattice size? The one-dimensional theorem is the model; the two-dimensional statement is open. The question is recorded as a question; the article cites the standard literature for the positive cases.

## What the Register Area Law Does and Does Not Give

The corpus's register area law is a statement about a bipartite register with a finite-dimensional algebra: it bounds an entropy of a cut by the boundary data of the register. It does **not** supply the lattice statement: the lattice has a volume, a local dimension and a gap, and the register article has none of these. The register article supplies the entropy inequality in the biquaternion letters; the area law of this article is the lattice-side theorem and its gap hypothesis.

## Summary

For a gapped local Hamiltonian on a lattice, the ground state's entanglement across a cut is expected to satisfy the area law $S(\rho_A)\le c|\partial A|$. The statement is a theorem in one dimension and a hypothesis in higher dimension; the matrix-product state approximates the one-dimensional case to polynomial bond dimension, and the two-dimensional PEPS approximation is open. The register area law is a different statement and does not give the lattice one.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Lambda$, $N$, $s$ | lattice, number of sites, local dimension |
| $H$ | local Hamiltonian |
| $\partial A$ | boundary of the region $A$ |
| $S(\rho_A)$ | entanglement entropy of the region |
| $A^i$ | matrix-product tensors |
| $D$ | bond dimension |

## Further Reading

- Matthew B. Hastings, *An Area Law for One-Dimensional Quantum Systems*, Journal of Statistical Mechanics (2007), for the one-dimensional theorem.
- Frank Verstraete and J. Ignacio Cirac, *Matrix Product States Represent Ground States Faithfully*, Physical Review B (2006), and Norbert Schuch, Michael Wolf, Frank Verstraete and J. Ignacio Cirac, *Entropy Scaling and Complexity of the Ground State*, for the approximation statements.
- J. Ignacio Cirac and Frank Verstraete, *Renormalization and Tensor Product States in Spin Chains and Lattices*, for the PEPS construction.
