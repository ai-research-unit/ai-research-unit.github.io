# __The Singular Value Decomposition of the Operators on $\mathbb{C}^4$__

## Introduction

**The question.** An operator on the complex four-dimensional space is a complex-linear map $A:\mathbb{C}^4\to\mathbb{C}^4$. After the choice of the complex basis it is a $4\times4$ complex matrix, and the map is an isomorphism of algebras $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\cong\mathsf{M}_4(\mathbb{C})$. The question of this article is the following. *What is the shortest way to write an operator as a sum of rank-one operators, and what are the weights of the terms?*

**The answer.** Four terms at most, and the weights are the square roots of the eigenvalues of $A^{\dagger}A$:
$$
A=U\Sigma V^{\dagger}=\sigma_1u_1v_1^{\dagger}+\sigma_2u_2v_2^{\dagger}+\sigma_3u_3v_3^{\dagger}+\sigma_4u_4v_4^{\dagger},
\qquad \sigma_1\geq\sigma_2\geq\sigma_3\geq\sigma_4\geq0,
\qquad Av_i=\sigma_i u_i,
$$
with $U,V\in\mathrm{U}(4)$ and $\Sigma=\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3,\sigma_4)$. The number of terms is at most the complex dimension of the space, and the rank is the number of nonzero weights.

**Why the space and not the algebra.** The carrier is the module $\mathbb{C}^4$ and not the algebra; the adjoint is taken for the standard Hermitian form $H$, and the decomposition is the canonical form of the map. The biquaternion algebra $\mathbb{B}\cong\mathsf{M}_2(\mathbb{C})$ is a different carrier, with two weights; the four weights here count the four complex dimensions of the space. The dimension-two article is *The Singular Value Decomposition of the Operators on $\mathbb{C}^2$*.

**The method.** The article uses the spectral theorem for the positive operator $A^{\dagger}A$, proves the decomposition, reads the weights and the rank cases, identifies the singular values as the complete invariant of the double unitary action, and states the polar decomposition.

## The Operator and the Adjoint

**The standard Hermitian form defines the adjoint, and $A^{\dagger}A$ is Hermitian and positive semidefinite.**

**Definition.** The **standard Hermitian form** is $H(Q,R)=\sum_\mu Q_\mu\bar R_\mu$, and the norm is $\lVert Q\rVert=H(Q,Q)^{1/2}$. The **adjoint** $A^{\dagger}$ is defined by $H(AQ,R)=H(Q,A^{\dagger}R)$; in the basis $A^{\dagger}=\bar A^{\mathsf T}$. The **Hilbert–Schmidt form** on operators is $\langle\!\langle A,B\rangle\!\rangle=\operatorname{tr}(B^{\dagger}A)$, with Frobenius norm $\langle A\rangle_*=\operatorname{tr}(A^{\dagger}A)$.

**Proposition (the positive operator $A^{\dagger}A$).** For every $A$, the operator $A^{\dagger}A$ is Hermitian and positive semidefinite; $H(A^{\dagger}AQ,Q)=\lVert AQ\rVert^2\geq0$, with equality exactly for $Q\in\ker A$.

*Proof.* $(A^{\dagger}A)^{\dagger}=A^{\dagger}A$; $H(A^{\dagger}AQ,Q)=H(AQ,AQ)=\lVert AQ\rVert^2$ by the defining identity of the adjoint. The norm vanishes exactly on $\ker A$.

**Theorem (the spectral theorem for $A^{\dagger}A$).** There is a unitary $V$ and a diagonal $D=\operatorname{diag}(\lambda_1,\dots,\lambda_4)$ with $\lambda_1\geq\cdots\geq\lambda_4\geq0$ such that
$$
A^{\dagger}A=VDV^{\dagger}.
$$
The columns $v_i$ of $V$ are an orthonormal basis of eigenvectors, $A^{\dagger}Av_i=\lambda_iv_i$.

*Proof.* This is the spectral theorem of *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$* applied to the Hermitian positive operator $A^{\dagger}A$; the eigenvalues of a positive operator are nonnegative, and the orthonormal eigenbasis exists because the operator is normal.

**Definition.** The **singular values** of $A$ are
$$
\sigma_i=\lambda_i^{1/2}\geq0,\qquad i=1,\dots,4.
$$
The **absolute value** (or modulus) is the positive operator $\lvert A\rvert=(A^{\dagger}A)^{1/2}=V\Sigma V^{\dagger}$.

