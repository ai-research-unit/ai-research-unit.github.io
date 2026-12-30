# __Radial and Non-Radial Splits in the Reduced Biquaternion Algebra__

## Introduction

The reduced biquaternion algebra
$$
\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}
$$
is commutative, associative and unital, of complex dimension two. An element is
$$
\breve Q = Q_t + Q_r\vec u_{\mathrm r},  \qquad -\vec u_{\mathrm r}^{2} = 1,  \qquad i\vec u_{\mathrm r} = i\vec u_{\mathrm r},  \qquad -1 = -1, 
$$
and the idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ give the idempotent coordinates $Q_{\pm} = Q_t \mp iQ_r$ and the decomposition
$$
\breve Q=Q_+\Pi_{\mathrm{id},++} + Q_-\Pi_{\mathrm{id},--}.
$$
This article studies the eigenvalue problem of $\breve Q$ and the one condition that decides whether its two eigenvalues can be told apart. The eigenvalues are $Q_+$ and $Q_-$. The element is **Radial** when $Q_+\neq Q_-$ and **Non-Radial** when $Q_+=Q_-$; equivalently, regular when $Q_r \neq 0$ and degenerate when $Q_r = 0$. The characteristic polynomial is $(X-Q_+)(X-Q_-)$, of discriminant $(Q_+ - Q_-)^{2} = -4Q_r^{2}$. The article proves the criterion, computes the characteristic and minimal polynomials, identifies the eigenspaces as the two idempotent lines, proves that every element is semisimple, and explains why the product structure $\mathbb{C}\oplus\mathbb{C}$ has no defective cone at all.

**Notation.** The algebra and its idempotents are *Reduced Biquaternion Space*; the reduced norm $Q_+Q_-$ and the unit criterion are *Norm and Invertibility in the Algebra of the Reduced Biquaternions*; the zero divisors are *Zero Divisors of the Algebra of the Reduced Biquaternions*. The eigenvalue decomposition is *Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion*; the matrix reading is *Eigenbasis of a Reduced Biquaternion in Matrix Elements Representations*; the computed cases are *Worked Examples of Eigenbasis of a Reduced Biquaternion*; left multiplication is *Reduced Biquaternion Spectral Theory*. The companion articles are *Relations between the Reduced Norm and the N-Regular and Radial Strata* and *The four strata of the Reduced Biquaternion Algebra*.

## The Eigenvalue Problem in Idempotent Coordinates

**Definition (eigenvalue).** A complex scalar $\lambda$ is an **eigenvalue** of $\breve Q$ if $\breve Q-\lambda 1$ is not invertible of $\mathbb{B}_{\mathrm{red}}$. The set of eigenvalues is the **spectrum** $\sigma(\breve Q)$.

**Definition (eigenvector and eigenspace).** A nonzero $v\in\mathbb{B}_{\mathrm{red}}$ is an **eigenvector** for $\lambda$ if $\breve Qv=\lambda v$. The **eigenspace** is
$$
E_\lambda=\{v\in\mathbb{B}_{\mathrm{red}}:\breve Qv=\lambda v\},
$$
a $\mathbb{C}$-linear subspace. The algebra is commutative, so the left and right eigenvalue problems coincide and there is only one notion of eigenvector.

**Theorem (the spectrum).** For every $\breve Q$,
$$
\sigma(\breve Q)=\{Q_+,Q_-\}.
$$

*Proof.* In the idempotent coordinates,
$$
\breve Q-\lambda 1=(Q_+-\lambda)\Pi_{\mathrm{id},++} +(Q_--\lambda)\Pi_{\mathrm{id},--}.
$$
By the criterion of *Norm and Invertibility in the Algebra of the Reduced Biquaternions*, an element is invertible exactly when both idempotent coordinates are nonzero. Hence $\breve Q-\lambda 1$ is not invertible exactly when one coordinate vanishes, that is when $\lambda=Q_+$ or $\lambda=Q_-$.

