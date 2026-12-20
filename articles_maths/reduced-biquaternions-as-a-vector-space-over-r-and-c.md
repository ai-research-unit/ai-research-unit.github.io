# __Reduced Biquaternions as a Vector Space over $\mathbb{R}$ and $\mathbb{C}$__

## Introduction

This article reads the reduced biquaternion space with its two scalar systems. Over the complex numbers it is a **two-dimensional** vector space on the basis $1,\vec u_{\mathrm r}$, and an element is a pair of complex coordinates; over the real numbers it is a **four-dimensional** space on the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, and an element is a quadruple of real coordinates. The two readings are the same set, and the passage from one to the other is the **change of scalars**: the complex reading is the real reading together with a distinguished real-linear operator $J$, the multiplication by the central imaginary $i$, of square $-\mathrm{id}$, and the real space is the realification of the complex one.

The article keeps the space and drops the product. Addition, the two scalar actions, the coordinate systems and the linear or antilinear character of the conjugations are what it fixes; the product is *Introduction to the Algebra of the Reduced Biquaternions*, and the four general products and the forms they carry are *The Four Products, Their Forms and Their Algebraic Norms*. The glyphs and the element $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ are those of *Algebra and Element Conventions*, §*The Elements and their Coefficients*, and of *Reduced Biquaternion Space*, above this article in this category.

**The results.** Over $\mathbb{C}$ the space has dimension two on the basis $1,\vec u_{\mathrm r}$, with the scalar action $\lambda(Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}})=\lambda Q_{\mathrm{sc}}+i\vec u_{\mathrm r}\lambda Q_{\mathrm{vect}}$; the two coordinates $Q_{\mathrm{sc}}$ and $Q_{\mathrm{vect}}$ are the **scalar part** and the **axis part**, the coefficients of $1$ and of $i\vec u_{\mathrm r}$. Over $\mathbb{R}$ the space has dimension four on the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, and the multiplication by $i$ is a real-linear operator $J$ with $J^{2}=-\mathrm{id}$ whose existence is what makes the complex reading possible. The realification multiplies the dimension by two, and the restriction of scalars halves it; the real reading carries two commuting square roots of $-\mathrm{id}$ behaving as diagonalisable-simultaneously operators only through the idempotent basis, and it carries the hyperbolic involution of the multiplication by $i\vec u_{\mathrm r}$. Of the four conjugations, the **tessarine sign** is complex-linear and the **bar**, the **star** and the **flat** are complex-antilinear; this is the clause that separates the first slot of the four products from the second.

## The Complex Vector Space

### Definition and Basis

**The reduced biquaternion space over $\mathbb{C}$ is two-dimensional, and its natural complex basis is the pair $1,\vec u_{\mathrm r}$.**

**Definition.** The reduced biquaternion space, read over the complex scalars, is the set
$$
\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}=\{\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}:Q_{\mathrm{sc}},Q_{\mathrm{vect}}\in\mathbb{C}\},
$$
with the addition of the algebra and the scalar action
$$
\lambda(Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}})=\lambda Q_{\mathrm{sc}}+i\vec u_{\mathrm r}\lambda Q_{\mathrm{vect}},\qquad\lambda\in\mathbb{C}.
$$

The space is **two-dimensional** over $\mathbb{C}$: the basis $\{1,i\vec u_{\mathrm r}\}$ is complex-linearly independent, and every element is a unique complex combination of its two members. The scalar action is the multiplication by the central imaginary $i$ extended by $\mathbb{C}$-linearity, and it is compatible with the product of the algebra, which is $\mathbb{C}$-bilinear.

**Proposition (the complex coordinates).** Every element has a unique expression $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ with $Q_{\mathrm{sc}},Q_{\mathrm{vect}}\in\mathbb{C}$; the pair $(Q_{\mathrm{sc}},Q_{\mathrm{vect}})$ is the **complex coordinate pair**, $Q_{\mathrm{sc}}$ is the **$\mathbb{C}$ scalar part** and $i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ the **axis part**; the algebra carries the one declared vector axis $\vec u_{\mathrm r}$, not the full three-direction vector sector.

