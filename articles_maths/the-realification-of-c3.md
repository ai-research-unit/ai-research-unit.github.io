# __The Realification of $\mathbb{C}^{3}$__

## Introduction

The realification of $\mathbb{C}^{3}$ is the real vector space obtained by forgetting the multiplication by $i$ and keeping only multiplication by real scalars. As a set and as an abelian group it is the same space; as a vector space it is $\mathbb{R}^{6}$. This article reads the complex space through its realification: it fixes the real basis and the six real coordinates, states what the complex structure adds, separates the complex-linear from the antilinear maps, and computes the real and imaginary parts of the forms and all their inertias.

The space and the basis are *The Complex Three-Dimensional Space*; the operator $J$ is *The Complex Structure $J$ on $\mathbb{C}^{3}$*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*. The general theory of the change of scalars is *The Realification and the Effect of the Change of Scalars*; this article reads it on $\mathbb{C}^{3}$.

## The Underlying Real Space

**The realification is the same set with scalar multiplication by real scalars; it has dimension $6$ over $\mathbb{R}$.**

**Definition.** Let $V=\mathbb{C}^{3}$. The **realification** $V_{\mathbb{R}}$ is the abelian group $(V,+)$ with scalar multiplication
$$
\mathbb{R}\times V\longrightarrow V,\qquad (a,Q)\longmapsto aQ,
$$
where the right side is the complex product by the real number $a$. The complex multiplication is forgotten as a structure and remembered as the operator $J$.

**Proposition (the dimension doubles).** $\dim_{\mathbb{R}}\mathbb{C}^{3}_{\mathbb{R}}=2\cdot3=6$.

*Proof.* The complex basis $e_x,e_y,e_z$ gives the real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$; it spans because every complex coefficient splits into real and imaginary parts, and it is independent over $\mathbb{R}$ because a real relation separates into the real and imaginary parts of a complex relation.

The real basis and coordinates are
$$
Q=q_1e_x+q'_1(ie_x)+q_2e_y+q'_2(ie_y)+q_3e_z+q'_3(ie_z),\qquad Q_j=q_j+iq'_j.
$$

| Complex object | Real object |
|---|---|
| the set $\mathbb{C}^{3}$ | the set $\mathbb{R}^{6}$ |
| addition | addition |
| multiplication by $\lambda\in\mathbb{C}$ | multiplication by $\operatorname{Re}\lambda$ and by $\operatorname{Im}\lambda$ composed with $J$ |
| the complex basis $e_x,e_y,e_z$ | the real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$ |
| $\dim_{\mathbb{C}}=3$ | $\dim_{\mathbb{R}}=6$ |
| a complex subspace $W$ | a real subspace with $JW=W$ |

**Remark (a real space is not a complex one).** The realification loses exactly the operator $J$. A real space of dimension $6$ is not a complex space until a real-linear $J$ with $J^2=-I$ is chosen; the set of complex structures on $\mathbb{R}^{6}$ is the homogeneous space $\mathrm{GL}_{6}(\mathbb{R})/\mathrm{GL}_{3}(\mathbb{C})$, of real dimension $36-18=18$.

## Complex-Linear against Antilinear Maps

**A real-linear map of $\mathbb{C}^{3}$ is complex-linear exactly when it commutes with $J$ and antilinear exactly when it anticommutes with $J$.**

**Definition.** Let $T:V\to V$ be real-linear. It is **complex-linear** when $T(\lambda Q)=\lambda T(Q)$ for all $\lambda\in\mathbb{C}$, and **antilinear** when $T(\lambda Q)=\bar\lambda T(Q)$.

**Proposition (the commutation rules).** $T$ is complex-linear exactly when $TJ=JT$, and antilinear exactly when $TJ=-JT$.

*Proof.* The case $\lambda=i$ of the two conditions is $T(iQ)=iT(Q)$ and $T(iQ)=-iT(Q)$; since $T$ is real-linear, the case $\lambda=i$ implies the general case $\lambda=a+ib$.

**Theorem (the splitting).** Every real-linear $T$ is uniquely
$$
T=T_++T_-,\qquad T_+=\tfrac12(T-JTJ),\qquad T_-=\tfrac12(T+JTJ),
$$
with $T_+$ complex-linear and $T_-$ antilinear. Hence
$$
\operatorname{End}_{\mathbb{R}}(V)=\operatorname{End}_{\mathbb{C}}(V)\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}(V,V),
$$
with summands of real dimensions $18$ and $18$.

*Proof.* $T_++T_-=T$, and $T_+J=JT_+$, $T_-J=-JT_-$ follow from $J^2=-I$. Uniqueness: a map that is both complex-linear and antilinear satisfies $T(iQ)=iT(Q)=-iT(Q)$, hence $T=0$.

**Proposition (the matrix form).** In the standard complex basis every real-linear $T$ is
$$
T(Q)=AQ+B\overline{Q},\qquad A,B\in\mathsf{M}_3(\mathbb{C}),
$$
where $\overline{Q}=(\overline{Q_1},\overline{Q_2},\overline{Q_3})$. It is complex-linear exactly when $B=0$ and antilinear exactly when $A=0$.

