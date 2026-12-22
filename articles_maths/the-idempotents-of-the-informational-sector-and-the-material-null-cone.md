# __The Idempotents of the Informational Sector and the Material Null Cone__

## Introduction

The informational sector $A^{+}$ contains the idempotents of the algebra that happen to be fixed by $\sigma$, while the material sector $A^{-}$ contains no non-zero idempotent at all. When the centre is complexified and carries a central anti-fixed scalar, the non-trivial idempotents of $A^{+}$ scale into $A^{-}$ and correspond to degree-two elements of $A^{-}$ with vanishing constant coefficient and non-zero anti-fixed linear coefficient. In the biquaternion algebra this is the rank-one parametrisation of the material null cone by the Hermitian projections, with the null cone a bundle over the sphere of rank-one idempotents and with the squaring map having sphere fibres over the scalar ray. This article states and proves the idempotent facts, the correspondence, and the biquaternion parametrisation. The material idempotent corollary is [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html); the squaring map is [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html); the biquaternion instance is [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. An **idempotent** is an element $e$ with $e^{2}=e$. A **scaled idempotent of $A^{-}$** is an element $u\in A^{-}$ with $u^{2}=\lambda u$ for a scalar $\lambda$. The reduced polynomial of a degree-two element is $\eta^{2}-\tau(x)\eta+\nu(x)$.

## Idempotents and the Sectors

**Proposition.** The unit $1$ lies in $A^{+}$ and $0\in A^{+}$. If $e\in A^{-}$ and $e^{2}=e$, then $e=0$. The algebra $A^{-}$ is not unital.

*Proof.* $\sigma(1)=1$ because $\sigma$ is a unital anti-automorphism; $0\in A^{\pm}$. For $e\in A^{-}$ one has $e^{2}\in A^{+}$, because $\sigma(e^{2})=(\sigma e)^{2}=(-e)^{2}=e^{2}$. From $e^{2}=e$ it follows that $e\in A^{+}\cap A^{-}=\{0\}$. $\square$

**Proposition (idempotents of $A^{+}$).** If $e\in A^{+}$ and $e^{2}=e$, then $\sigma(e)=e$ and $e$ is an idempotent of $A$. The set of idempotents of $A^{+}$ contains $0$ and $1$. In the matrix and biquaternion instances the idempotents of $A^{+}$ are the Hermitian projections, and the rank-one ones correspond to the material null cone.

*Proof.* The first sentence is the definition of $A^{+}$, and $0,1\in A^{+}$ are idempotents. The matrix and biquaternion identifications are computed below and in [The Two Sectors of the Matrix Algebras](the-two-sectors-of-the-matrix-algebras.html). $\square$

## Scaled Idempotents and the Degree-Two Correspondence

**Proposition (real scalar).** Suppose $\lambda$ is a scalar fixed by $\sigma$ (in particular a real scalar in the real standing setting) and $u\in A^{-}$ satisfies $u^{2}=\lambda u$. Then $\lambda u=0$; if $\lambda\ne0$ then $u=0$. If $\lambda=0$ then $u^{2}=0$ is a nilpotent of the material sector, not a scaled idempotent.

*Proof.* $u^{2}\in A^{+}$, while $\lambda u\in A^{-}$ because $\lambda$ is fixed and $u$ is anti-fixed. From $u^{2}=\lambda u$ one gets $\lambda u\in A^{+}\cap A^{-}=\{0\}$. $\square$

**Proposition (anti-fixed scalar).** Let $\lambda$ be a central element with $\sigma(\lambda)=-\lambda$ and $\lambda\ne0$. The map $e\mapsto u=\lambda e$ is a bijection between the idempotents $e\in A^{+}$ and the elements $u\in A^{-}$ with $u^{2}=\lambda u$, with inverse $u\mapsto e=u/\lambda$. A non-trivial idempotent corresponds to a degree-two element with reduced polynomial $\eta^{2}-\lambda\eta$.

*Proof.* If $e\in A^{+}$ is idempotent, then $\sigma(\lambda e)=\sigma(e)\sigma(\lambda)=e(-\lambda)=-\lambda e$, so $u=\lambda e\in A^{-}$, and $u^{2}=\lambda^{2}e^{2}=\lambda^{2}e=\lambda u$. Conversely, if $u\in A^{-}$ and $u^{2}=\lambda u$, set $e=u/\lambda$; then
$$
\sigma(e)=\sigma(\lambda^{-1})\sigma(u)=(-\lambda^{-1})(-u)=\lambda^{-1}u=e,
$$
so $e\in A^{+}$, and $e^{2}=u^{2}/\lambda^{2}=\lambda u/\lambda^{2}=e$. If $e$ is non-trivial and $u=\lambda e$, then $u$ is not scalar and satisfies $u^{2}-\lambda u=0$, so its reduced polynomial is $\eta^{2}-\lambda\eta$ with $\nu=0$. $\square$

**Theorem (degree-two elements with $\nu=0$).** Let $x\in A^{-}$ be degree-two with reduced polynomial $\eta^{2}-\tau(x)\eta+\nu(x)$, and suppose $\nu(x)=0$ and $\tau(x)$ is central and anti-fixed with $\tau(x)\ne0$. Then
$$
e=\frac{x}{\tau(x)}
$$
is a non-trivial idempotent of $A^{+}$. Conversely every pair $(e,\lambda)$ of a non-trivial idempotent $e\in A^{+}$ and a central anti-fixed $\lambda\ne0$ gives $x=\lambda e\in A^{-}$ with $\nu(x)=0$ and $\tau(x)=\lambda$. This correspondence requires the anti-fixed scalar; in the real standing setting, where the coefficient on $A^{-}$ is fixed by $\sigma$ and hence zero, no such element exists.

*Proof.* $x^{2}=\tau(x)x$ because $\nu(x)=0$; then $e^{2}=x^{2}/\tau(x)^{2}=x/\tau(x)=e$ and
$$
\sigma(e)=\sigma(\tau(x)^{-1}x)=\sigma(x)\sigma(\tau(x)^{-1})=(-x)(-\tau(x)^{-1})=x\tau(x)^{-1}=e,
$$
so $e\in A^{+}$. Conversely $\sigma(\lambda e)=\sigma(e)\sigma(\lambda)=-\lambda e$ puts $x$ in $A^{-}$, and $x^{2}=\lambda^{2}e=\lambda x$; the reduced polynomial of $x=\lambda e$ is $\eta^{2}-\lambda\eta$ when $e$ is non-trivial. $\square$

## The Biquaternion Instance

Let $A=\mathbb B$ with $\sigma={}^{*}$. The informational sector is $\mathbb B_\Psi=\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^{3}\}$; the idempotents are the Hermitian matrices of the matrix image satisfying $E^{2}=E$, that is the orthogonal projections. The rank-one idempotents are
$$
\tilde Q_{\mathrm{id}}(\vec n)=\frac12\bigl(e_t-i\vec n\bigr),\qquad \vec n\in S^{2},
$$
in the basis of the quaternion units; $\tilde Q_{\mathrm{id}}(\vec n)^{2}=\tilde Q_{\mathrm{id}}(\vec n)$, $\tilde Q_{\mathrm{id}}(\vec n)^{*}=\tilde Q_{\mathrm{id}}(\vec n)$, and $\tilde Q_{\mathrm{id}}(-\vec n)=e_t-\tilde Q_{\mathrm{id}}(\vec n)$ is the complementary rank-one idempotent. The set of rank-one Hermitian idempotents is a two-sphere, parametrised bijectively by $\vec n\in S^{2}$.

