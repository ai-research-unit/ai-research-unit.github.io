# __The Multiplication Operators of the Algebra of the Reduced Biquaternions__

## Introduction

The operator framework of the reduced category is fixed in *Introduction to the Operators of the Reduced Biquaternion Algebra*: an element $\breve Q$ of $\mathbb{B}_{\mathrm{red}}$ produces the multiplication operator $L_{\breve Q}:\breve X\mapsto\breve Q\breve X$, the left and the right multiplication coincide, the family $\mathcal{T}=\{L_{\breve Q}\}$ is a two-dimensional commutative subalgebra of $\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})=M_{2}(\mathbb{C})$, and it is the whole of the two-sided operator family. This article reads the operators themselves, one by one: their kernels, their images, their spectra, the semigroup they form, the rank ladder, the norm, the numerical range, the adjoint, their restriction to the four strata, and the realification.

**The question of the article.** An element $\breve Q$ acts on $\breve X$ by multiplication. What does the operator $L_{\breve Q}$ know, and what does it not know? The answer is read in the idempotent frame: $L_{\breve Q}$ is the diagonal operator with the two eigenvalues $Q_{+}$ and $Q_{-}$, so the operator is decided by the pair $(Q_{+},Q_{-})$ and by nothing else, and every invariant below is a reading of that pair.

**The results.**
1. $\breve Q\mapsto L_{\breve Q}$ is a unital algebra isomorphism onto $\mathcal{T}$; in the idempotent frame $L_{\breve Q}=\operatorname{diag}(Q_{+},Q_{-})$, and in the basis $e_{1},e_{2}$ its matrix is $\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$.
2. The kernel is the annihilator, $\ker L_{\breve Q}=\operatorname{Ann}(\breve Q)$: $\{0\}$ for an invertible, the **other** idempotent line for a nonzero zero divisor, the whole algebra at $0$; the image is the principal ideal $\breve Q\mathbb{B}_{\mathrm{red}}$.
3. The spectrum is $\{Q_{+},Q_{-}\}$ as a set, the spectral radius and the operator norm are $\max(|Q_{+}|,|Q_{-}|)$, the singular values are $|Q_{+}|,|Q_{-}|$, and the operator is normal.
4. $L_{\breve Q}L_{\breve P}=L_{\breve Q\breve P}$; the family is a commutative monoid whose group of units is the pair of invertible elements of the algebra and whose only nilpotent is $0$; the idempotent operators are the four $L_{0},L_{1},L_{\Pi_{\mathrm{id},++}},L_{\Pi_{\mathrm{id},--}}$.
5. The rank takes the values $2,1,0$: two eigenvalues nonzero, exactly one, none; the rank-$1$ locus is the two punctured idempotent lines and the rank-$0$ locus is the origin.
6. The adjoint for the definite form is $L_{\bar Q}$ and the adjoint for the plain sesquilinear form is $L_{\breve Q^{*}}$; every operator is normal, and the adjoint operation on the family is the bar (or the star, according to the form).
7. The numerical range of $L_{\breve Q}$ for the definite form is the closed segment $[Q_{+},Q_{-}]$ in $\mathbb{C}$; it is a point exactly on the scalar stratum.
8. On the four strata the reading is sharp: rank $2$ and spectrum two points on $\Sigma_{11}$; rank $1$, kernel a line and image a line on $\Sigma_{01}$; a scalar multiple of the identity on $\Sigma_{10}$; the zero operator on $\Sigma_{00}$.
9. The realification is a four-by-four real matrix, the realification of $\mathsf M(\breve Q)$, with eigenvalues $Q_{+},\bar Q_{+},Q_{-},\bar Q_{-}$, determinant $|\langle\breve Q\rangle_{\mathrm{ts}}|^{2}$ and trace $4q_t$.

**The boundaries.** The framework — the envelope, the two-sided operator, the Kronecker display, the coefficient matrix and the length — is *Introduction to the Operators of the Reduced Biquaternion Algebra*, and it is not repeated. The annihilators are also read as sets in *Annihilators of the Algebra of the Reduced Biquaternions*; the zeros of the reduced norm and the unit criterion are *Norm and Invertibility in the Algebra of the Reduced Biquaternions* and *Zero Divisors of the Algebra of the Reduced Biquaternions*; the strata are *The Four Strata of the Reduced Biquaternion Algebra*; the forms and the adjoint identity $(L_{\breve Q})^{H}=L_{\breve Q^{*}}$ are *The Forms of the Algebra of the Reduced Biquaternions*; the four products are *The Four Products, Their Forms and Their Algebraic Norms*; the involutions are *The Two Involutions and the Group of Involutions*. The article is pure algebra.

**Notation.** The element is $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ with $Q_t,Q_r\in\mathbb{C}$, $i^{2}=-1$, $\vec u_{\mathrm r}^{2}=-1$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$; $\Pi_{\mathrm{id},++}=\frac12(1+i\vec u_{\mathrm r})$, $\Pi_{\mathrm{id},--}=\frac12(1-i\vec u_{\mathrm r})$, $Q_\pm=Q_t\mp iQ_r$ and $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$. The basis of the algebra over $\mathbb{C}$ is $e_{1}=1$, $e_{2}=\vec u_{\mathrm r}$; the ambient is $\mathrm{End}_{\mathbb{C}}(\mathbb{B}_{\mathrm{red}})\cong M_{2}(\mathbb{C})$ in that basis. The forms $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ and $\langle\cdot,\cdot\rangle_{*}$ are those of *The Four Products, Their Forms and Their Algebraic Norms*; the first is the definite form, of Gram matrix the identity in the basis $e_{1},e_{2}$, with $\langle\breve X,\breve X\rangle_{\mathrm{ts}*}=|\breve X_t|^{2}+|\breve X_r|^{2}$.

