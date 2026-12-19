# __The Four Forms over the Biquaternion Algebra__

## Introduction

The four **forms** are the scalar parts of the four general products: $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}\bigl(K_1(\tilde Q_1)K_2(\tilde Q_2)\bigr)$ with $K_1$ the identity or ${}^{\natural}$ and $K_2$ the identity or ${}^{*}$. The diagonal of a form, a function of one element, is treated in the four algebraic norm articles. The twelve products of the four product articles carry these four and no more: the symmetrisation of a family keeps the scalar part and the antisymmetrisation kills it, so the eight operations of the four $\mathrm G/\mathrm S$ rows carry the four forms two by two and the four antisymmetric operations carry the zero form.

This article defines the four forms, writes them on the coordinates, tabulates them, reads the groups that preserve each, and states what the four separate. The four carry the letters $P$, $N$, $H$ and $\mathrm{Kr}$; the diagonal that turns a form into a function of one element is treated in the four algebraic norm articles.

The four forms are the scalar parts of the four general products of the four product articles, which own the products, their relations and their comparison. The halves of the four products are the symmetric and antisymmetric decompositions treated inside the four product articles and in the general halves articles cited there.

## Notational Conventions

$\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is the biquaternion algebra, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $e_t=1$, $\vec e_k^{2}=-e_t$, and central scalar imaginary $i$, $i^{2}=-1$. A general element is $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu\in\mathbb{C}$ and $\mu\in\{t,x,y,z\}$. In the centre–vector split it is $\tilde Q=c+v$, with $c=Q_te_t$ in the centre $\mathbb{B}_C$ and $v=\sum_{k=1}^{3}Q_k\vec e_k$ in the vector subspace $\mathbb{B}_V$. The algebra is identified with $\mathbb{C}^{4}$ by $\tilde Q\mapsto(Q_t,Q_x,Q_y,Q_z)$.

**The three conjugations.** The scalar part is $\mathrm{Sc}$, taking the coefficient of $e_t$. The coefficientwise conjugation is $\bar{\cdot}$. The quaternion conjugation is ${}^{\natural}$, with $Q^{\natural}_\nu=\varepsilon_\nu Q_\nu$ and $\varepsilon=(1,-1,-1,-1)$. The Hermitian conjugation is ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, so $Q^{*}_{\nu}=\varepsilon_\nu\overline{Q_\nu}$. Both ${}^{\natural}$ and ${}^{*}$ are involutions, and ${}^{\natural}$ is an algebra automorphism.

**The vector calculus.** The vector parts carry the complex bilinear dot product $(\vec Q_1,\vec Q_2)=\sum_k Q_{1k}Q_{2k}$ and the cross product $\vec Q_1\times\vec Q_2$, both complex bilinear, so that

$$
\vec Q_1\vec Q_2=-(\vec Q_1,\vec Q_2)+\vec Q_1\times\vec Q_2 .
$$

**The four brackets and the four letters.** The four forms are $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural*}$, the last two being the Hermitian and the Krein form. Their names, brackets and pairs are the convention of *Algebra and Element Conventions*. Their letters are $P$ for the plain, $N$ for the quaternionic, $H$ for the Hermitian and $\mathrm{Kr}$ for the Krein. The rule is one line: a form is a product read on its scalar part with one conjugation per slot, $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}\bigl(K_1(\tilde Q_1)K_2(\tilde Q_2)\bigr)$ with $K_1$ the identity or ${}^{\natural}$ and $K_2$ the identity or ${}^{*}$. The four choices of the pair $(K_1,K_2)$ are the four forms.

**The plain form is written $P$ and not $B$.** The letter $B$ is already the complex modulus of the vector part, $B^{2}=\sum_k Q_k^{2}$, and $B(\tilde Q)$ is the right annihilator $\ker R_{\tilde Q}$ of the plain product.

**Bilinear and sesquilinear.** A form is $\mathbb{C}$-**bilinear** when a scalar pulls out of its second slot, and **sesquilinear** when the scalar pulls out conjugated. The distinction is decided by the star in the second slot and by nothing else.

## The Form of an Operation

