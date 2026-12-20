# __The Complex Structure $J$ on $\mathbb{C}^{3}$__

## Introduction

The space $\mathbb{C}^{3}$ is a complex vector space, and this article records what its complex scalars do when the same set is read over the real numbers. The operator
$$
J(Q)=iQ
$$
is multiplication by the scalar imaginary $i$. It is the datum that carries the complex scalars, and it satisfies $J^2=-I$. No product of two elements is used.

The space is *The Complex Three-Dimensional Space*; the linear and antilinear maps classified by $J$ are *The Antilinear Maps on $\mathbb{C}^{3}$* and *The Endomorphisms of $\mathbb{C}^{3}$*; the real reading is *The Realification of $\mathbb{C}^{3}$*.

## The Operator $J$

**Definition.** For every $Q\in\mathbb{C}^{3}$, $J(Q)=iQ$.

**Proposition (properties).** The map $J$ is $\mathbb{C}$-linear and $\mathbb{R}$-linear, satisfies $J^2=-I$, and is multiplication by $i$.

*Proof.* Multiplication by the scalar $i$ commutes with every complex scalar, so $J(\lambda Q)=i\lambda Q=\lambda iQ=\lambda J(Q)$; in particular it is real-linear. Applying it twice gives $J^2(Q)=i^2Q=-Q$.

**In complex coordinates.** $J$ multiplies each coordinate by $i$:
$$
J(Q_1,Q_2,Q_3)=(iQ_1,iQ_2,iQ_3).
$$

**In real coordinates.** Writing $Q_j=q_j+iq'_j$, the operator acts on each coordinate plane by
$$
J:(q_j,q'_j)\longmapsto(-q'_j,q_j).
$$
In the real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$, the matrix of $J$ is block diagonal with three copies of $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.

**The complex structure.** A real-linear operator $J$ with $J^2=-I$ is a complex structure. The complex scalars are recovered from $J$ by $\lambda=q+iq'$ acting as $qI+q'J$.

## Linear and Antilinear Maps

**Definition.** Let $T:\mathbb{C}^{3}\to\mathbb{C}^{3}$ be $\mathbb{R}$-linear. It is **$\mathbb{C}$-linear** if $T(\lambda Q)=\lambda T(Q)$ for all $\lambda\in\mathbb{C}$ and all $Q$, and **$\mathbb{C}$-antilinear** if $T(\lambda Q)=\bar\lambda T(Q)$ for all $\lambda$ and $Q$.

**Theorem (commutation with $J$).** A real-linear $T$ is $\mathbb{C}$-linear if and only if $TJ=JT$, and $\mathbb{C}$-antilinear if and only if $TJ=-JT$.

*Proof.* The case $\lambda=i$ of complex linearity is $T(iQ)=iT(Q)$, that is $TJ=JT$; the case $\lambda=i$ of antilinearity is $T(iQ)=-iT(Q)$, that is $TJ=-JT$. Since $T$ is real-linear, either case extends to all $\lambda=a+ib$ by $T((a+ib)Q)=aT(Q)+bT(iQ)$.

**The two spaces of maps.** The complex-linear endomorphisms form the complex algebra $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{3})\cong\mathsf{M}_3(\mathbb{C})$, of real dimension $18$. The antilinear maps form a complementary real subspace of the same real dimension $18$: every antilinear $T$ is $T=A\circ\bar{\cdot}$ with $A$ complex-linear and $\bar{\cdot}$ the coordinate conjugation. The sum is the whole real endomorphism algebra $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^{3})\cong\mathsf{M}_6(\mathbb{R})$, of real dimension $36$.

**Decomposition.** For any real-linear $T$, put
$$
T_{+}=\tfrac12(T-JTJ),\qquad T_{-}=\tfrac12(T+JTJ).
$$
Then $T=T_++T_-$, $T_+$ commutes with $J$ and is complex-linear, and $T_-$ anticommutes with $J$ and is antilinear. The decomposition is unique: a map that is both complex-linear and antilinear vanishes.

## The Real Reading and the Real Form

Read over $\mathbb{R}$, the space is $\mathbb{R}^{6}$, with the real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$ and the six real coordinates $q_j,q'_j$. In this reading the scalar multiplication is by real scalars only, and $J$ is part of the data.

The **real form** is the real subspace
$$
V_{\mathbb{R}}=\{q_1e_x+q_2e_y+q_3e_z:q_1,q_2,q_3\in\mathbb{R}\},
$$
of real dimension $3$. Its complexification is the whole space. The coordinate conjugation $\bar{\cdot}$ fixes $V_{\mathbb{R}}$ and sends $J$ to $-J$; a complex-linear operator is defined over $\mathbb{R}$ when it commutes with $\bar{\cdot}$.

## Summary

- $J(Q)=iQ$ is $\mathbb{C}$-linear and $\mathbb{R}$-linear, and $J^2=-I$.
- A real-linear map is complex-linear exactly when $TJ=JT$ and antilinear exactly when $TJ=-JT$.
- The real endomorphism algebra splits into the complex-linear and antilinear spaces of real dimensions $18$ and $18$.
- Over $\mathbb{R}$ the space has real dimension $6$; its real form has real dimension $3$ and is the fixed set of the coordinate conjugation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $J(Q)=iQ$ | the complex structure, multiplication by $i$ |
| $TJ=JT$ | complex lineality of a real-linear map |
| $TJ=-JT$ | antilinearity of a real-linear map |
| $T_{\pm}=\tfrac12(T\mp JTJ)$ | the complex-linear and antilinear parts |
| $\bar{\cdot}$ | the coordinate conjugation |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Antilinear Maps on $\mathbb{C}^{3}$](the-antilinear-maps-on-c3.html), for the antilinear operators.
- [The Realification of $\mathbb{C}^{3}$](the-realification-of-c3.html), for the real reading.
