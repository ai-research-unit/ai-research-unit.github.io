# __The Centraliser, the Complement, and the Index: Dimension Falls at a Breaking, Rank Rises at an Arrival (simplified)__

----> <a href="../articles_physics/the-centraliser-the-complement-and-the-index-dimension-and-rank.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A restructuring does two opposite things at once and they are not two mechanisms: a breaking lowers the dimension and holds the rank, an arrival raises the rank beside the algebra, and the two are compatible because they act on different objects — the first on the algebra, the second on the representation the condensate carries. This is the vocabulary of the primordial $\mathrm{SU}(4)$ model's recovery of the Standard Model: the breaking gives $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, the arrival of the right triplet on the stage doublet's right index gives $\mathrm{SU}(2)_R$ and the separate chiral assumption gives $\mathrm{SU}(2)_L$ (rank $3\to5$), hypercharge $Y=T_{3R}+\tfrac12(B-L)$ gives the Standard Model (rank four), and the electroweak vacuum at $v$ gives rank three. The rank lemma forbids only a single breaking inside $\mathfrak{su}(4)$ from reaching that endpoint; it does not deny the recovery.

$$
\text{a subgroup that leaves: dimension falls, rank does not rise;}\qquad \text{an index that arrives: rank rises, and no subgroup was involved.}
$$

The process has one name, vacuum restructuring: a rank-preserving breaking plus a rank-raising arrival, at one vacuum and one scale. The name is needed because "symmetry breaking" names the first operation and stops: no breaking inside an algebra raises the rank, and the weak pair needs the rank raised — a name for this process must cover a loss and an acquisition at once, and *breaking* is a verb of loss. The other candidates fail too: *phase transition* asserts a temperature, a potential and an order, none of which the corpus derives; *condensation* names a mechanism, and a condensate is a number times a direction and cannot raise a rank; *emergence* asserts a composite spectrum, which the charge theorem forbids; *duplication* asserts a copy of a factor of the algebra, and the copy is of the representation; *reorganisation* asserts rearrangement, and nothing is rearranged — nine directions stay, six are eaten, six arrive.

## The Load-Bearing Ideas

### 1. The three operations, and what each requires

| operation | object it acts on | what must be true | example in this model |
| --- | --- | --- | --- |
| survives | a subalgebra | the vacuum is annihilated by it | the strong group, $\mathrm{SU}(3)_c$ |
| breaks | a complement | the vacuum does not commute with it | the sextet, $\mathfrak{m}$ |
| arrives | a factor | the restructuring carries an index | $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ |

The three are not degrees of the same process: *survives* and *breaks* are statements about a single algebra and a single vacuum, the vacuum splitting the algebra into a centraliser and a complement — both decided by one computation, $[iD,\cdot\,]$, with $iD$ the direction the vacuum picks — and both therefore reversible in principle, since a different vacuum gives a different split. Arrives is different: it does not say which piece of the algebra survives but that the list of factors has grown, and no computation on $\mathfrak{su}(4)$ alone can produce it, because the list of factors before the restructuring has no weak entries to preserve or destroy.

Hence three false phrasings: "the weak force survives as a subalgebra", "the weak force emerges from the debris", "the weak force is the complement of the strong group" — all three are phrased in a vocabulary that cannot express arrival, and all three are false for that reason before any calculation is done.

### 2. The rank account: downward inside, free across

$$
\operatorname{rank}\bigl(\text{subalgebra}\bigr)\ \le\ \operatorname{rank}\bigl(\text{algebra}\bigr),\qquad \operatorname{rank}(G\times H)=\operatorname{rank}G+\operatorname{rank}H .
$$

Inside one algebra rank is monotone, because a torus of a subalgebra lies in a torus of the algebra; across independent factors rank is additive, because a maximal torus of $G\times H$ is a torus of $G$ times a torus of $H$. The first line forbids the weak force inside $\mathrm{SU}(4)$; the second forbids nothing, because it is not a statement about inclusion — a construction using only the first line will fail, one using the second will succeed if and only if it can produce the factors as separate factors.

| step | operation | rank |
| --- | --- | --- |
| start | $\mathrm{SU}(4)$ | $3$ |
| breaks | $\mathrm{SU}(4)\to\mathrm{SU}(3)\times\mathrm{U}(1)$ | $3$, unchanged: $2+1$ |
| arrives | $\times\,\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ | $3+1+1=5$ |

