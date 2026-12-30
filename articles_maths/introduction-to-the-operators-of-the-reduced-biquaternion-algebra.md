# __Introduction to the Operators of the Reduced Biquaternion Algebra__

## Introduction

An **operator** on the reduced biquaternion algebra is an element of $\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})$, the four-dimensional complex vector space of the complex-linear maps of the algebra into itself. The operators that the corpus reads are not arbitrary: an element $\breve Q$ of the algebra produces them, by $\breve X\mapsto\breve Q\breve X$ on the left, by $\breve X\mapsto\breve X\breve Q$ on the right, or by $\breve X\mapsto\breve Q\breve X\breve P$ on both sides at once. This article is the lead of the operator block of the reduced category and it writes out, once and for all, the framework that the other articles of the block use: the **envelope**, the **two-sided operator**, the **Kronecker display**, the **coefficient matrix** and the **length**.

**The question of the article.** The algebra carries four general products, the plain bilinear, the tessarine bilinear, the plain sesquilinear and the tessarine sesquilinear, and each of them carries a scalar-part form and hence an adjoint. A reader may conclude from that list that the product *decides* the operator: that the association family, the signed inner conjugation family, the Hermitian adjoint family and the Krein family are four different families of operators sitting in the same ambient. **They are not.** The four products differ only in which involution is inserted in which slot, and an involution inserted in a slot changes the *pairing* and hence the *adjoint*, not the operator: the four adjoint families are one and the same set, the multiplication family
$$
\mathcal{T}=\{L_{\breve Q}\;:\;\breve Q\in\mathbb{B}_{\mathrm{red}}\}.
$$

**The results.**
1. The left and the right multiplication of an element coincide, $L_{\breve Q}=R_{\breve Q}$, and $\breve Q\mapsto L_{\breve Q}$ is a unital algebra isomorphism of $\mathbb{B}_{\mathrm{red}}$ onto the two-dimensional family $\mathcal{T}$.
2. For the four forms, the adjoint of $L_{\breve Q}$ is $L_{g(\breve Q)}$ with $g$ equal to the identity, the star, the tessarine sign and the bar; the four adjoints are the four elements of the Klein four-group of involutions read on the element, so the four operator families are the one family $\mathcal{T}$.
3. The envelope $\mathbb{B}_{\mathrm{red}}^{\mathrm e}=\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{red}}^{\mathrm{opp}}$ is the four-corner algebra $\mathbb{C}^{4}$; its map to $\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})\cong M_{2}(\mathbb{C})$ has a **two-dimensional kernel**, the ideal of the two **mixed corners**, and its image is the family $\mathcal{T}$, the two-dimensional diagonal subalgebra.
4. The two-sided operators are exactly the multiplications; the ambient is four-dimensional and splits as $\mathcal{T}\oplus\mathbb{C}\sigma_{1}\oplus\mathbb{C}\sigma_{3}$.
5. The Kronecker display $\mathsf K(\breve Q,\breve P)=\mathsf M(\breve P)^{\mathsf T}\otimes\mathsf M(\breve Q)$ is a four-by-four matrix of trace $4Q_tP_t$, determinant $\langle\breve Q\rangle_{\mathrm{ts}}^{2}\langle\breve P\rangle_{\mathrm{ts}}^{2}$ and rank in $\{0,1,2,4\}$; it records the pair up to the one scaling $(\breve Q,\breve P)\mapsto(\lambda\breve Q,\lambda^{-1}\breve P)$, and the two-sided operator records the product alone.
6. The coefficient matrix of an operator in the basis $L_{e_{\mu}}R_{e_{\nu}}$ is defined modulo a two-dimensional space of relations, $\alpha-\delta=0$ and $\beta+\gamma=0$.
7. The length is $0$ or $1$ inside $\mathcal{T}$ and is undefined outside it, because the family is a subspace and not a cone.

**The boundaries.** The multiplication operators themselves, their kernels, spectra, norms and adjoints, are *The Multiplication Operators of the Algebra of the Reduced Biquaternions*, which follows this article. The elements, the idempotents and the involutions are *Reduced Biquaternion Space* and *The Two Involutions and the Group of Involutions*; the four products and the four forms are *The Four Products, Their Forms and Their Algebraic Norms* and *The Forms of the Algebra of the Reduced Biquaternions*, whose compatibility identity $(L_{\breve Q})^{H}=L_{\breve Q^{*}}$ is proved here as the second row of the adjoint table; the four strata that the operators restrict to are *The Four Strata of the Reduced Biquaternion Algebra*. The article is pure algebra.

**Notation.** The element is $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ with $Q_t,Q_r\in\mathbb{C}$, the relations $i^{2}=-1$, $\vec u_{\mathrm r}^{2}=-1$ and $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$; the idempotents are $\Pi_{\mathrm{id},++}=\frac12(1+i\vec u_{\mathrm r})$ and $\Pi_{\mathrm{id},--}=\frac12(1-i\vec u_{\mathrm r})$, with $Q_{\pm}=Q_t\mp iQ_r$ and $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$; $\mathrm{Sc}$ is the coefficient of $1$. The basis of the algebra over $\mathbb{C}$ is $e_{1}=1$, $e_{2}=\vec u_{\mathrm r}$. The four maps are the bar, the tessarine sign ${}_{\mathrm{ts}}$, the star ${}^{*}$ and the flat, as in *The Two Involutions and the Group of Involutions*. The four forms are $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{*}$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ and $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ of *The Four Products, Their Forms and Their Algebraic Norms*. The ambient is $\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})\cong M_{2}(\mathbb{C})$ in the basis $e_{1},e_{2}$, and $\mathsf M(\breve Q)$ is the matrix of $L_{\breve Q}$ in that basis.

## The Two Multiplications of an Element Coincide

**Definition (the left and the right multiplication).** For $\breve Q\in\mathbb{B}_{\mathrm{red}}$, the **left multiplication** and the **right multiplication** are the maps
$$
L_{\breve Q}:\breve X\mapsto\breve Q\breve X,  \qquad R_{\breve Q}:\breve X\mapsto\breve X\breve Q .
$$
Both are $\mathbb{C}$-linear because the product is $\mathbb{C}$-bilinear, so $L_{\breve Q},R_{\breve Q}\in\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})$.

**Theorem (the two multiplications coincide).** For every $\breve Q$,
$$
L_{\breve Q}=R_{\breve Q}.
$$

