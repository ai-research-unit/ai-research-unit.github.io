# __The Complex Three-Dimensional Space__

## Introduction

This article fixes the complex vector space $\mathbb{C}^{3}$ before any further structure is placed on it. The space has complex dimension three and real dimension six, with a standard basis and a scalar imaginary $i$ that multiplies coefficients. No multiplication of two elements is introduced here, and no algebra structure is assumed.

The space is the carrier of the $\mathbb{C}^{3}$ space category. The operator $J$ and the linear–antilinear classification are *The Complex Structure $J$ on $\mathbb{C}^{3}$*; the subspaces are *The Subspaces of $\mathbb{C}^{3}$*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*. The matrix algebra $M_3(\mathbb{C})$ acts on this space; it is a separate category, cited and not developed here.

## The Space and Its Basis

**Definition.** The space is the complex vector space
$$
\mathbb{C}^{3}=\{(Q_1,Q_2,Q_3):Q_1,Q_2,Q_3\in\mathbb{C}\}
$$
with the standard complex basis
$$
e_x=(1,0,0),\qquad e_y=(0,1,0),\qquad e_z=(0,0,1).
$$

**The generic element.** A generic element is
$$
Q=Q_1e_x+Q_2e_y+Q_3e_z,\qquad Q_j=q_j+iq'_j\in\mathbb{C},
$$
with six real numbers $q_j,q'_j$. The three complex numbers $Q_1,Q_2,Q_3$ are the complex coordinates of $Q$. When indices $i,j\in\{1,2,3\}$ occur, $e_i$ denotes the $i$-th member of the ordered basis $(e_x,e_y,e_z)$.

**The dimensions.** The space has complex dimension $3$ and real dimension $6$. Indeed, the three basis vectors are independent over $\mathbb{C}$, and each complex coordinate splits into two real coordinates, so the real basis has six vectors.

**The central scalar.** The scalar imaginary $i$ belongs to the coefficient field, $i^2=-1$. It acts on coefficients and not on basis vectors, and it occurs in no complex-linear relation among $e_x,e_y,e_z$.

**No product.** The space carries no multiplication of two elements. The product of two elements of $\mathbb{C}^{3}$ is never formed in this category. When a product is needed, the carrier is used by an algebra category: the matrix algebra $M_3(\mathbb{C})$ acts on $\mathbb{C}^{3}$ as its defining module, and the algebra owns the product.

## The Two Scalar Structures

**The same set is a complex vector space and, by restriction of scalars, a real vector space.**

**Proposition (the two readings).** The set $\mathbb{C}^{3}$ has the complex scalar multiplication $(Q_1,Q_2,Q_3)\mapsto(\lambda Q_1,\lambda Q_2,\lambda Q_3)$ for $\lambda\in\mathbb{C}$ and, by restricting $\lambda$ to $\mathbb{R}$, the structure of a real vector space of dimension $6$.

*Proof.* The complex vector-space axioms are coordinatewise. Restricting the scalar multiplication to the subfield $\mathbb{R}\subset\mathbb{C}$ keeps the abelian group and produces a real vector space. Its dimension is twice the complex dimension: the complex basis $e_x,e_y,e_z$ gives the real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$, which spans over $\mathbb{R}$ and is independent over $\mathbb{R}$ because a real relation separates into its real and imaginary parts.

| Structure | Field | Dimension | Basis | Endomorphisms |
|---|---|---|---|---|
| complex | $\mathbb{C}$ | $3$ | $e_x,e_y,e_z$ | $\mathsf{M}_3(\mathbb{C})$, real dimension $18$ |
| real | $\mathbb{R}$ | $6$ | $e_x,ie_x,e_y,ie_y,e_z,ie_z$ | $\mathsf{M}_6(\mathbb{R})$, real dimension $36$ |

**Remark (the real reading loses $J$).** The passage from the complex to the real reading forgets the multiplication by $i$. The forgotten datum is recovered by the real-linear operator $J$ with $J^2=-I$; the real space $\mathbb{R}^{6}$ carries many such operators, and a choice of one is equivalent to a complex structure. See *The Complex Structure $J$ on $\mathbb{C}^{3}$* and *The Realification of $\mathbb{C}^{3}$*.

## The Coordinate Systems

**Complex coordinates.** The point $Q$ is written
$$
Q=Q_1e_x+Q_2e_y+Q_3e_z,\qquad Q_j=q_j+iq'_j,
$$
with six real parameters $q_j,q'_j$.

**Real coordinates.** The same point is
$$
Q=q_1e_x+q'_1(ie_x)+q_2e_y+q'_2(ie_y)+q_3e_z+q'_3(ie_z),
$$
in the real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$. The two bases are not alternatives of the same kind: the complex basis has three elements and the real basis has six, and the complex basis is a basis only over $\mathbb{C}$.

**Coordinate conjugation.** The map $\bar{\cdot}$ sending $Q_j\mapsto\overline{Q_j}$ fixes the basis vectors and sends $i$ to $-i$. It is conjugate-linear and involutive, and its fixed set is the real span $\{q_1e_x+q_2e_y+q_3e_z:q_j\in\mathbb{R}\}$ of the three basis vectors. It is the canonical conjugate-linear involution of the space.

## Summary

- $\mathbb{C}^{3}$ has complex dimension $3$ and real dimension $6$.
- The standard basis is $e_x,e_y,e_z$ over $\mathbb{C}$ and $e_x,ie_x,e_y,ie_y,e_z,ie_z$ over $\mathbb{R}$.
- The scalar imaginary $i$ is a scalar of the coefficient field; no product of two elements of the space is defined.
- The coordinate conjugation fixes the basis and sends $i$ to $-i$; its fixed set is the real form of the space.

## Summary of Notation

| symbol | meaning |
|---|---|
| $e_x,e_y,e_z$ | the standard complex basis of $\mathbb{C}^{3}$ |
| $Q=Q_1e_x+Q_2e_y+Q_3e_z$ | the generic element |
| $Q_j=q_j+iq'_j$ | the complex coordinates and their real and imaginary parts |
| $J(Q)=iQ$ | the complex structure read over $\mathbb{R}$ |
| $\bar{\cdot}$ | the coordinate conjugation |

## Further Reading

- [The Complex Structure $J$ on $\mathbb{C}^{3}$](the-complex-structure-j-on-c3.html), for the operator $J$ and the linear–antilinear classification.
- [The Realification of $\mathbb{C}^{3}$](the-realification-of-c3.html), for the real reading of the space.
- [The Subspaces of $\mathbb{C}^{3}$](the-subspaces-of-c3.html), for the lattice of subspaces.
