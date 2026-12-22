# __The Element, the Conjugations and the Lie Algebra in the Material Sector__

## Introduction

The material sector is the anti-Hermitian slice $\mathbb{B}_\Phi=\{Q\in\mathbb{B}:Q^{*}=-Q\}$ of the biquaternion algebra. This article fixes the element, the four conjugations and the four real coordinate blocks, the six remarkable subspaces and their intersections with the slice, the product rules that leave and re-enter the slice, and the Lie algebra structure $\mathbb{B}_\Phi\cong\mathfrak{u}(2)$. It ends with the two absences that make the slice a Lie-algebraic rather than a Jordan-algebraic object: no non-zero idempotent and no non-zero square-zero element.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the Hermitian and the anti-Hermitian subspaces, the star and the slice | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four conjugations as sign patterns | [The Four Conjugations](the-four-conjugations.html) |
| the centre, the vector subspace and the block decomposition | [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html) |
| the products and forms restricted to the six subspaces | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the spin-one carrier and the anti-Hermitian split | [The Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html) |
| the spin carrier and its closure | [From the Spin to the Carriers and the Closures](from-the-spin-to-the-carriers-and-the-closures.html) |

## The Element and the Coordinate Blocks

Write every element of $\mathbb{B}$ in the four real blocks
$$
Q=(a+ib)e_t+(\vec q+i\vec s),\qquad a,b\in\mathbb{R},\qquad \vec q,\vec s\in\mathbb{R}^3,
$$
and put
$$
A_1=\mathbb{R}e_t,\qquad A_2=i\mathbb{R}e_t,\qquad B_1=\mathbb{R}^3,\qquad B_2=i\mathbb{R}^3 .
$$
The algebra has real dimension eight and every remarkable subspace is a sum of two of the four blocks. The star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ is the Hermitian conjugation. On the coordinate blocks it acts by
$$
{}^{*}: (a,b,\vec q,\vec s)\mapsto (a,-b,-\vec q,\vec s),
$$
because the coefficient conjugation negates $b,\vec q,\vec s$ and the quaternion conjugation negates $\vec q,\vec s$. Hence
$$
\mathbb{B}_\Phi=\{b\in\mathbb{R}:\ a=0,\ \vec s=0\}=A_2\oplus B_1,
$$
and with the material coordinates
$$
X=i p_0e_t+\vec p,\qquad p_0\in\mathbb{R},\qquad \vec p=p_x\vec e_x+p_y\vec e_y+p_z\vec e_z,\qquad \vec p\in\mathbb{R}^3,
$$
the real basis is $(ie_t,\vec e_x,\vec e_y,\vec e_z)$. The Hermitian complement is $\mathbb{B}_\Psi=A_1\oplus B_2=\{t e_t+i\vec s\}$. Multiplication by the central $i$ is a complex structure $J$ on $\mathbb{B}$ and maps $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$; in particular $\mathbb{B}_\Phi$ is a real form of real dimension four, not a complex two-dimensional subspace.

## The Four Conjugations on the Slice

The four conjugations of $\mathbb{B}$ are the identity, the coefficient conjugation $\bar{\cdot}$, the quaternion conjugation ${}^{\natural}$ and the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$. They form a Klein group and preserve $\mathbb{B}_\Phi$; on the two blocks $A_2$ and $B_1$ they act by the four sign patterns:

| conjugation | on $A_2=i\mathbb{R}e_t$ | on $B_1=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$ | pattern |
|---|---|---|---|
| $\mathrm{id}$ | $+$ | $+$ | $(+,+)$ |
| ${}^{\natural}$ | $i p_0e_t\mapsto i p_0e_t$ | $\vec p\mapsto-\vec p$ | $(+,-)$ |
| $\bar{\cdot}$ | $i p_0e_t\mapsto-i p_0e_t$ | $\vec p\mapsto\vec p$ | $(-,+)$ |
| ${}^{*}$ | $ip_0e_t\mapsto-ip_0e_t$ | $\vec p\mapsto-\vec p$ | $(-,-)$ |

The fixed spaces of the three non-identity signs are the three intersections of the slice with the centre, quaternion and Hermitian subspaces: ${}^{\natural}$ fixes $i\mathbb{R}e_t$, $\bar{\cdot}$ fixes $B_1$, and ${}^{*}$ fixes only the origin.

## The Slice Among the Six Subspaces

The six remarkable subspaces of the algebra are the fixed and anti-fixed spaces of the three non-identity involutions. Their intersections with $\mathbb{B}_\Phi$ are:

| subspace | real basis blocks | intersection with $\mathbb{B}_\Phi$ | real dimension |
|---|---|---|---:|
| centre $\mathbb{B}_C=\mathbb{C}e_t$ | $A_1\oplus A_2$ | $A_2=i\mathbb{R}e_t$ | $1$ |
| vector subspace $\mathbb{B}_V$ | $B_1\oplus B_2$ | $B_1=\mathbb{R}^3$ | $3$ |
| quaternion subspace $\mathbb{B}_H$ | $A_1\oplus B_1$ | $B_1=\mathbb{R}^3$ | $3$ |
| anti-quaternion subspace $\mathbb{B}_{iH}$ | $A_2\oplus B_2$ | $A_2=i\mathbb{R}e_t$ | $1$ |
| Hermitian $\mathbb{B}_\Psi$ | $A_1\oplus B_2$ | $\{0\}$ | $0$ |
| anti-Hermitian $\mathbb{B}_\Phi$ | $A_2\oplus B_1$ | $\mathbb{B}_\Phi$ | $4$ |

