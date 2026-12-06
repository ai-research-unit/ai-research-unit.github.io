# __The Structures of $M_4(\mathbb{C})$__

## Introduction

**$M_4(\mathbb{C})$ is sixteen complex dimensions wide, and it is the first order at which the algebra contains two different classical simple Lie algebras of smaller rank, $\mathfrak{so}_4$ and $\mathfrak{sp}_4$, alongside its own $\mathfrak{sl}_4$.**

**Order four is also the first order where the Dynkin diagram has an automorphism that is not the identity and not the reversal of a chain of two nodes.** The diagram of $A_3$ is a chain of three nodes, and its symmetry swaps the two ends, so the standard module $\mathbb{C}^{4}$ and its dual are exchanged by an automorphism of the algebra while remaining non-isomorphic. This is the outer automorphism of $\mathfrak{sl}_4$, and it exists because $A_3$ is also $D_3$.

**The order-four coincidences are the reason for the interest.** $\mathfrak{sl}_4\cong\mathfrak{so}_6$, $\mathfrak{so}_4\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$, $\operatorname{Spin}_4\cong\mathrm{SL}_2\times\mathrm{SL}_2$, and $\mathfrak{sl}_2(\mathbb{C})$ is the complexification of the Lorentz algebra. None of these has an analogue at $n=3$ or $n=5$.

**The article is the fourth rung of the ladder, in the format of *The Structures of $M_1(\mathbb{C})$*, *The Structures of $M_2(\mathbb{C})$* and *The Structures of $M_3(\mathbb{C})$*.** Each layer is stated with its dimension, and each number is computed in this article.

## The Inventory

Dimensions are complex unless the row says otherwise. The last column records the general formula at order $n$.

| layer | $n=1$ | $n=2$ | $n=3$ | $n=4$ | general |
|---|---|---|---|---|---|
| associative algebra | $1$ | $4$ | $9$ | $16$ | $n^{2}$ |
| centre | $1$ | $1$ | $1$ | $1$ | $1$ |
| two-sided ideals | $2$ | $2$ | $2$ | $2$ | $2$ |
| left ideals | $0,1$ | $0,2,4$ | $0,3,6,9$ | $0,4,8,12,16$ | $n+1$ levels |
| minimal left ideals | $1$ | $2$ | $3$ | $4$ | parametrised by $\mathbb{P}^{n-1}$ |
| socle | $1$ | $4$ | $9$ | $16$ | $n^{2}$ |
| rank-one cone | $1$ | $3$ | $5$ | $7$ | $2n-1$ |
| maximal commutative subalgebras | $1$ | $2$ | $3$ | $5$ | $\lfloor n^{2}/4\rfloor+1$ |
| centraliser of a regular element | $1$ | $2$ | $3$ | $4$ | $n$ |
| $\mathfrak{gl}_n$ | $1$ | $4$ | $9$ | $16$ | $n^{2}$ |
| $\mathfrak{sl}_n$ | $0$ | $3$ | $8$ | $15$ | $n^{2}-1$ |
| Cartan of $\mathfrak{sl}_n$ | $0$ | $2$ | $2$ | $3$ | $n-1$ |
| Borel of $\mathfrak{sl}_n$ | $0$ | $3$ | $5$ | $9$ | $n(n+1)/2-1$ |
| Borel of $\mathfrak{gl}_n$ | $1$ | $3$ | $6$ | $10$ | $n(n+1)/2$ |
| $\mathfrak{n}_+$ | $0$ | $1$ | $3$ | $6$ | $n(n-1)/2$ |
| roots / positive roots | $0$ | $2/1$ | $6/3$ | $12/6$ | $n(n-1)$ |
| Weyl group | $1$ | $2$ | $6$ | $24$ | $n!$ |
| parabolics | $1$ | $2$ | $4$ | $8$ | $2^{n-1}$ |
| complete flag variety | $0$ | $1$ | $3$ | $6$ | $n(n-1)/2$ |
| $\mathrm{GL}_n$ | $1$ | $4$ | $9$ | $16$ | $n^{2}$ |
| maximal torus | $1$ | $2$ | $3$ | $4$ | $n$ |
| $\mathrm{SL}_n$ | $0$ | $3$ | $8$ | $15$ | $n^{2}-1$ |
| $\mathfrak{so}_n$ | $0$ | $1$ | $3$ | $6$ | $n(n-1)/2$ |
| $\mathfrak{sp}_n$ | $0$ | $3$ | — | $10$ | $n(n+1)/2$, $n$ even |

**Two rows of the table are new at order four.** The orthogonal row jumps from $3$ to $6$ and changes type, from $B_1$ to $D_2$; the symplectic row appears for the first time at $n=2$ as a $3$-dimensional copy of $\mathfrak{sl}_2$, disappears at $n=3$ because a symplectic form needs an even dimension, and returns at $n=4$ with dimension $10$.

**The maximal-commutative row is the one that breaks the pattern.** It reads $1,2,3,5$, not $1,2,3,4$: the diagonal algebra has dimension $4$, but the maximum is $5$. The next section states the reason.

## The Associative Algebra

**The algebra is $M_4(\mathbb{C})$, of complex dimension $16$ and real dimension $32$.** The matrix units $E_{ij}$ are a basis and $E_{ij}E_{kl}=\delta_{jk}E_{il}$.

**The centre is the scalar line, of dimension $1$.** An element commuting with every matrix unit is scalar, so the algebra is central simple of degree $4$, with $16=4^{2}$ dimensions over its centre.

**The rank stratifies the algebra into five sets, of dimensions $0,7,12,15,16$.**

| rank | complex dimension | description |
|---|---|---|
| $\le0$ | $0$ | the origin |
| $\le1$ | $7$ | the cone on $\mathbb{P}^{3}\times\mathbb{P}^{3}$ |
| $\le2$ | $12$ | the Pfaffian-free determinantal variety |
| $\le3$ | $15$ | the hypersurface $\det=0$ |
| $4$ | $16$ | the group |

**The dimensions are $r(2n-r)$ again.** At $n=4$ they are $7$, $12$ and $15$ for $r=1,2,3$, and the last is the determinant hypersurface. The rank-one stratum is a cone on the Segre variety $\mathbb{P}^{3}\times\mathbb{P}^{3}$, of affine dimension $1+6=7$.

**The rank-two stratum is a determinantal variety with sixteen generators.** It is the vanishing locus of the $3\times3$ minors, and there are $\binom{4}{3}^{2}=16$ of them. At $n=3$ the same stratum was the single hypersurface $\det=0$, with one generator; the jump from one generator to sixteen is the jump from order three to order four.

**The invertible elements are the complement of a hypersurface, so the group is dense.** This is the same statement as at every order and it is why the Zariski topology puts the group and the algebra in the same space.

## The Ideals

### The Two-Sided Ideals

**The two-sided ideals are only $0$ and the algebra, by the matrix-unit argument.**

### The Left and the Right Ideals

**The left ideals are the sets killing a subspace,**

$$
L_U=\{A\in M_4(\mathbb{C}):U\subseteq\ker A\},\qquad \dim L_U=4(4-\dim U),
$$

