# __The N-Regular Radial Stratum in the Informational Sector: Apotent Elements__

## Introduction

The open stratum of the informational sector is the cell

$$
\Sigma_{11}\cap\mathbb{B}_{\Psi}
=\left\{q_t e_t+i\vec q'\ :\ \vec q'\neq0,\ q_t^2\neq\lvert\vec q'\rvert^2\right\}.
$$

It is the complement of the N-null cone $q_t^2=\lvert\vec q'\rvert^2$ and of the real scalar line $\vec q'=0$ inside the four-dimensional sector $\mathbb{B}_\Psi=\{q_te_t+i\vec q'\}$. The cell is open and dense of real dimension $4$ and has three connected components: the two components $\{q_t>\lvert\vec q'\rvert\}$ and $\{q_t<-\lvert\vec q'\rvert\}$ of the positive N-regular region, and the negative N-regular region $\{\lvert q_t\rvert<\lvert\vec q'\rvert\}$, which is connected. The spectrum is the pair $\eta_\pm=q_t\pm\lvert\vec q'\rvert$, real, distinct and non-zero on the cell; the element is apotent and has an orthogonal eigenbasis of rank-one Hermitian idempotents. The trace-one hyperplane $q_t=\tfrac12$ cuts the cell in the interior of a ball and the exterior of a sphere: the interior is the mixed and polarised part of the state set, the sphere is the pure boundary, the exterior is negative N-regular and contains no state, and the centre is the maximally mixed state.

This article defines the cell, proves its dimension and its three components, computes the spectrum, the eigenbasis, the potency and the inverse, states the sign refinement under the heading *Positive N-Regular and Negative N-Regular*, determines the positive cone, the trace-one section, the boundary, the action of the adjoint group, the squaring map and the passage by $J$. It is the mathematics introduction to the physics article [The N-Regular Radial Stratum in the Informational Sector: Mixed and Polarised States](../articles_physics/the-n-regular-radial-stratum-in-the-informational-sector-mixed-and-polarised-states.html). The informational lead is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), the sector article is [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), and the stratum over the whole algebra is [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html).

## The Source Table

