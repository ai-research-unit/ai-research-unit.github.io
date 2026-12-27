# __The Squaring Map and its Singularities__

## Introduction

For a material sector $A^{-}$ of an algebra with involution, the squaring map $S(x)=x^{2}$ lands in the fixed sector $A^{+}$, because $\sigma(x^{2})=\sigma(x)^{2}=x^{2}$ for $x\in A^{-}$. In a $\mathrm{C}^{*}$-algebra $x^{2}=-x^{*}x\in -C_+$ for $x\in A^{-}$, so the image of the squaring map lies in $-C_+\subset A^{+}$; the positive cone meets $A^{-}$ only at $0$. It is equivariant under scaling of degree two and satisfies $N(Sx)=N(x)^{2}$ when $N$ is multiplicative. This article develops the differential, the critical set, the fibres, the image and the singularities, with the biquaternion and split-quaternion instances. The level sets of $N$ are [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html); the biquaternion computations are [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $A$ is a finite-dimensional real algebra with involution $\sigma$ and algebra norm $N$, and $V=A^{-}$ is the material sector. The squaring map is
$$
S:V=A^{-}\longrightarrow A^{+},\qquad S(x)=x^{2}.
$$
If $\dim A^{+}\neq\dim A^{-}$, the derivative is a map between spaces of different dimensions; the critical set is the set where $\operatorname{rank}dS_x<\min(\dim A^{-},\dim A^{+})$.

## General Properties

- **Landing in $A^{+}$.** $\sigma(S(x))=\sigma(x^{2})=\sigma(x)\sigma(x)=(-x)(-x)=x^{2}=S(x)$.
- **Homogeneity.** $S(\lambda x)=\lambda^{2}S(x)$ for $\lambda\in\mathbb R$; the map is even, $S(-x)=S(x)$, and commutes with the central scaling by $-1$. In particular it factors through the quotient $V/\{\pm1\}$ away from $0$.
- **Norm.** If $N$ is multiplicative then $N(Sx)=N(x^{2})=N(x)^{2}$; in the degree-two real-valued case this is $\ge0$, and the image of $S$ lies in $\{y\in A^{+}:N(y)\ge0\}$. For complex-valued $N$ the algebraic identity $N(y)=N(x)^{2}$ is the statement, with no order.
- **Invariance.** Under an algebra automorphism $\alpha$ preserving $\sigma$ and $N$, one has $S(\alpha x)=\alpha(Sx)$; the congruence action does not in general commute with $S$, because $(gx\sigma(g))^{2}=gx\sigma(g)gx\sigma(g)$ is not the congruence of $x^{2}$ unless $\sigma(g)g$ is central.
- **Reduced polynomial.** In the degree-two case $x^{2}-\tau(x)x+N(x)e=0$ with $\tau(x)=2\mathrm{Sc}(x)$; for $x\in A^{-}$, $\tau(x)$ lies in the central or informational part of $A$, and $x^{2}=\tau(x)x-N(x)e$. This expresses $S$ as a quadratic polynomial in $x$ with scalar coefficient.

## The Differential and the Critical Set

For $h\in T_xV=V$,
$$
dS_x(h)=xh+hx.
$$
This is the anticommutator (Jordan product) with $x$. Its kernel is
$$
\ker dS_x=\{h\in A^{-}:xh+hx=0\},
$$
and its image lies in $A^{+}$.

- At $x=0$, $dS_0=0$, so $0$ is critical and is the vertex of the cone.
- In a quadratic algebra of degree two, $dS_x(h)=2x\circ h$ is twice the Jordan product with $x$, computed from the product split and the reduced polynomial.
- In the matrix algebra $A=M_n(\mathbb R)$ with $V=\mathfrak{so}(n)$, $S(X)=X^{2}$ is symmetric, and $dS_X(H)=XH+HX$; the kernel is the space of $H\in\mathfrak{so}(n)$ anticommuting with $X$.
- In a general algebra the critical set is the rank-drop locus $\operatorname{rank}dS_x<\min(\dim A^{-},\dim A^{+})$; it need not contain the null cone when $\dim A^{+}<\dim A^{-}$ (as for the split quaternions), while in the biquaternion case it contains the null cone and the pure-vector plane. A kernel of $dS_x$ is not by itself a criticality condition when the target is lower-dimensional.

## The Fibres and the Image

The fibre of $S$ over $y$ is the set of square roots of $y$ in $A^{-}$:
$$
S^{-1}(y)=\{x\in A^{-}:x^{2}=y\}.
$$
- $S^{-1}(0)$ is the set of square-zero elements of $A^{-}$. In the quaternion and biquaternion instances and in the transpose matrix material sector it is $\{0\}$; in general it is the square-zero part of $\Sigma_{00}$, which can be non-trivial (for example the symplectic involution on $M_2(\mathbb R)$ has a non-zero nilpotent cone in $A^{-}$).
- If $x\neq0$ and $y=S(x)\neq0$, the fibre contains $x$ and $-x$. It can contain further points: in a quadratic algebra the square equation can have another pair of roots, while on critical values the fibre can be a level set of lower-dimensional invariants (a sphere or a hyperboloid) rather than a discrete set.
- The image is the cone
$$
\operatorname{Im}S=\{x^{2}:x\in A^{-}\},
$$
a semialgebraic cone in $A^{+}$; it is contained in $\{N\ge0\}$ and is invariant under positive scaling. The boundary of the image is contained in the image of the critical set; in the biquaternion degree-two case the boundary is the image of the null cone $\{N=0\}$ (the cone surface), while the ray of negative scalar elements lies inside the image and is a critical value.

**Singularities.** A point $y=S(x)$ is a critical value if $dS$ fails to be surjective at some $x\in S^{-1}(y)$. The singular locus of the image is the subset of critical values where the image fails to be a manifold. In the biquaternion case the critical values are the boundary cone together with the ray of negative scalar elements, and the image fails to be a manifold on the boundary and at the apex; in the matrix case it is the rank stratification of the determinant cone.

## The Biquaternion Instance

For $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$ and $H(\tilde Q)=q'_t{}^2+|\vec q|^{2}$,
$$
S(\tilde Q)=\tilde Q^{2}=-H(\tilde Q)e_t+2iq'_t\vec q\in\mathbb B_\Psi,
$$
and $N(S(\tilde Q))=N(\tilde Q)^{2}$. Writing $\tilde Q_\Psi=q_te_t+i\vec q'\in\mathbb B_\Psi$ with $q_t\in\mathbb R$ and $\vec q'\in\mathbb R^{3}$, the image is
$$
\operatorname{Im}S=\{q_te_t+i\vec q':q_t\le0,\ |\vec q'|\le -q_t\},
$$
the closed half-cone $\{q_t\le0,\ |\vec q'|\le -q_t\}$ including the apex $0$.

The differential is
$$
dS_{\tilde Q}(iq'_{2t}e_t+\vec q_2)
=2(-q'_tq'_{2t}-\vec q\cdot\vec q_2)e_t+2i(q'_t\vec q_2+q'_{2t}\vec q).
$$
Its kernel is:
- $\{0\}$ if $q'_t\neq0$ and $N(\tilde Q)\neq0$;
- the line $\{q'_{2t}(ie_t-\vec q/q'_t):q'_{2t}\in\mathbb R\}$ if $q'_t\neq0$ and $N(\tilde Q)=0$ (the null cone, $\tilde Q\neq0$);
- the plane $\{i\cdot0+\vec q_2:\vec q\cdot\vec q_2=0\}$ of dimension $2$ if $q'_t=0$ (the pure-vector plane);
- all of $\mathbb B_\Phi$ if $\tilde Q=0$.

Hence the critical set of $S$ is
$$
\operatorname{Crit}S=\{q'_t=0\}\cup\{N=0\}\cup\{0\}=\{q'_t=0\}\cup\{N=0\},
$$
the union of the spacelike plane $q'_t=0$ and the light cone $N=0$. On the open set $q'_t\neq0$, $N\neq0$ the map is a local diffeomorphism; it is four-to-one over the interior of the half-cone with $\vec q'\neq0$ (the two signs of the two roots of $u^{2}+q_tu+|\vec q'|^{2}/4=0$), two-to-one over the boundary $N(\tilde Q_\Psi)=0$ ($-q_t=|\vec q'|$), and over the ray $\vec q'=0$, $q_t<0$ the fibre is the sphere $\{|\vec q|^{2}=-q_t,\ q'_t=0\}$ together with the two points $\pm i\sqrt{-q_t}e_t$. The fibre over $0$ is $\{0\}$.

## The Split-Quaternion Instance

For $X\in\mathfrak{sl}_2(\mathbb R)$, $X^{2}=-\det X\,I=-N(X)I\in\mathbb R I\subset A^{+}$; the image is the whole line $\mathbb R I$, since $N$ is indefinite and takes every real value. The differential is the scalar functional $dS_X(h)=-dN_X(h)I$, which vanishes only at $X=0$; for $X\neq0$ it has rank $1=\dim A^{+}$ and is a submersion. The critical set is therefore $\{0\}$, while every non-zero fibre over $-cI$ is the level set $\{N(X)=c\}$, a smooth quadric surface away from the null value $c=0$ (for $c\neq0$ it is a smooth hyperboloid; at $c=0$ the fibre is the null cone including $0$, whose smooth part is the cone away from $0$).

## Summary

The squaring map $S:A^{-}\to A^{+}$, $S(x)=x^{2}$, is even, homogeneous of degree two and satisfies $N(Sx)=N(x)^{2}$ for multiplicative $N$. Its derivative is the anticommutator $h\mapsto xh+hx$. In the biquaternion case the critical set contains $0$, the null cone and the pure-vector plane; in the split-quaternion case it is only $\{0\}$. The image is a semialgebraic cone in $A^{+}$ contained in $\{N\ge0\}$; its boundary lies in the image of the critical set. In the biquaternion case the image is the closed half light-cone in $\mathbb B_\Psi$, the map is generically four-to-one, two-to-one on the boundary, and has a sphere-plus-two-points fibre over the negative scalar ray. In the split-quaternion case the image is the whole center line and the only critical point is $0$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $S(x)=x^{2}$ | squaring map $A^{-}\to A^{+}$ |
| $dS_x(h)=xh+hx$ | differential |
| $\operatorname{Crit}S$ | critical set |
| $H(\tilde Q)=q'_t{}^2+|\vec q|^{2}$ | Euclidean form in the biquaternion case |

## Further Reading

- [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The biquaternion computations.
- [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html). The level sets.
- [The Biquaternion Material Sector](the-biquaternion-material-sector.html). The biquaternion square and its forms.
- [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html). The degenerate image case.
- [The Strata on a Material Sector](the-strata-on-a-material-sector.html). The critical set and the strata.