## The Decomposition

**Every operator is a product of two unitaries and a diagonal matrix of nonnegative singular values; the rank is the number of nonzero singular values.**

**Theorem (the singular value decomposition).** For every $A\in\mathsf{M}_4(\mathbb{C})$ there are unitaries $U,V\in\mathrm{U}(4)$ and a diagonal $\Sigma=\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3,\sigma_4)$ with $\sigma_1\geq\sigma_2\geq\sigma_3\geq\sigma_4\geq0$ such that
$$
A=U\Sigma V^{\dagger}.
$$
Equivalently, there are orthonormal families $(u_i)$ and $(v_i)$ with $Av_i=\sigma_i u_i$ for every $i$, and
$$
A=\sum_{i=1}^{4}\sigma_i\,u_iv_i^{\dagger}.
$$

*Proof.* Let $V$ diagonalise $A^{\dagger}A=VDV^{\dagger}$ with $D=\operatorname{diag}(\sigma_i^2)$, and set $v_i$ to be the columns. For each $i$ with $\sigma_i>0$, put $u_i=\sigma_i^{-1}Av_i$; then
$$
H(u_i,u_j)=\sigma_i^{-1}\sigma_j^{-1}H(Av_i,Av_j)=\sigma_i^{-1}\sigma_j^{-1}\lambda_j\delta_{ij}=\delta_{ij},
$$
so the $u_i$ with $\sigma_i>0$ are orthonormal. Extend them to an orthonormal basis $u_1,\dots,u_4$ of $\mathbb{C}^4$ (Gram–Schmidt) after reordering the zero weights last. Then $Av_i=\sigma_i u_i$ for all $i$ (for $\sigma_i=0$, $Av_i=0$ because $v_i\in\ker A^{\dagger}A=\ker A$). Comparing the images of the basis $v_i$, the map $A$ and the map $U\Sigma V^{\dagger}$ agree, where $U$ has columns $u_i$. The rank-one expansion follows by multiplying out $U\Sigma V^{\dagger}$.

**Proposition (the rank).** The rank of $A$ is the number of nonzero singular values:
$$
\operatorname{rank}A=\#\{i:\sigma_i>0\}.
$$
In particular $A$ is invertible exactly when all four singular values are positive, and the largest number of rank-one terms needed is $4=\dim_{\mathbb{C}}\mathbb{C}^4$.

*Proof.* The image of $A$ is spanned by the $u_i$ with $\sigma_i>0$, and those with $\sigma_i>0$ are orthonormal and independent. The kernel is spanned by the $v_i$ with $\sigma_i=0$.

**Proposition (uniqueness).** The singular values $\sigma_1\geq\cdots\geq\sigma_4$ are uniquely determined by $A$, as the square roots of the eigenvalues of $A^{\dagger}A$. The factors $U,V$ are not unique: each column can be multiplied by a phase, the columns in a repeated singular value can be rotated by a unitary, and the vectors in the kernel can be chosen freely.

*Proof.* The singular values are the eigenvalues of the Hermitian operator $A^{\dagger}A$, hence basis-independent. If $A=U\Sigma V^{\dagger}$ is another decomposition, then $A^{\dagger}A=V\Sigma^2V^{\dagger}$ is a spectral decomposition of $A^{\dagger}A$, so $\Sigma^2$ is the diagonal of its eigenvalues and the columns of $V$ are an orthonormal eigenbasis; a repeated eigenvalue allows a unitary change inside the eigenspace. Once $V$ is fixed and $\sigma_i>0$, $u_i=\sigma_i^{-1}Av_i$ is forced; on the kernel of $A$ the corresponding $u_i$ are free as long as they complete the orthonormal family.

**Remark (the rank-one terms).** Each term $u_iv_i^{\dagger}$ is the rank-one operator $Q\mapsto H(v_i,Q)u_i$, of norm one when $\lVert u_i\rVert=\lVert v_i\rVert=1$; the operator $u_iv_i^{\dagger}$ has matrix $u_iv_i^{\dagger}$, a rank-one matrix with column space $\mathbb{C}u_i$ and row space $\mathbb{C}v_i$. **The decomposition writes the operator as a positive combination of pairwise orthogonal rank-one operators**, the terms being orthogonal in the Hilbert–Schmidt form when the families are orthonormal.

## The Weights

**The singular values are the operator norm, the Frobenius norm and the nuclear norm of the operator; they are the complete invariant of the action of the two unitary groups.**