**Definition (the form of an operation).** Let $f$ be an operation on $\mathbb{B}$. Its **scalar part** is the function that sends a pair to $\mathrm{Sc}\,f(\tilde Q_1,\tilde Q_2)$, and that function is the **form of the operation $f$**. It is bilinear when the second slot of $f$ is read without the star, sesquilinear when it is read with the star. In both cases the value lies in $\mathbb{C}$, the conjugation of the second slot entering the value; a sesquilinear form is conjugate-symmetric, its value at the reversed pair being the complex conjugate. For an operation whose scalar part vanishes identically the form is the zero form.

The definition is the one of *Introduction to the Mathematical Corpus*: the form is the degree-two object attached to a product, and it is a function of two elements. The four forms of the biquaternion algebra are then the four functions of the introduction, $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural*}$, read on the third column of the table of the twelve. The diagonal of each form is treated in the four algebraic norm articles.

## The Four Forms

The four forms are the scalar parts of the four general products, one to each pair of slots. Each is written on the coordinates of a pair, with its Gram matrix and its inertia.

### The Plain Form

**The plain form, written $P$.**

$$
P(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2)=Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2),
$$

the scalar part of the general plain bilinear product. It is symmetric, $\mathbb{C}$-bilinear and complex-valued, its Gram matrix on the coefficient basis is the sign matrix $\mathrm E=\operatorname{diag}(1,-1,-1,-1)$, and its realification is of inertia $(4,4)$. It is non-degenerate. Its null set, the set of $\tilde Q$ with $\langle\tilde Q,\tilde Q\rangle=0$, is the complex cone $\sum_\mu\varepsilon_\mu Q_\mu^{2}=0$, of real dimension six, and it is neither the zero-divisor cone nor the null cone. On the anti-Hermitian subspace the form is negative definite, and on the Hermitian subspace positive definite.

### The Quaternionic Form

**The quaternionic form, written $N$.**

$$
N(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2),
$$

the scalar part of the general quaternionic bilinear product: the same form as $\langle\cdot,\cdot\rangle$ read through the quaternion conjugation of the first slot, differing from it by the sign of the vector part alone. It is symmetric, $\mathbb{C}$-bilinear and complex-valued, its Gram matrix is the identity $\mathrm I_4$, and its realification is of inertia $(4,4)$. It is non-degenerate. Its null set is the zero-divisor cone $\mathcal N=\{\langle\tilde Q,\tilde Q\rangle_{\natural}=0\}$, of real dimension six, the null cone.

### The Hermitian Form

**The Hermitian form, written $H$.**

$$
H(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2}),
$$

the scalar part of the general plain sesquilinear product. It is conjugate-symmetric, $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\overline{\langle\tilde Q_2,\tilde Q_1\rangle_{*}}$, sesquilinear in the second slot, and positive definite, $\langle\tilde Q_2,\tilde Q_2\rangle_{*}>0$ for $\tilde Q_2\neq0$; its Gram matrix is $\mathrm I_4$ and its realification is of inertia $(8,0)$. It is non-degenerate, and its null set is the origin alone, so it has no cone.

### The Krein Form

**The Krein form, written $\mathrm{Kr}$.**

$$
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2}),
$$

the scalar part of the general quaternionic sesquilinear product: the same form as $\langle\cdot,\cdot\rangle_{*}$ read through the quaternion conjugation of the first slot, differing from it by the sign of the vector part alone. It is conjugate-symmetric and sesquilinear, its diagonal is real and indefinite, its Gram matrix is the sign matrix $\mathrm E$, and its realification is of inertia $(2,6)$. It is non-degenerate, and its null set is the real cone $\mathcal K$, the null cone of the Krein form. It is indefinite, of mixed inertia on every subspace.

## The Table of the Four Forms

