# __Rank Five From Three: The Weak Factors as a Condensate Index, and Two Theorems Against the Composite Route (simplified)__


----> <a href="../articles_physics/rank-five-from-three-the-weak-factors-as-a-condensate-index.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The weak pair cannot come out of the fifteen of $\mathrm{SU}(4)$ by breaking — a subalgebra never outranks its algebra, so rank five is unreachable from rank three — and it therefore arrives beside it at the restructuring — the right factor carried by the doublet index of the stage doublet, the left by the separate chiral assumption. The primordial $\mathrm{SU}(4)$ model does recover the Standard Model, weak sector included: $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ from the breaking, $\mathrm{SU}(2)_R$ from the right index and $\mathrm{SU}(2)_L$ by the separate chiral assumption, then hypercharge $Y=T_{3R}+\tfrac12(B-L)$ and the electroweak vacuum at $v$ (rank chain $3\to5\to4\to3$).

$$
\text{the primordial force breaks; the stage doublet arrives beside it and carries a doublet index;}\qquad \text{the doublet index is the right weak factor: it arrives with the breaking, not out of it.}
$$

Three statements carry the construction, with three different statuses: a subalgebra never has larger rank than its algebra, a theorem; the sextet cannot make the weak pair, a theorem twice over; and the stage doublet $\Delta_R$ carries a right doublet index, a postulate.

What is not established: why the stage doublet carries a right doublet index at all — that is a postulate and it is the only one; why the index splits into two chiral factors rather than a single one, a second assumption inherited from the corpus; and the dynamics of the condensation itself, which the corpus does not derive for any sector. The rank lemma proves that the weak pair cannot come from inside the fifteen of $\mathrm{SU}(4)$; the construction by which the primordial $\mathrm{SU}(4)$ model recovers the weak sector is the arrival of the weak factors at $M_{\mathrm{VR}}$ — the right triplet on the stage doublet's right index, the left triplet by the separate chiral assumption — together with the breaking $\mathrm{SU}(4)\to\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ by the matrix $\Xi$.

## The Load-Bearing Ideas

### 1. The rank ledger: three is all there is

$$
\dim\mathfrak{su}(4)=15,\qquad \operatorname{rank}\mathfrak{su}(4)=3 .
$$

| item | rank cost |
| --- | --- |
| the strong group $\mathrm{SU}(3)_c$ | $2$ |
| the abelian factor $\mathrm{U}(1)_{B-L}$ | $1$ |
| $\mathrm{SU}(2)_L$ | $1$ |
| $\mathrm{SU}(2)_R$ | $1$ |
| endpoint | $2+1+1+1=\mathbf{5}$ |
| opening balance | $\mathbf{3}$ |

The endpoint costs more than the opening balance: two integers, and the second is smaller — that is the whole of the difficulty.

The two maximal-rank readings spend the same three, which is why they exist:

| subgroup | structure | rank | branching of the $\mathbf{15}$ |
| --- | --- | --- | --- |
| $\mathrm{U}(3)$ | one algebra, kernel of $\operatorname{ad}(iD)$ | $3$ | $\mathbf{9}_0\oplus\mathbf{3}_{+4}\oplus\bar{\mathbf{3}}_{-4}$ |
| $\mathrm{S}(\mathrm{U}(2)\times\mathrm{U}(2))$ | $\mathrm{SU}(2)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ | $1+1+1=3$ | $(\mathbf{3},\mathbf{1})_0\oplus(\mathbf{1},\mathbf{3})_0\oplus(\mathbf{1},\mathbf{1})_0\oplus(\mathbf{2},\mathbf{2})_{\pm2}$ |

Row one buys the spatial block plus one abelian factor; row two buys weak-times-weak plus one abelian factor; neither buys the spatial block *and* weak, because the block needs two ranks and weak needs two and four exceeds three — two ways to spend three ranks, not two halves of five. And the two rows cannot both be exact, since their Lie bracket generates all fifteen generators of $\mathfrak{su}(4)$, which is simple, so a vacuum annihilated by both would break nothing; the model must choose, and the corpus chooses the first row — that is what the restructuring is.

The endpoint is the group at $M_{\mathrm{VR}}$ and the same group below: the vacuum producing the two factors is the lepton line $\operatorname{diag}(-3,1,1,1)$ and it is exact at the restructuring, the rank is three above and three below, and the effective theory below is the same group with the sextet removed.

