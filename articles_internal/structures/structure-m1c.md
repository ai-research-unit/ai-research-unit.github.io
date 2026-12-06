# __The Structures of $M_1(\mathbb{C})$__

## Introduction

**$M_1(\mathbb{C})$ is $\mathbb{C}$ itself, and at order one the layers of structure collapse to their smallest possible values: one dimension for the algebra, zero for the traceless part, two levels in the lattice of subspaces, and a group whose subgroup lattice is not small at all.**

**The algebra layer collapses at every point.** The commutator vanishes identically, so there are no roots; the only idempotents are $0$ and $1$, so there is no frame, no Peirce decomposition and no nilpotent; the only ideals are the two trivial ones, so a left ideal and a right ideal coincide and the distinction that matters at order two does not exist.

**The group layer does not collapse.** The group is $\mathbb{C}^{\times}$, and $\mathbb{C}^{\times}$ contains the circle, the positive ray, the torsion group $\mathbb{Q}/\mathbb{Z}$ and a continuum of dense subgroups. The asymmetry is the point: the Lie algebra $\mathfrak{gl}_1(\mathbb{C})$ has two subspaces, and the group $\mathrm{GL}_1(\mathbb{C})$ has a rich lattice of subgroups.

**The article is the base case of the ladder, in the format of *The Structures of $M_2(\mathbb{C})$*.** Every formula of the general order is evaluated at $n=1$, and every degenerate value is named.

## The Inventory

The table lists the layers with their values at $n=1$ and at $n=2$. Dimensions are complex unless the row says otherwise.

| layer | at $n=1$ | dimension | at $n=2$ |
|---|---|---|---|
| associative algebra | $\mathbb{C}$ | $1$ | $4$ |
| centre | $\mathbb{C}$ | $1$ | $1$ |
| two-sided ideals | $0$ and $\mathbb{C}$ | — | two |
| left ideals | $0$ and $\mathbb{C}$ | $0,1$ | $0,2,4$ |
| right ideals | $0$ and $\mathbb{C}$ | $0,1$ | $0,2,4$ |
| socle | $\mathbb{C}$ | $1$ | $4$ |
| maximal commutative subalgebras | $\mathbb{C}$ | $1$ | $2$ |
| Lie algebra | $\mathfrak{gl}_1(\mathbb{C})$ | $1$ | $4$ |
| simple part $\mathfrak{sl}_n$ | $0$ | $0$ | $3$ |
| Cartan subalgebra | $\mathfrak{gl}_1(\mathbb{C})$ | $1$ | $2$ |
| Borel subalgebra | $\mathfrak{gl}_1(\mathbb{C})$ | $1$ | $3$ |
| group | $\mathbb{C}^{\times}$ | $1$ | $4$ |
| maximal torus | $\mathbb{C}^{\times}$ | $1$ | $2$ |
| Borel subgroup | $\mathbb{C}^{\times}$ | $1$ | $3$ |
| special linear group | $\{1\}$ | $0$ | $3$ |
| projective group | $\{1\}$ | $0$ | $3$ |
| regular module | $\mathbb{C}$ | $1$ | $4$ |
| positive roots | none | $0$ | $1$ |
| parabolic subalgebras | $1$ | — | $2$ |
| complete flag variety | a point | $0$ | $1$ |
| Weyl group | $1$ | — | $2$ |
| $\mathfrak{so}_n$ | $0$ | $0$ | $1$ |
| $\mathfrak{sp}_n$ | none | — | $3$ |
| Betti numbers | $1$ | — | $1,1$ |

**The seven general formulas give the degenerate value at every line.** The dimension of the algebra is $n^{2}=1$; the traceless part is $n^{2}-1=0$; the Borel has $n(n+1)/2=1$; the number of positive roots is $n(n-1)/2=0$; the maximal torus and the maximal commutative subalgebra have dimension $n=1$; the lattice of left ideals has $n+1=2$ levels; the minimal left ideal has dimension $n=1$. All seven pass the test at $n=1$, and the socle formula $n^{2}$ passes too, which is the plainest form of the identity $\operatorname{soc}(M_n)=M_n$.

## The Associative Algebra

