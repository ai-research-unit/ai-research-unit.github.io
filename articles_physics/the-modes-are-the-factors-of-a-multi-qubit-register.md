# __The Modes Are the Factors: A Fermion Field as a Multi-Qubit Register__

----> <a href="../articles_physics_simplified/the-modes-are-the-factors-of-a-multi-qubit-register_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** The physical reading of the composition theorem. *The Algebra Bundle over a Curved Base* puts one copy of $\mathbb{B}$ at each point. *Atoms Before Qubits* states that the register is the single-occupancy sector of the exterior algebra of the mode space. *The Fibres Are Not the Qubits* shows that a register is a choice inside a fibre and not the fibre. This article puts the three together and answers one question: **a field of many fermions — does it supply a multi-qubit register, and what does curvature do to the count?**

**The claim, in four parts.**

1. **One copy per point, yes; and the copy is not the tangent space.** The fibre is the associated algebra bundle $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$, not $TM$. A *tangent* reading of the fibre is recovered through the frame, and that recovery is the frame field; the natural decomposition of the fibre is $(M\times\mathbb{R}^{2})\oplus\Lambda^{2}TM$, not $T_xM\oplus T_xM$.
2. **The point label is not a tensor factor.** One site per point, two modes per site (one mode per value), gives a *direct sum* $W=\bigoplus_i W_i$ of one-particle spaces. A direct sum is not a tensor product: the site label indexes a sum, and no factor of a tensor product is attached to it.
3. **The factors appear only in the occupation sector.** The antisymmetric algebra $\Lambda W$ has dimension $4^{N}$, and its single-occupancy sector — one occupied mode per site — is isomorphic **as a vector space** to $\bigotimes_i\mathbb{C}^{2}$, of dimension $2^{N}$; the operator algebra carries a fermionic sign, treated below. **That sector is the register, and its factors are the sites.**
4. **Exclusion and the occupancy constraint are two different things, and only the second selects the sector.** In $\Lambda W$ exclusion is already built in: each *mode* is occupied $0$ or $1$. A site has two modes, so the site occupation $N_i=n_{i,0}+n_{i,1}$ may be $0$, $1$ or $2$, and $N_i=2$ is allowed by exclusion — it is two fermions in *different* modes of one site. The projector $N_i(2-N_i)$ is a further constraint, that the site be *singly* occupied. **It is the pair — antisymmetry from $\Lambda$, and the projector — that gives the register**, and it is the projector, not exclusion, that does the selecting.

**What curvature adds.** Nothing to the count. Neighbouring fibres are glued by inner automorphisms, so the difference between two nearby copies is mostly frame, and the holonomy moves each site's factor by a Möbius map — the register by the tensor product of them. Curvature makes the *choice* of register non-canonical; it does not create or destroy factors.

**What is used and what is new.** The bundle, the connection, the single-occupancy sector and the register reading are the corpus's. New here: the direct-sum-against-tensor-product statement, the count at a thousand sites, and the separation of exclusion from the occupancy projector — the first is built into $\Lambda W$, the second is the constraint that selects the register.

**The strongest objection, stated first.** All of this is the standard mode expansion of a lattice fermion field, and the "multi-qubit" reading is a relabelling of the Fock space. That is right, and it is the point: the article's content is that the relabelling is *exact* only after the occupation constraint, and that the constraint is a projector and not an approximation.

**The order.** *One Copy per Point* fixes the fibre. *The Label Is Not a Factor* separates the sum from the product. *The Occupancy Constraint Selects the Sector* gives the projector. *The Count at a Thousand* tabulates. *What Curvature Adds* states the gluing. *The Cutoff* states the one place the reading needs care.

## One Copy per Point

**The fibre.** Let $P\to M$ be the oriented orthonormal frame bundle of a Lorentzian metric. The algebra bundle is

$$
\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B},
\qquad
\mathcal{B}\cong\bigl(M\times\mathbb{R}^{2}\bigr)\oplus\Lambda^{2}TM ,
$$

by *The Algebra Bundle over a Curved Base*. The fibre at $x$ is $\mathbb{B}$, of real dimension eight, and its Hermitian slice is four-dimensional — one qubit's worth of observables, one qubit's worth of states up to normalisation.

**The fibre is not the tangent space, and the difference is a field.** The natural decomposition is $\mathcal{B}=(M\times\mathbb{R}^{2})\oplus\Lambda^{2}TM$, as displayed, and it is natural: the trivial line and the two-form bundle need no choice. An identification of the fibre with $T_xM\oplus T_xM$ is *not* natural; it needs a metric to identify $T$ with $T^{*}$ and a frame to identify $\Lambda^{2}T$ with a second copy of the tangent space, that is, a section of $P$. So the sentence "the tangent biquaternion space at each point" is correct only with the frame named, and the frame is extra data. Nothing below depends on which frame is chosen, because every count in this article is a dimension over $\mathbb{C}$ of an occupation sector, and those are frame-independent.

