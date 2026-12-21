# __Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions__

## Introduction

Of the four products of *The Four Products, Their Forms and Their Algebraic Norms*, exactly one makes the underlying complex space of $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ an associative unital $\mathbb{C}$-algebra; the algebra is *Introduction to the Algebra of the Reduced Biquaternions*, and its multiplication is the general plain bilinear product of two reduced biquaternions, $\breve Q_{1}\breve Q_{2}$. That product is the one read throughout this article.

The article treats two subjects, and in this order. The first is the square roots of the central value $+1$, the elements $Ζ\in\mathbb{B}_{\mathrm{red}}$ with

$$
Ζ^{2}=1 .
$$

The second is the idempotents of the algebra, the elements $Q_{\mathrm{id}}$ with $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$ and $Q_{\mathrm{id}}\notin\{0,1\}$. The two subjects are one subject, because the **halving map**

$$
H(Ζ)=\tfrac12(1+Ζ),\qquad Ζ^{2}=1,
$$

is a bijection from the roots of $+1$ other than the two scalar roots $\pm1$ onto the idempotents, with inverse $H^{-1}(Q_{\mathrm{id}})=2Q_{\mathrm{id}}-1$. The scalar roots $\pm1$ give $1$ and $0$ under $H$; both satisfy $p^2=p$ but are excluded from the idempotent class, $0$ being nilpotent and $1$ unipotent. A non-trivial root carries two idempotents and not one: the halving map picks the member attached to $+1$, and the other is its value at $-Ζ$; with $\Pi_{\mathrm{id},++}(Ζ)=\tfrac12(1+Ζ)$ and $\Pi_{\mathrm{id},--}(Ζ)=\tfrac12(1-Ζ)=\Pi_{\mathrm{id},++}(-Ζ)$, the two are a complete orthogonal pair, $\Pi_{\mathrm{id},++}(Ζ)+\Pi_{\mathrm{id},--}(Ζ)=1$ and $\Pi_{\mathrm{id},++}(Ζ)\Pi_{\mathrm{id},--}(Ζ)=0$, and the root is their difference, $Ζ=\Pi_{\mathrm{id},++}(Ζ)-\Pi_{\mathrm{id},--}(Ζ)$. The reason is a two-line computation: if $Ζ^{2}=1$ then $Q_{\mathrm{id}}^{2}=\tfrac14(1+2Ζ+1)=Q_{\mathrm{id}}$, and if $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$ then $(2Q_{\mathrm{id}}-1)^{2}=4Q_{\mathrm{id}}^{2}-4Q_{\mathrm{id}}+1=1$. Every idempotent of the algebra is read through that map on the non-trivial roots of $+1$ alone, and the families of idempotents are the families of those roots read through it.

**The results.** The roots of $+1$ are exactly the four elements

$$
1,\qquad -1,\qquad i\vec u_{\mathrm r},\qquad -i\vec u_{\mathrm r},
$$

and there are no others. The two **trivial roots** $\pm1$ give the scalars $1$ and $0$, which are unipotent and nilpotent and not idempotents; the two **non-trivial roots** $\pm i\vec u_{\mathrm r}$ give the standard idempotents

$$
\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}).
,\qquad 
\Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r}).
$$

The excluded scalars $0$ and $1$ are Hermitian, fixed by the star; the standard idempotents are non-Hermitian, exchanged by it. Every idempotent is one of the two $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$; there are no positive-dimensional families, because the root equation reduces to the two complex equations $Ζ_{+}^{2}=1$ and $Ζ_{-}^{2}=1$, each with two solutions, hence four roots. The roots of $+1$ form the four-element group $(\mathbb{Z}/2\mathbb{Z})^{2}$ under multiplication, and every root is invertible. The roots of $-1$ are the four elements $\pm i$ and $\mp \vec u_{\mathrm r}$, the roots of $+1$ multiplied by $i$; they are not the roots of $+1$.

The following table collects the results at a glance.

| Item | Result | Size |
|---|---|---|
| Roots of $+1$ | $1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}$ | four elements |
| Roots of $-1$ | $i,-i,-\vec u_{\mathrm r},+\vec u_{\mathrm r}$ | four elements |
| Root set | group $(\mathbb{Z}/2\mathbb{Z})^{2}$ | four elements |
| Idempotents | $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ | two elements |
| Excluded scalar solutions | $0,1$ (satisfy $p^2=p$; nilpotent and unipotent, not idempotents) | two elements |
| Hermitian idempotents | none | empty |
| Non-Hermitian idempotents | $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$, the star exchanging them | two elements |
| Halving map | bijection $H(Ζ)=\tfrac12(1+Ζ)$ | two-to-one on unordered pairs |
| Standard pair | $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$, central, primitive, complete and orthogonal | two elements |
| Zero divisors | the non-trivial idempotents and their nonzero complex multiples | two lines |
| Involutions | the tessarine sign and the star exchange $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$; the bar fixes both; the flat sends each to the negative of the other | four involutions |

The article is algebraic. It does not treat the roots of the general quadratic $Ζ^{2}=Q$, which is *Square Roots of a General Element in the Algebra of the Reduced Biquaternions*; the roots of $0$ and the nilpotents, which are *Square Roots of Zero and the Nilpotents of the Algebra of the Reduced Biquaternions*; the structure of the zero-divisor set, which is *Zero Divisors of the Algebra of the Reduced Biquaternions*; or the ideals the standard idempotents generate, which are *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*. The subsection §*The Roots of Minus One* records the roots of $-1$; it is a remark, it is used nowhere, and it opens nothing.

The equations name a product, so the roots and the idempotents are relative to it. The general definition of the power, the square and the root of a central value is *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, §*Powers, the Square and the Roots*, and the general definition of an idempotent, with the orthogonal, complete and primitive families, the Hermitian idempotent and the Peirce decomposition, is the same article. Throughout this article the square is the one of the general plain bilinear product, the multiplication of the algebra; the other three general products are *The Four Products, Their Forms and Their Algebraic Norms*.

## The Roots of One

**The roots of $+1$ are exactly $\pm1$ and $\pm i\vec u_{\mathrm r}$; there are no others.**

