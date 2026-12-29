# __The Declared Context Is the Reduced Biquaternion Algebra__

----> <a href="../articles_physics_simplified/the-declared-context-is-the-reduced-biquaternion-algebra_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** For a chosen axis $\vec u_{\mathrm r}$, the context is the maximal commutative subalgebra $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$. What is its type, what in it is canonical and what is chosen, and what does the word *primitive*, applied to a classical domain, mean in the biquaternion algebra?

**The answer.** Every non-scalar Hermitian element $\tilde H=h_te_t+i\vec h_\Psi$ has $B^2=\lvert\vec h_\Psi\rvert^2\neq0$, so it is radial, its minimal polynomial has two distinct roots, and its centraliser is the algebra of polynomials in it,
$$
C(\tilde H)=\mathbb{C}[\tilde H]=\operatorname{span}\{e_t,i\vec u\}=\mathbb{A}_{\vec u}\;\cong\;\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\;\cong\;\mathbb{C}\oplus\mathbb{C}.
$$
**The context is the centraliser, and its type is the reduced biquaternion algebra.** The reduced layer is canonical inside itself and chosen in $\mathbb{B}$. *Primitive* has two algebraic readings — a central bit (O2) or a canonical copy (O1) — and the context satisfies neither.

**What this article is not.** It announces no new obstruction, no new dynamics and no new number. It claims no quotient: the relation between $\mathbb{B}$ and $\mathbb{B}_{\mathrm{red}}$ is an isomorphism onto a chosen subalgebra, never a homomorphism out of $\mathbb{B}$. The dictionary for Copenhagen is [The Classical Domain Is Not Primitive](the-classical-domain-is-not-primitive-a-declared-context-dictionary-for-copenhagens-formal-skeleton.html); this article is the algebra of its context.

## 1. The Type of the Context

**Proposition.** Let $\tilde H=h_te_t+i\vec h_\Psi$ be Hermitian and non-scalar, with $\vec h_\Psi$ a nonzero real vector. Write $\vec u=\vec h_\Psi/\lvert\vec h_\Psi\rvert$. Then $C(\tilde H)=\mathbb{C}[\tilde H]=\mathbb{A}_{\vec u}$ is isomorphic to $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$.

*Proof.* The square of the vector part is $B^2=\vec h_\Psi^{2}=-\lvert\vec h_\Psi\rvert^{2}\neq0$ in the non-radial sense, so the minimal polynomial of $\tilde H$ is $(X-h_t)^2+B^2$, of degree two with distinct roots; $\tilde H$ is nonderogatory in $M_2(\mathbb{C})$, and the centraliser of a nonderogatory matrix is its polynomial algebra ([The Centraliser in the Biquaternion Algebra](../articles_maths/the-centraliser-in-the-biquaternion-algebra.html)). The map $e_t\mapsto1$, $i\vec u\mapsto i\vec u_{\mathrm r}$ carries $\mathbb{A}_{\vec u}$ to the reduced algebra, whose idempotents $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ are the images of $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u)$ ([Introduction to the Algebra of the Reduced Biquaternions](../articles_maths/introduction-to-the-algebra-of-the-reduced-biquaternions.html)). ∎

**Corollary.** The context does not depend on the length of $\vec h_\Psi$, nor on $h_t$: it depends on the axis only. A scalar Hermitian element ($\vec h_\Psi=0$) declares no axis and has $C(\tilde H)=\mathbb{B}$.

**No quotient.** $\mathbb{B}=M_2(\mathbb{C})$ is simple and four-complex-dimensional; $\mathbb{B}_{\mathrm{red}}$ is two-complex-dimensional and not simple. Any complex-algebra homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$ has kernel $0$ or $\mathbb{B}$; kernel $0$ would inject a four-dimensional algebra into a two-dimensional one. So the only homomorphism is zero: **the classical domain is a subalgebra read through an embedding, never a quotient.** There is no map that "takes the classical part of an element".

## 2. Canonical Inside and Chosen in $\mathbb{B}$

| | $\mathbb{B}_{\mathrm{red}}$ | $\mathbb{A}_{\vec u}\subset\mathbb{B}$ |
|---|---|---|
| idempotents | two, central | two, non-central in $\mathbb{B}$ |
| Peirce basis | canonical, frame group trivial | copy chosen by the axis |
| solutions of $p^2=p$ | four in the whole algebra ($0,1,\Pi_\pm$) | a continuum of rank-one idempotents in $\mathbb{B}$; the Hermitian ones form the Bloch sphere |
| freedom | none | $\vec u\in S^2$ modulo $\vec u\sim-\vec u$, i.e. an $\mathbb{RP}^2$ |