*Proof.* Uniqueness is the linear independence of $1$ and $i\vec u_{\mathrm r}$ over $\mathbb{C}$: if $Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}=0$ then, applying the tessarine sign of *The Two Involutions and the Group of Involutions*, $Q_{\mathrm{sc}}-i\vec u_{\mathrm r}Q_{\mathrm{vect}}=0$, and adding the two gives $2Q_{\mathrm{sc}}=0$ and subtracting them gives $2i\vec u_{\mathrm r}Q_{\mathrm{vect}}=0$, so $Q_{\mathrm{sc}}=Q_{\mathrm{vect}}=0$. Existence is the definition of the space, and the naming of the two coordinates is that of *Algebra and Element Conventions*.

### The Idempotent Reading

**The same complex space is the direct sum of its two idempotent lines, and the idempotent coordinates are a second complex coordinate system on it.**

Because $\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}=1$ and $\Pi_{\mathrm{id},+}-\Pi_{\mathrm{id},-}=i\vec u_{\mathrm r}$ (*Reduced Biquaternion Space*), the basis $\{1,i\vec u_{\mathrm r}\}$ and the basis $\{\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}\}$ of the complex space are related by the invertible complex-linear change
$$
1=\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-},\qquad i\vec u_{\mathrm r}=\Pi_{\mathrm{id},+}-\Pi_{\mathrm{id},-},\qquad
\Pi_{\mathrm{id},+}=\tfrac12(1+i\vec u_{\mathrm r}),\qquad \Pi_{\mathrm{id},-}=\tfrac12(1-i\vec u_{\mathrm r}).
$$
In the idempotent basis the element $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ is
$$
\boxed{\; \breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-},\qquad Q_{\mathrm{id},+}=Q_{\mathrm{sc}}+Q_{\mathrm{vect}},\qquad Q_{\mathrm{id},-}=Q_{\mathrm{sc}}-Q_{\mathrm{vect}} \;},
$$
and the pair $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ is the **idempotent coordinate pair**. Both pairs are complex coordinate systems on the same two-dimensional complex space; they are exchanged by the invertible matrix $\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$, and the choice between them is a choice of basis and not of structure. The two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$ are complex lines of complex dimension one and real dimension two; they are the components of the direct product $\mathbb{C}\oplus\mathbb{C}$ of *Reduced Biquaternion Space*.

## The Real Vector Space

### The Real Basis

**Read over the real scalars the space is four-dimensional, and its natural real basis is the quadruple $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$.**

**Definition.** The reduced biquaternion space, read over the real scalars, is the set
$$
\mathbb{B}_{\mathrm{red}}=\{q_{\mathrm{sc}}+q'_{\mathrm{sc}}i+q_{\mathrm{vect}}i\vec u_{\mathrm r}+q'_{\mathrm{vect}}(-\vec u_{\mathrm r}):q_{\mathrm{sc}},q'_{\mathrm{sc}},q_{\mathrm{vect}},q'_{\mathrm{vect}}\in\mathbb{R}\},
$$
with the addition of the algebra and the scalar action $\lambda(Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}})=\lambda Q_{\mathrm{sc}}+i\vec u_{\mathrm r}\lambda Q_{\mathrm{vect}}$ for $\lambda\in\mathbb{R}$.

**Proposition (the real coordinates).** Every element is a unique real combination of $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$,
$$
\breve Q=q_{\mathrm{sc}}+q'_{\mathrm{sc}}i+q_{\mathrm{vect}}i\vec u_{\mathrm r}+q'_{\mathrm{vect}}(-\vec u_{\mathrm r}),\qquad q_{\mathrm{sc}},q'_{\mathrm{sc}},q_{\mathrm{vect}},q'_{\mathrm{vect}}\in\mathbb{R},
$$
and the quadruple $(q_{\mathrm{sc}},q'_{\mathrm{sc}},q_{\mathrm{vect}},q'_{\mathrm{vect}})$ is the **real coordinate quadruple**, which is the four-vector representation of *The Four-Vector Element Representation of the Reduced Biquaternions*.

