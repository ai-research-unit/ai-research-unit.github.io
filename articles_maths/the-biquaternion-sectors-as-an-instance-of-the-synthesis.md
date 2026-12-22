# __The Biquaternion Sectors as an Instance of the Synthesis__

## Introduction

This article records how the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ realizes the general synthesis of the two sectors, sector by sector and construction by construction. It is a pointer article: each item of the general theory is matched with its biquaternion computation in the biquaternion series, and the general formulas are evaluated in the biquaternion coordinates. The biquaternion lead is [Informational-Material Synthesis on Biquaternions: The Two Sectors, Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html); the general theory is [The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html).

**Conventions.** $\mathbb B$ has basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^{2}=-e_t$, central $i$, quaternion conjugation ${}^{\natural}$ and Hermitian conjugation $X^{*}=\bar{\cdot}\circ{}^{\natural}$. The sectors are
$$
\mathbb B_\Psi=\{t e_t+i\vec s\}=\{X\in\mathbb B:X^{*}=X\},\qquad
\mathbb B_\Phi=\{i p_0e_t+\vec p\}=\{X\in\mathbb B:X^{*}=-X\},
$$
with real coordinates $t,p_0\in\mathbb R$ and $\vec s,\vec p\in\mathbb R^{3}$.

## The Dictionary

| general object | biquaternion realization | source |
| --- | --- | --- |
| $(A,\sigma)$ | $(\mathbb B,{}^{*})$ | [Informational-Material Synthesis on Biquaternions](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html) |
| $A^{+}$ | $\mathbb B_\Psi$, dim $4$ | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| $A^{-}$ | $\mathbb B_\Phi$, dim $4$ | the same |
| $N$ | $N(Q)=\mathrm{Sc}(Q^{\natural}Q)$, complex-valued | [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html) |
| $H$ | $H(Q_1,Q_2)=\mathrm{Sc}(Q_1Q_2^{*})$ | the same |
| $P$ | $P(Q_1,Q_2)=\mathrm{Sc}(Q_1Q_2)$ | the same |
| $\mathrm{Kr}$ | $\mathrm{Kr}(Q_1,Q_2)=\mathrm{Sc}(Q_1^{\natural}Q_2^{*})$ | the same |
| the central exchange | $J=L_{ie_t}$, $J^{2}=-\mathrm{id}$ | [The Sector Exchange by the Central $i$](synthesis-the-sector-exchange-by-the-central-i.html) |
| the trace functional | $2\,\mathrm{Sc}$ (the reduced trace coefficient) | [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html) |
| the squaring map | $S(X)=X^{2}$ from $\mathbb B_\Phi$ to $\mathbb B_\Psi$ | [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html) |

## The General Statements Evaluated in $\mathbb B$

