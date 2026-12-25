
# __Homology of Classical Groups and Homogeneous Spaces__

## Introduction

The classical groups are the groups of automorphisms of the standard bilinear and sesquilinear forms, and their homology is computable because each of them is built up by fibrations whose fibres are spheres. There is an induction: $\mathrm{U}(n-1) \to \mathrm{U}(n) \to S^{2n-1}$, $SO(n-1) \to SO(n) \to S^{n-1}$, $Sp(n-1) \to Sp(n) \to S^{4n-1}$; the Serre spectral sequence of these fibrations has two rows, so it collapses, and the homology is an exterior or polynomial algebra on the classes carried by the successive spheres. The result is a complete computation of $H_*(G;\mathbb{Z})$ for the classical compact groups, with only $2$-torsion in the orthogonal case and no torsion in the unitary and symplectic cases. The homogeneous spaces of the classical groups are equally computable: the Grassmannians have a cell decomposition by Schubert cells and their cohomology rings have presentations by Chern and Stiefel–Whitney classes, and the general $G/H$ yields to the Serre spectral sequence together with the transgression theorem of Borel.

The article carries out these computations. It begins with the Hopf-algebra structure of the homology of a group — the Pontryagin product and the coproduct induced by the diagonal — because the computations are algebraic once the Hopf-algebra structure is recognised, and because Hopf's and Borel's structure theorems explain in advance why the answer is exterior or polynomial. It then computes the homology of the classical groups, of spheres and Stiefel manifolds, and of Grassmannians; it develops the Schubert calculus of the flag manifolds, with the Schubert basis, the Pieri and Giambelli formulas and Borel's presentation of the cohomology as a quotient of the polynomial ring by the positive-degree Weyl invariants; and it closes with the universal bundles and the classifying spaces, where the same computations appear as the cohomology of $BU(n)$ and $BO(n)$ and so as the rings of Chern and Stiefel–Whitney classes.

The characteristic classes themselves are not developed here. The topological theory of the Chern, Stiefel–Whitney, Pontryagin and Euler classes is the subject of *Characteristic Classes* of this corpus, earlier in this Part, which develops the classes themselves and their relation to the form theory of *Algebras with a degree-2 form*; the differential-geometric construction of characteristic classes from connections and curvature is carried out in the written *Fibre Bundles, Connections and Curvature*, whose *Characteristic Classes* section is the model for the language used here. What this article supplies is the cohomological home of those classes: the cohomology rings of the Grassmannians and of the classifying spaces, which is where the classes live and where their relations hold.

Throughout, homology and cohomology are singular with the coefficients named, $k$ is a field, $\mathbb{F}_p$ the field with $p$ elements, $\mathrm{U}(n)$, $SU(n)$, $O(n)$, $SO(n)$, $\mathrm{Spin}(n)$, $Sp(n)$ the classical compact groups, $G$ a compact connected Lie group, $T$ a maximal torus, $W = N(T)/T$ the Weyl group, and $G_k(\mathbb{C}^n)$ the Grassmannian of $k$-planes in $\mathbb{C}^n$.

## The Hopf Algebra of a Group

### The Pontryagin Product and the Coproduct

**Definition.** Let $G$ be a topological group and $k$ a commutative ring with $1 \neq 0$. The **Pontryagin product** on $H_*(G;k)$ is the composite

$$
H_p(G;k)\otimes H_q(G;k) \xrightarrow{\ \times\ } H_{p+q}(G\times G;k) \xrightarrow{\ \mu_*\ } H_{p+q}(G;k),
$$

where $\times$ is the homology cross product of *Cup and Cap Products* and $\mu$ the multiplication of $G$; it makes $H_*(G;k)$ a graded associative algebra, commutative in the graded sense. The **coproduct** is

$$
\Delta = \delta_* : H_*(G;k) \to H_*(G\times G;k) \cong H_*(G;k)\otimes H_*(G;k),
$$

induced by the diagonal $\delta : G \to G\times G$, where the isomorphism is the Künneth theorem with field coefficients or with $k$ a principal ideal domain and $H_*(G;k)$ free.

**Theorem (Hopf algebra).** With the Pontryagin product and the coproduct, $H_*(G;k)$ is a graded-commutative, cocommutative Hopf algebra with unit the class of the basepoint and counit the augmentation; the antipode is induced by the inversion of $G$. The coproduct is a map of algebras, and the product is a map of coalgebras.

**Example.** For $G = S^1 = \mathrm{U}(1)$, $H_*(S^1;\mathbb{Z})$ has $\mathbb{Z}$ in degrees $0$ and $1$, the Pontryagin product is the exterior algebra $\Lambda(x_1)$ on the class of the fundamental cycle, and $\Delta(x_1) = x_1\otimes 1 + 1\otimes x_1$: the class is **primitive**. For $G$ abelian and connected, $H_*(G;\mathbb{Z})$ is the exterior algebra on the primitive classes of a basis of $\pi_1(G)$ tensored with the homology of the higher parts.

**Definition.** An element $x$ of a Hopf algebra is **primitive** if $\Delta(x) = x\otimes 1 + 1\otimes x$, and the **primitive subspace** $P(A)$ is the graded vector space of primitive elements.

