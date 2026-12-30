# __Annihilators of the Algebra of the Reduced Biquaternions__

## Introduction

This article reads the **annihilators** of the multiplication. For an element $\breve Q_{1}$ the annihilator is
$$
\operatorname{Ann}(\breve Q_{1})=\{\breve Q_{2}:\breve Q_{1}\breve Q_{2}=0\},
$$
the set of elements the multiplication by $\breve Q_{1}$ kills. The result is a **dichotomy**: the annihilator of an **invertible** is $\{0\}$, and the annihilator of a **zero divisor** is a whole idempotent line,
$$
\operatorname{Ann}(Q_+\Pi_{\mathrm{id},++})=\mathbb{C}\Pi_{\mathrm{id},--},\qquad \operatorname{Ann}(Q_-\Pi_{\mathrm{id},--})=\mathbb{C}\Pi_{\mathrm{id},++}\qquad(Q_+,Q_-\neq0),
$$
the **other** line, of real dimension two. The annihilator of $0$ is the whole algebra. Because the algebra is commutative, the left and the right annihilators coincide, and the annihilator of an element is a two-sided ideal; the two maximal ideals $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$ are the annihilators of each other.

The article also reads the **two-sided annihilator of the structure**, the set of elements that annihilate the algebra, and records that it is $\{0\}$ because the algebra is unital. The two results are different: the annihilators of the elements are the two lines, and the annihilator of the algebra is trivial.

**The results.** The left and the right annihilators of an element coincide, since the multiplication is commutative, and they are an ideal. The annihilator of an invertible element is $\{0\}$; the annihilator of a nonzero element of one idempotent line is the other idempotent line, a complex line of real dimension two; the annihilator of $0$ is the whole algebra; and the annihilator of the whole algebra is $\{0\}$. The map $\breve Q\mapsto\operatorname{Ann}(\breve Q)$ takes the invertibles and $0$ to the two trivial ideals and the two lines to each other, so the set of annihilators of the elements is the set of the four ideals of the algebra.

## The Annihilator of an Element

### Left and Right, They Coincide

**The left and the right annihilators of an element are equal, because the multiplication is commutative.**

**Definition.** For $\breve Q_{1}\in\mathbb{B}_{\mathrm{red}}$,
$$
\operatorname{Ann}(\breve Q_{1})=\{\breve Q_{2}:\breve Q_{1}\breve Q_{2}=0\}
$$
is the **annihilator** of $\breve Q_{1}$. Since the multiplication is commutative (*Introduction to the Algebra of the Reduced Biquaternions*), the left annihilator $\{\breve Q_{2}:\breve Q_{2}\breve Q_{1}=0\}$ and the right annihilator $\{\breve Q_{2}:\breve Q_{1}\breve Q_{2}=0\}$ are the same set, so the word needs no side.

**Proposition.** The annihilator of an element is a two-sided ideal of the algebra.

*Proof.* If $\breve Q_{1}\breve Q_{2}=0$ and $\breve Q_{1}\breve Q_{3}=0$ then $\breve Q_{1}(\breve Q_{2}+\breve Q_{3})=0$; if $\breve Q_{1}\breve Q_{2}=0$ and $\breve Q_{3}$ is any element then $\breve Q_{1}(\breve Q_{3}\breve Q_{2})=(\breve Q_{1}\breve Q_{3})\breve Q_{2}=(\breve Q_{3}\breve Q_{1})\breve Q_{2}=\breve Q_{3}(\breve Q_{1}\breve Q_{2})=0$, using the associativity and the commutativity. Hence $\operatorname{Ann}(\breve Q_{1})$ is closed under addition and under multiplication by an arbitrary element, that is an ideal.

### The Annihilator of an N-Regular

**The annihilator of an invertible element is $\{0\}$.**

**Theorem.** If $\langle \breve Q_{1}\rangle_{\mathrm{ts}}\neq0$ then $\operatorname{Ann}(\breve Q_{1})=\{0\}$.