**The forms on the sectors.** On $\mathbb B_\Psi=\{t e_t+i\vec s\}$:
$$
N(X)=t^{2}-|\vec s|^{2},\qquad H(X,Y)=t_1t_2+\vec s_1\cdot\vec s_2,\qquad P=H,\qquad N=\mathrm{Kr}
$$
(on $\mathbb B_\Psi$ the pair $H=P$ is positive definite of inertia $(4,0)$ and the pair $N=\mathrm{Kr}$ has inertia $(1,3)$). On $\mathbb B_\Phi=\{i p_0e_t+\vec p\}$:
$$
N(X)=-p_0^{2}+|\vec p|^{2},\qquad H(X,Y)=p_{01}p_{02}+\vec p_1\cdot\vec p_2,\qquad
P=-H,\qquad N(X,Y)=-p_{01}p_{02}+\vec p_1\cdot\vec p_2,\qquad \mathrm{Kr}=-N
$$
(with $H$ of inertia $(4,0)$ on both sectors; $N$ of inertia $(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$; $P=H$ on $\mathbb B_\Psi$ and $P=-H$ of inertia $(0,4)$ on $\mathbb B_\Phi$). The ambient real form $\operatorname{Re}N$ has inertia $(4,4)$ on the real eight-dimensional algebra. The collapse of the companion forms holds: $P^{+}=H^{+}$ and $P^{-}=-H^{-}$; $\mathrm{Kr}=N$ on $\mathbb B_\Psi$ and $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$.

**The exchange.** $J$ is central with $J^{2}=-\mathrm{id}$ and $J\sigma=-\sigma J$. It maps $\mathbb B_\Psi\leftrightarrow\mathbb B_\Phi$ by $J(t e_t+i\vec s)=i t e_t-\vec s$, which is $i p_0 e_t+\vec p$ with $p_0=t$ and $\vec p=-\vec s$. On the forms, $N(JQ)=-N(Q)$, $P(JQ_1,JQ_2)=-P(Q_1,Q_2)$, $\Delta(JX)=-\Delta(X)$, $H(JQ_1,JQ_2)=H(Q_1,Q_2)$, and $\mathrm{Kr}(JQ_1,JQ_2)=\mathrm{Kr}(Q_1,Q_2)$ because $(iQ)^{\natural}=iQ^{\natural}$, $(iQ)^{*}=-iQ^{*}$ and $i(-i)=1$. Good.

**Inertias.** $N^{\Psi}$ has inertia $(1,3)$ and $N^{\Phi}$ has inertia $(3,1)$; the ambient $N=\operatorname{Re}N$ has inertia $(4,4)$ with one sector of each type. Under $J$, the inertias are swapped by the sign of the multiplier $N(j)=-1$, consistent with the sign rule of [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html).

**The spectrum and the discriminant.** For $Q\in\mathbb B$ the reduced polynomial is $\eta^{2}-2\,\mathrm{Sc}(Q)\eta+N(Q)$ with discriminant $\Delta(Q)=4\,\mathrm{Sc}(Q)^{2}-4N(Q)$. On $\mathbb B_\Psi$, $\mathrm{Sc}(Q)=t$ and $N(Q)=t^{2}-|\vec s|^{2}$, so $\Delta=4|\vec s|^{2}\ge0$ (the spectrum is real or double); on $\mathbb B_\Phi$, $\mathrm{Sc}(Q)=ip_0$ and $N=-p_0^{2}+|\vec p|^{2}$, so $\Delta=-4|\vec p|^{2}\le0$ (the spectrum is purely imaginary or double). The exchange sends $\Delta$ to $-\Delta$, exchanging the two types.

**Cones, idempotents, squaring.** $\mathcal N_\Psi$ is the light cone $t^{2}=|\vec s|^{2}$ and $\mathcal N_\Phi$ is the material cone $p_0^{2}=|\vec p|^{2}$; both have two non-zero sheets with link $S^{2}$ and are exchanged by $J$. The material cone is parametrised by $X=2ip_0\tilde\Pi(\vec n)$ with $\tilde\Pi(\vec n)=\tfrac12(e_t-i\vec n)$ a rank-one Hermitian idempotent; the idempotents of $\mathbb B_\Psi$ are the Hermitian projections; $\mathbb B_\Phi$ has no non-zero idempotent. The squaring map $S(X)=X^{2}$ has image the negative Lorentz cone $\{t\le0,\ N\ge0\}$ in $\mathbb B_\Psi$, satisfies $N(SX)=N(X)^{2}$ and has critical set $\{N=0\}\cup\{p_0=0\}$. Graphs, scalar fibres and the zero fibre are in the instance articles.

**Groups and orbits.** $U_\sigma=\{U:UU^{*}=e_t\}$ is $U(2)$ modulo the trivial central scalars, effective $\mathrm{SO}(3)$ on the vector parts; $G_N=\{Q:|N(Q)|=1\}$ contains $U_\sigma$ and has effective image $\mathrm{SO}^{+}(1,3)$ on the sectors. The congruence orbits on $\mathbb B_\Phi$ are the Lorentz orbits (hyperboloid sheets, null sheets, origin) and the unitary orbits on $\mathbb B_\Psi$ are the spheres at fixed scalar coordinate. The stabilisers and dimensions are in [The Orbits of the Two Actions on the Two Sectors](the-orbits-of-the-two-actions-on-the-two-sectors.html) and the instance article.

## The Two-Sector Synthesis Compared

The biquaternion algebra is the smallest instance in which all the general constructions coexist: equal sector dimensions, a central exchange, a complexified centre with an anti-fixed central scalar, multiplicative norm of both signs, non-empty null cones on both sectors, non-trivial idempotents and a nontrivial positive cone. The real quaternion and split-quaternion algebras have no exchange; the complex matrix algebra has an exchange but no multiplicative quadratic norm; the biquaternion algebra has all three. In the classification of [What Transfers Between the Two Sector Theories](what-transfers-between-the-two-sector-theories.html), the biquaternion situation realizes the (T1) statements on both sectors, the (T2) sign flips under $J$, the (T3) one-sided cone and idempotents, and the (T4) identities that are special to the instance.

## Summary

The biquaternion algebra realizes the general synthesis with $\mathbb B_\Psi$ and $\mathbb B_\Phi$ of dimension $4$ each, the central exchange $J=L_{ie_t}$ with $J^{2}=-\mathrm{id}$, $N$ complex with real restrictions of inertias $(1,3)$ and $(3,1)$, $H$ positive definite, $P^{+}=H^{+}$, $P^{-}=-H^{-}$, $\mathrm{Kr}=\pm N$ on the sectors, the discriminant changing sign under $J$, the two null cones exchanged by $J$, the material null cone parametrised by $2ip_0$ times a rank-one Hermitian idempotent, and the squaring map with image the negative Lorentz cone.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb B_\Psi$, $\mathbb B_\Phi$ | Hermitian and anti-Hermitian sectors |
| $J=L_{ie_t}$ | central exchange |
| $N(Q)=\mathrm{Sc}(Q^{\natural}Q)$ | complex norm |
| $\tilde\Pi(\vec n)$ | rank-one Hermitian idempotent |
| $-C$ | negative Lorentz cone in $\mathbb B_\Psi$ |

## Further Reading

- [Informational-Material Synthesis on Biquaternions: The Two Sectors, Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html). The biquaternion lead.
- [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html). The four forms on the two sectors.
- [The Sector Exchange by the Central $i$](synthesis-the-sector-exchange-by-the-central-i.html). The exchange and the sign rules.
- [The Null Cones, the Idempotents and the Squaring Map](synthesis-the-null-cones-idempotents-and-the-squaring-map.html). The cones, idempotents and squaring map.
- [Similarity and Congruence on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html). The groups and orbits.
- [What Transfers and What Does Not](synthesis-what-transfers-and-what-does-not.html). The instance classification.