*Proof.* The four elements $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ are real-linearly independent, since a real relation among them gives, in the complex coordinates, $Q_{\mathrm{sc}}=q_{\mathrm{sc}}+iq'_{\mathrm{sc}}=0$ and $Q_{\mathrm{vect}}=q_{\mathrm{vect}}+iq'_{\mathrm{vect}}=0$, hence the four reals vanish; and they span, because $Q_{\mathrm{sc}}$ and $Q_{\mathrm{vect}}$ are complex. The dimension is therefore four over $\mathbb{R}$.

### The Complex Structure

**The multiplication by the central imaginary $i$ is a real-linear operator $J$ of square $-\mathrm{id}$, and it is the operator that lets the four-dimensional real space be read as a complex plane.**

**Definition.** Let $J$ be the multiplication by $i$,
$$
J(\breve Q)=i\breve Q=iQ_{\mathrm{sc}}-\vec u_{\mathrm r}Q_{\mathrm{vect}}.
$$

**Proposition.** $J$ is $\mathbb{R}$-linear, it is $\mathbb{C}$-linear as well — it is the scalar action of $i$ itself and no new operator over $\mathbb{C}$ — and
$$
\boxed{\; J^{2}=-\mathrm{id} \;}.
$$

*Proof.* For $\lambda\in\mathbb{R}$, $J(\lambda \breve Q)=i\lambda \breve Q=\lambda i\breve Q=\lambda J(\breve Q)$, so $J$ is real-linear; and $J^{2}(\breve Q)=i(i\breve Q)=i^{2}\breve Q=-\breve Q$. It is $\mathbb{C}$-linear as well, $J(i\breve Q)=i^{2}\breve Q=-\breve Q=iJ(\breve Q)$, since $i$ is central and commutes with the scalar action; the point is that $i$ is the **scalar** imaginary, and $J$ **is** the scalar action of $i$, so as a complex map it is the scalar $i$ and not a new operator. The operator $J$ is the complex structure of the real reading.

The real space carries a second square root of $-\mathrm{id}$ that is not the scalar action: the multiplication by $-\vec u_{\mathrm r}$, written $J_{-\vec u_{\mathrm r}}$. It satisfies $J_{-\vec u_{\mathrm r}}^{2}=-\mathrm{id}$ and commutes with $J$, $JJ_{-\vec u_{\mathrm r}}=J_{-\vec u_{\mathrm r}}J=-\text{(multiplication by }i\vec u_{\mathrm r})$, and the product $JJ_{-\vec u_{\mathrm r}}$ is an involution. The two operators are the two square roots of $-\mathrm{id}$ that the algebra supplies, and they are simultaneous only through the idempotent basis, where the multiplication by $i$ acts as $i$ on each idempotent line; this is why the complex structure $J$ is unique as the **scalar** structure, while $J_{-\vec u_{\mathrm r}}$ is a second, non-scalar, complex structure.

### The Hyperbolic Involution

**The multiplication by $i\vec u_{\mathrm r}$ is a real-linear involution of square $+\mathrm{id}$, and its fixed and anti-fixed spaces are the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$.**

**Proposition.** Let $S$ be the multiplication by $i\vec u_{\mathrm r}$, $S(\breve Q)=i\vec u_{\mathrm r}\breve Q=i\vec u_{\mathrm r}Q_{\mathrm{sc}}+Q_{\mathrm{vect}}$. Then $S$ is $\mathbb{R}$-linear, $S^{2}=+\mathrm{id}$, and $S$ is the multiplication itself by the unit $i\vec u_{\mathrm r}$.

*Proof.* $S^{2}(\breve Q)=i\vec u_{\mathrm r}(i\vec u_{\mathrm r}\breve Q)=(i\vec u_{\mathrm r})^{2}\breve Q=\breve Q$. The operator is the restriction to the space of the left multiplication of *The Multiplication Operators of the Algebra of the Reduced Biquaternions*, below this article in this category, at the element $i\vec u_{\mathrm r}$.

