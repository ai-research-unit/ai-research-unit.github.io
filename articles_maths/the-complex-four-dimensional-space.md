# __The Complex Four-Dimensional Space__

## Introduction

This article fixes the space on which the biquaternion algebra is built, before any product is defined. It is a complex vector space of dimension four, with a basis written $e_t,\vec e_x,\vec e_y,\vec e_z$, and one extra piece of data: the scalar imaginary $i$ is a scalar of the coefficient field. No multiplication of two elements is introduced here, and no table of products is printed.

The article reads the space, the generic element $\tilde Q$ and the three coordinate systems in which the element is written. The complex structure read over the real scalars is *The Complex Structure $J$*. The four conjugations and their group are *The Four Conjugations*. The products are the next category, *The Four Products (first approach)*; the first of them turns this space into the biquaternion algebra.

## The Space and Its Basis

**Definition.** The space is the complex vector space $\mathbb{C}^{4}$ with basis

$$
e_t,\qquad \vec e_x,\qquad \vec e_y,\qquad \vec e_z .
$$

**The generic element.** A generic element is a complex linear combination of the four basis vectors,

$$
\tilde Q = Q_t e_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z = \sum_{\mu\in\{t,x,y,z\}} Q_\mu e_\mu ,
\qquad Q_\mu = q_\mu + i q'_\mu \in \mathbb{C},
$$

with eight real numbers $q_\mu,q'_\mu$. The four coefficients are the complex coordinates.

**The dimensions.** The space has complex dimension $4$ and real dimension $8$. It is the space $\mathbb{C}^{4}$; the letters on the basis name four labels, and no relation among them is assumed.

**The central scalar.** The scalar imaginary $i$ is the imaginary unit of the coefficient field, $i^2=-1$. It is a scalar: it multiplies coefficients and never a basis vector. It occurs in no linear relation among the four basis elements.

**The scalar part and the vector part.** The element splits as $\tilde Q=Q_te_t+\vec Q$, with the **scalar part** $Q_te_t$ and the **vector part** $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The split is the coordinate split of the basis into its first vector and its last three. The subspace spanned by $e_t$ is the **scalar line**, and that spanned by $\vec e_x,\vec e_y,\vec e_z$ is the **vector subspace**.

**No product.** The space carries no multiplication yet. The product of two basis elements, the associativity, the unit and all the properties that depend on them belong to *The Plain Bilinear Product*.

## The General Element

A general element of the space is

$$
\tilde Q = \sum_{\mu\in\{t,x,y,z\}} Q_\mu e_\mu = Q_t e_t + \vec Q , \qquad Q_\mu = q_\mu + i q'_\mu \in \mathbb{C} ,
$$

the **scalar part** $Q_t e_t$ and the **vector part** $\vec Q = Q_x \vec e_x + Q_y \vec e_y + Q_z \vec e_z$. The scalar coefficient is $\mathrm{Sc}\,\tilde Q=Q_t$. The four complex coefficients are eight real ones, $q_\mu$ the coefficient of $e_\mu$ and $q'_\mu$ the coefficient of $ie_\mu$.

The element is also read as a pair of real quaternions, $\tilde Q = \tilde q + i \tilde q'$, with

$$
\tilde q = \sum_{\mu\in\{t,x,y,z\}} q_\mu e_\mu, \qquad \tilde q' = \sum_{\mu\in\{t,x,y,z\}} q'_\mu e_\mu ,
$$

both in the real quaternion subspace $\mathbb{B}_{H}$; no product is needed to form them.

## The Coordinate Systems

The same element is written in three coordinate systems.

**Real coordinates.** Splitting each complex coefficient as $Q_\mu = q_\mu + iq'_\mu$ with $q_\mu, q'_\mu \in \mathbb{R}$ gives a list of eight real numbers on the real basis:

$$
\tilde{Q} = q_te_t + q_x\vec e_x + q_y\vec e_y + q_z\vec e_z + q'_t(ie_t) + q'_x(i\vec e_x) + q'_y(i\vec e_y) + q'_z(i\vec e_z).
$$

**Complex coordinates.** Collecting the eight real numbers into four complex ones gives the developed form, four complex coordinates $(Q_t, Q_x, Q_y, Q_z)$ on the complex basis $\{e_t, \vec e_x, \vec e_y, \vec e_z\}$.

**Quaternionic coordinates.** Collecting them by the scalar imaginary instead gives

$$
\tilde{Q} = \tilde q + i\tilde q', \qquad \tilde q = \sum_{\mu\in\{t,x,y,z\}} q_\mu e_\mu, \qquad \tilde q' = \sum_{\mu\in\{t,x,y,z\}} q'_\mu e_\mu,
$$

