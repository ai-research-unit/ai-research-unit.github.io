# __The Carriers, the Operators and the Zero-Divisor Cone in the Informational Sector__

----> <a href="../articles_physics_simplified/the-carriers-the-operators-and-the-zero-divisor-cone-in-the-informational-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Three things are collected in this article, and they are the three that decide how a state is carried on the informational slice.

1. **The carriers.** The algebra carries exactly three carrier spaces — the line $\mathbb{R}e_t$ of spin $0$, the plane $\Sigma(\vec n)$ of spin $\tfrac12$, and the vector part $\mathfrak{k}$ of spin $1$ — each with a closure. The informational sector uses the second: the spin-half carrier $\Sigma(\vec n)$ of real dimension two, whose closure is the Hermitian slice $\mathbb{B}_\Psi$ of real dimension four.
2. **The operators.** The one-sided multiplications $L_{\tilde Q}$ and $R_{\tilde Q_2}$ are the elementary operators of the algebra; the two-sided operators $L_{\tilde Q}R_{\tilde Q_2}$ are their products. On the slice, the one-sided multiplications do not stay inside; the congruence $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ does, and it is the change of description of a state.
3. **The zero-divisor cone.** The cone $N(\tilde Q)=0$ is the locus where multiplication fails. On the informational slice it is the cone over the pure-state sphere; and it is exactly the set of parameters for which the congruence is singular.

**The result in one line.** The spin-half carrier $\Sigma(\vec n)=\mathbb{C}\tilde\Pi_{\mathrm{id}}(\vec n)$ is the null plane of a rank-one Hermitian idempotent; its closure is $\mathbb{B}_\Psi$; the congruence by a $*$-unitary rotor preserves $H$ and acts on the state slice as rotations of the Bloch ball; the one-sided multiplications leave the slice; and the singular set of the congruence family is the zero-divisor cone $s_0^{2}=\lvert\vec s\rvert^{2}$, whose non-zero part consists of the complex multiples of the pure-state projectors and whose intersection with the state slice is the pure-state sphere.

**Why the three together.** A carrier without its closure is a vector space with no product; an operator without its singular locus is a map with no boundary; a cone without an operator is a set with no action. The three are the algebraic skeleton of the informational sector, and each of the three has a sharp failure that the others record. The material counterparts are in [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html).

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the carrier roster, the three carriers and the closures | [From the Spin to the Carriers and the Closures](../articles_maths/from-the-spin-to-the-carriers-and-the-closures.html) |
| the spin-half carrier, its plane, its closures and the two ideals | [Introduction to the Spin-Half Biquaternion Space](../articles_maths/the-spin-half-biquaternion-space.html) |
| the nullity of the idempotent, the plane and the ideals | [The Spin-Half Biquaternion Space and N Norm Regularity](../articles_maths/the-spin-half-biquaternion-space-and-n-norm-regularity.html) |
| the spectrum of the plane and the square-zero elements | [The Spin-Half Biquaternion Space and Spectral Regularity](../articles_maths/the-spin-half-biquaternion-space-and-spectral-regularity.html) |
| the two-sided operators, their composition, adjoint and isometries | [Operators Acting on Two Sides](../articles_maths/operators-acting-on-two-sides.html) |
| the one-sided operators and their adjoints | [Operators Acting on One Side](../articles_maths/operators-acting-on-one-side.html) |
| the zero divisors, the annihilators and the invertibles | [N-Degenerate Elements in the Biquaternion Algebra: the non-Invertibles (zero-divisors)](../articles_maths/n-degenerate-elements-in-the-biquaternion-algebra-the-non-invertibles-zero-divisors.html) |
| the norm, N-regularity and the criterion for invertibility | [N-Regularity and N-Degeneracy in the Biquaternion Algebra](../articles_maths/n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html) |
| the involution group and the block decomposition | [The Centre Subspace and the Vector Subspace](../articles_maths/the-centre-subspace-and-the-vector-subspace.html) |

## The Three Carriers and the Carrier of the Informational Sector

**The roster.** The three carriers are defined by three different actions and have three different dimensions:

| carrier | real dimension | spin | action | closure | closure dimension |
| --- | ---: | ---: | --- | --- | ---: |
| the line $\mathbb{R}e_t$ | $1$ | $0$ | trivial | the centre $\mathbb{C}e_t$ | $2$ |
| the plane $\Sigma(\vec n)$ | $2$ | $\tfrac12$ | left multiplication about its own axis | the minimal ideal, then $\mathbb{B}$ | $4$, then $8$ |
| the vector part $\mathfrak{k}$ | $3$ | $1$ | conjugation | the anti-Hermitian slice $\mathbb{B}_\Phi$ | $4$ |