**Corollary (the characteristic polynomial).** In the basis $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ the left multiplication $L_{\breve Q}$ has matrix $\operatorname{diag}(Q_+,Q_-)$, so
$$
p_{\breve Q}(X) = \det(X - L_{\breve Q}) = (X - Q_+)(X - Q_-) = X^{2} - 2Q_tX + (Q_t^{2} + Q_r^{2}).
$$
Its trace is $2Q_t$, its determinant is the reduced norm $Q_+Q_-$, and its discriminant is
$$
\Delta = (Q_+ - Q_-)^{2} = -4Q_r^{2}.
$$

**Theorem (the minimal polynomial).** The minimal polynomial of $\breve Q$ is the squarefree part of the characteristic polynomial:
$$
m_{\breve Q}(X)=
\begin{cases}
(X-Q_+)(X-Q_-), & Q_+\neq Q_-,\\[2pt]
X-Q_+, & Q_+=Q_-.
\end{cases}
$$
In both cases $m_{\breve Q}$ is squarefree.

*Proof.* If $Q_+\neq Q_-$, then
$$
\breve Q-Q_+=(Q_--Q_+)\Pi_{\mathrm{id},--},\qquad
\breve Q-Q_-=(Q_+-Q_-)\Pi_{\mathrm{id},++},
$$
so the product $(X-Q_+)(X-Q_-)$ annihilates $\breve Q$ because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$. Neither factor alone annihilates it, since $(Q_--Q_+)\Pi_{\mathrm{id},--}\neq0$ and $(Q_+-Q_-)\Pi_{\mathrm{id},++}\neq0$. If $Q_+=Q_-$, then $\breve Q=Q_+1$, so $X-Q_+$ annihilates and no nonzero constant does. A single linear factor, or a product of two distinct linear factors, is squarefree.

**Definition (defective).** An element is **defective** when its minimal polynomial has a repeated root.

**Corollary (semisimplicity).** Every element of $\mathbb{B}_{\mathrm{red}}$ is semisimple. There are no defective elements.

*Proof.* By the definition, a defective element has a minimal polynomial with a repeated root. By the theorem, every minimal polynomial is squarefree. Equivalently, the matrix of $L_{\breve Q}$ in the basis $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ is diagonal, so every element is diagonalisable in its regular representation.

## The Spectral Criterion

**Theorem (the spectral criterion).** For $\breve Q$, the following are equivalent:

1. $Q_+\neq Q_-$;
2. $Q_r \neq 0$;
3. the two eigenvalues are distinct;
4. the discriminant $\Delta = -4Q_r^{2}$ is nonzero;
5. $\breve Q$ is not a scalar.

The negations are the equivalent conditions $Q_+=Q_-$, $Q_r = 0$, a repeated eigenvalue, a vanishing discriminant, and $\breve Q\in\mathbb{C}\cdot1$.

*Proof.* The identity $Q_+ - Q_- = -2iQ_r$ gives (1)$\iff$(2) and (3)$\iff$(4). The eigenvalues are $Q_{\pm}$ by the spectrum theorem, so (1)$\iff$(3). Finally, $Q_r = 0$ gives $\breve Q = Q_t$, and conversely a scalar has $Q_r = 0$; this is (2)$\iff$(5).

**Definition (spectral decomposition).** A **spectral decomposition** of $\breve Q$ is the one-term writing $\breve Q=Q_+1$ when $\breve Q$ is scalar, and otherwise a two-term writing
$$
\breve Q=\lambda_+e_+ +\lambda_-e_-
$$
with $\lambda_+\neq\lambda_-$ and nonzero idempotents $e_+,e_-$ satisfying
$$
e_+^{2}=e_+,\qquad e_-^{2}=e_-,\qquad e_+e_-=e_-e_+=0,\qquad e_++e_-=1.
$$

**Theorem (the decomposition is the idempotent decomposition).** For every $\breve Q$,
$$
\breve Q=Q_+\Pi_{\mathrm{id},++} + Q_-\Pi_{\mathrm{id},--}.
$$
When $Q_+\neq Q_-$ this is the unique spectral decomposition of $\breve Q$. When $Q_+=Q_-$ it reduces to the one-term writing $\breve Q=Q_+1$.

