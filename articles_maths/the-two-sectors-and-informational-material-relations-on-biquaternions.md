# __The Two Sectors and Informational-Material Relations on Biquaternions__

## Introduction

This is the lead article of the The Two Sectors and Informational-Material Relations on Biquaternions series. It is the third series under the parent **Informational-Material Theory on Biquaternions**, after the [Informational Theory on Biquaternions](biquaternion-information-theory-states-entropy-and-relative-entropy.html) and the [Material Theory on Biquaternions](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The parent lead is [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html); the common object is [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html); the exchange is in [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html). The first treats the Hermitian sector $\mathbb{B}_\Psi$, the second the anti-Hermitian sector $\mathbb{B}_\Phi$. The synthesis treats the pair $(\mathbb{B}_\Psi,\mathbb{B}_\Phi)$ inside the single biquaternion algebra $\mathbb{B}$. The general theory of the pair $(A^{+},A^{-})$ of an algebra with involution is [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html); this series is its biquaternion instance.

The synthesis does not introduce a third slice. It compares the two existing sectors: the linear exchange by the central $i$, the restrictions and signs of the four forms, the shared spectral functions, the group actions that fix them, the two null cones, and the two maps that move between the sectors, $\tilde Q_1\mapsto i\tilde Q_1$ and $\tilde Q_1\mapsto \tilde Q_1^2$.

**Boundary.** This is pure mathematics. It uses the algebra, its involutions, its products, forms and norms, its subsets and its group actions. It does not assume a physical energy, mass, time, dynamics, probability interpretation, state or entropy. When the word “conservation” occurs, it names invariance under a named group action and nothing more.

**Order of the eight.** The series has nine articles: this lead and eight comparison articles:

1. [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html)
2. [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html)
3. [The Four Sector Invariants and the Two Norms on Biquaternions](synthesis-the-four-sector-invariants-and-the-two-norms.html)
4. [Similarity, Congruence and the Orbits on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html)
5. [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html)
6. [What Transfers Between the Two Theories and What Does Not](synthesis-what-transfers-and-what-does-not.html)
7. [The Sign of the Norm on the Two Sectors](synthesis-the-sign-of-the-norm-on-the-two-sectors.html)
8. [Examples and Computed Tables for the Two Sectors](synthesis-examples-and-computed-tables.html)

## The Source Table

| mathematical content | source article |
| --- | --- |
| the two sectors and their bases | [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| the four products, their forms and their halves | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the forms and conventions | [Product and Form Conventions](product-and-form-conventions.html) |
| norms and unitary conventions | [Norm and Unitary Conventions](norm-and-unitary-conventions.html) |
| the informational series | [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) |
| the material series | [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) |

## The Two Sectors

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, central imaginary $i$, quaternion conjugation ${}^{\natural}$ and Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$. The two sectors are the fixed and anti-fixed spaces of ${}^{*}$:

$$
\mathbb{B}_\Psi=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=\tilde Q\}
 =\{q_te_t+i\vec q':q_t\in\mathbb{R},\ \vec q'\in\mathbb{R}^3\},
$$
$$
\mathbb{B}_\Phi=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\}
 =\{iq'_te_t+\vec q:q'_t\in\mathbb{R},\ \vec q\in\mathbb{R}^3\}.
$$

They are complementary real four-dimensional subspaces, $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$. The central $i$ maps one onto the other and satisfies $i^2=-\mathrm{id}$.

## The Common Data

The comparison uses only the common object of the pair: the real algebra $\mathbb{B}$, the involution ${}^{*}$, the decomposition $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$, the four forms $H,P,N,\mathrm{Kr}$ and their polarizations, the complex scalar part $\mathrm{Sc}$ and the matrix trace $2\,\mathrm{Sc}$, the positive cone $C$ of $\mathbb{B}_\Psi$, and the two maps $J$ and $\tilde Q\mapsto\tilde Q^2$. The six standing hypotheses of the common object — that the forms are non-degenerate, that $H$ is positive definite, that $N$ is multiplicative, that $H$ is compatible with the involution, that the trace is the matrix trace, and that the positive cone is the positive-semidefinite cone — hold at $\mathbb B\cong M_2(\mathbb C)$ and are verified in [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html). No argument in the series uses a seventh hypothesis.

