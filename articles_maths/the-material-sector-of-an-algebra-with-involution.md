# __The Material Sector of an Algebra with Involution__

## Introduction

An involution $\sigma$ of an algebra $A$ over a field of characteristic not two splits the underlying vector space into its fixed and anti-fixed parts, $A^{+}$ and $A^{-}$; no finite dimension, unit, topology, norm or trace is used, and this article is the finite-dimensional article of the category only in the sense that its examples are finite-dimensional. It is in [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). This article names the anti-fixed part the **material sector**, recalls the decomposition and the closure table for the commutator and the symmetrised product, and records the examples on which the rest of Material Theory is tested. The proofs of the decomposition and of the product inclusions belong to [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html); the article states the consequences used in the general series.

**Conventions.** Throughout, $k$ is a field of characteristic not two, $A$ is an associative algebra over $k$ (not assumed finite-dimensional, unital or topological), $\sigma$ is an involution (a $k$-linear anti-automorphism with $\sigma^{2}=\mathrm{id}$), and $x^{\sigma}=\sigma(x)$. The finite-dimensional hypotheses return only in the form, strata and analysis articles of the Finite-Dimensional Theory wing. The commutator is $[x,y]=xy-yx$ and the symmetrised product is $x\bullet y=\tfrac12(xy+yx)$. The fixed space $A^{+}$ is the informational sector and the anti-fixed space $A^{-}$ is the material sector.

## The Decomposition

**Definition.** The **material sector** of $(A,\sigma)$ is
$$
A^{-}=\{x\in A:\sigma(x)=-x\},
$$
and the **informational sector** is
$$
A^{+}=\{x\in A:\sigma(x)=x\}.
$$

**Proposition (the eigenspace decomposition).** $A=A^{+}\oplus A^{-}$, and
$$
x=\tfrac12\bigl(x+\sigma(x)\bigr)+\tfrac12\bigl(x-\sigma(x)\bigr)
$$
with the first summand in $A^{+}$ and the second in $A^{-}$.

*Proof.* The involution is linear and satisfies $\sigma^{2}=\mathrm{id}$, so its eigenvalues lie in $\{1,-1\}$; the displayed formula is the projection onto the two eigenspaces, and an element in both satisfies $x=-x$, hence $x=0$. $\square$

The sector names are labels of the eigenspaces. No physical model, no matter and no dynamics is assumed by the definition. The letters $\mathbb B_\Phi$ and $\mathbb B_\Psi$ are reserved for the biquaternion instance; a general article writes $A^{-}$ and $A^{+}$.

## The Product Split

The product of two elements of $A$ does not in general remain in either sector. The commutator and the symmetrised product do, according to the following table.

**Proposition (the closure table).** For all $x,y\in A$, with the signs read from $\sigma(x)=\pm x$ and $\sigma(y)=\pm y$,
$$
[A^{-},A^{-}]\subseteq A^{-},\qquad
[A^{+},A^{+}]\subseteq A^{-},\qquad
[A^{+},A^{-}]\subseteq A^{+},
$$
and
$$
A^{-}\bullet A^{-}\subseteq A^{+},\qquad
A^{+}\bullet A^{+}\subseteq A^{+},\qquad
A^{+}\bullet A^{-}\subseteq A^{-}.
$$

*Proof.* Since $\sigma$ is an anti-automorphism, $\sigma(xy)=\sigma(y)\sigma(x)$. If $\sigma(x)=\epsilon_x x$ and $\sigma(y)=\epsilon_y y$ with $\epsilon_x,\epsilon_y\in\{1,-1\}$, then
$$
\sigma(xy)=\epsilon_x\epsilon_y yx,\qquad
\sigma(yx)=\epsilon_x\epsilon_y xy.
$$
Hence $\sigma(xy-yx)=\epsilon_x\epsilon_y(yx-xy)=-\epsilon_x\epsilon_y(xy-yx)$ and $\sigma(xy+yx)=\epsilon_x\epsilon_y(xy+yx)$. Reading the two equations for $(\epsilon_x,\epsilon_y)=(1,1),(1,-1),(-1,-1)$ gives the six inclusions. $\square$

In particular $A^{-}$ is a Lie algebra for the commutator; under the symmetrised product $A^{-}$ lands in $A^{+}$, so $A^{-}$ is not a Jordan subalgebra of $A$ in general. The full product $A^{-}\cdot A^{-}$ has, in general, non-zero components in both sectors.

