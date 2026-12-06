# __The Structures of $M_n(\mathbb{C})$__

## Introduction

**$M_n(\mathbb{C})$ has complex dimension $n^{2}$, and almost every structure on it is a function of $n$ that can be written down once and read off at every order.** The centre has dimension $1$ at every $n$; the left ideals have $n+1$ levels of dimensions $n(n-d)$; the Lie algebra is $\mathfrak{sl}_n\oplus\mathbb{C}I$ of type $A_{n-1}$; the Weyl group is $S_n$; the complete flag variety has dimension $n(n-1)/2$ and $n!$ Schubert cells.

**The point of this article is to separate what is uniform from what is an accident.** The uniform part is the list above. The accidents are the coincidences of small order: $\mathfrak{so}_4\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ at $n=4$, $A_3=D_3$ at $n=4$, $\mathfrak{so}_3\cong\mathfrak{sl}_2$ at $n=3$, and the fact that the Schur bound $\lfloor n^{2}/4\rfloor+1$ is attained by a cyclic algebra only up to $n=3$.

**Two facts are commonly stated wrongly and are corrected here.** The maximum dimension of a commutative subalgebra is $\lfloor n^{2}/4\rfloor+1$, not $n$. The Borel subalgebra of $\mathfrak{sl}_n$ has dimension $n(n+1)/2-1$, not $n(n+1)/2$; the second number is the Borel of $\mathfrak{gl}_n$.

**The article is the capstone of the ladder, in the format of *The Structures of $M_1(\mathbb{C})$* through *The Structures of $M_4(\mathbb{C})$*.** Every formula is stated once in $n$ and checked at $n=1,2,3,4,5$.

## The Inventory

Dimensions are complex unless the row says otherwise.

| layer | general $n$ | $n=1$ | $n=2$ | $n=3$ | $n=4$ | $n=5$ |
|---|---|---|---|---|---|---|
| algebra | $n^{2}$ | $1$ | $4$ | $9$ | $16$ | $25$ |
| centre | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| two-sided ideals | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ |
| left-ideal levels | $n+1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| left ideals, dimensions | $n(n-d)$ | $0,1$ | $0,2,4$ | $0,3,6,9$ | $0,4,8,12,16$ | $0,5,\dots,25$ |
| minimal left ideals | family $\mathbb{P}^{n-1}$, each dim $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| socle | $n^{2}$ | $1$ | $4$ | $9$ | $16$ | $25$ |
| regular module length | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| rank-one cone | $2n-1$ | $1$ | $3$ | $5$ | $7$ | $9$ |
| maximal commutative subalgebras | $\lfloor n^{2}/4\rfloor+1$ | $1$ | $2$ | $3$ | $5$ | $7$ |
| regular centraliser | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| nilpotent orbits | $p(n)$ | $1$ | $2$ | $3$ | $5$ | $7$ |
| $\mathfrak{gl}_n$ | $n^{2}$ | $1$ | $4$ | $9$ | $16$ | $25$ |
| $\mathfrak{sl}_n$ | $n^{2}-1$ | $0$ | $3$ | $8$ | $15$ | $24$ |
| Cartan of $\mathfrak{sl}_n$ | $n-1$ | $0$ | $2$ | $2$ | $3$ | $4$ |
| Borel of $\mathfrak{gl}_n$ | $n(n+1)/2$ | $1$ | $3$ | $6$ | $10$ | $15$ |
| Borel of $\mathfrak{sl}_n$ | $n(n+1)/2-1$ | $0$ | $2$ | $5$ | $9$ | $14$ |
| $\mathfrak{n}_+$ | $n(n-1)/2$ | $0$ | $1$ | $3$ | $6$ | $10$ |
| roots | $n(n-1)$ | $0$ | $2$ | $6$ | $12$ | $20$ |
| positive roots | $n(n-1)/2$ | $0$ | $1$ | $3$ | $6$ | $10$ |
| $\det$ Cartan | $n$ | — | $2$ | $3$ | $4$ | $5$ |
| Weyl group | $n!$ | $1$ | $2$ | $6$ | $24$ | $120$ |
| parabolic subalgebras | $2^{n-1}$ | $1$ | $2$ | $4$ | $8$ | $16$ |
| complete flag variety | $n(n-1)/2$ | $0$ | $1$ | $3$ | $6$ | $10$ |
| $\mathrm{GL}_n$ | $n^{2}$ | $1$ | $4$ | $9$ | $16$ | $25$ |
| maximal torus | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| $\mathrm{SL}_n$ | $n^{2}-1$ | $0$ | $3$ | $8$ | $15$ | $24$ |
| $\mathfrak{so}_n$ | $n(n-1)/2$ | $0$ | $1$ | $3$ | $6$ | $10$ |
| $\mathfrak{sp}_n$ | $n(n+1)/2$, $n$ even | $0$ | $3$ | — | $10$ | — |
| $\mathrm{U}(n)$, real | $n^{2}$ | $1$ | $4$ | $9$ | $16$ | $25$ |
| real forms of the algebra | $1$ or $2$ | $1$ | $2$ | $1$ | $2$ | $1$ |

**Two rows break the monotone look of the table.** The maximal-commutative row jumps by $2$ at each even $n$ and by $1$ at each odd $n$, because $\lfloor n^{2}/4\rfloor$ is a quadratic in $n$ with a sawtooth. The real-forms row alternates $1,2,1,2,1$, because the quaternion form needs an even order.

## The Associative Algebra

**$M_n(\mathbb{C})$ has dimension $n^{2}$ over $\mathbb{C}$ and $2n^{2}$ over $\mathbb{R}$.** The matrix units $E_{ij}$ are a basis and

$$
E_{ij}E_{kl}=\delta_{jk}E_{il},\qquad \operatorname{tr}E_{ij}=\delta_{ij},\qquad \operatorname{tr}(E_{ij}E_{kl})=\delta_{il}\delta_{jk}.
$$

**It is central simple of degree $n$.** The centre is $\mathbb{C}I$, of dimension $1$, and the two-sided ideals are only $0$ and the algebra. Both statements follow from the unit argument: a nonzero two-sided ideal contains some $E_{ij}$, and then contains $E_{kl}=E_{ki}E_{ij}E_{jl}$ for every $k,l$.

**The algebra is not a division algebra for $n\ge2$.** $E_{11}$ is idempotent and nonzero, and it is not invertible. The invertible elements are the complement of the hypersurface $\det=0$, which is open and dense, so the group sits inside the algebra as a Zariski-open set.

**The rank stratifies the algebra into $n+1$ sets.** The determinantal variety of rank at most $r$ has dimension $r(2n-r)$, so the strata have dimensions

$$
0,\ 2n-1,\ 4n-4,\ \dots,\ n^{2}-1,\ n^{2},
$$

and the last proper stratum is the hypersurface $\det=0$. The rank-one stratum is the cone on the Segre variety $\mathbb{P}^{n-1}\times\mathbb{P}^{n-1}$, of dimension $2(n-1)+1=2n-1$.

