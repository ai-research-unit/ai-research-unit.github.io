# __The Element and the Multiplication of the Duo-Complex Algebra__

## Introduction

An element of the duo-complex algebra is a couple of complex coefficients on the Peirce basis,
$$
Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}},
\qquad Q_+,Q_-\in\mathbb{C},
$$
with the four relations of the basis displayed in *Duo-Complex Numbers*. This article writes the element, its powers and its products in these coordinates.

## The Element and the Coordinates

**The element is a pair of complex numbers and the subscripts name the coefficients of the two basis elements.**

**Definition.** The **coordinates** of $Q\in\mathcal{D}$ are the unique scalars $Q_+,Q_-\in\mathbb{C}$ with
$$
Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}.
$$
The scalar $Q_+$ is the **idempotent coefficient** and $Q_-$ the **nilpotent coefficient**.

**Proposition (addition and scalar multiplication).** For $Q_1,Q_2\in\mathcal{D}$ and $\lambda\in\mathbb{C}$,
$$
Q_1+Q_2=(Q_{1+}+Q_{2+})Q_{\mathrm{id}}
+(Q_{1-}+Q_{2-})Q_{\mathrm{nil}},
\qquad
\lambda Q=(\lambda Q_+)Q_{\mathrm{id}}+(\lambda Q_-)Q_{\mathrm{nil}}.
$$

*Proof.* Componentwise addition and scalar multiplication in the vector space with basis $Q_{\mathrm{id}},Q_{\mathrm{nil}}$. ∎

**Remark (the signs $+$ and $-$).** The subscript $+$ marks the coefficient of $Q_{\mathrm{id}}$ and the subscript $-$ the coefficient of $Q_{\mathrm{nil}}$. The signs refer to the basis elements; they are not placed on a basis vector, and a numbered element keeps the number before the sign, $Q_{1+}$ and $Q_{1-}$.

## The Powers

**The power law is linear: every positive power of $Q$ is a scalar multiple of $Q$.**

**Theorem (the powers).** For every $n\ge1$,
$$
Q^{n}=Q_+^{\,n-1}Q
=Q_+^{\,n}Q_{\mathrm{id}}+Q_+^{\,n-1}Q_-Q_{\mathrm{nil}}.
$$
In particular
$$
Q^{2}=Q_+Q=Q_+^{2}Q_{\mathrm{id}}+Q_+Q_-Q_{\mathrm{nil}}.
$$

*Proof.* Induction on $n$. For $n=1$ the identity is $Q=Q$. If $Q^{n}=Q_+^{\,n-1}Q$, then
$$
Q^{n+1}=Q_+^{\,n-1}Q^{2}=Q_+^{\,n-1}\bigl(Q_+Q\bigr)
=Q_+^{\,n}Q,
$$
where $Q^{2}=Q_+Q$ follows from the product formula. ∎

**Corollary (the nilpotents square to zero).** An element $Q$ satisfies $Q^{2}=0$ if and only if $Q_+=0$, that is if and only if $Q\in\mathbb{C}Q_{\mathrm{nil}}$. Every nonzero nilpotent has square zero and no higher power.

## The Multiplication

**The product depends only on the idempotent coefficients and on the first element's nilpotent coefficient.**

**Theorem (the product in coordinates).** For $Q_1,Q_2\in\mathcal{D}$,
$$
Q_1Q_2=Q_{1+}Q_{2+}\,Q_{\mathrm{id}}
+Q_{1-}Q_{2+}\,Q_{\mathrm{nil}}.
$$

*Proof.* Expand by bilinearity:
$$
Q_1Q_2
=Q_{1+}Q_{2+}Q_{\mathrm{id}}^{2}
+Q_{1+}Q_{2-}Q_{\mathrm{id}}Q_{\mathrm{nil}}
+Q_{1-}Q_{2+}Q_{\mathrm{nil}}Q_{\mathrm{id}}
+Q_{1-}Q_{2-}Q_{\mathrm{nil}}^{2}.
$$
Using $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$, $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$, $Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}}$, $Q_{\mathrm{nil}}^{2}=0$ gives the formula. ∎

**The coordinates of the product.** The first coordinate is $Q_{1+}Q_{2+}$ and the second is $Q_{1-}Q_{2+}$; the coefficient $Q_{2-}$ of the right factor does not appear.