A **root of $+1$** is an element $Ζ\in\mathbb{B}_{\mathrm{red}}$ with $Ζ^{2}=1$, the square being the one of the general plain bilinear product.

### The Reduction

Write the root in the idempotent coordinates,

$$
Ζ = Ζ_+\Pi_{\mathrm{id},++} + Ζ_-\Pi_{\mathrm{id},--},  \qquad Ζ_{\pm} = Ζ_t \mp iΖ_r, 
$$

with $Ζ_t, Ζ_r \in \mathbb{C}$. Because the product is componentwise in the idempotent basis and $\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--}$, $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$, the square is

$$
Ζ^{2}=Ζ_{+}^{2}\Pi_{\mathrm{id},++}+Ζ_{-}^{2}\Pi_{\mathrm{id},--}.
$$

The equation $Ζ^{2}=1=\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}$ is therefore equivalent to the **pair of complex equations**

$$
Ζ_{+}^{2}=1,\qquad Ζ_{-}^{2}=1.
$$

The two equations are collected in the table.

| Case | Equation | Solutions |
|---|---|---|
| $Ζ_{+}$ | $Ζ_{+}^{2}=1$ | $Ζ_{+}=+1$ or $Ζ_{+}=-1$ |
| $Ζ_{-}$ | $Ζ_{-}^{2}=1$ | $Ζ_{-}=+1$ or $Ζ_{-}=-1$ |

There is no coupling between the two coordinates: the root problem splits into two independent one-dimensional root problems over $\mathbb{C}$, each with the two solutions $\pm1$. The four combinations are the four roots.

**Remark (the coordinate form).** In the basis $1,\vec u_{\mathrm r}$ the same equations read

$$
Ζ_t^{2} - Ζ_r^{2} = 1,  \qquad -2iΖ_tΖ_r = 0, 
$$

because $Ζ^{2} = (Ζ_t^{2} - Ζ_r^{2}) + 2Ζ_tΖ_r\vec u_{\mathrm r}$. Over $\mathbb{C}$ the second equation forces $Ζ_t = 0$ or $Ζ_r = 0$; the first then gives $Ζ_t = \pm 1$ with $Ζ_r = 0$, or $Ζ_t = 0$ with $Ζ_r = \pm i$. The four solutions are $\pm1$ and $\pm i\vec u_{\mathrm r}$.

### The Trivial Roots

The two **trivial roots** are

$$
Ζ=+1,\qquad Ζ=-1 .
$$

They are the roots in the complex line $\mathbb{C}1$, and they are the only roots with vanishing axis part. They give the scalars $1$ and $0$ under the halving map; these are excluded from the idempotent class.

### The Non-Trivial Roots

The two **non-trivial roots** are

$$
Ζ=+i\vec u_{\mathrm r},\qquad Ζ=-i\vec u_{\mathrm r} .
$$

They are the roots in the line $i\vec u_{\mathrm r}\mathbb{C}$, with vanishing scalar part; they are anti-fixed by the star, $Ζ^{*}=-Ζ$, hence non-Hermitian, while the bar fixes them. They give the standard idempotents $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$ under the halving map.

### Statement of the Theorem

**Theorem (the roots of $+1$).** The roots of $+1$ in $\mathbb{B}_{\mathrm{red}}$ are exactly the four elements

$$
\boxed{\;
1,\qquad -1,\qquad i\vec u_{\mathrm r},\qquad -i\vec u_{\mathrm r}
\;}.
$$

**Proof.** The reduction gives $Ζ_{+}^{2}=1$ and $Ζ_{-}^{2}=1$, hence $Ζ_{+}\in\{+1,-1\}$ and $Ζ_{-}\in\{+1,-1\}$. The four combinations are

$$
Ζ=1\Pi_{\mathrm{id},++}+1\Pi_{\mathrm{id},--}=1,\qquad
Ζ=1\Pi_{\mathrm{id},++}-1\Pi_{\mathrm{id},--}=i\vec u_{\mathrm r},\qquad
Ζ=-1\Pi_{\mathrm{id},++}+1\Pi_{\mathrm{id},--}=-i\vec u_{\mathrm r},\qquad
Ζ=-1\Pi_{\mathrm{id},++}-1\Pi_{\mathrm{id},--}=-1,
$$

where the second and third use $2\Pi_{\mathrm{id},++}-1=i\vec u_{\mathrm r}$ and $2\Pi_{\mathrm{id},--}-1=-i\vec u_{\mathrm r}$. There are no others, because the reduction is an equivalence.

The roots fall into the two following families.

| Family | Form | Real parameters | Size | Position | Fixed by the star? |
|---|---|---|---|---|---|
| Trivial roots | $Ζ=\pm1$ | none | two elements | the complex line $\mathbb{C}1$ | yes |
| Non-trivial roots | $Ζ=\pm i\vec u_{\mathrm r}$ | none | two elements | the line $i\vec u_{\mathrm r}\mathbb{C}$ | no |

### Verification

The four roots are checked by squaring.

| Family | Square | Value |
|---|---|---|
| Trivial roots | $(\pm1)^{2}$ | $1$ |
| Non-trivial roots | $(\pm i\vec u_{\mathrm r})^{2}$ | $1$ |

The verification is the whole computation: the split sign $(i\vec u_{\mathrm r})^{2}=+1$ is what makes $i\vec u_{\mathrm r}$ a root of $+1$ and not a root of $-1$.

### The Roots of Minus One

**Proposition (the roots of $-1$).** The equation $Ζ^{2}=-1$ has the four solutions

$$
Ζ=+i,\qquad Ζ=-i,\qquad Ζ=-\vec u_{\mathrm r},\qquad Ζ=+\vec u_{\mathrm r} .
$$

**Proof.** In the idempotent coordinates the equation is $Ζ_{+}^{2}=-1$ and $Ζ_{-}^{2}=-1$, so $Ζ_{+}\in\{+i,-i\}$ and $Ζ_{-}\in\{+i,-i\}$. The four combinations are