The identity $2s+1=\dim_{\mathbb{R}}(\text{carrier})$ holds on the carrier column and only there: it counts the carrier, not the closure. The informational sector takes the second row.

**The spin-half carrier.** For a unit real axis $\vec n$ put

$$
\tilde\Pi_{\mathrm{id}}(\vec n)=\tfrac12\bigl(e_t+i\vec n\bigr),\qquad \lvert\vec n\rvert=1,\qquad
\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}},\qquad \tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}},\qquad N\bigl(\tilde\Pi_{\mathrm{id}}\bigr)=0 .
$$

The carrier is the two-real-dimensional complex line

$$
\Sigma(\vec n)=\mathbb{C}\,\tilde\Pi_{\mathrm{id}}(\vec n)=\operatorname{span}_{\mathbb{R}}\bigl\{\tilde\Pi_{\mathrm{id}}(\vec n),\ i\tilde\Pi_{\mathrm{id}}(\vec n)\bigr\}.
$$

It is null: every element is a complex multiple of an idempotent and has $N=0$; the real line $\mathbb{R}\tilde\Pi_{\mathrm{id}}(\vec n)$ is the Hermitian part of the carrier and the line $\mathbb{R}(i\tilde\Pi_{\mathrm{id}}(\vec n))$ is its material part. The carrier sits across the two slices: its Hermitian direction is the pure state of the axis $\vec n$, its imaginary multiple is a lightlike four-momentum. The null plane is the complex one-dimensional space of all multiples of a rank-one projector; in the matrix image it is the space of $2\times2$ matrices with image a fixed line, that is, rank one with a fixed right vector.

**Its closure.** The first closure is the four-real-dimensional Hermitian slice, reached by left multiplication by the whole algebra; the second closure splits the algebra by the pair of complementary idempotents and is the four-component spinor object. The dimension count is $2\to4$. The carrier is not a subalgebra: the square of $\tilde\Pi_{\mathrm{id}}(\vec n)$ is $\tilde\Pi_{\mathrm{id}}(\vec n)$ (it stays in the carrier), but the square of $i\tilde\Pi_{\mathrm{id}}(\vec n)$ is $-(\tilde\Pi_{\mathrm{id}})^{2}=-\tilde\Pi_{\mathrm{id}}$ (also in the carrier), while the product of the two null lines of complementary axes can leave the plane. The closure is needed because the rotations act on the pair of directions and not on one null line.

**What the informational sector does not use.** The spin-one carrier is the real vector triple $\mathfrak{k}=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$ of the material slice; the informational sector contains only its imaginary multiple $i\mathfrak{k}=B_2$, the imaginary vector block. The spin-zero carrier is the centre $\mathbb{R}e_t$, common to both sectors: it is the identity direction and the trace. The informational sector is the sector whose *field value space* is the closure of the spin-half carrier, $\mathbb{B}_\Psi=A_1\oplus B_2$.

**The spectrum.** The rotation generator $\tfrac12\vec u$ acts by the commutator on the imaginary vector block and by the congruence on the slice; on $\Sigma(\vec n)$ the action of the rotation about the axis $\vec n$ is the phase $e^{\pm i\theta/2}$, the two signs on the two null lines. A full turn $\theta=2\pi$ acts as $-1$ on the carrier: the carrier is spin $\tfrac12$ and not spin $1$. This is the two-valuedness of the spinor that the four-component closure carries; the carrier alone sees only the projective rotation.

## The Operators on the Slice

**One-sided.** $L_{\tilde Q}(X)=\tilde QX$ and $R_{\tilde Q_2}(X)=X\tilde Q_2$. On a Hermitian $X$,

$$
(L_{\tilde Q}X)^{*}=X^{*}\tilde Q^{*}=X\tilde Q^{*},
$$

