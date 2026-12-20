# __The Singular Value Decomposition of the Operators on $\mathbb{C}^{3}$__

## Introduction

This article treats the singular value decomposition of a complex-linear operator on $\mathbb{C}^{3}$: the representation $A=\sum_i\sigma_i u_iv_i^{\dagger}$ with orthonormal families, the singular values, the unitary orbits, the modulus $\lvert A\rvert=\sqrt{A^{\dagger}A}$, and the polar decomposition.

The space and the basis are *The Complex Three-Dimensional Space*; the adjoint and the spectral theorem are *The Adjoint and the Spectral Theorem on $\mathbb{C}^{3}$*; the operators are *The Endomorphisms of $\mathbb{C}^{3}$*. The general theory is *The Singular Value Decomposition* and *The Polar Decomposition*.

**The singular value decomposition is the spectral theorem applied to $A^{\dagger}A$.** The eigenvalues of the positive semidefinite Hermitian operator $A^{\dagger}A$ are the squares of the singular values; choosing an orthonormal eigenbasis in the domain and the normalised images in the target gives the two orthonormal families. Every complex matrix of size $3\times3$ has a decomposition with at most three nonzero singular values, indexed by the rank.

## The Singular Values

**The singular values of $A$ are the nonnegative square roots of the eigenvalues of $A^{\dagger}A$; they are real, nonnegative, and their squares sum to the trace of $A^{\dagger}A$.**

**Definition.** Let $A:V\to V$ be complex-linear. The operator $A^{\dagger}A$ is Hermitian and positive semidefinite:
$$
(A^{\dagger}A)^{\dagger}=A^{\dagger}A,\qquad H(A^{\dagger}AQ,Q)=H(AQ,AQ)=\lVert AQ\rVert^2\ge0.
$$
Its eigenvalues are real and nonnegative; the **singular values** of $A$ are
$$
\sigma_1\ge\sigma_2\ge\cdots\ge\sigma_3\ge0,\qquad \sigma_i^2=\lambda_i(A^{\dagger}A).
$$

**Proposition (the singular values and the rank).** The number of nonzero singular values equals $\operatorname{rank}A$; the singular values of $A$ and of $A^{\dagger}$ coincide; $\lvert\det A\rvert=\sigma_1\sigma_2\sigma_3$ and $\lVert A\rVert^2=\operatorname{tr}(A^{\dagger}A)=\sum_i\sigma_i^2$.

*Proof.* The kernel of $A^{\dagger}A$ equals the kernel of $A$, since $A^{\dagger}AQ=0$ gives $\lVert AQ\rVert^2=0$; hence the rank of $A$ is the number of positive eigenvalues of $A^{\dagger}A$. The nonzero eigenvalues of $A^{\dagger}A$ and $AA^{\dagger}$ coincide, giving the singular values of $A^{\dagger}$. The determinant identity follows from the product of the eigenvalues of $A^{\dagger}A$, and the trace identity is the sum of its eigenvalues.

**Proposition (the max-min characterisation).** For $k=1,2,3$,
$$
\sigma_k=\max_{\substack{W\subset V\\ \dim W=k}}\ \min_{\substack{Q\in W\\ \lVert Q\rVert=1}}\lVert AQ\rVert.
$$

*Proof.* Diagonalise $A^{\dagger}A=UDU^{\dagger}$ with real eigenvalues $\lambda_1\ge\lambda_2\ge\lambda_3$. On the span of the first $k$ eigenvectors the minimum of $\lVert AQ\rVert^2$ is $\lambda_k$, so the maximum is at least $\sigma_k^2$; every $k$-dimensional subspace meets the span of the last $3-k+1$ eigenvectors, on which $\lVert AQ\rVert^2\le\lambda_k$, giving the reverse inequality.

## The Singular Value Decomposition

**Every operator on $\mathbb{C}^{3}$ is a sum of at most three rank-one operators $\sigma_i u_iv_i^{\dagger}$ with orthonormal $u_i$ and orthonormal $v_i$.**

