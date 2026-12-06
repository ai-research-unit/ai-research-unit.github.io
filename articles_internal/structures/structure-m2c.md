# __The Structures of $M_2(\mathbb{C})$__

## Introduction

**$M_2(\mathbb{C})$ is four complex dimensions wide and carries fifteen layers of structure, and the layers have different dimensions, different operations and different vocabularies.** The algebra has dimension four, its centre one, its maximal commutative subalgebras two, its Lie algebra four, its group four. A sentence about $M_2(\mathbb{C})$ is exact only when the layer is named.

**One confusion is systematic, and this article settles it first: the set of matrices with a zero row is a right ideal, not a left one.** The set with a zero column is the left ideal. The two sets differ, the transpose exchanges them, and $E_{21}E_{11}=E_{21}$ is the one-line witness.

**The article is an inventory, one section per layer.** Each layer is defined, its dimension is stated, and the result is carried by a proof, a computation, or a link to the article that proves it. The companion articles hold the long arguments; this one holds the map.

## The Inventory

The table lists the layers in the order in which they are built. Dimensions are complex unless the row says otherwise. Two symbols are defined in full below and used in the table: $L_U$ is the left ideal of the matrices that kill a subspace $U$ of $\mathbb{C}^{2}$, and $R_W$ is the right ideal of the matrices whose image lies in $W$.

| layer | object | dimension | the data that fixes it |
|---|---|---|---|
| associative algebra | $M_2(\mathbb{C})$ | $4$ | four matrix units and $E_{ij}E_{kl}=\delta_{jk}E_{il}$ |
| centre | $\mathbb{C}I$ | $1$ | the scalars |
| two-sided ideals | $0$ and $M_2(\mathbb{C})$ | — | simplicity |
| left ideals | $L_U=\{A:U\subseteq\ker A\}$ | $0,2,4$ | a subspace $U$; three levels, a $\mathbb{P}^1$ in the middle |
| right ideals | $R_W=\{A:\operatorname{im}A\subseteq W\}$ | $0,2,4$ | a subspace $W$, the transpose of the left case |
| socle | the whole algebra | $4$ | the sum of the minimal left ideals, which is $M_2(\mathbb{C})$ |
| maximal commutative subalgebras | $\mathbb{C}\times\mathbb{C}$ or $\mathbb{C}[x]/(x^2)$ | $2$ | one non-scalar element |
| Lie algebra | $\mathfrak{gl}_2(\mathbb{C})$ | $4$ | the commutator $[A,B]=AB-BA$ |
| centre of the Lie algebra | $\mathbb{C}I$ | $1$ | the same line |
| Cartan subalgebra | the diagonal matrices | $2$ | maximal abelian and self-normalising |
| Borel subalgebra | the upper-triangular matrices | $3$ | maximal solvable |
| simple part | $\mathfrak{sl}_2(\mathbb{C})$ | $3$ | trace zero |
| group | $\mathrm{GL}_2(\mathbb{C})$ | $4$ | the invertible matrices |
| maximal torus | $T\cong(\mathbb{C}^{\times})^{2}$ | $2$ | invertible diagonal |
| Borel subgroup | $B$ | $3$ | invertible upper triangular |
| special linear group | $\mathrm{SL}_2(\mathbb{C})$ | $3$ | determinant one |
| projective group | $\mathrm{PGL}_2(\mathbb{C})$ | $3$ | the automorphisms of the algebra |
| regular module | $\mathbb{C}^{2}\oplus\mathbb{C}^{2}$ | $4$ | left multiplication on the algebra |
| parabolic subalgebras | the algebra and the Borel | $2$ | the compositions of $2$ |
| complete flag variety | $\mathbb{P}^{1}$ | $1$ | the chains $0\subset V_{1}\subset\mathbb{C}^{2}$ |
| Weyl group | $S_{2}$ | $2$ | the swap of the two diagonal entries |
| $\mathfrak{so}_2$ | $\mathbb{C}J$ | $1$ | skew matrices, abelian |
| $\mathfrak{sp}_2$ | $\mathfrak{sl}_2(\mathbb{C})$ | $3$ | the symplectic condition, which is tracelessness |
| Betti numbers | $1,1$ | — | $b_{0}=b_{2}=1$ |

**The layers are not redundant descriptions of one object.** A subspace can be a subalgebra and not an ideal, an ideal and not a unital subalgebra, a Lie subalgebra and not an associative subalgebra. The dimensions in the table differ, and every difference is a place where a statement can be true on one layer and false on the next.

## The Associative Algebra

**The algebra is the set of arrays with the entrywise sum and the matrix product, and four matrices span it.**

$$
E_{11}=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad
E_{21}=\begin{pmatrix}0&0\\1&0\end{pmatrix},\quad
E_{22}=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$

**The product rule is the whole multiplication table,**

$$
E_{ij}E_{kl}=\delta_{jk}\,E_{il},
$$

so the algebra is associative, unital, of complex dimension $4$ and real dimension $8$, and non-commutative, because $E_{12}E_{21}=E_{11}$ while $E_{21}E_{12}=E_{22}$.