which is Hermitian exactly when $X\tilde Q^{*}=\tilde QX$, that is when $\tilde Q^{*}X=\tilde QX$. Since $\tilde Q^{*}=\tilde Q$ for $\tilde Q$ in the slice, the one-sided multiplication $L_{\tilde Q}$ preserves the slice only when $\tilde Q$ commutes with $X$. For a general $\tilde Q$ the product $\tilde QX$ has an anti-Hermitian part. In particular $L_{ie_t}$ does not preserve the slice: it maps $\mathbb{B}_\Psi$ into the anti-Hermitian slice (for example $e_t\mapsto ie_t$). So the one-sided multiplications are not slice-preserving operators; only the real central multiplications do, and they are trivial rescalings. Multiplication by $i$ is the complex structure $J$ that exchanges the two slices, $\mathbb{B}_\Psi\to\mathbb{B}_\Phi$.

**Two-sided.** The general two-sided operator is $L_{\tilde Q}R_{\tilde Q_2}(X)=\tilde QX\tilde Q_2$. On the slice, the choice $\tilde Q_2=\tilde Q^{*}$ is the one that preserves it for every $\tilde Q$:

$$
\bigl(\tilde QX\tilde Q^{*}\bigr)^{*}=\tilde QX^{*}\tilde Q^{*}=\tilde QX\tilde Q^{*}\qquad(X^{*}=X).
$$

Write $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ for this congruence. It is the change of description of a state: the conjugation by an element, written on a general element, and it is the restriction of an inner automorphism when $\tilde Q^{*}=\tilde Q^{-1}$. The two-sided family as a whole is a cone of complex dimension seven, the products $L_{\tilde Q}R_{\tilde Q_2}$ modulo the scaling $(\lambda\tilde Q,\lambda^{-1}\tilde Q_2)$, with composition

$$
L_{\tilde Q}R_{\tilde Q_2}L_{\tilde Q_3}R_{\tilde Q_4}=L_{\tilde Q\tilde Q_3}R_{\tilde Q_4\tilde Q_2},
$$

the second slot reversed. The congruence subfamily is the diagonal $\tilde Q_2=\tilde Q^{*}$.

**Which congruences preserve which form.** Two conditions arise, and they are different:

- $N(\tilde Q)=\pm1$: then $N(\mathrm{Sd}_{\tilde Q}X)=N(\tilde Q)^{2}N(X)=N(X)$, because $N$ is multiplicative and $N(\tilde Q^{*})=N(\tilde Q)$ for real $N(\tilde Q)$. So the $N$-unit congruences preserve $N$ and the purity levels. In the matrix model $\det\tilde Q=N(\tilde Q)$, so $N(\tilde Q)=1$ is $\mathrm{SL}(2,\mathbb{C})$; its congruence on Hermitian matrices is not a channel: it changes the trace.
- $\tilde Q^{*}\tilde Q=e_t$: then $\mathrm{Sd}_{\tilde Q}$ is a unitary conjugation and preserves $H$, because $H$ is the Hermitian form associated with the Hilbert–Schmidt inner product $\tfrac12\mathrm{tr}(M^{*}M)$. The unitary group is the compact group $\mathrm{U}(2)$; modulo its central phase it is the rotation group of the Bloch ball. The unitary group is smaller than the $N$-unit group and is the group of the amplitude norm $H$.
- The Hermitian self-adjoint congruences are the parameters $\tilde Q^{*}=\tilde Q$; they preserve $N$ exactly when $N(\tilde Q)=\pm1$, which is the hyperboloid $s_0^{2}-\lvert\vec s\rvert^{2}=\pm1$, not a group. A unitary parameter is not Hermitian in general: $\tilde U=\cos\frac\theta2e_t+i\sin\frac\theta2\vec n$ is unitary, not Hermitian, unless $\theta=0$ or $\pi$.

So the slice carries two natural operator groups: the $N$-unit congruence group, which is the group preserving the determinant (on the state slice the group of maps moving states along purity spheres), and the unitary group, which is the group of the amplitude norm $H$ and acts on the state slice as rotations of the Bloch ball. The unitary group is the compact real form $\mathrm{SU}(2)/\{\pm1\}\cong\mathrm{SO}(3)$ on the state slice, of real dimension three; the full $N$-unit group is $\mathrm{SL}(2,\mathbb{C})$ of real dimension six.

