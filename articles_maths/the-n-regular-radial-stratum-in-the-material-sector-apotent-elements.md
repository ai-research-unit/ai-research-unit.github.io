# __The N-Regular Radial Stratum in the Material Sector: Apotent Elements__

## Introduction

The open stratum of the material sector is the cell

$$
\Sigma_{11}\cap\mathbb{B}_{\Phi}
=\left\{i q'_t e_t+\vec q\ :\ \vec q\neq0,\ q'_t{}^2\neq\lvert\vec q\rvert^2\right\}.
$$

It is the complement of the N-null cone $q'_t{}^2=\lvert\vec q\rvert^2$ and of the imaginary scalar line $\vec q=0$ inside the four-dimensional sector $\mathbb{B}_{\Phi}=\{iq'_te_t+\vec q\}$. Both forbidden sets are closed with empty interior, so the cell is open and dense and has real dimension four. Its characteristic polynomial is $\zeta^2-2iq'_t\zeta+N$ with $N=-q'_t{}^2+\lvert\vec q\rvert^2$, its roots are $\eta_{\pm}=i(q'_t\pm\lvert\vec q\rvert)$, and the two roots are distinct and non-zero exactly under the two predicates; the cell is **apotent**. The norm is real on the sector and changes sign inside the cell, so the cell has three connected components: one positive N-regular and two negative N-regular.

This article defines the cell, proves its dimension and its components, computes the spectrum and the potency, states the sign refinement under the heading *Positive N-Regular and Negative N-Regular*, determines the boundaries, the action of the congruence group on the cell, the squaring map and the passage to the informational sector by the central $i$. It is the mathematics introduction to the physics article [The N-Regular Radial Stratum in the Material Sector: Mass in Motion](../articles_physics/the-n-regular-radial-stratum-in-the-material-sector-mass-in-motion.html), which reads one of the three components. The sector lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html), the overview of the four cells of the sector is [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html), and the stratum over the whole algebra is [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html) |
| the potency assignment | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the sector and its forms | [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) |
| the forms and the norms on the sector | [The Forms, the Polarizations and the Norms in the Material Sector](material-theory-forms-polarizations-and-norms.html) |
| the level sets of $N$ and the topology of the cone | [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html) |
| the congruence group and the orbits | [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html) |
| the characteristic polynomial and the eigenvalues | [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$; the quaternion conjugation is ${}^{\natural}$ and the Hermitian conjugation is ${}^{*}=\overline{\cdot}\circ{}^{\natural}$. The material sector is

$$
\mathbb{B}_{\Phi}=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\}
=\{i q'_t e_t+\vec q:\ q'_t\in\mathbb{R},\ \vec q\in\mathbb{R}^3\},
\qquad \vec q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z .
$$

The physics series writes the same coordinates $p_0,\vec p$; the two letters name one coordinate pair. On the sector the two predicates of the partition are

$$
N(\tilde Q)=Q_t^2+B^2=-q'_t{}^2+\lvert\vec q\rvert^2,\qquad
B^2(\tilde Q)=Q_x^2+Q_y^2+Q_z^2=\lvert\vec q\rvert^2 ,
$$

and the form $H=q'_t{}^2+\lvert\vec q\rvert^2$ is positive definite. The stratum $\Sigma_{11}$ is $\{N\neq0,\ B^2\neq0\}$, so the cell of this article is

