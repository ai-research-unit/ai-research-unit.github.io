# __The Adjoint and the Spectral Theorem on $\mathbb{C}^{3}$__

## Introduction

This article treats the adjoint of a complex-linear operator on $\mathbb{C}^{3}$ relative to the standard Hermitian form, the classes of Hermitian, skew-Hermitian, unitary and normal operators, orthogonal projections, the spectral theorem for normal operators, and the spectral decomposition.

The space and the basis are *The Complex Three-Dimensional Space*; the Hermitian form is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*; the operators are *The Endomorphisms of $\mathbb{C}^{3}$*; the general sesquilinear forms are *The Sesquilinear Forms on $\mathbb{C}^{3}$*. The general theory is *The Adjoint* and *The Spectral Theorem*.

**The spectral theorem is the exact statement that over $\mathbb{C}$ every normal operator is unitarily diagonalisable.** The space $\mathbb{C}^{3}$ carries the standard Hermitian form $H(Q,R)=\sum_j Q_j\bar R_j$; the adjoint is $A^{\dagger}$, and the four classes are the Hermitian, skew-Hermitian, unitary and normal operators. A normal operator has an orthonormal basis of eigenvectors; a Hermitian operator has real eigenvalues, a skew-Hermitian operator pure imaginary eigenvalues, and a unitary operator eigenvalues of modulus one.

## The Adjoint

**The adjoint is the unique operator representing the conjugate-linear slot of the standard Hermitian form; its matrix is the conjugate transpose.**

**Definition.** Let $A:V\to V$ be complex-linear. The **adjoint** $A^{\dagger}:V\to V$ is the unique complex-linear operator such that
$$
H(AQ,R)=H(Q,A^{\dagger}R)\qquad\text{for all }Q,R\in V.
$$

**Proposition (the matrix).** In the standard basis the matrix of $A^{\dagger}$ is
$$
A^{\dagger}=\overline{A^{\mathsf T}}=\bar A^{\mathsf T}.
$$

*Proof.* Write $H(Q,R)=Q^{\mathsf T}\bar R$. The defining identity becomes
$$
(AQ)^{\mathsf T}\bar R=Q^{\mathsf T}\overline{A^{\dagger}R}
\quad\Longleftrightarrow\quad
Q^{\mathsf T}A^{\mathsf T}\bar R=Q^{\mathsf T}\overline{A^{\dagger}}\,\bar R
$$
for all $Q,R$, hence $A^{\mathsf T}=\overline{A^{\dagger}}$, that is $A^{\dagger}=\overline{A^{\mathsf T}}$.

**Proposition (the rules).** For complex-linear $A,B$ and $\lambda\in\mathbb{C}$:
$$
(A+B)^{\dagger}=A^{\dagger}+B^{\dagger},\quad
(\lambda A)^{\dagger}=\bar\lambda A^{\dagger},\quad
(AB)^{\dagger}=B^{\dagger}A^{\dagger},\quad
(A^{\dagger})^{\dagger}=A,\quad
(A^{\dagger})^{-1}=(A^{-1})^{\dagger}
$$
when $A$ is invertible. If $A$ is real in the standard basis, then $A^{\dagger}=A^{\mathsf T}$.

*Proof.* Each identity follows from the defining formula and the matrix expression: $(AB)^{\dagger}=\overline{(AB)^{\mathsf T}}=\bar B^{\mathsf T}\bar A^{\mathsf T}=B^{\dagger}A^{\dagger}$, and the others directly.

## The Four Classes of Operators

**An operator is Hermitian, skew-Hermitian, unitary or normal according to its relation with its adjoint; the matrices satisfy the corresponding algebraic identities.**

**Definition.** A complex-linear operator $A$ is:
- **Hermitian** (or self-adjoint) when $A^{\dagger}=A$;
- **skew-Hermitian** when $A^{\dagger}=-A$;
- **unitary** when $A^{\dagger}A=AA^{\dagger}=I$;
- **normal** when $AA^{\dagger}=A^{\dagger}A$.

**Proposition (the matrix criteria).** The four conditions read:
$$
G=G^{\dagger},\qquad G=-G^{\dagger},\qquad G^{\dagger}G=I_3,\qquad GG^{\dagger}=G^{\dagger}G.
$$
The Hermitian matrices form a real space of dimension $9$, the skew-Hermitian matrices a real space of dimension $9$, and the unitary group $\mathrm{U}(3)$ has real dimension $9$.

*Proof.* The matrix of $A^{\dagger}$ is $\bar A^{\mathsf T}$. A Hermitian matrix has three real diagonal entries and three complex entries above the diagonal, giving $3+6=9$ real parameters; a skew-Hermitian matrix has three imaginary diagonal entries and the same three complex entries, again $9$. For the unitary group, $A^{\dagger}A=I_3$ is nine real equations on the eighteen real coordinates, with differential the skew-Hermitian matrices of real dimension $9$; hence the group has real dimension $9$.