**The algebra is the field $\mathbb{C}$.** A $1\times1$ matrix is one complex number, the product is the product of numbers, and the map that reads the single entry is an isomorphism of $\mathbb{C}$-algebras. The dimension is $1$ over $\mathbb{C}$ and $2$ over $\mathbb{R}$.

**The matrix unit is the unit.** There is one matrix unit $E_{11}$, it equals $I$, and the product rule $E_{ij}E_{kl}=\delta_{jk}E_{il}$ reads $E_{11}E_{11}=E_{11}$. There is no off-diagonal unit, so the corner machinery of order two has no input.

**The algebra is a field, so the rank takes two values.**

| rank | set | complex dimension | equation |
|---|---|---|---|
| $0$ | $\{0\}$ | $0$ | $A=0$ |
| $1$ | $\mathbb{C}^{\times}$ | $1$ | $\det A\neq0$ |

**The trace, the determinant and the identity coincide,**

$$
\operatorname{tr}A=\det A=A,\qquad \chi_A(\lambda)=\lambda-A .
$$

**The equality is forced by the size.** For a $1\times1$ matrix the sum of the diagonal entries and the product of the eigenvalues are the same number, because there is one entry and one eigenvalue.

**There are no zero divisors and no nilpotents.** $AB=0$ forces $A=0$ or $B=0$, and $A^{2}=0$ forces $A=0$. So the two failure modes that make order two interesting are both absent.

**The idempotents are $0$ and $1$.** From $A^{2}=A$ one gets $A(A-1)=0$, and the absence of zero divisors gives $A=0$ or $A=1$. So there is no nontrivial idempotent, no Peirce decomposition, no frame, and no representative: the three data of *The Frame, the Simple Nilpotent and the representative of $M_2(\mathbb{C})$* have no analogue at order one.

**The algebra is the unique division algebra over $\mathbb{C}$.** A finite-dimensional division algebra $D$ over an algebraically closed field $k$ equals $k$: an element $a\notin k$ generates a finite extension $k(a)$, which is $k$ because $k$ is algebraically closed, a contradiction. So $M_n(\mathbb{C})$ is a division algebra exactly at $n=1$, and the Brauer group of $\mathbb{C}$ is trivial.

### The Centre

**The centre is the whole algebra.** Every element commutes with every element, because multiplication is commutative, so $Z(M_1(\mathbb{C}))=\mathbb{C}$, of dimension $1$. The centrality is exact and vacuous at once: the algebra is central simple of degree $1$, and the dimension over the centre is $1=1^{2}$.

## The Ideals

### The Two-Sided Ideals

**Every subspace is an ideal, and there are two of them.**

**Proof.** The subspaces of a one-dimensional space are $0$ and the space. Both are stable under multiplication by any element, so both are left ideals, right ideals and two-sided ideals.

**The collapse is the structural fact of order one.** At order two the left ideals are the sets killing a subspace and the right ideals are the sets with image in a subspace, and the two lists differ. At order one the two definitions coincide, because a linear map $\mathbb{C}\to\mathbb{C}$ either is zero or is injective and surjective. So the correction that governs order two has no content here, and the transpose, which exchanges the two families at order two, is the identity.

### The Socle

**The algebra is simple and the socle is the whole algebra.** There is no proper quotient except the zero ring, and the algebra as a left module over itself is simple, so the socle is $\mathbb{C}$ and the general formula $n^{2}$ gives $1$. The union of the minimal left ideals is the whole algebra too, because there is one minimal left ideal, and at order one the union and the sum coincide.

**The regular module is simple of length $1$.** The algebra is a one-dimensional module over itself, with endomorphism ring $\mathbb{C}$. So $M_1(\mathbb{C})$ is a single copy of the simple module, against the two copies of order two.

## The Maximal Commutative Subalgebras

**The only maximal commutative subalgebra is the algebra.** Every subalgebra is commutative, and the only subalgebras are $0$ and $\mathbb{C}$, so the maximal one is $\mathbb{C}$ itself, of dimension $1=n$.

**The bound of order two holds in the degenerate form.** At order two a commutative subalgebra has dimension at most $2$, and the bound is attained by the diagonal algebra. At order one the bound is $n=1$ and it is attained by the algebra.

