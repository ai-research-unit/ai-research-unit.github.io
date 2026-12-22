# __The Orbits of the Two Actions on the Two Sectors__

## Introduction

The unitary group $U_\sigma$ and the unit-norm congruence group $G_N$ act on both sectors; since $U_\sigma\subseteq G_N$, the unitary orbits are contained in the congruence orbits, and the congruence orbits are contained in the level sets of the norm. This article describes the inclusion of orbits, the invariants that separate them, the transitive action of the full orthogonal group on the level sets, the exact orbits in the quaternion, split-quaternion and biquaternion instances, and the stabiliser dimension formula. The actions and the preservation table are [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html); the orthogonal orbits on the level sets of a single sector are [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html); the biquaternion instance is [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is non-degenerate and $H$ is positive definite. The groups are $U_\sigma=\{u:u\sigma(u)=1\}$ and $G_N=\{g:|N(g)|=1\}$, acting by $\mathrm{Ad}_u$ and $C_g$. Hypothesis (N-mult) with $N(1)=1$ and the matching (N-iso) are in force where the groups and the norms are used.

## The Inclusion of Orbits

**Proposition (the two orbit families).** Assume $U_\sigma\subseteq G_N$.
- Every $\mathrm{Ad}_u$-orbit lies in a level set of $N$ and of $\tau$ (when (trace) holds) and in a fibre of the reduced polynomial; on each sector,
$$
\mathrm{Ad}_{U_\sigma}(x)\subseteq C_{G_N}(x)\subseteq\{y\in A^{s}:N(y)=N(x)\},\qquad s=\pm1,
$$
where $x\in A^{s}$.
- Every $C_g$-orbit lies in a level set of $N$ on its sector; it need not lie in a level set of $\tau$ or in a fibre of the reduced polynomial.

*Proof.* The actions preserve the sectors and $N$; $\mathrm{Ad}_u$ additionally preserves $\tau$ and the reduced polynomial. Since $U_\sigma\subseteq G_N$, every unitary orbit is a congruence orbit. $\square$

Thus the passages from a $C_g$-orbit to the norm level set, from a unitary orbit to a congruence orbit and to a $(\tau,N)$-level set are successive enlargements. The group $G_N$ moves the scalar coordinate in general, so a single $C_g$-orbit can meet several $\mathrm{Ad}_u$-orbits, and a single level set of $N$ can contain several $C_g$-orbits when the image of $G_N$ in the orthogonal group is proper.

## The Full Orthogonal Group and the Congruence Image

**Proposition (orthogonal transitivity on the level sets).** Assume (N-iso) with $N$ real-valued and non-degenerate. On each sector the full orthogonal group $O(N^{\pm})$ is transitive on each non-zero level set $\{x\in A^{\pm}:N(x)=c\}$ with $c\ne0$, and on the set of non-zero isotropic vectors of $A^{\pm}$. The full orthogonal group is the largest subgroup of $\mathrm{GL}(A^{\pm})$ with these properties.

*Proof.* This is Witt's extension theorem applied to the non-degenerate restriction $N^{\pm}$: an isometry between the one-dimensional subspaces spanned by two vectors of equal non-zero norm, and the corresponding statement for isotropic lines, extends to an isometry of the whole space. The orthogonal group is by definition the group preserving $N^{\pm}$. $\square$

**Proposition (the congruence image).** For $g\in G_N$ and each sector $A^{\pm}$, the restriction of $C_g$ is a linear isometry of $N^{\pm}$. Hence
$$
G_N\longrightarrow O(N^{+})\times O(N^{-}),\qquad g\longmapsto (C_g|_{A^{+}},C_g|_{A^{-}}),
$$
is a homomorphism. Its image is in general a proper subgroup of $O(N^{+})\times O(N^{-})$, so the $G_N$-orbits on a level set can be strictly finer than the orthogonal orbits.

*Proof.* Preservation of $N$ and of the sectors was proved in [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html); functoriality $C_{gh}=C_g\circ C_h$ is immediate. The image is proper in the quaternion algebra: $G_N$ is the unit quaternions, which act on $\operatorname{Im}\mathbb H$ by rotations, so the image is $\mathrm{SO}(3)\subsetneq O(3)$. $\square$

**The quaternion orbits.** On $A^{-}=\operatorname{Im}\mathbb H$ the congruence group is the unit quaternions and $C_q(x)=qx\bar q$ is the rotation by the conjugation action; its orbits are the spheres $|x|=r$ for $r>0$ and $\{0\}$. The unitary group equals $G_N$ and its orbits are the same spheres. On $A^{+}=\mathbb R$ both groups act trivially.

**The split quaternion orbits.** On $A^{-}=\mathfrak{sl}_2(\mathbb R)$ with $N=\det$, $U_\sigma=\{u:\det u=1\}=\mathrm{SL}_2(\mathbb R)$ and $G_N=\{g:|\det g|=1\}$. The similarity $\mathrm{Ad}_u$ acts by conjugation; its image is $\mathrm{SO}^{+}(1,2)$ and its orbits are the connected components of the level sets of $\det$ (the hyperbolic sheets and the null cone directions). The full congruence group adds the orientation-reversing elements and has orbits that are the full level sets of $\det$.

**The biquaternion orbits.** On $\mathbb B_\Phi$ the $G_N$-orbits are the sheets of the time-like and space-like hyperboloids, the two non-zero null sheets, and the origin: precisely the orbits of the proper Lorentz group $\mathrm{SO}^{+}(1,3)$ on the level sets and null cone of $N$. On $\mathbb B_\Psi$ the $G_N$-orbits are contained in the level sets of $N$, while the $U_\sigma$-orbits are the finer level sets of the pair $(q_t,|\vec q'|)$: the scalar line $q_t e_t$ is fixed pointwise by the similarity and for $\vec q'\ne0$ the orbit is the sphere at fixed $q_t$ and fixed $|\vec q'|$. The unitary group preserves the trace $2q_t$, while the congruence group moves it and can move a point between different spheres of the same $N$-level set. The full statement is in [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html) and [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html).

## Stabilisers and Dimensions

**Proposition (stabilisers and orbit-stabiliser).** For $x\in A$:
$$
\operatorname{Stab}_{U_\sigma}(x)=\{u\in U_\sigma:ux=xu\},\qquad
\operatorname{Stab}_{G_N}(x)=\{g\in G_N:gx\sigma(g)=x\}.
$$
The orbit–stabiliser bijection identifies the orbit of $x$ with the cosets of its stabiliser. When the groups are Lie groups (as in the matrix and quaternion instances), the orbit is a smooth manifold and
$$
\dim\mathrm{Ad}_{U_\sigma}(x)=\dim U_\sigma-\dim\operatorname{Stab}_{U_\sigma}(x),\qquad
\dim C_{G_N}(x)=\dim G_N-\dim\operatorname{Stab}_{G_N}(x).
$$

*Proof.* The stabiliser descriptions are [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html); the orbit–stabiliser bijection is the map $g\mapsto g\cdot x$; for Lie groups the stabiliser of a point is a closed subgroup and the orbit is a smooth homogeneous space. $\square$

In the biquaternion instance the effective dimensions are those of the projective groups: $U_\sigma=\mathrm{U}(2)$ modulo the scalars acts effectively as $\mathrm{SO}(3)$ on the vector parts of both sectors, while $G_N$ modulo the scalars acting trivially acts effectively as $\mathrm{SO}^{+}(1,3)$; on a non-zero vector of a level set the stabilisers have the dimensions of the corresponding rotation or Lorentz subgroups, with the orbit dimensions matching the sphere (dimension 2) and the hyperboloid (dimension 3) descriptions above.

## Summary

The unitary orbits are contained in the congruence orbits, which are contained in the level sets of $N$; the unitary orbits are further confined by the trace and the reduced polynomial. The full orthogonal group $O(N^{\pm})$ is transitive on each non-zero level set and on the non-zero null cone; the image of $G_N$ in the orthogonal groups is in general proper, so the congruence orbits can be strictly finer. In the quaternion algebra both groups give the spheres in $\operatorname{Im}\mathbb H$; in the split quaternion algebra the congruence orbits are the level sets of $\det$ and the unitary orbits their components; in the biquaternion algebra the congruence orbits on $\mathbb B_\Phi$ are the Lorentz orbits (the hyperboloid sheets, the null sheets and the origin) and the unitary orbits on $\mathbb B_\Psi$ are the spheres at fixed scalar coordinate.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathrm{Ad}_{U_\sigma}(x)$ | unitary orbit of $x$ |
| $C_{G_N}(x)$ | congruence orbit of $x$ |
| $\operatorname{Stab}_{U_\sigma}(x)$ | stabiliser = centraliser in $U_\sigma$ |
| $\operatorname{Stab}_{G_N}(x)$ | $\{g\in G_N:gx\sigma(g)=x\}$ |
| $O(N^{\pm})$ | full orthogonal group of the sector |

## Further Reading

- [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html). The two actions and the preservation table.
- [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html). Orthogonal transitivity on the level sets.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The congruence group on $A^{-}$.
- [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html). The biquaternion instance.
- [The Two Sectors of the Quaternion and Split-Quaternion Algebras](the-two-sectors-of-the-quaternion-and-split-quaternion-algebras.html). The low-dimensional orbit descriptions.
- [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html). The exchange and the biquaternion coordinate dictionary.
