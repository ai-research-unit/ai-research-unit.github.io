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

This article introduces the four strata as sets: the two conditions, the two cones they cut out, the partition, and the geometry of the arrangement. Each stratum is developed in its own article: Regular Radial, Regular Non-Radial, Non-Regular Radial and Non-Regular Non-Radial. The first condition is developed in full below: the norm and the group of invertibles (§*The Quaternionic Norm* to §*The Regular Case: The Group of Invertibles*), the null cone and its two strata, the zero-divisor sets of the twelve products, and the two cases on the remarkable subspaces. The second condition is *The Spectrum of a Biquaternion*; the comparison of the two conditions and the chain of invariants are below (§*The Chain of Invariants*).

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

**Intersection and tangency.** The two cones meet exactly in the stratum $\Sigma_{00}$:

$$
\mathcal N\cap\mathcal S=\{Q_t^2+B^2=0,\ B^2=0\}=\{Q_t=0,\ \vec Q^2=0\}=\Sigma_{00}.
$$

The identity $N-B^2=Q_t^2$ gives

$$
\nabla N=2(Q_t,\vec Q),\qquad \nabla B^2=2(0,\vec Q),
$$

which coincide exactly when $Q_t=0$; on the two cones that is $\Sigma_{00}$. The cones are therefore tangent along $\Sigma_{00}\setminus\{0\}$, and both are singular at the origin. Their intersection is nowhere transverse.

**The two cones and their strata.** In terms of the four strata the null cone splits into the two strata with $N=0$,

$$
\mathcal N=\Sigma_{01}\sqcup\Sigma_{00},
$$

and the non-radial cone splits into the two strata with $B^2=0$,

$$
\mathcal S=\Sigma_{10}\sqcup\Sigma_{00}.
$$

The finer splits by the minimal polynomial are in §*The Chain of Invariants* below.

**Theorem (the spectrum reads both conditions).** Let $\lambda_\pm=Q_t\pm iB$, with $B$ a fixed square root of $B^2$. Then

$$
p_{\tilde Q}(X)=(X-\lambda_+)(X-\lambda_-),
$$

and

$$
N=\lambda_+\lambda_-,\qquad 2Q_t=\lambda_++\lambda_-,\qquad \operatorname{disc}p_{\tilde Q}=(\lambda_+-\lambda_-)^2=-4B^2.
$$

*Proof.* The product and the sum of the roots give the first two identities. The discriminant is the square of the difference of the roots, $(\lambda_+-\lambda_-)^2=(2iB)^2=-4B^2$, and $N=Q_t^2+B^2$ gives $-4B^2=4(Q_t^2-N)$.

**Corollary (two degenerations of one quadratic).** $\tilde Q\in\mathcal N$ exactly when $0$ is a root of $p_{\tilde Q}$; $\tilde Q\in\mathcal S$ exactly when $p_{\tilde Q}$ has a double root. In the coefficients, $\mathcal N$ is the vanishing of the constant term and $\mathcal S$ the vanishing of the discriminant.

**Corollary (the strata are the spectral patterns).** The four strata are exactly the four degeneration patterns of $p_{\tilde Q}$:

(i) $\Sigma_{11}$: two distinct non-zero roots;
(ii) $\Sigma_{10}$: a double non-zero root;
(iii) $\Sigma_{01}$: two distinct roots, exactly one of them zero;
(iv) $\Sigma_{00}$: a double root at zero.

*Proof.* The roots are $\lambda_\pm$. If $B^2\neq0$ they are distinct, and their product is $N=Q_t^2+B^2$; the product is non-zero exactly on $\Sigma_{11}$ and zero on $\Sigma_{01}$. If $B^2=0$ the roots coincide at $Q_t$, and $Q_t^2=N$; the double root is non-zero exactly on $\Sigma_{10}$ and zero on $\Sigma_{00}$.

**The two conditions side by side.**

| item | quaternionic norm | spectral condition |
|---|---|---|
| quantity | $N=Q_t^2+B^2$ | $B^2=Q_x^2+Q_y^2+Q_z^2$ |
| role in $p_{\tilde Q}$ | the constant term | the discriminant, up to $-4$ |
| spectral reading | the product $\lambda_+\lambda_-$ | the difference $\lambda_+-\lambda_-=2iB$ |
| zero locus | $\mathcal N$ | $\mathcal S$ |
| vanishing means | one eigenvalue is $0$ | the two eigenvalues coincide |
| multiplicative | yes | no |
| decides | invertibility | separation of the spectrum |

**Remark (why four).** A monic quadratic over $\mathbb{C}$ has only four degeneration patterns: two distinct roots, both non-zero; a double non-zero root; two distinct roots, one zero; a double root at zero. There is no fifth. A finer reading, separating the punctured scalar line, the non-scalar part, the origin and the non-zero nilpotents, refines $\Sigma_{10}$ and $\Sigma_{00}$ by the minimal polynomial; it does not add a stratum.

## The Quaternionic Norm

**Definition (the quaternionic norm).** The **quaternionic norm**, also the **general quaternionic bilinear algebraic norm**, of $\tilde Q=Q_te_t+\vec Q$ is the complex scalar

$$
\langle\tilde Q\rangle_{\natural}=\sum_\mu Q_\mu^2=Q_t^2+(\vec Q,\vec Q)=N.
$$

**The identity of the norm.** Because $(Q_t-\vec Q)(Q_t+\vec Q)=Q_t^2-\vec Q^2$ and $\vec Q^2=-(\vec Q,\vec Q)$ for a vector part,

$$
\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t.
$$

The value is a complex scalar, not a length; its vanishing set is the null cone in $\mathbb{B}$, not a sphere. The name records the algebra: $\mathbb{B}$ is the complexification of the quaternions, and $\langle\cdot\rangle_{\natural}$ is the quaternionic norm of that algebra.

**Theorem (multiplicativity).** For all $\tilde Q,\tilde Q_2\in\mathbb{B}$,

$$
\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}.
$$

*Proof.* The quaternion conjugation is an anti-automorphism, so $(\tilde Q_2\tilde Q)^{\natural}=\tilde Q^{\natural}\tilde Q_2^{\natural}$. Then

$$
(\tilde Q_2\tilde Q)(\tilde Q_2\tilde Q)^{\natural}
=\tilde Q_2\tilde Q\tilde Q^{\natural}\tilde Q_2^{\natural}
=\tilde Q_2\,\langle\tilde Q\rangle_{\natural}e_t\,\tilde Q_2^{\natural}
=\langle\tilde Q\rangle_{\natural}\tilde Q_2\tilde Q_2^{\natural}
=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}e_t,
$$

and the left side is $\langle\tilde Q_2\tilde Q\rangle_{\natural}e_t$ by the identity of the norm.

**Consequence.** The unit set $\{\langle\cdot\rangle_{\natural}\neq0\}$ and the null cone $\{\langle\cdot\rangle_{\natural}=0\}$ are both stable under the product.

## The Two Cases

The value of the norm separates the algebra into two parts.

| condition on $\langle\tilde Q\rangle_{\natural}$ | set | name |
|---|---|---|
| $\neq0$ | $\{\langle\cdot\rangle_{\natural}\neq0\}=\mathbb{B}^{\times}$ | the **Regular case**: the Regular set, which is the group of invertibles |
| $=0$ | the **null cone** $\mathcal{N}=\{\langle\cdot\rangle_{\natural}=0\}$ | the **Non-Regular case**: the origin together with the zero divisors |

The split is by the value of the norm, not by zero-divisorhood. The origin lies in the null cone, and it is not a zero divisor; every non-zero point of the cone is one. So the Regular case is exactly the group of invertibles, and the Non-Regular case is the cone, of which the zero-divisor set is the punctured part.

**Remark (the word regular).** In ring theory a regular element is a non-zero-divisor, and the origin qualifies, so the ring-regular elements are $\mathbb{B}^{\times}\cup\{0\}$. In this corpus **Regular** is the norm predicate: $\langle\tilde Q\rangle_{\natural}\neq0$. The ring-regular set is therefore the Regular set together with the origin, and the two readings differ at one point, the apex; this article follows the norm and writes *ring-regular* or *non-zero-divisor* for the ring-theoretic sense.

**Theorem (Regularity and invertibility).** For $\tilde Q\neq0$ the following are equivalent:

