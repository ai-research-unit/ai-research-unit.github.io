# __The Commutation Table of the Fifteen Generators: 225 Entries, 105 Independent, 80 Nonzero, and Five Rules That Produce Them All (simplified)__

----> <a href="../articles_physics/the-commutation-table-of-the-fifteen-generators-225-entries-105-independent-80-nonzero-and-five-rules.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fifteen arrays give $15\times15=225$ ordered brackets, of which $105$ are independent, $80$ nonzero and $40$ of the entries zero, and five rules of one line each — computed from the matrices in exact rational arithmetic and then implemented a second time without them, with no disagreement on all $105$ pairs — produce every one of the $80$ nonzero entries.

## The Load-Bearing Ideas

### 1. The conventions, the four blocks, and the arithmetic of the count

Index order $(t,x,y,z)$, matrix unit $E_{jk}$, real plane $A_{jk}=E_{jk}-E_{kj}$, imaginary plane $iS_{jk}=i(E_{jk}+E_{kj})$, bracket the matrix commutator $[X,Y]=XY-YX$; no other convention enters and no generator is rescaled.

| block | number | the arrays |
|---|---|---|
| real planes | $6$ | $A_{jk}$, one for each of the six index pairs |
| imaginary planes | $6$ | $iS_{jk}$, the same six pairs |
| trace direction | $1$ | $iD=i\operatorname{diag}(-3,1,1,1)=i\sum_jM_j$ |
| spatial diagonals | $2$ | $d_2=i\operatorname{diag}(0,1,-1,0)=\tfrac i2(M_x-M_y)$, $d_3=\tfrac i2(M_y-M_z)$ |

Twelve planes and three diagonals, and nothing else. The count: the fifteen self-brackets vanish, antisymmetry pairs the remaining $210$ into $105$ independent brackets, $80$ of those are nonzero and $25$ vanish; counting the fifteen self-brackets as well, $120$ entries are distinct up to sign and $40$ of the $225$ entries are zero. Every right-hand side is a combination of the same fifteen arrays, so the table closes on itself and needs no symbol the algebra does not already have. Only one order is printed: since $[Y,X]=-[X,Y]$, each pair is listed once.

The diagonals are printed in $iD$, $d_2$, $d_3$ — the basis in which the broken phase names its bosons — while the declared basis of the fifteen is the symmetric frame $M_j=E_{jj}-E_{tt}$, $t_j=\tfrac i2M_j$; the two triples span the same three directions, with the first map's determinant $\tfrac14$, so the change is invertible and no direction is lost or gained. In the frame the diagonal rows carry no fraction: with $\lambda^{(j)}$ the eigenvalues of $M_j$, equal to $(-1,1,0,0)$ for $j=x$ and its permutation, $\bigl[iM_j,A_{kl}\bigr]=\bigl(\lambda^{(j)}_k-\lambda^{(j)}_l\bigr)iS_{kl}$ and $\bigl[iM_j,iS_{kl}\bigr]=-\bigl(\lambda^{(j)}_k-\lambda^{(j)}_l\bigr)A_{kl}$; the differences take the values $0$, $\pm1$ and $\pm2$, so the diagonal rows are integer and single-array in the frame, where the block-adapted basis produces halves and thirds — verified on all $48$ diagonal-plane brackets, exact, no disagreement, the $66$ plane-plane brackets untouched by the change.

The coefficients are few: exactly ten signed values occur, $\pm\tfrac23$, $\pm1$, $\pm\tfrac43$, $\pm2$, $\pm4$ — five magnitudes, each a rational with denominator one or three, and no other number appears anywhere. Seventy-six of the $80$ nonzero brackets carry one term, one carries two, and three carry three; the three are the $\{t,k\}$ planes paired with their own imaginary partner, whose answer needs all three diagonal directions, and the single two-term entry is $[A_{xz},iS_{xz}]=2d_2+2d_3$.

### 2. The five rules

