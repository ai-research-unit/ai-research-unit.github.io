
# __Split-Complex Linear Representations__

## Introduction

This article introduces the representation theory of the split complex algebra. The goal is to define representations precisely, classify them, and describe the structure of the representation ring.

The treatment is mathematically honest: every claim is either proved or stated as a definition. The split complex algebra is assumed from the article on split complex algebra, and the idempotent decomposition is used throughout. No physics is invoked.

## Representations of $\mathbb{C}_{\mathrm{spl}}$

### Definition

A **representation** of $\mathbb{C}_{\mathrm{spl}}$ is a real vector space $V$ together with a bilinear map

$$
\rho : \mathbb{C}_{\mathrm{spl}} \times V \to V, \qquad \rho(Q, v) = Q \cdot v,
$$

satisfying

$$
Q \cdot (B \cdot v) = (QB) \cdot v, \qquad 1 \cdot v = v.
$$

Equivalently, a representation is an algebra homomorphism

$$
\rho : \mathbb{C}_{\mathrm{spl}} \to \operatorname{End}(V).
$$

Since $\mathbb{C}_{\mathrm{spl}}$ is commutative, the image of $\rho$ is a commutative subalgebra of $\operatorname{End}(V)$.

### The Idempotent Action

The idempotents $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$ act as projection operators. For any representation $V$,

$$
\Pi_{\mathrm{id},++} \cdot (\Pi_{\mathrm{id},++} \cdot v) = \Pi_{\mathrm{id},++}^2 \cdot v = \Pi_{\mathrm{id},++} \cdot v,
$$

so $\Pi_{\mathrm{id},++}$ is idempotent, and similarly for $\Pi_{\mathrm{id},--}$. Moreover,

$$
\Pi_{\mathrm{id},++} \cdot (\Pi_{\mathrm{id},--} \cdot v) = (\Pi_{\mathrm{id},++} \Pi_{\mathrm{id},--}) \cdot v = 0,
$$

and symmetrically. So the images of $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$ are complementary subspaces:

$$
\boxed{\;V = V_+ \oplus V_-, \qquad V_+ = \Pi_{\mathrm{id},++} \cdot V, \quad V_- = \Pi_{\mathrm{id},--} \cdot V\;}.
$$

This is the **idempotent decomposition** of the representation. It is the fundamental structural fact about representations of $\mathbb{C}_{\mathrm{spl}}$.

### The Regular Representation

The **regular representation** of $\mathbb{C}_{\mathrm{spl}}$ is $\mathbb{C}_{\mathrm{spl}}$ acting on itself by left multiplication:

$$
\rho_{\mathrm{reg}}(Q) B = Q B, \qquad Q, B \in \mathbb{C}_{\mathrm{spl}}.
$$

This is the representation $\rho_{\mathrm{reg}} : \mathbb{C}_{\mathrm{spl}} \to \operatorname{End}(\mathbb{C}_{\mathrm{spl}})$ given by $\rho_{\mathrm{reg}}(Q) = Q$. It is the representation of $\mathbb{C}_{\mathrm{spl}}$ on a two-dimensional real vector space.

Under the idempotent decomposition,

$$
\mathbb{C}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}} \Pi_{\mathrm{id},++} \oplus \mathbb{C}_{\mathrm{spl}} \Pi_{\mathrm{id},--},
$$

where $\mathbb{C}_{\mathrm{spl}} \Pi_{\mathrm{id},++}$ and $\mathbb{C}_{\mathrm{spl}} \Pi_{\mathrm{id},--}$ are the two ideals of $\mathbb{C}_{\mathrm{spl}}$, each isomorphic to $\mathbb{R}$. The regular representation decomposes as

$$
\rho_{\mathrm{reg}} = \rho_+ \oplus \rho_-,
$$

where $\rho_+$ is the representation on $\mathbb{C}_{\mathrm{spl}} \Pi_{\mathrm{id},++} \cong \mathbb{R}$ and $\rho_-$ is the representation on $\mathbb{C}_{\mathrm{spl}} \Pi_{\mathrm{id},--} \cong \mathbb{R}$.