**The adjoint and the self-adjoint congruences.** The plain adjoint of the two-sided family is $(L_{\tilde Q}R_{\tilde Q_2})^{\approx}=L_{\tilde Q_2}R_{\tilde Q}$: it exchanges the two parameters. The congruence $\mathrm{Sd}_{\tilde Q}$ has $\tilde Q_2=\tilde Q^{*}$; the parameter pair is $(Q,Q^{*})$, so the adjoint exchanges $Q$ and $Q^{*}$. It is self-adjoint exactly on the $Q$ with $Q=Q^{*}$ (Hermitian), which are precisely the elements of the informational slice. The congruence by a Hermitian $\tilde Q$ is self-adjoint; that is the operator-theoretic face of the slice being the fixed set of ${}^{*}$.

**The action on the Bloch vector.** Write $\tilde U=\cos\frac\theta2\,e_t+i\sin\frac\theta2\,\vec n$ with $\lvert\vec n\rvert=1$; then $\tilde U^{*}\tilde U=e_t$ and $N(\tilde U)=\cos^{2}\frac\theta2+\sin^{2}\frac\theta2=1$. For $\tilde\rho=\tfrac12(e_t+i\vec s_{\mathrm B})$,

$$
\mathrm{Sd}_{\tilde U}(\tilde\rho)=\tfrac12\bigl(e_t+i\,R_{\vec n}(\theta)\vec s_{\mathrm B}\bigr),
$$

with $R_{\vec n}(\theta)$ the rotation of $\mathbb{R}^{3}$ about $\vec n$ by the angle $\theta$. The map $\tilde U\mapsto R$ is two-to-one: $\tilde U$ and $-\tilde U$ give the same rotation, which is the spinor double cover. The state slice is the ball $\lvert\vec s_{\mathrm B}\rvert\le1$; the congruence rotates the ball, preserving the radius and hence both $N$ and $H$. The group acting effectively on the ball is $\mathrm{SO}(3)$, not $\mathrm{SU}(2)$.

**An operator that is not an isometry of either form.** For general $\tilde Q$ with $N(\tilde Q)\ne0$ and $\tilde Q^{*}\tilde Q\ne e_t$ — for instance a non-unitary Hermitian element, such as a real scale times $e_t$ or a boost-type element — the congruence preserves neither $N$ nor $H$: it multiplies $N$ by $N(\tilde Q)^{2}$ and the Hilbert–Schmidt form by a positive factor. The congruence is the general change of description of the algebra; isometries are the two subgroups. In the matrix model this is the congruence $M\mapsto QMQ^{*}$ with $Q\in\mathrm{SL}(2,\mathbb{C})$, which is the Lorentz action on the space of Hermitian $2\times2$ matrices and not a quantum channel.

## The Singular Locus and the Kernel

**Invertibility of the congruence.** $\mathrm{Sd}_{\tilde Q}$ is the composition of left and right multiplications by $\tilde Q$ and $\tilde Q^{*}$. Left multiplication by $\tilde Q$ is invertible exactly when $\tilde Q$ is invertible, that is when $N(\tilde Q)\ne0$; when $N(\tilde Q)=0$ and $\tilde Q\ne0$ it is neither injective nor surjective. The same holds for the right multiplication. Hence

$$
\mathrm{Sd}_{\tilde Q}\text{ is invertible on }\mathbb{B}_\Psi\iff N(\tilde Q)\ne0.
$$

For $N(\tilde Q)=0$ with $\tilde Q\ne0$ the map is singular; for $\tilde Q=0$ it is zero.

**The rank drop at a null parameter.** Take a non-zero null element of the Hermitian slice, $s_0=\lvert\vec s\rvert>0$ (the other sheet is $s_0<0$). Write $\vec s=s_0\vec n$ with $\lvert\vec n\rvert=1$. Then

$$
\tilde Q=s_0e_t+i s_0\vec n=2s_0\,\tilde\Pi_{\mathrm{id}}(\vec n),\qquad \tilde\Pi_{\mathrm{id}}(\vec n)=\tfrac12(e_t+i\vec n),
$$

and $\tilde\Pi_{\mathrm{id}}(\vec n)$ is a rank-one Hermitian idempotent. Since $\tilde Q^{*}=\tilde Q$,

$$
\mathrm{Sd}_{\tilde Q}(X)=4s_0^{2}\,\tilde\Pi_{\mathrm{id}}X\tilde\Pi_{\mathrm{id}}.
$$

