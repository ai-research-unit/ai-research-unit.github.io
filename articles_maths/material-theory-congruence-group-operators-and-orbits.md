# __The Congruence Group, the Operators and the Orbits of the Material Sector__

## Introduction

The congruence $\mathrm{Sd}_Q(X)=QXQ^*$ is the algebraic change of frame of the material slice. Every $Q\in\mathbb{B}$ maps $\mathbb{B}_\Phi$ into itself; the norm identity $N(\mathrm{Sd}_Q(X))=|N(Q)|^2N(X)$ selects the group $|N(Q)|=1$, which acts effectively as $\mathrm{PSL}_2(\mathbb{C})\cong\mathrm{SO}^+(1,3)$ on the quadratic $p_0^2-|\vec p|^2$. This article treats the one-sided multiplications, the congruence, the rank drop on the zero-divisor cone, the orbit decomposition of the level sets of $N$, and the relation between the orbits and the four strata.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| operators acting on one side | [Operators Acting on One Side](operators-acting-on-one-side.html) |
| operators acting on two sides | [Operators Acting on Two Sides](operators-acting-on-two-sides.html) |
| the one-sided operators on the regular stratum | [One-Sided Operators on the Regular Stratum](one-sided-operators-on-the-regular-stratum.html) |
| the biquaternion versors and the orthogonal group | [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html) |
| rotations and Lorentz transformations | [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html) |
| comparison of norms and invertibility | [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html) |

## One-Sided Multiplications Leave the Slice

For $Q\in\mathbb{B}$ and $X\in\mathbb{B}_\Phi$,
$$
(QX)^{*}=X^{*}Q^{*}=-XQ^{*},
$$
so $QX$ is anti-Hermitian for every $X\in\mathbb{B}_\Phi$ exactly when $XQ^{*}=QX$ for every $X\in\mathbb{B}_\Phi$. Taking $X=ie_t$ gives $Q^{*}=Q$, and taking $X=\vec p$ gives $\vec pQ=Q\vec p$ for every $\vec p\in\mathbb{R}^3$; hence $Q$ is a real multiple of $e_t$. The same computation applies to $R_Q$. Thus no non-scalar one-sided multiplication preserves the slice, and the natural action is the two-sided one.

## The Congruence

For $Q\in\mathbb{B}$ and $X\in\mathbb{B}_\Phi$,
$$
(\mathrm{Sd}_Q(X))^{*}=(QXQ^*)^{*}=QX^{*}Q^{*}=-QXQ^{*}=-\mathrm{Sd}_Q(X),
$$
so $\mathrm{Sd}_Q$ maps $\mathbb{B}_\Phi$ into itself for every $Q$. It is linear, $\mathrm{Sd}_{Q_1Q_2}=\mathrm{Sd}_{Q_1}\circ\mathrm{Sd}_{Q_2}$, and $\mathrm{Sd}_Q$ is invertible for $N(Q)\neq0$ with inverse $\mathrm{Sd}_{Q^{-1}}$.

## The Norm and the Group

Since $N$ is multiplicative and $N(Q^{*})=\overline{N(Q)}$,
$$
N(\mathrm{Sd}_Q(X))=N(Q)\,N(X)\,N(Q^{*})=|N(Q)|^2N(X).
$$
Hence $N$ is preserved exactly when $|N(Q)|=1$. The group is
$$
G=\{Q\in\mathbb{B}:|N(Q)|=1\},
$$
and the scalars $e^{i\theta}e_t$ act trivially, since they are central; modulo them, and modulo $\pm1$, every class has a representative with $N(Q)=1$, namely $Q$ multiplied by a scalar $\lambda$ with $\lambda^2=\overline{N(Q)}$. The effective group is therefore
$$
G/\{e^{i\theta}e_t\}\cong\mathrm{PSL}_2(\mathbb{C}),
$$
acting on $\mathbb{B}_\Phi$ as the proper orthochronous Lorentz group of the quadratic $p_0^2-|\vec p|^2$. On a real slice, where $N(Q)$ is real, the condition reads $N(Q)=\pm1$; this is the specialisation used in the informational series.

The subgroup $U=\{Q:Q^*Q=e_t\}$ preserves $H$:
$$
H(\mathrm{Sd}_Q(X))=\mathrm{Sc}(QXQ^*QX^*Q^*)=\mathrm{Sc}(QXX^*Q^*)=\mathrm{Sc}(XX^*)=H(X),
$$
using $Q^*Q=e_t$ and the cyclicity of the scalar part. So $G$ preserves $N$ and $U$ preserves $H$; since $U\subset G$, $U$ also preserves $N$, while $G$ does not preserve $H$ in general.

## The Rank Drop on the Cone