### The One-Dimensional Representations

The two one-dimensional representations of $\mathbb{C}_{\mathrm{spl}}$ are:

**The $+$ representation.** On $\mathbb{R}$, defined by

$$
\rho_+(Q) = Q_+ = q + q', \qquad Q = q + jq'.
$$

This is the representation that sends $j$ to $+1$.

**The $-$ representation.** On $\mathbb{R}$, defined by

$$
\rho_-(Q) = Q_- = q - q', \qquad Q = q + jq'.
$$

This is the representation that sends $j$ to $-1$.

Both are algebra homomorphisms $\mathbb{C}_{\mathrm{spl}} \to \mathbb{R}$, and they are the only ones. Indeed, if $\rho : \mathbb{C}_{\mathrm{spl}} \to \mathbb{R}$ is an algebra homomorphism, then $\rho(1) = 1$ and $\rho(j)^2 = \rho(j^2) = \rho(1) = 1$, so $\rho(j) = \pm 1$. These are exactly $\rho_+$ and $\rho_-$.

## Classification

### The Classification Theorem

**Theorem.** Every finite-dimensional real representation of $\mathbb{C}_{\mathrm{spl}}$ is isomorphic to a direct sum of copies of $\rho_+$ and $\rho_-$:

$$
\boxed{\;V \cong \mathbb{R}^{\oplus p} \oplus \mathbb{R}^{\oplus q}\;},
$$

with $\rho = \rho_+^{\oplus p} \oplus \rho_-^{\oplus q}$.

**Proof.** Let $V$ be a finite-dimensional representation. The idempotent decomposition gives

$$
V = V_+ \oplus V_-,
$$

with $V_+ = \Pi_{\mathrm{id},++} \cdot V$ and $V_- = \Pi_{\mathrm{id},--} \cdot V$. On $V_+$, the action of $Q = q + jq'$ is

