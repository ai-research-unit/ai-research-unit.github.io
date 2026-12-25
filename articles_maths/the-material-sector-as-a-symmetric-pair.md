# __The Material Sector as a Symmetric Pair__

## Introduction

**The material sector of an associative algebra with involution is the fixed space of an involutive automorphism of the ambient Lie algebra.** The map $\theta=-\sigma$ reverses the sign of the involution, and the sign reversal is what turns the anti-automorphism $\sigma$ of the associative product into an automorphism of the commutator bracket. The two eigenspaces of $\theta$ are the material sector and the informational sector, so the decomposition $A=A^{-}\oplus A^{+}$ is the eigenspace decomposition of an involutive automorphism of the Lie algebra $(A,[\ ,\ ])$, that is a symmetric pair. The Lie algebra $(A,[\ ,\ ])$ together with the involution $\theta$ is a $\mathbb{Z}/2$-graded Lie algebra with $A^{-}$ in degree zero and $A^{+}$ in degree one, and the closure table of the two sectors is the three bracket rules of the grading.

This article proves the identification, records the bracket rules and the orthogonality of the Killing form, states when the pair is Cartan, relates the pair to the Jordan structure on $A^{+}$, and lists the standard examples. The material sector and its bracket are [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html) and [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html); the general theory of symmetric pairs is [Symmetric Pairs and Cartan Pairs: the Reductivity Criterion](symmetric-pairs-and-cartan-pairs-the-reductivity-criterion.html) and [Symmetric Pairs of a Lie Algebra](symmetric-pairs-of-a-lie-algebra.html); the grading is [Graded Lie Algebras with an Involution](graded-lie-algebras-with-an-involution.html).

**Conventions.** $k$ is a field of characteristic not two, $(A,\sigma)$ is an associative $k$-algebra with a $k$-linear involution, $A^{+}=\{x:\sigma(x)=x\}$, $A^{-}=\{x:\sigma(x)=-x\}$, and $[x,y]=xy-yx$. The Lie algebra of $A$ means $(A,[\ ,\ ])$; it is written $\mathfrak g$ when the ambient bracket is meant and $\mathfrak g^{-}=(A^{-},[\ ,\ ])$ for the material sector. The complex conjugate-linear case is named where it is meant. The biquaternion instance is written $\mathbb B$, ${}^{*}$, $\mathbb B_{\Psi}=A^{+}$ and $\mathbb B_{\Phi}=A^{-}$.

## The Lie Involution

**Theorem.** The map $\theta=-\sigma$ is an involutive automorphism of the Lie algebra $(A,[\ ,\ ])$.

*Proof.* The map is $k$-linear and $\theta^{2}=(-\sigma)^{2}=\sigma^{2}=\mathrm{id}$. For $x,y\in A$, the involution $\sigma$ is an anti-automorphism, so $\sigma(xy)=\sigma(y)\sigma(x)$ and
$$
\sigma([x,y])=\sigma(xy-yx)=\sigma(y)\sigma(x)-\sigma(x)\sigma(y)=-[\sigma(x),\sigma(y)].
$$
Therefore
$$
\theta([x,y])=-\sigma([x,y])=[\sigma(x),\sigma(y)]=[-\sigma(x),-\sigma(y)]=[\theta(x),\theta(y)],
$$
which is the automorphism condition.

**The two sign conventions are distinct.** The map $\sigma$ itself is an anti-automorphism of the associative product and an anti-automorphism of the commutator bracket, since $\sigma([x,y])=-[\sigma(x),\sigma(y)]$. The map $\theta=-\sigma$ is the automorphism of the commutator bracket. Both have the same eigenspaces up to the sign of the eigenvalue, and the sign is what fixes the symmetric pair: the fixed space of $\theta$ is the anti-fixed space of $\sigma$.

## The Eigenspaces and the Bracket Rules

**Proposition (the eigenspaces).** The fixed space of $\theta$ is $A^{-}$ and the anti-fixed space of $\theta$ is $A^{+}$. Since $2$ is invertible in $k$, $A=A^{-}\oplus A^{+}$.

