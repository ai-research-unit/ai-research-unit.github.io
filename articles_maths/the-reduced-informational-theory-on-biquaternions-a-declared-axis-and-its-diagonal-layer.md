# __The Reduced Informational Theory on Biquaternions: A Declared Axis and Its Diagonal Layer__

## Introduction

One direction, declared once inside the biquaternion algebra, cuts a commutative layer out of the algebra: the complex span of the identity and the declared axis. That layer is a copy of the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}$, and it carries the whole of the reduced informational structure: two idempotents, two weights, one segment of states, one projection, one small normaliser. This section develops that layer as an informational theory on its own terms.

**Question.** What is the algebra of one declared axis inside $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, what states does it carry, what does the projection onto it delete, which unitaries keep it, what does it supply for several axes, and where does the reduced layer stop?

**Answer, in one chain.** An axis $\vec u_{\mathrm r}$ buys an involution $i\vec u_{\mathrm r}$ and a pair of idempotents; the pair buys a Peirce decomposition of $\mathbb{B}$ and a centraliser isomorphic to $\mathbb{C}\oplus\mathbb{C}$; the pair buys, in order, a Born weight for every state of $\mathbb{B}_\Psi$, a projection that deletes the coherence, a normaliser that keeps the axis, and a product algebra $\mathbb{C}^{2^n}$ for $n$ axes. Each link is a theorem proved inside this section.

**The three readings of the same layer.** The same pair of idempotents plays three roles, and the section keeps them apart.

| reading | the object | the article |
|---|---|---|
| structural | the Peirce decomposition of $\mathbb{B}$ at an axis, its four corners and its two minimal left ideals | [One Declared Axis: The Involution, the Projectors and the Peirce Corners](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html) |
| algebraic | the commutative subalgebra $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u_{\mathrm r})\cong\mathbb{B}_{\mathrm{red}}$ | [The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html) |
| informational | the state segment, the Born weight, the projection, the normaliser | articles 6 to 8 below |

**Scope and self-containment.** The section is closed under its own definitions. Every object a proof uses — the algebra, the star, the trace, the state condition, the four corners, the nilpotents, the centralisers, the channel form, the normaliser, the tensor product — is defined and proved here, and no entry depends on an article outside the section for its hypotheses. The outside corpus is reachable in each article's *Further Reading* for origin, for the longer treatment and for the comparison with the general theory; it is not a dependency.

Nothing here is a physical model. No interpretation, no measurement postulate, no dynamics and no field equation is assumed. The reduced layer is an algebra with an involution, a trace and a cone; a sentence about records or about apparatus belongs to the physics and to the internal notes, not here.

**Naming.** The axis is a **declared axis** $\vec u_{\mathrm r}$: a real unit pure element of $\mathbb{B}$, fixed once for a reading; the algebra selects none. The commutative layer it generates is the **declared context** $\mathbb{A}_{\vec u_{\mathrm r}}$. In the reduced biquaternion algebra the same glyph $\vec u_{\mathrm r}$ names the generator, which there is part of the definition and not a choice; the difference between the two uses is the section's central observation and is stated in [The Reduced Biquaternion Algebra](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html).