$$
(i,i)=i,\qquad (i,-i)=-\vec u_{\mathrm r},\qquad (-i,i)=+\vec u_{\mathrm r},\qquad (-i,-i)=-i,
$$

where the second and third use $i\vec u_{\mathrm r}=(1,-1)$ and $i=(i,i)$ in the idempotent coordinates, so $-\vec u_{\mathrm r}=(i,-i)$. There are no others.

The result is collected in the table.

| Equation | Solutions | Size | Relation to the roots of $+1$ |
|---|---|---|---|
| $Ζ^{2}=-1$ | $i,-i,-\vec u_{\mathrm r},+\vec u_{\mathrm r}$ | four elements | $i\{1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}\}$ |

The four roots of $-1$ are the roots of $+1$ multiplied by $i$:

$$
i\{1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}\}=\{i,-i,-\vec u_{\mathrm r},+\vec u_{\mathrm r}\},
$$

and they lie in the real plane $i\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ of the algebra. The roots of $+1$ are not the roots of $-1$, and the distinction is stated here because the two families are both four.

### Status of the Roots

**Proposition (the roots form a group).** The set

$$
\mathcal{R}_{+1}=\{1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}\}
$$

is a subgroup of the group of invertibles of the plain product, isomorphic to $(\mathbb{Z}/2\mathbb{Z})^{2}$.

**Proof.** The product of two roots is a root, because $(Ζ B)^{2}=Ζ^{2}B^{2}=1$ and the algebra is commutative; the unit is $1$; and each element is its own inverse, $Ζ^{2}=1$. The group is abelian of order four with every non-identity element of order two, hence $(\mathbb{Z}/2\mathbb{Z})^{2}$.

**Proposition (the roots are invertible).** Every root of $+1$ is invertible, with $Ζ^{-1}=Ζ$, and no root is a zero divisor.

**Proof.** $Ζ^{2}=1$ reads $ΖΖ=1$, so $Ζ$ is invertible with inverse $Ζ$. An invertible element is not a zero divisor.

**Corollary (the real form).** In the real coordinates the roots are $1=(1,0,0,0)$, $-1=(-1,0,0,0)$, $i\vec u_{\mathrm r}=(0,0,1,0)$ and $-i\vec u_{\mathrm r}=(0,0,-1,0)$; all four lie in the real subalgebra $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$.

The status of the roots is collected in the table.

| Property | Result |
|---|---|
| Closed under multiplication? | yes, the product of two roots is a root |
| Group? | yes, $(\mathbb{Z}/2\mathbb{Z})^{2}$ |
| Units? | yes, $Ζ^{-1}=Ζ$ |
| Zero divisors? | no |
| Position | all four in the real subalgebra $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$ |

## The Idempotents

**The idempotents of $\mathbb{B}_{\mathrm{red}}$ are exactly the two elements $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$; the standard pair is orthogonal, complete, central and primitive, and every idempotent is the image of exactly one non-trivial root of $+1$ under the halving map.**

The **idempotents** of $\mathbb{B}_{\mathrm{red}}$ are the elements satisfying $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$ and $Q_{\mathrm{id}}\notin\{0,1\}$, the square being the one of the general plain bilinear product; the two scalar solutions are the scalar solutions and are excluded in the potency vocabulary. They correspond to projectors under multiplication, and in $\mathbb{B}_{\mathrm{red}}$ they do four separate jobs at once: they give the direct sum decompositions of the algebra into the two idempotent lines, and in particular the two minimal ideals; they classify the zero divisors, every nonzero one of which is a complex multiple of an idempotent; they are in bijection with the roots of $+1$ through the halving map, each root carrying a complete orthogonal pair, so their classification is the classification of those roots; and they carry the Peirce decomposition of the algebra. The definition and the families are the general ones of *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, read here in the general plain bilinear product.

### The Definition

**Definition.** An element $Q_{\mathrm{id}}$ of $\mathbb{B}_{\mathrm{red}}$ is an **idempotent of the algebra of the reduced biquaternions** when

$$
Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}},\qquad Q_{\mathrm{id}}\notin\{0,1\} .
$$

The two scalar solutions $0$ and $1$ satisfy the equation, but they are excluded from the potency idempotent class: $0$ is nilpotent and $1$ is unipotent, so neither is an idempotent. The equation names a product, and the notion is relative to it: throughout this article the product is the general plain bilinear product, the multiplication of the algebra, and another product is named where it is meant. The other three general products are *The Four Products, Their Forms and Their Algebraic Norms*.

Two idempotents $Q_{\mathrm{id}},Q_{\mathrm{id}}'$ are **orthogonal** when $Q_{\mathrm{id}}Q_{\mathrm{id}}'=Q_{\mathrm{id}}'Q_{\mathrm{id}}=0$; a family is **pairwise orthogonal** when its members are pairwise orthogonal, and **complete** when in addition their sum is $1$. A nonzero idempotent is **primitive** when it is not the sum of two nonzero orthogonal idempotents.

Idempotents encode direct summands of the algebra: an idempotent $Q_{\mathrm{id}}$ and its complement $1-Q_{\mathrm{id}}$ split the underlying $\mathbb{C}$-module,

$$
\mathbb{B}_{\mathrm{red}}=\mathbb{B}_{\mathrm{red}}Q_{\mathrm{id}}\oplus\mathbb{B}_{\mathrm{red}}(1-Q_{\mathrm{id}}),\qquad \mathbb{B}_{\mathrm{red}}=Q_{\mathrm{id}}\mathbb{B}_{\mathrm{red}}\oplus(1-Q_{\mathrm{id}})\mathbb{B}_{\mathrm{red}},
$$

the same on the left and on the right because the algebra is commutative. Every idempotent is the member attached to $+1$ of the pair of a root: for $Q_{\mathrm{id}}$ idempotent the element $Ζ=2Q_{\mathrm{id}}-1$ is a root of $+1$, and $\Pi_{\mathrm{id},++}(Ζ)=Q_{\mathrm{id}}$ while $\Pi_{\mathrm{id},--}(Ζ)=1-Q_{\mathrm{id}}$.

### The Two Idempotents of a Root