The image is the real line $\mathbb{R}\tilde\Pi_{\mathrm{id}}$ of the pure-state projector: for any Hermitian $X$, the product $\tilde\Pi_{\mathrm{id}}X\tilde\Pi_{\mathrm{id}}$ is a real scalar multiple of the rank-one matrix $\tilde\Pi_{\mathrm{id}}$, and the scalar is $\operatorname{tr}(\tilde\Pi_{\mathrm{id}}X)=\langle\vec n|X|\vec n\rangle$, which is real. So the rank of $\mathrm{Sd}_{\tilde Q}$ on $\mathbb{B}_\Psi$ is $1$ and its kernel has real dimension $3$.

**Example.** Take $\vec n=\vec e_x$ and $s_0=1$, so $\tilde Q=e_t+i\vec e_x=2\tilde\Pi_{\mathrm{id}}(\vec e_x)$, $\tilde\Pi_{\mathrm{id}}(\vec e_x)=\tfrac12(e_t+i\vec e_x)$. Then

$$
\mathrm{Sd}_{\tilde Q}(e_t)=4\,\tilde\Pi_{\mathrm{id}}e_t\tilde\Pi_{\mathrm{id}}=4\tilde\Pi_{\mathrm{id}}=2\tilde Q,
$$

a null state direction; and $\mathrm{Sd}_{\tilde Q}(e_t-i\vec e_x)=\mathrm{Sd}_{\tilde Q}(2\tilde\Pi_{\mathrm{id}}(-\vec e_x))=0$. The map sends one null line to a null ray and annihilates the complementary null line. The kernel is $\{X:\tilde\Pi_{\mathrm{id}}X\tilde\Pi_{\mathrm{id}}=0\}$, the three-dimensional space of Hermitian elements whose expectation on the axis $\vec n$ vanishes, that is the Hermitian elements orthogonal to the pure state.

**The cone is the singular set.** Combining the two paragraphs: the parameters $\tilde Q$ for which $\mathrm{Sd}_{\tilde Q}$ fails to be invertible are $0$ and the non-zero elements with $N(\tilde Q)=0$. On the informational slice that is exactly the zero-divisor cone $\mathcal N_\Psi$ together with the origin. So the zero-divisor cone of the algebra is, in this operator reading, the singular locus of the frame-change family. The same fact has a form-level reading — the characteristic set of the d'Alembertian — and an algebra-level reading — the non-invertible elements. All three are the same cone.

## The Zero-Divisor Cone in the Slice

**The cone.** The zero divisors of the algebra are the non-zero elements with

$$
N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=0.
$$

It is a complex cone of complex dimension three. In the matrix model it is the set of non-zero singular matrices, that is, of rank-one matrices; the determinant is $N$, and the rank-one locus is the determinant's zero set minus the origin. On the informational slice the equation reads $s_0^{2}=\lvert\vec s\rvert^{2}$, so the intersection is the double cone

$$
\mathcal N_\Psi=\{\,s_0e_t+i\vec s\ :\ s_0^{2}=\lvert\vec s\rvert^{2}\,\}\cap\mathbb{B}_\Psi,
$$

of real dimension three (the apex included). In the matrix image these are the Hermitian matrices of rank one, positive semidefinite on the sheet $s_0=+\lvert\vec s\rvert$ and negative semidefinite on the sheet $s_0=-\lvert\vec s\rvert$.

**The two strata of the cone.** The zero-divisor cone splits by the scalar part $Q_t$:

- the **pure stratum** $Q_t=0$: the square-zero elements, $\tilde Q^{2}=0$, of complex dimension two (real dimension four);
- the **non-pure stratum** $Q_t\ne0$: the non-zero complex multiples of the idempotents, of complex dimension three.

On the informational slice $Q_t=s_0$. The condition $Q_t=0$ is $s_0=0$, and then $N=-\lvert\vec s\rvert^{2}=0$ forces $\vec s=0$. So

$$
\mathcal N_\Psi\cap\{Q_t=0\}=\{0\},
$$

and every non-zero point of the informational cone lies in the non-pure stratum. There are no non-zero square-zero elements in the informational slice, and there are no non-zero nilpotents. This is the cone-level form of the statement proved in [The Element and the Conjugations in the Informational Sector](the-element-and-the-conjugations-in-the-informational-sector.html) that the slice contains idempotents (the pure states) and no non-zero square-zero element. The slice meets the cone in its idempotent-type part; the idempotents themselves are Hermitian and lie in the slice, unlike the material case.

**Every non-zero null informational element is a multiple of a pure-state projector.** For a non-zero point write $s_0=\pm\lvert\vec s\rvert$ and $\vec n=\vec s/\lvert\vec s\rvert$ if $\vec s\ne0$ (if $\vec s=0$ then $s_0=0$ and the element is $0$). Then

