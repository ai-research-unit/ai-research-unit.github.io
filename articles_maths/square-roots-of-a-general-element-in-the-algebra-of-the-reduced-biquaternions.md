# __Square Roots of a General Element in the Algebra of the Reduced Biquaternions__

## Introduction

This article solves the square-root problem in the multiplication of the general plain algebra: given $\breve Q\in\mathbb{B}_{\mathrm{red}}$, find every $X\in\mathbb{B}_{\mathrm{red}}$ with

$$
X^{2}=\breve Q .
$$

The method needs no norm and no form. It uses the one structural fact the algebra carries, the **idempotent coordinates**: the multiplication is componentwise in the basis $\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-}$ of the two nontrivial idempotents, so the single equation $X^{2}=\breve Q$ splits into the **two independent complex equations** $p^{2}=Q_{\mathrm{id},+}$ and $q^{2}=Q_{\mathrm{id},-}$, where $X=(p,q)$ and $\breve Q=(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$ are the pairs of idempotent coordinates. This is the same split that solves the central cases $X^{2}=1$ and $X^{2}=0$ in *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions* and *Square Roots of Zero and the Nilpotents of the Algebra of the Reduced Biquaternions*, carried to an arbitrary radicand.

**The results.** Every element of the algebra has a square root, because every complex number does; there is **no rootless element**, in sharp contrast with the biquaternion algebra of *The Square Roots of a General Element in the Biquaternion Algebra*, where a whole row of radicands has an empty root set. The count is read from the two idempotent coordinates alone:

- **four roots** when $\breve Q$ lies on neither of the two idempotent lines, that is when $Q_{\mathrm{id},+}\neq0$ and $Q_{\mathrm{id},-}\neq0$;
- **two roots** when $\breve Q$ lies on exactly one of the two lines and is not $0$, that is when exactly one of $Q_{\mathrm{id},+},Q_{\mathrm{id},-}$ vanishes;
- **one root** when $\breve Q=0$.

The four roots are $\pm p\Pi_{\mathrm{id},+}\pm q\Pi_{\mathrm{id},-}$ with the signs independent, where $p$ and $q$ are fixed square roots of $Q_{\mathrm{id},+}$ and $Q_{\mathrm{id},-}$; they are the two opposite pairs $\pm X$ and $\pm X'$, with $X'$ the **conjugate root** $p\Pi_{\mathrm{id},+}-q\Pi_{\mathrm{id},-}$, and neither pair can be predicted from the other. The three central values of the two companion articles are recovered as the radicands $\breve Q=-1$, $0$ and $+1$.

Throughout, an element is $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ with $Q_{\mathrm{sc}},Q_{\mathrm{vect}}\in\mathbb{C}$, the idempotent coordinates are
$$
Q_{\mathrm{id},+}=Q_{\mathrm{sc}}+Q_{\mathrm{vect}},\qquad Q_{\mathrm{id},-}=Q_{\mathrm{sc}}-Q_{\mathrm{vect}},\qquad \breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-},\qquad \Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r}),
$$
and a root is written $X=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$ with the same letters. The square is the one of the general plain product $\breve Q_{1}\breve Q_{2}$, the multiplication of the algebra.

## The Reduction to Two Complex Equations

**In the idempotent coordinates the squaring is componentwise, so the single equation $X^{2}=\breve Q$ is the pair of complex equations $p^{2}=Q_{\mathrm{id},+}$ and $q^{2}=Q_{\mathrm{id},-}$.**

**Proposition (squaring in idempotent coordinates).** For $X=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$ one has
$$
X^{2}=p^{2}\Pi_{\mathrm{id},+}+q^{2}\Pi_{\mathrm{id},-}.
$$

*Proof.* The two idempotents are orthogonal and complementary, $\Pi_{\mathrm{id},+}^{2}=\Pi_{\mathrm{id},+}$, $\Pi_{\mathrm{id},-}^{2}=\Pi_{\mathrm{id},-}$ and $\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0$ (*Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*). Expanding the square with the multiplication commutative gives
$$
(p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-})^{2}=p^{2}\Pi_{\mathrm{id},+}^{2}+2pq\,\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}+q^{2}\Pi_{\mathrm{id},-}^{2}=p^{2}\Pi_{\mathrm{id},+}+q^{2}\Pi_{\mathrm{id},-}.
$$