With $j$, $k$, $l$ distinct indices, $A_{kj}=-A_{jk}$ and $iS_{kj}=+iS_{jk}$ understood:

1. Two real planes: $[A_{jk},A_{kl}]=A_{jl}$ — planes with no common index commute, and that is the only zero of their block.
2. Two imaginary planes: $[iS_{jk},iS_{kl}]=-A_{jl}$ — the minus sign is the $i^2$: two imaginary units multiply to $-1$ and the answer is a real plane.
3. A real plane and an imaginary one: $[A_{jk},iS_{kl}]=iS_{jl}$ — the free index moves and the type is kept; the pair with no common index gives zero, and the equal pair is Rule 4.
4. A plane and its own partner: $[A_{jk},iS_{jk}]=2i(E_{jj}-E_{kk})$ — the only bracket among the twelve planes whose answer is not a plane; the six entries it produces are the entire source of the three diagonal directions, which is why the Cartan is not an independent fifth block but a consequence of the planes.
5. A plane and a diagonal: for a diagonal $i\Lambda$ with eigenvalues $\lambda_j$, $[A_{jk},i\Lambda]=(\lambda_k-\lambda_j)iS_{jk}$ and $[iS_{jk},i\Lambda]=-(\lambda_k-\lambda_j)A_{jk}$ — one rule, three diagonals, and the coefficients $4$, $2$ and $1$ are eigenvalue spacings. The corner has spacing $4$ through $t$ and spacing $0$ inside the block, which is why it meets three planes and not six; the spatial diagonals have spacings $1$ and $2$ and each meets five planes of the six.

There is no sixth rule, and that is a result: a bracket with one of the six $\mathfrak{so}(4)$ arrays is the average of two plane brackets, because each is half a sum or difference of two planes, so a sixth rule would be Rules 1 to 5 applied twice. A table that needs five rules is a table of one algebra; one that needed a sixth, with its own sign and commutativity, would be a table of a product — and this model is not one.

### 3. The forty zeros are seven statements

| family | count | the reason |
|---|---|---|
| an array with itself | $15$ | antisymmetry |
| two real planes with no common index | $3$ | disjoint entries, Rule 1 |
| two imaginary planes with no common index | $3$ | disjoint entries, Rule 2 |
| a real and an imaginary plane with no common index | $6$ | disjoint entries, Rule 3 |
| a plane inside a fixed line of a spatial diagonal | $4$ | the spacing is $0$, Rule 5 |
| a spatial plane with the corner | $6$ | the corner has no spacing inside the block, Rule 5 |
| the three diagonals with each other | $3$ | the Cartan is abelian |

$15+3+3+6+4+6+3=40$, and no zero is an accident: a reader who knows the eigenvalues of the three diagonals predicts all twenty-five off-diagonal zeros without computing a single matrix. The three diagonals commute — $[iD,d_2]=[iD,d_3]=[d_2,d_3]=0$ — one Cartan subalgebra, no bracket of two producing the third, the only block whose every entry is zero with nothing to add.

### 4. What the table says that no single bracket says

- The real planes are a subalgebra and the imaginary ones are not: six generators close on themselves, nine do not and their product falls back on the six — the compact form of $\mathfrak{su}(4)$ is not symmetric across the Cartan split, and this block is where the asymmetry is visible.
- The twelve planes are closed except on six pairs, and the six are exactly the pairs that generate the Cartan: any reading in which the diagonal directions are extra data is contradicted — they are produced by $[A_{jk},iS_{jk}]$ and by nothing else among the planes.
- The corner meets six brackets as a factor and appears in three as an answer: it meets the three $\{t,k\}$ planes and their three imaginary partners, and comes back from those three equal-plane brackets; the three spatial planes and the two spatial diagonals never see it at all, which is the algebraic content of the corner being the lepton-line direction.
- The six real planes are a subalgebra of rank two, and it is not a factor: $\operatorname{span}\{A_{ab}\}=\mathfrak{so}(4)$, six dimensions, closed, abelian when written as $\mathfrak{k}_L\oplus\mathfrak{k}_R$ — and still a subspace of the fifteen. Closure and commutativity are algebraic facts, and being a group factor is not.

