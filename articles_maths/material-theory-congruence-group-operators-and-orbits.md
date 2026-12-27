# __The Congruence Group, the Operators and the Orbits of the Material Sector__

## Introduction

The congruence $\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^*$ is the algebraic change of frame of the material slice. Every $\tilde Q\in\mathbb{B}$ maps $\mathbb{B}_\Phi$ into itself; the norm identity $N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=|N(\tilde Q)|^2N(\tilde Q_1)$ selects the group $|N(\tilde Q)|=1$, which acts effectively as $\mathrm{PSL}_2(\mathbb{C})\cong\mathrm{SO}^+(1,3)$ on the quadratic $q'_t{}^2-|\vec q|^2$. This article treats the one-sided multiplications, the congruence, the rank drop on the zero-divisor cone, the orbit decomposition of the level sets of $N$, and the relation between the orbits and the four strata.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| operators acting on one side | [Operators Acting on One Side](operators-acting-on-one-side.html) |
| operators acting on two sides | [Operators Acting on Two Sides](operators-acting-on-two-sides.html) |
| the one-sided operators on the N-regular stratum | [One-Sided Operators on the N-Regular Stratum](one-sided-operators-on-the-n-regular-stratum.html) |
| the biquaternion versors and the orthogonal group | [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html) |
| rotations and Lorentz transformations | [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html) |
| comparison of norms and invertibility | [Comparison of Norms and Invertibility](comparison-of-norms-and-invertibility.html) |

## One-Sided Multiplications Leave the Slice

For $\tilde Q\in\mathbb{B}$ and $\tilde Q_1\in\mathbb{B}_\Phi$,
$$
(\tilde Q\tilde Q_1)^{*}=\tilde Q_1^{*}\tilde Q^{*}=-\tilde Q_1\tilde Q^{*},
$$
so $\tilde Q\tilde Q_1$ is anti-Hermitian for every $\tilde Q_1\in\mathbb{B}_\Phi$ exactly when $\tilde Q_1\tilde Q^{*}=\tilde Q\tilde Q_1$ for every $\tilde Q_1\in\mathbb{B}_\Phi$. Taking $\tilde Q_1=ie_t$ gives $\tilde Q^{*}=\tilde Q$, and taking $\tilde Q_1=\vec q$ gives $\vec q\tilde Q=\tilde Q\vec q$ for every $\vec q\in\mathbb{R}^3$; hence $\tilde Q$ is a real multiple of $e_t$. The same computation applies to $R_{\tilde Q}$. Thus no non-scalar one-sided multiplication preserves the slice, and the natural action is the two-sided one.

## The Congruence

For $\tilde Q\in\mathbb{B}$ and $\tilde Q_1\in\mathbb{B}_\Phi$,
$$
(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))^{*}=(\tilde Q\tilde Q_1\tilde Q^*)^{*}=\tilde Q\tilde Q_1^{*}\tilde Q^{*}=-\tilde Q\tilde Q_1\tilde Q^{*}=-\mathrm{Sd}_{\tilde Q}(\tilde Q_1),
$$
so $\mathrm{Sd}_{\tilde Q}$ maps $\mathbb{B}_\Phi$ into itself for every $\tilde Q$. It is linear, $\mathrm{Sd}_{\tilde Q_1\tilde Q_2}=\mathrm{Sd}_{\tilde Q_1}\circ\mathrm{Sd}_{\tilde Q_2}$, and $\mathrm{Sd}_{\tilde Q}$ is invertible for $N(\tilde Q)\neq0$ with inverse $\mathrm{Sd}_{\tilde Q^{-1}}$.

## The Norm and the Group

Since $N$ is multiplicative and $N(\tilde Q^{*})=\overline{N(\tilde Q)}$,
$$
N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=N(\tilde Q)\,N(\tilde Q_1)\,N(\tilde Q^{*})=|N(\tilde Q)|^2N(\tilde Q_1).
$$
Hence $N$ is preserved exactly when $|N(\tilde Q)|=1$. The group is
$$
G=\{\tilde Q\in\mathbb{B}:|N(\tilde Q)|=1\},
$$
and the scalars $e^{i\theta}e_t$ act trivially, since they are central; modulo them, and modulo $\pm1$, every class has a representative with $N(\tilde Q)=1$, namely $\tilde Q$ multiplied by a scalar $\lambda$ with $\lambda^2=\overline{N(\tilde Q)}$. The effective group is therefore
$$
G/\{e^{i\theta}e_t\}\cong\mathrm{PSL}_2(\mathbb{C}),
$$
acting on $\mathbb{B}_\Phi$ as the proper orthochronous Lorentz group of the quadratic $q'_t{}^2-|\vec q|^2$. On a real slice, where $N(\tilde Q)$ is real, the condition reads $N(\tilde Q)=\pm1$; this is the specialisation used in the informational series.

