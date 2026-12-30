# __The Chain Algebra Is the Multi-Qubit Algebra: $\otimes_{j}\mathbb{B}_{j}\cong M_{2^{N}}(\mathbb{C})$ and the String as the Central Bit__

----> <a href="../articles_physics_simplified/the-chain-algebra-is-the-multi-qubit-algebra_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**A chain of $N$ sites, each carrying one copy of $\mathbb{B}$, has the algebra $\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C})$, and the centre of its real form is a product of $2^{N-1}$ copies of $\mathbb{C}$.** The first statement is the multi-qubit box with the chain's index; the second is the exact content of the "central bit", and it says that the one bit of the two-site case is the first of a family, not the whole family.

The article states the two algebras with their dimensions, computes the centre and its idempotents, and separates two objects that the literature identifies too quickly: the central involution $J_{N}=i^{\otimes N}$ and the parity string $P=\prod_{j}(i\vec u_{j})$. They carry the same sign and they are not the same element. The distinction is the reason this article exists.

## The Chain Algebra

**The complex algebra.** $N$ sites, each with $\mathbb{B}_{j}\cong M_{2}(\mathbb{C})$. The tensor product over $\mathbb{C}$ is

$$
\mathbb{B}_{1}\otimes_{\mathbb{C}}\cdots\otimes_{\mathbb{C}}\mathbb{B}_{N}\cong M_{2^{N}}(\mathbb{C}),
$$

of complex dimension $4^{N}$. The proof is the matrix tensor-product rule applied $N-1$ times, as in [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html).

**The real algebra.** The tensor product over $\mathbb{R}$ has real dimension $8^{N}$ and complexifies to the algebra above:

$$
\Bigl(\bigotimes_{j=1}^{N}{}_{\mathbb{R}}\,\mathbb{B}_{j}\Bigr)\otimes_{\mathbb{R}}\mathbb{C}\;\cong\;M_{2^{N}}(\mathbb{C})\otimes_{\mathbb{R}}\mathbb{C}\;\cong\;M_{2^{N}}(\mathbb{C})\oplus M_{2^{N}}(\mathbb{C}).
$$

The complexification is a sum of two copies because the real algebra is not central over $\mathbb{R}$: its centre is larger than $\mathbb{R}$, and that is the subject of the next section.

| $N$ | complex dimension $4^{N}$ | real dimension $8^{N}$ | site parities | $\dim_{\mathbb{R}}$ centre |
| --- | --- | --- | --- | --- |
| $1$ | $4$ | $8$ | $1$ | $2$ |
| $2$ | $16$ | $64$ | $2$ | $4$ |
| $3$ | $64$ | $512$ | $3$ | $8$ |
| $4$ | $256$ | $4096$ | $4$ | $16$ |

## The Centre and the Central Bits

**The centre.** The centre of a tensor product of algebras is the tensor product of the centres, and the centre of $\mathbb{B}$ over $\mathbb{R}$ is $\mathbb{C}e_{t}$, of real dimension two. Hence

$$
Z\Bigl(\bigotimes_{j}{}_{\mathbb{R}}\mathbb{B}_{j}\Bigr)=\bigotimes_{j}{}_{\mathbb{R}}\mathbb{C}\;\cong\;\mathbb{C}^{\,2^{N-1}},
$$

a product of $2^{N-1}$ copies of $\mathbb{C}$. The dimension over $\mathbb{R}$ is $2^{N}$, and the number of minimal central idempotents is $2^{N-1}$.

**The idempotents.** The centre is spanned by the subset products

$$
i_{S}=\prod_{j\in S}i_{j},\qquad S\subseteq\{1,\dots,N\},
$$

with $i_{j}$ the central $i$ at site $j$. Each satisfies $i_{S}^{2}=(-1)^{|S|}$, so the elements with $|S|$ even are involutions; there are $2^{N-1}$ of them, and with the identity they form a Boolean algebra of $2^{N}$ elements whose atoms are the $2^{N-1}$ minimal central idempotents $\tfrac12(1\pm i_{S})$.

| $N$ | $\dim_{\mathbb{R}}Z$ | minimal central idempotents | central bits |
| --- | --- | --- | --- |
| $1$ | $2$ | $1$ | $0$ |
| $2$ | $4$ | $2$ | $1$ |
| $3$ | $8$ | $4$ | $2$ |
| $4$ | $16$ | $8$ | $3$ |

**The reading.** A central idempotent splits the algebra into a direct sum of two-sided ideals, and a two-sided ideal is a superselection sector. The centre of the chain algebra therefore supplies $N-1$ independent bits of superselection data, not one. At $N=2$ that is the single bit of [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html); at $N$ sites it is a register of its own, and it is not the qubit register. One bit per pair of sites, structurally, is the count.

**The distinguished element.** At $N=2$ the two minimal central idempotents are $\tfrac12(1\pm J)$ with $J=i\otimes i$, and they split $\mathbb{B}\otimes_{\mathbb{R}}\mathbb{B}\cong M_{4}(\mathbb{C})\oplus M_{4}(\mathbb{C})$ into its two summands. This is the central involution of [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html), and it is the object the corpus calls the central bit.

## The Parity String

**The one-site parity.** At a site with a declared unit imaginary quaternion $\vec u_{j}$, the element

$$
p_{j}=i\vec u_{j}
$$