The reduced layer's Peirce basis is unique and its effective frame group is trivial; in $\mathbb{B}$ the image idempotents are non-central and the copy is not canonical. The axis-generated family is two-real-dimensional and one $*$-unitary conjugacy class; the full family of semisimple maximal commutative subalgebras is four-real-dimensional.

## 3. The Two Readings of Primitivity

A *primitive* classical domain would have to be either:

- a **central factor** of $\mathbb{B}$ — a non-trivial central idempotent, the superselection form; the central idempotents of $\mathbb{B}$ are $0$ and $e_t$ (O2);
- a **canonical maximal commutative subalgebra** — an invariant context; the family is a two-parameter orbit (O1).

The context is neither: its idempotents are non-central in $\mathbb{B}$, and its copy is chosen. **Strong primitivity is centrality in $\mathbb{B}$ (O2); weak primitivity is canonicity of the copy (O1); the context has neither.** Inside $\mathbb{B}_{\mathrm{red}}$ the bit is central; the image in $\mathbb{B}$ is a non-central idempotent and the embedding is the choice.

## 4. The Trichotomy: Radial, Defective, Scalar

The centraliser table of the biquaternion algebra has three rows ([The Centraliser in the Biquaternion Algebra](../articles_maths/the-centraliser-in-the-biquaternion-algebra.html)):

| element | centraliser | type | bit? |
|---|---|---|---|
| radial $\tilde H$ (Hermitian, non-scalar) | $\mathbb{C}\times\mathbb{C}$ | reduced biquaternion | two atoms |
| non-radial non-central $Q_te_t+\vec N$ | $\mathbb{C}[\varepsilon]/(\varepsilon^2)$ | dual numbers | no non-trivial idempotent |
| scalar $Q_te_t$ | $\mathbb{B}$ | the whole algebra | declares no axis |

**No Hermitian declaration is defective.** For a Hermitian element, $\vec h_\Psi$ is real, so $B^2=\lvert\vec h_\Psi\rvert^2\neq0$ unless the element is scalar: every non-scalar Hermitian element is radial. The defective row is reached only by a non-Hermitian element, and it carries no Boolean skeleton. The defective case is discussed in article A9; it is never an apparatus and never a measurement.

## 5. The Form and the Weight

The reduced layer carries four pairings and two involutions ([The Forms of the Algebra of the Reduced Biquaternions](../articles_maths/the-forms-of-the-algebra-of-the-reduced-biquaternions.html)). On $\mathbb{A}_{\vec u}$:

- The biquaternion star restricts, under $e_t\mapsto1$, $i\vec u\mapsto i\vec u_{\mathrm r}$, to the **reduced star** (which fixes $i\vec u_{\mathrm r}$ and conjugates the coefficients), not to the reduced bar.
- The Born pairing is
$$
2\,\mathrm{Sc}\bigl(\tilde\varpi\tilde h^{*}\bigr)=2\bigl(a\bar c+b\bar d\bigr)=2\,\langle\breve\varpi,\breve h\rangle_{\mathrm{ts}*},
$$
the **definite** reduced sesquilinear form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ ($|Q_t|^2+|Q_r|^2$), not the indefinite $\langle\cdot,\cdot\rangle_*$ ($|Q_t|^2-|Q_r|^2$). The weight is positive and must be.
- The indefinite form is not lost: $\langle\breve Q\rangle_*=|Q_t|^2-|Q_r|^2$ is the restriction of the biquaternion **Krein** norm $\mathrm{Kr}=\langle\tilde Q\rangle_{\natural*}=|Q_t|^2-|\vec Q|^2$ to $\mathbb{A}_{\vec u}$. It is not the restriction of the bilinear quaternionic norm $N=\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$, which on the plane gives $a^2-b^2$, a complex number.

**The simplex.** In the reduced Peirce coordinates $\tilde\varpi=p_+\tilde\Pi_++p_-\tilde\Pi_-$, $p_++p_-=1$, the state segment is
$$
\mathcal D_{\vec u}=\bigl\{p_+\tilde\Pi_++p_-\tilde\Pi_-:\ p_\pm\ge0,\ p_++p_-=1\bigr\},
$$
the unit slice of the reduced layer's non-negative cone ([The Non-Negative Cone and the Coordinatewise Order of the Reduced Biquaternions](../articles_maths/the-non-negative-cone-and-the-coordinatewise-order-of-the-reduced-biquaternions.html)). The Born weight is $p_+=2\,\mathrm{Sc}(\tilde\Pi_+\tilde\varpi)$, $p_-=2\,\mathrm{Sc}(\tilde\Pi_-\tilde\varpi)$.

