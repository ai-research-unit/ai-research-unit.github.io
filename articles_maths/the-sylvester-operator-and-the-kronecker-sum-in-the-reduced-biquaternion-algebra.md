# __The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra__

## Introduction

On the operator space $V=\operatorname{End}_{\mathbb C}(A)\cong M_2(\mathbb C)$ (complex dimension $4$) one considers the **Sylvester operator**
$$
S_{P,Q}\colon V\to V,\qquad S_{P,Q}(X)=PX+XQ,
$$
and its companion, the **commutator** $C_P(X)=PX-XP$. Both are two-sided operators in the sense of *The Two-Sided Operators of the Operator Space and the Segre Cone*: $S_{P,Q}=T_{P,\mathrm I}+T_{\mathrm I,Q}$ and $C_P=T_{P,\mathrm I}-T_{\mathrm I,P}$. In the vectorisation, $S_{P,Q}$ is the **Kronecker sum** $Q^{T}\oplus P$ of $Q^{T}$ and $P$.

**The results.**
1. **The Kronecker form.** Under the vectorisation $\operatorname{vec}\colon V\to\mathbb C^{4}$, the Sylvester operator is the Kronecker sum
$$
\operatorname{vec}(PX+XQ)=(Q^{T}\otimes\mathrm I+\mathrm I\otimes P)\operatorname{vec}(X)=(Q^{T}\oplus P)\operatorname{vec}(X).
$$
2. **The spectrum.** If the eigenvalues of $P$ are $\lambda_1,\lambda_2$ and those of $Q$ are $\mu_1,\mu_2$, the eigenvalues of $S_{P,Q}$ are the four sums $\lambda_i+\mu_j$; the spectrum of $S_{P,Q}$ is the sumset of the two spectra (with multiplicities).
3. **The determinant.** $\det S_{P,Q}=\prod_{i,j}(\lambda_i+\mu_j)$, and $S_{P,Q}$ is invertible iff $\operatorname{spec}(P)\cap(-\operatorname{spec}(Q))=\emptyset$; the minus-version $\Phi_{P,Q}(X)=PX-XQ$ is invertible iff $\operatorname{spec}(P)\cap\operatorname{spec}(Q)=\emptyset$, with $\det\Phi_{P,Q}=\prod_{i,j}(\lambda_i-\mu_j)$.
4. **The commutator operator.** $C_P=T_{P,\mathrm I}-T_{\mathrm I,P}$: $\ker C_P=\operatorname{span}\{\mathrm I,P\}$ if $P$ is not scalar (dimension $2$) and $\ker C_P=V$ if $P$ is scalar; the image of $C_P$ is the orthogonal complement of $\ker C_P$ with respect to the trace form $\operatorname{tr}(XY)$.
5. **The skew-adjointness.** For the bilinear trace pairing $\operatorname{tr}(XY)$ one has $\operatorname{tr}(C_P(X)\,Y)=-\operatorname{tr}(X\,C_P(Y))$; for the Hermitian trace form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ and a Hermitian $P=P^{*}$ one has $\langle C_P(X),Y\rangle=-\langle X,C_P(Y)\rangle$: the commutator operator is skew-adjoint.
6. **The commuting families.** $S_{P,Q}$ and $S_{P',Q'}$ commute iff $[P,P']=0$ and $[Q,Q']=0$: $[S_{P,Q},S_{P',Q'}]=S_{[P,P'],[Q,Q']}$ in the sense $[L_P,L_{P'}]=L_{[P,P']}$, $[R_Q,R_{Q'}]=R_{[Q,Q']}$ and $[L_P,R_Q]=0$.
7. **The quadratic operator.** $D_P(Y)=PYP=T_{P,P}$ is the composition $L_PR_P$; its spectrum is $\{\lambda_i\lambda_j:i,j\in\{1,2\}\}$; and $\Phi_{P,\mathrm I}(X)=(P-\mathrm I)X$ is invertible iff $1\notin\operatorname{spec}P$.
8. **The algebra tensor product.** $A\otimes A\cong\mathbb C\oplus\mathbb C\oplus\mathbb C\oplus\mathbb C=\mathbb C^{4}$ as a complex algebra, with the four idempotents $f_{\sigma\tau}=e_\sigma\otimes e_\tau$; the Kronecker sum of the two tensor factors acts on it with eigenvalues $a_\sigma+b_\tau$.
9. **The operator level.** On $\operatorname{End}(V)=M_4(\mathbb C)$ the Sylvester operator $X\mapsto PX+XQ$ is vectorised as $Q^{T}\oplus P$ on $\mathbb C^{16}$; its eigenvalues are the $16$ sums of the four eigenvalues of $P$ and the four of $Q$; the kernel of the minus-version has dimension equal to the number of pairs $(i,j)$ with $\lambda_i(P)=\mu_j(Q)$ (when $P,Q$ are diagonalisable).
10. **The comparison.** At the algebra level the Sylvester operator of $A$ itself ($x\mapsto ax+xb$) is the multiplication by $a+b$ (dimension $2$); at the operator space level it has the $4$ eigenvalues $\lambda_i+\mu_j$.

