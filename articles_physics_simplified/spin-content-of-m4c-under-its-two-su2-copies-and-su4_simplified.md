# __Spin Content of $M_4(\mathbb{C})$ Under Its Two $\mathrm{SU}(2)$ Copies and $\mathrm{SU}(4)$: Label $2$ Names a Composite, Label $\tfrac32$ Names a Module (simplified)__

----> <a href="../articles_physics/spin-content-of-m4c-under-its-two-su2-copies-and-su4.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spins $0,1,2,3$ and the module label $\tfrac32$ reported on $M_4(\mathbb{C})$ belong to the principal copy of $\mathrm{SU}(2)$ — a subalgebra of $\mathfrak{su}(4)$ that this corpus does not gauge — so no field of this corpus carries spin $\tfrac32$; the carriers of $\mathbb{B}$ come only from the two actions the unit quaternions exert on the algebra itself, and their spins are $0$, $\tfrac12$ and $1$.

## The Load-Bearing Ideas

### 1. A spin is read from a pair, a group and a space

A spin is not a property of a space; it is a property of a pair, a group and a space, and the number is the highest weight of the representation. The same space carries different spins under different groups, and a number quoted without its group is a number half read. So the same four complex dimensions carry spin $\tfrac32$ in one row and spin $\tfrac12$ twice in another, and that is not a contradiction — it is the rule applied twice. The check that separates the rows: the principal diagonal generator has the spectrum $\{\tfrac32,\tfrac12,-\tfrac12,-\tfrac32\}$, four distinct weights; left multiplication by the Hermitian generator $\sigma_z/2$ has $\{\tfrac12,\tfrac12,-\tfrac12,-\tfrac12\}$, two weights twice — both generators are traceless and Hermitian, so no unitary change of basis carries one to the other, and the two copies are genuinely different subgroups and not one subgroup in two bases.

### 2. The roster: three carriers, and a carrier is not its closure

$\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ is the algebra of fields: four complex dimensions, eight real. Its carriers are the state spaces of the three spins, of *real* dimensions $1$, $2$ and $3$: the line $\mathbb{R}e_t$ (spin $0$, trivial action), the plane $\Sigma(\vec{u})=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec{u})$ (spin $\tfrac12$, left multiplication about its own axis), and the vector part $\mathfrak{k}$ (spin $1$, conjugation). The identity $2s+1=\dim_{\mathbb{R}}$ holds on the carrier column, and only there. A carrier is not its closure, and the two are counted differently: the smallest invariant subspace containing a carrier is a closure, of complex dimension $2s+1$ and real dimension $2(2s+1)$ — the centre $\mathbb{C}e_t$ closes the line, the spinor space $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ closes the plane, and the anti-Hermitian space $\mathbb{B}_\Phi$ closes the vector part. So $2s+1$ is one number read twice, the real dimension of the carrier and the complex dimension of its closure, and every count says which column it counts.

The ambient operator algebra $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$ has sixteen complex dimensions and holds the operators on $\mathbb{B}$; it carries no biquaternion name, no carrier, and is never the algebra of a field — its spin content is a statement about operators. The gauge group $\mathrm{SU}(4)$ is the group of unitary $4\times4$ matrices of determinant one, real dimension $15$, acting on the ambient algebra by conjugation.

### 3. Three rows, one algebra, three groups

| copy | dimension | module | operator algebra |
|---|---|---|---|
| principal $\operatorname{Sym}^3$ | $3$ | $V_{3/2}$, dim $4$ | $V_3\oplus V_2\oplus V_1\oplus V_0$, $7+5+3+1$ |
| rotor, left multiplication | $3$ | $V_{1/2}\oplus V_{1/2}$, dim $2+2$ | $4V_1\oplus4V_0$, $4\cdot3+4\cdot1$ |
| $\mathrm{SU}(4)$ | $15$ | $\mathbf{4}$ | $\mathbf{1}\oplus\mathbf{15}$, $1+15$ |

The principal copy is the image of $\operatorname{Sym}^3$ of the defining two-dimensional module, so its matrices are the spin-$\tfrac32$ matrices on $\mathbb{C}^4$, with diagonal generator $\operatorname{diag}(\tfrac32,\tfrac12,-\tfrac12,-\tfrac32)$; under conjugation its Casimir has spectrum $0,2,6,12$ with multiplicities $1,3,5,7$, that is $j(j+1)$ at $j=0,1,2,3$ in dimensions $2j+1$. The rotor copy is left multiplication by the unit elements, which splits $\mathbb{B}=S_+\oplus S_-$ into two minimal left ideals of two complex dimensions each and acts as $\operatorname{diag}(u,u)$ with $u\in\mathrm{SU}(2)$; on the module the Casimir is $\tfrac34$ on all four states, and on the operator algebra it cuts the sixteen into $4V_1\oplus4V_0$ — eigenvalue $2$ on twelve states and $0$ on four, four triplets and four singlets, no half-integer piece anywhere. The splitting into $S_\pm$ is a frame — the minimal left ideals form a projective line $\mathbb{CP}^1$ and the axis $\vec{u}$ selects one pair — while the module type $V_{1/2}\oplus V_{1/2}$ does not depend on the axis. $\mathrm{SU}(4)$ under conjugation gives $\mathbb{C}\mathrm{I}\oplus\mathfrak{sl}_4$, dimensions $1+15$, and no spin at all: the fifteen is irreducible for the group that defines it, and its irreps $\mathbf{4}$, $\overline{\mathbf{4}}$, $\mathbf{15}$, $\mathbf{6}$, $\mathbf{10}$ are none of them a spin. The list $7+5+3+1$ is the principal row's, not the algebra's; the rotor row is the reading this corpus's own carriers come from, and no article of the block gauges the principal copy or writes a field on it.