### 2. The lemma: a subalgebra never outranks its algebra

> Lemma. If $\mathfrak{h}\subseteq\mathfrak{g}$ then $\operatorname{rank}\mathfrak{h}\le\operatorname{rank}\mathfrak{g}$.

Proof: a maximal torus of $\mathfrak{h}$ is an abelian subalgebra of $\mathfrak{g}$ consisting of semisimple elements, so it lies in a maximal torus of $\mathfrak{g}$, and its dimension is therefore at most the dimension of $\mathfrak{g}$'s maximal torus. Applied to the model, $\operatorname{rank}\mathfrak{su}(4)=3$ means every subalgebra of $\mathfrak{su}(4)$ has rank at most $3$. Rank is not a dynamical quantity — it is the dimension of a torus, and a torus does not grow when a vacuum chooses a direction inside it — so no chain of breakings, in any order, with any dynamics, at any temperature, reaches rank five from rank three.

And the block times weak needs five: the endpoint's dimension is a sum of four positive ranks, the sum is five and the opening balance is three, so $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ is not a subgroup of $\mathrm{SU}(4)$ and no condensation will make it one.

This is different from the usual "the algebra is too small", and stronger: the usual objection says there is not enough *dimension*, but dimension is in fact sufficient, $15\ge9+3+3=15$ exactly — what is insufficient is rank, and rank is conserved downwards, which is why the obstruction survives every clever rearrangement of the breaking.

### 3. Two readings of one barrier, and which the corpus uses

| reading | sentence | status |
| --- | --- | --- |
| the wall | the weak force is not inside $\mathrm{SU}(4)$ | true, and it is a dead end |
| the door | therefore every completion must introduce the weak factors from outside $\mathrm{SU}(4)$ | true, and it is a construction |

Read as a wall, the lemma refutes one sentence; read as a door, it excludes an embedding in $\mathfrak{su}(4)$, so every completion needs the weak factors introduced by some other route — an extension, a threshold, or a larger UV group. The inversion is not rhetoric: a defensive article says the algebra forbids the naive reading so we retreat to a postulate, while the correct article says the algebra forbids the naive reading, so the weak factors must be introduced from outside, and here is the postulated index this model uses — the exclusion is a theorem, and it constrains the construction. Whatever introduces the weak factors must be an object that can arrive, which is to say not a subalgebra and not a subset of the fifteen; among the objects a restructuring possesses — a vacuum, a condensate, a scalar multiplet, a set of couplings — only the scalar multiplet has indices, and only an index can bring in a factor; that is why the mechanism is the index and not the debris.

### 4. The mechanism: the matrix and the stage doublet

The mechanism is two fields at one scale. The scalar matrix is Hermitian, $\Xi\in\mathbf{15}\oplus\mathbf1$ ($16$ real components), and the stage doublet is

$$
\Delta_R\in(\mathbf{4},\mathbf{1},\mathbf{2}),\qquad 4\cdot1\cdot2=8\ \text{complex},\qquad 16\ \text{real components}.
$$

The $\mathrm{SU}(4)$ index of $\Xi$ breaks: a vacuum along the lepton line, $\Xi\propto(1,0,0,0)$, takes

$$
\mathrm{SU}(4)\ \longrightarrow\ \mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L},\qquad 15\to9,
$$

and the six generators that leave are eaten — they are the sextet, and the corpus proves it twice over, the adjoint mass matrix putting $32v^2$ on the six planes through the lepton line and $0$ on the nine that avoid it, and $\operatorname{ad}(iD)$ having the sextet as its $\pm4i$ eigenspace. The stage doublet $\Delta_R$ carries the right index: a scalar that must be a doublet announces a two-dimensional internal space — that space is the right weak factor $\mathrm{SU}(2)_R$, not a fragment of the primordial force but a property of the field that arrives beside the vacuum. It carries one $\mathrm{SU}(2)$ only; the left factor is the separate chiral assumption. The census is $16+16=32=9+23$.