*Proof.* Real-linearity and the values on the six real basis vectors determine the map; the pair $(A,B)$ collects the coefficients of the complex-linear and conjugate-linear parts. The conditions follow from comparing $T(iQ)=iAQ-iB\bar Q$ with $iT(Q)$ and $-iT(Q)$.

## The Real and Imaginary Parts of the Forms

**Each complex form realifies to two real forms, its real and imaginary parts, and the inertias are the real data that the complex form alone does not display.**

Write $Q_j=q_j+iq'_j$ and $R_j=r_j+ir'_j$. The forms on $\mathbb{R}^{6}$ are:

- $\operatorname{Re}H=\sum_j(q_jr_j+q'_jr'_j)$, symmetric positive definite, inertia $(6,0)$;
- $\operatorname{Im}H=\sum_j(q_jr'_j-q'_jr_j)$, alternating and nondegenerate, of rank $6$ (the negative of the Kähler form $\Omega$);
- $\operatorname{Re}B=\sum_j(q_jr_j-q'_jr'_j)$, symmetric nondegenerate, inertia $(3,3)$;
- $\operatorname{Im}B=\sum_j(q_jr'_j+q'_jr_j)$, symmetric nondegenerate, inertia $(3,3)$.

**Theorem (the inertias).** In the real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$ the four forms have the stated matrices and inertias.

*Proof.* $\operatorname{Re}H$ is the sum of the six squares $q_j^2+{q'_j}^2$, hence the identity matrix of inertia $(6,0)$. $\operatorname{Im}H$ is block diagonal with three copies of $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, of rank $6$. $\operatorname{Re}B=\sum_j(q_j^2-{q'_j}^2)$ has three positive and three negative coefficients, inertia $(3,3)$. $\operatorname{Im}B$ is block diagonal with three copies of $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, each of eigenvalues $\pm1$, again inertia $(3,3)$.

**Remark (no inertia over $\mathbb{C}$).** The Hermitian form has an inertia because its diagonal entries are real; the complex-bilinear and alternating forms have none. The data printed here are the real data of the realification: the inertia $(6,0)$ of $\operatorname{Re}H$, the rank $6$ of the symplectic form $-\operatorname{Im}H$, and the two inertias $(3,3)$ of $\operatorname{Re}B$ and $\operatorname{Im}B$.

**Remark (alternating forms in odd dimension).** An alternating form $\omega\in\Lambda^{2}(\mathbb{C}^{3})^{*}$ is necessarily degenerate, of rank $2$ or $0$; its real and imaginary parts are real alternating forms on $\mathbb{R}^{6}$ of rank $2$ or $0$, and they have no inertia in the symmetric sense.

## The Dictionary

| complex statement | real statement |
|---|---|
| $\mathbb{C}^{3}$ | $\mathbb{R}^{6}$ |
| $\dim_{\mathbb{C}}=3$ | $\dim_{\mathbb{R}}=6$ |
| complex-linear $T$ | real-linear $T$ with $TJ=JT$ |
| antilinear $T$ | real-linear $T$ with $TJ=-JT$ |
| $H$ | $(\operatorname{Re}H,\operatorname{Im}H)$, of inertia $(6,0)$ and symplectic rank $6$ |
| $B$ | $(\operatorname{Re}B,\operatorname{Im}B)$, both inertia $(3,3)$ |
| $\omega\in\Lambda^{2}(\mathbb{C}^{3})^{*}$ | $(\operatorname{Re}\omega,\operatorname{Im}\omega)$, alternating of rank at most $2$ |
| a complex basis | a real basis paired as $v_j,iv_j$ |

## Summary

- $\mathbb{C}^{3}$ realifies to $\mathbb{R}^{6}$ with real basis $e_x,ie_x,e_y,ie_y,e_z,ie_z$.
- A real-linear map is complex-linear iff it commutes with $J$ and antilinear iff it anticommutes; $\operatorname{End}_{\mathbb{R}}=\operatorname{End}_{\mathbb{C}}\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}$ of dimensions $36=18+18$.
- The inertias are $\operatorname{Re}H:(6,0)$, $\operatorname{Im}H$ symplectic rank $6$, $\operatorname{Re}B:(3,3)$, $\operatorname{Im}B:(3,3)$.
- Every alternating two-form on $\mathbb{C}^{3}$ is degenerate of rank at most $2$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{C}^{3}_{\mathbb{R}}$ | the realification, $\mathbb{R}^{6}$ |
| $Q_j=q_j+iq'_j$ | complex coordinates and their real and imaginary parts |
| $\operatorname{Re}H,\operatorname{Im}H$ | the real and imaginary parts of the Hermitian form |
| $\operatorname{Re}B,\operatorname{Im}B$ | the real and imaginary parts of the bilinear form |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Complex Structure $J$ on $\mathbb{C}^{3}$](the-complex-structure-j-on-c3.html), for the operator $J$ and the real reading.
- [The Realification and the Effect of the Change of Scalars](the-realification-and-the-effect-of-the-change-of-scalars.html), for the general theory.
