# __The N-Degenerate, Spectrally Regular Sector: Scaled Idempotent Elements (the massless regime)__

----> <a href="../articles_physics_simplified/the-n-degenerate-spectrally-regular-sector-scaled-idempotent-elements_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This entry reads the stratum on which the spectral splitting survives and the norm does not.

$$
\Sigma_{01}=\{N=0,\ B^{2}\neq0\},\qquad N=Q_t^{2}+B^{2},\qquad B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$

The two predicates are the ones the partition entry named, and here they give opposite answers. The norm fails: the element is a zero divisor, it has no inverse, and it lies on the wall of the group of invertibles. The vector square holds: the two eigenvalues are distinct, the eigenbasis exists, and the corner decomposition attached to the element is unique.

**The potency name.** The stratum is the **scaled idempotent sector** $\Sigma_{01}$: every element is $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent and $\digamma_{\mathrm{scl}}=2Q_t$.

Every element of the stratum is a non-zero complex multiple of a primitive idempotent, with coefficient $\digamma_{\mathrm{scl}}=2Q_t\neq0$; every spectral description survives because the two eigenvalues $\digamma_{\mathrm{scl}}$ and $0$ are distinct; and every description that needs a magnitude fails, because the magnitude is zero. One predicate is false and the other is true, and the descriptions divide exactly along that line.

On a null line no modulus is available, so the usual normalisation $\tilde Q/\sqrt N$ has no value. It is replaced by $\tilde Q/(2Q_t)$, which is the idempotent of the line, and the replacement is canonical: each null line that is not a nilpotent line contains exactly one idempotent. So the stratum carries a section of its own projectivisation, and the section is not a choice.

The idempotent is the direction, the coefficient is a complex scale, and the stratum is a $\mathbb{C}^{\times}$-bundle over the null quadric with the nilpotent conic removed. On the material slice the base is the celestial sphere and the fibre is the energy. There is no third datum, and nothing inside a direction is distinguished.

$L_{\tilde Q}^{2}=\digamma_{\mathrm{scl}} L_{\tilde Q}$ and $R_{\tilde Q}^{2}=\digamma_{\mathrm{scl}} R_{\tilde Q}$: the element is rank one as an element and rank two as an operator. Their kernels are two different planes that meet in one line, which is the frozen mode. The element annihilates information, and the two one-sided readings annihilate different information.

The material part of the stratum is the light cone with its apex removed, of real dimension three. The sum of two null momenta is massive unless they are parallel, and the invariant mass is a function of the angle between them: $m^{2}=2E_1E_2(1-\cos\theta)$. Mass is not carried by either addend; it is carried by the failure of the addition to stay on the cone.

There the modulus survives and the eigenbasis dies; here the eigenbasis survives and the modulus dies. The two mixed strata are the two ways for a description of an element to fail, and each fails where the other holds.

The partition entry carries I.10.a to I.10.l, the mass-in-motion entry I.10.m to I.10.x, and the rest-frame entry I.10.y to I.10.ah. This entry carries I.10.ai to I.10.ar.

The null cone that bounds the stratum, its projectivisation and the massless limit are treated in §§*The Null Cone* to *The Conformal Group* below.

Nothing below is a model of a photon. The stratum is cut on the algebra by two equations. Every name is a reading of the part of it that the material slice reaches, and §*The Limits* states what the readings do not carry.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the definition, the five descriptions, the geometry, the idempotent, the annihilators, the corner data, the products and the two cones | [The N-Degenerate, Spectrally Regular Sector: Scaled Idempotent Elements](../articles_maths/the-n-degenerate-spectrally-regular-sector-scaled-idempotent-elements.html) |
| the eigenbasis, the normalisation, the idempotent basis and the spinor reading on the whole spectrally regular part | [The Eigenbasis of a Spectrally Regular Biquaternion](../articles_maths/the-eigenbasis-of-a-spectrally-regular-biquaternion.html) |
| the idempotents, the minimal left ideals and the projective structure | [The Polarized Module of the Biquaternion Algebra](../articles_maths/the-polarized-module-of-the-biquaternion-algebra.html) |
| the null quadric, its rulings and its projective geometry | [The Null Quadric and Its Projective Geometry](../articles_maths/the-null-quadric-and-its-projective-geometry.html) |
| the characteristic polynomial, the two eigenvalues and the discriminant | [The Spectrum](../articles_maths/the-spectrum-of-a-biquaternion.html) |
| the two predicates, the independence of the cones and the chain of invariants | [Relations between the N Norm and Spectral Regularity and Degeneracy](../articles_maths/relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) |
| the corner rule, the idempotents and the off-diagonal nilpotents | [Peirce Decompositions of the Biquaternion Algebra](../articles_maths/the-peirce-decomposition-of-the-biquaternion-algebra.html) |
| the modulus and the place where the polar word has no value | [The Polar Decomposition of an N-Degenerate Biquaternion](../articles_maths/the-polar-decomposition-of-an-n-degenerate-biquaternion.html) |
| the exponential, the root supplied by the element and the degenerate boundary | [Biquaternion Elementary Functions](../articles_maths/biquaternion-elementary-functions.html) |
| the rank of left and right multiplication, the annihilators and the two-sided operator | [The Four General Products and Their Relations over the Biquaternion Algebra](../articles_maths/the-four-general-products-and-their-relations-over-the-biquaternion-algebra.html) |
| the multiplicative norm, the group of invertibles and the null cone | [N-Regularity and N-Degeneracy in the Biquaternion Algebra](../articles_maths/n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html) |

The remaining rows supply what the entry uses and does not build: the eigenbasis on the spectrally regular part, the projective geometry of the null quadric, the idempotent calculus of the module, and the exponential with its degenerate boundary.

## Definition and Characterisation

### Definition and Characterisation, in Brief

The stratum is the null cone minus the spectral cone.

$$
\Sigma_{01}=\mathcal N\setminus\mathcal S,\qquad
\mathcal N=\{N=0\},\qquad
\mathcal S=\{B^{2}=0\},\qquad
\mathcal N=\Sigma_{01}\sqcup\Sigma_{00}.
$$

Five descriptions coincide. An element of the stratum is: a null element with non-zero vector square; a null element with non-zero scalar part; an element with $\tilde Q^{2}=2Q_t\tilde Q$ and $Q_t\neq0$; a non-zero complex multiple of a primitive idempotent; and an element whose spectrum is $\{\digamma_{\mathrm{scl}},0\}$ with $\digamma_{\mathrm{scl}}\neq0$.

The dimension is three complex and six real, the same as the spectral stratum and one less than the open stratum in each count. The stratum is Zariski-open and dense in the null cone, smooth, connected, and a cone with its apex removed.

Over sixty random null elements, built as $Q_t(e_t+\vec\zeta)$ with $\vec\zeta^{2}=e_t$, the norm vanished to $5.2\times10^{-14}$ and the idempotent $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$ satisfied $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$ to $2.0\times10^{-15}$.

In the potency vocabulary the cone splits exactly. A lightlike element with $Q_t\neq0$ is the scaled idempotent $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t$, and a lightlike element with $Q_t=0$ is a nilpotent; the light ray of the material slice is the first family, because on that slice the only nilpotent is the apex.

### Two Predicates, Opposite Answers

On the null cone the first predicate decides the second.

$$
N=0\ \Longrightarrow\ B^{2}=-Q_t^{2},
\qquad
\text{so on }\mathcal N:\quad B^{2}\neq0\iff Q_t\neq0 .
$$

**Norm-degeneracy reduces to a condition on the scalar part, and the scalar part is what the spectral description needs.** The eigenvalue sum is $2Q_t$ and the eigenvalue product is $N=0$; if $Q_t$ were zero both would vanish and the spectrum would be $\{0\}$. So one number does both jobs: the non-zero scalar part is what keeps the two eigenvalues apart and what puts the product on the cone.

The discriminant is non-zero on the stratum.

$$
\Delta_\Phi=4Q_t^{2}-4N=4Q_t^{2}\neq0 .
$$

So the stratum is the locus of elements with vanishing norm and non-vanishing discriminant. In the $2\times2$ matrix images the sentence reads: the determinant is zero and the discriminant is not. That is the exact opposite of the previous stratum, where the determinant was non-zero and the discriminant was not.

The two gradients are independent.

$$
\vec\nabla_\Phi N=2(Q_t,\vec Q),\qquad \vec\nabla_\Phi B^{2}=2(0,\vec Q),
$$

and they are proportional only if $Q_t=0$ or $\vec Q=0$, neither of which holds on the stratum. So the null cone and the spectral cone cross transversally along the whole stratum, and their intersection — the doubly degenerate stratum — is nowhere dense in the null cone there.

### Five Descriptions of One Condition

| description | statement | what it fixes |
| --- | --- | --- |
| predicate | $N=0$, $B^{2}\neq0$ | the two invariants |
| cone difference | $\mathcal N\setminus\mathcal S$ | the position among the strata |
| scalar part | $Q_t\neq0$ on $\mathcal N$ | the eigenvalue sum, half of it |
| idempotent form | $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}\neq0,e_t$ | the direction and the coefficient |
| spectrum | $\{\digamma_{\mathrm{scl}},0\}$, $\digamma_{\mathrm{scl}}\neq0$ | the spectral type |

The descriptions are equivalent and each names a different datum. The pair $(\digamma_{\mathrm{scl}},\tilde\Pi_{\mathrm{id}})$ is determined by the element, and the element by the pair, so the correspondence is a bijection and not a parametrisation with a kernel. That matters for what follows: there is no redundancy in the decomposition of a null element, and the only freedom is the freedom to describe the same element twice.

The second description is the one that survives every later test. An element of the stratum is a scaled projector, and the projection is primitive: it is not a sum of two non-zero orthogonal idempotents. Everything in §*The Description That Survives* is a consequence of primitivity, and everything in §*The Description That Fails* is a consequence of the scale being a scale of a null object.

### The Geometry: a Bundle Over the Directions

The stratum is the total space of a punctured-line bundle.

$$
\mathbb{C}^{\times}\times\{\text{primitive idempotents}\}\longrightarrow\Sigma_{01},
\qquad
(\digamma_{\mathrm{scl}},\tilde\Pi_{\mathrm{id}})\mapsto\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}} .
$$

The base is a smooth affine quadric with two points removed. A primitive idempotent is $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+\vec Z)$ with $\vec Z^{2}=e_t$, a root of $+1$; a root that is a pure vector has $\vec Z=\vec\zeta\in\mathbb{C}^{3}$ with

$$
\zeta_x^{2}+\zeta_y^{2}+\zeta_z^{2}=-1,
$$

which is an affine quadric of complex dimension two. The two roots that are not pure vectors are the central ones $\vec Z=\pm e_t$, which give $\tilde\Pi_{\mathrm{id}}=e_t$ and $\tilde\Pi_{\mathrm{id}}=0$; they are the two points removed. After removing them and multiplying by $\mathbb{C}^{\times}$ the count is $2+1=3$ complex and $4+2=6$ real.

The base is the complexified celestial sphere. The Hermitian idempotents are $\vec\zeta=i\vec n$ with $\vec n\in S^{2}$, and they form a two-sphere inside the quadric, since $(i\vec n)^{2}=e_t$ for every real unit $\vec n$. So the real directions sit in the complex directions as the real slice of the quadric, and the rest of the quadric is the complexification.

The bundle has a canonical section. The map

$$
[\tilde Q]\longmapsto\frac{\tilde Q}{2Q_t}
$$

