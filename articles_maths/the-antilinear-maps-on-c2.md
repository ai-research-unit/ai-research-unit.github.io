# __The Antilinear Maps on $\mathbb{C}^{2}$__

## Introduction

This article treats the conjugate-linear maps $T:\mathbb C^{2}\to\mathbb C^{2}$: their matrix representation, the relation $TJ=-JT$, the composition rules, the antilinear involutions and their fixed subspaces, and the polar decomposition of an antilinear map. The space is *The Complex Two-Dimensional Space*; the structure $J$ is *The Complex Structure $J$ on $\mathbb{C}^{2}$*; the endomorphisms are *The Endomorphisms of $\mathbb{C}^{2}$*. The general theory is *Semilinear Maps* and *Antilinear Operators*.

**A map $T:\mathbb C^{2}\to\mathbb C^{2}$ is conjugate-linear when $T(Q+Q')=TQ+TQ'$ and $T(\lambda Q)=\bar\lambda TQ$; equivalently $T$ is real-linear and $TJ=-JT$. Every conjugate-linear map is uniquely $T=C\circ\tau$ with $C$ complex-linear and $\tau$ the coordinate conjugation.**

## Conjugate-Linear Maps and Their Matrices

**A conjugate-linear map is determined by the images of the basis; its matrix has the same shape as a linear matrix, but the scalar rule uses conjugates.**

**Definition.** A map $T:\mathbb C^{2}\to\mathbb C^{2}$ is **conjugate-linear** (antilinear) when it is additive over $\mathbb R$ and $T(\lambda Q)=\bar\lambda T(Q)$ for all $\lambda\in\mathbb C$. Its **matrix** in the standard basis is the matrix $A$ with columns $T(e_{1}),T(e_{2})$.

**Proposition.** Every conjugate-linear map has the form
$$
T(Q)=A\bar Q,
$$
with $A\in\mathsf M_{2}(\mathbb C)$; the map $A\mapsto(A\bar{\cdot})$ is a real-linear isomorphism from $\mathsf M_{2}(\mathbb C)$ onto the space of conjugate-linear maps, of real dimension $8$. A conjugate-linear map is invertible iff $\det A\neq0$, and then $T^{-1}(W)=\overline{A^{-1}W}$.

*Proof.* Write $Q=\sum Q_{j}e_{j}$; by conjugate-linearity $T(Q)=\sum \bar Q_{j}T(e_{j})$, which equals $A\bar Q$ with the columns of $A$ the vectors $T(e_{j})$. The formula is linear over $\mathbb R$ in $A$ and bijective, the space $\mathsf M_{2}(\mathbb C)$ has real dimension $8$, and the map is an $\mathbb R$-linear isomorphism. Invertibility is equivalent to $A$ invertible; solving $W=A\bar Q$ gives $\bar Q=A^{-1}W$, so $Q=\overline{A^{-1}W}$.

**Proposition (composition).** The composition of two conjugate-linear maps is complex-linear, and the composition of one conjugate-linear with one complex-linear is conjugate-linear; in matrix terms, writing $T_{A}(Q)=A\bar Q$, one has $T_{A}\circ T_{B}(Q)=A\overline{B\bar Q}=A\bar B Q$.

*Proof.* Substitute directly: $\overline{B\bar Q}=\bar B Q$.

## Involutions and Fixed Subspaces

**An antilinear involution is the map $Q\mapsto A\bar Q$ with $A\bar A=I$; its fixed space is a real form of $\mathbb C^{2}$.**

**Theorem.** Let $\sigma(Q)=A\bar Q$ be a conjugate-linear map with $\sigma^{2}=I$. Then $A\bar A=I$, and the fixed space $V=\operatorname{Fix}\sigma$ is a real subspace of real dimension $2$ such that $\mathbb C^{2}=V\oplus iV$; conversely every real form of $\mathbb C^{2}$ is the fixed space of a conjugate-linear involution.

*Proof.* $\sigma^{2}(Q)=A\overline{A\bar Q}=A\bar A Q$, so $\sigma^{2}=I$ iff $A\bar A=I$. If $\sigma(Q)=Q$, then $Q=A\bar Q$; the fixed space is the set of solutions of this real-linear equation. If $Q\in V\cap iV$, then $Q=\sigma Q=\sigma(iQ')=-i\sigma Q'=-iQ'=-Q$, so $Q=0$; hence $V\cap iV=0$ and dimensions give $\mathbb C^{2}=V\oplus iV$. Conversely, given a real form $V$, the decomposition $\mathbb C^{2}=V\oplus iV$ defines the conjugation with fixed space $V$.

**Example.** The coordinate conjugation $\tau(Q)=\bar Q$ corresponds to $A=I$; the map $\sigma(Q)=J\bar Q$ corresponds to $A=J$, and $J\bar J=J(-J)=I$, so it is also an involution.

## Summary

- A conjugate-linear map has the form $T(Q)=A\bar Q$ with $A\in\mathsf M_{2}(\mathbb C)$; the space of such maps has real dimension $8$, and $T$ is invertible iff $\det A\neq0$.
- Compositions: antilinear followed by antilinear is linear; antilinear composed with linear is antilinear.
- An antilinear involution has the form $Q\mapsto A\bar Q$ with $A\bar A=I$; its fixed space is a real form $V$ with $\mathbb C^{2}=V\oplus iV$, and every real form arises this way.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the carrier.
- [The Complex Structure $J$ on $\mathbb{C}^{2}$](the-complex-structure-j-on-c2.html), for $TJ=-JT$.
- [The Sesquilinear Forms on $\mathbb{C}^{2}$](the-sesquilinear-forms-on-c2.html), for the forms attached to antilinear maps.
- *Semilinear Maps*, for the general theory.