*Proof.* $\theta(x)=x$ is $-\sigma(x)=x$, that is $\sigma(x)=-x$; $\theta(x)=-x$ is $-\sigma(x)=-x$, that is $\sigma(x)=x$. The decomposition is the averaging formula $x=\tfrac12(x-\sigma(x))+\tfrac12(x+\sigma(x))$ with the two summands anti-fixed and fixed by $\sigma$.

**Theorem (the three bracket rules).** The grading $A=A^{-}\oplus A^{+}$ respects the commutator:
$$
[A^{-},A^{-}]\subseteq A^{-},\qquad [A^{-},A^{+}]\subseteq A^{+},\qquad [A^{+},A^{+}]\subseteq A^{-}.
$$

*Proof.* For $x\in A$ write $\epsilon(x)=+1$ when $x\in A^{-}$ and $\epsilon(x)=-1$ when $x\in A^{+}$, so that $\theta(x)=\epsilon(x)x$. Since $\theta$ is an automorphism,
$$
\theta([x,y])=[\theta(x),\theta(y)]=\epsilon(x)\epsilon(y)[x,y],
$$
so $[x,y]$ lies in $A^{-}$ when the product of the signs is $+1$ and in $A^{+}$ when it is $-1$. The three cases are the three displays.

**Corollary.** $A^{-}$ is a Lie subalgebra of $A$; $A^{+}$ is a Lie $A^{-}$-module and is not a Lie subalgebra in general, since $[A^{+},A^{+}]\subseteq A^{-}$ and the two sectors intersect in zero.

**Remark (the grading).** A $\mathbb{Z}/2$-graded Lie algebra is a Lie algebra $L=L_{0}\oplus L_{1}$ with $[L_{i},L_{j}]\subseteq L_{i+j\bmod 2}$, equivalently a Lie algebra with an involutive automorphism $\theta$ and $L_{0}$ and $L_{1}$ its eigenspaces of eigenvalue $+1$ and $-1$. The pair $(A,\theta)$ is therefore the $\mathbb{Z}/2$-graded Lie algebra $L_{0}=A^{-}$, $L_{1}=A^{+}$, and the involution of the grading is $\theta$. The associative product is not graded by $\sigma$: for $x,y\in A^{-}$ the product $xy$ has a part in $A^{+}$ and a part in $A^{-}$, and only its antisymmetric part $[x,y]$ lies in $A^{-}$ and its symmetric part $\tfrac12(xy+yx)$ in $A^{+}$.

**Remark (the pair).** A **symmetric pair** is a pair $(\mathfrak g,\mathfrak k)$ with $\mathfrak g$ a Lie algebra and $\mathfrak k$ the fixed space of an involutive automorphism $\theta$ of $\mathfrak g$; the anti-fixed space is conventionally written $\mathfrak p$. For the material sector the pair is $(\mathfrak g,A^{-})$ with $\mathfrak k=A^{-}$ and $\mathfrak p=A^{+}$. The standard theory of the pair, the criterion that makes $\mathfrak p$ a module over $\mathfrak k$, and the curvature of the infinitesimal symmetric space belong to [Symmetric Pairs and Cartan Pairs: the Reductivity Criterion](symmetric-pairs-and-cartan-pairs-the-reductivity-criterion.html) and [Symmetric Pairs of a Lie Algebra](symmetric-pairs-of-a-lie-algebra.html).

**The mixed commutator.** One of the three rules is the one that is easy to miss: $[A^{+},A^{-}]\subseteq A^{+}$, not $A^{-}$. The informational sector does not act on the material sector by commutators; the material sector acts on the informational sector by commutators, because $[A^{-},A^{+}]\subseteq A^{+}$. The inner action on $A^{-}$ is by $A^{-}$ itself, $\operatorname{ad}_x(y)=[x,y]$ with $x,y\in A^{-}$.

## Orthogonality of the Killing Form

Assume in this section that $A$ is finite-dimensional over $k$. The Killing form of the Lie algebra $(A,[\ ,\ ])$ is
$$
K(x,y)=\operatorname{tr}(\operatorname{ad}_x\circ\operatorname{ad}_y).
$$

