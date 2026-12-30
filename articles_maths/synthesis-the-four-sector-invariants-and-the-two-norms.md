# __The Four Sector Invariants and the Two Norms on Biquaternions__

## Introduction

The biquaternion algebra attaches to an element two spectral functions and carries two norms. The first pair, twice the scalar part and the quaternionic norm, are the two coefficients of the characteristic quadratic and the two functions fixed by a $*$-unitary similarity; read on the two sectors they give four functions. The second pair, the quaternionic norm and the Hermitian norm, are two quadratic forms of different field and signature: the first is multiplicative, complex and indefinite, and vanishes on the zero-divisor cone; the second is real, positive definite, and carries the distance and the topology. This article states the four functions, compares the two norms, records which norm is used where, and collects the identities that express the Hermitian and Krein forms through the plain and quaternionic forms and the two sector projections. No physical interpretation is part of this series.

## Source Table

| mathematical content | source article |
| --- | --- |
| the characteristic quadratic, the roots and the one identity | [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html) |
| the four forms, their Gram matrices, inertias and N-null sets | [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the four algebraic norms and their table | [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html) |
| the forms and norms of the two sectors | [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html) |
| the Euclidean norm and the topology | [The Euclidean Topology of the Biquaternion Algebra](the-euclidean-topology-of-the-biquaternion-algebra.html) |
| the two groups and the preservation table | [Similarity and Congruence on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html) |

## The Four Functions

For $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, the characteristic quadratic is
$$
p_Q(\eta)=\eta^{2}-2Q_t\eta+N(\tilde Q),
$$
with roots $\eta_{\pm}=Q_t\pm iB$. The two symmetric functions of the spectrum are therefore
$$
2\,\mathrm{Sc}\,\tilde Q=\eta_{+}+\eta_{-},\qquad N(\tilde Q)=\eta_{+}\eta_{-}=\langle\tilde Q\rangle_\natural .
$$
For $\tilde U\tilde U^{*}=e_t$ the similarity $\mathrm{Ad}_{\tilde U}(\tilde Q)=\tilde U\tilde Q\tilde U^{*}$ preserves the star, the sectors and both functions:
$$
2\,\mathrm{Sc}\bigl(\tilde U\tilde Q\tilde U^{*}\bigr)=2\,\mathrm{Sc}\,\tilde Q,\qquad
N\bigl(\tilde U\tilde Q\tilde U^{*}\bigr)=N(\tilde Q).
$$
Read on the two sectors the two functions give four:

| sector | element | $2\,\mathrm{Sc}\,\tilde Q$ | $N(\tilde Q)$ |
| --- | --- | --- | --- |
| $\mathbb{B}_\Psi$ | $q_te_t+i\vec q'$, $q_t\in\mathbb R$, $\vec q'\in\mathbb R^{3}$ | $2q_t$ | $q_t^{2}-\lvert\vec q'\rvert^{2}$ |
| $\mathbb{B}_\Phi$ | $iq'_te_t+\vec q$, $q'_t\in\mathbb R$, $\vec q\in\mathbb R^{3}$ | $2iq'_t$ | $-{q'_t}^{2}+\lvert\vec q\rvert^{2}$ |

The word *four* counts two functions on two sectors. The four are the degree-two case of the general count: the characteristic polynomial of a degree-$d$ element has $d$ coefficients, and a similarity preserves all of them. The two readings are also of two kinds: $2\,\mathrm{Sc}$ is linear in the element, additive for a sum, and reads the sum of the roots; $N$ is quadratic, multiplicative for a product, and reads the product of the roots. The centre is $\mathbb C$ and ${}^{*}$ acts on it by conjugation, so the trace reading is real on $\mathbb{B}_\Psi$ and purely imaginary on $\mathbb{B}_\Phi$, and it survives on both sectors.

## The Two Norms

The algebra carries two norms, and they measure different things:

| norm | definition | value | field | inertia on $\mathbb B$ | inertia on $\mathbb{B}_\Psi$ | inertia on $\mathbb{B}_\Phi$ | role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| quaternionic norm $N=\langle\cdot\rangle_\natural$ | $\mathrm{Sc}(\tilde Q^\natural\tilde Q)$ | $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ | $\mathbb C$ | $(4,4)$ | $(1,3)$ | $(3,1)$ | multiplicative; the invariant of the spectrum; the N-null set is the zero-divisor cone |
| Hermitian norm $H=\langle\cdot\rangle_*$ | $\mathrm{Sc}(\tilde Q\tilde Q^{*})$ | $\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}$ | $\mathbb R$ | $(8,0)$ | $(4,0)$ | $(4,0)$ | positive definite; distance, topology, Cauchy–Schwarz |

