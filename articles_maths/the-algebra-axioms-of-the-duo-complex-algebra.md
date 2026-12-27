# __The Algebra Axioms of the Duo-Complex Algebra__

## Introduction

This article verifies the axioms of the duo-complex algebra $\mathcal{D}$, the basis $Q_{\mathrm{id}},Q_{\mathrm{nil}}$ and the relations
$$
Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}},\qquad
Q_{\mathrm{id}}Q_{\mathrm{nil}}=0,\qquad
Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}},\qquad
Q_{\mathrm{nil}}^{2}=0.
$$
The algebra is associative and noncommutative over $\mathbb{C}$; it has no two-sided unit and no left identity, and its right identities form the affine line $Q_{\mathrm{id}}+\mathbb{C}Q_{\mathrm{nil}}$. Its centre is zero and it is not semisimple.

## The Vector Space and Bilinearity

**The algebra is a complex vector space of dimension two, and the product is $\mathbb{C}$-bilinear.**

**Proposition (bilinearity).** For all $Q,Q_1,Q_2,R\in\mathcal{D}$ and $\lambda\in\mathbb{C}$,
$$
Q(R_1+R_2)=QR_1+QR_2,\qquad (Q_1+Q_2)R=Q_1R+Q_2R,
$$
$$
Q(\lambda R)=\lambda(QR),\qquad (\lambda Q)R=\lambda(QR).
$$

*Proof.* Expand the product formula
$$
Q_1Q_2=Q_{1+}Q_{2+}Q_{\mathrm{id}}+Q_{1-}Q_{2+}Q_{\mathrm{nil}}
$$
in each slot; the identifications follow from componentwise addition and scalar multiplication in $\mathbb{C}^{2}$. ∎

**Proposition (dimension).** The algebra has dimension $2$ over $\mathbb{C}$ and dimension $4$ over $\mathbb{R}$.

*Proof.* The two basis elements $Q_{\mathrm{id}},Q_{\mathrm{nil}}$ are complex-linearly independent; restricting scalars to $\mathbb{R}$ doubles the dimension. ∎

## Associativity

**The product is associative.**

**Theorem.** For all $Q_1,Q_2,Q_3\in\mathcal{D}$,
$$
(Q_1Q_2)Q_3=Q_1(Q_2Q_3).
$$

*Proof.* From the product formula,
$$
Q_1Q_2=Q_{1+}Q_{2+}Q_{\mathrm{id}}
+Q_{1-}Q_{2+}Q_{\mathrm{nil}},
$$
and then
$$
(Q_1Q_2)Q_3
=Q_{1+}Q_{2+}Q_{3+}Q_{\mathrm{id}}
+Q_{1-}Q_{2+}Q_{3+}Q_{\mathrm{nil}}.
$$
The same computation with $Q_2Q_3$ in place of $Q_2$ gives $Q_1(Q_2Q_3)$ equal to the same expression. ∎

## Noncommutativity

**The algebra is not commutative.**

**Proposition.** For all $Q_1,Q_2\in\mathcal{D}$,
$$
Q_1Q_2-Q_2Q_1
=\bigl(Q_{1-}Q_{2+}-Q_{2-}Q_{1+}\bigr)Q_{\mathrm{nil}}.
$$

*Proof.* Subtract the product formula for $Q_2Q_1$ from that for $Q_1Q_2$. ∎

**Corollary.** The algebra is commutative on the line $\mathbb{C}Q_{\mathrm{nil}}$, but $Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}}$ and $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$, so $Q_{\mathrm{id}}$ and $Q_{\mathrm{nil}}$ do not commute.

## The Identities and the Unit

**The algebra has right identities and no left identity.**

**Theorem (the right identities).** An element $E$ satisfies $QE=Q$ for all $Q$ if and only if
$$
E=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}},\qquad \lambda\in\mathbb{C}.
$$

*Proof.* Write $E=E_+Q_{\mathrm{id}}+E_-Q_{\mathrm{nil}}$. Then
$$
QE=Q_+E_+Q_{\mathrm{id}}
+Q_-E_+Q_{\mathrm{nil}}.
$$
This equals $Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}$ for all $Q$ exactly when $E_+=1$; the coefficient $E_-$ is free. ∎

**Theorem (no left identity).** There is no $F\in\mathcal{D}$ with $FQ=Q$ for every $Q$. In particular $\mathcal{D}$ has no two-sided unit.

*Proof.* The formula $FQ=Q_+F$ shows that $FQ$ lies in the line $\mathbb{C}F$. If $FQ=Q$ for all $Q$, then the whole two-dimensional algebra would lie in the one-dimensional line $\mathbb{C}F$, impossible. ∎

**The constant term is therefore taken in the unitisation.** The unitisation of $\mathcal{D}$ is the lower triangular matrix algebra $T_2(\mathbb{C})$ of dimension three; it is *The Unitisation and the Matrix Model of the Duo-Complex Algebra*.

## The Centre

