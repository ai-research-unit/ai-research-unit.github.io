# __The Space and the Adjoint Involution__

## Introduction

The algebra-first reading of Part V begins with an algebra with an involution $(A,\sigma)$. The **space-first reading** begins with a linear space $S$ carrying a Hermitian form $h$, and the involution on $\operatorname{End}(S)$ is the adjoint $T\mapsto T^{\dagger}$ with respect to $h$. This article states the adjoint, the operator algebra stable under it, the dictionary between the two readings, and the carrier module. It takes no positivity, no norm, no distance and no completion. The algebraic form of the adjoint axiom is [Hermitian Algebras](hermitian-algebras.html); the positive definite and complete case is [Hilbert Spaces](hilbert-spaces.html) and [Hilbert Algebras](hilbert-algebras.html); the involutions in general are [Involutive Algebras](involutive-algebras.html).

**Conventions.** $k=\mathbb R$ or $\mathbb C$. $S$ is a $k$-linear space with a Hermitian form $h:S\times S\to k$; in the real case $h$ is symmetric bilinear, in the complex case sesquilinear with $h(y,x)=\overline{h(x,y)}$ and linear in the second variable. $h$ is not assumed non-degenerate and not assumed definite. $\operatorname{End}(S)$ is the algebra of $k$-linear endomorphisms, with composition as product.

## The Adjoint

**The radical.** The radical of $h$ is
$$
R=\{r\in S:h(r,s)=0\ \text{for all}\ s\in S\}=\{r\in S:h(s,r)=0\ \text{for all}\ s\in S\}.
$$
The form $h$ induces a form $\bar h$ on $S/R$ by $\bar h(x+R,y+R)=h(x,y)$; it is well defined because $h$ vanishes on $R$ in both arguments, and it is non-degenerate.

*Proof.* If $x'-x\in R$ and $y'-y\in R$, then $h(x',y')=h(x,y)+h(x,y'-y)+h(x'-x,y)+h(x'-x,y'-y)=h(x,y)$, since each of the last three terms vanishes. If $\bar h(x+R,y+R)=h(x,y)=0$ for all $y$, then $x\in R$, so the class $x+R$ is zero; the same argument on the other side shows non-degeneracy. $\square$

**Proposition (existence of the adjoint).** Let $T\in\operatorname{End}(S)$. The functional $y\mapsto h(Tx,y)$ vanishes on $R$; hence it factors through $S/R$, and there is a class $y_{0}+R\in S/R$, unique, with
$$
h(Tx,y)=h(y_{0},y)\qquad \text{for all}\ y\in S.
$$
Thus $T$ has a canonical adjoint $T^{\dagger}:S\to S/R$, $x\mapsto y_{0}+R$.

*Proof.* For $r\in R$ one has $h(Tx,r)=0$ by the definition of the radical. The induced functional on $S/R$ is $k$-linear (linear over $\mathbb C$ in the second variable). Since $\bar h$ is non-degenerate on $S/R$, the map $S/R\to (S/R)^{*}$, $v\mapsto \bar h(v,\cdot)$, is a conjugate-linear (linear over $\mathbb R$) isomorphism; applied to the induced functional it gives the unique class $y_{0}+R$. $\square$

**The non-degenerate case.** If $h$ is non-degenerate ($R=0$), the adjoint is an endomorphism of $S$, uniquely determined by
$$
h(Tx,y)=h(x,T^{\dagger}y)\qquad (x,y\in S).
$$
The map $T\mapsto T^{\dagger}$ is then $k$-linear in the real case and conjugate-linear in the complex case and involutive.

*Proof.* Uniqueness follows from non-degeneracy: if $h(x,(U-V)y)=0$ for all $x,y$, then $(U-V)y=0$ for every $y$. For scalars, in the real case
$$
h(x,(\lambda T)^{\dagger}y)=h(\lambda Tx,y)=\lambda h(Tx,y)=h(x,\lambda T^{\dagger}y),
$$
while in the complex case $h$ is conjugate-linear in the first variable, so
$$
h(x,(\lambda T)^{\dagger}y)=h(\lambda Tx,y)=\bar\lambda h(Tx,y)=h(x,\bar\lambda T^{\dagger}y).
$$
This gives linearity in the real case and conjugate-linearity in the complex case. Finally,
$$
h(x,(T^{\dagger})^{\dagger}y)=h(T^{\dagger}x,y)=\overline{h(y,T^{\dagger}x)}=\overline{h(Ty,x)}=h(x,Ty),
$$
so $(T^{\dagger})^{\dagger}=T$. $\square$