| Full form name | Reduced name | Letter | Bracket | Expression with $\mathrm{Sc}$ | Coordinates | Gram | Inertia over $\mathbb{R}$ | Null set |
|---|---|---|---|---|---|---|---|---|
| The general plain bilinear form | **Plain Form** | $P$ | $\langle\cdot,\cdot\rangle$ | $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | $Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)$ | $\mathrm E$ | $(4,4)$ | the complex cone |
| The general quaternionic bilinear form | **Quaternionic Form** | $N$ | $\langle\cdot,\cdot\rangle_{\natural}$ | $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$ | $Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)$ | $\mathrm I_4$ | $(4,4)$ | $\mathcal N$, the $\natural$-degenerate set, the zero-divisor cone |
| The general plain sesquilinear form | **Hermitian Form** | $H$ | $\langle\cdot,\cdot\rangle_{*}$ | $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | $Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})$ | $\mathrm I_4$ | $(8,0)$ | $\{0\}$ |
| The general quaternionic sesquilinear form | **Krein Form** | $\mathrm{Kr}$ | $\langle\cdot,\cdot\rangle_{\natural*}$ | $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$ | $Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2})$ | $\mathrm E$ | $(2,6)$ | $\mathcal K$ |

The table separates the four by their letter, their bracket and the product under $\mathrm{Sc}$, by the Gram matrix and the inertia of the realification of the form, and by their null set.

## Why the Other Eight Operations Add No New Form

The four forms are the scalar parts of the four general products, and the eight halves of the four product articles add none: a symmetric part keeps the scalar part of its general product and an antisymmetric part loses it.

**Lemma.** For a general product $f$ with parts $f^{\mathrm s}$ and $f^{\mathrm a}$, $\mathrm{Sc}\,f^{\mathrm s}=\mathrm{Sc}\,f$ and $\mathrm{Sc}\,f^{\mathrm a}=0$.

*Proof.* For the two bilinear families the scalar part is symmetric, $\mathrm{Sc}\,f(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}\,f(\tilde Q_2,\tilde Q_1)$, so the half-sum equals $\mathrm{Sc}\,f$ and the half-difference vanishes. For the two sesquilinear families the exchange is the conjugate transpose, and the value it pairs with $f(\tilde Q_1,\tilde Q_2)$ has the same scalar part, $\mathrm{Sc}\,\overline{f(\tilde Q_2,\tilde Q_1)}=\mathrm{Sc}\,f(\tilde Q_1,\tilde Q_2)$; the half-sum therefore keeps the scalar part and the half-difference kills it.

**Proposition.** The twelve operations carry exactly four non-zero forms, each shared by a general product and its symmetric part: $\langle\cdot,\cdot\rangle$ on $\tilde Q_1\tilde Q_2$ and $\tilde Q_1\bullet\tilde Q_2$, $\langle\cdot,\cdot\rangle_{\natural}$ on $\tilde Q_1^{\natural}\tilde Q_2$ and $\tilde Q_1\bullet_{\natural}\tilde Q_2$, $\langle\cdot,\cdot\rangle_{*}$ on $\tilde Q_1\tilde Q_2^{*}$ and $\tilde Q_1\bullet_{*}\tilde Q_2$, and $\langle\cdot,\cdot\rangle_{\natural*}$ on $\tilde Q_1^{\natural}\tilde Q_2^{*}$ and $\tilde Q_1\bullet_{\natural*}\tilde Q_2$; the four antisymmetric operations carry the zero form.

*Proof.* The lemma gives the first clause. The four are distinct: at $\tilde Q_1=\vec e_x$ and $\tilde Q_2=\vec e_x+i\vec e_x$ they take the four different values $-(1+i)$, $1+i$, $1-i$ and $-(1-i)$.

**Remark.** The zero form is not counted as a fifth: the four antisymmetric operations have zero scalar part and their values lie in the vector subspace, so the form they carry is the zero form.

## The Isometry Groups of the Four Forms

A $\mathbb{C}$-linear operator $T$ **preserves** a form when the value at the transformed pair equals the value at the pair, for every pair, and the preserving operators form a group, the **isometry group** of the form. The four forms are separated by their four groups, and the four groups are classical.

**Theorem (the four isometry groups).** The $\mathbb{C}$-linear operators preserving the four forms are, in the coefficient basis,