*Proof.* The identity is the idempotent decomposition of *Reduced Biquaternion Space*. In the distinct case, $\breve Q\Pi_{\mathrm{id},++}=Q_{+}\Pi_{\mathrm{id},++},\quad \breve Q\Pi_{\mathrm{id},--}=Q_{-}\Pi_{\mathrm{id},--}$, so the coefficients are the eigenvalues and the idempotents are the eigenprojections. The Lagrange formulas
$$
e_+=\frac{\breve Q-Q_-}{Q_+-Q_-}=\Pi_{\mathrm{id},++},\qquad
e_-=\frac{\breve Q-Q_+}{Q_--Q_+}=\Pi_{\mathrm{id},--}
$$
show that any spectral idempotents are forced; equivalently, $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$ are the only nontrivial idempotents (*Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*). In the scalar case, $\breve Q=Q_+(\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--})=Q_+1$.

**Remark (degenerate is not defective).** The word **degenerate** here is spectral: it means that the two eigenvalues coincide. It does not mean defective. On the scalar line the spectrum degenerates, but the element is semisimple, with a linear minimal polynomial. In the reduced algebra no Non-Radial element is defective.

## The Eigenspaces

**Theorem (the eigenspaces are the idempotent lines).** If $Q_+\neq Q_-$, then
$$
E_{Q_+}=\mathbb{C}\Pi_{\mathrm{id},++},\qquad E_{Q_-}=\mathbb{C}\Pi_{\mathrm{id},--},
$$
each of complex dimension one. If $Q_+=Q_-$, then $E_{Q_+}=\mathbb{B}_{\mathrm{red}}$, of complex dimension two.

*Proof.* Write $v=v_+\Pi_{\mathrm{id},++} +v_-\Pi_{\mathrm{id},--}$. Then
$$
\breve Qv=Q_+v_+\Pi_{\mathrm{id},++} +Q_-v_-\Pi_{\mathrm{id},--}.
$$
For $\lambda=Q_+$, the equation $\breve Qv=Q_+v$ is $(Q_--Q_+)v_-\Pi_{\mathrm{id},--}=0$, hence $v_-=0$ when $Q_+\neq Q_-$; thus $v=v_+\Pi_{\mathrm{id},++}\in\mathbb{C}\Pi_{\mathrm{id},++}$. The other eigenvalue is the same with the signs exchanged. If $Q_+=Q_-$, then $\breve Q=Q_+1$ and every $v$ satisfies $\breve Qv=Q_+v$.

**Corollary (eigenbasis).** If $Q_+\neq Q_-$, the pair $(\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--})$ is a $\mathbb{C}$-basis of $\mathbb{B}_{\mathrm{red}}$ consisting of eigenvectors, with eigenvalues $(Q_+,Q_-)$. If $Q_+=Q_-$, every $\mathbb{C}$-basis of $\mathbb{B}_{\mathrm{red}}$ is an eigenbasis.

*Proof.* The idempotents $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$ are nonzero, orthogonal and complete, hence linearly independent and spanning; they are eigenvectors by the theorem. In the scalar case every vector is an eigenvector.

## The Scalar Stratum

**Definition (the scalar line).** The **scalar line** is
$$
\mathbb{C} \cdot 1 = \{Q_t: Q_t \in \mathbb{C}\} = \{-iQ_r = 0\} = \{Q_+ = Q_-\}.
$$
It is a subalgebra isomorphic to $\mathbb{C}$, of complex dimension one and real dimension two. It is the fixed set of the involution $i\vec u_{\mathrm r}\mapsto -i\vec u_{\mathrm r}$.