*Proof.* The multiplication of $\mathbb{B}_{\mathrm{red}}$ is commutative, $\breve Q\breve X=\breve X\breve Q$ for all $\breve X$, so the two maps agree on every element of the carrier.

The operator of an element is therefore **one** operator and not two, and it carries two notations. This is the single point in which the operator theory of this category is shorter than that of a non-commutative algebra: there, $L_{\breve Q}$ and $R_{\breve Q}$ are two different elements of the ambient and the pair generates a two-sided algebra; here the pair is one element and the two-sided operator of the pair is the multiplication of the product.

**Proposition (the functional identities).** For all $\breve Q,\breve P$,
$$
L_{\breve Q+\breve P}=L_{\breve Q}+L_{\breve P},  \qquad L_{\lambda\breve Q}=\lambda L_{\breve Q},  \qquad L_{\breve Q\breve P}=L_{\breve Q}L_{\breve P},  \qquad L_{1}=\mathrm I,  \qquad L_{\breve Q}(1)=\breve Q .
$$

*Proof.* Each identity is the distributivity, the associativity or the unitality of the multiplication of the algebra, read on an arbitrary argument $\breve X$: $(\breve Q+\breve P)\breve X=\breve Q\breve X+\breve P\breve X$; $(\lambda\breve Q)\breve X=\lambda(\breve Q\breve X)$; $(\breve Q\breve P)\breve X=\breve Q(\breve P\breve X)$; $1\cdot\breve X=\breve X$; and $\breve Q\cdot1=\breve Q$.

**Corollary ($\breve Q\mapsto L_{\breve Q}$ is a faithful representation).** The map $\breve Q\mapsto L_{\breve Q}$ is an injective unital $\mathbb{C}$-algebra homomorphism of $\mathbb{B}_{\mathrm{red}}$ into $\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})$. Its image is a two-dimensional **commutative** subalgebra of the four-dimensional ambient.

*Proof.* The map is linear and multiplicative by the proposition, it carries $1$ to $\mathrm I$, and $L_{\breve Q}=0$ gives $\breve Q=L_{\breve Q}(1)=0$, so it is injective. Its image is spanned by $\mathrm I=L_{1}$ and $L_{\vec u_{\mathrm r}}$, hence is two-dimensional and commutative.

**Definition (the multiplication family).** The image of the representation is written
$$
\mathcal{T}=\{L_{\breve Q}\;:\;\breve Q\in\mathbb{B}_{\mathrm{red}}\}=\mathbb{C}\{\mathrm I,\Omega\},  \qquad \Omega=L_{\vec u_{\mathrm r}}=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix},
$$
where $\Omega$ is the matrix of $L_{\vec u_{\mathrm r}}$ in the basis $e_{1},e_{2}$. The elements of $\mathcal{T}$ are the **multiplication operators**, and $\mathcal{T}$ is the **multiplication family**.

**The matrix display.** In the basis $e_{1}=1,e_{2}=\vec u_{\mathrm r}$ the operator $L_{\breve Q}$ has the matrix
$$
\mathsf M(\breve Q)=\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix},
$$
the first column being the coordinates of $L_{\breve Q}(1)=\breve Q$ and the second those of $L_{\breve Q}(\vec u_{\mathrm r})=Q_t\vec u_{\mathrm r}-Q_r$. The display $\mathsf M$ is the same map as $L$, written in coordinates: $\mathsf M(\breve Q)\mathsf M(\breve P)=\mathsf M(\breve Q\breve P)$, $\mathsf M(1)=\mathrm I_{2}$, and $\mathsf M(\vec u_{\mathrm r})=\Omega$.

## The Four Adjoints of a Multiplication Operator

The four forms of the algebra are the scalar parts of the four general products, $\langle X,Y\rangle_{(g_{1},g_{2})}=\mathrm{Sc}\bigl(g_{1}(X)\,g_{2}(Y)\bigr)$ with $g_{1}\in\{\mathrm{id},{}_{\mathrm{ts}}\}$ in the first slot and $g_{2}\in\{\mathrm{id},{}^{*}\}$ in the second; they are $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{*}$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ and $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ in the order $(\mathrm{id},\mathrm{id})$, $(\mathrm{id},{}^{*})$, $({}_{\mathrm{ts}},\mathrm{id})$, $({}_{\mathrm{ts}},{}^{*})$. All four are non-degenerate, so each of them defines an adjoint.

**Definition (the adjoint in a form).** For a form $\langle\cdot,\cdot\rangle_{g}$ and a complex-linear operator $A$, the **adjoint** $A^{(g)}$ is the complex-linear operator defined by
$$
\langle AX,Y\rangle_{g}=\langle X,A^{(g)}Y\rangle_{g}\qquad\text{for all }X,Y\in\mathbb{B}_{\mathrm{red}},
$$
the form being extended conjugate-linearly in the slots in which it is sesquilinear \(\) and linearly in the slots in which it is bilinear, so that the adjoint is complex-linear in all four cases. The adjoint exists and is unique because the form is non-degenerate.

**Theorem (the four adjoints of a multiplication).** For every $\breve Q$ and the four forms,
$$
\bigl(L_{\breve Q}\bigr)^{(\mathrm{id},\mathrm{id})}=L_{\breve Q},\qquad
\bigl(L_{\breve Q}\bigr)^{(\mathrm{id},{}^{*})}=L_{\breve Q^{*}},\qquad
\bigl(L_{\breve Q}\bigr)^{({}_{\mathrm{ts}},\mathrm{id})}=L_{\breve Q_{\mathrm{ts}}},\qquad
\bigl(L_{\breve Q}\bigr)^{({}_{\mathrm{ts}},{}^{*})}=L_{\bar Q},
$$
where $\bar Q$ is the bar of *The Two Involutions and the Group of Involutions*, $(Q_t+Q_r\vec u_{\mathrm r})^{*}=\bar Q_t+\bar Q_r\vec u_{\mathrm r}$, $(Q_t+Q_r\vec u_{\mathrm r})_{\mathrm{ts}}=Q_t-Q_r\vec u_{\mathrm r}$, and $\overline{Q_t+Q_r\vec u_{\mathrm r}}=\bar Q_t-\bar Q_r\vec u_{\mathrm r}$. In the general slot notation, the adjoint of $L_{\breve Q}$ in the form $(g_{1},g_{2})$ is
$$
\bigl(L_{\breve Q}\bigr)^{(g_{1},g_{2})}=L_{g_{2}^{-1}g_{1}(\breve Q)} .
$$

