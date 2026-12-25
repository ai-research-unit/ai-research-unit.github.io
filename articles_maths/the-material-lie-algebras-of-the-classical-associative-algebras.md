# __The Material Lie Algebras of the Classical Associative Algebras__

## Introduction

**The material sectors of the classical matrix algebras with involution are the classical Lie algebras: the orthogonal, unitary and symplectic families, real, complex, compact, split and indefinite.** The classification of the involutions of $M_n(\mathbb R)$, $M_n(\mathbb C)$ and $M_n(\mathbb H)$ is the adjoint classification attached to a nondegenerate form, symmetric, Hermitian or quaternionic Hermitian, and the anti-fixed spaces are the Lie algebras that preserve the form: $\mathfrak{so}(p,q)$, $\mathfrak{u}(p,q)$, $\mathfrak{sp}(p,q)$ and their compact, complex and split relatives. This article computes the anti-fixed space for each involution, records the dimension, the centre, the derived algebra and the compactness, and adds the missing compact symplectic algebra $\mathfrak{sp}(n)$ of $M_n(\mathbb H)$.

The bracket and the centre are [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html); the structure theory is [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html); the examples of the sectors are [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html); the classification of the real forms is [Real Forms of a Complex Lie Algebra](real-forms-of-a-complex-lie-algebra.html).

**Conventions.** $k$ is $\mathbb R$ or $\mathbb C$; $A$ is one of $M_n(\mathbb R)$, $M_n(\mathbb C)$, $M_n(\mathbb H)$; the involution is written $\sigma$; the anti-fixed space $A^{-}=\{X:\sigma(X)=-X\}$ is written $\mathfrak g^{-}$. The involution attached to a nondegenerate form with matrix $G$ is the adjoint $\sigma(X)=G^{-1}X^{\mathsf T}G$ in the orthogonal and symplectic cases and $\sigma(X)=G^{-1}X^{*}G$ in the Hermitian case; with this convention the anti-fixed equation is the standard one, $X^{\mathsf T}G+GX=0$ or $X^{*}G+GX=0$. In the symplectic case $G=J$ is alternating with $J^{2}=-I$ and $J^{\mathsf T}=-J$; in the Hermitian case $G$ is a Hermitian form matrix of signature $(p,q)$.

## Involution and Adjoint Form

**Theorem (the anti-fixed equation).** Let $A=M_n(k)$ and let $\sigma(X)=G^{-1}X^{\mathsf T}G$ for an invertible matrix $G$ with $G^{\mathsf T}=G$ (the orthogonal case) or $G^{\mathsf T}=-G$ (the symplectic case). Then $\sigma$ is an involution and
$$
A^{-}=\{X\in M_n(k):X^{\mathsf T}G+GX=0\}.
$$

*Proof.* Put $\varepsilon=1$ in the orthogonal case and $\varepsilon=-1$ in the symplectic case, so $G^{\mathsf T}=\varepsilon G$. Then
$$
\sigma(\sigma(X))=G^{-1}(G^{-1}X^{\mathsf T}G)^{\mathsf T}G=G^{-1}G^{\mathsf T}X(G^{-1})^{\mathsf T}G.
$$
In the orthogonal case $G^{\mathsf T}=G$ and $(G^{-1})^{\mathsf T}=G^{-1}$, so the product is $G^{-1}G\,X\,G^{-1}G=X$. In the symplectic case $G^{\mathsf T}=-G$ and $G^{-1}$ is alternating, so $(G^{-1})^{\mathsf T}=-G^{-1}$ and the product is $G^{-1}(-G)X(-G^{-1})G=X$. The anti-fixed equation is $G^{-1}X^{\mathsf T}G=-X$, which is equivalent to $X^{\mathsf T}G+GX=0$ after left multiplication by $G$.

**Proposition (the conjugate-linear case).** Let $A=M_n(\mathbb C)$ and let $\sigma(X)=G^{-1}X^{*}G$ for a Hermitian invertible $G$ (a Hermitian form of signature $(p,q)$). Then $\sigma$ is a conjugate-linear involution and
$$
A^{-}=\{X\in M_n(\mathbb C):X^{*}G+GX=0\},
$$
a real subspace of real dimension $n^{2}$.

*Proof.* $\sigma^{2}(X)=G^{-1}(G^{-1}X^{*}G)^{*}G=G^{-1}(G^{*}X(G^{-1})^{*})G=X$ because $G^{*}=G$ and $G$ is invertible. The anti-fixed equation is $G^{-1}X^{*}G=-X$, that is $X^{*}G+GX=0$. Taking conjugate transpose shows the set is real-linear and closed under multiplication by real scalars; it is the real form $\mathfrak u(p,q)$ of $\mathfrak{gl}_n(\mathbb C)$.