**The algebra is not a domain.** $E_{11}E_{22}=0$ and $E_{12}^{2}=0$, so there are zero-divisor pairs and nilpotents at the first opportunity. Invertibility is decided by the determinant, and the determinant is the algebraic norm of the biquaternion carrier.

### The Centre

**The centre is the line of scalars.** Let $A=\begin{pmatrix}a&b\\ c&d\end{pmatrix}$. From $AE_{11}=E_{11}A$ one reads $b=0$ and $c=0$, so $A$ is diagonal. From $AE_{12}=E_{12}A$ one reads $a=d$. So $A=aI$, and the centre is $\mathbb{C}I$, of dimension $1$.

### Rank, Trace and Determinant

**The rank takes three values, and each value has a stratum.**

| rank | set | complex dimension | equation |
|---|---|---|---|
| $0$ | $\{0\}$ | $0$ | $A=0$ |
| $1$ | the rank-one cone minus the origin | $3$ | $\det A=0$, $A\neq0$ |
| $2$ | the invertible set | $4$ | $\det A\neq0$ |

**The trace and the determinant are the two coefficients of the characteristic polynomial,**

$$
\chi_A(\lambda)=\lambda^{2}-(\operatorname{tr}A)\lambda+\det A,
$$

and they are the two invariant functions under conjugation that generate the rest. Their difference from the biquaternion side is only the carrier: $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2\,\mathrm{Sc}\,\tilde Q$ and $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_\natural$.

### Central Simplicity

**The algebra is central simple of degree two.** It is simple as a ring, its centre is the scalars, and its dimension over the centre is $4=2^{2}$. Equivalently $M_2(\mathbb{C})\cong\operatorname{End}_{\mathbb{C}}(\mathbb{C}^{2})$, and the transpose is an anti-isomorphism onto the opposite algebra.

## The Ideals

### The Two-Sided Ideals

**There are exactly two: $0$ and the algebra.**

**Proof.** Let $I\neq0$ be a two-sided ideal and let $A\in I$ with $A_{ij}\neq0$. For any $p,q$,

$$
E_{pq}=\frac{1}{A_{ij}}\,E_{pi}\,A\,E_{jq}\in I,
$$

because the product keeps the $(p,q)$-entry $A_{ij}$ and kills the others. The matrix units span, so $I=M_2(\mathbb{C})$.

**The consequence is that the algebra has no proper quotient.** Every nonzero two-sided ideal is the whole algebra, so the only quotients are $0$ and $M_2(\mathbb{C})$, and every nonzero element generates the unit ideal. This is what the word *simple* means, and it is decided by the identity $E_{ij}=E_{ik}E_{kj}$: a two-sided ideal that contains one entry of one matrix contains every matrix unit.

### The Left and the Right Ideals

**A left ideal is a subspace stable under multiplication on the left, $M_2(\mathbb{C})L\subseteq L$.** The right ideals are defined by $RM_2(\mathbb{C})\subseteq R$, and the two-sided ideals are the subspaces that are both.

**The left ideals are the sets that kill a fixed subspace,**

$$
L_U=\{A:U\subseteq\ker A\},\qquad U\subseteq\mathbb{C}^{2},
$$

of dimension $2(2-\dim U)$, because such an $A$ is a map $\mathbb{C}^{2}/U\to\mathbb{C}^{2}$.

**The right ideals are the sets with the image inside a fixed subspace,**

$$
R_W=\{A:\operatorname{im}A\subseteq W\},\qquad W\subseteq\mathbb{C}^{2},
$$

of dimension $2\dim W$.

### The Three Levels

| $U$ | $L_U$ | dimension |
|---|---|---|
| $\mathbb{C}^{2}$ | $0$ | $0$ |
| a line | the minimal left ideals | $2$ |
| $0$ | $M_2(\mathbb{C})$ | $4$ |

**The minimal left ideals are parametrised by the lines of $\mathbb{C}^{2}$, so they form a projective line.** A left ideal of dimension $2$ contains no smaller nonzero left ideal, because the dimensions are $0$, $2$ and $4$; the lines of a two-dimensional space form $\mathbb{P}^1$.

### The Two Shapes, Side by Side

**The shape of the set decides the side, and the criterion is one product.**

| set | matrix form | left ideal | right ideal |
|---|---|---|---|
| zero second column | $\begin{pmatrix}a&0\\ c&0\end{pmatrix}=M_2(\mathbb{C})E_{11}$ | yes | no |
| zero bottom row | $\begin{pmatrix}a&b\\ 0&0\end{pmatrix}$ | no | yes |

**The zero-second-column set is a left ideal** because $(AB)e_{2}=A(Be_{2})=0$ whenever $Be_{2}=0$. It is $L_{\mathbb{C}e_{2}}$, and it is also $M_2(\mathbb{C})E_{11}$.

**The zero-bottom-row set is a right ideal and not a left ideal.** It is $R_{\mathbb{C}e_{1}}$, because its columns lie in $\mathbb{C}e_{1}$, and right multiplication keeps them there: the columns of $BA$ are combinations of the columns of $A$. The witness is exact:

$$
E_{21}\,E_{11}=E_{21},
$$

where $E_{11}$ has a zero bottom row and the product does not. So left multiplication by $E_{21}$ carries the set outside itself.

**The transpose exchanges the two families.** $\operatorname{im}A^{\mathsf T}=(\ker A)^{\perp}$, so $A\in L_U$ exactly when $A^{\mathsf T}\in R_{U^{\perp}}$. The two families are therefore the same list read through an anti-isomorphism, and that is why a statement about a left ideal does not transfer to the right side until the transpose is named.

### The Socle

**The socle is the whole algebra, of complex dimension $4$.** The minimal left ideals are the columns $M_2P$ with $P$ of rank one, and two of them already span, as the split of the regular module below shows; so the regular module is semisimple and equals its socle.

**The union of the minimal left ideals is not the socle.** A rank-one element $uv^{\mathsf T}$ kills the hyperplane $v^{\perp}$ and lies in $L_{v^{\perp}}$, so the union of the pencil is the set of elements of rank at most one, of complex dimension $3$. That set is not a subspace: $E_{11}+E_{22}=I$ has rank $2$. The socle is the sum of the minimal left ideals, and the sum is the algebra. This is the one place in the inventory where the union and the sum must be kept apart.

**Each minimal left ideal is a copy of $\mathbb{C}^{2}$ as a left module, and the regular module splits,**

$$
M_2(\mathbb{C})\cong\mathbb{C}^{2}\oplus\mathbb{C}^{2},
$$

the two summands being $M_2(\mathbb{C})E_{11}$ and $M_2(\mathbb{C})E_{22}$. The algebra is semisimple, the module has length $2$, and the endomorphism ring of either summand is $\mathbb{C}$.

## The Maximal Commutative Subalgebras

**The maximal dimension of a commutative subalgebra is $2$, and every such subalgebra is generated by one element.**

**Proof of the bound.** Let $C$ be commutative. If every element of $C$ is scalar then $\dim C\le1$. Otherwise $C$ contains a non-scalar $A$, and $C$ lies in the centraliser of $A$. A non-scalar $2\times2$ matrix has a minimal polynomial of degree $2$, so its centraliser is $\mathbb{C}[A]$, of dimension $2$. Hence $\dim C\le2$.

**Proof of the generation.** A commutative subalgebra of dimension $2$ contains a non-scalar $A$, is contained in $\mathbb{C}[A]$, and has the same dimension, so it is $\mathbb{C}[A]$. Its isomorphism type is $\mathbb{C}[x]/(m_A(x))$, and $m_A$ has degree $2$.

### The Two Classes

| class | algebra | nontrivial idempotents | nilpotents | normaliser in $\mathrm{GL}_2(\mathbb{C})$ |
|---|---|---|---|---|
| split | $\mathbb{C}\times\mathbb{C}$ | two, $E_{11}$ and $E_{22}$ | none | the monomial group, dimension $2$ |
| local | $\mathbb{C}[x]/(x^{2})$ | none | one line, $\mathbb{C}N$ | the Borel, dimension $3$ |

**The split case is the diagonal.** The discriminant $(\operatorname{tr}A)^{2}-4\det A$ is nonzero, the minimal polynomial has two distinct roots, and the algebra is $\mathbb{C}\times\mathbb{C}$.

**The local case is the dual numbers.** Take $N=E_{12}$, so $N^{2}=0$ and $\mathbb{C}[N]=\{aI+bN\}$, the matrices $\begin{pmatrix}a&b\\ 0&a\end{pmatrix}$. This is $\mathbb{C}[x]/(x^{2})$, and it contains exactly one nonzero nilpotent line.

**A normaliser computation separates the two.** If $g$ is upper triangular and invertible then $gNg^{-1}=(g_{11}/g_{22})N$, so the Borel normalises $\mathbb{C}[N]$, and the Borel has dimension $3$. If $g$ has a nonzero entry in position $(2,1)$ then $gNg^{-1}$ leaves the space $\mathbb{C}\{I,N\}$, as one checks on the entries. So the normaliser of the local class is the Borel. The normaliser of the diagonal class is the monomial group, of dimension $2$.

### Maximal Commutative Is Not Cartan

**Only the split class is a Cartan subalgebra of $\mathfrak{gl}_2(\mathbb{C})$.** A Cartan subalgebra is abelian, self-normalising and reductive in the ambient algebra. The diagonal algebra satisfies all three. The dual-number algebra is abelian and maximal commutative, but its normaliser is the Borel, so it is not self-normalising, and it is not a Cartan subalgebra. The distinction matters in the Lie theory: the Cartan subalgebras of $\mathfrak{gl}_2$ form one conjugacy class, the diagonal one, while the maximal commutative subalgebras form two.

## The Lie Algebra

**With the commutator, the algebra becomes $\mathfrak{gl}_2(\mathbb{C})$, of dimension $4$.**

**The Lie algebra splits as a centre and a simple part,**