**Notation warning.** The reduced layer is a separate layer with its own case rule: capital untilded symbols, $\breve Q$, $\Pi_{\mathrm{id},\pm}$, its own star and its own bar. A reader who moves from $\mathbb{A}_{\vec u}$ to $\mathbb{B}_{\mathrm{red}}$ must know that the tilde and the argument are dropped and that the layer's star is the restriction of the biquaternion star to the axis plane.

## 6. What This Article Does Not Claim

It does not claim that the context is primitive, central, canonical or stable (O1, O2, O21). It does not claim that $\mathbb{B}$ is a quotient of, or maps onto, the reduced algebra. It does not claim that the reduced star is the biquaternion star's opposite; the restriction of the biquaternion star is the reduced star. It does not claim that the reduced layer supplies a scale, a time, an outcome or a continuum (O18, O19, O20). It states no dynamics and no field equation.

## Summary

- For non-scalar Hermitian $\tilde H=h_te_t+i\vec h_\Psi$, $C(\tilde H)=\mathbb{C}[\tilde H]=\mathbb{A}_{\vec u}\cong\mathbb{B}_{\mathrm{red}}=\mathbb{C}\oplus\mathbb{C}$, with $\vec u=\vec h_\Psi/\lvert\vec h_\Psi\rvert$.
- The relation is an embedding, never a quotient: the only homomorphism $\mathbb{B}\to\mathbb{B}_{\mathrm{red}}$ is zero.
- Canonical inside $\mathbb{B}_{\mathrm{red}}$, chosen in $\mathbb{B}$; the axis family is an $\mathbb{RP}^2$, a proper subfamily of the four-real-dimensional semisimple family.
- Primitive has two readings — central bit (O2) or canonical copy (O1) — and the context satisfies neither.
- The trichotomy: radial $\to\mathbb{C}\times\mathbb{C}$ (the context); non-radial non-central $\to$ dual numbers (no bit); scalar $\to\mathbb{B}$ (no axis). Every non-scalar Hermitian element is radial.
- The Born weight is twice the definite reduced form $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$; the indefinite $\langle\cdot,\cdot\rangle_*$ is the restriction of the Krein norm $\mathrm{Kr}$, not of the bilinear quaternionic norm $N$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde H=h_te_t+i\vec h_\Psi$ | a Hermitian element; $\vec h_\Psi\in\mathbb{R}^3$ |
| $\vec u=\vec h_\Psi/\lvert\vec h_\Psi\rvert$ | the axis it declares |
| $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ | the context, the centraliser $C(\tilde H)$ |
| $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}\oplus\mathbb{C}$ | the reduced biquaternion algebra |
| $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ | the reduced Peirce pair |
| $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ | the definite reduced sesquilinear form; the Born weight (times two) |
| $\langle\cdot,\cdot\rangle_*$ | the indefinite reduced sesquilinear form; the Krein norm restricted |
| $\mathrm{Kr}$, $N$ | the biquaternion Krein norm $\langle\tilde Q\rangle_{\natural*}$ and quaternionic norm $\langle\tilde Q\rangle_{\natural}$ |
| $\mathcal D_{\vec u}$ | the state segment, unit slice of the non-negative cone |

## Further Reading

- [The Centraliser in the Biquaternion Algebra](../articles_maths/the-centraliser-in-the-biquaternion-algebra.html), the three-row table and the type of each row.
- [Introduction to the Algebra of the Reduced Biquaternions](../articles_maths/introduction-to-the-algebra-of-the-reduced-biquaternions.html), the definition, the two idempotents and the direct-product form.
- [The Peirce Basis of the Reduced Biquaternion Algebra](../articles_maths/the-peirce-basis-of-the-reduced-biquaternion-algebra.html) and [The Peirce Decomposition of the Reduced Biquaternion Algebra](../articles_maths/the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html).
- [The Forms of the Algebra of the Reduced Biquaternions](../articles_maths/the-forms-of-the-algebra-of-the-reduced-biquaternions.html), the four forms, the two involutions and the bridge identity.
- [The Non-Negative Cone and the Coordinatewise Order of the Reduced Biquaternions](../articles_maths/the-non-negative-cone-and-the-coordinatewise-order-of-the-reduced-biquaternions.html).
- [The Classical Domain Is Not Primitive: A Declared-Context Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-is-not-primitive-a-declared-context-dictionary-for-copenhagens-formal-skeleton.html), the dictionary this algebra serves.
- [What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions](what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html), for O1, O2, O18, O19, O20, O21.
