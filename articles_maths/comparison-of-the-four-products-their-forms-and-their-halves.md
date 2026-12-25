# __Comparison of the Four Products, Their Forms and Their Halves__

## Introduction

The complex four-dimensional space carries four **general products**, one for each choice of conjugation in the two slots. Each product determines two halves, its symmetric part and its antisymmetric part, and each has a **form**, the scalar part of its value. This article compares the four products, the four forms and the two halves. It sets the four products in columns in the fixed order of the four product articles — the plain bilinear, the quaternionic bilinear, the plain sesquilinear and the quaternionic sesquilinear product — and reads the comparison on the three levels in turn: the products, the four symmetrisations and four brackets, and the four forms.

The general product $\mathrm{Product}(\tilde Q_1,\tilde Q_2)$, the scalar–vector decomposition of its value, the definition of the form as its scalar part and the two projections onto the symmetric and antisymmetric halves are *Introduction to the Products, Their Forms and Their Halves*. The four products, their rules on the basis, their tables and their laws are the four product articles *The Plain Bilinear Product*, *The Quaternionic Bilinear Product*, *The Plain Sesquilinear Product* and *The Quaternionic Sesquilinear Product*. The four forms and their comparison are the subject of this article; the four algebraic norms, the diagonals of the forms, are *The Table of the Four Algebraic Norms* and the four norm articles. The names, brackets and letters are fixed in *Product and Form Conventions*.

**The results.** The plain product is the only associative product of the four, the only one with a two-sided unit and the only one whose two halves satisfy their named identities. The insertion of a conjugation in one slot destroys associativity and restricts or removes the unit; the two conjugations together keep neither unit. The four symmetrisations split into two central ones, of image of complex dimension $1$, and two non-central ones, of image of complex dimension $4$; only the plain symmetrisation satisfies the Jordan identity. The four brackets all agree with the plain cross product on the real vector subspace up to sign; only the plain bracket satisfies the Jacobi identity. The four forms are the plain form $P$, the quaternionic form $N$, the Hermitian form $H$ and the Krein form $\mathrm{Kr}$; the second slot decides whether the form is bilinear or sesquilinear, the first slot decides its Gram matrix, and the four isometry groups are $O_4(\mathbb{C})$, $O_4(\mathbb{C})$, $\mathrm{U}(4)$ and $\mathrm{U}(1,3)$. The symmetrisation keeps the form of the product and the antisymmetrisation kills it, so the twelve products carry exactly four non-zero forms.

## Notational Conventions

$\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is the biquaternion algebra, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $e_t=1$, $\vec e_k^{2}=-e_t$, and central scalar imaginary $i$, $i^{2}=-1$. A general element is $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu\in\mathbb{C}$ and $\mu\in\{t,x,y,z\}$. In the centre–vector split it is $\tilde Q=c+v$, with $c=Q_te_t$ in the centre $\mathbb{B}_C$ and $v=\sum_{k=1}^{3}Q_k\vec e_k$ in the vector subspace $\mathbb{B}_V$. The algebra is identified with $\mathbb{C}^{4}$ by $\tilde Q\mapsto(Q_t,Q_x,Q_y,Q_z)$.

**The three conjugations.** The scalar part is $\mathrm{Sc}$, taking the coefficient of $e_t$. The coefficientwise conjugation is $\bar{\cdot}$. The quaternion conjugation is ${}^{\natural}$, with $Q^{\natural}_\nu=\varepsilon_\nu Q_\nu$ and $\varepsilon=(1,-1,-1,-1)$. The Hermitian conjugation is ${}^{*}=\bar{\cdot}\circ{}^{\natural}$, so $Q^{*}_{\nu}=\varepsilon_\nu\overline{Q_\nu}$. Both ${}^{\natural}$ and ${}^{*}$ are involutions, and ${}^{\natural}$ is an algebra automorphism.

**The vector calculus.** The vector parts carry the complex bilinear dot product $(\vec Q_1,\vec Q_2)=\sum_k Q_{1k}Q_{2k}$ and the cross product $\vec Q_1\times\vec Q_2$, both complex bilinear, so that

$$
\vec Q_1\vec Q_2=-(\vec Q_1,\vec Q_2)+\vec Q_1\times\vec Q_2 .
$$

**The four products and their halves.** The four general products are $\tilde Q_1\tilde Q_2$, $\tilde Q_1^{\natural}\tilde Q_2$, $\tilde Q_1\tilde Q_2^{*}$ and $\tilde Q_1^{\natural}\tilde Q_2^{*}$, in the fixed order throughout. Their symmetric parts are written with the full dot and their antisymmetric parts with the wedge, with the subscript recording the conjugations of the slots: $\tilde Q_1\bullet_{\natural}\tilde Q_2$, $\tilde Q_1\bullet_{*}\tilde Q_2$, $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ and $\tilde Q_1\wedge_{\natural}\tilde Q_2$, $\tilde Q_1\wedge_{*}\tilde Q_2$, $\tilde Q_1\wedge_{\natural*}\tilde Q_2$, the plain family carrying no subscript. The symbols are those of *Product and Form Conventions*.

**The four brackets and the four letters.** The four forms are $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural*}$, the last two being the Hermitian and the Krein form. Their names, brackets and pairs are the convention of *Algebra and Element Conventions*. Their letters are $P$ for the plain, $N$ for the quaternionic, $H$ for the Hermitian and $\mathrm{Kr}$ for the Krein. The rule is one line: a form is a product read on its scalar part with one conjugation per slot, $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}\bigl(K_1(\tilde Q_1)K_2(\tilde Q_2)\bigr)$ with $K_1$ the identity or ${}^{\natural}$ and $K_2$ the identity or ${}^{*}$. The four choices of the pair $(K_1,K_2)$ are the four forms.

**The plain form is written $P$ and not $B$.** The letter $B$ is already the complex modulus of the vector part, $B^{2}=\sum_k Q_k^{2}$, and $B(\tilde Q)$ is the right annihilator $\ker R_{\tilde Q}$ of the plain product.

**Bilinear and sesquilinear.** A form is $\mathbb{C}$-**bilinear** when a scalar pulls out of its second slot, and **sesquilinear** when the scalar pulls out conjugated. The distinction is decided by the star in the second slot and by nothing else.

## The Four Products

The following table compares the four general products. The columns are the four products in the fixed order; every entry restates a result of the four product articles and of *Introduction to the Products, Their Forms and Their Halves*.

