# __The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector__

----> <a href="../articles_physics_simplified/the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Three things are collected in this article, and they are the three that decide how a field is carried on the material slice.

1. **The carriers.** The algebra carries exactly three carrier spaces — the line $\mathbb{R}e_t$ of spin $0$, the plane $\Sigma(\vec u)$ of spin $\tfrac12$, and the vector part $\mathfrak{k}$ of spin $1$ — each with a closure. The material sector uses the third: the spin-one carrier $\mathfrak{k}$ of real dimension three, whose closure is the anti-Hermitian slice $\mathbb{B}_\Phi$ of real dimension four.
2. **The operators.** The one-sided multiplications $L_{\tilde Q}$ and $R_{\tilde Q_2}$ are the elementary operators of the algebra; the two-sided operators $L_{\tilde Q}R_{\tilde Q_2}$ are their products. On the slice, the one-sided multiplications do not stay inside; the congruence $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ does, and it is the frame change.
3. **The zero-divisor cone.** The cone $N(\tilde Q)=0$ is the locus where multiplication fails. On the material slice it is the light cone; and it is exactly the set of parameters for which the frame change is singular.

**The result in one line.** The spin-one carrier $\mathfrak{k}$ has closure $\mathbb{B}_\Phi$; the congruence by a unit-norm element acts on $\mathbb{B}_\Phi$ preserving $N$ and is the Lorentz action; the one-sided multiplications leave the slice; and the singular set of the congruence family is the light cone, where the rank drops from four to one. The light cone lies entirely in the idempotent-type part of the zero-divisor cone: every non-zero lightlike four-momentum is an imaginary multiple of a pure-state projector, and no nonzero nilpotent is material.

