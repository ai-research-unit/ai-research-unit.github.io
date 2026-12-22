# __The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector__

## Introduction

The biquaternion algebra carries three carrier spaces, of spins $0$, $\frac12$ and $1$. The material sector uses the third: the real vector carrier $\mathfrak{k}=\mathbb{R}^3$ of real dimension three, whose closure is the anti-Hermitian slice $\mathbb{B}_\Phi$. This article lists the carrier roster, describes the spin-one carrier and its spectrum, treats the zero-divisor cone of the algebra and its two strata, shows that the material slice meets only the idempotent-type stratum, states the lightlike idempotent identity, and records the annihilators of a lightlike element.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the carrier roster, the carriers and the closures | [From the Spin to the Carriers and the Closures](from-the-spin-to-the-carriers-and-the-closures.html) |
| the spin-one carrier | [The Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html) |
| the zero divisors, annihilators and invertibles | [Non-Regular Elements in the Biquaternion Algebra: Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html) |
| the annihilators in the biquaternion algebra | [The Scalar $N$ and the Annihilators in the Biquaternion Algebra](the-scalar-n-and-the-annihilators-in-the-biquaternion-algebra.html) |
| the topology of the zero-divisor cone | [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html) |
| the algebraic norm of the quaternionic product | [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) |

## The Carrier Roster

The three carriers are defined by three actions and have three dimensions:

| carrier | real dimension | spin | action | closure | closure dimension |
|---|---:|---:|---|---|---:|
| the line $\mathbb{R}e_t$ | $1$ | $0$ | trivial | the centre $\mathbb{C}e_t$ | $2$ |
| the plane $\Sigma(\vec u)$ | $2$ | $\frac12$ | left multiplication about its own axis | the minimal ideal, then $\mathbb{B}$ | $4$, then $8$ |
| the vector part $\mathfrak{k}$ | $3$ | $1$ | conjugation | the anti-Hermitian slice $\mathbb{B}_\Phi$ | $4$ |

The identity $2s+1=\dim_{\mathbb{R}}(\text{carrier})$ holds on the carrier column and only there: it counts the carrier, not the closure. The material sector takes the last row.

## The Spin-One Carrier and Its Closure

The spin-one carrier is
$$
\mathfrak{k}=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}=\mathbb{R}^3,
$$
the vector part of the slice. On it the norm is positive definite,
$$
N(\vec v)=\vec v\cdot\vec v=|\vec v|^2,
$$
because $\vec v^{\natural}=-\vec v$ and $\vec v^{\natural}\vec v=-\vec v^2=|\vec v|^2e_t$. It is the only carrier on which the multiplicative norm is definite, and every non-zero element of $\mathfrak{k}$ is invertible.

The closure of $\mathfrak{k}$ is the anti-Hermitian slice $\mathbb{B}_\Phi=\mathfrak{k}\oplus i\mathbb{R}e_t$, obtained by adjoining the imaginary scalar line. The closure is not a subalgebra under the plain product, but it is closed under the commutator, and $[\mathbb{B}_\Phi,\mathbb{B}_\Phi]=\mathfrak{k}$; the vector square $\vec v^2=-|\vec v|^2e_t$ shows why the scalar direction must be adjoined for a representation. Under conjugation by a unitary element $\tilde U$, $\vec v\mapsto\tilde U\vec v\tilde U^*$, the generator $\frac12\vec u_{\mathrm r}$ acts by the cross product with the axis $\vec u_{\mathrm r}$; its weights are $\{+1,-1,0\}$, with weight $0$ along the axis and weights $\pm1$ on the complexified orthogonal plane, so a full turn acts as $+1$ and the carrier is spin one. The dimensions agree: $2s+1=3=\dim_{\mathbb{R}}\mathfrak{k}$.

## The Zero-Divisor Cone in the Algebra

An element $Q\in\mathbb{B}$ is a zero divisor exactly when $N(Q)=0$, and $Q$ is invertible exactly when $N(Q)\neq0$. The cone
$$
\mathcal{N}=\{Q\in\mathbb{B}\setminus\{0\}:N(Q)=0\}
$$
is a complex cone of complex dimension three and real dimension six, and it splits by the scalar coordinate $Q_t$:
- the **pure stratum** $Q_t=0$: the square-zero elements, $Q^2=0$, of complex dimension two (real dimension four);
- the **non-pure stratum** $Q_t\ne0$: the non-zero complex multiples of the idempotents, of complex dimension three.

The ambient cone is the union of the two strata, and the first is the nilpotent stratum in the matrix image.

## The Slice Meets Only the Idempotent-Type Stratum

On the material slice $Q_t=ip_0$, so $Q_t=0$ forces $p_0=0$; then $N(Q)=|\vec p|^2$ and $N(Q)=0$ forces $\vec p=0$. Hence
$$
\mathcal{N}\cap\mathbb{B}_\Phi=\mathcal{N}_\Phi\cup\{0\},
$$
the material null cone, and the pure stratum meets the slice only at the origin. Every non-zero material zero divisor is of idempotent type. This is the cone-level form of the absence of non-zero square-zero material elements proved in [The Element, the Conjugations and the Lie Algebra in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html); the absence of material nilpotents is a consequence of the scalar part of a material square being non-positive, not a gap in the classification.

