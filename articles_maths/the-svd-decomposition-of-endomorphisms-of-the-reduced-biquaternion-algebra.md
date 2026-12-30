# __The SVD Decomposition of Endomorphisms of the Reduced Biquaternion Algebra__

## Introduction

The endomorphism algebra of the reduced biquaternion algebra is $\operatorname{End}_{\mathbb C}(A)\cong M_2(\mathbb C)$ in the idempotent frame (see *The Endomorphisms of the Reduced Biquaternion Algebra*). This article develops the singular-value decomposition of an endomorphism $F\in M_2(\mathbb C)$ with respect to the trace form, together with the adjoint, the polar decomposition of $F$, the rank strata and the canonical forms.

**The results.**
1. **The trace form.** $\langle F,G\rangle=\operatorname{tr}(F^{*}G)$ is a positive-definite Hermitian form on $M_2(\mathbb C)$; the adjoint of $F$ is $F^{*}$, the conjugate transpose; the norm is the Frobenius norm $\|F\|^{2}=\operatorname{tr}(F^{*}F)=|F_{++}|^{2}+|F_{+-}|^{2}+|F_{-+}|^{2}+|F_{--}|^{2}$.
2. **The SVD.** Every $F\in M_2(\mathbb C)$ is of the form $F=U\Sigma V^{*}$ with $U,V\in U(2)$ and $\Sigma=\operatorname{diag}(\sigma_1,\sigma_2)$, $\sigma_1\ge\sigma_2\ge0$; the $\sigma_i$ are the singular values, and they are uniquely determined.
3. **The rank strata.** $\operatorname{rank}F=2$ iff $\sigma_2>0$; $\operatorname{rank}F=1$ iff $\sigma_2=0<\sigma_1$; $\operatorname{rank}F=0$ iff $\sigma_1=0$. The strata are conjugacy-invariant real semialgebraic sets of dimensions $8$ (the whole algebra of complex dimension $4$ is real dimension $8$), $6$ (the rank-one cone), $0$ (the origin).
4. **The compact and the non-compact forms of the adjoint.** The adjoint $F\mapsto F^{*}$ is an antilinear involution; its fixed space is the Hermitian part $H=\{F:F^{*}=F\}$ (real dimension $4$) and its $(-1)$-eigenspace is the anti-Hermitian part $K=\{F:F^{*}=-F\}$ (real dimension $4$); $M_2(\mathbb C)=H\oplus K$ is the Cartan decomposition with $K=\mathfrak u(2)$, the Lie algebra of $U(2)$.
5. **The polar decomposition.** $F=W|F|$ with $W\in U(2)$ (unitary) or $W$ a partial isometry and $|F|=(F^{*}F)^{1/2}$ positive semidefinite; equivalently $F=U\Sigma V^{*}$ with $W=UV^{*}$, $|F|=V\Sigma V^{*}$.
6. **The four normal forms.** Under the unitary equivalence $F\mapsto UFV^{*}$: $\operatorname{diag}(\sigma_1,\sigma_2)$ with $\sigma_1\ge\sigma_2\ge0$: one normal form per pair of singular values, hence the space of $U(2)\times U(2)$-orbits is the Weyl chamber $\{\sigma_1\ge\sigma_2\ge0\}$.
7. **The relation with the similarity classes.** The singular values do not determine the similarity class; the invariants are the eigenvalues; the two classifications coincide only for normal matrices.
8. **The comparison with the $16$-dimensional operator space.** For the operators on the operator space, $\operatorname{End}(\operatorname{End}(A))\cong M_4(\mathbb C)$ (complex dimension $16$), the same theorem holds with four singular values; the reduced endomorphism level has two.

**The warning.** The SVD is a theorem about the **Hilbert space structure** of $M_2(\mathbb C)$ (the trace form), not about the algebra structure: the unitary group $U(2)$ is the isometry group of the trace form, and the SVD is the diagonalisation of $F$ by that group acting on the two sides. The similarity classification (by the eigenvalues) is a different classification and is not given by the SVD.

**The boundaries.** The endomorphism algebra: *The Endomorphisms of the Reduced Biquaternion Algebra*; the trace form and the adjoint: *The Adjoints, the Polar Decomposition and the Symmetric–Antisymmetric Parts of an Operator*; the classification of the structures: *Classification of the Structures of the Operators of the Reduced Biquaternion Algebra*; the operator space: *End(B_red) as an Algebra: the Regular Representation* and *The Two-Sided Operators of the Operator Space and the Segre Cone*; the polar decomposition of the algebra itself: *Polar Decomposition of Reduced Biquaternions*.

