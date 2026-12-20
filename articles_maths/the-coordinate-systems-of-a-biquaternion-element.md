# __The Coordinate Systems of a Biquaternion Element__

## Introduction

A biquaternion element has one coordinate list in the complex reading, one in the real reading, and one in the quaternionic reading. This article sets the three systems side by side and states how the eight real numbers are gathered into four complex numbers or into two real quaternions. It also fixes the four labels $t,x,y,z$ and the two free bits carried by the labels and the scalar imaginary.

The carrier is *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the operator $J$ and the realification are *The Complex Structure $J$ of the Biquaternion Carrier* and *The Realification of the Biquaternion Carrier*; the conjugations are *The Four Conjugations of the Biquaternion Carrier*. No product is used.

In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

## The General Element

**Definition.** A general element is
$$
\tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z
=\sum_\mu Q_\mu e_\mu,\qquad Q_\mu=q_\mu+iq'_\mu\in\mathbb{C},
$$
with eight real numbers $q_\mu,q'_\mu$.

The **scalar part** is $Q_t e_t$, with $\operatorname{Sc}\tilde Q=Q_t$; the **vector part** is $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The element is also written as a pair of real quaternions:
$$
\tilde Q=\tilde q+i\tilde q',\qquad
\tilde q=\sum_\mu q_\mu e_\mu,\qquad
\tilde q'=\sum_\mu q'_\mu e_\mu .
$$
The decomposition into the pair is unique, because the four basis vectors are independent over $\mathbb{C}$ and the real and imaginary parts of each complex coefficient are unique.

## The Three Coordinate Systems

**Real coordinates.** On the real basis
$$
e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z
$$
(that is, $e_\mu,ie_\mu$ for $\mu=t,x,y,z$), the coordinates are the eight real numbers $q_\mu,q'_\mu$:
$$
\tilde Q=\sum_\mu\bigl(q_\mu e_\mu+q'_\mu\,ie_\mu\bigr).
$$

**Complex coordinates.** Collecting the eight real numbers into four complex numbers gives the coordinates $(Q_t,Q_x,Q_y,Q_z)$ on the complex basis $e_t,\vec e_x,\vec e_y,\vec e_z$:
$$
\tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z .
$$

**Quaternionic coordinates.** Collecting by the scalar imaginary gives
$$
\tilde Q=\tilde q+i\tilde q',\qquad \tilde q,\tilde q'\in\mathbb{B}_{H},
$$
where $\mathbb{B}_{H}$ is the real span of $e_t,\vec e_x,\vec e_y,\vec e_z$ over $\mathbb{R}$. In this view an element is a pair of real quaternions.

**The table.**

| coordinates | basis | count | scalars |
|---|---|---|---|
| real | $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$ | $8$ | $\mathbb{R}$ |
| complex | $e_t,\vec e_x,\vec e_y,\vec e_z$ | $4$ | $\mathbb{C}$ |
| quaternionic | $e_t,ie_t$ | $2$ | $\mathbb{H}$ |

The three rows count the same element against three scalar systems; they do not define new elements.

## The Labels and the Two Free Choices

**The labels.** The letters $t,x,y,z$ name four directions. The letter $t$ names the scalar direction; $x,y,z$ name the three vector directions. The three vector directions are on the same footing: no one of them is distinguished by a product or by a square, since no product is defined in this article. The name $e_t$ is a basis vector, not a scalar imaginary; the only scalar imaginary is $i$.

**The cyclic order.** The three vector directions carry the cyclic order $x\to y\to z\to x$ or its reverse. The cyclic order is one bit of orientation; it is exchanged by a transposition of two labels and enters the product table once a product is introduced.

**The sign of $i$.** The choice of $i$ rather than $-i$ is a second bit. The two choices are exchanged by the coefficient conjugation $\bar{\cdot}$ of *The Four Conjugations of the Biquaternion Carrier*.

**The status of the two bits.** Neither bit changes the coordinate count. The sign of $i$ is absorbed by coefficient conjugation, which fixes the basis and sends $i$ to $-i$. The cyclic order is absorbed only by a reversal of order once a product is present, and it does not act on the carrier alone.

## The Scalar–Vector Split in Coordinates

The split $\tilde Q=Q_te_t+\vec Q$ is the coordinate split of the basis into its first basis vector and its last three. In the three systems:

| system | scalar part | vector part |
|---|---|---|
| real | $q_t e_t+q'_t(ie_t)$ | $\sum_{k} (q_k\vec e_k+q'_k i\vec e_k)$ |
| complex | $Q_t e_t$ | $Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ |
| quaternionic | scalar part of $\tilde q+i\tilde q'$ | vector part of $\tilde q+i\tilde q'$ |

The split is linear over $\mathbb{C}$ in the complex reading and over $\mathbb{R}$ in the real reading; it is not an algebra split in this article because no product is defined.

## Summary

- A biquaternion element is written as four complex coordinates, eight real coordinates, or a pair of real quaternions.
- The three coordinate readings are the same element against $\mathbb{C}$, $\mathbb{R}$ and $\mathbb{H}$.
- The scalar part is carried by $e_t$; the vector part is carried by $\vec e_x,\vec e_y,\vec e_z$.
- The labels carry a cyclic orientation and the scalar imaginary carries a sign; both are free bits absorbed before a product is used.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Q_\mu=q_\mu+iq'_\mu$ | the complex coefficient |
| $q_\mu,q'_\mu$ | the eight real coordinates |
| $\tilde q,\tilde q'$ | the two real quaternions in $\tilde Q=\tilde q+i\tilde q'$ |
| $\mathbb{B}_{H}$ | the real span of $e_t,\vec e_x,\vec e_y,\vec e_z$ |
| $(t,x,y,z)$ | the four direction labels |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier and basis.
- [The Realification of the Biquaternion Carrier](the-realification-of-the-biquaternion-carrier.html), for the eight real coordinates and the forms.
- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the C4 coordinate systems.