| | $\tilde Q_1\tilde Q_2$ | $\tilde Q_1^{\natural}\tilde Q_2$ | $\tilde Q_1\tilde Q_2^{*}$ | $\tilde Q_1^{\natural}\tilde Q_2^{*}$ |
|---|---|---|---|---|
| class | $\mathbb{C}$-bilinear | $\mathbb{C}$-bilinear | sesquilinear | sesquilinear |
| decorations | none | first slot | second slot | both slots |
| associative | yes | no | no | no |
| unit | $e_t$, both sides | $e_t$, left | $e_t$, right | none |
| image | $\mathbb{B}$ | $\mathbb{B}$ | $\mathbb{B}$ | $\mathbb{B}$ |
| image of the symmetric half, complex dimension | $4$ | $1$ | $1$ | $4$ |
| diagonal image | $\mathbb{B}$ | $\mathbb{C}e_t$ | the Hermitian subspace | $\mathbb{B}$ |
| trace form | $P$, rank $4$ | $N$, rank $4$ | $H$, rank $4$ | $\mathrm{Kr}$, rank $4$ |
| isotropic elements | many | many | none | many |
| $\tau(s,a)=0$ for all arguments | no | yes | yes | no |
| single-pair split | holds | holds | holds | fails |
| Jacobi defect of the bracket | $0$ | $3$ | $3$ | $3$ |
| Jordan defect of the symmetrisation | $0$ | $1$ | $1$ | $4$ |

**Remark (the plain column).** The plain product is the only column with yes in the associativity row, the only column with a two-sided unit, and the only column whose two defects vanish. These three facts are one: associativity. The three other columns read the same multiplication through a conjugation in one or both slots; each insertion destroys associativity, restricts or removes the unit, and leaves a defect in one of the two identities of the halves.

**Remark (the rows of the forms and the halves).** The trace form is the scalar part of the product read as a form, defined in §*The Form of an Operation* and compared in §*The Four Forms*. The rows $\tau(s,a)=0$ and single-pair split record the vanishing of the cross term between the two halves: the four-argument vanishing $\tau\bigl(s(x,y),a(z,w)\bigr)=0$ for all arguments and the single-pair vanishing $\mathrm{Sc}\bigl(s(x,y)\,a(x,y)\bigr)=0$ for all $x,y$. They are read in *The Plain Bilinear Product*, §*The Trace Form and the Halves*.

**Remark (the two slots read on the products).** The first slot decides whether the right unit survives: a decoration ${}^{\natural}$ there destroys it. The second slot decides whether the left unit survives: a decoration ${}^{*}$ there destroys it. A product with both decorations therefore has neither unit, and the plain product, with none, has both. The four unit patterns are the four corners of the two-slot grid.

## The Four Symmetrisations

The four symmetric halves are compared in the next table. The plain column is $\tilde Q_1\bullet\tilde Q_2=\tfrac12(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1)$; the other columns are the symmetrisations of the corresponding products.

| | $\tilde Q_1\bullet\tilde Q_2$ | $\tilde Q_1\bullet_{\natural}\tilde Q_2$ | $\tilde Q_1\bullet_{*}\tilde Q_2$ | $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ |
|---|---|---|---|---|
| image, complex dimension | $4$ | $1$ | $1$ | $4$ |
| unit | $e_t$ | none | none | none |
| commutative | yes | yes | no, conjugate | no, conjugate |
| Jordan identity | yes | no | no | no |
| Jordan defect | $0$ | $1$ | $1$ | $4$ |
| idempotents | $\tilde Q_{\mathrm{id}}$ of rank one | $0,e_t$ | $0,e_t$ | $\tilde Q_{\mathrm{id}}$ of rank one |
| cone of squares in $\mathbb{B}_{\Psi}$ | $t\geq\lvert\vec s\rvert$ | $\mathbb{R}e_t$ | $\mathbb{R}_{\geq0}e_t$ | $\mathbb{R}e_t$ |
| spectrum of $L(e_t)$ | $1,1,1,1$ | $1,0,0,0$ | $1,0,0,0$ | $1,-1,-1,-1$ |

**Remark (the column that is a Jordan algebra).** The plain symmetrisation is the only column that is a Jordan algebra in the sense of the identity. It is also the only one with a two-sided unit, the only one with a proper cone of squares that is not a ray, and the only one whose Jordan eigenspace decomposition has three pieces. The three facts are one: the algebra is the symmetrisation of an associative algebra, and the whole of the classical theory of formally real Jordan algebras applies to it and to none of its three companions.

**Remark (the identity is not the whole structure).** The identity is an algebraic condition, and it fixes neither a norm nor an order nor a cone. The three are supplied, for this column and for no other, by the algebra $H_2(\mathbb{C})$ of Hermitian $2\times2$ complex matrices, which this column is, and by the spin factor $JSpin_3$ under the isomorphism $H_2(D)\cong JSpin_{1+\dim_{\mathbb{R}}D}$ of *Spin Factors and the Clifford Envelope with Inner Conjugation*: the order unit is $e_t$, the order-unit norm is $\lvert t\rvert+\lvert\vec s\rvert$, the cone of squares is the Lorentz cone $t\geq\lvert\vec s\rvert$, and the pure states are the rank-one idempotents $\tfrac12(e_t+i\vec u)$ with $\lvert\vec u\rvert=1$. That reading is *The Biquaternion Algebra as a JB-Algebra*, and it is available here alone, because a JB-algebra is in particular a Jordan algebra.

**Remark (the two pairs).** The columns fall into two pairs by the dimension of the image of the symmetrisation: the plain and quaternionic sesquilinear columns have image of complex dimension $4$, and the quaternionic bilinear and plain sesquilinear columns have image of complex dimension $1$. The first pair has the larger image and the second pair the smaller; the discriminator is the dimension of the image, not the class of the product.

## The Four Brackets

The four antisymmetric halves are compared in the next table. The plain column is $\tilde Q_1\wedge\tilde Q_2=\tfrac12(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1)$; the other columns are the antisymmetrisations of the corresponding products. The value on $\mathbb{B}_V$ is read for $\vec X,\vec Y\in\mathbb{B}_V$.

