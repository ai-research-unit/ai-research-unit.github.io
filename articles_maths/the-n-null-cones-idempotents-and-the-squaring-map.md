# __The N-Null Cones, the Idempotents and the Squaring Map__

## Introduction

Three objects link the two sectors without a linear exchange: the N-null cones $\mathcal N^{\pm}$ of the norm, the idempotents of $A^{+}$ and the absence of idempotents in $A^{-}$, and the squaring map $S:A^{-}\to A^{+}$, $S(x)=x^{2}$. The norm identity $N(Sx)=N(x)^{2}$ makes $S$ a quadratic map from the material sector to the informational sector, carrying the material N-null cone into the informational one and the whole material sector into the negative of the positive cone; the degree-two elements of $A^{-}$ with vanishing constant coefficient correspond to idempotents of $A^{+}$ when a central anti-fixed trace coefficient exists. This article is the overview of the three objects; the detailed articles are [The N-Null Cones of the Two Sectors](the-n-null-cones-of-the-two-sectors.html), [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html) and [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html). The single-sector squaring map is [The Squaring Map and Its Singularities](the-squaring-map-and-its-singularities.html); the biquaternion instance is [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The N-null cones are $\mathcal N^{\pm}=\{x\in A^{\pm}\setminus\{0\}:N(x)=0\}$. The squaring map is $S(x)=x^{2}$ for $x\in A^{-}$. The positive cone is $C_+=\{\sum a\sigma(a)\}\subseteq A^{+}$. Assumption (N-mult) is named where the norm identity is used.

## The Null Cones

**Proposition (elementary properties).** For $s=\pm1$, $\mathcal N^{s}$ is a cone (closed under non-zero real scaling) in $A^{s}$ and disjoint from the other sector; $\mathcal N^{+}\cap\mathcal N^{-}=\varnothing$ as subsets of $A$. The material cone $\mathcal N^{-}$ is disjoint from $C_+$, because $C_+\subseteq A^{+}$ and $A^{+}\cap A^{-}=\{0\}$; the informational cone $\mathcal N^{+}$ need not be: it can meet the boundary of $C_+$, as the rank-one idempotents do in the biquaternion instance. If (N-iso) holds and $N$ is real-valued and non-degenerate, each $N^{\pm}$ is non-degenerate and $\mathcal N^{s}$ is the non-zero zero set of a non-degenerate quadratic form on $A^{s}$ of dimension $\dim A^{s}-1$ when the inertia on the sector is indefinite. The common zero set of $N^{s}$ and $H^{s}$ is $\{0\}$.

*Proof.* The scaling and the sector containment follow from the definition; $A^{+}\cap A^{-}=\{0\}$, so $\mathcal N^{-}\cap C_+\subseteq\mathcal N^{-}\cap A^{+}=\varnothing$; in the biquaternion algebra the idempotent $\tilde E=\tfrac12(e_t+i\vec e_x)$ satisfies $N(\tilde E)=0$ and $\tilde E=a\sigma(a)$ for $a=\tfrac1{\sqrt2}(e_t+i\vec e_x)$, so $\mathcal N^{+}\cap C_+\ne\varnothing$; the non-degeneracy and the inertia are [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html); a non-degenerate quadratic form in dimension $m$ has a zero set of dimension $m-1$ when indefinite and $\{0\}$ when definite; the common zero set with the positive definite $H$ is $\{0\}$.

**Proposition (exchange and squaring on the cones).** Let $J$ be an exchange that is a similitude of $N$ with multiplier $c\ne0$. Then $J(\mathcal N^{+})=\mathcal N^{-}$ and $J(\mathcal N^{-})=\mathcal N^{+}$. Let (N-mult) hold. Then
$$
N(x^{2})=N(x)^{2},
$$
so $S(\mathcal N^{-}\setminus\ker S)\subseteq\mathcal N^{+}$; if $x\in\mathcal N^{-}$ and $x^{2}\ne0$ then $x^{2}\in\mathcal N^{+}$. In general $x^{2}=0$ for a non-zero $x\in\mathcal N^{-}$ is possible (a non-zero nilpotent of the material sector lies on the cone and is mapped to $0$).

*Proof.* The exchange maps zero sets to zero sets because $N(Jx)=cN(x)$ with $c\ne0$. The norm identity is multiplicativity applied to $x^{2}$; a non-zero element of $A^{-}$ with $x^{2}=0$ is a nilpotent of the material sector (as in the split quaternion algebra), and it satisfies $N(x)^{2}=N(0)=0$ so it lies on the cone.

**The biquaternion instance.** $\mathcal N^{+}$ is the light cone $q_t^{2}=|\vec q'|^{2}$ in $\mathbb B_\Psi$ and $\mathcal N^{-}$ is the material N-null cone $q'_t{}^{2}=|\vec q|^{2}$ in $\mathbb B_\Phi$; each has two non-zero sheets and link two spheres $S^{2}$; the central exchange $J=L_{ie_t}$ exchanges them; the squaring map sends $\mathcal N^{-}$ two-to-one onto one sheet of the light cone. The details are in [The N-Null Cones of the Two Sectors](the-n-null-cones-of-the-two-sectors.html).

## The Idempotents

**Proposition (no material idempotent).** Let $e\in A^{-}$ satisfy $e^{2}=e$. Then $e=0$. The unit $1$ lies in $A^{+}$ and is the identity of the algebra; $A^{-}$ is not unital.

*Proof.* $e^{2}\in A^{+}$ for every $e\in A^{-}$, because $\sigma(x^{2})=(\sigma x)^{2}=(-x)^{2}=x^{2}$. From $e^{2}=e$ one gets $e\in A^{+}\cap A^{-}=\{0\}$.

**Proposition (the idempotent correspondence).** Let $x\in A^{-}$ be a degree-two element with reduced polynomial $p_{x}(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$, and assume $\nu(x)=0$ and that $\tau(x)$ is central and **anti-fixed** by $\sigma$, $\sigma(\tau(x))=-\tau(x)$, with $\tau(x)\ne0$. Then
$$
e=\frac{x}{\tau(x)}
$$
lies in $A^{+}$ and satisfies $e^{2}=e$. Conversely, if $e\in A^{+}$ is a non-trivial idempotent and $\lambda$ is a central anti-fixed scalar with $\lambda\ne0$, then $u=\lambda e\in A^{-}$ satisfies $u^{2}=\lambda u$ and has reduced polynomial $\eta^{2}-\lambda\eta$.

*Proof.* From $x^{2}=\tau(x)x$ one gets $e^{2}=x^{2}/\tau(x)^{2}=x/\tau(x)=e$; and
$$
\sigma(e)=\sigma(\tau(x)^{-1}x)=\sigma(x)\sigma(\tau(x)^{-1})=(-x)(-\tau(x)^{-1})=x\tau(x)^{-1}=e,
$$
so $e\in A^{+}$. Conversely $\sigma(\lambda e)=\sigma(e)\sigma(\lambda)=-\lambda e$, so $u\in A^{-}$, and $u^{2}=\lambda^{2}e^{2}=\lambda^{2}e=\lambda u$.

The hypothesis that $\tau(x)$ is anti-fixed is essential in the complexified case; in the real standing setting the coefficient on $A^{-}$ vanishes, so the correspondence is empty there. In the biquaternion instance the correspondence is the rank-one parametrisation: the idempotents $e$ of $\mathbb B_\Psi$ of rank one are the Hermitian projections, and the corresponding $x=\lambda e$ with $\lambda=2iq'_t$ are the N-null elements $2iq'_te$ of $\mathbb B_\Phi$. The details are in [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html).

## The Squaring Map

**Proposition (the squaring map).** The map $S:A^{-}\to A^{+}$, $S(x)=x^{2}$, is well defined (because $x^{2}\in A^{+}$ for $x\in A^{-}$), even ($S(-x)=S(x)$), homogeneous of degree two ($S(\lambda x)=\lambda^{2}S(x)$ for real $\lambda$), and has derivative at $x$ in the direction $h\in A^{-}$
$$
dS_{x}(h)=xh+hx\in A^{+}.
$$
If (N-mult) holds, $N(Sx)=N(x)^{2}$. For every $x\in A^{-}$, $S(x)\in-C_+$.
The map $S$ is a quadratic map from $A^{-}$ to $A^{+}$; it is not additive and not linear.

*Proof.* $S(x)\in A^{+}$ because $\sigma(x^{2})=x^{2}$; evenness and homogeneity are immediate; the derivative of $x^{2}$ is $xh+hx$ because $A$ is associative and $x,h\in A^{-}$ give $xh+hx\in A^{+}$; the norm identity is multiplicativity; $S(x)=-a\sigma(a)$ with $a=-x\in A^{-}$, so $S(x)\in-C_+$ by [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html).

The map $S$ and the exchange $J$ are the two bridges between the sectors: $J$ is linear and, for a central exchange, transforms $N$ by the sign $N(j)$ and the reduced polynomial by the rules above; $S$ is quadratic, has the norm identity $N(Sx)=N(x)^{2}$, sends the material sector into $-C_+$, and sends the material N-null cone into the informational N-null cone when $x^{2}\ne0$. The singularity structure, the fibres and the image cone are treated in [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html).

**The biquaternion instance.** On $\mathbb B_\Phi$ the image of $S$ is the negative Lorentz cone $-C\subseteq\mathbb B_\Psi$, the critical set is $\mathcal N^{-}\cup\{q'_t=0\}$, and the fibre over the scalar ray $-a e_t$ is a sphere $|\vec q|=\sqrt{a}$ together with two points; the details are in [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html).

## Summary

The two N-null cones are exchanged by a norm-similitude exchange and linked by the squaring map via $N(Sx)=N(x)^{2}$; the squaring map sends $A^{-}$ into $-C_+$ and $\mathcal N^{-}$ into $\mathcal N^{+}$ away from its kernel. The material sector contains no non-zero idempotent. Degree-two elements of $A^{-}$ with $\nu=0$ and a central anti-fixed non-zero trace coefficient correspond to non-trivial idempotents of $A^{+}$ with an anti-fixed scalar multiple; in the biquaternion instance this is the rank-one parametrisation of the material N-null cone by the Hermitian projections.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal N^{\pm}$ | N-null cone of $N$ on $A^{\pm}$ |
| $S(x)=x^{2}$ | squaring map $A^{-}\to A^{+}$ |
| $dS_x(h)=xh+hx$ | derivative of the squaring map |
| $e=x/\tau(x)$ | idempotent of $A^{+}$ from a degree-two $x\in A^{-}$ with $\nu(x)=0$ |

## Further Reading

- [The N-Null Cones of the Two Sectors](the-n-null-cones-of-the-two-sectors.html). The cones, their links and the exchange.
- [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html). The map, its derivative, critical set and fibres.
- [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html). The idempotent correspondence and the rank-one parametrisation.
- [The Squaring Map and Its Singularities](the-squaring-map-and-its-singularities.html). The single-sector map.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The containment $S(A^{-})\subseteq-C_+$.
- [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html). The biquaternion instance.