**Proposition (the commutator).** For $Q_1,Q_2\in\mathcal{D}$,
$$
[Q_1,Q_2]=Q_1Q_2-Q_2Q_1
=\bigl(Q_{1-}Q_{2+}-Q_{2-}Q_{1+}\bigr)Q_{\mathrm{nil}}.
$$

*Proof.* Subtract the product formula for $Q_2Q_1$ from the one for $Q_1Q_2$. ∎

**Proposition (associativity).** The product is associative:
$(Q_1Q_2)Q_3=Q_1(Q_2Q_3)$.

*Proof.* Both sides equal
$Q_{1+}Q_{2+}Q_{3+}Q_{\mathrm{id}}
+Q_{1-}Q_{2+}Q_{3+}Q_{\mathrm{nil}}$. ∎

## The Products by the Basis

**Multiplication by the two basis elements is read directly from the relations.**

**Proposition.** For every $Q\in\mathcal{D}$,
$$
QQ_{\mathrm{id}}=Q,\qquad
QQ_{\mathrm{nil}}=0,\qquad
Q_{\mathrm{id}}Q=Q_+Q_{\mathrm{id}},\qquad
Q_{\mathrm{nil}}Q=Q_+Q_{\mathrm{nil}}.
$$

*Proof.* Set one factor equal to $Q_{\mathrm{id}}$ or $Q_{\mathrm{nil}}$ in the product formula; for example $QQ_{\mathrm{id}}=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}=Q$. ∎

**The right action by $Q_{\mathrm{id}}$ is the identity; the right action by $Q_{\mathrm{nil}}$ is zero; the left action by either basis element keeps only the idempotent coefficient.**

## The Change of Basis

**A second basis is obtained by replacing $Q_{\mathrm{id}}$ by another right identity.**

**Proposition.** For $\lambda\in\mathbb{C}$ the pair
$$
Q'_{\mathrm{id}}=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}},\qquad
Q'_{\mathrm{nil}}=Q_{\mathrm{nil}}
$$
is a basis of $\mathcal{D}$ and satisfies the same four relations.

*Proof.* The matrix of the change is lower triangular with diagonal $(1,1)$, so the pair is a basis. The relations follow from the formulas: $(Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}})^{2}=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$, the mixed products vanish or return $Q_{\mathrm{nil}}$ as required, and $Q_{\mathrm{nil}}^{2}=0$. ∎

## Summary

An element of the duo-complex algebra is $Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}$ with complex coefficients. Its powers are $Q^{n}=Q_+^{\,n-1}Q$ for $n\ge1$, so $Q^{2}=Q_+Q$ and the nilpotents are exactly $\mathbb{C}Q_{\mathrm{nil}}$. The product is
$$
Q_1Q_2=Q_{1+}Q_{2+}\,Q_{\mathrm{id}}
+Q_{1-}Q_{2+}\,Q_{\mathrm{nil}},
$$
the algebra is associative and noncommutative, and $QQ_{\mathrm{id}}=Q$, $QQ_{\mathrm{nil}}=0$, $Q_{\mathrm{id}}Q=Q_+Q_{\mathrm{id}}$, $Q_{\mathrm{nil}}Q=Q_+Q_{\mathrm{nil}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}$ | generic element, coefficients $Q_+,Q_-\in\mathbb{C}$ |
| $Q^{n}=Q_+^{\,n-1}Q$ | positive powers, $n\ge1$ |
| $Q^{2}=Q_+Q$ | square in coordinates |
| $Q_1Q_2=Q_{1+}Q_{2+}Q_{\mathrm{id}}+Q_{1-}Q_{2+}Q_{\mathrm{nil}}$ | product in coordinates |
| $[Q_1,Q_2]$ | commutator, valued in $\mathbb{C}Q_{\mathrm{nil}}$ |
| $QQ_{\mathrm{id}}=Q$ | right identity $Q_{\mathrm{id}}$ |
| $QQ_{\mathrm{nil}}=0$ | right annihilation by $Q_{\mathrm{nil}}$ |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Algebra Axioms of the Duo-Complex Algebra](the-algebra-axioms-of-the-duo-complex-algebra.html), for the axioms and the centre.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the classes of element.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the left and right multiplications.