| | $\tilde Q_1\wedge\tilde Q_2$ | $\tilde Q_1\wedge_{\natural}\tilde Q_2$ | $\tilde Q_1\wedge_{*}\tilde Q_2$ | $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ |
|---|---|---|---|---|
| value on $\mathbb{B}_V$ | $\vec X\times\vec Y$ | $-\vec X\times\vec Y$ | $-\vec X\times\vec Y$ | $\vec X\times\overline{\vec Y}$ |
| mixed part | none | $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1$ | $-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1$ | none |
| Jacobi | holds | fails, defect $3$ | fails, defect $3$ | fails, defect $3$ |
| centre | $\mathbb{C}e_t$ | $0$ | $0$ | $\mathbb{C}e_t$ |
| Killing form | $\operatorname{diag}(0,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(3,-2,-2,-2)$ | $\operatorname{diag}(0,-2,-2,-2)$ |
| invariant form | yes | no | no | no |
| $\exp(\operatorname{ad})$ automorphism | yes | no | no | no |

**Remark (the column that is a Lie algebra).** The plain bracket is the only column of the batch that is a Lie algebra, the only one with an invariant trace form, and the only one whose exponential is an automorphism. The three properties are one property, and it is the property of being a commutator in an associative algebra. The three other columns agree with this one on the real vector subspace, up to sign; the two with a mixed part fail there as well, and the quaternionic sesquilinear bracket fails with the complex cross product off the real subspace.

## The Form of an Operation

**Definition (the form of an operation).** Let $f$ be an operation on $\mathbb{B}$. Its **scalar part** is the function that sends a pair to $\mathrm{Sc}\,f(\tilde Q_1,\tilde Q_2)$, and that function is the **form of the operation $f$**. It is bilinear when the second slot of $f$ is read without the star, sesquilinear when it is read with the star. In both cases the value lies in $\mathbb{C}$, the conjugation of the second slot entering the value; a sesquilinear form is conjugate-symmetric, its value at the reversed pair being the complex conjugate. For an operation whose scalar part vanishes identically the form is the zero form.

The definition is the one of *Introduction to the Mathematical Corpus*: the form is the degree-two object attached to a product, and it is a function of two elements. The four forms of the biquaternion algebra are then the four functions of the introduction, $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural*}$, read on the third column of the table of the twelve in *Product and Form Conventions*. The diagonal of each form is treated in the four algebraic norm articles.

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
| The general quaternionic bilinear form | **Quaternionic Form** | $N$ | $\langle\cdot,\cdot\rangle_{\natural}$ | $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$ | $Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)$ | $\mathrm I_4$ | $(4,4)$ | $\mathcal N$, the non-invertible set, the zero-divisor cone |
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

## Matrix Readings

**The four forms are half-traces and quarter-traces.** With $A=\mathsf M_2(\tilde Q)$ the Pauli block, $L(\tilde Q)=\mathrm I_2\otimes A$ and $L_{\mathrm{axf}}(\tilde Q)$ the axis-free left matrix,
$$
P=\tfrac12\operatorname{tr}(A_1A_2),\qquad N=\tfrac12\operatorname{tr}(A_1^{\natural}A_2),\qquad
H=\tfrac12\operatorname{tr}(A_1A_2^{\dagger}),\qquad \mathrm{Kr}=\tfrac12\operatorname{tr}(A_1^{\natural}A_2^{\dagger}),
$$
and the same four words with $\tfrac14\operatorname{tr}$ in the two $4\times4$ frames, $L_1L_2$, $L_1^{\mathsf T}L_2$, $L_1L_2^{\dagger}$, $L_1^{\mathsf T}L_2^{\dagger}$. The factor is the reciprocal of the dimension of the carrier of the left action, $2$ for the plane and $4$ for the algebra.

**The twelve products in the axis-free frame.** Each row is one product, its word, and its trace.

| Product | Word | Trace |
|---|---|---|
| $\tilde Q_1\tilde Q_2$ | $L_1L_2$ | $4P$ |
| $\tilde Q_1^{\natural}\tilde Q_2$ | $L_1^{\mathsf T}L_2$ | $4N$ |
| $\tilde Q_1\tilde Q_2^{*}$ | $L_1L_2^{\dagger}$ | $4H$ |
| $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | $L_1^{\mathsf T}L_2^{\dagger}$ | $4\mathrm{Kr}$ |
| $\tilde Q_1\bullet\tilde Q_2$ | $\tfrac12(L_1L_2+L_2L_1)$ | $4P$ |
| $\tilde Q_1\bullet_{\natural}\tilde Q_2$ | $\tfrac12(L_1^{\mathsf T}L_2+L_2^{\mathsf T}L_1)=N\mathrm I_4$ | $4N$ |
| $\tilde Q_1\bullet_*\tilde Q_2$ | $\tfrac12(L_1L_2^{\dagger}+L_2^{c}L_1^{\mathsf T})$ | $4H$ |
| $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ | $\tfrac12(L_1^{\mathsf T}L_2^{\dagger}+(L_2^{c})^{\mathsf T}L_1^{\mathsf T})$ | $4\mathrm{Kr}$ |
| $\tilde Q_1\wedge\tilde Q_2$ | $\tfrac12(L_1L_2-L_2L_1)$ | $0$ |
| $\tilde Q_1\wedge_{\natural}\tilde Q_2$ | $\tfrac12(L_1^{\mathsf T}L_2-L_2^{\mathsf T}L_1)$ | $0$ |
| $\tilde Q_1\wedge_*\tilde Q_2$ | $\tfrac12(L_1L_2^{\dagger}-L_2^{c}L_1^{\mathsf T})$ | $0$ |
| $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ | $\tfrac12(L_1^{\mathsf T}L_2^{\dagger}-(L_2^{c})^{\mathsf T}L_1^{\mathsf T})$ | $0$ |

Here $L^{c}=L_{\mathrm{axf}}(\bar{\tilde Q})$, the entrywise conjugate of $L$ in the axis-free frame, and $L^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural})$.

**The other two frames.** In the Pauli frames the same twelve words carry $L_1L_2$, $L_1^{\natural}L_2$, $L_1L_2^{\dagger}$, $L_1^{\natural}L_2^{\dagger}$ at the $4\times4$ size (with $L^{\natural}=\mathrm I_2\otimes\operatorname{adj}A$) and $A_1A_2$, $A_1^{\natural}A_2$, $A_1A_2^{\dagger}$, $A_1^{\natural}A_2^{\dagger}$ at the element size, with the coefficient conjugation the congruence $\sigma_2\overline{A}\sigma_2$; the traces halve at the element size and are $4P$, $4N$, $4H$, $4\mathrm{Kr}$ at the $4\times4$ size. The symmetric quaternionic row is the only scalar matrix in every frame.