**A non-trivial root $Ζ$ of $+1$ carries the two idempotents $\Pi_{\mathrm{id},++}(Ζ)=\tfrac12(1+Ζ)$ and $\Pi_{\mathrm{id},--}(Ζ)=\tfrac12(1-Ζ)=1-\Pi_{\mathrm{id},++}(Ζ)$; they are complete and orthogonal, their difference is the root, and the value of the pair map is an ordered complete orthogonal pair.**

**Theorem (the two idempotents of a root).** For a non-trivial root $Ζ$ of $+1$, the elements

$$
\Pi_{\mathrm{id},++}(Ζ)=\tfrac12(1+Ζ),\qquad \Pi_{\mathrm{id},--}(Ζ)=\tfrac12(1-Ζ)
$$

are idempotent, complete and orthogonal; the identities are collected in the table.

| Identity | Value |
|---|---|
| $\Pi_{\mathrm{id},++}(Ζ)^{2}$ | $\Pi_{\mathrm{id},++}(Ζ)$ |
| $\Pi_{\mathrm{id},--}(Ζ)^{2}$ | $\Pi_{\mathrm{id},--}(Ζ)$ |
| $\Pi_{\mathrm{id},++}(Ζ)\Pi_{\mathrm{id},--}(Ζ)$ | $0$ |
| $\Pi_{\mathrm{id},++}(Ζ)+\Pi_{\mathrm{id},--}(Ζ)$ | $1$ |
| $\Pi_{\mathrm{id},++}(Ζ)-\Pi_{\mathrm{id},--}(Ζ)$ | $Ζ$ |

**Proof.** The idempotence is the two-line computation of the introduction; the sum is $\tfrac12(1+Ζ)+\tfrac12(1-Ζ)=1$; the product is $\tfrac14(1-Ζ^{2})=0$; and the difference is $\tfrac12(1+Ζ)-\tfrac12(1-Ζ)=Ζ$.

**Corollary (the standard pair).** The standard idempotents are the pair of the root $i\vec u_{\mathrm r}$: $\Pi_{\mathrm{id},++}(i\vec u_{\mathrm r})=\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}(i\vec u_{\mathrm r})=\Pi_{\mathrm{id},--}$.

### The Arithmetic of the Pair

**The pair of a root is complete and orthogonal, its difference is the root, and multiplication by the root acts by $+1$ on $\Pi_{\mathrm{id},++}$ and $-1$ on $\Pi_{\mathrm{id},--}$.**

The four products of the pair are collected in the multiplication table.

| $\cdot$ | $\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},--}$ |
|---|---|---|
| $\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},++}$ | $0$ |
| $\Pi_{\mathrm{id},--}$ | $0$ | $\Pi_{\mathrm{id},--}$ |

so the pair is orthogonal and each member is idempotent.

For a root $Ζ$ and the two idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+Ζ),\quad \Pi_{\mathrm{id},--}=\tfrac12(1-Ζ)$, the root acts on the pair by the two signs:

$$
Ζ\Pi_{\mathrm{id},++}=\Pi_{\mathrm{id},++},\qquad Ζ\Pi_{\mathrm{id},--}=-\Pi_{\mathrm{id},--}.
$$

The action is collected in the table.

| Multiplication by $Ζ$ | On $\Pi_{\mathrm{id},++}$ | On $\Pi_{\mathrm{id},--}$ |
|---|---|---|
| left or right | $+1$ | $-1$ |

So the root is $+1$ on the first idempotent and $-1$ on the second, and the algebra decomposes under multiplication by $Ζ$ into the two eigenspaces $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$ with eigenvalues $+1$ and $-1$. The pair $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$ is the spectral resolution of the root.

The subalgebra spanned by the pair and the root is therefore the algebra $\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}\cong\mathbb{C}\times\mathbb{C}$, and the root is the element $(+1,-1)$ of that algebra. In the idempotent coordinates the pair is $(1,0)$ and $(0,1)$, and the root is $(1,-1)$; the four roots are the four sign choices on the two coordinates.

### The Standard Idempotents

**The algebra carries the standard idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r})$ and $\Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r})$, the two idempotents of the root $i\vec u_{\mathrm r}$, with $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ and $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$; each is central and primitive.**

Put

$$
\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r}),\qquad \Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r}).
$$

They are the pair of the root $i\vec u_{\mathrm r}$ of $+1$, and they are the two solutions of the idempotent equation that are different from $0$ and $1$. Since $(i\vec u_{\mathrm r})^{2}=+1$,

$$
\Pi_{\mathrm{id},++}^{2}=\frac{1+2i\vec u_{\mathrm r}+(i\vec u_{\mathrm r})^{2}}{4}=\frac{2+2i\vec u_{\mathrm r}}{4}=\Pi_{\mathrm{id},++},\qquad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--},
$$

and

$$
\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=\frac{(1+i\vec u_{\mathrm r})(1-i\vec u_{\mathrm r})}{4}=\frac{1-(i\vec u_{\mathrm r})^{2}}{4}=0,\qquad \Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1.
$$

They are **central**, because the algebra is commutative, and **primitive**, because the corner algebras $\Pi_{\mathrm{id},++}\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},++}=\mathbb{C}\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--}=\mathbb{C}\Pi_{\mathrm{id},--}$ are fields, isomorphic to $\mathbb{C}$. The properties of the pair are collected in the table.

| Property | $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ |
|---|---|
| Orthogonal | $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ |
| Complete | $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$ |
| Central | yes, the algebra is commutative |
| Primitive | yes, $\Pi_{\mathrm{id},++}\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},++}=\mathbb{C}\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--}=\mathbb{C}\Pi_{\mathrm{id},--}$ |
| Hermitian idempotent | no for the star, which exchanges them; both are fixed by the bar |
| Zero divisor | yes, $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ |
| Minimal ideals | $\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},++}=\mathbb{C}\Pi_{\mathrm{id},++},\quad \mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--}=\mathbb{C}\Pi_{\mathrm{id},--}$ |

### The Classification of the Idempotents

**The idempotents of $\mathbb{B}_{\mathrm{red}}$ are exactly $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$; there are no others.**

