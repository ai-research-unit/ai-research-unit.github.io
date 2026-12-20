# __The Polynomial Maps of $\mathbb{C}^{3}$__

## Introduction

This article treats the iteration and dynamics of polynomial maps $F:\mathbb C^{3}\to\mathbb C^{3}$: the degree growth, the filled Julia set and the Julia set, the Fatou set, the Hénon maps of $\mathbb C^{2}$ cited for comparison, and the exceptional behaviour of polynomial automorphisms such as the Nagata automorphism. The space is *The Complex Three-Dimensional Space*; the automorphisms are *The Affine and Polynomial Automorphisms of $\mathbb{C}^{3}$*; the two-dimensional model is *The Polynomial Maps of $\mathbb{C}^{2}$* and *The Hénon Maps* in Duo-Complex Numbers. The general theory is *Complex Dynamics in Several Variables*.

**Iteration of a polynomial map in three complex variables produces filled Julia sets; for polynomial automorphisms of $\mathbb C^{3}$ the degree growth is controlled by the dynamical degree, and the Nagata automorphism has degree growth of polynomial type.**

## Iteration, Filled Julia Sets and the Julia Set

**The filled Julia set is the set of points with bounded orbit; the Julia set is its boundary.**

**Definition.** Let $F:\mathbb C^{3}\to\mathbb C^{3}$ be a polynomial map and write $F^{n}$ for its $n$-fold iterate. The **filled Julia set** is
$$
K(F)=\{Q\in\mathbb C^{3}:\{F^{n}(Q)\}_{n\ge0}\ \text{is bounded}\},
$$
and the **Julia set** is $J(F)=\partial K(F)$. The **Fatou set** is the complement of $J(F)$ in $\mathbb C^{3}$.

**Proposition (basic properties).** $K(F)$ is closed, and if the leading homogeneous part of $F$ has no common zero on the sphere at infinity, then $K(F)$ is compact; $J(F)$ is closed and completely invariant, and $F$ is continuous on $\mathbb C^{3}$.

*Proof.* Bounded orbits form a closed set by continuity; compactness follows from the growth estimate for large $\lVert Q\rVert$ when the leading part vanishes only at $0$; complete invariance follows from the definition.

## Degree Growth and the Dynamical Degree

**For a polynomial map of degree $d\ge2$, the generic degree of $F^{n}$ is $d^{n}$ unless cancellations occur; for automorphisms of $\mathbb C^{3}$ the degree sequence has its own dynamics.**

**Definition.** For a polynomial automorphism $F$ of $\mathbb C^{3}$ let $d_{n}=\deg F^{n}$; the **dynamical degree** is
$$
\lambda(F)=\lim_{n\to\infty}d_{n}^{1/n}.
$$

**Theorem (the degree sequence).** For a polynomial automorphism $F$ of $\mathbb C^{3}$ there are constants $C>0$ and $\lambda\ge1$ with $d_{n}\le C\lambda^{n}$; the dynamical degree $\lambda(F)$ is a real algebraic number. For a regular polynomial automorphism, $d_{n}$ grows exponentially and $\lambda(F)$ is the spectral radius of an induced linear map on the cohomology of the compactification; for an elementary automorphism, and for the Nagata automorphism, the growth is polynomial.

*Proof.* The degree is the degree of the pullback on the hyperplane class of the projective compactification; iterating $F$ multiplies the corresponding action, and the growth rate is bounded by the spectral radius of the induced linear map on cohomology. Regularity gives the exact exponential rate; an elementary automorphism is triangular, so its iterates have polynomially growing degree.

**Remark (the Nagata automorphism).** The Nagata automorphism $N(x,y,z)=(x-2y\Delta-z\Delta^{2},y+z\Delta,z)$, $\Delta=y^{2}+xz$, is wild and has degree $5$; its iterates have degree growing only linearly, because $N$ is a time-one map of a locally nilpotent derivation and hence unipotent in the appropriate sense. This illustrates that non-tame behaviour (wildness) does not force exponential degree growth.

## Summary

- The filled Julia set $K(F)$ is the set of points with bounded orbit; the Julia set is $J(F)=\partial K(F)$ and the Fatou set is its complement.
- The degree sequence $d_{n}=\deg F^{n}$ defines the dynamical degree $\lambda(F)=\lim d_{n}^{1/n}$; for regular automorphisms it is the spectral radius of the action on the compactification's cohomology.
- The Nagata automorphism is a wild automorphism of degree $5$ whose iterates have linearly growing degree.

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space.
- [The Affine and Polynomial Automorphisms of $\mathbb{C}^{3}$](the-affine-and-polynomial-automorphisms-of-c3.html), for the Nagata automorphism.
- [The Polynomial Maps of $\mathbb{C}^{2}$](the-polynomial-maps-of-c2.html), for the two-dimensional model.
- *Complex Dynamics in Several Variables*, for the general theory.