sends a null line to its unique idempotent. It is a section because each line contains exactly one idempotent, and it is canonical because $Q_t$ is determined by the element and not chosen. This is the geometric content of §*Normalise by the Weight*: the stratum normalises itself by its own trace, because no modulus is available.

### The Cone, Its Closure and Its Boundary

The stratum is a cone with its apex removed, and its closure is the whole null cone.

$$
\overline{\Sigma_{01}}=\mathcal N,\qquad
\mathcal N\setminus\Sigma_{01}=\Sigma_{00}=\{\tilde Q^{2}=0\}.
$$

The removed part is the set of nilpotent directions and the apex. At those points $Q_t=0$, the idempotent $\tilde Q/(2Q_t)$ is undefined, and the direction is not a projector but a null flag. So the stratum's boundary inside the cone is exactly the locus on which its own parametrisation fails, which is not true of the previous stratum and is the reason the two mixed strata behave so differently.

The stratum is connected and it is homogeneous. It is a single orbit of $\mathbb{C}^{\times}\times\mathbb{B}^{\times}$ acting by scaling and inner automorphisms, because the group of invertibles acts transitively on the primitive idempotents. So no element of the stratum is distinguished from any other except by the value of $\digamma_{\mathrm{scl}}$, and the value of $\digamma_{\mathrm{scl}}$ is fixed by the element.

The stratum lies on the boundary of the group of invertibles. A path in $\Sigma_{11}$ (the apotent sector) that reaches $N=0$ lands in $\Sigma_{01}$ unless it also reaches $B=0$, in which case it lands in $\Sigma_{00}$. So the stratum is what a massive element becomes when its mass goes to zero without its momentum going to zero, and the doubly degenerate stratum is what it becomes when both go.

## Geometry

### Geometry, in Brief

The element is a scale times a primitive idempotent, and both factors are determined by the element.

$$
\tilde Q=\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}},\qquad
\digamma_{\mathrm{scl}}=2Q_t,\qquad
\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}=\frac{1}{2}\left(e_t+\vec\zeta\right),\qquad
\vec\zeta=\frac{\vec Q}{Q_t},\qquad
\vec\zeta^{2}=e_t .
$$

The idempotent has trace one half in the scalar part and norm zero.

$$
\operatorname{Sc}\tilde\Pi_{\mathrm{id}}=\tfrac12,\qquad
N(\tilde\Pi_{\mathrm{id}})=0,\qquad
B^{2}(\tilde\Pi_{\mathrm{id}})=-\tfrac14 .
$$

Each null line contains exactly one idempotent. On the line $\mathbb{C}\tilde\Pi_{\mathrm{id}}$ the equation $(\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}})^{2}=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ reduces to $\digamma_{\mathrm{scl}}^{2}=\digamma_{\mathrm{scl}}$, whose solutions are $0$ and $1$. Computed: $\digamma_{\mathrm{scl}}=2$ misses idempotence by $1.55$ and $\digamma_{\mathrm{scl}}=i$ by $1.10$.

### The Scale and the Direction

The element factors, and the factorisation is unique.

$$
\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}},\qquad
\digamma_{\mathrm{scl}}=2Q_t,\qquad
\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{\digamma_{\mathrm{scl}}},\qquad
\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}} .
$$

The identity $\tilde Q^{2}=(Q_t^{2}-B^{2})e_t+2Q_t\vec Q$ becomes $\tilde Q^{2}=2Q_t^{2}e_t+2Q_t\vec Q=2Q_t\tilde Q$ after substituting $B^{2}=-Q_t^{2}$; dividing by $4Q_t^{2}$ gives $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$.

**The direction is a root of $+1$ and not an isotropic vector.** The vector part of a null element is not isotropic: $\vec\zeta=\vec Q/Q_t$ satisfies $\vec\zeta^{2}=e_t$, which in components is $\zeta_x^{2}+\zeta_y^{2}+\zeta_z^{2}=-1$, so its vector square is $B^{2}(\vec\zeta)=-1$ and not zero. This is the opposite of the previous stratum, where the vector part was isotropic and the scalar part was arbitrary. The two mixed strata divide the null directions of the algebra between them: one carries the isotropic vectors, the other the roots of $+1$.

The idempotent is a projector of trace one half and norm zero.

$$
\operatorname{Sc}\tilde\Pi_{\mathrm{id}}=\tfrac12,\qquad
N(\tilde\Pi_{\mathrm{id}})=0,\qquad
B^{2}(\tilde\Pi_{\mathrm{id}})=-\tfrac14,\qquad
\operatorname{Sc}\tilde\Pi_{\mathrm{id}}'=\tfrac12,\qquad
N(\tilde\Pi_{\mathrm{id}}')=0 .
$$

The two idempotents of the pair are both null, and their sum is invertible.

$$
e_t=\tilde\Pi_{\mathrm{id}}+\tilde\Pi_{\mathrm{id}}',\qquad
N(e_t)=1,\qquad
N(\tilde\Pi_{\mathrm{id}})=N(\tilde\Pi_{\mathrm{id}}')=0,\qquad
\tilde\Pi_{\mathrm{id}}\tilde\Pi_{\mathrm{id}}'=0 .
$$

So the identity of the algebra is the sum of two null idempotents, and neither summand is degenerate in the spectral sense. The null cone contains the pieces of an invertible element and not the unit; that is the whole difference between this stratum and the open one.

### Unit Weight and Norm Zero

The two invariants measure different things, and the idempotent separates them.

| quantity | value on $\tilde\Pi_{\mathrm{id}}$ | what it measures |
| --- | --- | --- |
| $\operatorname{Sc}\tilde\Pi_{\mathrm{id}}$ | $\tfrac12$ | the weight, half the trace in the matrix model |
| $N(\tilde\Pi_{\mathrm{id}})$ | $0$ | the multiplicative invariant |
| $B^{2}(\tilde\Pi_{\mathrm{id}})$ | $-\tfrac14$ | the discriminant, the separation of the modes |
| $\operatorname{rank}\tilde\Pi_{\mathrm{id}}$ | $1$ | the primitivity, in the matrix model |

In the matrix model the idempotent is a rank-one projector with trace one. Its image is one-dimensional, its kernel is three-dimensional, and its determinant vanishes. So the four numbers are one number and one rank: the projector is normalised by its trace and annihilated by its determinant.

This is the table to consult whenever a reader wants one of the invariants to be a probability. Twice the scalar part of the idempotent is one, so the idempotent is a state in the sense of having unit weight; its norm is zero, so the norm is not that weight. Both statements are about the same element, and they are not in conflict: the norm is a multiplicative invariant of the algebra and the trace is an additive one.

### Normalise by the Weight

The usual normalisation needs a modulus, and the modulus is zero.

$$
\tilde Q\longmapsto\frac{\tilde Q}{\sqrt N}\quad\text{fails},\qquad
\tilde Q\longmapsto\frac{\tilde Q}{2Q_t}\quad\text{succeeds}.
$$

The replacement is not a convention, because it is unique. On the line $\mathbb{C}\tilde\Pi_{\mathrm{id}}$ the idempotence condition is $\digamma_{\mathrm{scl}}^{2}=\digamma_{\mathrm{scl}}$, so the only idempotents on the line are $0$ and $\tilde\Pi_{\mathrm{id}}$ itself; the value $\digamma_{\mathrm{scl}}=1$ is forced, and the induced map on the projectivisation is a section. Computed: $\digamma_{\mathrm{scl}}=2$ misses idempotence by $1.55$ and $\digamma_{\mathrm{scl}}=i$ by $1.10$, so neither a real rescaling nor a phase rescaling preserves the normalisation.

So the phase of the coefficient is a datum and not a representative. A reader who is used to scaling a spinor by a phase will expect the ray to be indifferent to it. The algebra says the opposite: the ray is a projective class, and the idempotent is the canonical representative of the class, so any change of the representative is a change of the element and not a change of description.

The same statement read forwards is that null lines split into two kinds. A line with $Q_t\neq0$ contains one idempotent; a line with $Q_t=0$ contains none, because every point on it is a nilpotent. So the base of the bundle is the set of lines that carry a normalisation, and the removed conic is the set that does not.

### What the Direction Does Not Fix

The direction fixes the spectral data and the scale fixes the eigenvalue.

$$
\tilde\Pi_{\mathrm{id}}\ \text{fixed}\ \Longrightarrow\ e_\pm,\ \vec\zeta,\ \text{the idempotent pair, the kernels fixed};\qquad
\digamma_{\mathrm{scl}}\ \text{fixed}\ \Longrightarrow\ \text{the eigenvalue fixed}.
$$

The two factors vary independently. Two elements with the same direction and different scales are different elements with the same idempotent, the same idempotent pair and the same annihilators; two elements with the same scale and different directions are different elements with the same spectrum and different everything else. So the stratum's data split into a projective part and a scale part with no interaction, which is the sharpest sense in which an element here is a direction and a number.

That split is not available on the open stratum. There the scale and the direction are entangled: the modulus is built from the same coefficients that fix the eigenvalues, and changing one changes the other. Here the modulus is zero on every element, so it constrains nothing, and the two factors separate completely.

## The Elements

### The Elements, in Brief

The spectrum is $\{\digamma_{\mathrm{scl}},0\}$ with distinct roots, so every spectral object exists and is unique.

$$
p_{\tilde Q}(X)=X(X-\digamma_{\mathrm{scl}}),\qquad
e_{+}=\tilde\Pi_{\mathrm{id}},\qquad
e_{-}=e_t-\tilde\Pi_{\mathrm{id}},\qquad
\tilde Q=\digamma_{\mathrm{scl}}\,e_{+}+0\cdot e_{-}.
$$

The two spectral idempotents are both in the stratum, and they are orthogonal. So the identity decomposes into two null idempotents: $e_t=\tilde\Pi_{\mathrm{id}}+\tilde\Pi_{\mathrm{id}}'$ with $N=1$, $N(\tilde\Pi_{\mathrm{id}})=N(\tilde\Pi_{\mathrm{id}}')=0$.

The powers are linear in the element.

$$
\tilde Q^{n}=\digamma_{\mathrm{scl}}^{\,n-1}\tilde Q,\qquad n\ge1,
$$

checked at $\digamma_{\mathrm{scl}}^{6}$ for $n=7$ to $1.9\times10^{-10}$ and at $n=2$ to $8.9\times10^{-15}$.

### The Spectrum and the Two Idempotents

The eigenvalues are distinct and one of them is zero.

$$
\eta_{+}=\digamma_{\mathrm{scl}}=2Q_t,\qquad
\eta_{-}=0,\qquad
\eta_{+}\eta_{-}=N=0,\qquad
\eta_{+}+\eta_{-}=2Q_t .
$$

Distinctness is what the eigenbasis needs, and it holds. The minimal polynomial is $X(X-\digamma_{\mathrm{scl}})$, of degree two with distinct roots, so the element is semisimple, the spectral idempotents are unique, and the spectral decomposition has two terms.

**The zero coefficient is a value and not a missing term.**

$$
\tilde Q=\digamma_{\mathrm{scl}}\,e_{+}+0\cdot e_{-},\qquad
e_{-}=e_t-e_{+}\neq0 .
$$

So the writing is genuinely two-term: the idempotent $e_{-}$ is present, non-trivial, and carries weight zero. This is the exact point where this stratum and the previous one differ, and the difference is a single number: there the coefficient of the second term was undefined because the second idempotent did not exist; here it is defined and equal to zero.

The menu calls the stratum's writing one-term, and the algebra says two-term with a zero coefficient. Both are correct and they are counting different things. The number of non-zero terms is one; the number of terms is two; and the distinction is exactly whether the second idempotent exists. A one-term writing would mean the element is a scale times the identity, which is the centre and not this stratum.

The diagonal matrix is diagonal and singular.

$$
\mathsf M_{Q}=\begin{pmatrix}\digamma_{\mathrm{scl}}&0\\0&0\end{pmatrix},\qquad
\operatorname{rank}\mathsf M_{Q}=1 .
$$

So the element and its diagonal matrix have the same rank. An element of the stratum is rank one, its diagonal matrix is rank one, and its two one-sided operators are rank two: the rank doubles on each side because multiplication acts on a four-dimensional space instead of a two-dimensional one.

### The Eigenbasis and the Joint Eigenbasis

The eigenbasis exists, and so does the joint eigenbasis of the two one-sided actions.

$$
L_{\tilde Q}\big|_{\text{eigenbasis}}=\operatorname{diag}(\digamma_{\mathrm{scl}},\digamma_{\mathrm{scl}},0,0),\qquad
R_{\tilde Q}\big|_{\text{eigenbasis}}=\operatorname{diag}(\digamma_{\mathrm{scl}},0,\digamma_{\mathrm{scl}},0).
$$

Four joint eigenvectors exist. The element commutes with itself, so $L_{\tilde Q}$ and $R_{\tilde Q}$ commute; the four basis vectors $\tilde\Pi_{\mathrm{id}}$, $\vec\Pi_{\mathrm{nil},-}$, $\vec\Pi_{\mathrm{nil},+}$, $\tilde\Pi_{\mathrm{id}}'$ are simultaneous eigenvectors with the pairs $(\digamma_{\mathrm{scl}},\digamma_{\mathrm{scl}})$, $(\digamma_{\mathrm{scl}},0)$, $(0,\digamma_{\mathrm{scl}})$, $(0,0)$. Computed: the commutator was $2.8\times10^{-16}$, both operators were diagonalisable with spectra $\{\digamma_{\mathrm{scl}},\digamma_{\mathrm{scl}},0,0\}$, and each had rank two.

The right eigenvalue is the value index. It is $\digamma_{\mathrm{scl}}$ on the spinor space $S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id}}$ and zero on $S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id}}'$. So the two spinor spaces are distinguished by the right action and not by the left: the left action gives each of them the same spectrum, and the right action separates them. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