1. $\tilde Q$ is Regular, $\langle\tilde Q\rangle_{\natural}\neq0$;
2. $\tilde Q$ is invertible in the plain product, with inverse $\langle\tilde Q\rangle_{\natural}^{-1}\tilde Q^{\natural}$;
3. $\tilde Q$ is not a zero divisor;
4. the left translation $\tilde X\mapsto\tilde Q\tilde X$ is injective;
5. the right translation $\tilde X\mapsto\tilde X\tilde Q$ is injective.

*Proof.* (1)$\Rightarrow$(2): the inverse is $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$, by the identity of the norm. (2)$\Rightarrow$(3): an invertible element cannot annihilate a non-zero element. (3)$\Rightarrow$(4): if the left translation is not injective, some $\tilde X\neq0$ has $\tilde Q\tilde X=0$, and $\tilde Q$ is a left zero divisor. (4)$\Rightarrow$(1): if $\langle\tilde Q\rangle_{\natural}=0$ then $\tilde Q\tilde Q^{\natural}=0$ with $\tilde Q^{\natural}\neq0$, so the left translation kills $\tilde Q^{\natural}$. The right-hand conditions are treated the same way.

Equivalently, for $\tilde Q\neq0$, the element is Non-Regular exactly when it is a zero divisor; the origin is Non-Regular and is neither. The norm therefore decides regularity in the precise sense that its non-vanishing set is the group of invertibles, and its vanishing set minus the origin is the zero-divisor set.

## The Regular Case: The Group of Invertibles

**Definition.** The **Regular set** is the set of Regular biquaternions,

$$
\mathbb{B}^{\times}=\{\tilde Q\in\mathbb{B}:\langle\tilde Q\rangle_{\natural}\neq0\},
$$

and it is the **group of invertibles** of the plain product.

By the criterion above it is the complement of the null cone: the algebra minus the origin and the zero divisors.

**Theorem.** $\mathbb{B}^{\times}$ is a group under the plain product.

*Proof.* Closure: $\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\neq0$. Associativity: the plain product is associative. Identity: $e_t$, with $\langle e_t\rangle_{\natural}=1$. Inverse: for $\tilde Q\in\mathbb{B}^{\times}$,

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{\langle\tilde Q\rangle_{\natural}},
$$

since $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t$.

**Remark (the inverse is the conjugate over the norm).** In the plain product the two-sided inverse is $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$. In the product $\tilde Q_2^{\natural}\tilde Q$ the one-sided solution is $\tilde Q/\langle\tilde Q\rangle_{\natural}$. The criterion $\langle\cdot\rangle_{\natural}\neq0$ is the same; the inverse is not. The group of invertibles is a plain-product object.

**Theorem (the partition).** The algebra is the disjoint union of the invertible and the non-invertible biquaternions,

$$
\mathbb{B}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}\neq0\}\uplus\{\tilde Q:\langle\tilde Q\rangle_{\natural}=0\}=\mathbb{B}^{\times}\uplus\mathcal{N},
$$

and the second set, the null cone $\mathcal{N}$, is the origin together with the zero divisors, $\mathcal{N}=\{0\}\uplus\mathcal Z$. The first is the group of invertibles.

*Proof.* The two sets are complementary by the law of excluded middle on a complex number, and the cone splits into the origin and its punctured part, which is the zero-divisor set by §*The Non-Regular Case: the Origin Together with the Zero Divisors*.

**Corollary (topology).** $\mathbb{B}^{\times}$ is open and dense in $\mathbb{B}$; $\mathcal{N}$ is closed, has empty interior, and is of real codimension $2$; and

$$
\partial\mathbb{B}^{\times}=\mathcal{N}.
$$

The origin is the only point of the cone that is not a zero divisor.

*Proof.* The cone is the zero set of a polynomial, hence closed, and it is a proper algebraic subset, hence of empty interior; its complement is open and dense. The boundary of the group is the intersection of the closures of the group and of its complement, that is the cone.

**Remark (the $\natural$-bilinear product).** For the product $\tilde Q_2^{\natural}\tilde Q$ the element $e_t$ is a left unit and there is no right unit, so no element has a two-sided inverse and there is no group of invertibles. The two one-sided equations with $e_t$ have the common unique solution $\tilde Q/\langle\tilde Q\rangle_{\natural}$ exactly when $\langle\tilde Q\rangle_{\natural}\neq0$. The criterion is unchanged; what is lost is the group, and with it the two-sided inverse $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$.

## The Non-Regular Case: the Origin Together with the Zero Divisors

**Definition.** Let $\star$ be a product on $\mathbb{B}$. A non-zero $\tilde Q$ is a **left zero divisor** of $\star$ if $\tilde Q\star\tilde X=0$ for some $\tilde X\neq0$, a **right zero divisor** if $\tilde X\star\tilde Q=0$ for some $\tilde X\neq0$, and a **zero divisor** if it is one or the other. The element $0$ is not a zero divisor of any product.

Throughout this section the product is the plain product $\tilde Q_1\tilde Q_2$ of the algebra, which is associative and has the two-sided unit $e_t$; it is the product in which the zero-divisor set is visible as a stratification.

**Theorem (the criterion).** A non-zero $\tilde Q$ is a zero divisor of the plain product exactly when $\langle\tilde Q\rangle_{\natural}=0$.

*Proof.* If $\langle\tilde Q\rangle_{\natural}=0$ and $\tilde Q\neq0$, then $\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}e_t=0$ with $\tilde Q^{\natural}\neq0$, so $\tilde Q$ is a left zero divisor. Conversely, if $\tilde Q\tilde X=0$ with $\tilde X\neq0$ and $\langle\tilde Q\rangle_{\natural}\neq0$, then $\tilde Q$ is invertible in the plain product, of inverse $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$, and $\tilde X=\tilde Q^{-1}\tilde Q\tilde X=0$, a contradiction.

**Remark (one set for the four products).** The same set is selected by the $\natural$-bilinear product: there the relevant square is $\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t$, so a vanishing norm gives $\tilde Q^{\natural}\tilde Q=0$. The four general products have four different zero-divisor equations and, in this algebra, one and the same zero-divisor set; the twelve products of the algebra are read one by one in §*The Zero-Divisor Set across the Twelve Products* below.

**Definition (the two strata).** The **pure stratum** and the **non-pure stratum** of the null cone are

$$
\mathcal{N}_{\mathrm p}=\{\langle\cdot\rangle_{\natural}=0,\ Q_t=0,\ \tilde Q\neq0\},\qquad
\mathcal{N}_{\mathrm{np}}=\{\langle\cdot\rangle_{\natural}=0,\ Q_t\neq0\}.
$$

**Observation.** On $\mathcal{N}$, $Q_t^2+\vec Q^2=0$, so

$$
Q_t=0\iff\vec Q^2=0\iff\tilde Q^2=0.
$$

**The two strata.** The pure stratum is the set of non-zero nilpotents, of index two; it is the complex cone of complex dimension $2$ and real dimension $4$ cut out by $Q_x^2+Q_y^2+Q_z^2=0$ in the three vector coefficients, parametrised over $\mathbb{R}$ by $r(\vec u+i\vec u_\perp)$ with $\vec u,\vec u_\perp$ perpendicular real unit vectors, and it is $\Sigma_{00}\setminus\{0\}$ (developed in *The Non-Regular Non-Radial Stratum: Nilpotent Elements*). The non-pure stratum is the set of non-zero complex multiples of non-trivial idempotents: every $\tilde Q\in\mathcal{N}_{\mathrm{np}}$ is

$$
\tilde Q=2Q_t\tilde Q_{\mathrm{id}},\qquad \tilde Q_{\mathrm{id}}=\frac{\tilde Q}{2Q_t},\qquad \tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}},
$$

open in $\mathcal{N}$ and of real dimension $6$, and it is $\Sigma_{01}$ (developed in *The Non-Regular Radial Stratum: Scaled Idempotent Elements*). The two strata differ in the spectral condition: $\tilde Q^2=0$ on the pure stratum and $\tilde Q^2=2Q_t\tilde Q\neq0$ on the non-pure stratum, while both consist of zero divisors and of non-invertible elements. The idempotent $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_t)$ has scalar part $\tfrac12$ and $B^2=-\tfrac14$; the multiple $2Q_t\tilde Q_{\mathrm{id}}$ has $B^2=-Q_t^2\neq0$.