## The Representation

**Proposition (the isomorphism).** The map $\breve Q\mapsto L_{\breve Q}$ is a unital $\mathbb{C}$-algebra isomorphism of $\mathbb{B}_{\mathrm{red}}$ onto the family $\mathcal{T}$, and it is injective because $L_{\breve Q}(1)=\breve Q$.

**Proposition (the two displays).** In the idempotent frame $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$,
$$
L_{\breve Q}=\operatorname{diag}(Q_{+},Q_{-}),
$$
and in the basis $e_{1},e_{2}$ the matrix is $\mathsf M(\breve Q)=\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$. Both displays are the same operator; the first is the spectral one and the second the coordinate one.

*Proof.* $L_{\breve Q}\Pi_{\mathrm{id},++}=(Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--})\Pi_{\mathrm{id},++}=Q_+\Pi_{\mathrm{id},++}$ and $L_{\breve Q}\Pi_{\mathrm{id},--}=Q_-\Pi_{\mathrm{id},--}$, so the operator is diagonal in the frame of the two idempotents with the eigenvalues $Q_+,Q_-$. In the basis $e_{1},e_{2}$ the columns are $L_{\breve Q}(e_{1})=\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ and $L_{\breve Q}(e_{2})=Q_t\vec u_{\mathrm r}-Q_r$, giving $\mathsf M(\breve Q)$.

**Proposition (the algebra of the family).** The family $\mathcal{T}=\mathbb{C}\{\mathrm I_{2},\Omega\}$ is a maximal commutative unital subalgebra of $M_{2}(\mathbb{C})$; its commutant is itself; and its centre is itself.

*Proof.* $\mathcal{T}$ is two-dimensional, commutative and contains $\mathrm I_{2}$, hence is contained in its commutant. A matrix $A=\begin{pmatrix}a&b\\ c&d\end{pmatrix}$ commuting with $\Omega=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}$ satisfies $A\Omega=\begin{pmatrix}b&-a\\ d&-c\end{pmatrix}$ and $\Omega A=\begin{pmatrix}-c&-d\\ a&b\end{pmatrix}$, so $b=-c$ and $d=a$: the commutant is $\{\begin{pmatrix}a&b\\-b&a\end{pmatrix}:a,b\in\mathbb{C}\}=\mathcal{T}$. A maximal commutative subalgebra is its own commutant, and a commutative algebra is its own centre.

**Remark (the two involutions of the family).** The transpose of $\mathsf M(\breve Q)$ is $\mathsf M(\breve Q_{\mathrm{ts}})$ and the conjugate transpose is $\mathsf M(\bar{\breve Q})$, so the three involutions of the ambient of the family — matrix transpose, entrywise conjugation and their composite — act on $\mathcal{T}$ as the tessarine sign, the coefficient conjugation and the star read on the element.

## The Kernel and the Image

**Theorem (the kernel is the annihilator).** For every $\breve Q$,
$$
\ker L_{\breve Q}=\operatorname{Ann}(\breve Q)=\{\breve X:\breve Q\breve X=0\},
$$
and the kernel is
$$
\begin{cases}
\{0\} & Q_+Q_-\neq0,\\
\mathbb{C}\Pi_{\mathrm{id},--} & Q_+=0,\ Q_-\neq0,\\
\mathbb{C}\Pi_{\mathrm{id},++} & Q_-=0,\ Q_+\neq0,\\
\mathbb{B}_{\mathrm{red}} & Q_+=Q_-=0 .
\end{cases}
$$

*Proof.* $\ker L_{\breve Q}=\operatorname{Ann}(\breve Q)$ is the definition of the annihilator. An element $\breve X=X_+\Pi_{\mathrm{id},++}+X_-\Pi_{\mathrm{id},--}$ is killed by $\breve Q$ exactly when $Q_+X_+=0$ and $Q_-X_-=0$, because $L_{\breve Q}$ is diagonal in the frame: the kernel is the span of the idempotent lines whose eigenvalue vanishes, that is $\{0\}$ when both eigenvalues are nonzero, the line of the idempotent with the vanishing eigenvalue when exactly one vanishes, and the whole algebra when both do. The kernel is therefore an ideal, a complex line of real dimension two in the middle two cases; these are the annihilators read as sets in *Annihilators of the Algebra of the Reduced Biquaternions*.