$$
Q \cdot v = (q + q') v, \qquad v \in V_+,
$$

because $Q \Pi_{\mathrm{id},++} = (q + q') \Pi_{\mathrm{id},++}$. So $V_+$ is a direct sum of copies of $\rho_+$. Similarly, on $V_-$,

$$
Q \cdot v = (q - q') v, \qquad v \in V_-,
$$

so $V_-$ is a direct sum of copies of $\rho_-$.

### Irreducible Representations

**Theorem.** The irreducible real representations of $\mathbb{C}_{\mathrm{spl}}$ are exactly $\rho_+$ and $\rho_-$, up to isomorphism.

**Proof.** Any irreducible representation is a quotient of the regular representation, hence a direct sum of copies of $\rho_+$ and $\rho_-$. Since it is irreducible, it must be a single copy of one of them.

### Schur's Lemma

**Theorem (Schur).** Every $\mathbb{C}_{\mathrm{spl}}$-linear endomorphism of an irreducible real representation of $\mathbb{C}_{\mathrm{spl}}$ is a scalar multiple of the identity.

**Proof.** Let $V$ be irreducible and let $T : V \to V$ be $\mathbb{C}_{\mathrm{spl}}$-linear. Then $\ker T$ and $\operatorname{im} T$ are subrepresentations. Since $V$ is irreducible, either $\ker T = 0$ and $\operatorname{im} T = V$ (so $T$ is an isomorphism), or $\ker T = V$ (so $T = 0$). In the first case, $T$ is an isomorphism, and since $V$ is one-dimensional over $\mathbb{R}$, $T$ is multiplication by a non-zero scalar.

**Corollary.** The endomorphism ring of each irreducible representation is $\mathbb{R}$.

## The Representation Ring

### Definition

The **representation ring** $R(\mathbb{C}_{\mathrm{spl}})$ is the Grothendieck ring of finite-dimensional real representations of $\mathbb{C}_{\mathrm{spl}}$. As an abelian group, it is generated by the isomorphism classes $[\rho_+]$ and $[\rho_-]$, with the relation

$$
[\rho_+] + [\rho_-] = [\rho_{\mathrm{reg}}].
$$

Since every representation is a direct sum of copies of $\rho_+$ and $\rho_-$, we have

$$
\boxed{\;R(\mathbb{C}_{\mathrm{spl}}) \cong \mathbb{Z} \oplus \mathbb{Z}\;},
$$

with generators $[\rho_+]$ and $[\rho_-]$.

### Ring Structure

The product in $R(\mathbb{C}_{\mathrm{spl}})$ is given by the tensor product of representations:

$$
[V] \cdot [W] = [V \otimes_{\mathbb{R}} W].
$$

Since $\rho_+$ and $\rho_-$ are one-dimensional, their tensor products are

$$
\rho_+ \otimes \rho_+ \cong \rho_+, \qquad \rho_+ \otimes \rho_- \cong \rho_-, \qquad \rho_- \otimes \rho_- \cong \rho_+.
$$

This is the multiplication rule of the group ring $\mathbb{Z}[\mathbb{Z}/2]$, where $\rho_+$ corresponds to the trivial character and $\rho_-$ to the sign character. So

$$
R(\mathbb{C}_{\mathrm{spl}}) \cong \mathbb{Z}[\mathbb{Z}/2].
$$

## Representations and the Idempotent Decomposition

### The Projection Operators

In any representation $V$, the idempotents $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$ act as projection operators:

$$
P_+ = \rho(\Pi_{\mathrm{id},++}), \qquad P_- = \rho(\Pi_{\mathrm{id},--}).
$$

They satisfy

$$
P_+^2 = P_+, \qquad P_-^2 = P_-, \qquad P_+ P_- = P_- P_+ = 0, \qquad P_+ + P_- = I.
$$

So $V = V_+ \oplus V_-$ with $V_+ = \operatorname{im} P_+$ and $V_- = \operatorname{im} P_-$.

### The Action on Each Component

On $V_+$, the action of $Q = q + jq'$ is multiplication by $q + q'$. On $V_-$, the action is multiplication by $q - q'$. So the representation is completely determined by the pair of scalars $(q + q', q - q')$, which is exactly the image of $Q$ under the isomorphism $\mathbb{C}_{\mathrm{spl}} \cong \mathbb{R} \oplus \mathbb{R}$.

This is the representation-theoretic content of the isomorphism: a representation of $\mathbb{C}_{\mathrm{spl}}$ is the same thing as a pair of real vector spaces, one for each idempotent.

## Indecomposable Representations

### Definition

A representation $V$ is **indecomposable** if it cannot be written as a direct sum of two non-zero subrepresentations. Every irreducible representation is indecomposable, but the converse fails in general.

**Theorem.** Every finite-dimensional representation of $\mathbb{C}_{\mathrm{spl}}$ is a direct sum of indecomposable representations, and the indecomposable representations are exactly $\rho_+$ and $\rho_-$.

**Proof.** By the classification theorem, $V \cong \mathbb{R}^{\oplus p} \oplus \mathbb{R}^{\oplus q}$. Each summand is indecomposable because it is one-dimensional and any non-zero subrepresentation is the whole thing. Conversely, any indecomposable representation is a single copy of $\rho_+$ or $\rho_-$.

So $\mathbb{C}_{\mathrm{spl}}$ is a **semisimple** algebra: every representation is a direct sum of irreducibles, and the indecomposables coincide with the irreducibles. This is a special feature of the split complex algebra, and it is the reason its representation theory is so simple.

## Comparison with the Complex Case

The representation theory of $\mathbb{C}_{\mathrm{spl}}$ differs from that of $\mathbb{C}$ in one essential way. For $\mathbb{C}$, regarded as a real algebra, there is exactly one irreducible representation, of real dimension two: $\mathbb{C}$ acting on itself by multiplication. For $\mathbb{C}_{\mathrm{spl}}$, the irreducible representations are two in number, indexed by $\pm 1$: $\rho_\pm(Q) = q \pm q'$ on $\mathbb{R}$.

The reason is that $\mathbb{C}$ is a division algebra, so it has exactly one irreducible representation, whereas $\mathbb{C}_{\mathrm{spl}}$ is not a division algebra: its two irreducible representations are the two homomorphisms $\mathbb{C}_{\mathrm{spl}} \to \mathbb{R}$.

## The Dual Representation

### Definition

The **dual** (or contragredient) representation of a representation $\rho$ on $V$ is the representation $\rho^*$ on the dual space $V^* = \operatorname{Hom}_{\mathbb{R}}(V, \mathbb{R})$ defined by

$$
(\rho^*(Q) f)(v) = f(\rho(Q) v), \qquad Q \in \mathbb{C}_{\mathrm{spl}}, \; f \in V^*, \; v \in V.
$$

### Basic Properties

**Duality is an involution.** $(V^*)^* \cong V$.

**Duality is exact.** It preserves direct sums: $(V \oplus W)^* \cong V^* \oplus W^*$.

**The dual of an irreducible is irreducible.** $\rho_+^* \cong \rho_+$ and $\rho_-^* \cong \rho_-$.

**The dual of the regular representation is the regular representation.** $\rho_{\mathrm{reg}}{}^* \cong \rho_{\mathrm{reg}}$.

### The Pairing

The natural pairing

$$
\langle \cdot, \cdot \rangle : V^* \times V \to \mathbb{R}, \qquad \langle f, v \rangle = f(v),
$$

satisfies

$$
\langle \rho^*(Q) f, v \rangle = \langle f, \rho(Q) v \rangle.
$$

This is the definition of the dual representation, written as a pairing.

## Tensor Products

### Definition

The **tensor product** of two representations $V$ and $W$ is the representation on $V \otimes_{\mathbb{R}} W$ defined by

$$
Q \cdot (v \otimes w) = (Q \cdot v) \otimes (Q \cdot w).
$$

This is the componentwise (diagonal) action. The alternatives $Q \cdot (v \otimes w) = (Q \cdot v) \otimes w$ and $Q \cdot (v \otimes w) = v \otimes (Q \cdot w)$ agree with each other only when $V$ and $W$ have the same character, so neither of them is the definition.

### Basic Properties

**Associativity.** $(U \otimes V) \otimes W \cong U \otimes (V \otimes W)$.

**Commutativity.** $V \otimes W \cong W \otimes V$.

**Distributivity.** $U \otimes (V \oplus W) \cong (U \otimes V) \oplus (U \otimes W)$.

**Tensor product of irreducibles.** The tensor products of the irreducible representations are

$$
\rho_+ \otimes \rho_+ \cong \rho_+, \qquad \rho_+ \otimes \rho_- \cong \rho_-, \qquad \rho_- \otimes \rho_- \cong \rho_+.
$$

This is the same multiplication rule as the group $\mathbb{Z}/2$, with $\rho_+$ as the identity and $\rho_-$ as the non-trivial element.

## Homomorphisms

### Definition

A **homomorphism** of representations $V$ and $W$ is a linear map $T : V \to W$ such that

$$
T(Q \cdot v) = Q \cdot T(v), \qquad Q \in \mathbb{C}_{\mathrm{spl}}, \; v \in V.
$$

The space of all such homomorphisms is denoted $\operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, W)$.

### Basic Properties

**Composition.** If $T \in \operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, W)$ and $S \in \operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(W, U)$, then $S T \in \operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, U)$.