**Matrix reading.** In the model $\mathbb{B}\cong\mathsf M_2(\mathbb{C})$ a non-zero null element is the rank-one matrix $uv^{\mathsf T}$; its scalar part is the contraction $\tfrac12 v^{\mathsf T}u$, the pure stratum is the locus $v^{\mathsf T}u=0$, and the identity $\tilde Q^2=2Q_t\tilde Q$ is the rank-one identity $\mathsf M_2(\tilde Q)^2=(v^{\mathsf T}u)\mathsf M_2(\tilde Q)$ (*The Forms, the Norms and the Singular Set of $M_4(\mathbb{C})$*, §*The Factorisation*).

**Peirce factorisation.** Let $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_t)$ be the idempotent of a non-pure zero divisor. The mixed Peirce corners contain elements

$$
u\in\tilde Q_{\mathrm{id}}\mathbb{B}(e_t-\tilde Q_{\mathrm{id}}),\qquad w\in(e_t-\tilde Q_{\mathrm{id}})\mathbb{B}\tilde Q_{\mathrm{id}},
$$

normalised so that $uw=\tilde Q_{\mathrm{id}}$, and both are square-zero: $u^2=w^2=0$. Hence every non-pure zero divisor is a scalar multiple of a product of two nilpotents,

$$
\tilde Q=2Q_t\,uw,\qquad u^2=w^2=0.
$$

The idempotents, their classification and their Peirce systems are *Peirce Decompositions of the Biquaternion Algebra*.

### The Zero-Divisor Set across the Twelve Products

**Definition (zero divisor of a product).** Let $\star$ be a product on $\mathbb{B}$. A non-zero $\tilde Q_2\in\mathbb{B}$ is a **left zero divisor of $\star$** when $\tilde Q_2\star\tilde Q_1=0$ for some $\tilde Q_1\neq0$, a **right zero divisor** when $\tilde Q_1\star\tilde Q_2=0$ for some $\tilde Q_1\neq0$, and a **two-sided zero divisor** when it is both. The element $0$ is a zero divisor of no product.

**The twelve names.** The algebra carries twelve products, so the definition poses twelve questions. Each product is written by its two slots and the conjugation each slot carries: the plain family reads the first slot as it stands, the quaternionic family through ${}^{\natural}$, and the sesquilinear class reads the second slot through ${}^{*}$. A symmetric part carries the dot $\bullet$ and an antisymmetric part the wedge $\wedge$, with the class of the exchange in the subscript. The twelve are the three operations of each of the four families:

| the operation | the plain algebra | the plain sesqualgebra | the quaternionic algebra | the quaternionic sesqualgebra |
|---|---|---|---|---|
| the general | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1\tilde Q_2^{*}$ | $\tilde Q_1^{\natural}\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ |
| the symmetric | $\tilde Q_1\bullet\tilde Q_2$ | $\tilde Q_1\bullet_{*}\tilde Q_2$ | $\tilde Q_1\bullet_{\natural}\tilde Q_2$ | $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ |
| the antisymmetric | $\tilde Q_1\wedge\tilde Q_2$ | $\tilde Q_1\wedge_{*}\tilde Q_2$ | $\tilde Q_1\wedge_{\natural}\tilde Q_2$ | $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ |

Every table follows the new order: the four general structures first, then their four symmetric parts, then their four antisymmetric parts; and inside each group the plain algebra, then the plain sesqualgebra, then the quaternionic algebra, then the quaternionic sesqualgebra.

**Definition (the zero-divisor cone).** The **zero-divisor cone** is the vanishing set of the norm,

$$
\mathcal{N}=\{\tilde Q_2\in\mathbb{B}:\mathrm{Norm}(\tilde Q_2)=0\},
$$

instantiating the norm of the statement by the quaternionic norm of §*The Quaternionic Norm*; it is the common zero-divisor set of the four general products. A subset of $\mathbb{B}$ is a **complex cone** when it contains $\lambda\tilde Q_2$ for every $\tilde Q_2$ it contains and every $\lambda\in\mathbb{C}$; its **apex** is the origin.

**Remark (the criterion is the singularity of the multiplication operator).** The zero divisors of the plain product are exactly the elements whose left multiplication $L_{\tilde Q_1}:\tilde Q_2\mapsto\tilde Q_1\tilde Q_2$ has a non-zero kernel, that kernel being the left annihilator (*Annihilators in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*). Finite dimension makes the kernel criterion and the invertibility criterion coincide, and the operator carries the norm in its determinant: $L(\tilde Q_1)=\mathrm I_2\otimes\mathsf M_2(\tilde Q_1)$ with $\det\mathsf M_2(\tilde Q_1)=\mathrm{Norm}(\tilde Q_1)$ (*$M_2(\mathbb{C})$ Pauli Representation*), hence

$$
\det L_{\tilde Q_1}=\mathrm{Norm}(\tilde Q_1)^{2},
$$

the square because the regular matrix is the repetition $\mathrm I_2\otimes\mathsf M_2(\tilde Q_1)$, so each eigenvalue of the block is counted once for each Peirce plane. The cone is thus the zero set of the determinant of the multiplication operator, and the singularity there is exact: $\mathrm{Norm}(\tilde Q_1)=0$ exactly when $L_{\tilde Q_1}$ is not invertible.

**Theorem (the cone is the mark of the four general products).** Among the twelve structures the zero-divisor set is the punctured cone $\mathcal{N}\setminus\{0\}$ exactly for the four general structures $\tilde Q_1\tilde Q_2$, $\tilde Q_1\tilde Q_2^{*}$, $\tilde Q_1^{\natural}\tilde Q_2$ and $\tilde Q_1^{\natural}\tilde Q_2^{*}$, and for no other. The eight derived sets are strictly larger: the six antisymmetric and scalar-valued symmetric structures $\tilde Q_1\bullet_{*}\tilde Q_2$, $\tilde Q_1\bullet_{\natural}\tilde Q_2$, $\tilde Q_1\wedge\tilde Q_2$, $\tilde Q_1\wedge_{*}\tilde Q_2$, $\tilde Q_1\wedge_{\natural}\tilde Q_2$ and $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ have the whole punctured space, and the two remaining symmetric structures $\tilde Q_1\bullet\tilde Q_2$ and $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ have the enlarged set $(\{Q_{2t}=0\}\cup\mathcal{N})\setminus\{0\}$.

**Corollary (the cone is the common core).** The punctured cone $\mathcal{N}\setminus\{0\}$ is contained in the zero-divisor set of each of the twelve structures, and it is equal to the set of exactly four of them, the four general products.

*Proof.* Every row of the table of §*The Twelve Zero-Divisor Sets* contains the cone: the four general rows equal it, the rows of $\tilde Q_1\bullet\tilde Q_2$ and $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ contain it by their second clause, and the remaining six rows are the whole punctured space.

Two consequences follow. First, because the cone lies in every set, an element of vanishing norm admits an annihilating factor in all twelve products, and the cone is the largest subset on which the twelve agree; the converse fails, since the derived sets are strictly larger. Second, the ring-theoretic picture breaks on the derived structures: the unit $\vec e_x$, whose norm is $1$, is a zero divisor of $\tilde Q_1\bullet\tilde Q_2$ and of $\tilde Q_1\bullet_{\natural*}\tilde Q_2$, because $\vec e_x\bullet\vec e_y=\tfrac12(\vec e_x\vec e_y+\vec e_y\vec e_x)=0$ for the Jordan product, and it is invertible in the algebra. A zero divisor need not be a non-invertible unless the product has a two-sided unit.

#### The Twelve Zero-Divisor Sets

Read against the cone $\mathcal{N}$ and against the whole space, the twelve sets are

