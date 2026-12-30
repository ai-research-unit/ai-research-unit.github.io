# __The Adjoints, the Polar Decomposition and the Symmetric–Antisymmetric Parts of an Operator__

## Introduction

The operator space of the reduced biquaternion algebra is $V=\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)$ in the idempotent frame (see *The Endomorphisms of the Reduced Biquaternion Algebra*). On $V$ there are several **adjoint structures**: the conjugate transpose $F\mapsto F^{*}$, the transpose $F\mapsto F^{T}$, and the entrywise conjugation; the trace forms $\operatorname{tr}(X^{*}Y)$ and $\operatorname{tr}(XY)$; and, for an operator $F$, the **symmetric–antisymmetric** and the **Hermitian–anti-Hermitian** decompositions. This article develops these structures and the two polar decompositions of an operator.

**The results.**
1. **The two trace forms.** On $V=M_2(\mathbb C)$: the Hermitian form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ (positive definite, real dimension $8$) and the symmetric bilinear form $b(X,Y)=\operatorname{tr}(XY)$ (nondegenerate, with $b(X,X)=\operatorname{tr}(X^{2})$). The adjoint of $X$ for $\langle\cdot,\cdot\rangle$ is $X^{*}$; the adjoint of left multiplication $L_P$ for $b$ is right multiplication $R_P$: $b(L_PX,Y)=b(X,R_PY)$.
2. **The three involutions.** The maps $\sigma_{*}(F)=F^{*}$ (antilinear), $\sigma_{T}(F)=F^{T}$ ($\mathbb C$-linear), $\sigma_{\bar{\cdot}}(F)=\bar F$ (antilinear) are involutions of $V$ commuting with each other; $\sigma_{*}=\sigma_{T}\circ\sigma_{\bar{\cdot}}$.
3. **The symmetric–antisymmetric decomposition.** $V=T\oplus A$ with $T=\{F^{T}=F\}$ of complex dimension $3$ and $A=\{F^{T}=-F\}=\mathbb C J_0$ of complex dimension $1$; the two summands are orthogonal for the trace form $\operatorname{tr}(XY)$.
4. **The Hermitian–anti-Hermitian decomposition.** $V=H\oplus K$ (real) with $H=\{F^{*}=F\}$ and $K=\{F^{*}=-F\}=iH$, real dimensions $4+4$; $K=\mathfrak u(2)$.
5. **The adjoints of the two-sided operators.** $(T_{P,Q})^{*}=T_{P^{*},Q^{*}}$; the adjoint of $T_{P,Q}$ for the bilinear trace pairing is $T_{Q,P}$.
6. **The symmetric and antisymmetric parts of an operator.** $F=\tfrac12(F+F^{T})+\tfrac12(F-F^{T})$ and $F^{T}=\tfrac12(F+F^{T})-\tfrac12(F-F^{T})$; the antisymmetric part is a multiple of $J_0$, with $J_0^{2}=-I$; the antisymmetric part has rank $0$ or $2$.
7. **The polar decompositions.** Every invertible $F$ is $F=W|F|$ with $W\in U(2)$ and $|F|=(F^{*}F)^{1/2}$ Hermitian positive definite; and $F=EP$ with $E\in O(2,\mathbb C)$ ($E^{T}E=I$) and $P=(F^{T}F)^{1/2}$ symmetric positive definite. Both decompositions are unique.
8. **The polar data and the singular values.** The eigenvalues of $|F|$ are the singular values $\sigma_1\ge\sigma_2$; the eigenvalues of $P$ are the same; $W$ and $E$ differ by the polar decomposition of $E$ itself: $E = W\,W_{\mathrm s}$ with $W_{\mathrm s}$ the unitary part of $(F^{T}F)^{1/2}|F|^{-1}$.
9. **The two-sided operators and the transpose form.** For the form $s(X,Y)=\operatorname{tr}(X^{T}Y)$ the adjoint of $T_{P,Q}$ is $T_{P^{T},Q^{T}}$; $T_{P,Q}$ is $s$-symmetric iff $P$ and $Q$ are symmetric.
10. **The comparison with the operator space.** On $\operatorname{End}(V)=M_4(\mathbb C)$ the identical structures hold with the sizes $4$: the transpose-symmetric part of dimension $10$, the antisymmetric part of dimension $6$; the polar decompositions with $U(4)$ and $O(4,\mathbb C)$.