**Notation.** $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$; $F\in M_2(\mathbb C)$ the matrix of an endomorphism in the idempotent frame; $F^{*}=\bar F^{T}$; $\operatorname{tr}$, $\det$; $U(2)$ the unitary group of the trace form; $\sigma_i(F)$ the singular values.

## The Trace Form and the Adjoint

**Definition (the trace form).** For $F,G\in M_2(\mathbb C)$ set
$$
\langle F,G\rangle=\operatorname{tr}(F^{*}G).
$$

**Theorem (the trace form is a positive-definite Hermitian form).** The form $\langle\cdot,\cdot\rangle$ is $\mathbb C$-linear in $G$, conjugate-linear in $F$, with $\langle G,F\rangle=\overline{\langle F,G\rangle}$ and $\langle F,F\rangle>0$ for $F\neq0$; moreover $\langle F,G\rangle=F_{++}^{*}G_{++}+F_{+-}^{*}G_{+-}+F_{-+}^{*}G_{-+}+F_{--}^{*}G_{--}$ in the idempotent frame.

*Proof.* $\operatorname{tr}(F^{*}G)=\sum_{\sigma\tau}\overline{F_{\sigma\tau}}G_{\sigma\tau}$ by the matrix product formula; the Hermitian properties and the positivity follow from the standard inner product of $\mathbb C^{4}$; $\langle F,F\rangle=\sum|F_{\sigma\tau}|^{2}$.

**Theorem (the adjoint is the conjugate transpose).** Left multiplication by $F$ has for adjoint left multiplication by $F^{*}$: for all $G,H\in M_2(\mathbb C)$,
$$
\langle FG,H\rangle=\langle G,F^{*}H\rangle .
$$

*Proof.* $\langle FG,H\rangle=\operatorname{tr}((FG)^{*}H)=\operatorname{tr}(G^{*}F^{*}H)=\langle G,F^{*}H\rangle$.

**Corollary (the adjoint involution).** The map $F\mapsto F^{*}$ is a conjugate-linear involution of $M_2(\mathbb C)$ reversing the product: $(FG)^{*}=G^{*}F^{*}$; its fixed space is the Hermitian part $H$ (real dimension $4$) and its anti-fixed space is the anti-Hermitian part $K$ (real dimension $4$).

*Proof.* The conjugate-linearity and the involution property are the elementary properties of the conjugate transpose; $F=\tfrac12(F+F^{*})+\tfrac12(F-F^{*})$ with the first term Hermitian and the second anti-Hermitian; $H$ has the real basis $\mathrm I$, $\operatorname{diag}(1,-1)$, $E_{+-}+E_{-+}$, $i(E_{+-}-E_{-+})$, so $\dim_{\mathbb R}H=4$; and $(iA)^{*}=-iA$ for $A$ Hermitian, so $K=iH$.

## The Four Matrices Spaces of the Operator Algebra

**Definition (the notations).** $H=\{F:F^{*}=F\}$, $K=\{F:F^{*}=-F\}$; $T=\{F:F^{T}=F\}$ (transpose-symmetric), $A=\{F:F^{T}=-F\}$ (transpose-antisymmetric).

**Theorem (the two decompositions).** $M_2(\mathbb C)=H\oplus K$ with $K=iH$ (a real decomposition, $\dim_{\mathbb R}H=4$); and $M_2(\mathbb C)=T\oplus A$ with $\dim_{\mathbb C}T=3$, $\dim_{\mathbb C}A=1$ (a complex decomposition). The intersection $T\cap H$ is the space of real symmetric $2\times2$ matrices, of real dimension $3$.

*Proof.* The first: $F=\tfrac12(F+F^{*})+\tfrac12(F-F^{*})$. The second: $F=\tfrac12(F+F^{T})+\tfrac12(F-F^{T})$, with $T$ of complex dimension $3$ (three free entries) and $A$ of dimension $1$ (spanned by the skew matrix $J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$). The intersection: a transpose-symmetric Hermitian matrix is real symmetric, three real parameters.