so the five levels have dimensions $0,4,8,12,16$.

| $\dim U$ | dimension of $L_U$ | geometry | what it is |
|---|---|---|---|
| $4$ | $0$ | a point of $\mathrm{Gr}(4,4)$ | the zero ideal |
| $3$ | $4$ | $\mathrm{Gr}(3,4)\cong\mathbb{P}^{3}$ | a minimal left ideal |
| $2$ | $8$ | $\mathrm{Gr}(2,4)$, of dimension $4$ | a sum of a plane's worth of minimal ones |
| $1$ | $12$ | $\mathrm{Gr}(1,4)\cong\mathbb{P}^{3}$ | a sum of a hyperplane's worth |
| $0$ | $16$ | — | the algebra |

**The level-8 family is the self-dual middle, and it is new at even order.** At $n=3$ the middle level was a single projective plane paired with its dual. At $n=4$ the middle Grassmannian $\mathrm{Gr}(2,4)$ is dual to itself, of dimension $4$, and it is the smallest Grassmannian that is neither a projective space nor its dual.

**The minimal left ideal is a column space.** For $P$ of rank one, $M_4P$ consists of the matrices whose image lies in the line $\operatorname{im}P$, of dimension $4$, and it equals $L_{\ker P}$.

**The right ideals are the sets with image in a subspace,**

$$
R_W=\{A:\operatorname{im}A\subseteq W\},\qquad \dim R_W=4\dim W,
$$

and the transpose exchanges the families. So the matrices whose **columns** lie in a fixed plane form a right ideal of dimension $8$, and the matrices whose **first two columns vanish** form a left ideal of dimension $8$; the two are different subspaces and the words are not interchangeable. This is the order-two and order-three trap repeated at order four, and it is worth stating because the two families look alike in a table.

### The Socle

**The socle is the whole algebra.** The four column ideals $M_4E_{ii}$ are minimal left ideals and their sum is everything, so the regular module is semisimple.

$$
M_4(\mathbb{C})\cong(\mathbb{C}^{4})^{\oplus4},\qquad \text{length }4 .
$$

**The union of the minimal left ideals is the rank-one cone, of dimension $7$, and it is not a subspace.** The socle is the sum, not the union. At order four the gap is large: $7$ against $16$.

## The Maximal Commutative Subalgebras

**The maximum dimension is $5$, not $4$.** Schur's bound is $\lfloor n^{2}/4\rfloor+1$, which at $n=4$ is $4+1=5$, and the bound is attained; the diagonal algebra attains only $4$.

**The extremal algebra is a two-block algebra with a scalar on the diagonal blocks,**

$$
\mathcal{A}=\left\{\begin{pmatrix}\lambda I_2&B\\ 0&\lambda I_2\end{pmatrix}:\lambda\in\mathbb{C},\ B\in M_2(\mathbb{C})\right\},\qquad \dim\mathcal{A}=1+4=5 .
$$

**It is commutative.** The product of two elements is $\begin{pmatrix}\lambda\mu I_2&\lambda B'+\mu B\\0&\lambda\mu I_2\end{pmatrix}$, which is symmetric in the pair, so the order of the factors does not matter.

**The algebra is $\mathbb{C}[\varepsilon]\otimes(\text{something})$, and it is not generated by one element.** A single matrix generates a commutative algebra of dimension at most $4$, because $\mathbb{C}[A]$ is spanned by $I,A,A^{2},A^{3}$; so the $5$-dimensional algebra needs two generators. This is the first order at which the Schur bound is not attained by a cyclic algebra, and it corrects the intuition of order three, where the extremal algebras were generated by one element.

| extremal algebra | dimension | generated by |
|---|---|---|
| $\mathbb{C}\times\mathbb{C}\times\mathbb{C}\times\mathbb{C}$ | $4$ | one element, distinct eigenvalues |
| $\mathbb{C}[A]$, $A$ regular | $4$ | one element |
| the two-block algebra above | $5$ | two elements |
| $\mathbb{C}[N]$ with $N$ nilpotent of index $4$ | $4$ | one element |
| $\operatorname{diag}(\mathbb{C},\ \mathbb{C}[x]/(x^{3}))$ | $4$ | one element |

**The diagonal algebra is $4$-dimensional, maximal commutative and self-normalising, but not extremal.** It is the Cartan algebra of $\mathfrak{gl}_4$, and its dimension is the rank rather than the Schur bound.

**The centraliser of a regular element is $4$-dimensional and equals its own $\mathbb{C}[A]$.** For $\operatorname{diag}(1,2,3,4)$ the centraliser is the diagonal algebra; for a regular nilpotent with one Jordan block it is $\mathbb{C}[N]$; both are of dimension $4$. The jump locus is where eigenvalues coincide: for $\operatorname{diag}(1,1,2,3)$ the centraliser is $6$-dimensional and for $\operatorname{diag}(1,1,2,2)$ it is $8$-dimensional.

## The Lie Algebra

**The bracket gives $\mathfrak{gl}_4(\mathbb{C})$, of dimension $16$.**

$$
\mathfrak{gl}_4(\mathbb{C})=\mathfrak{sl}_4(\mathbb{C})\oplus\mathbb{C}I,\qquad \dim\mathfrak{sl}_4=15 .
$$

**$\mathfrak{sl}_4$ is simple of type $A_3$.** Its only ideals are $0$ and itself, and $[\mathfrak{sl}_4,\mathfrak{sl}_4]=\mathfrak{sl}_4$. The Killing form has rank $15$ on both $\mathfrak{sl}_4$ and $\mathfrak{gl}_4$, and its radical on $\mathfrak{gl}_4$ is the centre: $\kappa(I,Y)=2n\operatorname{tr}Y-2n\operatorname{tr}Y=0$, so $I$ is invisible to $\kappa$ even though it is nonzero. The restriction to $\mathfrak{sl}_4$ is non-degenerate, which is Cartan's criterion, and it is the trace form $\operatorname{tr}(XY)$ that separates the scalars.

**The Cartan algebra of $\mathfrak{sl}_4$ is the traceless diagonal algebra, of dimension $3$.** In $\mathfrak{gl}_4$ the diagonal algebra has dimension $4$, and the two differ by the centre.

**The Borel subalgebra of $\mathfrak{sl}_4$ has dimension $9$, and the Borel of $\mathfrak{gl}_4$ has dimension $10$.** The traceless upper-triangular matrices are the algebra of dimension $3+6=9$; adding the scalars gives $10$. Both numbers are Borel dimensions, and reporting $10$ as the Borel of $\mathfrak{sl}_4$ counts the centre once too often.

$$
\dim\mathfrak{b}(\mathfrak{sl}_4)=\underbrace{3}_{\text{Cartan}}+\underbrace{6}_{\text{positive roots}}=9,\qquad
\dim\mathfrak{b}(\mathfrak{gl}_4)=4+6=10 .
$$

**The nilradical has dimension $6$ and its derived series has length four.**

$$
\mathfrak{n}_+^{[1]}=\mathfrak{n}_+,\qquad \mathfrak{n}_+^{[2]}=\text{span}\{E_{ij}:j-i\ge2\},\qquad \mathfrak{n}_+^{[3]}=\mathbb{C}E_{14},\qquad \mathfrak{n}_+^{[4]}=0 .
$$