**Theorem (orthogonality).** Let $K$ be the Killing form of $(A,[\ ,\ ])$. Then
$$
K(A^{-},A^{+})=0,
$$
and $K$ restricts to invariant symmetric bilinear forms on $A^{-}$ and on $A^{+}$ separately.

*Proof.* The Killing form is invariant and every automorphism of the Lie algebra preserves it: $K(\theta x,\theta y)=K(x,y)$ because $\theta$ conjugates $\operatorname{ad}_x$ to $\operatorname{ad}_{\theta x}$. For $x\in A^{+}$ and $y\in A^{-}$ one has $\theta x=-x$ and $\theta y=y$, hence
$$
K(x,y)=K(\theta x,\theta y)=K(x,-y)=-K(x,y),
$$
so $K(x,y)=0$. The restriction to $A^{-}$ is invariant because $A^{-}$ is a subalgebra and $K$ is invariant on $A$; the restriction to $A^{+}$ is invariant in the sense of the module, since $[A^{-},A^{+}]\subseteq A^{+}$ and the invariance of $K$ on $A$ gives $K([x,a],b)=K(x,[a,b])$ for $x\in A^{-}$, $a,b\in A^{+}$.

**Remark (the restriction is not the Killing form of the sector).** The form $K|_{A^{-}}$ is an invariant form on $\mathfrak g^{-}$, not the Killing form of $\mathfrak g^{-}$ in general. For $A=M_{2}(\mathbb R)$ with $\sigma(X)=X^{\mathsf T}$, $A^{-}=\mathfrak{so}(2)$ is one-dimensional and abelian, so its Killing form is zero, while the restriction of the Killing form of $\mathfrak{gl}_2(\mathbb R)$ to $A^{-}$ is non-zero: with $X=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ the form of $\mathfrak{gl}_2(\mathbb R)$ is $4\operatorname{tr}(X^{2})-2(\operatorname{tr}X)^{2}=-8$. Another example is $A=M_{2}(\mathbb C)$ with the conjugate transpose: the Killing form of $\mathfrak{gl}_2(\mathbb C)$ as a real Lie algebra is $8\operatorname{Re}\operatorname{tr}(XY)-4\operatorname{Re}(\operatorname{tr}X\operatorname{tr}Y)$, whose restriction to $\mathfrak{u}(2)$ is twice the Killing form of $\mathfrak{u}(2)$. The Killing form of the sector is computed in the sector alone, by [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html) and [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html).

## When the Pair Is Cartan

**Definition.** A symmetric pair $(\mathfrak g,\mathfrak k)$ with involution $\theta$ is a **Cartan pair** when there is a nondegenerate invariant symmetric bilinear form $B$ on $\mathfrak g$ for which
$$
B_{\theta}(x,y)=-B(x,\theta y)
$$
is positive definite on $\mathfrak g$.

**Theorem (the matrix algebra with conjugate transpose).** Let $A=M_{n}(\mathbb C)$ with $\sigma(X)=X^{*}$, the conjugate transpose, and let $\mathfrak g=\mathfrak{gl}_n(\mathbb C)$ as a real Lie algebra. Then $A^{-}=\mathfrak u(n)$ and $A^{+}=\operatorname{Herm}_n(\mathbb C)$, the map $\theta=-\sigma$ is the Cartan involution of $\mathfrak g$, and the pair $(\mathfrak g,\mathfrak u(n))$ is a Cartan pair for $B(X,Y)=\operatorname{Re}\operatorname{tr}(XY)$.

*Proof.* The form $B(X,Y)=\operatorname{Re}\operatorname{tr}(XY)$ is symmetric, invariant because the trace is cyclic, and nondegenerate because $B(X,\overline{X}^{\mathsf T})=\sum_{i,j}|X_{ij}|^{2}>0$ for $X\neq0$. For $X\in\mathfrak g$,
$$
B_{\theta}(X,X)=-B(X,\theta X)=-\operatorname{Re}\operatorname{tr}(X(-X^{*}))=\operatorname{Re}\operatorname{tr}(XX^{*})=\sum_{i,j}|X_{ij}|^{2}>0,
$$
so $B_{\theta}$ is positive definite. The fixed space of $\theta$ is the anti-fixed space of $\sigma$, that is $\mathfrak u(n)$, and the anti-fixed space of $\theta$ is the Hermitian matrices.