| what happens | where it lives | rank |
| --- | --- | --- |
| $\mathrm{SU}(4)$ condenses along the lepton line | the $\mathrm{SU}(4)$ index of $\Xi$ | $3$ |
| six leptoquarks eaten, the strong group and $B-L$ survive | the stabiliser of that line | $2+1$ |
| a two-dimensional internal space appears | the $\mathbf{2}$ index of $\Delta_R$ | $1$ |
| its chiral value is the second weak factor | the separate chiral assumption | $1$ |
| endpoint | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ | $\mathbf{3+1+1=5}$ |

Note what the table does not say: it does not say the sextet becomes anything — the sextet is eaten and its mass goes up, not down, and the charge theorem and the confinement-scale theorem below are two independent reasons nothing else was possible. Note also the ordering: the breaking is done by the $\mathrm{SU}(4)$ index, a dynamical statement, the birth by the copy index, a representational one — one event with two aspects, and the aspects are ranked: the breaking is the physics, the birth is the bookkeeping of a representation that the physics required.

### 5. The ranks add because the factors are independent

Ranks add across independent factors and never across a subgroup relation:

$$
\operatorname{rank}\bigl(\mathrm{SU}(3)\times\mathrm{U}(1)\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\bigr)=2+1+1+1=5,
$$

whereas for any $\mathfrak{h}\subseteq\mathfrak{su}(4)$ the same sum is capped at three by the lemma. So $3+1+1=5$ is a certificate and not a loophole: if the weak factors were pieces of the primordial force, five would be unreachable, and that the endpoint reaches five is evidence that the weak factors sit beside — separate factors, born with the restructuring.

"Arrives with the index" and "rank five from rank three" are the same statement in two vocabularies: the first says where the group comes from, the second what its rank must be, and the lemma says the two are only compatible if the group is not a subalgebra — no construction satisfies the second without the first, which is why the arrival reading is forced rather than chosen.

One check that the endpoint is a group and not a list: the four factors are pairwise commuting and each closed under brackets, so the product is a group of dimension $9+3+3=15$ and rank $5$ — its dimension equals $\mathfrak{su}(4)$'s and its rank exceeds it, and equal dimension with greater rank is possible exactly because the two are not related by inclusion.

### 6. The price: one postulate, and what the energy ledger says

What is postulated is that the stage doublet $\Delta_R$ is a $(\mathbf{4},\mathbf{1},\mathbf{2})$; the matrix $\Xi$ is forced, and nothing in the fifteen forces the doublet's representation. It is cheap in this corpus specifically because the scalar sector is the one place in the frame with no algebraic guidance at all, so the postulate spends a currency the corpus already spends — the restructuring does not open a new debt, it names an existing one as the birth certificate of the weak force.

What is not postulated: no new symmetry group, since the endpoint is $\mathrm{SU}(3)\times\mathrm{U}(1)\times\mathrm{SU}(2)\times\mathrm{SU}(2)$; no new scale, the scales being $M_{\mathrm{VR}}$ and $v$; no new confining dynamics, since no bound state is built; no matching rule for $W_{L,3}$, $W_{R,3}$, which are the Cartans of factors that exist from the restructuring on; and no new vacuum, since $iD=\operatorname{diag}(-3i,i,i,i)$ is the corpus's. The honest size of the postulate: it is a choice of representation in a sector where the corpus has no guidance — not a small choice, since a $(\mathbf{4},\mathbf{1},\mathbf{1})$ would break $\mathrm{SU}(4)$ and produce no index at all, but the smallest available, and the only one that both breaks the primordial force and carries a two-dimensional internal space.

The natural objection to a "born" group is that it has no scale; it has one — the weak bosons get their masses from the two stage fields, given at different scales:

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

$$
M_X\sim g_4\,v_C,\qquad m_W\sim g\,v,\qquad v=8.0384\times10^{-18},
$$

| scale | what happens | who gets an energy |
| --- | --- | --- |
| $M_{\mathrm{VR}}\gtrsim8.1691\times10^{-15}$ | $\mathrm{SU}(4)$ breaks, sextet eaten, the strong group and $B-L$ survive | the six leptoquarks |
| $v=8.0384\times10^{-18}$ | electroweak breaking | $W$, $Z$ |

The arrival brings in the group and the first vacuum kills the right half of it; no object is built from parts a thousand times heavier than itself, and the left half waits for its own vacuum.

### 7. The other route, closed elsewhere, and what this does not say