**Theorem (the scalar elements form the Non-Radial set).** For $\breve Q = Q_t$,
$$
\sigma(\breve Q) = \{Q_t\},  \qquad p_{\breve Q}(X) = (X - Q_t)^{2},  \qquad m_{\breve Q}(X) = X - Q_t.
$$
The spectral decomposition is the one-term writing $\breve Q = Q_t$, the eigenspace is all of $\mathbb{B}_{\mathrm{red}}$, and every basis is an eigenbasis. Conversely, every Non-Radial element lies on the scalar line.

*Proof.* The spectrum, the polynomials and the eigenspace are the formulas of the previous sections at $Q_+ = Q_- = Q_t$. The converse is the spectral criterion.

**Remark (the scalar line is not the centre).** The algebra is commutative, so its centre is the whole algebra $\mathbb{B}_{\mathrm{red}}$. The line $\mathbb{C}\cdot1$ is the canonical copy of $\mathbb{C}$ inside the algebra, and the word *central* in *central line* refers to its scalar elements, not to the centre. Every element is central, but only the scalar line is Non-Radial.

**Remark (the two-term refinement).** A scalar can also be written $Q_t = Q_t\Pi_{\mathrm{id},++} + Q_t\Pi_{\mathrm{id},--}$, but the coefficients are equal, so this is not a spectral decomposition; it is the idempotent decomposition with a repeated eigenvalue.

## Why There Is No Defective Cone

**The algebra is a product of two fields, hence reduced, and a reduced finite-dimensional algebra has no nonzero nilpotent and therefore no defective element.**

The algebra $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$ is a product of two fields, hence **reduced**: its only nilpotent is zero, because a nilpotent has both idempotent coordinates nilpotent and a field has none. A defective element of a finite-dimensional algebra over $\mathbb{C}$ has a nonzero nilpotent part (*Nilpotent Elements and the Jordan–Chevalley Decomposition*). In $\mathbb{B}_{\mathrm{red}}$ the direct argument is shorter: a repeated eigenvalue means $Q_+=Q_-$, so $\breve Q=Q_+1$ is scalar, and a scalar is semisimple.

**The role of the matrix algebra.** A matrix algebra is not reduced: $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ has square zero, so a matrix algebra that is not a product of matrix algebras has nonzero nilpotents and can have a defective cone. Here the algebra is a product of two copies of $\mathbb{C}$, and the product of reduced algebras is reduced; reducedness removes the defect.

## The Discriminant $B_{\mathrm{red}}=2iQ_r$, a Square of a Coordinate

The discriminant of the characteristic polynomial in the idempotent coordinates is $\Delta=(Q_+-Q_-)^2=-4Q_r^{2}$. The element $B_{\mathrm{red}}=\tfrac12(Q_+-Q_-)=Q_r i$ (the half-discriminant, the "difference coordinate") is thus a **square root of the discriminant**, and $Q_r=B_{\mathrm{red}}/i=-iB_{\mathrm{red}}$: the radial coordinate is the discriminant's square root up to the factor $i$.

**Theorem.** $\Delta^{1/2}=\pm\tfrac12(Q_+-Q_-)=\pm B_{\mathrm{red}}$; $B_{\mathrm{red}}=2iQ_r\in A^{-}$ (the material plane); $\Delta=-4Q_r^{2}=-B_{\mathrm{red}}^{2}$.

*Proof.* $Q_+-Q_-=-2iQ_r$; the square.

**Theorem (the radial split).** $Q_r=0$ iff $\Delta=0$ iff $Q_+=Q_-$: the two eigenvalues coincide exactly on the radial line $\mathbb R\cdot 1$ (the fixed line of the star); the non-radial part is the open set $Q_r\ne0$ where $\Delta\ne0$ and the two eigenvalues are distinct.

*Proof.* The formulas for $\Delta$ and for the eigenspace dimension (the spectral criterion of this article).

**Corollary.** The discriminant vanishes on the scalar line only; the "defect" of the repeated eigenvalue is absent (no nonzero nilpotent); the repeated root is the scalar $\mathbb C\cdot1$.

*Proof.* The section *Why There Is No Defective Cone*; the algebra is $\mathbb C\times\mathbb C$.

## Summary