## The Examples

**The quaternions.** Let $A=\mathbb H$ and let $\sigma$ be quaternion conjugation. Then $A^{+}=\mathbb R\,1$ and $A^{-}=\operatorname{Im}\mathbb H=\mathbb R i\oplus\mathbb R j\oplus\mathbb R k$, a three-dimensional real Lie algebra with $[i,j]=2k$ cyclically, isomorphic to $\mathfrak{su}(2)$. The quaternionic norm restricts to the positive definite form $|q|^{2}=q^{\natural}q$ on $A^{-}$, so every non-zero element of $A^{-}$ is regular.

**The split quaternions.** Let $A=\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$ with the symplectic involution $\sigma(X)=JX^{\mathsf T}J^{-1}$. Then $A^{-}=\mathfrak{sl}_2(\mathbb R)$, the norm restricts to the determinant form of signature $(1,2)$, and $A^{-}$ has non-zero isotropic elements.

**The matrix algebras.** Let $A=M_n(\mathbb R)$ with $\sigma(X)=X^{\mathsf T}$. Then $A^{+}$ is the symmetric part and $A^{-}=\mathfrak{so}(n)$ is the antisymmetric part, a Lie algebra of dimension $n(n-1)/2$. With $\sigma(X)=SX^{\mathsf T}S^{-1}$ for a symmetric invertible $S$, $A^{-}$ is the Lie algebra $\mathfrak{so}(S)$ of the corresponding quadratic form; for $S=\operatorname{diag}(1,1,-1)$ and $n=3$ it is $\mathfrak{so}(2,1)$. With $A=M_n(\mathbb C)$ and $\sigma(X)=X^{*}$ the conjugate transpose, $A^{-}=\mathfrak{u}(n)$.