This is the sharpest contrast with the previous stratum. There the two eigenvalues coincided, the centraliser was the dual numbers, and the joint eigenspace was one line. Here the eigenvalues are distinct, the centraliser is $\mathbb{C}\oplus\mathbb{C}$, and there are four joint eigenvectors. Both strata are degenerate in one predicate; only one of them is degenerate in its eigenstructure.

### The Centraliser and Its Four Idempotents

The centraliser is the span of the two idempotents.

$$
\mathbb{C}[\tilde Q]=\{a\tilde\Pi_{\mathrm{id}}+b\tilde\Pi_{\mathrm{id}}'\}\cong\mathbb{C}\oplus\mathbb{C},
\qquad
\dim_{\mathbb{C}}\mathbb{C}[\tilde Q]=2 .
$$

It contains exactly four idempotents.

$$
0,\qquad e_t,\qquad \tilde\Pi_{\mathrm{id}},\qquad \tilde\Pi_{\mathrm{id}}' .
$$

Solving $a^{2}=a$ and $2ab+b^{2}=b$ gives $(a,b)\in\{(0,0),(1,0),(0,1),(1,-1)\}$, and the fourth pair gives $\tilde\Pi_{\mathrm{id}}'=e_t-\tilde\Pi_{\mathrm{id}}$. All four were checked to $1.9\times10^{-16}$, and no random element commuted with $\tilde Q$ in two hundred draws.

A four-idempotent centraliser is what a two-point spectrum gives. A dual-number centraliser has two; a $\mathbb{C}\oplus\mathbb{C}$ has four; the whole algebra has infinitely many. So the count of idempotents in the centraliser is a rough measure of how much of the spectrum is alive, and the three strata order as two, four and infinitely many.

### The Powers Are Linear

Every power of a null element is the element itself, up to a scalar.

$$
\tilde Q^{n}=\digamma_{\mathrm{scl}}^{\,n-1}\tilde Q,\qquad
\tilde Q^{2}=\digamma_{\mathrm{scl}}\tilde Q,\qquad
B^{2}(\tilde Q^{n})=\digamma_{\mathrm{scl}}^{2n-2}B^{2}(\tilde Q)\neq0 .
$$

There is no growth in the power. The previous stratum had a defect that accumulated a coefficient $n$; here there is no defect and the power is a rescaling. Iterating a null element produces the same element, and the iteration is visible only in the scale.

The functional calculus is evaluation at two points.

$$
f(\tilde Q)=f(\digamma_{\mathrm{scl}})\tilde\Pi_{\mathrm{id}}+f(0)\tilde\Pi_{\mathrm{id}}',
$$

which is the two-term writing read as an algebra homomorphism. It is the exact analogue of the open stratum's $f(\eta_{+})e_+ + f(\eta_{-})e_-$, with one of the two values fixed at zero.

## Peirce Data

### Peirce Data, in Brief

The modulus is zero and the unit factor diverges.

$$
\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{N}=0,\qquad
\frac{\tilde Q}{\varrho\,e^{i\theta_{\mathrm{pha}}}}\ \text{undefined},\qquad
N(\tilde Q^{-1})\ \text{undefined}.
$$

The element has no inverse and no logarithm.

$$
N(\tilde Q\tilde X)=0\ \text{for every }\tilde X,\qquad
N\bigl(e^{X}\bigr)=e^{2X_t}\neq0\ \text{for every }X .
$$

The second identity was checked over thirty random $X$ to $3.4\times10^{-13}$: the image of the exponential misses the null cone entirely, so no logarithm reaches the stratum.

The flow leaves the cone and never returns.

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(\cos(\theta B)e_t+\sin(\theta B)\,\vec U\right),\qquad
N\bigl(e^{\theta\tilde Q}\bigr)=e^{2\theta Q_t}\neq0 ,
$$

with $\vec U=\vec Q/B$ and $\vec U^{2}=e_t$. At $\theta=0.3$, $1$, $2$ the gap between the computed norm and $e^{2\theta Q_t}$ was $2.5\times10^{-16}$, $7.1\times10^{-16}$ and $7.2\times10^{-15}$.

### The Modulus Is Zero

The complete polar decomposition begins with a square root that does not exist.

$$
\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{N}=0,\qquad
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde Q_1\ \text{has no solution with }N(\tilde Q_1)=1 .
$$

**The failure is total and it is not repairable.** A normalisation by the norm would need $N\neq0$, and the normalisation by the trace is available instead. But the polar word is not only a normalisation: the modulus is its first factor, and every later factor is obtained by dividing by it. So the failure of the first factor removes all of them.

The physical name for the failure is the absence of a rest frame. The modulus is the factor by which the polar word carries an element to the ray of the identity, so the value $\varrho\,e^{i\theta_{\mathrm{pha}}}=0$ is exactly the statement that no unit carries $\tilde Q$ to the scalar line. A null element has no frame in which it stands still, and the algebraic reason is the vanishing of the modulus and not the vanishing of the momentum.

The modulus is the only failure, and it is the whole of the failure. Everything downstream of the modulus fails with it: the inverse, the logarithm, the generator, the polar decomposition and the unit-group parametrisation. Everything upstream of it is intact: the spectrum, the idempotents, the idempotent pair, the kernels, the powers. The stratum is therefore not a place where the algebra stops working; it is a place where one input to one construction is zero.

### No Inverse

The element is a zero divisor and it annihilates a plane.

$$
\tilde Q\tilde X=0\ \text{has a two-dimensional solution space},\qquad
\tilde X\tilde Q=0\ \text{has another},\qquad
\tilde Q\tilde Q^{\natural}=N e_t=0 .
$$

The vanishing of the norm is the vanishing of the product with the conjugate. That is one line and it is the exact statement: $N(\tilde Q)=0$ means $\tilde Q\tilde Q^{\natural}=0$, so the conjugate is a non-zero element that the element annihilates. In a division algebra this cannot happen; here it happens on a cone of real dimension six.

The left multiplication is onto, not invertible. Its image is the right ideal $\tilde\Pi_{\mathrm{id}}\mathbb{B}$, of complex dimension two, and its kernel is the plane $\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}'$. So the element maps a four-dimensional algebra onto a two-dimensional ideal and kills a two-dimensional ideal, and the count adds up: $2+2=4$.

### No Logarithm

The exponential never lands on the null cone.

$$
N\bigl(e^{X}\bigr)=e^{2X_t}\qquad\text{for every }X\in\mathbb{B}.
$$

The identity is a determinant identity. In the $2\times2$ matrix image the norm is the determinant and the scalar part is half the trace, so $N(e^{X})=\det(e^{X})=e^{\operatorname{tr}X}=e^{2X_t}$. It is exact, it holds for every element, and it was checked over thirty random elements to $3.4\times10^{-13}$.

So the stratum is disjoint from the image of the exponential. Every exponential is invertible with a non-zero norm; every element of the stratum has zero norm; hence no element of the stratum is the exponential of anything. A massless element has a flow — the exponential is defined on it — but it is not itself a flow's endpoint.

The same statement forbids one-parameter subgroups in the cone. A subgroup of the group of invertibles is a set $\{e^{\theta X}\}$, and every member of it has norm $e^{2\theta X_t}\neq0$. So the null cone contains no one-parameter subgroup, and the stratum contains no curve through the identity. A ray is a generator, and no finite amount of it is a ray.

### The Flow Leaves the Cone

The exponential of a null element is a rotation with a scale, and it is invertible.

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(\cos(\theta B)e_t+\sin(\theta B)\,\vec U\right),\qquad
\vec U=\frac{\vec Q}{B},\qquad
\vec U^{2}=e_t .
$$

The root exists here and the axis does not degenerate. $B^{2}\neq0$, so $B$ is a non-zero square root and $\vec U$ is a well-defined root of $+1$. The exponential is therefore an ordinary rotation composed with a scale: the same formula as on the open stratum, with the same axis, and with no truncation and no defect.

The norm of the flow is a pure exponential.

$$
N\bigl(e^{\theta\tilde Q}\bigr)=e^{2\theta Q_t},
$$

computed as $2.5\times10^{-16}$, $7.1\times10^{-16}$, $7.2\times10^{-15}$ away from the formula at $\theta=0.3,1,2$. So the flow lies on the cone only where $e^{2\theta Q_t}$ vanishes, which is nowhere: the flow leaves the cone at $\theta=0$ and does not return.

This is the sharpest difference from the previous stratum's flow. There the exponential stayed in the stratum for every parameter, because the defect was invariant under the flow. Here the exponential leaves immediately, because the norm is not invariant: $N$ is the determinant and the determinant of a flow is exponential in the trace.

### The Hermitian Norm

The Hermitian norm of the flow is a quadratic form in cosine and sine.

$$
\bigl\langle e^{\theta\tilde Q}\bigr\rangle_{*}
=\lvert e^{\theta Q_t}\rvert^{2}\left(\lvert\cos(\theta B)\rvert^{2}+\lvert\sin(\theta B)\rvert^{2}\lVert\vec U\rVert^{2}\right),
\qquad
\lVert\vec U\rVert^{2}=\sum_{\imath\in\{x,y,z\}}\lvert U_{\imath}\rvert^{2},
$$

checked over twenty random null elements and three parameters each to a relative error of $3.2\times10^{-15}$.

