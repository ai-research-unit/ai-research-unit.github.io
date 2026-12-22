# __The Congruence Group of a Material Sector__

## Introduction

The natural two-sided action of the algebra on its material sector is the congruence $C_g(x)=gx\sigma(g)$. It is defined for every $g\in A$ and maps $A^{-}$ into itself; it is invertible exactly when $g$ is invertible. This article treats the congruence, the subgroup preserving $N$ when $N$ is an algebra norm, the unitary subgroup preserving $H$, and separately the degenerate parameters $N(g)=0$ that lie outside the group and drop rank on the null cone. The orbit decomposition is developed in [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{-}$ is its material sector, $N$ is a non-degenerate quadratic form on $A$ and $H$ is positive definite. When $N$ is a real-valued algebra norm it is multiplicative and, when $\sigma$-invariant, $N(\sigma(g))=N(g)$; in the complex-valued biquaternion case $N(\sigma(g))=\overline{N(g)}$ and the corresponding norm identity is stated below.

## The Congruence

**Definition.** For $g\in A$ the **congruence** by $g$ is the map
$$
C_g:A^{-}\longrightarrow A^{-},\qquad C_g(x)=g\,x\,\sigma(g).
$$

**Proposition (the sector is invariant).** For every $g\in A$ and every $x\in A^{-}$, $C_g(x)\in A^{-}$. The map $C_g$ is linear, $C_{g_1g_2}=C_{g_1}\circ C_{g_2}$, and if $g$ is invertible then $C_g$ is invertible with inverse $C_{g^{-1}}$.

*Proof.* Because $\sigma$ is an anti-automorphism with $\sigma^2=\mathrm{id}$,
$$
\sigma(gx\sigma(g))=\sigma(\sigma(g))\sigma(x)\sigma(g)=g\,\sigma(x)\,\sigma(g)=-gx\sigma(g),
$$
so $C_g(x)$ is anti-fixed. Linearity is clear, and $C_{g_1g_2}(x)=g_1g_2x\sigma(g_2)\sigma(g_1)=C_{g_1}(C_{g_2}(x))$. If $g^{-1}$ exists, $C_{g^{-1}}(C_g(x))=g^{-1}gx\sigma(g)\sigma(g)^{-1}=x$ because $\sigma(g)^{-1}=\sigma(g^{-1})$. $\square$

No non-scalar one-sided multiplication preserves $A^{-}$ in the biquaternion instance; in general $L_g$ maps $A^{-}$ into itself only for special $g$ (for $g\in A^{+}$ the condition is that $g$ commute with $A^{-}$; in the biquaternion instance only real scalars qualify). The two-sided congruence is the action that is always available.

## The Norm and the Group

Assume $N$ is an algebra norm, multiplicative, and $\sigma$-invariant: $N(xy)=N(x)N(y)$ and $N(\sigma(g))=N(g)$. Then
$$
N(C_g(x))=N(g)N(x)N(\sigma(g))=N(g)^{2}N(x).
$$
Hence the subgroup preserving $N$ is
$$
G_N=\{g\in A^{\times}:|N(g)|=1\};
$$
over $\mathbb R$ the condition reads $N(g)=\pm1$. In a complex coefficient field the same computation with $N(\sigma(g))=\overline{N(g)}$ gives $|N(g)|^{2}$ and the condition $|N(g)|=1$. The map $g\mapsto C_g$ is a group homomorphism $G_N\to GL(A^{-})$; its kernel is the set of $g$ with $gx\sigma(g)=x$ for all $x\in A^{-}$ (which contains the central $g$ with $g\sigma(g)=1$; in the biquaternion instance it is exactly the central unitary scalars).

If $N$ is only a quadratic form and not an algebra norm, the preserving subgroup is by definition
$$
G_N=\{g\in A^{\times}:N(C_g(x))=N(x)\ \text{for all}\ x\in A^{-}\},
$$
which is an algebraic subgroup of $GL(A^{-})$; in the instances with an algebra norm it is the group above.

**The unitary subgroup.** Let $H$ be positive definite. If $H$ is compatible with the involution in the sense $H(xy,z)=H(y,\sigma(x)z)$, then the subgroup
$$
U_\sigma=\{g\in A^{\times}:g\sigma(g)=1\}
$$
preserves $H$: for $x,y\in A^{-}$ one checks $H(C_g x,C_g y)=H(x,y)$ using the compatibility twice and $g\sigma(g)=1$. In general the preserving subgroup is
$$
U_H=\{g\in A^{\times}:H(C_g x)=H(x)\ \text{for all}\ x\in A^{-}\},
$$
which is the form's isometry subgroup intersected with the congruence maps. In the biquaternion instance $U_\sigma$ is the compact unitary group $U(2)$, which preserves the Euclidean form $H$; modulo its central phases it acts on $\mathbb B_\Phi$ as $SO(3)$.

## The Degenerate Parameters

Let $g\in A$ be non-zero with $N(g)=0$, so $g$ is a zero divisor when $N$ is the algebra norm. The map $C_g$ is still defined and still maps $A^{-}$ into itself, but it is not invertible: its image is contained in the subset of $A^{-}$ obtained by multiplying a null element of $A$ on both sides, and its rank is strictly smaller than $\dim A^{-}$. In the biquaternion instance $g$ has rank one in the matrix image $M_2(\mathbb C)$ and $C_g$ has rank one on $\mathbb B_\Phi$; its image is the null line associated with $g$, and its kernel is a three-dimensional subspace. In general the drop of rank is governed by the left and right annihilators of $g$ and $\sigma(g)$; the annihilator geometry is [The Annihilators of a Non-Regular Element](the-annihilators-of-a-non-regular-element.html). The degenerate parameters are not elements of $G_N$ and are not used to define orbits.

## The Biquaternion Instance

For $A=\mathbb B$ and $\sigma={}^{*}$, the congruence $C_g(\tilde Q)=g\tilde Qg^{*}$ is defined for every $g\in\mathbb B$. The norm identity is
$$
N(C_g(\tilde Q))=|N(g)|^{2}N(\tilde Q),
$$
with $N(g)\in\mathbb C$, because the biquaternion norm takes values in $\mathbb C$. The group $|N(g)|=1$ acts effectively as $\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3)$ on $\mathbb B_\Phi$ with the Lorentzian form $N=-q'_t{}^2+|\vec q|^{2}$; the unitary subgroup $g^{*}g=1$ preserves $H=q'_t{}^2+|\vec q|^{2}$. The degenerate $g$ with $N(g)=0$ are the zero divisors; the rank drop on the null cone is computed in [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html).

