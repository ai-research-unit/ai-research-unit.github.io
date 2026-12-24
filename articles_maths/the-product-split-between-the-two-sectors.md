# __The Product Split between the Two Sectors__

## Introduction

The product of two elements of the material sector has a symmetric part in the informational sector and an alternating part in the material sector. This article writes the split explicitly, states when the product lands entirely in one sector, and discusses the existence of idempotents and nilpotents in $A^{-}$. The idempotent statement is general; the nilpotent statement is not: $A^{-}$ can contain square-zero elements, and the standard biquaternion absence is a property of that instance.

**Conventions.** $k$ is a field of characteristic not two, $(A,\sigma)$ is an associative $k$-algebra (not assumed finite-dimensional, unital or topological) with an involution, $x\bullet y=\tfrac12(xy+yx)$ and $[x,y]=xy-yx$. The sectors are $A^{+}$ and $A^{-}$. The finite-dimensional hypotheses return only in the form, strata and analysis articles of the Finite-Dimensional Theory wing.

## The Product Decomposition

**Proposition (symmetric and alternating parts).** For $x,y\in A^{-}$,
$$
xy=x\bullet y+\tfrac12[x,y],\qquad x\bullet y\in A^{+},\quad [x,y]\in A^{-}.
$$
Thus the product of two material elements is the sum of an informational symmetric part and a material alternating part.

*Proof.* The identities are the definitions of the symmetrised product and the commutator. The sector memberships are the closure table of [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html): $A^{-}\bullet A^{-}\subseteq A^{+}$ and $[A^{-},A^{-}]\subseteq A^{-}$.

**Corollary (when the product stays in a sector).**
- $A^{-}\cdot A^{-}\subseteq A^{-}$ if and only if $x\bullet y=0$ for all $x,y\in A^{-}$, that is, if and only if the material elements anticommute pairwise in the symmetrised sense.
- $A^{-}\cdot A^{-}\subseteq A^{+}$ if and only if $[x,y]=0$ for all $x,y\in A^{-}$, that is, if and only if $A^{-}$ is an abelian Lie algebra.

*Proof.* The two components of $xy$ lie in the direct sum $A^{+}\oplus A^{-}$; one component vanishes exactly under the stated condition.

The product split is the algebraic reason $A^{-}$ is a Lie algebra and not an associative algebra. The symmetrised part of a product of two material elements lies in $A^{+}$ and the commutator part lies in $A^{-}$; the full product $xy$ is therefore in neither sector in general, and only its alternating part stays in $A^{-}$. Closure under a product requires the vanishing of one of the two parts (the two corollaries above); closure under the commutator is automatic. In the biquaternion instance the square of a material element is purely informational, $\tilde Q^{2}\in\mathbb B_\Psi$, which is the extreme case $x\bullet y\neq0$, $[x,y]=0$ for the one-variable product.

The mixed products are governed by the same table:
$$
A^{+}\cdot A^{-}=\{ab:a\in A^{+},b\in A^{-}\}\subseteq A^{-}\oplus A^{+},
\qquad
A^{+}\bullet A^{-}\subseteq A^{-},\quad [A^{+},A^{-}]\subseteq A^{+}.
$$

*Proof.* If $\sigma(a)=\epsilon a$ and $\sigma(b)=\eta b$, then $\sigma(ab)=\eta\epsilon ba$ and $\sigma(ba)=\epsilon\eta ab$. Hence
$$
\sigma(ab+ba)=\epsilon\eta(ab+ba),\qquad \sigma(ab-ba)=-\epsilon\eta(ab-ba),
$$
which gives the stated mixed inclusions for $(\epsilon,\eta)=(1,-1)$ and, together with the previous table, the full list.

**Proposition (the four sector products).** For $a\in A^{\epsilon}$ and $b\in A^{\eta}$ with $\epsilon,\eta\in\{\pm1\}$, the product is the sum of a symmetric and an alternating part,
$$
ab=\tfrac12(ab+\epsilon\eta\,ba)+\tfrac12(ab-\epsilon\eta\,ba),
$$
with the symmetric part in $A^{\epsilon\eta}$ and the alternating part in $A^{-\epsilon\eta}$. For $\epsilon\eta=1$, that is for $A^{+}\cdot A^{+}$ and $A^{-}\cdot A^{-}$, the parts are $a\bullet b\in A^{+}$ and $\tfrac12[a,b]\in A^{-}$; for $\epsilon\eta=-1$, that is for the two mixed products $A^{+}\cdot A^{-}$ and $A^{-}\cdot A^{+}$, they are $\tfrac12[a,b]\in A^{+}$ and $a\bullet b\in A^{-}$. Each of the four product sets therefore lies in $A^{+}\oplus A^{-}$, with both components present unless one of them vanishes.

