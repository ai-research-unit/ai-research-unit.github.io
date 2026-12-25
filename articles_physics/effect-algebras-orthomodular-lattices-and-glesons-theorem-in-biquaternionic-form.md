# __Effect Algebras, Orthomodular Lattices and Gleason's Theorem in Biquaternionic Form__

----> <a href="../articles_physics_simplified/effect-algebras-orthomodular-lattices-and-glesons-theorem-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The measurement structure of the framework is an effect algebra: the effects of $\mathbb{B}_{\Psi}$ are the elements between $0$ and $e_t$, and the sharp effects are the projections. The projection lattice is orthomodular. The question this article answers is what Gleason's theorem says on that lattice: for dimension $d\ge3$ every finitely additive probability on the projections is the Born weight of a state; in dimension $d=2$ the theorem fails, and in the two-qubit algebra $M_4(\mathbb{C})$ the Peres–Mermin magic square turns the failure of a value assignment into the Kochen–Specker obstruction.

**Statement.** Let $\mathcal E(\mathbb{B}_{\Psi})$ be the effect algebra of the Hermitian sector: elements $\tilde E$ with $0\le\tilde E\le e_t$, partial sum $\tilde E\oplus\tilde F=\tilde E+\tilde F$ defined when $\tilde E+\tilde F\le e_t$, complement $e_t-\tilde E$. The projections $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ form an orthomodular lattice. Gleason: if $d=\dim_{\mathbb{C}}\ge3$, every probability measure $\mu$ on the projections with $\mu(e_t)=1$ and $\mu(\sum_i \tilde Q_{\mathrm{id},i})=\sum_i\mu(\tilde Q_{\mathrm{id},i})$ for orthogonal families is $\mu(\tilde Q_{\mathrm{id}})=2\,\mathrm{Sc}(\tilde\rho_{\Psi}\tilde Q_{\mathrm{id}})$ for a unique state $\tilde\rho_{\Psi}$. The $d=2$ case has finitely additive probability measures not of this form.

**Status.** Standard finite-dimensional functional analysis and quantum foundations, transcribed. The framework's own content is the identification of the effect algebra with the Hermitian sector and the reading of the scalar part as the probability weight.

## The Effect Algebra of $\mathbb{B}_{\Psi}$

**Effects.** An effect is a Hermitian $\tilde E$ with $0\le\tilde E\le e_t$ in the cone order. Positivity and $e_t-\tilde E\ge0$ are the two biquaternion-norm inequalities $\langle\tilde E\rangle_{\natural}\ge0$ and $\langle e_t-\tilde E\rangle_{\natural}\ge0$ on the slice. An effect's probability in a state is $2\,\mathrm{Sc}(\tilde\rho_{\Psi}\tilde E)$; the map $\tilde E\mapsto p$ is additive on orthogonal families and is bounded by $1$.

**Sharp effects.** An effect is sharp iff it is an idempotent, $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$. Its spectrum is $\{0,1\}$; it is a projection. In the qubit these are the rank-one idempotents $\tfrac12(e_t\pm i\vec u\cdot\vec e)$ and $0,e_t$, labelled by the Bloch sphere.

