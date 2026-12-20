# __The Complex Four-Dimensional Space of the Biquaternion Carrier__

## Introduction

The **biquaternion carrier** is the complex vector space underlying the biquaternion algebra. It is the space $\mathbb{C}^{4}$ with the four basis vectors $e_t,\vec e_x,\vec e_y,\vec e_z$ and the central scalar imaginary $i$. This article fixes the carrier before any multiplication is introduced: its basis, its complex and real dimensions, its generic element, the scalar–vector split, and its reading as a complex vector space isomorphic to $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$.

The article is the first of the Biquaternions carrier articles. The fuller linear-algebra treatment of the same space is *The Complex Four-Dimensional Space* in the $\mathbb{C}^{4}$ category; the present article keeps the biquaternion basis and vocabulary and states the results used later by the product articles. The complex structure is *The Complex Structure $J$ of the Biquaternion Carrier*; the four maps are *The Four Conjugations of the Biquaternion Carrier*.

Throughout, a compact sum over $\mu\in\{t,x,y,z\}$ uses $e_\mu$ as shorthand for the unit along $\mu$: $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$. In arrowed displays the scalar unit is written $e_t$ and the three vector units are written $\vec e_x,\vec e_y,\vec e_z$. The C4 articles write the same vectors without arrows.

**No product is defined in this article.** The carrier carries no multiplication, no multiplication table, no distinguished vector square root of $-1$, and no algebraic centre.

## The Carrier and Its Basis

**Definition.** The **biquaternion carrier** is the complex vector space $\mathbb{C}^{4}$ with basis
$$
e_t,\qquad \vec e_x,\qquad \vec e_y,\qquad \vec e_z .
$$

**The labels.** The letters $t,x,y,z$ are labels of four directions. The letter $t$ names the scalar direction; $x,y,z$ name the three vector directions. The basis vectors are independent over $\mathbb{C}$ and no relation among them is assumed.

**Dimensions.** The carrier has complex dimension $4$ and real dimension $8$. Complex scalars are written $\lambda=a+ib$ with $a,b\in\mathbb{R}$.

**The central scalar.** The scalar imaginary $i$ is the imaginary unit of the coefficient field, $i^{2}=-1$. It is a scalar: it multiplies coefficients and never a basis vector. It occurs in no linear relation among the four basis vectors. The symbol $i$ is not the same as any vector direction.

**A note on $B$.** In the biquaternion conventions the letter $B$ is reserved for the complex modulus of the vector part and for the discriminant; in this carrier article the standard bilinear form is written $B_{\mathrm{std}}$ when it is introduced.

## The General Element

**Definition.** A **generic element** of the carrier is
$$
\tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z
=\sum_{\mu\in\{t,x,y,z\}}Q_\mu e_\mu,
\qquad Q_\mu=q_\mu+iq'_\mu\in\mathbb{C},
$$
with eight real numbers $q_\mu,q'_\mu$. The four complex numbers $Q_\mu$ are the **complex coordinates** of $\tilde Q$.

**The scalar part and the vector part.** The element splits as
$$
\tilde Q=Q_t e_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z .
$$
The **scalar part** is $Q_t e_t$, with scalar coefficient $\operatorname{Sc}\tilde Q=Q_t$; the **vector part** is $\vec Q$. The subspace spanned by $e_t$ is the **scalar line**; the subspace spanned by $\vec e_x,\vec e_y,\vec e_z$ is the **vector subspace**. Both are complex subspaces of complex dimensions $1$ and $3$.

