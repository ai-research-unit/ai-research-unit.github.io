# __The Counts of the Fifteen: Sixteen Cells, Six Pairs, Twelve Arrays, Fifteen Generators (simplified)__

----> <a href="../articles_physics/the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Four different objects are called "the fifteen" in the boson block — $16$ cells, $6$ geometric pairs, $12$ plane arrays and $15$ generators — every count is arithmetically right in its own register, none is the others, and most slips in the boson articles are a slide from one register to the next.

| word | count | what it counts | where it is operative |
|---|---|---|---|
| cell | $16$ | positions in the one grid | the classification's grid |
| pair | $6$ | unordered pairs of the four indices | the block picture |
| array | $15$ | printed $4\times4$ matrices | the AXF construction |
| generator | $15$ | $\dim_{\mathbb{R}}\mathfrak{su}(4)$ | the adjoint mass matrix, the rotations |

## The Load-Bearing Ideas

### 1. The cell: sixteen positions, and the trace is what separates them from the fifteen

A cell is a position in the $4\times4$ grid, so there are $4^2=16$ of them — and a cell is not a generator: the cell $(i,j)$ is the matrix unit $E_{ij}$ and is not an element of the algebra, which is the traceless anti-Hermitian part, so a generator is a combination of cells. An off-diagonal generator occupies two cells — $A_{jk}=E_{jk}-E_{kj}$ or $iS_{jk}=i(E_{jk}+E_{kj})$ — and a diagonal one is a combination of diagonal cells. With $N_{xx},N_{yy},N_{zz}$ the spatial diagonal cells and $E_{tt}$ the corner,

$$
iM_x=i\bigl(N_{xx}-E_{tt}\bigr),\quad iM_y=i\bigl(N_{yy}-E_{tt}\bigr),\quad iM_z=i\bigl(N_{zz}-E_{tt}\bigr),
$$

three generators, each on two diagonal cells, one of them the corner; their sum is the trace direction and not a fourth generator:

$$
iM_x+iM_y+iM_z=iD=i\bigl(N_{xx}+N_{yy}+N_{zz}\bigr)-3iE_{tt},
$$

so the corner cell is used by all three and held by none. Four diagonal cells against three diagonal generators is the arithmetic of "remove the trace": four cells span a four-dimensional space, its traceless part is three-dimensional — one cell, one dimension, no coincidence.

The grid in blocks: corner $1$, mixed band $6$ (the $t$ row and column off the corner), spatial block $9$ — $1+6+9=16$ — while the generator count of the same blocks is $1+6+8=15$, because the spatial block has nine cells and eight derived generators. The identity of this register is $16=1+15$: sixteen cells, one trace, fifteen generators, which replaces the older $24=16+4+4$, the missing four twice being the two weak factors that are not in the fifteen above $M_{\mathrm{VR}}$ — they arrive at $M_{\mathrm{VR}}$ — the right triplet on the stage doublet's right index, the left triplet by the separate chiral assumption — which is how the primordial $\mathrm{SU}(4)$ model recovers the weak sector of the Standard Model. Cells are counted because the cell count says how many amplitudes a generator moves: two for an off-diagonal array, none for a diagonal one — the mass articles' "one entry per plane" and the classification's "one name in every cell" are both statements about cells.

### 2. The pair and the plane: six geometric pairs carrying twelve arrays

A plane is an unordered pair of the four indices, and there are $\binom42=6$ of them: three mixed ($\{t,x\}$, $\{t,y\}$, $\{t,z\}$) and three spatial ($\{x,y\}$, $\{y,z\}$, $\{z,x\}$). Each plane carries two arrays — the real $A_{jk}=E_{jk}-E_{kj}$ and the imaginary $iS_{jk}=i(E_{jk}+E_{kj})$, independent, both in the algebra, both supported on the same two indices — so six planes carry twelve arrays, and $12+3=15$ counts the fifteen once the three diagonals are added.

The word "plane" is used for the array in the mass articles, and that is the one slide to know: "the six leptoquark planes" and "$32v^2$ on six planes" count arrays — three geometric pairs each contributing a real and an imaginary array — while "the three spatial planes" counts geometric pairs, because the spatial block is discussed as a block. Both usages are arithmetically consistent; a sentence mixing them is not. The safe form names the object: *the six mixed arrays, on three geometric planes*. And a plane is not a particle: the three mixed pairs carry six leptoquark states, because each pair carries two amplitudes $X_\alpha$ and $\bar X_\alpha$; the three spatial pairs carry eight gluons, because the spatial block is $\mathfrak{su}(3)$ and not three generators — so "one plane, one particle" holds for the mixed band and fails for the block, and the count of particles is neither six nor three.

### 3. The array: fifteen printed matrices, all of norm two

