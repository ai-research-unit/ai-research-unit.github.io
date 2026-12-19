# __The Adjoint and the Spectral Theorem on $\mathbb{C}^4$__

## Introduction

This article treats the adjoint of a complex-linear operator on the complex four-dimensional space relative to the standard Hermitian form, the classes of Hermitian, skew-Hermitian, unitary, normal and positive operators, the orthogonal projections, and the spectral theorem: every normal operator has an orthonormal eigenbasis.

The space and the element are *The Complex Four-Dimensional Space*; the standard Hermitian form is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the general theory of the forms is *The Sesquilinear Forms on $\mathbb{C}^4$*; the operators are *The Endomorphisms of $\mathbb{C}^4$*. The singular value decomposition, which uses the spectral theorem for $A^{\dagger}A$, is *The Singular Value Decomposition of the Operators on $\mathbb{C}^4$*.

**The article is the Hilbert-space theory of the space at size four.** It defines the adjoint, states the classes of operators and their dimensions, proves the spectral theorem, and reads the consequences for the spectra and the projections.

## The Hermitian Form and the Adjoint

**The standard Hermitian form is positive definite; it defines the adjoint, and in coordinates the adjoint is the conjugate transpose.**

**Definition.** The **standard Hermitian form** is
$$
H(Q,R)=\sum_\mu Q_\mu\overline{R_\mu}=Q^{\mathsf T}\bar R,
$$
linear in the first slot, conjugate-linear in the second, and positive definite: $H(Q,Q)=\sum_\mu\lvert Q_\mu\rvert^2>0$ for $Q\neq0$. The **norm** is $\lVert Q\rVert=H(Q,Q)^{1/2}$.

**Definition.** The **adjoint** of $A\in\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ is the unique operator $A^{\dagger}$ such that
$$
H(AQ,R)=H(Q,A^{\dagger}R)\qquad\text{for all }Q,R\in V.
$$

**Proposition (existence and matrix form).** The adjoint exists and is unique, and in the complex basis its matrix is the conjugate transpose:
$$
(A^{\dagger})_{\mu\nu}=\overline{A_{\nu\mu}},\qquad A^{\dagger}=\bar A^{\mathsf T}.
$$

*Proof.* For fixed $A$, the map $(Q,R)\mapsto H(AQ,R)$ is a sesquilinear form with matrix $G$ satisfying $H(AQ,R)=Q^{\mathsf T}A^{\mathsf T}\bar R$. By the bijection between sesquilinear forms and operators, there is a unique $A^{\dagger}$ with $H(Q,A^{\dagger}R)=Q^{\mathsf T}\overline{A^{\dagger}R}=Q^{\mathsf T}\overline{A^{\dagger}}\bar R$; comparing, $\overline{A^{\dagger}}=A^{\mathsf T}$, that is $A^{\dagger}=\bar A^{\mathsf T}$.

**Proposition (the rules).** For all $A,B\in\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ and $\lambda\in\mathbb{C}$,
$$
(A+B)^{\dagger}=A^{\dagger}+B^{\dagger},\qquad
(\lambda A)^{\dagger}=\bar\lambda A^{\dagger},\qquad
(AB)^{\dagger}=B^{\dagger}A^{\dagger},\qquad
A^{\dagger\dagger}=A.
$$

*Proof.* Each identity is read from the defining equation $H(AQ,R)=H(Q,A^{\dagger}R)$: add, scale, and compute $H(ABQ,R)=H(BQ,A^{\dagger}R)=H(Q,B^{\dagger}A^{\dagger}R)$. The last is $H(Q,A^{\dagger\dagger}R)=H(A^{\dagger}Q,R)$ compared with $H(Q,A^{\dagger}R)=H(AQ,R)$ after exchanging $Q$ and $R$.