**Why the three together.** A carrier without its closure is a vector space with no product; an operator without its singular locus is a map with no boundary; a cone without an operator is a set with no action. The three are the algebraic skeleton of the material sector, and each of the three has a sharp failure that the others record. The informational counterparts are in [The Carriers, the Operators and the Zero-Divisor Cone in the Informational Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-informational-sector.html).

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the carrier roster, the three carriers and the closures | [From the Spin to the Carriers and the Closures](../articles_maths/from-the-spin-to-the-carriers-and-the-closures.html) |
| the spin-one carrier, its closure and the generator | [Introduction to the Spin-One Anti-Hermitian Subspace](../articles_maths/the-spin-one-anti-hermitian-subspace.html) |
| the two-sided operators, their composition, adjoint and isometries | [Operators Acting on Two Sides](../articles_maths/operators-acting-on-two-sides.html) |
| the one-sided operators and their adjoints | [Operators Acting on One Side](../articles_maths/operators-acting-on-one-side.html) |
| the zero divisors, the annihilators and the invertibles | [Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors](../articles_maths/non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html) |
| the norm, Invertibility and the criterion for invertibility | [Introduction to the Four Strata of Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the involution group and the block decomposition | [The Centre Subspace and the Vector Subspace](../articles_maths/the-centre-subspace-and-the-vector-subspace.html) |

## The Three Carriers and the Carrier of the Material Sector

**The roster.** The three carriers are defined by three different actions and have three different dimensions:

| carrier | real dimension | spin | action | closure | closure dimension |
| --- | ---: | ---: | --- | --- | ---: |
| the line $\mathbb{R}e_t$ | $1$ | $0$ | trivial | the centre $\mathbb{C}e_t$ | $2$ |
| the plane $\Sigma(\vec u)$ | $2$ | $\tfrac12$ | left multiplication about its own axis | the minimal ideal, then $\mathbb{B}$ | $4$, then $8$ |
| the vector part $\mathfrak{k}$ | $3$ | $1$ | conjugation | the anti-Hermitian slice $\mathbb{B}_\Phi$ | $4$ |

The identity $2s+1=\dim_{\mathbb{R}}(\text{carrier})$ holds on the carrier column and only there: it counts the carrier, not the closure. The material sector takes the last row.

**The spin-one carrier.** $\mathfrak{k}=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$ is the real vector triple, of dimension three. On it the norm is positive definite,

$$
N(\vec v)=\lvert\vec v\rvert^{2}>0\qquad(\vec v\in\mathfrak{k},\ \vec v\ne0),
$$

so $\mathfrak{k}$ is the only carrier on which the multiplicative norm is definite. This is not a coincidence to be passed over: $\mathfrak{k}$ is the space of the vector parts of the material slice, and it is the one carrier whose every non-zero element is invertible.

**Its closure.** The closure of $\mathfrak{k}$ is the anti-Hermitian slice

$$
\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathfrak{k},
$$

obtained by adjoining the imaginary scalar line. The closure is needed because the vector triple alone is not closed under the product of the algebra: the square of a vector is a scalar, $\vec v^{2}=-\lvert\vec v\rvert^{2}e_t$, and the frame change includes the time direction. Adjoining the imaginary scalar line closes the commutator ($[\mathbb{B}_\Phi,\mathbb{B}_\Phi]=\mathfrak{k}$) and gives the space on which the interval $N$ is Lorentzian. The dimension count is $3\to4$.

**The action and the spectrum.** The action on the carrier is the conjugation by a unitary element $\tilde U$, $\vec v\mapsto\tilde U\vec v\tilde U^{*}$, and the generator $\tfrac12\vec u_{\mathrm r}$ acts by the cross product with the whole axis $\vec u_{\mathrm r}$:

$$
\bigl[\tfrac12\vec u_{\mathrm r},\vec v\bigr]=\vec u_{\mathrm r}\times\vec v.
$$

The spectrum is $\{+1,-1,0\}$: one eigenvalue $+1$ along the axis, one $-1$, and one $0$; a full turn acts as $+1$, so the carrier is spin one and not spin $\tfrac12$. The dimensions agree: $2s+1=3=\dim_{\mathbb{R}}\mathfrak{k}$. The closed carrier is not a Lie subalgebra of the antisymmetric part alone: $\mathfrak{k}$ is the derived algebra of $\mathbb{B}_\Phi$ under the commutator, $[\mathbb{B}_\Phi,\mathbb{B}_\Phi]=\mathfrak{k}$, with centre $i\mathbb{R}e_t$. The Lie algebra of the closure is $\mathfrak{u}(2)=\mathfrak{u}(1)\oplus\mathfrak{su}(2)$: the central line generates the $\mathfrak{u}(1)$, the vector triple the $\mathfrak{su}(2)$.

**What the material sector does not use.** The spin-zero carrier (the line) is the centre, common to both sectors; the spin-half carrier (the plane) lies in the informational sector. The material sector is not "the sector of the spin-one particle" in any dynamical sense: it is the sector whose *field value space* is the closure of the spin-one carrier. The carrier roster constrains which fields can be written in the sector; it does not by itself select a Lagrangian or a mass.

## The Operators on the Slice

**One-sided.** $L_{\tilde Q}(X)=\tilde QX$ and $R_{\tilde Q_2}(X)=X\tilde Q_2$. On an anti-Hermitian $X$,

$$
(L_{\tilde Q}X)^{*}=X^{*}\tilde Q^{*}=-X\tilde Q^{*},
$$

which is anti-Hermitian exactly when $-X\tilde Q^{*}=-\tilde QX$, that is when $\tilde QX=X\tilde Q^{*}$. For general $\tilde Q$ this fails: the product $\tilde QX$ has a Hermitian part unless $\tilde Q$ commutes with $X^{*}$ in this sense. For a central $\tilde Q=\alpha e_t$ the condition reads $\alpha X=X\bar\alpha$, which holds for all $X$ only when $\alpha$ is real. In particular $L_{ie_t}$ does not preserve the slice: it maps $\mathbb{B}_\Phi$ into the Hermitian slice (for example $e_x\mapsto ie_x$). So the one-sided multiplications are not slice-preserving operators; only the real central multiples are.

**Two-sided.** The general two-sided operator is $L_{\tilde Q}R_{\tilde Q_2}(X)=\tilde QX\tilde Q_2$. On the slice, the choice $\tilde Q_2=\tilde Q^{*}$ is the one that preserves it for every $\tilde Q$:

$$
\bigl(\tilde QX\tilde Q^{*}\bigr)^{*}=\tilde QX^{*}\tilde Q^{*}=-\tilde QX\tilde Q^{*}\qquad(X^{*}=-X).
$$

Write $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ for this congruence. It is the frame change: the conjugation by a unit element, written on a general element, and it is the restriction of an inner automorphism when $\tilde Q^{*}=\tilde Q^{-1}$. The two-sided family as a whole is a cone of complex dimension seven, the products $L_{\tilde Q}R_{\tilde Q_2}$ modulo the scaling $(\lambda\tilde Q,\lambda^{-1}\tilde Q_2)$, with composition

$$
L_{\tilde Q}R_{\tilde Q_2}L_{\tilde Q_3}R_{\tilde Q_4}=L_{\tilde Q\tilde Q_3}R_{\tilde Q_4\tilde Q_2},
$$

the second slot reversed. The congruence subfamily is the diagonal $\tilde Q_2=\tilde Q^{*}$.

**Which congruences preserve which form.** Two conditions arise, and they are different:

- $N(\tilde Q)=\pm1$: then $N(\mathrm{Sd}_{\tilde Q}X)=N(\tilde Q)^{2}N(X)=N(X)$, because $N$ is multiplicative and $N(\tilde Q^{*})=N(\tilde Q)$ for real $N(\tilde Q)$. So the $N$-unit congruences preserve $N$ and the light cone. In the matrix model $\det\tilde Q=N(\tilde Q)$, so $N(\tilde Q)=1$ is $\mathrm{SL}(2,\mathbb{C})$, whose congruence on the anti-Hermitian matrices $X\leftrightarrow -iX$ is the proper orthochronous Lorentz group $\mathrm{SO}^{+}(3,1)$, with kernel $\pm1$.
- $\tilde Q^{*}\tilde Q=e_t$: then $\mathrm{Sd}_{\tilde Q}$ is a unitary conjugation and preserves $H$, because $H$ is the Hermitian form associated with the Hilbert–Schmidt inner product $\tfrac12\mathrm{tr}(M^{*}M)$. The unitary group is smaller than the $N$-unit group and is not the group of the interval.

So the slice carries two natural operator groups: the $N$-unit congruence group, which is the Lorentz group on four-momenta, and the unitary group, which is the group of the amplitude norm $H$. The unitary group is contained in the $N$-unit group, since $Q^{*}Q=e_t$ implies $N(Q)^{2}=1$; it is its compact subgroup $\mathrm{U}(2)$ of real dimension four (against the six real dimensions of $\mathrm{SL}(2,\mathbb{C})$).

**An operator that is not an isometry of either form.** For general $\tilde Q$ with $N(\tilde Q)\ne0$ and $\tilde Q^{*}\tilde Q\ne e_t$ — for instance a boost times a scale — the congruence preserves neither $N$ nor $H$: it multiplies $N$ by $N(\tilde Q)^{2}$ and the Hilbert–Schmidt form by a positive factor. The congruence is the general change of frame of the algebra; isometries are the two subgroups.

**The adjoint and the self-adjoint congruences.** The plain adjoint of the two-sided family is $(L_{\tilde Q}R_{\tilde Q_2})^{\approx}=L_{\tilde Q_2}R_{\tilde Q}$: it exchanges the two parameters. The congruence $\mathrm{Sd}_{\tilde Q}$ has $\tilde Q_2=\tilde Q^{*}$; the parameter pair is $(Q,Q^{*})$, so the adjoint exchanges $Q$ and $Q^{*}$. It is self-adjoint exactly on the $Q$ with $Q=Q^{*}$ (Hermitian), which are not material; on the slice it is not the adjoint but the *-conjugate of the parameter.

## The Singular Locus and the Kernel

**Invertibility of the congruence.** $\mathrm{Sd}_{\tilde Q}$ is the composition of left and right multiplications by $\tilde Q$ and $\tilde Q^{*}$. Left multiplication by $\tilde Q$ is invertible exactly when $\tilde Q$ is invertible, that is when $N(\tilde Q)\ne0$; when $N(\tilde Q)=0$ and $\tilde Q\ne0$ it is neither injective nor surjective. The same holds for the right multiplication. Hence

$$
\mathrm{Sd}_{\tilde Q}\text{ is invertible on }\mathbb{B}_\Phi\iff N(\tilde Q)\ne0.
$$

For $N(\tilde Q)=0$ with $\tilde Q\ne0$ the map is singular; for $\tilde Q=0$ it is zero.

**The rank drop at a null parameter.** Take a non-zero lightlike $\tilde Q=ip_0e_t+\vec p$ with $p_0=\lvert\vec p\rvert>0$ (the other sheet is the sign of $p_0$). Write $\vec p=p_0\vec n$ with $\lvert\vec n\rvert=1$. Then

$$
\tilde Q=i p_0(e_t+\vec n)=2i p_0\,\tilde\Pi_{\mathrm{id},--}(\vec n),\qquad \tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n),
$$