**Corollary (the reduction).** $X^{2}=\breve Q$ holds if and only if
$$
\boxed{\; p^{2}=Q_{\mathrm{id},+}\qquad\text{and}\qquad q^{2}=Q_{\mathrm{id},-} \;}.
$$

*Proof.* The element $\breve Q$ has the unique idempotent coordinates $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$, and by the proposition $X^{2}$ has the coordinates $(p^{2},q^{2})$; two elements are equal exactly when their coordinates are equal. So the single algebra equation is the pair of equations in the field $\mathbb{C}$, and the two are **independent**: neither $p$ nor $q$ is constrained by the other.

**Remark (why the reduction is complete).** The reduction is not an ansatz: every element of the algebra has a unique expression $p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$, so every candidate root is of the displayed form, and the proposition computes its square. The problem in the four-dimensional real algebra is therefore exactly the problem in the complex field, taken twice, and the count of the roots is the product of the two complex counts. This is the structural reason the reduced biquaternion square-root problem is shorter than the biquaternion one: the biquaternion algebra $\mathbb{B}$ is not a direct product, its squaring couples its scalar part and its vector part, and its root set can be empty.

## The Roots

**Every element has a square root; the number is four, two or one according to how many of the two idempotent coordinates are zero.**

Because $\mathbb{C}$ is algebraically closed, a complex number $z$ has a square root, and the number of square roots is two when $z\neq0$ and one when $z=0$. Applying this to each coordinate of the reduction gives the following theorem.

**Theorem (the roots).** Let $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$.

1. If $Q_{\mathrm{id},+}\neq0$ and $Q_{\mathrm{id},-}\neq0$, choose square roots $p$ of $Q_{\mathrm{id},+}$ and $q$ of $Q_{\mathrm{id},-}$; then the four square roots of $\breve Q$ are
$$
\boxed{\; X=\sigma\,p\,\Pi_{\mathrm{id},+}+\tau\,q\,\Pi_{\mathrm{id},-},\qquad \sigma,\tau\in\{+1,-1\} \;},
$$
and there are no others.
2. If exactly one of $Q_{\mathrm{id},+},Q_{\mathrm{id},-}$ is $0$, say $Q_{\mathrm{id},-}=0$ and $Q_{\mathrm{id},+}\neq0$, then $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}$, the second equation forces $q=0$, and the two square roots are
$$
X=\pm p\,\Pi_{\mathrm{id},+},\qquad p^{2}=Q_{\mathrm{id},+} .
$$
3. If $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=0$, then $\breve Q=0$ and the only square root is $X=0$.

*Proof.* By the reduction $X=\sigma p\Pi_{\mathrm{id},+}+\tau q\Pi_{\mathrm{id},-}$ is a root exactly when $p^{2}=Q_{\mathrm{id},+}$ and $q^{2}=Q_{\mathrm{id},-}$, and $p$ and $q$ are chosen independently. In the field $\mathbb{C}$ the equation $z^{2}=w$ has two solutions for $w\neq0$ (the two opposite square roots) and one for $w=0$. Multiplying the counts and reading $\sigma p$ as the two choices of $p$ gives the three cases. In case 2 the element $X=\sigma p\Pi_{\mathrm{id},+}$ has $X^{2}=p^{2}\Pi_{\mathrm{id},+}=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}=\breve Q$, and a root with $q\neq0$ would have $X^{2}$ with a nonzero $\Pi_{\mathrm{id},-}$ coordinate; so no such root exists. In case 3, $X^{2}=(p^{2},q^{2})=(0,0)$ forces $p=q=0$.