**The warning.** The Sylvester operator is an operator on the operator space; it is not the operator of the algebra. The commutator $C_P$ vanishes on the scalars and on $P$; the kernel of the "minus" Sylvester operator counts the eigenvalues shared by $P$ and $Q$.

**The boundaries.** The two-sided operators: *The Two-Sided Operators of the Operator Space and the Segre Cone*; the endomorphism algebra: *The Endomorphisms of the Reduced Biquaternion Algebra*; the tensor product of the algebras: *Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts*; the adjoints: *The Adjoints, the Polar Decomposition and the Symmetric–Antisymmetric Parts of an Operator*; the regular representation: *End(B_red) as an Algebra: the Regular Representation*.

**Notation.** $A=\mathbb B_{\mathrm{red}}$; $V=M_2(\mathbb C)$ in the idempotent frame; $P,Q\in V$; $S_{P,Q}(X)=PX+XQ$; $\Phi_{P,Q}(X)=PX-XQ$; $C_P=S_{P,-P}=\Phi_{P,P}$; $Q^{T}\oplus P=Q^{T}\otimes\mathrm I+\mathrm I\otimes P$; $\operatorname{spec}P=\{\lambda_1,\lambda_2\}$; $T_{P,Q}(X)=PXQ$.

## The Vectorisation and the Kronecker Sum

**Theorem (the vectorisation identity).** For $P,Q,X\in M_2(\mathbb C)$,
$$
\operatorname{vec}(PX+XQ)=(Q^{T}\otimes\mathrm I+\mathrm I\otimes P)\operatorname{vec}(X),
$$
where $\operatorname{vec}$ is the column-by-column vectorisation $\operatorname{vec}(X)=(x_{11},x_{21},x_{12},x_{22})$.

*Proof.* The standard identity $\operatorname{vec}(PXQ)=(Q^{T}\otimes P)\operatorname{vec}(X)$ with $Q=\mathrm I$ gives $\operatorname{vec}(PX)=(\mathrm I\otimes P)\operatorname{vec}X$, and with $P=\mathrm I$ gives $\operatorname{vec}(XQ)=(Q^{T}\otimes\mathrm I)\operatorname{vec}X$; summing.

**Definition (the Kronecker sum).** For $C,D$ of sizes $m,n$ the Kronecker sum is $C\oplus D=C\otimes\mathrm I_n+\mathrm I_m\otimes D$; here $S_{P,Q}$ is $Q^{T}\oplus P$ on $\mathbb C^{4}$.

**Corollary (the matrix of $S_{P,Q}$).** In the vectorised basis of $V$ the matrix of $S_{P,Q}$ is $Q^{T}\otimes\mathrm I+\mathrm I\otimes P$; in the basis of the matrix units $\{E_{\sigma\tau}\}$ the same operator reads $(S_{P,Q}(E_{\sigma\tau}))_{\sigma\tau}$ with $S_{P,Q}(E) = PE+EQ$.

*Proof.* The vectorisation identity.

**Proposition (the trace and the determinant).** $\operatorname{tr}S_{P,Q}=2\operatorname{tr}P+2\operatorname{tr}Q$; $\det S_{P,Q}=\prod_{i,j}(\lambda_i+\mu_j)$.

*Proof.* $\operatorname{tr}(Q^{T}\otimes\mathrm I)=2\operatorname{tr}Q^{T}=2\operatorname{tr}Q$ and $\operatorname{tr}(\mathrm I\otimes P)=2\operatorname{tr}P$; the eigenvalues of a Kronecker sum are the sums of the eigenvalues of the factors.