$$
\mathfrak{gl}_2(\mathbb{C})=\mathfrak{sl}_2(\mathbb{C})\oplus\mathbb{C}I,
$$

with $\mathfrak{sl}_2(\mathbb{C})$ the traceless matrices, of dimension $3$. The split is a direct sum of Lie algebras because $I$ is central, and $\mathfrak{sl}_2(\mathbb{C})$ is simple of type $A_1$: its only ideals are $0$ and itself, and $[\mathfrak{sl}_2,\mathfrak{sl}_2]=\mathfrak{sl}_2$.

**The Killing form has rank $3$ and radical the centre.** On the basis $(E_{11},E_{12},E_{21},E_{22})$ the Gram matrix of $\kappa(X,Y)=\operatorname{tr}(\operatorname{ad}_X\operatorname{ad}_Y)$ is

$$
\begin{pmatrix}2&0&0&-2\\ 0&0&4&0\\ 0&4&0&0\\ -2&0&0&2\end{pmatrix},
$$

of rank $3$, with kernel spanned by $E_{11}+E_{22}=I$. So $\kappa(I,\cdot)=0$, which is also immediate because $\operatorname{ad}_I=0$, and the radical is exactly the centre. The restriction to $\mathfrak{sl}_2(\mathbb{C})$ is non-degenerate, which is Cartan's criterion for the semisimplicity of the simple part.

### The Root Decomposition

**The diagonal Cartan algebra diagonalises the two off-diagonal lines,**

$$
\mathfrak{gl}_2(\mathbb{C})=\mathfrak{h}\oplus\mathfrak{n}_+\oplus\mathfrak{n}_-,\qquad
\mathfrak{h}=\mathbb{C}\{E_{11},E_{22}\},\quad
\mathfrak{n}_+=\mathbb{C}E_{12},\quad
\mathfrak{n}_-=\mathbb{C}E_{21},
$$

with dimensions $2+1+1$. The brackets are

$$
[\mathfrak{h},\mathfrak{n}_\pm]\subseteq\mathfrak{n}_\pm,\qquad
[\mathfrak{n}_+,\mathfrak{n}_-]\subseteq\mathfrak{h},\qquad
[\mathfrak{h},\mathfrak{h}]=0 .
$$

**The two roots are opposite, and the system is $A_1$.** With $H=\operatorname{diag}(a,-a)$ one has $[H,E_{12}]=2aE_{12}$ and $[H,E_{21}]=-2aE_{21}$, so the roots are $\pm\alpha$ with $\alpha(H)=2a$, and the coroot is $E_{11}-E_{22}$.

### The Named Lie Subalgebras

| subalgebra | matrices | dimension | property |
|---|---|---|---|
| $0$ | — | $0$ | — |
| a line | $\mathbb{C}X$ | $1$ | abelian |
| $\mathfrak{h}$ | diagonal | $2$ | abelian, self-normalising, Cartan |
| $\mathbb{C}\{I,N\}$ | $\begin{pmatrix}a&b\\ 0&a\end{pmatrix}$ | $2$ | abelian, not self-normalising |
| $\mathbb{C}\{E_{11},E_{21}\}$ | $\begin{pmatrix}a&0\\ c&0\end{pmatrix}$ | $2$ | solvable, not abelian |
| $\mathfrak{b}=\mathfrak{h}\oplus\mathfrak{n}_+$ | upper triangular | $3$ | solvable, maximal |
| $\mathfrak{sl}_2(\mathbb{C})$ | traceless | $3$ | simple, $A_1$ |
| $\mathfrak{gl}_2(\mathbb{C})$ | all | $4$ | reductive, centre $\mathbb{C}I$ |

**The Borel subalgebra is the upper-triangular one, and it is maximal solvable.** Its derived algebra is $\mathfrak{n}_+$, of dimension $1$, so the derived series reaches $0$ in two steps; no larger subalgebra is solvable, because any element with a nonzero entry in position $(2,1)$ generates $\mathfrak{n}_-$ by bracketing and then $\mathfrak{h}$.

**The 2-dimensional row is not a single conjugacy class.** The Cartan algebra is abelian and contains no nonzero nilpotent; the column algebra $\mathbb{C}\{E_{11},E_{21}\}$ is solvable and not abelian, because $[E_{11},E_{21}]=-E_{21}$; the dual-number algebra is abelian and contains the nilpotent line $\mathbb{C}N$, so it is not conjugate to $\mathfrak{h}$.

### The Weight Spaces

**The adjoint module has three weights, one of them of multiplicity two.**

$$
\mathfrak{gl}_2=\mathfrak{h}_{0}\oplus\mathfrak{g}_{\alpha}\oplus\mathfrak{g}_{-\alpha},\qquad 4=2+1+1,
$$

and on $\mathfrak{sl}_2$ the zero weight drops to multiplicity one, so $3=1+1+1$. The weights of the standard module are $\varepsilon_{1}$ and $\varepsilon_{2}$, each of multiplicity one, and they are the two vertices of a segment; the dual module has weights $-\varepsilon_{1}$ and $-\varepsilon_{2}$.