**Corollary (roots come in opposite pairs).** If $X$ is a root of $\breve Q$ then so is $-X$, since $(-X)^{2}=X^{2}$. The pair $\pm X$ is the same element only when $X=0$, which happens only in case 3. In case 1 the four roots form **two** opposite pairs, $\pm X$ and $\pm X'$, where
$$
X=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-},\qquad X'=p\Pi_{\mathrm{id},+}-q\Pi_{\mathrm{id},-},
$$
and $X'$ is the **conjugate root**, obtained from $X$ by negating its second idempotent coordinate; the two pairs are distinct because $q\neq0$.

**Corollary (the classification by the idempotent lines).** The condition $Q_{\mathrm{id},+}=0$ is exactly $\breve Q=Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$, that is $\breve Q$ on the idempotent line $\mathbb{C}\Pi_{\mathrm{id},-}$; the condition $Q_{\mathrm{id},-}=0$ is exactly $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}$, that is $\breve Q$ on the line $\mathbb{C}\Pi_{\mathrm{id},+}$. So the count of the roots of $\breve Q$ is read from the position of $\breve Q$ with respect to the two lines:

| position of $\breve Q$ | count of roots |
|---|---|
| on neither of $\mathbb{C}\Pi_{\mathrm{id},+}$, $\mathbb{C}\Pi_{\mathrm{id},-}$ | four |
| on exactly one of the two lines, $\breve Q\neq0$ | two |
| $\breve Q=0$ | one |

There is no empty row: **the square-root problem is solvable for every radicand.**

## The Roots in the Real Coordinates

**In the real basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ the root formulas are polynomial in the two complex square roots, and the count is the one above.**

Writing the complex square roots in the real coordinates displays the four-dimensional nature of the answer. If $p=p_{r}+ip_{i}$ and $q=q_{r}+iq_{i}$, then the root $X=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}=\tfrac12(p+q)+\tfrac12(p-q)i\vec u_{\mathrm r}$ has the four real coordinates
$$
X=\tfrac12(p_{r}+q_{r})+\tfrac12(p_{i}+q_{i})i+\tfrac12(p_{r}-q_{r})i\vec u_{\mathrm r}+\tfrac12(p_{i}-q_{i})(-\vec u_{\mathrm r}) .
$$
The element $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ has $Q_{\mathrm{id},+}=Q_{\mathrm{sc}}+Q_{\mathrm{vect}}$ and $Q_{\mathrm{id},-}=Q_{\mathrm{sc}}-Q_{\mathrm{vect}}$, so the two complex equations are
$$
\boxed{\; p^{2}=Q_{\mathrm{sc}}+Q_{\mathrm{vect}},\qquad q^{2}=Q_{\mathrm{sc}}-Q_{\mathrm{vect}} \;}.
$$
The **first** is solved by $p$ a square root of $Q_{\mathrm{sc}}+Q_{\mathrm{vect}}$ and the **second** by $q$ a square root of $Q_{\mathrm{sc}}-Q_{\mathrm{vect}}$; the four roots of the generic case are the four ways of pairing the two signs. The two special rows are read as the two equations $Q_{\mathrm{sc}}+Q_{\mathrm{vect}}=0$ and $Q_{\mathrm{sc}}-Q_{\mathrm{vect}}=0$, which are the two idempotent lines $\mathbb{C}\Pi_{\mathrm{id},-}$ and $\mathbb{C}\Pi_{\mathrm{id},+}$ of the algebra.

**Remark (the two square roots of the norm).** The product $Q_{\mathrm{id},+}Q_{\mathrm{id},-}=(Q_{\mathrm{sc}}+Q_{\mathrm{vect}})(Q_{\mathrm{sc}}-Q_{\mathrm{vect}})=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=\langle \breve Q\rangle_{\mathrm{ts}}$ is the norm of *Norm and Invertibility in the Algebra of the Reduced Biquaternions*, and the two equations display its two factors: the norm of the radicand is the product of the norms of the idempotent coordinates, $\langle \breve Q\rangle_{\mathrm{ts}}=p^{2}q^{2}=(pq)^{2}$, and the two lines are exactly where one factor dies.

## The Central Values

**The three central values $\breve Q=-1,0,+1$ recover the three sets of the companion articles on the roots of one and of zero.**