**The warning.** There are three different "adjoints" in play: the Hermitian adjoint $F^{*}$ (for $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$), the transpose $F^{T}$ (for the bilinear form and for the orthogonal group), and the adjoint of an **operator** (a map on $V$ or a map on $A$). The theorem statements must say which.

**The boundaries.** The endomorphism algebra: *The Endomorphisms of the Reduced Biquaternion Algebra*; the SVD: *The SVD Decomposition of Endomorphisms of the Reduced Biquaternion Algebra*; the two-sided operators: *The Two-Sided Operators of the Operator Space and the Segre Cone*; the structures of the operators: *Classification of the Structures of the Operators of the Reduced Biquaternion Algebra*; the forms of the algebra: *The Sesquilinear Forms on the Reduced Biquaternion Space*.

**Notation.** $A=\mathbb B_{\mathrm{red}}$; $V=M_2(\mathbb C)$ in the idempotent frame; $F^{*}=\bar F^{T}$; $F^{T}$; $\bar F$; $J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$; $T=\{F^{T}=F\}$; $A_{\mathrm a}=\{F^{T}=-F\}$; $H=\{F^{*}=F\}$; $K=\{F^{*}=-F\}$; $T_{P,Q}(X)=PXQ$.

## The Trace Forms and the Adjoints

**Definition (the two forms).** On $V=M_2(\mathbb C)$:
$$
\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)\quad(\text{Hermitian, positive definite}),\qquad b(X,Y)=\operatorname{tr}(XY)\quad(\text{bilinear, symmetric, nondegenerate}).
$$

**Theorem (the properties of the two forms).** $\langle\cdot,\cdot\rangle$ is a Hermitian form with $\langle X,X\rangle=\sum_{\sigma\tau}|x_{\sigma\tau}|^{2}>0$ for $X\neq0$; $b$ is a symmetric nondegenerate bilinear form with $b(X,Y)=b(Y,X)$ and $b(X,X)=x_{++}^{2}+2x_{+-}x_{-+}+x_{--}^{2}$; the two forms are related by $b(X,X)=\operatorname{tr}(X^{T}X)$.

*Proof.* The formula for $\langle X,X\rangle$ is the Euclidean norm of $\mathbb C^{4}$; $b$ is symmetric and nondegenerate since $\operatorname{tr}(XY)=0$ for all $Y$ forces $X=0$ ($Y$ ranging over the matrix units); the computation of $\operatorname{tr}(X^{2})=\sum x_{\sigma\tau}x_{\tau\sigma}$.

**Theorem (the adjoint for the Hermitian form is $X^{*}$).** For all $X,Y\in V$: $\langle FX,Y\rangle=\langle X,F^{*}Y\rangle$; the adjoint of the left multiplication $L_F$ is $L_{F^{*}}$: $\langle L_FX,Y\rangle=\langle X,L_{F^{*}}Y\rangle$ (Note that the adjoint of $L_F$ as an operator on the Hilbert space $V$ is $L_{F^{*}}$ since $V=M_2$ carries the Hilbert–Schmidt form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$).

*Proof.* $\langle L_FX,Y\rangle=\operatorname{tr}((FX)^{*}Y)=\operatorname{tr}(X^{*}F^{*}Y)=\langle X,L_{F^{*}}Y\rangle$.

**Theorem (the adjoint for the bilinear form).** For $b(X,Y)=\operatorname{tr}(XY)$: $b(L_FX,Y)=b(X,R_FY)$: the adjoint of the left multiplication is the right multiplication by $F$.

*Proof.* $b(FX,Y)=\operatorname{tr}(FXY)=\operatorname{tr}(XYF)=b(X,YF)=b(X,R_FY)$.

