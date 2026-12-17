# __The Fibres Are Not the Qubits: Why a Bundle of Algebras Carries No Multi-Qubit Register__

----> <a href="../articles_physics_simplified/the-fibres-are-not-the-multi-qubit-register_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** A boundary. *The Algebra Bundle over a Curved Base* constructs $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$ and states what it does not give: no metric, no frame, no connection. There is a fourth thing it does not give, and it is the one a reader supplies without noticing: **a register**. The fibre at $x$ is $\mathbb{B}$, and $\mathbb{B}\cong\mathsf M_2(\mathbb{C})$ is the algebra of one qubit, so the sentence "a field of qubits" writes itself. It is not the bundle. It is a section of a different bundle, and the difference is a count, not a taste.

**The claim, in three parts.**

1. **The register is not the algebra.** On one fibre, the algebras are all the same and the registers are not: a register is a complete family of $d$ idempotents, and the families of one fibre form a manifold of real dimension $d^{2}-d$ — two at $d=2$, the Bloch sphere. The bundle carries the algebra; a register is a *choice* of family inside the fibre.
2. **Transport moves the choice.** The connection of *The Connection Is a Derivation* moves a register around a loop by the holonomy, and the holonomy acts on registers through Möbius transformations. A register that comes back to itself has been fixed by the holonomy; the phase it carries when it does is the geometric phase of *The Berry Phase and Geometric Phases*. The two articles are statements about the same object seen from two sides.
3. **A global register is a reduction of the structure group.** A field of registers is a section of the bundle of registers, and sections of an associated bundle $P\times_{G}(G/H)$ are exactly reductions of $P$ to $H$. So "the universe has a qubit at each point" is not a property of $\mathcal{B}$; it is the existence of a reduction of the frame bundle, and the corpus does not assert it.

**What is used and what is new.** The bundle, the connection and the geometric phase are the corpus's. The register reading of a Peirce family is *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*. New here: the count $d^{2}-d$, the coincidence at $d=2$ and its failure at $d=4$, the identification of the stabiliser of a register with a Borel subgroup, and the sentence that a global register is a field of null flags.

**The strongest objection, stated first.** This is differential geometry, not the framework, and every statement is available in any treatment of spinor bundles. True, and the article claims nothing else. Its content is negative and it is worth writing down because the corpus uses it: an article that says "the fibre is one qubit" is correct, and an article that concludes "so the bundle is many qubits" is wrong by a dimension count.

**The order.** *The Fibre and Its Registers* fixes the count. *What the Bundle Actually Carries* names the bundle of registers and its structure group. *Transport Around a Loop* derives the holonomy criterion. *The Count That Separates the Two Objects* compares registers with states. *A Field of Qubits Is a Field of Null Flags* identifies the stabiliser. *What This Changes* draws the consequence for the many-qubit programme.

## The Fibre and Its Registers

**The objects, and their dimensions.** Let $d=2^{n}$, so that one fibre is $\mathbb{B}^{\otimes n}\cong\mathsf M_d(\mathbb{C})$ when $n$ qubits sit over one point. A **register** is a complete family $\{P_1,\dots,P_d\}$ of rank-one idempotents with $\sum_k P_k=e_t$ and $P_kP_l=\delta_{kl}P_k$, as in *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*. The unitary group acts transitively on the family, and the stabiliser of one is the torus $\mathrm U(1)^{d}$ of phases, so

$$
\mathcal{R}_d \;=\; \mathrm U(d)/\mathrm U(1)^{d},
\qquad
\dim_{\mathbb R}\mathcal R_d \;=\; d^{2}-d .
$$

| $n$ | $d=2^{n}$ | $\dim_{\mathbb R}$ of the registers | $\dim_{\mathbb R}$ of the states | $\dim_{\mathbb R}$ of the algebra |
| ---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 3 | 8 |
| 2 | 4 | 12 | 15 | 32 |
| 3 | 8 | 56 | 63 | 128 |

**The reading of the table.** The registers of one qubit are a two-sphere: the Bloch sphere. This is the only case in which the register and a *pure state* have the same dimension, and it is the reason the identification "the family is the state" survives in the one-qubit literature — at $d=2$ the orthogonal complement of a line is another line, so a pure state determines its family and nothing is left over. At $d=4$ the register has twelve parameters and the pure states have six: **two different objects, and the second is a quotient of the first only after a choice of frame.**