The involution $S$ is **not** a conjugation in the sense of the four marks of the next article: it is the multiplication by an invertible element of the algebra and not an involution of the coefficient ring. The four conjugations — the bar, the tessarine sign, the star and the flat — are the subject of *The Two Involutions and the Group of Involutions*; here only their linear or antilinear character is used, and it is stated in §*Linear and Antilinear Maps*.

### The Realification and the Change of Scalars

**The passage from the complex reading to the real reading is the realification, it multiplies the dimension by two, and the passage back is the restriction of scalars, which halves it and keeps the complex structure.**

**Definition.** The **realification** of the complex space is the same set with the scalar action restricted to the reals; the **restriction of scalars** from $\mathbb{C}$ to $\mathbb{R}$ is that passage, and its inverse, the complexification of the real space, is the passage that inserts the operator $J$.

**Proposition (the dimensions).** The realification has real dimension twice the complex dimension,
$$
\boxed{\; \dim_{\mathbb{R}}\mathbb{B}_{\mathrm{red}}=2\dim_{\mathbb{C}}\mathbb{B}_{\mathrm{red}}=4 \;},
$$
and the passage is exactly the reading of the complex basis $\{1,i\vec u_{\mathrm r}\}$ on the real basis $\{1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}\}$, namely $1=1$ and $i\vec u_{\mathrm r}=i\vec u_{\mathrm r}$ with the two complex scalar coordinates split into four real ones by $Q_{\mathrm{sc}}=q_{\mathrm{sc}}+iq'_{\mathrm{sc}}$ and $Q_{\mathrm{vect}}=q_{\mathrm{vect}}+iq'_{\mathrm{vect}}$.

*Proof.* The real basis is obtained from the complex one by replacing each complex basis element by its real and imaginary parts: $1$ is already real, and $i\vec u_{\mathrm r}$ gives $i\vec u_{\mathrm r}$ and $-\vec u_{\mathrm r}$. The two complex coordinates $Q_{\mathrm{sc}},Q_{\mathrm{vect}}$ give the four real coordinates $(q_{\mathrm{sc}},q'_{\mathrm{sc}},q_{\mathrm{vect}},q'_{\mathrm{vect}})$ of the proposition on the real coordinates. The inverse passage is the insertion of $J$, which reads two real directions as one complex one.

**Remark (the ring-based readings are not this).** The realification and the complexification are passages between the two **field-based** readings of the same set. The set read as a module over the ring $\mathbb{B}_{\mathrm{red}}$ itself, with the scalar action the multiplication of the algebra, is a different object, and it is not part of this article. The warning is the one of the introduction, and the distinction is the same as in the biquaternion category between the complex vector space and the module over the algebra.

## The Coordinate Systems

**The same element is written in three coordinate systems, of four, two and four real or complex numbers, and they are the real, the complex and the idempotent readings of the space.**

| reading | basis | count | scalars | coordinates of $\breve Q$ |
|---|---|---|---|---|
| real | $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ | $4$ | $\mathbb{R}$ | $(q_{\mathrm{sc}},q'_{\mathrm{sc}},q_{\mathrm{vect}},q'_{\mathrm{vect}})$ |
| complex | $1,\vec u_{\mathrm r}$ | $2$ | $\mathbb{C}$ | $(Q_{\mathrm{sc}},Q_{\mathrm{vect}})$ |
| idempotent | $\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}$ | $2$ | $\mathbb{C}$ | $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ |

The first and the third are real- or complex-based readings of the same four real coordinates; the second and the third are two complex bases of the same two-dimensional complex space. The table is the reduced biquaternion instance of the coordinate table of *The Plain Bilinear Product*, with the quaternionic coordinate system absent because the algebra has no quaternionic factor.

## Linear and Antilinear Maps

**Of the four conjugations the tessarine sign is $\mathbb{C}$-linear and the bar, the star and the flat are $\mathbb{C}$-antilinear, and this is the clause that decides which slot of a product carries a conjugation.**

