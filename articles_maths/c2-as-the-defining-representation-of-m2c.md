# __$\mathbb{C}^{2}$ as the Defining Representation of $\mathsf{M}_{2}(\mathbb{C})$__

## Introduction

This article treats $\mathbb C^{2}$ as the defining representation of the matrix algebra $\mathsf M_{2}(\mathbb C)$: the carrier, its standard basis, the action $A\cdot Q=AQ$, the irreducibility, the commutant, and the comparison with the endomorphism algebra $\mathsf M_{2}(\mathbb C)$. The space is *The Complex Two-Dimensional Space*; the endomorphisms are *The Endomorphisms of $\mathbb{C}^{2}$*; the algebra is treated in *The Matrix Algebra $\mathsf{M}_{2}(\mathbb{C})$*. The general theory is *Representations of Algebras* and *The Defining Representation*.

**The algebra $\mathsf M_{2}(\mathbb C)$ acts on $\mathbb C^{2}$ by matrix multiplication; the defining representation is irreducible over $\mathbb C$, and its commutant is the scalars $\mathbb C I_{2}$.**

## The Representation

**The carrier is $\mathbb C^{2}$ with its standard basis, and the action is matrix multiplication.**

**Definition.** The **defining representation** of $\mathsf M_{2}(\mathbb C)$ is the pair $(\mathbb C^{2},\mu)$ with
$$
\mu(A,Q)=AQ,\qquad A\in\mathsf M_{2}(\mathbb C),\ Q\in\mathbb C^{2}.
$$
In the standard basis $e_{1},e_{2}$, the matrix $A=(a_{ij})$ acts by $A e_{j}=\sum_{i=1}^{2}a_{ij}e_{i}$.

**Proposition.** The action is a representation: $\mu(I,Q)=Q$ and $\mu(AB,Q)=\mu(A,\mu(B,Q))$; hence $\mathbb C^{2}$ is a left $\mathsf M_{2}(\mathbb C)$-module.

*Proof.* Matrix multiplication is associative and $I_{2}Q=Q$, which is exactly the module axioms.

## Irreducibility and Commutant

**The defining representation is irreducible over $\mathbb C$, and its commutant is the scalar matrices.**

**Theorem (irreducibility).** The only $\mathsf M_{2}(\mathbb C)$-invariant complex subspaces of $\mathbb C^{2}$ are $\{0\}$ and $\mathbb C^{2}$.

*Proof.* If $v\neq0$ lies in an invariant subspace $W$, choose $A\in\mathsf M_{2}(\mathbb C)$ with $Av=e_{1}$ and $B$ with $Bv=e_{2}$; then $e_{1},e_{2}\in W$ and $W=\mathbb C^{2}$.

**Theorem (commutant).** A linear map $T:\mathbb C^{2}\to\mathbb C^{2}$ commutes with every $A\in\mathsf M_{2}(\mathbb C)$ iff $T=\lambda I_{2}$ for some $\lambda\in\mathbb C$.

*Proof.* Comparing $TA=AT$ for matrix units $A=E_{ij}$ on basis vectors forces all off-diagonal entries of $T$ to vanish and the two diagonal entries to be equal.

**Corollary (double commutant).** The commutant of the commutant of $\mathsf M_{2}(\mathbb C)$ in $\operatorname{End}_{\mathbb C}(\mathbb C^{2})$ is $\mathsf M_{2}(\mathbb C)$ itself.

*Proof.* The commutant of $\mathsf M_{2}(\mathbb C)$ is $\mathbb C I_{2}$, whose commutant is all of $\mathsf M_{2}(\mathbb C)$.

## Summary

- $\mathbb C^{2}$ is a left $\mathsf M_{2}(\mathbb C)$-module via $A\cdot Q=AQ$.
- The defining representation is irreducible: the only invariant subspaces are $\{0\}$ and $\mathbb C^{2}$.
- Its commutant is $\mathbb C I_{2}$, and the double commutant theorem recovers $\mathsf M_{2}(\mathbb C)$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the carrier.
- [The Endomorphisms of $\mathbb{C}^{2}$](the-endomorphisms-of-c2.html), for $\mathsf M_{2}(\mathbb C)$.
- [The Lie Algebra of the Endomorphisms of $\mathbb{C}^{2}$](the-lie-algebra-of-the-endomorphisms-of-c2.html), for the Lie structure.
- *Representations of Algebras*, for the general theory.
