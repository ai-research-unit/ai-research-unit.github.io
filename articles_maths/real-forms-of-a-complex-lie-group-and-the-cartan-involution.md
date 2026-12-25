
# __Real Forms of a Complex Lie Group and the Cartan Involution__

## Introduction

A complex Lie group has many real Lie groups with the same complexification, and the passage from the complex object to its real forms is governed by an anti-linear involution, the **conjugation**. On a real form of a complex semisimple group there is a second involution, the **Cartan involution**, characterised by the positivity of the twisted Killing form; its fixed subgroup is a maximal compact subgroup, and the quotient is the symmetric space of the group. The classification of the real forms is the classification of the conjugations, equivalently of the Cartan involutions, and it is the first place at which an involution on the elements organises an entire structure theory.

This article treats real forms of a complex Lie group and the Cartan involution, with the classification and the symmetric space they determine. It is the first article of the `- * Theory` group of the category; the structure of a complex Lie group is from *Lie Groups* and *Real Forms of a Complex Lie Algebra*, the symmetric decomposition and the maximal compact subgroup are *The Cartan Decomposition and the Cartan Involution* below, and the analytic consequences are *Unitary Representations of a Lie Group* and *Hermitian Lie Groups and the Bounded Domain*.

The article assumes the real and the complex Lie group, the complexification of a real Lie algebra and the relation between a Lie group and its algebra from *Lie Groups* and *The Lie Correspondence and the Adjoint Representation*, the semisimple structure, the Killing form and the root data from *Structure of Lie Algebras* and *Root Systems and Classification*, and the elementary theory of involutions from *Involutive Groups* and *Graded Lie Algebras with an Involution*. The symmetric space is treated here as the homogeneous space $G/K$ with the involution that defines it; its curvature, its geodesics and its metric as objects belong to the geometry of Part IV, and its harmonic analysis to the later articles of this category.

## Complexifications and Real Forms

### The Complexification

**Definition.** Let $\mathfrak{g}$ be a real Lie algebra. Its **complexification** is $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}\otimes_{\mathbb{R}}\mathbb{C}$, with the bracket extended by complex bilinearity; it is a complex Lie algebra with $\dim_{\mathbb{C}}\mathfrak{g}_{\mathbb{C}} = \dim_{\mathbb{R}}\mathfrak{g}$, and the map $X\mapsto X\otimes1$ is an isomorphism $\mathfrak{g}\to\mathfrak{g}_{\mathbb{C}}$ of real Lie algebras onto a real subspace.

**Definition.** Let $G$ be a real Lie group and $\mathfrak{g}$ its Lie algebra. A **complexification** of $G$ is a complex Lie group $G_{\mathbb{C}}$ with a homomorphism $G \to G_{\mathbb{C}}$ whose differential identifies $\mathfrak{g}_{\mathbb{C}}$ with $\mathfrak{g}\otimes_{\mathbb{R}}\mathbb{C}$. A complexification exists locally always and globally when $G$ is simply connected, and it is unique up to isomorphism in the simply connected case.

**Definition.** Let $\mathfrak{g}_{\mathbb{C}}$ be a complex Lie algebra. A **real form** of $\mathfrak{g}_{\mathbb{C}}$ is a real Lie subalgebra $\mathfrak{g}$ with $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}\oplus i\mathfrak{g}$ as real vector spaces, equivalently $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}\otimes_{\mathbb{R}}\mathbb{C}$. A real form of a complex Lie group $G_{\mathbb{C}}$ is a real Lie subgroup $G$ whose Lie algebra is a real form and such that the multiplication $G\times G\to G_{\mathbb{C}}$ complexifies to an isomorphism of a neighbourhood.

### The Conjugation

**Definition.** Let $\mathfrak{g}_{\mathbb{C}}$ be a complex Lie algebra. A **conjugation** is an anti-linear involutive automorphism $\sigma$, that is a map with $\sigma(\lambda X + \mu Y) = \bar\lambda\,\sigma(X) + \bar\mu\,\sigma(Y)$, $\sigma([X,Y]) = [\sigma X, \sigma Y]$ and $\sigma^2 = \operatorname{id}$.

