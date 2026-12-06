# __The Structures of $M_3(\mathbb{C})$__

## Introduction

**$M_3(\mathbb{C})$ is nine complex dimensions wide, and it is the first order at which every layer of the ladder is non-degenerate at once: the algebra is simple but not a field, the module is semisimple but not simple, the Lie algebra is reductive with a simple part of rank two, the root system has six roots, and the group has a flag variety of positive dimension.**

**Order two already had a root system and a projective line of minimal ideals.** What order three adds is a genuine two-dimensional root lattice: two simple roots, three positive roots, an outer automorphism of the Dynkin diagram, and a Weyl group that is not just a sign. The parabolic subalgebras stop being only the Borel and the algebra, and the flag variety stops being a projective line.

**The article is the third rung of the ladder, in the format of *The Structures of $M_1(\mathbb{C})$* and *The Structures of $M_2(\mathbb{C})$*.** Every layer is stated with its dimension and with a proof or a computation, and every formula is checked at $n=1,2,3$.

## The Inventory

Dimensions are complex unless the row says otherwise.

| layer | at $n=1$ | at $n=2$ | at $n=3$ | dimension |
|---|---|---|---|---|
| associative algebra | $\mathbb{C}$ | $4$ | $9$ | $n^{2}$ |
| centre | $1$ | $1$ | $1$ | $1$ |
| two-sided ideals | $2$ | $2$ | $2$ | — |
| left ideals | $0,1$ | $0,2,4$ | $0,3,6,9$ | four levels at $n=3$ |
| right ideals | $0,1$ | $0,2,4$ | $0,3,6,9$ | the transpose of the left case |
| minimal left ideals | $1$ | $2$ | $3$ | parametrised by $\mathbb{P}^{n-1}$ |
| socle | $1$ | $4$ | $9$ | $n^{2}$, the whole algebra |
| rank-one cone | $1$ | $3$ | $5$ | $2n-1$, the union of the minimal ideals |
| maximal commutative subalgebras | $1$ | $2$ | $3$ | $\lfloor n^{2}/4\rfloor+1$ |
| centraliser of a regular element | $1$ | $2$ | $3$ | $n$ |
| Lie algebra $\mathfrak{gl}_n$ | $1$ | $4$ | $9$ | $n^{2}$ |
| simple part $\mathfrak{sl}_n$ | $0$ | $3$ | $8$ | $n^{2}-1$ |
| Cartan subalgebra | $1$ | $2$ | $2$ | $\operatorname{rank}A_{n-1}=n-1$ in $\mathfrak{sl}_n$, $n$ in $\mathfrak{gl}_n$ |
| Borel subalgebra | $1$ | $3$ | $6$ | $n(n+1)/2$ |
| nilradical $\mathfrak{n}_+$ | $0$ | $1$ | $3$ | $n(n-1)/2$ |
| positive roots | $0$ | $1$ | $3$ | $n(n-1)/2$ |
| Weyl group | $1$ | $2$ | $6$ | $n!$ |
| parabolic subalgebras | $1$ | $2$ | $4$ | $2^{n-1}$ |
| group $\mathrm{GL}_n$ | $1$ | $4$ | $9$ | $n^{2}$ |
| maximal torus | $1$ | $2$ | $3$ | $n$ |
| Borel subgroup | $1$ | $3$ | $6$ | $n(n+1)/2$ |
| special linear group | $0$ | $3$ | $8$ | $n^{2}-1$ |
| projective group | $0$ | $3$ | $8$ | $n^{2}-1$ |
| complete flag variety | $0$ | $1$ | $3$ | $n(n-1)/2$ |
| $\mathfrak{so}_n$ | $0$ | $1$ | $3$ | $n(n-1)/2$ |
| $\mathfrak{sp}_n$ | $0$ | $3$ | — | $n(n+1)/2$, $n$ even |

**Every formula of the table is evaluated in this article.** The row that changes character at $n=3$ is the parabolic row: at $n=2$ there are two parabolics, the Borel and the algebra, and the second is not proper; at $n=3$ there are four, and two of them are proper and maximal.

## The Associative Algebra

**The algebra is $M_3(\mathbb{C})$, of complex dimension $9$ and real dimension $18$.** The nine matrix units $E_{ij}$ are a basis, and the product rule is the one that holds at every order,

$$
E_{ij}E_{kl}=\delta_{jk}E_{il}.
$$

**The centre is the line of scalars.** An element $A$ commutes with every $E_{ij}$ exactly when it commutes with every matrix unit, and that forces $A$ to be scalar; so $Z(M_3(\mathbb{C}))=\mathbb{C}I$, of dimension $1$, and the algebra is central simple of degree $3$, with $9=3^{2}$ dimensions over its centre.

**The algebra is not a division algebra.** $E_{11}$ is a nonzero element with square equal to itself and not equal to $1$, so it is not invertible. More is true: the invertible elements are the complement of the hypersurface $\det=0$, which has dimension $8$, and the complement is open and dense.

**The rank stratifies the algebra into four sets.**

| rank | set | complex dimension | description |
|---|---|---|---|
| $0$ | $\{0\}$ | $0$ | the origin |
| $1$ | $uv^{\mathsf T}\neq0$ | $5$ | the cone on $\mathbb{P}^{2}\times\mathbb{P}^{2}$ |
| $2$ | $\det=0$ minus the previous | $8$ | the singular hypersurface |
| $3$ | $\det\neq0$ | $9$ | the group |

**The dimensions are $r(2n-r)$.** The determinantal variety of rank at most $r$ has dimension $r(2n-r)$, which gives $5$ and $8$ at $r=1,2$. The rank-one stratum is the cone on the Segre variety $\mathbb{P}^{2}\times\mathbb{P}^{2}$, so its affine dimension is $1+4=5$.