## The Real Matrix Algebras

**Theorem (the orthogonal family).** Let $A=M_n(\mathbb R)$ and $\sigma(X)=G^{-1}X^{\mathsf T}G$ with $G$ symmetric invertible of signature $(p,q)$. Then
$$
A^{-}=\{X:X^{\mathsf T}G+GX=0\}=\mathfrak{so}(G)\cong\mathfrak{so}(p,q),
\qquad
\dim_{\mathbb R}A^{-}=\frac{n(n-1)}{2}.
$$

*Proof.* With $G=I$ the equation is $X^{\mathsf T}+X=0$, the antisymmetric matrices, of dimension $n(n-1)/2$. For general symmetric $G$ write $G=S^{\mathsf T}DS$ with $D=\operatorname{diag}(1,\dots,1,-1,\dots,-1)$ of signature $(p,q)$ and $S$ invertible real. The map $X\mapsto SXS^{-1}$ sends the space to $\{Y:Y^{\mathsf T}D+DY=0\}=\mathfrak{so}(D)$ and is an isomorphism of Lie algebras; the signature is the invariant of the form over $\mathbb R$, so the Lie algebra is $\mathfrak{so}(p,q)$.

**Corollary.** For $G$ definite the algebra $\mathfrak{so}(n)$ is compact with negative definite trace form; for $G$ of signature $(p,q)$ with $p,q>0$ the algebra $\mathfrak{so}(p,q)$ is noncompact. The centre is zero for $n\ge3$, the algebra is simple for $n=3$ and $n\ge5$ (with $\mathfrak{so}(4)\cong\mathfrak{su}(2)\oplus\mathfrak{su}(2)$, $\mathfrak{so}(2)\cong\mathfrak u(1)$ abelian, $\mathfrak{so}(2,1)\cong\mathfrak{sl}_2(\mathbb R)$ and $\mathfrak{so}(1,1)$ abelian), and the derived algebra is the whole algebra for $n\ge3$.

**Theorem (the symplectic family).** Let $n=2m$ and let $J$ be invertible alternating, $J^{\mathsf T}=-J$ and $J^{2}=-I$. Let $A=M_{2m}(\mathbb R)$ and $\sigma(X)=J^{-1}X^{\mathsf T}J$. Then
$$
A^{-}=\{X\in M_{2m}(\mathbb R):X^{\mathsf T}J+JX=0\}=\mathfrak{sp}(2m,\mathbb R),
\qquad
\dim_{\mathbb R}A^{-}=m(2m+1).
$$

*Proof.* With $J=\begin{pmatrix}0&I_m\\-I_m&0\end{pmatrix}$ the condition $X^{\mathsf T}J+JX=0$ is the standard defining equation of $\mathfrak{sp}(2m,\mathbb R)$: writing $X=\begin{pmatrix}A&B\\C&D\end{pmatrix}$ with $A,B,C,D\in M_m(\mathbb R)$, the block computation gives $D=-A^{\mathsf T}$, $B=B^{\mathsf T}$ and $C=C^{\mathsf T}$, so the dimension is $m^{2}+m(m+1)/2+m(m+1)/2=m(2m+1)$. For general alternating $J$ the alternating forms are equivalent over $\mathbb R$ and the algebras are isomorphic by the change of basis $X\mapsto S^{-1}XS$ with $J=S^{\mathsf T}J_0S$.

**Corollary.** For $m=1$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and the condition is the trace-free condition, so $\mathfrak{sp}(2,\mathbb R)=\mathfrak{sl}_2(\mathbb R)$. The symplectic algebra is noncompact for every $m\ge1$, its centre is zero and its derived algebra is itself. The symplectic involution is not of orthogonal type: an orthogonal involution has the form $\sigma(X)=G^{-1}X^{\mathsf T}G$ with $G$ symmetric invertible, whereas here the matrix $J$ is alternating, and no symmetric nonzero form is preserved.

## The Complex Matrix Algebras

**Theorem (the transpose involution).** Let $A=M_n(\mathbb C)$ and $\sigma(X)=X^{\mathsf T}$, the complex-linear transpose. Then
$$
A^{-}=\{X\in M_n(\mathbb C):X^{\mathsf T}+X=0\}=\mathfrak{so}(n,\mathbb C),
\qquad
\dim_{\mathbb C}A^{-}=\frac{n(n-1)}{2}.
$$
For $\sigma(X)=G^{-1}X^{\mathsf T}G$ with complex symmetric invertible $G$ the algebra is $\mathfrak{so}(G)$, isomorphic to $\mathfrak{so}(n,\mathbb C)$ over $\mathbb C$.