The factor in the parenthesis is the whole story. It is a weighted average of $1$ and $\lVert\vec U\rVert^{2}$, and it is one at every $\theta$ exactly when $\lVert\vec U\rVert^{2}=1$. A random complex null element had $\lVert\vec U\rVert^{2}=6.68$, so its flow grows without bound; a material null element has $\lVert\vec U\rVert^{2}=1$ because $\vec U$ is a real unit vector.

On the material massless slice the flow is unitary. For $E=1.7$ and $\vec n=(0,0.6,0.8)$ the computed Hermitian norm at $\theta=0.5$, $1.2$ and $3.0$ was $1.000000000000000$ each time. So a massless momentum generates a unitary one-parameter group, and it does so although it is a zero divisor, has no inverse, no logarithm and no polar decomposition.

That combination is the entry's central structural fact. The flow needs a root and a spectrum; it does not need a modulus. So the stratum has a unitary dynamics and no polar decomposition, and the previous stratum had a polar decomposition and a non-unitary dynamics. The two descriptions are genuinely independent, and each stratum exhibits one and not the other.

## Spinors and the Peirce Index

### The Operators and the Annihilators

Both multiplications are $\digamma_{\mathrm{scl}}$ times a projection.

$$
L_{\tilde Q}^{2}=\digamma_{\mathrm{scl}} L_{\tilde Q},\qquad
R_{\tilde Q}^{2}=\digamma_{\mathrm{scl}} R_{\tilde Q},\qquad
\operatorname{rank}L_{\tilde Q}=\operatorname{rank}R_{\tilde Q}=2,\qquad
\dim\ker L_{\tilde Q}=\dim\ker R_{\tilde Q}=2 .
$$

The two kernels are different planes that meet in one line.

$$
\ker L_{\tilde Q}=\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}',\qquad
\ker R_{\tilde Q}=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}',\qquad
\ker L_{\tilde Q}\cap\ker R_{\tilde Q}=\mathbb{C}\tilde\Pi_{\mathrm{id}}' .
$$

Computed: both ranks are two, the sum of the two kernels is three-dimensional, and the intersection is one-dimensional.

In the idempotent basis the two operators are diagonal and different.

$$
L_{\tilde Q}/\digamma_{\mathrm{scl}}=\operatorname{diag}(1,1,0,0),\qquad
R_{\tilde Q}/\digamma_{\mathrm{scl}}=\operatorname{diag}(1,0,1,0).
$$

### Two Planes, Not One

Left and right multiplication have different kernels.

$$
\ker L_{\tilde Q}=\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}',\qquad
\ker R_{\tilde Q}=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}',
$$

where $\vec\Pi_{\mathrm{nil},+}\in S_{+}$ and $\vec\Pi_{\mathrm{nil},-}\in S_{-}$ are the nilpotents of the pair. Each kernel is a complex plane, and the two are distinct: the left action kills the nilpotent of $S_{+}$, the right action kills the nilpotent of $S_{-}$, and only the frozen line $\mathbb{C}\tilde\Pi_{\mathrm{id}}'$ is common.

The shared line is the frozen mode.

$$
\ker L_{\tilde Q}\cap\ker R_{\tilde Q}=\mathbb{C}\tilde\Pi_{\mathrm{id}}'.
$$

Computed: both kernels are two-dimensional, their sum is three-dimensional, and their intersection is one-dimensional. The line is spanned by $\tilde\Pi_{\mathrm{id}}'$, the idempotent of the zero eigenvalue, which satisfies $\tilde\Pi_{\mathrm{id}}'\tilde Q=\tilde Q\tilde\Pi_{\mathrm{id}}'=0$.

So the two one-sided readings lose different information. The left action annihilates the plane $\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}'$; the right action annihilates $\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}'$. Only the frozen line is lost on both sides, and everything else that is lost is lost on one side only.

The element itself is in neither kernel. $\tilde Q^{2}=\digamma_{\mathrm{scl}}\tilde Q\neq0$, so the element is not annihilated by itself on either side; it is annihilated by its conjugate, which is a different element of the stratum. That is the exact shape of a zero divisor: the annihilator is not the element but its mirror.

### The Spinor Spaces Are the Planes

The two spinor spaces are the minimal left ideals.

$$
S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id}}=\mathbb{C}\tilde\Pi_{\mathrm{id}}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+},
\qquad
S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id}}'=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}',
\qquad
\mathbb{B}=S_{+}\oplus S_{-}.
$$

On each, the left action is $\operatorname{diag}(\digamma_{\mathrm{scl}},0)$; the right action is $\digamma_{\mathrm{scl}}$ on the whole of $S_{+}$ and zero on the whole of $S_{-}$.

$$
L_{\tilde Q}\big|_{S_{\pm}}=\operatorname{diag}(\digamma_{\mathrm{scl}},0),
\qquad
R_{\tilde Q}\big|_{S_{+}}=\digamma_{\mathrm{scl}}\,\mathrm{id},
\qquad
R_{\tilde Q}\big|_{S_{-}}=0 .
$$

**A spinor space is not an eigenspace.** Each contains one vector of each eigenspace of the left action, and each eigenspace contains one vector of each spinor space: the two decompositions are transverse. The right action, by contrast, does select: it is scalar on one spinor space and zero on the other, which is why the value index is a right eigenvalue and not a left one.

## Multiplication

### The Product Stays on the Cone

**The norm is multiplicative, so the null cone is closed under multiplication.**

$$
N(\tilde Q_2\tilde Q)=N(\tilde Q_2)N(\tilde Q)=0
\qquad\Longrightarrow\qquad
\Sigma_{01}\cdot\Sigma_{01}\subseteq\mathcal N .
$$

So the sector is closed on the cone and not closed in itself. A product of two null elements is null, hence lies in one of the two strata of the cone, and the product is never an invertible element. Over three hundred random pairs the product landed in the stratum three hundred times, which is the generic answer and not the only one.

All three outcomes occur, and the two exceptional ones need special pairs.

| outcome | witness | what the pair has to be |
| --- | --- | --- |
| in the stratum | $\tilde\Pi_{\mathrm{id},+}^{2}=\tilde\Pi_{\mathrm{id},+}$ | any non-orthogonal pair whose product is idempotent up to scale |
| the origin | $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$ | orthogonal idempotents |
| the nilpotent stratum | $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id}}'=bE_{12}$ | a complementary pair with one corner turned on |

The third witness is the interesting one. With $\tilde\Pi_{\mathrm{id}}'=\tilde\Pi_{\mathrm{id},-}+bE_{12}$ for $b\neq0$, which is again a primitive idempotent, the product is

$$
\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id}}'=bE_{12}=\frac{b}{2}\left(\vec e_x+i\vec e_y\right),
$$

a non-zero nilpotent of index two: $N=0$, $B^{2}=0$, and the square vanishes. Computed for $b=1.7$: the product had $N=0$, $B^{2}=0$ and square zero, while both factors were idempotents of norm zero.

The generic product is in the stratum and the exceptional products are in the closure. That is the same pattern as the previous stratum's products, with one difference: there the product could not leave the group of invertibles, and here it cannot leave the cone. The two sectors are closed in different directions, and each closure is the multiplicative version of its own predicate.

### Sums Are Not Products

Addition leaves the cone immediately.

$$
N(\tilde P_1+\tilde P_2)=N_1+N_2+2\left(Q_{1t}Q_{2t}+\vec Q_1\cdot\vec Q_2\right),
$$

and for two null elements only the pairing survives. The sum is null exactly when $Q_{1t}Q_{2t}+\vec Q_1\cdot\vec Q_2=0$, and otherwise it carries a non-zero norm. On the material slice the pairing of two momenta is $-E_1E_2+\vec p_1\cdot\vec p_2$, and the formula becomes the one displayed in §*The Material Slice*.

So multiplication and addition behave in opposite ways here. The product of two null elements is always null; the sum is null only on a hypersurface. That asymmetry is what makes the sector a multiplicative object and the light cone a cone: a cone is closed under scaling and not under translation.

## Relation to the Two Cones

$\Sigma_{01}=\mathcal N\setminus\mathcal S$: the element lies on the null cone and off the spectral-degenerate cone, so $N=0$ and $B^2\neq0$. It is the light cone minus its apex, and it is the only sector on which the spectral decomposition exists and the inverse does not.

## Comparison with the Other Three Sectors

$\Sigma_{01}$ has real dimension $6$; it shares the vanishing of $N$ with $\Sigma_{00}$ and the non-vanishing of $B^2$ with $\Sigma_{11}$. Its elements are zero divisors of rank one, scaled idempotents, whereas the elements of $\Sigma_{11}$ are invertible.

## Consequences

An element of $\Sigma_{01}$ has spectrum $\{2q_t,0\}$ or a complex scaled pair, is a zero divisor, has a full eigenbasis but no inverse; the polar description fails while the spectral one survives.

## The Generators, the Eigenvalues, and the Element

The generators act with one vanishing eigenvalue and one non-zero one; the element is a non-zero scale times an idempotent, and the scalar is the surviving datum.

## The Hermitian Sector

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_t e_t+i\vec q,\qquad q_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3,
$$

so $B^2=-|\vec q|^2$ and $N=q_t^2-|\vec q|^2$. The conditions $N=0$ and $B^2\neq0$ give $q_t\neq0$ and $\vec q=q_t\vec u$ with $\vec u\in S^2$. Hence

$$
\Sigma_{01}\cap\mathbb{B}_{\Psi}
=\{q_t(e_t+i\vec u):\ q_t\in\mathbb{R}^{\times},\ \vec u\in S^2\}.
$$

A parametrisation is

$$
\tilde Q=q_t(e_t+i\vec u),\qquad q_t\in\mathbb{R}^{\times},\quad \vec u\in S^2.
$$

The normal form is

$$
\tilde Q=c\,\tilde\Pi_{\mathrm{id}},\qquad c=2q_t\in\mathbb{R}^{\times},\qquad
\tilde\Pi_{\mathrm{id}}=\frac{1}{2}(e_t+i\vec u),\qquad
\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},
$$

with $\tilde\Pi_{\mathrm{id}}$ Hermitian. The spectrum is $\{2q_t,0\}$ and $B^2=-q_t^2$. Thus every Hermitian scaled idempotent is a non-zero real multiple of a Hermitian idempotent.

Multiplication by $i$ sends this element to

$$
i\tilde Q=q_t(i e_t-\vec u)\in\mathbb{B}_{\Phi}.
$$

Since

$$
N(i\tilde Q)=-N(\tilde Q),\qquad B^2(i\tilde Q)=-B^2(\tilde Q),
$$

the vanishing and non-vanishing of both invariants is unchanged. Multiplication by $i$ therefore preserves $\Sigma_{01}$ as a set and swaps its Hermitian and anti-Hermitian halves; it does not permute the four sectors. The inverse move is multiplication by $-i$, since $i^2=-1$.

## The Anti-Hermitian Sector

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i r_t e_t+\vec r,\qquad r_t\in\mathbb{R},\quad \vec r\in\mathbb{R}^3,
$$

so $B^2=|\vec r|^2$ and $N=|\vec r|^2-r_t^2$. The conditions $N=0$ and $B^2\neq0$ give $r_t\neq0$ and $\vec r=r_t\vec u$ with $\vec u\in S^2$. Hence

$$
\Sigma_{01}\cap\mathbb{B}_{\Phi}
=\{r_t(i e_t+\vec u):\ r_t\in\mathbb{R}^{\times},\ \vec u\in S^2\}.
$$

A parametrisation is

$$
\tilde Q=r_t(i e_t+\vec u),\qquad r_t\in\mathbb{R}^{\times},\quad \vec u\in S^2.
$$

The normal form is