### 4. Why no carrier of spin $\tfrac32$ — and the careful form of the no-go

A carrier of spin $\tfrac32$ would have $2s+1=4$ states, so its closure would be an invariant subspace of $\mathbb{B}$ of complex dimension $4$ irreducible under the actions that define carriers; the test is a count, and it is arithmetic. Left multiplication gives invariant subspaces of complex dimension $0$, $2$ and $4$ — a minimal left ideal and the whole algebra — and the dimension $4$ occurs once, is $\mathbb{B}$ itself, and is reducible as $S_+\oplus S_-$. Conjugation gives $0$, $1$, $3$ and $4$: the centre, the traceless part, the two together, the whole; the dimension $4$ is again $\mathbb{B}$, reducible as $Z\oplus V$. Under either product action no invariant subspace of $\mathbb{B}$ of complex dimension $4$ is irreducible — the corpus's own count is that the three carriers would need $1+2+3=6$ dimensions inside one structure, but $\dim_{\mathbb{C}}\mathbb{B}=4$.

The careless form of the no-go would be false: the principal copy does make $\mathbb{B}$ irreducible of complex dimension $4$, carrying $\mathbb{B}\cong V_{3/2}$ by left multiplication, so under *that* group an irreducible four-dimensional object exists and the label $\tfrac32$ is real. What disqualifies it is provenance, not existence: the rotor copy and conjugation are actions of the unit quaternions on the algebra itself, read off the $\mathbb{H}$ factor of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with nothing added — left multiplication is the $\mathbb{H}$-module action, conjugation the adjoint action of the unit group; the principal copy is a representation-theoretic construction on a chosen carrier space, the image of $\operatorname{Sym}^3$ of a two-dimensional module, and to write it as matrices on $\mathbb{B}$ one must first identify $\mathbb{B}$ with $\operatorname{Sym}^3$ — a choice of spinor structure the product does not supply, so different identifications give conjugate copies and the subgroup is canonical only up to conjugacy. Both are embeddings of $\mathrm{SU}(2)$ into $\mathrm{SU}(4)$; the distinction is not the existence of an embedding but its provenance. So $\mathbb{B}$ carries the label $\tfrac32$ for a group this block does not use, and no carrier of that label for the groups that define carriers — the boundary is the corpus's and not the algebra's: a different theory could gauge the principal copy and write a spin-$\tfrac32$ field, and the Rarita–Schwinger article is the note on the field such a theory would need.

Why the half-integer at order two misleads: at $n=2$ the module is itself a minimal left ideal — $M_2(\mathbb{C})=\mathbb{B}$, and its minimal left ideal is $\mathbb{C}^2=V_{1/2}$ — so the label looks like a subspace label because the module coincides with the closure $S_\pm$; at $n=4$ the module is an object of the operator algebra, a minimal left ideal of $M_4(\mathbb{C})$, and not of the carrier space $\mathbb{B}$, which does not grow when the order of the operator algebra grows.

### 5. A branching is not a content

| $\mathrm{SU}(4)$ irrep | dimension | restriction to the principal copy |
|---|---|---|
| $\mathbf{4}$ | $4$ | $V_{3/2}$ |
| $\mathbf{15}$ | $15$ | $V_3\oplus V_2\oplus V_1$, i.e. $7+5+3$ |
| $\mathbf{1}$ | $1$ | $V_0$ |

The quartet is irreducible for $\mathrm{SU}(4)$ and the principal copy is a subalgebra, so the restriction is the whole space and the label is $\tfrac32$ by the module's dimension, $2\cdot\tfrac32+1=4$ — nothing is postulated. The adjoint's branch has no spin-zero piece — the Casimir restricted to the traceless part has spectrum $2,6,12$ with multiplicities $3,5,7$ — which is consistent with the block's scalar being a separate matrix field and not a component of the connection; a check on the reading, not a derivation of the scalar. The quartet is used as the index space of the stage doublet $\Delta_R\in(\mathbf{4},\mathbf{1},\mathbf{2})$, and of the fermion fundamental; its physical spin is zero in the first use and $\tfrac12$ in the second, while the scalar of the block is the separate Hermitian matrix $\Xi\in\mathbf{15}\oplus\mathbf1$, and the label $\tfrac32$ is what it carries for a subalgebra no field is written on. The warning: $15=7+5+3$ says one irreducible multiplet is seen by a smaller group as three pieces; it does not say the fifteen are three multiplets, nor that the block has spin-$2$ and spin-$3$ fields — the fifteen are fifteen connection components on the vector carrier, and their physical spin is one, fifteen times over.

