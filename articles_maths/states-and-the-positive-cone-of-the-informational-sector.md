# __States and the Positive Cone of the Informational Sector__

## Introduction

A state of a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ is a positive element of the informational sector $A^{+}$ of trace one. This article defines the states, the purity and the extreme points, and reads the state space block by block. The positive cone is [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html) and the sector is [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html); the biquaternion instance is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html).

## States

Fix the canonical positive trace $\tau:A\to\mathbb C$ with $\tau(ab)=\tau(ba)$ and $\tau(a^{*}a)>0$ for $a\ne0$; write $\tau$ as the matrix trace in the matrix instances and $2\,\mathrm{Sc}$ in the biquaternion instance.

**Definition.** A **state** is an element $\rho\in A^{+}$ with $\rho\ge0$ and $\tau(\rho)=1$. The set of states is written $\mathcal S(A)$.

**Proposition.** $\mathcal S(A)$ is a closed convex subset of the affine hyperplane $\{\tau(\rho)=1\}$ in $A^{+}$. It is compact when $A^{+}$ is finite-dimensional.

*Proof.* The cone $C_+$ is closed and convex; the trace condition is affine; the set is bounded because $\tau$ is a norm on the finite-dimensional space $A^{+}$ and $\rho\ge0$ gives $\lVert\rho\rVert\le\tau(\rho)=1$ up to a constant. $\square$

**Equivalent functional description.** For $\rho\in A^{+}$ define $\omega_\rho(a)=\tau(\rho a)$. Then $\omega_\rho$ is a positive linear functional: $\omega_\rho(a^{*}a)=\tau(\rho a^{*}a)\ge0$ since $\rho\ge0$; and $\omega_\rho(1)=\tau(\rho)=1$. Conversely, every positive linear functional $\omega$ on $A$ with $\omega(1)=1$ is of this form, because the pairing $(a,b)\mapsto\tau(ab)$ is non-degenerate on $A$ and $\tau$ is faithful. Thus states and normalised positive functionals are the same object.

## Purity and Extremal States

**Definition.** The **purity** of a state $\rho$ is $\tau(\rho^{2})$. A state is **pure** when it is an extreme point of $\mathcal S(A)$.

**Proposition.** A state $\rho$ is pure if and only if $\tau(\rho^{2})=1$; equivalently, if and only if $\rho$ is a minimal projection with $\tau(\rho)=1$.

*Proof.* Write the spectral resolution $\rho=\sum_k p_k e_k$ with $e_k$ orthogonal projections and $p_k\ge0$, $\sum_k p_k\,\tau(e_k)=1$. If $\rho$ is a single normalised minimal projection then $\rho^{2}=\rho$ and $\tau(\rho^{2})=1$. If two summands with positive coefficients occur, split the coefficient and obtain a nontrivial convex representation, so $\rho$ is not extremal and $\tau(\rho^{2})<1$. In each matrix block this is the rank-one criterion. $\square$

**Proposition (extremal decomposition).** Every state is a convex combination of normalised minimal projections.

*Proof.* Diagonalise $\rho$ block by block and normalise the spectral projections. $\square$

## The Matrix Case

For $A=M_n(\mathbb C)$ with $\tau=\operatorname{tr}$, the states are the density matrices: $\rho\ge0$, $\operatorname{tr}\rho=1$. A pure state is a rank-one projection $|\psi\rangle\langle\psi|$; a state of rank $r$ is a convex combination of at most $r$ pure states. The state space is the convex hull of the rank-one projections and its extreme points are exactly these projections. The maximally mixed state is $\rho=1/n$. More generally, in a block $M_{n_i}(\mathbb C)$ of a direct-sum algebra, a state restricts to a weighted density matrix $p_i\rho_i$ with $p_i\ge0$, $\sum_i p_i\,\operatorname{tr}(1_{n_i})=1$ when $\tau=\sum_i\operatorname{tr}_i$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal S(A)$ | the state set |
| $\rho,\sigma$ | states |
| $\tau$ | canonical positive trace |
| $\tau(\rho^{2})$ | purity |
| $e_k$ | spectral projections |

## Further Reading

- [States and Positive Functionals on an Involutive Algebra](states-and-positive-functionals-on-an-involutive-algebra.html). The functionals and the GNS construction.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). The cone and the order.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The instance $\mathbb B_\Psi$.
