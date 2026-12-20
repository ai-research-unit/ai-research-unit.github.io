# __Zero Divisors of the Algebra of the Reduced Biquaternions__

## Introduction

The multiplication of the general plain algebra has **zero divisors**, and the article reads them as one object: the **null cone** of the reduced norm $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}$. The cone is the set
$$
\mathcal{N}=\bigl\{\breve Q\neq0:\langle \breve Q\rangle_{\mathrm{ts}}=0\bigr\}=\bigl\{\breve Q\neq0:Q_{\mathrm{sc}}^{2}=Q_{\mathrm{vect}}^{2}\bigr\}=\mathbb{C}^{\times}\Pi_{\mathrm{id},+}\cup\mathbb{C}^{\times}\Pi_{\mathrm{id},-},
$$
the union of the two **idempotent lines** with the origin removed, each a complex line of real dimension two. The two lines are the maximal ideals of the algebra; the elements of one annihilate the elements of the other; and the zero divisors of the multiplication are exactly the elements of the cone.

The cone is **degenerate**: the reduced norm factors as the product of two linear forms,
$$
\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=(Q_{\mathrm{sc}}+Q_{\mathrm{vect}})(Q_{\mathrm{sc}}-Q_{\mathrm{vect}}),
$$
so its vanishing set is the union of the two lines $Q_{\mathrm{id},+}=0$ and $Q_{\mathrm{id},-}=0$ and not an irreducible quadric cone. This is the geometric form of the fact that the algebra is a direct product of two fields: a product of two fields has zero divisors, and its zero divisors are the two factors.

**The results.** The zero divisors of the multiplication are the nonzero elements of the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$, and they are exactly the elements of vanishing reduced norm. The two lines are the two maximal ideals; they meet only at the origin; each is closed under multiplication; and the product of an element of one line with an element of the other is zero, so the whole of one line annihilates the whole of the other. The cone is homogeneous, and each of its two components is of real dimension two; the complement of the cone in $\mathbb{B}_{\mathrm{red}}\setminus\{0\}$ is the group of invertibles.

## The Null Cone

### The Definition and the Equation

**The null cone of the multiplication is the nonzero vanishing set of the reduced norm, and its equation is $Q_{\mathrm{sc}}^{2}=Q_{\mathrm{vect}}^{2}$.**

**Definition.** The **null cone** of the general plain algebra is
$$
\mathcal{N}=\bigl\{\breve Q\in\mathbb{B}_{\mathrm{red}}:\breve Q\neq0,\ \langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=0\bigr\}.
$$

**Theorem (the equation).** The null cone is the union of the two complex lines
$$
\boxed{\; \mathcal{N}=\mathbb{C}^{\times}\Pi_{\mathrm{id},+}\cup\mathbb{C}^{\times}\Pi_{\mathrm{id},-} \;},
$$
with $\mathbb{C}^{\times}=\mathbb{C}\setminus\{0\}$.

*Proof.* $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=(Q_{\mathrm{sc}}+Q_{\mathrm{vect}})(Q_{\mathrm{sc}}-Q_{\mathrm{vect}})=Q_{\mathrm{id},+}Q_{\mathrm{id},-}=0$ holds iff $Q_{\mathrm{id},+}=0$ or $Q_{\mathrm{id},-}=0$, since the complex numbers have no zero divisors. The condition $Q_{\mathrm{id},+}=0$ is $Q_{\mathrm{vect}}=-Q_{\mathrm{sc}}$, that is $\breve Q=Q_{\mathrm{sc}}(1-i\vec u_{\mathrm r})=2Q_{\mathrm{sc}}\Pi_{\mathrm{id},-}$ with $Q_{\mathrm{sc}}\in\mathbb{C}^{\times}$; the condition $Q_{\mathrm{id},-}=0$ is $Q_{\mathrm{vect}}=Q_{\mathrm{sc}}$, giving $\breve Q=Q_{\mathrm{sc}}(1+i\vec u_{\mathrm r})=2Q_{\mathrm{sc}}\Pi_{\mathrm{id},+}$ with $Q_{\mathrm{sc}}\in\mathbb{C}^{\times}$. The two families are the two punctured lines.