**The material null cone.** The elements of $\mathcal N^{-}$ are exactly
$$
\tilde Q=2iq'_t\,\tilde Q_{\mathrm{id}}(\vec n),\qquad q'_t\in\mathbb R^{\times},\quad \vec n\in S^{2}.
$$
In coordinates $\tilde Q=iq'_te_t+\vec q$ the parametrisation is equivalent to $|q'_t|=|\vec q|$ and
$$
\tilde Q_{\mathrm{id}}=\frac12\bigl(e_t-i\,\vec q/q'_t\bigr),
$$
so the coordinates $(q'_t,\vec n)$ with $\vec n=\vec q/q'_t$ are unique on $\mathcal N^{-}$; there is no sign identification. The two sheets $q'_t>0$ and $q'_t<0$ are each of the form $\mathbb R_{>0}\times S^{2}$, and the projection $\tilde Q=2iq'_t\tilde Q_{\mathrm{id}}\mapsto\tilde Q_{\mathrm{id}}$ is a trivial fibre bundle over the two-sphere of rank-one idempotents with fibre $\mathbb R^{\times}$.

*Proof.* If $\tilde Q=iq'_te_t+\vec q$ satisfies $N(\tilde Q)=-q'_t{}^{2}+|\vec q|^{2}=0$ and $\tilde Q\ne0$, then $q'_t\ne0$ (else $\vec q=0$), and $\vec n=\vec q/q'_t$ is a unit vector. Conversely every pair $(q'_t,\vec n)\in\mathbb R^{\times}\times S^{2}$ gives such a $\tilde Q$, with
$$
\tilde Q^{2}=-(q'_t{}^{2}+|\vec q|^{2})e_t+2iq'_t\vec q=-2q'_t{}^{2}e_t+2iq'_t{}^{2}\vec n,
$$
and $\tilde Q=2iq'_t\tilde Q_{\mathrm{id}}(\vec n)$ since $2iq'_t\cdot\tfrac12(e_t-i\vec n)=iq'_te_t+q'_t\vec n=iq'_te_t+\vec q$. The coordinates are recovered from $\tilde Q$ by $q'_t$ on $e_t$ and $\vec n=\vec q/q'_t$, so the parametrisation is bijective. $\square$

**The squaring map and the sphere fibres.** For $\tilde Q=iq'_te_t+\vec q$ with $|\vec q|=|q'_t|$,
$$
\tilde Q^{2}=-2q'_t{}^{2}e_t+2iq'_t\vec q=-2q'_t{}^{2}\bigl(e_t-i\,\vec q/q'_t\bigr)=-4q'_t{}^{2}\,\tilde Q_{\mathrm{id}},
$$
which lies on the light cone of $\mathbb B_\Psi$ (in its sheet $q_t<0$) and is a scalar multiple of a rank-one Hermitian idempotent. On the null cone the squaring map is two-to-one onto the sheet $q_t<0$, with fibre $\{\tilde Q,-\tilde Q\}$; over the scalar ray $-a e_t$ with $a>0$ the fibre in $\mathbb B_\Phi$ is the sphere $|\vec q|=\sqrt a$ together with the two points $\pm\sqrt a\,i e_t$, as recorded in [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html).

**The central exchange.** The central $i$ maps $\tilde Q=2iq'_t\tilde Q_{\mathrm{id}}$ to $J(\tilde Q)=i\tilde Q=-2q'_t\tilde Q_{\mathrm{id}}$, a real multiple of a rank-one Hermitian idempotent; this is the precise sense in which the central $i$ carries the material null cone onto the cone over the rank-one idempotents in $\mathbb B_\Psi$. The cone over the rank-one idempotents is the closure of the ray of rank-one positive elements, not the whole positive cone.

## Summary

The material sector contains no non-zero idempotent, while $A^{+}$ contains $0$, $1$ and possibly non-trivial idempotents. A scaled idempotent $u\in A^{-}$ with $u^{2}=\lambda u$ exists only for an anti-fixed central scalar $\lambda$ (in the real setting it collapses to $u=0$ or a nilpotent); then $u=\lambda e$ for a unique idempotent $e\in A^{+}$. Degree-two material elements with $\nu=0$, central anti-fixed non-zero $\tau$ and $x^{2}=\tau x$ give idempotents $e=x/\tau$. In the biquaternion instance the material null cone is $\tilde Q=2iq'_t\tilde Q_{\mathrm{id}}(\vec n)$ with $q'_t\in\mathbb R^{\times}$ and $\vec n\in S^{2}$, a bundle over the two-sphere of rank-one Hermitian idempotents with fibre $\mathbb R^{\times}$ and two sheets.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $e$ | idempotent $e^{2}=e$ |
| $u^{2}=\lambda u$ | scaled idempotent of $A^{-}$ |
| $\lambda$ | central anti-fixed scalar |
| $\tilde Q_{\mathrm{id}}(\vec n)=\tfrac12(e_t-i\vec n)$ | rank-one Hermitian idempotent of $\mathbb B_\Psi$ |
| $\tilde Q=2iq'_t\tilde Q_{\mathrm{id}}(\vec n)$ | material null cone parametrisation |

## Further Reading

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The sector decomposition and the absence of idempotents in $A^{-}$.
- [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The Jordan structure of $A^{+}$.
- [The Null Cones of the Two Sectors](the-null-cones-of-the-two-sectors.html). The cones and their geometry.
- [The Squaring Map Between the Sectors](the-squaring-map-between-the-sectors.html). The squaring map and its sphere fibres.
- [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html). The biquaternion instance.
- [The Two Sectors of the Matrix Algebras](the-two-sectors-of-the-matrix-algebras.html). The matrix idempotents and projections.