**Maximal commutative and Cartan coincide here.** At order two the dual-number algebra is maximal commutative and not a Cartan subalgebra, because its normaliser is the Borel and is larger than itself. At order one there is nothing larger than the algebra, so the whole algebra is self-normalising, abelian, and Cartan.

### Over $\mathbb{R}$ the Answer Changes

**As an $\mathbb{R}$-algebra, $\mathbb{C}$ has proper subalgebras.** $\mathbb{R}$ itself is a subalgebra of real dimension $1$ inside the real dimension $2$, and it is not an ideal. So the statement *the only subalgebras are $0$ and the algebra* is a statement about $\mathbb{C}$-subalgebras, and it must say so.

**The subrings are richer still.** $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, the algebraic numbers and the algebraic integers are subrings of $\mathbb{C}$, and none of them is a $\mathbb{C}$-subalgebra. The distinction is the one that separates a subalgebra from a subring.

## The Lie Algebra

**The bracket vanishes and the Lie algebra is abelian.**

$$
[a,b]=ab-ba=0\qquad\text{for all }a,b\in\mathbb{C}.
$$

**So every subspace is a Lie subalgebra, and there are two.** A subspace of an abelian Lie algebra is automatically closed under the bracket, so the Lie subalgebras are $0$ and $\mathfrak{gl}_1(\mathbb{C})$. The word *abelian* is not a description of a large family here: it is a description of a one-dimensional algebra whose only subspaces are the two trivial ones.

**The simple part is zero.** $\mathfrak{sl}_1(\mathbb{C})$ is the set of elements of trace zero, and the only such element is $0$. So the split of order two, $\mathfrak{gl}_2=\mathfrak{sl}_2\oplus\mathbb{C}I$, degenerates to $\mathfrak{gl}_1=\mathbb{C}I$, with no simple summand.

**The Killing form vanishes identically.** The adjoint map $\operatorname{ad}_a$ is the zero endomorphism of a one-dimensional space, so $\kappa(a,b)=\operatorname{tr}(\operatorname{ad}_a\operatorname{ad}_b)=0$ for all $a,b$. The form is degenerate, its radical is the whole algebra, and the algebra is not semisimple. It is reductive, but only because its centre is everything.

**The trace form takes over, and it is non-degenerate.** $\langle a,b\rangle=\operatorname{tr}(ab)=ab$, so $\langle a,b\rangle=0$ for all $b$ forces $a=0$. The trace form separates the elements where the Killing form does not, which is the same division of labour as at order two.

**The Cartan subalgebra, the Borel subalgebra and the algebra are the same object.** The algebra is abelian, hence nilpotent, hence solvable, hence its own Cartan subalgebra and its own Borel subalgebra. Their common dimension is $1$, which is $n(n+1)/2=1$ for the Borel and $n=1$ for the Cartan.

**There are no roots.** A root is an eigenvalue of $\operatorname{ad}_H$ on the complement of the Cartan algebra, and the complement is zero. The root system of $\mathfrak{gl}_1$ is empty, the Weyl group is trivial, and the count $n(n-1)/2=0$ is the count of positive roots at rank zero.

### The Weight Spaces

**The adjoint module has one weight, and it is the zero functional.** The adjoint representation of an abelian algebra is trivial, so $\mathfrak{gl}_1(\mathbb{C})$ is a one-dimensional module with weight $0$ of multiplicity $1$. The general counts read $n-1=0$ for the Cartan multiplicity and $n(n-1)=0$ for the roots, and both are right.

**The standard module has one weight.** The module $\mathbb{C}^{1}$ has the single weight $\varepsilon_{1}$, of multiplicity one, so the $n$ weights of the general case are the vertices of a $0$-simplex, which is one point.

**The Weyl vector is zero and the dimension formula is constant.** The half-sum of the positive roots is $0$, because there are no positive roots, and every irreducible module of $\mathfrak{gl}_1(\mathbb{C})$ is one-dimensional. The exterior powers are $\Lambda^{0}\mathbb{C}=\mathbb{C}$ and $\Lambda^{1}\mathbb{C}=\mathbb{C}$, two labels for one line.