If $Q\neq0$ and $N(Q)=0$, then $Q$ is a zero divisor and has rank one in the matrix image $M_2(\mathbb{C})$, and so does $Q^{*}$. Write $Q=uv^*$ with $u,v$ non-zero columns. For $X\in\mathbb{B}_\Phi$,
$$
\mathrm{Sd}_Q(X)=u(v^*Xv)u^*,
$$
and $v^*Xv$ is purely imaginary. Hence the image of $\mathrm{Sd}_Q$ on the slice is the real null line spanned by $iuu^*$, and the kernel is the three-dimensional hyperplane $\{X\in\mathbb{B}_\Phi:v^*Xv=0\}$. For material $Q=2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n)$ the kernel is $\{iq_0+\vec q:q_0+\vec n\cdot\vec q=0\}$, which contains the reflected null element $2ip_0\tilde\Pi_{\mathrm{id},++}(\vec n)$. Thus the congruence is invertible off the zero-divisor cone and singular on it.

## The Orbits of the Level Sets of N

The group $G$ preserves $N$ exactly, so every orbit lies in a level set $N=c$. The orbits are the following:

| orbit | set | dimension |
|---|---|---:|
| $O_0$ | $\{0\}$ | $0$ |
| $O_{0,+}$ | future null cone $\{p_0=\lvert\vec p\rvert>0\}$ | $3$ |
| $O_{0,-}$ | past null cone $\{p_0=-\lvert\vec p\rvert<0\}$ | $3$ |
| $O_{\mathrm s}(s)$, $s>0$ | spacelike level $N=s^2$, the one-sheeted hyperboloid | $3$ |
| $O_{<,+}(m)$, $m>0$ | future sheet of $N=-m^2$, $p_0>0$ | $3$ |
| $O_{<,-}(m)$, $m>0$ | past sheet of $N=-m^2$, $p_0<0$ | $3$ |

The spacelike level $N=s^2$ is a single orbit; each timelike level $N=-m^2$ is two orbits, the two sheets, which cannot be mixed because the sign of $p_0$ is the sign of $-\tfrac12\operatorname{tr}(Y)$ for the Hermitian matrix $Y=iX$ and the proper orthochronous action preserves it. The null level $N=0$ is the origin together with the two null orbits, the future and the past sheet. Under the identification with $\mathrm{PSL}_2(\mathbb{C})\cong\mathrm{SO}^+(1,3)$ these are the standard orbits of the proper orthochronous Lorentz group on the level sets of the quadratic $p_0^2-|\vec p|^2$.

## Orbits and Strata

The congruence does not preserve the finer stratification by $B^2$: it preserves $N$, hence each level set and the two sets $\{N=0\}$ and $\{N\neq0\}$, but it moves radiality. For example, the point $ie_t\in\Sigma_{10}$ has $N=-1$, and its orbit $O_{<,+}(1)$ is the whole future sheet of the level $N=-1$, which meets $\Sigma_{11}$. So the four strata of article 4 are not unions of orbits, and the two decompositions of the slice answer different questions: the strata are the cells of the squaring map and its radial predicate, the orbits are the level sets of the congruence group.

## Limits

The group is treated as an algebraic group of the congruence action; no physical transformation of a space or of a frame is assumed. The identification with $\mathrm{PSL}_2(\mathbb{C})$ and with the orthogonal group of the quadratic is an isomorphism of algebraic groups, cited from the versor and Lorentz articles. The orbit list is the orbit decomposition of the level sets of $N$ in $\mathbb{B}_\Phi$; it does not assert transitivity on any finer cell, and it does not use a state or a channel.

## Summary

One-sided multiplications by non-scalars leave the slice; the congruence $\mathrm{Sd}_Q$ preserves the slice for every $Q$ and satisfies $N(\mathrm{Sd}_Q(X))=|N(Q)|^2N(X)$. The group $|N(Q)|=1$ acts effectively as $\mathrm{PSL}_2(\mathbb{C})$ and the unitary subgroup preserves $H$. On the zero-divisor cone the congruence drops to rank one. Each level set of $N$ is a single orbit for $N>0$, two orbits for $N<0$ (the two sheets) and two non-zero orbits for $N=0$ (the two null sheets), together with the fixed origin; the four strata are not unions of orbits.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathrm{Sd}_Q$ | $X\mapsto QXQ^*$ |
| $G$ | $\{Q\in\mathbb{B}:\lvert N(Q)\rvert=1\}$ |
| $U$ | $\{Q:Q^*Q=e_t\}$, preserving $H$ |
| $\mathrm{PSL}_2(\mathbb{C})$ | the effective congruence group |
| $O_{0,\pm},O_{\mathrm s},O_{<,\pm}$ | the non-zero orbits of the level sets of $N$ |

## Further Reading

- [Operators Acting on Two Sides](operators-acting-on-two-sides.html). Two-sided multiplications and the congruence.
- [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html). The versors and their group.
- [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html). The action on the quadratic $p_0^2-|\vec p|^2$.
- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The rank-one cone elements.