**Corollary (the real and quaternionic cases).** The pair $(\mathfrak{gl}_n(\mathbb R),\mathfrak{so}(n))$ for $\sigma(X)=X^{\mathsf T}$ is a Cartan pair for $B(X,Y)=\operatorname{tr}(XY)$, since $B_{\theta}(X,X)=\operatorname{tr}(XX^{\mathsf T})=\sum_{i,j}X_{ij}^{2}>0$; the pair $(\mathfrak{gl}_n(\mathbb H),\mathfrak{sp}(n))$ for the quaternionic conjugate transpose is a Cartan pair for the real part of the trace form. In all three cases $\theta=-\sigma$ is a Cartan involution and $A^{-}$ is the compact part.

**Proposition (the split case is not Cartan).** Let $A=M_{2}(\mathbb R)$ with the symplectic involution $\sigma(X)=JX^{\mathsf T}J^{-1}$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. Then $A^{-}=\mathfrak{sl}_2(\mathbb R)$ and the pair $(\mathfrak{gl}_2(\mathbb R),\mathfrak{sl}_2(\mathbb R))$ is not a Cartan pair.

*Proof.* A Cartan pair has compact fixed algebra: if $B_{\theta}$ is positive definite, the automorphism $\theta$ is the Cartan involution of $\mathfrak g$ and $\mathfrak k$ is the Lie algebra of a compact subgroup. The algebra $\mathfrak{sl}_2(\mathbb R)$ is noncompact: its Killing form has signature $(2,1)$, and no nondegenerate invariant form makes $-B(\cdot,\theta\cdot)$ positive definite on $\mathfrak{gl}_2(\mathbb R)$ with fixed space $\mathfrak{sl}_2(\mathbb R)$. Equivalently, the element $H=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ has $\operatorname{ad}_{H}$ with real eigenvalues $\pm2$, so the inner automorphism group of $A^{-}$ is not compact.

**Remark (the reductive case).** For a finite-dimensional $\mathrm{C}^{*}$-algebra the pair $(A,A^{-})$ is a Cartan pair in the reductive sense above; the invariant form is the trace form and not the Killing form when $\mathfrak g^{-}$ has a centre, because the Killing form of a reductive algebra has the centre in its radical. The case $A=M_2(\mathbb C)$, $A^{-}=\mathfrak u(2)$ has $B_{\theta}$ positive definite and $K$ of rank three with radical $i\mathbb R I$. The distinction between the two forms is the subject of [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html).

## Relation to the Jordan Structure on $A^{+}$

**Proposition.** The symmetrised product $\tfrac12(xy+yx)$ makes $A^{+}$ a Jordan algebra and does not close on $A^{-}$: for $x,y\in A^{-}$,
$$
\sigma(xy+yx)=yx+xy,
\qquad
\tfrac12(xy+yx)\in A^{+},\qquad
\tfrac12(xy-yx)\in A^{-}.
$$

*Proof.* For $x,y\in A^{-}$ one has $\sigma(xy)=\sigma(y)\sigma(x)=(-y)(-x)=yx$, so $\sigma(xy+yx)=yx+xy$; the symmetrised element is fixed by $\sigma$ and the antisymmetrised element is anti-fixed. The Jordan axioms for $A^{+}$ are [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html).

**Remark (the two halves of one pair).** The symmetric pair has $\mathfrak k=A^{-}$ and $\mathfrak p=A^{+}$. The fixed part carries the Lie structure of the commutator and is not closed under the Jordan product; the complement carries the Jordan structure of the symmetrised product and is not a Lie subalgebra. The single identity $\theta=-\sigma$ produces both halves, and the two algebraic structures are the degree-zero and degree-one readings of one grading.