| family | structure | the product | the zero-divisor set |
|---|---|---|---|
| the plain algebra | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1\tilde Q_2$ | $\mathcal{N}\setminus\{0\}$ |
| the plain sesqualgebra | $\tilde Q_1\tilde Q_2^{*}$ | $\tilde Q_1\tilde Q_2^{*}$ | $\mathcal{N}\setminus\{0\}$ |
| the quaternionic algebra | $\tilde Q_1^{\natural}\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2$ | $\mathcal{N}\setminus\{0\}$ |
| the quaternionic sesqualgebra | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | $\mathcal{N}\setminus\{0\}$ |
| the plain algebra | $\tilde Q_1\bullet\tilde Q_2$ | $\tfrac12(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1)$ | $(\{Q_{1t}=0\}\cup\mathcal{N})\setminus\{0\}$ |
| the plain sesqualgebra | $\tilde Q_1\bullet_{*}\tilde Q_2$ | $\tfrac12(\tilde Q_1\tilde Q_2^{*}+\overline{\tilde Q_2\tilde Q_1^{*}})$ | $\mathbb{B}\setminus\{0\}$ |
| the quaternionic algebra | $\tilde Q_1\bullet_{\natural}\tilde Q_2$ | $\tfrac12(\tilde Q_1^{\natural}\tilde Q_2+\tilde Q_2^{\natural}\tilde Q_1)$ | $\mathbb{B}\setminus\{0\}$ |
| the quaternionic sesqualgebra | $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ | $\tfrac12(\tilde Q_1^{\natural}\tilde Q_2^{*}+\overline{\tilde Q_2^{\natural}\tilde Q_1^{*}})$ | $(\{Q_{1t}=0\}\cup\mathcal{N})\setminus\{0\}$ |
| the plain algebra | $\tilde Q_1\wedge\tilde Q_2$ | $\tfrac12(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1)$ | $\mathbb{B}\setminus\{0\}$ |
| the plain sesqualgebra | $\tilde Q_1\wedge_{*}\tilde Q_2$ | $\tfrac12(\tilde Q_1\tilde Q_2^{*}-\overline{\tilde Q_2\tilde Q_1^{*}})$ | $\mathbb{B}\setminus\{0\}$ |
| the quaternionic algebra | $\tilde Q_1\wedge_{\natural}\tilde Q_2$ | $\tfrac12(\tilde Q_1^{\natural}\tilde Q_2-\tilde Q_2^{\natural}\tilde Q_1)$ | $\mathbb{B}\setminus\{0\}$ |
| the quaternionic sesqualgebra | $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ | $\tfrac12(\tilde Q_1^{\natural}\tilde Q_2^{*}-\overline{\tilde Q_2^{\natural}\tilde Q_1^{*}})$ | $\mathbb{B}\setminus\{0\}$ |

The four general products have one and the same set, the punctured cone. The six structures $\tilde Q_1\bullet_{*}\tilde Q_2$, $\tilde Q_1\bullet_{\natural}\tilde Q_2$, $\tilde Q_1\wedge\tilde Q_2$, $\tilde Q_1\wedge_{*}\tilde Q_2$, $\tilde Q_1\wedge_{\natural}\tilde Q_2$ and $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ have the whole punctured space, and the two remaining symmetric structures $\tilde Q_1\bullet\tilde Q_2$ and $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ have the enlarged set $(\{Q_{1t}=0\}\cup\mathcal{N})\setminus\{0\}$. The cone is therefore the zero-divisor set of exactly four of the twelve structures, and it is contained in all twelve, so that it is the common core of the twelve.

#### The Reasons, Row by Row

- **$\tilde Q_1\tilde Q_2$, the general plain algebra.** The form is $\mathrm{Form}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)$, whose value at equal arguments is the norm. On $\mathcal{N}$ the product $\tilde Q_1\tilde Q_1^{\natural}$ vanishes with $\tilde Q_1^{\natural}\neq0$, so every non-zero element of the cone is a zero divisor; off $\mathcal{N}$ the inverse $\tilde Q_1^{-1}=\tilde Q_1^{\natural}/\mathrm{Norm}(\tilde Q_1)$ is two-sided. This is the one structure of the twelve whose invertibles form a genuine group, with the two-sided unit $e_t$, and the complement of its zero-divisor set is $\mathbb{B}^{\times}\cup\{0\}$.
- **$\tilde Q_1\tilde Q_2^{*}$, the general plain sesqualgebra.** The form is $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})$, and the sesquilinear norm $\langle\tilde Q_1\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_1^{*})=|Q_{1t}|^{2}+|\vec Q_1|^{2}$ is definite, so it cuts no cone. The criterion is the quaternionic norm, and the witness is $\tilde Q_2=(\tilde Q_1^{\natural})^{*}$, since $\tilde Q_1\tilde Q_2^{*}=\tilde Q_1\tilde Q_1^{\natural}=\mathrm{Norm}(\tilde Q_1)e_t=0$ on the cone. The element $e_t$ is a right unit alone, $e_t\star\tilde Q_2=\tilde Q_2^{*}$, and the invertibles, the complement of the cone, form no group.
- **$\tilde Q_1^{\natural}\tilde Q_2$, the general quaternionic algebra.** If $\mathrm{Norm}(\tilde Q_1)=0$ the partner $\tilde Q_2=\tilde Q_1^{\natural}$ annihilates, since $\tilde Q_1^{\natural}\tilde Q_1^{\natural}=\mathrm{Norm}(\tilde Q_1^{\natural})e_t=0$; conversely, multiplying $\tilde Q_1^{\natural}\tilde Q_2=0$ on the left by $\tilde Q_1$ gives $\mathrm{Norm}(\tilde Q_1)\tilde Q_2=0$. The element $e_t$ is a left unit alone, and the invertibles form no group.
- **$\tilde Q_1^{\natural}\tilde Q_2^{*}$, the general quaternionic sesqualgebra.** The form is $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2})$, whose sesquilinear norm $\langle\tilde Q_1\rangle_{\natural*}=|Q_{1t}|^{2}-|\vec Q_1|^{2}$ is indefinite and vanishes on a real cone distinct from $\mathcal{N}$. The criterion is again the quaternionic norm, with witness $\tilde Q_2=(\tilde Q_1^{\natural})^{*}$; there is no unit on either side, and the invertibles form no group.
- **$\tilde Q_1\bullet\tilde Q_2$, the symmetric plain algebra.** The Jordan product $\tfrac12(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1)$ reads, in the quaternion table, $\tilde Q_1\bullet\tilde Q_2=Q_{1t}Q_{2t}e_t+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1-(\vec Q_1,\vec Q_2)e_t$. If $Q_{1t}\neq0$ the vector part forces $\vec Q_2=-(Q_{2t}/Q_{1t})\vec Q_1$ and the scalar part becomes $Q_{2t}\mathrm{Norm}(\tilde Q_1)/Q_{1t}$, so a non-zero annihilator exists exactly when $\mathrm{Norm}(\tilde Q_1)=0$, and it is then $\tilde Q_1^{\natural}$; if $Q_{1t}=0$ and $\tilde Q_1\neq0$, any non-zero $\vec Q_2$ orthogonal to $\vec Q_1$ annihilates. The plane $Q_{1t}=0$ is a second family beside the cone. The unit $e_t$ is two-sided, but the product is not associative, so the invertibles form no group, and the element $\vec e_x$ is a zero divisor and invertible at once, $\vec e_x\bullet(-\vec e_x)=e_t$: the failure of *zero divisor if and only if non-invertible*.
- **$\tilde Q_1\bullet_{*}\tilde Q_2$, the symmetric plain sesqualgebra.** The product $\tfrac12(\tilde Q_1\tilde Q_2^{*}+\overline{\tilde Q_2\tilde Q_1^{*}})$ is central, with the definite norm $\langle\cdot\rangle_{*}$ that does not decide; the equation $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=0$ is one complex linear equation in the conjugated components of $\tilde Q_2$, so the solutions fill a complex hyperplane and the zero-divisor set is the whole punctured space. There is no unit, the values lying in the centre.
- **$\tilde Q_1\bullet_{\natural}\tilde Q_2$, the symmetric quaternionic algebra.** The product $\tfrac12(\tilde Q_1^{\natural}\tilde Q_2+\tilde Q_2^{\natural}\tilde Q_1)$ is central; the form is nondegenerate, its matrix being the identity in the four coordinates, so for $\tilde Q_1\neq0$ the equation $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=0$ is one complex linear equation in the four components of $\tilde Q_2$ and its solutions fill a complex hyperplane of non-zero vectors. The zero-divisor set is the whole punctured space, and there is no unit, $e_t$ acting as $\langle e_t,\tilde Q_2\rangle_{\natural}e_t=Q_{2t}e_t$.
- **$\tilde Q_1\bullet_{\natural*}\tilde Q_2$, the symmetric quaternionic sesqualgebra.** The two conjugations commute and the product becomes the Jordan product of $\tilde Q_1^{\natural}$ with $\tilde Q_2^{*}$,
$$
\tfrac12(\tilde Q_1^{\natural}\tilde Q_2^{*}+\overline{\tilde Q_2^{\natural}\tilde Q_1^{*}})=\tfrac12(\tilde Q_1^{\natural}\tilde Q_2^{*}+\tilde Q_2^{*}\tilde Q_1^{\natural}),
$$
so the criterion is read on $\tilde Q_1^{\natural}$, which has the same scalar part and the same norm: the condition is $Q_{1t}=0$ or $\mathrm{Norm}(\tilde Q_1)=0$, the enlarged set. There is no unit, $e_t$ acting as $\tilde Q_2^{*}$ on one side and $\tilde Q_2^{\natural}$ on the other, and the complement of the enlarged set, $\{Q_{1t}\neq0,\ \mathrm{Norm}(\tilde Q_1)\neq0\}\cup\{0\}$, is no group of invertibles.
- **$\tilde Q_1\wedge\tilde Q_2$, the antisymmetric plain algebra.** The commutator $\tfrac12(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1)$ is alternating, $\tilde Q_1\star\tilde Q_1=0$; there is no form and no norm, and every non-zero element is annihilated by itself. No unit, the values lying in the vector subspace: the whole punctured space.
- **$\tilde Q_1\wedge_{*}\tilde Q_2$, the antisymmetric plain sesqualgebra.** The product is $\mathrm{Vect}(\tilde Q_1\tilde Q_2^{*})$. Off the cone, $\mathrm{Norm}(\tilde Q_1)\neq0$ and $\tilde Q_2=(\tilde Q_1^{-1})^{*}$ gives $\tilde Q_1\tilde Q_2^{*}=e_t$, whose vector part is zero; on the cone, $\tilde Q_2=\tilde Q_1^{\natural}$ gives $\tilde Q_1\tilde Q_2^{*}=0$. Every non-zero element is a zero divisor.
- **$\tilde Q_1\wedge_{\natural}\tilde Q_2$, the antisymmetric quaternionic algebra.** The commutator $\tfrac12(\tilde Q_1^{\natural}\tilde Q_2-\tilde Q_2^{\natural}\tilde Q_1)$ is alternating, $\tilde Q_1\star\tilde Q_1=0$, so there is no form and no norm; every non-zero element is annihilated by itself.
- **$\tilde Q_1\wedge_{\natural*}\tilde Q_2$, the antisymmetric quaternionic sesqualgebra.** The product equals $\vec Q_1\times\overline{\vec Q_2}$. If $\vec Q_1\neq0$, $\tilde Q_2=\overline{\tilde Q_1}$ has vector part parallel to $\vec Q_1$ and the cross product vanishes; if $\vec Q_1=0$ the element is central and the product vanishes for every $\tilde Q_2$. Every non-zero element is a zero divisor.