**The idempotents are the projections, and they are not a discrete set.** An idempotent of rank one is a line together with a complementary plane containing it, so the rank-one idempotents form the complete flag variety, of dimension $3$; the rank-two idempotents form its transpose. At order two the same set was a projective line. This is the entry to the Peirce decomposition of *The Peirce Decomposition of $M_3(\mathbb{C})$*, which splits the algebra by the ranks $1$ and $2$ of one idempotent.

## The Ideals

**The two-sided ideals are only $0$ and the algebra.** The algebra is simple, by the same matrix-unit argument as at every order: a nonzero two-sided ideal contains some $E_{ij}$, and then contains $E_{kl}=E_{ki}E_{ij}E_{jl}$ for all $k,l$.

**The left ideals are the sets killing a subspace.** Define

$$
L_U=\{A\in M_3(\mathbb{C}):U\subseteq\ker A\},\qquad \dim L_U=3(3-\dim U).
$$

**The four levels are the four dimensions of $U$,**

| $\dim U$ | $L_U$ | dimension | what it is |
|---|---|---|---|
| $3$ | $0$ | $0$ | the zero ideal |
| $2$ | matrices killing a plane | $3$ | a minimal left ideal |
| $1$ | matrices whose rows lie in a fixed plane | $6$ | the sum of a pencil of minimal ones |
| $0$ | the algebra | $9$ | the unit ideal |

**The middle two levels are two projective planes, dual to each other.** The minimal left ideals are indexed by the planes $U$, that is by the points of the dual projective plane, and the $6$-dimensional ideals are indexed by the lines $U$, that is by the points of the projective plane. At order two the middle level was a single $\mathbb{P}^{1}$; here the lattice has a $\mathbb{P}^{2}$ at level $3$ and a dual $\mathbb{P}^{2}$ at level $6$.

**The minimal left ideal is a column space.** For $P$ of rank one, $M_3P$ consists of the matrices whose image lies in the line $\operatorname{im}P$, which is the same set as $L_{\ker P}$: a matrix with image in a line kills the plane perpendicular to that line. Its dimension is $3$.

**The right ideals are the sets with image in a subspace,**

$$
R_W=\{A:\operatorname{im}A\subseteq W\},\qquad \dim R_W=3\dim W,
$$

and the transpose exchanges the two families, $A\in L_U$ exactly when $A^{\mathsf T}\in R_{U^{\perp}}$. So the two lists are the same list, and the words *left* and *right* must be used with the same care as at order two: the set of matrices with a zero last row is a right ideal, and $E_{31}E_{11}=E_{31}$ shows that it is not a left ideal.

### The Socle

**The socle is the whole algebra, of dimension $9$.** The three column ideals $M_3E_{11}$, $M_3E_{22}$ and $M_3E_{33}$ are minimal left ideals and their sum is the algebra, so the regular module is semisimple and equals its socle. This is the general answer $\operatorname{soc}(M_n)=M_n$, and it is consistent with *Simple and Semisimple Modules*.

**The union of the minimal left ideals is not the socle.** The union over all planes $U$ is the set of elements of rank at most one, of complex dimension $5$, and that set is not a subspace: $E_{11}+E_{22}$ has rank $2$. The socle is the sum, and the sum is everything. The distinction between the sum and the union is the one place where the order-two intuition goes wrong, because at order two the union of the two columns is also not the socle and the sum is.

**The regular module is simple of length three,**

$$
M_3(\mathbb{C})\cong \mathbb{C}^{3}\oplus\mathbb{C}^{3}\oplus\mathbb{C}^{3}
$$

as a left module, with three simple summands. At order two the length was $2$ and at order one it was $1$, so the length of the regular module is $n$.

## The Maximal Commutative Subalgebras

**The maximum dimension of a commutative subalgebra is $3$, and Schur's bound gives it.** Schur proved that a commutative subalgebra of $M_n(k)$ has dimension at most $\lfloor n^{2}/4\rfloor+1$; at $n=3$ the bound is $2+1=3$, and it is attained.

**The four classes are different algebras, and each equals its own centraliser.**

| class | algebra | dimension | reading |
|---|---|---|---|
| split | $\mathbb{C}\times\mathbb{C}\times\mathbb{C}$ | $3$ | the diagonal matrices |
| local, one block | $\mathbb{C}[x]/(x^{3})$ | $3$ | $\mathbb{C}[N]$ for a regular nilpotent $N$ |
| local, split off a point | $\mathbb{C}\oplus\mathbb{C}[x]/(x^{2})$ | $3$ | $\operatorname{diag}(a,\;2\times2\text{ Jordan block})$ |
| non-reduced, two variables | $\mathbb{C}[x,y]/(x,y)^{2}$ | $3$ | the span of $I$, $E_{23}$ and $E_{13}$ |

**The diagonal algebra is maximal commutative and self-normalising.** A matrix commuting with every diagonal matrix is diagonal, so the centraliser of the torus is the torus; its dimension is $3$.

**The dual-number algebra of order two has grown a third dimension.** At order two the algebra $\mathbb{C}[x]/(x^{2})$ was the non-split maximal commutative subalgebra. At order three there are two non-split shapes, one generated by a single nilpotent of index $3$ and one generated by two commuting nilpotents, the second of which is not generated by one element. So the phrase *polynomials in a single regular matrix* describes only the first.

**The span of $I$, $E_{23}$ and $E_{13}$ is commutative and $3$-dimensional.** The products $E_{23}E_{23}$, $E_{13}E_{23}$, $E_{23}E_{13}$ and $E_{13}E_{13}$ all vanish, so the span is closed under multiplication and commutative, and it is the regular representation of $\mathbb{C}[x,y]/(x,y)^{2}$.