**Proposition (the three norms).** For every $A$,
$$
\lVert A\rVert_{\mathrm{op}}=\sigma_1,\qquad
\langle A\rangle_*=\operatorname{tr}(A^{\dagger}A)=\sum_{i=1}^{4}\sigma_i^2,\qquad
\sum_{i=1}^{4}\sigma_i=\operatorname{tr}\lvert A\rvert.
$$
The first is the operator norm, the second the Frobenius norm, the third the trace (nuclear) norm.

*Proof.* For a unit vector $Q=\sum c_iv_i$, $\lVert AQ\rVert^2=\sum\sigma_i^2\lvert c_i\rvert^2\leq\sigma_1^2$, with equality at $Q=v_1$. The Frobenius norm is the trace of $A^{\dagger}A$, equal to the sum of its eigenvalues $\sigma_i^2$. The trace of $\lvert A\rvert=V\Sigma V^{\dagger}$ is $\sum\sigma_i$.

**Theorem (the unitary orbits).** Two operators $A,B\in\mathsf{M}_4(\mathbb{C})$ satisfy
$$
B=UAV\qquad\text{for some }U,V\in\mathrm{U}(4)
$$
exactly when they have the same singular values. The double quotient $\mathrm{U}(4)\backslash\mathsf{M}_4(\mathbb{C})/\mathrm{U}(4)$ is the set
$$
\{\sigma_1\geq\sigma_2\geq\sigma_3\geq\sigma_4\geq0\}.
$$

*Proof.* If $B=UAV$ with unitary $U,V$, then $B^{\dagger}B=V^{\dagger}A^{\dagger}AV$, so the eigenvalues of $B^{\dagger}B$ are those of $A^{\dagger}A$; hence the singular values agree. Conversely, if $A=U_A\Sigma V_A^{\dagger}$ and $B=U_B\Sigma V_B^{\dagger}$ have the same $\Sigma$, then $B=(U_BU_A^{\dagger})A(V_AV_B^{\dagger})$, a product with unitaries on both sides. The canonical form $\Sigma$ is the unique representative of the double orbit because the singular values are uniquely determined.

**Remark (the geometry of a single orbit).** For a fixed matrix of singular values with distinct positive values, the orbit under $\mathrm{U}(4)\times\mathrm{U}(4)$ is the homogeneous space $\mathrm{U}(4)\times\mathrm{U}(4)/\mathrm{U}(1)^4$, of real dimension $16+16-4=28$; the stabiliser is the diagonal torus of phase changes. **At a matrix of full rank with distinct singular values the orbit has dimension $28$, and the space $\mathsf{M}_4(\mathbb{C})$ has real dimension $32$**; the remaining four parameters are the singular values.

**Remark (the relation to the eigenvalues).** The singular values of $A$ are not its eigenvalues in general. They satisfy
$$
\prod_{i=1}^{4}\sigma_i=\lvert\det A\rvert,\qquad \sigma_1\geq\rho(A),
$$
where $\rho(A)$ is the spectral radius; **equality $\sigma_1=\rho(A)$ holds for normal $A$**, in which case the singular values are the moduli of the eigenvalues. The inequalities are the Weyl inequalities for singular values, and the equality product is $\det(A^{\dagger}A)=\lvert\det A\rvert^2$.

## The Polar Decomposition

**Every operator is the product of the positive operator $\lvert A\rvert$ and a partial isometry; when $A$ is invertible the partial isometry is unitary and the decomposition is unique.**

**Theorem (the polar decomposition).** For every $A\in\mathsf{M}_4(\mathbb{C})$ there is a partial isometry $W$ such that
$$
A=W\lvert A\rvert,\qquad \lvert A\rvert=(A^{\dagger}A)^{1/2},
$$
with $W$ determined by $W(\lvert A\rvert Q)=AQ$; it is unitary exactly when $A$ is invertible, and in that case it is unique. The decomposition $A=U\Sigma V^{\dagger}$ gives $\lvert A\rvert=V\Sigma V^{\dagger}$ and $W=UV^{\dagger}$ on the image of $\lvert A\rvert$.

