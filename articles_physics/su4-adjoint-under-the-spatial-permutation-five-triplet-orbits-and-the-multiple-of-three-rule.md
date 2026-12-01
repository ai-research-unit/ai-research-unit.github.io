# __$\mathrm{SU}(4)$ Adjoint Under the Spatial Permutation: Five Triplet Orbits and the Multiple-of-Three Rule for Boson Decompositions__

----> <a href="../articles_physics_simplified/su4-adjoint-under-the-spatial-permutation-five-triplet-orbits-and-the-multiple-of-three-rule_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Which decompositions of the fifteen bosons are structural, and which are bookkeeping? The answer is settled by one test, and the test is not a matter of taste.

**The test.** The lepton line is declared and the declaration is fixed at every scale. What remains is a symmetry the theory never uses up: the three spatial lines $x,y,z$ are interchangeable, and every statement about the fifteen must survive their permutation. A decomposition that moves when two spatial lines are swapped is not a decomposition of the object; it is a decomposition of one frame.

$$
\boxed{\ 15=3+3+3+3+3\ \text{under }S_3;\qquad \text{so every stable part is a multiple of }3\ }
$$

**The claim.** The fifteen carry exactly five orbits of three directions each. A group of bosons that is stable under the permutation of $x,y,z$ is a union of those orbits, hence has size $0,3,6,9,12$ or $15$. A census of the fifteen that contains a group of size $1$, $2$, $4$ or $8$ is not a census of the fifteen. The split $1+2+4+8$ fails four times over, and one of the failures is fatal on its own.

The scope, stated at the outset. The fifteen are counted as **directions**, one representative per pair $\pm A_{jk}$, because that is what a boson census counts: a direction of the algebra, not a vector in a module. The rule below is a rule about partitions of the fifteen directions into named groups. It is not a claim that the representation has no one- or two-dimensional invariant subspaces — it has both, and §*Two Notions* separates the two statements so that neither is mistaken for the other.

## The Action

The carrier is four lines, $(t,x,y,z)$, and $t$ is the lepton line by declaration. The group $S_3$ permutes $(x,y,z)$ and fixes $t$.

The permutation acts by conjugation. With $P_{\sigma}$ the permutation matrix of $\sigma$,

$$
P_{\sigma}E_{jk}P_{\sigma}^{-1}=E_{\sigma(j)\sigma(k)} .
$$

Conjugation by a real permutation matrix preserves the two kinds of plane. A real antisymmetric plane stays real and antisymmetric; an imaginary symmetric plane stays imaginary and symmetric. So the $A$-planes permute among $A$-planes and the $S$-planes among $S$-planes, and the symmetry never mixes the two kinds.

One sign has to be tracked, and it is the whole subtlety of the section. Write the planes with ordered indices,

$$
A_{jk}=E_{jk}-E_{kj},\qquad iS_{jk}=i\bigl(E_{jk}+E_{kj}\bigr),\qquad j<k .
$$

A permutation that reverses the order of a pair sends $A_{jk}$ to $A_{kj}=-A_{jk}$ **while leaving $iS_{jk}$ fixed**, because the symmetric plane does not know the order. The antisymmetric planes change sign on an odd permutation and the symmetric ones do not, and this single asymmetry is what §*The Character* finds in the representation.

The three diagonals are one orbit. With $M_{j}=E_{jj}-E_{tt}$,

$$
P_{\sigma}M_{j}P_{\sigma}^{-1}=M_{\sigma(j)},
$$

and the three are independent because the temporal entry absorbs the trace. That is what the fourth line buys: with three lines the traceless diagonals are dependent, and $t$ is what makes them a genuine triplet.

| orbit | directions | count |
|---|---|---|
| mixed $A$ | $A_{tx}$, $A_{ty}$, $A_{tz}$ | $3$ |
| mixed $S$ | $iS_{tx}$, $iS_{ty}$, $iS_{tz}$ | $3$ |
| spatial $A$ | $A_{xy}$, $A_{xz}$, $A_{yz}$ | $3$ |
| spatial $S$ | $iS_{xy}$, $iS_{xz}$, $iS_{yz}$ | $3$ |
| diagonal | $M_{x}$, $M_{y}$, $M_{z}$ | $3$ |