**The lattice.** The projections with the order $\tilde Q_{\mathrm{id}}\le\tilde Q_{\mathrm{id}}'$ iff $\tilde Q_{\mathrm{id}}'-\tilde Q_{\mathrm{id}}$ is positive form an orthomodular lattice: meet and join exist, the complement $\tilde Q_{\mathrm{id}}^\perp=e_t-\tilde Q_{\mathrm{id}}$ is an orthocomplementation, and $\tilde Q_{\mathrm{id}}\le\tilde Q_{\mathrm{id}}'$ implies $\tilde Q_{\mathrm{id}}'=\tilde Q_{\mathrm{id}}+(\tilde Q_{\mathrm{id}}'\wedge\tilde Q_{\mathrm{id}}^\perp)$. In $d=2$ the lattice consists of $0$, $e_t$ and the rank-one projections parametrised by the Bloch sphere; it is orthomodular (and modular, being finite-dimensional).

**States as weights.** A state is an additive probability on the effect algebra with value $1$ at $e_t$; the scalar-part pairing gives one for every state, and Gleason says that for $d\ge3$ these are all.

## Gleason's Theorem and the $d=2$ Exception

**$d\ge3$.** A finitely additive probability on the projection lattice of $\mathbb{C}^d$ is of the form $\operatorname{tr}(\rho P)$ with a unique density matrix $\rho$. In the biquaternion framework the first nontrivial case is the two-factor algebra $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, where $d=4\ge3$: every additive weight on its projections is the Born weight of a unique two-qubit state.

**$d=2$.** The projection lattice of $\mathbb{C}^2$ is the lattice of the Bloch sphere and the two trivial projections. The Gleason theorem fails because the constraints on the rank-one projections are too weak: the rank-one projections are parameterised by the sphere, and finitely additive weights exist that are not of Born form. The failure is the $d=2$ exception, not a defect of the framework: the biquaternion algebra itself is the qubit, and the exception is the statement that the qubit's sharp measurements do not determine the state without further structure.

**Why the two-factor algebra escapes.** $M_4(\mathbb{C})$ has enough rank-one projections to constrain the weights; the magic square below is the finite witness of the constraint's strength.

## The Magic Square and the Two Obstructions

The Peres–Mermin magic square is a $3\times3$ array of two-qubit observables: each row and each column consists of commuting operators, the product of the three in each row is $+e_t$ and in each column is $-e_t$. A noncontextual value assignment would assign $\pm1$ to each entry and multiply to the two different signs; no assignment exists.

**What is distinct.** Gleason's theorem is about the *additivity of the state* on the projection lattice; the Kochen–Specker obstruction is about the *impossibility of a value assignment* to the projections independent of context. The first says every additive weight is Born; the second says there is no dispersion-free state. In the biquaternion framework the first is the statement about the effect algebra; the second is the contextuality article's subject. This article owns the effect-algebra and Gleason statement and uses the magic square as the finite witness; the proof of the contextuality statement and the Bell inequalities are in the separate article.

## Status Ledger

| Statement | Status |
|---|---|
| Effect algebra structure of $\mathbb{B}_{\Psi}$ | standard, transcribed |
| Projection lattice is orthomodular; $d=2$ exception | standard |
| Gleason for $d\ge3$, uniqueness of the state | standard theorem |
| $d=2$ failure; finitely additive weights not of Born form | standard |
| Magic square on $M_4(\mathbb{C})$; no value assignment | standard (KS) |
| Framework reading of the scalar part as weight | identification |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde E$ effect | Hermitian, $0\le\tilde E\le e_t$ |
| $\tilde Q_{\mathrm{id}}$ projection | Hermitian idempotent, $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ |
| $\tilde E\oplus\tilde F$ | partial sum, defined when $\tilde E+\tilde F\le e_t$ |
| $\mu(\tilde Q_{\mathrm{id}})$ | additive probability weight |
| $\tilde\rho_{\Psi}$ | state, $\mu(\tilde Q_{\mathrm{id}})=2\,\mathrm{Sc}(\tilde\rho_{\Psi}\tilde Q_{\mathrm{id}})$ |

## Further Reading

- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](../articles_maths/biquaternion-measurements-povms-effects-and-the-positive-cone.html), the proof primary.
- [Effect Algebras and Orthomodular Lattices](../articles_maths/effect-algebras-and-orthomodular-lattices.html), the general mathematics primary.
- [POVMs and the Positive Cone in Biquaternionic Form](povms-and-the-positive-cone-in-biquaternionic-form.html), the measurement formalism this article refines.
- [Contextuality and the Kochen–Specker Theorem in Biquaternionic Form](contextuality-and-the-kochen-specker-theorem-in-biquaternionic-form.html), the value-assignment obstruction.
