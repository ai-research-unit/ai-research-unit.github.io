# __Spectral Regularity and Degeneracy in the Reduced Biquaternion Algebra__

## Introduction

The reduced biquaternion algebra
$$
\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}
$$
is commutative, associative and unital, of complex dimension two. An element is
$$
\breve Q=Q_\mathrm{sc}+i\vec u_{\mathrm r}Q_\mathrm{vect},
\qquad (i\vec u_{\mathrm r})^{2}=+1,\qquad i\vec u_{\mathrm r}=\vec u_{\mathrm r}i,\qquad i^{2}=-1,
$$
and the idempotents $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ give the idempotent coordinates $Q_{\mathrm{id},\pm}=Q_\mathrm{sc}\pm Q_\mathrm{vect}$ and the decomposition
$$
\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+} + Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}.
$$
This article studies the eigenvalue problem of $\breve Q$ and the one condition that decides whether its two eigenvalues can be told apart. The eigenvalues are $Q_{\mathrm{id},+}$ and $Q_{\mathrm{id},-}$. The element is **spectrally regular** when $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$ and **spectrally degenerate** when $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$; equivalently, regular when $Q_\mathrm{vect}\neq0$ and degenerate when $Q_\mathrm{vect}=0$. The characteristic polynomial is $(X-Q_{\mathrm{id},+})(X-Q_{\mathrm{id},-})$, of discriminant $(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})^2=4Q_\mathrm{vect}^2$. The article proves the criterion, computes the characteristic and minimal polynomials, identifies the eigenspaces as the two idempotent lines, proves that every element is semisimple, and explains why the product structure $\mathbb{C}\oplus\mathbb{C}$ removes the defective cone that the biquaternion algebra possesses.

**Notation.** The algebra and its idempotents are *Reduced Biquaternion Space*; the reduced norm $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ and the unit criterion are *Norm and Invertibility in the Algebra of the Reduced Biquaternions*; the zero divisors are *Zero Divisors of the Algebra of the Reduced Biquaternions*. The eigenvalue decomposition is *Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion*; the matrix reading is *Eigenbasis of a Reduced Biquaternion in Matrix Elements Representations*; the computed cases are *Worked Examples of Eigenbasis of a Reduced Biquaternion*; left multiplication is *Reduced Biquaternion Spectral Theory*. The biquaternion comparison is *The Spectrum of a Biquaternion*. The companion articles are *Relations between the Reduced Norm and Spectral Regularity and Degeneracy* and *The four strata of the Reduced Biquaternion Algebra*.

## The Eigenvalue Problem in Idempotent Coordinates

**Definition (eigenvalue).** A complex scalar $\lambda$ is an **eigenvalue** of $\breve Q$ if $\breve Q-\lambda 1$ is not invertible of $\mathbb{B}_{\mathrm{red}}$. The set of eigenvalues is the **spectrum** $\sigma(\breve Q)$.

**Definition (eigenvector and eigenspace).** A nonzero $v\in\mathbb{B}_{\mathrm{red}}$ is an **eigenvector** for $\lambda$ if $\breve Qv=\lambda v$. The **eigenspace** is
$$
E_\lambda=\{v\in\mathbb{B}_{\mathrm{red}}:\breve Qv=\lambda v\},
$$
a $\mathbb{C}$-linear subspace. The algebra is commutative, so the left and right eigenvalue problems coincide and there is only one notion of eigenvector.

**Theorem (the spectrum).** For every $\breve Q$,
$$
\sigma(\breve Q)=\{Q_{\mathrm{id},+},Q_{\mathrm{id},-}\}.
$$

*Proof.* In the idempotent coordinates,
$$
\breve Q-\lambda 1=(Q_{\mathrm{id},+}-\lambda)\Pi_{\mathrm{id},+} +(Q_{\mathrm{id},-}-\lambda)\Pi_{\mathrm{id},-}.
$$
By the criterion of *Norm and Invertibility in the Algebra of the Reduced Biquaternions*, an element is invertible exactly when both idempotent coordinates are nonzero. Hence $\breve Q-\lambda 1$ is not invertible exactly when one coordinate vanishes, that is when $\lambda=Q_{\mathrm{id},+}$ or $\lambda=Q_{\mathrm{id},-}$.