| array | count | trace norm $\operatorname{tr}(G^{\dagger}G)$ | spectrum |
|---|---|---|---|
| $A_{jk}$ | $6$ | $2$ | $0,0,\pm i$ |
| $iS_{jk}$ | $6$ | $2$ | $0,0,\pm i$ |
| $iM_x$, $iM_y$, $iM_z$ | $3$ | $2$ | $0,0,\pm i$ |

Fifteen arrays, fifteen generators, and here the two counts agree — because the fifteen arrays are a basis; that agreement is the point of using this basis, and it is the one register in which the count of printed names and the dimension are the same number. The entry twelve is arithmetic about the sum, $\operatorname{tr}(D^2)=9+1+1+1=12$ — nine from the lepton line and one from each spatial line: no array of the fifteen has that norm, the sum does; the three generators each have norm two and $12$ is what they add up to, $3\cdot2+3\cdot2\cdot1=12$ across the frame's Gram, since their mutual overlap is one. So every one of the fifteen has norm two in the symmetric frame, the trace direction has norm twelve and is not among them — and a mass quoted per generator is basis-independent while a mass quoted per array carries the array's normalisation, which is why the adjoint mass matrix is written per generator.

### 4. The direction: fifteen-dimensional, in two bases that differ by a factor of two

A generator is an element of the fifteen-dimensional real space $\mathfrak{su}(4)$, and the corpus uses two bases. The maths basis is the words: the sixteen products $W_{\imath\jmath}=L(e_{\imath})R(e_{\jmath})$ are a basis of $M_4(\mathbb{R})$; delete the one that is the identity, $W_{tt}=\mathrm{I}_4$, and multiply the other fifteen by $i$ — each has $\operatorname{tr}(G^{\dagger}G)=4$ and moves four cells, because a word is a product of two signed permutations with one nonzero entry in every row. The physics basis is the six pairs summed and differenced plus the three diagonals; its arrays have norm two on the planes and each moves two cells; its diagonals $M_j=E_{jj}-E_{tt}$ are permuted by the permutation of $x,y,z$, while the maths basis's diagonals are $W_{jj}=\sum_kM_k-2M_j$ — the same three directions sheared by an integer matrix and orthogonal, the change of basis being the pair resolution.

One generator, two arrays: $A_{tx}$ in the physics basis is $-\tfrac12(W_{tx}+W_{xt})$ in the maths basis — both the same generator, both printed in the corpus, and the norms differ by the factor two the halving introduces.

### 5. The map, and the two slides it prevents

$$
16=1+15,\qquad 6\ \text{pairs}\times2+3\ \text{diagonals}=12+3=15 .
$$

The two slides: sixteen cells are not fifteen generators — the cells include the four diagonal positions and both halves of every off-diagonal one, and the trace is removed; and six pairs are twelve arrays, not six generators, because each geometric pair carries a real and an imaginary array. The cure is to name the object: a cell, a pair, an array, or a generator. Every count in the boson block is right in its own register, and every error in that block is a sentence that changes register without saying so.

What is not here: three factors would need three grids and $24=4^2+2^2+2^2$ cells; with one group there is one grid and one copy of the fifteen, so the ledger is four counts and not six — and the arithmetic that vanished with the factors was never about the algebra.

## Five-Sentence Summary

1. Four objects share the name "the fifteen": sixteen cells of the $4\times4$ grid, six unordered index pairs, fifteen printed arrays, and fifteen generators of $\mathfrak{su}(4)$.
2. Sixteen cells split as $1+6+9$ and fifteen generators as $1+6+8$, the diagonals illustrating the removal of the trace — four diagonal cells against three diagonal generators, with the corner cell used by all three and held by none.
3. The six geometric pairs — three mixed, three spatial — carry two arrays each, so twelve arrays plus three diagonals give the fifteen, and a plane is a pair while the mass articles' "plane" is an array.
4. All fifteen printed arrays have trace norm two and spectrum $0,0,\pm i$, the trace direction $D$ has norm twelve and is not among them, and the two bases — words of norm four and the pair basis of norm two — differ by the halving $A_{tx}=-\tfrac12(W_{tx}+W_{xt})$.
5. The two identities $16=1+15$ and $6\times2+3=15$ prevent the two slides, cells for generators and pairs for arrays, and the cure for both is to name the object.

## One-Sentence Version

Cells, pairs, arrays and generators are four registers of one count, connected by $16=1+15$ and $6\times2+3=15$, and every error in the boson block is a sentence that changes register without saying so.

## What This Simplification Omits

- The introduction's account of which article each count is operative in, the full checks table with its ten recomputations, and the notation summary and further reading.

Kept: all four counts with the map table; the cell structure with both diagonal-generator displays and the block splittings; the pair-array count with the "plane" slide and the particle remark; the array table with the norm-two and norm-twelve facts; the two bases with the halving; and both slides with the naming cure and the absent three-factor ledger.