**Theorem (the singular value decomposition).** Let $A$ be a complex-linear operator on $\mathbb{C}^{3}$ with singular values $\sigma_1\ge\sigma_2\ge\sigma_3\ge0$. There exist orthonormal bases $(v_1,v_2,v_3)$ and $(u_1,u_2,u_3)$ of $\mathbb{C}^{3}$ such that
$$
A=\sum_{i=1}^{3}\sigma_i u_iv_i^{\dagger},
\qquad\text{equivalently}\qquad
AQ=\sum_{i=1}^{3}\sigma_iH(v_i,Q)u_i,
$$
and in these bases the matrix of $A$ is the diagonal matrix $\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3)$.

*Proof.* By the spectral theorem, $A^{\dagger}A$ has an orthonormal eigenbasis $v_1,v_2,v_3$ with $A^{\dagger}Av_i=\sigma_i^2v_i$. For each $i$ with $\sigma_i>0$ put $u_i=\sigma_i^{-1}Av_i$; then $H(u_i,u_j)=(\sigma_i\sigma_j)^{-1}H(Av_i,Av_j)=\delta_{ij}$, so the $u_i$ are orthonormal. For $\sigma_i=0$, $Av_i=0$ and the vector $u_i$ is chosen to complete the orthonormal basis arbitrarily. Then $Av_i=\sigma_iu_i$, hence for every $Q=\sum_iH(v_i,Q)v_i$,
$$
AQ=\sum_iH(v_i,Q)Av_i=\sum_i\sigma_iH(v_i,Q)u_i,
$$
which is the stated decomposition.

**Corollary (the compact form).** If $\operatorname{rank}A=r$, then after discarding the zero terms,
$$
A=\sum_{i=1}^{r}\sigma_i u_iv_i^{\dagger}=U\Sigma V^{\dagger},
$$
where $U,V$ are unitary matrices and $\Sigma=\operatorname{diag}(\sigma_1,\dots,\sigma_r,0,\dots,0)$; the columns of $U$ and $V$ beyond the first $r$ are arbitrary orthonormal completions.

*Proof.* The first formula is the theorem with the zero terms removed; in matrix form the columns of $U$ are the $u_i$, the columns of $V$ are the $v_i$, and $\Sigma$ is diagonal because the coefficients are $\sigma_i$ on the diagonal.

**Proposition (low rank approximation).** For every $k<r$, the truncated sum
$$
A_k=\sum_{i=1}^{k}\sigma_i u_iv_i^{\dagger}
$$
satisfies $\lVert A-A_k\rVert=\sigma_{k+1}$, and among all operators of rank at most $k$ the operator $A_k$ minimises the operator norm distance to $A$.

*Proof.* The difference $A-A_k=\sum_{i>k}\sigma_i u_iv_i^{\dagger}$ has largest singular value $\sigma_{k+1}$, hence operator norm $\sigma_{k+1}$. For any rank-$k$ operator $T$, the $k$-dimensional kernel of $T$ meets the span of $v_1,\dots,v_{k+1}$ in a nonzero vector $Q$; then $\lVert(A-T)Q\rVert=\lVert AQ\rVert\ge\sigma_{k+1}\lVert Q\rVert$.

## The Unitary Orbits

**The singular values classify the orbits of the action of $\mathrm{U}(3)\times\mathrm{U}(3)$ on $\mathsf{M}_3(\mathbb{C})$ by $(U,V)\cdot A=UAV^{\dagger}$.**

**Theorem (the orbits).** Two complex-linear operators $A,B$ satisfy $B=UAV^{\dagger}$ with $U,V\in\mathrm{U}(3)$ if and only if they have the same singular values (equivalently, the same multiset of eigenvalues of $A^{\dagger}A$). Every operator is unitarily equivalent to the diagonal matrix $\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3)$.

*Proof.* If $B=UAV^{\dagger}$, then $B^{\dagger}B=VA^{\dagger}AV^{\dagger}$, so $A^{\dagger}A$ and $B^{\dagger}B$ are unitarily conjugate and have the same eigenvalues. Conversely, if the singular values agree, the decompositions $A=U_A\Sigma V_A^{\dagger}$ and $B=U_B\Sigma V_B^{\dagger}$ give $B=(U_BU_A^{\dagger})A(V_BV_A^{\dagger})^{\dagger}$, a unitary equivalence.

