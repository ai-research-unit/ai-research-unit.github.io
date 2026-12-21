
# __Dual-Numbers Algebra__

## Introduction

This article introduces the dual number algebra as an algebraic structure. The goal is to define the algebra precisely, establish its basic properties, and describe the distinguished real vector subspaces that arise from the quaternion conjugation.

The treatment is mathematically honest: every claim is either proved or stated as a definition. No physics is invoked. No examples are given, and no applications are discussed. The algebra is defined over an arbitrary commutative ring in which the defining nilpotent is available, and the specializations to specific rings are left for the reader.

Throughout this article, the algebra of dual numbers is denoted $\mathbb{C}_{\mathrm{dln}}$, and the split complex algebra is denoted $\mathbb{C}_{\mathrm{spl}}$. The notation is chosen so that the two do not collide. The unit of $\mathbb{C}_{\mathrm{dln}}$ is denoted $\varepsilon$, and it satisfies $\varepsilon^2 = 0$.

## The Dual Numbers

### Definition

Let $R$ be a commutative ring with identity in which $2$ is invertible. The **dual number algebra** $\mathbb{C}_{\mathrm{dln},R}$ is the quotient ring

$$
\mathbb{C}_{\mathrm{dln},R} = R[\varepsilon]/(\varepsilon^2),
$$

equivalently the two-dimensional free $R$-module with basis $1, \varepsilon$ and the single multiplication rule $\varepsilon^2 = 0$. A general dual number is written as

$$
Q = q + \varepsilon q', \qquad q, q' \in R,
$$

and the product of two dual numbers is

$$
Q_1 Q_2 = (q_1 + \varepsilon q'_1)(q_2 + \varepsilon q'_2) = q_1 q_2 + (q_1 q'_2 + q'_1 q_2)\,\varepsilon.
$$

The element $q$ is the **real part** and $q'$ the **infinitesimal part**, written

$$
q = \operatorname{Re} Q, \qquad q' = \operatorname{Inf} Q.
$$

The notation $\varepsilon$ is chosen deliberately. In some of the older literature the nilpotent unit is written $i$ or $j$, which collides with the imaginary unit of the complex numbers or with the hyperbolic unit of the split complex numbers; using $\varepsilon$ for the nilpotent unit and reserving $i$ and $j$ for those two cases avoids the collision. The split complex algebra is written $\mathbb{C}_{\mathrm{spl}}$ throughout, so that it does not collide with $\mathbb{C}_{\mathrm{dln}}$. When $R = \mathbb{R}$ we write $\mathbb{C}_{\mathrm{dln}}$ for $\mathbb{C}_{\mathrm{dln},\mathbb{R}}$.

### Basic Properties

**Commutative.** Dual multiplication is commutative, $Q_1 Q_2 = Q_2 Q_1$.

**Associative.** Dual multiplication is associative, $(Q_1 Q_2)u = Q_1(Q_2 u)$.

**Unit and rank.** The identity is $1$, and $\mathbb{C}_{\mathrm{dln},R}$ is a free $R$-module of rank $2$.

**Not a division algebra.** The element $\varepsilon$ is non-zero and satisfies $\varepsilon^2 = 0$, so $\varepsilon$ is a zero divisor. A division algebra is precisely an algebra in which every non-zero element is invertible, so the non-zero nilpotent $\varepsilon$ shows that $\mathbb{C}_{\mathrm{dln},R}$ is neither a field nor a division algebra. This is the source of everything that distinguishes it from $\mathbb{C}$.

**Not semisimple.** The ideal $(\varepsilon)$ is nilpotent of index two, $\varepsilon^2 = 0$ with $\varepsilon \neq 0$. Over a field the algebra is local with unique maximal ideal $(\varepsilon)$, and the presence of this non-zero nilpotent ideal makes the algebra not semisimple; the ideal theory is developed in *Dual-Numbers Ideals and the Maximal Ideal*.

**Frobenius theorem.** The dual algebra is not a finite-dimensional associative real division algebra: it is a commutative associative two-dimensional real algebra, and it is not a division algebra.

### Conjugations

There are **two** conjugations on $\mathbb{C}_{\mathrm{dln},R}$:

**Dual conjugation** $\bar Q = q - \varepsilon q'$ and **identity conjugation** $\operatorname{id}(Q) = Q$. Each is an involution, and each has a fixed-point set, an $R$-submodule of $\mathbb{C}_{\mathrm{dln},R}$, described in the next section.

### The Isomorphism with $R[\varepsilon]/(\varepsilon^2)$

