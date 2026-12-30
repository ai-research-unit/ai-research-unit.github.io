# __The Two-Sided Operators of the Operator Space and the Segre Cone__

## Introduction

The operator space of the reduced biquaternion algebra is the complex vector space $V=\operatorname{End}_{\mathbb C}(A)\cong M_2(\mathbb C)$, of complex dimension $4$. An operator on $V$ is a map in $\operatorname{End}(V)\cong M_4(\mathbb C)$ (complex dimension $16$). The **two-sided operators** are the maps of the form $X\mapsto PXQ$ with $P,Q\in V=M_2(\mathbb C)$. This article identifies the algebra they generate, their rank, and the cone of their rank-one elements, the **Segre cone**.

**The results.**
1. **The two-sided operators are everything.** The map $\beta\colon M_2(\mathbb C)\otimes M_2(\mathbb C)\to\operatorname{End}(V)$, $P\otimes Q\mapsto T_{P,Q}$ with $T_{P,Q}(X)=PXQ$, is an isomorphism of complex algebras, with composition $T_{P,Q}T_{P',Q'}=T_{PP',Q'Q}$; the algebra of two-sided operators is the whole $\operatorname{End}(V)\cong M_4(\mathbb C)$ (complex dimension $16$).
2. **The basis.** The $16$ operators $T_{E_{\sigma\tau},E_{\rho\mu}}$ are a basis of $\operatorname{End}(V)$: $T_{E_{\sigma\tau},E_{\rho\mu}}(X)=x_{\tau\rho}E_{\sigma\mu}$ (the entry $(τ,ρ)$ of $X$ out of the matrix unit $E_{\sigma\mu}$).
3. **The rank.** $\operatorname{rank}T_{P,Q}=\operatorname{rank}P\cdot\operatorname{rank}Q$; the rank takes the values $0,1,2,4$ only ($3$ is not attained), so the rank strata are $0$; the rank-one and rank-two cones; the rank-four complement; the rank-$3$ stratum is empty.
4. **The rank-one two-sided operators.** $T_{P,Q}$ has rank one iff $P$ and $Q$ have rank one: $P=u\otimes\varphi$, $Q=v\otimes\psi$, and then $T_{P,Q}(X)=\varphi(Xv)\,u\otimes\psi$. The rank-one operators of $\operatorname{End}(V)$ form the affine cone of dimension $7$ over the Segre variety $\mathbb P^{3}\times\mathbb P^{3}\subset\mathbb P^{15}$.
5. **The Segre cone.** The set $\Sigma=\{P\otimes Q:P,Q\in M_2(\mathbb C)\}$ of decomposable tensors, its projectivisation is the Segre variety $\operatorname{Seg}=\mathbb P(V)\times\mathbb P(V^{*})\subset\mathbb P(\operatorname{End}(V))$, of dimension $6$; $\Sigma$ is the cone, of complex dimension $7$.
6. **The equations.** The Segre variety $\mathbb P^{3}\times\mathbb P^{3}$ is defined by the $2\times2$ minors of the generic $4\times4$ matrix (the determinant of each $2\times2$ submatrix): $16$ minors generating a prime ideal; the cone $\Sigma$ is the zero locus of the same minors.
7. **The invariants.** For $T_{P,Q}$: $\operatorname{tr}T_{P,Q}=\operatorname{tr}P\,\operatorname{tr}Q$, $\det T_{P,Q}=(\det P)^{2}(\det Q)^{2}$, the eigenvalues of $T_{P,Q}$ are the sixteen numbers $\lambda_i(P)\mu_j(Q)$, the spectrum is the Kronecker product of the two spectra.
8. **The one-sided families.** The left family $\{T_{P,\mathrm I}\}$ and the right family $\{T_{\mathrm I,Q}\}$ are two subalgebras of $\operatorname{End}(V)$, each isomorphic to $M_2(\mathbb C)$; they commute; their product is the whole algebra; the left family contains the multiplication operators of the algebra.
9. **The comparison of the two levels.** At the algebra level the two-sided operators on $A$ are the diagonal algebra (dimension $2$ inside $\operatorname{End}_{\mathbb C}(A)$, dimension $4$); at the operator level the two-sided operators are all of $\operatorname{End}(V)$ (dimension $16$). The Segre cone at the algebra level is $\{a\otimes b:a,b\in A\}=A$ (dimension $2$).

