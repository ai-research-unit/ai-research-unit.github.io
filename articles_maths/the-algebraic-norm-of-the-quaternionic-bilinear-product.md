# __The Algebraic Norm of the Quaternionic Bilinear Product__

## Introduction

The quaternionic bilinear product of *The Quaternionic Bilinear Product* has the quaternionic form
$N(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$
as its scalar part, and the **quaternionic algebraic norm** is that form read at its two equal arguments,
$N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\langle\tilde Q,\tilde Q\rangle_{\natural}$.
It is the multiplicative norm of the algebra, the reduced norm and the criterion of invertibility.
The form, its Gram matrix, its inertia and its null set are *The Four Forms over the Biquaternion Algebra*; this article owns the algebraic norm, its multiplicativity and the comparison of the four norms.
The other three are *The Algebraic Norm of the Plain Bilinear Product*, *The Algebraic Norm of the Plain Sesquilinear Product* and *The Algebraic Norm of the Quaternionic Sesquilinear Product*.

## Notational Conventions

The notation is that of *The Four Forms over the Biquaternion Algebra*, §*Notational Conventions*: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and central scalar imaginary $i$, the general element $\tilde Q=\sum_\mu Q_\mu e_\mu$, the coefficientwise conjugation $\bar{\cdot}$, the quaternion conjugation ${}^{\natural}$ and the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$. The four forms and their letters $P$, $N$, $H$ and $\mathrm{Kr}$ are those of that article; the **algebraic norm** of a form is the form read at its two equal arguments, a function of one element.

## The Algebraic Norm of an Operation

**Definition (algebraic norm).** The **algebraic norm** of a form is that form read at its two equal arguments, a function of one element. The four forms give four algebraic norms, written $P$, $N$, $H$ and $\mathrm{Kr}$.

**The value lies in the ring of the form.** It is complex for the two bilinear forms and real for the two sesquilinear ones. A form that vanishes identically gives the zero function, and that is the case of the four antisymmetric operations.

**The twelve operations carry these four and no more.** Symmetrisation keeps the scalar part of a product and antisymmetrisation kills it, so each family hands its form to two of its three operations and nothing to the third. The four are distinct as functions of one element: on $\vec e_x$ and on $ie_t$ their value pairs are $(-1,-1)$, $(1,-1)$, $(1,1)$ and $(-1,1)$, in the order $P$, $N$, $H$, $\mathrm{Kr}$.

## The Quaternionic Algebraic Norm

**The quaternionic norm, written $N$.**

$$
N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\langle\tilde Q,\tilde Q\rangle_{\natural}=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)=\sum_\mu Q_\mu^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$

the quaternionic form read at two equal arguments. It is complex-valued, its Gram matrix is the identity $\mathrm I_4$, and its realification is of inertia $(4,4)$.

Its vanishing set is the zero-divisor cone $\mathcal N$, of real dimension six, and the norm is the reason the algebra has zero divisors at all.

**Proposition (multiplicativity).** $N$ is multiplicative:

$$
\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\,\langle\tilde Q_2\rangle_{\natural}.
$$

*Proof.* Under the matrix representation $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$, $\mathsf{M}_2(\vec e_k)=-i\sigma_k$, the algebraic norm is the determinant, $\langle\tilde Q\rangle_{\natural}=\det\mathsf{M}_2(\tilde Q)$, as the computation of the determinant of $\mathsf{M}_2(\tilde Q)=Q_t\mathrm I-i\sum_kQ_k\sigma_k$ shows. The map $\mathsf{M}_2$ is an algebra homomorphism and the determinant is multiplicative, so $\langle\cdot\rangle_{\natural}$ is.

It is the **reduced norm** of the algebra, the only multiplicative one of the four: an element is invertible if and only if $N(\tilde Q)\neq0$, and the group of invertibles is the norm-one group $\{N=1\}$, a non-compact real $6$-manifold homotopy equivalent to $S^{3}$.

## The Table of the Four Algebraic Norms