**What the fibre therefore is.** The fibre is an algebra. An algebra is not a register, exactly as a Hilbert space is not a basis. The bundle of algebras is the object that glues the algebra; the register is the object that a basis supplies, and a bundle of bases is a frame bundle.

## What the Bundle Actually Carries

**The associated bundle of registers.** The frame bundle $P$ has structure group $\mathrm{SO}_{+}(1,3)$, which acts on $\mathbb{B}$ by $Q\mapsto\Lambda Q\Lambda^{-1}$. The same action on the register manifold goes through $\mathrm{PSL}(2,\mathbb{C})\cong\mathrm{SO}_{+}(1,3)$ and is the Möbius action on $\mathbb{CP}^{1}=\mathcal R_2$: a register is a point of the sphere, and a frame transformation moves it by a fractional linear map. So the bundle of registers over $M$ is

$$
\mathcal{R} \;=\; P\times_{\mathrm{SO}_{+}(1,3)}\mathcal R_2 ,
$$

whose fibre is a two-sphere and whose total space is five-dimensional over a four-dimensional base.

**Two bundles, one gluing.** $\mathcal{B}$ and $\mathcal{R}$ are associated to the same $P$ by the same group and differ only in the fibre: a vector space of dimension eight on one side, a two-sphere on the other. Both are legitimately "the algebra over $M$", and only the first is a vector bundle. The second is a fibre bundle with a nonlinear fibre, and that is why its sections are not fields in the vector-bundle sense.

**The count of the bundle's sections.** For a fibre bundle with fibre $G/H$ associated to a principal $G$-bundle, the sections are in bijection with the reductions of structure group to $H$. This is the only fact the article needs, and it is a theorem:

$$
\Gamma\bigl(P\times_G (G/H)\bigr) \;\longleftrightarrow\; \bigl\{\text{reductions of } P \text{ to } H\bigr\} .
$$

Applied here with $G=\mathrm{SO}_{+}(1,3)$ and $H$ the stabiliser of a register, it converts the question "is there a qubit at every point?" into "does the frame bundle reduce to $H$?", which is a question with an answer and not a convention.

## Transport Around a Loop

**What a connection does to a register.** A register is a family of idempotents; the connection differentiates elements of the algebra, and the derivative of an idempotent is not an idempotent. Transport is therefore defined by parallel transport of the *family*: the family at $\gamma(1)$ is the holonomy image of the family at $\gamma(0)$,

$$
\{P_k(1)\} \;=\; \bigl\{\,U_\gamma P_k(0) U_\gamma^{-1}\,\bigr\},
\qquad
U_\gamma=\mathcal P\exp\!\Bigl(-\oint_\gamma A\Bigr)\in\mathrm{SL}(2,\mathbb{C}) .
$$

**The criterion.** The register returns to itself after the loop iff $U_\gamma$ normalises every $P_k(0)$, that is, iff the image of $U_\gamma$ in $\mathrm{PSL}(2,\mathbb{C})$ lies in the stabiliser of the family. When it does, the family is unchanged and the individual idempotents may each acquire a phase; that phase is the geometric phase.

**The two familiar cases.** If the loop is contractible and the connection is flat, $U_\gamma$ is in the centre and every register returns. If the loop encloses a region of curvature, $U_\gamma$ is a general Möbius transformation and a generic register is *carried to a different register* — which is not a defect of the construction but the statement that a register is a choice and not a canonical object. Between the two extremes sits the abelian case computed in *The Berry Phase and Geometric Phases*: there the holonomy is a rotation about the axis the register singles out, the family returns, and the phase is the solid angle.

**What this says about "a qubit at each point".** A field of registers must be a field of *fixed points* of the holonomy along every loop, which is possible only if the connection is reducible to the stabiliser. A generic curved geometry admits no such field.

## The Count That Separates the Two Objects

**The one-qubit coincidence.** At $d=2$, $\dim\mathcal R_2=2=\dim\mathbb{CP}^{1}$, and the map "state $\mapsto$ its family" is a bijection: the second idempotent is $e_t-P_1$. So for one qubit over one point, "the register" and "the pure state" are two names for one thing, and the phrase "the fibre is a qubit" is harmless.

**The many-qubit failure.** At $d=4$ the register has twelve parameters and the pure states six, and at $d=2^{n}$ the two counts are $d(d-1)=2^{n}(2^{n}-1)$ and $2^{n+1}-2$. The ratio grows like $2^{n-1}$. So "the fibre is $n$ qubits" is a statement about the algebra and not about a register: the algebra has $n$ qubits' worth of *structure*, and a register is one of many choices of how to read it.