**The orbit structure under conjugation is the Jordan classification.** Two matrices are conjugate exactly when they have the same Jordan form, so the orbits are indexed by partitions with multiplicities, that is by the conjugacy classes of $M_n(\mathbb{C})$ under $\mathrm{GL}_n$. The nilpotent orbits are indexed by the partitions of $n$, of which there are $p(n)=1,2,3,5,7$ for $n=1,\dots,5$.

**The quotient by conjugation has dimension $n$.** The invariant ring is polynomial,

$$
\mathbb{C}[M_n]^{\mathrm{GL}_n}=\mathbb{C}[c_1,\dots,c_n],\qquad c_k=\text{coefficient of }t^{n-k}\text{ in }\det(tI-A),
$$

so the quotient is an affine space of dimension $n$ and the map $A\mapsto(c_1,\dots,c_n)$ is the characteristic polynomial. This is the Chevalley–Shephard–Todd statement for $S_n$.

## The Ideals

### The Two-Sided Ideals

**The two-sided ideals are only $0$ and the algebra.** A nonzero two-sided ideal contains some $E_{ij}$ and then every $E_{kl}=E_{ki}E_{ij}E_{jl}$, so it is the whole algebra; the algebra is simple.

### The Left and the Right Ideals

**The left ideals are the sets killing a subspace,**

$$
L_U=\{A\in M_n(\mathbb{C}):U\subseteq\ker A\},\qquad \dim L_U=n(n-\dim U),
$$

so there are $n+1$ levels, of dimensions $n^{2},n^{2}-n,\dots,n,0$.

**The levels are Grassmannians.** The level of dimension $n(n-d)$ is indexed by $\mathrm{Gr}(d,n)$, of dimension $d(n-d)$. For $d=1$ the level is $n^{2}-n$ and it is indexed by $\mathbb{P}^{n-1}$; for $d=n-1$ the level is $n$ and it is indexed by the dual projective space. The levels pair up as $d\leftrightarrow n-d$, and the middle level, when $n$ is even, is self-dual.

**The minimal left ideals are the column ideals.** For a rank-one idempotent $P$ the set $M_nP$ is the set of matrices with image in the line $\operatorname{im}P$, of dimension $n$, and it equals $L_{\ker P}$. The family of minimal left ideals is therefore parametrised by $\mathbb{P}^{n-1}$, and the $n$ coordinate columns $M_nE_{11},\dots,M_nE_{nn}$ are $n$ members of a family of infinitely many.

**The right ideals are the sets with image in a subspace,**

$$
R_W=\{A:\operatorname{im}A\subseteq W\},\qquad \dim R_W=n\dim W,
$$

and the transpose exchanges the two families. So the matrices vanishing on a fixed subspace form a left ideal, and the matrices with image inside a fixed subspace form a right ideal; the two conditions are the same only when the subspace is everything or nothing.

### The Socle

**The socle is the whole algebra.**

$$
\operatorname{soc}(M_n)=M_n,\qquad M_n\cong(\mathbb{C}^{n})^{\oplus n},\qquad \text{length }n .
$$

**The sum and the union must be kept apart.** The sum of the minimal left ideals is everything, of dimension $n^{2}$; the union is the rank-one locus, of dimension $2n-1$. For $n=4$ the two numbers are $16$ and $7$; the gap grows like $n^{2}$ against $2n$.

**The regular module is semisimple of length $n$,** so $M_n$ is an Artinian semisimple ring and every module over it is a direct sum of copies of $\mathbb{C}^{n}$. This is the Artin–Wedderburn theorem in the one case that matters here.

## The Maximal Commutative Subalgebras

**The maximum dimension is $\lfloor n^{2}/4\rfloor+1$, by Schur.** A commutative subalgebra of $M_n(k)$ has dimension at most $\lfloor n^{2}/4\rfloor+1$, and the bound is attained.

**The extremal algebra is a two-block algebra,**

$$
\mathcal{A}_k=\left\{\begin{pmatrix}\lambda I_k&B\\0&\lambda I_{n-k}\end{pmatrix}:\lambda\in\mathbb{C},\ B\in M_{k\times(n-k)}(\mathbb{C})\right\},\qquad \dim\mathcal{A}_k=1+k(n-k),
$$

and $k(n-k)$ is maximised at $k=\lfloor n/2\rfloor$, where it equals $\lfloor n^{2}/4\rfloor$.

**It is commutative.** The product of two elements is $\begin{pmatrix}\lambda\mu I_k&\lambda B'+\mu B\\0&\lambda\mu I_{n-k}\end{pmatrix}$, which is symmetric in the pair of factors.

**The bound exceeds $n$ from $n=4$ onwards.** The diagonal algebra has dimension $n$, and it is maximal commutative, but it is not extremal for $n\ge4$:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|
| diagonal | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| Schur bound | $1$ | $2$ | $3$ | $5$ | $7$ | $10$ |

**A cyclic algebra cannot reach the bound for $n\ge4$.** The algebra $\mathbb{C}[A]$ is spanned by $I,A,\dots,A^{n-1}$, so its dimension is at most $n$; the extremal algebra of dimension $>n$ therefore needs two generators. So the phrase *the maximum is attained by polynomials in one matrix* is true only for $n\le3$.

**The centraliser of a regular element is $n$-dimensional and cyclic.** For $A$ with distinct eigenvalues the centraliser is the diagonal algebra; for a regular nilpotent with one Jordan block it is $\mathbb{C}[N]$; both have dimension $n$ and both equal their own maximal commutative subalgebra. The dimension jumps on the irregular locus: for $\operatorname{diag}(1,1,2,\dots)$ it is $n+2$, and for a Jordan block repeated it grows further.

## The Lie Algebra

**The bracket gives $\mathfrak{gl}_n(\mathbb{C})$, of dimension $n^{2}$, and the centre splits off.**

$$
\mathfrak{gl}_n=\mathfrak{sl}_n\oplus\mathbb{C}I,\qquad \dim\mathfrak{sl}_n=n^{2}-1,\qquad [\mathfrak{sl}_n,\mathfrak{sl}_n]=\mathfrak{sl}_n .
$$

**$\mathfrak{sl}_n$ is simple for $n\ge2$, of type $A_{n-1}$ and rank $n-1$.**

**The Killing form has rank $n^{2}-1$ on $\mathfrak{gl}_n$, with radical the centre.**

$$
\kappa(X,Y)=2n\operatorname{tr}(XY)-2\operatorname{tr}X\operatorname{tr}Y,\qquad \kappa(I,Y)=0,\qquad \kappa|_{\mathfrak{sl}_n}=2n\operatorname{tr}(XY).
$$

**So the Killing form is degenerate on the whole algebra and non-degenerate on the simple part.** The value at $n=4$ is rank $15$ on both, not $16$ on $\mathfrak{gl}_4$; the identity is invisible to $\kappa$ because $\operatorname{ad}_I=0$, and no choice of basis repairs it.

**The Cartan algebra is the diagonal one.** In $\mathfrak{gl}_n$ it has dimension $n$; in $\mathfrak{sl}_n$ it is the traceless part, of dimension $n-1$.

**The Borel subalgebra of $\mathfrak{gl}_n$ is the upper-triangular algebra, of dimension $n(n+1)/2$, and the Borel of $\mathfrak{sl}_n$ is its traceless part, of dimension $n(n+1)/2-1$.**