**The root $\alpha=\varepsilon_{1}-\varepsilon_{2}$ is the difference of the two weights.** So the adjoint weights are $0$ and $\pm\alpha$, and the module $\operatorname{Sym}^{k}\mathbb{C}^{2}$ has weights $k\varepsilon_{1},(k-1)\varepsilon_{1}+\varepsilon_{2},\dots,k\varepsilon_{2}$, one for each of its $k+1$ dimensions.

**The Weyl vector is half the root.** $\rho=\tfrac12(\varepsilon_{1}-\varepsilon_{2})=\tfrac12\alpha$, and the Weyl dimension formula returns $k+1$ for the module of highest weight $k\omega$, which is $\operatorname{Sym}^{k}\mathbb{C}^{2}$.

## The Classical Subalgebras Inside

**The orthogonal algebra is one-dimensional and abelian.** The condition $X^{\mathsf T}J+JX=0$ with $J$ the rotation by a right angle gives the line $\mathbb{C}J$, so $\mathfrak{so}_{2}=\mathbb{C}J\cong\mathbb{C}$ as a Lie algebra, of dimension $1$.

**The symplectic algebra is the traceless algebra.** For $2\times2$ matrices the same condition $X^{\mathsf T}J+JX=0$ is equivalent to $\operatorname{tr}X=0$, so $\mathfrak{sp}_{2}=\mathfrak{sl}_{2}$, of dimension $3$.

**The two families are the two ends of order two.** $\mathfrak{so}_{2}$ sits inside $\mathfrak{sl}_{2}$ as a line, and $\mathfrak{sp}_{2}$ is all of it; the coincidence fails at order three, where $\mathfrak{so}_{3}\cong\mathfrak{sl}_{2}$ and no symplectic algebra exists.

## The Borel and the Parabolic Subalgebras

**There are two parabolics, and the only proper one is the Borel.** The compositions of $2$ are $(2)$ and $(1,1)$, of dimensions $4$ and $3$; the first is the algebra and the second is the upper-triangular algebra, so $2^{n-1}=2$ parabolic subalgebras and one of them is proper.

**The nilradical is one line and the derived length is two.** $\mathfrak{n}_{+}=\mathbb{C}E_{12}$, of dimension $n(n-1)/2=1$, and the derived series is $\mathfrak{b}\supset\mathfrak{n}_{+}\supset0$.

**Order two is the only order where the Borel is the only proper parabolic.** At $n=3$ the two maximal parabolics are proper and distinct from the Borel; here there is no room for an intermediate block size, so the Borel is the whole proper part of the parabolic list.

## The Flag Varieties

**The complete flag variety is the projective line.**

$$
\mathcal{F}=\mathrm{GL}_2(\mathbb{C})/B=\mathbb{P}^{1},\qquad \dim=4-3=1=n(n-1)/2 .
$$

**The partial flags are the point and the line.** $\mathrm{Gr}(1,2)=\mathbb{P}^{1}$, of dimension $k(n-k)=1$ for $k=1$, and $\mathrm{Gr}(2,2)$ is a point; the complete flag variety is again $\mathbb{P}^{1}$. So the whole list at order two is one point and one projective line.

**The bundle statement is exact and degenerate at once.** $\mathcal{F}\to\mathrm{Gr}(1,2)$ is an isomorphism, because a line in a plane has a unique complement inside the plane, so the fibre is a point in this case only.

## The Weyl Group and the Schubert Cells

**The Weyl group is $S_{2}$, of order $2$.** It is generated by the single reflection $s_{1}$, which swaps the two diagonal entries, and the Coxeter presentation is $s_{1}^{2}=1$.

**The Bruhat decomposition has two cells.**

$$
\mathrm{GL}_2(\mathbb{C})=B\sqcup B s_{1}B,\qquad \mathcal{F}=X_{1}\sqcup X_{s_{1}},\qquad X_{s_{1}}\cong\mathbb{C}^{1},
$$

the closed cell being the base point and the open cell its complement, of dimension $1$.

**The Mahonian numbers are $1,1$.** The $q$-factorial is $(1)(1+q)=1+q$, the maximum length is $\binom{2}{2}=1$, and the two counts match the two cells.

## The Betti Numbers

**The flag variety is a sphere, so there are two non-zero Betti numbers.**

$$
b_{0}=b_{2}=1,\qquad P(t)=1+t^{2},\qquad \chi(\mathcal{F})=2=2! .
$$

**The coinvariant algebra is $\mathbb{Z}[x_{1},x_{2}]/(e_{1},e_{2})$, of rank $2$.** It is generated by two elements of degree $2$ modulo the two elementary symmetric functions, and its Hilbert series is $1+t^{2}$.

**The rank is the product of the degrees.** The invariant ring of $S_{2}$ is $\mathbb{C}[e_{1},e_{2}]$ with degrees $1$ and $2$, and $1\cdot2=2!=2$, which is the Euler characteristic computed above.

## The Group