**Corollary (the zero divisors of the multiplication are the cone).** An element is a zero divisor of the multiplication exactly when it is in the null cone.

*Proof.* If $\breve Q_{1}\neq0$ and $\langle \breve Q_{1}\rangle_{\mathrm{ts}}=0$ then one idempotent coordinate vanishes, so $\breve Q_{1}$ annihilates the idempotent on the other coordinate: $\breve Q_{1}=2Q_{1\mathrm{sc}}\Pi_{\mathrm{id},+}$ gives $\breve Q_{1}\Pi_{\mathrm{id},-}=0$ with $\Pi_{\mathrm{id},-}\neq0$. Conversely if $\breve Q_{1}$ is a zero divisor, $\breve Q_{1}\breve Q_{2}=0$ with $\breve Q_{2}\neq0$; in the idempotent coordinates the product is componentwise, so one coordinate of $\breve Q_{1}$ vanishes, that is $\langle \breve Q_{1}\rangle_{\mathrm{ts}}=0$. The criterion is *Norm and Invertibility in the Algebra of the Reduced Biquaternions*, where invertibility is $\langle \breve Q\rangle_{\mathrm{ts}}\neq0$.

### The Two Lines

**Each line is a complex line of real dimension two, spanned by an idempotent, and the two lines meet only at the origin.**

**Theorem (the two lines).** The two components of the cone are
$$
\mathbb{C}\Pi_{\mathrm{id},+}=\{Q_{\mathrm{sc}}(1+i\vec u_{\mathrm r}):Q_{\mathrm{sc}}\in\mathbb{C}\}=\mathbb{R}\{1+i\vec u_{\mathrm r},\;i-\vec u_{\mathrm r}\},\qquad
\mathbb{C}\Pi_{\mathrm{id},-}=\{Q_{\mathrm{sc}}(1-i\vec u_{\mathrm r}):Q_{\mathrm{sc}}\in\mathbb{C}\}=\mathbb{R}\{1-i\vec u_{\mathrm r},\;i+\vec u_{\mathrm r}\},
$$
real two-planes through the origin, and they meet only at $0$.

*Proof.* $Q_{\mathrm{sc}}\Pi_{\mathrm{id},+}=\tfrac12 Q_{\mathrm{sc}}(1+i\vec u_{\mathrm r})=\tfrac12\bigl[q_{\mathrm{sc}}(1+i\vec u_{\mathrm r})+q^{\prime}_{\mathrm{sc}}(i-\vec u_{\mathrm r})\bigr]$, so the real span is spanned by $1+i\vec u_{\mathrm r}$ and $i-\vec u_{\mathrm r}$; the same for the second line. If $\lambda\Pi_{\mathrm{id},+}=\mu\Pi_{\mathrm{id},-}$ with $\lambda,\mu\in\mathbb{C}^{\times}$, then multiplying by $\Pi_{\mathrm{id},+}$ gives $\lambda\Pi_{\mathrm{id},+}=\mu\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0$, so $\lambda=0$, a contradiction; the intersection is therefore the origin.

**Corollary (the cone is homogeneous and two-component).** If $\breve Q$ is in the cone and $\lambda\in\mathbb{C}^{\times}$, then $\lambda \breve Q$ is in the cone, and it lies on the same line; the cone has two connected components up to the origin, the two lines.

*Proof.* $\lambda(\digamma_{\mathrm{scl}}\Pi_{\mathrm{id},\pm})=(\lambda \digamma_{\mathrm{scl}})\Pi_{\mathrm{id},\pm}$ for $\digamma_{\mathrm{scl}}\in\mathbb{C}$ stays on its line, and $\lambda\neq0$ keeps the element nonzero; the two lines are connected after removing the origin, being punctured complex lines, and they meet only at the origin, so the components are the two.

### The Degeneracy

**The cone is degenerate: it is the union of two lines and not an irreducible quadric, because the reduced norm factors into two linear forms.**

**Theorem (the factorization and the degeneracy).** The reduced norm of the multiplication is the product of the two linear forms
$$
\langle \breve Q\rangle_{\mathrm{ts}}=(Q_{\mathrm{sc}}+Q_{\mathrm{vect}})(Q_{\mathrm{sc}}-Q_{\mathrm{vect}})=Q_{\mathrm{id},+}Q_{\mathrm{id},-},
$$
and the cone is the union of the two hyperplanes $Q_{\mathrm{id},+}=0$ and $Q_{\mathrm{id},-}=0$; the quadratic form $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ is **degenerate** on no point but its zero set is **reducible**.