**Corollary (the characteristic polynomial).** In the basis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ the left multiplication $L_{\breve Q}$ has matrix $\operatorname{diag}(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$, so
$$
p_{\breve Q}(X)=\det(X1-L_{\breve Q})=(X-Q_{\mathrm{id},+})(X-Q_{\mathrm{id},-})
=X^2-2Q_\mathrm{sc} X+(Q_\mathrm{sc}^2-Q_\mathrm{vect}^2).
$$
Its trace is $2Q_\mathrm{sc}$, its determinant is the reduced norm $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$, and its discriminant is
$$
\Delta=(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})^2=4Q_\mathrm{vect}^2.
$$

**Theorem (the minimal polynomial).** The minimal polynomial of $\breve Q$ is the squarefree part of the characteristic polynomial:
$$
m_{\breve Q}(X)=
\begin{cases}
(X-Q_{\mathrm{id},+})(X-Q_{\mathrm{id},-}), & Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-},\\[2pt]
X-Q_{\mathrm{id},+}, & Q_{\mathrm{id},+}=Q_{\mathrm{id},-}.
\end{cases}
$$
In both cases $m_{\breve Q}$ is squarefree.

*Proof.* If $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$, then
$$
\breve Q-Q_{\mathrm{id},+}=(Q_{\mathrm{id},-}-Q_{\mathrm{id},+})\Pi_{\mathrm{id},-},\qquad
\breve Q-Q_{\mathrm{id},-}=(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})\Pi_{\mathrm{id},+},
$$
so the product $(X-Q_{\mathrm{id},+})(X-Q_{\mathrm{id},-})$ annihilates $\breve Q$ because $\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0$. Neither factor alone annihilates it, since $(Q_{\mathrm{id},-}-Q_{\mathrm{id},+})\Pi_{\mathrm{id},-}\neq0$ and $(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})\Pi_{\mathrm{id},+}\neq0$. If $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$, then $\breve Q=Q_{\mathrm{id},+}1$, so $X-Q_{\mathrm{id},+}$ annihilates and no nonzero constant does. A single linear factor, or a product of two distinct linear factors, is squarefree.

**Definition (defective).** An element is **defective** when its minimal polynomial has a repeated root.

**Corollary (semisimplicity).** Every element of $\mathbb{B}_{\mathrm{red}}$ is semisimple. There are no defective elements.

*Proof.* By the definition, a defective element has a minimal polynomial with a repeated root. By the theorem, every minimal polynomial is squarefree. Equivalently, the matrix of $L_{\breve Q}$ in the basis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is diagonal, so every element is diagonalisable in its regular representation.

## The Spectral Criterion

**Theorem (the spectral criterion).** For $\breve Q$, the following are equivalent:

1. $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$;
2. $Q_\mathrm{vect}\neq0$;
3. the two eigenvalues are distinct;
4. the discriminant $\Delta=4Q_\mathrm{vect}^2$ is nonzero;
5. $\breve Q$ is not a scalar.

The negations are the equivalent conditions $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$, $Q_\mathrm{vect}=0$, a repeated eigenvalue, a vanishing discriminant, and $\breve Q\in\mathbb{C}\cdot1$.

*Proof.* The identity $Q_{\mathrm{id},+}-Q_{\mathrm{id},-}=2Q_\mathrm{vect}$ gives (1)$\iff$(2) and (3)$\iff$(4). The eigenvalues are $Q_{\mathrm{id},\pm}$ by the spectrum theorem, so (1)$\iff$(3). Finally, $Q_\mathrm{vect}=0$ gives $\breve Q=Q_\mathrm{sc} 1$, and conversely a scalar has $Q_\mathrm{vect}=0$; this is (2)$\iff$(5).

**Definition (spectral decomposition).** A **spectral decomposition** of $\breve Q$ is the one-term writing $\breve Q=Q_{\mathrm{id},+}1$ when $\breve Q$ is scalar, and otherwise a two-term writing
$$
\breve Q=\lambda_+e_+ +\lambda_-e_-
$$
with $\lambda_+\neq\lambda_-$ and nonzero idempotents $e_+,e_-$ satisfying
$$
e_+^{2}=e_+,\qquad e_-^{2}=e_-,\qquad e_+e_-=e_-e_+=0,\qquad e_++e_-=1.
$$

