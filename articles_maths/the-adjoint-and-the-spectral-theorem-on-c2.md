# __The Adjoint and the Spectral Theorem on $\mathbb{C}^{2}$__

## Introduction

This article treats the adjoint of a complex-linear map on $\mathbb C^{2}$ relative to the standard Hermitian form, the classes of normal, Hermitian, skew-Hermitian and unitary operators, the spectral theorem, the polar decomposition and the singular values. The space is *The Complex Two-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$*; the dual and adjoint are *The Dual of $\mathbb{C}^{2}$ and the Sesquilinear Pairing on $\mathbb{C}^{2}$*. The general theory is *The Spectral Theorem* and *Matrix Analysis*.

**Every normal operator on $\mathbb C^{2}$ is unitarily diagonalisable with eigenvalues on the unit circle (unitary), on the real line (Hermitian) or on the imaginary axis (skew-Hermitian); every invertible operator has a polar decomposition $T=UP$ with $U$ unitary and $P$ positive definite. In dimension two the characteristic polynomial is quadratic, so all eigenvalues are explicit.**

## The Adjoint and the Classes of Operators

**The adjoint is defined by $H(TQ,R)=H(Q,T^{\ast}R)$; in the standard basis it is the conjugate transpose of the matrix.**

**Definition.** For $T\in\operatorname{End}_{\mathbb C}(\mathbb C^{2})$ the **adjoint** $T^{\ast}$ is the unique operator with
$$
H(TQ,R)=H(Q,T^{\ast}R)\qquad(Q,R\in\mathbb C^{2}).
$$
If $T$ has matrix $A$ in the standard basis, then $T^{\ast}$ has matrix $A^{*}=\overline{A}^{\mathsf T}$. An operator is **Hermitian** if $T^{\ast}=T$, **skew-Hermitian** if $T^{\ast}=-T$, **unitary** if $T^{\ast}T=I$, and **normal** if $T^{\ast}T=TT^{\ast}$.

**Proposition (the classes).** In dimension $2$:
- $T$ is Hermitian iff its matrix is Hermitian, with real eigenvalues and orthogonal eigenvectors;
- $T$ is unitary iff $A^{*}A=I_{2}$, i.e. the columns of $A$ are an orthonormal basis;
- $T$ is normal iff $A$ commutes with $A^{*}$.

*Proof.* The matrix criterion follows by evaluating $H$ on the standard basis; a Hermitian matrix is diagonalisable by a unitary matrix with real eigenvalues; $A^{*}A=I$ is the column orthonormality condition.

## The Spectral Theorem

**Every normal $2\times2$ matrix is unitarily diagonalisable; the eigenvalues solve a quadratic equation.**

**Theorem (spectral theorem for normal operators).** Let $T$ be normal on $\mathbb C^{2}$. Then there is an orthonormal basis $u_{1},u_{2}$ of eigenvectors with eigenvalues $\lambda_{1},\lambda_{2}\in\mathbb C$:
$$
T=\lambda_{1}u_{1}u_{1}^{\ast}+\lambda_{2}u_{2}u_{2}^{\ast}.
$$
The eigenvalues are the roots of the characteristic polynomial $\lambda^{2}-(\operatorname{tr}T)\lambda+\det T=0$; they are real if $T$ is Hermitian, purely imaginary if $T$ is skew-Hermitian, and of modulus $1$ if $T$ is unitary.

*Proof.* A normal $2\times2$ matrix is unitarily triangularisable (Schur); triangular and normal forces diagonal, hence the orthonormal eigenbasis. The characteristic polynomial is quadratic; the location of the roots follows from $T=T^{\ast}$, $T=-T^{\ast}$ or $T^{\ast}T=I$.

**Corollary (the real and imaginary parts).** Every operator $T$ decomposes uniquely as $T=P+iQ$ with $P,Q$ Hermitian, namely $P=(T+T^{\ast})/2$ and $Q=(T-T^{\ast})/(2i)$; $T$ is normal iff $PQ=QP$.

*Proof.* $P$ and $Q$ are Hermitian by construction; $T^{\ast}T=TT^{\ast}$ expands to $2i(PQ-QP)=0$.

## Polar Decomposition and Singular Values

**Every invertible operator is $T=UP$ with $U$ unitary and $P$ positive definite; the singular values are the absolute values of the eigenvalues of $T$.**

**Theorem (polar decomposition).** If $T\in\operatorname{End}_{\mathbb C}(\mathbb C^{2})$ is invertible, then $T=UP$ with $U$ unitary and $P=(T^{\ast}T)^{1/2}$ positive definite; the decomposition is unique. The eigenvalues of $P$ are the singular values $\sigma_{1}\ge\sigma_{2}>0$ of $T$.

*Proof.* $T^{\ast}T$ is positive definite, so it has a positive square root $P$; set $U=TP^{-1}$; then $U^{\ast}U=P^{-1}T^{\ast}TP^{-1}=I$, so $U$ is unitary. Uniqueness follows from $T^{\ast}T=P^{2}$. The singular values are the eigenvalues of $P$ because $P$ is positive.

**Remark (the $2\times2$ formula).** For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ the singular values satisfy $\sigma_{1}^{2}+\sigma_{2}^{2}=\lVert A\rVert_{F}^{2}=\lvert a\rvert^{2}+\lvert b\rvert^{2}+\lvert c\rvert^{2}+\lvert d\rvert^{2}$ and $\sigma_{1}\sigma_{2}=\lvert\det A\rvert$.

## Summary

- $T^{\ast}$ is defined by $H(TQ,R)=H(Q,T^{\ast}R)$ and has matrix $A^{*}=\overline{A}^{\mathsf T}$; Hermitian, skew-Hermitian, unitary and normal operators are characterised by their matrices.
- Every normal operator on $\mathbb C^{2}$ is unitarily diagonalisable; its eigenvalues are the roots of $\lambda^{2}-(\operatorname{tr}T)\lambda+\det T=0$ and lie on the real line, the imaginary axis or the unit circle according to the class.
- Every invertible operator has a unique polar decomposition $T=UP$ with $U$ unitary and $P>0$; the eigenvalues of $P$ are the singular values.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the carrier.
- [The Dual of $\mathbb{C}^{2}$ and the Sesquilinear Pairing](the-dual-of-c2-and-the-sesquilinear-pairing.html), for the adjoint.
- [The Singular Value Decomposition of the Operators on $\mathbb{C}^{2}$](the-singular-value-decomposition-of-the-operators-on-c2.html), for the singular values.
- *The Spectral Theorem*, for the general theory.
