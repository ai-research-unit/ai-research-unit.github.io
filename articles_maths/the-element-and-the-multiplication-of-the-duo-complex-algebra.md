# __The Element and the Multiplication of the Duo-Complex Algebra__

## Introduction

An element of the duo-complex algebra is a couple of complex coefficients on the Peirce basis,
$$
Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}},
\qquad Q_{\mathrm{id}},Q_{\mathrm{nil}}\in\mathbb{C},
$$
with the four relations of the basis displayed in *Duo-Complex Numbers*. This article writes the element, its powers and its products in these coordinates.

## The Element and the Coordinates

**The element is a pair of complex numbers and the subscripts name the coefficients of the two basis elements.**

**Definition.** The **coordinates** of $Q\in\mathcal{D}$ are the unique scalars $Q_{\mathrm{id}},Q_{\mathrm{nil}}\in\mathbb{C}$ with
$$
Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}.
$$
The scalar $Q_{\mathrm{id}}$ is the **idempotent coefficient** and $Q_{\mathrm{nil}}$ the **nilpotent coefficient**.

**Proposition (addition and scalar multiplication).** For $Q_1,Q_2\in\mathcal{D}$ and $\lambda\in\mathbb{C}$,
$$
Q_1+Q_2=(Q_{1\mathrm{id}}+Q_{2\mathrm{id}})\Pi_{\mathrm{id}}
+(Q_{1\mathrm{nil}}+Q_{2\mathrm{nil}})\Pi_{\mathrm{nil}},
\qquad
\lambda Q=(\lambda Q_{\mathrm{id}})\Pi_{\mathrm{id}}+(\lambda Q_{\mathrm{nil}})\Pi_{\mathrm{nil}}.
$$

*Proof.* Componentwise addition and scalar multiplication in the vector space with basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$. ∎

**Remark (the subscripts $\mathrm{id}$ and $\mathrm{nil}$).** The subscript $\mathrm{id}$ marks the coefficient of $\Pi_{\mathrm{id}}$ and the subscript $\mathrm{nil}$ the coefficient of $\Pi_{\mathrm{nil}}$. The subscripts name the basis elements; they are not placed on a basis vector, and a numbered element keeps the number before the subscript, $Q_{1\mathrm{id}}$ and $Q_{1\mathrm{nil}}$.

## The Powers

**The power law is linear: every positive power of $Q$ is a scalar multiple of $Q$.**

**Theorem (the powers).** For every $n\ge1$,
$$
Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q
=Q_{\mathrm{id}}^{\,n}\Pi_{\mathrm{id}}+Q_{\mathrm{id}}^{\,n-1}Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}.
$$
In particular
$$
Q^{2}=Q_{\mathrm{id}}Q=Q_{\mathrm{id}}^{2}\Pi_{\mathrm{id}}+Q_{\mathrm{id}}Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}.
$$

*Proof.* Induction on $n$. For $n=1$ the identity is $Q=Q$. If $Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q$, then
$$
Q^{n+1}=Q_{\mathrm{id}}^{\,n-1}Q^{2}=Q_{\mathrm{id}}^{\,n-1}\bigl(Q_{\mathrm{id}}Q\bigr)
=Q_{\mathrm{id}}^{\,n}Q,
$$
where $Q^{2}=Q_{\mathrm{id}}Q$ follows from the product formula. ∎

**Corollary (the nilpotents square to zero).** An element $Q$ satisfies $Q^{2}=0$ if and only if $Q_{\mathrm{id}}=0$, that is if and only if $Q\in\mathbb{C}\Pi_{\mathrm{nil}}$. Every nonzero nilpotent has square zero and no higher power.

## The Multiplication

**The product depends only on the idempotent coefficients and on the first element's nilpotent coefficient.**

**Theorem (the product in coordinates).** For $Q_1,Q_2\in\mathcal{D}$,
$$
Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{id}}
+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{nil}}.
$$

*Proof.* Expand by bilinearity:
$$
Q_1Q_2
=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\Pi_{\mathrm{id}}^{2}
+Q_{1\mathrm{id}}Q_{2\mathrm{nil}}\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}
+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}
+Q_{1\mathrm{nil}}Q_{2\mathrm{nil}}\Pi_{\mathrm{nil}}^{2}.
$$
Using $\Pi_{\mathrm{id}}^{2}=\Pi_{\mathrm{id}}$, $\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=0$, $\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}}$, $\Pi_{\mathrm{nil}}^{2}=0$ gives the formula. ∎