**Theorem (the decomposition is the idempotent decomposition).** For every $\breve Q$,
$$
\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+} + Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}.
$$
When $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$ this is the unique spectral decomposition of $\breve Q$. When $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$ it reduces to the one-term writing $\breve Q=Q_{\mathrm{id},+}1$.

*Proof.* The identity is the idempotent decomposition of *Reduced Biquaternion Space*. In the distinct case, $\breve Q\Pi_{\mathrm{id},\pm}=Q_{\mathrm{id},\pm}\Pi_{\mathrm{id},\pm}$, so the coefficients are the eigenvalues and the idempotents are the eigenprojections. The Lagrange formulas
$$
e_+=\frac{\breve Q-Q_{\mathrm{id},-}}{Q_{\mathrm{id},+}-Q_{\mathrm{id},-}}=\Pi_{\mathrm{id},+},\qquad
e_-=\frac{\breve Q-Q_{\mathrm{id},+}}{Q_{\mathrm{id},-}-Q_{\mathrm{id},+}}=\Pi_{\mathrm{id},-}
$$
show that any spectral idempotents are forced; equivalently, $\Pi_{\mathrm{id},\pm}$ are the only nontrivial idempotents (*Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions*). In the scalar case, $\breve Q=Q_{\mathrm{id},+}(\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-})=Q_{\mathrm{id},+}1$.

**Remark (degenerate is not defective).** The word **degenerate** here is spectral: it means that the two eigenvalues coincide. It does not mean defective. On the scalar line the spectrum degenerates, but the element is semisimple, with a linear minimal polynomial. In the reduced algebra no spectrally degenerate element is defective.

## The Eigenspaces

**Theorem (the eigenspaces are the idempotent lines).** If $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$, then
$$
E_{Q_{\mathrm{id},+}}=\mathbb{C}\Pi_{\mathrm{id},+},\qquad E_{Q_{\mathrm{id},-}}=\mathbb{C}\Pi_{\mathrm{id},-},
$$
each of complex dimension one. If $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$, then $E_{Q_{\mathrm{id},+}}=\mathbb{B}_{\mathrm{red}}$, of complex dimension two.

*Proof.* Write $v=v_+\Pi_{\mathrm{id},+} +v_-\Pi_{\mathrm{id},-}$. Then
$$
\breve Qv=Q_{\mathrm{id},+}v_+\Pi_{\mathrm{id},+} +Q_{\mathrm{id},-}v_-\Pi_{\mathrm{id},-}.
$$
For $\lambda=Q_{\mathrm{id},+}$, the equation $\breve Qv=Q_{\mathrm{id},+}v$ is $(Q_{\mathrm{id},-}-Q_{\mathrm{id},+})v_-\Pi_{\mathrm{id},-}=0$, hence $v_-=0$ when $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$; thus $v=v_+\Pi_{\mathrm{id},+}\in\mathbb{C}\Pi_{\mathrm{id},+}$. The other eigenvalue is the same with the signs exchanged. If $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$, then $\breve Q=Q_{\mathrm{id},+}1$ and every $v$ satisfies $\breve Qv=Q_{\mathrm{id},+}v$.

**Corollary (eigenbasis).** If $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$, the pair $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is a $\mathbb{C}$-basis of $\mathbb{B}_{\mathrm{red}}$ consisting of eigenvectors, with eigenvalues $(Q_{\mathrm{id},+},Q_{\mathrm{id},-})$. If $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$, every $\mathbb{C}$-basis of $\mathbb{B}_{\mathrm{red}}$ is an eigenbasis.

*Proof.* The idempotents $\Pi_{\mathrm{id},\pm}$ are nonzero, orthogonal and complete, hence linearly independent and spanning; they are eigenvectors by the theorem. In the scalar case every vector is an eigenvector.

## The Scalar Stratum

**Definition (the scalar line).** The **scalar line** is
$$
\mathbb{C}\cdot1=\{Q_\mathrm{sc}1:Q_\mathrm{sc}\in\mathbb{C}\}
=\{Q_\mathrm{vect}=0\}
=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\}.
$$
It is a subalgebra isomorphic to $\mathbb{C}$, of complex dimension one and real dimension two. It is the fixed set of the involution $i\vec u_{\mathrm r}\mapsto -i\vec u_{\mathrm r}$.