and $\tilde\Pi_{\mathrm{id},--}(\vec n)$ is a rank-one Hermitian idempotent: $\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$, $N(\tilde\Pi_{\mathrm{id},--})=0$. Since $\tilde Q^{*}=-2i p_0\tilde\Pi_{\mathrm{id},--}$,

$$
\mathrm{Sd}_{\tilde Q}(X)=4p_0^{2}\,\tilde\Pi_{\mathrm{id},--}X\tilde\Pi_{\mathrm{id},--}.
$$

The image is the real line $\mathbb{R}(i\tilde\Pi_{\mathrm{id},--})$ of the pure-state projector: for any $X$, the product $\tilde\Pi_{\mathrm{id},--}X\tilde\Pi_{\mathrm{id},--}$ is a scalar multiple of the rank-one matrix $\tilde\Pi_{\mathrm{id},--}$, and the scalar is $\mathrm{tr}(\tilde\Pi_{\mathrm{id},--}X)$, which for $X$ anti-Hermitian is purely imaginary. So the rank of $\mathrm{Sd}_{\tilde Q}$ on $\mathbb{B}_\Phi$ is $1$ and its kernel has real dimension $3$.

**Example.** Take $\vec n=\vec e_x$ and $p_0=1$, so $\tilde Q=ie_t+\vec e_x=2i\tilde\Pi_{\mathrm{id},--}(\vec e_x)$, $\tilde\Pi_{\mathrm{id},--}(\vec e_x)=\tfrac12(e_t-i\vec e_x)$. Then