**Theorem (real forms and conjugations).** The assignment $\sigma \mapsto \mathfrak{g}^{\sigma} = \{X : \sigma X = X\}$ is a bijection from the conjugations of $\mathfrak{g}_{\mathbb{C}}$ onto the real forms of $\mathfrak{g}_{\mathbb{C}}$, with inverse $\mathfrak{g}\mapsto \sigma$, where $\sigma$ is the anti-linear extension of the identity of $\mathfrak{g}$ by complex conjugation on the scalar.

*Proof.* If $\sigma$ is a conjugation, then $\mathfrak{g}^{\sigma}$ is a real subspace closed under the bracket, and every $Z \in \mathfrak{g}_{\mathbb{C}}$ is $X + iY$ with $X = \frac12(Z + \sigma Z)$ and $Y = \frac{1}{2i}(Z - \sigma Z)$ in $\mathfrak{g}^{\sigma}$, so $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}^{\sigma}\oplus i\mathfrak{g}^{\sigma}$. Conversely, a real form $\mathfrak{g}$ with $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}\oplus i\mathfrak{g}$ determines the anti-linear map fixing $\mathfrak{g}$ pointwise and negating $i\mathfrak{g}$, which is involutive, additive and multiplicative for the bracket by linearity.

**Corollary.** Two real forms $\mathfrak{g}$ and $\mathfrak{g}'$ are **equivalent** — conjugate by an automorphism of $\mathfrak{g}_{\mathbb{C}}$ — exactly when their conjugations are conjugate by an automorphism of $\mathfrak{g}_{\mathbb{C}}$; the classification of the real forms is therefore the classification of the conjugations up to conjugacy.

*Proof.* An automorphism $\digamma_{\mathrm{map}}$ of $\mathfrak{g}_{\mathbb{C}}$ carries the conjugation $\sigma$ to $\digamma_{\mathrm{map}}\sigma\digamma_{\mathrm{map}}^{-1}$, whose fixed algebra is $\digamma_{\mathrm{map}}(\mathfrak{g}^{\sigma})$; the correspondence is bijective.

## The Cartan Involution

### The Twisted Form

**Definition.** Let $\mathfrak{g}$ be a real semisimple Lie algebra and $B$ its Killing form. An **involution** is an automorphism $\mathrm{J}$ of $\mathfrak{g}$ with $\mathrm{J}^2 = \operatorname{id}$. It is a **Cartan involution** when the **twisted form**

$$
B_\mathrm{J}(X,Y) = -B(X,\mathrm{J} Y)
$$

is positive definite.

**Definition.** The **Cartan decomposition** is the eigenspace decomposition

$$
\boxed{\;\mathfrak{g} = \mathfrak k\oplus\mathfrak p, \qquad \mathfrak k = \{X : \mathrm{J} X = X\}, \quad \mathfrak p = \{X : \mathrm{J} X = -X\}\;} .
$$

Its structure — the bracket relations, the maximal compact subgroup and the global decomposition of the group — is the subject of *The Cartan Decomposition and the Cartan Involution*, and the present article uses the definition and the existence.

**Theorem (existence and conjugacy).** Every real semisimple Lie algebra has a Cartan involution, and any two Cartan involutions are conjugate by an inner automorphism. The fixed algebra $\mathfrak k$ is a maximal compactly embedded subalgebra, and the form $B_\mathrm{J}$ is invariant under $\mathrm{J}$ and positive definite on $\mathfrak{g}$.

*Proof (sketch).* The existence is proved by writing the automorphism group as the fixed set of a Cartan involution of a larger algebra and using the polar decomposition; the conjugacy is the statement that the positive definite forms of the type $B_\mathrm{J}$ form a single orbit under the adjoint action, which is the convexity of the space of such forms; the positivity on $\mathfrak{g}$ is the definition, and the compactness of $\mathfrak k$ follows from the negative definiteness of $B$ on $\mathfrak k$.

**Corollary.** On a compact real form $\mathfrak k$ the Killing form is negative definite, and the identity is a Cartan involution; conversely a semisimple algebra with negative definite Killing form is compact and the identity is its Cartan involution.

*Proof.* The form $B_\mathrm{J}$ for $\mathrm{J} = \operatorname{id}$ is $-B$, which is positive definite exactly when $B$ is negative definite; the characterisation of compactness by the negative definiteness of the Killing form is that of *Structure of Lie Algebras*.