*Proof.* Each of the four maps is an algebra automorphism of $\mathbb{B}_{\mathrm{red}}$, because the algebra is commutative: $g(\breve Q\breve X)=g(\breve Q)g(\breve X)$ for $g\in\{\mathrm{id},{}_{\mathrm{ts}},{}^{*},\bar{\cdot}\}$. So for all $X,Y$
$$
\langle \breve QX,Y\rangle_{(g_{1},g_{2})}=\mathrm{Sc}\bigl(g_{1}(\breve Q)\,g_{1}(X)\,g_{2}(Y)\bigr)
=\mathrm{Sc}\bigl(g_{1}(X)\,g_{2}(R)\,g_{2}(Y)\bigr)=\langle X,RY\rangle_{(g_{1},g_{2})}
$$
exactly when $g_{2}(R)=g_{1}(\breve Q)$, that is $R=g_{2}^{-1}g_{1}(\breve Q)$; the equality for all $X,Y$ is equivalent to that identity because the form is non-degenerate, and the map $R\mapsto\langle X,RY\rangle_{(g_{1},g_{2})}$ is injective for the same reason. The four cases of $g_{2}^{-1}g_{1}$ for $g_{1}\in\{\mathrm{id},{}_{\mathrm{ts}}\}$, $g_{2}\in\{\mathrm{id},{}^{*}\}$ are $\mathrm{id}$, ${}^{*}$, ${}_{\mathrm{ts}}$ and ${}^{*}{}_{\mathrm{ts}}$, and the composite ${}^{*}\circ{}_{\mathrm{ts}}$ is the bar, by the Klein four-group of *The Two Involutions and the Group of Involutions*: $(Q_t+Q_r\vec u_{\mathrm r})^{*}=(\overline{Q_t-Q_r\vec u_{\mathrm r}})$ read from $(Q_t+Q_r\vec u_{\mathrm r})^{*}=\bar Q_t+\bar Q_r\vec u_{\mathrm r}$ gives the element $\bar Q_t-\bar Q_r\vec u_{\mathrm r}=\bar Q$.

The four adjoints so obtained are the four elements of the **Klein four-group** $\{\mathrm{id},{}^{*},{}_{\mathrm{ts}},\bar{\cdot}\}$ read on $\breve Q$. Every one of the four is a multiplication, so the adjoint of a multiplication in each of the four forms is a multiplication: **$\mathcal{T}$ is closed under all four adjoints.**

**Corollary (the four families coincide).** For each of the four forms let $\mathcal{F}_{g}$ be the family of adjoints $\{A^{(g)}:A\in\mathcal{T}\}$ of the multiplication family. Then
$$
\mathcal{F}_{(\mathrm{id},\mathrm{id})}=\mathcal{F}_{(\mathrm{id},{}^{*})}=\mathcal{F}_{({}_{\mathrm{ts}},\mathrm{id})}=\mathcal{F}_{({}_{\mathrm{ts}},{}^{*})}=\mathcal{T} .
$$

*Proof.* By the theorem, $\mathcal{F}_{(g_{1},g_{2})}=\{L_{g_{2}^{-1}g_{1}(\breve Q)}\}$, and the map $\breve Q\mapsto g_{2}^{-1}g_{1}(\breve Q)$ is a bijection of $\mathbb{B}_{\mathrm{red}}$ onto itself, its inverse being the same map (the group has exponent two). So the family is $\{L_{\breve R}:\breve R\in\mathbb{B}_{\mathrm{red}}\}=\mathcal{T}$.

**The reading of the corollary.** The product decides the **form** and hence the **name of the adjoint**, and it decides nothing about the family of operators: the four operator families of the four products are the one family $\mathcal{T}$, and the adjective that distinguishes them belongs to the pairing. What the element decides is the operator $L_{\breve Q}$; what the choice of form decides is which of the four conjugates of the element is called its adjoint. In the ambient the four adjoint operations are the four operations $A\mapsto A^{[g]}$ on $\mathcal{T}$ given by the Klein group, and they are all the restriction of the adjoint operation of the ambient with respect to the corresponding form.

**The fixed elements.** An element $\breve Q$ is **self-adjoint** for the form $g$ when $L_{\breve Q}=L_{\breve Q}^{(g)}$, that is when $g(\breve Q)=\breve Q$. The plain bilinear form imposes no condition; the plain sesquilinear form has the fixed space $\{\breve Q:Q_t,Q_r\in\mathbb{R}\}=\mathbb{R}\oplus\mathbb{R}\vec u_{\mathrm r}$; the tessarine bilinear form has the fixed space $\{\breve Q:Q_r=-Q_r\}=\mathbb{C}\cdot1$, the scalar line; and the definite form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ has the fixed space $\{\breve Q:Q_t\in\mathbb{R},\ Q_r\in i\mathbb{R}\}=\mathbb{R}\oplus i\mathbb{R}\vec u_{\mathrm r}$, the slice $q_t+iq'_r\vec u_{\mathrm r}$ of the Hermitian elements. The four fixed spaces intersect in the real line $\mathbb{R}$: the element $\breve Q$ is self-adjoint in all four forms at once exactly when $\breve Q$ is real.

*Proof.* $\breve Q^{*}=\breve Q$ is $\bar Q_t+\bar Q_r\vec u_{\mathrm r}=Q_t+Q_r\vec u_{\mathrm r}$, that is $Q_t,Q_r\in\mathbb{R}$; $\breve Q_{\mathrm{ts}}=\breve Q$ is $Q_t-Q_r\vec u_{\mathrm r}=Q_t+Q_r\vec u_{\mathrm r}$, that is $Q_r=0$; $\bar Q=\breve Q$ is $\bar Q_t-\bar Q_r\vec u_{\mathrm r}=Q_t+Q_r\vec u_{\mathrm r}$, that is $Q_t\in\mathbb{R}$ and $Q_r\in i\mathbb{R}$; and $g=\mathrm{id}$ is no condition. The intersection of $\mathbb{R}^{2}$, $\mathbb{C}\cdot1$ and $\mathbb{R}\oplus i\mathbb{R}\vec u_{\mathrm r}$ inside $\mathbb{C}\cdot1\oplus\mathbb{C}\vec u_{\mathrm r}$ is $\mathbb{R}$.