$$
\tilde Q=s_0e_t+i\vec s=s_0(e_t+i\vec n)=2s_0\,\tilde\Pi_{\mathrm{id}}(\vec n),
\qquad \tilde\Pi_{\mathrm{id}}(\vec n)=\tfrac12(e_t+i\vec n).
$$

The element $\tilde\Pi_{\mathrm{id}}(\vec n)$ is a rank-one Hermitian idempotent, the pure state of the axis $\vec n$, with $N(\tilde\Pi_{\mathrm{id}})=0$ and $\tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}}$. Thus:

- the informational zero-divisor cone, minus the origin, is the set $\{2s_0\tilde\Pi_{\mathrm{id}}(\vec n): s_0\in\mathbb{R}\setminus\{0\},\ \lvert\vec n\rvert=1\}$;
- the two sheets $s_0>0$ and $s_0<0$ are the positive and negative multiples of the pure-state projectors;
- the cone is the cone over the pure-state sphere, and the map $\tilde Q\mapsto\tilde Q/(2s_0)$ normalises a non-zero null element to a pure state.

This is the sharpest sense in which the material and informational sectors meet: the identity $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$ carries the cone over the pure-state sphere to the light cone. The pure states themselves are in the informational slice; the lightlike momenta are their imaginary multiples. The bridge and the direction of the map are in [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html).

**The intersection with the state slice.** The state slice $2s_0=1$ meets the cone in the sphere $\lvert\vec s_{\mathrm B}\rvert=1$ (that is $\lvert\vec s\rvert=\tfrac12$ in the vector-coefficient notation), the pure-state sphere. The interior of the ball is $N>0$; the exterior is $N<0$ and is not a set of states. The apex $0$ is not in the state slice: the affine hyperplane does not pass through the apex. So the pure states are the boundary of the positivity cone sliced by the trace hyperplane, and the cone is the boundary of the invertible locus.

**The annihilators.** For a zero divisor $\tilde Q\ne0$, the left and right annihilators $\{X:\tilde QX=0\}$ and $\{X:X\tilde Q=0\}$ are distinct complex planes; their intersection, the two-sided annihilator, is the line $\mathbb{C}\tilde Q^{\natural}$. For a null Hermitian $\tilde Q=2s_0\tilde\Pi_{\mathrm{id}}(\vec n)$ the natural conjugate is $\tilde Q^{\natural}=2s_0\tilde\Pi_{\mathrm{id}}(-\vec n)$: the conjugate of $\tfrac12(e_t+i\vec n)$ is $\tfrac12(e_t-i\vec n)$, the pure-state projector of the complementary null direction. The two-sided annihilator is the complex line spanned by the complementary pure-state projector. The annihilators are complex planes, not informational subspaces; their Hermitian intersections are the one-dimensional spans of the pure state and its complement.

**The invertibles.** The complement of the cone and of $0$ is $N(\tilde Q)\ne0$. On the informational slice that is the set of non-null Hermitian elements: the interior of the cone $s_0^{2}>\lvert\vec s\rvert^{2}$ (including the positive semidefinite definite states when $s_0>0$) and the exterior $s_0^{2}<\lvert\vec s\rvert^{2}$. The invertible elements are the parameters of the invertible congruences.

## The Limits

- The carrier roster is an algebraic statement about invariant subspaces of three actions; it does not say that a quantum theory in the informational sector is a spin-half theory. The sector's field value space is $\mathbb{B}_\Psi$; a value in the closure need not be a vector of the carrier.
- The two-sided operator family is a cone in $\operatorname{End}(\mathbb{B})$, not an algebra of physical observables. The congruence $\mathrm{Sd}_{\tilde Q}$ is a map on elements; calling it a change of description assumes the physical identification, which is the content of the quantum reading, not of the operator algebra.
- The rank drop at the cone is computed for the congruence on the informational slice. For a general two-sided operator $L_Q R_{Q_2}$ with independent $Q,Q_2$ the singularity can occur when either parameter is a zero divisor; the diagonal case is the one computed here.
- The identification of the pure-state sphere with the cone is through the trace hyperplane; the cone itself is a cone of elements, not a probability surface. It becomes the pure-state sphere only after $2s_0=1$ and the Born weight are imposed.
- The annihilators are complex subspaces of the complex algebra; they are not informational subspaces, and their intersections with the slice have to be computed separately.
- The unit-norm congruence group is $\mathrm{SL}(2,\mathbb{C})$ on the general Hermitian slice; only its unitary subgroup preserves the trace and the state slice. The non-unitary part is not a quantum channel.