$$
\dim\mathfrak{b}(\mathfrak{gl}_n)=n+\frac{n(n-1)}{2}=\frac{n(n+1)}{2},\qquad \dim\mathfrak{b}(\mathfrak{sl}_n)=\frac{n(n+1)}{2}-1 .
$$

**The nilradical has dimension $n(n-1)/2$ and its derived series has length $n$.**

$$
\mathfrak{n}_+^{[k]}=\operatorname{span}\{E_{ij}:j-i\ge k\},\qquad \dim\mathfrak{n}_+^{[k]}=\frac{(n-k)(n-k+1)}{2},
$$

so the dimensions are $\binom{n}{2},\binom{n-1}{2},\dots,1,0$ and the algebra $\mathfrak{b}$ is solvable of derived length $n$. At $n=3$ the series is $3,1,0$; at $n=4$ it is $6,3,1,0$.

### The Root System of Type $A_{n-1}$

**The roots are the differences of the diagonal functionals,**

$$
\digamma_{\mathrm{rtsys}}=\{\varepsilon_{i}-\varepsilon_{j}:i\neq j\},\qquad |\digamma_{\mathrm{rtsys}}|=n(n-1),\qquad |\digamma_{\mathrm{rtsys}}^{+}|=\frac{n(n-1)}{2},
$$

and $E_{ij}$ spans the root space of $\varepsilon_{i}-\varepsilon_{j}$, because $[H,E_{ij}]=(c_{i}-c_{j})E_{ij}$ for $H=\operatorname{diag}(c_{1},\dots,c_{n})$.

**The simple roots are the consecutive differences $\alpha_{i}=\varepsilon_{i}-\varepsilon_{i+1}$, and the positive roots are the partial sums $\alpha_{i}+\alpha_{i+1}+\cdots+\alpha_{j-1}$.** The number of positive roots is the number of intervals, $\binom{n}{2}$.

**The Cartan matrix is the tridiagonal matrix of the path,**

$$
A_{ij}=\begin{cases}2&i=j\\-1&|i-j|=1\\0&|i-j|\ge2\end{cases},\qquad \det A_{n-1}=n .
$$

**The determinant is $n$ at every order, and it computes three things at once.**

$$
|\det A_{n-1}|=[P:Q]=|Z(\mathrm{SL}_n)|=|\pi_1(\mathrm{PGL}_n)|=n .
$$

The index of the root lattice in the weight lattice, the order of the centre of $\mathrm{SL}_n$, and the order of the fundamental group of the projective group are the same number, because they are the same lattice quotient. At $n=2,3,4$ the number is $2,3,4$, matching the earlier articles.

**The Weyl group is $S_n$ and it acts by permuting the $\varepsilon_{i}$.** The reflections $s_{i}$ act by swapping $\varepsilon_{i}$ and $\varepsilon_{i+1}$, so the Weyl group is the symmetric group on the $n$ diagonal entries, of order $n!$.

**The Dynkin diagram is a path of $n-1$ nodes, and its only symmetry is the reversal.** For $n\ge4$ the reversal is nontrivial, so $A_{n-1}$ has an outer automorphism of order $2$ for $n\ge3$: the map $X\mapsto-X^{\mathsf T}$, which swaps $\alpha_{i}$ with $\alpha_{n-i}$. For $n=2$ the diagram has one node and the automorphism is trivial.

### The Weight Spaces

**The adjoint module has weight $0$ of multiplicity $n-1$ and each root of multiplicity $1$.**

$$
\mathfrak{sl}_n=\mathfrak{h}\oplus\bigoplus_{\alpha\in\digamma_{\mathrm{rtsys}}}\mathfrak{g}_{\alpha},\qquad n^{2}-1=(n-1)+n(n-1).
$$

**The standard module has $n$ weights of multiplicity one,** the functionals $\varepsilon_{1},\dots,\varepsilon_{n}$, and after projecting off the diagonal direction they are the vertices of a regular $(n-1)$-simplex: $n$ points, mutually equidistant, centred at the origin. At $n=2$ the simplex is a segment, at $n=3$ a triangle, at $n=4$ a tetrahedron.

**The Weyl dimension formula gives every irreducible module,**

$$
\dim V_{\lambda}=\prod_{\alpha\in\digamma_{\mathrm{rtsys}}^{+}}\frac{\langle\lambda+\rho,\alpha^{\vee}\rangle}{\langle\rho,\alpha^{\vee}\rangle}=\prod_{1\le i<j\le n}\frac{\lambda_{i}-\lambda_{j}+j-i}{j-i},
$$

with $\lambda=\sum a_{k}\omega_{k}$ and $\rho$ the half-sum of the positive roots. The small values at $n=4$ are $1,4,6,4,10,15,20$, as in the previous article.

**The two basic modules are the standard one and its dual,** of dimensions $n$ each; they are non-isomorphic for $n\ge2$ and exchanged by the diagram automorphism when $n\ge3$.

**The exterior powers are the modules $\Lambda^{k}\mathbb{C}^{n}$, of dimension $\binom{n}{k}$, with highest weight $\omega_{k}$.** Their weights are the sums $\varepsilon_{i_{1}}+\cdots+\varepsilon_{i_{k}}$ over increasing tuples, each of multiplicity one.

## The Classical Subalgebras Inside

**The orthogonal algebra has dimension $n(n-1)/2$ and sits inside $\mathfrak{sl}_n$.** It is the fixed set of $X\mapsto-X^{\mathsf T}$, it is simple for $n\ge3$ except at $n=4$, and it is of type $B_{(n-1)/2}$ for odd $n$ and $D_{n/2}$ for even $n$.

**The symplectic algebra exists only at even order, with dimension $n(n+1)/2$.** It is the fixed set of the symplectic involution, of type $C_{n/2}$, and it is simple for $n\ge2$.

**The dimensions separate the families and the types separate the dimensions.**

| $n$ | $\dim\mathfrak{sl}_n$ | $\dim\mathfrak{so}_n$ | $\dim\mathfrak{sp}_n$ |
|---|---|---|---|
| $2$ | $3$ | $1$ | $3$ |
| $3$ | $8$ | $3$ | — |
| $4$ | $15$ | $6$ | $10$ |
| $5$ | $24$ | $10$ | — |
| $6$ | $35$ | $15$ | $21$ |

**Four coincidences hold and no more.** $A_{1}=B_{1}=C_{1}$ gives $\mathfrak{so}_{3}\cong\mathfrak{sl}_{2}\cong\mathfrak{sp}_{2}$; $D_{2}=A_{1}\times A_{1}$ gives $\mathfrak{so}_{4}\cong\mathfrak{sl}_{2}\oplus\mathfrak{sl}_{2}$; $B_{2}=C_{2}$ gives $\mathfrak{so}_{5}\cong\mathfrak{sp}_{4}$, a coincidence that crosses the orders; $D_{3}=A_{3}$ gives $\mathfrak{so}_{6}\cong\mathfrak{sl}_{4}$.

**Beyond those four, the families are distinct at every order.** The coincidences are accidents of rank at most three, and the table is the whole message: no two columns agree from $n=6$ onwards.

