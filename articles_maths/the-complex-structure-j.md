# __The Complex Structure $J$__

## Introduction

The space of *The Complex Four-Dimensional Space* is a complex vector space, and this article records what its complex scalars do when the same set is read over the real numbers. The operator $J$ is multiplication by the scalar imaginary $i$,

$$
J(\tilde Q)=i\tilde Q ,
$$

and it is the piece of data that carries the complex scalars. No product is used. The element and its coordinate systems are in *The Complex Four-Dimensional Space*; the maps that commute or anticommute with $J$ are the linear and antilinear maps classified by the four conjugations of *The Four Conjugations*.

## The Operator $J$

**Definition.** For every element $\tilde Q$ of the space, $J(\tilde Q)=i\tilde Q$.

**Proposition (properties).** The map $J$ is $\mathbb{C}$-linear and $\mathbb{R}$-linear, satisfies $J^{2}=-I$, and is multiplication by the scalar imaginary $i$.

*Proof.* The map is multiplication by the scalar $i$, so it commutes with every complex scalar: $J(\lambda\tilde Q)=i\lambda\tilde Q=\lambda i\tilde Q=\lambda J(\tilde Q)$. Hence it is $\mathbb{C}$-linear, and in particular $\mathbb{R}$-linear, and $J^{2}(\tilde Q)=i^{2}\tilde Q=-\tilde Q$.

**In the complex coordinates.** $J$ multiplies each complex coefficient by $i$:

$$
J(Q_t,Q_x,Q_y,Q_z)=(iQ_t,iQ_x,iQ_y,iQ_z).
$$

**In the eight real coordinates.** Writing $Q_\mu=q_\mu+iq'_\mu$, the operator acts on each pair by

$$
J:(q_\mu,q'_\mu)\longmapsto(-q'_\mu,q_\mu).
$$

In the real basis $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$, the matrix of $J$ is block diagonal with four copies of the rotation block $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.

**The complex structure.** An operator with $J^{2}=-I$ is a complex structure on the real space. The space carries the one $J$ defined by its scalar imaginary, and the complex scalars are recovered from it, $\lambda=q+iq'$ acting as $qI+q'J$.

## Linear and Antilinear Maps

**Definition.** Let $T$ be an $\mathbb{R}$-linear endomorphism of the space. It is **$\mathbb{C}$-linear** if $T(\lambda\tilde Q)=\lambda T(\tilde Q)$ for all $\lambda\in\mathbb{C}$ and $\tilde Q$, and **$\mathbb{C}$-antilinear** if $T(\lambda\tilde Q)=\bar\lambda T(\tilde Q)$.

**Theorem (commutation with $J$).** An $\mathbb{R}$-linear $T$ is $\mathbb{C}$-linear if and only if $TJ=JT$, and $\mathbb{C}$-antilinear if and only if $TJ=-JT$.

*Proof.* An $\mathbb{R}$-linear $T$ is $\mathbb{C}$-linear exactly when $T(i\tilde Q)=iT(\tilde Q)$ for every $\tilde Q$, which is $TJ=JT$. It is antilinear exactly when $T(i\tilde Q)=-iT(\tilde Q)$, which is $TJ=-JT$, since the two sides agree on the real scalars already.

**The two spaces of maps.** The $\mathbb{C}$-linear endomorphisms form the complex algebra $\mathrm{End}_{\mathbb{C}}(\mathbb{C}^{4})\cong\mathsf{M}_{4}(\mathbb{C})$, of real dimension $32$. The $\mathbb{C}$-antilinear maps form the complementary real subspace: every antilinear $T$ is $T=A\circ\bar{\cdot}$ with $A$ complex-linear and $\bar{\cdot}$ the coefficient conjugation, and the sum of the two spaces is the whole of $\mathrm{End}_{\mathbb{R}}(\mathbb{C}^{4})$, of real dimension $64$. **The operator $J$ is complex-linear, so the formula $T=SJ$ with $S$ complex-linear gives complex-linear maps and not antilinear ones.**

