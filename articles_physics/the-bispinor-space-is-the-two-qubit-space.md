# __The Bispinor Space Is the Two-Qubit Space: Two Subsystems, Two Values, Two Indices__

----> <a href="../articles_physics_simplified/the-bispinor-space-is-the-two-qubit-space_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The element of $\mathbb{B}$ carries two binary distinctions, and only one of them is a pair of subsystems.** The two *values* $S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are two copies of the defining module under one algebra acting diagonally; their sum is a direct sum, $4=2+2$. The two *indices* are a left and a right action of $\mathbb{B}$ on itself, and their product is a tensor product, $4=2\times2$. The two readings have the same dimension and different structure: the first leaves a commutant, the second does not.

The article states the distinction in three counts — the acting algebra, the commutant, and the reducibility of the module — and then reads the exchange of the two subsystems and the singlet in the bispinor space. It is the third of the readings of [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html), and it is what makes a bispinor *two* things rather than one thing with two halves.

## The Two Values

**The split.** Let $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_{t}+i\vec u_{\mathrm r})$ and $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_{t}-i\vec u_{\mathrm r})$ be the complementary idempotents of a declared direction. They cut the algebra into two left ideals

$$
S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\qquad S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id},--},
$$

each of real dimension four and complex dimension two, with $\mathbb{B}=S_{+}\oplus S_{-}$ as real vector spaces.

**The action is one algebra, twice.** Left multiplication by $x\in\mathbb{B}$ maps $S_{+}$ to $S_{+}$ and $S_{-}$ to $S_{-}$, because $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are idempotents: $x(y\tilde\Pi_{\mathrm{id},++})=(xy)\tilde\Pi_{\mathrm{id},++}$. So the same element acts on both values, with the same matrix, and no element acts on one value alone. The two values are two *copies of the module* under a single action, and the algebra of the action is one copy of $\mathbb{B}$.

**The consequence for subsystems.** The algebra of a pair of subsystems must be the tensor product of the two algebras, and here it is not: it is $\mathbb{B}$, of degree two, not $\mathbb{B}\otimes\mathbb{B}$, of degree four. A state on $S_{+}\oplus S_{-}$ is a pair of spinors, and a pair of spinors is not an entangled pair. The direct sum is a bipartition of the *space*, not of the *algebra*, and only the latter supports a partial trace, a reduced state, or a concurrence.

## The Two Indices

**The two actions.** $\mathbb{B}$ is a bimodule over itself: left multiplication by $a$ and right multiplication by $b$ commute,

$$
L_{a}R_{b}(x)=axb=R_{b}L_{a}(x),
$$

and the two actions together generate $\mathbb{B}\otimes\mathbb{B}_{\mathrm{op}}$, of complex dimension sixteen. With $\mathbb{B}_{\mathrm{op}}\cong\mathbb{B}$ this is $M_{2}\otimes M_{2}\cong M_{4}$, which is the whole endomorphism algebra of the four-dimensional complex space $\mathbb{B}$.

**The identification.** $\mathbb{B}\cong S\otimes\bar S$ as a bimodule: the left action on the first factor, the right action on the second. The two factors are the two *indices*, and the identification of the bispinor space with a tensor product is the statement that the two actions are independent. This is the two-index family stated in [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html), read here as a statement about subsystems.

**The exchange.** The transposition of the two indices is the flip $S\otimes\bar S\to\bar S\otimes S$. On the algebra $M_{2}\otimes M_{2}$ it is the exchange automorphism $a\otimes b\mapsto b\otimes a$, which is inner, implemented by the swap operator. It maps the left family onto the right family and back, and it is the algebraic form of exchanging the two subsystems.

## The Three Counts

**The table that separates the readings.** The two decompositions of the four-dimensional space are distinguished by the algebra that acts on them, by its commutant, and by whether the module is reducible under that algebra.

| reading | decomposition | acting algebra | commutant | module |
| --- | --- | --- | --- | --- |
| two values | $4=2+2$ | $\mathbb{B}\cong M_{2}$, degree $2$ | $M_{2}$, complex dimension $4$ | reducible, $S_{+}\oplus S_{-}$ |
| two indices | $4=2\times2$ | $\mathbb{B}\otimes\mathbb{B}_{\mathrm{op}}\cong M_{4}$, degree $4$ | $\mathbb{C}$, complex dimension $1$ | irreducible |
| one system | $4=4$ | $\mathbb{B}\cong M_{2}$, degree $2$ | $M_{2}$, dimension $4$ | two copies of $S$, reducible |