### Structure Theorems

**Theorem (Hopf, Borel).** Let $A$ be a connected, finite-type, graded-commutative, cocommutative Hopf algebra over a field $k$.

1. If $k$ has characteristic zero, then $A$ is a tensor product of exterior algebras on generators of odd degree and polynomial algebras on generators of even degree.
2. If $k = \mathbb{F}_2$, then $A$ is a tensor product of polynomial algebras $\mathbb{F}_2[x]$ and exterior algebras $\mathbb{F}_2[x]/(x^2)$.

*Proof sketch.* Choose a basis of the primitive subspace compatible with the augmentation filtration; the composite of the product with the reduced coproduct converts the algebra into a divided-power algebra on the primitives, and the two cases of the theorem follow from whether the divided powers are infinitely divisible in the given degree and characteristic.

**Corollary (Borel).** Let $G$ be a compact connected Lie group of rank $r$ and let $k$ be a field of characteristic zero. Then

$$
\boxed{\;H^*(G;k) \cong \Lambda(x_1,\ldots,x_r), \qquad H_*(G;k) \cong \Lambda(y_1,\ldots,y_r)\;},
$$

with $\deg x_i = \deg y_i = 2d_1 - 1, \ldots, 2d_r - 1$ odd, where $d_1,\ldots,d_r$ are the degrees of the fundamental invariants of the Weyl group of $G$ on the Cartan subalgebra $\mathrm{T}$; equivalently, the Poincaré polynomial of $G$ is

$$
P_G(t) = \prod_{i=1}^{r}\bigl(1 + t^{2d_i-1}\bigr),
$$

and the order of the Weyl group is $|W| = \prod_i d_i$ (Chevalley).

*Proof sketch.* The corollary is the first part of the structure theorem applied to the finite-dimensional Hopf algebra $H^*(G;k)$: every polynomial generator would force infinite dimension, so all generators are exterior, and there are exactly $\operatorname{rk}H^*(G;k)$ of them; the rank is $r$ by the theory of maximal tori, and the degrees follow from the transgression theorem below, which identifies the primitive generators of $H^*(G;k)$ with the transgressions of the fundamental invariants.