**The degenerate case.** If $R\neq0$, the adjoint is a map $S\to S/R$, not an endomorphism, and an involution on an operator algebra requires one of three variants: (i) pass to the quotient $S/R$ with the induced non-degenerate form $\bar h$; (ii) choose a complement $S=R\oplus V$ and define the adjoint through the identification $V\cong S/R$; (iii) restrict to the operators $T$ that preserve both $R$ and a fixed complement $V$. The three variants are named where they are used and none is silently assumed. The main definition and the statements of Part V use the non-degenerate case; the degenerate case is a named variant.

**Proposition (anti-automorphism).** In the non-degenerate case the adjoint reverses products,
$$
(TS)^{\dagger}=S^{\dagger}T^{\dagger},\qquad (T+S)^{\dagger}=T^{\dagger}+S^{\dagger},\qquad (T^{\dagger})^{\dagger}=T,
$$
and in the complex case $(T^{\dagger})^{\dagger}=T$ holds with the conjugate-linear reading of $T\mapsto T^{\dagger}$.

*Proof.* $h(TSx,y)=h(Sx,T^{\dagger}y)=h(x,S^{\dagger}T^{\dagger}y)$ and the form is non-degenerate. $\square$

## The Operator Algebra

**Definition.** An **operator algebra with adjoint involution** is a subalgebra $A\subseteq\operatorname{End}(S)$ with $T\in A\Rightarrow T^{\dagger}\in A$, with the involution $\sigma(T)=T^{\dagger}$. The hypotheses are those of any algebra with involution: $\operatorname{id}\in A$ where $A$ is unital, $A$ is a $k$-subspace stable under composition, and $T\mapsto T^{\dagger}$ is a $k$-linear (conjugate-linear in the complex case) anti-automorphism of order two.

**Proposition (sectors of $\operatorname{End}(S)$).** For $A=\operatorname{End}(S)$ the sectors are the self-adjoint and anti-self-adjoint operators:
$$
A^{+}=\{T:T^{\dagger}=T\},\qquad A^{-}=\{T:T^{\dagger}=-T\}.
$$
For arbitrary $A$ the sectors are $A\cap\operatorname{End}(S)^{+}$ and $A\cap\operatorname{End}(S)^{-}$. The decomposition $A=A^{+}\oplus A^{-}$ is the averaging formula of [Involutive Algebras](involutive-algebras.html).

*Proof.* The definition of the sectors is the fixed and anti-fixed sets of the adjoint involution on $\operatorname{End}(S)$, and intersecting with $A$ gives the sectors of $A$ because $A$ is stable under the adjoint. If $T\in A$, then $T=\tfrac12(T+T^{\dagger})+\tfrac12(T-T^{\dagger})$ with the two summands in the two sectors; the sum is direct because $T=T^{\dagger}$ and $T=-T^{\dagger}$ imply $T=0$. $\square$

**Remark (the Gram picture).** Choose a basis of $S$ and let $G$ be the Gram matrix of $h$, Hermitian symmetric. The adjoint is
$$
T^{\dagger}=G^{-1}T^{*}G,
$$
where $T^{*}$ is the transpose conjugate of $T$. The two sectors are the $G$-Hermitian and $G$-skew-Hermitian matrices. In the definite case $G=I$ the sectors are $\mathrm{Herm}_n$ and the skew-Hermitian matrices.

*Proof.* Writing vectors as columns in the basis, $h(x,y)=x^{*}Gy$, and $h(Tx,y)=(Tx)^{*}Gy=x^{*}T^{*}Gy$. The defining identity $h(Tx,y)=h(x,T^{\dagger}y)=x^{*}GT^{\dagger}y$ for all $x,y$ is therefore equivalent to $T^{*}G=GT^{\dagger}$, that is $T^{\dagger}=G^{-1}T^{*}G$. The sectors are the solutions of $G^{-1}T^{*}G=\pm T$, which is $T^{*}G=\pm GT$; for $G=I$ these are $T^{*}=\pm T$. $\square$

## The Two Readings

In finite dimension with a positive-definite form, the two readings are equivalent; for a general algebra with involution the space-first reading requires a faithful representation as additional data. The dictionary is as follows.

| algebra-first object | space-first object |
| --- | --- |
| $(A,\sigma)$ | $A\subseteq\operatorname{End}(S)$ stable under $T\mapsto T^{\dagger}$, $\sigma(T)=T^{\dagger}$ |
| an involution $\sigma$ with $\sigma^{2}=\mathrm{id}$ | the adjoint of a non-degenerate $h$ |
| $a\in A^{+}$ | $T=T^{\dagger}$, self-adjoint |
| $x\in A^{-}$ | $T=-T^{\dagger}$, skew-adjoint |
| a central $j$ with $j^{2}=-1$, $\sigma(j)=-j$ | $J_{0}$ a complex structure with $J_{0}^{\dagger}=-J_{0}$ and $J_{0}^{2}=-\mathrm{id}$ |
| $A=\mathbb C$ | $S$ one-dimensional, $\operatorname{End}(S)=\mathbb C$ |