**How to read the middle row.** The commutant is one-dimensional, so the two families generate everything: there is no further operator that commutes with both, and the module cannot be split into pieces stable under both. That is the algebraic signature of a *pair*: two systems whose algebras generate the whole endomorphism algebra, and whose only common invariant is the identity. The upper row has a four-dimensional commutant: there is a whole $M_{2}$ of operators that commutes with the diagonal action, and that $M_{2}$ is exactly the algebra that *would* be the second subsystem if the space were a tensor product. It is not, because the second factor is missing from the action.

**The numerical coincidence.** Both readings give four, and the number four is why the confusion arises. The direct sum and the tensor product of the same two-dimensional object coincide in dimension and in nothing else: the sum has one action and two invariant subspaces, the product has two actions and none.

## The Singlet and the Triplet

**The square.** The two-subsystem space of two spin-½ objects is $S\otimes S$, of complex dimension four, and it splits under the exchange into the symmetric and antisymmetric parts:

$$
S\otimes S=\operatorname{Sym}^{2}S\oplus\Lambda^{2}S,\qquad 4=3+1 .
$$

The triplet is three-dimensional and the singlet one-dimensional. The singlet is spanned by the antisymmetric combination $e_{0}\otimes e_{1}-e_{1}\otimes e_{0}$, and it is the unique exchange-odd vector up to scale.

**The counting.** $4=3+1$ is a statement about the *product*, and it is available only when the two indices are independent. In the two-value reading $4=2+2$ the same space splits into two exchange-symmetric pieces and there is no singlet: the antisymmetric part of a direct sum is zero. This is the sharpest available test of which reading is in force, and it costs one line: $\Lambda^{2}(S\oplus S)=0$ while $\Lambda^{2}(S\otimes S)=\mathbb{C}$.

**The bispinor form.** The alternating form on $S$ carried to the square, $\omega\otimes\omega$, pairs the singlet with itself and vanishes on the triplet; its value on a two-qubit state is $2\det c$, and its modulus is the concurrence. The alternating form therefore exists because the space is a product, and it measures the component along the one-dimensional antisymmetric part.

## What the Article Does Not Do

- It does not prove the tensor-product theorem for the algebra; that is [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html).
- It does not compute the partial trace or the reduced state; those are [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html).
- It does not assign a state. The triplet and the singlet are subspaces of the space, not states of a system.
- It does not claim that the two values are unphysical. They are the values of the grading, and the grading is a real structure on one system; it is not a subsystem.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $S=\mathbb{C}^{2}$ | the defining module, one index |
| $S_{+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, $S_{-}=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | the two values of the grading |
| $S\otimes\bar S$ | the bispinor space as a two-index carrier |
| $\mathbb{B}\otimes\mathbb{B}_{\mathrm{op}}\cong M_{4}$ | the algebra generated by the two index families |
| $\Lambda^{2}S$ | the singlet, complex dimension one |
| $\operatorname{Sym}^{2}S$ | the triplet, complex dimension three |

## Further Reading

- [The Three Levels of the Spin-Half Carrier](../articles_maths/the-three-levels-of-the-spin-half-carrier.html), for the plane, the spinor space and the bispinor space as a chain of inclusions.
- [Spinors as Peirce Coordinates in $n$ Dimensions](../articles_maths/spinors-as-peirce-coordinates-in-n-dimensions.html), for the coordinates of a vector in a family.
- [The Rank-Two Split of $M_{4}(\mathbb{C})$](../articles_maths/the-rank-two-split-of-m4c.html), for the two carriers of the split read as algebraic modules.
- [The Two Commuting Complex Triples](the-two-commuting-complex-triples.html), for two commuting families in the Lorentz algebra.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html), for the counts $3$, $15$, $9$ of the two-system state.
- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html), for the general count of factors.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](../articles_maths/biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The proof-level algebraic statement in Part VI; this physics article is its adaptation and numerical check.
