# __Introduction to the Four Strata of Regularity and Radiality__

## Introduction

The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ carries two quadratic conditions on an element, each attached to one of its two structures. The **quaternionic norm** $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ decides invertibility: it vanishes precisely on the zero divisors, and its zero locus is the **null cone** $\mathcal N$. The **square of the vector part** $B^2=Q_x^2+Q_y^2+Q_z^2$ decides whether the two eigenvalues of $\tilde Q$ coincide: it vanishes precisely on the non-radial elements, and its zero locus is the **non-radial cone** $\mathcal S$.

Each condition has two values, zero or non-zero, and the two pairs of values cut the algebra into four disjoint strata. The four are indexed by $\Sigma_{ij}$, with $i=1$ when $N\neq0$ and $i=0$ when $N=0$, and $j=1$ when $B^2\neq0$ and $j=0$ when $B^2=0$:

$$
\Sigma_{11}=\{N\neq0,\ B^2\neq0\},\qquad
\Sigma_{10}=\{N\neq0,\ B^2=0\},\qquad
\Sigma_{01}=\{N=0,\ B^2\neq0\},\qquad
\Sigma_{00}=\{N=0,\ B^2=0\}.
$$

The first index is regularity: **Regular** means $N\neq0$, **Non-Regular** means $N=0$. The second index is radiality: **Radial** means $B^2\neq0$, **Non-Radial** means $B^2=0$. The four stratum names spell the two predicates out: Regular Radial, Regular Non-Radial, Non-Regular Radial, Non-Regular Non-Radial.

This article introduces the four strata as sets: the two conditions, the two cones they cut out, the partition, the geometry of the arrangement, and their relation to potency. Each stratum is developed in its own article: *The Regular Radial Stratum: Apotent Elements*, *The Regular Non-Radial Stratum: Scaled Unipotent Elements*, *The Non-Regular Radial Stratum: Scaled Idempotent Elements* and *The Non-Regular Non-Radial Stratum: Nilpotent Elements*. Potency in general — the shapes, their scaled versions and the apotent elements — is developed in *The Potencies of the Four Strata*, where the potency of each stratum is proved. The two individual conditions are *Regularity and Non-Regularity in the Biquaternion Algebra* and *The Spectrum of a Biquaternion*; the comparison of the two conditions, with the finer chain of invariants, is *Relations between the N Norm and the Regular and Radial Strata*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$, $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The quaternionic conjugation is ${}^{\natural}$, the quaternionic norm is $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$, central, and the product is the plain product unless stated otherwise.

## The Two Conditions and the Two Cones

**The two quadratic conditions.** For $\tilde Q=Q_te_t+\vec Q$ put

$$
B^2=Q_x^2+Q_y^2+Q_z^2,\qquad N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2.
$$

The square of the element and its characteristic polynomial are

$$
\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q=2Q_t\tilde Q-Ne_t,\qquad
p_{\tilde Q}(X)=X^2-2Q_tX+N.
$$

The eigenvalues are $Q_t\pm iB$, with discriminant $-4B^2$. Thus $N\neq0$ is the invertibility condition, and $B^2\neq0$ is the condition that the two eigenvalues are distinct.

| condition | predicate | zero locus | meaning |
|---|---|---|---|
| Regularity | $N=\langle\tilde Q\rangle_{\natural}\neq0$ | the null cone $\mathcal N=\{N=0\}$ | invertibility |
| Radiality | $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$ | the non-radial cone $\mathcal S=\{B^2=0\}$ | distinct eigenvalues |

**The null cone.** $\mathcal N=\{N=0\}$ is the set of non-invertibles: the zero divisors together with the origin. It is the irreducible complex hypersurface $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$, of complex dimension $3$ and real dimension $6$, smooth off the origin and singular only there, with gradient $\nabla N=2(Q_t,\vec Q)$.

**The non-radial cone.** $\mathcal S=\{B^2=0\}$ is the set on which the two eigenvalues coincide. It is the complex cone over the smooth conic $\{Q_x^2+Q_y^2+Q_z^2=0\}\subset\mathbb P^2$, with vertex the scalar line $\mathbb{C}e_t$; it has complex dimension $3$ and real dimension $6$, and its singular locus is exactly the scalar line, where $\nabla B^2=2(0,\vec Q)$ vanishes. It is not a norm cone: $B^2$ has no scalar term and is not multiplicative.