**Taking the invertible elements gives $\mathrm{GL}_2(\mathbb{C})$, of complex dimension $4$ and real dimension $8$.** It is connected, and the determinant is a surjection onto $\mathbb{C}^{\times}$ with kernel the special linear group:

$$
1\longrightarrow \mathrm{SL}_2(\mathbb{C})\longrightarrow \mathrm{GL}_2(\mathbb{C})\xrightarrow{\ \det\ }\mathbb{C}^{\times}\longrightarrow 1 .
$$

**The Lie algebra of the group is the Lie algebra of the previous section.** The exponential of a matrix lies in the group, and near the identity it is a local isomorphism. Over $\mathbb{C}$ the map is surjective: every invertible complex matrix has a logarithm. The failure belongs to the real form, where a matrix with a negative real eigenvalue and an odd number of Jordan blocks for it has no real logarithm, and the failure of injectivity belongs to both, because an eigenvalue is fixed only modulo $2\pi i$.

### The Subgroups

| subgroup | matrices | complex dimension | real dimension |
|---|---|---|---|
| $T\cong(\mathbb{C}^{\times})^{2}$ | invertible diagonal | $2$ | $4$ |
| $B$ | invertible upper triangular | $3$ | $6$ |
| $\mathrm{SL}_2(\mathbb{C})$ | $\det=1$ | $3$ | $6$ |
| $\mathrm{PGL}_2(\mathbb{C})$ | automorphisms of the algebra | $3$ | $6$ |
| $\mathrm{U}(2)$ | unitary | — | $4$ |
| $\mathrm{SU}(2)$ | unitary, $\det=1$ | — | $3$ |

**The torus is the maximal torus, and the Borel subgroup is the stabiliser of a line.** The quotient $B/T$ is the projective line, of dimension $1=3-2$, and $\mathrm{GL}_2(\mathbb{C})/B$ is the same projective line, the flag variety of the flag $0\subset\mathbb{C}e_{1}\subset\mathbb{C}^{2}$. The Bruhat decomposition has two cells, the closed one $B$ and the open one.

**The special linear group is simply connected and semisimple.** It is the double cover of $\mathrm{SO}_3(\mathbb{C})$, and the kernel of the cover is $\{\pm I\}$. The projective group is the quotient,

$$
\mathrm{PGL}_2(\mathbb{C})=\mathrm{GL}_2(\mathbb{C})/\mathbb{C}^{\times}I\cong\mathrm{SL}_2(\mathbb{C})/\{\pm I\}\cong\mathrm{SO}_3(\mathbb{C}),
$$

of dimension $3$. It is also the automorphism group of the algebra: every automorphism of $M_2(\mathbb{C})$ is inner, by the Skolem–Noether theorem, and two inner automorphisms agree exactly when their matrices differ by a scalar.

### The Polar Decomposition and the Compact Form

**Every invertible matrix is a unitary matrix times a positive Hermitian one.**

$$
A=UP,\qquad U\in\mathrm{U}(2),\qquad P=P^{*}>0,\qquad P=\sqrt{A^{*}A},
$$

and the pair is unique because $A$ is invertible. The factor $P$ is the positive square root of $A^{*}A$, and $U=AP^{-1}$ is unitary.

**The decomposition retracts the group onto the compact form.** So $\mathrm{GL}_2(\mathbb{C})\simeq\mathrm{U}(2)$, the fundamental group is $\pi_{1}=\mathbb{Z}$, and the manifold is the product $\mathrm{U}(2)\times\operatorname{Herm}^{>0}_{2}$ of real dimensions $4+4$.

**The compact real form is $\mathrm{U}(2)$, and its determinant-one part is $\mathrm{SU}(2)\cong S^{3}$.** These are real subgroups and not complex ones. Inside $\mathrm{GL}_2(\mathbb{C})$ they form the fixed set of the anti-automorphism $A\mapsto(A^{*})^{-1}$, whose fixed-set equation is $AA^{*}=I$.

### The Automorphisms and the Derivations

**The derivations are the traceless matrices.** Every derivation of $M_2(\mathbb{C})$ is inner, $\delta_X(A)=[X,A]$, and the inner derivations $\operatorname{ad}_X$ depend only on the traceless part of $X$, so the space of derivations is $\mathfrak{sl}_2(\mathbb{C})$, of dimension $3$. The coincidence of the dimensions of $\mathrm{PGL}_2$ and $\mathfrak{sl}_2$ is the tangent and the algebra of the same automorphism group.

## The Finite Subgroups

**The finite subgroups of $\mathrm{SL}_2(\mathbb{C})$ form five families, and they are the binary polyhedral groups.**

| family | order | image in $\mathrm{SO}_3(\mathbb{C})$ | affine Dynkin diagram |
|---|---|---|---|
| cyclic $C_n$ | $n$ | cyclic | $\tilde A_{n-1}$ |
| binary dihedral $\mathrm{Dic}_n$ | $4n$ | dihedral $D_n$ | $\tilde D_{n+2}$ |
| binary tetrahedral $2T$ | $24$ | tetrahedral $T$ | $\tilde E_6$ |
| binary octahedral $2O$ | $48$ | octahedral $O$ | $\tilde E_7$ |
| binary icosahedral $2I$ | $120$ | icosahedral $I$ | $\tilde E_8$ |