$$
\tilde Q=c\,\tilde\Pi_{\mathrm{id}},\qquad c=2ir_t\in i\mathbb{R}^{\times},\qquad
\tilde\Pi_{\mathrm{id}}=\frac{1}{2}(e_t-i\vec u),\qquad
\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},
$$

with $\tilde\Pi_{\mathrm{id}}$ Hermitian. The spectrum is $\{2ir_t,0\}$ and $B^2=r_t^2$. Thus every anti-Hermitian scaled idempotent is a non-zero purely imaginary multiple of a Hermitian idempotent.

If $\tilde Q=c\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}$ Hermitian, then $i\tilde Q=(ic)\tilde\Pi_{\mathrm{id}}$: multiplication by $i$ keeps the Hermitian projector and moves the coefficient from $\mathbb{R}^{\times}$ to $i\mathbb{R}^{\times}$ (in the displayed parametrisations the axis changes sign). Equivalently, from the Hermitian parametrisation, $i q_t(e_t+i\vec u)=q_t(i e_t-\vec u)$; from the anti-Hermitian parametrisation, $i r_t(i e_t+\vec u)=-r_t(e_t-i\vec u)$. The identities $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$ again show that the sector is preserved and its two halves are swapped, not that the four sectors are permuted. The inverse move is multiplication by $-i$, since $i^2=-1$.

## The Material Slice

### The Material Slice, in Brief

On the material sector the norm is one real equation and the stratum is the light cone.

$$
\tilde P_\Phi=iEe_t+\vec p_\Phi,\qquad
N=-E^{2}+\lvert\vec p_\Phi\rvert^{2},\qquad
B^{2}=\lvert\vec p_\Phi\rvert^{2},
$$

so

$$
\Sigma_{01}\cap\mathbb{B}_{\Phi}
=\left\{iE\left(e_t+\vec n\right)\ :\ E\neq0,\ \lvert\vec n\rvert=1\right\},
$$

a cone of real dimension three inside a stratum of real dimension six. The idempotent is $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t-i\vec n)$, and it is Hermitian.

**The sum of two null momenta is massive unless they are parallel.**

$$
N(\tilde P_1+\tilde P_2)=-2E_1E_2\left(1-\cos\theta\right),
\qquad
m^{2}=2E_1E_2\left(1-\cos\theta\right),
$$

checked over one hundred random pairs to $7.1\times10^{-15}$.

### The Light Cone

On the material slice the norm is the interval and the vector square is the momentum squared.

$$
\tilde P_\Phi=iEe_t+\vec p_\Phi,\qquad
N=-E^{2}+\lvert\vec p_\Phi\rvert^{2},\qquad
B^{2}=\lvert\vec p_\Phi\rvert^{2}\ge0 .
$$

The stratum is one real equation and one inequality.

$$
N=0\iff\lvert\vec p\rvert=\lvert E\rvert,\qquad
B^{2}\neq0\iff\vec p\neq0 ,
$$

so

$$
\Sigma_{01}\cap\mathbb{B}_{\Phi}
=\left\{iE\left(e_t+\vec n\right)\ :\ E\neq0,\ \lvert\vec n\rvert=1\right\},
$$

a cone of real dimension three: one for the energy and two for the direction. The apex $\vec p=0$ with $E=0$ is excluded, and it belongs to the doubly degenerate stratum.

A momentum costs one real equation because its norm is real on the material slice; a general element costs two because its norm is complex, so $N=0$ is a pair of real equations that must hold together. So nullness of a momentum is one condition inside the sector, and nullness of a field is the intersection of two.

The idempotent is the Hermitian projector along the direction.

$$
\tilde\Pi_{\mathrm{id}}=\frac{\tilde P_\Phi}{2Q_t}=\frac{1}{2}\left(e_t-i\vec n\right),\qquad
\tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}},\qquad
\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}
$$

for every real unit $\vec n$, checked to machine zero. So the material idempotents are a two-sphere inside the complex quadric, and the two-sphere is the celestial sphere of the momentum.

The momentum is one spinor times its conjugate. In the matrix model the null momentum is rank one and anti-Hermitian, so $-i\tilde P_\Phi$ is a positive rank-one element and factors through a column:

$$
\tilde P_\Phi=i\,\zeta\zeta^{\dagger},\qquad
\zeta\in\mathbb{C}^{2},\qquad
\zeta^{\dagger}\zeta=2E,
$$

checked to $3\times10^{-15}$ on null momenta of three energies. Here $\zeta$ is a two-component column, not the root of $+1$ written $\vec\zeta$ above. The cone sees $\zeta$ only through the projector $\zeta\zeta^{\dagger}$: the rotation $\zeta\mapsto e^{i\xi_{\mathrm{pot}}}\zeta$ leaves $\tilde P_\Phi$ unchanged, so the cone holds the ray of the spinor and not its phase.

The two moduli carry the energy and the mass. Off the cone the matrix has the eigenvalues $Q_t\pm iB$, whose moduli are $E\pm\lvert\vec p\rvert$ on the material slice. Their sum is twice the energy, their product is the mass squared,

$$
\left(E+\lvert\vec p\rvert\right)\left(E-\lvert\vec p\rvert\right)=E^{2}-\lvert\vec p\rvert^{2}=m^{2},
$$

and their ratio is

$$
\frac{E-\lvert\vec p\rvert}{E+\lvert\vec p\rvert}=e^{-2\theta_{\mathrm{rap}}}.
$$

At $\vec p=0$ the ratio is one and the two moduli coincide at $m$; at $\lvert\vec p\rvert=E$ it is zero and the smaller one is gone. The rank drop is the limit of a ratio that the boost sets, not a separate condition.

This is why the cone derives no spin. A helicity is the weight of a phase under the little group, and the phase is exactly what $\tilde P_\Phi$ does not see. So the cone supplies the ray and cannot supply the weight, which is the division of labour of I.10.an read as a computation rather than as a claim.

The name for the material element is the light ray. It has a direction, an energy and a phase; it has no rest frame, no inverse and no generator. Those six statements are the six computations of this entry read on the material slice, and none of them is an extra assumption. A light ray in this sense is not a trajectory and not a world line: it is one null element, with its projector, its spectrum and its two annihilators.

### The Two Frequencies, One of Them Zero

The spectrum on the material slice is $\{2iE,\,0\}$.

$$
\eta_{+}=2iE,\qquad
\eta_{-}=0,\qquad
\tilde P_\Phi=2iE\,\tilde\Pi_{\mathrm{id}} .
$$

The non-zero eigenvalue is the light-cone frequency and the zero eigenvalue is the frozen mode. The spectral writing has two terms, the first non-zero and the second zero, and the second idempotent is present and non-trivial.

The element is anti-Hermitian and the idempotent is Hermitian. $\tilde P_\Phi^{*}=-\tilde P_\Phi$ on the material slice, while $\tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}}$. So the momentum is an imaginary multiple of a projector, and the projector is the object with unit trace. The pair is the algebraic form of the statement that a state is a projector and a momentum is a weight.

### The Sum of Two Rays

**Two null momenta sum to a massive one unless they are parallel.**

$$
N(\tilde P_1+\tilde P_2)=-2E_1E_2\left(1-\cos\theta\right),
\qquad
m^{2}=2E_1E_2\left(1-\cos\theta\right),
$$

checked over one hundred random pairs to $7.1\times10^{-15}$.

The three limiting cases are the three kinematic statements.

| configuration | $N$ | $B^{2}$ | where the sum lies |
| --- | --- | --- | --- |
| parallel, any energies | $0$ | $(E_1+E_2)^{2}$ | the stratum: one ray with the summed energy |
| equal energies, $\theta=\pi/2$ | $-2E^{2}$ | $2E^{2}$ | the open stratum: a massive element |
| equal energies, $\theta=\pi$ | $-4E^{2}$ | $0$ | the scalar line: the rest frame |

The first row is energy additivity. Two collinear rays are one ray, and its vector square is the square of the summed energy. That is not a new theorem; it is the statement that the stratum is a cone and that parallel null momenta are proportional.

The third row is the rest frame of a pair. Two equal and opposite rays have zero total momentum and non-zero total energy; their sum is a point of the scalar line, which is the stratum read by the previous entry. So the rest frame is reachable as a sum of two light rays, and the mass of the pair is the whole of the energy in that frame.

The second row is the generic case, and it is the one that matters. No addend is massive and the sum is, so mass is not additive and is not carried by either summand. In this algebra the mass of a sum of two null momenta is exactly the failure of the two to be parallel, and the measure of that failure is $1-\cos\theta$.

## The Informational Slice

In $\mathbb{B}_{\Psi}$ the element is $\tilde Q=q_t(e_t+i\vec u)$ with $q_t\in\mathbb{R}^{\times}$ and $|\vec u|=1$: a non-zero real multiple of the Hermitian idempotent $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$. Its spectrum is $\{2q_t,0\}$, $N=0$ and $B^2=-q_t^2\neq0$. The informational reading is the pure state: the projector is the state, the scale $2q_t$ is its weight, and the element is a zero divisor with a full eigenbasis and no inverse.

Multiplication by $i$ gives $q_t(i e_t-\vec u)\in\mathbb{B}_{\Phi}$, with $N$ and $B^2$ negated, so the sector is preserved and the halves are exchanged.

## The Reach of the Three Carriers

The three carriers meet the stratum in three different ways, and one of them is the whole carrier minus a line.

| carrier | dimension | invariant on it | intersection with $\Sigma_{01}$ |
| --- | --- | --- | --- |
| the centre $\mathbb{C}e_t$ | $2$ real | $B^{2}=0$, $N=q_t^{2}$ | empty |
| the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ | $4$ real | $N=0$ everywhere, $B^{2}=-q_t^{2}$ | the whole carrier minus the line $q_t=0$ |
| the material sector $\mathbb{B}_{\Phi}$ | $4$ real | both vary | the light cone minus the apex, real dimension three |

**The centre is empty, and the emptiness is exact.** On the centre $N=q_t^{2}$, which vanishes only at the apex, and the apex is in the doubly degenerate stratum. So the light cone of the first carrier is a single point: a null scalar amplitude is the zero amplitude. The reading is that a scale and a phase are not a direction, and the stratum's content is a direction.

The ideals are almost the whole algebra. Every member of $S_\pm$ has $N=0$ and $B^{2}=-q_t^{2}$ for its scalar part $q_t$, so $B^{2}$ vanishes exactly on the line $q_t=0$. Hence

$$
\Sigma_{01}\cap S_{\pm}=\{q_t\neq0\},
$$

an open dense subset of the carrier, of real dimension four. **A spinor value is a null element at almost every point of its carrier**, and the exceptions are a set of real codimension two.

That is a strong statement about spinors and it is worth separating from the physics. The norm of every element of a minimal left ideal is zero, so the norm cannot grade a spinor: all spinor values have the same norm. What distinguishes them is the right action, which is $\digamma_{\mathrm{scl}}$ on $S_+$ and zero on $S_-$, and the value index that names it.

Why the list records $\mathbb{B}_{\Phi}$ and not $\mathbb{B}_{\Psi}$. The two are exchanged by multiplication by $i$, so they are one real four-space up to the algebra's own complex structure, and

$$
\mathbb{B}_{\Psi}=i\,\mathbb{B}_{\Phi}=\mathbb{R}e_t\oplus 2\pi i\vec\nu_{\Phi},\qquad
2\pi\vec\nu_{\Phi}=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},
$$

whose scalar piece is a line inside the centre and whose vector piece is $i$ times the spin-one space. Recording it would list the centre and the spin-one space a second time, and the spin content would not change. The representative is $\mathbb{B}_{\Phi}$ because the material dictionary lands there: a four-momentum $i(E)e_t+\vec p$ has an imaginary scalar part and a real vector part, so it is anti-Hermitian and not Hermitian.