**Proposition (the real and imaginary parts).** Every complex-linear $A$ is uniquely
$$
A=H+K,\qquad H=\tfrac12(A+A^{\dagger}),\quad K=\tfrac12(A-A^{\dagger}),
$$
with $H$ Hermitian and $K$ skew-Hermitian; in matrices, $H$ receives the Hermitian part of $\bar A^{\mathsf T}$ and $K$ the skew-Hermitian part.

*Proof.* The two parts satisfy $H^{\dagger}=H$ and $K^{\dagger}=-K$, and the sum is $A$; uniqueness follows because a matrix that is both Hermitian and skew-Hermitian vanishes.

**Proposition (normal against Hermitian).** Every Hermitian, skew-Hermitian and unitary operator is normal; a normal operator is Hermitian exactly when all its eigenvalues are real, skew-Hermitian exactly when all its eigenvalues are pure imaginary, and unitary exactly when all its eigenvalues have modulus one.

*Proof.* The implications from the definitions are immediate: $A=A^{\dagger}$ implies $AA^{\dagger}=A^2=A^{\dagger}A$, $A=-A^{\dagger}$ implies $AA^{\dagger}=-A^2=A^{\dagger}A$, and $A^{\dagger}A=I$ commutes with $A$. The converse statements follow from the spectral theorem below by inspecting the diagonal eigenvalues.

## Orthogonal Projections

**A projection onto a subspace is orthogonal when it is Hermitian; the finite-dimensional space decomposes as the range plus the orthogonal complement.**

**Definition.** A **projection** is an operator $P$ with $P^2=P$. It is **orthogonal** when $P^{\dagger}=P$, and the **orthogonal projection onto a subspace** $W$ is the operator $P_W$ sending $Q$ to the unique $w\in W$ with $Q-w\perp W$.

**Proposition (orthogonal projection).** For every subspace $W\subset\mathbb{C}^{3}$, the orthogonal projection $P_W$ exists, is Hermitian and idempotent, has range $W$ and kernel $W^{\perp}$, and is the unique orthogonal projection with that range. If $u_1,\dots,u_k$ is an orthonormal basis of $W$, then
$$
P_W=\sum_{j=1}^{k}u_ju_j^{\dagger},
$$
and $P_{W^{\perp}}=I-P_W$.

*Proof.* The decomposition $V=W\oplus W^{\perp}$ follows from the positive definiteness of $H$: the minimum of $\lVert Q-w\rVert$ is attained at the orthogonal foot. In an orthonormal basis the map $Q\mapsto\sum_j u_jH(u_j,Q)$ has the stated formula and matrix $\sum_j u_ju_j^{\dagger}$; it is Hermitian and idempotent, and its range is $W$. If $P$ is an orthogonal projection with range $W$, then $P$ is the identity on $W$ and vanishes on $W^{\perp}$, hence equals $P_W$.

**Remark (the rank-one projection).** For a unit vector $u$, the rank-one projection onto the line $\mathbb{C}u$ is $P_u=uu^{\dagger}$, with $P_uQ=u\,H(u,Q)$; its matrix entries are $u_j\bar u_k$.

## The Spectral Theorem

**Every normal operator on $\mathbb{C}^{3}$ is unitarily diagonalisable: there is an orthonormal basis of eigenvectors. Hermitian, skew-Hermitian and unitary operators are normal.**

**Theorem (the spectral theorem).** Let $A$ be a complex-linear operator on $\mathbb{C}^{3}$. The following are equivalent:
1. $A$ is normal: $AA^{\dagger}=A^{\dagger}A$;
2. $A$ has an orthonormal basis of eigenvectors;
3. there are a unitary matrix $U$ and a diagonal matrix $D$ with $A=UDU^{\dagger}$.

Moreover, in the decomposition $A=UDU^{\dagger}$ the diagonal entries of $D$ are the eigenvalues of $A$, and $U$ is any matrix whose columns are a corresponding orthonormal eigenbasis.

*Proof.* The implication (2)$\Rightarrow$(3)$\Rightarrow$(1) is immediate by multiplication: if the columns of $U$ are orthonormal, then $U^{\dagger}U=I$ and $A=UDU^{\dagger}$ gives $AA^{\dagger}=UD\bar D U^{\dagger}=A^{\dagger}A$. For (1)$\Rightarrow$(2), apply Schur's unitary triangularisation: there is unitary $U$ with $T=U^{\dagger}AU$ upper triangular. The normality of $A$ is preserved by unitary conjugation, and an upper triangular normal matrix is diagonal: the off-diagonal entries of $TT^{\dagger}$ and $T^{\dagger}T$ on the diagonal and first superdiagonal are $\sum_{k>i}\lvert T_{ik}\rvert^2$ and $\lvert T_{i,i+1}\rvert^2$, so all off-diagonal entries vanish. The columns of $U$ are then an orthonormal eigenbasis.