## The Envelope

**Definition (the envelope).** The **envelope** of the reduced biquaternion algebra is
$$
\mathbb{B}_{\mathrm{red}}^{\mathrm e}=\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{red}}^{\mathrm{opp}},
$$
with the left action on the algebra
$$
(a\otimes b)\cdot x=a\,x\,b,\qquad a,b,x\in\mathbb{B}_{\mathrm{red}},
$$
and the **structure map** $\rho:\mathbb{B}_{\mathrm{red}}^{\mathrm e}\to\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})$ is the map that this action defines. The product in the envelope is $(a\otimes b)(a'\otimes b')=aa'\otimes b'b$.

**Proposition ($\rho$ is a homomorphism and $\rho(a\otimes b)=L_{ab}$).** The map $\rho$ is a unital $\mathbb{C}$-algebra homomorphism, and on a pure tensor
$$
\rho(a\otimes b)(x)=a\,x\,b=ab\,x=L_{ab}(x),
$$
so $\rho(a\otimes b)=L_{ab}$; in particular $\rho(1\otimes1)=\mathrm I$ and $\rho$ is surjective onto $\mathcal{T}$.

*Proof.* $\rho$ is linear by construction and multiplicative, since the algebra is commutative:
$\rho\bigl((a\otimes b)(a'\otimes b')\bigr)=\rho(aa'\otimes b'b)=L_{aa'b'b}=L_{ab}\,L_{a'b'}=\rho(a\otimes b)\,\rho(a'\otimes b')$, using $L_{\breve Q\breve P}=L_{\breve Q}L_{\breve P}$ and the commutativity for the reordering of the four factors. On a pure tensor, $(a\otimes b)\cdot x=axb=(ab)x$ by associativity and commutativity. $\rho$ is onto $\mathcal{T}$ because every $L_{\breve Q}$ is $\rho(\breve Q\otimes 1)$.

**Theorem (the envelope is the four-corner algebra).** $\mathbb{B}_{\mathrm{red}}^{\mathrm e}\cong\mathbb{C}^{4}$ as a commutative $\mathbb{C}$-algebra. Its four primitive idempotents are the corners
$$
\mathsf c_{++}=\Pi_{\mathrm{id},++}\otimes\Pi_{\mathrm{id},++},\qquad
\mathsf c_{+-}=\Pi_{\mathrm{id},++}\otimes\Pi_{\mathrm{id},--},\qquad
\mathsf c_{-+}=\Pi_{\mathrm{id},--}\otimes\Pi_{\mathrm{id},++},\qquad
\mathsf c_{--}=\Pi_{\mathrm{id},--}\otimes\Pi_{\mathrm{id},--},
$$
with $\mathsf c_{\alpha\beta}\mathsf c_{\gamma\delta}=\delta_{\alpha\gamma}\delta_{\beta\delta}$ for $\alpha,\beta,\gamma,\delta\in\{+,-\}$ and $\sum_{\alpha,\beta}\mathsf c_{\alpha\beta}=1$.

*Proof.* $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$ is the algebra $\mathbb{C}\times\mathbb{C}$, so the tensor product has the basis of the four products $\Pi_{\mathrm{id},\alpha\alpha}\otimes\Pi_{\mathrm{id},\beta\beta}$ of the two primitive idempotents of each factor; these four satisfy $\mathsf c_{\alpha\beta}\mathsf c_{\gamma\delta}=\delta_{\alpha\gamma}\delta_{\beta\delta}$ because $\Pi_{\mathrm{id},\rho\rho}\Pi_{\mathrm{id},\sigma\sigma}=\delta_{\rho\sigma}\Pi_{\mathrm{id},\rho\rho}$ and the tensor product is over $\mathbb{C}$. A product of two primitive idempotents that are not equal in both slots is $0$, so the four are orthogonal; they are primitive, they sum to $(\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--})\otimes(\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--})=1\otimes1$, and a commutative algebra with a basis of four orthogonal primitive idempotents is $\mathbb{C}^{4}$.

**Theorem (the kernel and the image of the structure map).** The kernel of $\rho$ is the ideal generated by the two **mixed corners** $\mathsf c_{+-}$ and $\mathsf c_{-+}$,
$$
\ker\rho=\mathbb{C}\mathsf c_{+-}\oplus\mathbb{C}\mathsf c_{-+},
$$
of complex dimension two; the image is the family $\mathcal{T}$, of complex dimension two; and $\rho$ induces an algebra isomorphism $\mathbb{B}_{\mathrm{red}}^{\mathrm e}/\ker\rho\cong\mathbb{B}_{\mathrm{red}}$, the quotient map being the multiplication $\mu:a\otimes b\mapsto ab$.

*Proof.* On the corners, $\rho(\mathsf c_{\alpha\beta})=L_{\Pi_{\mathrm{id},\alpha\alpha}\Pi_{\mathrm{id},\beta\beta}}$; the product of the two idempotents is $\Pi_{\mathrm{id},++}$ when $\alpha=\beta=+$, $\Pi_{\mathrm{id},--}$ when $\alpha=\beta=-$, and $0$ when $\alpha\neq\beta$. So $\rho$ kills the two mixed corners and sends the two diagonal corners to $L_{\Pi_{\mathrm{id},++}}$ and $L_{\Pi_{\mathrm{id},--}}$, which are the two rank-one projections onto the idempotent lines. The kernel, which contains the mixed plane, has dimension $4-\dim\mathcal{T}=2$ by the proposition, hence is exactly that plane; and $\rho$ factors through $\mu$ because $\rho(a\otimes b)=L_{ab}=L_{\mu(a\otimes b)}$, with $\mu$ surjective and $\ker\mu=\ker\rho$.

**Corollary (the image is the diagonal subalgebra).** In the idempotent basis the two diagonal corners are the two rank-one projections
$$
\rho(\mathsf c_{++})=\operatorname{diag}(1,0),  \qquad \rho(\mathsf c_{--})=\operatorname{diag}(0,1),
$$
and the image $\mathcal{T}$ is the **diagonal subalgebra** of $M_{2}(\mathbb{C})$ in that basis. In the basis $e_{1},e_{2}$ it is $\mathbb{C}\{\mathrm I_{2},\Omega\}$, a maximal commutative unital subalgebra of the ambient.