**Remark (the orbit of the zero operator).** The zero operator has all singular values zero and is the unique operator of rank zero; the operators of maximal rank $3$ form an open dense subset of the algebra, where all three singular values are positive.

## The Modulus and the Polar Decomposition

**The modulus $\lvert A\rvert=\sqrt{A^{\dagger}A}$ is positive semidefinite, and $A=W\lvert A\rvert$ with $W$ a partial isometry; this is the polar decomposition.**

**Definition.** The **modulus** of $A$ is the unique positive semidefinite Hermitian operator
$$
\lvert A\rvert=(A^{\dagger}A)^{1/2},
$$
defined through the spectral theorem by taking the nonnegative square roots of the eigenvalues of $A^{\dagger}A$.

**Theorem (the polar decomposition).** Every complex-linear $A$ is
$$
A=W\lvert A\rvert,
$$
where $W$ is the partial isometry sending $\lvert A\rvert Q\mapsto AQ$ on the range of $\lvert A\rvert$ and vanishing on its orthogonal complement; on the nondegenerate part $W$ extends to a unitary matrix $U$. When $A$ is invertible, $W=U$ is unitary and the decomposition $A=U\lvert A\rvert$ with $U$ unitary and $\lvert A\rvert$ positive definite is unique.

*Proof.* For $Q$, $\lVert AQ\rVert^2=H(A^{\dagger}AQ,Q)=\lVert\,\lvert A\rvert Q\rVert^2$, so the map $\lvert A\rvert Q\mapsto AQ$ is well defined and isometric on the range of $\lvert A\rvert$; extending by zero on the orthogonal complement gives the partial isometry $W$. It satisfies $A=W\lvert A\rvert$ and $W^{\dagger}W=P_{\operatorname{im}\lvert A\rvert}$. If $A$ is invertible, $\lvert A\rvert$ is invertible and $U=A\lvert A\rvert^{-1}$ satisfies $U^{\dagger}U=\lvert A\rvert^{-1}A^{\dagger}A\lvert A\rvert^{-1}=I$, so $U$ is unitary; uniqueness follows because $\lvert A\rvert$ is forced by $A^{\dagger}A=\lvert A\rvert^2$.

**Remark (the two polar decompositions).** The decomposition $A=W\lvert A\rvert$ reads the singular values on the right; the dual decomposition $A=\lvert A^{\dagger}\rvert W'$ reads them on the left. For invertible $A$, both are decompositions into a unitary and a positive definite factor, related by $U$ and the equality $\lvert A^{\dagger}\rvert=U\lvert A\rvert U^{\dagger}$.

## Summary

- The singular values of $A$ are the square roots of the eigenvalues of $A^{\dagger}A$, real and nonnegative; the number of nonzero ones is the rank.
- $A=\sum_{i=1}^{r}\sigma_i u_iv_i^{\dagger}=U\Sigma V^{\dagger}$ with orthonormal families and unitary matrices; the truncated sum of the first $k$ terms has error $\sigma_{k+1}$ in operator norm and is the best rank-$k$ approximation.
- The unitary orbits of $\mathsf{M}_3(\mathbb{C})$ under $A\mapsto UAV^{\dagger}$ are classified by the singular values.
- $\lvert A\rvert=(A^{\dagger}A)^{1/2}$ is positive semidefinite and $A=W\lvert A\rvert$ is the polar decomposition; for invertible $A$, $A=U\lvert A\rvert$ with $U$ unitary and $\lvert A\rvert$ positive definite is unique.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\sigma_i$ | the singular values, square roots of eigenvalues of $A^{\dagger}A$ |
| $A=\sum_i\sigma_i u_iv_i^{\dagger}$ | the singular value decomposition |
| $\lvert A\rvert=(A^{\dagger}A)^{1/2}$ | the modulus of $A$ |
| $A=W\lvert A\rvert$ | the polar decomposition |
| $U\Sigma V^{\dagger}$ | the matrix form of the decomposition |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^{3}$](the-adjoint-and-the-spectral-theorem-on-c3.html), for the adjoint and the spectral theorem.
- [The Endomorphisms of $\mathbb{C}^{3}$](the-endomorphisms-of-c3.html), for the operator algebra.