$$
\mathrm{Sd}_{\tilde Q}(\vec e_x)=4\,\tilde\Pi_{\mathrm{id},--}\vec e_x\tilde\Pi_{\mathrm{id},--}=4i\tilde\Pi_{\mathrm{id},--}=2\tilde Q,
$$

a lightlike vector; and $\mathrm{Sd}_{\tilde Q}(ie_t-\vec e_x)=\mathrm{Sd}_{\tilde Q}(2i\tilde\Pi_{\mathrm{id},++}(\vec e_x))=0$. The map sends one direction to a null ray and annihilates the complementary null direction. The kernel is $\{X:\tilde\Pi_{\mathrm{id},--}X\tilde\Pi_{\mathrm{id},--}=0\}$, the three-dimensional space of anti-Hermitian elements whose projection on the rank-one line is zero.

**The cone is the singular set.** Combining the two paragraphs: the parameters $\tilde Q$ for which $\mathrm{Sd}_{\tilde Q}$ fails to be invertible are $0$ and the non-zero elements with $N(\tilde Q)=0$. On the material slice that is exactly the light cone $\mathcal N_\Phi$ together with the origin. So the zero-divisor cone of the algebra is, in this operator reading, the singular locus of the frame-change family. The same fact has a form-level reading — the characteristic set of the d'Alembertian — and an algebra-level reading — the non-invertible elements. All three are the same cone.

## The Zero-Divisor Cone in the Slice