## The Interpretations

### I.17.o — The Informational Sector Carries the Spin-Half Carrier and Its Closure Is the Slice

The carrier roster of the algebra has three entries, of real dimensions $1$, $2$ and $3$ for spins $0$, $\tfrac12$ and $1$. The informational sector takes the spin-half carrier $\Sigma(\vec n)=\mathbb{C}\tilde\Pi_{\mathrm{id}}(\vec n)$, a null plane of real dimension two generated by a rank-one Hermitian idempotent, and its closure is the Hermitian slice $\mathbb{B}_\Psi$ of real dimension four. The closure adjoins the real scalar line; the carrier alone is the pair of null directions and the closure is the space of Hermitian elements.

### I.17.p — The One-Sided Multiplications Leave the Slice; the Congruence Stays

On a Hermitian $X$ the product $\tilde QX$ has an anti-Hermitian part unless $\tilde Q$ commutes with $X$; in particular $L_{ie_t}$ exchanges the two slices and no non-central one-sided multiplication preserves the slice. The two-sided map $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ preserves the slice for every $\tilde Q$, and it is self-adjoint exactly when $\tilde Q$ is Hermitian. The algebraic reason is the involution: ${}^{*}$ turns $\tilde QX\tilde Q^{*}$ back into itself and turns $\tilde QX$ into $X\tilde Q^{*}$.

### I.17.q — The Unitary Congruences Are the Rotations of the Bloch Ball; the $N$-Unit Ones Preserve Purity

A congruence with $\tilde U^{*}\tilde U=e_t$ preserves $H$ and acts on the state slice as a rotation of the Bloch ball, with the double cover $\mathrm{SU}(2)\to\mathrm{SO}(3)$. A congruence with $N(\tilde Q)=\pm1$ preserves $N$ and moves states along the spheres of constant purity; it is $\mathrm{SL}(2,\mathbb{C})$ and is not a quantum channel, because it changes the trace. The two groups are the compact and the complex real forms of the same congruence family.

### I.17.r — The Singular Parameters of the Congruence Are the Zero-Divisor Cone

The congruence $\mathrm{Sd}_{\tilde Q}$ is invertible exactly when $N(\tilde Q)\ne0$. At a non-zero null parameter $\tilde Q=2s_0\tilde\Pi_{\mathrm{id}}(\vec n)$ the map factors through the rank-one projector, $\mathrm{Sd}_{\tilde Q}(X)=4s_0^{2}\tilde\Pi_{\mathrm{id}}X\tilde\Pi_{\mathrm{id}}$, has real rank $1$ and kernel of real dimension $3$. So the singular locus of the family is the zero-divisor cone together with the origin; in the operator reading the cone is the set of parameters where the frame change collapses the slice onto a single pure-state line.

### I.17.s — The Pure States Are the Idempotent Stratum of the Cone and the Nilpotent Stratum Misses the Slice

The zero-divisor cone splits by the scalar part into a square-zero stratum and an idempotent-type stratum. On the informational slice the square-zero stratum meets the slice only at the origin, because a Hermitian nilpotent is zero; the idempotent-type stratum meets it in the rank-one projectors $\tilde\Pi_{\mathrm{id}}(\vec n)$. So the informational share of the cone is exactly the cone over the pure-state sphere, with the two sheets the positive and negative multiples of the projectors.

### I.17.t — The Null Cone on the State Slice Is the Pure-State Sphere

On the state slice $2s_0=1$ the cone $N=0$ becomes $\lvert\vec s_{\mathrm B}\rvert=1$, the boundary of the Bloch ball. The interior $\lvert\vec s_{\mathrm B}\rvert<1$ is $N>0$ and consists of the mixed states; the exterior is $N<0$ and is not a set of states. So the zero-divisor cone of the algebra cuts the state slice in the set of states of unit purity, and the positivity cone is the ball bounded by it.

### I.17.u — Every Null Hermitian Element Is a Multiple of a Pure-State Projector