**The warning.** "Two-sided" at the level of the algebra $A$ means $x\mapsto axb$, which is the multiplication algebra $\lambda(A)$ since $A$ is commutative; "two-sided" at the level of the operator space $V=\operatorname{End}(A)$ means $X\mapsto PXQ$, and this is all of $\operatorname{End}(V)$. The two statements have the same form and different content: the first is a $2$-dimensional commutative algebra, the second is the $16$-dimensional matrix algebra $M_4(\mathbb C)$.

**The boundaries.** The algebra: *Reduced Biquaternion Space*; the endomorphism algebra: *The Endomorphisms of the Reduced Biquaternion Algebra*; the regular representation: *End(B_red) as an Algebra: the Regular Representation*; the Sylvester operator: *The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra*; the adjoints and the polar decomposition: *The Adjoints, the Polar Decomposition and the Symmetric–Antisymmetric Parts of an Operator*.

**Notation.** $A=\mathbb B_{\mathrm{red}}$; $V=\operatorname{End}_{\mathbb C}(A)=M_2(\mathbb C)$ in the idempotent frame; $E_{\sigma\tau}$ the matrix units of $V$; $T_{P,Q}(X)=PXQ$; $\operatorname{End}(V)=M_4(\mathbb C)$; $X^{\mathrm{vec}}\in\mathbb C^{4}$ the vectorisation of $X\in M_2(\mathbb C)$ (column by column); $\mathbb P^{n}$ the complex projective space of dimension $n$.

## The Two-Sided Operators

**Definition (the two-sided operators).** For $P,Q\in M_2(\mathbb C)$ let $T_{P,Q}\colon V\to V$ be the linear map $T_{P,Q}(X)=PXQ$; the map $\beta(P\otimes Q)=T_{P,Q}$ is the **two-sided operator**.

**Theorem (the composition law).** $T_{P,Q}\circ T_{P',Q'}=T_{PP',Q'Q}$; the map $\beta$ is bilinear and extends to a linear map $\beta\colon M_2(\mathbb C)\otimes M_2(\mathbb C)\to\operatorname{End}(V)$ which is an isomorphism of complex algebras $M_2(\mathbb C)\otimes M_2(\mathbb C)^{\mathrm{op}}\xrightarrow{\ \sim\ }\operatorname{End}(V)$.

*Proof.* $T_{P,Q}(T_{P',Q'}(X))=P(P'XQ')Q=(PP')X(Q'Q)$: the composition law. The bilinearity of $(P,Q)\mapsto T_{P,Q}$ is immediate, hence $\beta$ is defined on the tensor product; the image of the basis element is $T_{E_{\sigma\tau},E_{\rho\mu}}\colon X\mapsto E_{\sigma\tau}XE_{\rho\mu}$, and on the matrix units $E_{\sigma\tau}E_{\alpha\beta}E_{\rho\mu}=\delta_{\tau\alpha}\delta_{\beta\rho}E_{\sigma\mu}$: the map sends $E_{\tau\rho}$ to $E_{\sigma\mu}$ and all the other matrix units to $0$. These sixteen operators are the elementary endomorphisms of $\operatorname{End}(V)$ in the basis $\{E_{\sigma\mu}\}$, so they form a basis. As both spaces have dimension $16$, $\beta$ is an isomorphism; the composition law identifies the algebra structure with $M_2\otimes M_2^{\mathrm{op}}$, and $M_2(\mathbb C)^{\mathrm{op}}\cong M_2(\mathbb C)$ by the transpose.