*Proof.* $L_{\Pi_{\mathrm{id},++}}$ acts on $\Pi_{\mathrm{id},++}$ by $1$ and on $\Pi_{\mathrm{id},--}$ by $0$, hence is the first diagonal matrix; $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$ gives the second. The two diagonal matrices span the diagonal subalgebra, and a two-dimensional commutative subalgebra generated by $\mathrm I_{2}$ is its own commutant: a matrix commuting with $\Omega$ is of the form $\begin{pmatrix}a&b\\-b&a\end{pmatrix}$, and commutativity with $\mathrm I_{2}$ adds nothing, so the commutant of $\mathcal{T}$ in $M_{2}(\mathbb{C})$ is $\mathcal{T}$.

## The Two-Sided Operator

**Definition (the two-sided operator).** An operator $T\in\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})$ is a **two-sided operator** when it lies in the image of the envelope, that is when there is $w\in\mathbb{B}_{\mathrm{red}}^{\mathrm e}$ with $T=\rho(w)$, equivalently when there is a finite sum
$$
T=\sum_{k}L_{\breve Q_{k}}R_{\breve P_{k}} .
$$
The **operator** of a pair is the elementary two-sided operator $L_{\breve Q}R_{\breve P}$, and the two-sided operators form the family $\mathcal{T}$.

**Theorem (the two-sided operators are the multiplications).** For all $\breve Q,\breve P$,
$$
L_{\breve Q}R_{\breve P}=L_{\breve Q\breve P},
$$
and the set of two-sided operators of the ambient is exactly $\mathcal{T}=\{L_{\breve R}\}$.

*Proof.* $L_{\breve Q}R_{\breve P}(x)=\breve Q(x\breve P)=(\breve Q\breve P)x$ by associativity and commutativity; hence each elementary two-sided operator is a multiplication, and a sum of multiplications is a multiplication by linearity, so the two-sided operators lie in $\mathcal{T}$. Conversely every $L_{\breve R}$ is $L_{\breve R}R_{1}=L_{\breve R}$ by the same identity with $\breve P=1$, so every element of $\mathcal{T}$ is a two-sided operator.

**The reading of the theorem.** The ambient is four-dimensional over $\mathbb{C}$ and the two-sided family is two-dimensional; the ambient splits
$$
M_{2}(\mathbb{C})=\mathcal{T}\oplus\mathbb{C}\sigma_{1}\oplus\mathbb{C}\sigma_{3},\qquad
\sigma_{1}=\begin{pmatrix}0&1\\ 1&0\end{pmatrix},\quad \sigma_{3}=\begin{pmatrix}1&0\\ 0&-1\end{pmatrix},
$$
the two lines $\mathbb{C}\sigma_{1}$ and $\mathbb{C}\sigma_{3}$ being the traceless symmetric directions, which are not two-sided operators. So the two-sided operators are half the ambient, and the complement is two lines. The table of the three directions, with $\Omega=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}$,

$$
\begin{pmatrix}a&b\\ c&d\end{pmatrix}=\tfrac{a+d}{2}\,\mathrm I_{2}+\tfrac{c-b}{2}\,\Omega+\tfrac{b+c}{2}\,\sigma_{1}+\tfrac{a-d}{2}\,\sigma_{3},
$$

records the split in coordinates: the two-sided operators are the matrices with $b+c=0$ and $a-d=0$, that is $c=-b$ and $d=a$, the matrices of the form $\begin{pmatrix}a&b\\-b&a\end{pmatrix}$.

**Proposition (the product of two-sided operators).** The two-sided operators form a commutative unital subalgebra $\mathcal{T}$ of the ambient, closed under products, sums and scalar multiples, isomorphic to $\mathbb{B}_{\mathrm{red}}$; the group of its invertible elements is $\{L_{\breve Q}:\breve Q\text{ invertible}\}=\{L_{\breve Q}:Q_+Q_-\neq0\}$, of two connected components over $\mathbb{C}$.

*Proof.* The closure under sums and scalars is the linearity of $\breve Q\mapsto L_{\breve Q}$; the closure under products is $L_{\breve Q}L_{\breve P}=L_{\breve Q\breve P}$; the unitality is $L_{1}=\mathrm I$; the isomorphism is the corollary of the previous section; and $L_{\breve Q}$ is invertible exactly when there is $\breve P$ with $L_{\breve Q\breve P}=\mathrm I$, that is $\breve Q\breve P=1$, that is $Q_+Q_-\neq0$ by the criterion of *Norm and Invertibility in the Algebra of the Reduced Biquaternions*.

## The Kronecker Display

**Definition (the Kronecker display).** For a pair $(\breve Q,\breve P)$, the **Kronecker display** is the four-by-four matrix
$$
\mathsf K(\breve Q,\breve P)=\mathsf M(\breve P)^{\mathsf T}\otimes\mathsf M(\breve Q),
$$
the Kronecker product of the display of $\breve P$ transposed and the display of $\breve Q$. Since the transpose of $\mathsf M(\breve P)$ is $\mathsf M(\breve P_{\mathrm{ts}})$, the display is the honest Kronecker product $\mathsf M(\breve P_{\mathrm{ts}})\otimes\mathsf M(\breve Q)$ of two matrices of the family.

**Theorem (the invariants of the display).** For all $\breve Q,\breve P$,
$$
\operatorname{tr}\mathsf K(\breve Q,\breve P)=4Q_tP_t,\qquad
\det\mathsf K(\breve Q,\breve P)=\langle\breve Q\rangle_{\mathrm{ts}}^{2}\langle\breve P\rangle_{\mathrm{ts}}^{2},\qquad
\operatorname{rank}\mathsf K(\breve Q,\breve P)=\operatorname{rank}\mathsf M(\breve Q)\cdot\operatorname{rank}\mathsf M(\breve P),
$$
with $\operatorname{rank}\mathsf M(\breve Q)\in\{0,1,2\}$ the number of nonvanishing eigenvalues $Q_+,Q_-$, so that $\operatorname{rank}\mathsf K\in\{0,1,2,4\}$ and all four values are attained.