**Theorem (the four zero-divisor sets coincide, and they are the cone).** For the four general products the zero-divisor sets coincide. A non-zero element $\tilde Q_1$ is a left, a right or a two-sided zero divisor of one of the four general products exactly when $\mathrm{Norm}(\tilde Q_1)=0$, that is exactly when $\tilde Q_1$ lies on the cone $\mathcal{N}$, and then it is a zero divisor of all four, on both sides. In symbols,

$$ \boxed{\; \{\tilde Q_1\neq0:\tilde Q_1\text{ admits an annihilating factor in }\star\}=\mathcal{N}\setminus\{0\} \qquad\text{for each of the four general products }\star \;}. $$

*Proof.* Each general product is the plain product with a conjugation in one or both slots, a bijection of $\mathbb{B}$; a bijection in a slot identifies the kernel of the left multiplication by $\tilde Q_1$ with the kernel of the plain left multiplication by $\tilde Q_1$ or by $\tilde Q_1^{\natural}$. Now $\mathsf{M}_2(\tilde Q_1^{\natural})$ is $\mathsf{M}_2(\tilde Q_1)$ up to conjugation by a fixed invertible matrix, and $\mathrm{Norm}(\tilde Q_1^{\natural})=\mathrm{Norm}(\tilde Q_1)$, so the plain left multiplication is singular exactly when $\mathrm{Norm}(\tilde Q_1)=0$. In each case the deciding condition is the vanishing of the norm, read from the singularity of $\mathsf{M}_2(\tilde Q_1)$ or of its conjugate $\mathsf{M}_2(\tilde Q_1^{\natural})$. For a non-zero $\tilde Q_1$ with $\mathrm{Norm}(\tilde Q_1)=0$ the witness is the quaternion conjugate, $\tilde Q_1\tilde Q_1^{\natural}=\tilde Q_1^{\natural}\tilde Q_1=\mathrm{Norm}(\tilde Q_1)e_t=0$, on both sides.

The four conditions are thus one condition, and the reason is structural: each general product is the plain product with a conjugation in one or both slots, each conjugation is a bijection that either fixes or conjugates the norm, and the norm is the single invariant that decides the invertibility of the element. Composing a one-sided multiplication with a bijection changes its kernel by the bijection, so the singularity is transported from product to product.

The four rows below are identical, and that is the theorem. **The word is *coincide*, not *independent*.** The zero divisor is defined by an equation that names a product, so the notion belongs to the product and the four products are four definitions, not one; what the theorem says is that in the biquaternion algebra the four definitions select one and the same subset of $\mathbb{B}$. It does not say that they must, and it does not extend to the eight derived structures.

| product | left condition | right condition | the set |
|---|---|---|---|
| $\tilde Q_1\tilde Q_2$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathcal{N}\setminus\{0\}$ |
| $\tilde Q_1\tilde Q_2^{*}$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathcal{N}\setminus\{0\}$ |
| $\tilde Q_1^{\natural}\tilde Q_2$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathcal{N}\setminus\{0\}$ |
| $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathrm{Norm}(\tilde Q_1)=0$ | $\mathcal{N}\setminus\{0\}$ |

#### The One-Sided Inverse Equations

Only the plain product has a two-sided unit, so the classical equivalence *zero divisor if and only if not an invertible element* is available for it alone, and there it is exact. The substitute for the other three products is the one-sided inverse criterion.

**Theorem (the inverse equations).** Let $\star$ be one of the four general products and let $\tilde Q_1\neq0$. Then $\tilde Q_1$ is a zero divisor of $\star$ exactly when neither of the two equations

$$
\tilde Q_1\star\tilde Q_3=e_t , \qquad \tilde Q_3\star\tilde Q_1=e_t
$$

has a solution; equivalently, both have a solution exactly when $\mathrm{Norm}(\tilde Q_1)\neq0$.

*Proof.* If $\tilde Q_1\star\tilde Q_3=e_t$ holds, then in the model the equation is $\mathsf{M}_2(\tilde Q_1)M=\mathrm{I}_2$ or $\mathsf{M}_2(\tilde Q_1^{\natural})M=\mathrm{I}_2$ for an invertible $M$, so $\mathsf{M}_2(\tilde Q_1)$ is invertible and $\mathrm{Norm}(\tilde Q_1)\neq0$. Conversely, if $\mathrm{Norm}(\tilde Q_1)\neq0$ the solutions are those of the table below.

The solutions are written with the inverse $\tilde Q_1^{-1}=\tilde Q_1^{\natural}/\mathrm{Norm}(\tilde Q_1)$ of the algebra, which exists for $\mathrm{Norm}(\tilde Q_1)\neq0$. The two conjugations commute, ${}^{\natural}\circ{}^{*}={}^{*}\circ{}^{\natural}=\overline{\cdot}$, so the order of the two superscripts in the last row is immaterial.

| product | $\tilde Q_3$ with $\tilde Q_1\star\tilde Q_3=e_t$ | $\tilde Q_3$ with $\tilde Q_3\star\tilde Q_1=e_t$ |
|---|---|---|
| $\tilde Q_1\tilde Q_2$ | $\tilde Q_1^{-1}$ | $\tilde Q_1^{-1}$ |
| $\tilde Q_1^{\natural}\tilde Q_2$ | $(\tilde Q_1^{-1})^{\natural}$ | $(\tilde Q_1^{-1})^{\natural}$ |
| $\tilde Q_1\tilde Q_2^{*}$ | $(\tilde Q_1^{-1})^{*}$ | $(\tilde Q_1^{-1})^{*}$ |
| $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | $(\tilde Q_1^{-1})^{\natural*}$ | $(\tilde Q_1^{-1})^{\natural*}$ |