**Theorem (the idempotents).** The solutions of $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$ are

$$
Q_{\mathrm{id}}=0,\qquad Q_{\mathrm{id}}=1,\qquad Q_{\mathrm{id}}=\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r}),\qquad Q_{\mathrm{id}}=\Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r}),
$$

and there are no others. The first two are the excluded scalar solutions; the idempotents are the last two.

**Proof.** In the idempotent coordinates the equation is the pair $Q_+^{2}=Q_+$ and $Q_-^{2}=Q_-$; a complex number satisfies $z^{2}=z$ if and only if $z=0$ or $z=1$. The four pairs $(Q_+,Q_-)$ give, by $Q_t = \frac{1}{2}(Q_+ + Q_-)$ and $Q_r = \frac{1}{2}i(Q_+ - Q_-)$,

$$
(0,0)\to Q_{\mathrm{id}}=0,\quad (1,1)\to Q_{\mathrm{id}}=1,\quad (1,0)\to Q_{\mathrm{id}}=\Pi_{\mathrm{id},++},\quad (0,1)\to Q_{\mathrm{id}}=\Pi_{\mathrm{id},--}.
$$

### The Correspondence with the Roots of One

**The halving map $H(Ζ)=\tfrac12(1+Ζ)$ is a bijection from the non-trivial roots of $+1$ onto the idempotents; the pair map $Ζ\mapsto(\Pi_{\mathrm{id},++}(Ζ),\Pi_{\mathrm{id},--}(Ζ))$ is a bijection from the non-trivial roots of $+1$ onto the ordered complete orthogonal pairs of idempotents; and the class $\{Ζ,-Ζ\}$ gives the same unordered pair.**

**Theorem (the halving map).** The map

$$
H(Ζ)=\tfrac12(1+Ζ)
$$

restricts to a bijection from the roots of $+1$ other than $\pm1$ onto the idempotents, with

$$
H(1)=1,\qquad H(-1)=0,\qquad H(i\vec u_{\mathrm r})=\Pi_{\mathrm{id},++},\qquad H(-i\vec u_{\mathrm r})=\Pi_{\mathrm{id},--},
$$

and the inverse on the idempotents is $Q_{\mathrm{id}}\mapsto 2Q_{\mathrm{id}}-1$. The two values $H(1)=1$ and $H(-1)=0$ are the excluded scalars, not idempotents.

**Proof.** The four values are direct: $\tfrac12(1+1)=1$, $\tfrac12(1-1)=0$, $\tfrac12(1+i\vec u_{\mathrm r})=\Pi_{\mathrm{id},++}$, $\tfrac12(1-i\vec u_{\mathrm r})=\Pi_{\mathrm{id},--}$. If $Ζ^{2}=1$ then $H(Ζ)^{2}=\tfrac14(1+2Ζ+Ζ^{2})=\tfrac14(2+2Ζ)=H(Ζ)$, so $H$ maps non-trivial roots of $+1$ into idempotents, since the preimages of $0$ and $1$ are $-1$ and $1$; if $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$ with $Q_{\mathrm{id}}\notin\{0,1\}$ then $2Q_{\mathrm{id}}-1$ has $(2Q_{\mathrm{id}}-1)^{2}=4Q_{\mathrm{id}}^{2}-4Q_{\mathrm{id}}+1=1$, so $2Q_{\mathrm{id}}-1$ is a root of $+1$; and the two maps are inverse, since $H(2Q_{\mathrm{id}}-1)=\tfrac12(1+2Q_{\mathrm{id}}-1)=Q_{\mathrm{id}}$.

**Theorem (the pair map).** The map
$$
Ζ\longmapsto(\Pi_{\mathrm{id},++}(Ζ),\Pi_{\mathrm{id},--}(Ζ))
$$
is a bijection from the roots of $+1$ other than $\pm1$ onto the ordered pairs of idempotents that are complete and orthogonal, $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$ and $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$.

**Proof.** The pair of a root is complete and orthogonal by §*The Two Idempotents of a Root*, so the map is well defined. It is injective because the root is recovered from the pair, $Ζ=\Pi_{\mathrm{id},++}(Ζ)-\Pi_{\mathrm{id},--}(Ζ)$. It is surjective because an ordered complete orthogonal pair $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ gives $Ζ=\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--}$, and
$$
Ζ^{2}=\Pi_{\mathrm{id},++}^{2}-\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}-\Pi_{\mathrm{id},--}\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1,
$$
so $Ζ$ is a root of $+1$ and the pair is its pair.

The pair map is a bijection, so the idempotent classification and the root classification are the same classification read through it. The four roots and the two idempotents they carry correspond as follows.

| Family | Root $Ζ$ | $\Pi_{\mathrm{id},++}(Ζ)=\tfrac12(1+Ζ)$ | $\Pi_{\mathrm{id},--}(Ζ)=\tfrac12(1-Ζ)$ | Unordered pair |
|---|---|---|---|---|
| Non-trivial roots | $i\vec u_{\mathrm r}$ | $\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},--}$ | $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$ |
| Non-trivial roots | $-i\vec u_{\mathrm r}$ | $\Pi_{\mathrm{id},--}$ | $\Pi_{\mathrm{id},++}$ | $\{\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\}$ |

The non-trivial root column is a bijection onto the idempotents; the last column is two-to-one. The root is recovered from the ordered pair as the difference of its members, $Ζ=\Pi_{\mathrm{id},++}(Ζ)-\Pi_{\mathrm{id},--}(Ζ)$, and the unordered pair loses the sign of the root and nothing else. The scalar roots $\pm1$ are excluded and give the scalars $1$ and $0$; the roots of $+1$ and the idempotents are therefore disjoint.

### The Families of Idempotents

**The idempotents are the two standard elements $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$; the scalar solutions $0$ and $1$ are excluded.**

The idempotents form one finite family; the scalar solutions $0$ and $1$ are not idempotents.

| Family | Form | Real parameters | Size | Position | Fixed by the star? |
|---|---|---|---|---|---|
| Standard idempotents | $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ | none | two elements | the two idempotent lines | no |