*Proof.* The trace of a Kronecker product is the product of the traces, $\operatorname{tr}\mathsf M(\breve Q)=2Q_t$, hence $4Q_tP_t$. The determinant of a Kronecker product of two $2\times2$ matrices is $(\det)^{\mathsf T}$-free: $\det(A\otimes B)=(\det A)^{2}(\det B)^{2}$; and $\det\mathsf M(\breve Q)=Q_t^{2}+Q_r^{2}=\langle\breve Q\rangle_{\mathrm{ts}}$, the multiplicative algebraic norm. The rank is the product of the ranks, and $\mathsf M(\breve Q)$ is of rank $2$ when $Q_+Q_-\neq0$, of rank $1$ when exactly one eigenvalue vanishes, of rank $0$ at $\breve Q=0$. The values $0,1,2,4$ are attained by $(0,1)$, $(\Pi_{\mathrm{id},++},1)$, $(1,\Pi_{\mathrm{id},++})$ and $(1,1)$.

**Theorem (the multiplicative property and the fibre of the display).** The display is a representation of the product semigroup,
$$
\mathsf K(\breve Q,\breve P)\,\mathsf K(\breve Q',\breve P')=\mathsf K(\breve Q\breve Q',\breve P\breve P').
$$
It vanishes exactly when $\breve Q=0$ or $\breve P=0$, and for nonzero pairs
$$
\mathsf K(\breve Q,\breve P)=\mathsf K(\breve Q',\breve P')\iff \exists\,\lambda\in\mathbb{C}^{\times}:\ \breve Q'=\lambda\breve Q,\quad \breve P'=\lambda^{-1}\breve P .
$$
So the display records the pair **up to the one scaling** $(\breve Q,\breve P)\mapsto(\lambda\breve Q,\lambda^{-1}\breve P)$, a torus of complex dimension one, and it records the product $\breve Q\breve P$ exactly.

*Proof.* The multiplicativity is the multiplicativity of the Kronecker product and $\mathsf M(\breve Q)\mathsf M(\breve Q')=\mathsf M(\breve Q\breve Q')$. The vanishing is $\mathsf M(\breve P)^{\mathsf T}\otimes\mathsf M(\breve Q)=0$ if and only if one factor vanishes, that is if and only if $\breve P=0$ or $\breve Q=0$. For the fibre, the standard identity $A\otimes B=A'\otimes B'$ for nonzero matrices forces $A'=\lambda A$, $B'=\lambda^{-1}B$: the four-by-four array of a nonzero Kronecker product determines each factor up to a common scalar, and the scalar of one factor is the inverse of the scalar of the other because the product of the two scalars times $A\otimes B$ is the array itself. In the present case $A=\mathsf M(\breve P)^{\mathsf T}$ and $B=\mathsf M(\breve Q)$ lie in the family, and the family is closed under multiplication by scalars, so $\lambda \mathsf M(\breve Q)=\mathsf M(\lambda\breve Q)$ and $\lambda^{-1}\mathsf M(\breve P)^{\mathsf T}=\mathsf M(\lambda^{-1}\breve P)^{\mathsf T}$. The product $\breve Q\breve P$ is invariant under the scaling, so the display determines the product.

**The reading.** The two-sided operator $L_{\breve Q\breve P}$ is the record of the product, an element of the two-dimensional family; the Kronecker display is the record of the pair modulo one complex scaling, an element of the four-dimensional matrix space of a pair of elements of the family. The display is the faithful record of the *ordered pair* only after one complex parameter is factored out, and this is the exact measure of what the Kronecker display adds over the two-sided operator: one complex parameter.

## The Coefficient Matrix

**Definition (the basis products and the coefficient matrix).** Let $e_{1}=1$, $e_{2}=\vec u_{\mathrm r}$ be the basis of the algebra. The four **basis products** are the operators $L_{e_{\mu}}R_{e_{\nu}}$, $\mu,\nu\in\{1,2\}$, and for an operator $T$ that is a combination
$$
T=\sum_{\mu,\nu}c_{\mu\nu}L_{e_{\mu}}R_{e_{\nu}}
$$
the array $c=(c_{\mu\nu})$ is a **coefficient matrix** of $T$. The coefficient matrix is not unique: two arrays give the same operator exactly when their difference lies in the **relation space**
$$
\ker c=\left\{\begin{pmatrix}\alpha&\beta\\ \gamma&\delta\end{pmatrix}:\alpha-\delta=0,\ \beta+\gamma=0\right\}=\left\{\begin{pmatrix}\alpha&\beta\\ -\beta&\alpha\end{pmatrix}:\alpha,\beta\in\mathbb{C}\right\},
$$
a two-dimensional subspace of $M_{2}(\mathbb{C})$.

*Proof.* The multiplication table $e_{1}e_{1}=e_{1}$, $e_{1}e_{2}=e_{2}$, $e_{2}e_{1}=e_{2}$, $e_{2}e_{2}=-e_{1}$ gives
$$
L_{e_{1}}R_{e_{1}}=\mathrm I_{2},\qquad L_{e_{2}}R_{e_{2}}=-\mathrm I_{2},\qquad L_{e_{1}}R_{e_{2}}=L_{e_{2}}R_{e_{1}}=\Omega .
$$
So $T=(c_{11}-c_{22})\mathrm I_{2}+(c_{12}+c_{21})\Omega$, and $T=0$ exactly when $c_{11}=c_{22}$ and $c_{12}=-c_{21}$, which is the displayed space. The four basis products span $\mathcal{T}$ and satisfy the two linear relations $L_{e_{1}}R_{e_{1}}+L_{e_{2}}R_{e_{2}}=0$ and $L_{e_{1}}R_{e_{2}}-L_{e_{2}}R_{e_{1}}=0$.

**Corollary (the dictionary is two-to-one in the strong sense).** The map $c\mapsto\sum c_{\mu\nu}L_{e_{\mu}}R_{e_{\nu}}$ is a surjection of $M_{2}(\mathbb{C})$ onto $\mathcal{T}$ with kernel of dimension two, so its fibres are the cosets of the relation space: two coefficient arrays define the same operator exactly when they differ by $\begin{pmatrix}\alpha&\beta\\-\beta&\alpha\end{pmatrix}$.

**The coefficient array of a pair.** For the elementary two-sided operator $L_{\breve Q}R_{\breve P}$ the coefficient array, with $q=(Q_t,Q_r)$ and $p=(P_t,P_r)$ the coordinate columns, is the rank-one array
$$
c=q\,p^{\mathsf T},
$$
of rank one unless one of the parameters vanishes, in which case it is zero. Its class modulo the relation space is the operator $L_{\breve Q\breve P}$.

