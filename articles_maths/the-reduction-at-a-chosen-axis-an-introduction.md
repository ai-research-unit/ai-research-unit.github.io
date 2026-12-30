# __The Reduction at a Chosen Axis: An Introduction__

## Introduction

One real direction, chosen once, cuts the biquaternion algebra along its diagonal. The involution $S=i\vec u_{\mathrm r}$ of the axis fixes two projectors and with them the plane
$\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S$, which is a copy of the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$. This
section studies that plane as an algebra on its own: the plane, its isomorphism with the reduced layer, the radiality and the four strata it inherits, the projection onto it and the
normaliser that keeps it, the space of all of them, and the tensor product of several.

**Question.** What is the algebra of a chosen axis inside $\mathbb{B}$, which predicates of $\mathbb{B}$ survive on it, what is the map that projects onto it, which unitaries keep it,
and how are the planes of all directions arranged?

**Answer, in one chain.** A chosen axis is an unordered real unit direction (an $\mathbb{RP}^2$) and gives the Hermitian involution $S=i\vec u_{\mathrm r}$ and the projector pair
$\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm S)$; the pair gives the diagonal plane $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S\cong\mathbb{B}_{\mathrm{red}}$, which is the centraliser of $S$; on the plane
the two corpus predicates read $B^2=-b^2$ and $N=a^2-b^2$ for $X=a e_t+b S$, so the axis is radial exactly when $b\neq0$, the plane carries no non-zero nilpotent and never the
dual-number row, and the reduced norm $\nu$ of $\mathbb{B}_{\mathrm{red}}$ restricts to $N$; the diagonal projection $\Xi_{\vec u_{\mathrm r}}=\tfrac12(\mathrm{id}+\mathrm{Ad}_S)$ has the plane as its image and the two
mixed corners as its kernel; the unitaries that keep the plane form $\mathbb{T}^2\rtimes\mathbb{Z}_2$; the planes are the $\mathbb{CP}^2$ of complex lines, the axis planes the
$\mathbb{RP}^2$ of real lines and the defective planes the conic of isotropic lines, disjoint from it.

**The reduction, in one sentence.** *A chosen axis is a datum; it cuts $\mathbb{B}$ to the diagonal plane, a copy of the reduced biquaternion algebra, and the radiality of $\mathbb{B}$
restricts to the radiality of that copy.*

## The Chain

The section is one chain.

$$
\vec u_{\mathrm r}\in S^2/\{\pm\}=\mathbb{RP}^2
\;\longmapsto\;
S=i\vec u_{\mathrm r}
\;\longmapsto\;
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm S)
\;\longmapsto\;
\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S\cong\mathbb{B}_{\mathrm{red}}
\;\longmapsto\;
\Xi_{\vec u_{\mathrm r}},\ N(\mathbb{A}_{\vec u_{\mathrm r}}).
$$

Each arrow is an article:

| link | the object | the article |
|---|---|---|
| 1 | the axis $\vec u_{\mathrm r}$ and the involution $S=i\vec u_{\mathrm r}$ | [The Chosen Axis and Its Involution](the-chosen-axis-and-its-involution.html) |
| 2 | the plane $\mathbb{A}_{\vec u_{\mathrm r}}$ and the isomorphism $\mathbb{B}_{\mathrm{red}}\to\mathbb{A}_{\vec u_{\mathrm r}}$ | [The Plane of a Chosen Axis: The Copy of the Reduced Algebra](the-plane-of-a-chosen-axis-the-copy-of-the-reduced-algebra.html) |
| 3 | the plane in the four Peirce coordinates | [The Plane of a Chosen Axis in the Peirce Basis](the-plane-of-a-chosen-axis-in-the-peirce-basis.html) |
| 4 | $B^2$, $N$ and the four strata on the plane | [Radiality and the Four Strata in the Plane of a Chosen Axis](radiality-and-the-four-strata-in-the-plane-of-a-chosen-axis.html) |
| 5 | the diagonal projection onto the plane | [The Diagonal Projection at a Chosen Axis](the-diagonal-projection-at-a-chosen-axis.html) |
| 6 | the normaliser of the plane | [The Normaliser of a Chosen Plane](the-normaliser-of-a-chosen-plane.html) |
| 7 | the space of all planes, axes and defective lines | [The Space of the Reductions](the-space-of-the-reductions.html) |
| 8 | the tensor product of $n$ planes | [The Tensor Product of $n$ Chosen Planes](the-tensor-product-of-n-chosen-planes.html) |

## What the Section Supplies, and What It Does Not

**Supplies.** The plane of one axis as a full complex algebra, not only its Hermitian part: every element $a e_t+b S$ is allowed, with $a,b\in\mathbb{C}$. The isomorphism with
$\mathbb{B}_{\mathrm{red}}$ and its inverse. The restriction of the radiality predicate $B^2$, of the norm $N$, of the four strata, of the characteristic polynomial. The diagonal projection,
an algebraic conditional expectation. The normaliser, the space of planes, the tensor product.

