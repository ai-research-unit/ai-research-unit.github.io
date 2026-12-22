# __The Null Cones of the Two Sectors__

## Introduction

The null cone of the material sector is the zero set of the norm on $A^{-}$; the null cone of the informational sector is the zero set of the same norm on $A^{+}$. This article defines both cones, states their elementary properties and their dimensions and links, records when an exchange maps one cone onto the other and when the squaring map sends the material cone into the informational one, and computes the cones in the quaternion, split-quaternion, matrix and biquaternion instances. The single-sector cone is [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html) and [The Topology of the Null Cone](the-topology-of-the-null-cone.html); the exchange is [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html); the biquaternion instance is [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The null cones are
$$
\mathcal N^{+}=\{x\in A^{+}\setminus\{0\}:N(x)=0\},\qquad
\mathcal N^{-}=\{x\in A^{-}\setminus\{0\}:N(x)=0\}.
$$
When $N$ is complex-valued, $N(x)=0$ means the complex quadratic form vanishes; the cone is still a real algebraic cone. The polarity of $N$ is $b_{N}(x,y)=\tfrac12(N(x+y)-N(x)-N(y))$.

## Elementary Properties

**Proposition (cones, sectors, intersection).** Each $\mathcal N^{s}$ is a cone: if $x\in\mathcal N^{s}$ and $\lambda\in\mathbb R^{\times}$ then $\lambda x\in\mathcal N^{s}$. Each is contained in its sector, so
$$
\mathcal N^{+}\cap\mathcal N^{-}=\varnothing,\qquad \mathcal N^{+}\cup\mathcal N^{-}\subseteq\{x\in A:N(x)=0\},
$$
and the origin is excluded. If $N$ is real-valued and $N^{\pm}$ is definite, then $\mathcal N^{s}=\varnothing$.

*Proof.* Homogeneity of the quadratic form; disjointness from $A^{+}\cap A^{-}=\{0\}$ and the exclusion of $0$; a definite quadratic form vanishes only at $0$. $\square$

**Proposition (the common zero sets).** For each $s$, $\mathcal N^{s}\cap\{x:H(x)=0\}=\varnothing$, because $H$ is positive definite. The common zero set of $N^{s}$ and $H^{s}$ is $\{0\}$; the common zero set of all four restricted forms, when the companions exist, is discussed in [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html).

*Proof.* $H(x)=0$ with $x\ne0$ is impossible for a positive definite form. $\square$

## Dimension, Link and Components

**Proposition (non-degenerate restriction).** Assume (N-iso) with $N$ real-valued and non-degenerate. Then $N^{\pm}$ is non-degenerate on $A^{s}$ of inertia $(p_{s},q_{s})$, and
- if $p_{s}=0$ or $q_{s}=0$, the sector is definite and $\mathcal N^{s}=\varnothing$;
- if $p_{s}\ge1$ and $q_{s}\ge1$, then $\mathcal N^{s}$ is a quadric cone of dimension $\dim A^{s}-1$, with singular set $\{0\}$ in the closure, and its link at the origin is
$$
\mathcal N^{s}\cap\{H^{s}=1\}\cong S^{p_{s}-1}\times S^{q_{s}-1}.
$$
The number of connected components of the link is $1$ when $p_{s},q_{s}\ge2$, $2$ when exactly one of $p_{s},q_{s}$ equals $1$ and the other is at least $2$, and $4$ when $p_{s}=q_{s}=1$.

*Proof.* The restriction and the inertia are [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html); in an orthogonal basis of signature $(p,q)$ the zero set is $\sum_{i=1}^{p}u_{i}^{2}=\sum_{j=1}^{q}v_{j}^{2}$, which is a cone over $S^{p-1}\times S^{q-1}$ after normalising $\sum u_{i}^{2}+\sum v_{j}^{2}=1$; the product of spheres is connected when both factors are connected, that is for $p,q\ge2$, and $S^{0}$ has two points when a factor is the $0$-sphere. $\square$

**Remark (the degenerate case).** Without (N-iso) the restriction $N^{\pm}$ can be degenerate; then $\operatorname{rad}(N^{\pm})\subseteq\{N^{\pm}=0\}$ is a linear subspace of the zero set, and the zero set is a cone over a quadric in a quotient with a vertex containing the radical. This is the situation of a form that mixes the sectors, not a new invariant of the sector.

## The Exchange and the Squaring Map

**Proposition (exchange).** Let $J$ be an exchange and a similitude of $N$ with multiplier $c\ne0$, that is $N(Jx)=cN(x)$ for all $x$. Then $J$ restricts to a linear isomorphism $\mathcal N^{+}\to\mathcal N^{-}$ and $\mathcal N^{-}\to\mathcal N^{+}$; it maps the link of one cone onto the link of the other for any invariant choice of norm on the target (for $H$, when $J$ is an $H$-isometry, the links at $H=1$ are carried to links at $H=1$). A general linear exchange need not be a similitude, and then no such map of cones is asserted.

*Proof.* $N(Jx)=cN(x)$ and $c\ne0$ preserve the zero set; $J$ is a bijection and exchanges the sectors; an $H$-isometry preserves the $H$-unit sphere. $\square$

**Proposition (squaring).** Let (N-mult) hold. For $x\in A^{-}$, $N(x^{2})=N(x)^{2}$. Hence if $x\in\mathcal N^{-}$ and $x^{2}\ne0$, then $x^{2}\in\mathcal N^{+}$. If $x\in\mathcal N^{-}$ and $x^{2}=0$, then $x$ is a non-zero nilpotent of the material sector and $S$ sends it to the origin, not to the cone.

*Proof.* $N(x^{2})=N(x)^{2}$ and $N(0)=0$. $\square$

**The biquaternion instance.** In the coordinates of the two sectors, $\mathcal N^{+}$ is the light cone $q_t^{2}=|\vec q'|^{2}$ in $\mathbb B_\Psi$ and $\mathcal N^{-}$ is the cone $q'_t{}^{2}=|\vec q|^{2}$ in $\mathbb B_\Phi$. Both have dimension $3$ and link two spheres $S^{2}$ (the inertia is $(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$, so $p=1$ or $q=1$ gives two components $S^{0}\times S^{2}$). The central exchange $J=L_{ie_t}$ is an $N$-similitude with multiplier $-1$ and exchanges the two cones, with the dictionary $(q'_t,\vec q)\mapsto(-q'_t,\vec q)$; the squaring map sends $\mathcal N^{-}$ onto the sheet $q_t\le0$ of $\mathcal N^{+}$ two-to-one. There are no non-zero nilpotents in $\mathbb B_\Phi$: from $N(\tilde Q)=0$ and $\tilde Q\ne0$ one gets $\tilde Q^{2}\ne0$.

## The Instances

**Quaternions.** $A^{-}=\operatorname{Im}\mathbb H$, $N=|x|^{2}$ positive definite; $\mathcal N^{-}=\varnothing$. On $A^{+}=\mathbb R$, $N(x)=x^{2}$ and $\mathcal N^{+}=\varnothing$.

**Split quaternions.** $A^{-}=\mathfrak{sl}_2(\mathbb R)$, $N=\det$ of inertia $(1,2)$; $\mathcal N^{-}=\{X:\det X=0\}-\{0\}$ is the non-zero nilpotent cone, dimension $2$, link $S^{1}\times S^{0}$ (two circles in the projectivised picture; the link in the sector is two circles). On $A^{+}=\mathbb R I$ the form $\det(aI)=a^{2}$ is positive definite and $\mathcal N^{+}=\varnothing$.

**Matrix algebras.** For $A=M_n(\mathbb R)$ with the transpose and $N(X)=\operatorname{tr}(X^{2})$: on $A^{-}=\mathfrak{so}(n)$ the form is negative definite, so $\mathcal N^{-}=\varnothing$; on $A^{+}$ the symmetric matrices, $N(X)=\operatorname{tr}(X^{2})$ is positive definite, so $\mathcal N^{+}=\varnothing$. For $A=M_n(\mathbb C)$ with the conjugate transpose and $N(X)=\operatorname{tr}(X^{2})$, the form is positive definite on the Hermitian sector and negative definite on the skew-Hermitian sector, so both cones are empty. The determinant on $M_n(\mathbb R)$ is an algebra norm of degree $n$; for $n\ge3$ it is not a quadratic form, and its zero set is not a quadric cone of the present theory; the quadratic-form statement uses the trace form in the synthesis setting and the determinant in the Material Theory setting.

**Biquaternion, in matrix terms.** In the matrix image the elements of $\mathcal N^{-}$ are the non-zero skew-Hermitian matrices of rank one, namely $2iq'_te$ with $e$ a rank-one Hermitian idempotent and $q'_t\ne0$; the elements of $\mathcal N^{+}$ are the non-zero Hermitian matrices of rank one and their real multiples. The rank-one parametrisation is in [The Idempotents of the Informational Sector and the Material Null Cone](the-idempotents-of-the-informational-sector-and-the-material-null-cone.html).

## Summary

The null cones $\mathcal N^{\pm}$ are the non-zero zero sets of $N$ in the two sectors; they are disjoint and exclude the origin. Under a norm-similitude exchange they are carried onto each other; under the squaring map the material cone is carried into the informational cone away from the non-zero nilpotents, by $N(x^{2})=N(x)^{2}$. When $N$ is real-valued, $\sigma$-invariant and non-degenerate, each cone is a quadric cone of dimension $\dim A^{s}-1$ with link $S^{p_{s}-1}\times S^{q_{s}-1}$ and two components when one inertia index equals one. In the biquaternion instance both cones have two sheets with link $S^{2}$, exchanged by the central exchange.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal N^{\pm}$ | null cones of the two sectors |
| $(p_s,q_s)$ | inertia of $N^{s}$ |
| link | $\mathcal N^{s}\cap\{H^{s}=1\}$ |
| $S(x)=x^{2}$ | squaring map |

## Further Reading

- [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html). The single-sector cone and its level sets.
- [The Topology of the Null Cone](the-topology-of-the-null-cone.html). The link, the singular set and the components.
- [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The exchange as a similitude of the norm.
- [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html). The squaring map and its image.
- [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html). The biquaternion instance.
- [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). The inertia of the restrictions.