**Corollary (Hermitian operators).** A Hermitian operator has real eigenvalues, is unitarily diagonalisable with a diagonal matrix of real eigenvalues, and satisfies $A=UDU^{\dagger}$ with $D=D^{\dagger}=D$ real diagonal.

*Proof.* If $AQ=\lambda Q$ with $Q\neq0$, then $\lambda H(Q,Q)=H(AQ,Q)=H(Q,AQ)=\bar\lambda H(Q,Q)$, so $\lambda=\bar\lambda$ since $H(Q,Q)>0$. The spectral theorem gives the eigenbasis.

**Corollary (skew-Hermitian and unitary operators).** A skew-Hermitian operator has pure imaginary eigenvalues and a unitary eigenbasis; a unitary operator has eigenvalues of modulus one and is unitarily diagonalisable. The exponential maps skew-Hermitian operators to unitary operators by $A\mapsto e^{A}$.

*Proof.* For skew-Hermitian $A$, $iA$ is Hermitian, so its eigenvalues are real and those of $A$ are purely imaginary. For unitary $A$, an eigenvector $Q$ with eigenvalue $\lambda$ gives $H(Q,Q)=H(AQ,AQ)=\lvert\lambda\rvert^2H(Q,Q)$, hence $\lvert\lambda\rvert=1$; the spectral theorem gives the diagonal form. For the exponential, the unitary matrix $U$ diagonalises $A$ with pure imaginary eigenvalues $i\theta_j$, and $e^{A}=U\operatorname{diag}(e^{i\theta_j})U^{\dagger}$ is unitary.

**Corollary (the spectral decomposition).** For a normal operator with distinct eigenvalues $\lambda_1,\dots,\lambda_r$ and orthogonal projections $P_j$ onto the eigenspaces $E_{\lambda_j}$,
$$
A=\sum_{j=1}^{r}\lambda_jP_j,\qquad P_jP_k=\delta_{jk}P_j,\qquad P_j^{\dagger}=P_j,\qquad \sum_{j=1}^{r}P_j=I.
$$
The projections are mutually orthogonal and form a resolution of the identity.

*Proof.* The eigenspaces of a normal operator for distinct eigenvalues are orthogonal: if $AQ=\lambda Q$ and $AR=\mu R$, then $(\lambda-\bar\mu)H(Q,R)=H(AQ,R)-H(Q,AR)=0$ using $A^{\dagger}R=\bar\mu R$, so $H(Q,R)=0$ when $\lambda\neq\mu$. The spectral theorem gives
$$
A=\sum_j\lambda_jP_j,
$$
because $P_j$ is the projection onto the span of the eigenbasis vectors with eigenvalue $\lambda_j$; the identities follow from the orthonormality of the eigenbasis.

## Summary

- The adjoint is defined by $H(AQ,R)=H(Q,A^{\dagger}R)$ and has matrix $A^{\dagger}=\bar A^{\mathsf T}$.
- Hermitian, skew-Hermitian, unitary and normal operators correspond to $A^{\dagger}=A$, $A^{\dagger}=-A$, $A^{\dagger}A=I_3$ and $AA^{\dagger}=A^{\dagger}A$.
- Orthogonal projections are the Hermitian idempotents $P_W=\sum_{j=1}^{k}u_ju_j^{\dagger}$.
- Every normal operator is unitarily diagonalisable, $A=UDU^{\dagger}$; Hermitian eigenvalues are real, skew-Hermitian eigenvalues pure imaginary, unitary eigenvalues of modulus one.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A^{\dagger}=\bar A^{\mathsf T}$ | the adjoint relative to $H$ |
| $A=A^{\dagger}$, $A=-A^{\dagger}$ | Hermitian, skew-Hermitian |
| $A^{\dagger}A=I_3$ | unitary |
| $AA^{\dagger}=A^{\dagger}A$ | normal |
| $P_j$ | the orthogonal projection onto an eigenspace |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Sesquilinear Forms on $\mathbb{C}^{3}$](the-sesquilinear-forms-on-c3.html), for the sesquilinear forms and the Hermitian form.
- [The Singular Value Decomposition of the Operators on $\mathbb{C}^{3}$](the-singular-value-decomposition-of-the-operators-on-c3.html), for the singular value decomposition.
- [The Classical Groups of $\mathbb{C}^{3}$](the-classical-groups-of-c3.html), for the unitary group.