## Examples

**Theorem (the standard instances).** The table gives the pair, the involution and the symmetric space.

| $A$ | $\sigma$ | $A^{-}$ | $A^{+}$ | pair |
|---|---|---|---|---|
| $M_n(\mathbb R)$ | transpose | $\mathfrak{so}(n)$ | $\operatorname{Sym}_n(\mathbb R)$ | $(\mathfrak{gl}_n(\mathbb R),\mathfrak{so}(n))$, Cartan |
| $M_n(\mathbb R)$ | $X\mapsto GX^{\mathsf T}G^{-1}$, $G$ symmetric of signature $(p,q)$ | $\mathfrak{so}(p,q)$ | $G$-symmetric matrices | $(\mathfrak{gl}_n(\mathbb R),\mathfrak{so}(p,q))$, Cartan only when $G$ is definite |
| $M_{2m}(\mathbb R)$ | symplectic $X\mapsto JX^{\mathsf T}J^{-1}$ | $\mathfrak{sp}(2m,\mathbb R)$ | $J$-symmetric matrices | $(\mathfrak{gl}_{2m}(\mathbb R),\mathfrak{sp}(2m,\mathbb R))$, not Cartan |
| $M_n(\mathbb C)$ | conjugate transpose | $\mathfrak{u}(n)$ | $\operatorname{Herm}_n(\mathbb C)$ | $(\mathfrak{gl}_n(\mathbb C),\mathfrak{u}(n))$, Cartan |
| $M_n(\mathbb C)$ | transpose | $\mathfrak{so}(n,\mathbb C)$ | complex symmetric matrices | complex pair, not a real Cartan pair |
| $M_n(\mathbb H)$ | quaternionic conjugate transpose | $\mathfrak{sp}(n)$ | quaternionic Hermitian matrices | Cartan |
| $\mathbb H$ | quaternion conjugation | $\operatorname{Im}\mathbb H=\mathfrak{su}(2)$ | $\mathbb R$ | $(\mathbb H,\mathfrak{su}(2))$ |
| $\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$ | symplectic involution | $\mathfrak{sl}_2(\mathbb R)$ | scalars $\mathbb R$ | not Cartan |
| $\mathbb B\cong M_2(\mathbb C)$ | Hermitian conjugation ${}^{*}$ | $\mathbb B_{\Phi}\cong\mathfrak{u}(2)$ | $\mathbb B_{\Psi}\cong\operatorname{Herm}_2(\mathbb C)$ | $(\mathfrak{gl}_2(\mathbb C),\mathfrak{u}(2))$, Cartan |

*Proof of the matrix rows.* The condition $\sigma(X)=-X$ is the stated linear condition: for the transpose it is $X^{\mathsf T}+X=0$, of dimension $n(n-1)/2$; for the conjugate transpose it is $X^{*}+X=0$, the skew-Hermitian matrices, of real dimension $n^{2}$; for the quaternionic conjugate transpose it is $X^{*}+X=0$ over $\mathbb H$, of real dimension $n(2n+1)$. For the symplectic involution on $M_{2m}(\mathbb R)$ the condition is $JX^{\mathsf T}+XJ=0$, which is the defining equation of $\mathfrak{sp}(2m,\mathbb R)$ of dimension $m(2m+1)$. For the indefinite transpose with symmetric invertible $G$ the condition is $GX^{\mathsf T}+XG=0$, which is the defining equation of $\mathfrak{so}(G)$; when $G$ has signature $(p,q)$ this is $\mathfrak{so}(p,q)$, of dimension $n(n-1)/2$. The identifications of the biquaternion instance are those of [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html), §*The Examples*.