*Proof.* Define $W$ on the image of $\lvert A\rvert$ by $W(\lvert A\rvert Q)=AQ$; this is well defined because $\lVert A Q\rVert=\lVert\lvert A\rvert Q\rVert$ for all $Q$, as $\lVert AQ\rVert^2=H(A^{\dagger}AQ,Q)=H(\lvert A\rvert^2Q,Q)=\lVert\lvert A\rvert Q\rVert^2$. The map $W$ is isometric on the image of $\lvert A\rvert$, hence extends to an isometry from the closure of that image to the image of $A$; extending by zero on its orthogonal complement gives a partial isometry. If $A$ is invertible, $\lvert A\rvert$ is invertible and $W=A\lvert A\rvert^{-1}$ is unitary, unique because $\lvert A\rvert$ is unique. In the SVD, $\lvert A\rvert=V\Sigma V^{\dagger}$ and $A=U\Sigma V^{\dagger}=UV^{\dagger}\lvert A\rvert$; $UV^{\dagger}$ is unitary and agrees with $W$ on the image.

**Corollary (the two factorisations).** Every $A$ is
$$
A=W\lvert A\rvert=\lvert A^{\dagger}\rvert\,U
$$
with $\lvert A\rvert=(A^{\dagger}A)^{1/2}$, $\lvert A^{\dagger}\rvert=(AA^{\dagger})^{1/2}$, $W$ a partial isometry of initial space $(\ker A)^{\perp}$, and $U$ a partial isometry; when $A$ is invertible, $W$ and $U$ are unitary and both factorisations are unique.

*Proof.* The left decomposition is the theorem. For the right decomposition apply the theorem to $A^{\dagger}$: $A^{\dagger}=U^{\dagger}\lvert A^{\dagger}\rvert$, hence $A=\lvert A^{\dagger}\rvert U$. When $A$ is invertible, $\lvert A\rvert$ and $\lvert A^{\dagger}\rvert$ are invertible positive operators, so $W=A\lvert A\rvert^{-1}$ and $U=\lvert A^{\dagger}\rvert^{-1}A$ are unitary; uniqueness follows because the positive factor of $A=W\lvert A\rvert$ is forced to be $\lvert A\rvert=(A^{\dagger}A)^{1/2}$ (from $A^{\dagger}A=\lvert A\rvert W^{\dagger}W\lvert A\rvert=\lvert A\rvert^2$), and similarly for the right factor.

## Summary

- Every $A\in\mathsf{M}_4(\mathbb{C})$ has a singular value decomposition $A=U\Sigma V^{\dagger}=\sum_{i=1}^4\sigma_iu_iv_i^{\dagger}$ with $U,V\in\mathrm{U}(4)$ and $\sigma_1\geq\cdots\geq\sigma_4\geq0$; the rank is the number of nonzero singular values.
- The singular values are the square roots of the eigenvalues of $A^{\dagger}A$, uniquely determined; $U,V$ are not unique.
- $\lVert A\rVert_{\mathrm{op}}=\sigma_1$, $\langle A\rangle_*^2=\sum_i\sigma_i^2$, $\operatorname{tr}\lvert A\rvert=\sum_i\sigma_i$, $\lvert\det A\rvert=\prod_i\sigma_i$.
- Two operators are in the same $\mathrm{U}(4)\times\mathrm{U}(4)$-orbit exactly when they have the same singular values; the double quotient is the cone of ordered nonnegative quadruples.
- Every operator has a left and a right polar decomposition $A=W\lvert A\rvert=\lvert A^{\dagger}\rvert W$; for invertible $A$ the partial isometry is a unique unitary.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A=U\Sigma V^{\dagger}$ | the singular value decomposition |
| $\sigma_i=\sqrt{\lambda_i(A^{\dagger}A)}$ | the singular values, $\sigma_1\geq\cdots\geq\sigma_4$ |
| $\lvert A\rvert=(A^{\dagger}A)^{1/2}$ | the absolute value, a positive operator |
| $A=W\lvert A\rvert$ | the polar decomposition |
| $\lVert A\rVert_{\mathrm{op}}=\sigma_1$ | the operator norm |
| $\langle A\rangle_*=\operatorname{tr}(A^{\dagger}A)^{1/2}$ | the Frobenius norm |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^4$](the-adjoint-and-the-spectral-theorem-on-c4.html), for the spectral theorem used here.
- [The Endomorphisms of $\mathbb{C}^4$](the-endomorphisms-of-c4.html), for the matrix algebra.
- [The Singular Value Decomposition of the Operators on $\mathbb{C}^2$](the-singular-value-decomposition-of-the-operators-on-c2.html), for the dimension-two analogue.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the standard Hermitian form.