**The cone.** The zero divisors of the algebra are the non-zero elements with

$$
N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=0.
$$

It is a complex cone of complex dimension three. In the matrix model it is the set of non-zero singular matrices, that is, of rank-one matrices; the determinant is $N$, and the rank-one locus is the determinant's zero set minus the origin. On the material slice the equation reads $-p_0^{2}+\lvert\vec p\rvert^{2}=0$, so the intersection is the light cone

$$
\mathcal N_\Phi=\{\,i p_0e_t+\vec p\ :\ p_0^{2}=\lvert\vec p\rvert^{2}\,\}\cap\mathbb{B}_\Phi,
$$

of real dimension three (the apex included; the non-zero part is the usual double cone).

**The two strata of the cone.** The zero-divisor cone splits by the scalar part $Q_t$:

- the **pure stratum** $Q_t=0$: the square-zero elements, $\tilde Q^{2}=0$, of complex dimension two (real dimension four);
- the **non-pure stratum** $Q_t\ne0$: the non-zero complex multiples of the idempotents, of complex dimension three.

On the material slice $Q_t=ip_0$. The condition $Q_t=0$ is $p_0=0$, and then $N=\lvert\vec p\rvert^{2}=0$ forces $\vec p=0$. So

$$
\mathcal N_\Phi\cap\{Q_t=0\}=\{0\},
$$

and every non-zero point of the material light cone lies in the non-pure stratum. There are no non-zero square-zero elements in the material slice, and there are no non-zero nilpotents. This is the cone-level form of the statement proved in [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html) that the slice contains no non-zero idempotent and no non-zero nilpotent: the slice meets the cone, but it meets only the idempotent-type part of it, and even the idempotents themselves are not material — only their complex multiples are.

**Every lightlike four-momentum is an imaginary multiple of a pure-state projector.** This is the constructive form of the previous paragraph. For a non-zero lightlike element, write $p_0=\pm\lvert\vec p\rvert$ and $\vec n=\vec p/\lvert\vec p\rvert$ if $\vec p\ne0$ (if $\vec p=0$ then $p_0=0$ and the element is $0$). Then

$$
\tilde Q=i p_0e_t+\vec p=i p_0(e_t+\vec n)=2i p_0\,\tilde\Pi_{\mathrm{id},--}(\vec n),
\qquad \tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n).
$$

The element $\tilde\Pi_{\mathrm{id},--}(\vec n)$ is a rank-one Hermitian idempotent, the pure-state projector of the informational sector, with $N(\tilde\Pi_{\mathrm{id},--})=0$ and $\tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$. Thus:

- the material light cone, minus the origin, is the set $\{2i p_0\tilde\Pi_{\mathrm{id},--}(\vec n): p_0\in\mathbb{R}\setminus\{0\},\ \lvert\vec n\rvert=1\}$;
- the two sheets $p_0>0$ and $p_0<0$ are the two signs of the factor;
- the null cone is the imaginary-scaled pure-state sphere, and the map $\tilde Q\mapsto-i\tilde Q$ carries a lightlike four-momentum to a positive multiple of a pure-state projector (up to orientation).

This is the sharpest sense in which the material and informational sectors meet: not through a symmetry of one sector, but through the identity $i\mathbb{B}_\Phi=\mathbb{B}_\Psi$, which carries the light cone onto the cone over the pure-state sphere. The pure states themselves are in the informational slice; the lightlike momenta are their imaginary multiples. The bridge and the direction of the map are in [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html).

**The annihilators.** For a zero divisor $\tilde Q\ne0$, the left and right annihilators $\{X:\tilde QX=0\}$ and $\{X:X\tilde Q=0\}$ are distinct complex planes; their intersection, the two-sided annihilator, is the line $\mathbb{C}\tilde Q^{\natural}$. For a material lightlike $\tilde Q=ip_0e_t+p_0\vec n$ the natural conjugate is $\tilde Q^{\natural}=ip_0e_t-p_0\vec n$, which is lightlike with the opposite direction. The two-sided annihilator is the complex line spanned by this reflected lightlike element. The annihilators are complex planes, not material subspaces; their intersections with the material slice are the directions annihilated by the congruence, as in the example of the previous section.