The material share of a carrier is one direction. $\mathbb{B}_{\Phi}\cap S_{\pm}=\mathbb{R}\,i\tilde\Pi_{\mathrm{id},\pm}$, which has $N=0$ and $B^{2}=\tfrac14$, so it is a null four-vector along the frame's third axis. So the material light rays meet the spinor carrier in exactly one direction, the one the frame already names, and every other material ray lies in a different carrier.

## The Null Cone

### The Quadratic Form

$$
N(\tilde X)=\langle\tilde X\rangle_{\natural}=X_t^{2}+X_x^{2}+X_y^{2}+X_z^{2}=\det\mathsf{M}_2(\tilde X).
$$

The form is complex-bilinear, symmetric, non-degenerate, and of rank four. Its zero set is the cone; its non-zero values are the norm.

### The Complex Cone

Complexifying the four-dimensional real space of the algebra gives $\mathbb{C}^{4}$, and $N$ extends to a complex-bilinear form on it. The zero set

$$
\{\tilde X\in\mathbb{C}^{4}:N(\tilde X)=0\}
$$

is a **complex cone of complex dimension three**: a quadric, smooth away from its vertex, and irreducible.

### The Real Slice

The slice of the block in which the norm is a Minkowski interval is the **Hermitian** slice, $Q_t=q_t$ real and $Q_j=i q_j$ real, where

$$
N=\det\mathsf{M}_2(\tilde Q)=q_t^{2}-(q_x^{2}+q_y^{2}+q_z^{2}),
$$

the interval of inertia $(1,3)$. This is the **informational** form of a four-vector: Hermitian, with a real time coefficient. Multiplying by $i$ gives the **material** form $\tilde P_\Phi=i\tilde P$, anti-Hermitian, and the multiplication flips the sign of the norm:

$$
N(i\tilde P)=-N(\tilde P)=-E^{2}+\lvert\vec p\rvert^{2},
$$

the same sum of four squares with the time coefficient imaginary, which is the corpus's four-momentum. The two forms have the same zero set, so the real light cone below is common to both: three-dimensional, and with the vertex removed it has two components, the future and the past cones.

### Why the Two Descriptions Differ

The complex cone is one connected quadric. The real cone splits into two halves because the real form is indefinite — the one minus is $i^{2}=-1$ on the time slot — and it is the *sign of the time component* that separates the halves. That sign is what "future" and "past" mean, and it is lost in the complexification.

## Null Directions

### A Direction Is a Sign

Two null vectors that differ by a positive real factor have the same direction. A direction is therefore an equivalence class, and the class is what the sky is made of. In the algebra the class of a null element is what a light signal's propagation direction is: the vector $\tilde X$ has no scale that any observation can fix, only a direction and an overall factor.

### The Spinor Factorisation

A null element has rank-one matrix, so it factors:

$$
\mathsf{M}_2(\tilde X)=\xi\,\upsilon_{\mathrm{spr}}^{\mathsf T},
\qquad \xi,\upsilon_{\mathrm{spr}}\in\mathbb{C}^{2},
$$

and for a **Hermitian** null element the two spinors are conjugate,

$$
\mathsf{M}_2(\tilde X)=\operatorname{tr}\mathsf{M}_2(\tilde X)\,\xi\,\xi^{\dagger},
$$

with $\xi$ determined up to the phase $e^{i\alpha}$ and the trace a real scale. Both statements are verified numerically: the factorisation is exact, and multiplying $\xi$ by a phase leaves the outer product unchanged.

### What the Phase Means

The phase is not observable in the null direction, which is why a direction is a point of the projective spinor space and not of the spinor space. But the phase is observable in interference, and it is the same phase that the two-to-one cover of the group acts on. So the null direction's "sign" and the group's two-fold cover are the same phenomenon in two costumes.

### The Sphere of Null Directions

For the real cone the directions form a two-sphere:

$$
\{\text{future null directions}\}\cong S^{2}\cong\mathbb{CP}^{1},
$$

and the isomorphism is the spinor factorisation: a point of $\mathbb{CP}^{1}$ is a spinor up to phase, and the map to the null direction is the outer product.

## The Projectivised Space

### The Complex Projectivisation

Projectivising the complex cone gives

$$
\{\tilde X\in\mathbb{CP}^{3}:N(\tilde X)=0\}\cong\mathbb{CP}^{1}\times\mathbb{CP}^{1},
$$

the Klein quadric. The two factors are the two spinor values, and the isomorphism is the statement that a complex null direction is a pair of projective spinors, one of each value.

That is the same two-factor structure that *The Two Commuting Complex Triples* finds in the algebra and that *The Self-Dual and Anti-Self-Dual Split* finds in the field strength. It is worth naming once: the complex null cone's projectivisation is a product, and the product's two factors are the self-dual and anti-self-dual halves.

### The Real Boundary

For the real cone only one factor survives as a real sphere, and the sky is

$$
S^{2}\cong\mathbb{CP}^{1}\cong\text{the celestial sphere}.
$$

So the real sky sits inside the Klein quadric as the set of **conjugate pairs**: a null direction is real precisely when its two spinors are conjugate to one another, and the real points are the fixed set of the conjugation that exchanges the two factors.

### The Boundary of the Mass Shell

The mass shell of a particle of mass $m$ is the hyperboloid $N=m^{2}$ in the Hermitian representative used in this section, and $N=-m^{2}$ in the material representative; the sign is the representative's and the cone is common to both. Its boundary in the projectivised momentum space is the null cone: as $m\to0$ the hyperboloid approaches the cone, and the projectivised hyperboloid approaches the sky.

So the sky is the boundary of every mass shell, and the statement "the massless representations are limits of the massive ones" is the statement that the boundary is where the limits live.

## The Massless Limit

### The Limit of the Boost

A boost of rapidity $\theta_{\mathrm{rap}}$ acting on a momentum of mass $m$ takes it to

$$
m\cosh\theta_{\mathrm{rap}},\qquad m\sinh\theta_{\mathrm{rap}},
$$

in the time and boost directions. As $\theta_{\mathrm{rap}}\to\infty$ with $m$ fixed, both components grow without bound and the ratio tends to one: the momentum becomes null. So the null cone is reached at infinite rapidity, and it is a limit and not a value.

### The Contraction

The stabiliser of a momentum changes in that limit. For $m>0$ it is $SU(2)$, the rotations about the momentum. For $m=0$ it is $E(2)$, the Euclidean group of the plane: the rotations about the momentum *and* the two null rotations that shear it. So the little group grows in the limit, and the growth is the reason the massless labels are not a limit of the massive ones in the naive sense.

*The Little Group of a Massive Particle: $\mathrm{SU}(2)$* and *The Little Group of a Null Momentum: $E(2)$* treat the two groups; the point here is that the boundary's group is larger.

### What Survives

The compact part survives, and the two extra generators are the ones that leave the null momentum fixed without being rotations. So the massless limit is not a degeneration of the little group into a smaller one, as a reader might expect from "the mass shell shrinks"; it is a degeneration into a larger one, with the labels reorganised.

## The Massless Representations as Limits

### The Two Labels

The massive labels are two numbers: the mass, which is continuous, and the spin, which is a half-integer. The massless labels are the helicity, a half-integer, and a continuous parameter that the little group's non-compact part carries.

### Why the Limit Is Not Term by Term

The massive module of spin $j$ does not converge to a single massless module as $m\to0$. It splits: the $2j+1$ states fall into helicity multiplets, and the multiplicities diverge as the mass goes to zero because the little group has grown. The corpus's statement in *Wigner's Classification: Two Casimirs, Three Orbits* is the orbit statement; the module statement is that the limit exists only after a reorganisation.

### The Cusp

The mass shell's two Casimirs, $N=-m^{2}$ and the Pauli–Lubanski scalar, are independent for $m>0$ and become dependent on the cone: $N=0$ makes the Pauli–Lubanski vector proportional to the momentum, with the helicity as the constant. So the label space folds along the cone, and the fold is why the massless label set is not the $m\to0$ limit of the massive one.

### The Two Halves Separate

The massless limit is where the two values of the fermion carrier stop talking to each other. On the cone the Pauli–Lubanski vector is proportional to the momentum, $W_{\imath}=hP_{\imath}$, so the helicity is Lorentz invariant; and because the two chiral projectors both reduce to the helicity projectors, chirality and helicity coincide. A mass term is the only term in the Dirac equation that couples the two halves, so at $m=0$ the pair $(\tfrac12,0)\oplus(0,\tfrac12)$ degenerates into two independent carriers, one per helicity.

That is the representation-theoretic content of "the two halves separate", and it is why the massless fermion's two helicities may be described by separate Weyl fields while the massive one may not: the coupling that would have to be removed is exactly the mass. *The Dirac Pair and the Mass Term* proves the corresponding statement for $m\neq0$.

## The Conformal Group

### The Sky and Its Möbius Action

The Lorentz group acts on the sky, and its action is by Möbius transformations:

$$
\xi\mapsto\frac{a\xi+b}{\xi+d},
\qquad
\begin{pmatrix}a&b\\c&d\end{pmatrix}\in SL_2(\mathbb{C}).
$$

So the group of the sky is $SL_2(\mathbb{C})$ acting on $\mathbb{CP}^{1}$, and this is the same $SL_2(\mathbb{C})$ that the block has been studying as the group of unit-norm elements of the biquaternion algebra.

### What the Two–Two Splitting of the Covers

The Möbius action is two-to-one from $SL_2(\mathbb{C})$ to its projective version, and the sky's conformal group is the projective version. So the conformal group of the sky is *smaller* than the biquaternion group by the centre, and the biquaternion group's extra element is the sign.

That is the same statement as *The Two-Sheeted Cover and the Topology of the Group*: the double cover is invisible on the sky and visible in interference.

### The Conformal Group of Spacetime

The conformal group of four-dimensional Minkowski space is larger than the Lorentz group: it adds dilations and the special conformal transformations. It is not the biquaternion group and is not contained in it. What the biquaternion group supplies is the Lorentz part and the sky's Möbius action; the rest is an extension.

This is worth stating plainly because the conformal group is often claimed for Clifford algebras. The claim that is true is that $SL_2(\mathbb{C})$ acts conformally on the sky and that the sky is the boundary of the compactified Minkowski space; the claim that is false is that the biquaternion algebra's group *is* the four-dimensional conformal group.

### Where It Sits in the Block

The null cone is the boundary of the mass shell, the sky is its projectivisation, the sky's group is the projective biquaternion group, and the massless representations live on the cone. So the cone is where the block's group theory, its projective geometry, and its massless physics meet, and it is the natural end of the structural part of the block.

## The Interpretations

### I.10.ai — One Zero Is a Value, Not a Missing Mode

Read: the spectrum $\{\digamma_{\mathrm{scl}},0\}$ with distinct roots, the two spectral idempotents, and the diagonal matrix $\operatorname{diag}(\digamma_{\mathrm{scl}},0)$.

**A zero eigenvalue is a number and not an absence.** The sector has one non-zero mode and one frozen mode; both are eigenvalues, both have idempotents, and the second coefficient is a well-defined zero. Nothing is missing from the spectral description, and the two-term writing is unique.

The reading is that masslessness is a spectral value and not a spectral breakdown. A massless element still has two eigenvalues and still has an eigenbasis; what it does not have is a second non-zero eigenvalue. So a massless object is not an object whose description has collapsed: it is an object described by the same description with one entry set to zero.

