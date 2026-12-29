# __The Space of the Reductions: Axes, Semisimple Planes and the Defective Conic__

## Introduction

The planes of the chosen axes are not an isolated family: they are the real points of the space of all maximal commutative subalgebras of $\mathbb{B}$. This article names that space, proves the
identification $\{\text{contexts}\}=\mathbb{CP}^2$, separates the *-closed contexts $\mathbb{RP}^2$, proves that the defective contexts are the isotropic lines and form a conic
$\mathcal{C}\cong\mathbb{CP}^{1}\cong S^{2}$, and proves that the conic and the axis family are disjoint. The disjointness is the algebraic form of the statement that no Hermitian element is
defective.

**Question.** How are all the commutative planes of $\mathbb{B}$ arranged, which of them are the planes of chosen axes, and which are defective?

**Answer.** Every maximal commutative subalgebra of $\mathbb{B}$ is $\mathbb{A}_L=\{e_t\}\oplus L$ for one complex line $L\subset\mathbb{C}^{3}$ in the direction space, so the space of the
contexts is $\mathbb{CP}^{2}$ (four real dimensions). The *-closed contexts are the real lines, an $\mathbb{RP}^{2}$ (two real dimensions), and they are exactly the planes of the chosen axes.
The defective contexts — the dual numbers $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ — are the isotropic lines, a conic $\mathcal{C}\cong\mathbb{CP}^{1}\cong S^{2}$ (two real dimensions). And
$\mathbb{RP}^{2}\cap\mathcal{C}=\varnothing$.

## The Space of the Contexts

**Definition.** A **context** is a maximal commutative subalgebra of $\mathbb{B}$.

**Theorem (the contexts are the lines).** A context is $\mathbb{A}_L=\{a e_t+b\,\vec v:\ a,b\in\mathbb{C}\}$ for one complex line $L=\mathbb{C}\vec v\subset\mathbb{C}^{3}$, and
$$
\{\text{contexts}\}=\{\text{complex lines in }\mathbb C^{3}\}=\mathbb{CP}^{2},\qquad \dim_{\mathbb{R}}\mathbb{CP}^{2}=4 .
$$
*Proof.* If $\mathbb{A}$ is a maximal commutative subalgebra, it contains a non-scalar element $Q$, hence lies in $C(Q)$; the centraliser of a non-central element is $\mathbb{C}e_t\oplus\mathbb{C}\vec Q$ by [The Centraliser in
the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), which is commutative, so $\mathbb{A}=C(Q)=\{e_t\}\oplus\mathbb{C}\vec Q$. Conversely $\{e_t\}\oplus\mathbb{C}\vec v$ is
commutative and maximal: any element commuting with the non-scalar $\vec v$ lies in $C(\vec v)$ by the same theorem. The class of $L$ is the class of $\vec v$ in $\mathbb{C}^{3}/\{\text{scalars}\}$.

**The scalar line is not a context.** For a scalar element the centraliser is $\mathbb{B}$ itself, which is not commutative; the line $L=0$ is excluded. This is why the scalar part $Q_t$ never
enters the parameter: $\mathbb{A}_L$ depends on the vector part alone.

**The two kinds.** The characteristic polynomial of a generator $\vec v$ of $L$ is $(\lambda)^{2}+B^{2}$ with $B^{2}=\vec v\cdot\vec v$; the context is the product of two lines
$\mathbb{A}_L\cong\mathbb{C}\oplus\mathbb{C}$ exactly when $B^{2}\neq0$, and is the dual numbers $\mathbb{A}_L\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ exactly when $B^{2}=0$. The
predicate "$B^{2}\neq0$" is independent of the generator, since $B^{2}$ is quadratic in the generator and vanishes on a line or nowhere on it.

## The Axis Planes Are the Real Lines

**Theorem (the *-closed contexts).** The following are equivalent for a context $\mathbb{A}_L$:
$$
\mathbb{A}_L^{*}=\mathbb{A}_L;\qquad L=\mathbb{C}\vec v\ \text{with a real }\vec v;\qquad \mathbb{A}_L=\mathbb{A}_{\vec u_{\mathrm r}}\ \text{for a chosen axis}.
$$
Hence the *-closed contexts form the real locus
$$
\mathbb{RP}^{2}\subset\mathbb{CP}^{2},\qquad \dim_{\mathbb{R}}\mathbb{RP}^{2}=2 .
$$
*Proof.* For $X=a e_t+b\vec v$ one has $X^{*}=\bar a e_t-\bar b\,\overline{\vec v}$, so $\mathbb{A}_L$ is $*$-closed exactly when the line is invariant under conjugation, $\bar L=L$; a
conjugation-invariant complex line contains a real vector (if $\bar v=\lambda v$ with $|\lambda|=1$ write $\lambda=e^{2i\theta}$, then $e^{-i\theta}v$ is real), and conversely a real line is
invariant. For a real unit $\vec u_{\mathrm r}$ one has $\mathbb{C}\vec u_{\mathrm r}=\mathbb{C}i\vec u_{\mathrm r}$, so $\mathbb{A}_{\mathbb{C}\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}S$ is the
plane of the axis.

**Each axis plane has two axes.** On the line $\mathbb C\vec u_{\mathrm r}$ of a *-closed context the real unit vectors are $\pm\vec u_{\mathrm r}$, so the *-closed context is the plane of
exactly one axis and the axes are the points of the same $\mathbb{RP}^{2}$.