**Theorem (the scalar stratum is the spectrally degenerate set).** For $\breve Q=Q_\mathrm{sc}1$,
$$
\sigma(\breve Q)=\{Q_\mathrm{sc}\},\qquad
p_{\breve Q}(X)=(X-Q_\mathrm{sc})^{2},\qquad
m_{\breve Q}(X)=X-Q_\mathrm{sc}.
$$
The spectral decomposition is the one-term writing $\breve Q=Q_\mathrm{sc}1$, the eigenspace is all of $\mathbb{B}_{\mathrm{red}}$, and every basis is an eigenbasis. Conversely, every spectrally degenerate element lies on the scalar line.

*Proof.* The spectrum, the polynomials and the eigenspace are the formulas of the previous sections at $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}=Q_\mathrm{sc}$. The converse is the spectral criterion.

**Remark (the scalar line is not the centre).** The algebra is commutative, so its centre is the whole algebra $\mathbb{B}_{\mathrm{red}}$. The line $\mathbb{C}\cdot1$ is the canonical copy of $\mathbb{C}$ inside the algebra, and the word *central* in *central line* refers to its scalar elements, not to the centre. Every element is central, but only the scalar line is spectrally degenerate.

**Remark (the two-term refinement).** A scalar can also be written $Q_\mathrm{sc}1=Q_\mathrm{sc}\Pi_{\mathrm{id},+} +Q_\mathrm{sc}\Pi_{\mathrm{id},-}$, but the coefficients are equal, so this is not a spectral decomposition; it is the idempotent decomposition with a repeated eigenvalue.

## Contrast with the Biquaternion Cone

**The biquaternion algebra has a defective cone; the product structure removes it.**

In the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$, write $\tilde Q=Q_te_t+\vec Q$ and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$. The characteristic polynomial is $(X-Q_t)^{2}+B^{2}$, with eigenvalues $Q_t\pm iB$ and discriminant $-4B^{2}$. On the cone $\mathcal{S}=\{B^{2}=0\}$ with $\vec Q\neq0$ the minimal polynomial is $(X-Q_t)^{2}$: the element is defective, the left multiplication has Jordan type $(2,2)$, and there is no eigenbasis. This is a genuine defective cone, of complex dimension three and real dimension six, minus its scalar line. The details are *The Spectrum of a Biquaternion*, §*The Two Cases*.

**Why the reduced algebra has none.** The algebra $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$ is a product of two fields, hence **reduced**: its only nilpotent is zero, because a nilpotent has both idempotent coordinates nilpotent and a field has none. A defective element of a finite-dimensional algebra over $\mathbb{C}$ has a nonzero nilpotent part (*Nilpotent Elements and the Jordan–Chevalley Decomposition*). In $\mathbb{B}_{\mathrm{red}}$ the direct argument is shorter: a repeated eigenvalue means $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$, so $\breve Q=Q_{\mathrm{id},+}1$ is scalar, and a scalar is semisimple.

**The role of the matrix algebra.** The algebra $M_2(\mathbb{C})$ is not reduced: $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ has square zero, and the nilpotent vector parts with $B^{2}=0$ are these nonzero nilpotents. Simplicity is not the point: $M_2(\mathbb{C})$ is simple and defective, while $\mathbb{C}\oplus\mathbb{C}$ is not simple and reduced. Both are semisimple; only the second is reduced, and reducedness removes the defect.

## Summary

The reduced biquaternion algebra is $\mathbb{C}\oplus\mathbb{C}$, with element $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+} +Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$. The eigenvalue problem is the pair of coordinates: $\sigma(\breve Q)=\{Q_{\mathrm{id},+},Q_{\mathrm{id},-}\}$, because $\breve Q-\lambda1$ is invertible exactly when both $Q_{\mathrm{id},+}-\lambda$ and $Q_{\mathrm{id},-}-\lambda$ are nonzero. The characteristic polynomial is $(X-Q_{\mathrm{id},+})(X-Q_{\mathrm{id},-})$, of discriminant $4Q_\mathrm{vect}^2$; the minimal polynomial is its squarefree part, $(X-Q_{\mathrm{id},+})(X-Q_{\mathrm{id},-})$ when $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$ and $X-Q_{\mathrm{id},+}$ when $Q_{\mathrm{id},+}=Q_{\mathrm{id},-}$. In both cases it is squarefree, so every element is semisimple and there are no defective elements.