The conjugations are defined in *The Two Involutions and the Group of Involutions*; here only their action on the scalars is recorded. For $\lambda\in\mathbb{C}$ and $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$:
$$
\overline{\lambda \breve Q}=\bar\lambda\,\overline{\breve Q},\qquad
(\lambda \breve Q)_{\mathrm{ts}}=\lambda\,\breve Q_{\mathrm{ts}},\qquad
(\lambda \breve Q)^{*}=\bar\lambda\,\breve Q^{*},\qquad
(\lambda \breve Q)^{\flat}=\bar\lambda\,\breve Q^{\flat}.
$$

**Proof.** The bar conjugates the two complex coordinates, and the conjugate of a product of complex numbers is the product of the conjugates, so it is antilinear; the tessarine sign negates the second coordinate and leaves the first, $(\lambda Q_{\mathrm{sc}})-(\lambda Q_{\mathrm{vect}})i\vec u_{\mathrm r}=\lambda(Q_{\mathrm{sc}}-i\vec u_{\mathrm r}Q_{\mathrm{vect}})$, so it is linear; the star is the composite of the bar and the tessarine sign and is antilinear as the composite of an antilinear and a linear map; and the flat is $-{}^{*}$, which is antilinear as well since $-1$ is real.

**Corollary (which slot carries which conjugation).** A product whose first slot carries the tessarine sign and whose second slot carries the star,
$$
\breve Q_{\mathrm{ts},1}\breve Q_{2}\quad\text{and}\quad \breve Q_{\mathrm{ts},1}\breve Q_{2}^{*},
$$
is $\mathbb{C}$-**linear in the first** variable and, for the star, $\mathbb{C}$-**antilinear in the second**; a product whose first slot carries the identity is $\mathbb{C}$-linear in the first variable. This is the definitional clause of *The Four Products, Their Forms and Their Algebraic Norms*, and it is the reason the two sesquilinear products are the ones carrying the star.

The map $J$ of §*The Complex Structure* is the other side of the same coin: it is the real-linear operator of the complex structure, and it is the scalar action that the antilinear maps fail to commute with. The distinction *linear against antilinear* over $\mathbb{C}$ and the distinction *real structure against complex structure* are two readings of the same fact, and the corpus keeps both.

## The Remarkable Subspaces, Named

**The conjugations of the next article cut the real space into fixed and anti-fixed spaces, and this article names them only.**

The six fixed and anti-fixed spaces of the bar, the tessarine sign and the star are the **remarkable subspaces** of the space, and they are defined in *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*, which also give the decompositions they produce and the table of all of them. Three of them are read from the coordinates already fixed here:

- the fixed space of the **tessarine sign** is the **scalar line** $\mathbb{C}=\{A:A\in\mathbb{C}\}$, of real dimension two, spanned by $1,i$;
- the anti-fixed space of the **tessarine sign** is the **axis line**, of real dimension two, spanned by $i\vec u_{\mathrm r},-\vec u_{\mathrm r}$;
- the fixed space of the **bar** is the **real subalgebra** $\{a+bi\vec u_{\mathrm r}:a,b\in\mathbb{R}\}$, of real dimension two, the split-complex numbers inside $\mathbb{B}_{\mathrm{red}}$.

**Remark (the algebra is commutative, so its ring centre is not a proper subspace).** Unlike the biquaternion algebra, whose centre is the scalar line $\mathbb{C}e_t$ and one of its remarkable subspaces, the reduced biquaternion algebra is commutative, so its **ring centre is the whole algebra** and the scalar line is not its centre but its scalar line. Where the biquaternion category reads a *central* subspace, this category reads the **scalar line**, and the difference is taken up in *The Centre Subspace and the Vector Subspace*. The warning is stated here because it bears on every later use of the word *central*: in this category *central* names an element of the scalar line $\mathbb{C}$, or the property of commuting with everything, which here is shared by every element.

## Summary

