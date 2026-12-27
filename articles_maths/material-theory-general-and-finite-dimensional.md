# __Material Theory: The General and the Finite-Dimensional Cases__

## Introduction

This is the lead of the category **Material Theory** in Part V. The category has two wings. The **General Theory** wing is the theory of the anti-fixed sector $A^{-}$ of an associative algebra with involution in any dimension: the decomposition, the commutator Lie algebra, the central exchange, the $\mathrm{C}^{*}$-algebra and von Neumann case, the unitary group, the borrowed spectrum and the limits in infinite dimension. Its lead is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The **Finite-Dimensional Theory** wing is the theory of the anti-fixed complement of the informational sector of a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra: the derivation of $A^{-}$ from $A^{+}$, the induced forms and signatures, the N-regularity and radiality strata, the null cone, the congruence action and the analysis. Its lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**The object.** Let $A$ be an associative algebra over a field $k$ with $\operatorname{char}k\neq2$, and let ${}^{*}$ be an involution of $A$ (an anti-automorphism of order two). Write
$$
A^{+}=\{a\in A:a^{*}=a\},\qquad A^{-}=\{a\in A:a^{*}=-a\}.
$$
The involution is $k$-linear of order two, so its eigenvalues are $+1$ and $-1$ and $A=A^{+}\oplus A^{-}$ by the averaging formula. The fixed space $A^{+}$ is the **informational sector** and the anti-fixed space $A^{-}$ is the **material sector**. Nothing in the decomposition uses finite dimension, a unit, a topology, a norm, a trace or a positive cone; the decomposition is dimension-free. The two sectors are the siblings of one involution; the informational theory is the theory of $A^{+}$, the material theory is the theory of the complement $A^{-}$.

**Scope and division of labour.** Neither wing imports physics: no matter, energy, momentum, mass shell, spacetime, dynamics or law of motion enters as a hypothesis. "Material" is a label of the anti-fixed sector, not of a substance and not of a state space. No article of this category defines a state, a positive cone, a channel, a measurement, an entropy or a probability on $A^{-}$; those belong to $A^{+}$ and to [Informational Theory](informational-theory-general-and-finite-dimensional.html). The common setting of the three algebraic categories of Part V — the algebra with an involution, the two sectors, the exchange, the forms, the trace, the cone and the standing hypotheses — is [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The pair $(A^{+},A^{-})$ is treated in [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html). The biquaternion series [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) is the instance at $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$.

**A terminological warning.** The word *general* is architectural here. In [Informational Theory](informational-theory-general-and-finite-dimensional.html) the General Theory wing is the classical Shannon/asymptotic theory on arbitrary alphabets; in Material Theory the General Theory wing is the dimension-free algebraic and $\mathrm{C}^{*}$-algebraic theory of $A^{-}$. There is no Shannon-style asymptotic material theory, and the two wings mirror Informational Theory in architecture, not content by content.

## The Two Wings

**General Theory.** The wing treats the anti-fixed sector of an associative algebra with involution in any dimension: the decomposition and the closure table, the commutator Lie algebra, the central exchange between the sectors, the $\mathrm{C}^{*}$-algebra case, the unitary group and its tangent space, the spectrum borrowed from $A^{+}$, and the question of what survives and what fails in infinite dimension. Its lead is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html); the subheadings are *The Material Sector of a General Algebra*, *Material Sectors of C*-Algebras*, and *What Survives and What Fails in Infinite Dimension*.

**Finite-Dimensional Theory.** The wing treats the anti-fixed complement of the finite-dimensional informational sector: a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with its positive involution, the canonical positive trace $\tau$, the positive cone $C_+$ and the states, the derived sector $A^{-}$, the restrictions of the forms $N$ and $H$, the N-regularity and radiality predicates and the four strata, the null cone and its topology, the congruence action and its orbits, the analysis on the sector, and the instances. Its lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html); the derivation article is [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html).

**The derivation.** The derivation is one-way: $A^{+}$ and the involution are given, $A^{-}$ is their complement, and the propositions show what $A^{-}$ carries and what it cannot carry. The material sector is a function of the algebra and the involution, not of the theorems of the informational theory; it would exist for any $(A,{}^{*})$ even if no information theory were written down.

## Conventions

| Item | Convention |
|---|---|
| $(A,{}^{*})$ | associative algebra with involution over a field of characteristic not two; finite-dimensional unital complex $\mathrm{C}^{*}$-algebra in the finite wing; $\mathrm{C}^{*}$-algebra in the general wing |
| $A^{+}$ | informational sector, $\{a:a^{*}=a\}$ |
| $A^{-}$ | material sector, $\{a:a^{*}=-a\}$ |
| $C_+$ | positive cone of $A^{+}$, the sums of $a^{*}a$ |
| $\tau$ | canonical positive trace (finite-dimensional wing) |
| $N,H$ | the algebra norm (non-degenerate quadratic form) and the positive definite form (finite-dimensional wing) |
| $U(A)$ | unitary group $\{u\in A:u^{*}u=1\}$ |
| $a\bullet b$ | symmetrized product $\tfrac12(ab+ba)$, landing in $A^{+}$ |
| $A^{-}$ in the texts | also written $K(A)$ in Part I; the names agree |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | the biquaternion instance letters, reserved to Part VIII |

## The Biquaternion Instance

At $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ with Hermitian conjugation,
$$
A^{+}=\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C),\qquad
A^{-}=\mathbb B_\Phi=\mathfrak u(2).
$$
The finite-dimensional wing has the biquaternion lead as its instance; the general wing uses the same algebra as its least complex non-commutative example. The biquaternion series supplies the coordinate identities; the general articles supply the statements that hold for every $(A,{}^{*})$.

## Limits

The category defines no physical model, no four-momentum, no mass shell, no energy, no time, no spacetime and no dynamics. The level sets of $N$ replace the mass shell, the congruence group replaces the Lorentz group, and the characteristic set replaces the dispersion relation only in the sense of the algebraic identifications stated in the articles. No state, channel, measurement, entropy or probability is defined on $A^{-}$.

## Summary

Material Theory is the theory of the anti-Hermitian sector $A^{-}=\{a:a^{*}=-a\}$ of an associative algebra $A$ with involution. The involution splits $A=A^{+}\oplus A^{-}$ in every dimension. The General Theory wing treats $A^{-}$ in any dimension, including the $\mathrm{C}^{*}$-algebra case and its limits; the Finite-Dimensional Theory wing treats the anti-fixed complement of the finite-dimensional informational sector. The biquaternion series is the instance $\mathbb B\cong M_2(\mathbb C)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(A,{}^{*})$ | associative algebra with involution |
| $A^{+}$ | informational sector, the fixed space |
| $A^{-}$ | material sector, the anti-fixed space |
| $N,H$ | the algebra norm and the positive definite form (finite wing) |
| $C_+,\tau$ | positive cone and canonical trace (finite wing) |
| $U(A)$ | unitary group |
| $a\bullet b$ | symmetrized product |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | the biquaternion instance letters |

## Further Reading

- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The common setting of the algebraic categories of Part V.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The lead of the General Theory wing.
- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html), [The Self-Adjoint Part of an Algebra](the-self-adjoint-part-of-an-algebra.html). The involution algebra in Part I.
- [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html). The lead of the Finite-Dimensional Theory wing.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of $A^{-}$ from $A^{+}$.
- [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html). The sibling category.
- [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html). The pair $(A^{+},A^{-})$ treated symmetrically.
