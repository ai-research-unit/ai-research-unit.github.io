# __The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector__

## Introduction

The material sector is the anti-Hermitian slice $\mathbb{B}_\Phi=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\}$ of the biquaternion algebra. This article fixes the element, the four conjugations and the four real coordinate blocks, the six remarkable subspaces and their intersections with the slice, the product rules that leave and re-enter the slice, the Lie algebra structure $\mathbb{B}_\Phi\cong\mathfrak{u}(2)$, and the adjoint action, the weights and the carriers of that Lie algebra. It ends with the four strata of regularity and radiality and the scaled idempotents on the null cone: in particular the slice has no non-zero idempotent and no non-zero square-zero element, while every non-zero lightlike material element is the imaginary multiple of a rank-one Hermitian idempotent.

The article is the merge of the former element/conjugations article and the former representations/adjoint-action article. The representation sources are the spin-representation and carrier articles of the Biquaternions Algebra category, in particular [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html), [Spin Representations of the Orthogonal Lie Algebra with Inner Conjugation](spin-representations-of-the-orthogonal-lie-algebra-with-inner-conjugation.html) and [From the Spin to the Carriers and the Closures](from-the-spin-to-the-carriers-and-the-closures.html). The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the Hermitian and the anti-Hermitian subspaces, the star and the slice | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four conjugations as sign patterns | [The Four Conjugations](the-four-conjugations.html) |
| the centre, the vector subspace and the block decomposition | [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html) |
| the products and forms restricted to the six subspaces | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the spin-one carrier and the anti-Hermitian split | [The Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html) |
| the spin carrier and its closure | [From the Spin to the Carriers and the Closures](from-the-spin-to-the-carriers-and-the-closures.html) |
| the potency classes and the four strata | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the scaled idempotent stratum | [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html) |

## The Element and the Coordinate Blocks