**The four Gram matrices.** In the axis-free frame, on the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$,
$$
[P]_{\mu\nu}=\varepsilon_\mu\delta_{\mu\nu},\qquad [N]_{\mu\nu}=\delta_{\mu\nu},\qquad
[H]_{\mu\nu}=\delta_{\mu\nu},\qquad [\mathrm{Kr}]_{\mu\nu}=\varepsilon_\mu\delta_{\mu\nu},
$$
with $\varepsilon_t=1$, $\varepsilon_x=\varepsilon_y=\varepsilon_z=-1$: the sign matrix $\mathrm E$ for $P$ and $\mathrm{Kr}$, the identity for $N$ and $H$.

**On the plane $S_+$.** In the basis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ of the Pauli frame,
$$
[P]_{S_+}=\begin{pmatrix}\tfrac12&0\\0&0\end{pmatrix},\qquad
[N]_{S_+}=\begin{pmatrix}0&0\\0&0\end{pmatrix},\qquad
[H]_{S_+}=\begin{pmatrix}\tfrac12&0\\0&\tfrac12\end{pmatrix},\qquad
[\mathrm{Kr}]_{S_+}=\begin{pmatrix}0&0\\0&-\tfrac12\end{pmatrix}.
$$
Three of the four restrictions degenerate: the plain form vanishes on $\vec\Pi_{\mathrm{nil},-+}$, the quaternionic on both frame vectors, the Krein on $\tilde\Pi_{\mathrm{id},++}$; only $H$ is non-degenerate on the plane, with Gram matrix $\tfrac12\mathrm I_2$, the Hilbert–Schmidt product of the blocks divided by two.

**The trace sees the symmetric part only.** For each of the four products the antisymmetric word is traceless and the symmetric word carries the trace:
$$
\operatorname{tr}\mathsf M_2 f^{\mathrm{a}}(\tilde Q_1,\tilde Q_2)=0,\qquad
\operatorname{tr}\mathsf M_2 f^{\mathrm{s}}(\tilde Q_1,\tilde Q_2)=\operatorname{tr}\mathsf M_2 f(\tilde Q_1,\tilde Q_2),
$$
and the same in the two $4\times4$ frames. The four upper rows of the table repeat the four forms and the four lower rows carry none of them.

## The Four Products on the Remarkable Subspaces

Every subspace is a fixed or anti-fixed space of one of the four conjugations of *The Four Conjugations*, and the two conjugations ${}^{\natural}$ and ${}^{*}$ preserve every subspace of the list. This one observation settles the value set of the four products before any coordinate is written.

### The common value set

**Proposition.** For each remarkable subspace $U$ the real span of $f(\tilde Q_1,\tilde Q_2)$, as $\tilde Q_1$ and $\tilde Q_2$ run over $U$, is the same for the four general products $f$.

*Proof.* Since ${}^{\natural}U=U$ and ${}^{*}U=U$ for every subspace of the list,

$$
f_{\natural}(U,U)=U^{\natural}U=U\cdot U=f_{\mathrm{pl}}(U,U),\qquad
f_{\mathrm{pl}*}(U,U)=UU^{*}=U\cdot U,\qquad
f_{\natural*}(U,U)=U^{\natural}U^{*}=U\cdot U,
$$

so the four products take the same set of values on $U\times U$, and their common span is the span of the general plain bilinear product. The common spans are the subspace itself for the centre and for the quaternion subspace, the whole algebra for the vector subspace, the quaternion subspace for the anti-quaternion subspace, and $\mathbb{R}e_t\oplus\mathbb{B}_{V}$ for the two Hermitian subspaces.

| subspace | common span of the four products | $\dim_{\mathbb{R}}$ |
|---|---|---|
| $\mathbb{B}_{C}$ | $\mathbb{B}_{C}=A_1\oplus A_2$ | $2$ |
| $\mathbb{B}_{V}$ | $\mathbb{B}$ | $8$ |
| $\mathbb{B}_{H}$ | $\mathbb{B}_{H}=A_1\oplus B_1$ | $4$ |
| $\mathbb{B}_{iH}$ | $\mathbb{B}_{H}$ | $4$ |
| $\mathbb{B}_{\Psi}$ | $A_1\oplus B_1\oplus B_2$ | $7$ |
| $\mathbb{B}_{\Phi}$ | $A_1\oplus B_1\oplus B_2$ | $7$ |

The table is the first statement of the article: **the four products differ in the structure they leave on the value, not in the value set itself**. The product keeps a subspace inside itself for exactly two of the remarkable subspaces, the centre and the quaternion subspace, and for all four products at once. The vector, anti-quaternion, Hermitian and anti-Hermitian subspaces are closed under none of the four.

### The product, the symmetrisation and the bracket

For a product $f$ the two halves are

$$
\tilde Q_1\bullet_{f}\tilde Q_2=\tfrac12\bigl(f(\tilde Q_1,\tilde Q_2)+f(\tilde Q_2,\tilde Q_1)\bigr),\qquad
[\tilde Q_1,\tilde Q_2]_{f}=f(\tilde Q_1,\tilde Q_2)-f(\tilde Q_2,\tilde Q_1),
$$

so that $f=\bullet_{f}+\tfrac12[\cdot,\cdot]_{f}$. A subspace $U$ is a **Jordan algebra** for $f^{+}$ when the symmetrisation stays in $U$ and the Jordan identity holds there, and a **Lie algebra** for $f^{-}$ when the bracket stays in $U$ and the Jacobi identity holds there. The commutator of an associative product always satisfies Jacobi, so for the general plain bilinear product closure decides the Lie case; for the other three products Jacobi must be tested, and on the whole algebra it fails. The symmetrisation of the general plain bilinear product inherits the Jordan identity from the associative algebra, so closure decides the Jordan case for that product alone.

The result of the three tests, subspace by subspace, is this.

| subspace | closed under the product | Jordan algebra for | Lie algebra for |
|---|---|---|---|
| $\mathbb{B}_{C}$ | all four | general plain bilinear, general quaternionic bilinear | all four |
| $\mathbb{B}_{V}$ | none | none | general plain bilinear, general quaternionic bilinear |
| $\mathbb{B}_{H}$ | all four | general plain bilinear | general plain bilinear, general quaternionic sesquilinear |
| $\mathbb{B}_{iH}$ | none | none | none |
| $\mathbb{B}_{\Psi}$ | none | general plain bilinear, general plain sesquilinear | none |
| $\mathbb{B}_{\Phi}$ | none | none | general plain bilinear, general plain sesquilinear |

