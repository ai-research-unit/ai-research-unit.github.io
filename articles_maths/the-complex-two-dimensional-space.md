# __The Complex Two-Dimensional Space__

## Introduction

This article treats the complex vector space $\mathbb C^{2}$ as a space: its standard basis, the generic element, its two scalar structures ($\mathbb C$ and $\mathbb R$), the dimensions $2$ over $\mathbb C$ and $4$ over $\mathbb R$, the coordinate conjugation, and the absence of a product of two elements. It is the carrier of the category and the source of the vocabulary used by every other C2 article. The product-free space is the carrier of the algebras *Duo-Complex Numbers* (the nonunital noncommutative duo-complex algebra with basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$) and *Reduced Biquaternions* (the commutative reduced biquaternion algebra); the space of dimension three is *The Complex Three-Dimensional Space*; the general theory is *Complex Vector Spaces*.

**$\mathbb C^{2}$ is a complex vector space of complex dimension $2$ and real dimension $4$; it has a standard basis of two vectors and an involution conjugate-linear over $\mathbb C$; there is no bilinear product $\mathbb C^{2}\times\mathbb C^{2}\to\mathbb C^{2}$ under consideration in this category.**

## The Space, Its Basis and Coordinates

**The space has the standard basis $e_{1},e_{2}$ and every element has two complex or four real coordinates.**

**Definition.** The **complex two-dimensional space** is
$$
\mathbb C^{2}=\{(Q_{1},Q_{2}):Q_{1},Q_{2}\in\mathbb C\},
$$
with componentwise addition and scalar multiplication. The **standard basis** is $e_{1}=(1,0)$, $e_{2}=(0,1)$, and the **generic element** is $Q=Q_{1}e_{1}+Q_{2}e_{2}$.

**Proposition (dimensions and real coordinates).** $\dim_{\mathbb C}\mathbb C^{2}=2$ and $\dim_{\mathbb R}\mathbb C^{2}=4$; the multiplication by $i$ is the real-linear map $J(Q)=iQ$. Writing $Q_{j}=x_{j}+iy_{j}$ with $x_{j},y_{j}\in\mathbb R$ gives the real coordinates $(x_{1},y_{1},x_{2},y_{2})$, and $\mathbb C^{2}\cong\mathbb R^{4}$ as a real vector space.

*Proof.* The basis $e_{1},e_{2}$ has two elements over $\mathbb C$; as a real space the basis $e_{1},ie_{1},e_{2},ie_{2}$ has four elements. The coordinates $x_{j},y_{j}$ are the coefficients in this real basis.

**Definition (coordinate conjugation).** The map $\tau(Q)=(\bar Q_{1},\bar Q_{2})$ is conjugate-linear over $\mathbb C$ and involutive: $\tau^{2}=I$, $\tau(Q+Q')=\tau Q+\tau Q'$, and $\tau(\lambda Q)=\bar\lambda\,\tau Q$. The **real form** is $\mathbb R^{2}=\operatorname{Fix}\tau$.

## The Two Scalar Structures and Absence of a Product

**The scalar field acts on the left by complex multiplication; over $\mathbb R$ the same space is $\mathbb R^{4}$.**

**Proposition.** The scalar structures are the field $\mathbb C$ acting by $\lambda\cdot Q=(\lambda Q_{1},\lambda Q_{2})$, which is the given complex vector space structure, and the field $\mathbb R$ acting by restriction, which gives the real vector space $\mathbb R^{4}$. The multiplication by $i$ is a real-linear operator with $J^{2}=-I$; the complex scalar multiplication is recovered from $J$ and the real scalar multiplication.

*Proof.* Associativity and distributivity are componentwise; $J^{2}(Q)=i^{2}Q=-Q$; the identity $\lambda Q=\operatorname{Re}(\lambda)Q+\operatorname{Im}(\lambda)JQ$ recovers complex scalars from real ones and $J$.

**Remark (no product).** No bilinear multiplication $\mathbb C^{2}\times\mathbb C^{2}\to\mathbb C^{2}$ is part of the structure of this category. The products of two elements of a four-real-dimensional vector space are treated in *Duo-Complex Numbers* (the Peirce-carrier algebra on this carrier, with basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$), *Split-Quaternions*, and *Quaternions*; the product-free space is the source of the vocabulary those algebras use.

## Summary

- $\mathbb C^{2}$ has complex dimension $2$ and real dimension $4$, with standard basis $e_{1},e_{2}$ and real coordinates $(x_{1},y_{1},x_{2},y_{2})$.
- The coordinate conjugation $\tau$ is conjugate-linear and involutive, with real form $\mathbb R^{2}$.
- Multiplication by $i$ is the real operator $J$ with $J^{2}=-I$, and it recovers the complex scalar structure from the real one; there is no product on the space in this category.

## Further Reading

- [The Complex Structure $J$ on $\mathbb{C}^{2}$](the-complex-structure-j-on-c2.html), for the operator and the real reading.
- [The Subspaces of $\mathbb{C}^{2}$](the-subspaces-of-c2.html), for the linear subspaces.
- [The Realification of $\mathbb{C}^{2}$](the-realification-of-c2.html), for the real picture.
- [The Three Canonical Forms on $\mathbb{C}^{2}$](the-three-canonical-forms-on-c2.html), for the Hermitian form $H$, the symmetric form $B$ and the alternating form $\omega$ on the space.
- [Duo-Complex Numbers](duo-complex-numbers.html), for the nonunital algebra on this carrier with basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$.
- *Complex Vector Spaces*, for the general theory.