| Full norm name | Reduced name | Letter | Norm | Expression with $\mathrm{Sc}$ | Coordinates | Gram | Inertia over $\mathbb{R}$ | Null set | Values land in |
|---|---|---|---|---|---|---|---|---|---|
| The general plain bilinear algebraic norm | **Plain Norm** | $P$ | $\langle\cdot\rangle$ | $\mathrm{Sc}(\tilde Q^{2})$ | $\sum_\mu\varepsilon_\mu Q_\mu^{2}$ | $\mathrm E$ | $(4,4)$ | the complex cone | $\mathbb{C}$ |
| The general quaternionic bilinear algebraic norm | **Quaternionic Norm** | $N$ | $\langle\cdot\rangle_{\natural}$ | $\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$ | $\sum_\mu Q_\mu^{2}$ | $\mathrm I_4$ | $(4,4)$ | $\mathcal N$, the zero-divisor cone | $\mathbb{C}$ |
| The general plain sesquilinear algebraic norm | **Hermitian Norm** | $H$ | $\langle\cdot\rangle_{*}$ | $\mathrm{Sc}(\tilde Q\tilde Q^{*})$ | $\sum_\mu\lvert Q_\mu\rvert^{2}$ | $\mathrm I_4$ | $(8,0)$ | $\{0\}$ | $\mathbb{R}$ |
| The general quaternionic sesquilinear algebraic norm | **Krein Norm** | $\mathrm{Kr}$ | $\langle\cdot\rangle_{\natural*}$ | $\mathrm{Sc}(\tilde Q^{\natural}\tilde Q^{*})$ | $\sum_\mu\varepsilon_\mu\lvert Q_\mu\rvert^{2}$ | $\mathrm E$ | $(2,6)$ | $\mathcal K$, the Krein cone | $\mathbb{R}$ |

**The table separates the four by their letter, the product under $\mathrm{Sc}$, their coordinates, their Gram matrix, the inertia of the realification and the null set.** Multiplicativity singles out $N$ and definiteness singles out $H$, so $N$ answers *when is the element invertible* and $H$ answers *what is the distance*. The plain and the Krein norms are the two indefinite remainders, one complex and one real, and each is the sign-flipped twin of a working norm: $P$ is $N$ with the sign of the vector part reversed, $\mathrm{Kr}$ is $H$ with the same reversal.

## What the Four Algebraic Norms Separate

**Proposition (no algebraic norm is both definite and multiplicative).** No function $g$ on $\mathbb{B}$ with $g(0)=0$ is both definite — real-valued and non-zero off the origin — and multiplicative.

*Proof.* The algebra has zero divisors, $(e_t+i\vec e_x)(e_t-i\vec e_x)=0$ with $e_t\pm i\vec e_x\neq0$ and $\langle e_t\pm i\vec e_x\rangle_{\natural}=1+i^{2}=0$. A multiplicative function $g$ with $g(0)=0$ would give $g(e_t+i\vec e_x)g(e_t-i\vec e_x)=g(0)=0$, so one of the two values is zero, on a nonzero element; a definite function is nonzero off the origin. No function is both.

**Corollary.** $\langle\cdot\rangle_{*}$ is definite and not multiplicative; $\langle\cdot\rangle_{\natural}$ is multiplicative and not definite; and no third algebraic norm of the four repairs the split. The multiplicative one and the definite one are different objects, and that difference is the failure of the biquaternions to be a normed division algebra — the four normed division algebras $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$, $\mathbb{O}$ of the Hurwitz theorem are exactly the ones in which the two senses coincide.

**Proposition (only $\langle\cdot\rangle_{\natural}$ is multiplicative).** Of the four algebraic norms, $\langle\cdot\rangle_{\natural}$ alone satisfies $\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$.

