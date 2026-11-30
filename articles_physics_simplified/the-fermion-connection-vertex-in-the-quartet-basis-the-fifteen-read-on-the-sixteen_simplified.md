# __The Fermion–Connection Vertex in the Quartet Basis: The Fifteen Read on the Sixteen (simplified)__

----> <a href="../articles_physics/the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The fifteen arrays of $\mathfrak{su}(4)$ act on the sixteen fields through $120$ nonzero entries — $60$ on the quartet half and $60$ on the conjugate half — every one of them a coefficient joining one quartet line to one quartet line, with $B-L$ read off the entry and computed for every family, and with three prohibitions that are matrix arithmetic rather than remarks.

## The Load-Bearing Ideas

### 1. The order of the sixteen, and the two indices

The fields are $\xi_{\alpha,i}$ and $\bar\xi_{\alpha,i}$ with $i\in\{t,r,g,b\}$ the quartet index, slow, and $\alpha\in\{1,2\}$ the copy index, fast; the sixteen are two quartets and two antiquartets, eight fields in the $\mathbf{4}$ and eight in the $\bar{\mathbf{4}}$. The copy index is the weak-doublet slot and the model does not represent it: $\alpha$ distinguishes the two members of a cell — for the lepton line the neutrino from the electron, for a spatial line the up from the down — and no generator of the fifteen carries an $\alpha$. The convention of the whole article is that an array $X$ on the sixteen is $X\otimes\mathbb{1}_2$, so each $4\times4$ array is printed twice on the diagonal and never off it, and a reader who wants the quartet content can read the top-left $8\times8$ block and stop. The charges the group owns are $B-L=\tfrac13D=\operatorname{diag}(-1,\tfrac13,\tfrac13,\tfrac13)$ and $Q=\tau_3+\tfrac12(B-L)$.

### 2. The fifteen in four families

| family | count | matrix | what an entry does | boson's $B-L$ |
|---|---|---|---|---|
| spatial planes | $6$ | $A_{ab}$, $iS_{ab}$, $a,b\in\{x,y,z\}$ | $a\to b$ inside the triple | $0$ |
| $\mathfrak{su}(3)$ Cartan | $2$ | $d_2$, $d_3$ | phases inside the triple | $0$ |
| corner | $1$ | $iD$ | phases, $-3i$ on $t$ and $+i$ on each $a$; no entry moves a line | $0$ |
| mixed planes | $6$ | $A_{ta}$, $iS_{ta}$ | $t\leftrightarrow a$ | $\pm\tfrac43$ |

The last column is the charge the boson carries and not the charge of a field: an entry joining $t$ to $a$ moves a state from $B-L=-1$ to $B-L=+\tfrac13$, so the boson must take $-\tfrac43$ with it, since $-1=\tfrac13-\tfrac43$ — and the vertex conserves $B-L$ exactly. The spatial planes and the Cartan are block-diagonal with the $3\times3$ spatial block acting and the $t$ entry untouched, while the corner and the mixed planes are the ones that touch the lepton line: $iD$ is diagonal with entries $-3i,i,i,i$ and $A_{tx}$, $iS_{tx}$ have their two entries in the $t$ and $x$ slots.

### 3. The selection rule, and the count $48+12$

Dividing the fifteen by what each does to $e_t$ is the one classification that matters for physics: eight directions — the spatial planes and the two differences of frame directions that cancel the lepton entry — act as zero on $e_t$, so no adjoint direction couples to a lepton; the corner $iD$ gives $-3i\,e_t$, the lepton's $B-L$, and changes no line; and the six mixed planes send $e_t$ into the three lines, which are the leptoquarks and the only change of line.

$$
\underbrace{48}_{\text{twelve planes}\times2\times2}+\underbrace{12}_{\text{three frame directions}\times2\times2}=\underbrace{60}_{\text{one half}},\qquad 60+60=\mathbf{120}.
$$

A printed list that takes $iD$ as a member gives $48+8+8=64$ instead, and its extra $8$ belongs to a sum: $iD$'s four entries sit on the same four diagonal cells the three frame directions already occupy, two each. So the count of vertex positions is a basis statement, while the selection rule is not. What the first class forbids is lepton flavour: no generator has an entry joining the lepton line to itself except the diagonal weight on it, so no connection vertex can turn one lepton into another.

### 4. The charge of every entry

The charge an entry transfers is the difference of the diagonals it joins: an entry at row $\imath$, column $\jmath$ sends a fermion on line $\jmath$ to line $\imath$, so the fermion's $B-L$ changes by $\tfrac13(D_{\imath}-D_{\jmath})$ and the boson carries the opposite — and of the five rows, two are nonzero. A spatial-plane entry, a Cartan diagonal and a corner diagonal all transfer $0$; a mixed-plane entry $(t,a)$ takes a spatial state to a lepton, $\tfrac13(-3-1)=-\tfrac43$ for the fermion and $+\tfrac43$ for the boson, with $Q=+\tfrac23$; and an entry $(a,t)$ takes a lepton to a spatial state, $+\tfrac43$ and $-\tfrac43$, with $Q=-\tfrac23$.