**The biquaternion instance.** Let $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ and let $\sigma={}^{*}$ be the Hermitian conjugation. Then
$$
A^{-}=\mathbb B_\Phi=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\},\qquad
A^{+}=\mathbb B_\Psi=\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\},
$$
with real dimensions $4$ and $4$. The commutator Lie algebra $A^{-}$ is $\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)$; the product split and the central exchange by $i$ are in [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html) and [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The general series treats the biquaternion series as the instance [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

*Proof of the examples.* For $\mathbb H$ with quaternion conjugation, writing $q=a+\vec v$ with $a\in\mathbb R$, $\vec v\in\operatorname{Im}\mathbb H$ gives $\sigma(q)=a-\vec v$; hence $A^{+}=\mathbb R$ and $A^{-}=\operatorname{Im}\mathbb H$. The commutator satisfies $[i,j]=ij-ji=k-(-k)=2k$ and cyclically, so $A^{-}$ is the three-dimensional Lie algebra $\mathfrak{su}(2)$; the norm $q^{\natural}q=a^{2}+|\vec v|^{2}$ restricts to the positive definite form $|\vec v|^{2}$ on $A^{-}$. For $M_2(\mathbb R)$ with $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, the computation $\sigma\begin{pmatrix}a&b\\c&d\end{pmatrix}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ shows that $\sigma(X)=-X$ is $d=-a$, with $b,c$ free, so $A^{-}=\{\begin{pmatrix}a&b\\c&-a\end{pmatrix}\}=\mathfrak{sl}_2(\mathbb R)$; the determinant is $-a^{2}-bc$, of signature $(1,2)$, and $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ is a non-zero isotropic element. For $M_n(\mathbb R)$ with transpose, $\sigma(X)=-X$ is the antisymmetry condition, whose dimension is $n(n-1)/2$, and for $M_n(\mathbb C)$ with conjugate transpose it is the skew-Hermitian condition $X^{*}=-X$, the Lie algebra $\mathfrak{u}(n)$. For $\mathbb B\cong M_2(\mathbb C)$ with Hermitian conjugation, $A^{-}$ is the anti-Hermitian sector, which is $\mathfrak{u}(2)$ under the commutator, and its real dimension is $4$, equal to the dimension of the Hermitian sector. $\square$

## Idempotents and Nilpotents

The sector $A^{-}$ contains no non-zero idempotent: if $x^{2}=x$ and $\sigma(x)=-x$, then $\sigma(x^{2})=\sigma(x)^{2}=x^{2}=x$, so $x^{2}\in A^{+}$, while $x^{2}=x\in A^{-}$; hence $x\in A^{+}\cap A^{-}=\{0\}$. Nilpotents, by contrast, may occur: for $A=M_2(\mathbb R)$ with the symplectic involution $\sigma(X)=JX^{\mathsf T}J^{-1}$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, the material sector is $A^{-}=\mathfrak{sl}_2(\mathbb R)$ and contains the non-zero square-zero matrix $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. The Lie algebra $\mathfrak{so}(2,1)\cong\mathfrak{sl}_2(\mathbb R)$ also has ad-nilpotent elements, although its standard $3\times3$ matrix realization has no non-zero square-zero matrix. On the biquaternion material sector there are no non-zero square-zero elements either; that absence is a particular property of $\mathbb B_\Phi$ and is proved in the biquaternion series, not assumed here. The general question of which potency classes meet $A^{-}$ is treated in [Potency Classes and the Four Strata](potency-classes-and-the-four-strata.html) and [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html).

## Positivity, the Unitary Tangent Space and the Scalar Exchange

In a $\mathrm{C}^{*}$-algebra $A$ with positive cone $C_+=\{\sum_j a_j^{*}a_j\}\subseteq A^{+}$:
- $A^{-}\cap C_+=\{0\}$: the positive cone meets the material sector only at $0$;
- for $x\in A^{-}$, $x^{*}=-x$ and $x^{2}=-x^{*}x\in -C_+$;
- $A^{-}=T_1U(A)$, the tangent space at the identity of the unitary group $U(A)=\{u\in A:u^{*}u=uu^{*}=1\}$, and $A^{-}$ is the Lie algebra of $U(A)$ under the commutator.

In a complex $*$-algebra the scalar $i$ of the base field exchanges the sectors: $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$. In a real algebra this scalar exchange is available only after complexification; the internal exchange by a central element $j\in A$ with $j^{2}=-1$ and $\sigma(j)=-j$ is [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The positivity, the tangent-space identification and the scalar exchange are developed in the general wing: [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html) and [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html).

*Proof.* Since $C_+\subseteq A^{+}$ and $A^{+}\cap A^{-}=\{0\}$, one has $A^{-}\cap C_+=\{0\}$. For $x\in A^{-}$ we have $x^{*}=-x$, hence $x^{*}x=(-x)x=-x^{2}$, so $x^{2}=-x^{*}x\in-C_+$.

For the tangent space, a differentiable curve $u(t)\in U(A)$ with $u(0)=1$ has $u(t)^{*}u(t)=1$; differentiating at $t=0$ gives $u'(0)^{*}+u'(0)=0$, so $u'(0)\in A^{-}$. Conversely, for $x\in A^{-}$ one has $x^{*}=-x$, hence $\exp(x)^{*}=\exp(x^{*})=\exp(-x)=\exp(x)^{-1}$, so $\exp(x)\in U(A)$ and its tangent at $0$ is $x$. Thus $T_1U(A)=A^{-}$. In finite dimension $U(A)$ is a Lie group and its Lie bracket is the commutator; since $A^{-}$ is closed under the commutator by the closure table, it is the Lie algebra of $U(A)$.

In a complex $*$-algebra, $\sigma(ix)=\bar i\,\sigma(x)=-i\,\sigma(x)$; hence for $x\in A^{+}$ the element $ix$ is anti-fixed, and for $x\in A^{-}$ it is fixed. Since $i^{-1}=-i$, multiplication by $i$ gives $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$. $\square$

## Summary

For an algebra $A$ with involution $\sigma$, the material sector $A^{-}$ is the anti-fixed subspace; $A=A^{+}\oplus A^{-}$ and the decomposition is the $\pm1$ eigenspace decomposition of $\sigma$. The commutator closes on $A^{-}$ and on the mixed sector, and the symmetrised product closes according to the table. $A^{-}$ is not in general a subalgebra; it contains no non-zero idempotent and may contain nilpotents. The quaternions, split quaternions, matrix algebras and biquaternions are the standing examples.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(A,\sigma)$ | associative algebra over a field of characteristic not two with involution |
| $A^{+},A^{-}$ | informational and material sectors |
| $[x,y],x\bullet y$ | commutator and symmetrised product |
| $x^{\sigma}$ | $\sigma(x)$ |

## Further Reading
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The finite-dimensional derivation.

- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html). The decomposition, the product inclusions and the unitary tangent space.
- [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The informational sector and its Jordan structure.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The dimension-free wing and the C*-algebra case.
- [Reserved Letters Conventions](reserved-letters-conventions.html). The sector letters of the corpus.