## The Classical Subalgebras Inside

**The orthogonal family is zero and the symplectic family is absent.** A $1\times1$ matrix satisfies $A^{\mathsf T}=-A$ only when $A=0$, so $\mathfrak{so}_{1}=0$. There is no non-degenerate alternating form on a one-dimensional space, so there is no $\mathfrak{sp}_{1}$.

**The unitary family is the imaginary line.** The skew-Hermitian $1\times1$ matrices are $i\mathbb{R}$, so $\mathfrak{u}(1)=i\mathbb{R}$ and $\mathfrak{su}(1)=0$. Over $\mathbb{C}$ that line complexifies to the whole algebra, so no proper complex classical subalgebra survives at order one.

**The coincidences of higher order have no seed here.** The isomorphisms $\mathfrak{so}_{3}\cong\mathfrak{sl}_{2}$, $\mathfrak{sp}_{2}\cong\mathfrak{sl}_{2}$ and $\mathfrak{so}_{4}\cong\mathfrak{sl}_{2}\oplus\mathfrak{sl}_{2}$ all need a bracket that does not vanish; at order one the only isomorphism left is $0\cong0$.

## The Borel and the Parabolic Subalgebras

**There is one parabolic, and it is the algebra.** The only composition of $1$ is $(1)$, so $2^{n-1}=1$ parabolic, of dimension $\sum_{i\le j}b_{i}b_{j}=1$. The Borel subalgebra is the algebra itself, of dimension $n(n+1)/2=1$.

**The nilradical is zero.** The strictly upper-triangular algebra has dimension $n(n-1)/2=0$, its derived series reaches $0$ at the first step, and the algebra is abelian.

**The quotient by the parabolic is a point.** Since the parabolic is the algebra, its flag variety is a single point, of dimension $0$, which is the smallest value of $n(n-1)/2$.

## The Flag Varieties

**The complete flag is a point.** A flag in $\mathbb{C}^{1}$ is $0\subset\mathbb{C}$, with no intermediate subspace, so the complete flag variety is one point, of dimension $n(n-1)/2=0$.

**The Grassmannian is one point.** $\mathrm{Gr}(1,1)$ is the set of lines in a line, which is a single point, and it is $\mathbb{P}^{0}$; the Plücker embedding sends it to $\mathbb{P}(\Lambda^{1}\mathbb{C})=\mathbb{P}^{0}$.

**The bundle picture is correct and degenerate.** At order two the flag variety is a $\mathbb{P}^{0}$-bundle over $\mathbb{P}^{1}$, the fibre being the unique complement of a line in the plane; here the base and the fibre have both collapsed to points.

## The Weyl Group and the Schubert Cells

**The Weyl group is trivial and there is one cell.** $S_{1}$ has one element, of length $0$, so the Bruhat decomposition is $\mathrm{GL}_1(\mathbb{C})=B\,B$ and the flag variety has one cell, open and closed at once.

**The Mahonian numbers are $1$.** The $q$-factorial $\prod_{j=1}^{1}(1+q+\cdots+q^{j-1})=1$, its coefficients sum to $1!=1$, and the maximum length is $\binom{1}{2}=0$.

**There is no Schubert divisor.** A divisor would be a cell of codimension one, and the available codimension is $0$, so no proper Schubert variety exists.

## The Betti Numbers

**The cohomology is $\mathbb{Z}$ in degree zero.** The flag variety is a point, so $b_{0}=1$, every other Betti number vanishes, the Euler characteristic is $1=1!$, and the Poincaré polynomial is $P(t)=1$.

**The coinvariant algebra is $\mathbb{Z}$.** The quotient $\mathbb{Z}[x_{1}]/(e_{1})=\mathbb{Z}[x]/(x)$ has rank $1$, and the rank is the product of the degrees of the invariant ring of $S_{1}$, which is the single degree $1$.

**Poincaré duality reads $b_{0}=b_{\text{top}}$.** Both are $1$ here; at every order the pairing matches the cell of $w$ with the cell of $ww_{0}$, and at order one that pairing is the identity on the single cell.

## The Group

**The invertible elements are the nonzero complex numbers.**