**Definition.** The **Hilbert–Schmidt form** on the operator space is
$$
\langle\!\langle A,B\rangle\!\rangle=\operatorname{tr}(B^{\dagger}A)=\sum_{\mu,\nu}\bar B_{\mu\nu}A_{\mu\nu},
$$
linear in the first slot and conjugate-linear in the second. The **Frobenius norm** is $\langle A\rangle_*=\operatorname{tr}(A^{\dagger}A)=\sum_{\mu,\nu}\lvert A_{\mu\nu}\rvert^2$.

**Proposition (the Hilbert–Schmidt form is positive definite).** $\langle\!\langle A,A\rangle\!\rangle=\sum_{\mu,\nu}\lvert A_{\mu\nu}\rvert^2\geq0$, with equality only for $A=0$.

*Proof.* The trace of $A^{\dagger}A$ is the sum of the squared moduli of the entries.

## The Classes of Operators

**The Hermitian, skew-Hermitian, unitary, normal and positive operators are the five classes selected by the adjoint; each has a real dimension, and each is read from its spectrum.**

**Definition.** An operator $A$ is
$$
\begin{array}{ll}
\textbf{Hermitian} & A^{\dagger}=A,\\
\textbf{skew-Hermitian} & A^{\dagger}=-A,\\
\textbf{unitary} & A^{\dagger}A=AA^{\dagger}=I,\\
\textbf{normal} & A^{\dagger}A=AA^{\dagger},\\
\textbf{positive} & A^{\dagger}=A\text{ and }H(AQ,Q)\geq0\text{ for all }Q.
\end{array}
$$

**Proposition (the decompositions).** Every operator splits uniquely as
$$
A=\tfrac12(A+A^{\dagger})+\tfrac12(A-A^{\dagger})=H+K,
$$
with $H$ Hermitian and $K$ skew-Hermitian. **Every Hermitian form is $A\mapsto H(AQ,R)$ for a unique operator $A$, and $A$ is Hermitian exactly when the form is Hermitian.** The Hermitian operators form a real vector space of real dimension $16$; the skew-Hermitian operators form a real vector space of real dimension $16$.

*Proof.* The two parts are Hermitian and skew-Hermitian, the sum is $A$, and a map that is both is zero. A Hermitian matrix has real diagonal entries and conjugate-symmetric off-diagonal entries: four real plus six complex parameters, that is $4+12=16$ real dimensions. The skew-Hermitian case is the same by multiplication by $i$.

**Proposition (the unitary group).** The unitary operators form the group
$$
\mathrm{U}(4)=\{U\in\mathsf{M}_4(\mathbb{C}):U^{\dagger}U=I_4\},
$$
of real dimension $16$; it is compact and connected, acting isometrically on $(\mathbb{C}^4,H)$ and preserving the norm. The special unitary group $\mathrm{SU}(4)=\{U\in\mathrm{U}(4):\det U=1\}$ has real dimension $15$.

*Proof.* The condition $U^{\dagger}U=I$ is the condition of preserving $H$, and the group structure follows from $(UV)^{\dagger}=V^{\dagger}U^{\dagger}$. The dimension is $16$ and the compactness is boundedness in $\mathsf{M}_4(\mathbb{C})$; connectedness and the centre are in *The Sesquilinear Forms on $\mathbb{C}^4$*. The determinant has modulus one on $\mathrm{U}(4)$, so $\det U=1$ is one real equation and the dimension drops by one.

**Proposition (positive operators).** A positive operator is Hermitian with all eigenvalues nonnegative. Every positive operator $P$ has a unique positive square root $P^{1/2}$, and every positive operator is the square $A^{\dagger}A$ of some operator $A$.

*Proof.* The existence and uniqueness of the positive square root follow from the spectral theorem below: diagonalise $P=U\operatorname{diag}(\lambda_\mu)U^{\dagger}$ with $\lambda_\mu\geq0$ and set $P^{1/2}=U\operatorname{diag}(\lambda_\mu^{1/2})U^{\dagger}$; the root is unique because a positive operator cannot have a negative or non-diagonal normal form. The square $A^{\dagger}A$ is positive, and conversely $P=(P^{1/2})^{\dagger}P^{1/2}$.