The dimensions are $6,3,1,0$, so the Borel of $\mathfrak{sl}_4$ is solvable of derived length $4$, one more than at order three.

### The Root System of Type $A_3$

**The twelve roots are the twelve off-diagonal functionals $\varepsilon_{i}-\varepsilon_{j}$.**

$$
\digamma_{\mathrm{rtsys}}=\{\pm(\varepsilon_{i}-\varepsilon_{j}):1\le i<j\le4\},\qquad |\digamma_{\mathrm{rtsys}}|=12,\qquad |\digamma_{\mathrm{rtsys}}^{+}|=6 .
$$

**The simple roots are the three consecutive differences,**

$$
\alpha_{1}=\varepsilon_{1}-\varepsilon_{2},\qquad \alpha_{2}=\varepsilon_{2}-\varepsilon_{3},\qquad \alpha_{3}=\varepsilon_{3}-\varepsilon_{4},
$$

and the six positive roots are $\alpha_{1},\alpha_{2},\alpha_{3},\alpha_{1}+\alpha_{2},\alpha_{2}+\alpha_{3},\alpha_{1}+\alpha_{2}+\alpha_{3}$.

**The Cartan matrix is the tridiagonal matrix,**

$$
\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix},\qquad \det=4 .
$$

**The determinant $4$ is the index of the root lattice in the weight lattice, the order of the centre of $\mathrm{SL}_4$, and the order of the fundamental group of $\mathrm{PGL}_4$.** The three numbers agree for the same lattice reason as at order three, where the common value was $3$.

**The Dynkin diagram is a chain of three nodes, and it has a symmetry.** The swap $\alpha_{1}\leftrightarrow\alpha_{3}$ preserves the Cartan matrix, so it is an automorphism of the diagram of order $2$. At $n=3$ the diagram had two nodes and only the trivial symmetry; at $n=5$ the chain has four nodes and again only the reversal, but that reversal acts on a diagram that is not the whole story. So $A_3$ is the smallest case with a symmetry that exchanges two distinct nodes.

**The symmetry is realised by the transpose.** The map $X\mapsto-X^{\mathsf T}$ is an automorphism of $\mathfrak{sl}_4$ that swaps $\alpha_{1}$ and $\alpha_{3}$ and fixes $\alpha_{2}$; it is not inner, because the centre of $\mathrm{SL}_4$ is $\mu_{4}$ and the inner automorphisms form $\mathrm{PGL}_4$, so the outer automorphism group is $\mathbb{Z}/2$.

**The symmetry exchanges the two four-dimensional modules.** The standard module $\mathbb{C}^{4}$ has highest weight $\omega_{1}$ and its dual has highest weight $\omega_{3}$; the diagram symmetry swaps them, and they are not isomorphic, because $\mathbb{C}^{4}$ and $\mathbb{C}^{4*}$ are non-isomorphic as $\mathfrak{sl}_4$-modules. At $n=3$ the dual of the standard module was also non-isomorphic, but the diagram symmetry was trivial, so the two statements were separate.

### The Weight Spaces

**The adjoint module has weight $0$ of multiplicity $3$ and each of the twelve roots of multiplicity $1$.**

$$
\mathfrak{sl}_4=\mathfrak{h}\oplus\bigoplus_{\alpha\in\digamma_{\mathrm{rtsys}}}\mathfrak{g}_{\alpha},\qquad 15=3+12 .
$$

**The standard module has four weights, each of multiplicity one,** and the four weight vectors are $e_{1},\dots,e_{4}$. After projecting to the hyperplane $\varepsilon_{1}+\varepsilon_{2}+\varepsilon_{3}+\varepsilon_{4}=0$ they form a regular tetrahedron: six equal pairwise distances, all four at the same distance from the origin, and the sum zero. At order three the figure was a triangle; at order four it is the tetrahedron, and at every order it is the regular simplex.

**The Weyl dimension formula gives the small modules,**

$$
\dim V_{a_{1},a_{2},a_{3}}=\prod_{1\le i<j\le4}\frac{\lambda_{i}-\lambda_{j}+j-i}{j-i},\qquad \lambda=a_{1}\omega_{1}+a_{2}\omega_{2}+a_{3}\omega_{3}.
$$

| highest weight | dimension | module |
|---|---|---|
| $(0,0,0)$ | $1$ | the trivial module |
| $(1,0,0)$ | $4$ | the standard module $\mathbb{C}^{4}$ |
| $(0,1,0)$ | $6$ | $\Lambda^{2}\mathbb{C}^{4}$ |
| $(0,0,1)$ | $4$ | the dual $\mathbb{C}^{4*}$ |
| $(2,0,0)$ | $10$ | $\operatorname{Sym}^{2}\mathbb{C}^{4}$ |
| $(1,0,1)$ | $15$ | the adjoint module |
| $(1,1,0)$ | $20$ | the mixed type $(2,1,1)$ |
| $(3,0,0)$ | $20$ | $\operatorname{Sym}^{3}\mathbb{C}^{4}$ |

**The tensor square splits into the two symmetry types,**

$$
\mathbb{C}^{4}\otimes\mathbb{C}^{4}=\operatorname{Sym}^{2}\mathbb{C}^{4}\oplus\Lambda^{2}\mathbb{C}^{4},\qquad 16=10+6,
$$

and $\Lambda^{2}\mathbb{C}^{4}$ is the six-dimensional module that carries the invariant symmetric form. That form is the reason for the exceptional isomorphism of the next section.

## The Classical Subalgebras Inside

**Three simple Lie algebras live inside $\mathfrak{gl}_4$, and two of them are new.**

| subalgebra | dimension | type | rank | defined by |
|---|---|---|---|---|
| $\mathfrak{sl}_4$ | $15$ | $A_3$ | $3$ | $\operatorname{tr}X=0$ |
| $\mathfrak{sp}_4$ | $10$ | $C_2$ | $2$ | $X^{\mathsf T}J+JX=0$ |
| $\mathfrak{so}_4$ | $6$ | $D_2$ | $2$ | $X^{\mathsf T}+X=0$ |

**The symplectic algebra is the stabiliser of an alternating form.** With $J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix}$,

$$
\mathfrak{sp}_4=\{X:X^{\mathsf T}J+JX=0\},\qquad \dim\mathfrak{sp}_4=10 .
$$

The condition kills six of the sixteen dimensions: an arbitrary $4\times4$ matrix has $16$ entries, the condition is an antisymmetric matrix equation with $6$ independent entries, and $16-6=10$.

**The orthogonal algebra is the stabiliser of a symmetric form.** With the standard dot product,

$$
\mathfrak{so}_4=\{X:X^{\mathsf T}+X=0\},\qquad \dim\mathfrak{so}_4=\frac{4\cdot3}{2}=6 .
$$