The table is the answer; the six sections that follow carry the formulas and the witnesses. Three features of it are worth naming now. The **centre** is the only subspace that is a Lie algebra for all four products. The **quaternion subspace** is the only four-dimensional subspace that is at once closed under the product, a Jordan algebra and a Lie algebra. The **Hermitian and anti-Hermitian subspaces** divide the two halves of the product between them: the symmetrisation survives on $\mathbb{B}_{\Psi}$ and the bracket on $\mathbb{B}_{\Phi}$, and neither survives on the other.


## The Four Forms on the Remarkable Subspaces

### The restriction of a form

**Proposition (what the restriction inherits).** Let $U$ be one of the remarkable subspaces and $\digamma_{\mathrm{map}}$ one of the four forms. The restriction $\digamma_{\mathrm{map}}|_U$ is a form on the real vector space $U$ that inherits

- the **plain symmetry** $\digamma_{\mathrm{map}}(\tilde Q_1,\tilde Q_2)=\digamma_{\mathrm{map}}(\tilde Q_2,\tilde Q_1)$ for the two bilinear forms, and the **conjugate symmetry** $\digamma_{\mathrm{map}}(\tilde Q_1,\tilde Q_2)=\overline{\digamma_{\mathrm{map}}(\tilde Q_2,\tilde Q_1)}$ for the two sesquilinear forms;
- the **real scalar laws** $\digamma_{\mathrm{map}}(\lambda\tilde Q_1,\tilde Q_2)=\digamma_{\mathrm{map}}(\tilde Q_1,\lambda\tilde Q_2)=\lambda\digamma_{\mathrm{map}}(\tilde Q_1,\tilde Q_2)$ for $\lambda\in\mathbb{R}$, the conjugate-linear second slot of the two sesquilinear forms being available for complex scalars only on the two complex subspaces;
- the **real–imaginary split** $\digamma_{\mathrm{map}}=g+i\sigma$, with $g$ a real symmetric bilinear form and $\sigma$ a real bilinear form that is symmetric for the two bilinear forms and alternating for the two sesquilinear forms;
- the **non-degeneracy**: all twenty-four restrictions, four forms on six subspaces, are non-degenerate.

*Proof.* Symmetry and conjugate symmetry are inherited because the two arguments are confined to $U$ and the ambient identity involves nothing outside it. The scalar laws are the ambient ones read on real multiples. For the split, $g=\tfrac12(\digamma_{\mathrm{map}}+\bar\digamma_{\mathrm{map}})$ and $\sigma=\tfrac{1}{2i}(\digamma_{\mathrm{map}}-\bar\digamma_{\mathrm{map}})$ with $\bar\digamma_{\mathrm{map}}(\tilde Q_1,\tilde Q_2)=\overline{\digamma_{\mathrm{map}}(\tilde Q_1,\tilde Q_2)}$. For the two bilinear forms, whose $\digamma_{\mathrm{map}}$ is symmetric, $\bar\digamma_{\mathrm{map}}$ is symmetric and so is $\sigma$. For the two sesquilinear forms, whose $\digamma_{\mathrm{map}}$ is conjugate-symmetric, $\bar\digamma_{\mathrm{map}}(\tilde Q_1,\tilde Q_2)=\digamma_{\mathrm{map}}(\tilde Q_2,\tilde Q_1)$, so $\sigma=\tfrac{1}{2i}\bigl(\digamma_{\mathrm{map}}(\tilde Q_1,\tilde Q_2)-\digamma_{\mathrm{map}}(\tilde Q_2,\tilde Q_1)\bigr)$ is alternating. Non-degeneracy is read on the Gram matrices: the test is that the $2d\times d$ real matrix $[\operatorname{Re}G;\operatorname{Im}G]$ of the Gram matrix $G$ has rank $d$, and on the twenty-four it does.

**Remark (what the algebraic norm does and does not give).** For the two bilinear forms the algebraic norm determines the form, by the polarisation identity

$$
\langle\tilde Q_1,\tilde Q_2\rangle=\tfrac12\bigl(\langle\tilde Q_1+\tilde Q_2\rangle-\langle\tilde Q_1\rangle-\langle\tilde Q_2\rangle\bigr),
$$

and with it the rank. For the two sesquilinear forms the algebraic norm is real and gives only the **real part** $g$; the imaginary part is separate data which the norm does not fix. On the four real-type subspaces the imaginary part happens to vanish, which is the fact the six sections verify; on the two complex subspaces it does not, and there the complex structure ties it to the real part. So the norm is enough for everything on this page, and it is enough for a reason worth keeping: on each remarkable subspace the imaginary part is either accessible through $i$ or zero.

### The two complex subspaces and the four real-type subspaces

The remarkable subspaces fall into two classes, and the class decides whether the four forms have an imaginary part. The test is multiplication by the central imaginary: the two complex subspaces satisfy $iU=U$, the four others satisfy $iU\cap U=\{0\}$.

| subspace | $iU=U$ | $\dim_{\mathbb{R}}$ | field of the values | imaginary part |
|---|---|---|---|---|
| $\mathbb{B}_{C}$ | yes | $2$ | $\mathbb{C}$ | non-zero, rank $2$ |
| $\mathbb{B}_{V}$ | yes | $6$ | $\mathbb{C}$ | non-zero, rank $6$ |
| $\mathbb{B}_{H}$ | no | $4$ | $\mathbb{R}$ | zero |
| $\mathbb{B}_{iH}$ | no | $4$ | $\mathbb{R}$ | zero |
| $\mathbb{B}_{\Psi}$ | no | $4$ | $\mathbb{R}$ | zero |
| $\mathbb{B}_{\Phi}$ | no | $4$ | $\mathbb{R}$ | zero |

On the two **complex subspaces**, the centre and the vector subspace, all four forms are complex-valued, their imaginary parts are non-zero and non-degenerate, and the multiplication by $i$ is available inside the subspace, so the alternating companion is read off the real part by the Kähler identity below. On the four **real-type subspaces**, $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, all four forms are real-valued, their imaginary parts vanish, and each form is a real symmetric bilinear form recovered from its algebraic norm.