a real quaternion plus $i$ times another real quaternion. The decomposition is unique, so in this view an element is a **pair of real quaternions**.

| coordinates | basis | count | scalars |
|---|---|---|---|
| real | $e_t, \vec e_x, \vec e_y, \vec e_z, ie_t, i\vec e_x, i\vec e_y, i\vec e_z$ | $8$ | $\mathbb{R}$ |
| complex | $e_t, \vec e_x, \vec e_y, \vec e_z$ | $4$ | $\mathbb{C}$ |
| quaternionic | $e_t, ie_t$ | $2$ | $\mathbb{H}$ |

The three rows count the same element against three scalar systems. The first row is the coordinate list of the real reading, developed in *The Complex Structure $J$*; the eight real coordinates and the four complex ones differ only in how the eight real numbers are gathered.

## The Scalar–Vector Split

The element splits as $\tilde Q=Q_te_t+\vec Q$, with $Q_t\in\mathbb{C}$ and $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The scalar part is carried by $e_t$, with scalar coefficient $\mathrm{Sc}\,\tilde Q=Q_t$, and the vector part is $\vec Q$; both the scalar and the vector part are $\mathbb{C}$-linear in $\tilde Q$. The two products of the vector parts, the complex bilinear inner product and the cross product, are part of the plain product and are defined in *The Plain Bilinear Product*.

## The Labels and the Two Free Choices

**The labels.** The letters $t,x,y,z$ are labels of four directions. The three letters $x,y,z$ name the three directions of a three-dimensional space, in the same way in which the quaternion algebra names them; the letter $t$ names the scalar direction.

**The two free choices.** The data above contain two signs that the construction must choose and that no equation fixes.

The first is the **cyclic order** of the three vector directions, $x\to y\to z\to x$ or its reverse. The cyclic order is an orientation of the vector subspace, and it is one bit: the two orders are exchanged by a transposition of two labels.

The second is the **sign of the scalar imaginary**, $i$ or $-i$. It is one bit: the two choices are exchanged by the coefficient conjugation of *The Four Conjugations*.

**The status of the two bits.** Both choices are absorbed and neither is a datum of the space. The sign of $i$ is absorbed by an automorphism, the coefficient conjugation, which sends $i$ to $-i$ and fixes the basis. The cyclic order is absorbed only by a reversal of order, an anti-automorphism once a product is present, and it enters the product table and not the space. Until a product is defined, only the sign of $i$ acts on the space, and it acts trivially on the basis.

**The names are labels, not a ranking.** No basis vector is a scalar. In particular $\vec e_z$ is a direction and not the imaginary unit of the coefficients: the only scalar imaginary is $i$.

## What the Space Does Not Contain

**No axis.** The three vector units enter the definition in the same way. No one of the three is distinguished; a permutation of the labels is an automorphism of the space as far as the space alone is concerned. The cyclic order is the only structure put on them, and it is a cyclic order of all three.

**No product, no table.** No two basis elements are multiplied, and no sixteen-entry table appears. The space is the underlying set; the algebra begins with the first product of the next category.

**No distinguished root of $-1$ among the vectors.** The scalar imaginary is the only declared element of square $-1$ fixed by name. The three vector units have no square yet; their squares are assigned by the product.

## Summary

- The space is $\mathbb{C}^{4}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with complex coordinates $Q_\mu=q_\mu+iq'_\mu$ and real dimension $8$.
- The scalar imaginary $i$ is central and scalar; the basis splits into the scalar line $\mathbb{C}e_t$ and the vector subspace $\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z$.
- The element $\tilde Q=Q_te_t+\vec Q$ is also a pair of real quaternions, $\tilde Q=\tilde q+i\tilde q'$, and is written in the real, complex and quaternionic coordinate systems.
- The data contain two free bits, the cyclic order of the three vector labels and the sign of $i$, and neither is a datum of the space beyond the labels.
- No product is defined and no table is printed.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}^{4}$ | the complex four-dimensional space |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the basis; four labels, no product assumed |
| $\tilde Q=Q_te_t+\vec Q$ | the generic element, its scalar part and vector part |
| $Q_\mu=q_\mu+iq'_\mu$ | a complex coefficient and its two real parts |
| $\tilde q,\tilde q'$ | the two real quaternions of $\tilde Q=\tilde q+i\tilde q'$ |
| $i$ | the scalar imaginary, $i^{2}=-1$, central and scalar |
| scalar line, vector subspace | $\mathbb{C}e_t$ and $\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z$ |

The marks and their case rules are those of *Algebra and Element Conventions*.

## Further Reading

- [The Complex Structure $J$](the-complex-structure-j.html), for the complex action read over the real scalars.
- [The Four Conjugations](the-four-conjugations.html), for the four linear involutions of the space and their group.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the product that makes this space the biquaternion algebra.