**Corollary (the vectorisation form).** In the vectorisation $\operatorname{vec}(PXQ)=(Q^{T}\otimes P)\operatorname{vec}(X)$, the two-sided operator $T_{P,Q}$ is the Kronecker product $Q^{T}\otimes P$, and the map $\beta$ is $(P,Q)\mapsto Q^{T}\otimes P$.

*Proof.* The standard identity $\operatorname{vec}(PXQ)=(Q^{T}\otimes P)\operatorname{vec}(X)$ of the Kronecker product (the column-by-column vectorisation); the map $P\otimes Q\mapsto Q^{T}\otimes P$ is a permutation, hence an isomorphism.

**Theorem (the rank).** For $P,Q\in M_2(\mathbb C)$,
$$
\operatorname{rank}T_{P,Q}=\operatorname{rank}P\cdot\operatorname{rank}Q .
$$

*Proof.* The image of $T_{P,Q}$ is $\{PXQ:X\in M_2\}=\{PY:Y\in M_2Q\}$, where $M_2Q=\{YQ\}$ is the space of matrices whose columns lie in the column space of $Q$, of dimension $2\operatorname{rank}Q$. Under the map $Y\mapsto PY$ the columns of $Y$ are sent into the column space of $P$, and the image of $M_2Q$ is $\{PY:Y\in M_2Q\}$: choosing bases adapted to the column spaces of $P$ and $Q$, the matrix of $Y\mapsto PYQ$ is diagonal with $\operatorname{rank}P\cdot\operatorname{rank}Q$ entries equal to $1$, so the rank is $\operatorname{rank}P\cdot\operatorname{rank}Q$. Equivalently: $\operatorname{rank}(Q^{T}\otimes P)=\operatorname{rank}Q\cdot\operatorname{rank}P$ for the Kronecker product.

**Corollary (the rank strata).** The possible ranks of a two-sided operator on $V$ are $0,1,2,4$; the stratum of rank $3$ is empty; the rank-one cone has complex dimension $7$; the rank-two set is the union of the two cones $\{\operatorname{rank}P=2,\ \operatorname{rank}Q=1\}$ and $\{\operatorname{rank}P=1,\ \operatorname{rank}Q=2\}$.

*Proof.* The products of the two ranks $\{0,1,2\}$ are $0,1,2,4$, so rank $3$ is not attained. The rank-two set is the union of the two cones $\{\operatorname{rank}P=2,\ \operatorname{rank}Q=1\}$ and $\{\operatorname{rank}P=1,\ \operatorname{rank}Q=2\}$; the rank-one cone is parametrised by the decomposable tensors and has dimension $7$ (below).

## The Rank-One Two-Sided Operators and the Segre Cone

**Theorem (the rank-one two-sided operators).** $T_{P,Q}$ has rank one iff $P=u\otimes\varphi$ and $Q=v\otimes\psi$ are rank-one matrices; then
$$
T_{P,Q}(X)=\varphi(Xv)\,u\otimes\psi ,
$$
and the map $(u,\varphi,v,\psi)\mapsto T_{P,Q}$ induces a bijection of $(\mathbb P^{1}\times\mathbb P^{1})\times(\mathbb P^{1}\times\mathbb P^{1})$ onto the set of lines of the rank-one cone.

*Proof.* By the rank formula. The formula: $PXQ=(u\varphi^{T})X(v\psi^{T})=(u\varphi^{T}Xv)\psi^{T}=\varphi(Xv)\,u\psi^{T}$ with $u\psi^{T}=u\otimes\psi$. The projective parameters: $u,\varphi$ defined up to scalars in $\mathbb P^{1}\times\mathbb P^{1}$ (the pair of a line in the column space and its dual), and similarly for $v,\psi$.

