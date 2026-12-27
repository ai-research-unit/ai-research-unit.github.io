# __The Squaring Map Between the Sectors__

## Introduction

The squaring map $S(x)=x^{2}$ sends the material sector $A^{-}$ into the informational sector $A^{+}$, because the square of an anti-fixed element is fixed. It is the second bridge between the sectors, beside the linear exchange: $S$ is quadratic, is even, has the norm identity $N(Sx)=N(x)^{2}$, has image in $-C_+$, and maps the material N-null cone into the informational N-null cone away from its kernel. This article states its elementary properties, its derivative and critical set, the structure of its fibres, and the computations in the quaternion, split-quaternion, matrix and biquaternion instances. The single-sector squaring map and its singularities are [The Squaring Map and Its Singularities](the-squaring-map-and-its-singularities.html); the biquaternion fibres are [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html); the idempotent correspondence is [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The squaring map is $S:A^{-}\to A^{+}$, $S(x)=x^{2}$. The positive cone is $C_+=\{\sum a\sigma(a)\}\subseteq A^{+}$. Hypothesis (N-mult) is named where the norm identity is used.

## Elementary Properties

**Proposition (well-defined, even, homogeneous).** For $x\in A^{-}$, $\sigma(x^{2})=(\sigma x)^{2}=x^{2}$, so $S(x)\in A^{+}$. The map $S$ is even: $S(-x)=S(x)$. For real $\lambda$, $S(\lambda x)=\lambda^{2}S(x)$. It is not additive and not linear. Its image is closed under multiplication by non-negative real scalars; $0\in S(A^{-})$ and $S^{-1}(0)$ is the set of square-zero elements of $A^{-}$.

*Proof.* $\sigma(x^{2})=(\sigma x)^{2}=(-x)^{2}=x^{2}$; evenness from $(-x)^{2}=x^{2}$; homogeneity from associativity; a quadratic map is not additive in general (the cross term $xh+hx$ is its polar form); $S(\lambda x)=\lambda^{2}S(x)$ shows closure under non-negative scaling; $S(0)=0$.

**Proposition (the image lies in $-C_+$).** For every $x\in A^{-}$, $S(x)\in-C_+$. In particular, if $C_+$ is pointed, $S(x)\in C_+\cap(-C_+)$ implies $S(x)=0$.

*Proof.* With $a=-x\in A^{-}$ one has $a\sigma(a)=(-x)x=-x^{2}$, so $x^{2}=-a\sigma(a)\in-C_+$. Pointedness gives the last statement.

**Proposition (the norm identity).** Assume (N-mult). Then for $x\in A^{-}$,
$$
N\bigl(S(x)\bigr)=N(x)^{2}.
$$
In particular, if $N$ is real-valued then $N(Sx)\ge0$. If $x\in\mathcal N^{-}$ and $x^{2}\ne0$, then $S(x)\in\mathcal N^{+}$; if $x\in\mathcal N^{-}$ and $x^{2}=0$, then $x$ is a non-zero nilpotent of $A^{-}$ and $S(x)=0$.

*Proof.* Multiplicativity applied to $x^{2}$; the rest follows from the zero sets.

**Proposition (square roots commute).** If $x^{2}=y$ then $x$ commutes with $y$.

*Proof.* $xy=x x^{2}=x^{3}=x^{2}x=yx$.

**Corollary (the fibre inside a level set and a centraliser).** Fix $y\in A^{+}$ and let $N$ be multiplicative. Every $x\in S^{-1}(y)$ lies in $A^{-}$, in the centraliser of $y$, and satisfies $N(x)^{2}=N(y)$. In particular, if $y$ is not in the image of $N(\cdot)^{2}$, the fibre is empty.

*Proof.* The first two assertions are the previous two propositions; the third is the norm identity.

## The Derivative, the Critical Set and the Fibres

**Proposition (derivative).** The map $S$ is a polynomial map, hence smooth. Its derivative at $x\in A^{-}$ in the direction $h\in A^{-}$ is
$$
dS_{x}(h)=xh+hx\in A^{+}.
$$
Its kernel is
$$
\ker dS_{x}=\{h\in A^{-}:xh+hx=0\},
$$
the space of material elements anticommuting with $x$. Since $S$ is homogeneous of degree two, $dS_{x}(x)=2x^{2}=2S(x)$, and $dS_{0}=0$.

*Proof.* Expand $(x+th)^{2}=x^{2}+t(xh+hx)+t^{2}h^{2}$; the coefficient of $t$ is the derivative. The rest is immediate.

**Definition.** The **critical set** of $S$ is the set of $x\in A^{-}$ at which the rank of $dS_{x}$ is less than $\min(\dim A^{-},\dim A^{+})$. The **image cone** is $S(A^{-})$.

**Proposition (the biquaternion and quaternion critical sets).**
- For $A=\mathbb H$, $A^{-}=\operatorname{Im}\mathbb H$, $S(x)=-|x|^{2}\in\mathbb R$: the derivative $dS_{x}(h)=-2\langle x,h\rangle$ has rank $1$ for $x\ne0$ and rank $0$ at $x=0$; the critical set is $\{0\}$; the image is $\mathbb R_{\le0}=-C_+$; the fibre over $-a$ ($a>0$) is the sphere $|x|=\sqrt a$.
- For $A=\mathbb B$, $A^{-}=\mathbb B_\Phi$, $A^{+}=\mathbb B_\Psi$: the image is the negative Lorentz cone $-C_+=\{q_te_t+i\vec q':q_t\le-|\vec q'|\}$; the critical set is $\{N=0\}\cup\{q'_t=0\}$, the union of the null cone and the vector carrier, and $\det dS_{\tilde Q}=-16\,N(\tilde Q)\,q'_t{}^{2}$ in the real coordinates $(q'_t,q_x,q_y,q_z)$ on the source and $(-q_t,q'_x,q'_y,q'_z)$ on the target (in the target coordinates $(q_t,\vec q')$ the determinant is $+16\,N(\tilde Q)\,q'_t{}^{2}$). Over $-a e_t+i\vec q'$ with $\vec q'\ne0$ the fibre has four points for $|\vec q'|<a$ and two points for $|\vec q'|=a$; over $-a e_t$ with $a>0$ it is the sphere $|\vec q|=\sqrt a$ together with the two points $\pm\sqrt a\,i e_t$; over $0$ it is $\{0\}$. The details are in [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html).

*Proof.* The quaternion computation is immediate from $xh+hx=-2\langle x,h\rangle$. For the biquaternion statement use [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html) and [The Squaring Map and Its Singularities](the-squaring-map-and-its-singularities.html).

**The split quaternion squaring map.** For $A=M_2(\mathbb R)$ with the symplectic involution, $A^{-}=\mathfrak{sl}_2(\mathbb R)$ and $x^{2}=-\det(x)I\in\mathbb R I$. The image is $\mathbb R I$ (since $\det$ is indefinite), $S$ has rank $1$ at $x\ne0$, the critical set is $\{0\}$, and the fibre over $cI$ is the level set $\{\det x=-c\}$, a hyperboloid (one or two sheets according to the sign) or the nilpotent cone at $c=0$.

**The matrix squaring map.** For $A=M_n(\mathbb R)$ with the transpose and $A^{-}=\mathfrak{so}(n)$, every $X\in A^{-}$ satisfies $X^{\mathsf T}=-X$, hence $X^{2}=-X^{\mathsf T}X$, which is symmetric and negative semidefinite. The image is contained in the cone of negative semidefinite symmetric matrices; for $n=2$ it is the ray $\mathbb R_{\le0}I$, and for $n\ge3$ it is a proper subset of the cone. The general statement is that $S(X)=X^{2}$ has derivative $dS_{X}(H)=XH+HX$ and image in the negative semidefinite symmetric cone.

## The Comparison with the Exchange

The exchange $J$ and the squaring map $S$ are the two general bridges from one sector to the other:
- $J$ is real-linear, degree one; for a central exchange $N(Jx)=N(j)N(x)$ with $N(j)=\pm1$; it exchanges the level sets with the same or opposite sign and the null cones with each other when $N(j)\ne0$; it maps the reduced polynomial by $\tau\mapsto j\tau$, $\nu\mapsto-\nu$, $\Delta\mapsto-\Delta$ when $j$ is central with $j^{2}=-1$.
- $S$ is quadratic, degree two; $N(Sx)=N(x)^{2}$; it maps $A^{-}$ into $-C_+$ and the material N-null cone into the informational N-null cone away from the nilpotents; it does not map $A^{+}$ back to $A^{-}$.
The two maps are not determined by one another: the exchange exists only when $\dim A^{+}=\dim A^{-}$ (or a central $j$ exists), while the squaring map exists for every algebra with an involution, and may be degenerate or have image in a lower-dimensional cone. In the biquaternion instance both exist and the exchange does not commute with $S$: for the central exchange with $j^{2}=-1$ one has $S(Jx)=(jx)^{2}=j^{2}x^{2}=-S(x)$, that is $S\circ J=-S$.

*Proof of the covariance.* For central $j$ with $j^{2}=-1$, $(jx)^{2}=j^{2}x^{2}=-S(x)$.

## The Fibres and the Idempotents

**Proposition (the scalar fibre and the idempotents).** Let $x\in A^{-}$ have reduced polynomial with $\nu(x)=0$ and central anti-fixed non-zero $\tau(x)$. Then $x^{2}=\tau(x)x$ and $e=x/\tau(x)\in A^{+}$ is an idempotent. Conversely, for a non-trivial idempotent $e$ of $A^{+}$ and a central anti-fixed $\lambda\ne0$, the element $u=\lambda e\in A^{-}$ satisfies $u^{2}=\lambda u$ and $S(u)=\lambda^{2}e=\lambda u$.

*Proof.* $x^{2}=\tau(x)x$ from $\nu(x)=0$; $e^{2}=e$; $(\lambda e)^{2}=\lambda^{2}e$.

The detailed correspondence is [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html); in the biquaternion instance the rank-one idempotents parametrise the material N-null cone.

**Fibres in the biquaternion instance.** Within the material sector, $S(\mathbb B_\Phi)=-C\subseteq\mathbb B_\Psi$. The fibre over the origin is $\{0\}$; the fibre over a point $-a e_t+i\vec q'$ of $-C$ with $\vec q'\ne0$ has four points in the interior ($|\vec q'|<a$) and two points on the boundary ($|\vec q'|=a$); the fibre over the scalar point $-a e_t$, $a>0$, is the sphere $|\vec q|=\sqrt a$ together with the two points $\pm\sqrt a\,i e_t$. The critical set is $\{N=0\}\cup\{q'_t=0\}$; off it the map is a local diffeomorphism onto its image. The detailed computation is [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html) and the sector formulation is [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html).

## Summary

The squaring map $S:A^{-}\to A^{+}$, $S(x)=x^{2}$, is even and homogeneous of degree two, has derivative $dS_{x}(h)=xh+hx$, satisfies $N(Sx)=N(x)^{2}$ when $N$ is multiplicative, and has image in $-C_+$. It carries the material N-null cone into the informational N-null cone away from the non-zero nilpotents, and every square root commutes with the square. Its critical set, fibres and image cone are computed in the quaternion (ray $-C_+$, sphere fibres), split-quaternion (scalar line, level sets of $\det$), matrix and biquaternion (negative Lorentz cone, sphere and point fibres, critical set $\mathcal N^{-}\cup\{q'_t=0\}$) instances. The squaring map exists for every algebra, while the exchange requires the dimension equality or a central $j$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $S(x)=x^{2}$ | squaring map $A^{-}\to A^{+}$ |
| $dS_{x}(h)=xh+hx$ | derivative at $x$ |
| $\ker dS_{x}$ | material elements anticommuting with $x$ |
| $S^{-1}(y)$ | fibre over $y\in A^{+}$ |
| $-C_+$ | negative of the positive cone |

## Further Reading

- [The Squaring Map and Its Singularities](the-squaring-map-and-its-singularities.html). The single-sector squaring map.
- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html). The biquaternion fibres and critical set.
- [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html). The idempotent correspondence.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The containment $S(A^{-})\subseteq-C_+$.
- [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The linear bridge between the sectors.
- [The N-Null Cones of the Two Sectors](the-n-null-cones-of-the-two-sectors.html). The action of $S$ on the cones.