**The centraliser of a regular element has dimension $3$.** For $A$ with distinct eigenvalues the centraliser is $\mathbb{C}[A]$, of dimension $3$, equal to its own maximal commutative subalgebra; for $A$ with a repeated eigenvalue and one Jordan block the centraliser is again $3$-dimensional; for $\operatorname{diag}(1,1,2)$ it is $5$-dimensional and for $E_{12}$ it is $5$-dimensional. The dimension is $n$ precisely for the regular elements, and the irregular locus is where it jumps.

## The Lie Algebra

**The bracket gives $\mathfrak{gl}_3(\mathbb{C})$, of dimension $9$.**

$$
\mathfrak{gl}_3(\mathbb{C})=\mathfrak{sl}_3(\mathbb{C})\oplus\mathbb{C}I,\qquad \dim\mathfrak{sl}_3=8 .
$$

**The split is a direct sum of Lie algebras.** $I$ is central, and $\mathfrak{sl}_3$ is simple: its only ideals are $0$ and itself, and $[\mathfrak{sl}_3,\mathfrak{sl}_3]=\mathfrak{sl}_3$. It is the simple algebra of type $A_2$, of rank $2$.

**The Killing form has rank $8$, with radical the centre.** On the nine matrix units the Gram matrix has rank $8$ and kernel spanned by $I$; equivalently $\kappa(I,\cdot)=0$ because $\operatorname{ad}_I=0$. The restriction to $\mathfrak{sl}_3$ is non-degenerate, which is Cartan's criterion, and the trace form $\operatorname{tr}(XY)$ separates the scalars that the Killing form cannot see.

**The Cartan subalgebra of $\mathfrak{sl}_3$ is the traceless diagonal algebra, of dimension $2$.** Its centraliser in $\mathfrak{gl}_3$ is the full diagonal algebra, of dimension $3$; the two differ by the centre.

**The Borel subalgebra is the upper-triangular algebra, of dimension $6$.**

$$
\mathfrak{b}=\left\{\begin{pmatrix}c_{1}&*&*\\ 0&c_{2}&*\\ 0&0&c_{3}\end{pmatrix}\right\},\qquad \dim\mathfrak{b}=6,\qquad
\mathfrak{n}_+=\left\{\begin{pmatrix}0&*&*\\ 0&0&*\\ 0&0&0\end{pmatrix}\right\},\qquad \dim\mathfrak{n}_+=3 .
$$

**The Borel is maximal solvable and its derived algebra is the nilradical.** $[\mathfrak{b},\mathfrak{b}]=\mathfrak{n}_+$ and $[\mathfrak{n}_+,\mathfrak{n}_+]=\mathbb{C}E_{13}$, so the derived series is $\mathfrak{b}\supset\mathfrak{n}_+\supset\mathbb{C}E_{13}\supset0$ and the algebra is solvable of derived length $3$; no larger subalgebra is solvable, because any element with a nonzero subdiagonal entry generates $\mathfrak{n}_-$ by bracketing.

**The dimension count is the first place where $n=3$ beats $n=2$.** At $n=2$ the derived series of $\mathfrak{b}$ has two steps; at $n=3$ it has three, and the strictly upper-triangular part is no longer abelian.

### The Root System of Type $A_2$

**The root vectors are the off-diagonal matrix units.** For a diagonal $H=\operatorname{diag}(c_{1},c_{2},c_{3})$,

$$
[H,E_{ij}]=(c_{i}-c_{j})E_{ij},
$$

so $E_{ij}$ spans the root space of the functional $\varepsilon_{i}-\varepsilon_{j}$, where $\varepsilon_{i}$ reads the $i$-th diagonal entry.

**The six roots are the six ordered pairs,**

$$
\pm(\varepsilon_{1}-\varepsilon_{2}),\qquad \pm(\varepsilon_{2}-\varepsilon_{3}),\qquad \pm(\varepsilon_{1}-\varepsilon_{3}),
$$

with simple roots $\alpha_{1}=\varepsilon_{1}-\varepsilon_{2}$ and $\alpha_{2}=\varepsilon_{2}-\varepsilon_{3}$, and the third positive root $\alpha_{1}+\alpha_{2}=\varepsilon_{1}-\varepsilon_{3}$.

**The Cartan matrix is the integer record of the angles,**

$$
\begin{pmatrix}2&-1\\ -1&2\end{pmatrix},\qquad \det=3 .
$$

**The determinant $3$ is not decoration.** The index of the root lattice in the weight lattice equals $|\det|$ of the Cartan matrix, so it is $3$; the same number is the order of the centre of $\mathrm{SL}_3(\mathbb{C})$, which is $\mu_{3}$, and the order of the fundamental group of the projective group. The three numbers agree because they compute the same lattice quotient.

**The roots form a regular hexagon.** In the plane of the traceless diagonal matrices the six roots have equal length $\sqrt{2}$ and the angles between consecutive roots are $60^{\circ}$; the computed angles are $0,60,120,180,240,300$ degrees.

**The root string through $\alpha_{1}+\alpha_{2}$ has length three.** The $\alpha_{1}$-string through $\alpha_{1}+\alpha_{2}$ is $\alpha_{2},\alpha_{1}+\alpha_{2},\alpha_{1}$, and $2\alpha_{1}+\alpha_{2}$ is not a root; this is the statement $\langle\alpha_{1}+\alpha_{2},\alpha_{1}^{\vee}\rangle=-1$, which is the off-diagonal entry of the Cartan matrix read at the highest root.

**The half-sum of the positive roots is the highest root,**

$$
\rho=\tfrac12\left(\alpha_{1}+\alpha_{2}+(\alpha_{1}+\alpha_{2})\right)=\alpha_{1}+\alpha_{2}=\varepsilon_{1}-\varepsilon_{3}.
$$

