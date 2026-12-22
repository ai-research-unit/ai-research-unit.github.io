# __The Inertias and Signatures of the Two Sectors__

## Introduction

The inertia $(p_{\pm},q_{\pm})$ of the norm on each sector, and the positive definiteness of the definite form on each sector, are the numerical invariants of the pair $(A^{+},A^{-})$. This article states their elementary properties: positivity on $H^{\pm}$, additivity across an orthogonal decomposition, the behaviour under an exchange and under a congruence, the difference between the inertia of a restriction and that of the ambient form, and the quaternion, split-quaternion, biquaternion and matrix instances. The general definition of inertia and Sylvester's law are [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html); the restrictions are [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are the sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The inertia of a non-degenerate real quadratic form $q$ is the pair $(p,q)$ of numbers of positive and negative squares in an orthogonal basis; the signature is $p-q$. The inertia of the restriction is written $(p_{\pm},q_{\pm})$.

## Positivity of the Definite Form

**Proposition.** For each sector, $H^{\pm}$ is positive definite and non-degenerate of inertia $(\dim A^{\pm},0)$; its signature is $\dim A^{\pm}$.

*Proof.* A restriction of a positive definite form to a subspace is positive definite, hence non-degenerate; the inertia is $(\dim,0)$. $\square$

No invariance of $\sigma$ is needed for this statement; the form $H$ is positive definite on the whole algebra, so on every subspace. The orthogonal decomposition $A=A^{+}\oplus_H A^{-}$ needs (H-iso) and is the content of [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html); the positivity of each restriction does not.

## Additivity

**Proposition (orthogonal sum).** Assume (N-iso) with $N$ real-valued and non-degenerate. Then $N^{+}$ and $N^{-}$ are non-degenerate and
$$
(p,q)=(p_{+}+p_{-},q_{+}+q_{-}),\qquad
\operatorname{sig}(N)=\operatorname{sig}(N^{+})+\operatorname{sig}(N^{-}),
$$
where $(p,q)$ is the inertia of $N$ on $A$.

*Proof.* Orthogonality and non-degeneracy of the restrictions are proved in [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html); the additivity of the inertia is Sylvester's law applied to the orthogonal decomposition $A=A^{+}\oplus_N A^{-}$. $\square$

Without (N-iso) the inertia of the ambient form is not determined by the two restrictions: the cross terms carry an additional contribution. In the complex-valued biquaternion instance, $N$ is not real-valued but satisfies $N(\sigma x)=\overline{N(x)}$; the real form $\operatorname{Re}N$ is invariant and its inertia is the sum $(1,3)+(3,1)=(4,4)$ of the inertias of the restrictions, while $N$ itself has no real inertia on the complex algebra.

## Behaviour under the Two Actions

**Proposition (exchanging the sectors).** Let $J$ be an exchange that is a similitude of $N$ with multiplier $c\ne0$, that is $N(Jx)=cN(x)$. Then the inertia of $N$ on $A^{+}$ and on $A^{-}$ are equal when $c>0$ and opposite when $c<0$. In particular, for the central exchange of a multiplicative $\sigma$-invariant norm, $c=\varepsilon_j=N(j)\in\{\pm1\}$ and
$$
(p_{+},q_{+})=(p_{-},q_{-})\ \text{if }\varepsilon_j=1,\qquad
(p_{+},q_{+})=(q_{-},p_{-})\ \text{if }\varepsilon_j=-1.
$$

*Proof.* $J$ is a linear isomorphism $A^{+}\to A^{-}$ with $N(Jx)=cN(x)$; if $c>0$, $J$ carries a basis of positive squares to a basis of positive squares (multiplying by $c$ keeps the sign), and if $c<0$ the signs are reversed, which interchanges $p$ and $q$. The multiplier of the central exchange is $\varepsilon_j=N(j)$ by [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). $\square$

**Proposition (congruence and similarity).** Let $N$ be multiplicative and $\sigma$-invariant, and let $g\in G_N$, so $|N(g)|=1$. Then $C_g(x)=gx\sigma(g)$ is a linear isometry of $N$ on each sector, and it preserves the inertia of each restriction. Let $H$ satisfy (H-iso) and (H-compat), and let $u\in U_\sigma$, so $u\sigma(u)=1$. Then $\mathrm{Ad}_u$ is an $H$-isometry and a linear isometry of $N$ on each sector, and it preserves the inertia of each restriction.

*Proof.* $C_g$ maps $A^{\pm}$ into itself and $N(C_gx)=N(x)$; a linear isometry preserves the numbers of positive and negative squares. $\mathrm{Ad}_u$ maps $A^{\pm}$ into itself, preserves $N$ when $N$ is multiplicative, and preserves $H$ under (H-iso) and (H-compat); see [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html). $\square$

## The Sector Inertia and the Ambient Inertia

The three notions are distinct:
- the **inertia of the ambient form** $N$ on $A$, written $(p,q)$;
- the **inertia of the restriction** to $A^{\pm}$, written $(p_{\pm},q_{\pm})$;
- the **inertia of the companion** forms $P$ or $\mathrm{Kr}$ on $A$ or on a sector.