A subspace containing $A_2$ meets the slice in at least $A_2$, one containing $B_1$ meets it in at least $B_1$, and the two four-dimensional subspaces are complementary: $\mathbb{B}_\Phi\cap\mathbb{B}_\Psi=\{0\}$ and $\mathbb{B}_\Phi\oplus\mathbb{B}_\Psi=\mathbb{B}$. The quaternionic norm $N$ restricted to the four four-dimensional remarkable subspaces has signatures $(4,0)$ on $\mathbb{B}_H$, $(0,4)$ on $\mathbb{B}_{iH}$, $(3,1)$ on $\mathbb{B}_\Phi$ and $(1,3)$ on $\mathbb{B}_\Psi$, so only the Hermitian and anti-Hermitian subspaces carry an indefinite norm.

## The Product Leaves the Slice

The slice is not a subalgebra. For $X=ip_0e_t+\vec p$ and $Y=iq_0e_t+\vec q$ in $\mathbb{B}_\Phi$,
$$
XY=-p_0q_0-\vec p\cdot\vec q+i p_0\vec q+i q_0\vec p+\vec p\times\vec q .
$$
The antisymmetric and symmetric parts separate:
$$
XY-YX=2\,\vec p\times\vec q\in\mathbb{B}_\Phi,
$$
$$
XY+YX=-2(p_0q_0+\vec p\cdot\vec q)e_t+2i(p_0\vec q+q_0\vec p)\in\mathbb{B}_\Psi .
$$
So the commutator closes in $\mathbb{B}_\Phi$ and the anticommutator closes in $\mathbb{B}_\Psi$, while the product itself closes in neither. The one-sided multiplication $L_Q$ or $R_Q$ by a non-scalar $Q$ leaves the slice: $QX$ is anti-Hermitian for every $X\in\mathbb{B}_\Phi$ only if $Q$ is a real multiple of $e_t$.

## The Lie Algebra

With the commutator, the centre is $i\mathbb{R}e_t$ and the derived algebra is the vector block $B_1=\mathbb{R}^3$ with bracket $2\vec p\times\vec q$. Rescaling the basis of $B_1$ by $\frac12$ gives the bracket $\vec u\times\vec v$ of $\mathfrak{su}(2)$, so
$$
\mathbb{B}_\Phi\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)\cong\mathfrak{u}(2).
$$
Under the matrix image $\mathbb{B}\cong M_2(\mathbb{C})$, $\mathbb{B}_\Phi$ is the space of anti-Hermitian matrices, which is $\mathfrak{u}(2)$. The anticommutator is not a second product of the slice: its image lies in $\mathbb{B}_\Psi$, and no symmetric plain product closes in $\mathbb{B}_\Phi$.

## No Idempotent and No Square-Zero Element

**Proposition (no material idempotent).** If $X\in\mathbb{B}_\Phi$ satisfies $X^2=X$, then $X=0$.

*Proof.* $X^2=-(p_0^2+|\vec p|^2)e_t+2ip_0\vec p$ has zero $B_1$ part, since its scalar part lies in $\mathbb{R}e_t$ and its vector part in $i\mathbb{R}^3$; the $B_1$ part of $X$ is $\vec p$, so $\vec p=0$. Then $X^2=-p_0^2e_t$ and $X=ip_0e_t$ lie in complementary blocks $A_1$ and $A_2$, so $X^2=X$ forces $p_0=0$ and $X=0$. $\square$

**Proposition (no material nilpotent).** If $X\in\mathbb{B}_\Phi$ satisfies $X^2=0$, then $X=0$.

*Proof.* Scalar part $-p_0^2-|\vec p|^2=0$ forces $p_0=0$ and $\vec p=0$. $\square$

The same formula shows that the scalar part of every material square is non-positive; this is used twice later, in the squaring map (article 3) and in the absence of a material root of $e_t$ (article 8).

## Limits

This article is algebraic: it defines the slice, the four conjugations and the Lie algebra, and it proves the two absences. It says nothing about the forms on the slice (article 2), about the strata (article 4) or about the congruence action (article 5); the word "material" is the sector name and does not import any physical interpretation. The statement that the four conjugations preserve the slice is a statement about the algebra; no reading of the slice as a physical space is used or claimed.

## Summary

The material sector is $A_2\oplus B_1=\{ip_0e_t+\vec p\}$ with basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$, and the four conjugations act by the four sign patterns $(+,+),(+,-),(-,+),(-,-)$. The product leaves the slice, the commutator closes to $\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)$ and the anticommutator closes to $\mathbb{B}_\Psi$. There is no non-zero idempotent and no non-zero square-zero element in the slice.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A_1,A_2,B_1,B_2$ | $\mathbb{R}e_t$, $i\mathbb{R}e_t$, $\mathbb{R}^3$, $i\mathbb{R}^3$ |
| $X=ip_0e_t+\vec p$ | material element |
| ${}^{*},{}^{\natural},\bar{\cdot}$ | Hermitian, quaternion and coefficient conjugation |
| $\mathbb{B}_\Phi$ | material sector $A_2\oplus B_1$ |
| $N$ | quaternionic norm $\mathrm{Sc}(Q^{\natural}Q)$; signature $(3,1)$ on $\mathbb{B}_\Phi$ |

## Further Reading

- [The Four Conjugations](the-four-conjugations.html). The Klein group of conjugations of the algebra.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html). The four blocks and the six subspaces.
- [The Plain Bilinear Product](the-plain-bilinear-product.html). The plain product and its symmetric form.
- [Operators Acting on One Side](operators-acting-on-one-side.html). One-sided multiplications and their failure to preserve a slice.
- [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html). The four forms on the slice.