The middle row is why the first row's number never changes: a rank-preserving breaking followed by an arrival of two ranks — no step breaks the lemma, and the endpoint has rank five.

### 3. The obstruction, in its sharpest form

> Theorem. There is no $g\in\mathrm{SU}(4)$ and no subspace $\mathfrak{h}$ of $\mathfrak{su}(4)$ with $\operatorname{Ad}_g\mathfrak{m}=\mathfrak{h}$ and $\mathfrak{h}$ closed under brackets of dimension $6$ — in particular, $\mathfrak{so}(4)$ is not a conjugate of the sextet.

Step one: conjugation preserves brackets, $[gXg^{-1},gYg^{-1}]=g[X,Y]g^{-1}$; so $\operatorname{Ad}_g([\mathfrak{a},\mathfrak{a}])=[\operatorname{Ad}_g\mathfrak{a},\operatorname{Ad}_g\mathfrak{a}]$ and the dimension of the bracket span is an invariant of the orbit. Step two: the invariant differs —

$$
\dim[\mathfrak{m},\mathfrak{m}]=9\ \ (\text{it is all of }\mathfrak{u}(3)),\qquad \dim[\mathfrak{so}(4),\mathfrak{so}(4)]=6\ \ (\text{it is all of }\mathfrak{so}(4)),
$$

nine is not six, so the two subspaces lie on different orbits.

Why the number nine matters: the sextet's brackets close on the *strong* force and on nothing else, so the sextet is not a reservoir of weak directions but a reservoir of adjoint directions — its own algebra regenerates what the strong group already is. In one sentence: a closed set can only be carried to a closed set, and the sextet's closure is nine-dimensional while any six-dimensional closed set's closure is six-dimensional — a dimension count on a closure, which is why it survives every change of basis, ordering and dynamics.

### 4. Four dimensions that describe the relation

$$
\dim\mathfrak{u}(3)=9,\qquad \dim\mathfrak{s}\bigl(\mathfrak{u}(2)\oplus\mathfrak{u}(2)\bigr)=7,\qquad \dim\bigl(\mathfrak{u}(3)+\mathfrak{s}\bigr)=12,
$$

| quantity | value | what it is |
| --- | --- | --- |
| $\dim\mathfrak{u}(3)$ | $9$ | the spatial block plus $B-L$ |
| $\dim\mathfrak{s}(\mathfrak{u}(2)\oplus\mathfrak{u}(2))$ | $7$ | weak pair plus $B-L$ |
| their span | $12$ | $9+7-4$ |
| their intersection | $4$ | $\operatorname{span}\{A_{xy},A_{xz},A_{yz},iD\}$ |
| their Lie closure | $15$ | all of $\mathfrak{su}(4)$ |
| the closure defect | $3$ | the span misses three directions of the fifteen |

The intersection is the three group rotation planes plus $B-L$: what the strong group and the weak pair share, in this basis, is the rotation part of the block and the abelian direction, and nothing else. Twelve plus brackets gives fifteen — the two readings generate the algebra between them, which is the algebraic reason they cannot both be exact, since a vacuum annihilated by both would be annihilated by all fifteen generators and $\mathfrak{su}(4)$ is simple. And the three directions in neither are the ones carrying leptoquark content, which is why the weak planes, containing leptoquark components, are not available as factors of the surviving algebra.

### 5. Why six keeps appearing, and why that is the trap

$$
\underbrace{15}_{\mathfrak{su}(4)}=\underbrace{9}_{\mathfrak{u}(3)}+\underbrace{6}_{\mathfrak{m}},\qquad \underbrace{15}_{\text{endpoint}}=\underbrace{9}_{\mathfrak{su}(3)_c\oplus\mathfrak{u}(1)_{B-L}}+\underbrace{3+3}_{6}
$$

The same fifteen, the same nine, the same six, split two ways: in the first the six is a complement and is not closed, in the second the six is two factors and is closed — the numbers agree and the algebra does not, which is exactly the configuration that produces a plausible and wrong story.

The wrong story costs nothing to write, because the reader supplies the missing step — that the six can be rearranged into the six — and that step is the one the theorem forbids. The correction is not pedantry: the two splits differ measurably, the first having a six-dimensional subspace whose brackets span nine and the second a six-dimensional subalgebra whose brackets span six — a prediction that depends on the sextet's brackets is a prediction about the first split, and nothing in it knows about the second. Equal dimension is not equal structure: nine plus six open is $\mathfrak{su}(4)$, nine plus three plus three closed is the world after the restructuring, and the difference between the two sixes is closure.