$$
\mathrm{GL}_1(\mathbb{C})=\{z\in\mathbb{C}:z\neq0\}=\mathbb{C}^{\times},
$$

of complex dimension $1$ and real dimension $2$. The complement of the group in the algebra is the single point $0$, so the group is open and dense in the algebra.

**The determinant sequence is exact and short.**

$$
1\longrightarrow \mathrm{SL}_1(\mathbb{C})=\{1\}\longrightarrow \mathbb{C}^{\times}\xrightarrow{\ \det\ }\mathbb{C}^{\times}\longrightarrow 1,
$$

where the determinant is the identity map. So $\mathrm{SL}_1(\mathbb{C})$ is the trivial group and $\mathrm{PGL}_1(\mathbb{C})=\mathbb{C}^{\times}/\mathbb{C}^{\times}=\{1\}$.

### The Subgroups

**The group layer is where order one is not small, and the subgroups deserve their own subsection.**

| subgroup | definition | real dimension | reading |
|---|---|---|---|
| $S^{1}=\mathrm{U}(1)$ | $\lvert z\rvert=1$ | $1$ | compact factor, rotations |
| $\mathbb{R}_{>0}$ | $z>0$ real | $1$ | non-compact factor, scalings |
| $\mathbb{R}^{\times}$ | $z$ real, $z\neq0$ | $1$ | $\{\pm1\}\times\mathbb{R}_{>0}$ |
| $\mu_n$ | $z^{n}=1$ | $0$ | finite cyclic of order $n$ |
| $\mu_\infty$ | every root of unity | $0$ | torsion group $\mathbb{Q}/\mathbb{Z}$, dense in $S^{1}$ |
| $\lambda^{\mathbb{Z}}$ | $\exp(\lambda k)$, $k\in\mathbb{Z}$ | $0$ | discrete spiral; inside $S^{1}$, and dense there, when $\lambda=2\pi i\alpha$ with $\alpha$ irrational |

**The circle is the maximal compact subgroup.** It is closed, compact, connected, of real dimension $1$, and it is the fixed set of the anti-holomorphic involution $z\mapsto 1/\bar z$. Its Lie algebra is $i\mathbb{R}$, the purely imaginary line, which is the compact real form of $\mathfrak{gl}_1(\mathbb{C})$.

**The positive ray is the non-compact factor.** It is closed, not compact, isomorphic to $(\mathbb{R},+)$ through the logarithm, and it is the exponential of the real line $\mathbb{R}\subset\mathbb{C}$.

**Every finite subgroup is cyclic.** A finite subgroup $G\subset\mathbb{C}^{\times}$ of order $N$ satisfies $g^{N}=1$ for every $g\in G$, by Lagrange, so $G$ lies in the set of roots of $z^{N}=1$. That set has exactly $N$ elements, and $G$ already has $N$, so $G$ is the full set of $N$-th roots of unity. This is the general fact that a finite subgroup of the multiplicative group of a field is cyclic.

**The torsion subgroup is $\mathbb{Q}/\mathbb{Z}$ and it is dense in the circle.** The union of the $\mu_n$ is the set of roots of unity, it is a torsion group, and it is isomorphic to $\mathbb{Q}/\mathbb{Z}$ through $k/n\mapsto e^{2\pi ik/n}$. Its closure is all of $S^{1}$, because every arc contains a root of unity of sufficiently high order.

**Dense subgroups exist beyond the torsion.** For an irrational $\alpha$ the group $\{e^{2\pi i\alpha k}:k\in\mathbb{Z}\}$ is infinite cyclic and dense in $S^{1}$, because the multiples of $\alpha$ are equidistributed modulo $1$. For a complex $\lambda$ with a nonzero real part the image $\exp(\lambda\mathbb{Z})$ leaves the circle and is a discrete spiral whose moduli grow or decay geometrically, so that group is discrete and closed in $\mathbb{C}^{\times}$.

**The lattice of subgroups of $\mathbb{C}^{\times}$ is large and is not classified.** It contains copies of $\mathbb{Q}$, of $\mathbb{Z}^{r}$ for every finite $r$, and of divisible groups of every countable rank inside $S^{1}$. This abundance is the reason the group layer cannot be inferred from the Lie algebra layer: $\mathfrak{gl}_1(\mathbb{C})$ is one line, and its exponentials generate all of it.