**Theorem (the image is the ideal).** For every $\breve Q$,
$$
\operatorname{im}L_{\breve Q}=\breve Q\mathbb{B}_{\mathrm{red}}=\Pi_{\mathrm{id},++}\mathbb{C}\oplus\Pi_{\mathrm{id},--}\mathbb{C}\ \text{restricted to the nonvanishing slots},
$$
precisely: $\mathbb{B}_{\mathrm{red}}$ when $Q_+Q_-\neq0$; the idempotent line $\mathbb{C}\Pi_{\mathrm{id},++}$ when $Q_+\neq0$, $Q_-=0$; the line $\mathbb{C}\Pi_{\mathrm{id},--}$ when $Q_-\neq0$, $Q_+=0$; and $\{0\}$ at $\breve Q=0$.

*Proof.* $\operatorname{im}L_{\breve Q}=\breve Q\mathbb{B}_{\mathrm{red}}$ is the principal ideal generated by $\breve Q$; in the frame its coordinates are $Q_+X_+$ and $Q_-X_-$, so the image is the span of the idempotent lines on which the eigenvalue does not vanish. The four ideals of the algebra are $\{0\}$, the two lines and the algebra, and the map $\breve Q\mapsto\operatorname{im}L_{\breve Q}$ takes the values accordingly.

**Corollary (the ideals are visited once each).** The set of images of the multiplication operators is the set of the four ideals of $\mathbb{B}_{\mathrm{red}}$: $\{0\}$, the two maximal ideals $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$, and the algebra. The invertible elements give the algebra, the zero divisors of the two punctured lines give the *opposite* line, and $0$ gives $\{0\}$.

**Theorem (the rank-nullity reading).** For every $\breve Q$, $\operatorname{rank}L_{\breve Q}+\dim_{\mathbb{C}}\ker L_{\breve Q}=2$, and $\operatorname{rank}L_{\breve Q}$ is the number of nonvanishing eigenvalues $Q_+,Q_-$.

*Proof.* Rank-nullity for a linear map of a two-dimensional space; the kernel is the span of the idempotent lines with vanishing eigenvalue by the theorem above.

## The Spectrum

**Theorem (the spectrum).** The spectrum of $L_{\breve Q}$ as an operator of the two-dimensional complex space is
$$
\sigma(L_{\breve Q})=\{Q_{+},Q_{-}\},
$$
the set being a singleton when $Q_+=Q_-$; the spectral radius is $\rho(L_{\breve Q})=\max(|Q_{+}|,|Q_{-}|)$; and the resolvent at $\lambda\notin\{Q_+,Q_-\}$ is
$$
(L_{\breve Q}-\lambda\mathrm I)^{-1}=\operatorname{diag}\bigl((Q_+-\lambda)^{-1},(Q_--\lambda)^{-1}\bigr).
$$

*Proof.* In the idempotent frame the operator is $\operatorname{diag}(Q_+,Q_-)$, so $\lambda\mathrm I-L_{\breve Q}$ is invertible exactly when $Q_+-\lambda$ and $Q_--\lambda$ are both nonzero, with the display for the inverse; the spectral radius is the largest modulus of an eigenvalue.

**Theorem (the minimal polynomial).** The operator $L_{\breve Q}$ satisfies
$$
(L_{\breve Q}-Q_+\mathrm I)(L_{\breve Q}-Q_-\mathrm I)=0,
$$
which is the minimal polynomial when $Q_+\neq Q_-$; when $Q_+=Q_-=\lambda$ the minimal polynomial is $L_{\breve Q}-\lambda\mathrm I$ and the operator is the scalar multiple $\lambda\mathrm I$.

*Proof.* In the frame the operator is diagonal, so the product of the two diagonal matrices with entries $Q_\pm-Q_\pm$ vanishes in both slots; the minimal polynomial has the distinct eigenvalues as its roots and, a diagonal matrix with two distinct eigenvalues having no smaller annihilating polynomial, is the displayed quadratic; for $Q_+=Q_-$ the first diagonal entry of $L_{\breve Q}-\lambda\mathrm I$ is zero in both slots.

**Corollary (the operator is semisimple and diagonalisable in a fixed frame).** Every $L_{\breve Q}$ is diagonalisable, its eigenbasis is the idempotent frame and is independent of $\breve Q$; the only non-diagonalisable operator of the family is none, and the only operator of the family with a repeated eigenvalue is a scalar multiple of the identity.

*Proof.* The frame $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ is an eigenbasis for every $L_{\breve Q}$; the eigenvalues are equal exactly when $Q_+=Q_-$, that is on $\Sigma_{10}$.

## The Semigroup

**Theorem (the multiplication of operators).** For all $\breve Q,\breve P$,
$$
L_{\breve Q}L_{\breve P}=L_{\breve Q\breve P},\qquad L_{\breve Q}+L_{\breve P}=L_{\breve Q+\breve P},\qquad L_{1}=\mathrm I,$$
so $\mathcal{T}$ is a commutative unital subalgebra of the ambient, and the family of multiplication operators is a commutative monoid under composition isomorphic to the multiplicative monoid of the algebra.

*Proof.* $L_{\breve Q}L_{\breve P}(\breve X)=\breve Q(\breve P\breve X)=(\breve Q\breve P)\breve X$ by associativity; the sum is the distributivity; $L_{1}=\mathrm I$; and the isomorphism is the representation theorem.

**Proposition (the group of units).** The invertible elements of the monoid are the operators $L_{\breve Q}$ with $Q_+Q_-\neq0$, with inverse $L_{\breve Q^{-1}}$; the group of units is the group of invertible elements of the algebra, of complex dimension two and of two connected components $\{Q_+\neq0\}$ and $\{Q_-\neq0\}$ as a subset of $\mathbb{C}^{2}$.