At rank one $\rho$ was $0$; here it is a root, which happens for $A_{2}$ and is one of the small coincidences of the low-rank cases.

### The Weight Spaces

**The adjoint representation has weight $0$ of multiplicity $2$ and each root of multiplicity $1$.**

$$
\mathfrak{sl}_3=\mathfrak{h}\oplus\bigoplus_{\alpha\in\Phi}\mathfrak{g}_{\alpha},\qquad 8=2+6 .
$$

The weight space of weight $0$ is the Cartan algebra, of dimension $2$, and each of the six remaining weight spaces is the line spanned by one matrix unit.

**The standard representation has three weights, each of multiplicity one.** On the column space $\mathbb{C}^{3}$ the diagonal Cartan acts by $\varepsilon_{1},\varepsilon_{2},\varepsilon_{3}$, with weight vectors $e_{1},e_{2},e_{3}$.

**The weight diagram is an equilateral triangle.** After projecting to the plane orthogonal to $(1,1,1)$ the three weights have equal length $2/\sqrt{6}$ and pairwise distance $\sqrt{2}$, which is the root length; the computed angles are $120^{\circ}$ apart. The sum of the three projected weights is $0$, because $\varepsilon_{1}+\varepsilon_{2}+\varepsilon_{3}=0$ on $\mathfrak{h}$.

**Inside $\mathfrak{gl}_3$ the triangle needs the trace line removed.** There $\varepsilon_{1}+\varepsilon_{2}+\varepsilon_{3}$ is the trace functional, which is not zero, so the three weights are affinely independent in a $3$-dimensional dual and only become the vertices of a triangle after quotienting by the trace direction. This is the one place where the $\mathfrak{gl}_3$ and $\mathfrak{sl}_3$ pictures differ, and it is why the root data are usually stated for $\mathfrak{sl}_3$.

**The other small representations obey the Weyl dimension formula,**

$$
\dim V_{a,b}=\frac{(a+1)(b+1)(a+b+2)}{2},\qquad \lambda=a\omega_{1}+b\omega_{2}.
$$

| $(a,b)$ | dimension | representation |
|---|---|---|
| $(0,0)$ | $1$ | the trivial module |
| $(1,0)$ | $3$ | the standard module $\mathbb{C}^{3}$ |
| $(0,1)$ | $3$ | its dual $\mathbb{C}^{3*}$ |
| $(2,0)$ | $6$ | $\operatorname{Sym}^{2}\mathbb{C}^{3}$ |
| $(0,2)$ | $6$ | $\operatorname{Sym}^{2}\mathbb{C}^{3*}$ |
| $(1,1)$ | $8$ | the adjoint module |
| $(3,0)$ | $10$ | $\operatorname{Sym}^{3}\mathbb{C}^{3}$ |
| $(2,1)$ | $15$ | the mixed symmetry type $(2,1)$ |

**The tensor square splits by the two symmetry types,**

$$
\mathbb{C}^{3}\otimes\mathbb{C}^{3}=\operatorname{Sym}^{2}\mathbb{C}^{3}\oplus\Lambda^{2}\mathbb{C}^{3},\qquad 9=6+3,
$$

with weights $2\varepsilon_{i}$ and $\varepsilon_{i}+\varepsilon_{j}$ on the symmetric part, and $\varepsilon_{j}+\varepsilon_{k}$ on the alternating part. On $\mathfrak{sl}_3$ the alternating weights read $-\varepsilon_{i}$, so $\Lambda^{2}\mathbb{C}^{3}\cong\mathbb{C}^{3*}$, and the traceless part of the tensor square gives the adjoint, $3\otimes3^{*}=8\oplus1$.

**The weights of the standard module are the fundamental weights up to a shift.** The projection of $\varepsilon_{1}$ is $\omega_{1}$, the projection of $\varepsilon_{2}$ is $\omega_{2}-\omega_{1}$ and the projection of $\varepsilon_{3}$ is $-\omega_{2}$; the three sum to $0$, as they must.

## The Classical Subalgebras Inside

**The orthogonal algebra is three-dimensional and is a copy of $\mathfrak{sl}_{2}$.** A skew matrix has trace zero, so $\mathfrak{so}_{3}\subset\mathfrak{sl}_{3}$; its dimension is $n(n-1)/2=3$, and the Killing form has rank $3$ on it, so it is simple of type $B_{1}=A_{1}$.

**The isomorphism is visible in the exterior square.** $\Lambda^{2}\mathbb{C}^{3}\cong(\mathbb{C}^{3})^{*}$ has dimension $3$, and the map $u\wedge v\mapsto uv^{\mathsf T}-vu^{\mathsf T}$ carries it isomorphically onto $\mathfrak{so}_{3}$. So the standard module and its dual are the two spin modules of $\mathfrak{so}_{3}$, and the coincidence is a statement about the order three, not about the family.

**No symplectic algebra exists at odd order.** An alternating form needs an even dimension, so there is no $\mathfrak{sp}_{3}$; of the two families only the orthogonal one appears, and it is $\mathfrak{so}_{3}\cong\mathfrak{sl}_{2}$.

## The Borel and the Parabolic Subalgebras

**The triangular decomposition is the root decomposition cut in two,**

$$
\mathfrak{gl}_3=\mathfrak{n}_-\oplus\mathfrak{h}\oplus\mathfrak{n}_+,\qquad 9=3+3+3,
$$

and the same identity holds in $\mathfrak{sl}_3$ with $\mathfrak{h}$ of dimension $2$ and the total $8$.

