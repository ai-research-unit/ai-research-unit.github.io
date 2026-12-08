# __The Fermion–Connection Vertex in the Quartet Basis: The Fifteen Read on the Eight (simplified)__

----> <a href="../articles_physics/the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fifteen arrays of $\mathfrak{su}(4)$ act on the eight fields through $60$ nonzero entries — $30$ on the quartet half and $30$ on the conjugate half — every one of them a coefficient joining one quartet line to one quartet line, with $B-L$ read off the entry and computed for every family, and with three prohibitions that are matrix arithmetic rather than remarks.

## The Load-Bearing Ideas

### 1. The order of the eight, and the one index

The fields are $\xi_\alpha$ and $\bar\xi_\alpha$ with $\alpha\in\{t,r,g,b\}$ the quartet index: there is one index, so every matrix is $4\times4$ and is printed once. The eight are four fields in the $\mathbf{4}$ and four in the $\bar{\mathbf{4}}$, and a $\xi$ beside a $\bar\xi$ on the same line is a particle and its antiparticle, not two members of a doublet. A generator acts as $X$ on the quartet and $-X^{\mathsf{T}}$ on the conjugate, so each array appears once on each half with the opposite sign on the second. The one charge the algebra owns is $B-L=\tfrac13D=\operatorname{diag}(-1,\tfrac13,\tfrac13,\tfrac13)$; electric charge is not in the algebra, because $Q$ would need a half that distinguishes two members of a cell and there is no such half among the fifteen.

### 2. The fifteen in four families

| family | count | matrix | what an entry does | boson's $B-L$ |
|---|---|---|---|---|
| spatial planes | $6$ | $A_{ab}$, $iS_{ab}$, $a,b\in\{x,y,z\}$ | $a\to b$ inside the triple | $0$ |
| $\mathfrak{su}(3)$ Cartan | $2$ | $d_2$, $d_3$ | phases inside the triple | $0$ |
| corner | $1$ | $iD$ | phases, $-3i$ on $t$ and $+i$ on each $a$; no entry moves a line | $0$ |
| mixed planes | $6$ | $A_{ta}$, $iS_{ta}$ | $t\leftrightarrow a$ | $\pm\tfrac43$ |

The last column is the charge the boson carries and not the charge of a field: an entry joining $t$ to $a$ moves a state from $B-L=-1$ to $B-L=+\tfrac13$, so the boson must take $-\tfrac43$ with it, since $-1=\tfrac13-\tfrac43$ — and the vertex conserves $B-L$ exactly. The spatial planes and the Cartan are block-diagonal with the $3\times3$ spatial block acting and the $t$ entry untouched, while the corner and the mixed planes are the ones that touch the lepton line: $iD$ is diagonal with entries $-3i,i,i,i$ and $A_{tx}$, $iS_{tx}$ have their two entries in the $t$ and $x$ slots.

### 3. The selection rule, and the count $24+6$

Dividing the fifteen by what each does to $e_t$ is the one classification that matters for physics: eight directions — the spatial planes and the two differences of frame directions that cancel the lepton entry — act as zero on $e_t$, so no adjoint direction couples to a lepton; the corner $iD$ gives $-3i\,e_t$, the lepton's $B-L$, and changes no line; and the six mixed planes send $e_t$ into the three lines, which are the leptoquarks and the only change of line.

$$
\underbrace{24}_{\text{twelve planes}\times2}+\underbrace{6}_{\text{three frame directions}\times2}=\underbrace{30}_{\text{one half}},\qquad 30+30=\mathbf{60}.
$$

A printed list that takes $iD$ as a member gives $24+4+4=32$ instead, and its extra $4$ belongs to a sum: $iD$'s four entries sit on the same four diagonal cells the three frame directions already occupy. So the count of vertex positions is a basis statement, while the selection rule is not. What the first class forbids is lepton flavour: no generator has an entry joining the lepton line to itself except the diagonal weight on it, so no connection vertex can turn one lepton into another.

### 4. The charge of every entry

The charge an entry transfers is the difference of the diagonals it joins: an entry at row $\imath$, column $\jmath$ sends a fermion on line $\jmath$ to line $\imath$, so the fermion's $B-L$ changes by $\tfrac13(D_{\imath}-D_{\jmath})$ and the boson carries the opposite — and of the five rows, two are nonzero. A spatial-plane entry, a Cartan diagonal and a corner diagonal all transfer $0$; a mixed-plane entry $(t,a)$ takes a spatial state to a lepton, $\tfrac13(-3-1)=-\tfrac43$ for the fermion and $+\tfrac43$ for the boson; and an entry $(a,t)$ takes a lepton to a spatial state, $+\tfrac43$ and $-\tfrac43$.