The criterion is $Q_{\mathrm{id},+}\neq Q_{\mathrm{id},-}$, equivalently $Q_\mathrm{vect}\neq0$, equivalently a non-scalar element. Then the eigenspaces are the idempotent lines $\mathbb{C}\Pi_{\mathrm{id},+}$ and $\mathbb{C}\Pi_{\mathrm{id},-}$, each of complex dimension one, and the spectral decomposition is $\breve Q=Q_{\mathrm{id},+}\Pi_{\mathrm{id},+} +Q_{\mathrm{id},-}\Pi_{\mathrm{id},-}$, unique because $\Pi_{\mathrm{id},\pm}$ are the only nontrivial idempotents. The spectrally degenerate set is the scalar line $\mathbb{C}\cdot1=\{Q_\mathrm{vect}=0\}=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\}$; on it the spectrum is $\{Q_\mathrm{sc}\}$, the minimal polynomial is linear, the eigenspace is the whole algebra, and the spectral decomposition is $Q_\mathrm{sc}1$.

The biquaternion algebra $M_2(\mathbb{C})$ has a genuine defective cone at $B^{2}=0$ away from the scalar line; the reduced algebra $\mathbb{C}\times\mathbb{C}$ has no nonzero nilpotent, so a repeated eigenvalue forces a scalar, and a scalar is semisimple. The product structure removes the defect. The two conditions and their four combinations are the subjects of the two companion articles.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$ | the reduced biquaternion algebra |
| $\breve Q=Q_\mathrm{sc}+i\vec u_{\mathrm r}Q_\mathrm{vect}$ | a general element |
| $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ | the two complementary idempotents |
| $Q_{\mathrm{id},\pm}=Q_\mathrm{sc}\pm Q_\mathrm{vect}$ | the idempotent coordinates |
| $\sigma(\breve Q)=\{Q_{\mathrm{id},+},Q_{\mathrm{id},-}\}$ | the spectrum |
| $p_{\breve Q}(X)=(X-Q_{\mathrm{id},+})(X-Q_{\mathrm{id},-})$ | the characteristic polynomial |
| $m_{\breve Q}(X)$ | the minimal polynomial, the squarefree part of $p_{\breve Q}$ |
| $\Delta=(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})^{2}=4Q_\mathrm{vect}^{2}$ | the discriminant |
| $E_\lambda=\{v:\breve Qv=\lambda v\}$ | the eigenspace |
| $\mathbb{C}\cdot1=\{Q_\mathrm{vect}=0\}=\{Q_{\mathrm{id},+}=Q_{\mathrm{id},-}\}$ | the scalar line |
| $Q_{\mathrm{id},+}Q_{\mathrm{id},-}=Q_\mathrm{sc}^{2}-Q_\mathrm{vect}^{2}$ | the reduced norm |
| $\mathcal{S}=\{B^{2}=0\}$ | the biquaternion spectral-degenerate cone |

## Further Reading

- [Relations between the Reduced Norm and Spectral Regularity and Degeneracy](relations-between-the-reduced-norm-and-spectral-regularity-and-degeneracy.html), for the comparison of $Q_{\mathrm{id},+}Q_{\mathrm{id},-}$ with $(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})^{2}$, the independence of the conditions and the chain of invariants.
- [The four strata of the Reduced Biquaternion Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html), for the four nonempty sectors, their dimensions and their closures.
- [Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion](eigenvalue-decomposition-and-eigenbasis-of-a-reduced-biquaternion.html), for the eigenprojections, the Peirce decomposition and the eigenbasis.
- [$M_2(\mathbb{C})$ Reduced Representation](m2c-reduced-representation.html), for the $2\times2$ and $4\times4$ readings of the same decomposition.
- [Worked Examples of Eigenbasis of a Reduced Biquaternion](worked-examples-of-eigenbasis-of-a-reduced-biquaternion.html), for the computed cases.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the unit criterion.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the two punctured idempotent lines.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the defective cone and the Jordan type $(2,2)$.
- [Nilpotent Elements and the Jordan–Chevalley Decomposition](nilpotent-elements-and-the-jordan-chevalley-decomposition.html), for the semisimple and nilpotent parts.