**What the fibre supplies.** At one point: one algebra, hence one index, hence one qubit register at most — and by *The Fibres Are Not the Qubits*, not even that without a chosen family. The fibre supplies the *capacity* for one factor. Where the factors come from is the next two sections.

## The Label Is Not a Factor

**The mode space.** Take $N$ sites, one per point of a finite set of points (a lattice, a truncation, or a set of localised orbitals), and two modes per site, one for each value. **The two values are the corpus's "two values": the two chiral halves of the bispinor, the grading, called $0$ and $1$ in the occupation basis. The construction uses only that there are two — any two-valued internal index would do — so nothing below depends on which pair is chosen.** The single-particle space is the direct sum

$$
W=\bigoplus_{i=1}^{N}W_{i},
\qquad
W_{i}=\mathbb{C}^{2},
\qquad
\dim_{\mathbb{C}}W=2N .
$$

**The distinction that the proposal needs.** A direct sum and a tensor product are different constructions and the site label sits in the wrong one for a qubit factor:

| construction | what the label does | dimension | is the label a qubit? |
| --- | --- | --- | --- |
| $W=\bigoplus_iW_i$ | selects a summand | $\sum_i\dim W_i=2N$ | no: a summand is not a factor |
| $W=\bigotimes_iW_i$ | selects a factor | $\prod_i\dim W_i=2^{N}$ | yes: each factor is one qubit |

**Why the second row is not simply assumed.** Writing $W=\bigotimes_iW_i$ would be a different physical statement — it would say that a one-particle state is a *product* of one state per site, which is false for a delocalised mode. The mode space is a sum, because a particle is somewhere. The tensor product appears one level up, and it appears only after the occupation constraint is imposed. **That is the whole content of "atoms before qubits": the factor structure is inherited from the occupation structure, not from the points.**

## The Occupancy Constraint Selects the Sector

**The exterior algebra.** For fermions the many-particle space is $\Lambda W=\bigoplus_k\Lambda^{k}W$, of dimension

$$
\dim_{\mathbb{C}}\Lambda W=\sum_{k=0}^{2N}\binom{2N}{k}=2^{2N}=4^{N}.
$$

**The projector.** Let $N_i=\sum_\epsilon a_{i,\epsilon}^{\dagger}a_{i,\epsilon}$ be the occupation number of site $i$, with eigenvalues $0,1,2$. The projector onto the singly occupied site is $N_i(2-N_i)$, which equals $1$ at $N_i=1$ and $0$ at $N_i=0$ and $N_i=2$. The single-occupancy sector is the image of

$$
\Pi_{\mathrm{occ}}=\prod_{i=1}^{N}N_{i}(2-N_{i}),
\qquad
\Pi_{\mathrm{occ}}\,\Lambda W\;\cong\;\bigotimes_{i=1}^{N}\mathbb{C}^{2},
\qquad
\dim=2^{N}.
$$

Each site contributes exactly one binary choice, so the image is a tensor product of $N$ two-dimensional spaces: **the register**, with one factor per site and two values per factor.

**What exclusion does, stated exactly.** Exclusion is the antisymmetry of $\Lambda W$: it makes each mode occupation $n_{i,\epsilon}$ take the values $0$ and $1$ and nothing else, and it is why the many-particle space is $\Lambda W$ and not the symmetric algebra. That is all it does. It does **not** limit the site: a site with two modes has $N_i\in\{0,1,2\}$, and $N_i=2$ — one fermion in each mode, two fermions at one site — is perfectly admissible under exclusion.

**What the projector does, stated exactly.** The factor $N_i(2-N_i)$ is the additional statement "exactly one of the two modes at this site is occupied". It is not exclusion and it is not implied by exclusion; it is a constraint on the site, chosen because it is the one that makes each site carry a single binary value. Without it the image is $\Lambda W$, of dimension $4^{N}$.

**The order of the two constraints, which is easy to invert.** Exclusion alone gives $\Lambda W$, of dimension $4^{N}$ — not the register. The projector alone, applied to a space with no antisymmetry, would give the ordinary tensor product $\bigotimes_iW_i^{\prime}$ of the two-dimensional site occupation spaces, of dimension $2^{N}$, with no signs. Applying both, the image is $\bigotimes_i\mathbb{C}^{2}$ of dimension $2^{N}$, but the two constructions are not the same object. The second row needs one symbol: $W_i^{\prime}$ is the two-dimensional space of site occupation labels, spanned by $v_{0,i}$ and $v_{1,i}$ — the label, not the mode.