**The invertibles.** The complement of the cone and of $0$ is $N(\tilde Q)\ne0$. On the material slice that is the set of non-null four-momenta: two timelike regions $N<0$ (two sheets of the mass shell family, $p_0>0$ and $p_0<0$) and a connected spacelike region $N>0$. The invertible elements are the parameters of the invertible congruences.

## The Limits

- The carrier roster is an algebraic statement about invariant subspaces of three actions; it does not say that a field theory in the material sector must be a spin-one theory. The sector's field value space is $\mathbb{B}_\Phi$; a value in the closure need not be a vector of the carrier.
- The two-sided operator family is a cone in $\operatorname{End}(\mathbb{B})$, not an algebra of physical observables. The congruence $\mathrm{Sd}_{\tilde Q}$ is a map on elements; calling it a frame change assumes the physical group identification, which is the content of the Lorentz-group reading, not of the operator algebra.
- The rank drop at the cone is computed for the congruence on the material slice. For a general two-sided operator $L_Q R_{Q_2}$ with independent $Q,Q_2$ the singularity can occur when either parameter is a zero divisor; the diagonal case is the one computed here.
- The identification of the light cone with the pure-state sphere is through multiplication by $i$, which exchanges the two sectors and flips the sign of $N$. It is not an identification of the material and informational theories.
- The annihilators are complex subspaces of the complex algebra; they are not material subspaces, and their intersections with the slice have to be computed separately.

## The Interpretations

### I.15.aj — The Material Sector Carries the Spin-One Carrier and Its Closure Is the Slice

The carrier roster of the algebra has three entries, of real dimensions $1$, $2$ and $3$ for spins $0$, $\tfrac12$ and $1$. The material sector takes the spin-one carrier $\mathfrak{k}=\mathbb{R}^{3}$, on which the norm is positive definite, and its closure is the anti-Hermitian slice $\mathbb{B}_\Phi$ of real dimension four. The closure adjoins the imaginary scalar line; the carrier alone is the derived algebra under the commutator, and its Lie algebra is $\mathfrak{su}(2)$, the central line giving the $\mathfrak{u}(1)$ of $\mathfrak{u}(2)$.

### I.15.ak — The One-Sided Multiplications Leave the Slice; the Congruence Stays

For a material $X$, $L_{\tilde Q}(X)=\tilde QX$ is anti-Hermitian exactly when $\tilde QX=X\tilde Q^{*}$, which fails for general $\tilde Q$. Only the real central multiples preserve the slice. The two-sided operator $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ preserves the slice for every $\tilde Q$: the two signs of the two factors cancel in the Hermitian conjugation. This is why the frame changes are congruences and not one-sided operators.

### I.15.al — The $N$-Unit Congruences Are the Lorentz Group; the Unitary Ones Preserve $H$

An $N$-unit parameter $N(\tilde Q)=\pm1$ gives a congruence preserving $N$; the component $N=1$ is $\mathrm{SL}(2,\mathbb{C})$ and acts on the anti-Hermitian slice as the proper orthochronous Lorentz group $\mathrm{SO}^{+}(3,1)$, with kernel $\pm1$. A unitary parameter $Q^{*}Q=e_t$ gives a congruence preserving $H$; that group is not the group of the interval. The slice therefore has two natural groups, attached to the two forms of [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html).

### I.15.am — The Singular Parameters of the Congruence Are the Light Cone

$\mathrm{Sd}_{\tilde Q}$ is invertible exactly when $N(\tilde Q)\ne0$. On the material slice the singular parameters are the origin and the light cone: the singular locus of the frame-change family is the same set as the set of non-invertible elements and the characteristic set of the d'Alembertian. At a non-zero lightlike parameter the rank drops from four to one, the image is a null ray and the kernel is three-dimensional.

### I.15.an — Every Lightlike Four-Momentum Is an Imaginary Multiple of a Pure-State Projector