**Corollary (the adjoints of the two-sided operators).** For the Hermitian form, $(T_{P,Q})^{*}=T_{P^{*},Q^{*}}$; for the bilinear form $b$, the adjoint of $T_{P,Q}$ is $T_{Q,P}$.

*Proof.* $\langle PXQ,Y\rangle=\operatorname{tr}(Q^{*}X^{*}P^{*}Y)=\operatorname{tr}(X^{*}P^{*}YQ^{*})=\langle X,P^{*}YQ^{*}\rangle$: the adjoint is $X\mapsto P^{*}XQ^{*}$; for $b$: $b(PXQ,Y)=\operatorname{tr}(PXQY)=\operatorname{tr}(XQYP)=b(X,QYP)$: the adjoint is $X\mapsto QXP$.

## The Three Involutions

**Theorem (the involutions).** The three maps of $V$ given by $F\mapsto F^{*}$, $F\mapsto F^{T}$, $F\mapsto\bar F$ are involutions: $(F^{*})^{*}=F$, $(F^{T})^{T}=F$, $\bar F=F$; they commute pairwise, and $\sigma_{*}=\sigma_{T}\circ\sigma_{\bar{\cdot}}$; $\sigma_{*}$ and $\sigma_{\bar{\cdot}}$ are antilinear, $\sigma_{T}$ is $\mathbb C$-linear.

*Proof.* The properties of the conjugate transpose, the transpose and the entrywise conjugation; $(F^{T})\circ(\bar F)=\overline{F^{T}}=F^{*}$.

**Theorem (the fixed spaces of the three involutions).**
- $\operatorname{Fix}(\sigma_{T})=\{F^{T}=F\}$: the symmetric matrices, complex dimension $3$;
- $\operatorname{Fix}(\sigma_{*})=\{F^{*}=F\}$: the Hermitian matrices, real dimension $4$;
- $\operatorname{Fix}(\sigma_{\bar{\cdot}})=\{F=\bar F\}=M_2(\mathbb R)$, real dimension $4$.

*Proof.* $F^{T}=F$ is three linear conditions on the six complex entries of $\operatorname{Sym}_{2}$: $F=\begin{pmatrix}a&b\\b&d\end{pmatrix}$; $F^{*}=F$: $F=\begin{pmatrix}a&b\\\bar b&d\end{pmatrix}$ with $a,d\in\mathbb R$, $b\in\mathbb C$: real dimension $4$; $F=\bar F$: the entries real.

**Theorem (the anti-fixed spaces).**
- $\{F^{T}=-F\}=\mathbb C J_0$, complex dimension $1$;
- $\{F^{*}=-F\}=i\,H$, real dimension $4$;
- $\{F=-\bar F\}=i\,M_2(\mathbb R)$, real dimension $4$.

*Proof.* The antisymmetric matrices are $\begin{pmatrix}0&b\\-b&0\end{pmatrix}=bJ_0$; $F^{*}=-F$ iff $iF$ is Hermitian; $F=-\bar F$ iff $iF$ is real.

## The Symmetric–Antisymmetric Decomposition

**Theorem (the decomposition).** $V=T\oplus A_{\mathrm a}$ with $T$ the symmetric and $A_{\mathrm a}=\mathbb C J_0$ the antisymmetric matrices, $\dim_{\mathbb C}T=3$, $\dim_{\mathbb C}A_{\mathrm a}=1$:
$$
F=\tfrac12(F+F^{T})+\tfrac12(F-F^{T}).
$$
The two summands are orthogonal for $b$ and for $\langle\cdot,\cdot\rangle$.