**The pair of real quaternions.** Writing $Q_\mu=q_\mu+iq'_\mu$ collects the eight real numbers into two real quaternions:
$$
\tilde Q=\tilde q+i\tilde q',
\qquad
\tilde q=\sum_\mu q_\mu e_\mu,\qquad
\tilde q'=\sum_\mu q'_\mu e_\mu .
$$
No product is needed to form the pair $(\tilde q,\tilde q')$.

## The Coordinate Systems

The same element is written in three coordinate systems.

| coordinates | basis | count | scalars |
|---|---|---|---|
| real | $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$ | $8$ | $\mathbb{R}$ |
| complex | $e_t,\vec e_x,\vec e_y,\vec e_z$ | $4$ | $\mathbb{C}$ |
| quaternionic | $e_t,ie_t$ | $2$ | $\mathbb{H}$ |

The **real coordinates** are the eight numbers $q_\mu,q'_\mu$ on the real basis $e_\mu,ie_\mu$. The **complex coordinates** are the four numbers $Q_\mu$ on the complex basis $e_t,\vec e_x,\vec e_y,\vec e_z$. The **quaternionic reading** is the pair $\tilde Q=\tilde q+i\tilde q'$. The three rows count the same element against three scalar systems. The passage between the complex and real coordinates is the realification treated in *The Realification of the Biquaternion Carrier*.

## The Vector-Space Identification with $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$

**Proposition.** As a complex vector space, the carrier is identified with $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ by
$$
e_t\longmapsto 1\otimes 1,\qquad
\vec e_k\longmapsto 1\otimes\vec e_k\quad(k\in\{x,y,z\}),
$$
and complex-linear extension. Equivalently, the underlying real space is isomorphic to the real tensor product of the complex field and the real quaternion space.

*Proof.* The real quaternion algebra $\mathbb{H}$ has real basis $1,\vec e_x,\vec e_y,\vec e_z$, so $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ has complex basis $1\otimes 1$, $1\otimes\vec e_x$, $1\otimes\vec e_y$, $1\otimes\vec e_z$. Sending these four basis vectors to the four basis vectors of the carrier is a complex-linear bijection.

**The qualification.** This is an identification **of vector spaces**. The tensor product $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ also carries an algebra structure, but that structure is not used in this article: the carrier has no product until *The Plain Bilinear Product*.

## The Labels and the Two Free Choices

**The labels are labels.** No basis vector is the scalar imaginary: $i$ is the only scalar imaginary of the carrier. In particular $\vec e_z$ is a direction and not a root of $-1$ chosen as the coefficient imaginary.

**The cyclic order.** The three vector directions carry the cyclic order $x\to y\to z\to x$ or its reverse. The cyclic order is an orientation bit of the vector subspace; it enters the multiplication tables once a product is introduced.

**The sign of $i$.** The data contain the choice $i$ or $-i$; the two choices are exchanged by coefficient conjugation, treated in *The Four Conjugations of the Biquaternion Carrier*.

## What the Carrier Does Not Contain

**No product and no table.** No two basis vectors are multiplied in this article, and no sixteen-entry table is printed.

**No distinguished vector root of $-1$.** The vector units have no square yet; their squares are assigned by the product.

**No algebraic centre.** The scalar line $\mathbb{C}e_t$ is the scalar line of the coordinate split. The word *centre* as an algebra notion belongs to the later article that introduces the product.

**No conjugation as an algebra operation.** The maps of the carrier are defined in *The Four Conjugations of the Biquaternion Carrier*; they act on the carrier before any product is used.

## Summary

- The biquaternion carrier is $\mathbb{C}^{4}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, complex dimension $4$ and real dimension $8$.
- A generic element is $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu=q_\mu+iq'_\mu$; it splits as $\tilde Q=Q_t e_t+\vec Q$.
- The element is read in complex, real and quaternionic coordinates; the quaternionic reading is the pair of real quaternions $\tilde Q=\tilde q+i\tilde q'$.
- As a complex vector space the carrier is identified with $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$; the identification is of vector spaces only.
- No product, multiplication table, distinguished vector square root of $-1$, or algebraic centre is assumed.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}^{4}$ | the biquaternion carrier |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the biquaternion basis; $e_\mu$ is shorthand in compact sums |
| $\tilde Q=Q_t e_t+\vec Q$ | the generic element, its scalar part and vector part |
| $Q_\mu=q_\mu+iq'_\mu$ | a complex coefficient and its two real parts |
| $\tilde q,\tilde q'$ | the two real quaternions of $\tilde Q=\tilde q+i\tilde q'$ |
| $i$ | the scalar imaginary, $i^{2}=-1$, central and scalar |
| scalar line, vector subspace | $\mathbb{C}e_t$ and $\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z$ |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the fuller C4 treatment.
- [The Complex Structure $J$ of the Biquaternion Carrier](the-complex-structure-j-of-the-biquaternion-carrier.html), for $J$ and the real reading.
- [The Coordinate Systems of a Biquaternion Element](the-coordinate-systems-of-a-biquaternion-element.html), for the three coordinate systems.
- [The Complex Four-Dimensional Space: Results Used in the Biquaternion Algebra](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html), for the summary of the category.