is a Hermitian involution: $p_{j}^{2}=i^{2}\vec u_{j}^{2}=(-1)(-1)=1$. It commutes with the even products at the site and anticommutes with the two odd generators orthogonal to $\vec u_{j}$. It is the grading operator of the two-mode Clifford algebra at that site.

**The string.** The product

$$
P=\prod_{j=1}^{N}p_{j}=i^{N}\prod_{j=1}^{N}\vec u_{j}
$$

is again an involution, $P^{2}=1$, whatever $N$ is. For $N$ even it lies in the real quaternion part of the algebra times a sign; for $N$ odd it lies in $i$ times that part. It implements the $\mathbb{Z}_{2}$ grading of the mode algebra: it commutes with every even product of the mode generators and anticommutes with every odd one.

**The correction, stated plainly.** $P$ and $J_{N}=i^{\otimes N}$ are not the same element. At $N=2$,

$$
P=(i\vec u_{1})\otimes(i\vec u_{2})=-\vec u_{1}\otimes\vec u_{2},\qquad J_{2}=i\otimes i,
$$

and the two differ by the real unit $\vec u_{1}\otimes\vec u_{2}$ up to sign. They also have different eigenspaces: $P$ separates even from odd mode number, and $J_{2}$ separates the two matrix-algebra summands. What they share is the *sign structure*: each is the nontrivial involution of a distinguished $\mathbb{Z}_{2}$, and each is the unique such element in its own construction. **The identity sometimes written between the central bit and the string is a statement about the label, not about the element.**

**Why the label is the same.** Both involutions are the image of the same abstract $\mathbb{Z}_{2}$: the grading of the mode algebra and the grading of the tensor product are both the sign of the number of "material" factors. The corpus derives the sign twice, once in the algebra of the tensor product and once in the Jordan–Wigner construction, and the two derivations agree on the sign and disagree on the representative.

## The Chain as a Register

**The identification.** The chain algebra is the multi-qubit algebra with the site index as the tensor index: one site, one factor, one subsystem. The identification is exact, and it is used in three places in the corpus: the ladder operators of [The Jordan–Wigner Transformation in Biquaternionic Form](the-jordan-wigner-transformation-in-biquaternionic-form.html), the reduction by partial trace over a block of modes in Material Physics's [Coarse Graining and the Biquaternion Entropy Functional](coarse-graining-and-the-biquaternion-entropy-functional.html), and the gate action on $\mathbb{B}^{\otimes n}$ in [Quantum Gates and Circuits in Biquaternionic Form](quantum-gates-and-circuits-in-biquaternionic-form.html).

**What a chain adds.** The site index is ordered, so a chain has a notion of *block*: a contiguous set of sites, its complement, and the cut between them. The number of cuts of an $N$-site chain is $N-1$, and each cut is a bipartition of the register. This is the discrete area law: one bond crossing the cut carries at most one bit, so $S_A\le\lvert\partial A\rvert\ln2$ with $\lvert\partial A\rvert$ the number of cuts. It is the only structure the chain has that the unordered register does not, and it is a bound on the entropy — not the count of parameters a reduction discards, which is $d_A^{2}(d_B^{2}-1)$ and depends on the sizes of both sides.

**What a chain does not add.** The chain does not supply the single-occupancy constraint, and the constraint is not part of the algebra: it is the projector $\prod_iN_i(2-N_i)$ on the exterior algebra, and it selects a sector rather than a subalgebra. Exclusion is already in $\Lambda W$ and acts on modes; the projector acts on sites. A chain of $N$ sites with two modes per site has $4^{N}$ mode-dimensions and the qubit register is a subspace of the exterior algebra, not the whole of it. That is [Atoms Before Qubits](atoms-before-qubits-the-multi-qubit-register.html).

## What the Article Does Not Do

- It does not construct the Jordan–Wigner map; that is the article of that name, cited above.
- It does not derive the multi-qubit split; that is [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html).
- It does not claim that the chain is a lattice with a Hamiltonian. No dynamics is introduced.
- It does not identify the central bit with the string, and it states exactly why the identification fails.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $N$ | number of sites of the chain |
| $\mathbb{B}_{j}$ | the copy of $\mathbb{B}$ at site $j$ |
| $\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C})$ | the chain algebra |
| $i_{S}$ | subset product of central scalars, $i_{S}^{2}=(-1)^{\lvert S\rvert}$ |
| $J_{N}=i^{\otimes N}$ | the total central element, an involution for $N$ even |
| $p_{j}=i\vec u_{j}$ | the one-site parity, an involution |
| $P=\prod_{j}p_{j}$ | the parity string |

## Further Reading

- [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html), for the real and complex products, the central involution at $N=2$, the tensor-power rule and the degree table.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html), for the failure of the partial star to descend.
- [The Jordan–Wigner Transformation in Biquaternionic Form](the-jordan-wigner-transformation-in-biquaternionic-form.html), for the ladder and the string in the chain.
- Material Physics's [Coarse Graining and the Biquaternion Entropy Functional](coarse-graining-and-the-biquaternion-entropy-functional.html), for the block reduction on a chain.
- [Atoms Before Qubits: The Single-Occupancy Constraint of the Multi-Qubit Register](atoms-before-qubits-the-multi-qubit-register.html), for the occupancy constraint inside the tensor power.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](../articles_maths/biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