The idempotents form a **finite set of two elements**, not a positive-dimensional family; the equation has four solutions in all, the two excluded scalars $0,1$ included. The reason is visible in the classification: the idempotent equation forces $Q_+\in\{0,1\}$ and $Q_-\in\{0,1\}$, because each idempotent coordinate is a scalar and the equation $X^{2}=X$ has only the solutions $0$ and $1$; there is only the single declared axis and no full vector sector to vary independently. In the four-dimensional biquaternion algebra the non-trivial idempotents form a two-real-parameter Hermitian family and a four-real-parameter non-Hermitian family; here the non-trivial idempotents collapse to the two points $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$. The idempotents are the indicator functions of the subsets of a two-point set under $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$:

$$
0\longmapsto(0,0),\qquad \Pi_{\mathrm{id},++}\longmapsto(1,0),\qquad \Pi_{\mathrm{id},--}\longmapsto(0,1),\qquad 1\longmapsto(1,1).
$$

### Idempotents and Their Projectors

**Every idempotent is the member attached to $+1$ of the pair of a root, and its complement the member attached to $-1$; the two standard idempotents carry the two projections that resolve the identity.**

An idempotent $Q_{\mathrm{id}}$ acts by multiplication as a **projector**: $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$, so $L_{Q_{\mathrm{id}}}$ is the identity on its image and annihilates its kernel. Its complement $1-Q_{\mathrm{id}}$ is also an idempotent, and $Q_{\mathrm{id}}(1-Q_{\mathrm{id}})=0$, so the pair gives the direct-sum decomposition

$$
\mathbb{B}_{\mathrm{red}}=\mathbb{B}_{\mathrm{red}}Q_{\mathrm{id}}\oplus\mathbb{B}_{\mathrm{red}}(1-Q_{\mathrm{id}}),
$$

the same on the left and on the right because the algebra is commutative.

For the standard pair the projections are the projections onto the two idempotent lines,

$$
P_{+}:\breve Q\longmapsto \breve Q\Pi_{\mathrm{id},++}=Q_+\Pi_{\mathrm{id},++},\qquad
P_{-}:\breve Q\longmapsto \breve Q\Pi_{\mathrm{id},--}=Q_-\Pi_{\mathrm{id},--},
$$

with

$$
P_{+}^{2}=P_{+},\qquad P_{-}^{2}=P_{-},\qquad P_{+}P_{-}=P_{-}P_{+}=0,\qquad P_{+}+P_{-}=\mathrm{id}.
$$

The identity $P_{+}+P_{-}=\mathrm{id}$ is the **resolution of the identity**, and the two projections are the Peirce projections of the algebra. The images are the two lines, which meet only at the origin. The two projectors are collected in the table.

| Projector | Formula | Image | Kernel |
|---|---|---|---|
| $P_{+}$ | $\breve Q\mapsto \breve Q\Pi_{\mathrm{id},++}$ | $\mathbb{C}\Pi_{\mathrm{id},++}$ | $\mathbb{C}\Pi_{\mathrm{id},--}$ |
| $P_{-}$ | $\breve Q\mapsto \breve Q\Pi_{\mathrm{id},--}$ | $\mathbb{C}\Pi_{\mathrm{id},--}$ | $\mathbb{C}\Pi_{\mathrm{id},++}$ |

The decomposition of a general element reads

$$
\breve Q = P_+(\breve Q) + P_-(\breve Q) = (Q_t - iQ_r)\Pi_{\mathrm{id},++} + (Q_t + iQ_r)\Pi_{\mathrm{id},--}, 
$$

the idempotent coordinates of *Reduced Biquaternion Space*. The Peirce decomposition of a pair of idempotents, with the four subspaces $Q_{\mathrm{id}}\mathbb{B}_{\mathrm{red}}Q_{\mathrm{id}}$, $Q_{\mathrm{id}}\mathbb{B}_{\mathrm{red}}(1-Q_{\mathrm{id}})$, $(1-Q_{\mathrm{id}})\mathbb{B}_{\mathrm{red}}Q_{\mathrm{id}}$ and $(1-Q_{\mathrm{id}})\mathbb{B}_{\mathrm{red}}(1-Q_{\mathrm{id}})$, is *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*; here only the two projections and the two lines they carry are read.

### Idempotents and the Zero Divisors

**A non-trivial idempotent is a zero divisor, and conversely every zero divisor is a nonzero complex multiple of one of the two non-trivial idempotents.**

A non-trivial idempotent is a zero divisor, since

$$
\Pi_{\mathrm{id},++}(1-\Pi_{\mathrm{id},++})=\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0,\qquad \Pi_{\mathrm{id},++}\neq0,\qquad 1-\Pi_{\mathrm{id},++}=\Pi_{\mathrm{id},--}\neq0,
$$

and symmetrically for $\Pi_{\mathrm{id},--}$. Conversely, every zero divisor is a nonzero complex multiple of one of the two non-trivial idempotents:

$$
\mathcal{Z}=\mathbb{C}^{\times}\Pi_{\mathrm{id},++}\cup\mathbb{C}^{\times}\Pi_{\mathrm{id},--}.
$$

The two kinds of zero divisor are collected in the table.

| Zero divisor | Form | Relation to the idempotents |
|---|---|---|
| Non-trivial idempotents | $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ | the primitive zero divisors |
| All nonzero multiples | $\mathbb{C}^{\times}\Pi_{\mathrm{id},++}\cup\mathbb{C}^{\times}\Pi_{\mathrm{id},--}$ | every zero divisor |

That statement, with its proof and the structure of the zero-divisor set, is *Zero Divisors of the Algebra of the Reduced Biquaternions*; the present article records only that the non-trivial idempotents are the primitive zero divisors.

### Idempotents and the Minimal Ideals

**The standard idempotents generate the two non-trivial minimal ideals, and the algebra is their direct sum.**

The principal ideals

$$
\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},++}=\mathbb{C}\Pi_{\mathrm{id},++},\qquad \mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--}=\mathbb{C}\Pi_{\mathrm{id},--}
$$