| mathematical content | source article |
|---|---|
| the two predicates and the four strata | [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the stratum over the whole algebra | [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html) |
| the potency assignment | [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html) |
| the sectors and their forms | [The Two Sectors and Informational-Material Relations on Biquaternions](the-two-sectors-and-informational-material-relations-on-biquaternions.html) |
| the informational sector and the positive cone | [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html) |
| the states, the purity and the trace-one section | [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) |
| the characteristic polynomial and the eigenbasis | [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html) |

## Conventions and the Cell

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and central imaginary $i$; the Hermitian conjugation is ${}^{*}=\overline{\cdot}\circ{}^{\natural}$. The informational sector is

$$
\mathbb B_\Psi=\{q_te_t+i\vec q':\ q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\}.
$$

The physics series writes the same coordinates $h_t,\vec h$. On the sector the predicates are

$$
N(\tilde Q)=Q_t^2+B^2=q_t^2-\lvert\vec q'\rvert^2,\qquad
B^2(\tilde Q)=Q_x^2+Q_y^2+Q_z^2=-\lvert\vec q'\rvert^2,\qquad
H(\tilde Q)=q_t^2+\lvert\vec q'\rvert^2,
$$

and $H$ is positive definite. The stratum $\Sigma_{11}$ is $\{N\neq0,\ B^2\neq0\}$, so its intersection with the sector is the cell $\{\vec q'\neq0,\ q_t^2\neq\lvert\vec q'\rvert^2\}$.

**Proposition (the cell is the open dense complement).** The cell is the complement of the closed set $\{N=0\}\cup\{B^2=0\}$; it is open, dense and of real dimension $4$.

*Proof.* $\{N=0\}$ is the double cone $q_t^2=\lvert\vec q'\rvert^2$ and $\{B^2=0\}$ is the real scalar line $\vec q'=0$; both are closed and neither has interior. The complement is a non-empty open set in the four-dimensional real vector space $\mathbb B_\Psi$.

## Dimension and the Three Components

**Theorem (the components of the cell).** The cell has exactly three connected components:

1. the positive definite component $\{q_t>\lvert\vec q'\rvert\}$ of the positive N-regular region;
2. the negative definite component $\{q_t<-\lvert\vec q'\rvert\}$ of the positive N-regular region;
3. the negative N-regular region $\{N<0\}=\{\lvert q_t\rvert<\lvert\vec q'\rvert\}$, which is connected.

The two components of the positive N-regular region are convex; the negative N-regular region is connected and is the union of its two pieces $\{q_t\ge0\}$ and $\{q_t\le0\}$ along the hyperplane section $q_t=0$, which lies in it.

*Proof.* $N=q_t^2-\lvert\vec q'\rvert^2>0$ is $\lvert q_t\rvert>\lvert\vec q'\rvert$, the disjoint union of $\{q_t>\lvert\vec q'\rvert\}$ and $\{q_t<-\lvert\vec q'\rvert\}$; each is convex, by the triangle inequality as in the material case, and the function $q_t$ never changes sign on either. $N<0$ is $\lvert q_t\rvert<\lvert\vec q'\rvert$, which contains the hyperplane $q_t=0$ minus $\{0\}$ and is connected: the map $(q_t,\vec q')\mapsto(\lvert\vec q'\rvert,\vec q'/\lvert\vec q'\rvert,q_t/\lvert\vec q'\rvert)$ is a homeomorphism onto $\mathbb R_{>0}\times S^2\times(-1,1)$. The sets are pairwise non-empty and disjoint and their union is the cell.

**Corollary (the level sets).** For $m>0$ the level $N=-m^2$ is the one-sheeted hyperboloid $\lvert\vec q'\rvert=\sqrt{m^2+q_t^2}\cong S^2\times\mathbb R$, the negative N-regular component; for $s>0$ the level $N=s^2$ is the two-sheeted hyperboloid $q_t=\pm\sqrt{s^2+\lvert\vec q'\rvert^2}$, one sheet in each positive definite component. The identities $H+N=2q_t^2$, $H-N=2\lvert\vec q'\rvert^2$ recover the coordinates.

*Proof.* Directly from $N=q_t^2-\lvert\vec q'\rvert^2$ and $H\pm N$.

**Remark (the complex stratum has no sign).** Over $\mathbb B$ the stratum $\Sigma_{11}$ is a connected complex open set of complex dimension $4$; the three components are a property of the real form $\mathbb B_\Psi$. The sign of $N$ splits the cell, but with an orientation opposite to that of the material sector: here the positive N-regular region has two components and the negative N-regular region one.

## The Spectrum and the Potency

**Proposition (roots).** For $\tilde Q=q_te_t+i\vec q'$ the characteristic polynomial is $\zeta^2-2q_t\zeta+N$ and its roots are

$$
\eta_\pm=q_t\pm\lvert\vec q'\rvert,
$$

a pair of real distinct non-zero numbers on the cell.

*Proof.* $Q_t=q_t$ is real, $Q_t^2-N=q_t^2-q_t^2+\lvert\vec q'\rvert^2=\lvert\vec q'\rvert^2$, so the roots are $q_t\pm\lvert\vec q'\rvert$. They are distinct because $2\lvert\vec q'\rvert\neq0$ and non-zero because their product is $N\neq0$.

**Theorem (orthogonal eigenbasis and spectral resolution).** With $\vec n=\vec q'/\lvert\vec q'\rvert\in S^2$ and $\tilde\Pi_{\mathrm{id},\pm}(\vec n)=\frac12(e_t\pm i\vec n)$,

$$
\tilde Q=\left(q_t+\lvert\vec q'\rvert\right)\tilde\Pi_{\mathrm{id},+}(\vec n)
+\left(q_t-\lvert\vec q'\rvert\right)\tilde\Pi_{\mathrm{id},-}(\vec n).
$$

The two idempotents are Hermitian, orthogonal, of rank one and trace one; they lie in the sector and form an eigenbasis of $\tilde Q$.

*Proof.* The idempotent identities $\tilde\Pi_{\mathrm{id},\pm}^2=\tilde\Pi_{\mathrm{id},\pm}$, $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$ and the Hermiticity $(i\vec n)^*=i\vec n$ are those of the material article; the displayed combination equals

$$
\frac{\eta_++\eta_-}{2}e_t+\frac{\eta_+-\eta_-}{2}i\vec n=q_te_t+\lvert\vec q'\rvert\vec n=\tilde Q .
$$

**Theorem (potency).** The cell is apotent: for $\tilde Q$ on the cell and $\lambda\neq0$, no $\lambda\tilde Q$ is idempotent, unipotent or nilpotent.

*Proof.* $\lambda\tilde Q$ has the spectrum $\{\lambda\eta_+,\lambda\eta_-\}$, a pair of distinct non-zero numbers, and the spectra of the three shapes are contained in $\{0,1\}$, $\{1,1\}$, $\{0,0\}$; none is attained. The assignment is the one of [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html).

**Proposition (invertibility and inverse).** $\tilde Q\in\Sigma_{11}\cap\mathbb B_\Psi$ is invertible exactly when $N(\tilde Q)\neq0$, and

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)}=\frac{q_te_t-i\vec q'}{q_t^2-\lvert\vec q'\rvert^2}\in\mathbb B_\Psi .
$$

The cell is the set of invertible elements of the sector with two distinct real eigenvalues.

*Proof.* $\tilde Q\tilde Q^{\natural}=N(\tilde Q)e_t$; $N$ is real on the sector, so $\tilde Q^{-1}\in\mathbb B_\Psi$. Invertibility is $N\neq0$ and distinct eigenvalues is $\vec q'\neq0$.

## Positive N-Regular and Negative N-Regular

**Definition.** An element of $\mathbb B_\Psi$ is **positive N-regular** when $N>0$ and **negative N-regular** when $N<0$.

**Theorem (the sign split of the cell).** The cell splits as

$$
\Sigma_{11}\cap\mathbb B_\Psi
=\{N>0\}\sqcup\{N<0\},
\qquad
\{N>0\}=\{q_t>\lvert\vec q'\rvert\}\sqcup\{q_t<-\lvert\vec q'\rvert\},
\qquad
\{N<0\}=\{\lvert q_t\rvert<\lvert\vec q'\rvert\}.
$$

The positive N-regular part has two connected components and the negative N-regular part is connected. On the positive N-regular part $N=\det$ is positive, and the component $\{q_t>\lvert\vec q'\rvert\}$ is the positive definite Hermitian region; the component $\{q_t<-\lvert\vec q'\rvert\}$ is negative definite.

*Proof.* $N=q_t^2-\lvert\vec q'\rvert^2$; the two signs give the displayed sets and the components were proved above. On the positive definite component the two eigenvalues $\eta_\pm$ are both positive ($q_t>\lvert\vec q'\rvert$), and on the negative definite component both negative ($q_t<-\lvert\vec q'\rvert$); on the negative N-regular region the eigenvalues have opposite signs.

**Proposition (the refined partition of the sector).** Splitting the N-regular radial cell by the sign of $N$, the sector has five non-empty cells and eight connected components:

| cell | condition | dim | components | sign of $N$ | potency class |
|---|---|---:|---|---|---|
| $\Sigma_{11}^{+}$ | $\vec q'\neq0,\ \lvert q_t\rvert>\lvert\vec q'\rvert$ | 4 | 2: $\{q_t>\lvert\vec q'\rvert\}$, $\{q_t<-\lvert\vec q'\rvert\}$ | $+$ | apotent |
| $\Sigma_{11}^{-}$ | $\vec q'\neq0,\ \lvert q_t\rvert<\lvert\vec q'\rvert$ | 4 | 1 | $-$ | apotent |
| $\Sigma_{10}$ | $\vec q'=0,\ q_t\neq0$ | 1 | 2 half-lines | $+$ only | scaled unipotent |
| $\Sigma_{01}$ | $q_t^2=\lvert\vec q'\rvert^2,\ \vec q'\neq0$ | 3 | 2 sheets | $0$ | scaled idempotent |
| $\Sigma_{00}$ | $0$ | 0 | 1 | $0$ | nilpotent |

The count is $2+1+2+2+1=8$. Of the six nominal cells — three N-regularity cases times two radiality cases — one is empty: the N-regular non-radial cell is sign-pure, positive N-regular throughout.

*Proof.* The cells are the strata restricted to the sector; the components are the theorem above together with the informational scalar line and cone; the direction of the sign is that of $N=q_t^2-\lvert\vec q'\rvert^2$.

**Theorem (the positive cone).** The positive cone $C=\{q_te_t+i\vec q':q_t\ge\lvert\vec q'\rvert\}$ is contained in $\{N\ge0\}$; its interior is the positive definite component $\{q_t>\lvert\vec q'\rvert\}$ of the cell, and its boundary is the sheet $q_t>0$ of the N-null cone together with the origin. The negative N-regular component meets $C$ only at the origin.

*Proof.* $q_t\ge\lvert\vec q'\rvert$ gives $q_t\ge0$ and $N=q_t^2-\lvert\vec q'\rvert^2\ge0$, with equality exactly on $q_t=\lvert\vec q'\rvert$ plus the origin. The set $\{q_t>\lvert\vec q'\rvert\}$ is the interior of the cone and is a component of the cell; the boundary is the sheet $q_t=\lvert\vec q'\rvert$ with $q_t>0$ together with $0$. On $N<0$ one has $q_t<\lvert\vec q'\rvert$ after possibly changing the sign of $q_t$; if also $q_t\ge\lvert\vec q'\rvert$ then $q_t=\lvert\vec q'\rvert$ and $N=0$, so the only common point is $0$.

**Theorem (the trace-one section).** The hyperplane $\{2\,\mathrm{Sc}=1\}=\{q_t=\tfrac12\}$ cuts the cell in the two pieces:

$$
\{q_t=\tfrac12,\ 0<\lvert\vec q'\rvert<\tfrac12\}\ \ (\text{interior of the ball}),\qquad
\{q_t=\tfrac12,\ \lvert\vec q'\rvert>\tfrac12\}\ \ (\text{exterior of the ball}),
$$

and on this hyperplane $N=\tfrac14-\lvert\vec q'\rvert^2$ (the determinant of $\mathsf M_2(\tilde Q)$, the quaternionic norm). The interior piece is positive N-regular, the exterior piece is negative N-regular, and the sphere $\{q_t=\tfrac12,\ \lvert\vec q'\rvert=\tfrac12\}$ is the N-null cone in this section: the pure boundary of the state set. The centre $\vec q'=0$ is the maximally mixed state $\frac12e_t$ and lies on the scalar line, not in the cell.

*Proof.* $2\,\mathrm{Sc}(q_te_t+i\vec q')=2q_t$. On $q_t=\frac12$, $N=\frac14-\lvert\vec q'\rvert^2$, which is positive inside the sphere and negative outside. The states are the elements of the positive cone with $2\,\mathrm{Sc}=1$, that is the closed ball $\{\lvert\vec q'\rvert\le\frac12\}$, as in [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html); its interior is the mixed and polarised part, its boundary the pure part, its centre the maximally mixed state.

**Remark (the three words).** The interior of the ball is the set of mixed and polarised states; the sphere is the set of pure states; the centre is the maximally mixed state. The negative N-regular exterior of the ball is inside $\{q_t=\frac12\}$ but outside the positive cone: its elements are not states, and no state lies on the negative N-regular component of the cell.

## Boundaries and Closures

**Proposition.** In $\mathbb B_\Psi$,

$$
\partial\left(\Sigma_{11}\cap\mathbb B_\Psi\right)
=\left\{N=0\right\}\cup\left\{\vec q'=0\right\}
=\left\{q_t^2=\lvert\vec q'\rvert^2\right\}\cup\mathbb R e_t,
\qquad
\overline{\Sigma_{11}\cap\mathbb B_\Psi}=\mathbb B_\Psi .
$$

*Proof.* The cell is the complement of the closed union of the cone and the real scalar line; every point of the cone is a limit of $N>0$ and of $N<0$ points, and every point of the line is a limit of points with $\vec q'\neq0$. The complement is dense.

**Remark (the shape of the boundary in the trace-one section).** The trace-one section of the boundary is the sphere of the pure states together with the centre $\frac12e_t$; the sphere is the boundary of the state set and the centre is its interior point on the scalar line.

## The Adjoint Group on the Cell

**Definition.** For a unitary element $U$, $U^*U=e_t$, the adjoint operator is $\mathrm{Ad}_U(X)=UXU^{-1}=UXU^*=\mathrm{Sd}_U(X)$; it acts on the sector $\mathbb B_\Psi$ because $UXU^*$ is Hermitian for $X$ Hermitian.

**Theorem (the action).** The unitary group $\{U:U^*U=e_t\}$ preserves each sector, preserves $N$, $H$ and the trace $2\,\mathrm{Sc}$, fixes the scalar part $q_t$ and acts on the vector part $\vec q'$ through $\mathrm{SO}(3)$. Its effective action is $\mathrm{SO}(3)$; it is transitive on each sphere $\{\lvert\vec q'\rvert=r\}$ at fixed $q_t$, so the orbits on the cell are exactly the sets $\{q_t\}\times\{\lvert\vec q'\rvert=r\}$, and the orbit space is the half-plane $\{(q_t,r):r>0,\ q_t^2\neq r^2\}$.

*Proof.* In the matrix model a unitary element is $e^{i\theta}(\cos\theta_{\mathrm{drc}}\,e_t+\sin\theta_{\mathrm{drc}}\,\vec n)$ with $\vec n\in S^2$; the central phase acts trivially by conjugation, and the rest acts as the rotation of the vector part induced by $\vec n$, the map being transitive on $S^2$. Conjugation fixes $e_t$ and hence the scalar part; its action on the vector part preserves $\lvert\vec q'\rvert$ and is a rotation, transitive on every sphere. A rotation fixes $q_t$ and the length $r=\lvert\vec q'\rvert$, so orbits are contained in the stated sets, and transitivity on the sphere gives equality; two points in different sets differ in $q_t$ or in $r$, neither of which the group changes.

**Corollary (the unitary action and the trace-one section).** On the trace-one hyperplane, the adjoint group rotates the ball and its boundary; the orbits are the spheres $\{\lvert\vec q'\rvert=r\}$ in the interior (mixed polarised states with fixed purity) and the sphere of pure states.

*Proof.* The scalar part $\frac12$ is fixed and the rotation group is transitive on spheres.

## Squaring and the Passage to the Material Sector

**Proposition (the square).** For $\tilde Q=q_te_t+i\vec q'$ on the cell,

$$
\tilde Q^2=\left(q_t^2+\lvert\vec q'\rvert^2\right)e_t+2iq_t\vec q',
\qquad N(\tilde Q^2)=N(\tilde Q)^2>0 .
$$

If $q_t\neq0$ the square lies in $\Sigma_{11}\cap\mathbb B_\Psi$ with coordinates $(q_t^2+\lvert\vec q'\rvert^2,\ 2q_t\vec q')$; if $q_t=0$ the square is $\lvert\vec q'\rvert^2e_t\in\Sigma_{10}\cap\mathbb B_\Psi$, on the half-line $q_t>0$ of the real scalar line.

*Proof.* The square is $q_t^2e_t+2q_te_ti\vec q'+(i\vec q')^2=(q_t^2+\lvert\vec q'\rvert^2)e_t+2iq_t\vec q'$, because $(i\vec q')^2=+\lvert\vec q'\rvert^2e_t$. Multiplicativity gives $N(\tilde Q^2)=N^2>0$; the vector part $2q_t\vec q'$ vanishes exactly when $q_t=0$, and then the scalar coordinate is $\lvert\vec q'\rvert^2>0$.

**Remark (the sign is lost).** $N(\tilde Q^2)=N^2>0$: the square of a negative N-regular element is positive N-regular, so the informational negative N-regular component is not closed under squaring; no negative N-regular element is the square of an N-regular element. The squares of the cell lie in the positive N-regular region and on the positive half of the scalar line.

**Proposition (the exchange).** The central $i$ sends the cell to the material cell: $J(q_te_t+i\vec q')=iq_te_t-\vec q'$, with material coordinates $(q'_t,\vec q)=(q_t,-\vec q')$; it satisfies $N(J\tilde Q)=-N(\tilde Q)$ and $B^2(J\tilde Q)=-B^2(\tilde Q)$. It sends the two positive definite components of the cell to the two negative N-regular sheets of the material cell (the component $q_t>\lvert\vec q'\rvert$ to the sheet $q'_t>\lvert\vec q\rvert$ and the component $q_t<-\lvert\vec q'\rvert$ to $q'_t<-\lvert\vec q\rvert$), and the negative N-regular component to the positive N-regular component of the material cell.

*Proof.* $i(q_te_t+i\vec q')=iq_te_t-\vec q'$; then $N=-q_t^2+\lvert\vec q'\rvert^2=-N(\tilde Q)$ and $B^2=-\lvert\vec q'\rvert^2$. The signs of $q_t$ and of $q'_t=q_t$ agree on the positive definite components, and the values of $|q_t|$ relative to $|\vec q'|$ interchange.

## The General Stratum and the Other Sector

**The general stratum.** Over $\mathbb B$ the stratum $\Sigma_{11}$ is the apotent stratum, connected of complex dimension $4$, and the article [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html) develops its descriptions, geometry, parametrisation, products and inverses and lists its real slices. This article is its restriction to the Hermitian real form; the sign of $N$ splits the complex stratum into three components here, with the positive N-regular region two-sheeted and the negative N-regular region connected.

**The other sector.** The material sector has the sign pattern opposite to this one: there the positive N-regular component is connected and the negative N-regular part has two sheets. The exchange $J$ reverses the sign of $N$ and carries the positive cone $C_+$ of this sector onto the cone $\{ip_0e_t+\vec p:p_0\ge\lvert\vec p\rvert,\ p_0\ge0\}$ of the material sector, whose boundary is the sheet $q'_t>0$ of the material N-null cone. The positive cone itself exists in this sector only; $C_+\cap\mathbb B_\Phi=\{0\}$.

## Limits

The article is algebra, geometry and the positive cone on the real form $\mathbb B_\Psi$. It uses the state vocabulary of the informational lead — state, purity, pure, mixed, maximally mixed, Bloch vector — and defines none of it beyond citing the lead. It does not name an energy, a mass, a momentum, a frequency, a time or a dynamics, and it does not attach any of the physics readings to the cell: the reading of the negative N-regular component as the timelike branch, and of the interior of the ball as mixed and polarised states, is the content of the physics article and of the lead.

## Summary

The informational cell $\Sigma_{11}\cap\mathbb B_\Psi=\{\vec q'\neq0,\ q_t^2\neq\lvert\vec q'\rvert^2\}$ is the open dense complement of the N-null cone and the real scalar line in the sector, of real dimension $4$.

- Its three components are the two positive definite components $\{q_t>\lvert\vec q'\rvert\}$, $\{q_t<-\lvert\vec q'\rvert\}$ of the positive N-regular region and the connected negative N-regular region $\{\lvert q_t\rvert<\lvert\vec q'\rvert\}$.
- The spectrum is $\{q_t+\lvert\vec q'\rvert,\ q_t-\lvert\vec q'\rvert\}$, real, distinct and non-zero; the element is apotent, invertible, and its eigenbasis consists of the rank-one Hermitian idempotents $\tilde\Pi_{\mathrm{id},\pm}(\vec q'/\lvert\vec q'\rvert)$ inside the sector.
- The section *Positive N-Regular and Negative N-Regular* states the sign split; the positive N-regular region contains the positive cone $C=\{q_t\ge\lvert\vec q'\rvert\}$, whose interior is the positive definite component and whose boundary is the sheet $q_t>0$ of the cone plus the origin.
- On the trace-one hyperplane $q_t=\tfrac12$ one has $N=\frac14-\lvert\vec q'\rvert^2$: the interior of the ball is the mixed and polarised part of the state set, its sphere is the pure boundary, the exterior is negative N-regular with no state, and the centre $\frac12e_t$ is the maximally mixed state.
- The adjoint group is the unitary group acting through $\mathrm{SO}(3)$ on the vector part, transitive on the spheres at fixed $q_t$; the boundary is the cone union the scalar line and the closure is all of the sector; squaring gives $(q_t^2+\lvert\vec q'\rvert^2)e_t+2iq_t\vec q'$ with $N^2>0$, and $J$ sends the cell to the material cell reversing the signs of $N$ and $B^2$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Psi$ | informational sector $\{q_te_t+i\vec q'\}$ |
| $\tilde Q=q_te_t+i\vec q'$ | informational element; physics writes $h_t,\vec h$ |
| $N$ | $q_t^2-\lvert\vec q'\rvert^2$ |
| $B^2$ | $-\lvert\vec q'\rvert^2$ on the sector |
| $H$ | $q_t^2+\lvert\vec q'\rvert^2$ |
| $\eta_\pm$ | $q_t\pm\lvert\vec q'\rvert$ |
| $\tilde\Pi_{\mathrm{id},\pm}(\vec n)$ | $\frac12(e_t\pm i\vec n)$ |
| $2\,\mathrm{Sc}$ | $2q_t$; the trace-one hyperplane is $q_t=\frac12$ |
| $C$ | positive cone $\{q_t\ge\lvert\vec q'\rvert\}$ |
| $J=L_{ie_t}$ | $X\mapsto iX$; $N\mapsto-N$ |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The informational lead: states, the positive cone and the strata of the state space.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The sector article.
- [The Two Sectors and Informational-Material Relations on Biquaternions](the-two-sectors-and-informational-material-relations-on-biquaternions.html). The comparison of the two sectors.
- [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html). The same stratum over the whole algebra.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html). The two predicates and the partition.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The four potency classes.
- [The N-Regular Radial Stratum in the Informational Sector: Mixed and Polarised States](../articles_physics/the-n-regular-radial-stratum-in-the-informational-sector-mixed-and-polarised-states.html). The physics reading of the trace-one interior.