**$\breve Q=1$ ($Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=1$).** Both coordinates are nonzero, so the row is the four-root one: $p,q\in\{+1,-1\}$ and the roots are
$$
X=\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}=1,\qquad X=\Pi_{\mathrm{id},+}-\Pi_{\mathrm{id},-}=i\vec u_{\mathrm r},\qquad X=-\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}=-i\vec u_{\mathrm r},\qquad X=-\Pi_{\mathrm{id},+}-\Pi_{\mathrm{id},-}=-1,
$$
namely the four elements $1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}$ of *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*. The two opposite pairs are $\pm 1$ and $\pm i\vec u_{\mathrm r}$.

**$\breve Q=0$ ($Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=0$).** The third case: the only root is $X=0$, which is the statement of *Square Roots of Zero and the Nilpotents of the Algebra of the Reduced Biquaternions* that the multiplication has no nonzero nilpotent.

**$\breve Q=-1$ ($Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=-1$).** Both coordinates are nonzero, so there are four roots, with $p,q\in\{+i,-i\}$:
$$
X=\pm i\,\Pi_{\mathrm{id},+}\pm i\,\Pi_{\mathrm{id},-},
$$
that is the four elements $\pm i$ and $\mp \vec u_{\mathrm r}$, the roots of $-1$ of *Special Element and Peirce Conventions*, §*The Root Convention*; they are the roots of one multiplied by $i$. The example shows that the four-root count is shared by $1$ and $-1$ and that the two sets are the translate of one another by $i$.

The agreement of the three special cases with the direct computations of the companion articles is the check that the general method and those computations are the same computation.

## Worked Examples

The examples are computed from the theorem and verified by squaring.

**A generic element.** For $\breve Q=2+3i\vec u_{\mathrm r}$ the idempotent coordinates are $Q_{\mathrm{id},+}=5$ and $Q_{\mathrm{id},-}=-1$, both nonzero, so there are four roots. Taking $p=\sqrt5$ and $q=i$,
$$
X=\sqrt5\,\Pi_{\mathrm{id},+}+i\,\Pi_{\mathrm{id},-}=\frac{\sqrt5+i}{2}+\frac{\sqrt5-i}{2}i\vec u_{\mathrm r},
$$
and the four roots are $\pm X$ and $\pm X'$ with $X'=\sqrt5\,\Pi_{\mathrm{id},+}-i\,\Pi_{\mathrm{id},-}$. Squaring gives $X^{2}=5\Pi_{\mathrm{id},+}+(-1)\Pi_{\mathrm{id},-}=2+3i\vec u_{\mathrm r}=\breve Q$, since $Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}=\tfrac12(Q_{\mathrm{id},+}+Q_{\mathrm{id},-})+\tfrac12(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})i\vec u_{\mathrm r}=2+3i\vec u_{\mathrm r}$.

**An element of one line.** For $\breve Q=\Pi_{\mathrm{id},+}$ the coordinates are $Q_{\mathrm{id},+}=1$, $Q_{\mathrm{id},-}=0$; the row is the two-root one, and the roots are
$$
X=\pm\Pi_{\mathrm{id},+},
$$
which square to $\Pi_{\mathrm{id},+}^{2}=\Pi_{\mathrm{id},+}$ and $(-\Pi_{\mathrm{id},+})^{2}=\Pi_{\mathrm{id},+}$. The element $\Pi_{\mathrm{id},+}$ is a zero divisor (its product with $\Pi_{\mathrm{id},-}$ is $0$), and it has two roots although its norm $\langle \Pi_{\mathrm{id},+}\rangle_{\mathrm{ts}}=0$ vanishes.

**The origin.** For $\breve Q=0$ the only root is $X=0$; this is case 3 and the statement that the multiplication is reduced.