*Proof.* $L_{\breve Q}$ is invertible if and only if $L_{\breve Q}L_{\breve P}=\mathrm I$ for some $\breve P$, that is $\breve Q\breve P=1$, that is $Q_+P_+=1$ and $Q_-P_-=1$, that is $Q_+Q_-\neq0$ with $P_\pm=Q_\pm^{-1}$; the invertible locus $\{Q_+\neq0\}\cup\{Q_-\neq0\}$ in the eigenvalues is the union of two disjoint copies of $\mathbb{C}^{\times}$.

**Proposition (no nilpotent but zero, and the idempotent operators).** $L_{\breve Q}^{k}=0$ for some $k\ge1$ if and only if $\breve Q=0$. The idempotent operators of the family are exactly the four
$$
L_{0}=0,\qquad L_{1}=\mathrm I,\qquad L_{\Pi_{\mathrm{id},++}}=\operatorname{diag}(1,0),\qquad L_{\Pi_{\mathrm{id},--}}=\operatorname{diag}(0,1),
$$
with $L_{\Pi_{\mathrm{id},++}}+L_{\Pi_{\mathrm{id},--}}=\mathrm I$ and $L_{\Pi_{\mathrm{id},++}}L_{\Pi_{\mathrm{id},--}}=0$.

*Proof.* In the frame $L_{\breve Q}^{k}=\operatorname{diag}(Q_+^{k},Q_-^{k})$, which vanishes exactly when $Q_+=Q_-=0$; $L_{\breve Q}^{2}=L_{\breve Q}$ is $Q_\pm^{2}=Q_\pm$, that is $Q_\pm\in\{0,1\}$, giving the four pairs $(0,0)$, $(1,1)$, $(1,0)$, $(0,1)$ and the four displayed operators.

**Remark (the semigroup of the rank ladder).** The four operators of the preceding proposition are the four values of the rank ladder in the frame: $0$ has rank $0$, the two idempotent projections have rank $1$ and the identity has rank $2$. Every operator of the family is a complex combination of two commuting projections, and the semigroup is the coordinatewise semigroup of the pairs $(Q_+,Q_-)$.

## The Rank Ladder

**Theorem (the rank takes three values).** For every $\breve Q$,
$$
\operatorname{rank}L_{\breve Q}\in\{0,1,2\},
$$
with $\operatorname{rank}L_{\breve Q}=2$ on $Q_+Q_-\neq0$, $\operatorname{rank}L_{\breve Q}=1$ on the two punctured idempotent lines $\mathbb{C}^{\times}\Pi_{\mathrm{id},++}\cup\mathbb{C}^{\times}\Pi_{\mathrm{id},--}$, and $\operatorname{rank}L_{\breve Q}=0$ at $\breve Q=0$.

*Proof.* The rank is the number of nonvanishing eigenvalues by the rank-nullity reading; $Q_+Q_-\neq0$ is both nonzero, the punctured lines are exactly one nonzero, $Q_\pm=0$ is none.

**Corollary (the rank-one operators are the projections on the lines).** The rank-one operators of the family are the $L_{\lambda\Pi_{\mathrm{id},++}}$ and $L_{\lambda\Pi_{\mathrm{id},--}}$ with $\lambda\neq0$, each of them $\lambda$ times a projection onto one idempotent line, and their images are the two lines.

**The rank of the two-sided operators.** The elementary two-sided operator of a pair $(\breve Q,\breve P)$ is $L_{\breve Q\breve P}$: its rank is $2$ when $Q_+P_+$ and $Q_-P_-$ are both nonzero, that is when the two parameters have both eigenvalues nonzero or both eigenvalues zero in matched slots, and is read from the product alone; the Kronecker display of the pair has rank the product of the two ranks, in $\{0,1,2,4\}$, as in *Introduction to the Operators of the Reduced Biquaternion Algebra*.

## The Norm and the Numerical Range

The definite form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is Hermitian and positive definite and its square root is the Euclidean norm of $\mathbb{B}_{\mathrm{red}}$ as a complex two-dimensional space; it is the norm taken below.

**Theorem (the operator norm and the singular values).** For every $\breve Q$,
$$
\|L_{\breve Q}\|_{\mathrm{op}}=\max(|Q_{+}|,|Q_{-}|),\qquad
\|L_{\breve Q}\|_{\mathrm{HS}}=\sqrt{|Q_{+}|^{2}+|Q_{-}|^{2}},
$$
and the singular values of $L_{\breve Q}$ are $|Q_{+}|$ and $|Q_{-}|$.

*Proof.* In the orthonormalised frame $\sqrt2\Pi_{\mathrm{id},++},\sqrt2\Pi_{\mathrm{id},--}$ the operator is $\operatorname{diag}(Q_+,Q_-)$; the singular values are the moduli of the diagonal entries of a diagonal operator in an orthonormal basis, the operator norm is the largest of them and the Hilbert–Schmidt norm is their Euclidean length. The frame is orthogonal, $\langle\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\rangle_{\mathrm{ts}*}=\frac14-\frac14=0$, with the two norms equal to $1/\sqrt2$.