are the two non-trivial minimal ideals, and

$$
\boxed{\; \mathbb{B}_{\mathrm{red}}=\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},++}\oplus\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--} \;}
$$

is the direct sum of the two copies of $\mathbb{C}$. The two ideals are collected in the table.

| Ideal | Generator | Form | Minimality |
|---|---|---|---|
| Two-sided | $\Pi_{\mathrm{id},++}$ | $\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},++}=\mathbb{C}\Pi_{\mathrm{id},++}$ | yes |
| Two-sided | $\Pi_{\mathrm{id},--}$ | $\mathbb{B}_{\mathrm{red}}\Pi_{\mathrm{id},--}=\mathbb{C}\Pi_{\mathrm{id},--}$ | yes |

The minimality is proved in *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*, where the idempotents, the Peirce decomposition and the failure of simplicity are developed together.

### Idempotents and the Involutions

**The tessarine sign and the star both exchange the two non-trivial idempotents, and only the bar fixes every idempotent.**

**Theorem.** $(\Pi_{\mathrm{id},++})_{\mathrm{ts}}=\Pi_{\mathrm{id},--}=\Pi_{\mathrm{id},++}^{*}$, $(\Pi_{\mathrm{id},--})_{\mathrm{ts}}=\Pi_{\mathrm{id},++}=\Pi_{\mathrm{id},--}^{*}$, and $\overline{\Pi_{\mathrm{id},++}}=\Pi_{\mathrm{id},++}$, $\overline{\Pi_{\mathrm{id},--}}=\Pi_{\mathrm{id},--}$; the flat sends each idempotent to the negative of the other, $\Pi_{\mathrm{id},++}^{\flat}=-\Pi_{\mathrm{id},--}$ and $\Pi_{\mathrm{id},--}^{\flat}=-\Pi_{\mathrm{id},++}$, which is not an idempotent.

**Proof.** $(\Pi_{\mathrm{id},++})_{\mathrm{ts}}=\tfrac12(1+i\vec u_{\mathrm r})_{\mathrm{ts}}=\tfrac12(1-i\vec u_{\mathrm r})=\Pi_{\mathrm{id},--}$, and $(\Pi_{\mathrm{id},--})_{\mathrm{ts}}=\Pi_{\mathrm{id},++}$ (*The Two Involutions and the Group of Involutions*); the bar conjugates the coefficients of $\Pi_{\mathrm{id},++}=\tfrac12+\tfrac12 i\vec u_{\mathrm r},\quad \Pi_{\mathrm{id},--}=\tfrac12-\tfrac12 i\vec u_{\mathrm r}$, which are real, so it fixes each idempotent; the star is $\bar{\cdot}\circ{}_{\mathrm{ts}}$, so $\Pi_{\mathrm{id},++}^{*}=\overline{(\Pi_{\mathrm{id},++})_{\mathrm{ts}}}=\overline{\Pi_{\mathrm{id},--}}=\Pi_{\mathrm{id},--}$ and $\Pi_{\mathrm{id},--}^{*}=\Pi_{\mathrm{id},++}$, the star exchanging the two as the tessarine sign does. The flat is $-{}^{*}$, so it sends each idempotent to the negative of the other.

The action of the involutions on the idempotents is collected in the table.

| Involution | $0$ | $1$ | $\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},--}$ |
|---|---|---|---|---|
| bar $\bar{\cdot}$ | $0$ | $1$ | $\Pi_{\mathrm{id},++}$ | $\Pi_{\mathrm{id},--}$ |
| tessarine sign ${}_{\mathrm{ts}}$ | $0$ | $1$ | $\Pi_{\mathrm{id},--}$ | $\Pi_{\mathrm{id},++}$ |
| star ${}^{*}$ | $0$ | $1$ | $\Pi_{\mathrm{id},--}$ | $\Pi_{\mathrm{id},++}$ |
| flat ${}^{\flat}$ | $0$ | $-1$ | $-\Pi_{\mathrm{id},--}$ | $-\Pi_{\mathrm{id},++}$ |

The excluded scalar solutions $0$ and $1$ are fixed by the bar, the tessarine sign and the star; the flat fixes $0$ and sends $1$ to $-1$.

**Corollary (the involution swaps the two lines).** The tessarine sign restricts to a $\mathbb{C}$-linear exchange of the two idempotent lines, $\mathbb{C}\Pi_{\mathrm{id},++}\leftrightarrow\mathbb{C}\Pi_{\mathrm{id},--}$, and the two lines are therefore conjugate under the intrinsic conjugate.

## Summary

| Item | Result |
|---|---|
| Roots of $+1$ | $1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}$ |
| Roots of $-1$ | $i,-i,-\vec u_{\mathrm r},+\vec u_{\mathrm r}$ |
| Root set | group $(\mathbb{Z}/2\mathbb{Z})^{2}$, every non-identity element of order $2$ |
| Idempotents | $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ |
| Excluded scalar solutions | $0,1$ (nilpotent and unipotent, not idempotents) |
| Hermitian idempotents | none |
| Non-Hermitian idempotents | $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$, the star exchanging them |
| Halving map | bijection $H(Ζ)=\tfrac12(1+Ζ)$, inverse $H^{-1}(Q_{\mathrm{id}})=2Q_{\mathrm{id}}-1$ |
| Standard pair | central, primitive, complete and orthogonal; $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$ |
| Zero divisors | the non-trivial idempotents and their nonzero complex multiples |
| Involutions | the tessarine sign and the star exchange $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$; the bar fixes both; the flat sends each to the negative of the other |

The roots of $+1$ in the general plain algebra are the four elements

$$
1,\qquad -1,\qquad i\vec u_{\mathrm r},\qquad -i\vec u_{\mathrm r},
$$

and they form the group $(\mathbb{Z}/2\mathbb{Z})^{2}$ under multiplication; they all lie in the real subalgebra $\mathbb{R}\{1,i\vec u_{\mathrm r}\}$, and every root is invertible. The roots of $-1$ are the four elements $\pm i$ and $\mp \vec u_{\mathrm r}$, the roots of $+1$ multiplied by $i$.