The two are not functions of one another. The quaternionic norm is complex on $\mathbb B$ and its realification has inertia $(4,4)$; the Hermitian norm is real and positive definite, its realification being $(8,0)$. On the trace-one elements $\tilde Q=\tfrac12(e_t+i\vec s)$ of $\mathbb{B}_\Psi$, with $\vec s\in\mathbb R^{3}$, the separation is one line:
$$
\langle\tilde Q\rangle_\natural=\tfrac14\bigl(1-\lvert\vec s\rvert^{2}\bigr),\qquad
\langle\tilde Q\rangle_*=\tfrac14\bigl(1+\lvert\vec s\rvert^{2}\bigr),\qquad
\langle\tilde Q\rangle_\natural+\langle\tilde Q\rangle_*=\tfrac12 .
$$
The quaternionic norm falls with $\lvert\vec s\rvert$ and vanishes at $\lvert\vec s\rvert=1$; the Hermitian norm grows with $\lvert\vec s\rvert$ and does not vanish. On $\mathbb B_\Phi$ the same two functions are $\langle\tilde Q\rangle_\natural=-{q'_t}^{2}+\lvert\vec q\rvert^{2}$ and $\langle\tilde Q\rangle_*={q'_t}^{2}+\lvert\vec q\rvert^{2}$.

**The four sector invariants use the quaternionic norm.** The invariant identity fixes $2\,\mathrm{Sc}$ and $N$ and does not use $H$. The Hermitian norm carries a different role, stated next.

## The Four Forms and the Positive Distance

The invariant identity needs $N$ and the trace; a distance needs a positive definite form. The four forms separate the two questions:

| form | diagonal | field | realified inertia | null set |
| --- | --- | --- | --- | --- |
| plain form $P=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | $Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}$ | $\mathbb C$ | $(4,4)$ | the complex cone |
| quaternionic form $N=\mathrm{Sc}(\tilde Q_1^\natural\tilde Q_2)$ | $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ | $\mathbb C$ | $(4,4)$ | the zero-divisor cone |
| Hermitian form $H=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | $\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}$ | $\mathbb R$ | $(8,0)$ | $\{0\}$ |
| Krein form $\mathrm{Kr}=\mathrm{Sc}(\tilde Q_1^\natural\tilde Q_2^{*})$ | $\lvert Q_t\rvert^{2}-\lvert Q_x\rvert^{2}-\lvert Q_y\rvert^{2}-\lvert Q_z\rvert^{2}$ | $\mathbb R$ | $(2,6)$ | the Krein cone |

**The positive distance.** $P$ and $N$ are complex-valued and their real parts have inertia $(4,4)$; each has a non-trivial N-null set. Among the four forms $H$ is the only positive definite one. Hence the squared Euclidean norm of the algebra is the Hermitian norm,
$$
\lVert\tilde Q\rVert^{2}=H(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q^{*})=P(\tilde Q,\tilde Q^{*})=\sum_{\mu}\lvert Q_\mu\rvert^{2},
$$
and the Euclidean distance is $d(\tilde Q_1,\tilde Q_2)^{2}=H(\tilde Q_1-\tilde Q_2)$. No positive distance on $\mathbb B$ is built from $P$ and $N$ alone: the only two-product way of writing it is the star-twisted plain form at equal arguments, $P(\tilde Q,\tilde Q^{*})$, which is the same function $H$.

**Where the Hermitian form enters.** The topology and the analysis use $H$ in three roles, and in none of them as a multiplication:

| role | expression | where |
| --- | --- | --- |
| the square of the Euclidean norm | $\lVert\tilde Q\rVert^{2}=H(\tilde Q)=P(\tilde Q,\tilde Q^{*})$ | the topology and every analysis article through $\lVert\cdot\rVert$ |
| the Euclidean inner product | $(\tilde Q_1,\tilde Q_2)_{\mathbb R}=\operatorname{Re}H(\tilde Q_1,\tilde Q_2)$ | [The Euclidean Topology of the Biquaternion Algebra](the-euclidean-topology-of-the-biquaternion-algebra.html) |
| the positive definite two-argument pairing | $H(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | the Parseval identity, the Bochner theorem, the $*$-unitary group |

The sesquilinear product $\tilde Q_1\tilde Q_2^{*}$ itself is also used, not only its scalar part: in the positive cone $\{\tilde Q\tilde Q^{*}\}$ and in the polar decomposition $\tilde Q_2=(\tilde Q_1^{*}\tilde Q_1)^{1/2}$. The algebra's multiplication is never $H$. The zero-divisor cone is the set $\{N=0\}$ and is an $N$-object; its link is computed on the Euclidean sphere $S^{7}_{E}$ and is an $H$-object. The normed-algebra inequality $\lVert\tilde Q_1\tilde Q_2\rVert\le\sqrt2\,\lVert\tilde Q_1\rVert\lVert\tilde Q_2\rVert$ is proved through the Hermitian (Frobenius) norm of the matrix image, another Hermitian identity.

## The Hermitian Form as the Metric Together with the Central $i$

Let $g(\tilde Q_1,\tilde Q_2)=\operatorname{Re}H(\tilde Q_1,\tilde Q_2)$. On the eight real coordinates $Q_\mu=q_\mu+iq'_\mu$,
$$
g(\tilde Q_1,\tilde Q_2)=\sum_{\mu}\bigl(q_{1\mu}q_{2\mu}+q'_{1\mu}q'_{2\mu}\bigr),
$$
the Euclidean inner product of $\mathbb B\cong\mathbb R^{8}$; its diagonal is the squared Euclidean norm, $g(\tilde Q,\tilde Q)=\lVert\tilde Q\rVert^{2}=H(\tilde Q)$. Let $J=L_{ie_t}$ be multiplication by the central $i$, an orthogonal complex structure ($J^{2}=-\mathrm{id}$). Then
$$
H(\tilde Q_1,\tilde Q_2)=g(\tilde Q_1,\tilde Q_2)+i\,g(\tilde Q_1,J\tilde Q_2),
$$
checked on the coefficient basis and on $100$ random pairs to machine precision. So $H$ is the Hermitian metric of the Hermitian space $(\mathbb B,J,g)$: the Euclidean metric together with the central $i$, a derived object and not a fifth primitive. Moreover the star is the adjoint of the left multiplication for the real metric $g$ alone,
$$
g(\tilde Q_1\tilde Q_2,\tilde Q_3)=g(\tilde Q_2,\tilde Q_1^{*}\tilde Q_3),
$$
the complex form of the compatibility identity $H(\tilde Q_1\tilde Q_2,\tilde Q_3)=H(\tilde Q_2,\tilde Q_1^{*}\tilde Q_3)$.

## The Sector Split of the Forms

The two companions are the star-shifted copies of the two bilinear forms:
$$
H(\tilde Q_1,\tilde Q_2)=P(\tilde Q_1,\tilde Q_2^{*}),\qquad
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=N(\tilde Q_1,\tilde Q_2^{*})=P(\tilde Q_1^\natural,\tilde Q_2^{*}).
$$
With the sector projections
$$
\tilde Q_\Psi=\tfrac12\bigl(\tilde Q+\tilde Q^{*}\bigr),\qquad
\tilde Q_\Phi=\tfrac12\bigl(\tilde Q-\tilde Q^{*}\bigr),
$$
which use only the star, the diagonals split as
$$
H(\tilde Q)=P(\tilde Q_\Psi)-P(\tilde Q_\Phi),\qquad
\mathrm{Kr}(\tilde Q)=N(\tilde Q_\Psi)-N(\tilde Q_\Phi),
$$
and the two-argument forms as
$$
g(\tilde Q_1,\tilde Q_2)=P(\tilde Q_{1\Psi},\tilde Q_{2\Psi})-P(\tilde Q_{1\Phi},\tilde Q_{2\Phi}),
$$
$$
H(\tilde Q_1,\tilde Q_2)=P(\tilde Q_{1\Psi},\tilde Q_{2\Psi})-P(\tilde Q_{1\Phi},\tilde Q_{2\Phi})+i\,g(\tilde Q_1,i\tilde Q_2).
$$
All four identities were checked on $100$ random pairs to machine precision. The central $i$ exchanges the sectors and negates both bilinear forms:
$$
P(i\tilde Q)=-P(\tilde Q),\qquad N(i\tilde Q)=-N(\tilde Q).
$$
On the two sectors the four forms are real, and their inertias are

| | $P$ | $H$ | $N$ | $\mathrm{Kr}$ |
| --- | --- | --- | --- | --- |
| $\mathbb{B}_\Psi$ | $(4,0)$ | $(4,0)$ | $(1,3)$ | $(1,3)$ |
| $\mathbb{B}_\Phi$ | $(0,4)$ | $(4,0)$ | $(3,1)$ | $(3,1)$ |

Thus $P=H$ and $\mathrm{Kr}=N$ on $\mathbb B_\Psi$, while $P=-H$ and $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$; $P$ is positive definite on $\mathbb B_\Psi$ and negative definite on $\mathbb B_\Phi$, and $-P$ is the Euclidean form on $\mathbb B_\Phi$.

## The Two Groups

The $*$-unitary group $U_\sigma=\{\tilde U:\tilde U\tilde U^{*}=e_t\}$ fixes both $2\,\mathrm{Sc}$ and $N$; the unit-norm congruence group $G_N=\{g:|N(g)|=1\}$ fixes $N$ and not $2\,\mathrm{Sc}$ in general. The trace reading is therefore fixed by the smaller group and the norm reading by the larger. The preservation table is in [Similarity and Congruence on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html); the general statement is [The Four Sector Invariants and the Two Norms](the-four-sector-invariants-and-the-two-norms.html).

## Summary

The biquaternion algebra has two spectral functions, $2\,\mathrm{Sc}$ and $N$, fixed by the $*$-unitary similarity and read on the two sectors as four functions: $2q_t$ and $q_t^{2}-\lvert\vec q'\rvert^{2}$ on $\mathbb B_\Psi$, $2iq'_t$ and $-{q'_t}^{2}+\lvert\vec q\rvert^{2}$ on $\mathbb B_\Phi$. Beside them the algebra carries two norms: the quaternionic norm $N$, complex, multiplicative, of realified inertia $(4,4)$, with the zero-divisor cone as N-null set, and the Hermitian norm $H$, real, positive definite, of inertia $(8,0)$. The four invariants use the quaternionic norm; the distance and the topology use the Hermitian norm. $H$ is the Hermitian metric $g+i\,g(\cdot,i\,\cdot)$ of the Euclidean metric $g$ together with the central $i$; it equals $P(\cdot,{}^{*}\cdot)$, and $\mathrm{Kr}=N(\cdot,{}^{*}\cdot)$; on the sectors $P=H$ and $\mathrm{Kr}=N$ on $\mathbb B_\Psi$, $P=-H$ and $\mathrm{Kr}=-N$ on $\mathbb B_\Phi$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $2\,\mathrm{Sc}$ | twice the scalar part; the sum of the two roots |
| $N=\langle\cdot\rangle_\natural$ | quaternionic norm; the product of the two roots |
| $H=\langle\cdot\rangle_*$ | Hermitian norm; the positive definite norm |
| $P$, $\mathrm{Kr}$ | plain and Krein forms |
| $g=\operatorname{Re}H$ | the Euclidean metric of $\mathbb B\cong\mathbb R^{8}$ |
| $J=L_{ie_t}$ | multiplication by the central $i$; an orthogonal complex structure |
| $\tilde Q_\Psi,\tilde Q_\Phi$ | the sector projections $\tfrac12(\tilde Q\pm\tilde Q^{*})$ |
| $\tilde Q^{*}=\bar{\tilde Q}^{\natural}$ | the Hermitian conjugation |
| $U_\sigma=\{\tilde U:\tilde U\tilde U^{*}=e_t\}$ | the $*$-unitary group |
| $G_N=\{g:|N(g)|=1\}$ | the unit-norm congruence group |

## Further Reading

- [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html). The characteristic quadratic and the four sector readings.
- [The Forms and Norms of the Two Sectors Compared](synthesis-the-forms-and-norms-of-the-two-sectors.html). The restrictions of the four forms to the two sectors.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The four forms, their inertias and N-null sets.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The four norms in one table.
- [The Euclidean Topology of the Biquaternion Algebra](the-euclidean-topology-of-the-biquaternion-algebra.html). The Euclidean norm and the metric.
- [Similarity and Congruence on the Two Sectors](synthesis-similarity-and-congruence-on-the-two-sectors.html). The two groups and their preservation table.
- [The Four Sector Invariants and the Two Norms](the-four-sector-invariants-and-the-two-norms.html). The general statement.
- [The Forms and Norms of the Two Sectors of the Reduced Biquaternion Algebra](the-forms-and-norms-of-the-two-sectors-of-the-reduced-biquaternion-algebra.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
