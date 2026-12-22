# __Unitary Similarity and Congruence on the Two Sectors__

## Introduction

Two groups act on the algebra and preserve the sector decomposition: the **unitary group** $U_\sigma=\{u:u\sigma(u)=1\}$, acting by similarity $\mathrm{Ad}_u(x)=ux\sigma(u)=uxu^{-1}$, and the **unit-norm congruence group** $G_N=\{g:|N(g)|=1\}$, acting by congruence $C_g(x)=gx\sigma(g)$. The first preserves the trace, the spectrum and a compatible positive definite form; the second preserves the norm but not the trace in general. This article defines the two actions, proves that they preserve the sectors, establishes the inclusion $U_\sigma\subseteq G_N$ and the intersection, gives the preservation table, treats the degenerate parameters, and compares with the biquaternion instance. The congruence group of the material sector alone is [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html); the biquaternion instance is [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The norm $N$ is assumed multiplicative with $N(1)=1$ where the group $G_N$ and the preservation statements use it; (N-iso) is assumed in the real or in the complex matching form $N(\sigma x)=\overline{N(x)}$. The unitary group is $U_\sigma=\{u\in A^{\times}:u\sigma(u)=1\}$ and the unit-norm congruence group is $G_N=\{g\in A^{\times}:|N(g)|=1\}$. The similarity is $\mathrm{Ad}_u(x)=ux\sigma(u)$, the congruence is $C_g(x)=gx\sigma(g)$.

## The Two Actions

**Proposition (sector preservation).** For $g\in A^{\times}$ the map $C_g$ is a real-linear isomorphism of $A$ commuting with $\sigma$; hence $C_g(A^{+})=A^{+}$ and $C_g(A^{-})=A^{-}$. For $u\in U_\sigma$, $\mathrm{Ad}_u$ is an algebra automorphism commuting with $\sigma$ and preserving each sector.

*Proof.* Linearity is clear. Since $\sigma(g^{-1})=\sigma(g)^{-1}$,
$$
C_{g^{-1}}(C_g x)=g^{-1}gx\sigma(g)\sigma(g)^{-1}=x,\qquad
C_g(C_{g^{-1}}x)=gg^{-1}x\sigma(g^{-1})\sigma(g)=x,
$$
so $C_g$ is invertible with inverse $C_{g^{-1}}$. Commutation with $\sigma$:
$$
\sigma(C_g x)=\sigma(\sigma(g))\sigma(x)\sigma(g)=g\sigma(x)\sigma(g)=C_g(\sigma x),
$$
so $C_g$ preserves the eigenspaces. For $\mathrm{Ad}_u$ see [The Invariant Identity and the Two Sectors](the-invariant-identity-and-the-two-sectors.html). $\square$

## The Groups and their Relation

**Proposition (inclusion and intersection).** Assume (N-mult) with $N(1)=1$ and the matching (N-iso). Then
$$
U_\sigma\subseteq G_N,\qquad
G_N\cap\{g:\sigma(g)g=1\}=U_\sigma.
$$
Indeed $U_\sigma=\{g\in G_N:\sigma(g)=g^{-1}\}$.

*Proof.* If $u\sigma(u)=1$ then $N(u)N(\sigma u)=N(1)=1$; with the matching isometry this reads $N(u)^{2}=1$ in the real case or $|N(u)|^{2}=1$ in the complex case, so $|N(u)|=1$ and $u\in G_N$. If $g\in G_N$ satisfies $\sigma(g)g=1$, then $\sigma(g)=g^{-1}$ and $g\sigma(g)=1$, so $g\in U_\sigma$; conversely $u\in U_\sigma$ satisfies $\sigma(u)u=1$. $\square$

**Proposition (the two actions coincide on the unitary subgroup).** For $u\in U_\sigma$ one has $\mathrm{Ad}_u=C_u$, and $C_u$ is an $N$-isometry. For general $g\in G_N$ the map $C_g$ is a linear $N$-isometry of both sectors but not an algebra automorphism.

*Proof.* Since $\sigma(u)=u^{-1}$, $C_u(x)=uxu^{-1}=\mathrm{Ad}_u(x)$. The norm: $N(C_g x)=N(g)N(x)N(\sigma g)=N(x)$ because $N(g)N(\sigma g)=N(g\sigma g)=1$ under the matching isometry (or directly $N(g\sigma(g))=N(g)N(\sigma g)$ and $|N(g)|=1$). In general $C_g(xy)=gxy\sigma(g)$ while $C_g(x)C_g(y)=gx\sigma(g)g y\sigma(g)$; if these agree for all $x,y$, taking $x=y=1$ and using the invertibility of $g$ and $\sigma(g)$ gives $\sigma(g)g=1$, i.e. $g\in U_\sigma$. $\square$

## The Preservation Table

The behavior of the structures under the two actions is summarized in the following table. "Yes" means for every element of the group under the stated hypotheses; "in general no" means that a counterexample exists without further hypotheses; the last column records the exact criterion or the instance where it holds.

| structure | $\mathrm{Ad}_u$, $u\in U_\sigma$ | $C_g$, $g\in G_N$ | criterion / remarks |
| --- | --- | --- | --- |
| $\sigma$ | yes | yes | both commute with $\sigma$ |
| $A^{\pm}$ | yes | yes | both preserve the sectors |
| $N$ | yes | yes | $N$ multiplicative, matching (N-iso), $N(1)=1$ |
| $H$ | yes | no in general | $\mathrm{Ad}_u$ needs (H-iso) and (H-compat); under these hypotheses and with $H$ positive definite, $C_g$ preserves $H$ iff $h=1$, equivalently $g\in U_\sigma$ (where $h=\sigma(g)g$) |
| $\tau$ | yes | no in general | cyclic $\tau$; $C_g$ preserves $\tau$ iff $\tau(zh)=\tau(z)$ for all $z$, $h=\sigma(g)g$ (in the non-degenerate trace pairing, iff $h=1$, i.e. $g\in U_\sigma$) |
| $P(x,y)=\tau(xy)$ | yes | no in general | $\mathrm{Ad}_u$ preserves $P$ because $\mathrm{Ad}_u$ is an algebra automorphism fixing $\tau$; $C_g$ preserves $P$ iff $\tau(xhyh)=\tau(xy)$ for all $x,y$ (in particular when $h=1$) |
| $\mathrm{Kr}_{J_0}$ | yes if $J_0$ commutes with $\mathrm{Ad}_u$ | yes when $\mathrm{Kr}=\pm N$ on each sector | also preserved by $\mathrm{Ad}_u$ when $\mathrm{Kr}=\pm N$ on each sector and $N$ is preserved |
| reduced polynomial / spectrum | yes | no in general | $\mathrm{Ad}_u$ is an algebra automorphism fixing $\tau$ and $N$; $C_g$ moves the trace coefficient and hence the spectrum |
| positive cone $C_+$ | yes | yes | $g(a\sigma a)\sigma(g)=(ga)\sigma(ga)$ |
| sectors' null sets of $N$ | yes | yes | both preserve $N$ |

## Stabilisers and Orbits

**Proposition (stabilisers).** The stabiliser of $x\in A$ in $U_\sigma$ is
$$
\{u\in U_\sigma:\mathrm{Ad}_u x=x\}=\{u\in U_\sigma:ux=xu\},
$$
the centraliser of $x$ in $U_\sigma$. The stabiliser of $x$ in $G_N$ is
$$
\{g\in G_N:gx\sigma(g)=x\}.
$$
If $x\in A^{\times}$ is invertible, the second condition is equivalent to $\sigma(g)=x^{-1}gx$.

*Proof.* $\mathrm{Ad}_u x=uxu^{-1}=x$ is equivalent to $ux=xu$; the second is the definition. If $x$ is invertible, $gx\sigma(g)=x$ is equivalent to $x^{-1}gx=\sigma(g)^{-1}$.

The orbit–stabiliser bijection for a group action on a set identifies the orbit of $x$ with the cosets of the stabiliser; the orbit dimensions, when the groups are Lie groups, are $\dim U_\sigma-\dim\operatorname{Stab}$ and $\dim G_N-\dim\operatorname{Stab}$. The orbits are computed in [The Orbits of the Two Actions on the Two Sectors](the-orbits-of-the-two-actions-on-the-two-sectors.html).

## Degenerate Parameters

If $N$ is multiplicative with $N(1)=1$, an element $g$ with $N(g)=0$ is not invertible (otherwise $1=N(g)N(g^{-1})$); the formula $C_g(x)=gx\sigma(g)$ still defines a linear map, but it is not invertible and drops rank: its image lies in $gA\sigma(g)$, a proper subspace of $A$ when $g$ is a zero divisor. Such $g$ are not in $G_N$ and do not give a group action. The degenerate parameter $g=0$ gives the zero map.

## The Biquaternion Instance

For $A=\mathbb B$, $\sigma={}^{*}$, the two groups are $U_\sigma=\{\tilde U:\tilde U\tilde U^{*}=e_t\}$ (matrices unitary in the representation $M_2(\mathbb C)$) and $G_N=\{\tilde Q\in\mathbb B:|N(\tilde Q)|=1\}$. On the sectors the similarity $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ preserves $2\,\mathrm{Sc}\,\tilde Q$, $N(\tilde Q)$, the spectrum, and the Krein form; $\tilde Q_1\mapsto\tilde Q_2\tilde Q_1\tilde Q_2^{*}$ preserves $N(\tilde Q_1)$ (and the Krein form because $\mathrm{Kr}=\pm N$ on each sector) but moves the scalar part and hence the spectrum in general. The preservation table of the instance article agrees with the general table above; the note that the congruence does not preserve the plain form in the instance is the statement that $C_{\tilde Q_2}$ does not preserve $P$ for $\tilde Q_2\notin U_\sigma$, while $\mathrm{Ad}_{\tilde U}=C_{\tilde U}$ does preserve $P$ because it is a cyclic trace under an algebra automorphism.

## Summary

The unitary group $U_\sigma=\{u:u\sigma(u)=1\}$ acts by algebra automorphism $\mathrm{Ad}_u(x)=ux\sigma(u)$ preserving $\sigma$, the sectors, the trace, $P$, the spectrum, $N$ and a compatible $H$. The unit-norm congruence group $G_N=\{g:|N(g)|=1\}$ acts by linear isometries $C_g(x)=gx\sigma(g)$ preserving $\sigma$, the sectors and $N$ (and the Krein form when it is $\pm N$ on the sectors), but not the trace, the spectrum or $H$ in general. Under (N-mult), $N(1)=1$ and the matching isometry, $U_\sigma\subseteq G_N$ and $G_N\cap\{g:\sigma(g)g=1\}=U_\sigma$. The stabilisers are the centraliser and $\{g:gx\sigma(g)=x\}$; the degenerate parameters $N(g)=0$ are not in the group and drop rank.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $U_\sigma=\{u:u\sigma(u)=1\}$ | unitary group |
| $G_N=\{g:|N(g)|=1\}$ | unit-norm congruence group |
| $\mathrm{Ad}_u(x)=ux\sigma(u)$ | unitary similarity |
| $C_g(x)=gx\sigma(g)$ | congruence |
| $h=\sigma(g)g$ | the fixed element controlling the $C_g$ action on $H,\tau,P$ |

## Further Reading

- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The congruence group on $A^{-}$ alone.
- [The Invariant Identity and the Two Sectors](the-invariant-identity-and-the-two-sectors.html). The identity $\tau(ux\sigma(u))=\tau(x)$ and the four invariants.
- [The Orbits of the Two Actions on the Two Sectors](the-orbits-of-the-two-actions-on-the-two-sectors.html). The orbits and stabilisers.
- [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html). The biquaternion instance.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The invariance of the cone under congruences.