A non-zero lightlike $\tilde Q=ip_0e_t+p_0\vec n$ factorizes as $\tilde Q=2i p_0\tilde\Pi_{\mathrm{id},--}(\vec n)$ with $\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n)$ a rank-one Hermitian idempotent. So the material light cone is the imaginary-scaled pure-state sphere: multiplication by $i$ carries the pure states of the informational sector onto the rays of the material light cone (with the sign of $p_0$ giving the two sheets). The two sectors meet at this set, and only through the algebra's complex structure.

### I.15.ao — The Nilpotent Stratum Misses the Material Slice

The zero-divisor cone splits into the pure stratum $Q_t=0$ (square-zero elements) and the non-pure stratum $Q_t\ne0$ (complex multiples of idempotents). On the material slice $Q_t=ip_0$, and the pure stratum meets the slice only at $0$. Every non-zero material zero divisor is of idempotent type. The absence of material nilpotents is not a gap in the classification; it is the statement that the material slice sees one of the two strata of the cone and not the other.

## Summary

- The algebra has three carriers: the line $\mathbb{R}e_t$ (spin $0$), the plane $\Sigma(\vec u)$ (spin $\tfrac12$), the vector part $\mathfrak{k}$ (spin $1$). The material sector uses the spin-one carrier; its closure is $\mathbb{B}_\Phi$.
- $\mathfrak{k}$ has positive-definite norm, is the derived algebra of $\mathbb{B}_\Phi$, and generates $\mathfrak{su}(2)$; the closure has $\mathfrak{u}(2)=\mathfrak{u}(1)\oplus\mathfrak{su}(2)$.
- The one-sided multiplications do not preserve $\mathbb{B}_\Phi$ except the real central multiples; the congruence $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ preserves it for every $\tilde Q$.
- $N(\tilde Q)=\pm1$ congruences preserve $N$ and give the Lorentz action ($N=1$: $\mathrm{SL}(2,\mathbb{C})$, kernel $\pm1$); unitary congruences preserve $H$.
- $\mathrm{Sd}_{\tilde Q}$ is invertible iff $N(\tilde Q)\ne0$; at a nonzero lightlike parameter the rank is $1$ and the kernel has dimension $3$.
- The zero-divisor cone meets $\mathbb{B}_\Phi$ in the light cone; every non-zero lightlike element is $2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n)$, an imaginary multiple of a pure-state projector; the nilpotent stratum meets the slice only at $0$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathfrak{k}$ | the spin-one carrier, the real vector triple |
| $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathfrak{k}$ | its closure, the material slice |
| $L_{\tilde Q},R_{\tilde Q_2}$ | the one-sided multiplications |
| $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$ | the congruence, the frame change |
| $\mathcal N_\Phi$ | the light cone, $\{N=0\}\cap\mathbb{B}_\Phi$ |
| $\tilde\Pi_{\mathrm{id},++}(\vec n)=\tfrac12(e_t+i\vec n)$, $\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n)$ | the rank-one Hermitian idempotents (pure-state projectors) |
| $N(\tilde Q)=\pm1$ | the $N$-unit congruence group, Lorentz on the slice |

## Further Reading

[The Carriers, the Operators and the Zero-Divisor Cone in the Informational Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-informational-sector.html) gives the parallel on the state side, where the zero-divisor cone is the pure-state sphere and the carrier is the plane $\Sigma(\vec u)$. [The Carrier Roster: Three Spins and No Fourth, Fixed Before Any Group Acts](the-carrier-roster-three-spins-and-no-fourth.html) states the roster and its completeness. [The Operators of the Algebra](the-operators-of-the-algebra.html) treats the one-sided and two-sided families on the full algebra. [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html) and [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html) set up the slice and its interval. [The Analysis, the Transform and the Singular Sets in the Material Sector](the-analysis-the-transform-and-the-singular-sets-in-the-material-sector.html) reads the same cone as a characteristic set.

*The series this group reads.* [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](../articles_maths/material-theory-carriers-and-the-zero-divisor-cone.html) is the mathematics article this entry reads.