### The Character Group

**$\mathrm{GL}_1(\mathbb{C})$ is the multiplicative group $\mathbb{G}_m$, and its character group is $\mathbb{Z}$.**

$$
\mathbb{G}_m=\operatorname{Spec}\mathbb{C}[t,t^{-1}],\qquad X^{\bullet}(\mathbb{G}_m)=\mathbb{Z},\qquad z\mapsto z^{k}\ (k\in\mathbb{Z}).
$$

The coordinate ring is $\mathbb{C}[t,t^{-1}]$, the characters are the monomials, and the character group is free of rank $1$.

**This is the atom of the root datum of order two.** The maximal torus of $\mathrm{GL}_2(\mathbb{C})$ is $\mathbb{G}_m\times\mathbb{G}_m$, its character group is $\mathbb{Z}^{2}$, and the two roots are the characters $\pm(\varepsilon_1-\varepsilon_2)$ with $\varepsilon_k$ the projection onto the $k$-th factor. So the root of order two is built from two copies of the order-one object and one subtraction.

**The ladder is consistent at both ends.** At $n=1$ the dimension of the torus is $1$ and the character group has rank $1$; at $n=2$ the dimension is $2$ and the rank is $2$. The root system is empty at $n=1$ and $A_1$ at $n=2$, which is $n(n-1)/2=0$ and $1$.

### The Exponential

**The exponential is a surjection with kernel $2\pi i\mathbb{Z}$,**

$$
\exp:\mathbb{C}\longrightarrow\mathbb{C}^{\times},\qquad \ker\exp=2\pi i\mathbb{Z},
$$

and it is the universal covering map. So

$$
\mathbb{C}^{\times}\cong\mathbb{C}/2\pi i\mathbb{Z},
$$

as complex Lie groups. The map is surjective and never zero, which is the one-dimensional face of the statement that $\exp$ is surjective onto $\mathrm{GL}_n(\mathbb{C})$.

### The Polar Decomposition and the Compact Form

**Every nonzero complex number is a positive modulus times a unit phase,**

$$
z=\varrho\,e^{i\theta},\qquad \varrho=\lvert z\rvert>0,\quad \theta\in\mathbb{R}/2\pi\mathbb{Z},
$$

and the pair $(r,\theta)$ is unique. So

$$
\mathbb{C}^{\times}\cong\mathbb{R}_{>0}\times S^{1},
$$

as real Lie groups: a factor $\mathbb{R}_{>0}$, diffeomorphic to $\mathbb{R}$ through the logarithm, and a factor $S^{1}$. This is the Cartan decomposition of $\mathrm{GL}_1(\mathbb{C})$, with $S^{1}=\mathrm{U}(1)$ the maximal compact subgroup.

**The homotopy type is the circle's.** $\mathbb{C}^{\times}$ retracts onto $S^{1}$, so $\pi_1(\mathbb{C}^{\times})=\mathbb{Z}$, $\pi_0$ is trivial, and the higher homotopy groups vanish. The group is connected and not simply connected, and its universal cover is $\mathbb{C}$.

### The Automorphisms and the Derivations

**The triviality of the projective group is the triviality of the automorphism group.** Every automorphism of $\mathbb{C}$ as a $\mathbb{C}$-algebra is the identity, because it is $\mathbb{C}$-linear and fixes $1$; and every derivation is zero, because $\mathbb{C}$ over $\mathbb{C}$ is algebraic of degree one. So $\operatorname{Aut}(M_1(\mathbb{C}))=1$ and $\operatorname{Der}(M_1(\mathbb{C}))=0$, against $\mathrm{PGL}_2$ of dimension $3$ and $\mathfrak{sl}_2$ of dimension $3$ at order two.

**Three automorphisms must be kept apart.** The identity is the only $\mathbb{C}$-algebra automorphism. The conjugation $z\mapsto\bar z$ is a continuous field automorphism and not $\mathbb{C}$-linear. And the field $\mathbb{C}$ has further automorphisms, constructed from a transcendence basis, which are not continuous; none of them is a $\mathbb{C}$-algebra map.