The $Q$ column is half the $B-L$ column, and that is not a coincidence: every connection vertex is diagonal in the copy index, so $\tau_3$ is the same before and after, and $\Delta Q=\Delta(B-L)/2$ for the fermion — the two charges agree on the sector because the sector cannot see $\tau_3$. In particle names the six mixed planes give $\nu\to u_r$ and $e\to d_r$ for $A_{tr}$, $iS_{tr}$, and the same for $g$ and $b$, each at $Q=\mp\tfrac23$; each of the six is one entry in the quartet and two in the sixteen, because the copy index doubles it. So the leptoquark couples to both members of the doublet with the same strength, and the pairing is fixed rather than chosen: $\nu$ goes to $u$ and $e$ to $d$, never $e$ to $u$, because the vertex cannot change $\alpha$.

### 5. The conjugate half, and where the minus actually sits

$$
\Gamma_{a,\imath}\bigl(\bar\xi\bigr)=-ig_4\gamma_{\imath}\bigl(t_a^{\mathsf{T}}\otimes\mathbb{1}_2\bigr),
$$

because $C^{-1}t_aC=-t_a^{\mathsf{T}}$ for the generators of a real form — and the minus is not a convention: a vertex read off the quartet half and copied to the conjugate half with the same sign is wrong on every entry, and the error is invisible in a square. The transfer is computed with row and column exchanged, so every entry of the conjugate half carries the opposite $B-L$: $+\tfrac43$ where the quartet half had $-\tfrac43$ — the sextet's six fields come in conjugate pairs, three at $+\tfrac43$ and three at $-\tfrac43$. The equality of the two halves' counts is a check on the transpose, since transposing moves nonzero entries and does not create or destroy them, so $64=64$ is automatic — and the per-family count is a check that no family is diagonal-heavy: the corner has four entries and transposes to four.

### 6. Three prohibitions, each one line of matrix arithmetic

No generator changes the copy index: every array is $\mathbb{1}_2$ on $\alpha$, so $(X\otimes\mathbb{1}_2)$ has no entry between $\alpha=1$ and $\alpha=2$ — no connection vertex converts a $\nu$ into an $e$ or a $u$ into a $d$, and there is no $W$ in the model for the same reason; the copy index carries a global $\mathrm{U}(2)$ the sector cannot see, and whether the Yukawa sector breaks it is another article's question.

No generator has two entries on the lepton line: the corner has one, the six mixed planes have one each in the $t$ row, and the spatial block has none — so a lepton can be turned into a quark or given a phase, and not into another lepton.

And no generator carries $T_3$: the fifteen are $\mathbb{1}$ on the copy index, so no combination of them can produce $\tau_3$ —

$$
[\mathbb{1}_4\otimes\tau_3,\;X\otimes\mathbb{1}_2]=0\ \ \text{for every }X\text{ in the fifteen},
$$

so $\tau_3$ commutes with the whole algebra and is not in it — that is the wall, and it is a commutation statement.

### 7. What the article does not do

It does not derive the fermion Lagrangian: the matrices are the corpus's and the dynamics is the transcription, and the article inherits that ledger without softening it.

## Five-Sentence Summary

1. The sixteen carry a slow quartet index and a fast copy index, every array acting as $X\otimes\mathbb{1}_2$, with $B-L=\tfrac13D$ and $Q=\tau_3+\tfrac12(B-L)$.
2. The fifteen fall into four families — six spatial planes, two Cartan directions, the corner and six mixed planes — and only the mixed planes change a line.
3. The selection rule on $e_t$ gives eight zero actions, the corner at $-3i$ and six leptoquark directions, counting $48+12=60$ per half and $120$ in all, with $64$ the basis-dependent miscount.
4. Each entry transfers $\tfrac13(D_{\imath}-D_{\jmath})$, so the mixed planes give $\pm\tfrac43$ with $Q$ half of that, and the conjugate half carries the transposed matrix with a minus and the opposite charges.
5. Three prohibitions follow from matrix arithmetic: no copy-index change, no second entry on the lepton line, and no $T_3$, which commutes with the algebra and is therefore not in it.

## One-Sentence Version

Reading the fifteen on the sixteen gives $120$ entries in four families whose charges follow from $\tfrac13$ times the diagonal difference, with a transposed and negated conjugate half and three prohibitions — no copy change, no second lepton entry, no $T_3$ — that are one-line matrix facts.

## What This Simplification Omits

- The printed $4\times4$ blocks and the $8\times8$ form of $A_{tx}\otimes\mathbb{1}_2$, the checks list, the summary, the notation table and further reading.

Kept: the index order and the $X\otimes\mathbb{1}_2$ convention; the charge definitions; the family table with all four boson charges; the $e_t$ classification with the three classes; the $48+12=60$/$120$ count and the $64$ trap; the lepton-flavour consequence; the five-row charge table in prose with both nonzero rows; $\Delta Q=\Delta(B-L)/2$; the particle names and the fixed $\nu\to u$, $e\to d$ pairing; the conjugate-half formula, the $C^{-1}t_aC$ identity and the opposite charges; the transpose count check; and all three prohibitions including the commutator display.