*Proof.* The projections $\tfrac12(\mathrm{id}+\sigma_{T})$ and $\tfrac12(\mathrm{id}-\sigma_{T})$; $b(X,Y)=\operatorname{tr}(XY)$ with $X$ symmetric and $Y$ antisymmetric: $\operatorname{tr}(XY)=\operatorname{tr}((XY)^{T})=\operatorname{tr}(Y^{T}X^{T})=-\operatorname{tr}(YX)=-\operatorname{tr}(XY)$, so $b(X,Y)=0$; for the Hermitian form: $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ with $X$ symmetric and $Y$ antisymmetric: same computation with the transpose of $X$ replaced by its conjugate transpose: the Hermitian conjugate of a symmetric matrix is symmetric, and $\langle X,Y\rangle=\overline{\operatorname{tr}(X Y^{*})}=-\overline{\operatorname{tr}(XY^{T})}$ hmm: for symmetric $X$ (not Hermitian) and antisymmetric $Y$: $\operatorname{tr}(X^{*}Y)=\operatorname{tr}(\bar X Y)=\overline{\operatorname{tr}(X\bar Y)}$ and $\operatorname{tr}(X\bar Y)=-\operatorname{tr}(\bar Y X)=-\operatorname{tr}(X\bar Y)$: zero. So orthogonal.

**Theorem (the rank of the antisymmetric part).** For $F\in V$, $\operatorname{rank}F_{T}\in\{0,1,2\}$ and $\operatorname{rank}F_{A}\in\{0,2\}$: the antisymmetric part is $aJ_0$ with $J_0$ invertible, $J_0^{2}=-I$.

*Proof.* $J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ has $J_0^{2}=-I$, so its rank is $2$ and the rank of $aJ_0$ is $2$ for $a\neq0$.

**Corollary (the symmetric $2\times2$ matrices).** A symmetric $F\in T$ is $F=\tfrac{\operatorname{tr}F}{2}I+S$ with $S=\begin{pmatrix}a&b\\b&-a\end{pmatrix}$ traceless symmetric; $S^{2}=(a^{2}+b^{2})I$; hence $S$ is diagonalizable with eigenvalues $\pm\sqrt{a^{2}+b^{2}}$ (unless $a=b=0$), and $F$ is diagonalizable unless $\operatorname{tr}F=0$ and $a=b=0$.
*Proof.* The trace decomposition $F=\frac{\operatorname{tr}F}{2}I+(F-\frac{\operatorname{tr}F}{2}I)$; the computation $S^{2}=(a^{2}+b^{2})I$; a matrix satisfying $S^{2}=\lambda I$ with $\lambda\neq0$ has the minimal polynomial dividing $t^{2}-\lambda$ (separable), hence is diagonalizable.


## The Hermitian–Anti-Hermitian Decomposition

**Theorem (the Cartan decomposition).** $V=H\oplus K$ with $H=\{F^{*}=F\}$ and $K=\{F^{*}=-F\}=iH$; the real dimensions are $4+4$; $[K,K]\subset K$, $[K,H]\subset H$, $[H,H]\subset K$; $K=\mathfrak u(2)$ is the Lie algebra of $U(2)$.

*Proof.* $F=\tfrac12(F+F^{*})+\tfrac12(F-F^{*})$; the Lie bracket identities from the involution property of the adjoint.

**Theorem (the intersection of the two decompositions).** $T\cap H$ is the space of real symmetric matrices (real dimension $3$); $A_{\mathrm a}\cap K$ is the real line $\mathbb R J_0$; the two decompositions are transverse in the real sense: $V_{\mathbb R}=T_{\mathbb R}\oplus (A_{\mathrm a})_{\mathbb R}$ and $V_{\mathbb R}=H\oplus K$.

*Proof.* The dimensions: $T\cap H$ = real symmetric ($a,d\in\mathbb R$, $b\in\mathbb R$); $A_{\mathrm a}\cap K$: $bJ_0$ with $b$ real: the condition $(bJ_0)^{*}=-bJ_0$: $J_0^{*}=-J_0$: $-b J_0=-bJ_0$: always; with $b$ complex: $(bJ_0)^{*}=\bar b J_0^{*}=-\bar b J_0$ equals $-bJ_0$ iff $\bar b=b$.

## The Polar Decompositions

**Theorem (the unitary polar decomposition).** Every invertible $F\in V$ is
$$
F=W\,|F|,\qquad |F|=(F^{*}F)^{1/2}\ \text{Hermitian positive definite},\quad W\in U(2),
$$
and the decomposition is unique; for non-invertible $F$, $W$ is a partial isometry and the decomposition holds with $|F|$ positive semidefinite.