**A subalgebra containing $\mathfrak{b}$ is a sum of $\mathfrak{h}$, all positive root spaces, and a set of negative root spaces closed under addition.** The closed sets of negative roots are exactly the subsets of the simple roots that are added, so the subalgebras containing the Borel are indexed by subsets of $\{\alpha_{1},\alpha_{2}\}$. There are $2^{2}=4$ of them.

| subset added | blocks | subalgebra | dimension | flag variety | dimension |
|---|---|---|---|---|---|
| none | $(1,1,1)$ | the Borel $\mathfrak{b}$ | $6$ | complete flags | $3$ |
| $\alpha_{1}$ | $(2,1)$ | $\mathfrak{p}_{1}$ | $7$ | $\mathrm{Gr}(2,3)$ | $2$ |
| $\alpha_{2}$ | $(1,2)$ | $\mathfrak{p}_{2}$ | $7$ | $\mathrm{Gr}(1,3)$ | $2$ |
| both | $(3)$ | $\mathfrak{gl}_3$ | $9$ | a point | $0$ |

**The two maximal parabolics are the two block shapes,**

$$
\mathfrak{p}_{1}=\left\{\begin{pmatrix}*&*&*\\ *&*&*\\ 0&0&*\end{pmatrix}\right\},\qquad
\mathfrak{p}_{2}=\left\{\begin{pmatrix}*&*&*\\ 0&*&*\\ 0&*&*\end{pmatrix}\right\},
$$

of dimension $7$ each: a Levi factor of dimension $5$ and a nilradical of dimension $2$.

**The two are Lie-isomorphic but not conjugate.** The map $X\mapsto-X^{\mathsf T}$ is an automorphism of $\mathfrak{gl}_3$ that exchanges upper and lower triangular shapes, and after conjugation by the reversal matrix it carries $\mathfrak{p}_{1}$ to $\mathfrak{p}_{2}$. This is the outer automorphism of the Dynkin diagram of $A_{2}$, the one that swaps the two nodes; it is the only place in the ladder below $n=3$ where a diagram automorphism appears.

**The codimension of a parabolic is the dimension of its flag variety.** The values $3,2,2,0$ are $9-6$, $9-7$, $9-7$, $9-9$, and they match the dimensions in the last column of the table, which is the general statement $T(\mathrm{GL}_3/P)=\mathfrak{gl}_3/\mathfrak{p}$.

## The Flag Varieties

**A complete flag is a chain,**

$$
0\subset V_{1}\subset V_{2}\subset\mathbb{C}^{3},\qquad \dim V_{1}=1,\ \dim V_{2}=2,
$$

and the set of them is the complete flag variety $\mathcal{F}$.

**The Borel subgroup is the stabiliser of the coordinate flag,**

$$
\mathcal{F}=\mathrm{GL}_3(\mathbb{C})/B,\qquad \dim\mathcal{F}=9-6=3 .
$$

**The dimension $3$ is the number of positive roots.** Each positive root space is one tangent direction at the base point, because the tangent space of the quotient at the identity coset is $\mathfrak{gl}_3/\mathfrak{b}\cong\mathfrak{n}_{-}$, of dimension $3$; the negative root spaces are the three directions in which the flag moves.

**The two maximal parabolics give the two Grassmannians,**

$$
\mathrm{GL}_3/\mathfrak{p}_{1}=\mathrm{Gr}(2,3)\cong\mathbb{P}^{2},\qquad \mathrm{GL}_3/\mathfrak{p}_{2}=\mathrm{Gr}(1,3)=\mathbb{P}^{2},
$$

of dimension $2$ each, dual to each other. So the flag variety of order three is a $\mathbb{P}^{2}$-bundle over $\mathbb{P}^{2}$, and the fibre over a plane is the projective line of lines inside it; the dimension count $2+1=3$ is the same statement.

**The partial flag varieties of $\mathbb{C}^{3}$ are four in number,** matching the four parabolics: the point, the two projective planes, and the complete flag variety. At order two the list was the point and the projective line.

## The Weyl Group and the Schubert Cells

**The Weyl group is the symmetric group $S_{3}$, of order $6$.** It is generated by the two reflections $s_{1},s_{2}$ with $(s_{1}s_{2})^{3}=1$, which is the Coxeter presentation of the triangle group, and it acts on the plane of the root system.

**The Weyl group is not the full symmetry group of the hexagon.** The six roots form a hexagon, but $W$ permutes the three lines through opposite roots, and $-1$ is not in $W$: the acting group is the symmetry group of the triangle, of order $6$, which sits inside the symmetry group of the hexagon, of order $12$, as a subgroup of index $2$.

**The Weyl group is realised inside the group as the normaliser of the torus.** The matrices normalising the diagonal torus are exactly the monomial matrices, and

$$
N(T)/T\cong S_{3},
$$

with the permutation matrices as representatives. A permutation matrix has determinant equal to the sign of the permutation, so the alternating group $A_{3}$, of order $3$, is the part inside $\mathrm{SL}_3$.

**The Bruhat decomposition is a partition into six cells,**

$$
\mathrm{GL}_3(\mathbb{C})=\bigsqcup_{w\in S_{3}}B\,w\,B,
$$

and it is the matrix statement of Gaussian elimination: every invertible matrix is a product of an upper-triangular matrix, a permutation and another upper-triangular matrix, which is the $PLU$ factorisation with the diagonal absorbed.

**The same partition descends to the flag variety,**

$$
\mathcal{F}=\bigsqcup_{w\in S_{3}}X_{w},\qquad X_{w}\cong\mathbb{C}^{\ell(w)},
$$

where $\ell(w)$ is the number of inversions. The six cells have dimensions $0,1,1,2,2,3$, and the counts are the coefficients of

$$
[3]!_{q}=(1+q)(1+q+q^{2})=1+2q+2q^{2}+q^{3}.
$$