*Proof.* If $\breve Q_{1}\breve Q_{2}=0$ then multiplying by $\breve Q_{1}^{-1}$ gives $\breve Q_{2}=\breve Q_{1}^{-1}(\breve Q_{1}\breve Q_{2})=0$, and the inverse exists by *Norm and Invertibility in the Algebra of the Reduced Biquaternions*. So no nonzero element is annihilated by an invertible element.

### The Annihilator of a Zero Divisor

**The annihilator of a nonzero element of one idempotent line is the other idempotent line, a complex line of real dimension two.**

**Theorem (the annihilator of a line).** For $Q_+,Q_-\in\mathbb{C}^{\times}$,
$$
\boxed{\; \operatorname{Ann}(Q_+\Pi_{\mathrm{id},++})=\mathbb{C}\Pi_{\mathrm{id},--},\qquad \operatorname{Ann}(Q_-\Pi_{\mathrm{id},--})=\mathbb{C}\Pi_{\mathrm{id},++} \;}.
$$

*Proof.* Write $\breve Q_2 = Q_{2t} + Q_{2r}\vec u_{\mathrm r}$ and read it in the idempotent coordinates $\breve Q_{2}=Q_{2+}\Pi_{\mathrm{id},++}+Q_{2-}\Pi_{\mathrm{id},--}$, with $Q_{2+} = Q_{2t} - iQ_{2r}$ and $Q_{2-} = Q_{2t} + iQ_{2r}$. Then $(Q_+\Pi_{\mathrm{id},++})\breve Q_{2}=Q_+Q_{2+}\Pi_{\mathrm{id},++}$, because $\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ (*Zero Divisors of the Algebra of the Reduced Biquaternions*), and this is zero iff $Q_{2+}=0$, since $Q_+\neq0$ and a complex number has no zero divisors. The condition $Q_{2+}=0$ is $\breve Q_2 = Q_{2t} - iQ_{2t}\vec u_{\mathrm r} = Q_{2t}(1 - i\vec u_{\mathrm r}) = Q_{2-}\Pi_{\mathrm{id},--}$ with $Q_{2-} = 2Q_{2t} \in \mathbb{C}$, that is $\breve Q_{2}\in\mathbb{C}\Pi_{\mathrm{id},--}$. The same computation on the other line.

**Corollary (the two lines annihilate each other).** The two maximal ideals are the annihilators of each other,
$$
\boxed{\; \operatorname{Ann}(\mathbb{C}\Pi_{\mathrm{id},++})=\mathbb{C}\Pi_{\mathrm{id},--},\qquad \operatorname{Ann}(\mathbb{C}\Pi_{\mathrm{id},--})=\mathbb{C}\Pi_{\mathrm{id},++} \;},
$$
and each is a complex line of real dimension two.

*Proof.* The annihilator of a set is the intersection of the annihilators of its elements; every nonzero element of the line has the same annihilator, the other line, and the element $0$ of the line has the whole algebra, so the intersection is the other line.

### The Annihilators of Zero and of the Subsets

**The annihilator of $0$ is the whole algebra, and the annihilator of the set of all zero divisors is $\{0\}$.**

**Theorem.** $\operatorname{Ann}(0)=\mathbb{B}_{\mathrm{red}}$, and $\operatorname{Ann}(\mathcal{N}\cup\{0\})=\{0\}$, where $\mathcal{N}$ is the null cone.

*Proof.* $0\cdot \breve Q_{2}=0$ for every $\breve Q_{2}$, so the annihilator of $0$ is the whole algebra. If $\breve Q_{2}$ annihilates every zero divisor, then in particular $\breve Q_{2}\Pi_{\mathrm{id},++}=0$ and $\breve Q_{2}\Pi_{\mathrm{id},--}=0$; expanding $\breve Q_{2}=Q_{2+}\Pi_{\mathrm{id},++}+Q_{2-}\Pi_{\mathrm{id},--}$ gives $Q_{2+}=Q_{2-}=0$, so $\breve Q_{2}=0$.

## The Annihilator in the Peirce Coordinates

**Proposition (the coordinate formula).** Let $\breve Q=\breve Q_+\Pi_{\mathrm{id},++}+\breve Q_-\Pi_{\mathrm{id},--}$ and $\breve R=\breve R_+\Pi_{\mathrm{id},++}+\breve R_-\Pi_{\mathrm{id},--}$. Then