**Why the count matters for the corpus.** Every statement in the multi-qubit articles is a statement inside a chosen family — the index is a factor, the value is a basis vector, the spinor is a column. Each is true *after* the family is chosen, and none identifies the family with the algebra. The count makes the difference quantitative: at $d=2$ the choice costs nothing, and at $d=4$ it costs six parameters.

## A Field of Qubits Is a Field of Null Flags

**The stabiliser, named.** A register of $\mathbb{B}$ is an ordered pair of orthogonal lines in $S=\mathbb{C}^{2}$. The stabiliser of such a pair in $\mathrm{PSL}(2,\mathbb{C})$ is the group of upper-triangular matrices: it preserves the first line and the flag it spans. Upper-triangular is the **Borel subgroup**, and the Borel subgroup of $\mathrm{PSL}(2,\mathbb{C})$ is the stabiliser of a **null flag** — a null direction together with a half-plane inside its orthogonal complement.

**The translation.** By the section–reduction theorem, a global register exists iff the frame bundle reduces to the Borel, that is, iff $M$ carries a smooth field of null flags. The two objects are not analogous; they are the same object in two languages.

**What the corpus does not supply.** $\mathcal{B}$ is built from $P$ by the automorphism action; a reduction of $P$ to the Borel is extra data, and no article in the corpus produces one. So the honest sentence is: the bundle gives the algebra at every point, and a field of qubits would require a field of null flags, which is a further choice the construction neither makes nor forbids.

**What would settle it.** A reduction to the Borel is measured by a class in $H^{1}(M;\mathrm{SO}_{+}(1,3)/B)$; for a Lorentzian four-manifold the existence question is decided by the vanishing of a characteristic class of the frame bundle, and the value of that class in the corpus's geometry is not computed here. The article states the reduction and stops.

## What This Changes for the Many-Qubit Programme

**Three consequences, each a sentence.**

1. **The register reading is fibrewise.** *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners* is a statement about one algebra, and it stays true after the bundle is formed, because the product survives the gluing. What does not survive is a *choice* of family: the bundle carries no preferred one.
2. **Composition over a curved base needs sections, not just fibres.** $n$ qubits at a point are $M_{2^{n}}(\mathbb{C})$; a field of $n$ registers is $n$ sections of $\mathcal R$, and their mutual commutation is automatic only in a trivialisation, where the sections are constant. This is the geometric content of "the tensor power is canonical".
3. **The flat case is the one the corpus computes.** Every many-qubit statement in the corpus is made over a point or over a flat base, where the register can be chosen once and held fixed. That is not a limitation of the algebra; it is the condition under which a register exists.

## Limits

The article does not compute the characteristic class, does not assert that a reduction exists for any particular metric, and does not touch the one-sided fields. It also does not claim that a curved base obstructs *entanglement*: the algebra bundle is enough for states, channels and partial traces at each point, and the reduction is needed only for a *labelled* register. A reader who wants only "the algebra is there" needs nothing from this article beyond its first section.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$ | the algebra bundle over the base $M$ |
| $d=2^{n}$ | degree of the fibre algebra, $n$ qubits' worth |
| $\mathcal{R}_d=\mathrm U(d)/\mathrm U(1)^{d}$ | the registers of one fibre, real dimension $d^{2}-d$ |
| $\mathcal{R}=P\times_{\mathrm{SO}_{+}(1,3)}\mathcal R_2$ | the bundle of registers, fibre a two-sphere |
| $U_\gamma$ | the holonomy of a loop, in $\mathrm{SL}(2,\mathbb{C})$ |
| $B$ | the Borel subgroup, the stabiliser of a register |
| null flag | a null direction with a half-plane in its orthogonal complement |

## Further Reading

- [The Algebra Bundle over a Curved Base](the-algebra-bundle-over-a-curved-base.html). The construction this article bounds.
- [The Connection Is a Derivation](the-connection-is-a-derivation.html). The connection whose holonomy transports a register.
- [The Berry Phase and Geometric Phases in Biquaternionic Form](the-berry-phase-and-geometric-phases-in-biquaternionic-form.html). The abelian case of the holonomy criterion.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](../articles_maths/registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The fibrewise statement, and the count of families.
- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html). Why $n$ qubits at a point are $M_{2^{n}}(\mathbb{C})$.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The many-qubit statements made over a point.