*Proof.* The factorization is the difference of two squares. A vanishing set of a product of two linear forms is the union of two hyperplanes; equivalently, the polarity of the quadratic form $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ has $\langle \breve Q_{1},\breve Q_{2}\rangle_{\mathrm{ts}}=0$ for the whole line of each linear form, and the singular locus of the cone contains the two lines.

**Remark (the complex cone against the real cone).** The equation $\langle \breve Q\rangle_{\mathrm{ts}}=0$ is a **complex** equation: writing $\langle \breve Q\rangle_{\mathrm{ts}}=\mathrm{Re}N+i\,\mathrm{Im}N$ with
$$
\mathrm{Re}N=q_{\mathrm{sc}}^{2}-q'{}^{2}_{\mathrm{sc}}-q_{\mathrm{vect}}^{2}+q'{}^{2}_{\mathrm{vect}},\qquad \mathrm{Im}N=2(q_{\mathrm{sc}}q'_{\mathrm{sc}}-q_{\mathrm{vect}}q'_{\mathrm{vect}}),
$$
the null cone is the set where **both** vanish, the union of the two complex lines above. The real quadric of the single real equation $\mathrm{Re}N=0$ is a larger cone, of real dimension three, and it is **not** the zero-divisor set. The zero divisors are the complex null cone, and the distinction is the one the corpus keeps between a complex form and its real part.

## The Structure of the Zero Divisors

### The Two Families and Their Closure

**Each line is closed under multiplication, and the product of two elements of different lines is zero.**

**Theorem (the product of two zero divisors).** For $Q_{\mathrm{id},+},Q_{\mathrm{id},+}',Q_{\mathrm{id},-},Q_{\mathrm{id},-}'\in\mathbb{C}$,
$$
\boxed{\; (Q_{\mathrm{id},+}\Pi_{\mathrm{id},+})(Q_{\mathrm{id},+}'\Pi_{\mathrm{id},+})=(Q_{\mathrm{id},+}Q_{\mathrm{id},+}')\Pi_{\mathrm{id},+},\qquad (Q_{\mathrm{id},-}\Pi_{\mathrm{id},-})(Q_{\mathrm{id},-}'\Pi_{\mathrm{id},-})=(Q_{\mathrm{id},-}Q_{\mathrm{id},-}')\Pi_{\mathrm{id},-},\qquad (Q_{\mathrm{id},+}\Pi_{\mathrm{id},+})(Q_{\mathrm{id},-}\Pi_{\mathrm{id},-})=0 \;},
$$
so the cone together with $0$ is closed under multiplication, and the product of two elements of different lines vanishes.

*Proof.* $\Pi_{\mathrm{id},+}^{2}=\Pi_{\mathrm{id},+}$, $\Pi_{\mathrm{id},-}^{2}=\Pi_{\mathrm{id},-}$ and $\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0$ (*Reduced Biquaternion Space*); the products follow by bilinearity.

**Remark (the cone is not an additive subgroup).** The set $\mathcal{N}\cup\{0\}$ is closed under multiplication but not under addition: $\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}=1$, which is invertible and is not in the cone. The union of the two ideals is therefore a **union of ideals** and not an ideal, and the algebra has the two maximal ideals in place of a single maximal ideal.

### The Maximal Ideals

**The two lines are the two maximal ideals of the algebra, and they are the only ones.**

**Theorem (the maximal ideals).** The two-sided ideals of the algebra are $0$, $\mathbb{C}\Pi_{\mathrm{id},+}$, $\mathbb{C}\Pi_{\mathrm{id},-}$ and $\mathbb{B}_{\mathrm{red}}$; the two maximal ideals are the idempotent lines, and they are the annihilators of the two projections.

*Proof.* The algebra is the direct product $\mathbb{C}\Pi_{\mathrm{id},+}\oplus\mathbb{C}\Pi_{\mathrm{id},-}$ of two fields (*Reduced Biquaternion Space*); the ideals of a direct product of two fields are the products of an ideal of each factor, and a field has only $0$ and itself, so the four products are $0$, $\mathbb{C}\Pi_{\mathrm{id},+}$, $\mathbb{C}\Pi_{\mathrm{id},-}$ and the whole algebra. The maximal ones are the two lines, the kernels of the two projections.