This criterion uses the fixed element $e_t$, invariant under both conjugations, and makes no appeal to an invertible element of the product; it reads the same in the four products, and it says that the zero divisors are exactly the elements that cannot be inverted on either side.

## The Two Cases on the Remarkable Subspaces

The restriction of the norm to a remarkable subspace has a realified inertia, and the complex equation $\langle\cdot\rangle_{\natural}=0$ decides whether the subspace carries non-zero elements of norm zero. The inertias are tabulated in *Remarkable Subspaces and the Four General Products, Forms and Norms*, §*The Four Algebraic Norms*; the values and the null elements are

| remarkable subspace | realified inertia of $\langle\cdot\rangle_{\natural}$ | elements of norm zero |
|---|---|---|
| $\mathbb{B}_{C}$, the centre | $(1,1)$ | $0$ alone |
| $\mathbb{B}_{V}$, the vector subspace | $(3,3)$ | the isotropic cone of the vector subspace |
| $\mathbb{B}_{H}$, the quaternion subspace | $(4,0)$ | $0$ alone |
| $\mathbb{B}_{iH}$, the anti-quaternion subspace | $(0,4)$ | $0$ alone |
| $\mathbb{B}_{\Psi}$, the Hermitian subspace | $(1,3)$ | the isotropic cone of $\mathbb{B}_{\Psi}$, all of it non-pure |
| $\mathbb{B}_{\Phi}$, the anti-Hermitian subspace | $(3,1)$ | the isotropic cone of $\mathbb{B}_{\Phi}$, all of it non-pure |

**Corollary.** Every non-zero element of the centre, the quaternion subspace and the anti-quaternion subspace is invertible. The vector, Hermitian and anti-Hermitian subspaces contain zero divisors, and the origin is the only element of norm zero in those subspaces that is not one.

*Proof.* The inertias give the values, and the criterion above converts the values into the two statements. On the centre the norm is $Q_t^2$, which vanishes only at the origin. On a pure element the norm is $(\vec Q,\vec Q)$ and on a Hermitian element it is $|a_0|^2-|\vec b|^2$, so a zero in $\mathbb{B}_{\Psi}$ or $\mathbb{B}_{\Phi}$ has non-zero scalar part and is non-pure.

**Remark.** The geometry also uses one mixed real subspace, the split form $W=\operatorname{span}_{\mathbb{R}}\{e_t,\vec e_x,i\vec e_y,i\vec e_z\}$ of real dimension four, on which $\langle\cdot\rangle_{\natural}|_W=a^2+b^2-c^2-d^2$, of inertia $(2,2)$.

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

| stratum | conditions | cone expression | stratum name |
|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$ | Regular Radial |
| $\Sigma_{10}$ | $N\neq0$, $B^2=0$ | $\mathcal S\setminus\mathcal N$ | Regular Non-Radial |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $\mathcal N\setminus\mathcal S$ | Non-Regular Radial |
| $\Sigma_{00}$ | $N=0$, $B^2=0$ | $\mathcal N\cap\mathcal S$ | Non-Regular Non-Radial |

**The four strata in one table.**

| stratum | complex dim | real dim | elements | spectrum |
|---|---|---|---|---|
| $\Sigma_{11}$ | $4$ | $8$ | invertible semisimple with two distinct eigenvalues | $\{\lambda_+,\lambda_-\}$, distinct and non-zero |
| $\Sigma_{10}$ | $3$ | $6$ | $Q_tu$ with $(u-e_t)^2=0$ | $\{Q_t\}$, repeated, $Q_t\neq0$ |
| $\Sigma_{01}$ | $3$ | $6$ | $\alpha p$ with $p^2=p$, $p\notin\{0,e_t\}$ | $\{\alpha,0\}$, $\alpha\neq0$ |
| $\Sigma_{00}$ | $2$ | $4$ | non-zero elements with square zero, and the origin | $\{0\}$ |

**The four situations.** Each stratum answers the two questions of the arrangement — can $\tilde Q$ be inverted, and can its two eigenvalues be told apart? — differently:

- $\Sigma_{11}$ is the generic stratum: invertible, with two distinct non-zero eigenvalues, a unique two-term spectral decomposition and a finite polar word. It is open and dense, and it is the only stratum on which both the spectral decomposition and the polar decomposition are available at once.
- $\Sigma_{10}$ is the regular non-radial stratum: invertible with a repeated non-zero eigenvalue, and no two-term eigenbasis. It is the independence witness on the invertible side.
- $\Sigma_{01}$ is the non-regular radial stratum: a zero divisor with distinct eigenvalues and a full eigenbasis. It is the independence witness on the non-invertible side.
- $\Sigma_{00}$ is the doubly degenerate stratum: the origin together with the non-zero elements of square zero, with repeated eigenvalue zero and no eigenbasis.

### The Four Strata Compared

**The algebraic data of the four strata.**

| stratum | conditions | spectrum | normal form | norm | minimal polynomial |
|---|---|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $\{\lambda_+,\lambda_-\}$, distinct and non-zero | $\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$, both terms non-zero | $\lambda_+\lambda_-\neq0$ | $p_{\tilde Q}$, squarefree |
| $\Sigma_{10}$ | $N\neq0$, $B^2=0$ | $\{Q_t\}$, $Q_t\neq0$ | $Q_te_t$ on $\Sigma_{10}\cap\{\vec Q=0\}$; $Q_tu$ with $u\neq e_t$ unipotent on $\Sigma_{10}\cap\{\vec Q\neq0\}$ | $Q_t^2\neq0$ | $X-Q_t$ or $(X-Q_t)^2$ |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $\{\alpha,0\}$, $\alpha\neq0$ | $\alpha\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent | $0$ | $p_{\tilde Q}$, squarefree |
| $\Sigma_{00}$ | $N=0$, $B^2=0$ | $\{0\}$ | $0$ or a non-zero nilpotent of index two | $0$ | $X$ or $X^2$ |

**Remark (the two degenerate rows as element classes).** The row $\Sigma_{01}$ is the set of non-zero complex multiples of non-trivial idempotents; the row $\Sigma_{00}$ is the origin together with the non-zero nilpotents. Both classes are zero divisors, both are non-invertible, and both lie in the null cone. They differ in the spectral condition: $B^2\neq0$ at the idempotents, so they are Radial, and $B^2=0$ at the nilpotents, so they are Non-Radial; the status table is §*Zero-Divisor Status of the Two Null Strata* above.

**Remark (the two mixed strata).** $\Sigma_{10}$ and $\Sigma_{01}$ are the independence witnesses: $\Sigma_{10}$ is invertible with no eigenbasis, $\Sigma_{01}$ is a zero divisor with a full one. Neither cone contains the other, and these are the strata that show it.

**Theorem (the norm does not separate the strata).** Let $Q_t\neq0$ and let $\vec\Pi_{\mathrm{nil}}\neq0$ with $\vec\Pi_{\mathrm{nil}}^2=0$. The scalar $Q_te_t$ and the non-scalar element $Q_te_t+\vec\Pi_{\mathrm{nil}}$ have the same norm $Q_t^2$, the same trace $2Q_t$, and therefore the same characteristic polynomial $(X-Q_t)^2$. Their minimal polynomials are $X-Q_t$ and $(X-Q_t)^2$. At the other degenerate stratum the same happens: the origin and a non-zero nilpotent share the norm $0$, the trace $0$ and the characteristic polynomial $X^2$, and differ in the minimal polynomial, $X$ against $X^2$.

*Proof.* The element $\vec\Pi_{\mathrm{nil}}$ is pure and square-zero, so $N(Q_te_t+\vec\Pi_{\mathrm{nil}})=Q_t^2$ and the scalar part is $Q_t$. The scalar satisfies $\tilde Q-Q_te_t=0$; the non-scalar element satisfies $(\tilde Q-Q_te_t)^2=0$ and $\tilde Q-Q_te_t\neq0$. The nilpotent case is the same computation at $Q_t=0$.