## The Spectral Theorem

**The Schur form puts every operator in upper triangular form in an orthonormal basis; a normal upper triangular operator is diagonal, and the spectral theorem follows.**

**Theorem (the Schur form).** Every $A\in\mathsf{M}_4(\mathbb{C})$ admits a unitary $U$ such that
$$
U^{\dagger}AU=T
$$
is upper triangular.

*Proof.* Induction on the dimension. The characteristic polynomial has a root $\lambda$, so there is a unit eigenvector $v_1$ with $Av_1=\lambda v_1$. Extend $v_1$ to an orthonormal basis $v_1,\dots,v_4$ of $V$ (Gram–Schmidt). In this basis the matrix of $A$ is block upper triangular with the $1\times1$ block $\lambda$ and a $3\times3$ block $A_1$ acting on the orthogonal complement of $v_1$: the first column is $(\lambda,0,0,0)^{\mathsf T}$. By induction $A_1=U_1T_1U_1^{\dagger}$ with $U_1$ unitary and $T_1$ upper triangular of size three. Extending $U_1$ by the vector $v_1$ gives a unitary $U$ with $U^{\dagger}AU$ upper triangular.

**Lemma (normal triangular implies diagonal).** If $T$ is upper triangular and normal, $T^{\dagger}T=TT^{\dagger}$, then $T$ is diagonal.

*Proof.* Compare the diagonal entries of $T^{\dagger}T$ and $TT^{\dagger}$. The $(1,1)$ entry of $T^{\dagger}T$ is $\sum_{\nu}\lvert T_{1\nu}\rvert^2$ and that of $TT^{\dagger}$ is $\lvert T_{11}\rvert^2$; equality gives $T_{1\nu}=0$ for $\nu>1$. Inductively, if the first $k-1$ rows are diagonal, the $(k,k)$ entries give $\sum_{\nu\geq k}\lvert T_{k\nu}\rvert^2=\lvert T_{kk}\rvert^2$, hence $T_{k\nu}=0$ for $\nu>k$. Thus every off-diagonal entry vanishes.

**Theorem (the spectral theorem for normal operators).** Let $A\in\mathsf{M}_4(\mathbb{C})$ be normal. There is a unitary $U$ and a diagonal $D$ such that
$$
A=UDU^{\dagger};
$$
equivalently, $V$ has an orthonormal basis of eigenvectors of $A$. The diagonal entries $\lambda_\mu$ are the eigenvalues, and $D$ is unique up to their order.

*Proof.* By Schur, $A=UTU^{\dagger}$ with $U$ unitary and $T$ upper triangular. Normality is invariant under unitary conjugation: $T^{\dagger}T=U^{\dagger}A^{\dagger}UU^{\dagger}AU=U^{\dagger}A^{\dagger}AU=U^{\dagger}AA^{\dagger}U=TT^{\dagger}$. By the lemma $T$ is diagonal, $T=D$. The columns of $U$ are eigenvectors: $Au_\mu=\lambda_\mu u_\mu$. The diagonal entries are the eigenvalues by the characteristic polynomial, and their order is the order of the columns.

**Corollary (the four spectra).** In the spectral theorem:
- if $A$ is Hermitian, the eigenvalues $\lambda_\mu$ are real;
- if $A$ is skew-Hermitian, they are purely imaginary;
- if $A$ is unitary, they have modulus one;
- if $A$ is positive, they are nonnegative.

*Proof.* In the diagonal form $D$, the conditions read $D=D^{\dagger}$, $D=-D^{\dagger}$, $D^{\dagger}D=I$ and $D=D^{\dagger}$ with entries $\geq0$, that is $\lambda_\mu=\bar\lambda_\mu$, $\lambda_\mu=-\bar\lambda_\mu$, $\lvert\lambda_\mu\rvert=1$ and $\lambda_\mu\in[0,\infty)$.