**The two cones are independent.** Neither cone contains the other. The witnesses are

$$
\tilde Q=e_t+i\vec e_x\in\Sigma_{01}\qquad(N=0,\ B^2=-1),
$$

a zero divisor with distinct eigenvalues, and

$$
\tilde Q=e_t+\vec e_x+i\vec e_y\in\Sigma_{10}\qquad(N=1,\ B^2=0),
$$

an invertible element with repeated eigenvalue. This is the independence of the two conditions, and it is why all four strata are non-empty.

**Intersection and tangency.** The two cones meet exactly in the nilpotent stratum:

$$
\mathcal N\cap\mathcal S=\{Q_t^2+B^2=0,\ B^2=0\}=\{Q_t=0,\ \vec Q^2=0\}=\Sigma_{00}.
$$

The identity $N-B^2=Q_t^2$ gives

$$
\nabla N=2(Q_t,\vec Q),\qquad \nabla B^2=2(0,\vec Q),
$$

which coincide exactly when $Q_t=0$; on the two cones that is $\Sigma_{00}$. The cones are therefore tangent along $\Sigma_{00}\setminus\{0\}$, and both are singular at the origin. Their intersection is nowhere transverse.

**The two cones and their strata.** The null cone splits into the origin, the non-zero nilpotents and the scaled idempotents,

$$
\mathcal N=\{0\}\uplus\mathcal N_{\mathrm p}\uplus\mathcal N_{\mathrm{np}},\qquad
\mathcal N_{\mathrm p}=\Sigma_{00}\setminus\{0\},\qquad
\mathcal N_{\mathrm{np}}=\Sigma_{01},
$$

and the non-radial cone splits into the nilpotents and the scaled unipotents,

$$
\mathcal S=\Sigma_{00}\sqcup\Sigma_{10}.
$$

The finer splits by the minimal polynomial are in *Relations between the N Norm and the Regular and Radial Strata*, §*The Chain of Invariants*.

## The Four Strata

**Definition.** For $i,j\in\{0,1\}$ the stratum $\Sigma_{ij}$ is the set of elements with $N\neq0$ if $i=1$ and $N=0$ if $i=0$, and with $B^2\neq0$ if $j=1$ and $B^2=0$ if $j=0$.

**Theorem (partition).** The four strata are disjoint, and they exhaust the algebra:

$$
\boxed{\ \mathbb{B}=\Sigma_{11}\sqcup\Sigma_{10}\sqcup\Sigma_{01}\sqcup\Sigma_{00}.\ }
$$

*Proof.* Each element has exactly one truth value for each of the predicates $N\neq0$ and $B^2\neq0$, hence lies in exactly one of the four combinations.

In cone notation,

$$
\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S),\qquad
\Sigma_{10}=\mathcal S\setminus\mathcal N,\qquad
\Sigma_{01}=\mathcal N\setminus\mathcal S,\qquad
\Sigma_{00}=\mathcal N\cap\mathcal S.
$$

Thus $\Sigma_{11}$ is the doubly regular stratum and $\Sigma_{00}$ the doubly degenerate one; $\Sigma_{10}$ and $\Sigma_{01}$ are the mixed strata.

| stratum | conditions | cone expression | name |
|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$ | Regular Radial: Apotent Elements |
| $\Sigma_{10}$ | $N\neq0$, $B^2=0$ | $\mathcal S\setminus\mathcal N$ | Regular Non-Radial: Scaled Unipotent Elements |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $\mathcal N\setminus\mathcal S$ | Non-Regular Radial: Scaled Idempotent Elements |
| $\Sigma_{00}$ | $N=0$, $B^2=0$ | $\mathcal N\cap\mathcal S$ | Non-Regular Non-Radial: Nilpotent Elements |

**The four strata in one table.**