**Corollary (the norm does not see the strata).** At fixed $Q_t$ the scalar $Q_te_t$ and the non-scalar element $Q_te_t+\vec\Pi_{\mathrm{nil}}$ have the same norm, and the origin and every non-zero nilpotent have norm $0$. The norm therefore cannot distinguish the scalar line from the non-scalar part, nor the origin from the non-zero nilpotents.

### The Chain of Invariants

**Theorem (what each invariant separates).**

| invariant | data | types |
|---|---|---|
| norm | $N$ | $2$: the group of invertibles $\Sigma_{11}\cup\Sigma_{10}$ and the null cone $\Sigma_{01}\cup\Sigma_{00}$ |
| characteristic polynomial | $(2Q_t,N)$ | $4$: the sectors |
| minimal polynomial | $m_{\tilde Q}$ | $6$: the strata |

The count is of degeneration types, not of values: the characteristic polynomial and the minimal polynomial take infinitely many values, and the table counts the patterns into which those values fall.

*Proof.* The norm separates the invertibles from the non-invertibles. The characteristic polynomial determines the sector by the root pattern of the four cases above, and each of the four patterns occurs. The minimal polynomial is $p_{\tilde Q}$ on $\Sigma_{11}$ and $\Sigma_{01}$; it is $X-Q_t$ on $\Sigma_{10}\cap\{\vec Q=0\}$, $(X-Q_t)^2$ on $\Sigma_{10}\cap\{\vec Q\neq0\}$, $X$ at the origin and $X^2$ on the non-zero nilpotents.

**Corollary (the sector is the type of the characteristic polynomial).** The partition of $\mathbb{B}$ by the root pattern of $p_{\tilde Q}$ is the partition into the four strata; the full polynomial refines it by the values of $Q_t$ and $N$.

**Corollary (completeness off the cone).** Off $\mathcal S$ the characteristic polynomial is a complete invariant of the similarity class. On $\mathcal S$ exactly two similarity classes share each characteristic polynomial: the scalar class and the non-semisimple class, or the origin and the nilpotent class at $Q_t=0$. The minimal polynomial separates them.

*Proof.* This is *The Spectrum of a Biquaternion*, §*The Similarity Classification*. Off $\mathcal S$ the eigenvalues are distinct, so the element is diagonalisable with that spectrum. On $\mathcal S$ the scalar class is central and the non-semisimple class has minimal polynomial $(X-Q_t)^2$.

**Remark (the chain).** Each invariant is a function of the next: the norm is the constant term of $p_{\tilde Q}$, and $p_{\tilde Q}$ is determined by $m_{\tilde Q}$, being $m_{\tilde Q}$ when the minimal polynomial has degree two and $m_{\tilde Q}^2$ when it has degree one. Read downward, information is lost: the norm forgets the sum of the eigenvalues, the characteristic polynomial forgets the defect, the minimal polynomial forgets nothing.

### The Two Decompositions

**Definition (two-term spectral decomposition).** A **two-term spectral decomposition** of $\tilde Q$ is a writing

$$
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--},\qquad \lambda_+\neq\lambda_-,
$$

with $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ orthogonal idempotents, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$ and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$.

**Theorem (the eigenbasis follows the discriminant).**

(i) On $\Sigma_{11}\cup\Sigma_{01}$ there is a unique two-term spectral decomposition, with non-trivial idempotents $\tilde\Pi_{\mathrm{id},++}=(\tilde Q-\lambda_- e_t)/(\lambda_+-\lambda_-),\quad \tilde\Pi_{\mathrm{id},--}=(\tilde Q-\lambda_+ e_t)/(\lambda_--\lambda_+)$.
(ii) On $\Sigma_{10}\cap\{\vec Q=0\}$ the element is scalar and the decomposition has one term.
(iii) On $\Sigma_{10}\cap\{\vec Q\neq0\}$ no non-trivial idempotent commutes with $\tilde Q$, so there is no two-term decomposition.
(iv) On $\Sigma_{00}$ the same holds off the origin; at the origin only the trivial one-term writing $0=0\cdot e_t$ exists.

*Proof.* The first two statements and the last are *The Spectrum of a Biquaternion*, §*The Spectral Decomposition*, and *The Jordan Basis of a Non-Radial Biquaternion*, §*The Conditions inside the Non-Radial Strata*. On $\Sigma_{10}\cap\{\vec Q\neq0\}$ the minimal polynomial is $(X-Q_t)^2$ and the centraliser is the algebra of dual numbers, whose only solutions of the idempotent equation are $0$ and $e_t$, neither a potency idempotent.

**Definition (modulus–unit polar decomposition).** A **modulus–unit polar decomposition** of $\tilde Q$ is a writing $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U$ with $\varrho\,e^{i\theta_{\mathrm{pha}}}\in\mathbb{C}$, $\varrho\,e^{i\theta_{\mathrm{pha}}}\neq0$, $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}=\langle\tilde Q\rangle_{\natural}$ and $\langle\tilde U\rangle_{\natural}=1$.

**Theorem (the polar decomposition follows the norm).** A modulus–unit polar decomposition exists exactly on $\Sigma_{11}\cup\Sigma_{10}$; the modulus is a choice of square root of $\langle\tilde Q\rangle_{\natural}$.

*Proof.* If $N\neq0$, choose a square root $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and set $\tilde U=\tilde Q/(\varrho\,e^{i\theta_{\mathrm{pha}}})$; then $\langle\tilde U\rangle_{\natural}=1$. If $N=0$ and $\tilde Q\neq0$, no $\varrho\,e^{i\theta_{\mathrm{pha}}}\neq0$ has $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}=0$; at the origin the same equation forces $\varrho\,e^{i\theta_{\mathrm{pha}}}=0$. This is the modulus of *The Complete Polar Decomposition of a Regular Biquaternion*.

**The two decompositions in the strata.**

| stratum | spectral decomposition | polar decomposition |
|---|---|---|
| $\Sigma_{11}$ | two terms, unique | yes |
| $\Sigma_{10}\cap\{\vec Q=0\}$ | one term | yes |
| $\Sigma_{10}\cap\{\vec Q\neq0\}$ | none | yes |
| $\Sigma_{01}$ | two terms, unique | no |
| origin | one term | no |
| $\Sigma_{00}\setminus\{0\}$ | none | no |

**Corollary (the two sharpest witnesses).** $\Sigma_{10}\cap\{\vec Q\neq0\}$ is invertible with a polar decomposition and no eigenbasis; $\Sigma_{01}$ is a zero divisor with an eigenbasis and no polar decomposition. The two failures are independent, and they occur in opposite mixed sectors. The comparison factor by factor is *Relations between Polar Decomposition and Eigenbasis of a Biquaternion*.

### The Two Operator Loci

**Theorem (the rank of left multiplication).** The left multiplication $L_{\tilde Q}(\tilde X)=\tilde Q\tilde X$ has complex rank $4$ on $\Sigma_{11}\cup\Sigma_{10}$, rank $2$ on $\Sigma_{01}$ and on $\Sigma_{00}\setminus\{0\}$, and rank $0$ at the origin.

*Proof.* If $N\neq0$ then $\tilde Q$ is invertible and $L_{\tilde Q}$ is invertible. If $N=0$ and $\tilde Q\neq0$, the rank is $2$ by *The Relations of the Four Products*, §*The Annihilators*. At the origin the map is zero.

**Definition (the two-sided operator).** The **two-sided operator** of $\tilde Q$ is the $\mathbb{C}$-linear operator

$$
\mathrm{Sd}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*},
$$

where ${}^{*}$ is the Hermitian conjugate of the matrix model.

**Theorem (the two-sided operator is singular on the null cone).** $\mathrm{Sd}_{\tilde Q}$ is singular exactly on $\mathcal N$.

*Proof.* If $N=0$ and $\tilde Q\neq0$, then $\tilde Q^{\natural}\neq0$ and

$$
\mathrm{Sd}_{\tilde Q}(\tilde Q^{\natural})=\tilde Q\tilde Q^{\natural}\tilde Q^{*}=N\tilde Q^{*}=0.
$$

