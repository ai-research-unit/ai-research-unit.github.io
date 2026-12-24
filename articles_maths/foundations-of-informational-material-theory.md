# __Foundations of Informational-Material Theory: The Common Setting__

## Introduction

This is the lead of **Foundations of Informational-Material Theory**, the first category of Part V. The category states the common setting shared by the three algebraic categories of the Part — [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html), [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html) and [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html) — and the dictionary on which their division of labour rests. The word *Foundations* is descriptive: the category collects the language common to the three theories; it is not the Foundations slot of Parts I–IV, and Part V remains organised by subject and outside the five-slot correspondence. The category adds no structure layer and defines no probability, no state, no channel, no measurement, no entropy and no physics. It is the general counterpart of the parent heading *Informational-Material Theory on Biquaternions* of Part VIII.

**Scope and division of labour.** [Informational Theory](informational-theory-general-and-finite-dimensional.html) treats the informational sector $A^{+}$ and the states, channels, measurements, registers, entropy and protocols built on it; [Material Theory](material-theory-general-and-finite-dimensional.html) treats the material sector $A^{-}$ and the structures derived from it; [The Two Sectors of the Informational-Material Theory](informational-material-synthesis-the-two-sectors-and-their-comparison.html) treats the pair $(A^{+},A^{-})$ and compares the two. This category states the setting that the three share and is the only place where that setting is stated. Its sources are Part I (involutions, Hermitian algebras, the self-adjoint and anti-Hermitian parts), Part II (Hilbert spaces and Hilbert algebras) and Part III (the positive cone of an involutive algebra, $JB^{*}$-algebras). Its instances are the biquaternion series of Part VIII.

## The Common Objects

The setting has two readings, and they agree.

**The algebra-first reading.** An algebra $A$ over a field $k$ of characteristic not two, with an involution $\sigma$ (a $k$-linear anti-automorphism with $\sigma^{2}=\mathrm{id}$). The two sectors are the eigenspaces
$$
A^{+}=\{x\in A:\sigma(x)=x\},\qquad A^{-}=\{x\in A:\sigma(x)=-x\},
$$
with $A=A^{+}\oplus A^{-}$ by the averaging formula $x=\tfrac12(x+\sigma(x))+\tfrac12(x-\sigma(x))$. The subspace $A^{+}$ is the **informational sector** and $A^{-}$ is the **material sector**; neither is in general a subalgebra. The commutator closes on $A^{-}$ and the symmetrised product $x\bullet y=\tfrac12(xy+yx)$ complements it: $[A^{+},A^{+}]\subseteq A^{-}$, $[A^{+},A^{-}]\subseteq A^{+}$, $[A^{-},A^{-}]\subseteq A^{-}$. The definitions and the closure table are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html), [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html) and [The Product Split Between the Two Sectors](the-product-split-between-the-two-sectors.html). The decomposition uses no dimension, unit, topology, norm, trace or cone.

**The space-first reading.** A linear space $S$ over $k$ with a Hermitian form $h$, the adjoint involution $T\mapsto T^{\dagger}$ on $\operatorname{End}(S)$ defined by $h(Tx,y)=h(x,T^{\dagger}y)$, and a subalgebra $A\subseteq\operatorname{End}(S)$ stable under the adjoint. On a finite-dimensional algebra with a positive involution the two readings are equivalent: the space-first reading is the matrix or Hermitian realisation of the algebra-first one, and the dictionary between them is [The Space and the Adjoint Involution](the-space-and-the-adjoint-involution.html). In general an involution algebra need not carry such a representation; there the space-first reading is a faithful representation supplied as additional data. The rest of Part V uses the algebra-first reading. The space $S$ is what the informational sector acts on; its carrier module is the minimal left ideal of the algebra, [Primitive Idempotents and Minimal Left Ideals](primitive-idempotents-and-minimal-left-ideals.html).

*Proof.* In the finite-dimensional positive case, Wedderburn–Artin decomposes $A$ into matrix blocks $M_{n_i}(\mathbb C)$, $M_{n_i}(\mathbb R)$ or $M_{n_i}(\mathbb H)$; each block acts on its standard module $S_i$ of dimension $n_i$, and the positive involution is the adjoint with respect to the standard positive-definite Hermitian form, since on a full matrix block every positive involution is conjugate to the standard one. Taking $S=\bigoplus_iS_i$ gives the space-first reading, and restricting the adjoint to a subalgebra stable under it gives the converse. Without a representation the algebra-first datum carries no space and no form, so the implication is not available. $\square$