**The biquaternion instance in its own notation.** For $A=\mathbb B$ with the Hermitian conjugation ${}^{*}$ one has
$$
A^{-}=\mathbb B_{\Phi}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^{3}\},\qquad
A^{+}=\mathbb B_{\Psi}=\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^{3}\},
$$
and the involution of the pair is $\theta=-{}^{*}$. The bracket rules are $\mathbb B_{\Phi}$ closed under the commutator, $[\mathbb B_{\Phi},\mathbb B_{\Psi}]\subseteq\mathbb B_{\Psi}$ and $[\mathbb B_{\Psi},\mathbb B_{\Psi}]\subseteq\mathbb B_{\Phi}$. Under the matrix model $\mathsf M_2$ with $\mathsf M_2(\vec e_k)=-i\sigma_k$ the pair is $(\mathfrak{gl}_2(\mathbb C),\mathfrak{u}(2))$, the pair of the fifth row. The general theory of the material sector on biquaternions is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## Summary

For an associative algebra with involution over a field of characteristic not two, $\theta=-\sigma$ is an involutive automorphism of the Lie algebra $(A,[\ ,\ ])$ with fixed space the material sector $A^{-}$ and anti-fixed space the informational sector $A^{+}$. Hence $(A,A^{-})$ is a symmetric pair and $A=A^{-}\oplus A^{+}$ is a $\mathbb{Z}/2$-graded Lie algebra with bracket rules $[A^{-},A^{-}]\subseteq A^{-}$, $[A^{-},A^{+}]\subseteq A^{+}$ and $[A^{+},A^{+}]\subseteq A^{-}$. The Killing form of $A$ is orthogonal on the two sectors, $K(A^{-},A^{+})=0$; the restriction $K|_{A^{-}}$ is an invariant form on $\mathfrak g^{-}$, not the Killing form of $\mathfrak g^{-}$ in general. When the pair is Cartan, the invariant form is the trace form and $A^{-}$ is the compact part; this holds for the transpose involution on $M_n(\mathbb R)$ with a definite form, for the conjugate transpose on $M_n(\mathbb C)$, and for the quaternionic conjugate transpose on $M_n(\mathbb H)$, and fails for the symplectic involution on $M_{2m}(\mathbb R)$ and for indefinite forms of split signature. The complement $A^{+}$ is the Jordan half of the same pair and is not a Lie subalgebra.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A^{+},A^{-}$ | fixed and anti-fixed spaces of $\sigma$ |
| $\theta=-\sigma$ | the Lie involution of $(A,[\ ,\ ])$ |
| $[\ ,\ ]$ | commutator $[x,y]=xy-yx$ |
| $\mathfrak g=(A,[\ ,\ ])$ | the ambient Lie algebra |
| $(\mathfrak g,A^{-})$ | the symmetric pair with $\mathfrak k=A^{-}$, $\mathfrak p=A^{+}$ |
| $K$ | Killing form of $\mathfrak g$ |
| $B_{\theta}(x,y)=-B(x,\theta y)$ | Cartan form of an invariant symmetric $B$ |
| $\mathbb B_{\Phi},\mathbb B_{\Psi},{}^{*}$ | biquaternion material sector, informational sector, Hermitian conjugation |

## Further Reading

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The decomposition and the closure table.
- [The Commutator Lie Algebra of a Material Sector](the-commutator-lie-algebra-of-a-material-sector.html). The bracket, the centre, the Killing form and the instances.
- [Symmetric Pairs and Cartan Pairs: the Reductivity Criterion](symmetric-pairs-and-cartan-pairs-the-reductivity-criterion.html). The criterion $[\mathfrak k,\mathfrak p]\subseteq\mathfrak p$ and the Cartan condition.
- [Symmetric Pairs of a Lie Algebra](symmetric-pairs-of-a-lie-algebra.html). The curvature and the classification of the pairs.
- [Graded Lie Algebras with an Involution](graded-lie-algebras-with-an-involution.html). The $\mathbb{Z}/2$-grading and the involution compatible with it.
- [The Lie and the Jordan Identities on the Two Halves](the-lie-and-the-jordan-identities-on-the-two-halves.html). The Jordan algebra $A^{+}$ and the Lie algebra $A^{-}$.
- [The Structure of a Material Lie Algebra](the-structure-of-a-material-lie-algebra.html). Radical, Levi decomposition and the Killing radical.
- [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html). The invariant forms of the reductive case.