### The Compact Real Form

**Theorem (the compact form is unique).** A complex semisimple Lie algebra has exactly one real form up to conjugacy whose Killing form is negative definite, the **compact real form**; every real form $\mathfrak{g}$ has a Cartan involution $\mathrm{J}$, and the subalgebra $\mathfrak k\oplus i\mathfrak p$ of $\mathfrak{g}_{\mathbb{C}}$ is a compact real form.

*Proof.* The algebra $\mathfrak k\oplus i\mathfrak p$ is closed under the bracket because $[\mathfrak k,\mathfrak p]\subseteq\mathfrak p$ and $[\mathfrak p,\mathfrak p]\subseteq\mathfrak k$, and on it $B$ is negative definite: on $\mathfrak k$ it is so by the compactness of $\mathfrak k$ and on $i\mathfrak p$ it is the negative of the positive form $B_\mathrm{J}$. Uniqueness is the conjugacy of the Cartan involutions.

## The Classification

### The Classification of the Real Forms

**Theorem (classification).** Let $\mathfrak{g}_{\mathbb{C}}$ be a complex semisimple Lie algebra and $\mathfrak{g}_u$ its compact real form. The real forms of $\mathfrak{g}_{\mathbb{C}}$ are in bijection with the conjugacy classes of involutions of $\mathfrak{g}_u$, under the assignment $\mathfrak{g} = \{X \in \mathfrak{g}_u : \mathrm{J}(\bar X) = X\}$ to a Cartan involution $\mathrm{J}$ read on $\mathfrak{g}_u$.

*Proof.* A real form $\mathfrak{g}$ has a Cartan involution $\mathrm{J}$ and a compact form $\mathfrak k\oplus i\mathfrak p = \mathfrak{g}_u$; the involution $\mathrm{J}$ extends to a complex-linear involution of $\mathfrak{g}_{\mathbb{C}}$ commuting with the conjugation, hence restricts to an involution of $\mathfrak{g}_u$; conversely an involution $\mathrm{J}$ of $\mathfrak{g}_u$ extended complex-linearly and composed with the conjugation of $\mathfrak{g}_u$ produces an anti-linear involution whose fixed algebra is the real form. The two assignments are inverse, and conjugacy corresponds to conjugacy.

**Corollary (the classification is finite).** There are finitely many real forms of a complex semisimple Lie algebra, one for each conjugacy class of involutions of the compact form, and the classification is read in the root data as the **Satake diagrams**, the Dynkin diagram with the vertices fixed by the involution and the arrows recording the restricted root data.

*Proof.* An involution of a compact semisimple algebra is determined by its restriction to a maximal torus and its action on the roots; the fixed subalgebra and the restricted root system are the data of the Satake diagram, and the combinatorial classification of the diagrams is that of *Root Systems and Classification*.

### The Symmetric Space

**Definition.** Let $\mathfrak{g} = \mathfrak k\oplus\mathfrak p$ be the Cartan decomposition. The **symmetric space** attached to $\mathfrak{g}$ is the homogeneous space $G/K$, where $K$ is the connected subgroup with algebra $\mathfrak k$ and $G$ is a corresponding Lie group; it is a Riemannian symmetric space when the form $B_\mathrm{J}$ is transported to the tangent space $T_{eK}G/K \cong \mathfrak p$.

**Theorem.** The symmetric space $G/K$ has an involutive geodesic symmetry at each point, the curvature tensor at the base point is $R(X,Y)Z = -[[X,Y],Z]$ for $X,Y,Z\in\mathfrak p$, and the isotropy representation of $K$ on $\mathfrak p$ is the adjoint action.

*Proof.* The involution $\mathrm{J}$ of $G$ defined by the Cartan involution of the algebra fixes $K$ and induces the geodesic symmetry $gK\mapsto \mathrm{J}(g)K$; the curvature is computed from the Cartan decomposition and the Maurer--Cartan equation, the components of the bracket of two elements of $\mathfrak p$ lying in $\mathfrak k$ and the double commutator being the standard expression. The geometric development — the exponential coordinates, the Weyl group and the restricted root system — belongs to Part IV, and the operator-theoretic counterpart is *The Convolution Operator on a Symmetric Space* of the analysis on groups.

