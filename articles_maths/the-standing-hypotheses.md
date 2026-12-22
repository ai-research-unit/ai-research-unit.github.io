# __The Standing Hypotheses__

## Introduction

The general statements of Part V are written for an algebra with an involution $(A,\sigma)$ and a pair of quadratic forms $(N,H)$. Six further hypotheses appear when a statement needs them; they are named once and used only where named. This article states them, records what each one is used for, and fixes the convention: a hypothesis is in force only when a statement cites it. It holds no theorem and defines no new structure. The forms and the cone are [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html); the sector decomposition is [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html).

## The Convention

**The hypothesis is never silent.** The general theory assumes only that $(A,\sigma)$ is an algebra with an involution over a field of characteristic not two, with a non-degenerate quadratic form $N$ and a positive definite quadratic form $H$ where the forms are used. Each additional hypothesis below carries a label; a statement that uses it names the label, in the statement or immediately before it. A statement with no label uses none of the six. A hypothesis not cited in a category is not in force there.

## The Six Hypotheses

**Definition.** Let $(A,\sigma)$ be an algebra with an involution over a field $k$ of characteristic not two, with a quadratic form $N$ and a positive definite quadratic form $H$. The standing hypotheses are:

- **(H-iso)** $\sigma$ is an isometry of $H$: $H(\sigma x,\sigma y)=H(x,y)$.
- **(N-iso)** $\sigma$ is an isometry of $N$: $N(\sigma x)=N(x)$ when $N$ is real-valued; in a complex-valued instance the matching condition is $N(\sigma x)=\overline{N(x)}$.
- **(N-mult)** $N$ is multiplicative: $N(xy)=N(x)N(y)$.
- **(H-compat)** $H(xy,z)=H(y,\sigma(x)z)$ for all $x,y,z\in A$.
- **(trace)** $\tau:A\to\mathbb R$ is a cyclic linear functional, $\tau(xy)=\tau(yx)$; a normalisation such as $\tau(1)=1$ is imposed only where a statement uses it. In a complex-valued instance $\tau$ is read through its real and imaginary parts. The companion form is $P(x,y)=\tau(xy)$.
- **(fs)** $J_0\in\operatorname{End}(A)$ is a fundamental symmetry for $H$: $J_0^{2}=\mathrm{id}$ and $H(J_0x,y)=H(x,J_0y)$. The companion form is $\mathrm{Kr}_{J_0}(x,y)=H(J_0x,y)$.

## What Uses Each Hypothesis

| hypothesis | used for |
| --- | --- |
| (H-iso) | orthogonality of the sectors for $b_H$; the diagonal form of $H$ in a sector basis; the invariance of $H$ under the involution |
| (N-iso) | orthogonality of the sectors for $b_N$ when $N$ is real-valued; non-degeneracy of $N^{\pm}$; the inertia identities $p_++p_-=\operatorname{inertia}(N)$ |
| (N-mult) | the norm identity $N(x^{2})=N(x)^{2}$; the unit-norm congruence group $G_N=\{g:|N(g)|=1\}$; the radius in the strata |
| (H-compat) | the identification of the adjoint with the Hermitian adjoint of multiplication; the calculus of the form with the product |
| (trace) | the companion $P$; the invariant identity $\tau(ux\sigma(u))=\tau(x)$; the linear coefficient of the reduced polynomial |
| (fs) | the companion $\mathrm{Kr}$; the positive cone and its pointedness in the finite-dimensional semisimple case; the spectral resolution and the states |

No implication among the six is used as a theorem of the general theory: a statement that needs two hypotheses names both, as the orthogonality article names (H-iso) and (N-iso). Whether a hypothesis holds is checked instance by instance in the articles that name it; the general limits are [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html).

## Where the Table Is Cited

- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html) — the lead of the category, which points here for the table.
- [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html) — the comparison of the two sectors, which points here for the table.
- [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html) — (trace), (fs), (N-mult) in the forms and the cone.
- [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html) — (H-iso) and (N-iso).
- [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html) — (N-iso) in the inertia identities.
- [The Invariant Identity and the Two Sectors](the-invariant-identity-and-the-two-sectors.html) — (trace) in the identity.

## Delegation and Boundaries

- The forms themselves and the cone are [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html).
- The sector definitions and the orthogonality are [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html), [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html) and [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html).
- The positive cone of a general involutive algebra is [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html).
- No state, channel, entropy, probability or physics is defined here.

## Summary

The six standing hypotheses are (H-iso), (N-iso), (N-mult), (H-compat), (trace) and (fs). Each is a labelled condition on the algebra with involution and its two forms; the general theory uses a hypothesis only when a statement names it, and a statement with no label uses none of them. The table is stated once, here, and is cited by the leads and articles that use it.

## Summary of Notation

| label | condition |
| --- | --- |
| (H-iso) | $\sigma$ is an isometry of $H$ |
| (N-iso) | $\sigma$ is an isometry of $N$ |
| (N-mult) | $N(xy)=N(x)N(y)$ |
| (H-compat) | $H(xy,z)=H(y,\sigma(x)z)$ |
| (trace) | $\tau(xy)=\tau(yx)$, companion $P(x,y)=\tau(xy)$ |
| (fs) | $J_0^{2}=\mathrm{id}$, $H(J_0x,y)=H(x,J_0y)$, companion $\mathrm{Kr}(x,y)=H(J_0x,y)$ |

## Further Reading

- [The Forms, the Trace and the Positive Cone](the-forms-the-trace-and-the-positive-cone.html). The forms and the cone that the hypotheses constrain.
- [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html). The comparison that uses the hypotheses.
- [The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html). (H-iso) and (N-iso).
- [The Invariant Identity and the Two Sectors](the-invariant-identity-and-the-two-sectors.html). (trace).
- [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html). What a hypothesis replaces in infinite dimension.
- [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). The lead of the category.