## The Five Orbits

Each orbit is stable: the permutation maps it to itself, and it does so transitively. Each member names one spatial line, or one pair, and the symmetry moves it to the others of its kind.

| orbit | stability | module spanned |
|---|---|---|
| mixed $A$ | maps to itself | $\mathbf 1\oplus\mathbf 2$ |
| mixed $S$ | maps to itself | $\mathbf 1\oplus\mathbf 2$ |
| spatial $A$ | maps to itself, with signs | $\mathbf 1'\oplus\mathbf 2$ |
| spatial $S$ | maps to itself | $\mathbf 1\oplus\mathbf 2$ |
| diagonal | maps to itself | $\mathbf 1\oplus\mathbf 2$ |

Four orbits behave alike and one does not. The mixed planes touch the temporal line, which is fixed, so no transposition reverses their index order; the spatial $S$ orbit is symmetric, so order cannot matter; the diagonal orbit is permuted with no sign. The spatial $A$ orbit is the exception: swap $y$ and $z$ and $A_{yz}$ goes to $-A_{yz}$, so the permutation acts on that triplet as the product of a sign with a permutation. That is why its module is $\mathbf 1'\oplus\mathbf 2$ and not $\mathbf 1\oplus\mathbf 2$.

## The Character

The character is computed by counting, and every number below is a count of directions.

| class | fixed directions | character |
|---|---|---|
| identity | all fifteen | $15$ |
| a transposition, say $y\leftrightarrow z$ | $A_{tx}$, $iS_{tx}$, $M_{x}$, $A_{yz}$ with a minus, $iS_{yz}$ | $1+1+1-1+1=3$ |
| a three-cycle $x\to y\to z$ | none: every orbit is a single cycle | $0$ |

The transposition's count is worth reading slowly. Three directions are fixed outright — the two mixed planes on the untouched line and the diagonal on it — the symmetric spatial plane of the swapped pair is fixed, and the antisymmetric plane of the swapped pair is fixed with a minus sign, which contributes $-1$. Four plus one minus one is three. A count that forgets the minus gives five and is wrong; the sign is the same asymmetry that made the spatial $A$ orbit $\mathbf 1'\oplus\mathbf 2$.

The multiplicities follow from the three irreducible characters $\mathbf 1=(1,1,1)$, $\mathbf 1'=(1,-1,1)$, $\mathbf 2=(2,0,-1)$, with class sizes $1,3,2$:

$$
m_{\mathbf 1}=\tfrac{1}{6}\bigl(15+3\cdot3+2\cdot0\bigr)=4,\qquad
m_{\mathbf 1'}=\tfrac{1}{6}\bigl(15-3\cdot3+2\cdot0\bigr)=1,\qquad
m_{\mathbf 2}=\tfrac{1}{6}\bigl(15\cdot2\bigr)=5,
$$

so

$$
\mathbf{15}=4\cdot\mathbf 1\oplus\mathbf 1'\oplus\mathbf 2\oplus 5\cdot\mathbf 2,\qquad 4+1+10=15 .
$$

This confirms the decomposition the frame article states, and it locates the one term that article does not localise: the $\mathbf 1'$ is carried by the antisymmetric spatial orbit, and by no other. The five orbits contribute $5\cdot\mathbf 2$ between them — one standard doublet each — and four of them contribute a $\mathbf 1$ apiece.

Five orbits and four trivial summands are not in conflict, and the difference is the sign. An orbit contributes an invariant direction exactly when the permutation acts on it without a sign; the antisymmetric spatial orbit does not, and contributes $\mathbf 1'$ instead. So the count of stable three-element sets is five, the trivial multiplicity is four, and the missing one is accounted for by name.

## The Rule

A group of directions is stable only if the permutation maps it to itself. Every orbit of the action on the fifteen has size three, so a stable group is a union of orbits and

$$
\lvert S\rvert\in\{0,\,3,\,6,\,9,\,12,\,15\}.
$$

This is arithmetic, not physics. No coupling, no vacuum and no coefficient enters it; it is a statement about what the symmetry of the carrier permits a part of the fifteen to be. There are $2^{5}=32$ stable groups and exactly six stable sizes.

### The Splits That Exist

| split | what it separates | orbits used |
|---|---|---|
| $15$ | the whole adjoint | five |
| $12+3$ | the twelve planes from the three Cartan directions | four and one |
| $9+6$ | the nine that fix the declared line from the six that move it | three and two |
| $9+3+3$ | the nine, then the two plane types among the spatial three | three, one, one |
| $6+6+3$ | mixed from spatial from Cartan | two, two, one |
| $3+3+3+3+3$ | the orbits themselves, one type each | five |

Every entry is a union of the five orbits, and the list is complete. The two splits that name something are $9+6$ and $12+3$: the nine is the stabiliser of the declared line, the six is its complement, the twelve are the roots and the three are the Cartan.

## What the Rule Excludes

### Sizes One, Two, Four and Eight

No group of one, two, four or eight directions is stable. The reason is the orbit list and nothing else: a union of three-element orbits has a size divisible by three.

The eight is the case that looks structural and is not. The octet of the unbroken reading is the six spatial planes together with two of the three diagonals. The six are two orbits and are stable; the two are one half of the diagonal orbit, and which two survive is the frame's decision. Omit a different line and the octet changes. This is the arithmetic form of the sentence in [The Symmetry Group SU(3) of the Strong Force](the-symmetry-group-su3-of-the-strong-force.html), that writing the fifteen as an octet beside an abelian direction names a degeneration of the fifteen at one value of the frame's own parameter: $8\not\equiv0\pmod 3$.

So the octet is not a part of the fifteen at any scale. Below $M_{\mathrm{VR}}$ the octet is a multiplet of a subgroup, which is a different object with a different owner, and the distinction is drawn in [Classification of the Bosons in the Primordial Model](classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy.html).

### $1+2+4+8$

The split $15=1+2+4+8$ fails four times, and no repair reaches the first failure.

First, no part is stable. Sizes $1$, $2$, $4$, $8$ are each impossible as a group of directions.

Second, the parts do not belong to one ledger. The $8$ of that sum is a count of real entries in a $2\times2$ Yukawa matrix — a fermion coupling — and the fifteen is a count of bosonic generators. A fermion-sector count cannot be a part of a boson-generator dimension, and the equality of the two totals is a coincidence of bookkeeping.

Third, the total is not invariant. The Yukawa tie $y'=\tfrac14y$ removes six Yukawa numbers and takes the parameter total from $15$ to $9$, while $\dim\mathfrak{su}(4)$ does not move. A number a fermion convention changes cannot be a group dimension.

Fourth, the summands are heterogeneous. One gauge coupling, two masses of dimension two, four quartics, eight Yukawa entries: four blocks of different dimension and different sector, added to make a total. Their sum being fifteen is a fact about the addition.

**The rule that follows.** The boson dimension decomposes into multiples of three; the coefficients of the action are counted on their own ledger, by rows; and the two ledgers are never added to one another, nor set beside one another as though one explained the other.

## Stability Is Not Closure

A stable split is not automatically a split into subalgebras, and the two tests must be kept apart. The permutation's test is stability; the bracket's test is closure.

The nine is stable and closed. The stabiliser of the declared line is

$$
\mathfrak{u}(3)=\mathfrak{su}(3)\oplus\mathfrak{u}(1)_{B-L},\qquad 9=8+1,
$$

which is the diagonal orbit together with the two spatial plane orbits, and it is a subalgebra.

The six is stable and not closed. The bracket of two mixed planes is spatial:

$$
\bigl[A_{tx},\,iS_{tx}\bigr]=2i\bigl(E_{tt}-E_{xx}\bigr)=-2i\,M_{x},
$$

a Cartan direction, outside the six. So the complement of a subalgebra is not a subalgebra, and the sextet is a coset rather than an algebra.

The twelve is stable and not closed. The twelve planes are the four plane orbits, the diagonal orbit excluded, and the same bracket above leaves them. Only the three and the nine pass both tests, and that is why the two closed stable parts of a fifteen are its Cartan and its line stabiliser.

| part | stable | closed | reading |
|---|---|---|---|
| $3$, the diagonals | yes | yes | the Cartan |
| $9$ | yes | yes | $\mathfrak{u}(3)$, the stabiliser of the line |
| $6$ | yes | no | the coset; bracket escapes to the Cartan |
| $12$ | yes | no | the planes; bracket escapes to the Cartan |
| $8$ | no | — | the octet as a set of directions |

## The Rank, Read Through the Orbits

The rank is the size of the diagonal orbit.

$$
\operatorname{rank}\mathfrak{su}(4)=3
$$

is not a coincidence: the maximal torus is one orbit, permuted by $S_3$. **Its invariant element is the corner,**

$$
D=M_{x}+M_{y}+M_{z},
$$

the one combination the permutation leaves fixed — which is why a symmetric condensate can point only along it. The broken phase's direction is the invariant line of a stable orbit, and the $12+3$ split of this article is the split that isolates it.

## Two Notions, Kept Apart

A partition into groups of directions is not a decomposition into invariant subspaces, and this article claims only the first.

**What is true.** Every stable *group* has a size divisible by three. Every *invariant subspace spanned by whole orbits* has a dimension divisible by three, because an orbit spans three.

What is also true and does not conflict. The representation has one-dimensional invariant subspaces: $D$ itself, the symmetric sums $iS_{tx}+iS_{ty}+iS_{tz}$ and $iS_{xy}+iS_{xz}+iS_{yz}$, and the corresponding sums of mixed antisymmetric planes. **Every orbit contains a two-dimensional submodule** as well. The antisymmetric spatial orbit is the one orbit with no invariant line at all, which is the $\mathbf 1'$ of §*The Character* seen from the subspace side.

So the correct statement is the one about the census. A census names groups of directions and assigns each a role; a census part is stable when the permutation maps the group to itself. A "part of size $4$" is not a small subspace; it is a claim that four named directions form a natural group, and that claim is false under the permutation. The arithmetic of the orbits is what refutes it, and no statement about invariant subspaces is needed to see it.

## Objections

### "Why Not $5+5+5$?"

No group of five is stable, because five is not a sum of threes. The available sizes are the multiples of three and there are no others.

### "Why $S_3$ and Not $S_4$?"

Because $S_4$ does not permute the fifteen. It permutes the four lines, and the three diagonals $M_{j}$ are not a four-element set: the temporal entry is what makes the spatial three independent, and moving the temporal line destroys the orbit. The declaration of the lepton line reduces the symmetry to $S_3$, and the reduction is why the stable groups are five threes rather than something else.

### "Does the Sign Break the Rule?"

No, and it is what makes the rule precise. A stable orbit may be mapped to itself with signs on some members; four orbits have none and the antisymmetric spatial orbit has one. **Stability is set-stability**, and it is what a census needs. The sign shows up in the module ledger as $\mathbf 1'$, which is where §*The Character* spends it.

## Summary

The lepton line is declared and the three spatial lines are interchangeable, so every structural statement about the fifteen must survive $S_3$.

The fifteen carry five orbits of three: mixed $A$, mixed $S$, spatial $A$, spatial $S$, and the diagonal. The character is $(15,3,0)$, and the decomposition is $\mathbf{15}=4\cdot\mathbf 1\oplus\mathbf 1'\oplus5\cdot\mathbf 2$; four orbits contribute a trivial summand and one — the antisymmetric spatial orbit, where the permutation carries a sign — contributes $\mathbf 1'$.

Every stable group has size $0,3,6,9,12$ or $15$; there are $32$ of them. The admissible splits are $15$, $12+3$, $9+6$, $9+3+3$, $6+6+3$ and $3+3+3+3+3$. Of those, the nine and the three are closed under the bracket as well, the nine being $\mathfrak{u}(3)$ and the three the Cartan; the six and the twelve are stable and not closed.

The split $1+2+4+8$ is excluded four times over: no part is stable, the eight is a fermion count in a boson ledger, the total moves under the Yukawa tie, and the summands are not of one kind. The boson dimension decomposes into multiples of three; the coefficients of the action are a separate ledger; and the two are never set beside one another as though one explained the other.

| statement | value | warrant |
|---|---|---|
| the orbits | five, of three directions each | conjugation by permutation matrices |
| the character | $(15,3,0)$ | count the fixed directions, with the antisymmetric minus |
| the decomposition | $4\cdot\mathbf 1\oplus\mathbf 1'\oplus5\cdot\mathbf 2$ | inner products with the three irreducible characters |
| the $\mathbf 1'$ | the antisymmetric spatial orbit | the only orbit that changes sign |
| the stable sizes | $0,3,6,9,12,15$ | unions of three-element orbits |
| the closed stable parts | the three and the nine | bracket closure |
| the unstable sizes | $1,2,4,8$ | not divisible by three |

## Summary of Notation

| symbol | meaning |
|---|---|
| $t,x,y,z$ | the four lines; $t$ is the declared lepton line |
| $S_3$ | the permutation of $x,y,z$ with $t$ fixed |
| $A_{jk}=E_{jk}-E_{kj}$ | the real antisymmetric plane; reverses sign with the order |
| $iS_{jk}=i(E_{jk}+E_{kj})$ | the imaginary symmetric plane; order-blind |
| $M_{j}=E_{jj}-E_{tt}$ | a spatial diagonal; three of them |
| orbit | a stable set of three directions of one type |
| stable | mapped to itself by the permutation, signs allowed |
| $\chi$ | the character of the action, by conjugacy class |
| $\mathbf 1$, $\mathbf 1'$, $\mathbf 2$ | the three irreducible characters of $S_3$ |
| $4\cdot\mathbf 1\oplus\mathbf 1'\oplus5\cdot\mathbf 2$ | the adjoint of $\mathfrak{su}(4)$ under $S_3$ |
| $D=M_{x}+M_{y}+M_{z}$ | the invariant element of the diagonal orbit |

## Further Reading

- [The Symmetric Diagonal Frame of the Fifteen](the-symmetric-diagonal-frame-of-the-fifteen.html), for the frame, the module decomposition this article confirms, and the rank-two tables.
- [The Primordial Model: Four Lines, Fifteen Generators, One Declaration](the-primordial-model-four-lines-fifteen-generators-one-declaration.html), for the simplicity of the fifteen and the one-group construction.
- [The Symmetry Group SU(3) of the Strong Force](the-symmetry-group-su3-of-the-strong-force.html), for the octet as the stabiliser of a line and the degeneration of the frame at $v_t=0$.
- [The Three Lines in $\mathrm{SU}(4)$](the-three-lines-in-su4-a-coordinate-label-on-the-fifteen-not-a-charge.html), for the line labels as coordinates on the table.
- [Construction of the Axf Matrices of the Fifteen Generators](construction-of-the-axf-matrices-of-the-fifteen-generators.html), for the printed arrays, their norm two, and the entry $-3$ that survives only in the sum.
- [The Counts of the Fifteen](the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html), for sixteen cells, twelve arrays and fifteen generators.
- [Spin Content of $M_4(\mathbb{C})$ Under Its Two $\mathrm{SU}(2)$ Copies and $\mathrm{SU}(4)$](spin-content-of-m4c-under-its-two-su2-copies-and-su4.html), for the module decompositions by label.
- [Classification of the Bosons in the Primordial Model](classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy.html), for the set of eight above $M_{\mathrm{VR}}$ and the partition below.
- [Charge Quantisation from the Fourth Line](charge-quantisation-from-the-fourth-line-one-trace-one-third.html), for the fourth line and the trace it supplies.