**The two intersect in a copy of $\mathfrak{gl}_2$, of dimension $4$.** A matrix that is both skew and symplectic commutes with $J$. Writing $X=\begin{pmatrix}A&B\\C&D\end{pmatrix}$ with $D=-A^{\mathsf T}$ and $C=-B^{\mathsf T}$ from skewness, the condition $XJ=JX$ becomes $A=-A^{\mathsf T}$ and $B=B^{\mathsf T}$, so the blocks are a skew $2\times2$ block (dimension $1$) and a symmetric $2\times2$ block (dimension $3$):

$$
\mathfrak{so}_4\cap\mathfrak{sp}_4=\left\{\begin{pmatrix}A&B\\-B^{\mathsf T}&-A^{\mathsf T}\end{pmatrix}:A^{\mathsf T}=-A,\ B^{\mathsf T}=B\right\},\qquad \dim=1+3=4 .
$$

**This intersection is reductive with a one-dimensional centre and a three-dimensional simple part,** so it is $\mathfrak{gl}_2$; the computed derived algebra has dimension $3$ and the Killing form has rank $4$.

**The sum of the two has dimension $12$, so it is a proper subspace of $\mathfrak{sl}_4$.** Both subalgebras are traceless and their intersection is $\mathfrak{gl}_2$; the dimension count is $6+10-4=12$, and $12<15$. So the statement $\mathfrak{sl}_4=\mathfrak{so}_4+\mathfrak{sp}_4$ is false, and the correct statement is the dimension count.

**The complement of dimension $3$ is visible in the block picture.** In the $2+2$ splitting, the block-diagonal matrices $\operatorname{diag}(C,-C)$ with $C$ traceless lie in the sum, while $\operatorname{diag}(C,C)$ lies in it only when $C=0$; so the complement is the three-dimensional space of matrices $\operatorname{diag}(C,C)$ with $C$ traceless.

### The Isomorphism $\mathfrak{sl}_4\cong\mathfrak{so}_6$

**The algebra $\mathfrak{sl}_4$ acts on $\Lambda^{2}\mathbb{C}^{4}$, of dimension $6$.**

$$
\Lambda^{2}\mathbb{C}^{4}=\mathbb{C}^{6},\qquad \dim\mathfrak{sl}_4=15=\dim\mathfrak{so}_6 .
$$

**The wedge product gives an invariant symmetric form on $\Lambda^{2}\mathbb{C}^{4}$.** For $\alpha,\beta\in\Lambda^{2}V$ the product $\alpha\wedge\beta$ lies in $\Lambda^{4}V$, which is one-dimensional, so $\langle\alpha,\beta\rangle=\alpha\wedge\beta$ is a bilinear form; it is symmetric because swapping the factors multiplies by $(-1)^{2}$, and it is non-degenerate because the wedge pairing of decomposable bivectors is the Gram determinant.

**The action of $\mathfrak{sl}_4$ preserves that form.** For $X\in\mathfrak{sl}_4$ the induced derivation of the exterior algebra has trace zero on $\Lambda^{4}$, so

$$
\langle X\alpha,\beta\rangle+\langle\alpha,X\beta\rangle=\operatorname{tr}(X)\,\alpha\wedge\beta=0 .
$$

**So $\mathfrak{sl}_4$ maps into $\mathfrak{so}_6$, and the map is an isomorphism by dimension.** Both algebras are simple, the map is injective because $\Lambda^{2}\mathbb{C}^{4}$ is a faithful module, and $15=15$. This is the coincidence $A_3=D_3$: the Dynkin diagram of $A_3$ is a chain of three nodes, and the diagram of $D_3$ is a chain of three nodes with the last one forked — the two diagrams are the same diagram.

**The coincidence explains the outer automorphism.** The diagram of $D_3$ has the symmetry of the fork (swap the two short arms), and the diagram of $A_3$ has the symmetry of the chain (swap the ends). So the triality of $D_4$ is not present, but the $\mathbb{Z}/2$ of $D_3$ is, and the two descriptions agree.

**At $n=5$ the coincidence is gone.** $\dim\mathfrak{sl}_5=24$ and $\dim\mathfrak{so}_{10}=45$, and there is no $\mathfrak{so}$ algebra of the right dimension; so $n=4$ is the last order where this happens.

### The Isomorphism $\mathfrak{so}_4\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$

**Skew $4\times4$ matrices are six-dimensional, and the six split into two triples.** Write $X=\begin{pmatrix}A&B\\C&D\end{pmatrix}$; skewness forces $D=-A^{\mathsf T}$, $C=-B^{\mathsf T}$, and $A,D$ skew of size two.

**The identification uses $M_2(\mathbb{C})$ as a four-dimensional space with the determinant form.** Identify $\mathbb{C}^{4}$ with $M_2(\mathbb{C})$ by the entries, and note

$$
\det X=x_{1}^{2}+x_{2}^{2}+x_{3}^{2}+x_{4}^{2}
$$

in suitable coordinates, so the determinant is a non-degenerate quadratic form and $\mathfrak{so}_4$ is its orthogonal algebra.

**The group acts by left and right multiplication,**

$$
X\longmapsto AXB^{\mathsf T},\qquad (A,B)\in\mathrm{SL}_2\times\mathrm{SL}_2 ,
$$

and this preserves the determinant because $\det(AXB^{\mathsf T})=\det A\det X\det B=\det X$. Differentiating at the identity gives the Lie algebra map

$$
\mathfrak{sl}_2\oplus\mathfrak{sl}_2\longrightarrow\mathfrak{so}_4,\qquad (u,v)\longmapsto uX+Xv^{\mathsf T},
$$

of dimension $3+3=6$, which is an isomorphism because both sides are six-dimensional and the kernel is trivial.

**The two triples commute, and that is the whole content of the direct sum.** With the generators $J_{i}^{+}$ from the left action and $J_{i}^{-}$ from the right action,

$$
[J_{i}^{+},J_{j}^{-}]=0,\qquad [J_{i}^{+},J_{j}^{+}]=\varepsilon_{ijk}J_{k}^{+},\qquad [J_{i}^{-},J_{j}^{-}]=\varepsilon_{ijk}J_{k}^{-},
$$

so each triple is a copy of $\mathfrak{sl}_2$ and the two copies commute.

**The self-dual and anti-self-dual description is the same split in the language of forms.** A skew matrix is a $2$-form; the Hodge star on $\Lambda^{2}$ of a four-dimensional space with a conformal structure has square $1$, so $\Lambda^{2}$ splits into the $+1$ and $-1$ eigenspaces, of dimension $3$ each, and the split is the split above.

**The root system $D_2$ is the union of two orthogonal $A_1$ systems.** The phrase *$D_2$ is disconnected* is loose: the root system is connected as a set, and it is the Dynkin diagram that is disconnected, with two nodes and no edge. Each node is a copy of $A_1$, each component has one positive root, and the total is two positive roots, which matches $\dim\mathfrak{so}_4-2=4$ split as $2+2$.

## The Borel and the Parabolic Subalgebras

**A parabolic is a block upper-triangular algebra, and there are $2^{4-1}=8$ of them.** They are indexed by the compositions of $4$.