One charge, one column: there is no $Q$ to print, because the transfer is fixed by the diagonal of $D$ alone. The six mixed planes are $A_{tr}$, $iS_{tr}$ and the same for $g$ and $b$, each joining the lepton line to one spatial line; each of the six is one entry in the quartet and one in the conjugate, so the leptoquark couples to the lepton line and to a spatial line with equal strength. The pairing is fixed rather than chosen: a lepton goes to a spatial line and back, never to another lepton line, because no generator has two entries in the lepton row.

### 5. The conjugate half, and where the minus actually sits

$$
\Gamma_{a,\imath}\bigl(\bar\xi\bigr)=-ig_4\mathbf{g}_{\imath}t_a^{\mathsf{T}},
$$

because $C^{-1}t_aC=-t_a^{\mathsf{T}}$ for the generators of a real form — and the minus is not a convention: a vertex read off the quartet half and copied to the conjugate half with the same sign is wrong on every entry, and the error is invisible in a square. The transfer is computed with row and column exchanged, so every entry of the conjugate half carries the opposite $B-L$: $+\tfrac43$ where the quartet half had $-\tfrac43$ — the sextet's six fields come in conjugate pairs, three at $+\tfrac43$ and three at $-\tfrac43$. The equality of the two halves' counts is a check on the transpose, since transposing moves nonzero entries and does not create or destroy them, so $32=32$ is automatic — and the per-family count is a check that no family is diagonal-heavy: the corner has four entries and transposes to four.

### 6. Three prohibitions, each one line of matrix arithmetic

No generator is a charge: every array is traceless and only the multiples of the identity commute with the whole algebra, so no generator can act as a quantum number — a charge needs a direction the algebra does not contain.

No generator has two entries on the lepton line: the corner has one, the six mixed planes have one each in the $t$ row, and the spatial block has none — so a lepton can be turned into a quark or given a phase, and not into another lepton.

And no generator carries electric charge beyond $B-L$: a $T_3$-like direction would have to commute with the algebra to be a symmetry —

$$
[\tau_3,X]=0\ \ \text{for every }X\text{ in the fifteen implies }\tau_3\propto\mathbb{1}_4,
$$

so the centre of $\mathfrak{su}(4)$ is trivial and no such direction exists — that is the wall, and it is a statement about the centre.

### 7. What the article does not do

It does not derive the fermion Lagrangian: the matrices are the corpus's and the dynamics is the transcription, and the article inherits that ledger without softening it.

## Five-Sentence Summary

1. The eight carry one quartet index, every array acting as $X$ on the quartet and $-X^{\mathsf{T}}$ on the conjugate, with $B-L=\tfrac13D$ the only charge the algebra owns.
2. The fifteen fall into four families — six spatial planes, two Cartan directions, the corner and six mixed planes — and only the mixed planes change a line.
3. The selection rule on $e_t$ gives eight zero actions, the corner at $-3i$ and six leptoquark directions, counting $24+6=30$ per half and $60$ in all, with $32$ the basis-dependent miscount.
4. Each entry transfers $\tfrac13(D_{\imath}-D_{\jmath})$, so the mixed planes give $\pm\tfrac43$, and the conjugate half carries the transposed matrix with a minus and the opposite charges.
5. Three prohibitions follow from matrix arithmetic: no generator is a charge, no generator has two entries on the lepton line, and no $T_3$-like direction exists because the centre is trivial.

## One-Sentence Version

Reading the fifteen on the eight gives $60$ entries in four families whose $B-L$ follows from $\tfrac13$ times the diagonal difference, with a transposed and negated conjugate half and three prohibitions — no charge-carrying generator, no second lepton entry, no $T_3$ — that are one-line matrix facts.

## What This Simplification Omits

- The printed $4\times4$ blocks, the checks list, the summary, the notation table and further reading.

Kept: the index order and the action on the two halves; the charge definitions; the family table with all four boson charges; the $e_t$ classification with the three classes; the $24+6=30$/$60$ count and the $32$ trap; the lepton-flavour consequence; the five-row charge table in prose with both nonzero rows; the fixed lepton-to-spatial pairing; the conjugate-half formula, the $C^{-1}t_aC$ identity and the opposite charges; the transpose count check; and all three prohibitions including the commutator display.