## The Lightlike Idempotent Identity

For a non-zero lightlike element $X=ip_0e_t+\vec p$, the equation $N(X)=0$ gives $p_0=\pm|\vec p|$. If $\vec p\neq0$, write $\vec n=\vec p/p_0\in S^2$; then $\vec p=p_0\vec n$, and
$$
X=2ip_0\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad \tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n).
$$
The element $\tilde\Pi_{\mathrm{id},--}(\vec n)$ is a rank-one Hermitian idempotent with $N(\tilde\Pi_{\mathrm{id},--})=0$ and $\tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$; the other rank-one idempotent is $\tilde\Pi_{\mathrm{id},++}(\vec n)=\frac12(e_t+i\vec n)$. Thus the non-zero material null cone is the imaginary-scaled rank-one projective sphere:
$$
\mathcal{N}_\Phi=\{2ip_0\,\tilde\Pi_{\mathrm{id},--}(\vec n):p_0\in\mathbb{R}^{\times},\ \vec n\in S^2\}.
$$
The two sheets differ by the sign of $p_0$. This is the sharpest sense in which the two sectors meet: not through a symmetry of one sector, but through the identity $i\mathbb{B}_\Phi=\mathbb{B}_\Psi$, which carries the material cone onto the cone over the rank-one Hermitian idempotents.

## Annihilators

For a zero divisor $Q\ne0$, the left and right annihilators $\{Z:QZ=0\}$ and $\{Z:ZQ=0\}$ are distinct complex planes whose intersection, the two-sided annihilator, is the complex line $\mathbb{C}Q^{\natural}$. For a material lightlike $X=2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n)$, both annihilators are ideals of the reflected projector $\tilde\Pi_{\mathrm{id},++}(\vec n)$: the left annihilator is $\tilde\Pi_{\mathrm{id},++}\mathbb{B}$ and the right annihilator is $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$; their intersection is the complex line of $X^{\natural}$. The annihilators are attached to a null parameter; the kernel of the congruence there is the hyperplane described in article 5.

## Invertibility and the Complement of the Cone

The complement $\mathbb{B}_\Phi\setminus\mathcal{N}$ is the union of the two open regions $N<0$ (the two timelike components) and $N>0$ (the spacelike region). On it $N$ is a non-zero complex number, in fact real for the slice, and the inverse of $X$ is $X^{-1}=X^{\natural}/N(X)$: indeed $X^{\natural}X=N(X)e_t$ with $N(X)\in\mathbb{R}$ on the slice. So the invertible material elements carry a canonical inverse with real denominator, and the zero-divisor cone is exactly the set where that formula fails.

## Limits

The carriers are the algebraic carriers of the spin action and not elementary particles; the spins $0,\frac12,1$ are the dimensions of the representations, $2s+1$, and no dynamics is asserted. The zero-divisor cone is treated as an algebraic cone; its topology belongs to [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html). The idempotent identity links the two sectors by the central $i$; it is not an identification of the material and informational theories, and it does not put a state into the material slice.

## Summary

The carrier roster has the line of spin $0$, the plane of spin $\frac12$ and the vector part $\mathfrak{k}$ of spin $1$; the material sector uses $\mathfrak{k}=\mathbb{R}^3$, with $N$ positive definite, and its closure under the commutator is $\mathbb{B}_\Phi$. The zero-divisor cone of the algebra splits into the square-zero pure stratum and the idempotent-type non-pure stratum; the material slice meets the cone in the light cone and meets the pure stratum only at the origin. Every non-zero lightlike element is $2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n)$; the annihilators are distinct complex planes intersecting in $\mathbb{C}X^{\natural}$; and $X^{-1}=X^{\natural}/N(X)$ off the cone.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathfrak{k}$ | the vector carrier $\mathbb{R}^3$ |
| $\mathcal{N}$ | the zero-divisor cone $\{Q\in\mathbb{B}\setminus\{0\}:N(Q)=0\}$ |
| $\mathcal{N}_\Phi$ | $\mathcal{N}\cap\mathbb{B}_\Phi=\{X\in\mathbb{B}_\Phi\setminus\{0\}:N(X)=0\}$, the punctured material null cone |
| $\tilde\Pi_{\mathrm{id},\pm\pm}(\vec n)$ | $\tfrac12(e_t\mp i\vec n)$, rank-one Hermitian idempotents |
| $\operatorname{Ann}(Q)$ | the two-sided annihilator $\mathbb{C}Q^{\natural}$ |

## Further Reading

- [From the Spin to the Carriers and the Closures](from-the-spin-to-the-carriers-and-the-closures.html). The carrier roster and the closure dimensions.
- [The Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html). The spin-one carrier and its generator.
- [Non-Regular Elements in the Biquaternion Algebra: Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html). The cone, the annihilators and the invertibles.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html). The cone as a topological object.