**Corollary (the basis of the skew line).** The antisymmetric part is the complex line $\mathbb C J_0$ with $J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $J_0^{2}=-\mathrm I$; $J_0$ is unitary, $J_0^{*}=J_0^{-1}=-J_0$.

*Proof.* Compute: $J_0^{T}=-J_0$, $J_0^{2}=-I$, $J_0^{*}=\bar J_0^{T}=J_0^{T}=-J_0=J_0^{-1}$.

## The Singular-Value Decomposition

**Theorem (the SVD).** For every $F\in M_2(\mathbb C)$ there are $U,V\in U(2)$ and $\Sigma=\operatorname{diag}(\sigma_1,\sigma_2)$ with $\sigma_1\ge\sigma_2\ge0$ such that
$$
F=U\Sigma V^{*}.
$$
The numbers $\sigma_1\ge\sigma_2$ are the square roots of the eigenvalues of $F^{*}F$ and depend only on $F$.

*Proof.* $F^{*}F$ is Hermitian and positive semidefinite (its eigenvalues are $\ge0$ since $x^{*}F^{*}Fx=\|Fx\|^{2}\ge0$); diagonalise by a unitary $V$: $F^{*}F=V\Sigma^{2}V^{*}$ with $\Sigma=\operatorname{diag}(\sigma_1,\sigma_2)\ge0$, the eigenvalues ordered. Set $W=FV\Sigma^{-1}$ on the range of $\Sigma$ (the columns with $\sigma_i>0$); the columns of $W$ are orthonormal since $W^{*}W=\Sigma^{-1}V^{*}F^{*}FV\Sigma^{-1}=\mathrm I$; complete to a unitary $U$ on the orthogonal complement. Then $FV=U\Sigma$ and $F=U\Sigma V^{*}$. The uniqueness: the eigenvalues of $F^{*}F$ are determined by $F$.

**Corollary (the singular values as extrema).** $\sigma_1=\|F\|_{\mathrm{op}}$ (the operator norm for the Euclidean norm on $\mathbb C^{2}$), $\sigma_2=\min\{\|Fx\|:\|x\|=1,\ x\perp v_1\}$ with $v_1$ the right singular direction of $\sigma_1$ (zero when $F$ is not invertible), and $\sigma_1\sigma_2=|\det F|$.

*Proof.* $\|Fx\|^{2}=x^{*}F^{*}Fx$ is maximal on the eigenvector of $F^{*}F$ with the largest eigenvalue, and $\sigma_1=\max$; $\sigma_1\sigma_2=\sqrt{\det(F^{*}F)}=|\det F|$.

**Theorem (the four rank strata).** For $F=U\Sigma V^{*}$:
- $\operatorname{rank}F=2$ iff $\sigma_2>0$; the stratum has real dimension $8$ and is open dense;
- $\operatorname{rank}F=1$ iff $\sigma_2=0<\sigma_1$; the stratum is the cone of the rank-one matrices $u\otimes\varphi$, real dimension $6$;
- $\operatorname{rank}F=0$ iff $\sigma_1=\sigma_2=0$, the origin.

*Proof.* Rank is invariant under unitary equivalence; the rank of $\Sigma$ is the number of nonzero $\sigma_i$. Dimensions: the rank-one matrices are parametrised by $(u,\varphi)\in(\mathbb C^{2}\setminus0)\times(\mathbb C^{2}\setminus0)/\mathbb C^{*}$: real dimension $4+4-2=6$; the origin has dimension $0$; the rank-two stratum is the complement of the complex hypersurface $\det F=0$, which is open dense in $\mathbb C^{4}$ of real dimension $8$.

## The Polar Decomposition of an Endomorphism

**Theorem (the polar decomposition).** Every $F\in M_2(\mathbb C)$ is of the form
$$
F=W\,|F|,\qquad |F|=(F^{*}F)^{1/2}\ \text{positive semidefinite},\qquad W\ \text{unitary on the range of}\ F ,
$$
$W$ is determined on the range of $F$ and can be completed to a unitary of $U(2)$; if $F$ is invertible then $W\in U(2)$ is unique.

*Proof.* From the SVD: $|F|=V\Sigma V^{*}$, $W=UV^{*}$; $W|F|=UV^{*}V\Sigma V^{*}=U\Sigma V^{*}=F$; $W$ is unitary; for invertible $F$, $W=F|F|^{-1}$ is unique.

