# __The Ideals and the Nilradical of the Duo-Complex Algebra__

## Introduction

This article classifies the left ideals, the right ideals and the two-sided ideals of the duo-complex algebra $\mathcal{D}$, identifies its nilradical and its quotient, and writes the unique nonzero character.

Recall that a **left ideal** is a subspace $I$ with $RI\subseteq I$ for every $R\in\mathcal{D}$, a **right ideal** is a subspace $I$ with $IR\subseteq I$, and a **two-sided ideal** is both.

## The Left Ideals

**The left ideals are $0$, the nilradical line and the whole algebra.**

**Theorem (left ideals).** The left ideals of $\mathcal{D}$ are
$$
0,\qquad \mathbb{C}\Pi_{\mathrm{nil}},\qquad \mathcal{D}.
$$

*Proof.* Let $I$ be a left ideal. If $I$ contains an element $Q$ with $Q_{\mathrm{id}}\neq0$, then for every $R\in\mathcal{D}$,
$$
RQ=R_{\mathrm{id}}Q_{\mathrm{id}}\Pi_{\mathrm{id}}+R_{\mathrm{nil}}Q_{\mathrm{id}}\Pi_{\mathrm{nil}}
=Q_{\mathrm{id}}R.
$$
Since $I$ is a left ideal, $RQ\in I$ for every $R$; hence $Q_{\mathrm{id}}R\in I$, and dividing by the nonzero scalar $Q_{\mathrm{id}}$ gives $R\in I$. Thus $I=\mathcal{D}$. If every element of $I$ has $Q_{\mathrm{id}}=0$, then $I\subseteq\mathbb{C}\Pi_{\mathrm{nil}}$; the subspaces of this line are $0$ and $\mathbb{C}\Pi_{\mathrm{nil}}$, and both are left ideals because $R\Pi_{\mathrm{nil}}=0$ for every $R$. ∎

## The Right Ideals

**Every complex line is a right ideal; the right ideals are $0$, the lines and the algebra.**

**Proposition.** For every $Q\in\mathcal{D}$ and $R\in\mathcal{D}$,
$$
QR=R_{\mathrm{id}}Q.
$$
Indeed, the product formula gives $QR=Q_{\mathrm{id}}R_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}R_{\mathrm{id}}\Pi_{\mathrm{nil}}=R_{\mathrm{id}}Q$.

**Theorem (right ideals).** The right ideals of $\mathcal{D}$ are
$$
0,\qquad \mathbb{C}Q\ (Q\neq0),\qquad \mathcal{D}.
$$

*Proof.* If $I$ is a right ideal and contains a nonzero $Q$, then for every $R$, $QR=R_{\mathrm{id}}Q\in\mathbb{C}Q$; varying $R$ with $R_{\mathrm{id}}\neq0$ shows that $\mathbb{C}Q$ is the smallest right ideal containing $Q$, and it is indeed a right ideal. If $I$ contains two linearly independent elements, it contains the whole plane $\mathcal{D}$; otherwise $I$ is a line. ∎

## The Two-Sided Ideals and the Nilradical

**The two-sided ideals are $0$, the nilpotent line and the whole algebra.**

**Theorem (two-sided ideals).** The two-sided ideals of $\mathcal{D}$ are
$$
0,\qquad \mathbb{C}\Pi_{\mathrm{nil}},\qquad \mathcal{D}.
$$

*Proof.* A two-sided ideal is a left ideal, so it is one of the three listed in the left-ideal theorem. The line $\mathbb{C}\Pi_{\mathrm{nil}}$ is a right ideal by the right-ideal theorem; $0$ and $\mathcal{D}$ are two-sided. ∎

**Definition (nilradical).** The **nilradical** of $\mathcal{D}$ is the sum of its nilpotent two-sided ideals. Here it is
$$
\mathcal{N}=\mathbb{C}\Pi_{\mathrm{nil}},
$$
the set of nilpotent elements; it is the unique proper nonzero two-sided ideal and satisfies $\mathcal{N}^{2}=0$.