*Proof.* $F^{*}F$ is Hermitian positive definite for $F$ invertible; its square root $|F|$ exists, is Hermitian positive definite; $W=F|F|^{-1}$ satisfies $W^{*}W=|F|^{-1}F^{*}F|F|^{-1}=I$; uniqueness: $W= F|F|^{-1}$ determined by $F$. The non-invertible case: replace $|F|^{-1}$ by the pseudoinverse.

**Theorem (the orthogonal polar decomposition).** Every invertible $F\in V$ is
$$
F=E\,P,\qquad P=(F^{T}F)^{1/2}\ \text{symmetric positive definite},\quad E\in O(2,\mathbb C)=\{E:E^{T}E=I\},
$$
and the decomposition is unique.

*Proof.* $F^{T}F$ is symmetric positive definite ($F^{T}F$ is symmetric and $\bar v^{T}F^{T}Fv=\|Fv\|^{2}>0$ for $v\neq0$); $P=(F^{T}F)^{1/2}$ symmetric positive definite; $E=FP^{-1}$ satisfies $E^{T}E=P^{-1}F^{T}FP^{-1}=I$; uniqueness as above.

**Corollary (the two polar phases).** The unitary phase $W$ and the orthogonal phase $E$ are related by the decomposition of $|F|$ and $P$: $E=W(W^{*}E)$ where $W^{*}E$ is unitary; the eigenvalues of $|F|$ and of $P$ are the same, the singular values $\sigma_1,\sigma_2$.

*Proof.* $F=W|F|=EP$ implies $E=W|F|P^{-1}$ and $W^{*}E=|F|P^{-1}$; $(|F|P^{-1})^{*}(|F|P^{-1})=P^{-1}|F|^{2}P^{-1}=P^{-1}(F^{*}F)P^{-1}$: the unitary part of the polar decomposition of the positive matrix; the eigenvalues of $|F|^{2}=F^{*}F$ and of $P^{2}=F^{T}F$ coincide: $\det(tI-F^{T}F)=\det(tI-\overline{F^{*}F})=\det(tI-F^{*}F)$ since the characteristic polynomial has real coefficients.

**Corollary (the determinant and the phases).** $\det F=\det W\,\det|F|=\det E\,\det P$; $|\det W|=1$; $\det E=\pm1$; $\det P=\det|F|=\sigma_1\sigma_2=|\det F|$.
*Proof.* $\det F=\det W\det |F|$ with $|\det W|=1$ since $W$ is unitary; $(\det E)^{2}=\det(E^{T}E)=1$ since $E\in O(2,\mathbb C)$; $\det P=\det|F|$ as the eigenvalues coincide; $\det|F|=\sigma_1\sigma_2=|\det F|$.

## The Symmetry of the Two-Sided Operators

**Theorem (the adjoint of a two-sided operator for $s$).** With $s(X,Y)=\operatorname{tr}(X^{T}Y)$ one has
$$
s(T_{P,Q}X,Y)=s(X,T_{P^{T},Q^{T}}Y).
$$
*Proof.* $s(PXQ,Y)=\operatorname{tr}((PXQ)^{T}Y)=\operatorname{tr}(Q^{T}X^{T}P^{T}Y)=\operatorname{tr}(X^{T}P^{T}YQ^{T})=s(X,P^{T}YQ^{T})$ and $P^{T}YQ^{T}=T_{P^{T},Q^{T}}(Y)$.


**Corollary (the symmetric two-sided operators).** $T_{P,Q}$ is $s$-symmetric iff $P$ and $Q$ are symmetric; the symmetric two-sided operators form the space $T\otimes T$ (complex dimension $9$) of $\operatorname{End}(V)$.
*Proof.* $T_{P^{T},Q^{T}}=T_{P,Q}$ iff $P^{T}=P$ and $Q^{T}=Q$ by the injectivity of $(P,Q)\mapsto T_{P,Q}$; the dimensions: $\dim T=3$, so $\dim(T\otimes T)=9$.

## The Comparison with the Operator Space