## Summary

The congruence $C_g(x)=gx\sigma(g)$ maps $A^{-}$ into itself for every $g\in A$ and is invertible exactly for invertible $g$. When $N$ is a multiplicative $\sigma$-invariant algebra norm, $N(C_g x)=N(g)^{2}N(x)$ and the group $|N(g)|=1$ preserves $N$; the unitary subgroup $g\sigma(g)=1$ preserves a compatible $H$. Non-zero $g$ with $N(g)=0$ are outside the group and define maps of lower rank, imaged in the null directions. In the biquaternion instance the group is $\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3)$ with the Lorentzian norm, and $U(2)$, effectively $SO(3)$, for the definite form.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $C_g$ | $x\mapsto gx\sigma(g)$ |
| $G_N$ | subgroup of $A^{\times}$ preserving $N$ |
| $U_\sigma$ | unitary subgroup $g\sigma(g)=1$ preserving compatible $H$ |
| $U_H$ | isometry subgroup of $H$ among the congruences |
| $N(g)=0$ | degenerate parameter; map drops rank |

## Further Reading

- [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html). The orbits of the group on the level sets.
- [The Annihilators of a Non-Regular Element](the-annihilators-of-a-non-regular-element.html). The rank drop of the degenerate parameters.
- [Congruence and the Stabiliser of a Form](congruence-and-the-stabiliser-of-a-form.html). The congruence action in the general form theory.
- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The biquaternion instance.