**Conventions.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ over $\mathbb{C}$; $\vec e_k^{2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclically; $i$ is the central imaginary, $i^{2}=-1$; the star is ${}^{*}=\overline{{}^{\natural}}$, coefficient conjugation after quaternion conjugation; the trace is $\tau=2\,\mathrm{Sc}$. An element is $\tilde Q=Q_te_t+\vec Q$ with $Q_t\in\mathbb{C}$ and $\vec Q\in\mathbb{C}^3$, and $\tilde Q=q_te_t+q_t'i e_t+\vec q+i\vec q'$ in the four real blocks. The two idempotents of a sign pair are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, and the member with label $\varsigma\in\{+,-\}$ is $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$. The two mixed Peirce units are $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$.

## The Chain

The section consists of one chain, printed once.

$$
\vec u_{\mathrm r}
\;\longmapsto\;
i\vec u_{\mathrm r}
\;\longmapsto\;
\tilde\Pi_{\mathrm{id},++},\ \tilde\Pi_{\mathrm{id},--}
\;\longmapsto\;
\begin{cases}
\mathbb{A}_{\vec u_{\mathrm r}}\cong\mathbb{C}\oplus\mathbb{C}\cong\mathbb{B}_{\mathrm{red}},\\
A_{\varsigma\varsigma'}=\mathbb{C}\cdot(\text{one unit}),\\
p_\pm=\tau(\tilde\Pi_{\mathrm{id},\pm\pm}\tilde\rho)\in[0,1],\\
\Xi_{\vec u_{\mathrm r}}(\tilde\rho)=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--},\\
N(\mathbb{A}_{\vec u_{\mathrm r}})=\{\text{phases}\}\rtimes\{e_t,\text{exchange}\}.
\end{cases}
$$

Three statements about the chain govern every entry and are the section's reason for existing.

**The axis is the only choice.** Everything left of the arrows is a function of $\vec u_{\mathrm r}$; the algebra selects no axis, the family of declared axes is the projective plane $\mathbb{RP}^{2}$, and all of them are carried to one another by unitary conjugation inside $\mathbb{B}$. A theorem about one axis is therefore a theorem about every axis, and the axis appears in the statement only through the vector $\vec u_{\mathrm r}$ and the products $\vec u_{\mathrm r}\cdot\vec s$.

**The chain has two prices, and they are different.** The axis alone buys the involution and the pair of projectors, hence the four corners, and it does not buy the named nilpotents: those need one ordered transverse pair and one orientation bit. [The Nilpotent Pair and the Orientation Bit](the-nilpotent-pair-and-the-orientation-bit.html) fixes the price and proves that it is exactly one bit.

**The reduced layer is inside $\mathbb{B}$, not beside it.** $\mathbb{A}_{\vec u_{\mathrm r}}$ is a $*$-subalgebra of $\mathbb{B}$ and the centraliser of $i\vec u_{\mathrm r}$, but there is no algebra homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$: the copy is a subalgebra, not a quotient. [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html) states this and records what changes at the boundary.

## The Order of the Twelve

The twelve entries are grouped in three parts. The order is the order of the chain: the algebra, then the axis, then the pair; the centraliser, then the states, the projection and the normaliser; then many axes, the other sector and the limits.

| # | title | the one thing it establishes |
|---|---|---|
| 1 | [The Biquaternion Algebra and Its Involution: Conventions for the Reduced Theory](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html) | the algebra, the star, the sectors, the trace, the state slice and the positive cone, with the conventions the rest of the section uses |
| 2 | [The Reduced Biquaternion Algebra: A Commutative Two-Dimensional Layer](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html) | $\mathbb{B}_{\mathrm{red}}=\mathbb{C}[\vec u_{\mathrm r}]/(\vec u_{\mathrm r}^{2}+1)\cong\mathbb{C}\oplus\mathbb{C}$; its idempotents, coordinates, norm, zero divisors and forced Peirce basis |
| 3 | [One Declared Axis: The Involution, the Projectors and the Peirce Corners](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html) | $\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$; the four corners, each a complex line; the two-sided Peirce decomposition proved |
| 4 | [The Nilpotent Pair and the Orientation Bit](the-nilpotent-pair-and-the-orientation-bit.html) | the nilpotents cost an ordered completion; the reversal exchanges the corners up to a phase; exactly one bit |
| 5 | [The Centraliser of a Hermitian Root: The Copy of the Reduced Algebra](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html) | $C(i\vec u_{\mathrm r})=\mathbb{A}_{\vec u_{\mathrm r}}\cong\mathbb{B}_{\mathrm{red}}$; the three-row centraliser table; every non-scalar Hermitian element is radial; no homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$ |
| 6 | [States and the Born Weight on a Declared Context](states-and-the-born-weight-on-a-declared-context.html) | $p_\pm=\tfrac12(1\pm\vec u_{\mathrm r}\cdot\vec s)$; the state set of the copy is the segment; the weight map forgets the transverse component |
| 7 | [The Diagonal Projection of a State: Dephasing as Conditional Expectation](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html) | $\Xi_{\vec u_{\mathrm r}}$ is a channel, idempotent, unital, of Kraus rank two; its Bloch action; the four Peirce coordinates; complementarity as non-commutation |
| 8 | [The Normaliser: The Unitaries That Keep One Axis](the-normaliser-the-unitaries-that-keep-one-axis.html) | $U\mathbb{A}_{\vec u_{\mathrm r}}U^{*}=\mathbb{A}_{R\vec u_{\mathrm r}}$; the normaliser is a torus times one exchange; stability is commutation |
| 9 | [The Boolean Algebra of $n$ Declared Axes](the-boolean-algebra-of-n-declared-axes.html) | $\mathbb{A}_{\vec u_{\mathrm r1}}\otimes\cdots\otimes\mathbb{A}_{\vec u_{\mathrm rn}}\cong\mathbb{C}^{2^n}$; the $2^n$ atoms, the product weights and the product projection |
| 10 | [One Axis in the Two Sectors: The Projectors and the Null Rays](one-axis-in-the-two-sectors-projectors-and-null-rays.html) | $i\tilde\Pi_{\mathrm{id},\pm\pm}$ in $\mathbb{B}_\Phi$: anti-Hermitian, $N$-null, and what does not transfer |
| 11 | [The Calculus of a Declared Context: What the Layer Supplies and What It Does Not](the-calculus-of-a-declared-context-what-the-layer-supplies-and-what-it-does-not.html) | the inventory of the layer with its status marks, and the list of what it does not supply |
| 12 | [Examples and Computed Tables for Declared Contexts](examples-and-computed-tables-for-declared-contexts.html) | the exact tables at the axis $\tfrac35\vec e_x+\tfrac45\vec e_z$ and at the standard axes, every entry recomputed |

## What the Section Does Not Contain

**No physics.** No interpretation, no measurement postulate, no Born rule as an axiom, no collapse, no dynamics and no field. The Born weight here is the trace of a product of a projector and a state, which is a matrix identity.

**No quotient map.** There is no algebra homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$; the reduced layer is a subalgebra and the inclusion runs the other way. A reader who wants a homomorphism will not find one, and the absence is proved, not assumed.

**No claim about a preferred axis.** The algebra is null; the axis is a datum of the reading. Every statement of the section is invariant under the rotations of the unit sphere, and each carries its axis.

**No second algebra.** The section does not develop the duo-complex carrier of the corners, the Morita context of the pair or the analysis of $\mathbb{B}_{\mathrm{red}}$. The first two are [The Duo-Complex Carrier: A Spinor Space and Its Algebra](../articles_physics/the-duo-complex-carrier-a-spinor-space-and-its-algebra.html) and [The Glue of the Two Carriers: The Morita Context of a Chosen Axis](../articles_physics/the-glue-of-the-two-carriers-the-morita-context-of-a-chosen-axis.html) in the physics subcategory [Biquaternion Universe Reduced Quantum Physics](../physics.html#biquaternion-universe-reduced-quantum-physics); the third belongs to the category [Reduced Biquaternions](../maths.html#reduced-biquaternions). All are cited, not restated.

## Summary

- A declared axis $\vec u_{\mathrm r}$ fixes an involution $i\vec u_{\mathrm r}$, a pair of idempotents, four corners, a centraliser isomorphic to $\mathbb{C}\oplus\mathbb{C}$, a Born weight, a projection and a normaliser.
- The layer $\mathbb{A}_{\vec u_{\mathrm r}}$ is a copy of $\mathbb{B}_{\mathrm{red}}$ inside $\mathbb{B}$; in $\mathbb{B}$ the axis is declared, in $\mathbb{B}_{\mathrm{red}}$ it is canonical.
- The nilpotents need one more datum, the orientation bit; every other object of the section costs the axis alone.
- The section is closed: every object used by a proof is defined inside it.
- The section is algebraic: no physical model, no interpretation and no quotient.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $\vec u_{\mathrm r}$ | a declared axis: real, unit, pure; in $\mathbb{B}_{\mathrm{red}}$ the generator |
| $i\vec u_{\mathrm r}$ | the involution the axis fixes, $(i\vec u_{\mathrm r})^{2}=e_t$ |
| $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ | the two projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$; the member with label $\varsigma$ is $\tilde\Pi_{\mathrm{id},\varsigma\varsigma}$ |
| $A_{\varsigma\varsigma'}$ | the four Peirce corners |
| $\vec\Pi_{\mathrm{nil},\pm\mp}$ | the two mixed Peirce units, nilpotents |
| $\mathbb{A}_{\vec u_{\mathrm r}}$ | the declared context $\mathbb{C}e_t\oplus\mathbb{C}(i\vec u_{\mathrm r})$ |
| $\mathbb{B}_{\mathrm{red}}$ | the reduced biquaternion algebra |
| $\tau=2\,\mathrm{Sc}$ | the trace |
| $\tilde\rho$ | a state: Hermitian, positive, $\tau(\tilde\rho)=1$ |
| $\vec s$ | the Bloch vector, $\tilde\rho=\tfrac12(e_t+i\vec s)$ |
| $p_\pm$ | the Born weights $\tau(\tilde\Pi_{\mathrm{id},\pm\pm}\tilde\rho)$ |
| $\Xi_{\vec u_{\mathrm r}}$ | the diagonal projection at the axis |
| $N(\mathbb{A}_{\vec u_{\mathrm r}})$ | the normaliser of the declared context |

## Further Reading

- [The Reduced Layer: A Chosen Peirce Family in a Finite-Dimensional C*-Algebra](the-reduced-layer-a-chosen-peirce-family-in-a-finite-dimensional-c-star-algebra.html), the finite-dimensional general form of this section: an arbitrary complete Peirce family, its diagonal subalgebra and its conditional expectation, with this $M_2(\mathbb C)$ axis family as the rank-one case.
- [Informational-Material Theory on Biquaternions: The Common Setting](informational-material-theory-on-biquaternions.html), the parent lead of the three biquaternion series this section sits beside.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html), the general biquaternion informational theory whose definitions are restated here in reduced form.
- [The Chosen Axis — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](the-chosen-axis-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), the origin of the axis chain and of the price ledger.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), the general centraliser table proved for an arbitrary element.
- [The Reduction at a Chosen Axis: An Introduction](the-reduction-at-a-chosen-axis-an-introduction.html), the algebraic root of this section: the axis, the involution, the plane and the diagonal projection proved as algebra, with no state and no weight.
- [The Peirce Basis of the Reduced Biquaternion Algebra](the-peirce-basis-of-the-reduced-biquaternion-algebra.html), the reduced Peirce basis in its own category.
- [Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](biquaternion-channels-kraus-choi-and-the-reversible-irreversible-dichotomy.html), the channel theory in which the diagonal projection is one example among others.
- [The Chosen Axis: One Direction, One Involution, One Bit](../articles_physics/the-chosen-axis-one-direction-one-involution-one-bit.html), the opening article of the physics subcategory *Biquaternion Universe Reduced Quantum Physics*.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
- [The Correspondence between the Reduced Informational Theory on Biquaternions and the Informational Theory on Reduced Biquaternions](the-correspondence-between-the-reduced-informational-theory-on-biquaternions-and-the-informational-theory-on-reduced-biquaternions.html). The object-by-object correspondence with the prior category *Reduced Biquaternions*: the layer is a copy of the reduced algebra, and the informational theory of the reduced algebra is the theory of the layer (articles P29–P52 of the reduced category).