## The Spectrum and the Invertibility Criterion

**Theorem (the spectrum of $S_{P,Q}$).** $\operatorname{spec}S_{P,Q}=\{\lambda_i+\mu_j:i,j\in\{1,2\}\}$ counted with multiplicity.

*Proof.* By the vectorisation, $S_{P,Q}$ is similar to $Q^{T}\oplus P$; over $\mathbb C$ the matrices $Q^{T}$ and $P$ are triangularisable (separately: the eigenvalues of $Q^{T}$ are those of $Q$); the matrix $C\otimes\mathrm I+\mathrm I\otimes D$ is upper triangular with diagonal entries $c_i+d_j$ for the triangular forms of $C$ and $D$.

**Theorem (invertibility of the Sylvester operators).** $\Phi_{P,Q}(X)=PX-XQ$ is invertible iff $\operatorname{spec}P\cap\operatorname{spec}Q=\emptyset$; then $\det\Phi_{P,Q}=\prod_{i,j}(\lambda_i-\mu_j)$. $S_{P,Q}$ is invertible iff $\operatorname{spec}P\cap(-\operatorname{spec}Q)=\emptyset$; then $\det S_{P,Q}=\prod_{i,j}(\lambda_i+\mu_j)$.

*Proof.* The eigenvalues of $\Phi_{P,Q}$ are the differences $\lambda_i-\mu_j$: $\Phi_{P,Q}=T_{P,\mathrm I}-T_{\mathrm I,Q}$ has the vectorised form $\mathrm I\otimes P-Q^{T}\otimes\mathrm I$; the same triangular argument. The determinants are the products of the eigenvalues.

**Corollary (the generic case).** For generic $P,Q$ the Sylvester operator is invertible and the equation $PX+XQ=C$ has a unique solution for every $C$; the solution is the finite sum of the "Sylvester series" $\sum(-1)^{k}P^{k}CQ^{-1-k}$ when $Q$ is invertible and the series converges, in general a finite interpolation.

*Proof.* The invertibility criterion holds generically (the product $\prod_{i,j}(\lambda_i+\mu_j)$ is a nonzero polynomial in the coefficients, not identically zero). If $Q$ is invertible and the spectral radii are small in the sense that the series converges, the series $X=\sum_{k\ge0}(-1)^{k}P^{k}CQ^{-k-1}$ satisfies $PX+XQ=C$ by telescoping; in general the solution is the polynomial $X=\sum_{k=0}^{d-1}(-1)^{k}P^{k}CQ^{-k-1}$ read in the interpolation of the inverse of $S_{P,Q}$ (the "Sylvester series" truncated at the degree of the minimal polynomial of $Q^{-1}P$).

## The Commutator Operator

**Definition (the commutator).** $C_P\colon V\to V$, $C_P(X)=PX-XP=\Phi_{P,P}(X)$.

**Theorem (the kernel).** $\ker C_P=\{X:PX=XP\}$ is the centraliser of $P$: if $P$ is scalar, $\ker C_P=V$ (dimension $4$); if $P$ is not scalar, $\ker C_P=\mathbb C\mathrm I\oplus\mathbb C P=\mathbb C[P]$ (dimension $2$).

*Proof.* The centraliser of a nonscalar $2\times2$ matrix is its polynomial algebra $\mathbb C[P]=\operatorname{span}\{I,P\}$: any $X$ commuting with $P$ is a polynomial in $P$ (take the basis of $M_2$ adapted to the Jordan form of $P$).

**Theorem (the image and the orthogonal).** For the trace form $\langle X,Y\rangle_{\mathrm t}=\operatorname{tr}(XY)$ (the bilinear pairing of the algebra, not the Hermitian trace form), $\operatorname{im}C_P=(\ker C_P)^{\perp}$: the commutators span the orthogonal of the centraliser.

*Proof.* $\operatorname{tr}(C_P(X)Y)=\operatorname{tr}((PX-XP)Y)=\operatorname{tr}(X(YP-PY))=-\operatorname{tr}(X\,C_P(Y))$: the adjoint of $C_P$ for the trace pairing is $-C_P$, so the image and the kernel are orthogonal; the dimensions add up ($\dim\ker+\dim\operatorname{im}=4$).