*Proof.* $L_{\breve Q}R_{\breve P}=\sum_{\mu\nu}Q_{\mu}P_{\nu}L_{e_{\mu}}R_{e_{\nu}}$ by bilinearity, with $Q=(Q_t,Q_r)$ and $P=(P_t,P_r)$ the coordinates.

## The Length

**Definition (the length).** For an operator $M$ of the ambient, the **length** is
$$
\ell(M)=\min\bigl\{r\ge0:\ M=L_{\breve Q_{1}}R_{\breve P_{1}}+\dots+L_{\breve Q_{r}}R_{\breve P_{r}}\bigr\},
$$
the least number of elementary two-sided operators whose sum is $M$, with $\ell(0)=0$ and $\ell=\infty$ when no finite sum exists.

**Theorem (the length is $0$ or $1$ on the family, and undefined outside it).** For every operator $M$ of the ambient,
$$
\ell(M)=0\iff M=0,\qquad \ell(M)=1\iff M=L_{\breve R}\ \text{for some }\breve R\neq0,\qquad \ell(M)=\infty\iff M\notin\mathcal{T}.
$$

*Proof.* Each term $L_{\breve Q_{k}}R_{\breve P_{k}}=L_{\breve Q_{k}\breve P_{k}}$ is a multiplication, and the family of multiplications is a linear subspace of the ambient, so a finite sum of terms is a multiplication for every $r\ge1$: no finite sum leaves $\mathcal{T}$ and the length of an operator of the complement is infinite. Conversely every nonzero multiplication is one term, $L_{\breve R}=L_{1}R_{\breve R}$, so its length is at most one and, being nonzero, exactly one; the zero operator has the empty sum.

**The reading.** The length is the number of two-sided terms needed to write an operator, and the family is a subspace: the first sum leaves the family nowhere, so the ladder stops at one. A two-sided operator is never the sum of two operators of the complement only.

## What the Product Decides and What the Element Decides

The four products act on the algebra through two insertions, and the insertions are elements of a group $\mathbb{Z}_{2}\times\mathbb{Z}_{2}$; the four products decide the four forms, the four forms decide the four adjoints, and the adjoints are the four conjugates of the same element. **The product decides the pairing; the element decides the operator.**

**Theorem (the operator is not decided by the product).** For the four forms the family of multiplication operators is the one family $\mathcal{T}$, and $\breve Q\mapsto L_{\breve Q}$ is injective: two elements $\breve Q\neq\breve P$ give two different operators in every one of the four forms. The product decides the form in which an operator is called self-adjoint, and it decides no operator.

**The adjoint table.** For the four forms the adjoint of an operator of the family is

| form | adjoint of $L_{\breve Q}$ | fixed elements |
|---|---|---|
| $\langle\cdot,\cdot\rangle$ (plain bilinear) | $L_{\breve Q}$ | all $\breve Q$ |
| $\langle\cdot,\cdot\rangle_{*}$ (plain sesquilinear) | $L_{\breve Q^{*}}$ | $Q_t,Q_r\in\mathbb{R}$ |
| $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ (tessarine bilinear) | $L_{\breve Q_{\mathrm{ts}}}$ | $Q_r=0$, the scalar line |
| $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ (tessarine sesquilinear) | $L_{\bar Q}$ | $Q_t\in\mathbb{R}$, $Q_r\in i\mathbb{R}$ |

**Proposition (the spectrum of the element is the invariant of the operator).** The operator $L_{\breve Q}$ is decided by the pair of eigenvalues $(Q_+,Q_-)$ and by nothing else: its matrix is $\operatorname{diag}(Q_+,Q_-)$ in the idempotent frame, its determinant is $Q_+Q_-=\langle\breve Q\rangle_{\mathrm{ts}}$, its trace is $Q_++Q_-=2Q_t$, and $L_{\breve Q}^{2}=\mathrm I$ exactly when $Q_\pm\in\{1,-1\}$.

*Proof.* $L_{\breve Q}\Pi_{\mathrm{id},\pm\pm}=Q_\pm\Pi_{\mathrm{id},\pm\pm}$, so the display is diagonal in the frame of the two idempotents; the determinant and the trace are the product and the sum of the eigenvalues; and a diagonal matrix has square $\mathrm I$ exactly when both its entries are $\pm1$.

**The four square roots of $\mathrm I$.** The solutions of $\breve Q^{2}=1$ are $\pm1$ and $\pm i\vec u_{\mathrm r}$, with eigenvalue pairs $(1,1)$, $(-1,-1)$, $(1,-1)$ and $(-1,1)$: the identity operator, the negative identity, and the two involutions with eigenvalues $1$ and $-1$. The two involutions are the reflections of the carrier in the idempotent frame, each with eigenvalues $1$ and $-1$; their sum is $0$ and their difference is the trace-zero element $2i\vec u_{\mathrm r}$. Whether such an operator is called a reflection or a rotation depends on the form in which the orthogonality is read and not on the operator: in the definite form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ the two involutions are self-adjoint only if their eigenvalues are real, and the fixed-slice condition $\bar Q=Q$ holds for $Q_t=0$ and $Q_r$ imaginary, that is for $\pm i\vec u_{\mathrm r}$, the two of them; in the plain sesquilinear form $\langle\cdot,\cdot\rangle_{*}$ the same two are self-adjoint because their coordinates are real.

**The two names of the family.** Since the adjoint of a multiplication in each of the four forms is a multiplication, the four names that a product carries — its pairing, its adjoint, its family of operators — refer to one ambient and one family: the association operation $X\mapsto\breve Q X$, the signed inner conjugation, the Hermitian adjoint and the Krein adjoint are the four restrictions to $\mathcal{T}$ of the adjoint operation of the four forms, and the operators themselves are undecided by the name.

## Summary