**Definition (the Segre cone).** $\Sigma=\{T_{P,Q}:P,Q\in V\}$ is the image of the Segre map $V\times V\to\operatorname{End}(V)$, $(P,Q)\mapsto T_{P,Q}$, homogeneous of bidegree $(1,1)$; its projectivisation is $\operatorname{Seg}=\mathbb P(V)\times\mathbb P(V^{*})$ (identifying $\operatorname{End}(V)\cong V\otimes V^{*}$ through the trace pairing).

**Theorem (the Segre variety and its dimension).** The image of $\mathbb P^{3}\times\mathbb P^{3}\to\mathbb P^{15}$ is a projective variety of dimension $6$ (the rule of the dimensions: $3+3$), of degree $\binom{6}{3}=20$; its affine cone $\Sigma$ (with the origin) has complex dimension $7$.

*Proof.* The Segre embedding of $\mathbb P^{m}\times\mathbb P^{n}$ in $\mathbb P^{(m+1)(n+1)-1}$ has dimension $m+n$; the degree is $\binom{m+n}{m}=\binom{6}{3}=20$ (the standard formula for the degree of the Segre variety, from the Hilbert polynomial); the cone over a projective variety of dimension $d$ has affine dimension $d+1$.

**Theorem (the equations of the Segre variety).** The variety $\mathbb P^{3}\times\mathbb P^{3}\subset\mathbb P^{15}$ is the zero locus of the $2\times2$ minors of the generic $4\times4$ matrix: in the matrix entries $\begin{pmatrix}x_{11}&\dots&x_{14}\\ \vdots&&\vdots\\ x_{41}&\dots&x_{44}\end{pmatrix}$ of an endomorphism $T$ of $V$, the Segre variety is defined by $x_{ij}x_{kl}-x_{il}x_{kj}=0$ for all $1\le i<k\le4$, $1\le j<l\le4$ (these are $\binom42\binom42=36$ minors); the ideal generated by the $2\times2$ minors is prime, and the rank-one matrices $T$ are exactly its solutions.

*Proof.* A $4\times4$ matrix has rank $\le1$ iff all its $2\times2$ minors vanish (the rank criterion); over $\mathbb C$ the variety of rank-one matrices is the projectivised Segre variety (its ideal is generated by the minors and is prime: the standard binomial ideal of the Segre embedding).

**Corollary (the cone description at the algebra level).** At the level of the algebra $A$, the analogous "cone" is $\{a\otimes b:a,b\in A\}=A$ itself (the product $ab$ spans $A$), of complex dimension $2$; the operator level replaces it by the $7$-dimensional Segre cone inside $\mathbb P^{15}$.

*Proof.* The map $A\otimes A\to A$, $a\otimes b\mapsto ab$ is surjective; the image of the decomposable tensors is all of $A$; dimension $2$.

## The Invariants of a Two-Sided Operator

**Theorem (the trace and the determinant).** For $T=T_{P,Q}$ on $V$ (complex dimension $4$):
$$
\operatorname{tr}T=\operatorname{tr}P\,\operatorname{tr}Q,\qquad \det T=(\det P)^{2}(\det Q)^{2}.
$$

*Proof.* In the Kronecker form $T=Q^{T}\otimes P$: $\operatorname{tr}(A\otimes B)=\operatorname{tr}A\,\operatorname{tr}B$ and $\det(A\otimes B)=(\det A)^{n}(\det B)^{m}$ for $A$ of size $m$ and $B$ of size $n$; here $m=n=2$: $\det(Q^{T}\otimes P)=(\det Q)^{2}(\det P)^{2}$.

**Theorem (the spectrum).** If the eigenvalues of $P$ are $\lambda_1,\lambda_2$ and those of $Q$ are $\mu_1,\mu_2$, the eigenvalues of $T_{P,Q}$ are the four products $\lambda_i\mu_j$, counted with multiplicity; the characteristic polynomial is
$$
\chi_T(t)=\prod_{i=1}^{2}\prod_{j=1}^{2}(t-\lambda_i\mu_j).
$$