*Proof.* The projection of $ab$ onto $A^{+}$ is $\tfrac12(ab+\sigma(ab))=\tfrac12(ab+\epsilon\eta\,ba)$ and the projection onto $A^{-}$ is $\tfrac12(ab-\sigma(ab))=\tfrac12(ab-\epsilon\eta\,ba)$, because $\sigma(ab)=\eta\epsilon\,ba$. Reading the two values of $\epsilon\eta$ gives the two cases.

## Idempotents and Nilpotents

**Proposition (no material idempotents).** $A^{-}$ contains no non-zero idempotent.

*Proof.* Let $e\in A^{-}$ with $e^{2}=e$. Since $\sigma$ is an anti-automorphism and $\sigma(e)=-e$,
$$
\sigma(e^{2})=\sigma(e)^{2}=(-e)^{2}=e^{2}=e,
$$
so $e^{2}\in A^{+}$. But $e^{2}=e\in A^{-}$, hence $e\in A^{+}\cap A^{-}=\{0\}$ and $e=0$.

The statement uses only the involution and characteristic not two. It is not a biquaternion peculiarity.

**Nilpotents may exist.** The analogous statement for nilpotents is false in general. If $x\in A^{-}$ satisfies $x^{2}=0$, then $\sigma(x^{2})=(-x)^{2}=x^{2}=0$, so no contradiction arises. For a concrete example, let $A=M_2(\mathbb R)$ and let $\sigma(X)=JX^{\mathsf T}J^{-1}$ with $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Then
$$
A^{-}=\left\{\begin{pmatrix}a&b\\c&-a\end{pmatrix}\right\}\cong\mathfrak{sl}_2(\mathbb R),
$$
and the matrix $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ lies in $A^{-}$ and has square zero. Thus $A^{-}$ may contain non-zero nilpotents. In the biquaternion material sector $\mathbb B_\Phi$ there are no non-zero square-zero elements; that absence is proved in the biquaternion series and is not a general theorem. The relation between nilpotents and the strata is [Potency Classes and the Four Strata](potency-classes-and-the-four-strata.html).

*Proof of the example.* With $\sigma(X)=JX^{\mathsf T}J^{-1}$ and $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, one computes $\sigma\begin{pmatrix}a&b\\c&d\end{pmatrix}=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$. Thus $\sigma(X)=-X$ is equivalent to $d=-a$, so $A^{-}=\{\begin{pmatrix}a&b\\c&-a\end{pmatrix}\}$, and $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ is in this space with square zero.

## The Squaring Map

For $x\in A^{-}$,
$$
x^{2}=x\bullet x\in A^{+}.
$$
The square never has a material component; it is the informational symmetric square. The map $x\mapsto x^{2}$ from $A^{-}$ to $A^{+}$ is the object of [The Squaring Map and its Singularities](the-squaring-map-and-its-singularities.html). On the biquaternion material sector the square is $(iq'_t e_t+\vec q)^{2}=-(q'_t{}^2+|\vec q|^{2})e_t+2iq'_t\vec q$, which is the sum of the real scalar $-H(\tilde Q)$ and the informational imaginary vector $2iq'_t\vec q$.

## Summary

For $x,y\in A^{-}$, the product splits as $xy=x\bullet y+\tfrac12[x,y]$ with $x\bullet y\in A^{+}$ and $[x,y]\in A^{-}$. For homogeneous $a\in A^{\epsilon}$ and $b\in A^{\eta}$ the same projection gives the four sector products, with the symmetric part in $A^{\epsilon\eta}$ and the alternating part in $A^{-\epsilon\eta}$. The product stays in $A^{-}$ exactly when the symmetric part vanishes, and in $A^{+}$ exactly when the commutator vanishes. $A^{-}$ contains no non-zero idempotent for any involution, while it may contain nilpotents: the symplectic involution on $M_2(\mathbb R)$ gives $A^{-}\cong\mathfrak{sl}_2(\mathbb R)$, which contains square-zero matrices. The absence of nilpotents in $\mathbb B_\Phi$ is particular to the biquaternion instance.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $x\bullet y$ | $\tfrac12(xy+yx)$ |
| $[x,y]$ | $xy-yx$ |
| $A^{-}\cdot A^{-}$ | product set of the material sector |
| nilpotent | $x^{2}=0$ (or some power zero) |

## Further Reading
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The finite-dimensional derivation.

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The closure table.
- [Potency Classes and the Four Strata](potency-classes-and-the-four-strata.html). Nilpotents, idempotents, unipotents and the strata.
- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The central element $j$ and the exchange of the sectors.
- [The Squaring Map and its Singularities](the-squaring-map-and-its-singularities.html). The map $x\mapsto x^{2}$ on $A^{-}$.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The dimension-free wing.