The idempotents are the two elements

$$
\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r}),\qquad \Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r});
$$

the scalars $0$ and $1$ also solve $p^2=p$ but are excluded. The two idempotents are complementary, orthogonal and zero divisors,

$$
\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++},\qquad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--},\qquad \Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0,\qquad \Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1 .
$$

Each non-trivial root $Ζ$ of $+1$ carries the two idempotents $\Pi_{\mathrm{id},++}(Ζ)=\tfrac12(1+Ζ)$ and $\Pi_{\mathrm{id},--}(Ζ)=\tfrac12(1-Ζ)=1-\Pi_{\mathrm{id},++}(Ζ)$, a complete orthogonal pair whose difference is the root; the **halving map** $H(Ζ)=\tfrac12(1+Ζ)$ is a bijection from the non-trivial roots of $+1$ onto the idempotents, with inverse $H^{-1}(Q_{\mathrm{id}})=2Q_{\mathrm{id}}-1$, and the class $\{Ζ,-Ζ\}$ gives the same unordered pair. The scalar roots $\pm1$ give the excluded scalars $0$ and $1$.

Each idempotent $Q_{\mathrm{id}}$ carries the projector $P_{Q_{\mathrm{id}}}(\breve Q)=Q_{\mathrm{id}}\breve Q$, with $P_{Q_{\mathrm{id}}}^{2}=P_{Q_{\mathrm{id}}}$, $P_{+}+P_{-}=\mathrm{id}$ and $P_{+}P_{-}=0$; the explicit projections are $P_+(\breve Q) = (Q_t - iQ_r)\Pi_{\mathrm{id},++}$ and $P_-(\breve Q) = (Q_t + iQ_r)\Pi_{\mathrm{id},--}$, and they give the resolution of the identity and the decomposition $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$. The two lines are the two minimal ideals, and the standard pair is central, primitive and complete. The idempotents are non-Hermitian and are exchanged by the star; the excluded scalars $0$ and $1$ are Hermitian and fixed by it. The non-trivial idempotents are the primitive zero divisors, and every zero divisor is a nonzero complex multiple of one of them. The **tessarine sign** and the **star** both exchange the two non-trivial idempotents, $(\Pi_{\mathrm{id},++})_{\mathrm{ts}}=\Pi_{\mathrm{id},--}=\Pi_{\mathrm{id},++}^{*}$ and $(\Pi_{\mathrm{id},--})_{\mathrm{ts}}=\Pi_{\mathrm{id},++}=\Pi_{\mathrm{id},--}^{*}$, while only the bar fixes each idempotent, $\overline{\Pi_{\mathrm{id},++}}=\Pi_{\mathrm{id},++}$ and $\overline{\Pi_{\mathrm{id},--}}=\Pi_{\mathrm{id},--}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ | The reduced biquaternion algebra, with basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ |
| ${}^{*}=\bar{\cdot}\circ{}_{\mathrm{ts}}$ | The star, the intrinsic involution |
| $Ζ$ | A root of $+1$, $Ζ^{2}=1$ |
| $\mathcal{R}_{+1}=\{1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}\}$ | The four roots of $+1$, a group $(\mathbb{Z}/2\mathbb{Z})^{2}$ |
| $Ζ_{\pm}$ | The idempotent coordinates of the root $Ζ$ |
| $Q_{\mathrm{id}}$ | An idempotent, $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$ |
| Hermitian idempotent | An idempotent fixed by the star, $Q_{\mathrm{id}}^{*}=Q_{\mathrm{id}}$ |
| $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ | The standard idempotents |
| $\Pi_{\mathrm{id},++}(Ζ)=\tfrac12(1+Ζ),\quad \Pi_{\mathrm{id},--}(Ζ)=\tfrac12(1-Ζ)$ | The two idempotents carried by the root $Ζ$ |
| $\Pi_{\mathrm{id},++}(Ζ)+\Pi_{\mathrm{id},--}(Ζ)=1$, $\Pi_{\mathrm{id},++}(Ζ)\Pi_{\mathrm{id},--}(Ζ)=0$ | Completeness and orthogonality of the pair |
| $Ζ=\Pi_{\mathrm{id},++}(Ζ)-\Pi_{\mathrm{id},--}(Ζ)$ | The root as the difference of its pair |
| $H(Ζ)=\tfrac12(1+Ζ)$ | The halving map from the roots of $+1$ to the idempotents |
| $H^{-1}(Q_{\mathrm{id}})=2Q_{\mathrm{id}}-1$ | The inverse halving map |
| $P_{Q_{\mathrm{id}}}(\breve Q)=Q_{\mathrm{id}}\breve Q$ | The projector carried by an idempotent |
| $P_{+}+P_{-}=\mathrm{id}$ | The resolution of the identity |
| $\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$ | The direct sum, the two minimal ideals |

## Further Reading

- [Introduction to the Algebra of the Reduced Biquaternions](introduction-to-the-algebra-of-the-reduced-biquaternions.html), above this article in this category, for the algebra and the idempotent coordinates.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), above this article, for the action of the four maps on the idempotents.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), above this article, for the two lines the idempotents generate.
- [Annihilators of the Algebra of the Reduced Biquaternions](annihilators-of-the-algebra-of-the-reduced-biquaternions.html), above this article, for the annihilators of the idempotent lines.
- [Square Roots of Zero and the Nilpotents of the Algebra of the Reduced Biquaternions](square-roots-of-zero-and-the-nilpotents-of-the-algebra-of-the-reduced-biquaternions.html), below this article, for the companion equation $Ζ^{2}=0$.
- [Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions](ideals-and-peirce-decomposition-of-the-algebra-of-the-reduced-biquaternions.html), below this article in this category, for the full Peirce decomposition.
- [Square Roots of One and the Idempotents of the Split-Complex Algebra](square-roots-of-one-and-the-idempotents-of-the-split-complex-algebra.html), the real commutative case, where the same four-point pattern is read over $\mathbb{R}$.
- [Idempotents](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), the non-commutative counterpart, where the roots of $+1$ and the idempotents form larger families.