*Proof.* Over $\mathbb C$, take bases in which $P$ and $Q^{T}$ are upper triangular; then the Kronecker product $Q^{T}\otimes P$ is upper triangular, and its diagonal entries are all the products $\lambda_i\mu_j$ (the diagonal of a Kronecker product consists of the products of the diagonal entries).

**Corollary (the singularity criterion).** $T_{P,Q}$ is invertible iff $P$ and $Q$ are invertible ($\det T=(\det P)^{2}(\det Q)^{2}$); the kernel of $T_{P,Q}$ is $\{X:PXQ=0\}=\{X:XQ\in\ker P\}$, of dimension $4-\operatorname{rank}P\operatorname{rank}Q$.

*Proof.* The determinant formula; the kernel computation by the rank formula.

**Corollary (the two-sided operator of the algebra, revisited).** For $P=Q=\mathrm I$: $T_{\mathrm I,\mathrm I}=\mathrm{id}_{V}$; for $P$ the multiplication operator $\lambda(a)$: $T_{\lambda(a),\mathrm I}$ is the left multiplication by $a$ on the algebra of operators.

*Proof.* Direct.

## The One-Sided Families and the Subalgebra Lattice

**Theorem (the left family).** $L=\{T_{P,\mathrm I}:P\in M_2(\mathbb C)\}\subset\operatorname{End}(V)$ is a subalgebra isomorphic to $M_2(\mathbb C)$; the map $P\mapsto T_{P,\mathrm I}$ is injective (apply to $\mathrm I$).

*Proof.* $T_{P,\mathrm I}T_{P',\mathrm I}=T_{PP',\mathrm I}$: a homomorphism; injective.

**Theorem (the right family).** $R=\{T_{\mathrm I,Q}:Q\in M_2(\mathbb C)\}$ is a subalgebra isomorphic to $M_2(\mathbb C)^{\mathrm{op}}$ ($=M_2(\mathbb C)$) and commutes with $L$: $T_{P,\mathrm I}T_{\mathrm I,Q}=T_{\mathrm I,Q}T_{P,\mathrm I}=T_{P,Q}$.

*Proof.* $T_{\mathrm I,Q}T_{\mathrm I,Q'}=T_{\mathrm I,Q'Q}$: composition is the reversed multiplication; the commutation from the composition formula.

**Corollary (the generated algebra).** $L\cdot R=\operatorname{End}(V)$ (every $T_{P,Q}$ is a product of an element of $L$ and an element of $R$); $L$ and $R$ are maximal subalgebras of $\operatorname{End}(V)$ isomorphic to $M_2(\mathbb C)$; their intersection is the scalars $\mathbb C\cdot\mathrm{id}_{V}$.

*Proof.* $T_{P,Q}=T_{P,\mathrm I}T_{\mathrm I,Q}$; the intersection: $T_{P,\mathrm I}=T_{\mathrm I,Q}$ for all $X$: $PX=XQ$: with $X=\mathrm I$, $P=Q$; then $PX=XP$ for all $X$: $P$ scalar.

**Corollary (the commutant of the left family).** The commutant of $L$ in $\operatorname{End}(V)$ is $R$: an endomorphism of $V=M_2(\mathbb C)$ commuting with all left multiplications is a right multiplication.

*Proof.* This is the commutant of the left regular representation of $M_2(\mathbb C)$ on itself: $T$ commuting with all $T_{P,\mathrm I}$ satisfies $T(X)=T(T_{X,\mathrm I}(\mathrm I))=T_{X,\mathrm I}(T(\mathrm I))=X\,T(\mathrm I)$: a right multiplication by $T(\mathrm I)$.

## The Comparison of the Two Levels

**Theorem (the two-sided algebra at the level of $A$).** The two-sided operators on the algebra $A$ are $x\mapsto axb=abx$, the multiplication operators: $\{L_aR_b\}=\lambda(A)$, of complex dimension $2$ inside $\operatorname{End}_{\mathbb C}(A)$ (dimension $4$).