When the sectors are $N$-orthogonal, $(p,q)=(p_{+}+p_{-},q_{+}+q_{-})$. When they are not, the ambient inertia is not the sum: the cross terms contribute. The biquaternion algebra shows the difference sharply. On the full complex algebra $N$ is complex-valued and $\operatorname{Re}N$ has inertia $(4,4)$; the two real sectors have inertias $(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$, whose sum is $(4,4)$, while the complex signature of $N$ is $(1,3)$ in four complex variables. On the quaternion algebra $A^{-}=\operatorname{Im}\mathbb H$ has inertia $(3,0)$ and $A^{+}=\mathbb R$ has $(1,0)$; the ambient inertia is $(4,0)$ and the sum is $(4,0)$. On the split quaternion algebra $A^{-}=\mathfrak{sl}_2(\mathbb R)$ has inertia $(1,2)$ and $A^{+}=\mathbb R$ has $(1,0)$; the ambient form $N=\det$ on $M_2(\mathbb R)$ has inertia $(2,2)$ by the determinant formula on $2\times2$ matrices, and $(1,2)+(1,0)=(2,2)$ confirms the additivity under (N-iso).

## The Instances

**Quaternions.** $A=\mathbb H$ with quaternion conjugation; $A^{+}=\mathbb R$, $A^{-}=\operatorname{Im}\mathbb H$; $N(\tilde q)=|\tilde q|^{2}$ positive definite. Inertias: $N^{+}$ is $(1,0)$, $N^{-}$ is $(3,0)$, ambient $(4,0)$. $H=N$ on the sector is positive definite.

**Split quaternions.** $A=M_2(\mathbb R)$ with the symplectic involution; $A^{+}=\mathbb R I$, $A^{-}=\mathfrak{sl}_2(\mathbb R)$; $N=\det$. Inertias: $N^{+}$ is $(1,0)$, $N^{-}$ is $(1,2)$, ambient $(2,2)$; the form is indefinite on the material sector.

**Matrix algebras.** For $A=M_n(\mathbb R)$ with the transpose and $N(X)=\operatorname{tr}(X^{2})$: $A^{+}$ is symmetric, $N^{+}$ is positive definite of inertia $(n(n+1)/2,0)$ because $N(X)=\operatorname{tr}(X^{\mathsf T}X)$ on symmetric $X$; $A^{-}=\mathfrak{so}(n)$, $N^{-}$ is negative definite of inertia $(0,n(n-1)/2)$ because $N(X)=-\operatorname{tr}(X^{\mathsf T}X)$ on skew $X$; the ambient inertia is $(n(n+1)/2,n(n-1)/2)$. For $A=M_n(\mathbb C)$ with the conjugate transpose and $N(X)=\operatorname{tr}(X^{2})$ (complex-valued): on the Hermitian sector $N(X)=\operatorname{tr}(XX^{*})>0$, on the skew-Hermitian sector $N(X)=-\operatorname{tr}(XX^{*})<0$, so the inertias are $(n^{2},0)$ and $(0,n^{2})$; the real form $\operatorname{Re}N$ has inertia $(n^{2},n^{2})$.

**Biquaternion.** $A=\mathbb B$, $\sigma={}^{*}$, $N(\tilde Q)=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$; the real sectors $\mathbb B_\Psi$ and $\mathbb B_\Phi$ have inertias $(1,3)$ and $(3,1)$ respectively; $\operatorname{Re}N$ has inertia $(4,4)$. The $H$ form is positive definite of inertia $(4,0)$ on each sector.

**The Krein companion.** If (fs) holds with $J_0$, the inertia of $\mathrm{Kr}_{J_0}$ is $(p_0,q_0)$ where $p_0,q_0$ are the dimensions of the eigenspaces of $J_0$; on the biquaternion algebra with $J_0={}^{\natural}$ the complex signature is $(1,3)$ and the realified inertia is $(2,6)$, while on the sectors $\mathrm{Kr}=\pm N$ and the inertia is that of $N^{\pm}$ up to sign.

## Summary

$H^{\pm}$ is positive definite of inertia $(\dim A^{\pm},0)$. When $\sigma$ is an isometry of a real-valued non-degenerate $N$, the restrictions are non-degenerate and the inertia and signature of $N$ are the sums of those of $N^{+}$ and $N^{-}$; an exchange that is an $N$-similitude either preserves or swaps the two inertias according as its multiplier is positive or negative; the congruence and unitary actions preserve the inertia of each restriction. Without invariance the ambient inertia is not the sum of the restricted inertias. The instances are the quaternion $(1,0)/(3,0)$, the split quaternion $(1,0)/(1,2)$, the matrix $(n(n+1)/2,0)/(0,n(n-1)/2)$ and the biquaternion $(1,3)/(3,1)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(p,q)$ | inertia of $N$ on $A$ |
| $(p_{\pm},q_{\pm})$ | inertia of $N^{\pm}$ on $A^{\pm}$ |
| $\operatorname{sig}$ | signature $p-q$ |
| $(p_0,q_0)$ | inertia of the companion $\mathrm{Kr}_{J_0}$ |
| $\varepsilon_j$ | multiplier of the central exchange on $N$ |

## Further Reading

- [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html). Inertia, Sylvester's law and the Witt index.
- [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html). The restrictions and their radicals.
- [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html). The definite and indefinite cases.
- [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). The additivity of the inertias.
- [The Two Sectors of the Quaternion and Split-Quaternion Algebras](the-two-sectors-of-the-quaternion-and-split-quaternion-algebras.html). The low-dimensional instances.
- [The Two Sectors of the Matrix Algebras](the-two-sectors-of-the-matrix-algebras.html). The matrix instances.