**A root of $-1$ and a root of $i\vec u_{\mathrm r}$ beside it.** The element $\breve Q=-1$ has the four roots $\pm i,\mp \vec u_{\mathrm r}$. The element $\breve Q=i\vec u_{\mathrm r}$ has $Q_{\mathrm{id},+}=1$, $Q_{\mathrm{id},-}=-1$, both nonzero, so four roots; with $p=1$ and $q=i$,
$$
X=\Pi_{\mathrm{id},+}+i\,\Pi_{\mathrm{id},-}=\frac{1+i}{2}+\frac{1-i}{2}i\vec u_{\mathrm r},
$$
and squaring gives $\Pi_{\mathrm{id},+}+(-1)\Pi_{\mathrm{id},-}=i\vec u_{\mathrm r}$. The four roots of $i\vec u_{\mathrm r}$ are $\pm X$ and $\pm X'$, the two opposite pairs the theorem produces.

## Summary

The square-root problem $X^{2}=\breve Q$ in the multiplication is solved by the idempotent coordinates: with $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$ and $X=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$ the squaring is componentwise, $X^{2}=p^{2}\Pi_{\mathrm{id},+}+q^{2}\Pi_{\mathrm{id},-}$, and the equation is the pair of complex equations $p^{2}=Q_{\mathrm{id},+}$, $q^{2}=Q_{\mathrm{id},-}$. Because $\mathbb{C}$ is algebraically closed **every element has a square root**, and the count is read from the position of the radicand: **four** roots when $\breve Q$ lies on neither idempotent line, **two** when it lies on exactly one and is not $0$, and **one** when $\breve Q=0$. In the generic case the roots are $\pm p\Pi_{\mathrm{id},+}\pm q\Pi_{\mathrm{id},-}$ with the signs independent, forming the two opposite pairs $\pm X$ and $\pm X'$ with $X'=p\Pi_{\mathrm{id},+}-q\Pi_{\mathrm{id},-}$ the conjugate root. The three central values reproduce the four roots of one of *Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*, the single root of zero of *Square Roots of Zero and the Nilpotents of the Algebra of the Reduced Biquaternions*, and the four roots of $-1$; the norm $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}$ is the product $(Q_{\mathrm{sc}}+Q_{\mathrm{vect}})(Q_{\mathrm{sc}}-Q_{\mathrm{vect}})=(pq)^{2}$ of the two idempotent coordinates, and its vanishing set is the union of the two idempotent lines. No radicand is rootless.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{red}}$ | Reduced biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$ |
| $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ | The radicand, $Q_{\mathrm{sc}},Q_{\mathrm{vect}}\in\mathbb{C}$ |
| $X=p\Pi_{\mathrm{id},+}+q\Pi_{\mathrm{id},-}$ | A square root, in the idempotent coordinates |
| $Q_{\mathrm{id},+}=Q_{\mathrm{sc}}+Q_{\mathrm{vect}},\ Q_{\mathrm{id},-}=Q_{\mathrm{sc}}-Q_{\mathrm{vect}}$ | The idempotent coordinates of $\breve Q$, with $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+}+Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$ |
| $p,q$ | Square roots of $Q_{\mathrm{id},+}$ and $Q_{\mathrm{id},-}$ |
| $X'=p\Pi_{\mathrm{id},+}-q\Pi_{\mathrm{id},-}$ | The conjugate root, the partner of $X$ in the second opposite pair |
| $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ | The two nontrivial idempotents |
| $\langle \breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^{2}-Q_{\mathrm{vect}}^{2}=(Q_{\mathrm{sc}}+Q_{\mathrm{vect}})(Q_{\mathrm{sc}}-Q_{\mathrm{vect}})$ | The norm of the multiplication |

## Further Reading

- [Introduction to the Algebra of the Reduced Biquaternions](introduction-to-the-algebra-of-the-reduced-biquaternions.html), for the multiplication and the idempotent coordinates.
- [Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions](square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.html), for the roots of one.
- [Square Roots of Zero and the Nilpotents of the Algebra of the Reduced Biquaternions](square-roots-of-zero-and-the-nilpotents-of-the-algebra-of-the-reduced-biquaternions.html), for the roots of zero.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the norm and its vanishing set.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the two idempotent lines.
- [Square Roots of an Element](the-square-roots-of-a-general-element-in-the-biquaternion-algebra.html), for the non-split companion, whose root set can be empty.