**The four forms carry a phase structure on the two complex subspaces and none on the four real-type subspaces.** The rest of the article verifies this subspace by subspace and draws its consequences.

### The real and imaginary parts

**Proposition (the split of a form on a subspace).** For each remarkable subspace and each of the four forms, $\digamma_{\mathrm{map}}=g+i\sigma$ with $g$ real symmetric and $\sigma$ real, symmetric for the two bilinear forms and alternating for the two sesquilinear forms. The imaginary part vanishes identically on the four real-type subspaces, and on the two complex subspaces it is non-zero and non-degenerate, of rank $2$ on the centre and of rank $6$ on the vector subspace.

The proof is the proposition of $\S$*The restriction of a form* for the symmetry, the six sections for the vanishing, and the two Gram matrices of the centre and the vector subspace for the ranks.

**The Kähler identity.** On the two complex subspaces the alternating part of the two sesquilinear forms is the real part composed with the complex structure,

$$
\boxed{\;\omega(\tilde Q_1,\tilde Q_2)=g(\tilde Q_1,i\tilde Q_2)\;}
$$

for all $\tilde Q_1,\tilde Q_2$ in the subspace. *Proof.* $\langle\tilde Q_1,i\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1(i\tilde Q_2)^{*})$ and $(i\tilde Q_2)^{*}=-i\tilde Q_2^{*}$, since ${}^{*}$ is the coefficientwise conjugation composed with ${}^{\natural}$ and the two commute with $i$; so $\langle\tilde Q_1,i\tilde Q_2\rangle_{*}=-i\langle\tilde Q_1,\tilde Q_2\rangle_{*}$, whose real part is the imaginary part of the Hermitian form and whose imaginary part is minus its real part. The same computation holds for the Krein form.

**The companion identity for the bilinear pair.** The same computation with the second slot read without the star gives $\langle\tilde Q_1,i\tilde Q_2\rangle=i\langle\tilde Q_1,\tilde Q_2\rangle$, since a scalar pulls out of a bilinear slot without conjugation, and the real part of $i(g_{\mathrm{pl}}+i\sigma_{\mathrm{pl}})$ is $-\sigma_{\mathrm{pl}}$. Hence

$$
\boxed{\;\omega(\tilde Q_1,\tilde Q_2)=+g(\tilde Q_1,i\tilde Q_2)\ \text{for the two sesquilinear forms},\qquad
\sigma(\tilde Q_1,\tilde Q_2)=-g(\tilde Q_1,i\tilde Q_2)\ \text{for the two bilinear forms}\;}
$$

on the two complex subspaces, and the one sign is the whole difference between the two pairs. The identity says that the alternating part is not a second independent object on top of the real part: it is the real part read through the complex structure, and it is available only where the complex structure is. On the four real-type subspaces the complex structure leaves the subspace and the identity has no content.

**The two slotted conjugations and the two pairings.** The imaginary part of a form is symmetric when the form is bilinear and alternating when the form is sesquilinear, and the second slot is the slot that decides it: the star conjugates $i$ and flips the sign of the companion identity, and the conjugate symmetry of the two sesquilinear forms then forces their imaginary part to be alternating. The first slot, the quaternion conjugation, does not touch the value: it is applied before the two elements are multiplied, and no conjugation of $i$ reaches the product. The difference between the two families in the table of the imaginary part is the difference between the two second slots and nothing else.

### The Alternating Forms on the Whole Space

The imaginary parts of the two Hermitian forms are alternating forms on the whole algebra,
$$
\omega_{*}(\tilde Q_1,\tilde Q_2)=\operatorname{Im}\langle\tilde Q_1,\tilde Q_2\rangle_{*},\qquad
\omega_{\natural*}(\tilde Q_1,\tilde Q_2)=\operatorname{Im}\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*} .
$$
In the real coordinates $q_\mu,q'_\mu$ each is a direct sum over the four coefficients of the standard symplectic form on the pair $(q_\mu,q'_\mu)$, with the sign $\varepsilon_\mu$ for $\omega_{\natural*}$, so both are non-degenerate and of rank $8$. The real-linear isometry group of each is the real symplectic group $Sp(8,\mathbb{R})$, of real dimension $36$; the complex-linear isometries are $\mathrm{U}(4)$ for $\omega_{*}$ and $\mathrm{U}(1,3)$ for $\omega_{\natural*}$, the $*$-unitary groups of the two Hermitian forms; and the maximal isotropic subspaces are the Lagrangian planes, of real dimension $4$.

The two are **not** the scalar parts of the two antisymmetrised sesquilinear products. Those values are pure vector and their scalar part vanishes; the alternating forms are the scalar parts, divided by $2i$, of the two sesquilinear commutators,
$$
\omega_{*}=\tfrac{1}{2i}\operatorname{Sc}[\tilde Q_1,\tilde Q_2]_\varsigma ,
$$
and $\omega_{\natural*}$ is the corresponding object of the quaternionic family. The distinction is the one between a product and a form: the pure-vector value is the antisymmetrised product, whose Jacobi identity is a separate question, while the scalar part is a symplectic form, with isometry group $Sp(8,\mathbb{R})$ and Lagrangian planes.


## The Isometry Groups of the Restrictions

**Definition.** For a subspace $U$ of the remarkable subspaces the **isometry group of the restriction** is the group of real-linear maps of $U$ preserving the real part $g_{\mathrm{pl}}|_U$,

$$
\mathrm{Isom}(U,g_{\mathrm{pl}})=\{S\in GL_{\mathbb{R}}(U):g_{\mathrm{pl}}(Su,Sv)=g_{\mathrm{pl}}(u,v)\ \text{for all }u,v\in U\}.
$$

It is the real orthogonal group of the inertia of $g_{\mathrm{pl}}$ on $U$, and its real dimension is $n(n-1)/2$ for $n=\dim_{\mathbb{R}}U$. The inertias of the previous sections give the table.

| subspace | inertia of $g_{\mathrm{pl}}$ | isometry group | real dimension |
|---|---|---|---|
| $\mathbb{B}_{C}$ | $(1,1)$ | $O(1,1)$ | $1$ |
| $\mathbb{B}_{V}$ | $(3,3)$ | $O(3,3)$ | $15$ |
| $\mathbb{B}_{H}$ | $(1,3)$ | $O(1,3)$ | $6$ |
| $\mathbb{B}_{iH}$ | $(3,1)$ | $O(3,1)\cong O(1,3)$ | $6$ |
| $\mathbb{B}_{\Psi}$ | $(4,0)$ | $O(4)$ | $6$ |
| $\mathbb{B}_{\Phi}$ | $(0,4)$ | $O(4)$ | $6$ |