$$
\begin{array}{l}
\mathrm{Isom}(\langle\cdot,\cdot\rangle)=\{T:T^{\mathsf T}\mathrm E T=\mathrm E\}=O_4(\mathbb{C}),\qquad
\mathrm{Isom}(\langle\cdot,\cdot\rangle_{\natural})=\{T:T^{\mathsf T}T=\mathrm I_4\}=O_4(\mathbb{C}),\\[2pt]
\mathrm{Isom}(\langle\cdot,\cdot\rangle_{*})=\{T:T^{*}T=\mathrm I_4\}=\mathrm{U}(4),\qquad
\mathrm{Isom}(\langle\cdot,\cdot\rangle_{\natural*})=\{T:T^{*}\mathrm E T=\mathrm E\}=\mathrm{U}(1,3).
\end{array}
$$

of real dimensions $12$, $12$, $16$ and $16$.

*Proof.* A form with Gram matrix $G$ is preserved by a $\mathbb{C}$-linear $T$ exactly when $T^{\mathsf T}GT=G$ in the bilinear case and $T^{*}GT=G$ in the Hermitian case, $T^{\mathsf T}$ the transpose and $T^{*}$ the conjugate transpose. With $G=\mathrm I_4$ these are the defining equations of the complex orthogonal group $O_4(\mathbb{C})$ and of the $*$-unitary group $\mathrm{U}(4)$. With $G=\mathrm E$ the sign matrix is congruent to the identity over $\mathbb{C}$, $\mathrm E=(S^{-1})^{\mathsf T}S^{-1}$ for $S=\operatorname{diag}(1,i,i,i)$, so that $T$ preserves $\langle\cdot,\cdot\rangle$ exactly when $S T S^{-1}$ is complex orthogonal. The two bilinear groups are therefore conjugate copies of $O_4(\mathbb{C})$, which is why the same name serves both bilinear forms. The sesquilinear pair is not of this kind: a Hermitian congruence preserves inertia, $\mathrm E$ has inertia $(1,3)$ and $\mathrm I_4$ has $(4,0)$, so no invertible $S$ has $S^{*}\mathrm E S=\mathrm I_4$, and $\mathrm{U}(1,3)$ is not a conjugate of $\mathrm{U}(4)$. It is the indefinite $*$-unitary group of $\mathrm E$, of the same real dimension $16$ but non-compact. The dimensions are the classical ones, $\dim_{\mathbb{R}}O_4(\mathbb{C})=12$ and $\dim_{\mathbb{R}}\mathrm{U}(4)=\dim_{\mathbb{R}}\mathrm{U}(1,3)=16$, and they were recomputed as the dimensions of the four Lie algebras $\{X:X^{\mathsf T}G+GX=0\}$.

**Remark (the two slots read on the groups).** The **second slot** decides whether the group is **orthogonal** or **$*$-unitary**, since it decides whether the form is bilinear or Hermitian; the **first slot** decides **which** orthogonal or $*$-unitary form, the sign matrix $\mathrm E$ against the identity $\mathrm I_4$ — the same division of labour that §*What the Four Forms Separate* reads on the symmetry and the inertia.

**Remark (the quaternion conjugation lies in all four).** The quaternion conjugation is the operator $\mathrm E$ in the coefficient basis, and $\mathrm E$ preserves each of the four forms, since $\mathrm E^{\mathsf T}\mathrm E\,\mathrm E=\mathrm E$ and $\mathrm E^{*}\mathrm E\,\mathrm E=\mathrm E$ with $\mathrm E^{2}=\mathrm I_4$; the fundamental symmetry of the algebra therefore sits in all four groups of the theorem.

## The Two Slots

**The mechanism.** A form is obtained from a product by reading the first factor either as it stands or through the quaternion conjugation ${}^{\natural}$, and the second factor either as it stands or through the star ${}^{*}$; nothing else varies. The four forms are therefore indexed by a two-by-two grid, and the grid is the whole of the subject. The mechanism and the laws are shared with the four product articles.

**What each slot decides.**