## The Borel and the Parabolic Subalgebras

**A subalgebra containing the Borel is a sum of the Cartan, all positive root spaces, and a set of negative root spaces closed under addition.** The closed sets are exactly the subsets of the simple roots, so the subalgebras containing the Borel are indexed by subsets of $\{\alpha_{1},\dots,\alpha_{n-1}\}$, and there are $2^{n-1}$ of them.

**Equivalently, they are indexed by the compositions of $n$.** A composition $(b_{1},\dots,b_{k})$ of $n$ gives the block upper-triangular algebra of block sizes $b_{1},\dots,b_{k}$, and

$$
\dim\mathfrak{p}_{(b_{1},\dots,b_{k})}=\sum_{i\le j}b_{i}b_{j},\qquad \dim\text{(its flag variety)}=n^{2}-\sum_{i\le j}b_{i}b_{j}.
$$

**The dimension of the flag variety is the sum of the products $b_{i}b_{j}$ over $i<j$,**

$$
n^{2}-\sum_{i\le j}b_{i}b_{j}=\sum_{i<j}b_{i}b_{j},
$$

so the complete flag $(1,1,\dots,1)$ gives $\binom{n}{2}=n(n-1)/2$, and the two-block parabolic $(k,n-k)$ gives $k(n-k)$, the dimension of the Grassmannian.

| composition | $n=3$ | $n=4$ | flag variety dimension |
|---|---|---|---|
| $(n)$ | $\mathfrak{gl}_3$, $9$ | $\mathfrak{gl}_4$, $16$ | $0$ |
| $(1,n-1)$ | $7$ | $13$ | $n-1$ |
| $(k,n-k)$ | $7$ | $12$ | $k(n-k)$ |
| $(1,1,n-2)$ | — | $11$ | $2n-3$ |
| $(1,\dots,1)$ | $6$ | $10$ | $n(n-1)/2$ |

**There are $n-1$ maximal parabolics, one for each node of the Dynkin diagram.** At $n=3$ there are two, at $n=4$ there are three, and at $n=5$ there are four. Each is obtained by omitting one node, and the corresponding flag variety is the Grassmannian of the matching dimension.

**The diagram automorphism acts on the maximal parabolics by $k\mapsto n-k$.** So it fixes the middle one when $n$ is even and swaps the pairs otherwise.

## The Flag Varieties

**The complete flag variety is the quotient by the Borel subgroup,**

$$
\mathcal{F}=\mathrm{GL}_n(\mathbb{C})/B,\qquad \dim_{\mathbb{C}}\mathcal{F}=n^{2}-\frac{n(n+1)}{2}=\frac{n(n-1)}{2},
$$

which is the number of positive roots: the tangent space at the base point is $\mathfrak{gl}_n/\mathfrak{b}\cong\mathfrak{n}_{-}$.

**Every partial flag variety is a quotient by a parabolic, and every one of them is an iterated Grassmannian bundle.** For a composition $(b_{1},\dots,b_{k})$ the variety has dimension $\sum_{i<j}b_{i}b_{j}$, and the tower of bundles has fibres $\mathrm{Gr}(b_{j}, b_{j}+\cdots+b_{k})$.

**The Grassmannian itself is**

$$
\mathrm{Gr}(k,n)=\mathrm{GL}_n/P_{(k,n-k)},\qquad \dim_{\mathbb{C}}\mathrm{Gr}(k,n)=k(n-k),\qquad \mathrm{Gr}(1,n)=\mathbb{P}^{n-1},
$$

and it is the space of $k$-planes in $\mathbb{C}^{n}$.

**The Plücker embedding puts the Grassmannian inside a projective space,**

$$
\mathrm{Gr}(k,n)\hookrightarrow\mathbb{P}\left(\Lambda^{k}\mathbb{C}^{n}\right),\qquad \mathbb{P}^{\binom{n}{k}-1},
$$

and the image is cut out by the quadratic Plücker relations $p_{I}p_{J}=\sum\pm p_{K}p_{L}$ over the decomposable wedges. Every Grassmannian is a projective variety defined by quadrics, and the whole flag variety is a subvariety of a product of Grassmannians.

**The number of Schubert cells on $\mathrm{Gr}(k,n)$ is $\binom{n}{k}$, and the count by dimension is the Gaussian binomial.**

$$
\binom{n}{k}_{q}=\prod_{t=0}^{k-1}\frac{1-q^{n-t}}{1-q^{t+1}}=\sum_{\lambda\subset k\times(n-k)}q^{|\lambda|},
$$

where the sum runs over the partitions whose diagram fits in a $k\times(n-k)$ box. At $k=2$, $n=4$ this gives $1+q+2q^{2}+q^{3}+q^{4}$, and the two cells in dimension $2$ are the two partitions $(2,0)$ and $(1,1)$: this doubling is the first sign that a Grassmannian is not a projective space.

**The degree of $\mathrm{Gr}(k,n)$ is not $\binom{n}{k}$.** The Gaussian binomial counts cells, not the degree of the Plücker embedding; the degree is the number of standard tableaux of the rectangular shape, so the two numbers must not be conflated.

## The Weyl Group and the Schubert Cells

**The Bruhat decomposition partitions the group,**

$$
\mathrm{GL}_n(\mathbb{C})=\bigsqcup_{w\in S_n}B\,w\,B,
$$

which is Gaussian elimination: every invertible matrix factors as upper-triangular, permutation, upper-triangular, with the diagonal absorbed.

**It descends to a cell decomposition of the flag variety,**

$$
\mathcal{F}=\bigsqcup_{w\in S_n}X_{w},\qquad X_{w}\cong\mathbb{C}^{\ell(w)},\qquad \ell(w)=\#\{(i,j):i<j,\ w(i)>w(j)\}.
$$

**The lengths lie between $0$ and $\binom{n}{2}$, and the count at each length is a Mahonian number.**

$$
m(n,k)=\#\{w\in S_n:\ell(w)=k\},\qquad \sum_{k}m(n,k)=n!,\qquad \sum_{k}m(n,k)\,q^{k}=\prod_{j=1}^{n}\frac{1-q^{j}}{1-q}.
$$

| $n$ | Mahonian numbers | total |
|---|---|---|
| $1$ | $1$ | $1$ |
| $2$ | $1,1$ | $2$ |
| $3$ | $1,2,2,1$ | $6$ |
| $4$ | $1,3,5,6,5,3,1$ | $24$ |
| $5$ | $1,4,9,15,20,22,20,15,9,4,1$ | $120$ |
| $6$ | $1,5,14,29,49,71,90,101,101,\dots$ | $720$ |

**The distribution is symmetric about $\binom{n}{2}/2$, because $\ell(w)+\ell(ww_{0})=\binom{n}{2}$.** This is the combinatorial shadow of Poincaré duality, and it is the reason the top Betti number equals the bottom one.

**The cells pair up under $w\mapsto ww_{0}$.** So the flag variety has one closed point, one open cell, and $n-1$ divisors, the Schubert varieties attached to the elements of length $\binom{n}{2}-1$, which are the inversions of a single adjacent transposition short of the longest element.