$$
\Sigma_{11}\cap\mathbb{B}_{\Phi}=\{N\neq0,\ B^2\neq0\}
=\{\vec q\neq0,\ q'_t{}^2\neq\lvert\vec q\rvert^2\}.
$$

**Proposition (the cell is the open dense complement).** The cell is the complement of the closed set $\{N=0\}\cup\{B^2=0\}$ in $\mathbb{B}_\Phi$; it is open, dense, and of real dimension $4$.

*Proof.* $\{N=0\}$ is the double cone $q'_t{}^2=\lvert\vec q\rvert^2$ and $\{B^2=0\}$ is the line $\vec q=0$; both are closed, and neither has interior: a point of the cone is a limit of $N>0$ points and of $N<0$ points, and a point of the line is a limit of points with $\vec q\neq0$. Hence the complement is open and dense. It is a non-empty open subset of the four-dimensional real vector space $\mathbb{B}_{\Phi}$, so its dimension is $4$.

## Dimension and the Three Components

**Theorem (the components of the cell).** The cell $\Sigma_{11}\cap\mathbb B_\Phi$ has exactly three connected components:

1. the **positive N-regular** region $\{N>0\}=\{\lvert q'_t\rvert<\lvert\vec q\rvert\}$, which is connected;
2. the sheet $\{q'_t>\lvert\vec q\rvert\}$ of the region $\{N<0\}$;
3. the sheet $\{q'_t<-\lvert\vec q\rvert\}$ of the region $\{N<0\}$.

The two sheets of the negative N-regular region are convex, hence connected, and no path in the cell joins one to the other or to the positive N-regular region.

*Proof.* On the region $\{N<0\}$ one has $q'_t{}^2>\lvert\vec q\rvert^2$, so $q'_t$ never vanishes there and its sign is locally constant; hence a path in the cell that stays in $\{N<0\}$ stays in one of the two sets $\{q'_t>\lvert\vec q\rvert\}$ and $\{q'_t<-\lvert\vec q\rvert\}$. A path from one of them to the other would meet the locus $q'_t=0$, where $\lvert q'_t\rvert<\lvert\vec q\rvert$ because $\vec q\neq0$, that is the region $\{N>0\}$; so the two sheets cannot be joined through the cell. Each sheet is convex: for two points of $\{q'_t>\lvert\vec q\rvert\}$ and $s\in[0,1]$,

$$
s q'_{1t}+(1-s)q'_{2t}>s\lvert\vec q_1\rvert+(1-s)\lvert\vec q_2\rvert\ge\lvert s\vec q_1+(1-s)\vec q_2\rvert ,
$$

and likewise with the reversed inequality. The region $\{N>0\}=\{\lvert q'_t\rvert<\lvert\vec q\rvert\}$ is connected: the map

$$
(q'_t,\vec q)\longmapsto \left(\lvert\vec q\rvert,\ \vec q/\lvert\vec q\rvert,\ q'_t/\lvert\vec q\rvert\right)
$$

is a homeomorphism of $\{N>0\}$ onto $\mathbb R_{>0}\times S^2\times(-1,1)$, a connected set. The three sets are non-empty and their union is the cell, so the cell has these three components and no more.

**Corollary (the level sets).** For $m>0$ the level $N=-m^2$ is the two-sheeted hyperboloid $q'_t=\pm\sqrt{m^2+\lvert\vec q\rvert^2}$, two copies of $\mathbb R^3$, one in each negative N-regular component; for $s>0$ the level $N=s^2$ is the one-sheeted hyperboloid $\lvert\vec q\rvert=\sqrt{s^2+q'_t{}^2}$, homeomorphic to $S^2\times\mathbb R$, which is the positive N-regular component. The chart $(H,N,\vec q/\lvert\vec q\rvert)$ maps each of the two negative sheets $q'_t>0$ and $q'_t<0$ and each of the two halves $\{q'_t>0\}$, $\{q'_t<0\}$ of the positive N-regular region diffeomorphically onto its image; it does not separate the two halves, since $H$ and $N$ carry only $q'_t{}^2$. The identities $H+N=2\lvert\vec q\rvert^2$ and $H-N=2q'_t{}^2$ recover the two coordinates up to the sign of $q'_t$.

*Proof.* The level sets are the displayed quadrics; on $N=s^2>0$ the direction $\vec q/\lvert\vec q\rvert$ of the sphere is defined everywhere because $\vec q\neq0$, and the radius $\lvert\vec q\rvert=\sqrt{s^2+q'_t{}^2}$ is determined by $q'_t$. The identities $H+N=2\lvert\vec q\rvert^2$ and $H-N=2q'_t{}^2$ are immediate.

**Remark (the complex stratum has no sign).** Over $\mathbb B$ the stratum $\Sigma_{11}=\{N\neq0,\ B^2\neq0\}$ is a complex open set of complex dimension $4$; its complement is the union of two complex hypersurfaces of real codimension two, so $\Sigma_{11}$ is path-connected. The three components of this article are a property of the real form $\mathbb B_\Phi$: the sign of the real quadratic form $N$ splits a set that is connected over $\mathbb C$.

## The Spectrum and the Potency

**Proposition (characteristic polynomial and roots).** For $\tilde Q=iq'_te_t+\vec q$, the characteristic polynomial is

$$
p_{\tilde Q}(\zeta)=\zeta^2-2Q_t\zeta+N=\zeta^2-2iq'_t\zeta-q'_t{}^2+\lvert\vec q\rvert^2,
$$

whose roots are

$$
\eta_{\pm}=i\left(q'_t\pm\lvert\vec q\rvert\right).
$$

*Proof.* The Cayley–Hamilton identity $\tilde Q^2-2Q_t\tilde Q+Ne_t=0$ of the biquaternion algebra gives the characteristic polynomial; with $Q_t=iq'_t$ and $N=-q'_t{}^2+\lvert\vec q\rvert^2$ the discriminant is $4(Q_t^2-N)=4(-q'_t{}^2+q'_t{}^2-\lvert\vec q\rvert^2)=-4\lvert\vec q\rvert^2$, and its square roots are $\pm2i\lvert\vec q\rvert$; hence $\eta_\pm=iq'_t\pm i\lvert\vec q\rvert$.

**Corollary (distinct and non-zero).** On the cell the two roots are purely imaginary, distinct and non-zero. They are distinct because $\eta_+-\eta_-=2i\lvert\vec q\rvert\neq0$, and non-zero because $\eta_+\eta_-=N(\tilde Q)\neq0$. Their sum is $2iq'_t$; their product is $N(\tilde Q)$.

**Proposition (the spectral decomposition leaves the sector).** With $\vec n=\vec q/\lvert\vec q\rvert\in S^2$ and $\tilde\Pi_{\mathrm{id},\pm}(\vec n)=\frac12(e_t\pm i\vec n)$, the two idempotents are orthogonal rank-one Hermitian idempotents, and

$$
\tilde Q=i\left(q'_t-\lvert\vec q\rvert\right)\tilde\Pi_{\mathrm{id},+}(\vec n)
+i\left(q'_t+\lvert\vec q\rvert\right)\tilde\Pi_{\mathrm{id},-}(\vec n).
$$

*Proof.* $\tilde\Pi_{\mathrm{id},\pm}(\vec n)^2=\frac14(e_t\pm2i\vec n+(i\vec n)^2)=\frac14(e_t\pm2i\vec n+e_t)=\tilde\Pi_{\mathrm{id},\pm}(\vec n)$, because $(i\vec n)^2=(i)^2\vec n^2=-(-e_t)=e_t$ for $\lvert\vec n\rvert=1$; the product $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=\frac14(e_t-(i\vec n)^2)=\frac14(e_t-e_t)=0$; and the two are Hermitian because $(i\vec n)^*=i\vec n$ for real $\vec n$. Writing $\eta_1=i(q'_t-\lvert\vec q\rvert)$ and $\eta_2=i(q'_t+\lvert\vec q\rvert)$, the displayed combination equals

$$
\frac{\eta_1+\eta_2}{2}\,e_t+\frac{\eta_1-\eta_2}{2}\,i\vec n
=iq'_te_t+\lvert\vec q\rvert\vec n=\tilde Q,
$$

since $\eta_1+\eta_2=2iq'_t$ and $\frac{i}{2}(\eta_1-\eta_2)=\frac{i}{2}(-2i\lvert\vec q\rvert)=\lvert\vec q\rvert$. Each orthogonal idempotent has trace $2\,\mathrm{Sc}\,\tilde\Pi_{\mathrm{id},\pm}=2\cdot\frac12=1$ and determinant zero, so it has rank one.

**Remark (why the decomposition is not an eigenbasis in the sector).** The two spectral idempotents are Hermitian, hence lie in $\mathbb B_\Psi$; no non-zero idempotent lies in $\mathbb B_\Phi$ (the proof is in [The N-Null Radial Stratum in the Material Sector: Scaled Idempotent Elements](the-n-null-radial-stratum-in-the-material-sector-scaled-idempotent-elements.html)). The spectrum of an element of the material sector is therefore carried by idempotents of the other sector: the eigenbasis of a material element is written in $\mathbb B_\Psi$, and the spectral decomposition of a material element leaves the sector.

**Theorem (potency).** The stratum $\Sigma_{11}$ is apotent: for $\tilde Q\in\Sigma_{11}\cap\mathbb B_\Phi$ and $\lambda\neq0$ no element $\lambda\tilde Q$ is idempotent, unipotent or nilpotent.

*Proof.* A non-zero scalar multiple $\lambda\tilde Q$ has spectrum $\{\lambda\eta_+,\lambda\eta_-\}$, a pair of distinct non-zero numbers. An idempotent has spectrum contained in $\{0,1\}$, a nilpotent has spectrum $\{0,0\}$, and a unipotent has spectrum $\{1,1\}$; no such spectrum is a pair of distinct non-zero numbers. Hence no shape is attained, and the element is apotent by [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html).

**Proposition (invertibility and inverse).** $\tilde Q\in\Sigma_{11}\cap\mathbb B_\Phi$ is invertible exactly when $N(\tilde Q)\neq0$, and then

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)}=\frac{iq'_te_t-\vec q}{-q'_t{}^2+\lvert\vec q\rvert^2},
$$

which again lies in $\mathbb B_\Phi$. The cell is exactly the set of invertible elements of the sector with two distinct eigenvalues.

*Proof.* $\tilde Q\tilde Q^{\natural}=N(\tilde Q)e_t$ gives the inverse when $N\neq0$. Since $N$ is real on the sector, $\tilde Q^{-1}$ is proportional to $\tilde Q^{\natural}$, and $(\tilde Q^{\natural})^*=-\tilde Q^{\natural}$ as well; alternatively $(\tilde Q^{-1})^*=(\tilde Q^*)^{-1}=(-\tilde Q)^{-1}=-\tilde Q^{-1}$. Invertibility is $N\neq0$ and two distinct eigenvalues is $\lvert\vec q\rvert\neq0$, by the roots above.

## Positive N-Regular and Negative N-Regular

The norm $N$ is real on the sector and indefinite of inertia $(3,1)$; the predicate $N\neq0$ is therefore two regions, and the two names are the sign of $N$.

**Definition.** An element of $\mathbb B_\Phi$ is **positive N-regular** when $N>0$ and **negative N-regular** when $N<0$.

**Theorem (the sign split of the cell).** The cell splits as

$$
\Sigma_{11}\cap\mathbb B_\Phi
=\{N>0\}\sqcup\{N<0\},
\qquad
\{N>0\}=\{\lvert q'_t\rvert<\lvert\vec q\rvert\},
\qquad
\{N<0\}=\{q'_t>\lvert\vec q\rvert\}\sqcup\{q'_t<-\lvert\vec q\rvert\}.
$$

The positive N-regular part is one connected component; the negative N-regular part has two, and they are the sheets of the double cone $N=0$. The two signs are not the two signs of $q'_t$: the positive N-regular component meets $q'_t=0$ along $\{\vec q\neq0\}$, and the negative N-regular part occurs for both signs of $q'_t$.

*Proof.* $N=-q'_t{}^2+\lvert\vec q\rvert^2$: $N>0$ is $\lvert q'_t\rvert<\lvert\vec q\rvert$, and $N<0$ is $\lvert q'_t\rvert>\lvert\vec q\rvert$, which is the disjoint union of $\{q'_t>\lvert\vec q\rvert\}$ and $\{q'_t<-\lvert\vec q\rvert\}$. The connectedness and the separation of the three sets are the theorem of the previous section. At $q'_t=0$ and $\vec q\neq0$, $N=\lvert\vec q\rvert^2>0$, so the positive N-regular component contains the hyperplane section $q'_t=0$; at $q'_t$ of either sign with $\lvert q'_t\rvert>\lvert\vec q\rvert$, $N<0$.

**Proposition (the refined partition of the sector).** Splitting the N-regular radial cell by the sign of $N$, the sector has five non-empty cells and eight connected components:

| cell | condition | dim | components | sign of $N$ | potency class |
|---|---|---:|---|---|---|
| $\Sigma_{11}^{+}$ | $\vec q\neq0,\ \lvert q'_t\rvert<\lvert\vec q\rvert$ | 4 | 1 | $+$ | apotent |
| $\Sigma_{11}^{-}$ | $\vec q\neq0,\ \lvert q'_t\rvert>\lvert\vec q\rvert$ | 4 | 2: $\{q'_t>\lvert\vec q\rvert\}$, $\{q'_t<-\lvert\vec q\rvert\}$ | $-$ | apotent |
| $\Sigma_{10}$ | $\vec q=0,\ q'_t\neq0$ | 1 | 2 half-lines | $-$ only | scaled unipotent |
| $\Sigma_{01}$ | $q'_t{}^2=\lvert\vec q\rvert^2,\ \vec q\neq0$ | 3 | 2 sheets | $0$ | scaled idempotent |
| $\Sigma_{00}$ | $0$ | 0 | 1 | $0$ | nilpotent |

The count is $1+2+2+2+1=8$. Of the six nominal cells — three N-regularity cases times two radiality cases — one is empty: the N-regular non-radial cell is sign-pure, negative N-regular throughout.

*Proof.* The cells are the strata restricted to the sector; the components are the theorem above together with the material scalar line and cone; the direction of the sign is that of $N=-q'_t{}^2+\lvert\vec q\rvert^2$.

**Theorem (the exchange).** The map $J=L_{ie_t}$ sends $\mathbb B_\Phi$ onto $\mathbb B_\Psi$ by $i(iq'_te_t+\vec q)=-q'_te_t+i\vec q$, that is $(q'_t,\vec q)\mapsto(q_t,\vec q')=(-q'_t,\vec q)$. It satisfies

$$
N(J\tilde Q)=-N(\tilde Q),\qquad B^2(J\tilde Q)=-B^2(\tilde Q),
$$

so it carries the cell onto $\Sigma_{11}\cap\mathbb B_\Psi$ and exchanges positive N-regular with negative N-regular. It sends the positive N-regular component of the material cell onto the negative N-regular component of the informational cell, and the two negative N-regular components onto the two components of the positive N-regular region of the informational sector.

*Proof.* The coordinate action gives $N(J\tilde Q)=q_t^2-\lvert\vec q'\rvert^2=q'_t{}^2-\lvert\vec q\rvert^2=-N(\tilde Q)$ and $B^2(J\tilde Q)=-\lvert\vec q'\rvert^2=-\lvert\vec q\rvert^2=-B^2(\tilde Q)$. The zero and non-zero values of both predicates are preserved, so $J\Sigma_{11}=\Sigma_{11}\cap\mathbb B_\Psi$; the sign of $N$ is reversed, and the component $N>0$ is sent to the negative N-regular region $\{q_t^2<\lvert\vec q'\rvert^2\}$, which is connected in $\mathbb B_\Psi$. The two negative N-regular sheets $\{q'_t>|\vec q|\}$ and $\{q'_t<-|\vec q|\}$ are sent to the sets $\{q_t<-\lvert\vec q'\rvert\}$ and $\{q_t>\lvert\vec q'\rvert\}$, the two components of the positive N-regular region of the informational sector.

**Remark (no sign on the algebra).** On $\mathbb B$ the norm $N$ is complex-valued and has no sign; the split by sign is a property of the real form that is the sector. The two names *positive N-regular* and *negative N-regular* are the sign of $N$ on the sector and nothing else: they do not mean that an element is a positive matrix, a state, or a member of the positive cone. The positive cone $C=\{\tilde Q\in\mathbb B_\Psi:\tilde Q\ge0\}$ is an object of the informational sector alone.

## Boundaries and Closures

**Proposition (boundary and closure).** In $\mathbb B_\Phi$,

$$
\partial\left(\Sigma_{11}\cap\mathbb B_\Phi\right)
=\left\{N=0\right\}\cup\left\{\vec q=0\right\},
\qquad
\overline{\Sigma_{11}\cap\mathbb B_\Phi}=\mathbb B_\Phi .
$$

The boundary is the union of the N-null cone and the imaginary scalar line; the cone part is the boundary of the positive N-regular region and of both sheets of the negative N-regular region, and the scalar line is the boundary of the two negative N-regular sheets and of the positive N-regular region.

*Proof.* The cell is the complement of the closed set $\{N=0\}\cup\{\vec q=0\}$, so its boundary is contained in that set. Every point of $\{N=0\}$ is a limit of points with $N>0$ and of points with $N<0$: perturb $q'_t$ in either direction. Every point $iq'_te_t$ of the scalar line is a limit of points with $\vec q\neq0$: take $\vec q$ small; then $N=-q'_t{}^2+\lvert\vec q\rvert^2$, which is negative for $\lvert\vec q\rvert<\lvert q'_t\rvert$ and, when $q'_t=0$, positive. Hence every point of the union is in the boundary, and the complement is dense, so the closure is all of $\mathbb B_\Phi$.

**Remark (the apex).** The origin belongs to both walls and to none of the four strata except $\Sigma_{00}$; it is the apex of the cone and it is a limit of all three components of the cell. The two negative N-regular sheets are separated by the apex alone: in the punctured sector they remain distinct.

## The Congruence Group on the Cell

**Definition.** For $\tilde Q\in\mathbb B$ the congruence operator is $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^*$. For $X\in\mathbb B_\Phi$ one has $(\tilde QX\tilde Q^*)^*=\tilde Q X^*\tilde Q^*=-\tilde QX\tilde Q^*$, so $\mathrm{Sd}_{\tilde Q}$ preserves the sector.

**Proposition (norm identity).** For $\tilde Q\in\mathbb B$ and $X\in\mathbb B_\Phi$,

$$
N(\mathrm{Sd}_{\tilde Q}(X))=\lvert N(\tilde Q)\rvert^2N(X).
$$

*Proof.* $N$ is multiplicative on $\mathbb B$, $N(\tilde Q^*)=\overline{N(\tilde Q)}$, and hence $N(\tilde QX\tilde Q^*)=N(\tilde Q)N(X)N(\tilde Q^*)=\lvert N(\tilde Q)\rvert^2N(X)$.

**Proposition (the effective group).** Let $G_1=\{\tilde Q\in\mathbb B^\times:\lvert N(\tilde Q)\rvert=1\}$. Its action on $\mathbb B_\Phi$ preserves $N$ and each of the three components of the cell. The kernel of the action on the sector is the scalar phase group $\{e^{i\theta}e_t\}$, and $G_1/\{e^{i\theta}e_t\}\cong \mathrm{PSL}_2(\mathbb C)\cong \mathrm{SO}^+(1,3)$, the proper orthochronous group of the quadratic form $q'_t{}^2-\lvert\vec q\rvert^2$.

*Proof.* The norm identity gives the preservation of $N$ when $\lvert N(\tilde Q)\rvert=1$; the sign of $N$ and the sign of $q'_t$ on $\{N<0\}$ are continuous invariants of the action, so each component is preserved. A congruence that is the identity on $\mathbb B_\Phi$ is the identity on the complex span of the sector, that is on $\mathbb B$; then $\tilde Qe_t\tilde Q^*=e_t$ gives $\tilde Q\tilde Q^*=e_t$, and $\tilde QX=X\tilde Q$ for every $X$ gives that $\tilde Q$ is central, $\tilde Q=\lambda e_t$ with $\lvert\lambda\rvert=1$. The quotient $G_1/\{e^{i\theta}e_t\}$ is $\{\tilde Q:N=1\}/\{\pm1\}$, which in the matrix model is $\mathrm{SL}_2(\mathbb C)/\{\pm1\}=\mathrm{PSL}_2(\mathbb C)$ acting on the Hermitian matrices by $H\mapsto \tilde QH\tilde Q^{*}$, the proper orthochronous Lorentz group of $\det H=q_t^2-\lvert\vec q'\rvert^2$; on $\mathbb B_\Phi=i\mathbb B_\Psi$ the action is the same through $X=iH$.

**Theorem (the orbits on the cell).** On each level set $N=c$ with $c\in\mathbb R^\times$, the group $G_1$ is transitive on each connected component: one orbit on the one-sheeted hyperboloid $N=c>0$, and two orbits on the two-sheeted hyperboloid $N=c<0$. Positive dilations $\mathrm{Sd}_{\lambda e_t}$ with $\lambda>0$ multiply $X$ by $\lambda^2$ and $N(X)$ by $\lambda^4$. Hence the orbits of the full invertible congruence group on the cell are exactly the three components of the cell, and the orbit invariant is the component together with the sign of $N$.

*Proof.* For $c>0$: given $X$ with $N(X)=c$, a rotation brings $\vec q$ to the line of $\vec e_x$, and a boost of the same rotation plane brings $q'_t$ to zero; the standard vector is $\vec q=\sqrt c\,\vec e_x$. For $c<0$: a rotation and a boost along the direction of $\vec q$ bring $X$ to $\pm\sqrt{-c}\,e_t$, the sign being the sign of $q'_t$; hence the two sheets are two orbits. Both operations lie in $G_1$, which contains the rotation group and the boosts as the images of the unitary and $\mathrm{SL}_2(\mathbb C)$ subgroups. A dilation $\mathrm{Sd}_{\lambda e_t}(X)=\lambda e_tX\lambda e_t = \lvert\lambda\rvert^2X$ gives $N\mapsto\lvert\lambda\rvert^4N$ for real $\lambda>0$, so any two values of $N$ of one sign are matched by a dilation; composing a dilation with an element of $G_1$ joins any two points of one component.

**Corollary (the orbit invariant).** The pair (component, $N$) is a complete invariant of the action of the norm-preserving group $G_1$ on the cell. The sign of $N$ is not a function of $\lvert N\rvert$: an element of the positive N-regular component and an element of a negative N-regular component with the same $\lvert N\rvert$ lie in different orbits.

## Squaring and the Sector Map

**Proposition (the square).** For $\tilde Q=iq'_te_t+\vec q\in\Sigma_{11}\cap\mathbb B_\Phi$,

$$
\tilde Q^2=-\left(q'_t{}^2+\lvert\vec q\rvert^2\right)e_t+2iq'_t\vec q,
$$

so that $N(\tilde Q^2)=N(\tilde Q)^2>0$. If $q'_t\neq0$ then $\tilde Q^2\in\Sigma_{11}\cap\mathbb B_\Psi$ with coordinates $q_t=-(q'_t{}^2+\lvert\vec q\rvert^2)$ and $\vec q'=2q'_t\vec q$; if $q'_t=0$ then $\tilde Q^2=-\lvert\vec q\rvert^2e_t\in\Sigma_{10}\cap\mathbb B_\Psi$, on the half-line $q_t<0$ of the scalar line.

*Proof.* The square is $\tilde Q^2=(iq'_te_t)^2+2iq'_t e_t\vec q+\vec q^2=-q'_t{}^2e_t+2iq'_t\vec q-\lvert\vec q\rvert^2e_t$. The multiplicity of $N$ gives $N(\tilde Q^2)=N(\tilde Q)^2>0$. On the sector the coordinates of the Hermitian element are $q_t=-(q'_t{}^2+\lvert\vec q\rvert^2)$ and $i\vec q'=2iq'_t\vec q$, so $\vec q'=2q'_t\vec q$; its vector part vanishes exactly when $q'_t=0$, since $\vec q\neq0$. In that case $q_t=-\lvert\vec q\rvert^2\neq0$ and the square is on the scalar line with $B^2=0$.

**Remark (the sign is lost).** $N(\tilde Q^2)=N(\tilde Q)^2>0$ for every N-regular element of either sector: squaring a negative N-regular element produces a positive N-regular element (or a point of the half-line $q_t>0$ of the scalar line) and never a negative N-regular one. The image of the cell under squaring is the set $\{q_t<0,\ N>0\}$ of the informational sector; its part off the scalar line is one component of $\Sigma_{11}\cap\mathbb B_\Psi$, and its points on the scalar line are the half-line $q_t<0$.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$ the stratum $\Sigma_{11}=\{N\neq0,\ B^2\neq0\}$ is the apotent stratum: the element has two distinct non-zero complex eigenvalues, it is invertible, and no non-zero multiple is idempotent, unipotent or nilpotent. The general article [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html) proves the seven descriptions, the geometry, the parametrisation, the products and the inverses over $\mathbb B$ and lists the real slices. This article is the restriction to one real slice, the material sector, with two additions: the sign of the real norm, which the complex stratum does not see, and the pairing with the informational sector by the central $i$.

**The other sector.** The map $J$ carries the material cell onto the informational cell of the same indices and exchanges positive N-regular with negative N-regular; it sends the positive N-regular component to the negative N-regular component of $\mathbb B_\Psi$ and the two negative N-regular sheets to the two components of the positive N-regular region of $\mathbb B_\Psi$. The sign is a property of the sector and not of the stratum: the same complex stratum has three components on one sector and three on the other, with the signs interchanged.

**The sector overview.** The three components, the two signs and the squaring map are stated in summary form in [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html); the dimension counts, the level sets and the topology of the cone are in [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html).

## Limits

The article is algebra and geometry on the real form $\mathbb B_\Phi$. It uses the two predicates, the quadratic form $N$, the conjugation, the congruence group and the central $i$. It does not define a mass, an energy, a four-momentum, a rest frame, a mass shell or a spacetime, and it does not identify a component with a physical branch: the sign of $N$ is the sign of a quadratic form on the sector, and the reading of the negative N-regular sheet $q'_t>|\vec q|$ as the timelike branch of a massive four-momentum belongs to the physics article. The positive N-regular component is not called a state, and the positive cone of the informational sector is not a subset of this sector.

## Summary

The material sector holds the cell $\Sigma_{11}\cap\mathbb B_\Phi=\{\vec q\neq0,\ q'_t{}^2\neq\lvert\vec q\rvert^2\}$, the complement of the N-null cone and the imaginary scalar line, open and dense of real dimension $4$.

- The cell has three components: the positive N-regular region $\{N>0\}=\{\lvert q'_t\rvert<\lvert\vec q\rvert\}$, connected, and the two negative N-regular sheets $\{q'_t>\lvert\vec q\rvert\}$ and $\{q'_t<-\lvert\vec q\rvert\}$, both convex. The sign of $N$ and the component are the orbit invariants.
- The spectrum is $\{i(q'_t+\lvert\vec q\rvert),\ i(q'_t-\lvert\vec q\rvert)\}$, purely imaginary, distinct and non-zero; the element is apotent, invertible with inverse $\tilde Q^{\natural}/N(\tilde Q)$ in the sector, and its spectral idempotents $\tilde\Pi_{\mathrm{id},\pm}(\vec q/\lvert\vec q\rvert)$ are Hermitian, hence outside the sector.
- The section *Positive N-Regular and Negative N-Regular* states the sign split; the exchange $J=L_{ie_t}$ reverses the sign of $N$ and of $B^2$, carries the cell to $\Sigma_{11}\cap\mathbb B_\Psi$ and swaps positive N-regular with negative N-regular.
- The boundary is the union of the N-null cone and the imaginary scalar line, and the closure is the whole sector. The congruence group preserves the sector, has norm identity $N(\mathrm{Sd}_QX)=|N(Q)|^2N(X)$, effective action $\mathrm{SO}^+(1,3)$ on the $|N|=1$ subgroup, and orbits exactly the three components.
- Squaring gives $\tilde Q^2=-(q'_t{}^2+\lvert\vec q\rvert^2)e_t+2iq'_t\vec q$ with $N(\tilde Q^2)=N(\tilde Q)^2>0$: it lands in $\Sigma_{11}\cap\mathbb B_\Psi$ for $q'_t\neq0$ and on the half-line $q_t<0$ of $\Sigma_{10}\cap\mathbb B_\Psi$ for $q'_t=0$; the sign of $N$ is lost.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Phi$ | material sector $\{iq'_te_t+\vec q\}$, $q'_t\in\mathbb R$, $\vec q\in\mathbb R^3$ |
| $\tilde Q=iq'_te_t+\vec q$ | material element; physics writes $p_0,\vec p$ |
| $N$ | $Q_t^2+B^2$; on the sector $-q'_t{}^2+\lvert\vec q\rvert^2$ |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$; on the sector $\lvert\vec q\rvert^2$ |
| $H$ | $q'_t{}^2+\lvert\vec q\rvert^2$, positive definite |
| $\eta_\pm$ | $i(q'_t\pm\lvert\vec q\rvert)$, the two roots |
| $\tilde\Pi_{\mathrm{id},\pm}(\vec n)$ | $\frac12(e_t\pm i\vec n)$, rank-one Hermitian idempotents |
| $\mathrm{Sd}_{\tilde Q}$ | congruence $X\mapsto\tilde QX\tilde Q^*$ |
| $G_1$ | $\{\tilde Q\in\mathbb B^\times:\lvert N(\tilde Q)\rvert=1\}$ |
| $J=L_{ie_t}$ | the exchange $X\mapsto iX$, $N\mapsto-N$, $B^2\mapsto-B^2$ |

## Further Reading

- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The sector lead: the sector, the forms and the four strata.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html). The overview of the four cells of the sector.
- [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html). The same stratum over the whole algebra and all its real slices.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html). The two predicates and the partition.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The four potency classes and their shapes.
- [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The level sets and the topology of the cone.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The group action on the components.
- [The N-Regular Radial Stratum in the Material Sector: Mass in Motion](../articles_physics/the-n-regular-radial-stratum-in-the-material-sector-mass-in-motion.html). The physics reading of the negative N-regular branch.