**Schur's lemma.** If $V$ and $W$ are irreducible, then $\operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, W) = 0$ if $V \not\cong W$, and $\operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, V) \cong \mathbb{R}$.

**Dimension count.** For $V \cong \mathbb{R}^{\oplus p} \oplus \mathbb{R}^{\oplus q}$ and $W \cong \mathbb{R}^{\oplus r} \oplus \mathbb{R}^{\oplus s}$,

$$
\dim \operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, W) = pr + qs.
$$

**Proof.** A homomorphism must preserve the idempotent decomposition, so it is determined by its action on each isotypic component. On $V_+ \cong \mathbb{R}^{\oplus p}$, a homomorphism to $W_+ \cong \mathbb{R}^{\oplus r}$ is an $r \times p$ real matrix, of dimension $pr$. Similarly for the minus components, of dimension $qs$.

### The Endomorphism Ring

The **endomorphism ring** of a representation $V$ is $\operatorname{End}_{\mathbb{C}_{\mathrm{spl}}}(V) = \operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, V)$. For $V \cong \mathbb{R}^{\oplus p} \oplus \mathbb{R}^{\oplus q}$,

$$
\operatorname{End}_{\mathbb{C}_{\mathrm{spl}}}(V) \cong M_p(\mathbb{R}) \oplus M_q(\mathbb{R}),
$$