**Nothing in this section depends on $n$ except the numbers.** The Bruhat decomposition, the length function, the cell structure and the pairing are uniform; $n$ enters only through the cardinality of $S_n$ and the maximum length.

## The Betti Numbers

**The cells are all of even real dimension, so the boundary maps vanish and the homology is free on the cells.**

$$
b_{2k}=m(n,k),\qquad b_{\text{odd}}=0,\qquad H_{*}(\mathcal{F};\mathbb{Z})\cong\mathbb{Z}^{\oplus n!}.
$$

**The Poincaré polynomial is the $q$-factorial at $t^{2}$,**

$$
P(t)=\sum_{w\in S_n}t^{2\ell(w)}=\prod_{j=1}^{n}\left(1+t^{2}+\cdots+t^{2(j-1)}\right),\qquad \chi(\mathcal{F})=P(1)=n! .
$$

**The cohomology ring is the coinvariant algebra,**

$$
H^{*}(\mathcal{F};\mathbb{Z})\cong\mathbb{Z}[x_{1},\dots,x_{n}]/(e_{1},\dots,e_{n}),
$$

of rank $n!$ over $\mathbb{Z}$, with the $x_{i}$ of degree $2$ and $e_{j}$ the elementary symmetric functions. The Hilbert series of this quotient is $P(t)$.

**The rank $n!$ is the product of the degrees of the invariant ring.**

$$
\mathbb{C}[\mathfrak{h}]^{S_n}=\mathbb{C}[e_{1},\dots,e_{n}],\qquad \deg e_{j}=j,\qquad \prod_{j=1}^{n}j=n!,
$$

so the coinvariant algebra is the quotient of the polynomial ring by the ideal of invariants with no constant term, and its dimension is the order of the group. This is the Chevalley theorem, and it is the reason the topological count and the group count agree.

**The Schubert classes form a basis of the cohomology as a $\mathbb{Z}$-module, and their multiplication is governed by the Littlewood–Richardson rule.** So the intersection theory of the flag variety is the representation theory of $S_n$ and $\mathrm{GL}_n$ at once.

## The Group

**The invertible elements form $\mathrm{GL}_n(\mathbb{C})$, of complex dimension $n^{2}$, and the determinant is a surjection onto $\mathbb{C}^{\times}$ with kernel $\mathrm{SL}_n$.**

$$
\dim\mathrm{GL}_n=n^{2},\qquad \dim\mathrm{SL}_n=n^{2}-1,\qquad \dim T=n,\qquad \dim B=\frac{n(n+1)}{2}.
$$

### The Subgroups

**The centres are the scalar subgroups,**

$$
Z(\mathrm{GL}_n)=\mathbb{C}^{\times}I,\qquad Z(\mathrm{SL}_n)=\mu_{n}=\{\omega I:\omega^{n}=1\},
$$

and the projective group is the quotient by the second, of dimension $n^{2}-1$.

**The homotopy groups follow from the polar decomposition.**

$$
\mathrm{GL}_n(\mathbb{C})\simeq \mathrm{U}(n),\qquad \pi_{1}(\mathrm{GL}_n)=\mathbb{Z},\qquad \pi_{1}(\mathrm{SL}_n)=0,\qquad \pi_{1}(\mathrm{PGL}_n)=\mathbb{Z}/n .
$$

**The order $n$ of the last group is the determinant of the Cartan matrix,** as stated in the root section; the identity is a lattice identity, not a coincidence of small order.

**The exponential map is surjective onto $\mathrm{GL}_n(\mathbb{C})$ but not injective.** Every invertible complex matrix has a logarithm, so $\exp$ is onto; it is not injective, because $2\pi i I$ maps to $I$. At the level of the compact form the exponential is onto $\mathrm{U}(n)$ and has the lattice $2\pi i\mathbb{Z}^{n}$ in its kernel after restriction to a Cartan.

### The Polar Decomposition and the Compact Form

**Every invertible matrix is a rotation followed by a stretch,**

$$
A=UP,\qquad U^{*}U=I,\qquad P=P^{*}>0,\qquad P=\sqrt{A^{*}A},
$$

and the factors are unique when $A$ is invertible. The square root is the positive-definite one, taken by the spectral theorem applied to $A^{*}A$, whose eigenvalues are the squares of the singular values.

**For a singular matrix the decomposition still exists but the factor $U$ is only a partial isometry.** Then $P=\sqrt{A^{*}A}$ is only positive semidefinite, $U$ is not unitary, and the factorisation is no longer unique on the kernel of $A$. So the clean statement *$A=UP$ with $U$ unitary* needs $A$ invertible, and the general statement needs a partial isometry.

**The polar decomposition is a diffeomorphism, not a group isomorphism.**

$$
\mathrm{GL}_n(\mathbb{C})\;\cong_{\text{diffeo}}\;\mathrm{U}(n)\times\operatorname{Herm}^{>0}_{n},\qquad n^{2}=n^{2}+n^{2}-n^{2},
$$

and the right side is not a group: $\operatorname{Herm}^{>0}_{n}$ is not closed under multiplication in a way that makes the product a direct product of groups. Every element is written uniquely as a unitary times a positive Hermitian matrix, and that is a statement about the manifold.

**At the Lie algebra level the split is real and clean,**

$$
\mathfrak{gl}_n(\mathbb{C})=\mathfrak{u}(n)\oplus i\,\mathfrak{u}(n),\qquad \dim_{\mathbb{R}}\mathfrak{u}(n)=n^{2},
$$

with $\mathfrak{u}(n)$ the skew-Hermitian matrices and $i\mathfrak{u}(n)$ the Hermitian ones. This is the Cartan decomposition of the real algebra $\mathfrak{gl}_n(\mathbb{C})$ regarded as a real Lie algebra, and the compact part is $\mathfrak{u}(n)$.

**The same statement at the group level is the maximal compact subgroup.** $\mathrm{U}(n)$ is a maximal compact subgroup of $\mathrm{GL}_n(\mathbb{C})$, and $\mathrm{SU}(n)$ is one of $\mathrm{SL}_n(\mathbb{C})$; the quotient $\mathrm{GL}_n/\mathrm{U}(n)$ is the symmetric space of positive Hermitian matrices, of real dimension $n^{2}$.

**The singular value decomposition is the polar decomposition with the stretch diagonalised.**

$$
A=U\Sigma V^{*},\qquad \Sigma=\operatorname{diag}(\sigma_{1},\dots,\sigma_{n})\ge0,
$$

for square $A$, and for rectangular $A\in M_{m\times n}$ the same formula holds with $\Sigma$ of size $m\times n$. Substituting $P=V\Sigma V^{*}$ into $A=UP$ and setting $\tilde U=UV$ recovers the SVD, so the polar decomposition is the SVD with the two unitary factors merged into one.

**The polar decomposition and the SVD carry the topological content.** $U$ is the retraction onto the compact form, $\Sigma$ is the set of invariants of the action of $\mathrm{U}(n)\times\mathrm{U}(n)$ on $M_{m\times n}$, and the singular values are the eigenvalues of $\sqrt{A^{*}A}$, so they are the invariant functions of the double coset space.

### The Automorphisms and the Derivations