The sectors are complementary real four-dimensional subspaces. In coordinates,
$$
\tilde Q=q_te_t+q'_t(ie_t)+\vec q+i\vec q',
\qquad \alpha=q_te_t+\vec q,\quad
\beta=q'_te_t+\vec q',
$$
the real and imaginary quaternion parts are $\alpha$ and $\beta$, and the sector decomposition is obtained by putting $\beta=0$ ($\mathbb B_\Psi$) or $\alpha=0$ ($\mathbb B_\Phi$). The exchange $J$ replaces $\tilde Q$ by $i\tilde Q$, which interchanges $\alpha$ and $\beta$ up to signs and therefore maps the sectors onto one another.

## The Two Maps Between the Sectors

Two maps move between the sectors, and they are not interchangeable:

| map | kind | formula | square | effect on $N$ | image of the material sector |
|---|---|---|---|---|---|
| linear exchange $J$ | real-linear, complex-linear, invertible | $\tilde Q\mapsto i\tilde Q$ | $-\mathrm{id}$ | $N(J\tilde Q)=-N(\tilde Q)$ | all of $\mathbb B_\Psi$ |
| squaring $S$ | quadratic, not additive | $\tilde Q\mapsto\tilde Q^2$ | not an iteration | $N(S\tilde Q)=N(\tilde Q)^2$ | negative Lorentz cone $-C$ |

The exchange is a bijection and an isometry of $H$ and $\mathrm{Kr}$; squaring is neither injective nor linear and maps the material N-null cone to $0$. The exchange is the common setting and belongs to [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html); the squaring map, its fibres, its critical set and its image are in [The N-Null Cones, the Idempotents and the Squaring Map](synthesis-the-n-null-cones-idempotents-and-the-squaring-map.html) and [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The distinction is one of the principal points of the comparison: a linear map can exchange the sectors and preserve the norm up to sign, while the natural passage from an anti-Hermitian element to a Hermitian one is the square and is non-linear.

## The Four Core Questions

After the exchange is placed in the common setting, the comparison series answers four questions:

1. **Forms.** How do $P,N,H,\mathrm{Kr}$ restrict to each sector, what are the Gram matrices, the inertias and the null sets, and which signs change?
2. **Spectrum and invariants.** What are the characteristic quadratic, its roots, the discriminant, the symmetric functions $\tau$ and $N$, and the one identity $\tilde U\tilde U^{*}=e_t$ that yields four sector invariants?
3. **Group actions.** How do $*$-unitary similarity $\mathrm{Ad}_{\tilde U}$ and unit-modulus congruence $\mathrm{Sd}_{\tilde Q}$ differ, which quadratic functions does each preserve, and what are the orbits?
4. **Cones, idempotents and squaring.** How are the two null cones related through the rank-one Hermitian idempotents, what is the image of the squaring map, and why is there a positive cone on one sector only?

The closing article classifies what transfers between the two series, and the examples article supplies explicit elements and computed tables.

## Limits

The synthesis compares algebraic structures in the biquaternion algebra. It defines no physical model, no spacetime, no energy, no mass, no dynamical law and no probability interpretation. It does not replace either of the two existing series; it cites them.

## Summary

The synthesis is the comparison series for the pair $(\mathbb{B}_\Psi,\mathbb{B}_\Phi)$ inside $\mathbb{B}$. It is placed as the third series under **Informational-Material Theory on Biquaternions** and introduces no third slice. Its core is the exchange $J=L_{ie_t}$, the restriction of the four forms, the spectral comparison, the invariant identity, the two group actions and the null-cone/squaring-map bridge.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb{B}$ | $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $\mathbb{B}_\Psi$ | Hermitian sector $\{q_te_t+i\vec q'\}$ |
| $\mathbb{B}_\Phi$ | anti-Hermitian sector $\{iq'_te_t+\vec q\}$ |
| $J$ | multiplication by the central $i$, $J(\tilde Q_1)=i\tilde Q_1$ |
| $P,N,H,\mathrm{Kr}$ | the plain, quaternionic, Hermitian and Krein forms |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$ |
| $\mathrm{Ad}_{\tilde U}$ | $\tilde Q_1\mapsto \tilde U\tilde Q_1\tilde U^{*}$ for $\tilde U\tilde U^{*}=e_t$ |
| $\mathrm{Sd}_{\tilde Q}$ | $\tilde Q_1\mapsto \tilde Q\tilde Q_1\tilde Q^{*}$ for $\lvert N(\tilde Q)\rvert=1$ |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The definitions and bases of the two sectors.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four products and their trace forms.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html). The spectrum used in the synthesis.
- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The material side of the comparison.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The informational side of the comparison.
- [The Two Sectors and Informational-Material Relations on Reduced Biquaternions](the-two-sectors-and-informational-material-relations-on-reduced-biquaternions.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
