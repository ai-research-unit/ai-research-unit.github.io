# __$\mathrm{SU}(4)$ Adjoint Under the Spatial Permutation: Five Triplet Orbits and the Multiple-of-Three Rule for Boson Decompositions (simplified)__

----> <a href="../articles_physics/su4-adjoint-under-the-spatial-permutation-five-triplet-orbits-and-the-multiple-of-three-rule.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fifteen carry exactly five orbits of three directions each under the permutation of $x,y,z$, so a group of bosons stable under that permutation has size $0$, $3$, $6$, $9$, $12$ or $15$ — and any census containing a group of size $1$, $2$, $4$ or $8$ is not a census of the fifteen.

$$
15=3+3+3+3+3\ \text{under }S_3 .
$$

The test is not a matter of taste: the lepton line $t$ is declared and fixed at every scale, what remains is a symmetry the theory never uses up — $x,y,z$ are interchangeable, and every statement about the fifteen must survive their permutation. A decomposition that moves when two spatial lines are swapped is not a decomposition of the object but of one frame.

## The Load-Bearing Ideas

### 1. The action, and the one sign that matters

The group $S_3$ permutes $(x,y,z)$ and fixes $t$, acting by conjugation: $P_{\sigma}E_{jk}P_{\sigma}^{-1}=E_{\sigma(j)\sigma(k)}$. Conjugation by a real permutation matrix preserves the two kinds of plane — a real antisymmetric plane stays real and antisymmetric, an imaginary symmetric plane stays imaginary and symmetric — so the $A$-planes permute among $A$-planes and the $S$-planes among $S$-planes, and the symmetry never mixes the two kinds. Writing the planes with ordered indices, $A_{jk}=E_{jk}-E_{kj}$ and $iS_{jk}=i(E_{jk}+E_{kj})$ for $j<k$, a permutation that reverses a pair's order sends $A_{jk}$ to $-A_{jk}$ while leaving $iS_{jk}$ fixed, because the symmetric plane does not know the order: the antisymmetric planes change sign on an odd permutation and the symmetric ones do not, and this single asymmetry is what the character finds. The three diagonals $M_j=E_{jj}-E_{tt}$ are one orbit, $P_{\sigma}M_jP_{\sigma}^{-1}=M_{\sigma(j)}$, and are independent because the temporal entry absorbs the trace — that is what the fourth line buys: with three lines the traceless diagonals are dependent, and $t$ is what makes them a genuine triplet.

### 2. The five orbits, and the one that behaves differently

Each orbit is stable and transitively permuted, each member naming one spatial line or one pair.

| orbit | directions | span | module |
|---|---|---|---|
| mixed $A$ | $A_{tx}$, $A_{ty}$, $A_{tz}$ | $3$ | $\mathbf{1}\oplus\mathbf{2}$ |
| mixed $S$ | $iS_{tx}$, $iS_{ty}$, $iS_{tz}$ | $3$ | $\mathbf{1}\oplus\mathbf{2}$ |
| spatial $A$ | $A_{xy}$, $A_{xz}$, $A_{yz}$ | $3$ | $\mathbf{1}'\oplus\mathbf{2}$ |
| spatial $S$ | $iS_{xy}$, $iS_{xz}$, $iS_{yz}$ | $3$ | $\mathbf{1}\oplus\mathbf{2}$ |
| diagonal | $M_x$, $M_y$, $M_z$ | $3$ | $\mathbf{1}\oplus\mathbf{2}$ |

Four orbits behave alike and one does not: the mixed planes touch the fixed temporal line, so no transposition reverses their index order; the spatial $S$ orbit is symmetric, so order cannot matter; the diagonal orbit is permuted with no sign — but swap $y$ and $z$ and $A_{yz}$ goes to $-A_{yz}$, so on the spatial $A$ triplet the permutation acts as a sign times a permutation, which is why its module is $\mathbf{1}'\oplus\mathbf{2}$.

### 3. The character, computed by counting directions

Identity: all fifteen fixed, character $15$. A transposition $y\leftrightarrow z$: $A_{tx}$, $iS_{tx}$, $M_x$ fixed outright, $iS_{yz}$ fixed, and $A_{yz}$ fixed with a minus — $1+1+1+1-1=3$. A three-cycle: every orbit is a single cycle, character $0$. A count that forgets the minus gives five and is wrong. With the irreducible characters $\mathbf{1}=(1,1,1)$, $\mathbf{1}'=(1,-1,1)$, $\mathbf{2}=(2,0,-1)$ and class sizes $1,3,2$:

$$
m_{\mathbf{1}}=\tfrac16(15+9)=4,\qquad m_{\mathbf{1}'}=\tfrac16(15-9)=1,\qquad m_{\mathbf{2}}=\tfrac16(30)=5,
$$

so $\mathbf{15}=4\cdot\mathbf{1}\oplus\mathbf{1}'\oplus\mathbf{2}\oplus5\cdot\mathbf{2}$, with $4+1+10=15$ — which locates the one term the frame article does not: the $\mathbf{1}'$ is carried by the antisymmetric spatial orbit, and by no other. An orbit contributes an invariant direction exactly when the permutation acts on it without a sign; the antisymmetric spatial orbit does not, and contributes $\mathbf{1}'$ instead. So the count of stable three-element sets is five, the trivial multiplicity is four, and the missing one is accounted for by name.

### 4. The rule, and the splits that exist

A group of directions is stable only if the permutation maps it to itself; every orbit has size three, so a stable group is a union of orbits and $\lvert S\rvert\in\{0,3,6,9,12,15\}$ — arithmetic, not physics: no coupling, no vacuum, no coefficient enters, and there are $2^5=32$ stable groups and exactly six stable sizes.

| split | what it separates | orbits |
|---|---|---|
| $15$ | the whole adjoint | five |
| $12+3$ | the twelve planes from the three Cartan directions | four and one |
| $9+6$ | the nine that fix the declared line from the six that move it | three and two |
| $9+3+3$ | the nine, then the two plane types among the spatial three | three, one, one |
| $6+6+3$ | mixed from spatial from Cartan | two, two, one |
| $3+3+3+3+3$ | the orbits themselves | five |

The two splits that name something are $9+6$ and $12+3$: the nine is the stabiliser of the declared line, the six its complement, the twelve the roots and the three the Cartan.

### 5. What the rule excludes: the octet, and $1+2+4+8$

No group of one, two, four or eight directions is stable, because a union of three-element orbits has size divisible by three. The eight is the case that looks structural and is not: the octet of the unbroken reading is the six spatial planes together with two of the three diagonals — the six are two orbits and stable, the two are one half of the diagonal orbit, and which two survive is the frame's decision; omit a different line and the octet changes. This is the arithmetic form of the corpus's own sentence that writing the fifteen as an octet beside an abelian direction names a degeneration at one value of the frame's parameter: $8\not\equiv0\pmod 3$. So the octet is not a part of the fifteen at any scale; below $M_{\mathrm{VR}}$ it is a multiplet of a subgroup, a different object with a different owner.

The split $15=1+2+4+8$ fails four times, and no repair reaches the first failure: no part is stable (sizes $1,2,4,8$ are each impossible); the parts do not belong to one ledger (the $8$ is a count of real entries in a $2\times2$ Yukawa matrix, a fermion coupling, while the fifteen counts bosonic generators — a fermion-sector count cannot be part of a boson-generator dimension); the total is not invariant (the Yukawa tie $y'=\tfrac14y$ removes six Yukawa numbers and takes the parameter total from $15$ to $9$, while $\dim\mathfrak{su}(4)$ does not move, and a number a fermion convention changes cannot be a group dimension); and the summands are heterogeneous (one gauge coupling, two masses of dimension two, four quartics, eight Yukawa entries — four blocks of different dimension and sector, whose sum being fifteen is a fact about the addition). The rule that follows: the boson dimension decomposes into multiples of three, the coefficients of the action are counted on their own ledger by rows, and the two ledgers are never added to one another nor set beside one another as though one explained the other.

### 6. Stability is not closure

The permutation's test is stability; the bracket's test is closure, and the two must be kept apart.

- The nine is stable and closed: $\mathfrak{u}(3)=\mathfrak{su}(3)\oplus\mathfrak{u}(1)_{B-L}$, $9=8+1$ — the diagonal orbit with the two spatial plane orbits.
- The six is stable and not closed: $[A_{tx},iS_{tx}]=2i(E_{tt}-E_{xx})=-2iM_x$, a Cartan direction outside the six — a complement of a subalgebra is not a subalgebra, and the sextet is a coset.
- The twelve is stable and not closed: the four plane orbits, and the same bracket leaves them.
- The eight is not stable at all, so its closure question does not arise.

Only the three and the nine pass both tests, and that is why the two closed stable parts of a fifteen are its Cartan and its line stabiliser.

### 7. The rank, and two notions kept apart

The rank is the size of the diagonal orbit: $\operatorname{rank}\mathfrak{su}(4)=3$, the maximal torus being one $S_3$-orbit — and its invariant element is the corner $D=M_x+M_y+M_z$, the one combination the permutation leaves fixed, which is why a symmetric condensate can point only along it. The broken phase's direction is the invariant line of a stable orbit, and the $12+3$ split is the split that isolates it.

A partition into groups of directions is not a decomposition into invariant subspaces, and this article claims only the first. The representation does have one-dimensional invariant subspaces — $D$ itself, the symmetric sums $iS_{tx}+iS_{ty}+iS_{tz}$ and $iS_{xy}+iS_{xz}+iS_{yz}$, and the corresponding sums of mixed antisymmetric planes — and every orbit contains a two-dimensional submodule as well, the antisymmetric spatial orbit being the one orbit with no invariant line at all, which is the $\mathbf{1}'$ seen from the subspace side. A census part is stable when the permutation maps the group to itself; a "part of size $4$" is not a small subspace but a claim that four named directions form a natural group, and the arithmetic of the orbits refutes it without any statement about invariant subspaces.

## Questions the Article Answers

- Why not $5+5+5$? No group of five is stable, because five is not a sum of threes.
- Why $S_3$ and not $S_4$? Because $S_4$ does not permute the fifteen: it permutes the four lines, and the three $M_j$ are not a four-element set — the temporal entry is what makes the spatial three independent, and moving the temporal line destroys the orbit. The declaration of the lepton line reduces the symmetry to $S_3$.
- Does the sign break the rule? No, and it is what makes the rule precise: stability is set-stability, which is what a census needs, and the sign shows up in the module ledger as $\mathbf{1}'$.

## Five-Sentence Summary

1. Because the lepton line is declared and fixed, the three spatial lines are interchangeable, and a stable group of the fifteen must be a union of the five three-element orbits, so its size is $0$, $3$, $6$, $9$, $12$ or $15$.
2. The five orbits are the mixed antisymmetric, mixed symmetric, spatial antisymmetric, spatial symmetric planes and the diagonal, all spanning $\mathbf{1}\oplus\mathbf{2}$ except the spatial antisymmetric, which spans $\mathbf{1}'\oplus\mathbf{2}$ because a transposition sends $A_{yz}$ to $-A_{yz}$.
3. The character is $(15,3,0)$ with the transposition's count $1+1+1+1-1=3$, giving $\mathbf{15}=4\cdot\mathbf{1}\oplus\mathbf{1}'\oplus5\cdot\mathbf{2}$, the $\mathbf{1}'$ localised in the antisymmetric spatial orbit.
4. The admissible splits are $15$, $12+3$, $9+6$, $9+3+3$, $6+6+3$ and $3+3+3+3+3$; the octet fails because it is half a diagonal orbit, $8\not\equiv0\pmod 3$, and $1+2+4+8$ fails on stability, on sector, on invariance and on heterogeneity.
5. Stability is not closure — only the three and the nine pass both — the rank is the diagonal orbit's size with $D$ its invariant corner, and the claim is about partitions of directions, not about invariant subspaces.

## One-Sentence Version

The fifteen bosons fall into five orbits of three under the spatial permutation, so every stable part has a size that is a multiple of three, the octet and the split $1+2+4+8$ are excluded by arithmetic rather than taste, and only the three and the nine are both stable and closed.

## What This Simplification Omits

- The proofs written out at length, the discussion of what the census is counting, the summary, notation table and further reading; the objections section is condensed to its three one-line answers.

Kept: the action with conjugation and the sign reversal; the five orbits with their modules; the character with its multiplicities; the rule with all six splits; the exclusion of the octet and the four failures of $1+2+4+8$; stability versus closure with the escaping brackets; the rank and $D$; and the census/subspace distinction with the invariant lines named.