| stratum | complex dim | real dim | elements | spectrum |
|---|---|---|---|---|
| $\Sigma_{11}$ | $4$ | $8$ | invertible semisimple with two distinct eigenvalues | $\{\lambda_+,\lambda_-\}$, distinct and non-zero |
| $\Sigma_{10}$ | $3$ | $6$ | scaled unipotents $Q_tu$, $u$ unipotent | $\{Q_t\}$, repeated, $Q_t\neq0$ |
| $\Sigma_{01}$ | $3$ | $6$ | scaled idempotents $\alpha\tilde\Pi_{\mathrm{id}}$ | $\{\alpha,0\}$, $\alpha\neq0$ |
| $\Sigma_{00}$ | $2$ | $4$ | non-zero nilpotents of index two, and the origin | $\{0\}$ |

**The four situations.** Each stratum answers the two questions of the arrangement — can $\tilde Q$ be inverted, and can its two eigenvalues be told apart? — differently:

- $\Sigma_{11}$ is the generic stratum: invertible, with two distinct non-zero eigenvalues, a unique two-term spectral decomposition and a finite polar word. It is open and dense, and it is the only stratum on which both the spectral decomposition and the polar decomposition are available at once.
- $\Sigma_{10}$ is the regular non-radial stratum: invertible with a repeated non-zero eigenvalue, and no two-term eigenbasis. It is the independence witness on the invertible side.
- $\Sigma_{01}$ is the non-regular radial stratum: a zero divisor with distinct eigenvalues and a full eigenbasis. It is the independence witness on the non-invertible side.
- $\Sigma_{00}$ is the doubly degenerate stratum: the origin together with the non-zero nilpotents of index two, with repeated eigenvalue zero and no eigenbasis.

**Remark (the potencies).** Each stratum is the set of elements with one potency: $\Sigma_{11}$ apotent, $\Sigma_{10}$ scaled unipotent, $\Sigma_{01}$ scaled idempotent, $\Sigma_{00}$ nilpotent. Potency in general, and the proof of the potency of each stratum, are in *The Potencies of the Four Strata*.

## The Geometry of the Arrangement

**Dimensions and singularities.** The four curves and their dimensions are in the table above. The null cone and the non-radial cone are each a complex hypersurface of complex dimension $3$; their union is the boundary of $\Sigma_{11}$, of real codimension $2$ and Lebesgue measure zero. The strata $\Sigma_{10}$ and $\Sigma_{01}$ are Zariski-open in $\mathcal S$ and in $\mathcal N$ respectively, of complex dimension $3$. The stratum $\Sigma_{00}$ is the cone over the smooth conic $\{Q_x^2+Q_y^2+Q_z^2=0\}\subset\mathbb P^2$, of complex dimension $2$, smooth off the origin and singular only at the origin.

| stratum | geometry |
|---|---|
| $\Sigma_{11}$ | open and dense; complement of the union of the two cones |
| $\Sigma_{10}$ | Zariski-open in $\mathcal S$; singular along its scalar line, which is the vertex of $\mathcal S$ |
| $\Sigma_{01}$ | Zariski-open in $\mathcal N$; smooth throughout |
| $\Sigma_{00}$ | cone over a smooth conic; smooth off the origin, singular at the origin |

**The scalar line and the origin.** The scalar line $\mathbb{C}e_t$ is the vertex of $\mathcal S$: every non-zero point of it is in $\Sigma_{10}$, and the origin is in $\Sigma_{00}$. The origin is the apex of both cones, and the only singular point of $\mathcal N$.

**No stratum is closed under multiplication.** Only the norm dichotomy is: $\mathcal N$ is a semigroup and $\mathbb{B}^{\times}$ is a group. The four witnesses are

$$
(e_t+\vec e_x)(e_t-\vec e_x)=2e_t\in\Sigma_{10},
$$

$$
(e_t+i\vec e_x)(e_t-i\vec e_x)=0\in\Sigma_{00},
$$

$$
(e_t+\vec e_x+i\vec e_y)(2e_t+\vec e_x-i\vec e_y)=3\vec e_x+i\vec e_y-2i\vec e_z\in\Sigma_{11},
$$

$$
(\vec e_x+i\vec e_y)(\vec e_x-i\vec e_y)=-2e_t-2i\vec e_z\in\Sigma_{01}.
$$