| construction | vector space | dimension | signs |
| --- | --- | --- | --- |
| antisymmetry only | $\Lambda W$ | $4^{N}$ | fermionic, but the site is not a factor |
| projector applied to a plain tensor product | $\bigotimes_iW_i^{\prime}$ | $2^{N}$ | none |
| both | $\Pi_{\mathrm{occ}}\Lambda W$ | $2^{N}$ | graded: $(-1)^{\lvert A\rvert\lvert B\rvert}$ on exchanging an operator $A$ built from $\lvert A\rvert$ creators at one site with $B$ built from $\lvert B\rvert$ at another |

**The dimension is the same in the second and third rows and the objects are not.** The vector spaces are isomorphic; what differs is the algebra of operators on them. In the plain product, operators at different sites commute by construction. In the sector, the creators anticommute, so an operator built from an odd number of creators at site $i$ anticommutes with one built from an odd number at site $j$. The isomorphism $\Pi_{\mathrm{occ}}\Lambda W\cong\bigotimes_i\mathbb{C}^{2}$ is therefore an isomorphism of *graded* vector spaces, and the operator algebra it carries is the graded tensor product, not the plain one. This is the statement of *Atoms Before Qubits* §*The sign that the isomorphism carries*, and the corpus's own remedy is the Jordan–Wigner string: a nonlocal sign that converts the graded product into the plain one, at the price of a string along the chain.

## The Count at a Thousand

**The table.** All entries are exact; the last row is written in powers of two.

| sites $N$ | modes $2N$ | $\dim\Lambda W=4^{N}$ | single occupancy $2^{N}$ | $\dim\Lambda^{N}W=\binom{2N}{N}$ |
| ---: | ---: | ---: | ---: | ---: |
| $1$ | $2$ | $4$ | $2$ | $2$ |
| $2$ | $4$ | $16$ | $4$ | $6$ |
| $3$ | $6$ | $64$ | $8$ | $20$ |
| $4$ | $8$ | $256$ | $16$ | $70$ |
| $N$ | $2N$ | $2^{2N}$ | $2^{N}$ | $\binom{2N}{N}$ |
| $1000$ | $2000$ | $2^{2000}\approx10^{602}$ | $2^{1000}\approx10^{301}$ | $\binom{2000}{1000}\approx10^{600}$ |

**The reading.** A thousand fermions, one per site, two values each:

- the full antisymmetric algebra has $2^{2000}$ complex dimensions;
- the single-occupancy sector — the register — has $2^{1000}$, that is, **one thousand qubits**;
- the fixed-particle-number space $\Lambda^{1000}W$ has $\binom{2000}{1000}\approx10^{600}$ dimensions, which is neither of the above.

**The three numbers answer three questions.** "How many many-body states are there?" is the first. "How many states does the register have?" is the second. "How many states have exactly a thousand particles?" is the third. The proposal asks the second question, and the second question is answered by $2^{N}$, not by $\binom{2N}{N}$: **the register is smaller than the fixed-particle-number space by a factor of about $10^{299}$ at $N=1000$, and that factor is exactly the states in which some site is doubly occupied or empty.**

## What Curvature Adds, and What It Does Not

**The gluing, and its group.** The transition functions of $\mathcal{B}$ are inner automorphisms, $Q\mapsto g_{\alpha\beta}Qg_{\alpha\beta}^{-1}$, by *The Algebra Bundle over a Curved Base*, and the group they generate is $\mathrm{PSL}(2,\mathbb{C})\cong\mathrm{SO}_{+}(1,3)$.

**What this does to a register.** A register *at one point* is a family of idempotents in one fibre, and the holonomy of a loop acts on that family by a Möbius transformation, by *The Fibres Are Not the Qubits*. For $N$ sites the gluing is applied at each point separately — the sites are distinct points of the base, each with its own fibre — so the holonomy acts on the register by the *tensor product* of $N$ Möbius maps, one per factor. The register comes back to itself only if every factor does; the phase it acquires when it does is the sum of the per-site geometric phases.

**The count is unchanged.** $\dim\Lambda W=4^{N}$ and $\dim\Pi_{\mathrm{occ}}\Lambda W=2^{N}$ are dimensions of complex vector spaces attached to the *occupied modes*, and the gluing does not act on them. Curvature changes which register is *called* the register; it does not change how many factors there are, nor their dimensions.

**The physical form of that sentence.** Two nearby copies of the algebra differ by a frame transformation. So the statement "there are a thousand copies of $\mathbb{B}$ close together" is true, and the statement "therefore there are a thousand distinct qubits" needs one more step: the thousand modes must be distinct *modes*, and distinctness of modes is a statement about the one-particle space, not about the points. Points supply a lattice of sites; the modes supply the factors; curvature supplies the gluing between the fibres at those sites.

## The Cutoff, and Why the Reading Needs One

**The finite case is exact.** Everything above holds for a finite mode set: $W$ of finite dimension, $\Lambda W$ of dimension $4^{N}$, the sector of dimension $2^{N}$, the count exact.