$$
\breve Q\breve R=0\iff \breve Q_+\breve R_+=0\ \text{and}\ \breve Q_-\breve R_-=0,
$$

and therefore

$$
\operatorname{Ann}(\breve Q)=\begin{cases}\{0\}, & \breve Q_+\neq0,\ \breve Q_-\neq0,\\ \mathbb C\Pi_{\mathrm{id},++}, & \breve Q_+=0,\ \breve Q_-\neq0,\\ \mathbb C\Pi_{\mathrm{id},--}, & \breve Q_+\neq0,\ \breve Q_-=0,\\ \mathbb B_{\mathrm{red}}, & \breve Q_+=0,\ \breve Q_-=0.\end{cases}
$$

*Proof.* The product is componentwise in the idempotent coordinates, $\breve Q\breve R=\breve Q_+\breve R_+\Pi_{\mathrm{id},++}+\breve Q_-\breve R_-\Pi_{\mathrm{id},--}$, so it vanishes iff both coordinates vanish. If $\breve Q_+\neq0$ then $\breve R_+=0$, that is $\breve R\in\mathbb C\Pi_{\mathrm{id},--}$; if $\breve Q_+=0$ the coordinate $\breve R_+$ is free. Reading the four cases gives the display.

**Corollary (the annihilator is the sum of the lines of the vanished coordinates).** The annihilator of $\breve Q$ is the direct sum of the idempotent lines attached to the coordinates of $\breve Q$ that vanish; it is the other line for a nonzero element of one line, the whole algebra for $0$, and $\{0\}$ for an invertible element.

*Proof.* The display of the proposition: each vanishing coordinate releases the corresponding line $\mathbb C\Pi_{\mathrm{id},\pm\pm}$, and the non-vanishing coordinate forces the corresponding coordinate of $\breve R$ to vanish. The released lines are a direct sum because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$.

**Corollary (the annihilator of a line in the coordinates).** For $a,b\in\mathbb C^{\times}$,

$$
\operatorname{Ann}(a\Pi_{\mathrm{id},++}+b\Pi_{\mathrm{id},--})=\{0\},\qquad \operatorname{Ann}(a\Pi_{\mathrm{id},++})=\mathbb C\Pi_{\mathrm{id},--},\qquad \operatorname{Ann}(b\Pi_{\mathrm{id},--})=\mathbb C\Pi_{\mathrm{id},++}.
$$

*Proof.* The cases $(\breve Q_+,\breve Q_-)=(a,b)$, $(a,0)$ and $(0,b)$ of the display.

## Annihilators and the Zero Divisors

**Theorem (the annihilator characterizes the zero divisors).** For $\breve Q\in\mathbb B_{\mathrm{red}}$,

$$
\breve Q\ \text{is a zero divisor}\iff \operatorname{Ann}(\breve Q)\neq\{0\}.
$$

*Proof.* A zero divisor is a nonzero element $\breve Q$ with a nonzero $\breve R$ such that $\breve Q\breve R=0$, that is $\operatorname{Ann}(\breve Q)\neq\{0\}$; conversely a nonzero annihilator gives such a $\breve R$. The coordinate display identifies the elements with $\operatorname{Ann}(\breve Q)\neq\{0\}$: those with $\breve Q_+=0$ or $\breve Q_-=0$, which are the nonzero elements of the two idempotent lines, the zero divisors of the algebra.

**Corollary (the annihilator is one of the two lines).** A nonzero zero divisor has the annihilator equal to the other idempotent line, a complex line of real dimension two; in particular $\operatorname{Ann}(\breve Q)$ is never $\mathbb B_{\mathrm{red}}$ for a nonzero $\breve Q$, and the pair $(\mathbb C\Pi_{\mathrm{id},++},\mathbb C\Pi_{\mathrm{id},--})$ annihilates itself.

*Proof.* By the coordinate display, a nonzero zero divisor has exactly one vanishing coordinate; its annihilator is the line of the vanished coordinate, of complex dimension one and real dimension two. The two lines annihilate each other because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$.