**Every derivation of $M_n(\mathbb{C})$ is inner.**

$$
\operatorname{Der}(M_n)=\operatorname{ad}\mathfrak{gl}_n\cong\mathfrak{sl}_n,\qquad \dim=n^{2}-1,
$$

because $\operatorname{ad}_X=0$ exactly when $X$ is central, so the map $X\mapsto\operatorname{ad}_X$ has kernel the scalars and image of dimension $n^{2}-1$.

**Every algebra automorphism is inner, by Skolem–Noether.**

$$
\operatorname{Aut}_{\text{alg}}(M_n)=\mathrm{PGL}_n=\mathrm{GL}_n/\mathbb{C}^{\times}I,\qquad \dim=n^{2}-1,
$$

so two matrices give the same conjugation exactly when they differ by a scalar, and the outer automorphism group of the algebra is trivial.

**The Lie algebra is a different matter, and this is the correction to the usual slogan.** The automorphism group of $\mathfrak{sl}_n$ as a Lie algebra is

$$
\operatorname{Aut}_{\text{Lie}}(\mathfrak{sl}_n)=\mathrm{PGL}_n\rtimes\mathbb{Z}/2\qquad (n\ge3),
$$

with the second factor generated by $X\mapsto-X^{\mathsf T}$, the diagram automorphism. So $\mathfrak{sl}_n$ has a nontrivial outer automorphism for $n\ge3$, even though $M_n$ as an associative algebra has none. The slogan *all automorphisms are inner* is true for the algebra and false for its traceless Lie algebra.

**The two statements are compatible because the diagram automorphism is not conjugation by a matrix.** No invertible $S$ gives $SXS^{-1}=-X^{\mathsf T}$ for all traceless $X$; the map is an involution of the Lie bracket that does not come from the associative product.

## The Finite Subgroups

**Every finite subgroup of $\mathrm{GL}_n(\mathbb{C})$ is conjugate into $\mathrm{U}(n)$.** Averaging any positive-definite Hermitian form over the group gives an invariant one, and the group then preserves that form, so it is conjugate to a group of unitary matrices. So the finite subgroups are the finite groups of unitary matrices, and the question is a question about compact groups.

**The classification is known only in low order.**

| $n$ | finite subgroups of $\mathrm{SL}_n(\mathbb{C})$ |
|---|---|
| $2$ | classified: cyclic, binary dihedral, binary tetrahedral, octahedral, icosahedral |
| $3$ | classified under the no-quasi-reflection hypothesis |
| $4$ | classified under the same hypothesis, longer list |
| general | open |

**The order-two list is the McKay list and it matches the affine Dynkin diagrams.** The binary polyhedral groups correspond to $\tilde A_1,\tilde D_{k},\tilde E_{6},\tilde E_{7},\tilde E_{8}$, and the correspondence is a theorem because every finite subgroup of $\mathrm{SL}_2$ acts on $\mathbb{C}^{2}$ with an isolated quotient singularity.

**From order three on, the correspondence degrades to a classification of singularities and not of root systems.** The finite subgroups of $\mathrm{SL}_n$ for $n\ge3$ are matched to quotient singularities $\mathbb{C}^{n}/G$, and the classification of those is the classification of the groups, not of a Dynkin diagram.

**Four families are always present, and they are the ones to keep in view.**

| family | order | inside |
|---|---|---|
| scalar $\mu_{n}$ | $n$ | the centre of $\mathrm{SL}_n$ |
| diagonal, $\ker(\mu_{m}^{n}\to\mu_{m})$ | $m^{n-1}$ | $\mathrm{SL}_n$ |
| permutation $S_n$ | $n!$ | $\mathrm{GL}_n$, with $A_{n}\subset\mathrm{SL}_n$ |
| monomial $G(m,1,n)$ | $m^{n}n!$ | the normaliser of the torus |

**The monomial groups are the full normalisers of the torus.** The normaliser $N(T)$ consists of the monomial matrices, of order $m^{n}n!$ over the $m$-th roots of unity, and $N(T)/T\cong S_{n}$, which is the Weyl group statement again.

## The Involution Layer

**The real forms of $M_n(\mathbb{C})$ are $M_n(\mathbb{R})$ and, when $n$ is even, $M_{n/2}(\mathbb{H})$.**

$$
M_n(\mathbb{R})\otimes_{\mathbb{R}}\mathbb{C}\cong M_n(\mathbb{C}),\qquad M_{k}(\mathbb{H})\otimes_{\mathbb{R}}\mathbb{C}\cong M_{2k}(\mathbb{C}).
$$

**So there is one real form for odd $n$ and two for even $n$.** The quaternion algebra has real dimension $4$, so $M_k(\mathbb{H})$ has real dimension $4k^{2}$ and complexifies to order $2k$; a complex module of odd dimension has no quaternionic structure.

**The complex-linear involutions come in one or two classes.**

| $n$ | classes of $A\mapsto Q^{-1}A^{\mathsf T}Q$ | representatives |
|---|---|---|
| odd | $1$ | $Q=I$, the transpose |
| even | $2$ | $Q=I$ and $Q$ alternating |

**The second class exists exactly when an alternating form exists.** A non-degenerate bilinear form is symmetric or alternating, an alternating form needs even dimension, and the two classes are not conjugate because an inner automorphism would carry one form to a scalar multiple of the other.

**The fixed subspaces are the symmetry algebras of the two forms.** For $Q$ symmetric the fixed set is $\{X:QX^{\mathsf T}Q^{-1}=X\}$, the algebra preserving the quadratic form, of dimension $n(n+1)/2$; for $Q$ alternating it is the symplectic algebra, of dimension $n(n+1)/2$ as well, with the sign convention $X\mapsto-Q^{-1}X^{\mathsf T}Q$ so that the fixed set is the Lie algebra and not its negative.

**The conjugate-linear involutions give the real forms and the Hermitian structure.** $A\mapsto\bar A$ fixes $M_n(\mathbb{R})$; the quaternionic conjugation fixes $M_{n/2}(\mathbb{H})$ when $n$ is even; $A\mapsto A^{*}$ is a conjugate-linear anti-automorphism whose fixed set is $\operatorname{Herm}_n$, of real dimension $n^{2}$, and it is not a subalgebra because it reverses the product.

## The Quantum Deformation

**The algebra $M_n(\mathbb{C})$ has a one-parameter deformation as a coordinate ring, and the enveloping algebra of $\mathfrak{sl}_n$ has one as a Hopf algebra.** Both are called quantum groups, and neither is a group.

**The quantum matrix algebra $\mathcal{O}_{q}(M_n)$ keeps the generators $t_{ij}$ and replaces commutativity by the $R$-matrix relations,**

$$
R\,T_{1}T_{2}=T_{2}T_{1}R,\qquad T_{1}=T\otimes I,\quad T_{2}=I\otimes T,
$$

where $T=(t_{ij})$ and $R$ is the $n^{2}\times n^{2}$ matrix of the braiding. At $q=1$ the matrix $R$ is the permutation and the relations collapse to $t_{ij}t_{kl}=t_{kl}t_{ij}$.

**The $R$-matrix must satisfy the Yang–Baxter equation for the relations to be associative.**