The definition presents the algebra as the quotient ring $\mathbb{C}_{\mathrm{dln},R} \cong R[\varepsilon]/(\varepsilon^2)$, the ring of polynomials in $\varepsilon$ modulo $\varepsilon^2$. The ideal $(\varepsilon)$ is nilpotent of index two and the quotient by it is $R$. Over a field $k$ this is the simplest example of a local ring that is not a field: $\mathbb{C}_{\mathrm{dln},k}$ has the unique maximal ideal $(\varepsilon)$. Over a general commutative ring the maximal ideals of $\mathbb{C}_{\mathrm{dln},R}$ correspond to those of $R$, as recorded in *Dual-Numbers Ideals and the Maximal Ideal*.

**Remark.** For $n \geq 1$ the ring $R[\varepsilon]/(\varepsilon^{n+1})$ is the **truncated polynomial algebra** of order $n$, the ring of polynomials in $\varepsilon$ modulo $\varepsilon^{n+1}$; the case $n = 1$ recovers the dual numbers and the case $n = 0$ gives $R$ itself. The higher cases are used in *Dual-Numbers Integration*.

## The Two Fixed-Point Submodules

Each of the two conjugations has a fixed-point set. The two submodules are described below.

### The Real Submodule

The fixed points of **dual conjugation** are the dual numbers satisfying $\bar Q = Q$. In developed form,

$$
q - \varepsilon q' = q + \varepsilon q'.
$$

Comparing the coefficients of $1$ and $\varepsilon$:

- Coefficient of $1$: $q = q$, always satisfied.
- Coefficient of $\varepsilon$: $-q' = q'$, so $2q' = 0$.

If $2$ is invertible in $R$, then $q' = 0$. In that case, the fixed points are dual numbers with vanishing infinitesimal part:

$$
Q = q, \qquad q \in R.
$$

This is the **real submodule** $R_{\mathbb{C}_{\mathrm{dln}}}$, a copy of $R$ embedded in $\mathbb{C}_{\mathrm{dln},R}$ as the real axis. It is an $R$-module of rank $1$. It is a subalgebra of $\mathbb{C}_{\mathrm{dln},R}$ (isomorphic to $R$).

If $2$ is not invertible in $R$, the fixed-point set is larger, and the theory requires more care. We assume from this point on that $2$ is invertible in $R$.

### The Infinitesimal Submodule

The fixed points of the **identity conjugation** are all dual numbers. In developed form,

$$
Q = Q.
$$

The fixed points are

$$
Q = q + \varepsilon q', \qquad q, q' \in R.
$$

This is the **dual submodule** $\mathbb{C}_{\mathrm{dln},\mathbb{C}_{\mathrm{dln}}}$, a copy of the dual algebra embedded in itself as the whole thing. It is an $R$-module of rank $2$. It is a subalgebra of $\mathbb{C}_{\mathrm{dln},R}$.

The **infinitesimal submodule** $\varepsilon R_{\mathbb{C}_{\mathrm{dln}}}$ is not a fixed-point set of either conjugation; it is the set of dual numbers of the form $\varepsilon q'$ with $q' \in R$. It is the maximal ideal of $\mathbb{C}_{\mathrm{dln},R}$, and it is nilpotent of index two.

## Dual Decomposition

The real submodule $R_{\mathbb{C}_{\mathrm{dln}}}$ and the infinitesimal submodule $\varepsilon R_{\mathbb{C}_{\mathrm{dln}}}$ are the two eigenspaces of dual conjugation. Every dual number decomposes uniquely as the sum of a real part and an infinitesimal part:

$$
Q = q_r + \varepsilon q_i, \qquad q_r \in R, \quad q_i \in R.
$$

The two components are obtained from the dual conjugation:

$$
q_r = \frac{1}{2}(Q + \bar Q), \qquad q_i = \frac{1}{2\varepsilon}(Q - \bar Q).
$$

The first formula is well-defined because $2$ is invertible in $R$. The second formula is formal: it says that $Q - \bar Q = 2\varepsilon q'$, so dividing by $2\varepsilon$ recovers $q'$. The division by $\varepsilon$ is not an algebra operation, because $\varepsilon$ is not invertible. So the second formula is a convenient notation, not a computation in the algebra.

This gives the direct sum decomposition

$$
\boxed{\;
\mathbb{C}_{\mathrm{dln},R} = R_{\mathbb{C}_{\mathrm{dln}}} \oplus \varepsilon R_{\mathbb{C}_{\mathrm{dln}}}
\;},
$$

where $\varepsilon R_{\mathbb{C}_{\mathrm{dln}}}$ is the maximal ideal. Both are $R$-modules of rank $1$, and their direct sum is the full algebra $\mathbb{C}_{\mathrm{dln},R}$ of rank $2$.

This is the **dual decomposition** of a dual number. It expresses $Q$ as a real number plus $\varepsilon$ times another real number.

## Conjugate Decomposition

