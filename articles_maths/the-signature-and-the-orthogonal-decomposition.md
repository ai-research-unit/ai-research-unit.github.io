# __The Signature and the Orthogonal Decomposition__

## Introduction

The signature of the norm $N^{-}$ on the material sector, the orthogonal decomposition of the sector, the hyperbolic planes and the Witt index are the classical invariants of the quadratic form. This article collects the statements for $N^{-}$ and their relation to the definite form $H^{-}$, with the standard references in the corpus. It assumes $N^{-}$ non-degenerate; the radical case is reduced by passing to the quotient. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $V=A^{-}$, $\dim_{\mathbb R}V=m$, and $N$ is a non-degenerate quadratic form on $V$ with polar form $b_N$. An orthogonal basis is a basis $e_i$ with $b_N(e_i,e_j)=0$ for $i\neq j$. The orthogonal complement of a subspace $W$ is $W^{\perp}=\{v\in V:b_N(v,w)=0\ \text{for all}\ w\in W\}$.

## Inertia and Signature

**Theorem (Sylvester's law of inertia).** There is an orthogonal basis of $V$ in which
$$
N(x)=\sum_{i=1}^{p}x_i^{2}-\sum_{j=p+1}^{m}x_j^{2},
\qquad p+q=m.
$$
The pair $(p,q)$ does not depend on the basis; it is the **inertia** of $N$, and $p-q$ is the **signature**. Equivalently, $p$ is the maximal dimension of a subspace on which $N$ is positive definite, and $q$ the maximal dimension on which it is negative definite.

The inertia of $H^{-}$ is $(m,0)$ because $H$ is positive definite. The inertia of $N^{-}$ is the restriction of the algebra norm to the sector; in the biquaternion instance it is $(3,1)$.

## Orthogonal Decomposition

**Proposition (non-degenerate subspaces).** If $W\subseteq V$ is non-degenerate for $b_N$, then $V=W\oplus W^{\perp}$ and $W^{\perp}$ is non-degenerate. If $W$ is degenerate, then $W\cap W^{\perp}=\operatorname{rad}(W)$ is non-zero and $V\neq W\oplus W^{\perp}$.

The decomposition into the positive and negative definite parts is not canonical as a pair of subspaces: Sylvester's theorem gives the existence of a decomposition $V=V_{+}\oplus V_{-}$ with $N$ positive on $V_{+}$ and negative on $V_{-}$ of dimensions $p,q$, but the subspaces are not unique. The two numbers $p,q$ are the invariants.

**The hyperbolic plane.** A two-dimensional non-degenerate subspace of signature $(1,1)$ is a **hyperbolic plane**. In a hyperbolic basis $u,v$ with $N(u)=N(v)=0$ and $b_N(u,v)\neq0$, the form is a non-zero multiple of $x_1x_2$. Every non-degenerate real quadratic form of signature $(p,q)$ is an orthogonal sum of $\min(p,q)$ hyperbolic planes and $|p-q|$ definite lines; equivalently, it can also be written as $p$ positive lines and $q$ negative lines. The hyperbolic form and its Witt index are [The Hyperbolic Form and the Witt Index](the-hyperbolic-form-and-the-witt-index.html).

## The Witt Index

A **totally isotropic** subspace is a subspace $W$ with $N|_W=0$ (equivalently $b_N|_W=0$). The **Witt index** of $V$ is the maximal dimension of a totally isotropic subspace. For a non-degenerate real quadratic form of signature $(p,q)$,
$$
\operatorname{Wit}(V,N)=\min(p,q).
$$
The isotropic cone $\{N=0\}$ is the union of the maximal isotropic subspaces; its topology is [The Topology of the Null Cone](the-topology-of-the-null-cone.html).

**Witt's theorem.** Two isometric subspaces of a non-degenerate quadratic space are carried to each other by an isometry of the whole space; the isometry group is transitive on the maximal isotropic subspaces and on the non-degenerate subspaces of a given type. The orthogonal group and the orbits are [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html).

## The Two Forms Together

The pair $(N^{-},H^{-})$ with $H^{-}$ positive definite defines an $H$-self-adjoint operator $T=(H^{-})^{-1}N^{-}$ when $N^{-}$ is represented by its Gram matrix relative to $H^{-}$. Its eigenvalues are real and its eigenvectors are $H$-orthogonal; the inertia of $N^{-}$ is the number of positive and negative eigenvalues of $T$. Since $T$ is self-adjoint for the positive definite form $H$, the pair is simultaneously diagonalisable over $\mathbb R$ in an $H$-orthogonal basis. The relation of $T$ to the two quadratics and to the sectors is [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html).

## Summary

A non-degenerate quadratic form $N$ on the material sector has an inertia $(p,q)$ independent of the orthogonal basis; $N$ has signature $p-q$ and is definite exactly when $pq=0$. $H^{-}$ has inertia $(m,0)$. A non-degenerate subspace splits its orthogonal complement; a hyperbolic plane has signature $(1,1)$; the Witt index of a real form of signature $(p,q)$ is $\min(p,q)$. The pair $(N,H)$ defines the $H$-self-adjoint operator $T=H^{-1}N$ whose positive and negative eigenvalues count the inertia.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(p,q)$ | inertia of $N$ |
| $p-q$ | signature |
| $W^{\perp}$ | orthogonal complement for $b_N$ |
| $\operatorname{Wit}(V,N)$ | Witt index |
| $T=H^{-1}N$ | $H$-self-adjoint operator of the pair |

## Further Reading

- [Real Forms and the Signature](real-forms-and-the-signature.html). Classification of real forms by inertia.
- [The Hyperbolic Form and the Witt Index](the-hyperbolic-form-and-the-witt-index.html). Hyperbolic planes and Witt index.
- [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html). Restrictions and radicals.
- [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html). Witt's theorem and the orbits.