*Proof.* $\langle\cdot\rangle_{\natural}$ is multiplicative by the proposition of its section. The other three are not, each refuted by one substitution. For $\langle\cdot\rangle$: $\langle \vec e_x\vec e_y\rangle=\langle \vec e_z\rangle=-1$ while $\langle \vec e_x\rangle\langle \vec e_y\rangle=(-1)(-1)=1$. For $\langle\cdot\rangle_{*}$: $\langle \vec e_x+i\vec e_y\rangle_{*}=1+1=2$ while $(\vec e_x+i\vec e_y)^{2}=\vec e_x^{2}+(i\vec e_y)^{2}=-e_t+e_t=0$ and $\langle 0\rangle_{*}=0$. For $\langle\cdot\rangle_{\natural*}$: $\langle e_t+\vec e_x\rangle_{\natural*}=1-1=0$ while $(e_t+\vec e_x)^{2}=e_t^{2}+e_t\vec e_x+\vec e_xe_t+\vec e_x^{2}=e_t+\vec e_x+\vec e_x-e_t=2\vec e_x$ and $\langle 2\vec e_x\rangle_{\natural*}=-4$.

**Remark (the four collapse to two on real elements).** For real $\tilde Q_1,\tilde Q_2$ the coefficientwise conjugation is the identity, so $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\langle\tilde Q_1,\tilde Q_2\rangle$ and $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}$. On the real part of the space the four algebraic norms are the two, $\langle\cdot\rangle=\langle\cdot\rangle_{\natural*}$ and $\langle\cdot\rangle_{\natural}=\langle\cdot\rangle_{*}$, and the four operations of the two bilinear rows and of the two sesquilinear rows coincide there. This is the real-form caution of the four product articles read at the two equal arguments: a computation restricted to real elements sees two algebraic norms and hides the other two.

## Commutativity, Multiplicativity and Definiteness

**The precise claim.** The proposition of §*What the Four Algebraic Norms Separate* is the organising fact of the four-norm table, and it is often paraphrased as the statement that no form on $\mathbb{B}$ can be both commutative and definite. The paraphrase misplaces the word. Commutativity is a property of a product; a form is symmetric or conjugate-symmetric, and all four forms here have that property by construction. What the proposition separates is **multiplicativity**, the value of the norm of a product being the product of the two values, and **definiteness**: real values, zero at the origin, and non-zero away from it. The normalisation to zero at the origin belongs to the definition: without it the constant function $1$ is multiplicative and non-zero off the origin. Every algebraic norm vanishes at the origin.

**Symmetry is not the failing property.** The scalar part of a product is symmetric,

$$
\mathrm{Sc}(\tilde Q_1\tilde Q_2)=\mathrm{Sc}(\tilde Q_2\tilde Q_1),
$$

because the commutator is purely vector, $[\tilde Q_1,\tilde Q_2]=2\vec Q_1\times\vec Q_2$, and the scalar part kills it. This is why $\langle\cdot,\cdot\rangle$ and $\langle\cdot,\cdot\rangle_{\natural}$ are symmetric and why $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural*}$ are conjugate-symmetric. The algebra itself is not commutative: $\vec e_x\vec e_y=\vec e_z$ while $\vec e_y\vec e_x=-\vec e_z$. The symmetry of the four forms therefore survives the non-commutativity of the product, and it is not a property that can fail in the passage from one form to another.

**The mechanism is the zero divisors.** Let $g$ be multiplicative and definite, and let $z_\pm=e_t\pm i\vec e_x$. Then $z_+z_-=0$ with $z_\pm\neq0$, so

$$
g(z_+)g(z_-)=g(0)=0.
$$

Both values are non-zero by definiteness, and their product cannot be zero. No commutativity is used. The converse explains the mechanism: in a finite-dimensional associative real algebra without zero divisors, left multiplication $L_{\tilde Q}$ is invertible for $\tilde Q\neq0$, the map $\tilde Q\mapsto\det L_{\tilde Q}$ is multiplicative, and $\lvert\det L_{\tilde Q}\rvert$ is a definite multiplicative function. The obstruction is therefore the existence of zero divisors, not the failure of commutativity. The quaternions make the first point: $\mathbb{H}$ is not commutative, and $q\mapsto q\bar q$ is definite and multiplicative. The dual numbers $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ make the second: the algebra is commutative, has zero divisors, and admits no definite multiplicative function, since $g(\varepsilon)^{2}=g(\varepsilon^{2})=g(0)=0$ forces $g(\varepsilon)=0$ on a non-zero element.