*Proof.* The equation is $X^{\mathsf T}+X=0$. Every nondegenerate complex symmetric form is equivalent to the identity over $\mathbb C$, so all such $G$ give isomorphic complex Lie algebras. As a complex Lie algebra $\mathfrak{so}(n,\mathbb C)$ is the complexification of $\mathfrak{so}(n)$ and of each real form $\mathfrak{so}(p,q)$; it is complex simple for $n\ge3$ except $n=4$, where it is $\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)$, and it is abelian for $n=2$.

**Theorem (the conjugate transpose involution).** Let $A=M_n(\mathbb C)$ and $\sigma(X)=X^{*}$, the conjugate transpose. Then
$$
A^{-}=\{X\in M_n(\mathbb C):X^{*}+X=0\}=\mathfrak u(n),
\qquad
\dim_{\mathbb R}A^{-}=n^{2}.
$$
For $\sigma(X)=G^{-1}X^{*}G$ with Hermitian $G$ of signature $(p,q)$ the algebra is $\mathfrak u(p,q)$, of real dimension $n^{2}$, with
$$
\mathfrak u(p,q)\cong\mathfrak u(1)\oplus\mathfrak{su}(p,q),
\qquad
[\mathfrak u(p,q),\mathfrak u(p,q)]=\mathfrak{su}(p,q),
$$
the centre $\mathfrak u(1)=i\mathbb R I$, and $\mathfrak u(p,q)$ compact exactly when $G$ is definite.

*Proof.* The equation is $X^{*}+X=0$, the skew-Hermitian condition, whose real dimension over $\mathbb C$ is $n^{2}$: the diagonal entries are purely imaginary ($n$ real parameters) and the off-diagonal entry $X_{ij}$ determines $X_{ji}=-\overline{X_{ij}}$ (two real parameters per unordered pair, $n(n-1)$ in total), so $n+n(n-1)=n^{2}$. The scalar $iI$ lies in $\mathfrak u(p,q)$ for every $G$ because $G(iI)^{*}+(iI)G=-iG+iG=0$, and it spans the centre since $\mathfrak{su}(p,q)$ is the traceless part and is semisimple for $p+q\ge2$; the split of the real Lie algebra into $\mathfrak u(1)$ and $\mathfrak{su}(p,q)$ is the split into centre and derived algebra. For $p,q>0$ the form $H=(p+q)$-signature is indefinite and the Cartan form $-B(\cdot,\theta\cdot)$ is not positive definite, so $\mathfrak u(p,q)$ is not compact. The case $p=n,q=0$ is $\mathfrak u(n)$ compact.

**Corollary (the small unitary cases).** $\mathfrak u(2)\cong\mathfrak u(1)\oplus\mathfrak{su}(2)$; $\mathfrak u(1,1)\cong\mathfrak u(1)\oplus\mathfrak{su}(1,1)\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$; $\mathfrak u(1)=i\mathbb R$ is one-dimensional abelian. The centre of $\mathfrak u(p,q)$ is one-dimensional for every $(p,q)$ with $p+q=n\ge1$. The real form $\mathfrak{su}(1,1)$ is isomorphic to $\mathfrak{sl}_2(\mathbb R)$ as a real Lie algebra.

**Theorem (the complex symplectic involution).** Let $n=2m$ and let $A=M_{2m}(\mathbb C)$ with $\sigma(X)=J^{-1}X^{\mathsf T}J$ for an invertible alternating complex matrix $J$. Then
$$
A^{-}=\mathfrak{sp}(2m,\mathbb C),
\qquad
\dim_{\mathbb C}A^{-}=m(2m+1).
$$
The algebra $\mathfrak{sp}(2m,\mathbb C)$ is the complexification of $\mathfrak{sp}(2m,\mathbb R)$ and of the compact $\mathfrak{sp}(m)$; it is complex simple for every $m\ge1$.

## The Quaternionic Matrix Algebras

**Theorem (the quaternionic conjugate transpose).** Let $A=M_n(\mathbb H)$ and let $\sigma(X)=X^{*}$ be the quaternionic conjugate transpose. Then
$$
A^{-}=\{X\in M_n(\mathbb H):X^{*}+X=0\}=\mathfrak{sp}(n),
\qquad
\dim_{\mathbb R}A^{-}=n(2n+1).
$$