## The Two Sectors and the Exchange

An **exchange** is a real-linear isomorphism $J:A\to A$ with $J(A^{+})=A^{-}$, $J(A^{-})=A^{+}$ and $J\sigma=-\sigma J$; it exists exactly when $\dim A^{+}=\dim A^{-}$. A central exchange is left multiplication by a central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$. The definitions are [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html) and [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). If $\sigma$ is an isometry of a form, the two sectors are orthogonal for its polar form; the statement and the case of a non-isometric involution are [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html).

*Proof of the criterion.* Necessity: an exchange restricts to a real-linear bijection $A^{+}\to A^{-}$, so the dimensions are equal. Conversely, if $\dim A^{+}=\dim A^{-}=m$, choose a real-linear isomorphism $\digamma:A^{+}\to A^{-}$ and set $Jx=\digamma x$ on $A^{+}$ and $Jy=-\digamma^{-1}y$ on $A^{-}$. Then $J$ swaps the sectors, $J^{2}=-\mathrm{id}$, and $J\sigma=-\sigma J$ because $\sigma(\digamma x)=-\digamma x$ and $\sigma(\digamma^{-1}y)=\digamma^{-1}y$. $\square$

## The Forms, the Trace and the Cone

The algebra carries a non-degenerate quadratic form $N$ and a positive definite quadratic form $H$; the restrictions to the sectors are written $N^{\pm}$ and $H^{\pm}$. When a cyclic linear functional $\tau$ and a fundamental symmetry $J_0$ are present, the companion forms are $P(x,y)=\tau(xy)$ and $\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y)$; the companions exist only under the hypotheses that name them. The positive cone of the involutive algebra is
$$
C_+=\Bigl\{\sum_i a_i\sigma(a_i):a_i\in A\Bigr\}\subseteq A^{+},
$$
and, when $A$ is unital, $1$ is its order unit. Pointedness of $C_+$ is not automatic in a general $*$-algebra: it requires reducedness or the finite-dimensional semisimple/$\mathrm{C}^{*}$ hypothesis. The forms, the trace, the companions and the cone are developed in [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html); the cone of the informational sector is [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html).

## Standing Hypotheses

The six standing hypotheses — **(H-iso)**, **(N-iso)**, **(N-mult)**, **(H-compat)**, **(trace)** and **(fs)** — are stated once in [The Standing Hypotheses](the-standing-hypotheses.html). The convention of the general theory is that a hypothesis is used only when a statement names it; the general statements are written with $(N,H)$ alone, and the companions $P$ and $\mathrm{Kr}$ are named where the additional structure exists.

## Conventions

| item | convention |
| --- | --- |
| $k$ | a field of characteristic not two; $k=\mathbb R$ or $\mathbb C$ when a form or a scalar exchange is used |
| $(A,\sigma)$ | an associative $k$-algebra with an involution $\sigma$, not assumed finite-dimensional, unital or topological unless stated |
| $A^{+},A^{-}$ | the informational and material sectors |
| $N,H$ | a non-degenerate quadratic form and a positive definite quadratic form on $A$ |
| $N^{\pm},H^{\pm}$ | the restrictions to $A^{\pm}$ |
| $\tau,P$ | a cyclic linear functional and its companion form $P(x,y)=\tau(xy)$ (under (trace)) |
| $J_0,\mathrm{Kr}$ | a fundamental symmetry and its companion form $\mathrm{Kr}(x,y)=H(J_0x,y)$ (under (fs)) |
| $C_+,\,1$ | the positive cone $C_+=\{\sum_i a_i\sigma(a_i)\}$ and the order unit |
| $J,\,j$ | an exchange and a central element with $j^{2}=-1$, $\sigma(j)=-j$ |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | the biquaternion instance of the two sectors; reserved for Part VIII |

No entropy base is needed here: the category defines no entropy and no probability. The letters $\mathbb B_\Psi$ and $\mathbb B_\Phi$ are reserved for the biquaternion instance; a general statement writes $A^{+}$ and $A^{-}$.