### The Satake Diagram

**Definition.** Let $\mathfrak{g}$ be a real form of the complex semisimple algebra $\mathfrak{g}_{\mathbb{C}}$ with Cartan involution $\mathrm{J}$ and let $\mathfrak{g}_{\mathbb{C}} = \mathfrak k_{\mathbb{C}}\oplus\mathfrak p_{\mathbb{C}}$ be the decomposition of the complexification by $\mathrm{J}$. The **Satake diagram** of $\mathfrak{g}$ is the Dynkin diagram of $\mathfrak{g}_{\mathbb{C}}$ together with the data: a node is **black** when the corresponding root is annihilated by the complexified Cartan subalgebra of $\mathfrak k$, and two nodes are joined by an arrow when the corresponding roots are exchanged by the involution of the diagram induced by $\mathrm{J}$.

**Theorem.** Two real forms of $\mathfrak{g}_{\mathbb{C}}$ are isomorphic if and only if their Satake diagrams coincide after the symmetries of the diagram, and the real form is determined by its Satake diagram; the number of the white nodes is the restricted rank of the real form, that is the dimension of a maximal abelian subspace of $\mathfrak p$.

*Proof.* The Satake diagram records the conjugacy class of the conjugation and therefore the real form; the reconstruction of the form from the diagram is the standard construction in which the black nodes generate the compact part and the arrows encode the involution on the roots. The rank statement is the identification of the restricted roots with the roots on the white nodes.

### The Split and the Quasi-Split Forms

**Definition.** A real form is **split** when it has a Cartan subalgebra contained in $\mathfrak p$, equivalently when no root is compact and the restricted rank is maximal; it is **quasi-split** when the only compact simple factor of $\mathfrak k$ is the centre of the complexification, equivalently when all the black nodes of the Satake diagram are isolated; and it is **compact** when all the nodes are black, equivalently when $\mathfrak p = 0$ and the form is compact.

**Theorem.** Every complex semisimple algebra has a unique split real form up to isomorphism, and the compact form is the other extreme; the intermediate real forms are interpolated by the Satake diagrams, the split form having all nodes white and the compact form all nodes black.

*Proof.* The uniqueness of the split form is the classification of the real forms with a maximal non-compact Cartan subalgebra; the interpolation statement is read from the diagram, and the compact form is determined by the negative definiteness of the Killing form.

### The Involutions of the Compact Form

**Theorem.** Let $\mathfrak k$ be the compact real form of $\mathfrak{g}_{\mathbb{C}}$. Then the real forms of $\mathfrak{g}_{\mathbb{C}}$ are in bijection with the conjugacy classes of the involutions of $\mathfrak k$, the real form of an involution $\tau$ being the fixed algebra of the conjugation $\sigma$ on $\mathfrak{g}_{\mathbb{C}}$ that is $+\operatorname{id}$ on $\mathfrak k^{\tau}$ and $-\operatorname{id}$ on the orthogonal complement of $\mathfrak k^{\tau}$ in $\mathfrak k$ extended by the antilinearity; the maximal compact subalgebra of the real form is $\mathfrak k^{\tau}$.

*Proof.* An involution of the compact form extends to a conjugation of the complexification, and two involutions give isomorphic real forms exactly when they are conjugate; the maximal compact subalgebra is the fixed set, which is compactly embedded by the compactness of $\mathfrak k$. The proof is in the references.

## Examples

### The Algebra of Rank One

For $\mathfrak{g}_{\mathbb{C}} = \mathrm{sl}_2(\mathbb{C})$ the real forms are $\mathrm{su}(2)$ (compact, the Killing form negative definite), $\mathrm{sl}_2(\mathbb{R})$ (the form $\mathfrak k\oplus\mathfrak p$ with $\mathfrak k = \mathrm{so}(2)$ and $\mathfrak p$ two-dimensional), and $\mathrm{su}(1,1)\cong\mathrm{sl}_2(\mathbb{R})$; the Cartan involution of $\mathrm{sl}_2(\mathbb{R})$ is $\mathrm{J}(X) = -X^t$ on the traceless matrices, whose fixed set is $\mathrm{so}(2)$ and whose symmetric space is the hyperbolic plane of Part IV.