*Proof.* The diagonal entries are purely imaginary quaternions, each of real dimension $3$, and an off-diagonal entry $X_{ij}$ determines $X_{ji}=-\overline{X_{ij}}$ with real dimension $4$ per unordered pair. Hence the real dimension is $3n+4\cdot n(n-1)/2=3n+2n(n-1)=n(2n+1)$. The condition $X^{*}+X=0$ is the defining equation of the compact symplectic algebra $\mathfrak{sp}(n)$.

**Corollary (the missing row of the instance table).** For $n=1$, $\mathfrak{sp}(1)=\operatorname{Im}\mathbb H=\mathfrak{su}(2)$; for $n\ge1$ the algebra $\mathfrak{sp}(n)$ is compact, simple with trivial centre and derived algebra equal to itself. With the indefinite quaternionic Hermitian form $G$ of signature $(p,q)$, the same computation gives
$$
A^{-}=\{X\in M_n(\mathbb H):X^{*}G+GX=0\}=\mathfrak{sp}(p,q),
\qquad
\dim_{\mathbb R}A^{-}=n(2n+1),
$$
a noncompact real form for $p,q>0$. The compact algebra $\mathfrak{sp}(n)$ is missing from the instance table of [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html) and is supplied here.

**Remark (the quaternion and split-quaternion cases).** For $n=1$ the real algebra $\mathbb H$ with quaternion conjugation has $A^{-}=\operatorname{Im}\mathbb H=\mathfrak{su}(2)$; the split quaternion algebra $\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$ with the symplectic involution has $A^{-}=\mathfrak{sl}_2(\mathbb R)$; the biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$ with the Hermitian conjugation ${}^{*}$ has $A^{-}=\mathbb B_{\Phi}\cong\mathfrak u(2)$.

## The Involution Classification and the Table

**Theorem (the classification).** The involutions of the classical matrix algebras and their anti-fixed spaces are the following.

| $A$ | involution | $A^{-}$ | real dimension | centre | compact |
|---|---|---|---:|---|---|
| $M_n(\mathbb R)$ | $X\mapsto G^{-1}X^{\mathsf T}G$, $G$ symmetric signature $(p,q)$ | $\mathfrak{so}(p,q)$ | $n(n-1)/2$ | $0$ for $n\ge3$ | iff $G$ definite |
| $M_{2m}(\mathbb R)$ | $X\mapsto J^{-1}X^{\mathsf T}J$, $J$ alternating | $\mathfrak{sp}(2m,\mathbb R)$ | $m(2m+1)$ | $0$ | never |
| $M_n(\mathbb C)$ | $X\mapsto X^{\mathsf T}$ | $\mathfrak{so}(n,\mathbb C)$ | $n(n-1)$ | $0$ for $n\ge3$ | never |
| $M_{2m}(\mathbb C)$ | $X\mapsto J^{-1}X^{\mathsf T}J$, $J$ alternating | $\mathfrak{sp}(2m,\mathbb C)$ | $2m(2m+1)$ | $0$ | never |
| $M_n(\mathbb C)$ | $X\mapsto G^{-1}X^{*}G$, $G$ Hermitian signature $(p,q)$ | $\mathfrak u(p,q)$ | $n^{2}$ | $\mathfrak u(1)$ | iff $G$ definite |
| $M_n(\mathbb H)$ | $X\mapsto X^{*}$, quaternionic conjugate transpose | $\mathfrak{sp}(n)$ | $n(2n+1)$ | $0$ | yes |
| $M_n(\mathbb H)$ | $X\mapsto G^{-1}X^{*}G$, $G$ quaternionic Hermitian signature $(p,q)$ | $\mathfrak{sp}(p,q)$ | $n(2n+1)$ | $0$ | iff $G$ definite |
| $\mathbb B$ | Hermitian conjugation ${}^{*}$ | $\mathbb B_{\Phi}\cong\mathfrak u(2)$ | $4$ | $\mathbb R(ie_t)$ | yes |

**Proposition (the dimension sum).** In every row the anti-fixed space and the fixed space have dimensions summing to the real dimension of $A$:
$$
\dim_{\mathbb R}A^{-}+\dim_{\mathbb R}A^{+}=\dim_{\mathbb R}A.
$$
For $M_n(\mathbb R)$ the two dimensions are $n(n-1)/2$ and $n(n+1)/2$; for $M_{2m}(\mathbb R)$ symplectic they are $m(2m+1)$ and $m(2m-1)$; for $M_n(\mathbb C)$ with conjugate transpose they are $n^{2}$ and $n^{2}$; for $M_n(\mathbb C)$ with transpose they are $n(n-1)/2$ and $n(n+1)/2$ over $\mathbb C$; for $M_n(\mathbb H)$ they are $n(2n+1)$ and $n(2n-1)$.