At the origin the operator is zero. Off the origin on the null cone, $\tilde Q$ has rank one in the matrix model; writing $\mathsf M_2(\tilde Q)=uv^{*}$ for column vectors $u,v$ gives $\mathrm{Sd}_{\tilde Q}(\tilde X)=(v^{*}\tilde Xv)\,uu^{*}$, so the image is the line $\mathbb{C}\tilde Q\tilde Q^{*}$ and the rank is one. Conversely, if $N\neq0$ then $\tilde Q$ is invertible and $\mathrm{Sd}_{\tilde Q}^{-1}=\mathrm{Sd}_{\tilde Q^{-1}}$.

**The inner derivation.** The inner derivation $\mathrm{ad}_{\tilde Q}(\tilde X)=\tilde Q\tilde X-\tilde X\tilde Q$ is nilpotent exactly on $\mathcal S$; the computation of $\mathrm{ad}_{\vec Q}^{3}=-4B^{2}\mathrm{ad}_{\vec Q}$ and of the index is in *Biquaternion Automorphisms and Derivations*, §*Derivations over $\mathbb{C}$*.

**The three operator readings in the strata.**

| stratum | rank $L_{\tilde Q}$ | $\mathrm{Sd}_{\tilde Q}$ | $\mathrm{ad}_{\tilde Q}$ |
|---|---|---|---|
| $\Sigma_{11}$ | $4$ | invertible | not nilpotent |
| $\Sigma_{10}$ | $4$ | invertible | nilpotent, zero on $\Sigma_{10}\cap\{\vec Q=0\}$ and of index $3$ on $\Sigma_{10}\cap\{\vec Q\neq0\}$ |
| $\Sigma_{01}$ | $2$ | singular, rank $1$ | not nilpotent |
| $\Sigma_{00}$ | $0$ at the origin, $2$ otherwise | singular, rank $1$ off the origin | zero at the origin, index $3$ otherwise |

**Corollary (the two operator loci).** The two-sided operator is singular exactly on the null cone and the inner derivation is nilpotent exactly on the non-radial cone. The two-sided operator and the rank follow the norm and separate the origin from the non-zero nilpotents, but not the scalar line from the non-scalar part. The derivation follows the discriminant and separates both pairs of strata: it is zero on the scalar line and at the origin, and of index three on the non-scalar part and on the non-zero nilpotents.

### Zero-Divisor Status of the Two Null Strata

**Definition (the three predicates).** An element is **in the null cone** when $N(\tilde Q)=0$; a **zero divisor** when it is non-zero and has a non-zero one-sided annihilator; **invertible** when it has a two-sided inverse.

The classes are collected below. The last two rows are the unit $e_t$ and the origin, included for contrast.

| element | $Q_t$ | $B^2$ | $N$ | spectrum | minimal polynomial | in $\mathcal{N}$? | zero divisor? | invertible? | sector |
|---|---|---|---|---|---|---|---|---|---|
| non-trivial idempotent $\tilde Q_{\mathrm{id}}$ | $\tfrac12$ | $-\tfrac14$ | $0$ | $\{1,0\}$ | $X(X-1)$ | yes | yes | no | $\Sigma_{01}$ |
| scaled idempotent $\alpha\tilde Q_{\mathrm{id}}$, $\alpha\neq0$ | $\tfrac{\alpha}{2}$ | $-\tfrac{\alpha^2}{4}$ | $0$ | $\{\alpha,0\}$ | $X(X-\alpha)$ | yes | yes | no | $\Sigma_{01}$ |
| non-zero nilpotent $\tilde Q_{\mathrm{nil}}$ | $0$ | $0$ | $0$ | $\{0\}$ | $X^2$ | yes | yes | no | $\Sigma_{00}$ |
| unit $e_t$ | $1$ | $0$ | $1$ | $\{1\}$ | $X-1$ | no | no | yes | $\Sigma_{10}$ |
| origin $0$ | $0$ | $0$ | $0$ | $\{0\}$ | $X$ | yes | no | no | $\Sigma_{00}$ |

The two zero-divisor rows agree in the failure columns — $N=0$, in the null cone, a zero divisor, not invertible — and differ in the spectral columns — $Q_t$, $B^2$, the spectrum, the minimal polynomial and the sector. The origin lies in the cone but is not a zero divisor; $e_t$ is an idempotent but is a unit, of norm $1$, outside the cone.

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

On the two indefinite slices $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ the two conditions are independent; the four classes read as follows, with the coefficient $\alpha=2Q_t$ of the scaled idempotents real on $\mathbb{B}_{\Psi}$ and imaginary on $\mathbb{B}_{\Phi}$:

| class | on an indefinite slice |
|---|---|
| apotent | the non-zero elements off the light cone and the time axis |
| scaled idempotent | the light cone minus its apex: $\tilde Q=\alpha\tilde Q_{\mathrm{id}}$ with $\alpha=2Q_t$ |
| scaled unipotent | the punctured time axis only: $\mathbb{R}^{\times}e_t$ on $\mathbb{B}_{\Psi}$ and $i\mathbb{R}^{\times}e_t$ on $\mathbb{B}_{\Phi}$ |
| nilpotent | the apex alone |

The scaled idempotents are the light rays, and the halving $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_t)$ is the map from a lightlike momentum to a state; the scaled unipotents on a slice are the rest frames; the nilpotent name is the apex, where the two cones meet. The intersections of each stratum with the slices are computed in the four stratum articles.

## Summary

The algebra is cut by the two quadratic conditions $N=\langle\tilde Q\rangle_{\natural}$ and $B^2$ into four disjoint strata:

$$
\mathbb{B}=\Sigma_{11}\sqcup\Sigma_{10}\sqcup\Sigma_{01}\sqcup\Sigma_{00},
$$

the four quadrants of the pair of predicates $(N\neq0,\ B^2\neq0)$. The first condition is the quaternionic norm, multiplicative, whose non-vanishing set is the group of invertibles and whose vanishing set is the null cone: the null cone is the origin together with the zero divisors, it is the zero-divisor set of the four general products and the common core of the zero-divisor sets of the twelve, and it splits by the scalar part into the pure stratum of the nilpotents and the non-pure stratum of the scaled idempotents. In cone notation, $\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$, $\Sigma_{10}=\mathcal S\setminus\mathcal N$, $\Sigma_{01}=\mathcal N\setminus\mathcal S$ and $\Sigma_{00}=\mathcal N\cap\mathcal S$; the two cones are tangent along $\Sigma_{00}$, and neither contains the other. The strata are those of regularity and radiality: invertibility and distinctness of the two eigenvalues, read together.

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
| $\mathbb{B}^{\times}=\{N\neq0\}$ | the Regular set, the group of invertibles, with inverse $\tilde Q^{\natural}/N$ |
| $\mathcal Z=\mathcal N\setminus\{0\}$ | the zero-divisor set of the plain product and of the four general products |
| $\mathcal N_{\mathrm p}=\{Q_t=0,\ N=0,\ \tilde Q\neq0\}$ | the pure stratum of the null cone, the non-zero nilpotents, $\Sigma_{00}\setminus\{0\}$ |
| $\mathcal N_{\mathrm{np}}=\{Q_t\neq0,\ N=0\}$ | the non-pure stratum of the null cone, the scaled idempotents, $\Sigma_{01}$ |
| $\tilde Q=2Q_t\,\tilde Q_{\mathrm{id}}$ | the non-pure zero divisor written with its idempotent $\tilde Q_{\mathrm{id}}=\tilde Q/(2Q_t)$ |
| $\star$ | one of the twelve products of the algebra |

## Further Reading

- [The Biquaternion Group of Invertibles as a Topological Group](the-biquaternion-group-of-invertibles-as-a-topological-group.html), for the topology of the group of invertibles and its homotopy.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html), for the link, the singular apex and the projectivised cone.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce factorisation of the non-pure zero divisors.
- [Remarkable Subspaces and the Four General Products, Forms and Norms](remarkable-subspaces-and-the-four-general-products-forms-and-norms.html), for the inertias of the norm on the six subspaces.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html) and [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the non-pure and the pure strata of the null cone.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), for the four general products and their forms.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the discriminant, the spectral criterion and the non-radial cone.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for the four strata read as apotent, scaled unipotent, scaled idempotent and nilpotent.
- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the fibre over each stratum and the comparison with the potency classification, and [The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra](the-non-scalar-fibres-of-the-squaring-map-in-the-biquaternion-algebra.html), for the four non-scalar fibre computations.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the algebra and its conventions.