### 6. What an index is, and why only an index can arrive

At a restructuring a theory has four kinds of object: a vacuum, a condensate, a scalar multiplet and a set of couplings. A vacuum cannot carry a factor — it is a point of a coset, and choosing a point removes symmetry, never adds a group. A condensate cannot, by itself: it is a number times a direction, and a direction is annihilated or not annihilated, with no third option. A coupling cannot: it is a number multiplying an invariant, and an invariant is built from the groups that already exist. A scalar multiplet can, and only a multiplet can: a multiplet is specified by its indices, and an index names a space on which a group acts — when a multiplet appears in the spectrum carrying an index, a factor exists whether or not anyone has written it down.

That is the precise content of "arrives with the index": the weak force is not manufactured, it was never absent from the representation theory, only from the algebra; the restructuring makes the index dynamical by making its scalar condense. And it is why the word is "index" and not "sector": a new sector would be new fields with new couplings — a new group, a new scale, a new dynamics — whereas an index is a property of a field the model already has.

"Emergent" was the wrong word for two reasons: it presupposed a composite — an emergent symmetry is a symmetry of a composite spectrum, requiring bound states, and this model has none, the charge theorem and the confinement-scale theorem forbidding the composites needed — and it described the wrong direction, since emergence says the group appears from below out of constituents, whereas here it appears from the side out of the representation of one field, the rank rising by two while the constituents stay put. "Arrives" is weaker than "emergent" and it is the weaker claim that is true: the factor is there because the index is there, and the index is there because the restructuring's scalar is a doublet.

## The Ledger, Side by Side

| | the breaking | the birth |
| --- | --- | --- |
| object acted on | the algebra $\mathfrak{su}(4)$ | the representation of $\Xi$ |
| operation | centraliser of $iD$ | the $\mathbf{2}$ index |
| rank change | $3\to3$ | $3\to5$ |
| dimension change | $15\to9$ | $9\to15$ |
| what is removed | six directions | nothing |
| what is added | nothing | six directions, in three plus three |
| what it costs | six vectors at $32v^2$ | one postulated representation |

The breaking removes six directions and the birth adds six, at different scales, by different mechanisms, with different statuses — a reader who conflates them concludes that the restructuring does nothing, and a reader who keeps them apart sees the whole structure in two lines. Any claim assigning the weak force a rank inside $\mathfrak{su}(4)$ contradicts the lemma; any claim assigning it a rank beside $\mathfrak{su}(4)$ is compatible with everything here, and there is no third possibility.

## Five-Sentence Summary

1. Inside an algebra rank is monotone downwards and across factors it is additive, so no subgroup of $\mathrm{SU}(4)$ can hold the weak pair and a factor beside it can.
2. The restructuring's breaking is rank-preserving, $3\to3$ and $15\to9$, while its arrival is rank-raising, $3\to5$ and $9\to15$.
3. The sextet cannot be conjugated into a six-dimensional closed subalgebra, because its brackets span nine dimensions against six, a dimension count on a closure.
4. The two maximal-rank readings share four dimensions, span twelve and close on all fifteen, so one vacuum cannot keep both.
5. Only a scalar multiplet, through its index, can bring a factor, which makes the weak force an arrival rather than an emergence.

## One-Sentence Version

A single vacuum both lowers the dimension of the algebra it breaks and raises the rank of the factor list through an index, and the two are separate operations on separate objects — which is why the weak force arrives rather than emerges and why the sextet can never be rearranged into it.

## What This Simplification Omits

- The two proof-end steps' full bookkeeping, the checks table, the "distinctions easy to lose" list, the summary, the notation table and further reading; the position and "not established" paragraphs; the dynamics question of whether the index arrives with or is required by the condensation, which the article states and refuses to answer.

Kept: both boxed statements; the process name with all five rejected alternatives and their reasons; the three-operation table with the single computation $[iD,\cdot\,]$; the three false phrasings; the two rank formulas; the three-step rank table; the obstruction theorem with its two-step proof and both closure dimensions; the nine-matters reading; the four-dimension display and six-row table with the intersection, closure and defect readings; the two splits of fifteen; the equal-dimension warning and its measurable consequence; the four candidate objects and why only a multiplet works; the index-not-sector distinction; both reasons "emergent" fails; the breaking-versus-birth ledger with $32v^2$ and the one postulated representation; and the exhaustiveness remark.
