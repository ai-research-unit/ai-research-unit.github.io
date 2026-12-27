# __The Ideals and the Nilradical of the Duo-Complex Algebra__

## Introduction

This article classifies the left ideals, the right ideals and the two-sided ideals of the duo-complex algebra $\mathcal{D}$, identifies its nilradical and its quotient, and writes the unique nonzero character.

Recall that a **left ideal** is a subspace $I$ with $RI\subseteq I$ for every $R\in\mathcal{D}$, a **right ideal** is a subspace $I$ with $IR\subseteq I$, and a **two-sided ideal** is both.

## The Left Ideals

**The left ideals are $0$, the nilradical line and the whole algebra.**

**Theorem (left ideals).** The left ideals of $\mathcal{D}$ are
$$
0,\qquad \mathbb{C}Q_{\mathrm{nil}},\qquad \mathcal{D}.
$$

*Proof.* Let $I$ be a left ideal. If $I$ contains an element $Q$ with $Q_+\neq0$, then for every $R\in\mathcal{D}$,
$$
RQ=R_+Q_+Q_{\mathrm{id}}+R_-Q_+Q_{\mathrm{nil}}
=Q_+R.
$$
Since $I$ is a left ideal, $RQ\in I$ for every $R$; hence $Q_+R\in I$, and dividing by the nonzero scalar $Q_+$ gives $R\in I$. Thus $I=\mathcal{D}$. If every element of $I$ has $Q_+=0$, then $I\subseteq\mathbb{C}Q_{\mathrm{nil}}$; the subspaces of this line are $0$ and $\mathbb{C}Q_{\mathrm{nil}}$, and both are left ideals because $RQ_{\mathrm{nil}}=0$ for every $R$. ∎

## The Right Ideals

**Every complex line is a right ideal; the right ideals are $0$, the lines and the algebra.**

**Proposition.** For every $Q\in\mathcal{D}$ and $R\in\mathcal{D}$,
$$
QR=R_+Q.
$$
Indeed, the product formula gives $QR=Q_+R_+Q_{\mathrm{id}}+Q_-R_+Q_{\mathrm{nil}}=R_+Q$.

**Theorem (right ideals).** The right ideals of $\mathcal{D}$ are
$$
0,\qquad \mathbb{C}Q\ (Q\neq0),\qquad \mathcal{D}.
$$

*Proof.* If $I$ is a right ideal and contains a nonzero $Q$, then for every $R$, $QR=R_+Q\in\mathbb{C}Q$; varying $R$ with $R_+\neq0$ shows that $\mathbb{C}Q$ is the smallest right ideal containing $Q$, and it is indeed a right ideal. If $I$ contains two linearly independent elements, it contains the whole plane $\mathcal{D}$; otherwise $I$ is a line. ∎

## The Two-Sided Ideals and the Nilradical

**The two-sided ideals are $0$, the nilpotent line and the whole algebra.**

**Theorem (two-sided ideals).** The two-sided ideals of $\mathcal{D}$ are
$$
0,\qquad \mathbb{C}Q_{\mathrm{nil}},\qquad \mathcal{D}.
$$

*Proof.* A two-sided ideal is a left ideal, so it is one of the three listed in the left-ideal theorem. The line $\mathbb{C}Q_{\mathrm{nil}}$ is a right ideal by the right-ideal theorem; $0$ and $\mathcal{D}$ are two-sided. ∎

**Definition (nilradical).** The **nilradical** of $\mathcal{D}$ is the sum of its nilpotent two-sided ideals. Here it is
$$
\mathcal{N}=\mathbb{C}Q_{\mathrm{nil}},
$$
the set of nilpotent elements; it is the unique proper nonzero two-sided ideal and satisfies $\mathcal{N}^{2}=0$.

**Theorem (the quotient).** The quotient $\mathcal{D}/\mathcal{N}$ is isomorphic to $\mathbb{C}$, and the projection is the character
$$
\chi:\mathcal{D}\longrightarrow\mathbb{C},\qquad \chi(Q)=Q_+.
$$

*Proof.* The map $\chi$ is bilinear and multiplicative:
$\chi(Q_1Q_2)=Q_{1+}Q_{2+}=\chi(Q_1)\chi(Q_2)$. Its kernel is $\{Q:Q_+=0\}=\mathcal{N}$, and it is surjective because $\chi(Q_{\mathrm{id}})=1$. Hence it induces an isomorphism $\mathcal{D}/\mathcal{N}\to\mathbb{C}$. ∎

**Proposition (uniqueness of the character).** The map $\chi$ is the unique nonzero algebra homomorphism $\mathcal{D}\to\mathbb{C}$.

*Proof.* Any homomorphism $\digamma_{\mathrm{map}}:\mathcal{D}\to\mathbb{C}$ satisfies $\digamma_{\mathrm{map}}(Q_{\mathrm{nil}})^{2}=\digamma_{\mathrm{map}}(0)=0$, so $\digamma_{\mathrm{map}}(Q_{\mathrm{nil}})=0$; and $\digamma_{\mathrm{map}}(Q_{\mathrm{id}})^{2}=\digamma_{\mathrm{map}}(Q_{\mathrm{id}})$ gives $\digamma_{\mathrm{map}}(Q_{\mathrm{id}})\in\{0,1\}$. If $\digamma_{\mathrm{map}}$ is nonzero, the value is $1$, so $\digamma_{\mathrm{map}}(Q)=Q_+$. ∎

**Corollary (not semisimple).** The algebra is not semisimple, because $\mathcal{N}\neq0$ is a nilpotent two-sided ideal.

## The Ideal Lattice

| Kind of ideal | The ideals |
|---|---|
| left | $0$, $\mathbb{C}Q_{\mathrm{nil}}$, $\mathcal{D}$ |
| right | $0$, every complex line $\mathbb{C}Q$, $\mathcal{D}$ |
| two-sided | $0$, $\mathbb{C}Q_{\mathrm{nil}}$, $\mathcal{D}$ |

**The left ideals are three, the right ideals are the projective line of lines together with $0$ and the whole plane, and the two-sided ideals are three.** The asymmetry is read from the product formula: left multiplication by an element keeps its idempotent coefficient, right multiplication by an element keeps the element itself on the right.

## Summary

The left ideals of $\mathcal{D}$ are $0$, $\mathbb{C}Q_{\mathrm{nil}}$ and $\mathcal{D}$; the right ideals are $0$, every complex line and $\mathcal{D}$; the two-sided ideals are $0$, $\mathbb{C}Q_{\mathrm{nil}}$ and $\mathcal{D}$. The nilradical is $\mathcal{N}=\mathbb{C}Q_{\mathrm{nil}}$, with $\mathcal{N}^{2}=0$. The quotient is $\mathcal{D}/\mathcal{N}\cong\mathbb{C}$ through the unique nonzero character $\chi(Q)=Q_+$, and the algebra is not semisimple.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{N}=\mathbb{C}Q_{\mathrm{nil}}$ | the nilradical, the unique proper nonzero two-sided ideal |
| $\chi(Q)=Q_+$ | the unique nonzero character |
| $\mathcal{D}/\mathcal{N}\cong\mathbb{C}$ | the quotient |
| $QR=R_+Q$ | the product formula read for right ideals |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Algebra Axioms of the Duo-Complex Algebra](the-algebra-axioms-of-the-duo-complex-algebra.html), for the centre and the right identities.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the classes of element.
- [The Representations and Modules of the Duo-Complex Algebra](the-representations-and-modules-of-the-duo-complex-algebra.html), for the simple modules.