**The centre is zero.**

**Theorem.** The centre
$$
Z(\mathcal{D})=\{Q\in\mathcal{D}:QR=RQ\text{ for all }R\in\mathcal{D}\}
$$
is $\{0\}$.

*Proof.* Suppose $Q$ commutes with $Q_{\mathrm{id}}$. Then
$$
QQ_{\mathrm{id}}=Q,\qquad Q_{\mathrm{id}}Q=Q_+Q_{\mathrm{id}},
$$
so $Q=Q_+Q_{\mathrm{id}}$ and $Q_-=0$. If in addition $Q$ commutes with $Q_{\mathrm{nil}}$, then
$$
QQ_{\mathrm{nil}}=0,\qquad Q_{\mathrm{nil}}Q=Q_+Q_{\mathrm{nil}},
$$
so $Q_+=0$. Hence $Q=0$. ∎

## The Nilradical and Non-Semisimplicity

**The nilradical is the line $\mathbb{C}Q_{\mathrm{nil}}$, and the algebra is not semisimple.**

**Proposition.** The set $\mathcal{N}=\mathbb{C}Q_{\mathrm{nil}}$ is a two-sided ideal and satisfies $\mathcal{N}^{2}=0$.

*Proof.* For $Q\in\mathcal{D}$ and $R\in\mathcal{N}$, write $R=R_-Q_{\mathrm{nil}}$. Then
$$
QR=Q_+R_-Q_{\mathrm{nil}}+Q_-R_-Q_{\mathrm{nil}}^{2}
=R_-Q_+Q_{\mathrm{nil}}\in\mathcal{N},
$$
and
$$
RQ=R_-Q_{\mathrm{nil}}Q_+Q_{\mathrm{id}}+R_-Q_-Q_{\mathrm{nil}}^{2}
=R_-Q_+Q_{\mathrm{nil}}\in\mathcal{N}.
$$
The square is zero because $Q_{\mathrm{nil}}^{2}=0$. ∎

**Theorem (the quotient).** The quotient $\mathcal{D}/\mathbb{C}Q_{\mathrm{nil}}$ is isomorphic to $\mathbb{C}$. The kernel map
$$
\chi:\mathcal{D}\longrightarrow\mathbb{C},\qquad \chi(Q)=Q_+,
$$
is the unique nonzero algebra homomorphism $\mathcal{D}\to\mathbb{C}$.

*Proof.* The map $\chi$ is a homomorphism because the first coordinate of $Q_1Q_2$ is $Q_{1+}Q_{2+}$. It is surjective and its kernel is $\mathbb{C}Q_{\mathrm{nil}}$, so it induces the displayed isomorphism. Any homomorphism $\digamma_{\mathrm{map}}$ to $\mathbb{C}$ kills the nilradical, since $\digamma_{\mathrm{map}}(Q_{\mathrm{nil}})^{2}=0$ forces $\digamma_{\mathrm{map}}(Q_{\mathrm{nil}})=0$; then $\digamma_{\mathrm{map}}(Q)=\digamma_{\mathrm{map}}(Q_+Q_{\mathrm{id}})=Q_+\digamma_{\mathrm{map}}(Q_{\mathrm{id}})$, and $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$ forces $\digamma_{\mathrm{map}}(Q_{\mathrm{id}})\in\{0,1\}$. The zero map is the trivial homomorphism, so $\chi$ is the unique nonzero one. ∎

**Corollary (not semisimple).** The algebra $\mathcal{D}$ is not semisimple, because $\mathbb{C}Q_{\mathrm{nil}}$ is a nonzero nilpotent two-sided ideal.

## Summary

The duo-complex algebra is a two-dimensional complex vector space with the associative bilinear product
$$
Q_1Q_2=Q_{1+}Q_{2+}\,Q_{\mathrm{id}}
+Q_{1-}Q_{2+}\,Q_{\mathrm{nil}}.
$$
It is noncommutative, has no two-sided unit and no left identity, and has the right identities $Q_{\mathrm{id}}+\mathbb{C}Q_{\mathrm{nil}}$. Its centre is zero. The nilradical is $\mathbb{C}Q_{\mathrm{nil}}$, the quotient is $\mathbb{C}$ through the unique nonzero character $\chi(Q)=Q_+$, and the algebra is not semisimple.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{D}$ | the duo-complex algebra |
| $Q_{\mathrm{id}}+\mathbb{C}Q_{\mathrm{nil}}$ | the set of right identities |
| $Z(\mathcal{D})=0$ | the centre |
| $\mathcal{N}=\mathbb{C}Q_{\mathrm{nil}}$ | the nilradical, $\mathcal{N}^{2}=0$ |
| $\chi(Q)=Q_+$ | the unique nonzero character |
| $\mathcal{D}/\mathcal{N}\cong\mathbb{C}$ | the quotient by the nilradical |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for the product and the powers in coordinates.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the ideal lattice and the quotient.
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html), for the construction of a unit.