The dictionary is not a theorem of Part V: it is the translation of the notation. The rest of Part V uses the algebra-first reading, because the theories of the sectors use the product and the involution, not the space; the space-first reading is its matrix or Hermitian realisation and is the one in which the biquaternion and matrix instances are written.

**Real-type variants.** Over $\mathbb R$ with $S$ a right $\mathbb H$-module and $h$ quaternionic Hermitian, the adjoint is conjugate-linear over $\mathbb H$ and the two sectors are the quaternionic Hermitian and skew-Hermitian operators; the algebra is $M_n(\mathbb H)$. Over $\mathbb R$ with $S$ real and $h$ a real symmetric bilinear form, the adjoint is linear and the sectors are the $G$-symmetric and $G$-skew matrices, as in the matrices of [The Matrix Algebras Material Sector](the-matrix-algebras-material-sector.html).

## The Carrier

For a primitive idempotent $e$ of $A$ the minimal left ideal $Ae$ is the carrier module of the representation; the construction and its uniqueness up to the choice of $e$ is [Primitive Idempotents and Minimal Left Ideals](primitive-idempotents-and-minimal-left-ideals.html). In the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ the carrier is the two-dimensional complex space
$$
S=\mathbb C^{2},
$$
on which the biquaternion algebra acts by its matrix representation and the informational sector $\mathrm{Herm}_2(\mathbb C)$ acts by self-adjoint operators. In the general theory the space $S$ is what the informational sector $A^{+}$ acts on; the sector $A^{-}$ acts on $S$ by the skew-adjoint operators and is the tangent space of the unitary group of $S$, [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html).

## Delegation and Boundaries

- The adjoint axiom $h(xy,z)=h(y,x^{\dagger}z)$ for an involution of an algebra with form is [Hermitian Algebras](hermitian-algebras.html); this article's adjoint is the adjoint of a linear map on a space, and the two agree when $A$ acts on $S$ by multiplication.
- The positive definite and complete case is [Hilbert Spaces](hilbert-spaces.html) and [Hilbert Algebras](hilbert-algebras.html); positivity, the cone and the order unit in the algebraic case are [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html).
- The unitary slice $U=\{u\in A:u^{\dagger}u=1\}$ and the self-adjoint and anti-Hermitian parts of $\operatorname{End}(S)$ are stated here and proved in Part I: [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html), [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html).
- No topology, norm, distance, positivity, completeness, state, channel, entropy or probability is defined in this article.

## Summary

A space $(S,h)$ with a Hermitian form $h$ and a subalgebra $A\subseteq\operatorname{End}(S)$ stable under the adjoint $T^{\dagger}$ is an algebra with an involution $\sigma(T)=T^{\dagger}$. For non-degenerate $h$ the adjoint is a unique endomorphism, $h(Tx,y)=h(x,T^{\dagger}y)$; for degenerate $h$ it is canonically a map $S\to S/R$ to the quotient by the radical, and an involution on an operator algebra requires the quotient, a complement, or a radical-preserving hypothesis. The sectors are the self-adjoint and skew-adjoint operators. The space-first reading is the matrix realisation of the algebra-first reading $(A,\sigma)$ used by the rest of Part V, and $S$ is the carrier module on which the informational sector acts.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $S,h$ | a $k$-linear space and a Hermitian form on it |
| $R$ | the radical of $h$ |
| $T^{\dagger}$ | the adjoint, $h(Tx,y)=h(x,T^{\dagger}y)$ in the non-degenerate case |
| $A\subseteq\operatorname{End}(S)$ | an operator algebra stable under the adjoint |
| $\sigma(T)=T^{\dagger}$ | the adjoint involution |
| $G$ | the Gram matrix of $h$ in a basis |
| $S=\mathbb C^{2}$ | the biquaternion carrier |

## Further Reading

- [Hermitian Algebras](hermitian-algebras.html). The adjoint axiom in the algebraic form.
- [Involutive Algebras](involutive-algebras.html). Involutions and the decomposition into sectors.
- [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The sector $A^{+}$.
- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html). The sector $A^{-}$.
- [Hilbert Spaces](hilbert-spaces.html) and [Hilbert Algebras](hilbert-algebras.html). The positive definite and complete case.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). Positivity and the cone.
- [Primitive Idempotents and Minimal Left Ideals](primitive-idempotents-and-minimal-left-ideals.html). The carrier module.
- [The Material Sector and the Unitary Group](the-material-sector-and-the-unitary-group.html). The skew-adjoint operators as a tangent space.
- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The lead of the category.