Write every element of $\mathbb{B}$ in the four real blocks
$$
\tilde Q=Q_te_t+(\vec q+i\vec q'),\qquad Q_t=q_t+iq'_t,\qquad q_t,q'_t\in\mathbb{R},\qquad \vec q,\vec q'\in\mathbb{R}^3,
$$
and put
$$
A_1=\mathbb{R}e_t,\qquad A_2=i\mathbb{R}e_t,\qquad B_1=\mathbb{R}^3,\qquad B_2=i\mathbb{R}^3 .
$$
The algebra has real dimension eight and every remarkable subspace is a sum of two of the four blocks. The star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ is the Hermitian conjugation. On the coordinate blocks it acts by
$$
{}^{*}: (q_t,q'_t,\vec q,\vec q')\mapsto (q_t,-q'_t,-\vec q,\vec q'),
$$
because the coefficient conjugation negates $q'_t,\vec q,\vec q'$ and the quaternion conjugation negates $\vec q,\vec q'$. Hence
$$
\mathbb{B}_\Phi=\{q'_t\in\mathbb{R}:\ q_t=0,\ \vec q'=0\}=A_2\oplus B_1,
$$
and with the material coordinates
$$
\tilde Q_1=iq'_{1t}e_t+\vec q_1,\qquad q'_{1t}\in\mathbb{R},\qquad \vec q_1=q_{1x}\vec e_x+q_{1y}\vec e_y+q_{1z}\vec e_z,\qquad \vec q_1\in\mathbb{R}^3,
$$
the real basis is $(ie_t,\vec e_x,\vec e_y,\vec e_z)$. The Hermitian complement is $\mathbb{B}_\Psi=A_1\oplus B_2=\{q_te_t+i\vec q'\}$. Multiplication by the central $i$ is a complex structure $J$ on $\mathbb{B}$ and maps $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$; in particular $\mathbb{B}_\Phi$ is a real form of real dimension four, not a complex two-dimensional subspace.

## The Four Conjugations on the Slice

The four conjugations of $\mathbb{B}$ are the quaternion conjugation ${}^{\natural}$, the coefficient conjugation $\bar{\cdot}$, the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and the anti-Hermitian conjugation $\flat=-{}^{*}$. Together with the identity, the first three form the Klein group $G=\{\mathrm{id},{}^{\natural},\bar{\cdot},{}^{*}\}$; all four preserve $\mathbb{B}_\Phi$, and on the two blocks $A_2$ and $B_1$ they act by the four sign patterns:

| conjugation | on $A_2=i\mathbb{R}e_t$ | on $B_1=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$ | pattern |
|---|---|---|---|
| ${}^{\natural}$ | $i q'_{1t}e_t\mapsto i q'_{1t}e_t$ | $\vec q_1\mapsto-\vec q_1$ | $(+,-)$ |
| $\bar{\cdot}$ | $i q'_{1t}e_t\mapsto-i q'_{1t}e_t$ | $\vec q_1\mapsto\vec q_1$ | $(-,+)$ |
| ${}^{*}$ | $iq'_{1t}e_t\mapsto-iq'_{1t}e_t$ | $\vec q_1\mapsto-\vec q_1$ | $(-,-)$ |
| $\flat=-{}^{*}$ | $iq'_{1t}e_t\mapsto iq'_{1t}e_t$ | $\vec q_1\mapsto\vec q_1$ | $(+,+)$ |

The fixed spaces of the three non-identity elements ${}^{\natural},\bar{\cdot},{}^{*}$ of $G$ are the three intersections of the slice with the centre, quaternion and Hermitian subspaces: ${}^{\natural}$ fixes $i\mathbb{R}e_t$, $\bar{\cdot}$ fixes $B_1$, and ${}^{*}$ fixes only the origin; the fourth conjugation $\flat$ fixes the slice pointwise.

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

The slice is not a subalgebra. For $\tilde Q_1=iq'_{1t}e_t+\vec q_1$ and $\tilde Q_2=iq'_{2t}e_t+\vec q_2$ in $\mathbb{B}_\Phi$,
$$
\tilde Q_1\tilde Q_2=-q'_{1t}q'_{2t}-\vec q_1\cdot\vec q_2+i q'_{1t}\vec q_2+i q'_{2t}\vec q_1+\vec q_1\times\vec q_2 .
$$
The antisymmetric and symmetric parts separate:
$$
\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1=2\,\vec q_1\times\vec q_2\in\mathbb{B}_\Phi,
$$
$$
\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1=-2(q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2)e_t+2i(q'_{1t}\vec q_2+q'_{2t}\vec q_1)\in\mathbb{B}_\Psi .
$$
So the commutator closes in $\mathbb{B}_\Phi$ and the anticommutator closes in $\mathbb{B}_\Psi$, while the product itself closes in neither. The one-sided multiplication $L_{\tilde Q}$ or $R_{\tilde Q}$ by a non-scalar $\tilde Q$ leaves the slice: $\tilde Q\tilde Q_1$ is anti-Hermitian for every $\tilde Q_1\in\mathbb{B}_\Phi$ only if $\tilde Q$ is a real multiple of $e_t$.

## The Lie Algebra

With the commutator, the centre is $i\mathbb{R}e_t$ and the derived algebra is the vector block $B_1=\mathbb{R}^3$ with bracket $2\vec q_1\times\vec q_2$. Rescaling the basis of $B_1$ by $\frac12$ gives the bracket $\vec u\times\vec v$ of $\mathfrak{su}(2)$, so
$$
\mathbb{B}_\Phi\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)\cong\mathfrak{u}(2).
$$
Under the matrix image $\mathbb{B}\cong M_2(\mathbb{C})$, $\mathbb{B}_\Phi$ is the space of anti-Hermitian matrices, which is $\mathfrak{u}(2)$. The anticommutator is not a second product of the slice: its image lies in $\mathbb{B}_\Psi$, and no symmetric plain product closes in $\mathbb{B}_\Phi$. The general axioms of a Lie algebra and of a Jordan algebra, and the admissibility conditions on the antisymmetric and symmetric halves of a product, are [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html).

## The Four Strata and the Scaled Idempotents

The square of a material element is recorded by the product formula:
$$
\tilde Q_1^2=-(q'_{1t}{}^2+|\vec q_1|^2)e_t+2iq'_{1t}\vec q_1\in\mathbb{B}_\Psi .
$$
Every non-zero material square therefore has strictly negative real scalar part, and its vector part is purely imaginary. The two quadratic predicates
$$
N(\tilde Q_1)=-q'_{1t}{}^2+|\vec q_1|^2,\qquad B^2(\tilde Q_1)=|\vec q_1|^2
$$
cut the slice into the four strata of regularity and radiality, and the potency theorem of the biquaternion category assigns the shape of each stratum:

| stratum | condition on $(q'_{1t},\vec q_1)$ | potency |
|---|---|---|
| $\Sigma_{11}$ regular radial | $N\neq0,\ \vec q_1\neq0$ | apotent |
| $\Sigma_{10}$ regular non-radial | $q'_{1t}\neq0,\ \vec q_1=0$ | scaled unipotent |
| $\Sigma_{01}$ non-regular radial | $q'_{1t}{}^2=|\vec q_1|^2,\ \vec q_1\neq0$ | scaled idempotent |
| $\Sigma_{00}$ non-regular non-radial | $q'_{1t}=0,\ \vec q_1=0$ | nilpotent |

The relevant shape in the material slice is the **scaled idempotent**. For every $\tilde Q_1\in\mathbb{B}_\Phi$,
$$
\tilde Q_1^2-2iq'_{1t}\tilde Q_1=-N(\tilde Q_1)e_t,
\qquad\text{hence}\qquad
\tilde Q_1^2=2iq'_{1t}\tilde Q_1\ \Longleftrightarrow\ N(\tilde Q_1)=0 .
$$
If $\tilde Q_1\neq0$ lies on the null cone $\mathcal{N}_\Phi=\{\tilde Q_1\in\mathbb{B}_\Phi\setminus\{0\}:N(\tilde Q_1)=0\}$, then $q'_{1t}=\pm|\vec q_1|\neq0$ and $\vec n=\vec q_1/q'_{1t}\in S^2$, so
$$
\tilde Q_1=2iq'_{1t}\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n),\qquad
\tilde\Pi_{\mathrm{id},--}(\vec n)^2=\tilde\Pi_{\mathrm{id},--}(\vec n).
$$
The shape $\tilde\Pi_{\mathrm{id},--}(\vec n)$ is a rank-one Hermitian idempotent of the informational sector; the coefficient $\alpha=2iq'_{1t}$ is purely imaginary and non-zero, and the rescaling scalar is $\alpha^{-1}=1/(2iq'_{1t})$. Thus the non-zero lightlike material elements are exactly the scaled idempotents $\alpha\tilde\Pi_{\mathrm{id},--}(\vec n)$: they form the non-regular radial stratum $\Sigma_{01}=\mathcal{N}_\Phi$, the double null cone with apex removed, with the two sheets distinguished by the sign of $q'_{1t}$.

The two plain absences follow directly from the same square formula. There is no non-zero idempotent and no non-zero square-zero element in $\mathbb{B}_\Phi$: the vector part of $\tilde Q_1^2=\tilde Q_1$ forces $\vec q_1=0$ and the scalar part then gives $q'_{1t}=0$, while $\tilde Q_1^2=0$ forces $q'_{1t}=0$ and $\vec q_1=0$, so $\Sigma_{00}=\{0\}$. The idempotent shapes are not absent from the algebra; they lie in the informational sector, and their imaginary multiples are the scaled idempotents of $\Sigma_{01}$.

The scalar part of every material square is non-positive, and is zero only at $\tilde Q_1=0$; this is used in the squaring map (article 3) and in the absence of a material root of $e_t$ (article 8).

## The Lie Algebra Decomposition and the Adjoint Action

The centre of $\mathbb{B}_\Phi$ under the commutator is the imaginary scalar line $\mathfrak{z}=\mathbb{R}(ie_t)$, since $[ie_t,\tilde Q_2]=0$ for every $\tilde Q_2$. The derived algebra is the vector carrier
$$
[\mathbb{B}_\Phi,\mathbb{B}_\Phi]=\mathfrak{k}=\mathbb{R}^3,
$$
because cross products of vector parts span $\mathbb{R}^3$. Hence
$$
\mathbb{B}_\Phi=\mathfrak{z}\oplus\mathfrak{k}\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)\cong\mathfrak{u}(2).
$$
The isomorphism $\mathfrak{k}\to\mathfrak{su}(2)$ is $\vec q_1\mapsto 2\vec q_1\times(\cdot)$ in the vector representation; the factor $2$ is the commutator normalisation. The Killing form of $\mathfrak{u}(2)$ is degenerate on $\mathfrak{z}$ and negative definite on $\mathfrak{k}$.

### The Adjoint Action

For $\tilde Q_1=iq'_{1t}e_t+\vec q_1$ and $\tilde Q_2=iq'_{2t}e_t+\vec q_2$,
$$
\operatorname{ad}_{\tilde Q}(\tilde Q_2)=[\tilde Q_1,\tilde Q_2]=2\,\vec q_1\times\vec q_2 .
$$
The scalar parts are invisible: $\operatorname{ad}_{\tilde Q}$ depends only on $\vec q_1$, vanishes for $\tilde Q_1\in\mathfrak{z}$, and preserves both $\mathfrak{z}$ and $\mathfrak{k}$. On $\mathfrak{k}$ it is the rotation operator $\vec q_2\mapsto2\vec q_1\times\vec q_2$, which is skew for the Euclidean form $\vec q_2\cdot\vec q_2$: $\vec q_1\times\vec q_2$ is orthogonal to $\vec q_2$. Under the adjoint group $U(2)$ the orbit of a non-zero element $\vec q_1\in\mathfrak{k}$ is the two-sphere of radius $|\vec q_1|$ centred at $0$; an element with $\vec q_1=0$ has a point orbit.

### Weights

Complexify the vector carrier, $\mathfrak{k}_{\mathbb C}=\mathbb{C}^3$, and choose a Cartan direction, say the line of $\vec e_z$ in $\mathfrak{k}$. The operator $\operatorname{ad}_{\vec e_z}$ acts on the basis $\vec e_x,\vec e_y,\vec e_z$ by
$$
\vec e_z\times\vec e_x=\vec e_y,\qquad
\vec e_z\times\vec e_y=-\vec e_x,\qquad
\vec e_z\times\vec e_z=0.
$$
On the complex combinations $\vec e_x+i\vec e_y$ and $\vec e_x-i\vec e_y$ it is diagonal:
$$
\operatorname{ad}_{\vec e_z}(\vec e_x+i\vec e_y)=-2i(\vec e_x+i\vec e_y),\qquad
\operatorname{ad}_{\vec e_z}(\vec e_x-i\vec e_y)=2i(\vec e_x-i\vec e_y),\qquad
\operatorname{ad}_{\vec e_z}(\vec e_z)=0.
$$
The weights are $-2i$, $+2i$ and $0$; up to the factor $2$ and the central $i$ of the commutator normalisation they are the weights $-1$, $+1$, $0$ of the spin-one representation. The central line $\mathfrak{z}$ carries the zero weight only. The adjoint representation of $\mathbb{B}_\Phi$ is therefore the sum of the trivial representation on $\mathfrak{z}$ and the spin-one representation on $\mathfrak{k}$.

### The Three Carriers

The carrier roster of the algebra has dimensions $1$, $2$, $3$ for spins $0$, $\frac12$, $1$:

| carrier | dimension | spin | action |
| --- | ---: | ---: | --- |
| the line $\mathbb{R}e_t$ | $1$ | $0$ | trivial |
| the plane $\Sigma(\vec u)$ | $2$ | $\frac12$ | left multiplication about its axis |
| the vector part $\mathfrak{k}$ | $3$ | $1$ | conjugation and commutator |

The material slice takes the spin-one carrier $\mathfrak{k}$ and adjoins the central line $\mathfrak{z}=i\mathbb{R}e_t$; the resulting four-dimensional Lie algebra is $\mathfrak{u}(2)$. The adjoint action on $\mathbb{B}_\Phi$ uses only the spin-one block $\mathfrak{k}$; the spin-$\frac12$ carrier belongs to the spinor plane and is not a subrepresentation of the adjoint action of $\mathbb{B}_\Phi$ on itself. The identity $2s+1=\dim_{\mathbb{R}}(\text{carrier})$ holds on the carrier column and not on the closures.

## Limits

This article is algebraic: it defines the slice, the four conjugations, the product split, the Lie algebra, the adjoint action, the weights and the carriers, and it records the stratum partition and the scaled idempotents of the null cone. It does not develop the forms on the slice (the forms article), the full stratum geometry (the four-strata article) or the congruence action (the congruence-and-orbits article); the potency classification is quoted from the biquaternion category. The representations are real Lie-algebra representations of the four-dimensional real Lie algebra $\mathbb{B}_\Phi$: no quantum mechanics, no particle multiplets, no spin-statistics and no unitary or positive structure is assumed. The weights are eigenvalues of a real-linear operator after complexification and carry no probabilistic reading. The word "material" is the sector name and does not import any physical interpretation; the statement that the four conjugations preserve the slice is a statement about the algebra, and no reading of the slice as a physical space is used or claimed.



## Summary

The material sector is $A_2\oplus B_1=\{iq'_{1t}e_t+\vec q_1\}$ with basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$, and the four conjugations act by the four sign patterns $(+,+),(+,-),(-,+),(-,-)$. The product leaves the slice, the commutator closes to $\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)$ and the anticommutator closes to $\mathbb{B}_\Psi$. The potency theorem of the four strata gives: $\Sigma_{11}$ apotent, $\Sigma_{10}$ scaled unipotent, $\Sigma_{01}$ scaled idempotent and $\Sigma_{00}=\{0\}$ nilpotent. The relevant shapes in the slice are the scaled idempotents $\tilde Q_1=2iq'_{1t}\tilde\Pi_{\mathrm{id},--}(\vec n)$ with $\vec n\in S^2$ and $\alpha=2iq'_{1t}\in i\mathbb{R}^{\times}$; there is no non-zero idempotent and no non-zero square-zero element in the slice.

In the Lie-algebra structure, $\mathbb{B}_\Phi$ is $\mathfrak{u}(1)\oplus\mathfrak{su}(2)$ with centre $i\mathbb{R}e_t$ and derived algebra $\mathfrak{k}=\mathbb{R}^3$. The adjoint action vanishes on the centre and acts on $\mathfrak{k}$ by $2\vec q_1\times\cdot$, whose complexified weights are $-2i$, $+2i$, $0$, the spin-one weights $-1$, $+1$, $0$ up to normalisation. The adjoint representation is the trivial line plus the spin-one carrier; the spin-$\frac12$ carrier is not part of it.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A_1,A_2,B_1,B_2$ | $\mathbb{R}e_t$, $i\mathbb{R}e_t$, $\mathbb{R}^3$, $i\mathbb{R}^3$ |
| $\tilde Q_1=iq'_{1t}e_t+\vec q_1$ | material element |
| ${}^{*},{}^{\natural},\bar{\cdot}$ | Hermitian, quaternion and coefficient conjugation |
| $\mathbb{B}_\Phi$ | material sector $A_2\oplus B_1$ |
| $N$ | quaternionic norm $\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$; signature $(3,1)$ on $\mathbb{B}_\Phi$ |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | the four strata of regularity and radiality |
| $\tilde\Pi_{\mathrm{id},--}(\vec n)$ | $\tfrac12(e_t-i\vec n)$, rank-one Hermitian idempotent |
| $\mathfrak{u}(2)$ | the material Lie algebra under the commutator |
| $\mathfrak{z}=i\mathbb{R}e_t$ | the centre |
| $\mathfrak{k}=\mathbb{R}^3$ | the derived algebra and spin-one carrier |
| $\operatorname{ad}_{\tilde Q}(\tilde Q_2)=[\tilde Q_1,\tilde Q_2]$ | the adjoint action |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Four Conjugations](the-four-conjugations.html). The four conjugations and the Klein group they form with the identity.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html). The four blocks and the six subspaces.
- [The Plain Bilinear Product](the-plain-bilinear-product.html). The plain product and its symmetric form.
- [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html). The Lie and Jordan axioms and the admissibility conditions on the halves.
- [Operators Acting on One Side](operators-acting-on-one-side.html). One-sided multiplications and their failure to preserve a slice.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The potency classes and their match with the four strata.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html). The scaled idempotents and their parametrisation.
- [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html). The four forms on the slice.

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Element, the Conjugations, the Lie Algebra and the Adjoint Action in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html). The commutator and the derived algebra.
- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The carrier roster and the spin-one carrier.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The group action on the slice.