**Example (Chevalley's formula).** For $G = SU(n)$ the invariant degrees are $2,3,\ldots,n$, so $|W| = n!/1 = n!$, the order of the symmetric group $S_n$; for $G = Sp(n)$ they are $2,4,\ldots,2n$, so $|W| = 2^n n!$, the order of the hyperoctahedral group; for $G = SO(2k+1)$ they are $2,4,\ldots,2k$, so $|W| = 2^k k!$, the order of the group of signed permutations in $k$ letters. Each is the classical order of the Weyl group of the corresponding root system.

## Homology of the Classical Groups

### The Unitary Groups

**Theorem.** For $n \geq 1$,

$$
H_*(\mathrm{U}(n);\mathbb{Z}) \cong \Lambda_{\mathbb{Z}}(x_1,x_3,\ldots,x_{2n-1}), \qquad H_*(SU(n);\mathbb{Z}) \cong \Lambda_{\mathbb{Z}}(x_3,x_5,\ldots,x_{2n-1}),
$$

exterior algebras on generators of odd degree; in particular the homology is torsion-free and of total rank $2^n$ for $\mathrm{U}(n)$ and $2^{n-1}$ for $SU(n)$.

*Proof.* The determinant exhibits $\mathrm{U}(n)$ as an extension of $S^1$ by $SU(n)$, and there are fibrations

$$
\mathrm{U}(n-1) \to \mathrm{U}(n) \to S^{2n-1}, \qquad SU(n-1) \to SU(n) \to S^{2n-1},
$$

where the second is the action of $\mathrm{U}(n)$ on the unit sphere of $\mathbb{C}^n$ with stabiliser $\mathrm{U}(n-1)$. In the Serre spectral sequence of *The Leray–Serre Spectral Sequence* the base $S^{2n-1}$ has cohomology in two degrees, so the spectral sequence has two columns and the only possible differential is the transgression $d_{2n} : E_{2n}^{0,2n-1}\to E_{2n}^{2n,0}$; it carries the fundamental class of the fibre to the fundamental class of the base, and by induction with the Künneth theorem the answer is the exterior algebra on the classes of the successive spheres.

**Example.** $H_*(\mathrm{U}(1);\mathbb{Z}) = \Lambda(x_1)$; $H_*(\mathrm{U}(2);\mathbb{Z}) = \Lambda(x_1,x_3)$, with total rank $4$ and Poincaré polynomial $(1+t)(1+t^3)$; $H_*(\mathbb{C}P^\infty;\mathbb{Z}) = \mathbb{Z}[u]$ with $|u| = 2$, the polynomial algebra that appears as $H^*(BU(1);\mathbb{Z})$ below.

**Remark.** The generators $x_{2i-1}$ are primitive and their transgressions in the path–loop fibration $\mathrm{U}(n) \to PU(n) \to BU(n)$ are the universal Chern classes $c_i$ of degree $2i$, so that $H^*(BU(n);\mathbb{Z}) \cong \mathbb{Z}[c_1,\ldots,c_n]$ with $|c_i| = 2i$; the identification of the transgression with the Chern class is the content of the splitting principle, and it is the reason the exterior algebra $H^*(\mathrm{U}(n))$ and the polynomial algebra $H^*(BU(n))$ carry the same information.

### The Orthogonal and Symplectic Groups

**Theorem.** For $n \geq 1$:

$$
H_*(Sp(n);\mathbb{Z}) \cong \Lambda_{\mathbb{Z}}(x_3,x_7,\ldots,x_{4n-1}), \qquad H^*(O(n);\mathbb{F}_2) \cong \mathbb{F}_2[w_1,\ldots,w_n],
$$

with $|w_i| = i$; here $H^*(O(n);\mathbb{F}_2)$ is a polynomial algebra, in accordance with the second case of the structure theorem since the characteristic is $2$.

*Proof.* For $Sp(n)$ the same induction applies with the fibration $Sp(n-1)\to Sp(n)\to S^{4n-1}$, and the transgression has the indicated degree. For $O(n)$ the fibration $O(n-1)\to O(n)\to S^{n-1}$ gives an induction with $\mathbb{F}_2$ coefficients; the classes $w_i$ are the **Stiefel–Whitney classes**, and their polynomial generation is the standard computation of the cohomology of the orthogonal group, which we quote.

**Theorem (Borel; torsion).** For $n \geq 1$ the integral homology $H_*(SO(n);\mathbb{Z})$ and $H_*(O(n);\mathbb{Z})$ contain only $2$-torsion, while $H_*(\mathrm{U}(n);\mathbb{Z})$, $H_*(SU(n);\mathbb{Z})$ and $H_*(Sp(n);\mathbb{Z})$ are torsion-free. In the stable range

$$
H_*(SO;\mathbb{F}_2) \cong \mathbb{F}_2[x_1,x_2,\ldots], \qquad |x_i| = i,
$$

with $SO = \operatorname{colim}_n SO(n)$, so the Poincaré series of $H_*(SO;\mathbb{F}_2)$ is $\prod_{i\geq1}(1-t^i)^{-1}$, the generating function for partitions; dually $H^*(BSO;\mathbb{F}_2) \cong \mathbb{F}_2[w_2,w_3,\ldots]$ with $|w_i| = i$.

*Proof.* The absence of odd torsion is the theorem of Borel on the homology of compact connected Lie groups; the stable statement is the $\mathbb{F}_2$ version of the structure theorem applied to the Hopf algebra $H_*(SO;\mathbb{F}_2)$, whose primitive generators $x_i$ correspond to the Stiefel–Whitney classes $w_{i+1}$.

**Example (low degrees).** $SO(3) \cong \mathbb{RP}^3$ has $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$, $H_2 = 0$, $H_3 = \mathbb{Z}$; $SO(4) \cong (S^3\times S^3)/(\mathbb{Z}/2)$ has $2$-torsion in degrees $1$ and $2$. The groups $O(n)$ and $SO(n)$ have the same homotopy and homology in positive degrees for $n \geq 3$ because the determinant splits $O(n) \cong SO(n)\times \mathbb{Z}/2$ up to homotopy.

### Homotopy of the Classical Groups

**Theorem (Bott periodicity).** The homotopy groups of the stable classical groups are periodic, with

$$
\boxed{\;\pi_i(SO) = \begin{cases} \mathbb{Z}/2, & i \equiv 0, 1 \bmod 8, \\ 0, & i \equiv 2, 4, 5, 6 \bmod 8, \\ \mathbb{Z}, & i \equiv 3, 7 \bmod 8, \end{cases} \qquad (i \geq 1)\;},
$$

so that $\pi_1(SO) \cong \mathbb{Z}/2$ and $\pi_3(SO) \cong \mathbb{Z}$; $\pi_i(U) \cong \mathbb{Z}$ for $i$ odd and $0$ for $i$ even; and $\pi_i(Sp) \cong \pi_{i+4}(SO)$, that is, $\mathbb{Z}$ for $i \equiv 3, 7 \bmod 8$ and $\mathbb{Z}/2$ for $i \equiv 4, 5 \bmod 8$, and $0$ otherwise. The unstable groups agree with the stable ones in a range linear in $n$.

*Proof sketch.* The fibrations of the previous theorem give the exact sequences relating the consecutive groups and hence the inductive stabilisation; the periodicity is the Bott periodicity theorem, quoted.

**Corollary (the $J$-homomorphism).** The groups $\pi_i(SO)$ are the source of the $J$-homomorphism of *Stable Homotopy Theory*; the elements of $\pi_3(SO)\cong\mathbb{Z}$ and $\pi_7(SO)\cong\mathbb{Z}$ generate the image of $J$ in $\pi_3^s \cong \mathbb{Z}/24$ and $\pi_7^s\cong\mathbb{Z}/240$.

**Remark.** In the stable range the homology and homotopy of the classical groups are related by the Hurewicz theorem of *Homotopy Groups and Fibrations*. For $SO$ the torsion in the integral homology is all of order $2$, so it disappears rationally; the free part is visible in $\pi_*(SO)\otimes\mathbb{Q}$, which is one-dimensional in each degree $\equiv 3 \bmod 4$, and hence, by the structure theorem for the rational homology of a group,

$$
H_*(SO;\mathbb{Q}) \cong \Lambda\bigl(x_3, x_7, x_{11}, x_{15}, \ldots\bigr),
$$

an exterior algebra with one generator in each degree $4k+3$; its Hilbert series is $\prod_{k\geq0}(1 + t^{4k+3})$, so the rank of $H_n(SO;\mathbb{Q})$ is the number of partitions of $n$ into distinct parts congruent to $3$ modulo $4$. For $U$ the same argument with $\pi_i(U)\otimes\mathbb{Q}$ concentrated in odd degrees gives $H_*(U;\mathbb{Q}) \cong \Lambda(x_1,x_3,x_5,\ldots)$.

## Grassmannians and Stiefel Manifolds

### Schubert Cells

**Definition.** Let $V_\bullet$ be a complete flag in $\mathbb{C}^n$, $0 = V_0 \subset V_1 \subset \cdots \subset V_n = \mathbb{C}^n$ with $\dim V_i = i$. For a partition $\lambda = (\lambda_1 \geq \cdots \geq \lambda_k \geq 0)$ with $\lambda_1 \leq n-k$, the **Schubert cell** is

$$
\Omega_\lambda = \bigl\{ L \in G_k(\mathbb{C}^n) : \dim(L\cap V_{n-k+i-\lambda_i}) = i \ \text{for } 1 \leq i \leq k \bigr\}, \qquad \Omega^\circ_\lambda \cong \mathbb{C}^{|\lambda|},
$$

an affine space of dimension $|\lambda| = \sum\lambda_i$; the **Schubert class** $\sigma_\lambda$ is the cohomology class Poincaré dual to the closure $\bar\Omega_\lambda$, in the sense of *Poincaré Duality*.

**Theorem (cell decomposition).** The Schubert cells partition $G_k(\mathbb{C}^n)$, each is a cell of even real dimension $2|\lambda|$ attached to the union of the cells of smaller dimension, and the closures give a CW structure. Hence the classes $\sigma_\lambda$, for $\lambda$ in the box $k \times (n-k)$, form a $\mathbb{Z}$-basis of $H^*(G_k(\mathbb{C}^n);\mathbb{Z})$, and

$$
\dim_{\mathbb{C}}G_k(\mathbb{C}^n) = k(n-k), \qquad \sum_{\lambda\subseteq (n-k)^k} t^{|\lambda|} = \binom{n}{k}_t,
$$

the **Gaussian binomial coefficient**, so $H^*(G_k(\mathbb{C}^n);\mathbb{Z})$ is free of rank $\binom{n}{k}$.

*Proof sketch.* Choose coordinates respecting the flag; a $k$-plane has a unique row-echelon matrix, and the position of the pivots determines the cell and the remaining entries the coordinates.

**Example.** For $k = 1$ the Grassmannian is $\mathbb{C}P^{n-1}$, the partitions in the box $1\times(n-1)$ are $(0),(1),\ldots,(n-1)$, and $\sigma_i$ is the class of a linear subspace of codimension $i$, with $H^*(\mathbb{C}P^{n-1};\mathbb{Z}) = \mathbb{Z}[\sigma_1]/(\sigma_1^n)$; the Gaussian binomial is $\binom{n}{1}_t = 1 + t + \cdots + t^{n-1}$. For $n = 4$, $k = 2$ the boxes give six classes $\sigma_0, \sigma_1, \sigma_2, \sigma_{1,1}, \sigma_{2,1}, \sigma_{2,2}$ and $\binom{4}{2}_t = 1 + t + 2t^2 + t^3 + t^4$.

### The Cohomology Ring and the Chern Classes

**Theorem (presentation).** Let $c_1,\ldots,c_k$ be the Chern classes of the dual of the tautological subbundle on $G_k(\mathbb{C}^n)$, of degree $2i$. Then

$$
H^*(G_k(\mathbb{C}^n);\mathbb{Z}) \cong \mathbb{Z}[c_1,\ldots,c_k]\big/\bigl(h_{n-k+1},\ldots,h_n\bigr),
$$

where $h_j$ is the complete homogeneous symmetric polynomial of degree $j$ in the Chern roots; equivalently, the relations express the vanishing of the Chern classes of the tautological quotient bundle. In the stable range $k \leq n-k$ the relations involve no $c_i$ with $i \leq n-k$, and there is a ring isomorphism

$$
H^*\bigl(G_k(\mathbb{C}^\infty);\mathbb{Z}\bigr) \cong \mathbb{Z}[c_1,\ldots,c_k].
$$

*Proof sketch.* The tautological sequence $0 \to S \to \underline{\mathbb{C}}^n \to Q \to 0$ on the Grassmannian has $S\oplus Q$ trivial, so $c(S)c(Q) = 1$; writing the Chern classes of $S$ in terms of the Chern roots gives the displayed relations, and the Schubert basis shows that they are the only ones.

**Corollary (splitting principle).** The map that associates to a class of $H^*(G_k(\mathbb{C}^n))$ an element of the symmetric functions in the Chern roots is injective, and the Schubert classes are the Schur polynomials in those roots: $\sigma_\lambda = s_\lambda(c_1,\ldots,c_k)$ up to the normalization of the tautological bundle. Consequently the structure constants of $H^*(G_k(\mathbb{C}^n))$ are the **Littlewood–Richardson coefficients**, and

$$
\sigma_\lambda\sigma_\mu = \sum_{\nu\subseteq(n-k)^k} c^\nu_{\lambda\mu}\,\sigma_\nu .
$$

**Example (lines meeting two lines, and four lines).** In $G_2(\mathbb{C}^4)$, $\sigma_1$ is the class of the lines meeting a fixed line and $\sigma_{2,2}$ is the point class. The Littlewood–Richardson rule gives

$$
\sigma_1^2 = \sigma_2 + \sigma_{1,1}, \quad \sigma_1\sigma_2 = \sigma_{2,1}, \quad \sigma_1\sigma_{1,1} = \sigma_{2,1}, \quad \sigma_1\sigma_{2,1} = \sigma_{2,2},
$$

with $\sigma_3 = \sigma_{3,1} = 0$ because the partitions $(3)$ and $(3,1)$ do not fit in the box $2\times2$. The first relation is the classical splitting of the lines meeting two given lines into the ruling of the quadric surface through them (the class $\sigma_2$) and, when the two lines meet, the lines of the plane they span (the class $\sigma_{1,1}$). From the relations,

$$
\sigma_1^3 = \sigma_1\sigma_2 + \sigma_1\sigma_{1,1} = 2\sigma_{2,1}, \qquad \sigma_1^4 = 2\sigma_1\sigma_{2,1} = 2\sigma_{2,2},
$$

so the number of lines of $\mathbb{P}^3$ meeting four given lines in general position is $\int_{G_2(\mathbb{C}^4)}\sigma_1^4 = 2$, the classical answer. Every step is a multiplication in a ring of rank $6$ with a $\mathbb{Z}$-basis of six Schubert classes.

### Stiefel Manifolds

**Definition.** The **Stiefel manifold** $V_k(\mathbb{R}^n) = O(n)/O(n-k)$ is the space of orthonormal $k$-frames in $\mathbb{R}^n$, a closed manifold of dimension

$$
\dim V_k(\mathbb{R}^n) = nk - \tfrac{k(k+1)}{2}, \qquad \dim_{\mathbb{R}}V_k(\mathbb{C}^n) = 2nk - k^2,
$$

with $V_k(\mathbb{C}^n) = \mathrm{U}(n)/U(n-k)$; the dimensions are those of the corresponding homogeneous spaces, $\dim O(n) = n(n-1)/2$ and $\dim \mathrm{U}(n) = n^2$.

**Theorem.** The projections $O(n)\to V_k(\mathbb{R}^n)$ and $\mathrm{U}(n)\to V_k(\mathbb{C}^n)$ are fibre bundles with fibres $O(n-k)$ and $U(n-k)$, and the Serre spectral sequence computes the homology inductively:

1. $V_1(\mathbb{R}^n) = S^{n-1}$ and $V_1(\mathbb{C}^n) = S^{2n-1}$, so the first case is the sphere.
2. $V_n(\mathbb{R}^n) = O(n)$ and $V_{n-1}(\mathbb{R}^n) = SO(n)$, so the last cases are the groups themselves.
3. $H_*(V_k(\mathbb{R}^n);\mathbb{Z})$ has torsion only of order $2$, and $H_*(V_k(\mathbb{C}^n);\mathbb{Z})$ is torsion-free.
4. The **Gysin sequence** of the oriented sphere bundle $S^{m}\to V_k(\mathbb{R}^n)\to V_{k-1}(\mathbb{R}^n)$ with $m = n-k$ determines the cohomology from the Euler class $e$ of degree $m+1$:

$$
    \cdots \to H^{i-m-1}(V_{k-1}) \xrightarrow{\ \cup e\ } H^i(V_{k-1}) \to H^i(V_k) \to H^{i-m}(V_{k-1}) \xrightarrow{\ \cup e\ } H^{i+1}(V_{k-1}) \to \cdots ,
$$

    and the complex analogue has fibre $S^{2(n-k)+1}$ with Euler class of degree $2(n-k)+2$.

## Flag Manifolds and Schubert Calculus

### The Cell Decomposition

**Definition.** Let $G$ be a compact connected Lie group with maximal torus $T$ and complexification $G_{\mathbb{C}}$, and let $B \leq G_{\mathbb{C}}$ be a Borel subgroup, that is, a maximal connected solvable subgroup. The **flag manifold** is the homogeneous space $G_{\mathbb{C}}/B$, which is homotopy equivalent to the compact quotient $G/T$; its complex cells are indexed by the Weyl group $W = N(T)/T$, and its complex dimension is the number of positive roots of $\mathfrak{g}$.

**Theorem (Bruhat decomposition).** The flag manifold has a cell decomposition

$$
G/B = \bigsqcup_{w\in W} BwB/B, \qquad \bar\Omega_w = \bigsqcup_{v \leq w} BvB/B,
$$

with each cell $\Omega_w^\circ = BwB/B$ of complex dimension $\ell(w)$, the length in $W$; the closure is the **Schubert variety**, and the classes $\sigma_w = [\bar\Omega_w]$ for $w \in W$ form a $\mathbb{Z}$-basis of $H^*(G/B;\mathbb{Z})$. Since every cell has even real dimension, the cohomology is free abelian of total rank $|W|$ and is concentrated in even degrees; in particular $H_{\mathrm{odd}}(G/B;\mathbb{Z}) = 0$, and $\pi_1(G/B) = 0$ when $G$ is simply connected by the corollary of *The Fundamental Group of a Lie Group* applied to $G/B = G/T$ up to homotopy.

**Example.** For $G = SU(n)$ the flag manifold is the space of complete flags in $\mathbb{C}^n$; the Weyl group is $S_n$, the cells are indexed by permutations, $\ell(w)$ is the number of inversions, and the number of cells in complex dimension $d$ is the number of permutations of $n$ letters with $d$ inversions, the coefficient of $t^d$ in $[n]_t! = \prod_{i=1}^n (1 + t + \cdots + t^{i-1})$. For $n = 3$ the flag manifold has $\dim_{\mathbb{C}} = 3$ and Poincaré polynomial $[3]_t! = (1)(1+t)(1+t+t^2) = 1 + 2t + 2t^2 + t^3$, so the six cells are distributed as $1+2+2+1$.

### Schubert Calculus

**Theorem (Pieri and Giambelli).** In $H^*(G_k(\mathbb{C}^n);\mathbb{Z})$ with the Schubert basis:

1. **Pieri.** $\sigma_i\,\sigma_\lambda = \sum_\mu \sigma_\mu$, the sum over partitions $\mu \supseteq \lambda$ with $|\mu| = |\lambda| + i$ and $\mu/\lambda$ a horizontal strip, that is, with $\lambda_1 \geq \mu_2 \geq \lambda_2 \geq \mu_3 \geq \cdots$.
2. **Giambelli.** The determinant formula

$$
    \sigma_{(\lambda_1,\ldots,\lambda_k)} = \det\bigl(\sigma_{\lambda_i + j - i}\bigr)_{1\leq i,j\leq k},
$$

    with the convention $\sigma_0 = 1$ and $\sigma_m = 0$ for $m < 0$.
3. The cohomology class of a **Schubert variety** in the sense of the flag manifold satisfies the **Chevalley–Monk formula**, and on the Grassmannian the Pieri rule is the special case of the Littlewood–Richardson rule with one partition a single row.

**Theorem (Borel's presentation).** Let $G$ be a compact connected Lie group with maximal torus $T$ and Weyl group $W$ acting on $\mathrm{T}^*$, and let $S = \mathbb{Z}[\mathrm{T}^*]$ be the polynomial ring. For $G$ simply connected there is a ring isomorphism

$$
\boxed{\;H^*(G/T;\mathbb{Z}) \cong S\big/\bigl(S^W_+\bigr)\;},
$$

where $S^W_+$ is the ideal generated by the positive-degree $W$-invariants; on the rational cohomology the same presentation holds for every $G$:

$$
H^*(G/T;\mathbb{Q}) \cong \mathbb{Q}[\mathrm{T}^*]\big/\bigl(\mathbb{Q}[\mathrm{T}^*]^W_+\bigr),
$$

the **coinvariant algebra** of $W$: a finite-dimensional algebra of dimension $|W|$ on which $W$ acts as the regular representation, with the Schubert classes as an integral basis and $\dim\sigma_w = 2\ell(w)$.

*Proof sketch.* Apply the Serre spectral sequence to $T \to G \to G/T$; the base $G/T$ has cohomology in even degrees only, so all differentials out of the base vanish, and the edge homomorphism identifies $H^*(G/T)$ with the quotient of $H^*(BT) = S$ by the ideal generated by the transgressions of the primitive generators of $H^*(G)$; by the corollary above these transgressions are the fundamental invariants, of degrees $d_1,\ldots,d_r$.

**Example (the coinvariant algebra and Chevalley).** For $G = SU(2)$, $W = S_2$ acts on $\mathbb{Q}[x]$ by $x \mapsto -x$, so the invariants of positive degree are generated by $x^2$, and $H^*(G/T;\mathbb{Q}) \cong \mathbb{Q}[x]/(x^2)$, of dimension $2 = |W|$, with the Schubert basis $1, \sigma_1$: the flag manifold $SU(2)/T$ is the sphere $S^2$ and $\sigma_1$ is the class of a point. For $G = SU(3)$ the coinvariant algebra has dimension $6 = |W|$ and Poincaré polynomial $1 + 2t^2 + 2t^4 + t^6$, in agreement with the Schubert count above and with the cohomology of the flag manifold, which has complex dimension $3$.

**Remark.** The cohomology of the flag manifold is the universal home of the characteristic classes of a principal bundle with structure group $G$ and a reduction to $T$, and the Borel presentation is the precise form of the splitting principle: a class in $H^*(BG)$ restricts to a $W$-invariant class in $H^*(BT) = S$, and the map $H^*(BG)\to S$ becomes an isomorphism onto the invariants after tensoring with $\mathbb{Q}$ for $G$ compact connected of rank $r$: $H^*(BG;\mathbb{Q}) \cong S^W$. This is the algebraic content of the theory of *Characteristic Classes*, earlier in this Part, and the *Characteristic Classes* section of *Fibre Bundles, Connections and Curvature* constructs the same classes by the Chern–Weil method from a connection.

## Classifying Spaces and Universal Bundles

**Definition.** For a topological group $G$, a **universal principal $G$-bundle** is a principal $G$-bundle $EG \to BG$ with $EG$ contractible; the construction of $EG \to BG$, the homotopy characterisation of $BG$ and the standard cases are those of *Classifying Spaces and Cohomology Operations*, above this article, and are used here as they stand there. It exists for every Lie group and is unique up to homotopy, and $BG$ is the **classifying space**, characterised by the natural bijection between isomorphism classes of principal $G$-bundles on a CW complex $X$ and homotopy classes of maps $X \to BG$. For $G$ compact abelian, $BG = K(G,1)$; for $G$ a connected Lie group the path–loop fibration $G \to EG \to BG$ gives $\pi_1(BG) \cong \pi_0(G) = 0$ and $\pi_n(BG) \cong \pi_{n-1}(G)$ for $n \geq 2$.

**Theorem (Chern classes).** $H^*(BU(n);\mathbb{Z}) \cong \mathbb{Z}[c_1,\ldots,c_n]$ with $|c_i| = 2i$, and stably

$$
H^*(BU;\mathbb{Z}) \cong \mathbb{Z}[c_1,c_2,\ldots],
$$

a polynomial algebra on generators of even degree; the classes $c_i$ are the universal Chern classes, and the restriction $H^*(BU(n))\to H^*(BT)$ induced by a maximal torus is the map to the symmetric polynomials in the variables $x_i$ of $S = \mathbb{Z}[x_1,\ldots,x_n]$.

**Theorem (Stiefel–Whitney classes).** $H^*(BO(n);\mathbb{F}_2) \cong \mathbb{F}_2[w_1,\ldots,w_n]$ with $|w_i| = i$, and stably $H^*(BO;\mathbb{F}_2) \cong \mathbb{F}_2[w_1,w_2,\ldots]$; integrally $H^*(BSO(2m+1);\mathbb{Z}[1/2]) \cong \mathbb{Z}[1/2][p_1,\ldots,p_m]$ on the Pontryagin classes, and $H^*(BSp(n);\mathbb{Z}) \cong \mathbb{Z}[q_1,\ldots,q_n]$ with $|q_i| = 4i$.

*Proof sketch.* The path–loop fibration $G\to EG\to BG$ and the transgression theorem give $H^*(BG)$ from the primitive generators of $H^*(G)$: the primitive exterior generators $x_i$ of $H^*(G)$ transgress to polynomial generators of $H^*(BG)$, so $H^*(BG;k)$ is polynomial on the transgressions. Applying this to $G = \mathrm{U}(n)$ with the generators in degrees $2i-1$ gives generators in degrees $2i$, the Chern classes; for $SO(n)$ and $\mathbb{F}_2$ coefficients the same argument gives the Stiefel–Whitney classes, and for $Sp(n)$ the symplectic classes.

**Example.** $BU(1) = \mathbb{C}P^\infty$ and $H^*(\mathbb{C}P^\infty;\mathbb{Z}) = \mathbb{Z}[c_1]$, matching the earlier example; $BO(1) = \mathbb{R}P^\infty$ and $H^*(\mathbb{R}P^\infty;\mathbb{F}_2) = \mathbb{F}_2[w_1]$; $BSO(2) = BU(1) = \mathbb{C}P^\infty$, with Euler class $c_1$; and the classifying space of the circle is $\mathbb{C}P^\infty = K(\mathbb{Z},2)$.

**Remark.** The cohomology of the classifying spaces is where the characteristic classes of *Fibre Bundles, Connections and Curvature* and of *Characteristic Classes*, both earlier in this Part, live; the relation $H^*(BG)\otimes\mathbb{Q} \cong (S^W)$ gives the invariant-theoretic description of the classes, the Schubert basis gives their integral refinement, and the Grothendieck group of complex vector bundles on a space is $K^{0}_{\mathrm{red}}(X) = [X, BU\times\mathbb{Z}]$, so that $BU$ is the representing space of the complex topological $K$-theory mentioned in *Stable Homotopy Theory* and treated in another article of this Part.

## Summary

The homology of a topological group is a graded-commutative cocommutative Hopf algebra with the Pontryagin product and the coproduct induced by the diagonal; Hopf's structure theorem makes it a tensor product of exterior and polynomial algebras, and Borel's corollary specialises this to a compact connected Lie group of rank $r$: the cohomology is an exterior algebra on $r$ odd-degree generators whose degrees are $2d_i-1$ for the invariant degrees $d_i$ of the Weyl group, the Poincaré polynomial is the product of the $(1+t^{2d_i-1})$, and $|W| = \prod d_i$.

The classical groups are computed by induction on the fibrations with sphere fibres whose Serre spectral sequences have two rows: $H_*(\mathrm{U}(n);\mathbb{Z})$ and $H_*(SU(n);\mathbb{Z})$ are exterior algebras on generators of degrees $1,3,\ldots,2n-1$ and $3,5,\ldots,2n-1$; $H_*(Sp(n);\mathbb{Z})$ on degrees $3,7,\ldots,4n-1$; the orthogonal groups have only $2$-torsion, and $H^*(O(n);\mathbb{F}_2)$ is polynomial on the Stiefel–Whitney classes while $H_*(SO;\mathbb{F}_2)$ is polynomial on one generator in each positive degree. Bott periodicity gives the homotopy of the stable classical groups and provides the source of the $J$-homomorphism.

The Grassmannians have a cell decomposition by Schubert cells of even real dimension, so their cohomology is free with the Schubert classes as a basis and their structure constants are the Littlewood–Richardson coefficients; the presentation by the Chern classes of the tautological bundle and the complete homogeneous relations, together with the splitting principle, turns the computation into symmetric function theory, and the flag manifolds satisfy Borel's presentation $H^*(G/T) \cong S/(S^W_+)$ as the coinvariant algebra. Finally the classifying spaces realise these rings as $H^*(BU(n)) = \mathbb{Z}[c_1,\ldots,c_n]$, $H^*(BO(n);\mathbb{F}_2) = \mathbb{F}_2[w_1,\ldots,w_n]$ and $H^*(BSp(n)) = \mathbb{Z}[q_1,\ldots,q_n]$, the homes of the characteristic classes whose differential-geometric construction is treated in the companion articles on bundles and characteristic classes.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathrm{U}(n)$, $SU(n)$, $O(n)$, $SO(n)$, $\mathrm{Spin}(n)$, $Sp(n)$ | Classical compact groups |
| $G_k(\mathbb{C}^n)$ | Grassmannian of $k$-planes in $\mathbb{C}^n$ |
| $V_k(\mathbb{R}^n)$, $V_k(\mathbb{C}^n)$ | Stiefel manifolds $O(n)/O(n-k)$, $\mathrm{U}(n)/U(n-k)$ |
| $\mu$, $\delta$, $\Delta$ | Multiplication, diagonal, coproduct on $H_*(G;k)$ |
| Pontryagin product | $H_p\otimes H_q \to H_{p+q}(G)$, induced by $\mu$ |
| $P(A)$ | Primitive subspace of a Hopf algebra |
| $W$, $\mathrm{T}$, $d_1,\ldots,d_r$ | Weyl group, Cartan subalgebra, invariant degrees; $|W| = \prod d_i$ |
| $H^*(G;k) \cong \Lambda(x_1,\ldots,x_r)$ | Borel's theorem; $\deg x_i = 2d_i-1$ |
| $c_i$, $w_i$, $p_i$, $q_i$ | Chern, Stiefel–Whitney, Pontryagin, symplectic classes |
| $\sigma_\lambda$, $\Omega_\lambda$ | Schubert class, Schubert cell of a partition $\lambda$ |
| $\binom{n}{k}_t$ | Gaussian binomial coefficient; Poincaré polynomial of $G_k(\mathbb{C}^n)$ |
| $s_\lambda$, $c^\nu_{\lambda\mu}$ | Schur polynomial, Littlewood–Richardson coefficient |
| $S = \mathbb{Z}[\mathrm{T}^*]$, $S^W$ | Polynomial ring, invariants; $H^*(BG;\mathbb{Q}) \cong S^W\otimes\mathbb{Q}$ |
| $G/T$, $G/B$ | Flag manifolds; Bruhat cells index by $W$ |
| $EG$, $BG$ | Universal bundle and classifying space; $\pi_n(BG)\cong\pi_{n-1}(G)$ |
| $BU(n)$, $BO(n)$, $BSp(n)$ | Classifying spaces of the classical groups |
| $j : \pi_i(SO)\to\pi_i^s$ | $J$-homomorphism, source the stable homotopy of *Stable Homotopy Theory* |

## Further Reading

- Armand Borel, *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts* (Annals of Mathematics 57, 1953), for the transgression theorem and the cohomology of homogeneous spaces.
- Armand Borel, *Sur l'homologie et la cohomologie des groupes de Lie compacts connexes* (American Journal of Mathematics 76, 1954), for the absence of odd torsion and the structure of $H^*(G)$.
- Raoul Bott, *The Stable Homotopy of the Classical Groups* (Annals of Mathematics 70, 1959), for Bott periodicity and the homotopy of the classical groups.
- Raoul Bott and Loring W. Tu, *Differential Forms in Algebraic Topology* (Springer, 1982), for the Mayer–Vietoris and Gysin computations and the cohomology of Grassmannians.
- Phillip Griffiths and Joseph Harris, *Principles of Algebraic Geometry* (Wiley, 1978), for Schubert calculus, the Schubert varieties and the splitting principle.
- William Fulton, *Young Tableaux* (Cambridge University Press, 1997), for the Littlewood–Richardson rule and its use in the cohomology of Grassmannians.
- John W. Milnor and James D. Stasheff, *Characteristic Classes* (Princeton University Press, 1974), for the classifying spaces and the universal classes.
- Allen Hatcher, *Algebraic Topology* (Cambridge University Press, 2002), for the spectral sequences and the homology of the classical groups.