The dual conjugation $\bar{\cdot}$ is an involution, so it has eigenvalues $+1$ and $-1$. Its eigenspaces are the real submodule $R_{\mathbb{C}_{\mathrm{dln}}}$ (eigenvalue $+1$) and the infinitesimal submodule $\varepsilon R_{\mathbb{C}_{\mathrm{dln}}}$ (eigenvalue $-1$). Every dual number decomposes uniquely as

$$
Q = Q_{\mathrm{re}} + Q_{\mathrm{inf}}, \qquad Q_{\mathrm{re}} = q_r, \quad Q_{\mathrm{inf}} = \varepsilon q_i.
$$

This is the same decomposition as above, written in terms of the eigenspaces of the conjugation.

## The Maximal Ideal

The ideal $(\varepsilon)$ of $\mathbb{C}_{\mathrm{dln},R}$ is

$$
\mathrm{M} = (\varepsilon) = \{\varepsilon q' : q' \in R\}.
$$

It is the set of elements with vanishing real part. It is nilpotent of index two:

$$
\mathrm{M}^2 = 0.
$$

**Theorem (basic properties of the maximal ideal).**

- $\mathrm{M} = (\varepsilon)$ is a nilpotent ideal of index two, and $\mathrm{M}^2 = 0$.
- The quotient $\mathbb{C}_{\mathrm{dln},R} / \mathrm{M}$ is isomorphic to $R$.
- Over a field $k$, $\mathrm{M}$ is the **unique** maximal ideal of $\mathbb{C}_{\mathrm{dln},k}$, so $\mathbb{C}_{\mathrm{dln},k}$ is local with residue field $k$. Over a general commutative ring $R$ the maximal ideals of $\mathbb{C}_{\mathrm{dln},R}$ are the ideals $\mathrm{P} + \mathrm{M} = \mathrm{P} \oplus R\varepsilon$ for $\mathrm{P}$ maximal in $R$; hence $\mathbb{C}_{\mathrm{dln},R}$ is local if and only if $R$ is local.
- The element $q + \varepsilon q'$ is invertible if and only if $q \in R^\times$ (see the group of invertibles below); over a field this says: every element not in $\mathrm{M}$ is invertible.

The maximal ideal is the obstruction to the algebra being a field, and it is the source of the nilpotence in the algebra.

## The Group of Invertibles

**Theorem (group of invertibles).** The **group of invertibles** of $\mathbb{C}_{\mathrm{dln},R}$ is