**Corollary (the relation between the polar decomposition and the SVD).** The polar decomposition gives the positive factor $|F|$ and the unitary phase $W$; the SVD gives the two singular values and the pair of unitary frames: $|F|$ has eigenvalues $\sigma_1,\sigma_2$, so the polar decomposition and the SVD are equivalent data.

*Proof.* The eigenvalues of $|F|$ are the singular values; conversely given $F=W|F|$ with $|F|=V\Sigma V^{*}$ one gets $F=WV\Sigma V^{*}$.

**Theorem (the compact and the non-compact forms of the adjoint).** The map $F\mapsto F^{*}$ acts on the polar data by $F=W|F|\mapsto F^{*}=|F|W^{*}$; the Hermitian part $H$ is the fixed space and the anti-Hermitian part $K$ the anti-fixed space; the decomposition $M_2(\mathbb C)=H\oplus K$ is the Cartan decomposition of the real algebra $\mathfrak{gl}_2(\mathbb C)$ for the compact Lie algebra $\mathfrak u(2)=K$: $[K,K]\subset K$, $[K,H]\subset H$, $[H,H]\subset K$.

*Proof.* $(W|F|)^{*}=|F|W^{*}$; $K$ is closed under the bracket (a Lie subalgebra), $H$ is the orthogonal complement, and the two identities follow from the involution property of the adjoint: $[F,G]^{*}=[G^{*},F^{*}]$.

**Corollary (the topological types).** $H$ has real dimension $4$ and contains the identity; $K=\mathfrak u(2)$ is the Lie algebra of $U(2)$; the exponential $\exp\colon K\to U(2)$ is surjective, and the polar decomposition is $M_2(\mathbb C)\ni F=W|F|\mapsto(W,H\in H_{\ge0})$.

*Proof.* For a Hermitian matrix $F$ the exponential statement: $U(2)\cong\{e^{i\theta}\}\times SU(2)$; the polar decomposition parametrises by $U(2)\times H_{\ge0}$.

## The Unitary Orbits and the Weyl Chamber

**Theorem (the orbit classification).** The group $U(2)\times U(2)$ acts on $M_2(\mathbb C)$ by $F\mapsto UFV^{*}$; the orbits are in bijection with the Weyl chamber
$$
\mathcal W=\{\sigma_1\ge\sigma_2\ge0\}\subset\mathbb R^{2},
$$
the orbit of a point being the set of matrices with given singular values; the stabiliser of $\Sigma=\operatorname{diag}(\sigma_1,\sigma_2)$ with $\sigma_1>\sigma_2>0$ is the torus $T^{2}$ of diagonal unitaries.

*Proof.* The SVD says every orbit meets $\mathcal W$ through $\Sigma$; two points of $\mathcal W$ in the same orbit have the same singular values (invariance under unitary equivalence) and hence are equal; the stabiliser: $U\Sigma V^{*}=\Sigma$ with $\Sigma$ regular diagonal forces $U,V$ diagonal up to their product.

**Corollary (the case of coincident singular values).** If $\sigma_1=\sigma_2=\sigma>0$ the orbit is the sphere of radius $\sqrt2\sigma$ in $M_2(\mathbb C)=\mathbb C^{4}$, of real dimension $7$; if $\sigma_2=0$ the orbit is the set of rank-one matrices of norm $\sigma_1$.

*Proof.* $F=U\Sigma V^{*}$ with $\Sigma=\sigma\mathrm I$ gives $F=\sigma UV^{*}\in\sigma U(2)$, and every $\sigma U$ is such; the rank-one case: $u\otimes\varphi$ with $\|u\|\|\varphi\|=\sigma_1$: the unit pairs $(u,\varphi)$ form $S^{3}\times S^{3}$ modulo the diagonal circle, dimension $6-1=5$.

**Theorem (the SVD and the similarity classes).** The similarity class of $F$ (the conjugation by $\mathrm{GL}_2(\mathbb C)$) is determined by the characteristic polynomial (the trace and the determinant); the unitary-equivalence class is determined by the pair of singular values. Neither determines the other: the identity $\mathrm I$ and $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ both have trace $2$ and determinant $1$, hence are similar, and the singular values of the second are $\sqrt{\tfrac{3\pm\sqrt5}{2}}$; the matrices $\operatorname{diag}(2,1)$ and $\operatorname{diag}(-2,-1)$ have the same singular values $(2,1)$ and different eigenvalues $(2,1)$ and $(-2,-1)$, hence are not similar.