$$
R_{12}R_{13}R_{23}=R_{23}R_{13}R_{12}.
$$

This is the algebraic form of the Reidemeister move of the third kind, and it is what makes the product $(AB)C=A(BC)$ hold for matrices with non-commuting entries.

**The enveloping algebra $U_{q}(\mathfrak{sl}_n)$ deforms the bracket and the coproduct.**

$$
[H_{i},E_{j}]=a_{ij}E_{j},\qquad [H_{i},F_{j}]=-a_{ij}F_{j},\qquad [E_{i},F_{j}]=\delta_{ij}\frac{K_{i}-K_{i}^{-1}}{q-q^{-1}},
$$

$$
\Delta(K_{i})=K_{i}\otimes K_{i},\qquad \Delta(E_{i})=E_{i}\otimes K_{i}+1\otimes E_{i},\qquad \Delta(F_{i})=F_{i}\otimes 1+K_{i}^{-1}\otimes F_{i},
$$

with $K_{i}=q^{H_{i}}$ and the $q$-Serre relations replacing the classical ones. The asymmetry of the coproduct is the whole content: it is what makes the tensor product of two representations a representation, and it is what produces the braiding.

**The parameter is not free in the topological application.** In Chern–Simons theory at level $k$ the deformation parameter is fixed by

$$
q=\exp\left(\frac{2\pi i}{k+h^{\vee}}\right),\qquad h^{\vee}=n\ \text{for}\ A_{n-1},
$$

where $h^{\vee}$ is the dual Coxeter number. The exponent is a fraction; writing it as a product of $2\pi i k$ and $h^{\vee}$ is a different and meaningless expression.

**The deformation is a deformation and not a replacement.** Every structure of the previous sections is the $q=1$ limit: the root system, the Weyl group, the Borel, the flag variety. What the deformation adds is a braiding, and the braiding is what produces knot invariants and the Jones polynomial through the Markov trace of a braid-group representation.

## What Changes as $n$ Grows

**Five facts are independent of $n$, and they are the skeleton.**

| fact | value |
|---|---|
| centre | $1$, at every $n$ |
| two-sided ideals | $2$, at every $n$ |
| socle | $n^{2}$, the whole algebra, at every $n$ |
| semisimplicity of the regular module | yes, at every $n$ |
| left-ideal levels | $n+1$, the only thing that grows linearly |

**Five facts are quadratic in $n$, and they are the geometry.**

| fact | value |
|---|---|
| dimension | $n^{2}$ |
| number of roots | $n(n-1)$ |
| nilradical | $n(n-1)/2$ |
| complete flag variety | $n(n-1)/2$ |
| maximal commutative subalgebras | $\lfloor n^{2}/4\rfloor+1$ |

**Five facts are factorial or exponential, and they are the combinatorics.**

| fact | value |
|---|---|
| Weyl group | $n!$ |
| number of Schubert cells | $n!$ |
| parabolic subalgebras | $2^{n-1}$ |
| finite subgroups | unclassified, and the lists grow fast |
| nilpotent orbits | $p(n)$, subexponential |

**The order-two and order-three accidents are these.** At $n=2$ every non-degenerate bilinear form is either symmetric or alternating and both give $\mathfrak{sl}_2$; $\mathfrak{so}_3\cong\mathfrak{sl}_2$ and $\mathfrak{so}_4\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$; the Schur bound equals the cyclic dimension; and the flag variety is a projective line. At $n=3$ the Cartan matrix is $2\times2$ so the two parabolics are exchanged by an outer automorphism, and $\rho$ is a root. At $n=4$ the coincidence $\mathfrak{sl}_4\cong\mathfrak{so}_6$ holds, the two real forms appear, and the middle Grassmannian is the Klein quadric.

**None of these survives to $n=5$.** At $n=5$ the diagram has four nodes and no fork, $\mathfrak{sl}_5$ has dimension $24$ and no orthogonal twin, the single real form returns, and the two middle Grassmannians $\mathrm{Gr}(2,5)$ and $\mathrm{Gr}(3,5)$ are exchanged by the diagram automorphism with no self-dual one in between.

**So the ladder has a shape.** The general theory is the uniform columns; the four written articles are the four small orders where extra coincidences hold. Reading the general article without the small ones hides the coincidences; reading the small ones without the general one hides the pattern.

## The Strongest Objection

**The objection is that this article proves almost nothing: it lists formulas in $n$ and checks them at five values, and a formula that holds at $n=1,\dots,5$ need not hold at $n=6$.**

**The first answer is that the five checks are not the proof, they are the guard.** Each formula is proved by an argument that does not mention $n$: the two-sided ideals by the matrix-unit argument, the left ideals by the kernel, the socle by the column decomposition, the root system by the commutator formula, the Cartan determinant by the tridiagonal recursion, the flag variety dimension by the tangent space, the Schubert cells by the Bruhat decomposition, the Betti numbers by the vanishing of the boundary maps. The checks at $n\le5$ catch the slips of index and the off-by-one errors that these arguments are prone to.

**The second answer is that the uniform statements are exactly the ones with uniform proofs.** The maximal commutative dimension is not proved here from scratch; it is Schur's theorem, and what is checked is the attainment at $k=\lfloor n/2\rfloor$. The classification of finite subgroups is not proved because there is nothing to prove: it is open, and the article says so.

**The third answer is that the article marks its own weak points.** The three places where the naive statement fails are the maximal-commutative row (bound not $n$), the Borel row ($\mathfrak{sl}_n$ against $\mathfrak{gl}_n$), and the automorphism slogan (algebra against Lie algebra). Each is stated twice: once as the correct formula, once as the wrong formula it replaces.

## Summary

$M_n(\mathbb{C})$ has dimension $n^{2}$ over $\mathbb{C}$ and $2n^{2}$ over $\mathbb{R}$. Its centre is the scalar line; its only two-sided ideals are $0$ and the algebra; its socle is the whole algebra; its regular module is semisimple of length $n$, decomposed as $n$ copies of $\mathbb{C}^{n}$.

Its left ideals form $n+1$ levels, of dimensions $n(n-d)$ for $d=0,\dots,n$, indexed by the Grassmannians $\mathrm{Gr}(d,n)$. The minimal ones have dimension $n$ and are parametrised by $\mathbb{P}^{n-1}$; the union of all of them is the rank-one cone, of dimension $2n-1$, and the sum is everything.

Its maximal commutative subalgebras have dimension $\lfloor n^{2}/4\rfloor+1$, attained by the two-block algebra with a scalar on the diagonal blocks. The diagonal algebra has dimension $n$ and is maximal but not extremal for $n\ge4$, and no cyclic algebra reaches the bound for $n\ge4$.

Its Lie algebra is $\mathfrak{sl}_n\oplus\mathbb{C}I$, with $\mathfrak{sl}_n$ simple of type $A_{n-1}$ and rank $n-1$. The Killing form has rank $n^{2}-1$ with radical the centre. The Cartan algebra has dimension $n-1$ in $\mathfrak{sl}_n$; the Borel has dimension $n(n+1)/2-1$ in $\mathfrak{sl}_n$ and $n(n+1)/2$ in $\mathfrak{gl}_n$; the nilradical has dimension $n(n-1)/2$ and derived length $n$. There are $n(n-1)$ roots and $n(n-1)/2$ positive ones, the Cartan matrix has determinant $n$, and that same $n$ is the order of the centre of $\mathrm{SL}_n$ and of the fundamental group of $\mathrm{PGL}_n$.