## The Order of the Category

The category has a lead and fourteen articles, fifteen entries in all.

### The Common Object

1. [The Common Object of the Informational and Material Theories](the-common-object-of-the-informational-and-material-theories.html). The common algebraic datum and the sector asymmetry.
2. [The Space and the Adjoint Involution](the-space-and-the-adjoint-involution.html). The space $(S,h)$, the adjoint involution and the two readings.
3. [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html). $N$, $H$, the companions $P$ and $\mathrm{Kr}$, the trace and the cone.
4. [The Standing Hypotheses](the-standing-hypotheses.html). The six hypotheses, stated once.
5. [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The cone $C_+$, its pointedness and the squaring map.

### The Two Sectors and the Exchange

6. [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The fixed space $A^{+}$ and the Hermitian decomposition.
7. [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The anti-fixed space $A^{-}$ and the closure table.
8. [The Product Split Between the Two Sectors](the-product-split-between-the-two-sectors.html). The four sector products of a product.
9. [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The multiplicative exchange by a central $j$.
10. [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The linear exchange and the forms.
11. [The Two Sectors of a General Algebra and the Exchange](the-two-sectors-of-a-general-algebra-and-the-exchange.html). The general exchange theory, the reduced polynomial and the coordinate dictionary.
12. [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). Orthogonality under an isometric involution.

### Classification of the Finite-Dimensional Cases

13. [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The ten requirements and the classification of the finite-dimensional cases.
14. [Classification of the Finite-Dimensional Cases](classification-of-the-finite-dimensional-cases.html). The matrix-algebra classification, the minimal complex case $M_2(\mathbb C)$ and the real-type comparison.

The moved articles keep their statements; their links to the three theories remain valid.

## Summary

Foundations of Informational-Material Theory states the common setting of the algebraic categories of Part V: an algebra with an involution and its space with the adjoint involution, the two sectors and the decomposition, the product split and the exchange, the forms $N$ and $H$ with the companions $P$ and $\mathrm{Kr}$, the trace, the positive cone $C_+$ with the order unit, and the six standing hypotheses. It defines no probability, state, channel, entropy or physics, it adds no structure layer, and it is not the Foundations slot of Parts I–IV: Part V remains organised by subject. The three theories rest on this setting; the particular case is the biquaternion instance of Part VIII.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(A,\sigma)$ | algebra with an involution |
| $A^{+},A^{-}$ | informational and material sectors |
| $S,h$ | the carrier space and its Hermitian form |
| $T^{\dagger}$ | the adjoint involution on $\operatorname{End}(S)$ |
| $N,H$ | non-degenerate and positive definite quadratic forms on $A$ |
| $\tau,P$ | cyclic functional and the companion form $P(x,y)=\tau(xy)$ |
| $J_0,\mathrm{Kr}$ | fundamental symmetry and the companion form $\mathrm{Kr}(x,y)=H(J_0x,y)$ |
| $C_+$ | positive cone $\{\sum_i a_i\sigma(a_i)\}$ |
| (H-iso), (N-iso), (N-mult), (H-compat), (trace), (fs) | the six standing hypotheses |
| $\mathbb B_\Psi,\mathbb B_\Phi$ | the biquaternion instance |

## Further Reading

- [Informational Theory: The General and the Finite-Dimensional Cases](informational-theory-general-and-finite-dimensional.html). The sibling category on $A^{+}$.
- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html). The sibling category on $A^{-}$.
- [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html). The sibling category on the pair $(A^{+},A^{-})$.
- [Hermitian Algebras](hermitian-algebras.html). The adjoint axiom of the involution in its algebraic form.
- [Involutive Algebras](involutive-algebras.html). Involutions, the fixed and anti-fixed parts.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). Positivity in an involutive algebra.
- [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html). The Jordan side of $A^{+}$.
- [Hilbert Spaces](hilbert-spaces.html) and [Hilbert Algebras](hilbert-algebras.html). The positive definite and complete case.
- [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html). The parent lead of the Part VIII instance.
- [The Two Sectors on Biquaternions: Comparison and Relations](synthesis-on-biquaternions-the-two-sectors-comparison-and-relations.html). The comparison series of the Part VIII instance.