The temptation, in its strongest form: the sextet is six generators, the weak pair is six generators, so perhaps the six recompose into the pair — six for six, the dimension matching and nothing else. Two theorems close it, and they are independent: charge — every sextet member has $Q=\pm\tfrac23$, so two bind to $Q\in\{0,\pm\tfrac43\}$ and never $\pm1$, the $\mathrm{SU}(4)$ singlet being neutral identically, six neutral vectors and no charged one against the observed four charged and two neutral; and size — a bound state weighs at least its confinement scale, here $M_{\mathrm{VR}}\gtrsim8.1691\times10^{-15}$, so a $2.6141\times10^{-18}$ composite is out by more than three orders of magnitude. A repair of the charge problem leaves the mass problem and the other way round, so a route closed twice is closed in a way a better calculation cannot reopen.

Four boundaries, one line each: the weak pair is not a subalgebra of the fifteen, but the primordial $\mathrm{SU}(4)$ model does recover the Standard Model, the right weak triplet arriving at $M_{\mathrm{VR}}$ on the stage doublet's right index and the left triplet by the separate chiral assumption — the rank (five) is a theorem, the birth (the doublet index) is the one postulate; it does not fix the numerical values of the electroweak couplings, which are the Standard Model's; it does not explain the value split, the split of the copy index into two factors being inherited from the corpus as a fact and not as a derivation; and it does not fix the order of the two events — whether the index appears *with* the condensation or is *required by* it is a phrasing to choose once and keep, since the two are different claims and mixing them is how a characterisation becomes a pretended derivation.

## Five-Sentence Summary

1. $\mathrm{SU}(4)$ has rank three, while $\mathrm{SU}(3)\times\mathrm{U}(1)\times\mathrm{SU}(2)\times\mathrm{SU}(2)$ needs rank five, and a subalgebra never outranks its algebra.
2. So the weak factors cannot be a subalgebra of the primordial force; every completion introduces them by another route, and this model chooses the postulated doublet index at the restructuring.
3. The matrix $\Xi\in\mathbf{15}\oplus\mathbf1$ does the $\mathrm{SU}(4)$ breaking, which takes $15\to9$ and eats the sextet; the stage doublet $\Delta_R\in(\mathbf{4},\mathbf{1},\mathbf{2})$ carries the right index, and the left factor is the separate chiral assumption.
4. The ranks add across independent factors as $3+1+1=5$, a certificate that the factors are separate, at equal dimension $15$ and greater rank.
5. The one postulate is the doublet representation, the weak energies come from $v=8.0384\times10^{-18}$ rather than $M_{\mathrm{VR}}$, and the composite route is closed twice over by charge and by size.

## One-Sentence Version

Rank is conserved downwards, so the weak force cannot be a subalgebra of $\mathrm{SU}(4)$; this model introduces it through the postulated doublet index carried by the condensate, with the left factor as the separate chiral assumption, giving rank $3+1+1=5$ beside it.

## What This Simplification Omits

- The checks table, the "distinctions easy to lose" list, the summary, the notation table and further reading; the deliverables table and the internal working note; the full proofs of the two closing theorems, cited from the charge theorem article.

Kept: both boxes; the three-status table; the not-established list; the not-a-derivation statement; $\dim15$ and $\operatorname{rank}3$; the four-item rank ledger with the endpoint $5$; both maximal-rank rows with branchings; the "not two halves of five" and simplicity arguments; the below-$M_{\mathrm{VR}}$ statement; the lemma with its torus proof and the $15\ge9+3+3$ dimension remark; the wall/door table; the arrival-forces-the-construction argument; the object inventory; the $\Xi\in\mathbf{15}\oplus\mathbf1$ matrix and the $\Delta_R\in(\mathbf{4},\mathbf{1},\mathbf{2})$ display with $8$ complex and $16$ real; the $15\to9$ breaking with $32v^2$ and $\pm4i$; the right index and the separate chiral assumption; the five-row mechanism table; the eaten-mass-goes-up remark; the ordering of aspects; the additivity display and certificate argument; the equal-dimension-greater-rank check; the postulate and its currency; the not-postulated table's five items; the honest-size paragraph with $(\mathbf{4},\mathbf{1},\mathbf{1})$; the $M_X$, $m_W$ and $8.0384\times10^{-18}$ displays; the two-row scale table; the two independent closures with $8.1691\times10^{-15}$ and $2.6141\times10^{-18}$; and the four boundaries.
