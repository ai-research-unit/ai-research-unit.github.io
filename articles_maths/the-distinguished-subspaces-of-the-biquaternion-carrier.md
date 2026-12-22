# __The Distinguished Subspaces of the Biquaternion Carrier__

## Introduction

Before any product is introduced, the biquaternion carrier carries several canonical subspaces: the scalar line, the vector subspace, the real span of the four basis vectors, its $i$-multiple, and the quaternion and antiquaternion subspaces. This article distinguishes them, computes their complex and real dimensions, and states which are complex subspaces and which are totally real.

The carrier and its element are *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the complex structure is *The Complex Structure $J$ of the Biquaternion Carrier*; the conjugations and their fixed spaces are *The Four Conjugations of the Biquaternion Carrier*. The word *centre* as an algebra notion is not used here: no product is defined. In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

## The Scalar Line and the Vector Subspace

**Definition.** The **scalar line** is
$$
\mathbb{B}_{C}=\mathbb{C}e_t=\{\lambda e_t:\lambda\in\mathbb{C}\},
$$
of complex dimension $1$; the **vector subspace** is
$$
\mathbb{B}_{V}=\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z,
$$
of complex dimension $3$.

Every element splits uniquely as
$$
\tilde Q=Q_t e_t+\vec Q,\qquad Q_t\in\mathbb{C},\quad \vec Q\in\mathbb{B}_{V}.
$$
The split is the coordinate split of the carrier into the first basis direction and the last three. Both summands are complex subspaces: they are $J$-invariant, since $iQ_t e_t\in\mathbb{B}_{C}$ and $i\vec Q\in\mathbb{B}_{V}$.

**The labels inside the vector subspace.** The three vector directions enter in the same way. No one of the three is distinguished by the carrier; a permutation of the labels is an automorphism of the carrier as a linear space. The cyclic order of the three directions is the only orientation carried by the labels, and it is not needed for the definition of $\mathbb{B}_{V}$.

## The Real Span and Its $i$-Multiple

**Definition.** The **real span** of the basis is
$$
V_{\mathbb{R}}=\mathbb{R}e_t\oplus\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z,
$$
of real dimension $4$; its $i$-multiple is
$$
iV_{\mathbb{R}}=JV_{\mathbb{R}}=\mathbb{R}(ie_t)\oplus\mathbb{R}(i\vec e_x)\oplus\mathbb{R}(i\vec e_y)\oplus\mathbb{R}(i\vec e_z),
$$
also of real dimension $4$.

**The decomposition of the carrier over $\mathbb{R}$.** As a real vector space,
$$
\mathbb{C}^{4}=V_{\mathbb{R}}\oplus iV_{\mathbb{R}},
$$
with $V_{\mathbb{R}}\cap iV_{\mathbb{R}}=\{0\}$; the direct sum has real dimension $4+4=8$. Thus
$$
\mathbb{C}^{4}\cong V_{\mathbb{R}}\otimes_{\mathbb{R}}\mathbb{C},
$$
where the complexification is taken with the complex scalar $i$ carried by $J$.

**Total reality.** The real span $V_{\mathbb{R}}$ is **totally real**: $V_{\mathbb{R}}\cap JV_{\mathbb{R}}=\{0\}$. It is the fixed space of the coefficient conjugation $\bar{\cdot}$:
$$
V_{\mathbb{R}}=\{\tilde Q:\bar{\tilde Q}=\tilde Q\}.
$$
The subspace $iV_{\mathbb{R}}$ is the $-1$ eigenspace of $\bar{\cdot}$.

## The Quaternion Subspace and Its $i$-Multiple

**Definition.** The **quaternion subspace** is the real span of the four basis vectors,
$$
\mathbb{B}_{H}=V_{\mathbb{R}}=\{q_t e_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z:q_\mu\in\mathbb{R}\}.
$$
Its $i$-multiple is the **antiquaternion subspace**
$$
\mathbb{B}_{iH}=i\mathbb{B}_{H}=iV_{\mathbb{R}}=\{i q_t e_t+i q_x\vec e_x+i q_y\vec e_y+i q_z\vec e_z:q_\mu\in\mathbb{R}\}.
$$

Both are **real** subspaces of real dimension $4$; neither is a complex subspace of the carrier, since $i$ carries $\mathbb{B}_{H}$ out of itself. The pair gives the quaternionic coordinates of *The Coordinate Systems of a Biquaternion Element*:
$$
\mathbb{C}^{4}=\mathbb{B}_{H}\oplus\mathbb{B}_{iH},
\qquad
\tilde Q=\tilde q+i\tilde q'.
$$