**Theorem (the skew-adjointness of the commutator).** For the Hermitian trace form $\langle X,Y\rangle=\operatorname{tr}(X^{*}Y)$ and a Hermitian $P=P^{*}$: $\langle C_P(X),Y\rangle=-\langle X,C_P(Y)\rangle$: $C_P$ is skew-adjoint.

*Proof.* $\langle C_P(X),Y\rangle=\operatorname{tr}((PX-XP)^{*}Y)=\operatorname{tr}((X^{*}P-PX^{*})Y)=\operatorname{tr}(X^{*}(YP-PY))=-\langle X,C_P(Y)\rangle$ using $P^{*}=P$ and the cyclicity of the trace.

**Corollary (the commutant of the left family, re-seen).** $C_P=0$ for all $P$ iff $X$ is scalar; the joint kernel $\bigcap_P\ker C_P=\mathbb C\mathrm I$.

*Proof.* $X$ commuting with all $P$ is scalar (the centre of $M_2$).

## The Commutator of the One-Sided Families

**Theorem (the commutator table).** With $L_P=T_{P,\mathrm I}$ and $R_Q=T_{\mathrm I,Q}$:
$$
[L_P,L_{P'}]=L_{[P,P']},\qquad [R_Q,R_{Q'}]=-R_{[Q,Q']},\qquad [L_P,R_Q]=0 .
$$

*Proof.* $L_PL_{P'}=L_{PP'}$ and $R_QR_{Q'}=R_{Q'Q}$ by the composition law $T_{P,Q}T_{P',Q'}=T_{PP',Q'Q}$; $L_PR_Q=R_QL_P=T_{P,Q}$.

**Corollary (the commuting Sylvester operators).** $[S_{P,Q},S_{P',Q'}]=L_{[P,P']}-R_{[Q,Q']}$; the operator $S_{P,Q}$ commutes with $S_{P',Q'}$ iff $[P,P']=0$ and $[Q,Q']=0$.

*Proof.* The commutator of sums $L+R$ expanded with the table.

**Corollary (the joint commutant).** The commutant of $\{S_{P,Q}:P,Q\}$ in $\operatorname{End}(V)$ is the scalars $\mathbb C\mathrm{id}_V$.

*Proof.* Taking $P=0$ gives the commutant of the right family; taking $Q=0$ gives that of the left; the intersection is the scalars.

## The Algebra Tensor Product and the Kronecker Sum