## The Two-Sided Annihilator of the Structure

**The two-sided annihilator of the algebra is $\{0\}$, because the algebra is unital.**

**Definition.** The **two-sided annihilator of the structure** is
$$
\operatorname{Ann}(\mathbb{B}_{\mathrm{red}})=\{\breve Q_{2}:\breve Q_{1}\breve Q_{2}=0\ \text{for all }\breve Q_{1}\in\mathbb{B}_{\mathrm{red}}\}.
$$

**Theorem (the structure's annihilator is trivial).** $\operatorname{Ann}(\mathbb{B}_{\mathrm{red}})=\{0\}$.

*Proof.* Take $\breve Q_{1}=1$, the unit: $1\cdot \breve Q_{2}=\breve Q_{2}$, so $\breve Q_{2}$ in the annihilator satisfies $\breve Q_{2}=0$. Conversely $0$ is annihilated by everything. The triviality is exactly the existence of a two-sided unit (*Introduction to the Algebra of the Reduced Biquaternions*), and it is the reason the interesting annihilators of this article are the per-element ones and not the structure's.

**Remark (the two readings of the words).** The phrase *the two-sided annihilator of the structure* has been read here as the annihilator of the ring; its value is $\{0\}$. The phrase *the annihilator of the structure* can also be read as the annihilator of the set of zero divisors, and that value is also $\{0\}$; and it can be read as the set of common annihilators of the two maximal ideals, which is $\mathbb{C}\Pi_{\mathrm{id},++}\cap\mathbb{C}\Pi_{\mathrm{id},--}=\{0\}$ as well. All three readings agree, and the single nonzero fact of the section is that the annihilators of the elements are the two lines while the annihilators of the structures are trivial.

## The Lattice of Annihilators

**The annihilators of the elements are the four ideals of the algebra, and the correspondence is the one of the table.**

| element $\breve Q$ | $\operatorname{Ann}(\breve Q)$ | real dimension of $\operatorname{Ann}(\breve Q)$ |
|---|---|---|
| unit, $\langle \breve Q\rangle_{\mathrm{ts}}\neq0$ | $\{0\}$ | $0$ |
| $Q_+\Pi_{\mathrm{id},++}$, $Q_+\neq0$ | $\mathbb{C}\Pi_{\mathrm{id},--}$ | $2$ |
| $Q_-\Pi_{\mathrm{id},--}$, $Q_-\neq0$ | $\mathbb{C}\Pi_{\mathrm{id},++}$ | $2$ |
| $0$ | $\mathbb{B}_{\mathrm{red}}$ | $4$ |

**Theorem (the four ideals).** The set $\{\operatorname{Ann}(\breve Q):\breve Q\in\mathbb{B}_{\mathrm{red}}\}$ is $\{0,\mathbb{C}\Pi_{\mathrm{id},++},\mathbb{C}\Pi_{\mathrm{id},--},\mathbb{B}_{\mathrm{red}}\}$, which is the set of all ideals of the algebra, and it is **ordered by inclusion** as the two chains $\{0\}\subset\mathbb{C}\Pi_{\mathrm{id},++}\subset\mathbb{B}_{\mathrm{red}}$ and $\{0\}\subset\mathbb{C}\Pi_{\mathrm{id},--}\subset\mathbb{B}_{\mathrm{red}}$, which share their two ends.

*Proof.* The table is read from the three theorems above. The ideals of the algebra are the four displayed (*Zero Divisors of the Algebra of the Reduced Biquaternions*, §*The Maximal Ideals*). The two lines are incomparable and both contain $\{0\}$ and are contained in $\mathbb{B}_{\mathrm{red}}$.

**Corollary (the annihilator of the annihilator).** $\operatorname{Ann}(\operatorname{Ann}(\breve Q))=\breve Q$ in the sense of ideals: the double annihilator of an invertible element is $\mathbb{B}_{\mathrm{red}}$, that of $Q_+\Pi_{\mathrm{id},++}$ is $\mathbb{C}\Pi_{\mathrm{id},++}$, that of $Q_-\Pi_{\mathrm{id},--}$ is $\mathbb{C}\Pi_{\mathrm{id},--}$, and that of $0$ is $\{0\}$.

*Proof.* $\operatorname{Ann}(\mathbb{B}_{\mathrm{red}})=\{0\}$ and $\operatorname{Ann}(\{0\})=\mathbb{B}_{\mathrm{red}}$ by the definition; and $\operatorname{Ann}(\mathbb{C}\Pi_{\mathrm{id},--})=\mathbb{C}\Pi_{\mathrm{id},++}$ and $\operatorname{Ann}(\mathbb{C}\Pi_{\mathrm{id},++})=\mathbb{C}\Pi_{\mathrm{id},--}$ are the corollary above. Reading the table twice reproduces the two lines.

## Summary

The annihilator of an element is $\operatorname{Ann}(\breve Q_{1})=\{\breve Q_{2}:\breve Q_{1}\breve Q_{2}=0\}$; the multiplication is commutative, so the left and the right annihilators coincide and the annihilator of an element is a two-sided ideal. The annihilator of a **unit** is $\{0\}$; the annihilator of a nonzero element of one **idempotent line** is the **other** line,
$$
\operatorname{Ann}(Q_+\Pi_{\mathrm{id},++})=\mathbb{C}\Pi_{\mathrm{id},--},\qquad \operatorname{Ann}(Q_-\Pi_{\mathrm{id},--})=\mathbb{C}\Pi_{\mathrm{id},++}\qquad(Q_+,Q_-\neq0),
$$
a complex line of real dimension two; the annihilator of $0$ is the whole algebra; and the annihilator of the set of all zero divisors is $\{0\}$. The two maximal ideals $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$ are the annihilators of each other.

The **two-sided annihilator of the structure** is trivial,
$$
\operatorname{Ann}(\mathbb{B}_{\mathrm{red}})=\{\breve Q_{2}:\breve Q_{1}\breve Q_{2}=0\ \text{for all }\breve Q_{1}\}=\{0\},
$$
because the algebra is unital; and the three readings of the phrase — the annihilator of the ring, the annihilator of the set of zero divisors and the common annihilator of the maximal ideals — all give $\{0\}$. The set of annihilators of the elements is the set of the four ideals of the algebra, $\{0,\mathbb{C}\Pi_{\mathrm{id},++},\mathbb{C}\Pi_{\mathrm{id},--},\mathbb{B}_{\mathrm{red}}\}$, ordered by inclusion with the two lines incomparable; and the double annihilator returns the line, the algebra or the zero ideal according to the table.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\operatorname{Ann}(\breve Q_{1})=\{\breve Q_{2}:\breve Q_{1}\breve Q_{2}=0\}$ | the annihilator of an element, the left and the right coinciding |
| $\operatorname{Ann}(Q_+\Pi_{\mathrm{id},++})=\mathbb{C}\Pi_{\mathrm{id},--}$ | the annihilator of a nonzero element of the first line |
| $\operatorname{Ann}(Q_-\Pi_{\mathrm{id},--})=\mathbb{C}\Pi_{\mathrm{id},++}$ | the annihilator of a nonzero element of the second line |
| $\operatorname{Ann}(0)=\mathbb{B}_{\mathrm{red}}$ | the annihilator of zero |
| $\operatorname{Ann}(\mathbb{B}_{\mathrm{red}})=\{0\}$ | the two-sided annihilator of the structure |
| $\{0,\mathbb{C}\Pi_{\mathrm{id},++},\mathbb{C}\Pi_{\mathrm{id},--},\mathbb{B}_{\mathrm{red}}\}$ | the four ideals, the values of the annihilator |

## Further Reading

- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), above this article in this category, for the two lines and the maximal ideals.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), above this article, for the criterion of invertibility and the group of invertibles.
- [Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions](square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.html), below this article, for the idempotents and the projectors.
- [Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions](ideals-and-peirce-decomposition-of-the-algebra-of-the-reduced-biquaternions.html), below this article in this category, for the ideals the idempotents carry.