| composition | blocks | dimension | flag variety | variety dimension |
|---|---|---|---|---|
| $(4)$ | $1$ | $16$ | a point | $0$ |
| $(1,3)$ | $2$ | $13$ | $\mathrm{Gr}(1,4)=\mathbb{P}^{3}$ | $3$ |
| $(3,1)$ | $2$ | $13$ | $\mathrm{Gr}(3,4)=\mathbb{P}^{3}$ | $3$ |
| $(2,2)$ | $2$ | $12$ | $\mathrm{Gr}(2,4)$ | $4$ |
| $(1,1,2)$ | $3$ | $11$ | flags $V_{1}\subset V_{2}$ | $5$ |
| $(1,2,1)$ | $3$ | $11$ | flags $V_{1}\subset V_{3}$ | $5$ |
| $(2,1,1)$ | $3$ | $11$ | flags $V_{2}\subset V_{3}$ | $5$ |
| $(1,1,1,1)$ | $4$ | $10$ | complete flags | $6$ |

**The dimension of a block upper-triangular algebra is $\sum_{i\le j}b_{i}b_{j}$.** For $(2,2)$ it is $4+4+4=12$; for $(1,3)$ it is $1+3+9=13$; for the complete flag it is $10$.

**Three maximal parabolics, not one.** At $n=3$ there were two maximal parabolics, of dimensions $7$ and $7$. At $n=4$ there are three, of dimensions $12$ and $13$ and $13$, attached to the three nodes of the Dynkin diagram; the middle one, of dimension $12$, is the largest proper one.

**The middle parabolic is the one the diagram symmetry fixes.** The outer automorphism swaps the two $\mathbb{P}^{3}$ parabolics and fixes the $\mathrm{Gr}(2,4)$ one, which is the geometric statement of the node symmetry of $A_3$.

## The Flag Varieties

**A complete flag is a chain**

$$
0\subset V_{1}\subset V_{2}\subset V_{3}\subset\mathbb{C}^{4},\qquad \dim V_{i}=i,
$$

and the set of all of them is $\mathcal{F}=\mathrm{GL}_4(\mathbb{C})/B$, of complex dimension $16-10=6$ and real dimension $12$.

**The dimension is the number of positive roots.** The tangent space at the base point is $\mathfrak{gl}_4/\mathfrak{b}\cong\mathfrak{n}_{-}$, of dimension $6$, one direction for each positive root.

**The two extreme partial flag varieties are projective spaces and the middle one is a quadric-type Grassmannian.**

$$
\mathrm{GL}_4/P_{(1,3)}=\mathrm{Gr}(1,4)=\mathbb{P}^{3},\qquad \mathrm{GL}_4/P_{(2,2)}=\mathrm{Gr}(2,4),\qquad \mathrm{GL}_4/P_{(3,1)}=\mathrm{Gr}(3,4)=\mathbb{P}^{3}.
$$

**$\mathrm{Gr}(2,4)$ is the Klein quadric.** It sits in $\mathbb{P}^{5}=\mathbb{P}(\Lambda^{2}\mathbb{C}^{4})$ as the vanishing locus of the Plücker relation $p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0$, a single quadric in five variables, so it has dimension $4$ and degree $2$. This is the module $\Lambda^{2}\mathbb{C}^{4}$ of the exceptional isomorphism, read geometrically.

**The complete flag variety fibres over each of these.** Over $\mathrm{Gr}(1,4)$ the fibre is the flag variety of the quotient $\mathbb{C}^{4}/V_{1}\cong\mathbb{C}^{3}$, of dimension $3$, and $3+3=6$; over $\mathrm{Gr}(2,4)$ the fibre is $\mathbb{P}^{1}\times\mathbb{P}^{1}$, of dimension $2$, and $4+2=6$.

## The Weyl Group and the Schubert Cells

**The Weyl group of $A_3$ is $S_4$, of order $24$, generated by three simple reflections with the Coxeter relations**

$$
s_{i}^{2}=1,\qquad (s_{i}s_{i+1})^{3}=1,\qquad (s_{i}s_{j})^{2}=1\ \text{for}\ |i-j|\ge2 .
$$

**The group is realised inside $\mathrm{GL}_4$ as the monomial group modulo the torus.** The matrices normalising the diagonal torus are the monomial matrices, and the permutation matrices are coset representatives, so $N(T)/T\cong S_{4}$.

**The Bruhat decomposition partitions the group into $24$ double cosets,**

$$
\mathrm{GL}_4(\mathbb{C})=\bigsqcup_{w\in S_{4}}B\,w\,B ,
$$

which is the matrix statement of Gaussian elimination with partial pivoting: an invertible matrix is upper-triangular times a permutation times upper-triangular.

**Passing to the quotient partitions the flag variety into $24$ cells,**

$$
\mathcal{F}=\bigsqcup_{w\in S_{4}}X_{w},\qquad X_{w}\cong\mathbb{C}^{\ell(w)},\qquad \ell(w)=\#\{(i,j):i<j,\ w(i)>w(j)\}.
$$

**The lengths are distributed as the Mahonian numbers of order four,**

| $\ell$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| count | $1$ | $3$ | $5$ | $6$ | $5$ | $3$ | $1$ |

and the counts sum to $24$. The distribution is symmetric, $\ell(w)+\ell(ww_{0})=6$, which is the statement that the cells pair up under the duality $w\mapsto ww_{0}$.

**The generating function is the $q$-factorial,**

$$
[4]!_{q}=(1+q)(1+q+q^{2})(1+q+q^{2}+q^{3})=1+3q+5q^{2}+6q^{3}+5q^{4}+3q^{5}+q^{6}.
$$

**The six cells of dimension $3$ are the middle layer.** They are the ones that are neither small nor large, and their count $6$ is the coefficient that has no analogue at $n=3$, where the middle coefficient was $2$.

## The Betti Numbers

**The cells give a CW structure with only even-dimensional cells.** Each $X_{w}$ is a complex affine space of real dimension $2\ell(w)$, so all cells have even dimension and the boundary maps of cellular homology vanish.

**So the homology is free with one generator per cell,**

$$
H_{2k}(\mathcal{F};\mathbb{Z})\cong\mathbb{Z}^{c_{k}},\qquad b_{2k}=c_{k},\qquad b_{\text{odd}}=0,
$$

where $c_{k}$ is the number of permutations of length $k$. This is the reason the answer is not merely computed but forced: no cancellation can occur.

**The Betti numbers are the Mahonian numbers,**

$$
(b_{0},b_{2},b_{4},b_{6},b_{8},b_{10},b_{12})=(1,3,5,6,5,3,1).
$$

**The Poincaré polynomial is**

$$
P(t)=1+3t^{2}+5t^{4}+6t^{6}+5t^{8}+3t^{10}+t^{12}=\sum_{w\in S_{4}}t^{2\ell(w)}=[4]!_{t^{2}} .
$$

**The Euler characteristic is $24$, the order of the Weyl group.** It is the value $P(1)$, and it counts the cells.

**The polynomial is palindromic, and the symmetry is Poincaré duality.** The manifold is compact, oriented and smooth of real dimension $12$, so $b_{2k}=b_{12-2k}$; the combinatorial shadow is the identity $\ell(w)=\ell(ww_{0})^{-}$ written above.

**The cohomology ring is the coinvariant algebra of $S_{4}$,**

