# __The Orthogonal Group and the Orbits on the Level Sets__

## Introduction

For a non-degenerate quadratic form $N$ on the material sector $A^{-}$ of signature $(p,q)$, the group of linear isometries acts on the level sets of $N$. Witt's theorem classifies the orbits: on the non-zero null cone there is one orbit, and on each non-zero hyperboloid $N=c$ there is one orbit. This article collects the group, the reflection theorem, the orbits and the relation to hyperbolic pairs; it complements [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html) and [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $V=A^{-}$, $\dim_{\mathbb R}V=m$, $N$ a non-degenerate quadratic form of inertia $(p,q)$ with polar form $b$. The **orthogonal group** is
$$
\mathrm O(V,N)=\{g\in\mathrm{GL}(V):N(gx)=N(x)\ \text{for all}\ x\in V\}.
$$
The positive definite form $H^{-}$ has its own orthogonal group $\mathrm O(V,H)$, compact of dimension $m(m-1)/2$; the two groups are distinct unless $N$ is proportional to $H^{-}$.

## Reflections and Generation

For $v\in V$ with $N(v)\neq0$, the **reflection** in the hyperplane $v^{\perp}$ is
$$
s_v(x)=x-\frac{2b(x,v)}{N(v)}v.
$$
It is an isometry of $N$ with $\det s_v=-1$ and $s_v^{2}=1$.

**Theorem (Cartan–Dieudonné).** Every isometry $g\in\mathrm O(V,N)$ is a product of at most $m$ reflections $s_v$ with $N(v)\neq0$.

**Corollary (components).** The determinant $\det:\mathrm O(V,N)\to\{\pm1\}$ is a homomorphism onto $\{\pm1\}$. The identity component is $\mathrm O^{0}(V,N)=\mathrm{SO}^{0}(V,N)\subseteq\mathrm{SO}(V,N)=\{g\in\mathrm O(V,N):\det g=1\}$; in the definite case $\mathrm{SO}^{0}=\mathrm{SO}$.
If $N$ is definite, $\mathrm O(V,N)$ has two connected components. If $N$ is indefinite with $p,q>0$, then $\mathrm O(V,N)$ has four connected components; the identity component is the connected group $\mathrm{SO}^{0}(p,q)$.

## Witt's Theorem and the Orbits

**Theorem (Witt).** Let $U,W\subseteq V$ be subspaces and let $\digamma_{\mathrm{map}}:U\to W$ be a linear isomorphism with $N(\digamma_{\mathrm{map}}(x))=N(x)$ for all $x\in U$. Then $\digamma_{\mathrm{map}}$ extends to an isometry $g\in\mathrm O(V,N)$.

**Corollary (orbits on vectors).** Let $S_{c}=\{x\in V:N(x)=c\}$ for $c\in\mathbb R$.

- If $c\neq0$, then $\mathrm O(V,N)$ acts transitively on $S_c$; more precisely, for any $x,y$ with $N(x)=N(y)\neq0$ there is $g\in\mathrm O(V,N)$ with $gx=y$. The stabiliser of a non-isotropic vector is isomorphic to $\mathrm O(V\cap x^{\perp})$, of inertia $(p-1,q)$ if $x$ is positive and $(p,q-1)$ if $x$ is negative.
- If $c=0$ and $x,y\neq0$, then $\mathrm O(V,N)$ acts transitively on the non-zero null cone $\mathcal N\setminus\{0\}$. The stabiliser of a null vector is the parabolic subgroup preserving the isotropic line $\mathbb R x$.
- If $c=0$, the origin is a fixed point; the orbits on $\mathcal N$ are $\{0\}$ and $\mathcal N\setminus\{0\}$.

**Hyperbolic pairs.** A pair $(u,v)$ with $N(u)=N(v)=0$ and $b(u,v)\neq0$ is a **hyperbolic pair**. Witt's theorem implies that $\mathrm O(V,N)$ acts transitively on the hyperbolic pairs with a fixed value of $b(u,v)$, and that every maximal totally isotropic subspace of dimension $r=\min(p,q)$ is carried to every other. The orthogonal complement of a maximal isotropic subspace is a maximal isotropic subspace paired with it; the resulting decomposition $V=U\oplus U'\oplus W$ with $U,U'$ maximal isotropic and $W$ anisotropic of dimension $|p-q|$ is the **Witt decomposition**. The hyperbolic form and the Witt index are [The Hyperbolic Form and the Witt Index](the-hyperbolic-form-and-the-witt-index.html).

## The Level Sets and their Topology

The non-zero level sets are the hyperboloids:
- $S_c$ for $c>0$ is diffeomorphic to $S^{p-1}\times\mathbb R^{q}$ when $p>0$, and is empty when $p=0$;
- $S_c$ for $c<0$ is diffeomorphic to $S^{q-1}\times\mathbb R^{p}$ when $q>0$, and is empty when $q=0$;
- $S_0\setminus\{0\}$ is diffeomorphic to $S^{p-1}\times S^{q-1}\times\mathbb R_{>0}$ when $p,q>0$, and is empty otherwise.

The topology of the null cone and its link are [The Topology of the Null Cone](the-topology-of-the-null-cone.html). The action of the orthogonal group on these level sets is the standard action of $\mathrm O(p,q)$ on the hyperboloids; the orbits coincide with the connected level sets only for the definite case, while for the indefinite case the connected components of a hyperboloid are the orbits of the identity component $\mathrm{SO}^{0}(p,q)$.

## The Orthogonal Group and the Congruence Group

The congruence action of [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html) is $x\mapsto gx\sigma(g)$ with $g$ invertible and $|N(g)|=1$; it acts on $A$ by algebra congruences and preserves $N$ if $N$ is multiplicative. The orthogonal group of this article is the group of linear isometries of the vector space $A^{-}$ for $N$; it need not come from algebra congruences. For a multiplicative $N$, every congruence with $|N(g)|=1$ restricts to an isometry of $N$ on $A^{-}$, giving a homomorphism $G_N\to\mathrm O(A^{-},N)$; its image is the algebraic subgroup of [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html), generally strictly smaller than the full orthogonal group.

## Summary

For a non-degenerate $N$ of inertia $(p,q)$ on the material sector, $\mathrm O(V,N)$ is generated by reflections and has two components when $N$ is definite and four when $N$ is indefinite with $p,q>0$. Witt's theorem gives transitivity on each non-zero level set $N=c$ and on the non-zero null cone; the stabilisers are the orthogonal groups of the orthogonal complements. The action is transitive on maximal isotropic subspaces and on hyperbolic pairs of fixed pairing. The level sets are hyperboloids (spheres times affine spaces), and the non-zero null cone is $S^{p-1}\times S^{q-1}\times\mathbb R_{>0}$ when $p,q>0$. The orthogonal group of the vector space is generally larger than the image of the algebra's congruence group.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathrm O(V,N)$ | linear isometries of $N$ |
| $\mathrm{SO}(V,N)$ | determinant-one subgroup |
| $s_v$ | reflection in $v^{\perp}$ |
| $S_c$ | level set $\{N=c\}$ |
| $\mathcal N$ | null cone $\{N=0\}$ |

## Further Reading

- [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html). Inertia, Witt index and hyperbolic planes.
- [The Hyperbolic Form and the Witt Index](the-hyperbolic-form-and-the-witt-index.html). Hyperbolic pairs and maximal isotropic subspaces.
- [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html). The level sets and their components.
- [The Topology of the Null Cone](the-topology-of-the-null-cone.html). The cone and its link.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The algebraic subgroup.