**The open cell is the big cell.** For $w=w_{0}$ the reversal, $X_{w_{0}}$ is the set of flags transverse to the coordinate flag, the set of $g$ with $\mathbb{C}^{k}\cap g\mathbb{C}^{k}=0$ for $k=1,2$; it is dense, of dimension $3$, and its complement is the union of the two Schubert divisors, the varieties attached to the two elements of length $2$.

## The Betti Numbers

**The cells give the Betti numbers directly.** The closures $\bar X_{w}$ are the Schubert varieties, the classes $[\bar X_{w}]$ form a basis of $H^{*}(\mathcal{F};\mathbb{Z})$, and the Betti numbers are $1,2,2,1$ in degrees $0,2,4,6$, with Euler characteristic $6=|W|$.

**The cohomology ring is the coinvariant algebra,**

$$
H^{*}(\mathcal{F};\mathbb{Z})\cong\mathbb{Z}[x_{1},x_{2},x_{3}]/(e_{1},e_{2},e_{3}),
$$

of rank $6$ over $\mathbb{Z}$, with $x_{i}$ of degree $2$. On the Grassmannian the corresponding statement is the Gaussian binomial

$$
[\textstyle 3\choose 2]_{q}=1+q+q^{2},
$$

so $\mathrm{Gr}(2,3)$ has three Schubert cells, of dimensions $0,1,2$, and Euler characteristic $3$.

## The Group

**The invertible elements form $\mathrm{GL}_3(\mathbb{C})$, of complex dimension $9$ and real dimension $18$.** It is connected, and the determinant is a surjection onto $\mathbb{C}^{\times}$ with kernel the special linear group, of dimension $8$.

### The Subgroups

**The special linear group is simply connected, and its centre is $\mu_{3}$.** With $\omega=e^{2\pi i/3}$ the centre is the three scalar matrices $\{I,\omega I,\omega^{2}I\}$, and the projective group is the quotient,

$$
\mathrm{PGL}_3(\mathbb{C})=\mathrm{SL}_3(\mathbb{C})/\mu_{3},
$$

of dimension $8$. So

$$
\pi_{1}(\mathrm{GL}_3)=\mathbb{Z},\qquad \pi_{1}(\mathrm{SL}_3)=0,\qquad \pi_{1}(\mathrm{PGL}_3)=\mathbb{Z}/3 .
$$

**The fundamental group of the projective group is the lattice quotient.** Its order $3$ is the index of the root lattice in the weight lattice, which is $\det$ of the Cartan matrix; the identity $|P/Q|=|Z(\mathrm{SL}_3)|$ holds at every order and is computed here by two different methods.

### The Polar Decomposition and the Compact Form

**Every invertible matrix is a unitary matrix times a positive Hermitian one.** $A=UP$ with $U^{*}U=I$ and $P=P^{*}>0$, uniquely, and $P=\sqrt{A^{*}A}$. So the group retracts onto its maximal compact subgroup,

$$
\mathrm{GL}_3(\mathbb{C})\simeq\mathrm{U}(3),\qquad \pi_{1}=\mathbb{Z},\quad \pi_{2}=0,\quad \pi_{3}=\mathbb{Z},
$$

and the manifold is $\mathrm{U}(3)\times\operatorname{Herm}^{>0}_{3}$, of real dimensions $9+9$.

**The compact form at the algebra level is the skew-Hermitian part.** $\mathfrak{gl}_3(\mathbb{C})=\mathfrak{u}(3)\oplus i\mathfrak{u}(3)$ over $\mathbb{R}$, and $\mathfrak{u}(3)$ has real dimension $n^{2}=9$; the traceless parts give the same split for $\mathfrak{sl}_3$ and $\mathfrak{su}(3)$.

### The Automorphisms and the Derivations

**The automorphism group of the algebra is the projective group.** Every automorphism of $M_3(\mathbb{C})$ is inner, by Skolem–Noether, and two inner automorphisms agree exactly when their matrices differ by a scalar.

**The derivations are the traceless matrices.** Every derivation is inner and $\operatorname{ad}_X$ depends only on the traceless part of $X$, so the space of derivations is $\mathfrak{sl}_3(\mathbb{C})$, of dimension $8$.

## The Finite Subgroups

**The clean classification stops at order two.** The finite subgroups of $\mathrm{SL}_2(\mathbb{C})$ are the five binary polyhedral families, by Klein, and the McKay correspondence reads them as the affine Dynkin diagrams. At order three there is no such list: the classification of the finite subgroups of $\mathrm{SL}_3(\mathbb{C})$ is not known in general, and the known results cover the subgroups containing no quasi-reflections.

**Every finite subgroup is conjugate into $\mathrm{U}(3)$.** Averaging the standard Hermitian form over the group gives an invariant positive-definite form, so a finite subgroup of $\mathrm{GL}_3(\mathbb{C})$ is conjugate to a subgroup of the compact group, and the finite subgroups are the finite groups of unitary matrices.

**Four families must be kept in view.**

| family | order | inside | reading |
|---|---|---|---|
| diagonal | $n^{2}$ | $\mathrm{SL}_3$ | matrices $\operatorname{diag}(a,b,c)$ with $abc=1$ and $a,b,c\in\mu_{n}$ |
| monomial | $27$ | $\mathrm{SL}_3$ | $\mu_{3}^{2}\rtimes C_{3}$, generated by $\operatorname{diag}(1,\omega,\omega^{2})$ and a $3$-cycle |
| permutation | $6$ | $\mathrm{GL}_3$, with $A_{3}\subset\mathrm{SL}_3$ | determinant equal to the sign |
| Valentiner | $1080$ | $\mathrm{SL}_3$ | the triple cover $3.A_{6}$ |