**The four strata.** $\langle\cdot\rangle_{\natural}$ is multiplicative but not definite: it is complex-valued and vanishes on the whole zero-divisor cone $\mathcal N$. $\langle\cdot\rangle_{*}$ is definite but not multiplicative: it is a sum of four non-negative terms, while $\langle \vec e_x+i\vec e_y\rangle_{*}=2$ and $(\vec e_x+i\vec e_y)^{2}=0$. $\langle\cdot\rangle$ is neither: it is complex-valued, indefinite, and $\langle \vec e_x\vec e_y\rangle=-1$ while $\langle \vec e_x\rangle\langle \vec e_y\rangle=1$. $\langle\cdot\rangle_{\natural*}$ is neither: it is real and indefinite, and $\langle e_t+\vec e_x\rangle_{\natural*}=0$ while $(e_t+\vec e_x)^{2}=2\vec e_x$ has value $-4$. The two-by-two table is therefore

| | definite | not definite |
|---|---|---|
| **multiplicative** | empty | $\langle\cdot\rangle_{\natural}$ |
| **not multiplicative** | $\langle\cdot\rangle_{*}$ | $\langle\cdot\rangle$ and $\langle\cdot\rangle_{\natural*}$ |

The empty sector is the proposition. The other three strata are the two single-property survivors and the pair that keeps neither.

**The Hurwitz comparison.** In $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ and $\mathbb{O}$ the norm form is both definite and multiplicative, because there are no zero divisors; the two senses of *norm* coincide. In $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the complexification creates zero divisors, and the quaternion norm complexifies to $\langle\cdot\rangle_{\natural}$, which keeps multiplicativity and loses definiteness, while the Euclidean norm of the coefficient space is the square root of $\langle\cdot\rangle_{*}$, which keeps definiteness and loses multiplicativity. The split is the failure of $\mathbb{B}$ to be a normed division algebra, and the zero divisors are its mechanism. Commutativity is neither necessary nor sufficient for the coincidence: $\mathbb{H}$ is non-commutative and has it, and the dual numbers are commutative and do not.

## Summary

The quaternionic algebraic norm is the quaternionic form read at two equal arguments,
$N(\tilde Q)=\sum_\mu Q_\mu^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2$.
It is complex-valued, of Gram matrix $\mathrm I_4$ and realification of inertia $(4,4)$, and its vanishing set is the zero-divisor cone $\mathcal N$, of real dimension six.
It is the only multiplicative one of the four algebraic norms, the reduced norm of the algebra: an element is invertible if and only if $N(\tilde Q)\neq0$.
It is not definite, and no function on $\mathbb{B}$ is both definite and multiplicative, because of the zero divisors.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $N(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}$ | the quaternionic bilinear form, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$ |
| $N(\tilde Q)=\langle\tilde Q\rangle_{\natural}$ | the quaternionic algebraic norm, $\sum_\mu Q_\mu^2$ |
| $\mathrm I_4$ | its Gram matrix |
| $(4,4)$ | the inertia of its realification |
| $\mathcal N$ | its null set, the zero-divisor cone, of real dimension six |

## Further Reading

- [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), for the product whose scalar part is the quaternionic form.
- [The Four Forms over the Biquaternion Algebra](the-four-forms-and-the-four-algebraic-norms-over-the-biquaternion-algebra.html), for the quaternionic form and the three companion forms.
- [The Algebraic Norm of the Plain Bilinear Product](the-algebraic-norm-of-the-plain-bilinear-product.html), [The Algebraic Norm of the Plain Sesquilinear Product](the-algebraic-norm-of-the-plain-sesquilinear-product.html) and [The Algebraic Norm of the Quaternionic Sesquilinear Product](the-algebraic-norm-of-the-quaternionic-sesquilinear-product.html), for the other three algebraic norms.
- [Norm and Invertibility in the Biquaternion Algebra](n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html), for the invertibility criterion read on the elements.