The same rows with the inertias of the Hermitian, the quaternionic and the Krein forms give the isometry groups of their real parts, since each of the four forms is non-degenerate on $U$ and its group depends on the inertia alone.

**Remark (the real part against the complex form).** On the two complex subspaces the group preserving the complex plain form itself is the smaller complex orthogonal group, $O_1(\mathbb{C})$ on the centre and $O_3(\mathbb{C})$ on the vector subspace, of real dimensions $0$ and $6$; the real groups $O(1,1)$ and $O(3,3)$ of the table preserve only the real part and are larger. On the four real-type subspaces the plain form is real and the two groups coincide, and the rows $O(4)$ and $O(1,3)$ are real forms of the complex orthogonal group $O_4(\mathbb{C})$ of *Comparison of the Four Products, Their Forms and Their Halves*, §*The Isometry Groups of the Four Forms*.


## The Realified Form on the Subspaces

**The maximal definite subspaces.** The real part $g_{\mathrm{pl}}$ on the whole algebra has inertia $(4,4)$, so its maximal positive definite and maximal negative definite dimensions are both $4$. The Hermitian subspace $\mathbb{B}_{\Psi}$, of real dimension $4$ and positive definite, is a **maximal positive definite subspace**, and the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ a **maximal negative definite subspace**; neither can be enlarged while remaining definite, and the two are orthogonal complements. The centre is a hyperbolic plane, its inertia $(1,1)$ being neither positive nor negative definite, and the quaternion and vector subspaces carry both signs.

**The three orthogonal splittings.** Three pairs of complementary subspaces split the algebra orthogonally, the inertias adding to $(4,4)$ in each:

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{C}\perp\mathbb{B}_{V},\qquad
\mathbb{B}=\mathbb{B}_{H}\perp \mathbb{B}_{iH},\qquad
\mathbb{B}=\mathbb{B}_{\Psi}\perp\mathbb{B}_{\Phi}\;}
$$

of inertias $(1,1)\perp(3,3)$, $(1,3)\perp(3,1)$ and $(4,0)\perp(0,4)$. Only the third splits the realified form into a positive definite and a negative definite piece; in the first two both sides carry isotropic vectors. The two restricted forms of the third split are exchanged by the central scalar, $\langle i\tilde Q_1,i\tilde Q_2\rangle=-\langle\tilde Q_1,\tilde Q_2\rangle$.

**The real null cones of $g_{\mathrm{pl}}=\operatorname{Re}\langle\cdot,\cdot\rangle$.** On each of the four indefinite rows the real zeros of $g_{\mathrm{pl}}$ form a cone through the origin of real codimension one, and one null element on each row exhibits it.

| subspace | inertia | null element | real null cone, real dimension |
|---|---|---|---|
| $\mathbb{B}_{C}$ | $(1,1)$ | $e_t+ie_t$ | $1$, the two lines $\mathbb{R}(e_t\pm ie_t)$ |
| $\mathbb{B}_{V}$ | $(3,3)$ | $\vec e_x+i\vec e_x$ | $5$ |
| $\mathbb{B}_{H}$ | $(1,3)$ | $e_t+\vec e_x$ | $3$ |
| $\mathbb{B}_{iH}$ | $(3,1)$ | $ie_t+i\vec e_x$ | $3$ |

Each element is null because the real part of its value vanishes, $1-1$ on the centre and on the vector and quaternion subspaces, $-1+1$ on the anti-quaternion subspace. On the centre, of real dimension two, the cone is the pair of lines $\mathbb{R}(e_t\pm ie_t)$. The two definite rows, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, contribute no null element, so the isotropic rows are four and not six. These are the real zeros of $g_{\mathrm{pl}}$, and they are distinct from the complex null sets of the table above, which are the complex zeros of the plain form: on the four real-type subspaces the two agree, because there the plain form is real-valued, while on the centre and the vector subspace they do not — the complex null set of the plain form is the origin on the centre and the complex cone of real dimension $4$ on the vector subspace, against the two real lines and the cone of real dimension $5$ found here. On the vector subspace the cone $\sum_kp_k^2=\sum_kq_k^2$ contains the totally isotropic real plane $\mathrm{span}_{\mathbb{R}}\{\vec e_x+i\vec e_x,\vec e_y+i\vec e_y\}$, and the three elements $\vec e_k+i\vec e_k$ span a totally isotropic subspace of real dimension $3$, the maximum for inertia $(3,3)$.


## The Two Splits and the Two Interpretations

The remarkable subspaces of this article are the homes of the parts of the four products under the **plain** exchange of the two arguments. The two parts of a bilinear product are read there directly, the antisymmetric parts of the two bilinear products spanning the vector subspace and the symmetric part of the quaternionic one collapsing to the centre; and the two parts of the plain sesquilinear product are the Hermitian subspace $\mathbb{B}_{\Psi}$ and the anti-Hermitian subspace $\mathbb{B}_{\Phi}$.

The **exchange by the coefficientwise conjugation**, $f^{c}(\tilde Q_1,\tilde Q_2)=\overline{f(\tilde Q_2,\tilde Q_1)}$, keeps the class of the two sesquilinear products, and its two parts sit in two other subspaces of the same list. This is the **adapted** reading, against the **plain** exchange of the first paragraph. For $f_{\mathrm{pl}*}$ they are the scalar part and the vector part of the value, so they lie in the **centre** $\mathbb{B}_{C}$ and in the **vector subspace** $\mathbb{B}_{V}$ — the two subspaces that carry the parts of the general quaternionic bilinear product under the plain exchange. For $f_{\natural*}$ the antisymmetric half is the cross product $\vec Q_1\times\overline{\vec Q_2}$ of the two vectors, so it lies in the **vector subspace**, while the conjugate-symmetric half carries the Krein form in its scalar part and is not central, so it lies in no subspace of the remarkable subspaces.