**The order $27$ group is not a product.** It is generated by the diagonal element $\operatorname{diag}(1,\omega,\omega^{2})$ and the $3$-cycle, it is nonabelian, and every element has determinant $1$; the computations confirm the order and the determinant.

**The diagonal family is the order-one family with two more copies.** At order one the finite subgroups were the cyclic groups $\mu_{n}$ inside $\mathbb{C}^{\times}$; here the diagonal torus is $(\mathbb{C}^{\times})^{3}$, and its finite subgroups of determinant one are the triples with product $1$, of order $n^{2}$.

**The McKay correspondence does not continue as an ADE list.** The finite subgroups of $\mathrm{SL}_3(\mathbb{C})$ are matched to three-dimensional quotient singularities, and the match is a classification of singularities, not the classification of a root system. So the table above is a list of examples and not a classification, and the article says so.

## The Involution Layer

**At odd order there is one real form and one class of complex-linear involution.**

| map | kind | fixed set | dimension |
|---|---|---|---|
| $A\mapsto A^{\mathsf T}$ | complex-linear anti-automorphism | $\operatorname{Sym}_3(\mathbb{C})$ | $6$ complex |
| $A\mapsto Q^{-1}A^{\mathsf T}Q$ | complex-linear anti-automorphism, conjugate to the transpose | the symmetry algebra of a quadratic form | $6$ complex |
| $A\mapsto\bar A$ | conjugate-linear automorphism | $M_3(\mathbb{R})$ | $9$ real |
| $A\mapsto A^{*}$ | conjugate-linear anti-automorphism | $\operatorname{Herm}_3$ | $9$ real |

**The transpose is the only class of complex-linear involutions at order three.** Every nondegenerate bilinear form on $\mathbb{C}^{3}$ is equivalent to a symmetric one, because an alternating form needs an even dimension, so every $A\mapsto Q^{-1}A^{\mathsf T}Q$ is conjugate to the transpose. At order two the alternating form existed and gave the symplectic involution as a second class; that class has no room at odd order, which is why the order-two table had five rows and this one has four.

**The only real form is $M_3(\mathbb{R})$.** A real form of $M_n(\mathbb{C})$ is $M_n(\mathbb{R})$ or $M_{n/2}(\mathbb{H})$ with $n$ even, because $M_k(\mathbb{H})\otimes_{\mathbb{R}}\mathbb{C}\cong M_{2k}(\mathbb{C})$ has order $2k$. At $n=3$ the odd order forbids the quaternion form, so $A\mapsto\bar A$ is the only conjugate-linear automorphism up to conjugacy and $M_3(\mathbb{R})$ is the only real form. At order two there were two real forms, $M_2(\mathbb{R})$ and $\mathbb{H}$.

**The map $A\mapsto A^{*}$ is not an algebra involution.** It is conjugate-linear and it reverses the product, $(AB)^{*}=B^{*}A^{*}$, so its fixed set is not a subalgebra: the Hermitian matrices are closed under addition and not under multiplication. Its fixed set is a real subspace of real dimension $9$, and it is the structure that makes $M_3(\mathbb{C})$ a $C^{*}$-algebra.

## The Strongest Objection

**The objection is that the article attributes to $M_3(\mathbb{C})$ structures that live elsewhere: the roots are functionals on a Cartan algebra, the flag variety is a quotient of the group, and the Weyl group is a group of permutations that the algebra does not determine.**

**The first answer is that the choice of Cartan is a representative, not data.** A Cartan subalgebra is unique up to conjugacy, every two are carried into each other by an inner automorphism, and the root system computed from one is carried to the root system computed from the other. So the six roots, the Cartan matrix and the Weyl group are invariants of the algebra, computed in a representative; the representative is the same representative as the one that writes a matrix as a triangle plus off-diagonal entries.

**The second answer is that the parabolic subalgebras are subspaces of the algebra.** A parabolic is a Lie subalgebra of $M_3(\mathbb{C})$, of dimension $6$ or $7$, and the statement *the parabolic is the stabiliser of a flag* is a statement about that subspace, not about an object outside the algebra. The flag variety is the quotient, and its dimension is the codimension of the subspace.

**The third answer is that the Weyl group is realised inside the group.** The normaliser of the torus is the monomial group, and $N(T)/T\cong S_{3}$ with the permutation matrices as representatives. So the Weyl group is not an abstract addition: it is a subgroup of $\mathrm{GL}_3(\mathbb{C})$ modulo the torus.

**The fourth answer is that the layer count is not arbitrary.** The nine dimensions, the eight of the traceless part, the six of the Borel, the five of the rank-one cone, the three of the nilradical and of the flag variety, the two of the Cartan algebra, the one of the centre are all computed from the same product, and the identities that relate them — $9=3+3+3$, $8=2+6$, $6=3+3$, $3=1+2$ — are the triangular decomposition, the root decomposition, the Borel split and the exponent partition.

## Summary

$M_3(\mathbb{C})$ has complex dimension $9$ and real dimension $18$. Its centre is the scalar line, its only two-sided ideals are $0$ and the algebra, and its socle is the whole algebra.

Its left ideals form four levels, of dimensions $0,3,6,9$, with a projective plane of minimal left ideals at level $3$ and the dual projective plane at level $6$; the right ideals are the transpose of these. The maximal commutative subalgebras have dimension $3$, the Schur bound $\lfloor 9/4\rfloor+1$.

Its Lie algebra is $\mathfrak{sl}_3\oplus\mathbb{C}I$, with $\mathfrak{sl}_3$ simple of type $A_2$ and rank $2$; the Cartan algebra has dimension $2$, the Borel $6$, the nilradical $3$, and there are six roots forming a hexagon, three of them positive. The Cartan matrix is $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ with determinant $3$, which is also the order of the centre of $\mathrm{SL}_3$ and the index of the root lattice in the weight lattice.