- The **second slot** decides whether the form is a **composition** or a **pairing**. Read without the star the form is bilinear and symmetric and can be iterated; read with the star it is sesquilinear and conjugate-symmetric and can only be evaluated. It is the slot that separates the two bilinear forms from the two sesquilinear ones.
- The **first slot** decides the **Gram matrix** and the **inertia**, and through them **definiteness**. Read as it stands the form is $\langle\cdot,\cdot\rangle$ or $\langle\cdot,\cdot\rangle_{*}$; read through the quaternion conjugation it is $\langle\cdot,\cdot\rangle_{\natural}$ or $\langle\cdot,\cdot\rangle_{\natural*}$. Since the quaternion conjugation multiplies the vector part by $-1$, the first slot toggles the coefficient $\varepsilon$ of the vector part and so turns the sign matrix $\mathrm E$ into the identity $\mathrm I_4$.

## What the Four Forms Separate

**Proposition (no two of the four agree).** No two of the four forms are equal as functions of two elements.

*Proof.* On $\tilde Q_1=\vec e_x$, $\tilde Q_2=\vec e_x+i\vec e_x$ the four values are $-(1+i)$, $1+i$, $1-i$ and $-(1-i)$, four different complex numbers, as in the proposition of §*Why the Other Eight Operations Add No New Form*.

**The second slot gives the symmetry, the first slot the inertia.** The four forms fall into two pairs by symmetry, $\{\langle\cdot,\cdot\rangle,\langle\cdot,\cdot\rangle_{\natural}\}$ bilinear and $\{\langle\cdot,\cdot\rangle_{*},\langle\cdot,\cdot\rangle_{\natural*}\}$ sesquilinear, and into two other pairs by Gram matrix, $\{\langle\cdot,\cdot\rangle,\langle\cdot,\cdot\rangle_{\natural*}\}$ of Gram $\mathrm E$ and $\{\langle\cdot,\cdot\rangle_{*},\langle\cdot,\cdot\rangle_{\natural}\}$ of Gram $\mathrm I_4$. The two divisions are independent, and their product is the four: each form is the intersection of one symmetry with one Gram matrix, which is the two-by-two grid of the two slots.

**The four collapse to two on real elements.** For real $\tilde Q_1,\tilde Q_2$ the coefficientwise conjugation is the identity, so $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\langle\tilde Q_1,\tilde Q_2\rangle$ and $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}$. On the real part of the space the four forms are the two, and only the two slots together, not the complex structure, separate them.

**The null sets are four.** The null set of $\langle\cdot,\cdot\rangle$ is the complex cone, that of $\langle\cdot,\cdot\rangle_{\natural}$ the zero-divisor cone $\mathcal N$ — the null cone —, that of $\langle\cdot,\cdot\rangle_{*}$ the origin alone, and that of $\langle\cdot,\cdot\rangle_{\natural*}$ the real cone $\mathcal K$. Three of the four are cones: the complex cone and the zero-divisor cone, of real dimension six, and the Krein cone, of real dimension seven. The two of dimension six do not agree, so the complex cone of $\langle\cdot,\cdot\rangle$ is not the null cone of $\langle\cdot,\cdot\rangle_{\natural}$; the fourth null set is the origin, so the Hermitian form is definite and has no cone.

## Summary

The twelve products of the four product articles carry four forms and no more: the symmetrisation of a family keeps the scalar part and the antisymmetrisation kills it, so the eight operations of the four $\mathrm G/\mathrm S$ rows carry the four forms two by two and the four antisymmetric operations carry the zero form. The four forms are the scalar parts of the four general products, written with the one bracket whose subscript records the pair and named the general plain bilinear, the general quaternionic bilinear, the general plain sesquilinear — the Hermitian —, and the general quaternionic sesquilinear — the Krein — form. They carry the letters $P$, $N$, $H$ and $\mathrm{Kr}$.

The second slot of the general product decides the symmetry, bilinear or sesquilinear; the first slot decides the Gram matrix, the identity or the sign matrix, and so the inertia of the form. The four are indexed by the two-by-two grid of the two slots.

The same two slots read on the groups that preserve the four forms: the second slot decides whether the group is orthogonal or $*$-unitary, the first slot which orthogonal or $*$-unitary form, so that the four groups are $O_4(\mathbb{C})$, $O_4(\mathbb{C})$, $\mathrm{U}(4)$ and $\mathrm{U}(1,3)$, of real dimensions $12$, $12$, $16$ and $16$, and the quaternion conjugation lies in all four. The hyperbolic basis of the plain product, which belongs to the algebra and its vector space rather than to the forms, is *The Plain Bilinear Product*, §*The Hyperbolic Basis of the Plain Product*.