**Theorem (the same structures at the operator level).** On $\operatorname{End}(V)=M_4(\mathbb C)$ (complex dimension $16$): the Hermitian trace form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ and the bilinear form $b(X,Y)=\operatorname{tr}(XY)$; the transpose-symmetric part has complex dimension $10=\frac{4\cdot5}{2}$, the antisymmetric part $\frac{4\cdot3}{2}=6$; the polar decompositions hold with $U(4)$ and $O(4,\mathbb C)$; the Hermitian part has real dimension $16$ and the anti-Hermitian part $16$.

*Proof.* The same theorems with $n=4$: symmetric $4\times4$ matrices have dimension $10$, antisymmetric $6$; the proofs are those of the $n=2$ case.

**Corollary (the table of the dimensions).** The dimensions of the parts at the two levels.

| | $V$ ($n=2$) | $\operatorname{End}(V)$ ($n=4$) |
|---|---|---|
| total complex dim | $4$ | $16$ |
| transpose-symmetric | $3$ | $10$ |
| transpose-antisymmetric | $1$ | $6$ |
| Hermitian (real) | $4$ | $16$ |
| anti-Hermitian (real) | $4$ | $16$ |

*Proof.* $\frac{n(n+1)}{2}$ and $\frac{n(n-1)}{2}$.

## Summary

| object | value |
|---|---|
| Hermitian form | $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$; adjoint $X^{*}$ |
| bilinear form | $b(X,Y)=\operatorname{tr}(XY)$; adjoint of $L_F$: $R_F$ |
| adjoints of $T_{P,Q}$ | $T_{P^{*},Q^{*}}$ (Hermitian); $T_{Q,P}$ (bilinear) |
| involutions | $\sigma_{*}=\sigma_{T}\sigma_{\bar{\cdot}}$; fixed spaces: Hermitian, symmetric, real |
| symmetric–antisymmetric | $V=T\oplus\mathbb C J_0$, $\dim 3+1$; orthogonal for both forms |
| Hermitian–anti-Hermitian | $V=H\oplus K$, $K=iH=\mathfrak u(2)$ |
| unitary polar | $F=W|F|$, $|F|=(F^{*}F)^{1/2}$, $W\in U(2)$ |
| orthogonal polar | $F=EP$, $P=(F^{T}F)^{1/2}$, $E\in O(2,\mathbb C)$, $\det E=\pm1$ |
| singular values | eigenvalues of $|F|$ and of $P$: $\sigma_1,\sigma_2$ |
| operator level | $n=4$: symmetric $10$, antisymmetric $6$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $F^{*}$, $F^{T}$, $\bar F$ | conjugate transpose, transpose, conjugate | this article |
| $\sigma_{*}$, $\sigma_{T}$, $\sigma_{\bar{\cdot}}$ | the three involutions | this article |
| $J_0$ | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, the antisymmetric generator | this article |
| $H$, $K$ | Hermitian and anti-Hermitian parts | this article |
| $W$, $E$, $|F|$, $P$ | the polar factors | this article |

## Further Reading

- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (Cambridge University Press, second edition, 2013), for the polar decompositions, the transpose and the Hermitian structures.
- Rajendra Bhatia, *Matrix Analysis* (Springer, 1997), for the polar decomposition and the singular values.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $V=M_2(\mathbb C)$ and the idempotent frame.
- [The SVD Decomposition of Endomorphisms of the Reduced Biquaternion Algebra](the-svd-decomposition-of-endomorphisms-of-the-reduced-biquaternion-algebra.html), for the singular values and the trace form.
- [The Two-Sided Operators of the Operator Space and the Segre Cone](the-two-sided-operators-of-the-operator-space-and-the-segre-cone.html), for $T_{P,Q}$.
- [Classification of the Structures of the Operators of the Reduced Biquaternion Algebra](classification-of-the-structures-of-the-operators-of-the-reduced-biquaternion-algebra.html), for the decomposition of the operator algebra.
- [The Sesquilinear Forms on the Reduced Biquaternion Space](the-sesquilinear-forms-on-the-reduced-biquaternion-space.html), for the adjoint structures at the level of the algebra.