### The Orthogonal Algebras

For $\mathfrak{g}_{\mathbb{C}} = \mathrm{so}(N,\mathbb{C})$ the real forms are $\mathrm{so}(n,m)$ with $n+m = N$, up to the order of the two numbers; the Cartan involution is $\mathrm{J}(X) = -X^t$ with respect to the standard nondegenerate form of signature $(n,m)$, the fixed algebra is $\mathrm{so}(n)\oplus\mathrm{so}(m)$ and the symmetric space is the Grassmannian of the $n$-planes of definite parity, the geometry of which belongs to Part IV.

### The Compact Forms

A compact real form has no non-trivial symmetric space of the type above: the Cartan involution is the identity, $\mathfrak p = 0$, and $G/K$ is a point; the compact case is the boundary case of the classification, and its representation theory is *Unitary Representations of a Lie Group*.

## Summary

A real form of a complex Lie algebra $\mathfrak{g}_{\mathbb{C}}$ is a real subalgebra $\mathfrak{g}$ with $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}\oplus i\mathfrak{g}$, and the real forms are in bijection with the anti-linear involutions, the conjugations, by $\mathfrak{g} = \mathfrak{g}^{\sigma}$; equivalently they are classified up to equivalence by the conjugacy classes of the conjugations. A real semisimple algebra carries a **Cartan involution** $\mathrm{J}$, an automorphism of order two for which the twisted Killing form $B_\mathrm{J}(X,Y) = -B(X,\mathrm{J} Y)$ is positive definite; any two Cartan involutions are conjugate by an inner automorphism, the fixed algebra $\mathfrak k$ is a maximal compactly embedded subalgebra, and $\mathfrak{g} = \mathfrak k\oplus\mathfrak p$ is the Cartan decomposition. The compact real form is the unique one with negative definite Killing form, and the general real form is obtained from it by an involution of the compact form; the classification is the finite list of conjugacy classes of such involutions, read as the Satake diagrams. The pair $(\mathfrak{g},\mathrm{J})$ determines the symmetric space $G/K$, whose geodesic symmetries are the involutions and whose curvature at the base point is the double bracket on $\mathfrak p$; the geometric development of the symmetric space belongs to Part IV and its harmonic analysis to the later articles of this category.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}\otimes_{\mathbb{R}}\mathbb{C}$ | the complexification of a real Lie algebra |
| $\sigma$ | a conjugation, an anti-linear involutive automorphism |
| $\mathfrak{g}^{\sigma} = \{X : \sigma X = X\}$ | the real form fixed by a conjugation |
| $B$ | the Killing form |
| $\mathrm{J}$ | a Cartan involution, an automorphism with $\mathrm{J}^2 = \operatorname{id}$ |
| $B_\mathrm{J}(X,Y) = -B(X,\mathrm{J} Y)$ | the twisted form, positive definite |
| $\mathfrak{g} = \mathfrak k\oplus\mathfrak p$ | the Cartan decomposition |
| $\mathfrak k$ | the fixed algebra, a maximal compactly embedded subalgebra |
| $\mathfrak{g}_u = \mathfrak k\oplus i\mathfrak p$ | the compact real form of $\mathfrak{g}_{\mathbb{C}}$ |
| Satake diagram | the root datum of a real form |
| $G/K$ | the symmetric space, with curvature $R(X,Y)Z = -[[X,Y],Z]$ |

## Further Reading

- Sigurdur Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces* (American Mathematical Society, 2001), for the Cartan involution, the real forms and the symmetric space.
- Anthony W. Knapp, *Lie Groups Beyond an Introduction* (Birkhäuser, second edition, 2002), for the classification of the real forms, the Cartan involution and the Satake diagrams.
- Shoshichi Kobayashi and Katsumi Nomizu, *Foundations of Differential Geometry*, Volume II (Wiley, 1969), for the symmetric spaces and their curvature.
- V. S. Varadarajan, *Lie Groups, Lie Algebras, and Their Representations* (Springer, 1984), for the structure of real semisimple Lie algebras and the Cartan involution.
- Nicolas Bourbaki, *Lie Groups and Lie Algebras*, Chapters 4--6 (Springer, 2002), for the root data, the involutions and the classification.