The contrast with the previous stratum is exact and it is the section's main comparison. There the eigenvalues coincided and the eigenbasis died; here they are distinct and the eigenbasis lives. Two strata, both degenerate in one predicate, and opposite in their spectral health.

The boundary. The reading is of the spectrum. A zero eigenvalue in this algebra is one frozen mode of one element, not an empty state and not a second particle.

### I.10.aj — Normalise by the Weight When the Norm Is Gone

Read: $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$, $\operatorname{Sc}\tilde\Pi_{\mathrm{id}}=\tfrac12$, $N(\tilde\Pi_{\mathrm{id}})=0$, and the uniqueness of the idempotent on each null line.

A normalisation needs a scale, and the modulus is not the only available scale. The inverse of the norm does not exist here; the inverse of the scalar part does, and it lands exactly on the idempotent. So the canonical representative of a null line is the projector, and every null line with a non-zero scalar part has exactly one.

The reading is that a ray is normalised by its weight and not by its length. In a theory of massless objects the natural normalisation is the energy, which is a component of the momentum, and not a length built from the whole vector. The algebra states the same preference: the component is invertible, the length is not.

The map is a section and not a convention. If the normalisation were a choice there would be a family of representatives and a redundancy between them; uniqueness says there is one representative and no freedom. A phase freedom on a spinor representative is therefore a freedom of the module and not of the element.

The absence of a rest frame is the same failure. The polar word is the algebra's own boost to the scalar line, so a vanishing modulus means that no unit reaches that line from a null element, and the absence of a rest frame is a statement about the modulus and not about the momentum.

The boundary. The word *weight* is a reading of the scalar part. Off the material slice $\digamma_{\mathrm{scl}}$ is a complex number with no energy interpretation.

### I.10.ak — Unit Weight and Norm Zero: the Norm Is Not a Probability

Read: $\operatorname{Sc}\tilde\Pi_{\mathrm{id}}=\tfrac12$, $N(\tilde\Pi_{\mathrm{id}})=0$, $\operatorname{rank}\tilde\Pi_{\mathrm{id}}=1$.

An element can have unit weight and zero norm. In the matrix model the idempotent is a rank-one projector with trace one; its norm, which is its determinant, vanishes. So the two invariants answer two questions: the trace counts dimensions, the norm multiplies.

The reading is a prohibition. Any interpretation that makes $N$ a Born weight, a probability or a normalisation of a state is refuted by one element. The norm is a multiplicative invariant: it is the determinant, it is what survives a product, and it vanishes on the projectors that carry unit trace.

The prohibition bites hardest exactly where a reader most wants it not to. A massless state is the natural place to hope that a null norm means a null probability; the rank-one projector shows that a state of zero norm is a perfectly good state of unit weight. The two quantities are different quantities, and the algebra keeps them apart.

The boundary. The trace is a matrix-model trace and the norm is the quaternionic norm; the identification of either with a physical normalisation is a further step that this entry does not take.

### I.10.al — No Inverse and No Generator: a Ray Is One-Way

Read: the two annihilator planes, the vanishing of $\tilde Q\tilde Q^{\natural}$, and the identity $N(e^{X})=e^{2X_t}$.

The element annihilates, and it is annihilated by an element other than itself. It is a zero divisor, so it has no inverse; and the exponential never lands on the cone, so it has no logarithm. Both failures have the same cause: the norm is zero, and the norm is what the inverse inverts and what the exponential produces.

The reading is that a massless element is a generator and never a finite transformation. The exponential is defined on the element and gives the flow, but no element's exponential gives the element back. So the ray has a direction in time and no position; it can be integrated and it cannot be exponentiated.

The strongest form of the statement is about subgroups. The null cone contains no one-parameter subgroup, so no flow stays on the cone for an interval. A massless element generates a family that leaves the cone at once, and the family is a family of invertibles.

The boundary. *One-way* is a reading of non-invertibility. The algebra supplies the kernel and the image; it does not supply an arrow of time, and no theorem here is a statement about irreversibility.

### I.10.am — The Flow Is Unitary and the Polar Word Is Not

Read: $\langle e^{\theta\tilde Q}\rangle_{*}=\lvert e^{\theta Q_t}\rvert^{2}(\lvert\cos\rvert^{2}+\lvert\sin\rvert^{2}\lVert\vec U\rVert^{2})$, equal to one on the material null slice.

Two descriptions that are usually taken together come apart here. The flow needs a root and a spectrum: both exist. The polar word needs a modulus: it does not exist. So the stratum has a unitary one-parameter group and no polar decomposition, and the previous stratum had the reverse.

The reading is that unitarity of a flow is a spectral property and not a norm property. A null element can generate a unitary group, because the group is built from the axis and the angle; the norm enters only through the size of the axis in the Hermitian form, and on the material slice that size is one.

The measurement makes the point in one line. For a material null momentum of energy $1.7$ the computed Hermitian norm of the flow was $1.000000000000000$ at three different parameters, while the element itself has norm zero, no inverse and no logarithm. Nothing about the flow is degenerate; everything about the element's magnitude is.

The boundary. The Hermitian norm is a norm on the algebra, not on a state. A unitary flow on the algebra is not a statement that a physical evolution conserves probability.

### I.10.an — The Direction Is the Whole Frame Content

Read: the factorisation $\Sigma_{01}\leftrightarrow\mathbb{C}^{\times}\times\{\text{primitive idempotents}\}$ and the material base $S^{2}$.

An element is a direction and a complex scale, and nothing else. The base of the bundle carries the direction, the fibre carries the scale, and there is no third factor. On the material slice the base is the celestial sphere and the fibre is the energy.

The reading is a count of kinematic data. A massless momentum has a direction and an energy, and the algebra confirms that two data are enough and that no third is available. Everything else that a massless object is said to have — a polarisation, a helicity, a phase — is a datum of a module over the algebra and not of the element.

The claim has a sharp corollary about frames. Two elements with the same direction and the same scale are the same element, so a null element does not select a frame among the frames that share its direction; and it does not select a direction among the directions that share its energy. The stratum supplies no preferred frame at any of its points.

The boundary. The celestial sphere is the base of the material slice only. Over the complex algebra the base is the complex quadric, which is not a sphere and has no metric reading.

### I.10.ao — Two Losses, Not One

Read: $\ker L_{\tilde Q}\neq\ker R_{\tilde Q}$, with intersection the frozen line $\mathbb{C}\tilde\Pi_{\mathrm{id}}'$.

The element annihilates two different planes. The left action kills $\mathbb{C}\vec\Pi_{\mathrm{nil},+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}'$; the right action kills $\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id}}'$. Only the frozen line is killed by both, so the two one-sided readings lose different things and agree on one thing.

The reading is that a rank-one element is a filter with two faces. Multiplication by the element projects onto a plane and annihilates a plane, and the plane it annihilates depends on the side on which the product is taken. So a state passing through the element on the left loses one set of components and a state passing on the right loses another.

The two faces are transverse and not complementary. The two kernels are distinct planes of a four-dimensional space; their sum is three-dimensional, so they overlap in a line and their union is not the whole space. What is neither lost nor kept is one dimension of slack, and that dimension is the direction of the element itself, which is in neither kernel.

The boundary. The reading is about the linear maps $L_{\tilde Q}$ and $R_{\tilde Q}$ on the algebra. It is not a statement about a measurement on a state, and the two faces are not two outcomes.

### I.10.ap — Mass Is Not Additive

Read: $N(\tilde P_1+\tilde P_2)=-2E_1E_2(1-\cos\theta)$, verified over one hundred pairs.

Two massless momenta sum to a massive one unless they are parallel. No addend carries a mass; the sum does; and the mass is a function of the angle alone, once the energies are fixed. The formula is the algebraic form of $m^{2}=2E_1E_2(1-\cos\theta)$.

The reading is that mass is a property of an addition and not of an addend. A massless object is not a small massive object and it is not a massive object with a parameter set to zero: it is an element that is null, and nullness is not preserved by addition. The cone is closed under multiplication and not under translation.

The three rows of the table are three physical statements. Parallel rays add to one ray with the summed energy, which is energy additivity for a beam; a right angle gives a mass $\sqrt{2E_1E_2}$; and equal antiparallel rays give the scalar line, which is the centre-of-momentum frame of a pair with no momentum.

The boundary. The reading uses the material slice and the identification of $N$ with $-m^{2}$. In the full algebra the pairing is a complex bilinear form and the *angle* is a complex number.

### I.10.aq — A Pure Spinor Is Null

Read: $N=0$ on all of $S_\pm$, and $\Sigma_{01}\cap S_\pm=\{q_t\neq0\}$.

Every element of a minimal left ideal has zero norm. So the norm cannot grade a spinor: all spinor values have the same norm, namely zero, and the ideal is a complex plane of null elements.

The reading is that the norm is not a norm on spinor space. A spinor is graded by the right action, which is $\digamma_{\mathrm{scl}}$ on $S_+$ and zero on $S_-$, and by the value index. The left action and the norm agree on everything and distinguish nothing inside a carrier.

The material case makes the statement concrete. The material share of a carrier is one real direction, $\mathbb{R}\,i\tilde\Pi_{\mathrm{id},\pm}$, a null four-vector along the frame's third axis. So a material spinor is null by construction, and the frame's axis is the only direction in which a material spinor can point.

The boundary. The statement is about the algebra's own norm and not about a spinor inner product used in a quantum theory. A different form on a module can be definite; the algebra's norm is not that form.

### I.10.ar — The Massless Limit Is a Limit in the Element Only

Read: $\overline{\Sigma_{01}}=\mathcal N$, the divergence of $\tilde Q/\sqrt N$, and the connectivity of the stratum.

A path in the open stratum that reaches $N=0$ lands here. The element has a limit: it converges to a null element with a non-zero vector square. The modulus has no limit: it tends to zero, and the unit factor built from it diverges.

The reading is that two objects have two different limits. The element is continuous in the limit, and the description is not. A physical statement that is phrased in the description — a polar decomposition, a normalised state, a modulus and a phase — does not survive the limit even though the object it describes does.

The stratum is where the limit lands, and the doubly degenerate stratum is where it lands if the momentum also vanishes. So the boundary of the group of invertibles has two pieces, and only one of them keeps the spectral description. A path that reaches both walls at once loses everything at once.

The boundary. The reading is about a limit of elements in the algebra. It does not supply a limiting procedure for a theory, and it does not say that a massless theory is the limit of a massive one in any sense beyond the pointwise one.

## The Limits

**The massless reading needs the material slice.** *Massless* names the part of the stratum that the material sector reaches, where $N$ is the interval and $B^{2}$ is the momentum squared. In the full algebra the stratum is the null cone minus the spectral cone, and $Q_t$ is a complex number with no energy reading.

The idempotent is a state only after a choice of form. On the material slice $\tilde\Pi_{\mathrm{id}}$ is Hermitian, rank one and of unit trace, which is what a state is in the matrix model. Over the complex algebra a primitive idempotent need not be Hermitian, and then it is a null flag and not a state. The entry does not claim that every element of the stratum is a state.

The zero eigenvalue is not an empty mode and not a second particle. It is one eigenvalue of one element, with its own idempotent and its own line in both annihilators. A count of eigenvalues is a count of spectral data, not of particles.

The zero divisor is not a division by zero. It is a non-invertible element. The algebra supplies the kernel, the image and the annihilators; it does not supply a singularity and it does not supply an infinity.

The absence of a logarithm is a statement about the exponential's image. It says that no element of the stratum is $\exp$ of anything, and it therefore says that the stratum contains no one-parameter subgroup. It does not say that the element has no flow: the exponential is defined on it and the flow is a genuine one-parameter group.