**Decomposition.** Let $T$ be any $\mathbb{R}$-linear endomorphism. Put

$$
T_{+}=\tfrac12(T-JTJ),\qquad T_{-}=\tfrac12(T+JTJ).
$$

Then $T=T_{+}+T_{-}$, $T_{+}$ commutes with $J$ and $T_{-}$ anticommutes with it, so $T_{+}$ is $\mathbb{C}$-linear and $T_{-}$ is $\mathbb{C}$-antilinear. The decomposition is unique, since a map that is both is zero.

## The Real Reading

The space read over the real numbers is $\mathbb{R}^{8}$, with the real basis $e_t,\vec e_x,\vec e_y,\vec e_z,ie_t,i\vec e_x,i\vec e_y,i\vec e_z$ and the eight real coordinates $q_\mu,q'_\mu$. In this reading:

- the complex scalar multiplication is not part of the data; the scalars are $\mathbb{R}$;
- the operator $J$ is part of the data, a real-linear operator with $J^{2}=-I$;
- $\mathbb{C}$-linear maps are the real maps that commute with $J$, and $\mathbb{C}$-antilinear maps are those that anticommute with it, by the theorem above.

The real reading and the complex reading carry the same elements and the same additive group; only the scalar system and the role of $J$ differ. A statement written with complex coordinates is stated over $\mathbb{R}$ with $J$ carried alongside.

## Real Forms and Fields of Definition

**The real form.** The real subspace $V_{\mathbb{R}}=\{\sum_\mu q_\mu e_\mu: q_\mu\in\mathbb{R}\}$ has real dimension four and complexification the whole space. The space is the complexification of the real span of the four basis vectors; the span is not a subspace over $\mathbb{C}$ and contains no $ie_\mu$ for $e_\mu$ in it.

**Coefficient conjugation.** The map $\bar{\cdot}$ sending $Q_\mu=q_\mu+iq'_\mu$ to $q_\mu-iq'_\mu$ fixes the basis vectors and flips the sign of $i$: it is the antilinear involution whose fixed set is the real span, and it is the first of the four conjugations of *The Four Conjugations*.

**Real forms of an operator.** A complex-linear operator $T$ is defined over $\mathbb{R}$ when it commutes with $\bar{\cdot}$; it then has real entries on the four real coordinates $q_\mu$. An antilinear operator is written over $\mathbb{R}$ against the same involution.

## Summary

- $J(\tilde Q)=i\tilde Q$ is $\mathbb{C}$-linear and $\mathbb{R}$-linear, and satisfies $J^{2}=-I$.
- An $\mathbb{R}$-linear map is $\mathbb{C}$-linear if and only if it commutes with $J$, and conjugate-linear if and only if it anticommutes with $J$.
- Read over $\mathbb{R}$, the space has eight real coordinates and carries $J$ as part of its data; read over $\mathbb{C}$, it has four complex coordinates and $J$ is the scalar multiplication by $i$.
- The real span of the four basis vectors is a real form of the space, the fixed set of the coefficient conjugation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $J(\tilde Q)=i\tilde Q$ | the complex structure, multiplication by the scalar imaginary |
| $TJ=JT$ | the condition for an $\mathbb{R}$-linear $T$ to be $\mathbb{C}$-linear |
| $TJ=-JT$ | the condition for $T$ to be $\mathbb{C}$-antilinear |
| $T_{\pm}=\tfrac12(T\mp JTJ)$ | the linear and antilinear parts of a real-linear map |
| $\bar{\cdot}$ | the coefficient conjugation, $Q_\mu\mapsto\bar Q_\mu$ |

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space, the basis and the element with its eight real coordinates.
- [The Four Conjugations](the-four-conjugations.html), for the four involutions and the linear or antilinear class of each.