**Theorem (no Hermitian element is defective).** For a Hermitian element $\tilde X=Q_te_t+i\vec v$ with $Q_t$ real and $\vec v$ real, $B^{2}=-|\vec v|^{2}\le0$, with equality only for the scalar line;
hence every non-scalar Hermitian element is radial, and its centraliser is a *-closed, hence semisimple, context.
*Proof.* The vector part of a Hermitian element is purely imaginary, $\vec Q=i\vec v$; then $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}=-(v_x^{2}+v_y^{2}+v_z^{2})$, a sum of squares of real numbers with a
minus sign, which vanishes only at $\vec v=0$. Such an element is non-central exactly when $\vec v\neq0$, and then its centraliser is semisimple by the theorem above.

## The Defective Conic

**Definition.** $\mathcal{C}:=\{[x:y:z]\in\mathbb{CP}^{2}:\ x^{2}+y^{2}+z^{2}=0\}$, the isotropic cone of the complex bilinear form, seen in projective space.

**Theorem (the defective contexts are the conic).** The contexts with $B^{2}=0$ are exactly the lines of $\mathcal{C}$, and each is $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ with
$\varepsilon$ the generator of the isotropic direction. Moreover $\mathcal{C}$ is a smooth conic,
$$
\mathcal{C}\cong\mathbb{CP}^{1}\cong S^{2},\qquad \dim_{\mathbb{R}}\mathcal{C}=2 .
$$
*Proof.* The dual numbers occur exactly when the generator is nilpotent, $\vec v^{2}=-B^{2}e_t=0$, i.e. $B^{2}=0$: the line is isotropic. For the parametrisation, the map
$t\mapsto[1-t^{2}:i(1+t^{2}):2t]$ covers the conic (its three coordinates satisfy $x^{2}+y^{2}+z^{2}=(1-t^{2})^{2}-(1+t^{2})^{2}+4t^{2}=0$) and is bijective onto it away from
$[1:-i:0]$, which is the point at $t=\infty$; so the conic is a copy of $\mathbb{CP}^{1}$, of real dimension two.

**The semisimple family.** Its complement is
$$
\mathcal{R}:=\mathbb{CP}^{2}\setminus\mathcal{C},\qquad \dim_{\mathbb{R}}\mathcal{R}=4,
$$
the locus $B^{2}\neq0$, open and of full dimension: the semisimple contexts, $\mathbb{C}\oplus\mathbb{C}$.

## The Disjointness

**Theorem.** $\mathbb{RP}^{2}\cap\mathcal{C}=\varnothing$: no real line is isotropic.
*Proof.* For real $x,y,z$ the sum of squares $x^{2}+y^{2}+z^{2}$ vanishes only at $(0,0,0)$, which is not a point of $\mathbb{CP}^{2}$.

**Consequence (the four sets).**

| set | description | real dimension |
|---|---|---|
| $\mathbb{CP}^{2}$ | all contexts | $4$ |
| $\mathcal R=\mathbb{CP}^{2}\setminus\mathcal C$ | semisimple contexts, $B^{2}\neq0$ | $4$ (open) |
| $\mathbb{RP}^{2}\subset\mathcal R$ | *-closed contexts = axis planes, real lines | $2$ |
| $\mathcal C\cong\mathbb{CP}^{1}\cong S^{2}$ | defective contexts, isotropic lines | $2$ |

**The statement.** *Every axis plane is a semisimple context; the defective contexts are never *-closed; the reductions of this section are parametrised by the two-dimensional real family
$\mathbb{RP}^{2}$ inside the four-dimensional complex family $\mathbb{CP}^{2}$ of all contexts, and the defective conic sits outside it.*

## Summary

- Contexts are maximal commutative subalgebras; they are the $\mathbb{A}_L=\{e_t\}\oplus L$, $L\in\mathbb{CP}^{2}$, real dimension four.
- $\mathbb{A}_L$ is semisimple ($\mathbb{C}\oplus\mathbb{C}$) iff $B^{2}\neq0$; defective ($\mathbb{C}[\varepsilon]/\varepsilon^{2}$) iff $B^{2}=0$.
- The *-closed contexts are the real lines, an $\mathbb{RP}^{2}$ of real dimension two: exactly the planes of the chosen axes.
- The defective contexts form the conic $\mathcal{C}\cong\mathbb{CP}^{1}\cong S^{2}$; $\mathbb{RP}^{2}\cap\mathcal{C}=\varnothing$.
- Hence no Hermitian element is defective and every axis plane is semisimple.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{A}_L$ | the context $\{e_t\}\oplus L$ |
| $\mathbb{CP}^{2}$ | the space of all contexts |
| $\mathbb{RP}^{2}$ | the *-closed contexts, the axes |
| $\mathcal C$ | the conic of defective (isotropic) contexts |
| $\mathcal R$ | the semisimple contexts, $\mathbb{CP}^{2}\setminus\mathcal C$ |

## Further Reading

- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), the centraliser that gives the contexts.
- [Chosen Peirce Families: Counts and Classification](chosen-peirce-families-counts-and-classification.html), the same space as a family of rank-one projections.
- [The Dual-Number Context](../articles_physics/the-dual-number-context-a-declaration-that-carries-no-bit.html), the defective context read informationally.
- [The Normaliser of a Chosen Plane](the-normaliser-of-a-chosen-plane.html), the stabiliser of one point of the family.
- [The Tensor Product of $n$ Chosen Planes](the-tensor-product-of-n-chosen-planes.html), the next article.