There are $2^{n-1}$ parabolic subalgebras, indexed by the compositions of $n$, with flag varieties of dimension $\sum_{i<j}b_{i}b_{j}$; the maximal ones are $n-1$ in number and correspond to the Grassmannians. The complete flag variety has dimension $n(n-1)/2$ and $n!$ Schubert cells, of dimensions the lengths of the permutations; the Betti numbers are the Mahonian numbers, the Euler characteristic is $n!$, and the cohomology ring is the coinvariant algebra $\mathbb{Z}[x_{1},\dots,x_{n}]/(e_{1},\dots,e_{n})$, of rank $n!$, which is the product of the degrees $1,2,\dots,n$ of the invariant ring.

The group is $\mathrm{GL}_n$, of dimension $n^{2}$, with torus of dimension $n$, Borel of dimension $n(n+1)/2$, special linear group of dimension $n^{2}-1$ and projective group of dimension $n^{2}-1$ with fundamental group $\mathbb{Z}/n$. The polar decomposition writes every invertible matrix uniquely as unitary times positive Hermitian, and it is a diffeomorphism onto $\mathrm{U}(n)\times\operatorname{Herm}^{>0}_{n}$, not a group isomorphism; the Cartan decomposition is $\mathfrak{gl}_n=\mathfrak{u}(n)\oplus i\mathfrak{u}(n)$ over $\mathbb{R}$. The SVD is the polar decomposition with the stretch diagonalised.

Every algebra automorphism is inner and every derivation is inner, the derivation space being $\mathfrak{sl}_n$; but the Lie algebra $\mathfrak{sl}_n$ has an outer automorphism of order $2$ for $n\ge3$, given by $X\mapsto-X^{\mathsf T}$. There are one or two real forms, $M_n(\mathbb{R})$ always and $M_{n/2}(\mathbb{H})$ when $n$ is even, and one or two classes of complex-linear involution, the transpose always and the symplectic involution when $n$ is even.

The finite subgroups are classified only up to order four, and every one of them is conjugate into $\mathrm{U}(n)$. The quantum deformation replaces commutativity by the $R$-matrix relations and the bracket by the $q$-bracket, with the Yang–Baxter equation as the associativity condition and the coproduct $\Delta(E_{i})=E_{i}\otimes K_{i}+1\otimes E_{i}$ as the source of the braiding.

## Summary of Notation

| symbol | meaning |
|---|---|
| $E_{ij}$ | the matrix unit |
| $L_U$, $R_W$ | the left ideal killing $U$, the right ideal with image in $W$ |
| $\mathcal{A}_k$ | the two-block commutative algebra of dimension $1+k(n-k)$ |
| $\mathfrak{h}$ | the diagonal Cartan algebra |
| $\mathfrak{n}_{\pm}$ | the strictly triangular nilpotent algebras |
| $\mathfrak{b}$ | the Borel subalgebra |
| $P_{(b_{1},\dots,b_{k})}$ | the parabolic of block shape $(b_{1},\dots,b_{k})$ |
| $\varepsilon_{i}$ | the functional reading the $i$-th diagonal entry |
| $\alpha_{i}$ | the simple root $\varepsilon_{i}-\varepsilon_{i+1}$ |
| $\omega_{k}$ | the $k$-th fundamental weight, the highest weight of $\Lambda^{k}\mathbb{C}^{n}$ |
| $\rho$ | the half-sum of the positive roots |
| $\ell(w)$ | the number of inversions |
| $w_{0}$ | the longest element, $[n,n-1,\dots,1]$ |
| $m(n,k)$ | the Mahonian number, the count of permutations of length $k$ |
| $\binom{n}{k}_{q}$ | the Gaussian binomial |
| $[n]!_{q}$ | the $q$-factorial $\prod_{j=1}^{n}(1+q+\cdots+q^{j-1})$ |
| $K_{i}$ | the group-like element $q^{H_{i}}$ of $U_{q}(\mathfrak{sl}_n)$ |
| $h^{\vee}$ | the dual Coxeter number, equal to $n$ for $A_{n-1}$ |

## Further Reading

- [The Structures of $M_1(\mathbb{C})$](structure-m1c.html), for the base case, where the layers collapse to two subspaces.
- [The Structures of $M_2(\mathbb{C})$](structure-m2c.html), for the first non-commutative order, where a zero row is a right ideal.
- [The Structures of $M_3(\mathbb{C})$](structure-m3c.html), for $A_2$, the hexagon and the three-dimensional flag variety.
- [The Structures of $M_4(\mathbb{C})$](structure-m4c.html), for $A_3=D_3$, the two real forms and the Klein quadric.
- [The Matrix Algebra $M_3(\mathbb{C})$](../../articles_maths/the-matrix-algebra-m3c.html), for the product, the trace and the determinant at a small order.
- [The Peirce Decomposition in $n$ Dimensions](../../articles_maths/the-peirce-decomposition-in-n-dimensions.html), for the corner decomposition by an idempotent at general order.
- [The Peirce Decomposition and the Corner Recursion of $M_n(\mathbb{C})$](../../articles_maths/the-peirce-decomposition-and-the-corner-recursion-of-mnc.html), for the recursion in $n$.
- [The Modules and the Minimal Left Ideals of $M_4(\mathbb{C})$](../../articles_maths/the-modules-and-the-minimal-left-ideals-of-m4c.html), for the column ideals at order four.
- [The General Linear Group](../../articles_maths/the-general-linear-group.html), for the group, the torus and the Bruhat decomposition.
- [Flag Manifolds](../../articles_maths/flag-manifolds.html), for the flag varieties, the Schubert cells and the Borel–Weil theorem.
- [Root Systems and Classification](../../articles_maths/root-systems-and-classification.html), for $A_{n-1}$ and the Cartan matrices.
- [Simple and Semisimple Modules](../../articles_maths/simple-and-semisimple-modules.html), for the socle and the length of the regular module.
- [The Ideals, the Centre and the Simplicity of $M_2(\mathbb{C})$](../../articles_maths/the-ideals-the-centre-and-the-simplicity-of-m2c.html), for the ideal theory in the smallest non-commutative case.
- [Frobenius Algebras](../../articles_maths/frobenius-algebras.html), for the trace form and the Frobenius structure of $M_n$.
- [Hopf Algebras](../../articles_maths/hopf-algebras.html), for the algebra structure that the quantum deformation preserves.
- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for $A_{n-1}$, the Grassmannians and the Plücker relations.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory* (Springer, 1972), for the root systems, the parabolic subalgebras and the classification.
- Richard S. Pierce, *Associative Algebras* (Springer, 1982), for the simple algebras, the socle and the Peirce decomposition.
- Christian Kassel, *Quantum Groups* (Springer, 1995), for $U_{q}(\mathfrak{g})$, the $R$-matrices and the Yang–Baxter equation.