$$
\boxed{\;
(\mathbb{C}_{\mathrm{dln},R})^\times = \{q + \varepsilon q' : q \in R^\times\}
\;}.
$$

An element is invertible if and only if its real part is invertible in $R$. The inverse is

$$
(q + \varepsilon q')^{-1} = q^{-1} - q^{-1} q' q^{-1} \varepsilon.
$$

When $R$ is commutative, this simplifies to

$$
(q + \varepsilon q')^{-1} = \frac{1}{q} - \frac{q'}{q^2} \varepsilon.
$$

The group of invertibles is an extension of $R^\times$ by the additive group $R$:

$$
1 \to R \to (\mathbb{C}_{\mathrm{dln},R})^\times \to R^\times \to 1,
$$

where the kernel is the maximal ideal $\mathrm{M} \cong R$ and the quotient is $R^\times$.

## The Lie Algebra Structure

The dual algebra carries a Lie bracket, defined by the commutator

$$
[Q_1, Q_2] = Q_1 Q_2 - Q_2 Q_1.
$$

Since $\mathbb{C}_{\mathrm{dln},R}$ is commutative, the commutator is identically zero. So the Lie algebra structure of $\mathbb{C}_{\mathrm{dln},R}$ is trivial. This is the fundamental difference from a non-commutative algebra, where the commutator is non-trivial (the split complex algebra, like the dual algebra, is commutative).

The **Lie algebra of derivations** of $\mathbb{C}_{\mathrm{dln},R}$ is more interesting. A **derivation** is an $R$-linear map $D : \mathbb{C}_{\mathrm{dln},R} \to \mathbb{C}_{\mathrm{dln},R}$ satisfying the Leibniz rule

$$
D(Q_1 Q_2) = D(Q_1) Q_2 + Q_1 D(Q_2).
$$

**Theorem.** Every derivation of $\mathbb{C}_{\mathrm{dln},R}$ is of the form

$$
\boxed{\;
D(q + \varepsilon q') = c \varepsilon q'
\;},
$$

for some $c \in R$. In other words, the derivation is determined by its value on $\varepsilon$, and it maps the real part to zero.

**Proof.** Let $D$ be a derivation. Since $D(1) = D(1 \cdot 1) = 2D(1)$, we have $D(1) = 0$ when $2$ is invertible. Then $D(q) = q D(1) = 0$ for all $q \in R$. So $D$ is determined by $D(\varepsilon)$. Since $D(\varepsilon^2) = D(0) = 0$ while $D(\varepsilon^2) = 2 \varepsilon D(\varepsilon)$, we have $\varepsilon D(\varepsilon) = 0$, so $D(\varepsilon)$ lies in the ideal $(\varepsilon)$. Write $D(\varepsilon) = \varepsilon c$ for some $c \in R$. Then

$$
D(q + \varepsilon q') = D(q) + D(q') \varepsilon + q' D(\varepsilon) = q' \varepsilon c.
$$

So every derivation is of the stated form.

The module of derivations is isomorphic to $R$, and it is generated by the derivation $\partial_{\mathrm{nil}}$ that sends $q + \varepsilon q'$ to $\varepsilon q'$. This derivation is the algebraic content of the derivative: it sends each element to $\varepsilon$ times its infinitesimal part.

## Summary

The dual number algebra $\mathbb{C}_{\mathrm{dln},R}$ is the two-dimensional free $R$-module with basis $1$, $\varepsilon$ and the single relation $\varepsilon^2 = 0$. It is commutative and associative with unit, and it is not a field: the element $\varepsilon$ is a nonzero nilpotent. A general element is written $Q = q + \varepsilon q'$, with $q$ its real part and $q'$ its infinitesimal part.

Dual conjugation is the involution sending $q + \varepsilon q'$ to $q - \varepsilon q'$. Its fixed points form the real submodule $R_{\mathbb{C}_{\mathrm{dln}}}$ and its anti-fixed points the infinitesimal submodule $\varepsilon R_{\mathbb{C}_{\mathrm{dln}}}$; these are the eigenspaces for the eigenvalues $+1$ and $-1$, and every dual number decomposes uniquely both as a real part plus an infinitesimal part and as the sum of the two eigencomponents.

The algebra is characterised by its ideal $(\varepsilon)$. The ideal $\mathrm{M} = (\varepsilon)$ is the set of elements of vanishing real part; it is nilpotent of index two, $\mathrm{M}^2 = 0$, and the quotient $\mathbb{C}_{\mathrm{dln},R}/\mathrm{M}$ is $R$. Over a field it is the unique maximal ideal, so $\mathbb{C}_{\mathrm{dln},k}$ is local; over a general commutative ring the maximal ideals of $\mathbb{C}_{\mathrm{dln},R}$ correspond to those of $R$, and the algebra is local exactly when the base ring is. The element $q + \varepsilon q'$ is invertible exactly when its real part $q$ is invertible in $R$, so the group of invertibles is $\{q + \varepsilon q' : q \in R^\times\}$; the scale and the norm that measure this are a distance and are developed in *Dual-Numbers Norm and Invertibility*. Because the algebra is commutative the commutator vanishes identically and the Lie algebra structure is abelian, while the derivations form a free $R$-module of rank one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}$ | Dual number algebra over $\mathbb{R}$ |
| $\mathbb{C}_{\mathrm{dln},R}$ | Dual number algebra over $R$ |
| $1$ | Identity |
| $\varepsilon$ | Dual unit, $\varepsilon^2 = 0$ |
| $1$, $\varepsilon$ | The $R$-basis of $\mathbb{C}_{\mathrm{dln},R}$ |
| $Q = q + \varepsilon q'$ | General dual number |
| $q = \operatorname{Re} Q$ | Real part |
| $q' = \operatorname{Inf} Q$ | Infinitesimal part |
| $\bar{Q} = q - \varepsilon q'$ | Dual conjugation |
| $\operatorname{id}(Q) = Q$ | Identity conjugation |
| $R_{\mathbb{C}_{\mathrm{dln}}}$ | Real submodule, fixed-point set of $\bar{\cdot}$ |
| $\varepsilon R_{\mathbb{C}_{\mathrm{dln}}}$ | Infinitesimal submodule, maximal ideal |
| $\mathrm{M} = (\varepsilon)$ | The nilpotent ideal $(\varepsilon)$, $\mathrm{M}^2 = 0$; the unique maximal ideal over a field |
| $\partial_{\mathrm{nil}}(q + \varepsilon q') = \varepsilon q'$ | The derivation, $\operatorname{Der}_R(\mathbb{C}_{\mathrm{dln},R}) \cong R$ |
| $[Q_1, Q_2] = Q_1 Q_2 - Q_2 Q_1$ | Lie bracket, identically zero |
| $(\mathbb{C}_{\mathrm{dln},R})^\times = \{q + \varepsilon q' : q \in R^\times\}$ | Group of invertibles |

## Further Reading

- Eduard Study, *Geometrie der Dynamen* (1903), for the geometry of dual numbers.
- Michael F. Atiyah and Ian G. Macdonald, *Introduction to Commutative Algebra* (Addison-Wesley, Reading, 1969), for local rings, nilpotent ideals and the maximal ideal.
- Serge Lang, *Algebra*, 3rd ed. (Springer, New York, 2002), for the structure of algebras over a commutative ring and their ideals.