1. The left and right multiplications of an element coincide, $L_{\breve Q}=R_{\breve Q}$, and $\breve Q\mapsto L_{\breve Q}$ is a unital algebra isomorphism of $\mathbb{B}_{\mathrm{red}}$ onto the two-dimensional commutative family $\mathcal{T}=\mathbb{C}\{\mathrm I_{2},\Omega\}$, a maximal commutative subalgebra of $M_{2}(\mathbb{C})$.
2. In the basis $e_{1}=1,e_{2}=\vec u_{\mathrm r}$, $\mathsf M(\breve Q)=\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$, and $\mathsf M$ is multiplicative and faithful.
3. The four adjoints of $L_{\breve Q}$ for the four forms are $L_{\breve Q}$, $L_{\breve Q^{*}}$, $L_{\breve Q_{\mathrm{ts}}}$ and $L_{\bar Q}$; the four families are the single family $\mathcal{T}$, closed under all four adjoints.
4. The fixed elements of the four adjoint operations are the whole algebra (plain bilinear), the real form $\mathbb{R}\oplus\mathbb{R}\vec u_{\mathrm r}$ (plain sesquilinear), the scalar line (tessarine bilinear) and the slice $\mathbb{R}\oplus i\mathbb{R}\vec u_{\mathrm r}$ (tessarine sesquilinear); their common intersection is the real line $\mathbb{R}$.
5. The envelope $\mathbb{B}_{\mathrm{red}}^{\mathrm e}=\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{red}}^{\mathrm{opp}}$ is the four-corner algebra $\mathbb{C}^{4}$; $\rho$ kills the two mixed corners $\mathsf c_{+-},\mathsf c_{-+}$ and sends the two diagonal corners to the two rank-one projections, so $\ker\rho$ is two-dimensional, $\operatorname{im}\rho=\mathcal{T}$, and the quotient is $\mathbb{B}_{\mathrm{red}}$.
6. The two-sided operators are exactly the multiplications, $L_{\breve Q}R_{\breve P}=L_{\breve Q\breve P}$; the ambient splits $\mathcal{T}\oplus\mathbb{C}\sigma_{1}\oplus\mathbb{C}\sigma_{3}$, the two extra lines being the traceless symmetric directions.
7. The Kronecker display $\mathsf K(\breve Q,\breve P)=\mathsf M(\breve P)^{\mathsf T}\otimes\mathsf M(\breve Q)$ has trace $4Q_tP_t$, determinant $\langle\breve Q\rangle_{\mathrm{ts}}^{2}\langle\breve P\rangle_{\mathrm{ts}}^{2}$, rank in $\{0,1,2,4\}$, is multiplicative, and records the pair modulo the scaling $(\breve Q,\breve P)\mapsto(\lambda\breve Q,\lambda^{-1}\breve P)$.
8. The coefficient matrix in the basis $L_{e_{\mu}}R_{e_{\nu}}$ is defined modulo the two-dimensional relation space $\alpha-\delta=0$, $\beta+\gamma=0$; the array of a pair is $c=qp^{\mathsf T}$, of rank at most one.
9. The length is $0$ or $1$ on $\mathcal{T}$ and $\infty$ outside it: the family is a subspace, so no sum of two-sided operators escapes it.
10. The product decides the pairing, the form and hence the adjoint; the element decides the operator; the four operator families of the four products are the one family $\mathcal{T}$.

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathbb{B}_{\mathrm{red}}$ | the algebra $\mathbb{C}\oplus\mathbb{C}$, complex dimension two | *Reduced Biquaternion Space* |
| $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$, $Q_\pm=Q_t\mp iQ_r$ | the element and its idempotent coordinates | *Reduced Biquaternion Space* |
| $\Pi_{\mathrm{id},\pm\pm}$ | the two complementary idempotents | *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions* |
| $L_{\breve Q},R_{\breve Q}$ | the left and right multiplications, equal | this article |
| $\mathcal{T}$ | the multiplication family $\{L_{\breve Q}\}=\mathbb{C}\{\mathrm I_{2},\Omega\}$ | this article |
| $\mathsf M(\breve Q)$ | the matrix $\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$ of $L_{\breve Q}$ in the basis $e_{1},e_{2}$ | this article |
| $\Omega$ | $\mathsf M(\vec u_{\mathrm r})=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}$ | this article |
| $\sigma_{1},\sigma_{3}$ | the traceless symmetric complement directions | this article |
| $\mathbb{B}_{\mathrm{red}}^{\mathrm e}$ | the envelope $\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{red}}^{\mathrm{opp}}\cong\mathbb{C}^{4}$ | this article |
| $\mathsf c_{\alpha\beta}$ | the four corner idempotents of the envelope | this article |
| $\rho$ | the structure map $\mathbb{B}_{\mathrm{red}}^{\mathrm e}\to\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})$ | this article |
| $\mathsf K(\breve Q,\breve P)$ | the Kronecker display $\mathsf M(\breve P)^{\mathsf T}\otimes\mathsf M(\breve Q)$ | this article |
| $c$ | the coefficient matrix in the basis $L_{e_{\mu}}R_{e_{\nu}}$ | this article |
| $\ell$ | the length, in $\{0,1\}$ on $\mathcal{T}$ and infinite outside | this article |
| $\bar{\cdot},{}_{\mathrm{ts}},{}^{*}$ | the bar, the tessarine sign and the star | *The Two Involutions and the Group of Involutions* |

## Further Reading

- Richard S. Pierce, *Associative Algebras* (Springer, 1982), for the envelope of an algebra with its opposite, the idempotents of a product of fields and the Peirce frame.
- Paul R. Halmos, *Finite-Dimensional Vector Spaces* (Springer, 1974), for the adjoint of an operator with respect to a bilinear or sesquilinear form, its existence and uniqueness from non-degeneracy, and the computation of the adjoint in a basis.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (Cambridge University Press, 2013), for the Kronecker product, its trace, its determinant, and the identity $A\otimes B=A'\otimes B'$ up to scalars.
- Willi-Hans Steeb, *Kronecker Product of Matrices and Applications* (BI-Verlag, 1991), for the Kronecker display of the pair and its multiplicativity.
- F. R. Gantmacher, *The Theory of Matrices* (Chelsea, 1959), for the diagonal subalgebra of $M_{2}(\mathbb{C})$, its commutant and the unitary frame that realises it.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), for the four products and the four forms on which the adjoint table is read.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the compatibility identity $(L_{\breve Q})^{H}=L_{\breve Q^{*}}$ proved here as the second row of the adjoint table.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), for the bar, the tessarine sign, the star and the Klein four-group.
- [The Four Strata of the Reduced Biquaternion Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html), for the four strata on which the operators are read.
- [Introduction to the Operators of the Biquaternion Algebra](introduction-to-the-operators-of-the-biquaternion-algebra.html), the article of the non-commutative category from which the framework of this article is drawn; it is named here as origin only, and every statement above is proved for $\mathbb{B}_{\mathrm{red}}$ and uses no property of $\mathbb{B}$.