## The Three Splittings Compared

The carrier carries three distinguished decompositions, each fixed by an involution of *The Four Conjugations of the Biquaternion Carrier*:

| splitting | first piece | second piece | fixed by |
|---|---|---|---|
| scalar–vector | scalar line $\mathbb{C}e_t$, complex dim $1$ | vector subspace $\mathbb{B}_{V}$, complex dim $3$ | quaternion conjugation ${}^{\natural}$ |
| real–imaginary | real span $V_{\mathbb{R}}$, real dim $4$ | $iV_{\mathbb{R}}$, real dim $4$ | coefficient conjugation $\bar{\cdot}$ |
| Hermitian | Hermitian subspace | anti-Hermitian subspace | Hermitian conjugation ${}^{*}$ |

The three splittings are pairwise distinct. The first is a decomposition into complex subspaces; the second is a real decomposition into two totally real pieces; the third is a real decomposition into the fixed and anti-fixed spaces of an antilinear involution. The Hermitian splitting is the sector splitting of the informational-material theory: the Hermitian subspace is the informational sector $A^{+}$ and the anti-Hermitian subspace the material sector $A^{-}$ ([The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html)).

**Intersections.** The scalar line $\mathbb{C}e_t$ is a complex line inside the carrier; its intersection with $V_{\mathbb{R}}$ is the real scalar line $\mathbb{R}e_t$. The intersection of all three fixed spaces is $\mathbb{R}e_t$. The vector subspace $\mathbb{B}_{V}$ is not the same as $V_{\mathbb{R}}$: the first has complex dimension $3$ and contains $i\vec e_k$, while the second has real dimension $4$ and is totally real.

## What the Subspaces Do Not Carry

**No multiplication.** None of the subspaces is called an ideal, a subalgebra or a centre in this article; those notions require the product defined in *The Plain Bilinear Product*.

**No distinguished vector axis.** No one of $\mathbb{C}\vec e_x$, $\mathbb{C}\vec e_y$, $\mathbb{C}\vec e_z$ is selected by the carrier. A choice of one vector direction is a choice of label, not a datum of the space.

**No squares.** The relation $\vec e_k^{2}=-e_t$ and the squares of the vector units belong to the product articles; they are not assumed here.

## Summary

- The scalar line $\mathbb{C}e_t$ has complex dimension $1$; the vector subspace $\mathbb{B}_{V}$ has complex dimension $3$; the carrier is their direct sum over $\mathbb{C}$.
- The real span $V_{\mathbb{R}}\cong\mathbb{R}^{4}$ is totally real and is the fixed space of coefficient conjugation; $\mathbb{C}^{4}=V_{\mathbb{R}}\oplus iV_{\mathbb{R}}$ over $\mathbb{R}$.
- The quaternion subspace $\mathbb{B}_{H}=V_{\mathbb{R}}$ and its $i$-multiple $\mathbb{B}_{iH}=iV_{\mathbb{R}}$ give the quaternionic reading $\tilde Q=\tilde q+i\tilde q'$.
- Three splittings—scalar–vector, real–imaginary and Hermitian—are fixed by the three order-two subgroups of the Klein group of conjugations.
- No product, ideal, subalgebra or distinguished vector axis is assumed.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{C}=\mathbb{C}e_t$ | the scalar line |
| $\mathbb{B}_{V}=\mathbb{C}\vec e_x\oplus\mathbb{C}\vec e_y\oplus\mathbb{C}\vec e_z$ | the vector subspace |
| $V_{\mathbb{R}}=\mathbb{R}e_t\oplus\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$ | the real span, a totally real subspace |
| $iV_{\mathbb{R}}$ | the $i$-multiple of the real span |
| $\mathbb{B}_{H}=V_{\mathbb{R}}$ | the quaternion subspace |
| $\mathbb{B}_{iH}=iV_{\mathbb{R}}$ | the antiquaternion subspace |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier and its scalar–vector split.
- [The Complex Structure $J$ of the Biquaternion Carrier](the-complex-structure-j-of-the-biquaternion-carrier.html), for $J$ and the realification.
- [The Four Conjugations of the Biquaternion Carrier](the-four-conjugations-of-the-biquaternion-carrier.html), for the fixed spaces of the involutions.
- [The Coordinate Systems of a Biquaternion Element](the-coordinate-systems-of-a-biquaternion-element.html), for $\tilde Q=\tilde q+i\tilde q'$.