### 5. The six arrays outside the table

The corpus still prints $T_{L,a}=-\tfrac12(A_{ta}+A_{bc})$ and $T_{R,a}=-\tfrac12(A_{ta}-A_{bc})$, with $(a,b,c)$ cyclic. They are not generators of this model: they are a rotated basis of the six-dimensional real subspace $\operatorname{span}\{A_{ab}\}=\mathfrak{so}(4)\subset\mathfrak{su}(4)$ and add no direction, so a bracket of two of them is a bracket of two plane arrays and every entry is already in the plane blocks. From the five rules and nothing more,

$$
[T_{L,a},T_{L,b}]=\epsilon_{abc}T_{L,c},\qquad [T_{R,a},T_{R,b}]=-\epsilon_{abc}T_{R,c},\qquad [T_{L,a},T_{R,b}]=0,
$$

the first two being Rules 1 and 2 read on the half-sum and half-difference, and the third the statement that a self-dual and an anti-self-dual two-form commute — also the statement that $\mathfrak{k}_L$ and $\mathfrak{k}_R$ are independent factors of $\mathfrak{so}(4)$. What that does not buy: a direct product of two $\mathfrak{su}(2)$'s *inside* $\mathfrak{su}(4)$ is not a pair of group factors *beside* it — the closure is real, the commutativity is real, and the factor reading is not available: the rank of the algebra is three, the rank of the subspace is two, and no breaking of the fifteen produces five. That is the whole reason the article has five rules and not six.

## Five-Sentence Summary

1. The fifteen arrays produce $225$ ordered brackets, $105$ independent, of which $80$ are nonzero and $25$ vanish, the fifteen self-brackets vanishing by antisymmetry for $40$ zero entries in $225$; every right-hand side closes on the same fifteen arrays.
2. Five rules cover everything: $[A_{jk},A_{kl}]=A_{jl}$, $[iS_{jk},iS_{kl}]=-A_{jl}$, $[A_{jk},iS_{kl}]=iS_{jl}$, $[A_{jk},iS_{jk}]=2i(E_{jj}-E_{kk})$, and the eigenvalue-spacing rule for a plane with a diagonal.
3. The coefficients are exactly ten signed values with five magnitudes — $\pm\tfrac23$, $\pm1$, $\pm\tfrac43$, $\pm2$, $\pm4$ — and the entries are short: $76$ one-term, one two-term, three three-term, the two-term being $[A_{xz},iS_{xz}]=2d_2+2d_3$.
4. The forty zeros fall into seven named families, from antisymmetry through disjoint-index commutativity to the abelian Cartan, so the zeros are predicted from the eigenvalues alone and no zero is an accident.
5. There is no sixth rule because the six $\mathfrak{so}(4)$ arrays are halves of plane sums, their brackets being averages of plane brackets, with $[T_{L,a},T_{R,b}]=0$ — and that commutativity closes a subspace of rank two without making it a group factor of a rank-three algebra.

## One-Sentence Version

Five one-line rules produce all $80$ nonzero entries of the $15\times15$ commutator table, whose $40$ zeros fall into seven predicted families and whose coefficients are five rational magnitudes, with the six $\mathfrak{so}(4)$ arrays a closed rank-two subspace rather than a factor.

## What This Simplification Omits

- The four block tables printed entry by entry, the block-by-block nonzero count $12+12+30+3+5+5+3+5+5+0+0+0=80$, the checks table, and the summary, notation table and further reading.

Kept: the conventions and the four-block decomposition; all the counts including $120$ up to sign and $40$ of $225$; the diagonal-basis change with its determinant $\tfrac14$ and the frame's integer rows; the coefficient set and term counts; all five rules with their interpretations; the seven zero families; the four structural readings; and the outside-arrays section with all three brackets and the rank argument.