**Remark (the spectral projections).** For a normal $A$ with distinct eigenvalues $\alpha_1,\dots,\alpha_r$ and eigenspaces $E_j$, let $P_j$ be the orthogonal projection onto $E_j$. Then
$$
A=\sum_{\mu=1}^4\lambda_\mu\,u_\mu u_\mu^{\dagger}=\sum_{j=1}^r\alpha_jP_j,
\qquad P_jP_k=\delta_{jk}P_j,\quad P_j^{\dagger}=P_j,\quad \sum_jP_j=I.
$$
**The operator is a linear combination of pairwise orthogonal projections with the eigenvalues as coefficients**; two normal operators commute exactly when their projections commute.

## Orthogonal Projections and Subspaces

**The orthogonal projections are the Hermitian idempotents; they correspond to the complex subspaces, and their ranks are the dimensions.**

**Definition.** An operator $P$ is an **orthogonal projection** when
$$
P^2=P,\qquad P^{\dagger}=P.
$$
The **range** of $P$ is $\operatorname{im}P$, and its **rank** is $\operatorname{tr}P$.

**Theorem (the correspondence with subspaces).** For every complex subspace $W\subset\mathbb{C}^4$ there is a unique orthogonal projection $P_W$ with range $W$, and every orthogonal projection is $P_W$ for a unique $W$. In an orthonormal basis adapted to $W\oplus W^{\perp}$, the matrix of $P_W$ is $\operatorname{diag}(1,\dots,1,0,\dots,0)$ with $\dim W$ ones. The map $W\mapsto P_W$ is a bijection between the complex subspaces and the orthogonal projections.