*Proof.* $L_aR_b=L_{ab}$ by the commutativity of $A$ and the injectivity of $\lambda$.

**Theorem (the two-sided algebra at the level of $V$).** The two-sided operators on the operator space $V$ are all of $\operatorname{End}(V)$ (dimension $16$).

*Proof.* The isomorphism $\beta$ above.

**Corollary (the dimension table).** The table of the two levels:

| level | space | two-sided algebra | dimension | cone of decomposables |
|---|---|---|---|---|
| algebra | $A$ (dim $2$) | $\lambda(A)$ | $2$ | $A$ (dim $2$) |
| operators | $V=M_2(\mathbb C)$ (dim $4$) | $\operatorname{End}(V)$ | $16$ | Segre cone $\Sigma$ (dim $7$) in $\mathbb P^{15}$ |

*Proof.* The theorems above.

## Summary

| object | value |
|---|---|
| $T_{P,Q}$ | $X\mapsto PXQ$; $T_{P,Q}T_{P',Q'}=T_{PP',Q'Q}$ |
| algebra | $\operatorname{End}(V)\cong M_2\otimes M_2^{\mathrm{op}}\cong M_4(\mathbb C)$, dim $16$ |
| Kronecker form | $Q^{T}\otimes P$ in the vectorisation |
| rank | $\operatorname{rank}P\cdot\operatorname{rank}Q\in\{0,1,2,4\}$; no rank $3$ |
| rank one | $P=u\otimes\varphi$, $Q=v\otimes\psi$, $T_{P,Q}(X)=\varphi(Xv)u\otimes\psi$ |
| Segre variety | $\mathbb P^{3}\times\mathbb P^{3}\subset\mathbb P^{15}$, dim $6$, degree $20$ |
| Segre cone | $\Sigma$, dim $7$ |
| equations | the $36$ $2\times2$ minors of the $4\times4$ matrix |
| trace, determinant | $\operatorname{tr}P\operatorname{tr}Q$; $(\det P)^{2}(\det Q)^{2}$ |
| spectrum | $\{\lambda_i\mu_j\}$ |
| $L$, $R$ | two commuting copies of $M_2$, $LR=\operatorname{End}(V)$ |
| commutant of $L$ | $R$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $V$ | the operator space $\operatorname{End}_{\mathbb C}(A)$ | *The Endomorphisms of the Reduced Biquaternion Algebra* |
| $T_{P,Q}$ | the two-sided operator $X\mapsto PXQ$ | this article |
| $\Sigma$, $\operatorname{Seg}$ | the Segre cone and the Segre variety | this article |
| $L$, $R$ | left and right families | this article |

## Further Reading

- Igor Shafarevich, *Basic Algebraic Geometry 1* (Springer, third edition, 2013), for the Segre embedding, its equations and its degree.
- Roger A. Horn and Charles R. Johnson, *Topics in Matrix Analysis* (Cambridge University Press, 1991), for the Kronecker product, its spectrum and its determinant.
- [The Endomorphisms of the Reduced Biquaternion Algebra](the-endomorphisms-of-the-reduced-biquaternion-algebra.html), for $V=M_2(\mathbb C)$ and the matrix units.
- [End(B_red) as an Algebra: the Regular Representation](end-b-red-as-an-algebra-the-regular-representation.html), for the regular representation and the two-sided operators at the algebra level.
- [The Sylvester Operator and the Kronecker Sum in the Reduced Biquaternion Algebra](the-sylvester-operator-and-the-kronecker-sum-in-the-reduced-biquaternion-algebra.html), for the operators $XP-PX$ and $XP+QX$.
- [The Adjoints, the Polar Decomposition and the Symmetric–Antisymmetric Parts of an Operator](the-adjoints-the-polar-decomposition-and-the-symmetric-antisymmetric-parts-of-an-operator.html), for the adjoint structures on $\operatorname{End}(V)$.