So three of the passages of the adapted reading land in the list — the centre and the vector subspace for $f_{\mathrm{pl}*}$, the vector subspace again for $f_{\natural*}$ — against the Hermitian and the anti-Hermitian subspace, where the plain reading of the same two products lands. The two readings are of one pair of products each and neither is the other; the twelve names of *Symmetric and Antisymmetric Decomposition of the Four General Products* belong to the **adapted** reading and not to the plain one tabulated here, and the plain reading's own four halves are the operations of *The Sesquilinear Symmetrised Product* and *The Sesquilinear Commutator*.


## The Two Sectors

The sector reading is the reading of the informational-material theory and not a theorem; it is sharpened here by the remarkable subspaces. The common object is [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html).

- On the **informational sector** $\mathbb{B}_{\Psi}$ the four forms are real and collapse to two, $P=H$ and $N=\mathrm{Kr}$, of inertias $(4,0)$ and $(1,3)$; the positive cone $C=\{q_t\ge|\vec q'|\}$ lies there, and the material sector carries none.
- On the **material sector** $\mathbb{B}_{\Phi}$ the four forms are real and the article adds nothing to the four algebraic norms: the interval $\langle\cdot\rangle_{\natural}$, the Euclidean square $\langle\cdot\rangle_{*}$ and their negatives $\langle\cdot\rangle_{\natural*}$ and $\langle\cdot\rangle$. The material sector carries no imaginary part, so it carries no phase pairing, and the null cone there is the interval's.
- On the **two complex subspaces** the four forms carry, besides the intervals and the squares of their algebraic norms, a second real form: symmetric for the two bilinear forms and alternating for the two sesquilinear ones. The alternating companion is non-degenerate, so the centre carries one canonical pair and the vector subspace three, one to a spatial direction.
- The alternating companion is the **phase**, or area, pairing: the object a canonical pair needs, and the one the corpus has so far read only through the imaginary part of the Hermitian form. On the centre it is the pairing of the complex line with itself, of rank $2$; on the vector subspace it is the pairing of the three complex directions, of rank $6$; on the four real-type subspaces, and in particular on the material sector, it is absent.

So the corpus's four forms are, on the two complex subspaces, **four intervals and two symplectic forms**, and on the four real-type subspaces four intervals alone. The second half of that sentence is what the diagonal, the algebraic norm, records; the first half is what the two-argument form adds.

## Summary

The four general products answer the four choices of conjugation in the two slots: the plain product, the quaternionic bilinear product, the plain sesquilinear product and the quaternionic sesquilinear product. The plain product is the only associative one, the only one with a two-sided unit, and the only one whose bracket and symmetrisation have zero defect; a conjugation in a slot destroys associativity and removes or restricts the unit, and two decorations keep neither unit. The four symmetrisations split into two with image of complex dimension $1$ and two with image of complex dimension $4$, and only the plain symmetrisation satisfies the Jordan identity. The four brackets all restrict to the cross product on the real vector subspace up to sign, and only the plain bracket satisfies the Jacobi identity and carries an invariant trace form.

The twelve products carry exactly four non-zero forms: the form of a product is its scalar part, the antisymmetrisation kills it, and the symmetrisation keeps it. The four forms are the plain form $P$, the quaternionic form $N$, the Hermitian form $H$ and the Krein form $\mathrm{Kr}$, with brackets $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural*}$ and the one expression $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}\bigl(K_1(\tilde Q_1)K_2(\tilde Q_2)\bigr)$. The second slot decides the symmetry, bilinear or sesquilinear; the first slot decides the Gram matrix, the identity or the sign matrix, and so the inertia. The four are indexed by the two-by-two grid of the two slots. The same slots read on the groups give $O_4(\mathbb{C})$, $O_4(\mathbb{C})$, $\mathrm{U}(4)$ and $\mathrm{U}(1,3)$, of real dimensions $12$, $12$, $16$ and $16$, and the quaternion conjugation lies in all four. The complex cone, the zero-divisor cone $\mathcal N$, the origin and the Krein cone $\mathcal K$ are the four null sets.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q_1\tilde Q_2$, $\tilde Q_1^{\natural}\tilde Q_2$, $\tilde Q_1\tilde Q_2^{*}$, $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | the four general products, in the fixed order throughout |
| $\tilde Q_1\bullet\tilde Q_2$, $\tilde Q_1\bullet_{\natural}\tilde Q_2$, $\tilde Q_1\bullet_{*}\tilde Q_2$, $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ | their four symmetric halves |
| $\tilde Q_1\wedge\tilde Q_2$, $\tilde Q_1\wedge_{\natural}\tilde Q_2$, $\tilde Q_1\wedge_{*}\tilde Q_2$, $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ | their four antisymmetric halves |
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

- [Introduction to the Products, Their Forms and Their Halves](introduction-to-the-products-their-forms-and-their-halves.html), for the general product, the scalar–vector decomposition and the two halves.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html) and [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the four products, their tables and their laws.
- [The Four Conjugations](the-four-conjugations.html), for the four conjugations that index the four forms and the group they form.
- [The Symmetric and Antisymmetric Parts of an Algebra Product](the-symmetric-and-antisymmetric-parts-of-an-algebra-product.html), [The Symmetric and Antisymmetric Parts of a Sesqualgebra Product](the-symmetric-and-antisymmetric-parts-of-a-sesqualgebra-product.html) and [The Conjugate-Symmetric and Anti-Conjugate-Symmetric Parts of a Sesquilinear Product](the-conjugate-symmetric-and-anti-conjugate-symmetric-parts-of-a-sesquilinear-product.html), for the general halves.
- [The Algebraic Norm of the Plain Bilinear Product](the-algebraic-norm-of-the-plain-bilinear-product.html), [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html), [The Algebraic Norm of the Plain Sesquilinear Product](the-algebraic-norm-of-the-plain-sesquilinear-product.html) and [The Algebraic Norm of the Quaternionic Sesquilinear Product](the-algebraic-norm-of-the-quaternionic-sesquilinear-product.html), for the four algebraic norms that are the diagonals of the four forms.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html), for the common table and comparison of the four algebraic norms.
- [Bilinear Forms](bilinear-forms.html), [Quadratic Forms and Polarisation](quadratic-forms-and-polarisation.html), [Hermitian Forms and Unitary Geometry](hermitian-forms-and-unitary-geometry.html) and [Matrix Groups and Classical Groups](matrix-groups-and-classical-groups.html), for the general theory of a bilinear or sesquilinear form, its Gram matrix and the classical group that preserves it.
- [Introduction to the Mathematical Corpus](introduction-to-the-mathematical-corpus.html), for the definition of a form on an operation.