*Proof.* Define $P_W$ by $P_W(w+w')=w$ for $w\in W$, $w'\in W^{\perp}$. The map is linear, idempotent, has range $W$ and kernel $W^{\perp}$, and is Hermitian because $H(P_WQ,R)=H(w_Q,w_R)=H(Q,P_WR)$ for $Q=w_Q+w'_Q$ and $R=w_R+w'_R$. It is unique: if $P$ is an orthogonal projection with range $W$, then $P$ fixes $W$ and its kernel is $W^{\perp}$ (for $Q\in W^{\perp}$ and $R\in W$, $H(Q,R)=H(PQ,R)=H(Q,PR)=0$), so $P=P_W$. The matrix in an adapted orthonormal basis is diagonal with ones on $W$.

**Corollary (the rank of a projection).** An orthogonal projection has $\operatorname{tr}P=\dim\operatorname{im}P\in\{0,1,2,3,4\}$, and $P^{\perp}=I-P$ is the orthogonal projection onto $W^{\perp}$, of rank $4-\dim W$.

*Proof.* In the adapted basis $P$ is diagonal with $\dim W$ ones, so the trace is the dimension; $I-P$ is Hermitian, idempotent and has range $W^{\perp}$.

**Remark (projections and flags).** A complete flag $0\subset L_1\subset L_2\subset L_3\subset\mathbb{C}^4$ is the same thing as a chain of orthogonal projections
$$
0=P_0\leq P_1\leq P_2\leq P_3\leq P_4=I,
$$
with $\operatorname{rank}P_k=k$, where $P_k=P_{L_k}$ and the inclusions mean $P_kP_l=P_k$ for $k\leq l$. The differences $P_k-P_{k-1}$ are rank-one orthogonal projections onto the successive one-dimensional quotients in an orthonormal basis. The subspaces and the flags are *The Subspaces of $\mathbb{C}^4$*.

## The Decomposition of an Operator

**Every operator is the sum of a Hermitian and a skew-Hermitian part; the Hermitian part is the real part and the skew-Hermitian part is the imaginary part.**

**Theorem (the two parts).** Every $A\in\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ is uniquely
$$
A=H+iK,\qquad H=\tfrac12(A+A^{\dagger}),\quad K=\tfrac1{2i}(A-A^{\dagger}),
$$
with $H$ and $K$ Hermitian. The two parts are orthogonal for the real part of the Hilbert–Schmidt form.

*Proof.* $H$ and $K$ are Hermitian because $(A^{\dagger})^{\dagger}=A$; $H+iK=\tfrac12(A+A^{\dagger})+\tfrac12(A-A^{\dagger})=A$; uniqueness follows because if $A$ is both Hermitian and skew-Hermitian it is zero. For the orthogonality, $\langle\!\langle H,iK\rangle\!\rangle=\operatorname{tr}((iK)^{\dagger}H)=-i\operatorname{tr}(KH)$, and $\operatorname{tr}(KH)$ is real because $\overline{\operatorname{tr}(KH)}=\operatorname{tr}(K^{\dagger}H^{\dagger})=\operatorname{tr}(KH)$ using cyclicity of the trace. Hence $\langle\!\langle H,iK\rangle\!\rangle$ is purely imaginary and its real part vanishes; the Hermitian and skew-Hermitian spaces are orthogonal for the real part of the Hilbert–Schmidt form. The real dimension of the space is $16+16=32$, that of $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$.

**Remark (the real and imaginary parts of the matrix).** In the complex basis, $H=\tfrac12(A+\bar A^{\mathsf T})$ and $iK=\tfrac12(A-\bar A^{\mathsf T})$. **The decomposition is the operator version of the splitting of a complex matrix into its Hermitian and skew-Hermitian parts**; it is the same decomposition as the splitting of a complex number into real and imaginary parts, at the level of matrices.

## Summary

- The standard Hermitian form $H(Q,R)=\sum_\mu Q_\mu\bar R_\mu$ is positive definite and defines the adjoint $A^{\dagger}$ through $H(AQ,R)=H(Q,A^{\dagger}R)$; in coordinates $A^{\dagger}=\bar A^{\mathsf T}$.
- $(A+B)^{\dagger}=A^{\dagger}+B^{\dagger}$, $(\lambda A)^{\dagger}=\bar\lambda A^{\dagger}$, $(AB)^{\dagger}=B^{\dagger}A^{\dagger}$, $A^{\dagger\dagger}=A$; the Hilbert–Schmidt form is positive definite.
- The Hermitian and skew-Hermitian operators form real spaces of dimension $16$ each; every operator splits uniquely as $H+K$.
- The unitary group $\mathrm{U}(4)$ has real dimension $16$, is compact and connected, and $\mathrm{SU}(4)$ has real dimension $15$.
- Every normal operator is unitarily diagonalisable: $A=UDU^{\dagger}$; Hermitian, skew-Hermitian, unitary and positive operators have real, purely imaginary, unit-modulus and nonnegative spectra respectively.
- The orthogonal projections are the Hermitian idempotents and correspond bijectively to the complex subspaces; a complete flag is a chain of projections.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H(Q,R)=\sum_\mu Q_\mu\bar R_\mu$ | the standard Hermitian form |
| $A^{\dagger}=\bar A^{\mathsf T}$ | the adjoint, the conjugate transpose |
| $\mathrm{U}(4),\mathrm{SU}(4)$ | the unitary and special unitary groups |
| $\langle\!\langle A,B\rangle\!\rangle=\operatorname{tr}(B^{\dagger}A)$ | the Hilbert–Schmidt form |
| $P_W$ | the orthogonal projection onto $W$ |
| $A=UDU^{\dagger}$ | the spectral form of a normal operator |
| $A=H+iK$ | the Hermitian–skew-Hermitian decomposition |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Sesquilinear Forms on $\mathbb{C}^4$](the-sesquilinear-forms-on-c4.html), for the general forms, the inertia and the unitary group.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the standard forms.
- [The Endomorphisms of $\mathbb{C}^4$](the-endomorphisms-of-c4.html), for the matrix algebra and the groups.
- [The Singular Value Decomposition of the Operators on $\mathbb{C}^4$](the-singular-value-decomposition-of-the-operators-on-c4.html), for the decomposition that uses the spectral theorem for $A^{\dagger}A$.