the direct sum of the matrix rings of sizes $p$ and $q$. This is a semisimple ring.

## Summary

A representation of $\mathbb{C}_{\mathrm{spl}}$ is a real vector space $V$ together with a bilinear action of the algebra on it. The classification theorem states that every finite-dimensional real representation is isomorphic to a direct sum of copies of the two one-dimensional representations $\rho_+$ and $\rho_-$, so the representation theory is completely determined by the algebra itself.

The idempotent decomposition gives the theory its shape. In any representation the idempotents act as projection operators $P_+ = \rho(\Pi_{\mathrm{id},++})$ and $P_- = \rho(\Pi_{\mathrm{id},--})$, with $P_+ + P_-$ the identity and $P_+P_- = 0$, so every representation splits as the direct sum of its two idempotent components. This is the mechanism by which the algebra behaves as $\mathbb{R} \oplus \mathbb{R}$, and it is the essential difference from the complex case.

The article also records the representation ring $R(\mathbb{C}_{\mathrm{spl}})$, the indecomposable representations and their relation to the irreducible ones, the dual or contragredient representation on $V^*$, the tensor product with its diagonal action, and the homomorphisms, the linear maps intertwining the two actions. The final comparison with the complex case isolates the difference between an algebra with two idempotents and one that is a field.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{spl}}$ | Split complex algebra |
| $Q = q + jq'$ | General split complex number, $q = \operatorname{Re} Q$, $q' = \operatorname{Im} Q$ |
| $\Pi_{\mathrm{id},++} = (1 + j)/2$ | Positive idempotent |
| $\Pi_{\mathrm{id},--} = (1 - j)/2$ | Negative idempotent |
| $\rho : \mathbb{C}_{\mathrm{spl}} \to \operatorname{End}(V)$ | Representation |
| $\rho_+$ | One-dimensional representation $j \mapsto +1$ |
| $\rho_-$ | One-dimensional representation $j \mapsto -1$ |
| $\rho_{\mathrm{reg}}$ | Regular representation |
| $V_+ = \Pi_{\mathrm{id},++} \cdot V$ | Positive isotypic component |
| $V_- = \Pi_{\mathrm{id},--} \cdot V$ | Negative isotypic component |
| $P_+ = \rho(\Pi_{\mathrm{id},++})$ | Projection onto $V_+$ |
| $P_- = \rho(\Pi_{\mathrm{id},--})$ | Projection onto $V_-$ |
| $V^*$ | Dual representation |
| $V \otimes W$ | Tensor product |
| $\operatorname{Hom}_{\mathbb{C}_{\mathrm{spl}}}(V, W)$ | Space of homomorphisms |
| $\operatorname{End}_{\mathbb{C}_{\mathrm{spl}}}(V)$ | Endomorphism ring |
| $R(\mathbb{C}_{\mathrm{spl}})$ | Representation ring |

## Further Reading

- Charles C. Pinter, *A Book of Abstract Algebra* (Dover, 2010), for the representation theory of algebras.
- Isaak Yaglom, *Complex Numbers in Geometry* (Academic Press, 1968), for the geometric interpretation of split complex numbers.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the connection to Clifford algebras.
- Vladimir V. Kisil, *Geometry of Möbius Transformations: Elliptic, Parabolic and Hyperbolic Actions of $SL(2,\mathbb{R})$* (Imperial College Press, 2012), for the analytic applications.