**Corollary (the operator norm is the spectral radius).** $\|L_{\breve Q}\|_{\mathrm{op}}=\rho(L_{\breve Q})$, and the operator is normal; the operator norm is multiplicative, $\|L_{\breve Q}L_{\breve P}\|_{\mathrm{op}}=\|L_{\breve Q}\|_{\mathrm{op}}\|L_{\breve P}\|_{\mathrm{op}}$.

*Proof.* A normal operator has operator norm equal to its spectral radius; the spectral radius is $\max(|Q_\pm|)$ and $\max(|Q_+P_+|,|Q_-P_-|)=\max(|Q_+|,|Q_-|)\max(|P_+|,|P_-|)$ because the eigenvalues of the product are the products of the eigenvalues in each slot.

**Theorem (the numerical range is the segment).** For the definite form, the numerical range of $L_{\breve Q}$,
$$
W(L_{\breve Q})=\left\{\frac{\langle L_{\breve Q}\breve X,\breve X\rangle_{\mathrm{ts}*}}{\langle\breve X,\breve X\rangle_{\mathrm{ts}*}}:\breve X\neq0\right\},
$$
is the closed segment joining $Q_{+}$ and $Q_{-}$,
$$
W(L_{\breve Q})=\{\alpha Q_{+}+(1-\alpha)Q_{-}:0\le\alpha\le1\},
$$
a point exactly when $Q_+=Q_-$.

*Proof.* Write $\breve X=c_+\Pi_{\mathrm{id},++}+c_-\Pi_{\mathrm{id},--}$; then $\langle\breve X,\breve X\rangle_{\mathrm{ts}*}=\frac12(|c_+|^2+|c_-|^2)$ and $\langle L_{\breve Q}\breve X,\breve X\rangle_{\mathrm{ts}*}=\frac12(Q_+|c_+|^2+Q_-|c_-|^2)$, so the quotient is the weighted average of $Q_+$ and $Q_-$ with weights $\alpha=|c_+|^2/(|c_+|^2+|c_-|^2)\in[0,1]$; every $\alpha$ is attained, and the segment is closed. It is a point exactly when $Q_+=Q_-$, the scalar stratum.

**Remark (the segment and the frame).** The numerical range is the convex hull of the spectrum, as it is for a normal operator of dimension two; here it degenerates to a segment because the two eigenvalues are at most two points. On $\Sigma_{10}$ the segment is a point, on $\Sigma_{11}$ a genuine segment of length $|Q_+-Q_-|=2|Q_r|$, on $\Sigma_{01}$ the segment joins $0$ to the nonzero eigenvalue, and on $\Sigma_{00}$ it is the origin.

## The Adjoint

**Theorem (the adjoint in the definite form).** For the definite form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ the adjoint of $L_{\breve Q}$ is
$$
\bigl(L_{\breve Q}\bigr)^{\dagger}=L_{\bar Q},
$$
with $\bar Q=\bar Q_t-\bar Q_r\vec u_{\mathrm r}$; for the plain sesquilinear form $\langle\cdot,\cdot\rangle_{*}$ the adjoint is
$$
\bigl(L_{\breve Q}\bigr)^{H}=L_{\breve Q^{*}},
$$
with $Q^{*}=\bar Q_t+\bar Q_r\vec u_{\mathrm r}$. Both adjoint operations are involutions of $\mathcal{T}$, and $L_{\breve Q}$ is normal in every form: $\bigl(L_{\breve Q}\bigr)^{\dagger}L_{\breve Q}=L_{\bar Q\breve Q}=L_{\breve Q\bar Q}=L_{\breve Q}\bigl(L_{\breve Q}\bigr)^{\dagger}$.

*Proof.* The identity $\langle L_{\breve Q}\breve X,\breve Y\rangle_{\mathrm{ts}*}=\langle\breve X,L_{\bar Q}\breve Y\rangle_{\mathrm{ts}*}$ is computed on the coordinates: the left side is $Q_tX_t\bar Y_t-Q_rX_r\bar Y_t+Q_tX_r\bar Y_r+Q_rX_t\bar Y_r$ and the right side is $X_t(Q_t\bar Y_t+Q_r\bar Y_r)+X_r(Q_t\bar Y_r-Q_r\bar Y_t)$, which are equal; the equality for all $X,Y$ identifies the adjoint. The star case is the compatibility identity $\langle\breve Q\breve X,\breve Y\rangle_{*}=\langle\breve X,\breve Q^{*}\breve Y\rangle_{*}$ of *The Forms of the Algebra of the Reduced Biquaternions*. Since the algebra is commutative, the two products $\bar Q\breve Q$ and $\breve Q\bar Q$ coincide, so the operator commutes with its adjoint in both forms.

**Corollary (the Hermitian and the unitary operators of the family).** In the definite form $L_{\breve Q}$ is self-adjoint exactly when $Q_t\in\mathbb{R}$ and $Q_r\in i\mathbb{R}$, that is on the slice $\mathbb{R}\oplus i\mathbb{R}\vec u_{\mathrm r}$; in the plain sesquilinear form it is self-adjoint exactly when $Q_t,Q_r\in\mathbb{R}$, the real form $\mathbb{R}\oplus\mathbb{R}\vec u_{\mathrm r}$. In the definite form the unitary operators of the family are the $L_{\breve Q}$ with $\bar Q\breve Q=1$, that is
$$
\breve Q=\lambda\Pi_{\mathrm{id},++}+\mu\Pi_{\mathrm{id},--},\qquad |\lambda|=|\mu|=1 ,
$$
a torus $T^{2}$, the group of units of the family that preserve the definite form.