**The classification is Klein's, and the correspondence with the diagrams is McKay's.** Klein classified the finite rotation groups of the sphere as cyclic, dihedral, and the three symmetry groups of the Platonic solids. McKay read the same list as the affine Dynkin diagrams by building a graph from the representation theory of the binary group. The spelling is McKay, not McKey.

**Every finite subgroup of $\mathrm{SL}_2(\mathbb{C})$ is conjugate to a subgroup of $\mathrm{SU}(2)$.** Averaging the standard Hermitian form over the finite group gives an invariant positive-definite form, and the group becomes unitary for it. So the finite subgroups of $\mathrm{SL}_2(\mathbb{C})$ are the finite subgroups of $\mathrm{SU}(2)$, and the table is complete.

**A finite subgroup of $\mathrm{GL}_2(\mathbb{C})$ need not lie in $\mathrm{SL}_2(\mathbb{C})$.** Its image in $\mathrm{PGL}_2(\mathbb{C})\cong\mathrm{SO}_3(\mathbb{C})$ is one of the five Klein groups, and its intersection with the scalars $\mathbb{C}^{\times}I$ is a finite cyclic group. So the general finite subgroup is a finite central extension of a Klein group by a cyclic group of scalars. Multiplying a binary polyhedral group by scalar roots of unity gives examples outside $\mathrm{SL}_2(\mathbb{C})$.

**The biquaternion carrier gives the same list.** The unit quaternions $\{\pm1,\pm i,\pm j,\pm k\}$ together with the sixteen elements $\tfrac12(\pm1\pm i\pm j\pm k)$ form a group of order $24$, the binary tetrahedral group; the twenty-four elements are exactly the units of the Hurwitz quaternions. Under $\mathsf{M}_2$ they become matrices of determinant one, because the determinant is the quaternion norm. The same construction with the other two Platonic solids gives orders $48$ and $120$.

## The Involution Layer

**The algebra carries three complex-linear anti-automorphisms and two conjugate-linear ones, and each has a fixed set that is a structure in its own right.**

| involution | fixed set | dimension |
|---|---|---|
| $A\mapsto A^{\mathsf T}$ | $\operatorname{Sym}_2(\mathbb{C})$ | $3$ complex |
| $A\mapsto JA^{\mathsf T}J^{-1}$ | $\mathbb{C}I$ | $1$ complex |
| $A\mapsto A^{*}$ | $\operatorname{Herm}_2$ | $4$ real |
| $A\mapsto\bar A$ | $M_2(\mathbb{R})$ | $4$ real |
| $A\mapsto J\bar AJ^{-1}$ | a copy of $\mathbb{H}$ | $4$ real |

**The first two are complex-linear and the last three are conjugate-linear.** For $A=\begin{pmatrix}a&b\\ c&d\end{pmatrix}$ one has $JA^{\mathsf T}J^{-1}=\operatorname{adj}A$, so the symplectic involution fixes exactly the scalars and acts as $-1$ on $\mathfrak{sl}_2(\mathbb{C})$. The two conjugate-linear automorphisms have the two real forms of the algebra as fixed sets, $M_2(\mathbb{R})$ and the quaternion algebra $\mathbb{H}$, and those are the only two real forms.

## The Strongest Objection

**The objection is that the list is redundant: one four-dimensional object is being described eight times.**

**The answer is that the layers differ in dimension and in the operation preserved.** The centre has dimension $1$ and the algebra $4$; the Cartan algebra has dimension $2$ and the Borel $3$; the projective group has dimension $3$ and the group $4$. An intersection of two layers is not a layer: the diagonal algebra is an associative subalgebra and a Lie subalgebra at once, but it is not an ideal; the left ideal $L_{\mathbb{C}e_{2}}$ is an associative subalgebra without identity and a Lie subalgebra; and a line $\mathbb{C}X$ is always a Lie subalgebra, while it is an associative subalgebra only when $X^{2}$ is a multiple of $X$.

**The second answer is that the layers are related by named maps.** The exponential carries the Lie algebra to the group; the adjoint carries the group to the automorphisms of the algebra; the commutator is the bracket read on the associative product; the trace is the linear functional that vanishes on commutators. A statement is transferred along those maps or not at all, and the maps are the content of the companion articles.

## Summary

$M_2(\mathbb{C})$ has complex dimension $4$, and each layer of structure on it has its own dimension: the centre $1$, the maximal commutative subalgebras $2$, the Cartan algebra $2$, the Borel $3$, $\mathfrak{sl}_2$ $3$, the group $4$, the torus $2$, the Borel subgroup $3$, the socle $4$, the projective group $3$.

The two-sided ideals are only $0$ and the algebra; the left ideals are the sets killing a fixed subspace and form three levels with a projective line in the middle; the right ideals are the sets with image inside a fixed subspace and are the transpose of the left ones. The set with a zero row is a right ideal, not a left one, and $E_{21}E_{11}=E_{21}$ proves it.