A non-zero null element of the informational slice is $s_0=\pm\lvert\vec s\rvert$ with $\vec s=s_0\vec n$, so it reads $\tilde Q=2s_0\tilde\Pi_{\mathrm{id}}(\vec n)$ with $\tilde\Pi_{\mathrm{id}}$ a rank-one Hermitian idempotent. The two signs of $s_0$ distinguish the positive and negative multiples; the direction $\vec n$ distinguishes the pure state. Thus the null cone of the informational slice is exactly the cone over the pure-state sphere, and the zero element is its apex.

### I.17.v — The Congruence by a Hermitian Parameter Is Self-Adjoint and Preserves $N$ When Its Norm Is Unit

The congruence $\mathrm{Sd}_{\tilde Q}$ has plain adjoint $L_{\tilde Q^{*}}R_{\tilde Q}$; it is self-adjoint exactly when $\tilde Q=\tilde Q^{*}$, that is when $\tilde Q$ is in the informational slice. A Hermitian parameter with $N(\tilde Q)=\pm1$ lies on the hyperboloid $s_0^{2}-\lvert\vec s\rvert^{2}=\pm1$, preserves $N$ and moves states along the purity spheres; it is not a unitary rotor and it changes the trace. The unitary rotations are the parameters $\tilde U$ with $\tilde U^{*}\tilde U=e_t$, which are not Hermitian in general; the two roles — self-adjoint congruence and rotation of the ball — are carried by different subsets of the same family.

## Summary

- The spin-half carrier is the null plane $\Sigma(\vec n)=\mathbb{C}\tilde\Pi_{\mathrm{id}}(\vec n)$ of real dimension two, generated by a rank-one Hermitian idempotent $\tilde\Pi_{\mathrm{id}}(\vec n)=\tfrac12(e_t+i\vec n)$ with $N=0$.
- Its closure is the informational slice $\mathbb{B}_\Psi$ of real dimension four; the spin-one carrier is not in $\mathbb{B}_\Psi$, and the centre is $\mathbb{R}e_t$.
- The one-sided multiplications leave the slice; the congruence $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ stays, and it is self-adjoint for Hermitian $\tilde Q$.
- The unitary congruence group $\mathrm{SU}(2)/\{\pm1\}\cong\mathrm{SO}(3)$ acts on the state slice as rotations of the Bloch ball and preserves $H$; the $N$-unit group $\mathrm{SL}(2,\mathbb{C})$ preserves $N$ and the purity spheres and is not a channel.
- The congruence is invertible exactly when $N(\tilde Q)\ne0$; at a non-zero null parameter its rank on the slice is $1$ and its kernel has real dimension $3$.
- The zero-divisor cone on the slice is $\{s_0^{2}=\lvert\vec s\rvert^{2}\}$; its non-zero part is the cone over the pure-state sphere, with the square-zero stratum meeting the slice only at $0$.
- The intersection with the state slice is the pure-state sphere $\lvert\vec s_{\mathrm B}\rvert=1$, the boundary of the positivity ball.
- Every non-zero null Hermitian element is $2s_0\tilde\Pi_{\mathrm{id}}(\vec n)$, a multiple of a pure-state projector.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}_\Psi$ | the informational (Hermitian) slice |
| $\tilde\Pi_{\mathrm{id}}(\vec n)=\tfrac12(e_t+i\vec n)$ | the rank-one Hermitian idempotent of the axis $\vec n$ |
| $\Sigma(\vec n)=\mathbb{C}\tilde\Pi_{\mathrm{id}}(\vec n)$ | the spin-half carrier, the null plane |
| $\tilde U$ | a $*$-unitary rotor, $\tilde U^{*}\tilde U=e_t$ |
| $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ | the two-sided congruence |
| $\mathcal N_\Psi=\{N=0\}$ | the zero-divisor cone in the informational slice |
| $\mathcal Z=\{N=0\}$ | the zero-divisor cone of the full algebra |
| $s_0,\vec s$ | scalar and vector coefficients of an informational element |
| $\vec s_{\mathrm B}$ | the Bloch vector, $\vec s_{\mathrm B}=2\vec s$ on the state slice |

## Further Reading

[The Spin-Half Spaces](the-spin-half-spaces.html) gives the carrier in detail. [The Operators of the Algebra](the-operators-of-the-algebra.html) states the operators on the full algebra. [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html) gives the parallel tables on the other slice. [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html) uses the idempotent stratum as the measurement map. [The Null Cone Read Twice: The Speed Limit and the Third Law](the-null-cone-read-twice-the-speed-limit-and-the-third-law.html) reads the same cone on the material side.