$$
H^{*}(\mathcal{F};\mathbb{Z})\cong\mathbb{Z}[x_{1},x_{2},x_{3},x_{4}]/(e_{1},e_{2},e_{3},e_{4}),
$$

of rank $24$ over $\mathbb{Z}$, with the $x_{i}$ of degree $2$ and $e_{k}$ the elementary symmetric functions. The Hilbert series is $P(t)$ with $t$ of degree $2$.

**On the Grassmannian the same computation gives the Gaussian binomial,**

$$
[\textstyle 4\choose 2]_{q}=\frac{(1-q^{4})(1-q^{3})}{(1-q^{2})(1-q)}=1+q+2q^{2}+q^{3}+q^{4},
$$

so $\mathrm{Gr}(2,4)$ has six Schubert cells, of dimensions $0,1,2,2,3,4$, Betti numbers $1,1,2,1,1$ and Euler characteristic $6$. The two cells in dimension $2$ are the two partitions of $2$ into at most two parts of size at most two, $(2,0)$ and $(1,1)$; this doubling is the simplest case of the phenomenon that makes $\mathrm{Gr}(2,4)$ not a projective space.

## The Group

**The invertible matrices form $\mathrm{GL}_4(\mathbb{C})$, of complex dimension $16$ and real dimension $32$; the determinant is a surjection onto $\mathbb{C}^{\times}$ with kernel $\mathrm{SL}_4$, of dimension $15$.**

### The Subgroups

**The classical groups are the exponential images of the classical subalgebras, and their dimensions are the dimensions of those subalgebras.**

| group | dimension | condition | fundamental group |
|---|---|---|---|
| $\mathrm{GL}_4$ | $16$ | $\det\neq0$ | $\mathbb{Z}$ |
| $\mathrm{SL}_4$ | $15$ | $\det=1$ | $0$ |
| $\mathrm{Sp}_4$ | $10$ | $g^{\mathsf T}Jg=J$ | $0$ |
| $\mathrm{SO}_4$ | $6$ | $g^{\mathsf T}g=I$, $\det=1$ | $\mathbb{Z}/2$ |
| $\mathrm{PGL}_4$ | $15$ | — | $\mathbb{Z}/4$ |

**$\mathrm{Sp}_4(\mathbb{C})$ is connected and simply connected.** Every symplectic matrix has determinant $1$ (the Pfaffian identity $\operatorname{Pf}(g^{\mathsf T}Jg)=\det g\,\operatorname{Pf}J$ gives $\det g=1$), so $\mathrm{Sp}_4\subset\mathrm{SL}_4$, and the group is simply connected as the simply connected group of type $C_2$.

**$\mathrm{SO}_4$ is not simply connected, and its universal cover is $\mathrm{SL}_2\times\mathrm{SL}_2$.**

$$
1\longrightarrow\{\pm(I,I)\}\longrightarrow\mathrm{SL}_2\times\mathrm{SL}_2\longrightarrow\mathrm{SO}_4\longrightarrow1,\qquad \operatorname{Spin}_4\cong\mathrm{SL}_2\times\mathrm{SL}_2 .
$$

**The direction of the covering must be stated correctly.** $\mathrm{SL}_2\times\mathrm{SL}_2$ is the cover and $\mathrm{SO}_4$ is the quotient; a double cover of $\mathrm{SL}_2\times\mathrm{SL}_2$ by $\mathrm{SO}_4$ would be the wrong way round, because $\mathrm{SO}_4$ is not simply connected and cannot cover a simply connected group.

**The kernel is the pair of signs.** The action $X\mapsto AXB^{\mathsf T}$ does not change when both factors change sign, because $(-1)(-1)=1$, so $(I,I)$ and $(-I,-I)$ give the same transformation and the kernel is $\mathbb{Z}/2$, generated by the central element of order $2$ in each factor.

**The split has a matrix meaning.** Every rotation in four dimensions is the composition of a left multiplication and a right multiplication on $M_2(\mathbb{C})$, and the two commute; so a four-dimensional rotation is a pair of independent three-dimensional rotations.

### The Lorentz Group and Its Spin Cover

**The real form of the same construction is the Lorentz group.** Replace the determinant form on $M_2(\mathbb{C})$ by the determinant form on the Hermitian matrices,

$$
X=\begin{pmatrix}t+z&x-iy\\ x+iy&t-z\end{pmatrix}=X^{*},\qquad \det X=t^{2}-x^{2}-y^{2}-z^{2},
$$

so the determinant is the Minkowski interval and the Hermitian matrices are a real four-dimensional space with a form of signature $(1,3)$.

**The action is $X\mapsto AXA^{*}$ with $A\in\mathrm{SL}_2(\mathbb{C})$.**

$$
\det(AXA^{*})=\det A\,\det X\,\det A^{*}=\det X ,
$$

so the action preserves the interval and gives a homomorphism $\mathrm{SL}_2(\mathbb{C})\to\mathrm{SO}^{+}(3,1)$ onto the proper orthochronous Lorentz group.

**The kernel is again a pair of signs, and $\mathrm{SL}_2(\mathbb{C})$ is simply connected,**

$$
\operatorname{Spin}(3,1)\cong\mathrm{SL}_2(\mathbb{C}),\qquad 1\to\{\pm I\}\to\mathrm{SL}_2(\mathbb{C})\to\mathrm{SO}^{+}(3,1)\to1 .
$$

**The complex and the real statements must be kept apart.** The real Lie algebra $\mathfrak{so}(3,1)$ is isomorphic to $\mathfrak{sl}_2(\mathbb{C})$ viewed as a real Lie algebra, of real dimension $6$; its complexification is $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$, which is the complex split computed above. So the two $\mathfrak{sl}_2$ factors of $\mathfrak{so}_4(\mathbb{C})$ are the two chiralities, and the real Lorentz algebra is the diagonal of the complexified pair, not the pair itself.

**This is the origin of the Weyl spinors.** The two factors act on the two-chirality pieces, $\mathrm{SL}_2$ on the left and $\mathrm{SL}_2$ on the right; a Dirac spinor is a pair, and the mass term couples the two chiralities. The statement is a statement about the complexified algebra, and reading it as a statement about $\mathfrak{so}(3,1)$ directly is the usual slip.

### The Polar Decomposition and the Compact Form

**Every invertible matrix is a unitary matrix times a positive Hermitian one.** $A=UP$ with $U^{*}U=I$ and $P=P^{*}>0$, uniquely, and $P=\sqrt{A^{*}A}$. So the group retracts onto its maximal compact subgroup,

$$
\mathrm{GL}_4(\mathbb{C})\simeq\mathrm{U}(4),\qquad \pi_{1}=\mathbb{Z},\qquad \dim_{\mathbb{R}}\mathrm{GL}_4=32=16+16,
$$

the last sum being the dimensions of $\mathrm{U}(4)$ and of the positive Hermitian matrices.

**The compact form of the algebra is $\mathfrak{u}(4)$, of real dimension $16$.** $\mathfrak{gl}_4(\mathbb{C})=\mathfrak{u}(4)\oplus i\mathfrak{u}(4)$ over $\mathbb{R}$, and the traceless parts give $\mathfrak{sl}_4(\mathbb{C})=\mathfrak{su}(4)\oplus i\mathfrak{su}(4)$, with $\dim_{\mathbb{R}}\mathfrak{su}(4)=15$.