## The Finite Subgroups

**At order one the five families of the binary polyhedral classification collapse to one.**

**The finite subgroups of $\mathrm{SL}_1(\mathbb{C})=\{1\}$ are only the trivial group.** So the cyclic, binary dihedral, binary tetrahedral, binary octahedral and binary icosahedral families, of orders $n$, $4n$, $24$, $48$ and $120$ at order two, have the single member $\{1\}$ here.

**The finite subgroups of $\mathrm{GL}_1(\mathbb{C})$ are the cyclic groups $\mu_n$.** They are all abelian, all contained in the circle, and all normal. There is no nonabelian finite subgroup at order one, because the group itself is abelian.

**The Klein and McKay classification has no content at order one.** The five groups act on $\mathbb{C}^{2}$ through their two-dimensional representations, and a one-dimensional carrier supports only the cyclic actions. So the table of *The Structures of $M_2(\mathbb{C})$* has one row here, and the Dynkin diagrams behind it degenerate to $\tilde A_{n-1}$ alone.

## The Involution Layer

**The five involutions of order two collapse to two classes.**

| involution | fixed set | dimension |
|---|---|---|
| $z\mapsto z$ | $\mathbb{C}$ | $1$ complex |
| $z\mapsto\bar z$ | $\mathbb{R}$ | $1$ real |

**The transpose is the identity.** For a $1\times1$ matrix $A^{\mathsf T}=A$, so the transpose involution fixes every element and its fixed set is the algebra, not a symmetric subspace of dimension $3$. The symplectic involution $JA^{\mathsf T}J^{-1}$ is the identity too, since there is no matrix $J$ at order one. So the two complex-linear involutions of order two reduce to the identity.

**The conjugate transpose and the conjugation are the same map.** $A^{*}=\bar A$ at order one, and the fixed set is $\mathbb{R}$. The two conjugate-linear involutions of order two, $A\mapsto\bar A$ and $A\mapsto J\bar AJ^{-1}$, are one map here.

**So the two real forms of order two become one.** $M_2(\mathbb{R})$ and $\mathbb{H}$ are the two real forms of $M_2(\mathbb{C})$. At order one there is one real form, $\mathbb{R}$ itself, and no quaternion form, because $\mathbb{H}$ has real dimension $4$ and $M_1(\mathbb{C})$ has real dimension $2$.

## The Strongest Objection

**The objection is that the article has nothing to say: at order one every structure is the algebra or the zero, and a list of the two is short.**

**The answer is that the group layer is not the algebra layer.** $\mathfrak{gl}_1(\mathbb{C})$ has two subspaces and $\mathbb{C}^{\times}$ has a continuum of subgroups, dense ones included. A reader who assumes the layers scale together gets the group layer wrong by the whole lattice of subgroups, and the error is not small: the torsion group $\mathbb{Q}/\mathbb{Z}$ is dense, the circle is the maximal compact, the positive ray is the non-compact factor, and none of these is visible in the Lie algebra.

**The second answer is that the degenerate values are the tests of the general formulas.** The dimension $n(n+1)/2$ of the Borel, the count $n(n-1)/2$ of positive roots, the dimension $n^{2}-1$ of the traceless part, the $n+1$ levels of the lattice of left ideals and the dimension $n^{2}$ of the socle must all be checked at $n=1$, and each gives its known value. The formulas pass, and passing is a check on the formulas and not on the algebra.

**The third answer is that the order-one case fixes the meaning of *sides*.** At order one a left ideal and a right ideal are the same set, so no example of a proper one-sided ideal exists. At order two the zero-row set is a right ideal and not a left one. The two facts together are what make the left-right correction of the order-two article a real statement and not a symmetry of language.

## Summary

$M_1(\mathbb{C})$ is $\mathbb{C}$. It has complex dimension $1$ and real dimension $2$; its only subspaces are $0$ and itself, so its only subalgebras, ideals of either side, Lie subalgebras and Lie ideals are those same two; its only idempotents are $0$ and $1$, so it has no Peirce decomposition, no frame and no nilpotent.