*Proof.* The fixed spaces are computed in *Introduction to the Operators of the Reduced Biquaternion Algebra* from the four involutions: $\bar Q=Q$ is $Q_t\in\mathbb{R}$, $Q_r\in i\mathbb{R}$ and $\breve Q^{*}=\breve Q$ is $Q_t,Q_r\in\mathbb{R}$. The unitary condition is $\bigl(L_{\breve Q}\bigr)^{\dagger}L_{\breve Q}=\mathrm I$, that is $L_{\bar Q\breve Q}=\mathrm I$, that is $\bar Q\breve Q=1$. The eigenvalues of $\bar Q$ are $\overline{Q_{+}}$ and $\overline{Q_{-}}$, so the eigenvalue conditions are $\bar Q_+Q_+=1$ and $\bar Q_-Q_-=1$, that is $|Q_+|=|Q_-|=1$; an element with these eigenvalues is $\lambda\Pi_{\mathrm{id},++}+\mu\Pi_{\mathrm{id},--}$ with $|\lambda|=|\mu|=1$, and conversely such an element satisfies $\bar Q\breve Q=1$. The torus is two real circles, the group of the two phases.

## The Restriction to the Four Strata

The four strata are $\Sigma_{11}=\{Q_+Q_-\neq0,\ Q_+\neq Q_-\}$, $\Sigma_{01}=\{Q_+Q_-=0,\ Q_+\neq Q_-\}$, $\Sigma_{10}=\{Q_+=Q_-=\lambda\neq0\}$ and $\Sigma_{00}=\{0\}$. The operator reads on each as follows.

| stratum | $\operatorname{rank}L_{\breve Q}$ | $\ker L_{\breve Q}$ | $\operatorname{im}L_{\breve Q}$ | $\sigma(L_{\breve Q})$ |
|---|---|---|---|---|
| $\Sigma_{11}$ | $2$ | $\{0\}$ | $\mathbb{B}_{\mathrm{red}}$ | $\{Q_+,Q_-\}$, two points |
| $\Sigma_{01}$ | $1$ | one idempotent line | the other idempotent line | $\{Q_\pm,0\}$ |
| $\Sigma_{10}$ | $2$ | $\{0\}$ | $\mathbb{B}_{\mathrm{red}}$ | $\{\lambda\}$ |
| $\Sigma_{00}$ | $0$ | $\mathbb{B}_{\mathrm{red}}$ | $\{0\}$ | $\{0\}$ |

**The reading of the table.** On the open dense stratum $\Sigma_{11}$ the operator is an invertible diagonal operator with two distinct eigenvalues; on $\Sigma_{01}$ it is a rank-one operator with one nonzero eigenvalue, a scaled projection onto the idempotent line it does not kill; on $\Sigma_{10}$ it is a scalar multiple of the identity and commutes with every operator of the ambient; on $\Sigma_{00}$ it is the zero operator, the only nilpotent of the family. The rank, the kernel, the image and the spectrum are constant on each stratum up to the value of the eigenvalues, so the stratum partition is the coarsest partition of the algebra on which the four invariants are of constant type.

*Proof.* The four rows are the four cases of the kernel and the image theorems and of the spectrum theorem. On $\Sigma_{10}$ the element is $\lambda\cdot1$ with $\lambda\neq0$ since $Q_+=Q_-=\lambda$ and $Q=\lambda\Pi_{++}+\lambda\Pi_{--}=\lambda\cdot1$; the operator is $\lambda\mathrm I_{2}$. On $\Sigma_{01}$ exactly one eigenvalue vanishes and the element is a nonzero multiple of the idempotent of the surviving line; the kernel is the other line and the image the surviving one. On $\Sigma_{00}$ the element is $0$ and the operator is $0$.

## The Realification

**Definition (the realification).** The algebra $\mathbb{B}_{\mathrm{red}}$ is a four-dimensional real space with basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$; the **realification** $L_{\breve Q}^{\mathbb{R}}$ is $L_{\breve Q}$ read as a real-linear operator of that real space. Its real matrix in that basis is
$$
\mathsf M_{\mathbb{R}}(\breve Q)=\begin{pmatrix}q_t&-q_t'&-q_r&q_r'\\ q_t'&q_t&-q_r'&-q_r\\ q_r&-q_r'&q_t&-q_t'\\ q_r'&q_r&q_t'&q_t\end{pmatrix},\qquad Q_t=q_t+iq_t',\quad Q_r=q_r+iq_r' ,
$$
equivalently the realification $\begin{pmatrix}A&-B\\ B&A\end{pmatrix}$ of the complex matrix $\mathsf M(\breve Q)=\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$ with $A=\begin{pmatrix}q_t&-q_t'\\ q_t'&q_t\end{pmatrix}$ and $B=\begin{pmatrix}q_r&-q_r'\\ q_r'&q_r\end{pmatrix}$.