### The Automorphisms and the Derivations

**Every algebra automorphism is inner, and every derivation is inner.** $\operatorname{Aut}(M_4(\mathbb{C}))=\mathrm{PGL}_4$, of dimension $15$, by Skolem–Noether, and $\operatorname{Der}(M_4(\mathbb{C}))=\operatorname{ad}\mathfrak{gl}_4\cong\mathfrak{sl}_4$, also of dimension $15$.

**The Lie algebra has one outer automorphism, and the algebra has none.** $\operatorname{Aut}(\mathfrak{sl}_4)=\mathrm{PGL}_4\rtimes\mathbb{Z}/2$, and the second factor is generated by $X\mapsto-X^{\mathsf T}$, which swaps $\alpha_{1}$ and $\alpha_{3}$; no conjugation by a matrix does that. So the slogan *every automorphism is inner* holds for $M_4(\mathbb{C})$ and fails for $\mathfrak{sl}_4(\mathbb{C})$.

## The Finite Subgroups

**Every finite subgroup is conjugate into $\mathrm{U}(4)$.** Averaging a positive-definite Hermitian form over the group gives an invariant one, so a finite subgroup of $\mathrm{GL}_4(\mathbb{C})$ is conjugate to a group of unitary matrices.

**Four families are the ones to keep in view.**

| family | order | reading |
|---|---|---|
| diagonal, $\ker(\mu_{4}^{4}\to\mu_{4})$ | $4^{3}=64$ | quadruples of fourth roots with product $1$ |
| permutation | $24$ | the Weyl group, with $A_{4}\subset\mathrm{SL}_4$ |
| monomial $G(4,1,4)=\mu_{4}^{4}\rtimes S_{4}$ | $4^{4}\cdot24=6144$ | the full monomial group of fourth-root entries |
| monomial $G(4,4,4)$, determinant one | $4^{3}\cdot24=1536$ | the part inside $\mathrm{SL}_4$ |

**The permutation group is the Weyl group and it acts on the flag variety.** A permutation matrix has determinant equal to the sign, so the even permutations form the part inside $\mathrm{SL}_4$; the odd ones act by an orientation-reversing symmetry of the flag variety and pair the Schubert cells.

**The classification question is open in general, and the order-four cases are known.** The finite subgroups of $\mathrm{SL}_4(\mathbb{C})$ with no quasi-reflections are classified by the work on the four-dimensional case; the list is longer than at order three and is not an ADE list. So the table is a list of examples, not a classification, and the article says so.

## The Involution Layer

**At even order the second class of complex-linear involution returns.**

| map | kind | fixed subspace | dimension |
|---|---|---|---|
| $A\mapsto A^{\mathsf T}$ | complex-linear anti-automorphism | $\operatorname{Sym}_4(\mathbb{C})$ | $10$ complex |
| $A\mapsto-J^{-1}A^{\mathsf T}J$ | complex-linear anti-automorphism, the symplectic involution | $\mathfrak{sp}_4(\mathbb{C})$ | $10$ complex |
| $A\mapsto\bar A$ | conjugate-linear automorphism | $M_4(\mathbb{R})$ | $16$ real |
| $A\mapsto A^{*}$ | conjugate-linear anti-automorphism | $\operatorname{Herm}_4$ | $16$ real |

**Two classes of complex-linear involution, because an alternating form exists.** A non-degenerate bilinear form on $\mathbb{C}^{4}$ is symmetric or alternating, and the two types are not equivalent, so the involutions $A\mapsto Q^{-1}A^{\mathsf T}Q$ fall into two conjugacy classes. A conjugating inner automorphism would carry the invariant form of one class to a scalar multiple of the other, and a symmetric form is never a scalar multiple of an alternating one. At $n=3$ the alternating class had no room, because an alternating form needs an even dimension.

**The sign in front of the symplectic involution matters.** The map $A\mapsto-J^{-1}A^{\mathsf T}J$ has $\mathfrak{sp}_4$ as its fixed subspace, which is exactly the Lie algebra of the isometry group of $J$: for $X$ symplectic, $X^{\mathsf T}J=-JX$ rearranges to $-J^{-1}X^{\mathsf T}J=X$. Without the sign, the map $A\mapsto J^{-1}A^{\mathsf T}J$ has a $6$-dimensional fixed subspace and is conjugate to $A\mapsto-A^{\mathsf T}$, so it is not a new class.

**At order four both fixed subspaces have dimension $10$, and dimension does not separate them.** $\operatorname{Sym}_4$ and $\mathfrak{sp}_4$ are different subspaces of the same dimension: the first is not closed under the commutator, the second is a Lie subalgebra. The form, not the count, is the invariant.

**There are two real forms of $M_4(\mathbb{C})$, and both are visible.**

$$
M_4(\mathbb{R}),\qquad M_2(\mathbb{H}),
$$

with $M_2(\mathbb{H})\otimes_{\mathbb{R}}\mathbb{C}\cong M_4(\mathbb{C})$ because $M_k(\mathbb{H})$ has order $2k$. At $n=4$ the quaternion form exists for the first time with a matrix algebra of order two, and it is the reason the even-order theory has an extra layer that odd order does not.

**The two real forms are the fixed sets of the two conjugate-linear structures.** $A\mapsto\bar A$ fixes $M_4(\mathbb{R})$; the quaternion conjugation, written in block form with the $2\times2$ blocks, fixes $M_2(\mathbb{H})$. The two are not conjugate.

## The Strongest Objection

**The objection is that this article describes three algebras, not one: $\mathfrak{sl}_4$, $\mathfrak{so}_4$ and $\mathfrak{sp}_4$, and only the first is the traceless part of $M_4(\mathbb{C})$.**

**The answer is that all three are subspaces of the one algebra and each is cut out by a form on $\mathbb{C}^{4}$.** The symplectic algebra is the stabiliser of $\wedge$, the orthogonal algebra the stabiliser of the dot product, and the special linear algebra the kernel of the trace. The three forms are three bilinear structures on the same four-dimensional space, and each gives a subalgebra of the same sixteen-dimensional algebra.

**The second objection is that the exceptional isomorphisms are coincidences of small dimension and carry no structure.**

**The answer is that they are isomorphisms of modules, not only of dimensions.** The isomorphism $\mathfrak{sl}_4\cong\mathfrak{so}_6$ is the statement that $\Lambda^{2}\mathbb{C}^{4}$ is a faithful six-dimensional module with an invariant symmetric form; the isomorphism $\mathfrak{so}_4\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ is the statement that $M_2(\mathbb{C})$ is a four-dimensional module for $\mathrm{SL}_2\times\mathrm{SL}_2$ with a determinant form. Each is a statement about an action, and each can be checked by differentiating the action.

**The third objection is that the flag variety and the Weyl group are external to the algebra.**