The Lie algebra is $\mathfrak{sl}_2\oplus\mathbb{C}I$, with a Cartan algebra of dimension $2$, a Borel of dimension $3$ and roots $\pm\alpha$. The group is $\mathrm{GL}_2$, with maximal torus of dimension $2$, Borel subgroup of dimension $3$, special linear group of dimension $3$ and projective group of dimension $3$. The finite subgroups of the special linear group are the five binary polyhedral groups, of orders $n$, $4n$, $24$, $48$ and $120$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $E_{ij}$ | the matrix unit with a $1$ in position $(i,j)$ |
| $I$ | the identity matrix |
| $L_U$ | the left ideal $\{A:U\subseteq\ker A\}$ |
| $R_W$ | the right ideal $\{A:\operatorname{im}A\subseteq W\}$ |
| $N$ | the nilpotent $E_{12}$, with $N^{2}=0$ |
| $\mathfrak{h}$ | the diagonal Cartan subalgebra |
| $\mathfrak{n}_{\pm}$ | the strictly upper and lower triangular lines |
| $\mathfrak{b}$ | the upper-triangular Borel subalgebra |
| $T$ | the maximal torus of invertible diagonal matrices |
| $B$ | the Borel subgroup of invertible upper-triangular matrices |
| $J$ | the matrix $\begin{pmatrix}0&1\\ -1&0\end{pmatrix}$ |

## Further Reading

- [The Structures of $M_1(\mathbb{C})$](structure-m1c.html), for the base case, where the layers collapse to two subspaces.
- [The Structures of $M_3(\mathbb{C})$](structure-m3c.html), for $A_2$, the hexagon and the three-dimensional flag variety.
- [The Structures of $M_4(\mathbb{C})$](structure-m4c.html), for $A_3=D_3$, the two real forms and the Klein quadric.
- [The Structures of general order, $M_n(\mathbb{C})$](structure-mnc-structures.html), for the uniform statement in $n$, of which the rungs above are the cases $n=1,\dots,4$.
- [The Matrix Algebra $M_2(\mathbb{C})$](../../articles_maths/the-matrix-algebra-m2c.html), for the product, the trace, the determinant and the rank.
- [The Ideals, the Centre and the Simplicity of $M_2(\mathbb{C})$](../../articles_maths/the-ideals-the-centre-and-the-simplicity-of-m2c.html), for the classification of the left and right ideals and the socle.
- [The Minimal Left Ideals of the Biquaternion Algebra](../../articles_maths/the-minimal-left-ideals-of-the-biquaternion-algebra.html), for the same ideals in the biquaternion carrier.
- [The Column Ideals of a Matrix Ring: One Idempotent and $n-1$ Nilpotents](../../articles_maths/the-column-ideals-of-a-matrix-ring-one-idempotent-and-n-1-nilpotents.html), for the column shape and its basis.
- [The Frame, the Simple Nilpotent and the Frame Group of $M_2(\mathbb{C})$](../../articles_maths/the-frame-the-simple-nilpotent-and-the-frame-group-of-m2c.html), for the idempotent, the nilpotent and the residual scalar.
- [The Element: Rank, Trace, Determinant, Characteristic Polynomial at $n=2$](../../articles_maths/the-element-rank-trace-determinant-characteristic-polynomial-at-n-2.html), for the spectral data of one element.
- [The Triangular Decomposition $h\oplus n_+\oplus n_-$ of $M_2(\mathbb{C})$](../../articles_maths/the-triangular-decomposition-h-n-plus-n-minus-of-m2c.html), for the roots and the Borel.
- [The Killing Form of $\mathfrak{sl}_2$ and Its Three Signatures](../../articles_maths/the-killing-form-of-sl-2-and-its-three-inertias.html), for the form and its real readings.
- [The Exponential and the Lie Group Structure of $\mathrm{GL}_2(\mathbb{C})$](../../articles_maths/the-exponential-and-the-lie-group-structure-of-gl2c.html), for the group and the exponential map.
- [The Cartan Decomposition of $\mathrm{GL}_2(\mathbb{C})$](../../articles_maths/the-cartan-decomposition-of-gl2c.html), for the polar and the compact part.
- [The Involutions of $M_2(\mathbb{C})$ over $\mathbb{R}$ and over $\mathbb{C}$](../../articles_maths/the-involutions-of-m2c-over-r-and-over-c.html), for the five involutions and their fixed sets.
- [The Space of Idempotents and the Flag Variety $\mathbb{P}^1$](../../articles_maths/the-space-of-idempotents-and-the-flag-variety-p1.html), for the projective line of rank-one idempotents.
- Richard S. Pierce, *Associative Algebras* (Springer, 1982), for simple algebras, Peirce decompositions and the inner automorphisms.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory* (Springer, 1972), for the root system $A_1$ and the Borel subalgebras.
- John McKay, "Graphs, singularities and finite groups", *Proceedings of Symposia in Pure Mathematics* 37 (1980), for the correspondence between the binary polyhedral groups and the affine Dynkin diagrams.