*Proof.* The four columns are the coordinates of $L_{\breve Q}$ on the four real basis elements: $L_{\breve Q}(1)=Q_t+Q_r\vec u_{\mathrm r}$ gives $(q_t,q_t',q_r,q_r')$; $L_{\breve Q}(i)=Q_t i+Q_r(i\vec u_{\mathrm r})$ gives $(-q_t',q_t,-q_r',q_r)$; $L_{\breve Q}(\vec u_{\mathrm r})=-Q_r+Q_t\vec u_{\mathrm r}$ gives $(-q_r,-q_r',q_t,q_t')$; $L_{\breve Q}(i\vec u_{\mathrm r})=-iQ_r+iQ_t\vec u_{\mathrm r}$ gives $(q_r',-q_r,-q_t',q_t)$. The block display is the realification of $\mathsf M(\breve Q)$, since the realification of a complex matrix replaces each entry $a+ib$ by $\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$ and this matrix is the realification of $\begin{pmatrix}A&-B\\ B&A\end{pmatrix}$ with $A,B$ the realifications of $Q_t$ and $Q_r$.

**Theorem (the spectrum, the determinant and the trace of the realification).** The eigenvalues of $L_{\breve Q}^{\mathbb{R}}$, with multiplicities, are
$$
Q_{+},\ \bar Q_{+},\ Q_{-},\ \bar Q_{-};
$$
its determinant is $|\langle\breve Q\rangle_{\mathrm{ts}}|^{2}=|Q_+Q_-|^{2}$; its trace is $4q_t=2\operatorname{Re}(Q_++Q_-)$; and its singular values are $|Q_{+}|,|Q_{+}|,|Q_{-}|,|Q_{-}|$.

*Proof.* The realification of a complex operator is, after the change of basis of the real space that sends $i$ to the complex structure $J$, the direct sum of the operator and its conjugate on the complexified space: the eigenvalues of the realification are the eigenvalues of the operator together with their conjugates, that is $Q_+,\bar Q_+,Q_-,\bar Q_-$. The determinant of the realification is $|\det_{\mathbb{C}}L_{\breve Q}|^{2}=|Q_+Q_-|^{2}$, the trace is $2\operatorname{Re}(Q_++Q_-)$, and the singular values of the realification are $\sigma,\sigma$ for each singular value $\sigma$ of the complex operator, so they are $|Q_+|$ twice and $|Q_-|$ twice.

**Proposition (the realification and the conjugate display).** The realification $\mathsf M_{\mathbb{R}}(\breve Q)$ is similar over $\mathbb{C}$ to the direct sum $\operatorname{diag}(\mathsf M(\breve Q),\mathsf M(\breve Q^{*}))$, and $\mathsf M(\breve Q^{*})=\overline{\mathsf M(\breve Q)}$.

*Proof.* For a complex matrix $A$ the realification $\begin{pmatrix}\operatorname{Re}A&-\operatorname{Im}A\\ \operatorname{Im}A&\operatorname{Re}A\end{pmatrix}$ is carried by the column change of basis $\begin{pmatrix}\mathrm I&\mathrm I\\ -i\mathrm I&i\mathrm I\end{pmatrix}$ to $\operatorname{diag}(A,\bar A)$: on the first block-column the change sends $(v,-iv)$ to $(Av,-i\bar A v)$, and the matrix is its own inverse up to the factor two. With $A=\mathsf M(\breve Q)$, $\bar A=\overline{\mathsf M(\breve Q)}=\begin{pmatrix}\bar Q_t&-\bar Q_r\\ \bar Q_r&\bar Q_t\end{pmatrix}=\mathsf M(\bar{\breve Q})^{\mathsf T}=\mathsf M((\bar{\breve Q})_{\mathrm{ts}})=\mathsf M(\breve Q^{*})$, using the transpose rule $\mathsf M(A)^{\mathsf T}=\mathsf M(A_{\mathrm{ts}})$ and $(\bar{\breve Q})_{\mathrm{ts}}=\breve Q^{*}$.

## Summary