**Theorem (the quotient).** The quotient $\mathcal{D}/\mathcal{N}$ is isomorphic to $\mathbb{C}$, and the projection is the character
$$
\chi:\mathcal{D}\longrightarrow\mathbb{C},\qquad \chi(Q)=Q_{\mathrm{id}}.
$$

*Proof.* The map $\chi$ is bilinear and multiplicative:
$\chi(Q_1Q_2)=Q_{1\mathrm{id}}Q_{2\mathrm{id}}=\chi(Q_1)\chi(Q_2)$. Its kernel is $\{Q:Q_{\mathrm{id}}=0\}=\mathcal{N}$, and it is surjective because $\chi(\Pi_{\mathrm{id}})=1$. Hence it induces an isomorphism $\mathcal{D}/\mathcal{N}\to\mathbb{C}$. ∎

**Proposition (uniqueness of the character).** The map $\chi$ is the unique nonzero algebra homomorphism $\mathcal{D}\to\mathbb{C}$.

*Proof.* Any homomorphism $\psi:\mathcal{D}\to\mathbb{C}$ satisfies $\psi(\Pi_{\mathrm{nil}})^{2}=\psi(0)=0$, so $\psi(\Pi_{\mathrm{nil}})=0$; and $\psi(\Pi_{\mathrm{id}})^{2}=\psi(\Pi_{\mathrm{id}})$ gives $\psi(\Pi_{\mathrm{id}})\in\{0,1\}$. If $\psi$ is nonzero, the value is $1$, so $\psi(Q)=Q_{\mathrm{id}}$. ∎

**Corollary (not semisimple).** The algebra is not semisimple, because $\mathcal{N}\neq0$ is a nilpotent two-sided ideal.

## The Ideal Lattice

| Kind of ideal | The ideals |
|---|---|
| left | $0$, $\mathbb{C}\Pi_{\mathrm{nil}}$, $\mathcal{D}$ |
| right | $0$, every complex line $\mathbb{C}Q$, $\mathcal{D}$ |
| two-sided | $0$, $\mathbb{C}\Pi_{\mathrm{nil}}$, $\mathcal{D}$ |

**The left ideals are three, the right ideals are the projective line of lines together with $0$ and the whole plane, and the two-sided ideals are three.** The asymmetry is read from the product formula: left multiplication by an element keeps its idempotent coefficient, right multiplication by an element keeps the element itself on the right.

## Summary

The left ideals of $\mathcal{D}$ are $0$, $\mathbb{C}\Pi_{\mathrm{nil}}$ and $\mathcal{D}$; the right ideals are $0$, every complex line and $\mathcal{D}$; the two-sided ideals are $0$, $\mathbb{C}\Pi_{\mathrm{nil}}$ and $\mathcal{D}$. The nilradical is $\mathcal{N}=\mathbb{C}\Pi_{\mathrm{nil}}$, with $\mathcal{N}^{2}=0$. The quotient is $\mathcal{D}/\mathcal{N}\cong\mathbb{C}$ through the unique nonzero character $\chi(Q)=Q_{\mathrm{id}}$, and the algebra is not semisimple.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{N}=\mathbb{C}\Pi_{\mathrm{nil}}$ | the nilradical, the unique proper nonzero two-sided ideal |
| $\chi(Q)=Q_{\mathrm{id}}$ | the unique nonzero character |
| $\mathcal{D}/\mathcal{N}\cong\mathbb{C}$ | the quotient |
| $QR=R_{\mathrm{id}}Q$ | the product formula read for right ideals |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Algebra Axioms of the Duo-Complex Algebra](the-algebra-axioms-of-the-duo-complex-algebra.html), for the centre and the right identities.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the classes of element.
- [The Representations and Modules of the Duo-Complex Algebra](the-representations-and-modules-of-the-duo-complex-algebra.html), for the simple modules.