### 6. The two numbers above one, and the imported field

Spin two is two different objects with one dimension: the graviton's carrier is the symmetric trace-free square of the material vector, $(V\odot V)_{\mathrm{sym}}=0\oplus2$ with $6=1+5$; the principal copy's $V_2$ is the alternating square of the module with its singlet removed, $\Lambda^2V_{3/2}=V_2\oplus V_0$ with $6=5+1$ — both split a six as $5+1$, and they split different sixes. One is a subspace of the operator algebra, the other a product of the field algebra, and no map between them is asserted anywhere; the graviton is spin two as a composite, whose carrier is a product of two vector carriers, so spin two is above the roster without contradicting it, and *no fourth* is a statement about fundamental carriers. Spin three has no counterpart: $V_3$ has complex dimension $7$, occurs nowhere in the physics of this block, and the honest statement is that it has no physical interpretation at all. The one object of the right shape is the Rarita–Schwinger field, a product and not a carrier: $S\otimes V=(\tfrac32)\oplus(\tfrac12)$ with $6=4+2$, the Casimir taking $\tfrac{15}{4}$ on four states and $\tfrac34$ on two, and a constraint removes the spin-$\tfrac12$ piece — its equation is imported and its carrier is a product.

The numeral four occurs in four unrelated places: the $\mathbf{4}$ of $\mathrm{SU}(4)$ (the quartet of lines, complex dimension four); $V_{3/2}$ of the principal copy (the module, four); the carrier basis $e_t,\vec{e}_x,\vec{e}_y,\vec{e}_z$ (the centre and the traceless part, $1+3$ complex); and the count $4=4$ of the Goldstone bookkeeping (four degrees of freedom across the restructuring, not a dimension of a space at all). The first two are one space read under two groups; merging any two produces a false sentence — *the quartet is the module, so the scalar is a spin-$\tfrac32$ field* merges the first two; *the quartet has four real components, so it holds a spin-$\tfrac32$ state* merges the second and third — and each is refuted by naming the group or the reality of the four.

## What This Article Does Not Say

- Nothing forbids a different theory from gauging the principal copy; that theory would be a different one. The absence of a spin-$\tfrac32$ field is a boundary of the corpus, not a gap in the writing: the algebra has the object and the corpus declines the gauge group that would make it a carrier.
- The decomposition is the mathematical corpus's, quoted and recomputed, not re-proved; the Rarita–Schwinger quantisation is a separate article; and nothing here uses the restructuring, so this is a statement about the unbroken phase.

## Five-Sentence Summary

1. A spin is a property of a group together with a space, so the same $\mathbb{C}^4$ carries $\tfrac32$ under the principal copy and $\tfrac12\oplus\tfrac12$ under the rotor copy, and the differing spectra of the two Hermitian generators show the copies are not conjugate.
2. The carriers of $\mathbb{B}$ are the line, the plane and the vector part, of real dimensions $1$, $2$, $3$, with closures the centre, the spinor spaces and the traceless part of complex dimensions $1$, $2$, $3$; $2s+1$ is one number read twice.
3. Three groups on sixteen complex dimensions give three lists — $7+5+3+1$ with $V_{3/2}$ from the principal copy, $V_{1/2}\oplus V_{1/2}$ with $4V_1\oplus4V_0$ from the rotor copy, and $1+15$ from $\mathrm{SU}(4)$ — and the corpus's carriers come from the rotor row.
4. No carrier of spin $\tfrac32$ exists because the only invariant four-dimensional space of $\mathbb{B}$ is $\mathbb{B}$ itself, reducible under both product actions, and the principal copy's irreducible four is a construction requiring a chosen spinor structure rather than an action of the unit quaternions.
5. Spin two above the roster is the graviton's composite carrier, a different six from the principal copy's $V_2$, spin three has no counterpart at all, and the branch $15=7+5+3$ is a branching, not a content.

## One-Sentence Version

The labels $0,1,2,3$ and $\tfrac32$ belong to the principal copy of $\mathrm{SU}(2)$, which this corpus does not gauge, so the only carriers are the line, plane and vector part of $\mathbb{B}$ with spins $0$, $\tfrac12$, $1$; and the numbers above one name composites and imported products rather than a fourth fundamental carrier.

## What This Simplification Omits

- The introduction's map of what the article separates and its boundaries, the full derivation of the rotor copy's basis, the three objections to the no-go and their answers (kept in condensed form), the section on what the block uses from the operator algebra, the twenty-row checks table, and the summary, notation table and further reading.

Kept: the pair/group/space rule with the spectral check; the roster with carrier-versus-closure; the three-row table with all Casimir spectra; the no-go in its careful provenance form with the order-two misleading case; the branching table, the used quartet and the branching-not-content warning; spin two's two sixes, spin three's absence, the Rarita–Schwinger count, and the numeral four in its four places.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