1. $\breve Q\mapsto L_{\breve Q}$ is a unital $\mathbb{C}$-algebra isomorphism of $\mathbb{B}_{\mathrm{red}}$ onto the two-dimensional family $\mathcal{T}$, which is a maximal commutative subalgebra of $M_{2}(\mathbb{C})$ equal to its commutant; in the idempotent frame $L_{\breve Q}=\operatorname{diag}(Q_+,Q_-)$ and in the basis $e_{1},e_{2}$ the matrix is $\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$.
2. The kernel is the annihilator: $\{0\}$ for $Q_+Q_-\neq0$, the other idempotent line for a nonzero zero divisor, the algebra at $0$; the image is the principal ideal $\breve Q\mathbb{B}_{\mathrm{red}}$, and the set of images is the set of the four ideals of the algebra.
3. The rank-nullity reading gives $\operatorname{rank}L_{\breve Q}=2,1,0$ according as both, exactly one or neither of $Q_+,Q_-$ is nonzero.
4. The spectrum is $\{Q_+,Q_-\}$; the resolvent is diagonal, the spectral radius $\max(|Q_+|,|Q_-|)$, and the minimal polynomial is $(X-Q_+)(X-Q_-)$ when $Q_+\neq Q_-$ and $X-Q_+$ otherwise; every operator is semisimple and the frame is a common eigenbasis.
5. $L_{\breve Q}L_{\breve P}=L_{\breve Q\breve P}$; the group of units is the invertible locus $Q_+Q_-\neq0$; no nilpotent but $0$; the four idempotent operators are the zero, the identity and the two projections on the idempotent lines.
6. The operator norm is $\max(|Q_+|,|Q_-|)$, equal to the spectral radius; the Hilbert–Schmidt norm is $\sqrt{|Q_+|^2+|Q_-|^2}$; the singular values are $|Q_+|,|Q_-|$.
7. The numerical range for the definite form is the segment $[Q_+,Q_-]$; it is a point exactly on $\Sigma_{10}$.
8. The adjoints are $L_{\bar Q}$ for $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ and $L_{\breve Q^{*}}$ for $\langle\cdot,\cdot\rangle_{*}$; every operator is normal; the Hermitian ones are the slice $\mathbb{R}\oplus i\mathbb{R}\vec u_{\mathrm r}$ in the definite form and the real form in the plain sesquilinear form.
9. On the four strata the invariants are constant in type: rank $2$ and two distinct eigenvalues on $\Sigma_{11}$; rank $1$, kernel a line, image a line on $\Sigma_{01}$; a scalar multiple of the identity on $\Sigma_{10}$; the zero operator on $\Sigma_{00}$.
10. The realification is the realification of $\mathsf M(\breve Q)$, with eigenvalues $Q_+,\bar Q_+,Q_-,\bar Q_-$, determinant $|\langle\breve Q\rangle_{\mathrm{ts}}|^{2}$, trace $4q_t$ and singular values $|Q_+|,|Q_+|,|Q_-|,|Q_-|$.

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\mathbb{B}_{\mathrm{red}}$ | the algebra $\mathbb{C}\oplus\mathbb{C}$ | *Reduced Biquaternion Space* |
| $L_{\breve Q}$ | the multiplication operator $\breve X\mapsto\breve Q\breve X$ | this article |
| $\mathcal{T}$ | the family $\{L_{\breve Q}\}=\mathbb{C}\{\mathrm I_{2},\Omega\}$ | *Introduction to the Operators of the Reduced Biquaternion Algebra* |
| $\mathsf M(\breve Q)$ | the matrix $\begin{pmatrix}Q_t&-Q_r\\ Q_r&Q_t\end{pmatrix}$ in the basis $e_{1},e_{2}$ | this article |
| $\operatorname{Ann}(\breve Q)$ | the annihilator, equal to $\ker L_{\breve Q}$ | *Annihilators of the Algebra of the Reduced Biquaternions* |
| $\sigma(L_{\breve Q})$ | the spectrum $\{Q_+,Q_-\}$ | this article |
| $\|L_{\breve Q}\|_{\mathrm{op}}$ | $\max(|Q_+|,|Q_-|)$ | this article |
| $W(L_{\breve Q})$ | the numerical range, the segment $[Q_+,Q_-]$ | this article |
| $\bar Q,\breve Q^{*}$ | the bar and the star, the two adjoint involutions of the family | *The Two Involutions and the Group of Involutions* |
| $\Sigma_{11},\Sigma_{01},\Sigma_{10},\Sigma_{00}$ | the four strata | *The Four Strata of the Reduced Biquaternion Algebra* |
| $\mathsf M_{\mathbb{R}}(\breve Q)$ | the realification, a $4\times4$ real matrix | this article |

## Further Reading

- Paul R. Halmos, *Finite-Dimensional Vector Spaces* (Springer, 1974), for the spectrum, the resolvent, the minimal polynomial and the numerical range of a diagonal operator.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (Cambridge University Press, 2013), for the singular values, the operator norm and the Hilbert–Schmidt norm, and for the realification of a complex matrix and its eigenvalues.
- F. R. Gantmacher, *The Theory of Matrices* (Chelsea, 1959), for the diagonal subalgebra of $M_{2}(\mathbb{C})$ and the frame of its projections.
- [Introduction to the Operators of the Reduced Biquaternion Algebra](introduction-to-the-operators-of-the-reduced-biquaternion-algebra.html), for the envelope, the two-sided operator, the Kronecker display, the coefficient matrix and the length.
- [Annihilators of the Algebra of the Reduced Biquaternions](annihilators-of-the-algebra-of-the-reduced-biquaternions.html), for the annihilators read as sets.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the two punctured idempotent lines.
- [Norm and Invertibility in the Algebra of the Reduced Biquaternions](norm-and-invertibility-in-the-algebra-of-the-reduced-biquaternions.html), for the criterion $Q_+Q_-\neq0$.
- [The Four Strata of the Reduced Biquaternion Algebra](the-four-strata-of-the-reduced-biquaternion-algebra.html), for the strata of the restriction table.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the forms and the compatibility identity $(L_{\breve Q})^{H}=L_{\breve Q^{*}}$.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), for the bar, the tessarine sign and the star.
- [Introduction to the Operators of the Biquaternion Algebra](introduction-to-the-operators-of-the-biquaternion-algebra.html), the article of the non-commutative category from which the operator framework is drawn; it is named here as origin only.