*Proof.* The characteristic polynomials: $\lambda^{2}-2\lambda+1$ for the first pair (equal), so similar; the singular values of $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ are the square roots of the eigenvalues of $F^{*}F=\begin{pmatrix}1&1\\1&2\end{pmatrix}$, namely $\sqrt{\tfrac{3\pm\sqrt5}{2}}$; the second pair: eigenvalues $2,1$ and $-2,-1$, singular values of both $2,1$.

## The Comparison with the Operator Space

**Theorem (the same theorem one level up).** For the operator space $\operatorname{End}(\operatorname{End}(A))\cong M_4(\mathbb C)$ (complex dimension $16$), the trace form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ is positive definite, every $X$ is $U\Sigma V^{*}$ with $U,V\in U(4)$ and four singular values $\sigma_1\ge\dots\ge\sigma_4\ge0$; the rank strata are $0,1,2,3,4$; the polar decomposition holds; the Weyl chamber is $\{\sigma_1\ge\dots\ge\sigma_4\ge0\}$.

*Proof.* The same proof with $n=4$: the spectral theorem for $X^{*}X$ in dimension $4$, the polar decomposition and the orbit classification are the general $n$ statements.

**Corollary (the difference of size).** The reduced endomorphism level has two singular values and four rank strata; the operator level has four singular values and five strata; the theorem is the same, the number of invariants is $n$.

*Proof.* The two cases $n=2$ and $n=4$.

## Summary

| object | value |
|---|---|
| trace form | $\langle F,G\rangle=\operatorname{tr}(F^{*}G)$, positive definite, real dimension $8$ |
| adjoint | $F^{*}=\bar F^{T}$ |
| decompositions | $M_2=H\oplus K$ (real, $\dim 4+4$); $M_2=T\oplus A$ (complex, $\dim 3+1$) |
| skew line | $\mathbb C J_0$, $J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $J_0^{2}=-\mathrm I$ |
| SVD | $F=U\Sigma V^{*}$, $\sigma_1\ge\sigma_2\ge0$, unique values |
| $\sigma_1\sigma_2$ | $|\det F|$; $\sigma_1=\|F\|_{\mathrm{op}}$ |
| rank strata | $2$: $\sigma_2>0$ (dim $8$); $1$: $\sigma_2=0<\sigma_1$ (dim $6$); $0$: origin |
| polar | $F=W|F|$, $|F|=(F^{*}F)^{1/2}$, $W$ unitary on the range |
| unitary orbits | Weyl chamber $\{\sigma_1\ge\sigma_2\ge0\}$; stabiliser $T^{2}$ for regular |
| operator level | $M_4(\mathbb C)$, four singular values, five rank strata |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $F^{*}$ | conjugate transpose | this article |
| $H$, $K$ | Hermitian and anti-Hermitian parts | this article |
| $T$, $A$ | transpose-symmetric and antisymmetric parts | this article |
| $J_0$ | the skew generator $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | this article |
| $\Sigma$, $\sigma_i$ | singular value diagonal and values | this article |
| $\mathcal W$ | the Weyl chamber $\{\sigma_1\ge\sigma_2\ge0\}$ | this article |

## Further Reading

- Rajendra Bhatia, *Matrix Analysis* (Springer, 1997), for the SVD, the polar decomposition and the Weyl inequalities.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (Cambridge University Press, second edition, 2013), for the trace form, the unitary orbits and the singular values.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $M_2(\mathbb C)$ as the endomorphism algebra and the idempotent frame.
- [The Adjoints, the Polar Decomposition and the Symmetric–Antisymmetric Parts of an Operator](the-adjoints-the-polar-decomposition-and-the-symmetric-antisymmetric-parts-of-an-operator.html), for the three adjoints and the symmetric–antisymmetric split.
- [Classification of the Structures of the Operators of the Reduced Biquaternion Algebra](classification-of-the-structures-of-the-operators-of-the-reduced-biquaternion-algebra.html), for the subalgebras of $M_2(\mathbb C)$ and the real forms.
- [Polar Decomposition of Reduced Biquaternions](polar-decomposition-of-reduced-biquaternions.html), for the polar decomposition of the algebra itself.