The four forms are read at their two equal arguments in the four algebraic norm articles: *The Algebraic Norm of the Plain Bilinear Product*, *The Algebraic Norm of the Quaternionic Bilinear Product*, *The Algebraic Norm of the Plain Sesquilinear Product* and *The Algebraic Norm of the Quaternionic Sesquilinear Product*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\langle\tilde Q_1,\tilde Q_2\rangle$ | the general plain bilinear form, $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, symmetric, Gram $\mathrm E$ |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$, symmetric, Gram $\mathrm I_4$ |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{*}$ | the general plain sesquilinear form, the Hermitian form, $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, Gram $\mathrm I_4$ |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}$ | the general quaternionic sesquilinear form, the Krein form, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$, Gram $\mathrm E$ |
| $(\mathrm{id},\mathrm{id})$, $({}^{\natural},\mathrm{id})$, $(\mathrm{id},{}^{*})$, $({}^{\natural},{}^{*})$ | the four pairs, the subscript of each bracket |
| $\varepsilon=(1,-1,-1,-1)$ | the sign vector of the quaternion conjugation, which the first slot applies |
| $\mathrm E=\operatorname{diag}(1,-1,-1,-1)$ | the Gram matrix of $\langle\cdot,\cdot\rangle$ and of $\langle\cdot,\cdot\rangle_{\natural*}$; $\mathrm I_4$ is the Gram matrix of $\langle\cdot,\cdot\rangle_{*}$ and of $\langle\cdot,\cdot\rangle_{\natural}$ |
| $(4,4)$, $(4,4)$, $(8,0)$, $(2,6)$ | the inertias of the realifications of $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{*}$, $\langle\cdot,\cdot\rangle_{\natural*}$ |
| $O_4(\mathbb{C})$, $O_4(\mathbb{C})$, $\mathrm{U}(4)$, $\mathrm{U}(1,3)$ | the groups preserving the four forms, of real dimensions $12$, $12$, $16$, $16$ |
| the complex cone, $\mathcal N$, $\mathcal K$ | the null sets of $\langle\cdot,\cdot\rangle$, of $\langle\cdot,\cdot\rangle_{\natural}$ and of $\langle\cdot,\cdot\rangle_{\natural*}$; that of $\langle\cdot,\cdot\rangle_{*}$ is the origin |
| $P$, $N$, $H$, $\mathrm{Kr}$ | the letters of the plain, the quaternionic, the Hermitian and the Krein form |
| $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}\bigl(K_1(\tilde Q_1)K_2(\tilde Q_2)\bigr)$ | the one expression of the four forms; $K_1$ is the identity or ${}^{\natural}$, $K_2$ the identity or ${}^{*}$ |

## Further Reading

- [The Four Conjugations](the-four-conjugations.html), for the four conjugations that index the four forms and the group they form.
- [The Algebraic Norm of the Plain Bilinear Product](the-algebraic-norm-of-the-plain-bilinear-product.html), [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html), [The Algebraic Norm of the Plain Sesquilinear Product](the-algebraic-norm-of-the-plain-sesquilinear-product.html) and [The Algebraic Norm of the Quaternionic Sesquilinear Product](the-algebraic-norm-of-the-quaternionic-sesquilinear-product.html), for the four algebraic norms that are the diagonals of the four forms.
- [Bilinear Forms](bilinear-forms.html), [Quadratic Forms and Polarisation](quadratic-forms-and-polarisation.html), [Hermitian Forms and Unitary Geometry](hermitian-forms-and-unitary-geometry.html) and [Matrix Groups and Classical Groups](matrix-groups-and-classical-groups.html), for the general theory of a bilinear or sesquilinear form, its Gram matrix and the classical group that preserves it.
- [Introduction to the Mathematical Corpus](introduction-to-the-mathematical-corpus.html), for the definition of a form on an operation.