**Theorem (the tensor product algebra).** $A\otimes_{\mathbb C}A\cong\mathbb C^{4}$ as a complex algebra, with the four idempotents $f_{\sigma\tau}=e_\sigma\otimes e_\tau$ ($f^{2}=f$, $f\cdot f'=\delta\,f$); $A\otimes A$ is semisimple, commutative, of dimension $4$.

*Proof.* $A\cong\mathbb C\oplus\mathbb C$; the tensor product of split algebras is split: $(\mathbb C\oplus\mathbb C)\otimes(\mathbb C\oplus\mathbb C)\cong\mathbb C^{4}$, and the idempotents $e_\sigma\otimes e_\tau$ are orthogonal and satisfy the multiplication table.

**Corollary (the Kronecker sum acts diagonally on the product algebra).** On $A\otimes A=\mathbb C^{4}$, the Kronecker sum $a\otimes 1+1\otimes b$ acts by the multiplication by the element $a\otimes 1+1\otimes b$, which in the idempotent coordinates has the eigenvalues $a_\sigma+b_\tau$; the Kronecker sum of the two multiplication operators is diagonal in the frame $f_{\sigma\tau}$.

*Proof.* Multiplication by an element of $\mathbb C^{4}$ in the idempotent frame is diagonal with the four coordinates as eigenvalues.

**Corollary (the tensor product of the matrices).** For $P,Q\in M_2(\mathbb C)$, the Kronecker product $Q^{T}\otimes P$ is the operator $T_{P,Q}$ on $V\cong\mathbb C^{2}\otimes\mathbb C^{2}$; the Kronecker sum $Q^{T}\oplus P$ is the Sylvester operator; the Kronecker product is the composition of a left and a right operator.

*Proof.* The vectorisation identity and the product identity $\operatorname{vec}(PXQ)=(Q^{T}\otimes P)\operatorname{vec}X$.

## The Operator Level

**Theorem (the Sylvester operator on the operator space of the operator space).** On $\operatorname{End}(V)=\operatorname{End}(M_2(\mathbb C))\cong M_4(\mathbb C)$ the Sylvester operator $X\mapsto PX+XQ$ (with $P,Q\in\operatorname{End}(V)$) has the vectorised form $Q^{T}\oplus P$ on $\mathbb C^{16}$; its $16$ eigenvalues are the $16$ sums $\lambda_i(P)+\mu_j(Q)$ ($i,j\in\{1,2,3,4\}$).

*Proof.* The same vectorisation with $n=4$.

**Corollary (the kernel dimension of the commutator).** For $P=P'$ the kernel of $C_P$ on $M_4(\mathbb C)$ is the centraliser of $P$ in $M_4$, of dimension $4$ if $P$ is regular (four distinct eigenvalues), $8$ if $P$ has two distinct eigenvalues of multiplicity $2$, etc.

*Proof.* The centraliser dimension formula: for a matrix with eigenvalues of multiplicities $m_1,\dots,m_k$, $\dim\operatorname{centraliser}=\sum m_i^{2}$; for a regular $4\times4$ matrix, $1^2+1^2+1^2+1^2=4$.

**Corollary (the dimension table).** The Sylvester operator at the algebra level is the multiplication by $a+b$ (one eigenvalue $a+b$ on $A$, two coordinates); at the space level it has $4$ eigenvalues $\lambda_i+\mu_j$; at the operator level $16$.

*Proof.* The three cases.

## Summary

| object | value |
|---|---|
| $S_{P,Q}$ | $X\mapsto PX+XQ$; vectorised $Q^{T}\oplus P$ |
| $\Phi_{P,Q}$ | $X\mapsto PX-XQ$; eigenvalues $\lambda_i-\mu_j$ |
| invertibility | $\Phi_{P,Q}$ invertible iff $\operatorname{spec}P\cap\operatorname{spec}Q=\emptyset$; $S_{P,Q}$ iff $\operatorname{spec}P\cap(-\operatorname{spec}Q)=\emptyset$ |
| commutator $C_P$ | kernel $\mathbb C[P]$ (dim $2$ if $P$ nonscalar), image $=(\ker)^{\perp}$ |
| skew-adjointness | $C_P^{*}=-C_P$ for $P$ Hermitian, trace form |
| commutators | $[L_P,L_{P'}]=L_{[P,P']}$, $[R_Q,R_{Q'}]=-R_{[Q,Q']}$, $[L_P,R_Q]=0$ |
| tensor algebra | $A\otimes A\cong\mathbb C^{4}$, idempotents $f_{\sigma\tau}$ |
| Kronecker sum | $a\otimes1+1\otimes b$ has eigenvalues $a_\sigma+b_\tau$ |
| operator level | $M_4(\mathbb C)$, $16$ sums |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $S_{P,Q}$, $\Phi_{P,Q}$ | Sylvester operator and its minus-version | this article |
| $C_P$ | the commutator operator | this article |
| $L_P$, $R_Q$ | left and right operators | *The Two-Sided Operators of the Operator Space and the Segre Cone* |
| $Q^{T}\oplus P$ | Kronecker sum | this article |
| $f_{\sigma\tau}$ | the idempotents $e_\sigma\otimes e_\tau$ of $A\otimes A$ | this article |

## Further Reading

- Roger A. Horn and Charles R. Johnson, *Topics in Matrix Analysis* (Cambridge University Press, 1991), for the Sylvester equation, the Kronecker product and the Kronecker sum.
- James J. Sylvester, "Sur l'équation en matrices $px=xq$", *Comptes Rendus* 99 (1884), 67–71 and 115–116, for the original equation.
- [The Two-Sided Operators of the Operator Space and the Segre Cone](the-two-sided-operators-of-the-operator-space-and-the-segre-cone.html), for $T_{P,Q}$ and the Segre cone.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $V=M_2(\mathbb C)$.
- [End(B_red) as an Algebra: the Regular Representation](end-b-red-as-an-algebra-the-regular-representation.html), for the left and right operators $L_P$, $R_Q$ and $L_PR_Q=T_{P,Q}$.
- [Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts](tensor-products-of-reduced-biquaternion-algebras-the-real-splitting-the-algebras-c-2n-and-the-subsystem-cuts.html), for $A\otimes A\cong\mathbb C^{4}$.
