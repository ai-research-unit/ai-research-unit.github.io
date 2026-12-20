# __The Complex Structure $J$ on $\mathbb{C}^{2}$__

## Introduction

This article treats the complex structure $J$ of $\mathbb C^{2}$ as a real operator: $J(Q)=iQ$ with $J^{2}=-I$, the distinction between $\mathbb C$-linear and conjugate-linear real maps, the real reading of the space and the real form. The space is *The Complex Two-Dimensional Space*; the endomorphisms are *The Endomorphisms of $\mathbb{C}^{2}$*; the general theory is *Complex Structures* and *Almost Complex Structures*.

**The operator $J$ is a real-linear map of $\mathbb R^{4}$ with $J^{2}=-I$; it encodes the complex scalar structure. A real-linear map is $\mathbb C$-linear iff it commutes with $J$, and conjugate-linear iff it anticommutes with $J$.**

## The Operator $J$

**The map $J(Q)=iQ$ is a real-linear isometry with square $-I$.**

**Definition.** On $\mathbb C^{2}$ the **complex structure** is the map $J(Q)=iQ$, i.e. $J(Q_{1},Q_{2})=(iQ_{1},iQ_{2})$.

**Proposition.** $J$ is real-linear, not $\mathbb C$-linear, satisfies $J^{2}=-I_{4}$, is invertible with $J^{-1}=-J$, and preserves the Euclidean metric; it does not preserve the real form $\mathbb R^{2}$ but maps it onto the orthogonal complement $i\mathbb R^{2}$.

*Proof.* Real linearity is componentwise; $J^{2}Q=i(iQ)=-Q$; $J^{-1}=-J$ follows from $J^{2}=-I$. For $x\in\mathbb R^{2}$, $Jx=ix$ is purely imaginary, so $J$ swaps the real and imaginary parts.

**Definition (the standard complex coordinates).** In the real coordinates $(x_{1},y_{1},x_{2},y_{2})$, $J$ acts by
$$
J(x_{1},y_{1},x_{2},y_{2})=(-y_{1},x_{1},-y_{2},x_{2}),
$$
and the matrix of $J$ in the real basis $(e_{1},ie_{1},e_{2},ie_{2})$ is block diagonal with two blocks $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$.

## Linear and Antilinear Real Maps

**A real-linear map is $\mathbb C$-linear exactly when it commutes with $J$ and conjugate-linear exactly when it anticommutes with $J$.**

**Theorem.** Let $T:\mathbb C^{2}\to\mathbb C^{2}$ be $\mathbb R$-linear. Then $T$ is $\mathbb C$-linear iff $TJ=JT$, and $T$ is conjugate-linear iff $TJ=-JT$.

*Proof.* For a $\mathbb C$-linear map, $T(iQ)=iT(Q)$, i.e. $TJ=JT$. Conversely if $TJ=JT$, then $T((a+ib)Q)=aT(Q)+bT(iQ)=aT(Q)+ibT(Q)=(a+ib)T(Q)$. For conjugate-linear maps, $T(iQ)=-iT(Q)$, so $TJ=-JT$, and conversely the same computation gives $T((a+ib)Q)=(a-ib)T(Q)$.

**Corollary (the linear–antilinear decomposition).** Every real-linear map $T$ of $\mathbb C^{2}$ is uniquely a sum $T=T_{+}+T_{-}$ of a $\mathbb C$-linear and a conjugate-linear map, namely
$$
T_{+}=\frac12(T-JTJ^{-1}),\qquad T_{-}=\frac12(T+JTJ^{-1}).
$$

*Proof.* Compute $T_{\pm}J=\pm JT_{\pm}$; clearly $T=T_{+}+T_{-}$ and the commutation relation forces the decomposition to be unique.

## Real Reading and Real Form

**The real form $\mathbb R^{2}$ is the fixed set of the coordinate conjugation; it is a totally real subspace of $\mathbb C^{2}$, and $\mathbb C^{2}=\mathbb R^{2}\oplus i\mathbb R^{2}$.**

**Theorem.** $\mathbb R^{2}=\operatorname{Fix}(\tau)$ where $\tau(Q)=\bar Q$ is a maximal totally real subspace of $\mathbb C^{2}$, of real dimension $2$; $\mathbb C^{2}=\mathbb R^{2}\oplus J\mathbb R^{2}$, and $J\mathbb R^{2}=i\mathbb R^{2}$ is the imaginary subspace.

*Proof.* $\tau$ has fixed space $\{x:x\in\mathbb R^{2}\}$; if a complex subspace of $\mathbb C^{2}$ is contained in $\mathbb R^{2}$ it is zero, so $\mathbb R^{2}$ is maximal totally real. Every $Q=x+iy$ with $x,y\in\mathbb R^{2}$ decomposes as $x+Jy$; the intersection $\mathbb R^{2}\cap i\mathbb R^{2}$ is $\{0\}$.

## Summary

- $J(Q)=iQ$ is real-linear with $J^{2}=-I$ and matrix two copies of $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ in the real basis.
- A real-linear map is $\mathbb C$-linear iff $TJ=JT$ and conjugate-linear iff $TJ=-JT$; every real-linear map splits uniquely into a linear and an antilinear part.
- The real form $\mathbb R^{2}$ is maximal totally real and $\mathbb C^{2}=\mathbb R^{2}\oplus i\mathbb R^{2}$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the carrier.
- [The Antilinear Maps on $\mathbb{C}^{2}$](the-antilinear-maps-on-c2.html), for the antilinear maps.
- [The Realification of $\mathbb{C}^{2}$](the-realification-of-c2.html), for the real reading.
- *Complex Structures*, for the general theory.