**The coordinates of the product.** The first coordinate is $Q_{1\mathrm{id}}Q_{2\mathrm{id}}$ and the second is $Q_{1\mathrm{nil}}Q_{2\mathrm{id}}$; the coefficient $Q_{2\mathrm{nil}}$ of the right factor does not appear.

**Proposition (the commutator).** For $Q_1,Q_2\in\mathcal{D}$,
$$
[Q_1,Q_2]=Q_1Q_2-Q_2Q_1
=\bigl(Q_{1\mathrm{nil}}Q_{2\mathrm{id}}-Q_{2\mathrm{nil}}Q_{1\mathrm{id}}\bigr)\Pi_{\mathrm{nil}}.
$$

*Proof.* Subtract the product formula for $Q_2Q_1$ from the one for $Q_1Q_2$. ∎

**Proposition (associativity).** The product is associative:
$(Q_1Q_2)Q_3=Q_1(Q_2Q_3)$.

*Proof.* Both sides equal
$Q_{1\mathrm{id}}Q_{2\mathrm{id}}Q_{3\mathrm{id}}\Pi_{\mathrm{id}}
+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}Q_{3\mathrm{id}}\Pi_{\mathrm{nil}}$. ∎

## The Products by the Basis

**Multiplication by the two basis elements is read directly from the relations.**

**Proposition.** For every $Q\in\mathcal{D}$,
$$
Q\Pi_{\mathrm{id}}=Q,\qquad
Q\Pi_{\mathrm{nil}}=0,\qquad
\Pi_{\mathrm{id}}Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}},\qquad
\Pi_{\mathrm{nil}}Q=Q_{\mathrm{id}}\Pi_{\mathrm{nil}}.
$$

*Proof.* Set one factor equal to $\Pi_{\mathrm{id}}$ or $\Pi_{\mathrm{nil}}$ in the product formula; for example $Q\Pi_{\mathrm{id}}=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}=Q$. ∎

**The right action by $\Pi_{\mathrm{id}}$ is the identity; the right action by $\Pi_{\mathrm{nil}}$ is zero; the left action by either basis element keeps only the idempotent coefficient.**

## The Change of Basis

**A second basis is obtained by replacing $\Pi_{\mathrm{id}}$ by another right identity.**

**Proposition.** For $\lambda\in\mathbb{C}$ the pair
$$
\Pi'_{\mathrm{id}}=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}},\qquad
\Pi'_{\mathrm{nil}}=\Pi_{\mathrm{nil}}
$$
is a basis of $\mathcal{D}$ and satisfies the same four relations.

*Proof.* The matrix of the change is lower triangular with diagonal $(1,1)$, so the pair is a basis. The relations follow from the formulas: $(\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}})^{2}=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$, the mixed products vanish or return $\Pi_{\mathrm{nil}}$ as required, and $\Pi_{\mathrm{nil}}^{2}=0$. ∎

## Summary

An element of the duo-complex algebra is $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ with complex coefficients. Its powers are $Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q$ for $n\ge1$, so $Q^{2}=Q_{\mathrm{id}}Q$ and the nilpotents are exactly $\mathbb{C}\Pi_{\mathrm{nil}}$. The product is
$$
Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{id}}
+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{nil}},
$$
the algebra is associative and noncommutative, and $Q\Pi_{\mathrm{id}}=Q$, $Q\Pi_{\mathrm{nil}}=0$, $\Pi_{\mathrm{id}}Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}$, $\Pi_{\mathrm{nil}}Q=Q_{\mathrm{id}}\Pi_{\mathrm{nil}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ | generic element, coefficients $Q_{\mathrm{id}},Q_{\mathrm{nil}}\in\mathbb{C}$ |
| $Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q$ | positive powers, $n\ge1$ |
| $Q^{2}=Q_{\mathrm{id}}Q$ | square in coordinates |
| $Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\Pi_{\mathrm{id}}+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\Pi_{\mathrm{nil}}$ | product in coordinates |
| $[Q_1,Q_2]$ | commutator, valued in $\mathbb{C}\Pi_{\mathrm{nil}}$ |
| $Q\Pi_{\mathrm{id}}=Q$ | right identity $\Pi_{\mathrm{id}}$ |
| $Q\Pi_{\mathrm{nil}}=0$ | right annihilation by $\Pi_{\mathrm{nil}}$ |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Algebra Axioms of the Duo-Complex Algebra](the-algebra-axioms-of-the-duo-complex-algebra.html), for the axioms and the centre.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the classes of element.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the left and right multiplications.