The polynomial growth is a property of the Hermitian norm on the algebra. For a complex null element the flow's Hermitian norm grows as $\lvert\cos\rvert^{2}+\lvert\sin\rvert^{2}\lVert\vec U\rVert^{2}$; on the material slice it is exactly one. No growth here is the growth of a probability or of an amplitude.

The sum of two rays is a sum of elements. The mass formula is a statement about the algebra's norm on a sum, and it uses the identification of $N$ with $-m^{2}$ on the material slice. It is not a claim about the composition of two physical systems in any dynamical sense.

No dynamics is supplied. The entry describes one element at an instant, its two operators, its idempotent, its annihilators, its powers and its flow. It gives no evolution equation and no rate.

The numerical checks are checks of identities. Every identity was verified on at most a few hundred elements; the readings are arguments from the identities and stand or fall with them.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the massless equation is already displayed in the projectors, and the banner names the axis those projectors cost.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the equation above is an operator array and the mass is the off-diagonal entry that couples the two values. At $\nu_m=0$ each value decouples, and the two ideals are the two independent one-sided equations.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

- $\Sigma_{01}=\{N=0,\ B^{2}\neq0\}$ is the null cone minus the spectral cone: zero divisors with two distinct eigenvalues, of complex dimension three and real dimension six, smooth, connected, dense in the cone, with the apex removed and the nilpotent directions as its boundary.
- Every element is a non-zero multiple of a primitive idempotent, $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t$, and the pair $(\digamma_{\mathrm{scl}},\tilde\Pi_{\mathrm{id}})$ is determined by the element.
- The idempotent has scalar part $\tfrac12$, norm zero and vector square $-\tfrac14$: trace one and determinant zero in the matrix model.
- Each null line with non-zero scalar part contains exactly one idempotent, so the stratum carries a canonical section of its own projectivisation: the trace normalises what the norm cannot.
- The stratum is a $\mathbb{C}^{\times}$-bundle over the affine quadric $\vec\zeta^{2}=e_t$ minus two points; on the material slice the base is the celestial sphere and the fibre is the energy.
- The spectral description survives in full: distinct eigenvalues $\{\digamma_{\mathrm{scl}},0\}$, unique spectral idempotents, a two-term writing with a zero coefficient, a unique diagonal form $\operatorname{diag}(\digamma_{\mathrm{scl}},0)$, four joint eigenvectors, a four-idempotent centraliser, and linear powers.
- The polar description fails in full: the modulus is zero, there is no inverse, no logarithm, no polar decomposition, and the flow leaves the cone at once.
- The two one-sided operators are $\digamma_{\mathrm{scl}}$ times projections of rank two, with distinct kernels meeting in the line $\mathbb{C}\tilde\Pi_{\mathrm{id}}'$.
- The product of two null elements is always null, with three outcomes; the sum is null only on a hypersurface.
- The material part is the light cone minus the apex, of real dimension three; the two frequencies are $2iE$ and $0$; the idempotent is the Hermitian projector along the direction.
- Two null momenta sum to a massive element unless they are parallel: $m^{2}=2E_1E_2(1-\cos\theta)$.
- The flow is unitary on the material slice and non-unitary off it, and the stratum has the eigenbasis and not the modulus, which is the exact complement of the previous stratum.

### What the Reader Should Retain

**Masslessness is a failure of the magnitude and not of the spectrum.** An element can be a zero divisor, have no inverse, no logarithm and no polar decomposition, and still have two distinct eigenvalues, a unique eigenbasis and a unitary flow.

When the norm is gone the trace normalises. A null line has exactly one idempotent, and the idempotent is the canonical representative: trace one, determinant zero, rank one. The normalisation is not a convention.

A ray is a direction and a scale, and mass is what a sum of two rays costs. No addend is massive and the sum is, unless the two are parallel; the mass is a function of the angle and of nothing else.

The two mixed strata fail in opposite descriptions. The previous one keeps the modulus and loses the eigenbasis; this one keeps the eigenbasis and loses the modulus.

The null cone is the determinant-zero quadric: complex dimension three over $\mathbb{C}$, a two-component light cone in the real slice. Its projectivisation is the Klein quadric $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$, whose factors are the two values; the real sky is the diagonal, a two-sphere. Null directions come from spinors up to phase, and that phase is the sign that the double cover acts on. The mass shell's boundary is the cone, reached at infinite rapidity, and the little group *grows* there from $SU(2)$ to $E(2)$, which is why the massless representations are not the term-by-term limit of the massive ones. The Lorentz group acts on the sky by Möbius transformations, so the sky's conformal group is the projective biquaternion group, and the four-dimensional conformal group is larger and not contained in the algebra's group.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{01}=\{N=0,\ B^{2}\neq0\}$ | the stratum, the fourth of the five parts of the section |
| $\mathcal N$ | the null cone, the wall of invertibility |
| $\mathcal S$ | the spectral cone, the wall of separation |
| $\digamma_{\mathrm{scl}}=2Q_t$ | the coefficient of the idempotent shape in the element, the non-zero eigenvalue, fixed by the element; the potency is $\digamma_{\mathrm{ptc}}=1/\digamma_{\mathrm{scl}}=1/(2Q_t)$ |
| $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$ | the primitive idempotent, the direction |
| $\tilde\Pi_{\mathrm{id}}'=e_t-\tilde\Pi_{\mathrm{id}}$ | its complement, the idempotent of the zero eigenvalue |
| $\vec\zeta=\vec Q/Q_t$ | the root of $+1$ attached to the direction, $\vec\zeta^{2}=e_t$ |
| $e_+=\tilde\Pi_{\mathrm{id}},\ e_-=\tilde\Pi_{\mathrm{id}}'$ | the two spectral idempotents |
| $\mathsf M_{Q}=\operatorname{diag}(\digamma_{\mathrm{scl}},0)$ | the diagonal form of the element |
| $L_{\tilde Q}^{2}=\digamma_{\mathrm{scl}} L_{\tilde Q}$ | the one-sided operators are scaled projections |
| $\ker L_{\tilde Q},\ \ker R_{\tilde Q}$ | the two annihilator planes, meeting in $\mathbb{C}\tilde\Pi_{\mathrm{id}}'$ |
| $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ | the spinor spaces, minimal left ideals, entirely null |
| $E_{12}=(\vec e_x+i\vec e_y)/2$ | the corner nilpotent, whose product is in $\Sigma_{00}$ |
| $\vec U=\vec Q/B$ | the axis of the flow, $\vec U^{2}=e_t$ |
| $\langle\tilde X\rangle_{*}=\operatorname{Sc}(\tilde X\tilde X^{*})$ | the Hermitian norm |
| $\lVert\vec U\rVert^{2}=\sum_{\imath\in\{x,y,z\}}\lvert U_{\imath}\rvert^{2}$ | the size of the axis, one on the material slice |
| $\tilde P_\Phi=iEe_t+\vec p_\Phi$ | a material momentum, null when $\lvert\vec p\rvert=\lvert E\rvert$ |
| $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t-i\vec n)$ | the material idempotent, Hermitian, along the direction $\vec n$ |
| symbol | meaning |
|---|---|
| $N(\tilde X)=\langle\tilde X\rangle_{\natural}$ | the norm, equal to $\det\mathsf{M}_2(\tilde X)$ |
| null cone | $\{\tilde X:N(\tilde X)=0\}$ |
| $\xi,\upsilon_{\mathrm{spr}}$ | spinors in the rank-one factorisation |
| $\mathbb{CP}^{1}$ | projective spinor space, the sky |
| Klein quadric | $\{\tilde X\in\mathbb{CP}^{3}:N(\tilde X)=0\}\cong\mathbb{CP}^{1}\times\mathbb{CP}^{1}$ |
| helicity | the massless label carried by the null little group |

## Further Reading

In this category. [Relations between the N Norm and Spectral Regularity and Degeneracy: The Partition and the Four Regimes](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) is the parent entry and states the two predicates and the four strata. [The N-Regular, Spectrally Regular Sector: Apotent Elements (mass in motion)](the-n-regular-spectrally-regular-sector-apotent-elements.html) reads the open stratum, whose wall at $N=0$ is this entry. [The N-Regular, Spectrally Degenerate Sector: Scaled Unipotent Elements (the rest frame and the exceptional point)](the-n-regular-spectrally-degenerate-sector-scaled-unipotent-elements.html) reads the other mixed stratum, which fails in the opposite description: there the modulus survives and the eigenbasis does not. [The N-Degenerate, Spectrally Degenerate Sector: Nilpotent Elements (the vacuum and the ladder)](the-n-degenerate-spectrally-degenerate-sector-nilpotent-elements.html) reads the intersection of the two cones, which is this stratum's boundary and the part of the cone the apex and the nilpotent directions contribute; it is the entry that follows this one in the menu. [The Four Sectors on the Two Indefinite Slices](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy-the-two-indefinite-slices.html) places this stratum among the four cells of the slice, where it is the one of real dimension three.

Mathematics. [The N-Degenerate, Spectrally Regular Sector: Scaled Idempotent Elements](../articles_maths/the-n-degenerate-spectrally-regular-sector-scaled-idempotent-elements.html) is the source; [The Eigenbasis of a Spectrally Regular Biquaternion](../articles_maths/the-eigenbasis-of-a-spectrally-regular-biquaternion.html) owns the eigenbasis and the corner data on the whole spectrally regular part, [The Null Quadric and Its Projective Geometry](../articles_maths/the-null-quadric-and-its-projective-geometry.html) owns the rulings and the base of the bundle, and [The Polar Decomposition of an N-Degenerate Biquaternion](../articles_maths/the-polar-decomposition-of-an-n-degenerate-biquaternion.html) states where the modulus has no value.

The sources of this entry. [Relations between the N Norm and Spectral Regularity and Degeneracy: The Group of Invertibles, the Cone and the Orders](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy-the-group-of-invertibles.html) owns the cone, its rulings and the projective base. [Four-Vectors and the Interval](four-vectors-and-the-interval.html) owns the four-momentum chart and the light-cone frequencies. [Rotor, Spin, Pair and Carrier: A Survey of the Closure Block](rotor-spin-pair-and-carrier-a-survey-of-the-closure-block.html) owns the reach of the three carriers, which §*The Reach of the Three Carriers* summarises. [The Massless Fluid: Where the Label and Value Charts Both Fail](the-massless-fluid-where-the-label-and-value-charts-both-fail.html) is the place where both descriptions fail at once, and the natural continuation of §*The Limits*. [Norm and Pairing Conventions](norm-and-pairing-conventions.html) fixes the letters and the inertias. The divergence of the polar word in the limit is stated here, in §*The Massless Limit Is a Limit in the Element Only*.

- R. Penrose and W. Rindler, *Spinors and Space-Time*, Vol. 1 and 2, Cambridge University Press, 1984 and 1986 — null directions as spinors, the celestial sphere, and the Klein quadric.
- E. P. Wigner, "On unitary representations of the inhomogeneous Lorentz group", *Annals of Mathematics* 40 (1939) 149 — the null orbit and its little group.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 1, Cambridge University Press, 1995, §2.5 — the massless limit and the helicity labels.
- R. Penrose and W. Rindler, *Spinors and Space-Time*, Vol. 2, chapter on the conformal treatment of infinity — the sky as the boundary of compactified Minkowski space.
- *The Two Commuting Complex Triples* — the two-factor structure that the Klein quadric exhibits.
- *The Little Group of a Null Momentum: $E(2)$* — the group that the boundary's momentum preserves.