The reduced biquaternion algebra is $\mathbb{C}\oplus\mathbb{C}$, with element $\breve Q=Q_+\Pi_{\mathrm{id},++} +Q_-\Pi_{\mathrm{id},--}$. The eigenvalue problem is the pair of coordinates: $\sigma(\breve Q)=\{Q_+,Q_-\}$, because $\breve Q-\lambda1$ is invertible exactly when both $Q_+-\lambda$ and $Q_--\lambda$ are nonzero. The characteristic polynomial is $(X-Q_+)(X-Q_-)$, of discriminant $-4Q_r^{2}$; the minimal polynomial is its squarefree part, $(X-Q_+)(X-Q_-)$ when $Q_+\neq Q_-$ and $X-Q_+$ when $Q_+=Q_-$. In both cases it is squarefree, so every element is semisimple and there are no defective elements.

The criterion is $Q_+\neq Q_-$, equivalently $Q_r \neq 0$, equivalently a non-scalar element. Then the eigenspaces are the idempotent lines $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$, each of complex dimension one, and the spectral decomposition is $\breve Q=Q_+\Pi_{\mathrm{id},++} +Q_-\Pi_{\mathrm{id},--}$, unique because $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$ are the only nontrivial idempotents. The Non-Radial set is the scalar line $\mathbb{C} \cdot 1 = \{-iQ_r = 0\} = \{Q_+ = Q_-\}$; on it the spectrum is $\{Q_t\}$, the minimal polynomial is linear, the eigenspace is the whole algebra, and the spectral decomposition is $Q_t$.

The reduced algebra $\mathbb{C}\times\mathbb{C}$ has no nonzero nilpotent, so a repeated eigenvalue forces a scalar, and a scalar is semisimple. The product structure removes the defect. The two conditions and their four combinations are the subjects of the two companion articles.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$ | the reduced biquaternion algebra |
| $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$ | a general element |
| $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ | the two complementary idempotents |
| $Q_{\pm} = Q_t \mp iQ_r$ | the idempotent coordinates |
| $\sigma(\breve Q)=\{Q_+,Q_-\}$ | the spectrum |
| $p_{\breve Q}(X)=(X-Q_+)(X-Q_-)$ | the characteristic polynomial |
| $m_{\breve Q}(X)$ | the minimal polynomial, the squarefree part of $p_{\breve Q}$ |
| $\Delta = (Q_+ - Q_-)^{2} = -4Q_r^{2}$ | the discriminant |
| $E_\lambda=\{v:\breve Qv=\lambda v\}$ | the eigenspace |
| $\mathbb{C} \cdot 1 = \{-iQ_r = 0\} = \{Q_+ = Q_-\}$ | the scalar line |
| $Q_+Q_- = Q_t^{2} + Q_r^{2}$ | the reduced norm |

## Further Reading

- [Relations between the Reduced Norm and the N-Regular and Radial Strata](relations-between-the-reduced-norm-and-the-n-regular-and-radial-strata.html), for the comparison of $Q_+Q_-$ with $(Q_+-Q_-)^{2}$, the independence of the conditions and the chain of invariants.
- [The four strata of the Reduced Biquaternion Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html), for the four nonempty sectors, their dimensions and their closures.
- [Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion](eigenvalue-decomposition-and-eigenbasis-of-a-reduced-biquaternion.html), for the eigenprojections, the Peirce decomposition and the eigenbasis.
- [$M_2(\mathbb{C})$ Reduced Representation](m2c-reduced-representation.html), for the $2\times2$ and $4\times4$ readings of the same decomposition.
- [Worked Examples of Eigenbasis of a Reduced Biquaternion](worked-examples-of-eigenbasis-of-a-reduced-biquaternion.html), for the computed cases.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the unit criterion.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the two punctured idempotent lines.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the defective cone and the Jordan type $(2,2)$.
- [Nilpotent Elements and the Jordan–Chevalley Decomposition](nilpotent-elements-and-the-jordan-chevalley-decomposition.html), for the semisimple and nilpotent parts.