*Proof.* Each fixed space is the space of $G$-symmetric or Hermitian matrices of the stated type; the dimensions are computed as in the theorems above. The sum check: $\frac{n(n-1)}{2}+\frac{n(n+1)}{2}=n^{2}$; $m(2m+1)+m(2m-1)=4m^{2}=n^{2}$; $n^{2}+n^{2}=2n^{2}=\dim_{\mathbb R}M_n(\mathbb C)$; $n(n-1)+n(n+1)=2n^{2}$ for the complex transpose with the complex dimensions doubled for the real count; $n(2n+1)+n(2n-1)=4n^{2}=\dim_{\mathbb R}M_n(\mathbb H)$.

**The biquaternion row in its own notation.** For $A=\mathbb B$ with ${}^{*}$ the Hermitian conjugation, the anti-fixed space is $\mathbb B_{\Phi}=\{iq'_te_t+\vec q\}$ with $q'_t\in\mathbb R$ and $\vec q\in\mathbb R^{3}$, of real dimension $4$, and the Lie algebra is $\mathfrak u(2)=\mathbb R(ie_t)\oplus\mathfrak{su}(2)$. The identification with the matrix row $A=M_2(\mathbb C)$ with conjugate transpose uses the matrix model $\mathsf M_2(\vec e_k)=-i\sigma_k$; it is [Matrix Representations Conventions](matrix-representations-conventions.html), §*The $2\times2$ Isomorphism*.

## Summary

The material sector of $M_n(\mathbb R)$ with the orthogonal involution of a symmetric form of signature $(p,q)$ is $\mathfrak{so}(p,q)$ of dimension $n(n-1)/2$; with the symplectic involution of an alternating form and $n=2m$ it is $\mathfrak{sp}(2m,\mathbb R)$ of dimension $m(2m+1)$ and is never compact. The material sector of $M_n(\mathbb C)$ with the complex transpose is $\mathfrak{so}(n,\mathbb C)$ and with the complex symplectic involution is $\mathfrak{sp}(2m,\mathbb C)$; with the conjugate transpose of a Hermitian form of signature $(p,q)$ it is $\mathfrak u(p,q)$ of real dimension $n^{2}$, with centre $\mathfrak u(1)$ and derived algebra $\mathfrak{su}(p,q)$, compact exactly when the form is definite. The material sector of $M_n(\mathbb H)$ with the quaternionic conjugate transpose is the compact symplectic algebra $\mathfrak{sp}(n)$ of dimension $n(2n+1)$; with an indefinite quaternionic Hermitian form it is $\mathfrak{sp}(p,q)$. In every row the two sector dimensions sum to the dimension of the algebra, the centre is zero or one-dimensional, and the compact rows are the definite orthogonal, unitary and quaternionic cases.

## Summary of Notation

| symbol | meaning |
|---|---|
| $G$ | nondegenerate symmetric or Hermitian form matrix |
| $J$ | invertible alternating matrix with $J^{2}=-I$ |
| $\sigma(X)=G^{-1}X^{\mathsf T}G$ | orthogonal or symplectic involution |
| $\sigma(X)=G^{-1}X^{*}G$ | unitary involution |
| $\mathfrak{so}(p,q)$ | anti-fixed space of the orthogonal involution of signature $(p,q)$ |
| $\mathfrak u(p,q)$ | anti-fixed space of the unitary involution of signature $(p,q)$ |
| $\mathfrak{sp}(2m,\mathbb R)$, $\mathfrak{sp}(n)$ | real and compact symplectic algebras |
| $\mathfrak{sp}(p,q)$ | quaternionic indefinite anti-fixed space |
| $\mathbb B_{\Phi}$ | biquaternion material sector |

## Further Reading

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The decomposition and the examples.
- [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html). The bracket, the centre and the instance table.
- [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html). Radical, Levi decomposition and semisimplicity.
- [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html). The root data and the real forms.
- [Real Forms of a Complex Lie Algebra](real-forms-of-a-complex-lie-algebra.html). The real forms and the Satake diagrams.
- [List of Lie Groups](list-of-lie-groups.html). The corresponding groups.