**The continuum case is not, and the reason is a theorem.** For a continuum field the local algebras are of type $\mathrm{III}_{1}$, and a type $\mathrm{III}_{1}$ factor has no tensor-product decomposition into local factors: there is no canonical $\mathcal{A}(A)\otimes\mathcal{A}(A_{c})$. The split property gives an approximate factorisation for a region $A$ with a buffer region between $A$ and $A_{c}$, and it is approximate. So "a qubit at each point" has no continuum limit as stated.

**The honest sentence.** The register exists after a mode truncation — a lattice, a finite orbital set, a cutoff. Whether that truncation is physical or effective is a separate question and is not settled here; what is settled is that *some* truncation is required for the sentence "the register is $\bigotimes_i\mathbb{C}^{2}$" to have a referent. Every multi-qubit count in this article is exact at finite $N$ for that reason.

**What survives without a cutoff.** The algebra at each point survives; the states and the channels at each point survive; the reduction over a factor survives wherever a factor has been chosen. What does not survive is the *identification of a point with a factor*, which is the one clause of the proposal that the corpus cannot supply.

## What the Reading Buys

**Three statements, each a consequence of the count.**

1. **Entanglement between sites is a statement about modes.** Two sites are entangled when the state is not a product in the site factorisation; the factorisation is the one supplied by $\Pi_{\mathrm{occ}}$, so the entanglement is defined relative to the truncation. This is the same relativity of factorisation the corpus states for the one-qubit case, carried to $N$ sites.
2. **The reduction over a block of sites has a parameter count.** On a chain the reduction over a block is a reduction over factors, and it discards $d_A^{2}(d_B^{2}-1)$ real parameters with $d_A=2^{m}$ and $d_B=2^{N-m}$ for a block $A$ of $m$ sites and $N-m$ sites outside it, by *Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners*. The count depends on the *dimensions of the two sides of the partition*, not on a boundary length, so it is a statement about the partition and not an area law. The area law is a statement about the entropy $S_A$ and its bound by $\lvert\partial A\rvert\ln 2$; it belongs to the companion, and the two must not be conflated.
3. **The sign is a string, and the string is the price of the plain product.** The graded product of the sector and the plain product of $\bigotimes_i\mathbb{C}^{2}$ differ by the Jordan–Wigner string; that is why a local operator on a chain of fermions is not local in the qubit register without it. This is a statement about the algebra, not about copying, and it is the one place where the vector-space isomorphism of §*The Occupancy Constraint* has a physical cost.

## Limits

The article does not quantise the field, does not choose a vacuum, and does not treat interactions: it is a count of the kinematic arena. It does not claim that the site factorisation is canonical in the continuum, and it states in *The Cutoff* why it is not. It also does not claim that the number of sites is observable; the sites are modes, and the modes are whatever the truncation supplies.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal{B}=P\times_{\mathrm{SO}_{+}(1,3)}\mathbb{B}$ | the algebra bundle, one copy of $\mathbb{B}$ per point |
| $W=\bigoplus_iW_i$ | the one-particle space, $N$ sites of two modes |
| $\Lambda W$ | the antisymmetric algebra, dimension $4^{N}$ |
| $W_i^{\prime}$ | the two-dimensional site occupation label space, spanned by $v_{0,i},v_{1,i}$ |
| $N_i=n_{i,0}+n_{i,1}$ | the occupation number of site $i$, eigenvalues $0,1,2$ |
| $\Pi_{\mathrm{occ}}=\prod_iN_i(2-N_i)$ | the single-occupancy projector |
| $\Pi_{\mathrm{occ}}\Lambda W\cong\bigotimes_i\mathbb{C}^{2}$ | the register, dimension $2^{N}$ |

## Further Reading

- [Atoms Before Qubits: The Single-Occupancy Constraint of the Multi-Qubit Register](atoms-before-qubits-the-multi-qubit-register.html). The sector, its projector and its dimensions.
- [The Fibres Are Not the Qubits: Why a Bundle of Algebras Carries No Multi-Qubit Register](the-fibres-are-not-the-multi-qubit-register.html). Registers as choices, holonomy, and the reduction to the Borel.
- [The Algebra Bundle over a Curved Base](the-algebra-bundle-over-a-curved-base.html). One copy per point, and the inner automorphisms that glue them.
- [The Chain Algebra Is the Multi-Qubit Algebra](the-chain-algebra-is-the-multi-qubit-algebra.html). $\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C})$ and the central element.
- [Registers of Two-Level Factors: Peirce Families and the Partial Trace as a Sum of Corners](../articles_maths/registers-of-two-level-factors-peirce-families-and-the-partial-trace-as-a-sum-of-corners.html). The count discarded by a reduction over a block of sites.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The two-site case in full, the entropy and its area-law bound.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](../articles_maths/biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