Its Lie algebra is abelian, of dimension $1$, with $\mathfrak{sl}_1=0$, vanishing Killing form, and Cartan and Borel subalgebras equal to itself. Its group is $\mathbb{C}^{\times}$, of real dimension $2$, with $\mathrm{SL}_1=\{1\}$ and $\mathrm{PGL}_1=\{1\}$; the exponential is the universal cover with kernel $2\pi i\mathbb{Z}$, and the polar decomposition gives $\mathbb{C}^{\times}\cong\mathbb{R}_{>0}\times S^{1}$ with $\pi_1=\mathbb{Z}$.

The subgroups of $\mathbb{C}^{\times}$ are the substance of the order-one case: the circle, the positive ray, the roots of unity forming $\mathbb{Q}/\mathbb{Z}$, and dense cyclic groups. Every finite subgroup is cyclic, so the five binary polyhedral families collapse to $\mu_n$ alone, and every finite subgroup lies in the circle.

## Summary of Notation

| symbol | meaning |
|---|---|
| $E_{11}=I$ | the single matrix unit, equal to the identity |
| $\mathbb{C}^{\times}$ | the group of nonzero complex numbers, equal to $\mathrm{GL}_1(\mathbb{C})$ |
| $\mu_n$ | the group of $n$-th roots of unity |
| $\mu_\infty$ | the torsion subgroup of $\mathbb{C}^{\times}$, isomorphic to $\mathbb{Q}/\mathbb{Z}$ |
| $S^{1}=\mathrm{U}(1)$ | the unit circle, the maximal compact subgroup |
| $\mathbb{R}_{>0}$ | the positive real ray, the non-compact factor |
| $\mathbb{G}_m$ | $\mathrm{GL}_1$ as an algebraic group, with character group $\mathbb{Z}$ |
| $\kappa$ | the Killing form, identically zero on $\mathfrak{gl}_1(\mathbb{C})$ |

## Further Reading

- [The Structures of $M_2(\mathbb{C})$](structure-m2c.html), for the first non-commutative order, where a zero row is a right ideal.
- [The Structures of $M_3(\mathbb{C})$](structure-m3c.html), for $A_2$, the hexagon and the three-dimensional flag variety.
- [The Structures of $M_4(\mathbb{C})$](structure-m4c.html), for $A_3=D_3$, the two real forms and the Klein quadric.
- [The Structures of general order, $M_n(\mathbb{C})$](structure-mnc-structures.html), for the uniform statement in $n$, of which the rungs above are the cases $n=1,\dots,4$.
- [The Matrix Algebra $M_2(\mathbb{C})$](../../articles_maths/the-matrix-algebra-m2c.html), for the product rule and the trace that specialise here to one entry.
- [The Ideals, the Centre and the Simplicity of $M_2(\mathbb{C})$](../../articles_maths/the-ideals-the-centre-and-the-simplicity-of-m2c.html), for the left-right distinction that vanishes at order one.
- [Complex Exponential and Lie Group Structure](../../articles_maths/complex-exponential-and-lie-group-structure.html), for the exponential and its kernel.
- [Polar Decomposition of Complex Numbers](../../articles_maths/polar-decomposition-of-complex-numbers.html), for the modulus-phase split used above.
- [The Peirce Decomposition and the Corner Recursion of $M_2(\mathbb{C})$](../../articles_maths/the-peirce-decomposition-and-the-corner-recursion-of-m2c.html), for the corner isomorphism with $M_1(\mathbb{C})=\mathbb{C}$.
- [The Killing Form of $\mathfrak{sl}_2$ and Its Three Inertias](../../articles_maths/the-killing-form-of-sl-2-and-its-three-inertias.html), for the form that vanishes here and is non-degenerate one order higher.
- [Roots of Unity and the Lagrange Idempotents of $M_n(\mathbb{C})$](../../articles_maths/roots-of-unity-and-the-lagrange-idempotents-of-mnc.html), for the roots of unity inside the matrix algebras.
- Richard S. Pierce, *Associative Algebras* (Springer, 1982), for simple algebras and the theorem that a finite-dimensional division algebra over an algebraically closed field is the field.
- James E. Humphreys, *Introduction to Lie Algebras and Representation Theory* (Springer, 1972), for the root systems and for the degenerate case of rank zero.