**Does not supply.** A state, a weight, a Born rule, a dephasing channel, a normaliser of a state, a measurement. Those are the informational reading of the same plane, in the
section *The Reduced Informational Theory on Biquaternions*: [The Reduced Informational Theory on Biquaternions](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html).
The same objects appear there a second time, as the states and the channel of the declared context; the algebraic statements proved here are the root the informational ones use, and no
article of this section assumes a state or a measurement.

**No dynamics, no interpretation.** The section has no derivation, no time, no selection rule for an axis and no physical postulate. The axis enters as a datum.

## The Morita Reading

The axis plane is the diagonal of a **Morita context**. The Peirce basis of the chosen axis is the quadruple
$\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$; its two idempotents span the diagonal plane
$\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}\cong\mathbb{B}_{\mathrm{red}}$, its two Peirce carriers
$\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are duo-complex algebras, and the two pairings
$\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ glue them. The biquaternion algebra is the generalized
matrix algebra of that context, so $\mathbb{B}$ and its diagonal $\mathbb{B}_{\mathrm{red}}$ are Morita equivalent. The gluing is a pairing and not a product: the tensor product
$\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathcal{D}$ is $\mathcal{D}\times\mathcal{D}$, with vanishing products between the two factors and no left identity, and $\mathbb{B}$ is not a
direct product of algebras either. The reading is worked out in *The Peirce Basis as a Morita Context of the Biquaternion Algebra*.

## Conventions

$\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ with the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ over $\mathbb{C}$, $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$
cyclically; $i$ is the central imaginary, $i^2=-1$; the star is ${}^{*}={}^{\natural}\circ\bar{\cdot}$, quaternion conjugation after coefficient conjugation; the trace is
$\tau=2\,\mathrm{Sc}$; $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, and
$$
B^2=\vec Q\cdot\vec Q=Q_x^2+Q_y^2+Q_z^2,\qquad \vec Q^2=-B^2e_t,\qquad N=\tilde Q^{\natural}\tilde Q=Q_t^2+B^2 .
$$
An element is **radial** when $B^2\neq0$ and **non-radial** when $B^2=0$. The axis of the plane is written $\vec u_{\mathrm r}$ in both algebras, with $\vec u_{\mathrm r}^2=-e_t$ in $\mathbb{B}$
and $\vec u_{\mathrm r}^2=-1$ in $\mathbb{B}_{\mathrm{red}}$; each article prints its square when the glyph is used, and the isomorphism between the two is stated in [The Plane of a Chosen
Axis](the-plane-of-a-chosen-axis-the-copy-of-the-reduced-algebra.html).

## Summary

- A chosen axis $\vec u_{\mathrm r}$ (an $\mathbb{RP}^2$) gives $S=i\vec u_{\mathrm r}$ and the projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm S)$.
- The diagonal plane $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S$ is the centraliser of $S$ and a copy of $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$.
- On $X=a e_t+b S$: $B^2=-b^2$, $N=a^2-b^2$, characteristic polynomial $(X-a)^2-b^2$; radial $\iff b\neq0$.
- The projection $\Xi_{\vec u_{\mathrm r}}=\tfrac12(\mathrm{id}+\mathrm{Ad}_S)$ has image $\mathbb{A}_{\vec u_{\mathrm r}}$ and kernel the two mixed corners.
- The normaliser is $\mathbb{T}^2\rtimes\mathbb{Z}_2$; the planes form $\mathbb{CP}^2$, the axis planes $\mathbb{RP}^2$, the defective planes a conic disjoint from it.
- The Peirce basis of the axis makes $\mathbb{B}$ the generalized matrix algebra of a Morita context with diagonal $\mathbb{B}_{\mathrm{red}}$, so the two are Morita equivalent; the gluing is a pairing, not the tensor product.
- No state, no weight and no dynamics in this section; those belong to *The Reduced Informational Theory on Biquaternions*.

## Further Reading

- [One Declared Axis: The Involution, the Projectors and the Peirce Corners](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html), the pair and the corners.
- [The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html), the isomorphism read informationally.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), the three-row centraliser table.
- [The Reduced Informational Theory on Biquaternions](the-reduced-informational-theory-on-biquaternions-a-declared-axis-and-its-diagonal-layer.html), the informational reading of the same layer.
- [The Reduced Biquaternion Algebra: A Commutative Two-Dimensional Layer](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html), the intrinsic treatment of $\mathbb{B}_{\mathrm{red}}$.
- [Reduced Biquaternion Space](reduced-biquaternion-space.html), the entry point of the reduced category: the space, the two idempotents and the direct-product form of the algebra that the diagonal plane copies.
