# __The Polynomial Maps of $\mathbb{C}^{2}$__

## Introduction

This article treats the iteration of polynomial maps $F:\mathbb C^{2}\to\mathbb C^{2}$: the filled Julia set, the Julia set, the Fatou set, the degree growth and the dynamical degree, the Hénon maps cited to Duo-Complex Numbers, and the exceptional case of polynomial automorphisms. The space is *The Complex Two-Dimensional Space*; the automorphisms are *The Affine and Polynomial Automorphisms of $\mathbb{C}^{2}$*; the Hénon maps are *The Hénon Maps* in Duo-Complex Numbers. The general theory is *Complex Dynamics in Several Variables* and *Polynomial Automorphisms*.

**Iteration of a polynomial map in two complex variables produces filled Julia sets; for a Hénon map the degree grows exponentially, while for an elementary automorphism it grows polynomially.**

## Iteration and Julia Sets

**The filled Julia set is the set of points with bounded orbit; the Julia set is its boundary.**

**Definition.** Let $F:\mathbb C^{2}\to\mathbb C^{2}$ be a polynomial map and $F^{n}$ its $n$-fold iterate. The **filled Julia set** is
$$
K(F)=\{Q\in\mathbb C^{2}:\{F^{n}(Q)\}_{n\ge0}\text{ is bounded}\},
$$
the **Julia set** is $J(F)=\partial K(F)$, and the **Fatou set** is $\mathbb C^{2}\setminus J(F)$.

**Proposition (basic properties).** $K(F)$ is closed; if the leading homogeneous part of $F$ vanishes only at $0$, then $K(F)$ is compact. The Julia set $J(F)$ is closed and completely invariant under $F$ and $F^{-1}$ in the sense of the dynamics, and $F$ is continuous on $\mathbb C^{2}$.

*Proof.* Bounded orbits form a closed set by continuity; compactness follows from the growth estimate for large $\lVert Q\rVert$; complete invariance follows from the definition.

## Degree Growth and the Dynamical Degree

**For an automorphism of $\mathbb C^{2}$ the degree sequence $d_{n}=\deg F^{n}$ satisfies a linear recurrence; the dynamical degree is its exponential growth rate.**

**Definition.** For a polynomial automorphism $F$ of $\mathbb C^{2}$ let $d_{n}=\deg F^{n}$; the **dynamical degree** is
$$
\lambda(F)=\lim_{n\to\infty}d_{n}^{1/n}.
$$

**Theorem (the degree sequence).** For a polynomial automorphism $F$ of $\mathbb C^{2}$ the sequence $d_{n}$ satisfies a linear recurrence with constant coefficients, and the dynamical degree $\lambda(F)$ is a real algebraic number. For a Hénon map the growth is exponential, $d_{n}=d^{n}$ for the degree $d$ of the map; for an elementary automorphism the growth is polynomial.

*Proof.* The degree is the degree of the pullback on the hyperplane class of the compactification; the induced linear map on the Picard group has finite dimension, so its powers satisfy a linear recurrence; the growth rate is its spectral radius. A Hénon map has degree $d$ and $d_{n}=d^{n}$; an elementary (triangular) automorphism has polynomially growing iterates.

## Summary

- The filled Julia set $K(F)$ is the set of points with bounded orbit; the Julia set is $J(F)=\partial K(F)$ and the Fatou set its complement.
- The degree sequence $d_{n}=\deg F^{n}$ of a polynomial automorphism satisfies a linear recurrence, giving a dynamical degree $\lambda(F)$ that is a real algebraic number.
- Hénon maps have exponential degree growth $d_{n}=d^{n}$; elementary automorphisms have polynomial degree growth.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the space.
- [The Hénon Maps](the-henon-maps.html), for the Hénon maps.
- [The Affine and Polynomial Automorphisms of $\mathbb{C}^{2}$](the-affine-and-polynomial-automorphisms-of-c2.html), for the automorphisms.
- *Complex Dynamics in Several Variables*, for the general theory.