Read over the complex scalars the reduced biquaternion space is two-dimensional on the basis $1,\vec u_{\mathrm r}$, with the scalar action $\lambda(Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}})=\lambda Q_{\mathrm{sc}}+i\vec u_{\mathrm r}\lambda Q_{\mathrm{vect}}$, and an element is the complex coordinate pair $(Q_{\mathrm{sc}},Q_{\mathrm{vect}})$ whose members are the scalar part $Q_{\mathrm{sc}}$ and the axis part $i\vec u_{\mathrm r}Q_{\mathrm{vect}}$. Read over the real scalars it is four-dimensional on the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, and an element is the real quadruple $(q_{\mathrm{sc}},q'_{\mathrm{sc}},q_{\mathrm{vect}},q'_{\mathrm{vect}})$. The two readings are the same set: the complex one is the real one together with the complex structure
$$
J(\breve Q)=i\breve Q,\qquad J^{2}=-\mathrm{id},
$$
and the passage between them is the realification and the restriction of scalars, which double and halve the dimension. The multiplication by $i\vec u_{\mathrm r}$ is a real-linear involution $S$, $S^{2}=+\mathrm{id}$, with the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$ as fixed and anti-fixed space; and the multiplication by $-\vec u_{\mathrm r}$ is a second non-scalar square root of $-\mathrm{id}$ commuting with $J$.

A second complex coordinate system is the idempotent one, $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, in which $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$ and the space is the direct sum of the two complex idempotent lines. Of the four conjugations the **tessarine sign** is $\mathbb{C}$-linear and the **bar**, the **star** and the **flat** are $\mathbb{C}$-antilinear, and this is the clause that decides which slot of each of the four general products carries a conjugation. The remarkable subspaces are named and not developed; the scalar line $\mathbb{C}$ plays in this category the role the centre $\mathbb{C}e_t$ plays in the biquaternion category, the algebra being commutative.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ | an element in the complex reading, $Q_{\mathrm{sc}},Q_{\mathrm{vect}}\in\mathbb{C}$ |
| $\lambda(Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}})=\lambda Q_{\mathrm{sc}}+i\vec u_{\mathrm r}\lambda Q_{\mathrm{vect}}$ | the complex scalar action |
| $(Q_{\mathrm{sc}},Q_{\mathrm{vect}})$ | the complex coordinate pair |
| $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ | the real basis |
| $(q_{\mathrm{sc}},q'_{\mathrm{sc}},q_{\mathrm{vect}},q'_{\mathrm{vect}})$ | the real coordinate quadruple, $Q_{\mathrm{sc}}=q_{\mathrm{sc}}+iq'_{\mathrm{sc}}$, $Q_{\mathrm{vect}}=q_{\mathrm{vect}}+iq'_{\mathrm{vect}}$ |
| $J$ | the multiplication by $i$, the complex structure, $J^{2}=-\mathrm{id}$ |
| $S$ | the multiplication by $i\vec u_{\mathrm r}$, the hyperbolic involution, $S^{2}=+\mathrm{id}$ |
| $J_{-\vec u_{\mathrm r}}$ | the multiplication by $-\vec u_{\mathrm r}$, a non-scalar complex structure, $J_{-\vec u_{\mathrm r}}^{2}=-\mathrm{id}$ |
| $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ | the idempotent basis, with $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$ |
| $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ | the idempotent coordinate pair |
| linear / antilinear | the action of the tessarine sign against that of the bar, the star and the flat |
| $\mathbb{C}$ | the scalar line, fixed space of the tessarine sign |

## Further Reading

- [Reduced Biquaternion Space](reduced-biquaternion-space.html), above this article in this category, for the algebra, the idempotents and the isomorphism $\mathbb{C}\oplus\mathbb{C}$.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), below this article, for the bar, the tessarine sign, the star and the flat and the group they generate.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), below this article, for the four general products and the clause that decides which slot carries a conjugation.
- [The Four-Vector Element Representation of the Reduced Biquaternions](the-four-vector-element-representation-of-the-reduced-biquaternions.html), for the real quadruple and the complex pair as element representations.
- [Conventions in Mathematics](algebra-and-element-conventions.html), §*The Elements and their Coefficients*, for the scalar part, the axis part and the two complex coordinates.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the coordinate systems of the non-commutative companion, whose quaternionic row is absent here.