The subgroup $\tilde U=\{\tilde Q:\tilde Q^*\tilde Q=e_t\}$ preserves $H$:
$$
H(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=\mathrm{Sc}(\tilde Q\tilde Q_1\tilde Q^*\tilde Q\tilde Q_1^*\tilde Q^*)=\mathrm{Sc}(\tilde Q\tilde Q_1\tilde Q_1^*\tilde Q^*)=\mathrm{Sc}(\tilde Q_1\tilde Q_1^*)=H(\tilde Q_1),
$$
using $\tilde Q^*\tilde Q=e_t$ and the cyclicity of the scalar part. So $G$ preserves $N$ and $\tilde U$ preserves $H$; since $\tilde U\subset G$, $\tilde U$ also preserves $N$, while $G$ does not preserve $H$ in general.

## The Rank Drop on the Cone

If $\tilde Q\neq0$ and $N(\tilde Q)=0$, then $\tilde Q$ is a zero divisor and has rank one in the matrix image $M_2(\mathbb{C})$, and so does $\tilde Q^{*}$. Write $\tilde Q=uv^*$ with $u,v$ non-zero columns. For $\tilde Q_1\in\mathbb{B}_\Phi$,
$$
\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=u(v^*\tilde Q_1v)u^*,
$$
and $v^*\tilde Q_1v$ is purely imaginary. Hence the image of $\mathrm{Sd}_{\tilde Q}$ on the slice is the real null line spanned by $iuu^*$, and the kernel is the three-dimensional hyperplane $\{\tilde Q_1\in\mathbb{B}_\Phi:v^*\tilde Q_1v=0\}$. For material $\tilde Q=2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$ the kernel is $\{\tilde Q=iq'_te_t+\vec q:q'_t+\vec n\cdot\vec q=0\}$, which contains the reflected N-null element $2iq'_t\tilde\Pi_{\mathrm{id},++}(\vec n)$. Thus the congruence is invertible off the zero-divisor cone and singular on it.

## The Orbits of the Level Sets of N

The group $G$ preserves $N$ exactly, so every orbit lies in a level set $N=c$. The orbits are the following:

| orbit | set | dimension |
|---|---|---:|
| $O_0$ | $\{0\}$ | $0$ |
| $O_{0,+}$ | future N-null cone $\{q'_t=\lvert\vec q\rvert>0\}$ | $3$ |
| $O_{0,-}$ | past N-null cone $\{q'_t=-\lvert\vec q\rvert<0\}$ | $3$ |
| $O_{\mathrm s}(s)$, $s>0$ | spacelike level $N=s^2$, the one-sheeted hyperboloid | $3$ |
| $O_{<,+}(m)$, $m>0$ | future sheet of $N=-m^2$, $q'_t>0$ | $3$ |
| $O_{<,-}(m)$, $m>0$ | past sheet of $N=-m^2$, $q'_t<0$ | $3$ |

The spacelike level $N=s^2$ is a single orbit; each timelike level $N=-m^2$ is two orbits, the two sheets, which cannot be mixed because the sign of $q'_t$ is the sign of $-\tfrac12\operatorname{tr}\mathsf M_2(i\tilde Q_1)$ for $\tilde Q_1\in\mathbb B_\Phi$ and the proper orthochronous action preserves it. The null level $N=0$ is the origin together with the two null orbits, the future and the past sheet. Under the identification with $\mathrm{PSL}_2(\mathbb{C})\cong\mathrm{SO}^+(1,3)$ these are the standard orbits of the proper orthochronous Lorentz group on the level sets of the quadratic $q'_t{}^2-|\vec q|^2$.

## Orbits and Strata

The congruence does not preserve the finer stratification by $B^2$: it preserves $N$, hence each level set and the two sets $\{N=0\}$ and $\{N\neq0\}$, but it moves radiality. For example, the point $ie_t\in\Sigma_{10}$ has $N=-1$, and its orbit $O_{<,+}(1)$ is the whole future sheet of the level $N=-1$, which meets $\Sigma_{11}$. So the four strata of article 4 are not unions of orbits, and the two decompositions of the slice answer different questions: the strata are the cells of the squaring map and its radial predicate, the orbits are the level sets of the congruence group.

## Limits

The group is treated as an algebraic group of the congruence action; no physical transformation of a space or of a frame is assumed. The identification with $\mathrm{PSL}_2(\mathbb{C})$ and with the orthogonal group of the quadratic is an isomorphism of algebraic groups, cited from the versor and Lorentz articles. The orbit list is the orbit decomposition of the level sets of $N$ in $\mathbb{B}_\Phi$; it does not assert transitivity on any finer cell, and it does not use a state or a channel.

## Summary

One-sided multiplications by non-scalars leave the slice; the congruence $\mathrm{Sd}_{\tilde Q}$ preserves the slice for every $\tilde Q$ and satisfies $N(\mathrm{Sd}_{\tilde Q}(\tilde Q_1))=|N(\tilde Q)|^2N(\tilde Q_1)$. The group $|N(\tilde Q)|=1$ acts effectively as $\mathrm{PSL}_2(\mathbb{C})$ and the unitary subgroup preserves $H$. On the zero-divisor cone the congruence drops to rank one. Each level set of $N$ is a single orbit for $N>0$, two orbits for $N<0$ (the two sheets) and two non-zero orbits for $N=0$ (the two null sheets), together with the fixed origin; the four strata are not unions of orbits.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathrm{Sd}_{\tilde Q}$ | $\tilde Q_1\mapsto \tilde Q\tilde Q_1\tilde Q^*$ |
| $G$ | $\{\tilde Q\in\mathbb{B}:\lvert N(\tilde Q)\rvert=1\}$ |
| $\tilde U$ | $\{\tilde Q:\tilde Q^*\tilde Q=e_t\}$, preserving $H$ |
| $\mathrm{PSL}_2(\mathbb{C})$ | the effective congruence group |
| $O_{0,\pm},O_{\mathrm s},O_{<,\pm}$ | the non-zero orbits of the level sets of $N$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [Operators Acting on Two Sides](operators-acting-on-two-sides.html). Two-sided multiplications and the congruence.
- [Biquaternion Versors and the Orthogonal Group](biquaternion-versors-and-the-orthogonal-group.html). The versors and their group.
- [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html). The action on the quadratic $q'_t{}^2-|\vec q|^2$.
- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The rank-one cone elements.