### The Annihilation of One Line by the Other

**Every element of one line annihilates every element of the other, and the two lines are the annihilators of each other.**

**Theorem (mutual annihilation).** For $Q_{\mathrm{id},+},Q_{\mathrm{id},-}\in\mathbb{C}^{\times}$,
$$
(Q_{\mathrm{id},+}\Pi_{\mathrm{id},+})(Q_{\mathrm{id},-}\Pi_{\mathrm{id},-})=0=(Q_{\mathrm{id},-}\Pi_{\mathrm{id},-})(Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}),
$$
and the annihilator of a nonzero element of one line is exactly the other line.

*Proof.* The product vanishes by the previous theorem. If $\breve Q_{1}=Q_{1\mathrm{id},+}\Pi_{\mathrm{id},+}$ with $Q_{1\mathrm{id},+}\neq0$ and $\breve Q_{1}\breve Q_{2}=0$ for $\breve Q_{2}=Q_{2\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{2\mathrm{id},-}\Pi_{\mathrm{id},-}$, then $\breve Q_{1}\breve Q_{2}=Q_{1\mathrm{id},+}Q_{2\mathrm{id},+}\Pi_{\mathrm{id},+}$ is zero only if $Q_{2\mathrm{id},+}=0$, that is $\breve Q_{2}\in\mathbb{C}\Pi_{\mathrm{id},-}$; the same on the other side. The annihilators are read again, with the two-sided annihilator of the structure, in *Annihilators of the Algebra of the Reduced Biquaternions*, below this article.

## The Complement: the Invertibles

**The complement of the null cone in the nonzero elements is the group of invertibles, and it is connected.**

**Theorem (the complement).** The complement of the cone is the group of invertibles,
$$
\boxed{\; {\mathbb{B}_{\mathrm{red}}}^{\times}=\bigl\{\breve Q:\langle \breve Q\rangle_{\mathrm{ts}}\neq0\bigr\}=\mathbb{B}_{\mathrm{red}}\setminus\bigl(\mathcal{N}\cup\{0\}\bigr)\cong\mathbb{C}^{\times}\times\mathbb{C}^{\times} \;},
$$
and it is **connected**.

*Proof.* The criterion and the isomorphism are *Norm and Invertibility in the Algebra of the Reduced Biquaternions*; an element is invertible iff $\langle \breve Q\rangle_{\mathrm{ts}}\neq0$ iff it is outside the cone and nonzero. The set $\{N\neq0\}$ is the complement of the union of two real two-planes, and in the idempotent coordinates it is the pair $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ with $Q_{\mathrm{id},+}=Q_{\mathrm{sc}}+Q_{\mathrm{vect}}\neq0$ and $Q_{\mathrm{id},-}=Q_{\mathrm{sc}}-Q_{\mathrm{vect}}\neq0$, that is $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$, a product of two punctured complex planes; each punctured plane is connected and a product of connected sets is connected.

**Remark (the algebra is not a division algebra).** The cone is not empty and not the origin; the two lines contain nonzero elements, so the algebra **has zero divisors**, is **not a field** and is **not a division algebra** (*Introduction to the Algebra of the Reduced Biquaternions*). The absence of division is read from the two lines and is the geometric content of the failure of the algebra to be simple.

## Summary

The zero divisors of the multiplication are the null cone of the reduced norm,
$$
\mathcal{N}=\bigl\{\breve Q\neq0:\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=0\bigr\}=\mathbb{C}^{\times}\Pi_{\mathrm{id},+}\cup\mathbb{C}^{\times}\Pi_{\mathrm{id},-},
$$
the union of the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$ with the origin removed, each a complex line of real dimension two, each spanned over $\mathbb{R}$ by an idempotent and the imaginary multiple of an idempotent, and the two meeting only at the origin. The cone is **degenerate** and reducible: the reduced norm factors, $\langle \breve Q\rangle_{\mathrm{ts}}=(Q_{\mathrm{sc}}+Q_{\mathrm{vect}})(Q_{\mathrm{sc}}-Q_{\mathrm{vect}})=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$, and the cone is the union of the two hyperplanes $Q_{\mathrm{id},+}=0$ and $Q_{\mathrm{id},-}=0$, not an irreducible quadric. The zero-divisor set is the **complex** null cone, the set where both $\mathrm{Re}N$ and $\mathrm{Im}N$ vanish; the real quadric $\{\mathrm{Re}N=0\}$ is larger and is not the zero-divisor set.

Each line is closed under multiplication, $(Q_{\mathrm{id},+}\Pi_{\mathrm{id},+})(Q_{\mathrm{id},+}'\Pi_{\mathrm{id},+})=(Q_{\mathrm{id},+}Q_{\mathrm{id},+}')\Pi_{\mathrm{id},+}$ and $(Q_{\mathrm{id},-}\Pi_{\mathrm{id},-})(Q_{\mathrm{id},-}'\Pi_{\mathrm{id},-})=(Q_{\mathrm{id},-}Q_{\mathrm{id},-}')\Pi_{\mathrm{id},-}$, and the product of two elements of different lines vanishes, $(Q_{\mathrm{id},+}\Pi_{\mathrm{id},+})(Q_{\mathrm{id},-}\Pi_{\mathrm{id},-})=0$; the two lines are the two **maximal ideals** of the algebra, they are the annihilators of each other, and the algebra is not a field and not a division algebra. The complement of the cone in the nonzero elements is the group of invertibles,
$$
{\mathbb{B}_{\mathrm{red}}}^{\times}=\{\langle \breve Q\rangle_{\mathrm{ts}}\neq0\}\cong\mathbb{C}^{\times}\times\mathbb{C}^{\times},
$$
and it is connected, the punctured complex planes being connected.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{N}=\{\breve Q\neq0:\langle \breve Q\rangle_{\mathrm{ts}}=0\}$ | the null cone, the zero-divisor set |
| $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ | the reduced norm, factoring into two linear forms |
| $\mathbb{C}^{\times}\Pi_{\mathrm{id},+}$, $\mathbb{C}^{\times}\Pi_{\mathrm{id},-}$ | the two punctured idempotent lines |
| $Q_{\mathrm{id},+}=0$, $Q_{\mathrm{id},-}=0$ | the two hyperplanes of the cone |
| $\mathrm{Re}N=q_{\mathrm{sc}}^{2}-q'{}^{2}_{\mathrm{sc}}-q_{\mathrm{vect}}^{2}+q'{}^{2}_{\mathrm{vect}}$, $\mathrm{Im}N=2(q_{\mathrm{sc}}q'_{\mathrm{sc}}-q_{\mathrm{vect}}q'_{\mathrm{vect}})$ | the real and imaginary parts of the reduced norm |
| $\mathbb{C}\Pi_{\mathrm{id},+}$, $\mathbb{C}\Pi_{\mathrm{id},-}$ | the two maximal ideals |
| $(Q_{\mathrm{id},+}\Pi_{\mathrm{id},+})(Q_{\mathrm{id},-}\Pi_{\mathrm{id},-})=0$ | the mutual annihilation of the two lines |
| ${\mathbb{B}_{\mathrm{red}}}^{\times}=\{\langle \breve Q\rangle_{\mathrm{ts}}\neq0\}$ | the complement of the cone, the group of invertibles |

## Further Reading

- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), above this article in this category, for the criterion $\langle \breve Q\rangle_{\mathrm{ts}}\neq0$ and the group of invertibles.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), above this article, for the reduced norm, its multiplicativity and the complex quadrics of the four forms.
- [Introduction to the Algebra of the Reduced Biquaternions](introduction-to-the-algebra-of-the-reduced-biquaternions.html), above this article, for the maximal ideals and the absence of division.
- [Annihilators of the Algebra of the Reduced Biquaternions](annihilators-of-the-algebra-of-the-reduced-biquaternions.html), below this article, for the annihilator of an element and the two-sided annihilator of the structure.
- [Invertibility and Non-Invertibility in the Biquaternion Algebra](invertibility-and-non-invertibility-in-the-biquaternion-algebra.html), the non-commutative counterpart, for the same object over an algebra with more families.