The first product has norm $4$ and $B^2=0$; the second vanishes; the third has norm $4$ and $B^2=4$; the fourth has norm $0$ and $B^2=-4$. So each stratum leaks into another, and the finer spectral split is not multiplicative.

**Real slices.** On the quaternion slice $\mathbb{B}_H$, where all four coordinates are real, $N=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$ are sums of squares, so $\mathcal N\cap\mathbb{B}_H=\{0\}$ and $\mathcal S\cap\mathbb{B}_H=\mathbb{R}e_t$. The four strata meet the slice in

$$
\Sigma_{00}\cap\mathbb{B}_H=\{0\},\quad
\Sigma_{01}\cap\mathbb{B}_H=\varnothing,\quad
\Sigma_{10}\cap\mathbb{B}_H=\mathbb{R}^{\times}e_t,\quad
\Sigma_{11}\cap\mathbb{B}_H=\mathbb{B}_H\setminus(\{0\}\cup\mathbb{R}e_t).
$$

On the two indefinite slices $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ the two conditions are independent; the intersections of each stratum with those slices are computed in the four stratum articles.

## The Potency of Each Stratum

Each stratum is the set of elements with one of the potencies of the algebra:

| stratum | potency |
|---|---|
| $\Sigma_{11}$ | apotent |
| $\Sigma_{10}$ | scaled unipotent |
| $\Sigma_{01}$ | scaled idempotent |
| $\Sigma_{00}$ | nilpotent |

The general notion of potency, and the proof that every element of each of the four strata has exactly one, are in *The Potencies of the Four Strata*. The invariant names — Regular or Non-Regular, Radial or Non-Radial — and the potencies are two separate readings of the same partition, the first by the values of the two predicates and the second by the property of the element.

## Summary

The algebra is cut by the two quadratic conditions $N=\langle\tilde Q\rangle_{\natural}$ and $B^2$ into four disjoint strata:

$$
\mathbb{B}=\Sigma_{11}\sqcup\Sigma_{10}\sqcup\Sigma_{01}\sqcup\Sigma_{00},
$$

the four quadrants of the pair of predicates $(N\neq0,\ B^2\neq0)$. In cone notation, $\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$, $\Sigma_{10}=\mathcal S\setminus\mathcal N$, $\Sigma_{01}=\mathcal N\setminus\mathcal S$ and $\Sigma_{00}=\mathcal N\cap\mathcal S$; the two cones are tangent along $\Sigma_{00}$, and neither contains the other. The strata are those of regularity and radiality: invertibility and distinctness of the two eigenvalues, read together.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic norm; $N\neq0$ is Regular |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part; $B^2\neq0$ is Radial |
| $\mathcal N=\{N=0\}$ | the null cone |
| $\mathcal S=\{B^2=0\}$ | the non-radial cone |
| $\Sigma_{ij}$ | the stratum with $N\neq0$ if $i=1$, $N=0$ if $i=0$, and $B^2\neq0$ if $j=1$, $B^2=0$ if $j=0$ |
| $\mathbb{B}_H$, $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the quaternion, material and informational real slices |

## Further Reading

- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for $\Sigma_{11}$, the generic stratum.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for $\Sigma_{10}$, the scaled unipotents and the scalar line.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for $\Sigma_{01}$, the scaled idempotents.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for $\Sigma_{00}$, the nilpotents and the origin.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for potency in general and the proof of the potency of each stratum.
- [Regularity and Non-Regularity in the Biquaternion Algebra](regularity-and-non-regularity-in-the-biquaternion-algebra.html), for the norm, the null cone and the group of invertibles.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the discriminant, the spectral criterion and the non-radial cone.
- [Relations between the N Norm and the Regular and Radial Strata](relations-between-the-n-norm-and-the-regular-and-radial-strata.html), for the comparison of the two conditions and the chain of invariants.
- [Potency, the N Norm and the Regular and Radial Strata](potency-the-n-norm-and-the-regular-and-radial-strata.html), for the classification of every element by its shape.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the two zero-divisor classes.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the algebra and its conventions.