The group is $\mathrm{GL}_3(\mathbb{C})$, with torus of dimension $3$, Borel subgroup of dimension $6$, special linear group of dimension $8$ and projective group of dimension $8$ with fundamental group $\mathbb{Z}/3$. There are four parabolic subalgebras, of dimensions $6,7,7,9$, and four partial flag varieties, of dimensions $3,2,2,0$; the complete flag variety has six Schubert cells of dimensions $0,1,1,2,2,3$, Betti numbers $1,2,2,1$ and cohomology ring the coinvariant algebra of $S_{3}$.

The finite subgroups are not classified; the diagonal, monomial and permutation families and the Valentiner group of order $1080$ are the examples to keep in view.

## Summary of Notation

| symbol | meaning |
|---|---|
| $E_{ij}$ | the matrix unit with a $1$ in position $(i,j)$ |
| $I$ | the identity matrix |
| $L_U$ | the left ideal $\{A:U\subseteq\ker A\}$ |
| $R_W$ | the right ideal $\{A:\operatorname{im}A\subseteq W\}$ |
| $\mathfrak{h}$ | the diagonal Cartan subalgebra, of dimension $3$ in $\mathfrak{gl}_3$ |
| $\mathfrak{n}_{\pm}$ | the strictly upper and lower triangular nilpotent algebras |
| $\mathfrak{b}$ | the upper-triangular Borel subalgebra |
| $\mathfrak{p}_{1},\mathfrak{p}_{2}$ | the two maximal parabolics, of block types $(2,1)$ and $(1,2)$ |
| $T$ | the maximal torus of invertible diagonal matrices |
| $B$ | the Borel subgroup of invertible upper-triangular matrices |
| $\varepsilon_{i}$ | the functional reading the $i$-th diagonal entry |
| $\alpha_{1},\alpha_{2}$ | the simple roots $\varepsilon_{1}-\varepsilon_{2}$ and $\varepsilon_{2}-\varepsilon_{3}$ |
| $\omega_{1},\omega_{2}$ | the fundamental weights |
| $\rho$ | the half-sum of the positive roots, equal here to $\alpha_{1}+\alpha_{2}$ |
| $\ell(w)$ | the number of inversions of the permutation $w$ |

## Further Reading

- [The Structures of $M_1(\mathbb{C})$](structure-m1c.html), for the base case, where the layers collapse to two subspaces.
- [The Structures of $M_2(\mathbb{C})$](structure-m2c.html), for the first non-commutative order, where a zero row is a right ideal.
- [The Structures of $M_4(\mathbb{C})$](structure-m4c.html), for $A_3=D_3$, the two real forms and the Klein quadric.
- [The Structures of general order, $M_n(\mathbb{C})$](structure-mnc-structures.html), for the uniform statement in $n$, of which the rungs above are the cases $n=1,\dots,4$.
- [The Matrix Algebra $M_3(\mathbb{C})$](../../articles_maths/the-matrix-algebra-m3c.html), for the product, the trace, the determinant and the rank at order three.
- [The Modules and the Minimal Left Ideals of $M_3(\mathbb{C})$](../../articles_maths/the-modules-and-the-minimal-left-ideals-of-m3c.html), for the column ideals and the module structure.
- [The Adjoint Action, the Orbits and the Flag Variety of $M_3(\mathbb{C})$](../../articles_maths/the-adjoint-action-the-orbits-and-the-flag-variety-of-m3c.html), for the orbits and the quotient.
- [The Peirce Decomposition of $M_3(\mathbb{C})$](../../articles_maths/the-peirce-decomposition-of-m3c.html), for the corner split by an idempotent of rank $1$ or $2$.
- [The Rank-Two Split of $M_3(\mathbb{C})$](../../articles_maths/the-rank-two-split-of-m3c.html), for the block decomposition attached to a rank-two projection.
- [The Triangular Decomposition $h\oplus n_+\oplus n_-$ of $M_2(\mathbb{C})$](../../articles_maths/the-triangular-decomposition-h-n-plus-n-minus-of-m2c.html), for the same split one order down.
- [The Killing Form of $\mathfrak{sl}_2$ and Its Three Inertias](../../articles_maths/the-killing-form-of-sl-2-and-its-three-inertias.html), for the form that becomes non-degenerate on the simple part here.
- [Root Systems and Classification](../../articles_maths/root-systems-and-classification.html), for the general theory of $A_{2}$ and the Cartan matrices.
- [Flag Manifolds](../../articles_maths/flag-manifolds.html), for the flag varieties, the Schubert cells and the Bruhat decomposition.
- [Simple and Semisimple Modules](../../articles_maths/simple-and-semisimple-modules.html), for the socle and the semisimplicity of the regular module.
- [The Exponential and the Lie Group of $M_3(\mathbb{C})$](../../articles_maths/the-exponential-and-the-lie-group-of-m3c.html), for the exponential map at order three.
- [Roots of Unity and the Lagrange Idempotents of $M_3(\mathbb{C})$](../../articles_maths/roots-of-unity-and-the-lagrange-idempotents-of-m3c.html), for the roots of unity inside the algebra.
- [The Topology of $M_3(\mathbb{C})$](../../articles_maths/the-topology-of-m3c.html), for the homotopy and the strata.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory* (Springer, 1972), for the root system $A_{2}$, the parabolic subalgebras and the Weyl group.
- Richard S. Pierce, *Associative Algebras* (Springer, 1982), for simple algebras, the socle and the Peirce decomposition.
- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for the weight diagrams of $A_{2}$ and the Weyl dimension formula.