**The answer is the same as at order three, with one addition.** The parabolics are subalgebras of $M_4(\mathbb{C})$, of dimensions $10$ to $15$, and the flag variety is their quotient; the Weyl group is $N(T)/T$ inside $\mathrm{GL}_4(\mathbb{C})$, realised by the permutation matrices. The addition at order four is that the quotient $\mathrm{GL}_4/P$ for the middle parabolic is the Klein quadric, which is a subvariety of $\mathbb{P}(\Lambda^{2}\mathbb{C}^{4})$ — and $\Lambda^{2}\mathbb{C}^{4}$ is a space built from the algebra, so even the middle flag variety is described inside the algebra's own tensor constructions.

## Summary

$M_4(\mathbb{C})$ has complex dimension $16$ and real dimension $32$. Its centre is the scalar line, its only two-sided ideals are $0$ and the algebra, and its socle is the whole algebra, decomposed as four copies of the standard module.

Its left ideals form five levels, of dimensions $0,4,8,12,16$; the level $4$ and level $12$ families are projective spaces of minimal left ideals and their duals, and the level $8$ family is indexed by the self-dual Grassmannian $\mathrm{Gr}(2,4)$.

Its maximal commutative subalgebras have dimension $5$, not $4$: Schur's bound $\lfloor 16/4\rfloor+1$ is attained by the two-block algebra with a scalar on the diagonal blocks, and it is not attained by any cyclic algebra.

Its Lie algebra is $\mathfrak{sl}_4\oplus\mathbb{C}I$, with $\mathfrak{sl}_4$ simple of type $A_3$ and rank $3$; the Cartan has dimension $3$, the Borel of $\mathfrak{sl}_4$ has dimension $9$ and the Borel of $\mathfrak{gl}_4$ dimension $10$, and the nilradical has dimension $6$ with derived series of length four. There are twelve roots, six positive, and the Cartan matrix has determinant $4$, which is the order of the centre of $\mathrm{SL}_4$ and the index of the root lattice in the weight lattice.

Three classical algebras live inside: $\mathfrak{sl}_4$ of dimension $15$, $\mathfrak{sp}_4$ of dimension $10$ and type $C_2$, and $\mathfrak{so}_4$ of dimension $6$ and type $D_2$. The first is isomorphic to $\mathfrak{so}_6$ through the action on $\Lambda^{2}\mathbb{C}^{4}$; the third is isomorphic to $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ through the action $X\mapsto AXB^{\mathsf T}$ on $M_2(\mathbb{C})$; the intersection of the second and third is $\mathfrak{gl}_2$, of dimension $4$, and their sum has dimension $12$.

At the group level $\operatorname{Spin}_4\cong\mathrm{SL}_2\times\mathrm{SL}_2$ double-covers $\mathrm{SO}_4$, and $\mathrm{SL}_2(\mathbb{C})=\operatorname{Spin}(3,1)$ double-covers the Lorentz group; the real Lorentz algebra is the diagonal of the complexified pair of $\mathfrak{sl}_2$ factors, which is where the two chiralities come from. At even order there are two real forms, $M_4(\mathbb{R})$ and $M_2(\mathbb{H})$, and two classes of complex-linear involution, the transpose and the symplectic involution, with fixed subspaces $\operatorname{Sym}_4$ and $\mathfrak{sp}_4$, both of dimension $10$.

The flag variety has dimension $6$ and $24$ Schubert cells, of dimensions $0,1,1,1,2,2,2,2,2,3,3,3,3,3,3,4,4,4,4,4,5,5,5,6$ in the sense of the Mahonian distribution $1,3,5,6,5,3,1$; the Betti numbers are $1,3,5,6,5,3,1$ in even degrees up to $12$, the Euler characteristic is $24$, and the cohomology ring is the coinvariant algebra of $S_{4}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $E_{ij}$ | the matrix unit |
| $L_U$, $R_W$ | the left ideal killing $U$, the right ideal with image in $W$ |
| $J$ | the symplectic form $\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix}$ |
| $\mathfrak{h}$ | the diagonal Cartan algebra |
| $\mathfrak{n}_{\pm}$ | the strictly triangular nilpotent algebras |
| $\mathfrak{b}$ | the Borel subalgebra |
| $P_{(b_{1},\dots,b_{k})}$ | the parabolic of block shape $(b_{1},\dots,b_{k})$ |
| $\varepsilon_{i}$ | the functional reading the $i$-th diagonal entry |
| $\alpha_{1},\alpha_{2},\alpha_{3}$ | the simple roots $\varepsilon_{i}-\varepsilon_{i+1}$ |
| $\omega_{1},\omega_{2},\omega_{3}$ | the fundamental weights |
| $\ell(w)$ | the number of inversions |
| $w_{0}$ | the longest element, $[4,3,2,1]$ |
| $[n]!_{q}$ | the $q$-factorial $\prod_{k=1}^{n}(1+q+\cdots+q^{k-1})$ |

## Further Reading

- [The Structures of $M_1(\mathbb{C})$](structure-m1c.html), for the base case, where the layers collapse to two subspaces.
- [The Structures of $M_2(\mathbb{C})$](structure-m2c.html), for the first non-commutative order, where a zero row is a right ideal.
- [The Structures of $M_3(\mathbb{C})$](structure-m3c.html), for $A_2$, the hexagon and the three-dimensional flag variety.
- [The Structures of general order, $M_n(\mathbb{C})$](structure-mnc-structures.html), for the uniform statement in $n$, of which the rungs above are the cases $n=1,\dots,4$.
- [The Matrix Algebra $M_4(\mathbb{C})$](../../articles_maths/the-matrix-algebra-m4c.html), for the product, the trace, the determinant and the rank at order four.
- [The Modules and the Minimal Left Ideals of $M_4(\mathbb{C})$](../../articles_maths/the-modules-and-the-minimal-left-ideals-of-m4c.html), for the column ideals.
- [The Peirce Decomposition of $M_4(\mathbb{C})$](../../articles_maths/the-peirce-decomposition-of-m4c.html), for the block split by an idempotent.
- [The Peirce SU(2) and the Chiral SU(2)×SU(2) of $M_4(\mathbb{C})$](../../articles_maths/the-peirce-su2-and-the-chiral-su2-su2-of-m4c.html), for the two $\mathfrak{sl}_2$ factors inside the algebra.
- [Flag Manifolds](../../articles_maths/flag-manifolds.html), for the Schubert cells, the Bruhat decomposition and the Borel–Weil theorem.
- [Root Systems and Classification](../../articles_maths/root-systems-and-classification.html), for $A_3$, $C_2$, $D_2$ and the exceptional isomorphisms of low rank.
- [Simple and Semisimple Modules](../../articles_maths/simple-and-semisimple-modules.html), for the socle and the length of the regular module.
- [The Killing Form of $\mathfrak{sl}_2$ and Its Three Inertias](../../articles_maths/the-killing-form-of-sl-2-and-its-three-inertias.html), for the form on the two $\mathfrak{sl}_2$ factors.
- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for $A_3$, the Klein quadric and the Weyl dimension formula.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory* (Springer, 1972), for the root systems, the parabolic subalgebras and the classical isomorphisms.
- Igor Shafarevich, *Basic Algebraic Geometry 1* (Springer, 2013), for the flag varieties and the Plücker relations.
