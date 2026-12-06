# A Pure SU(3) Model: Three Lines, Eight Generators, No Second Index

*Status of this note.* This is the pure $\mathrm{SU}(3)$ case of a comparison, not a claim of the corpus. The corpus's primordial model is $\mathrm{SU}(4)$ on four lines; this note asks what the same construction gives when the group is $\mathrm{SU}(3)$ on three lines and nothing else is added. There is no colour in it — the three lines are three lines, and the one declaration is which of them is the lepton. There is no copy index, because $\mathrm{SU}(3)$ has no second two-valued structure to supply one. Every number below is either an exact property of $\mathfrak{su}(3)$ or a consequence of a stated choice, and the two are kept apart.

## What the Model Is

**One group, one carrier, one coupling.**

| element | content |
| --- | --- |
| carrier | $\mathbb C^3$, three lines |
| group | $\mathrm{SU}(3)$, the unitary group of the carrier |
| algebra | $\mathfrak{su}(3)$, eight real dimensions, rank $2$ |
| gauge fields | eight, the adjoint |
| coupling | one, $g_3$ |
| fermions | the fundamental $\mathbf3$ and its conjugate $\bar{\mathbf3}$ |
| factors | none |

The carrier is three lines and the group is the full unitary group of the carrier. That is the whole of the construction: no product, no second factor, no label attached to the matter beyond the two the group itself supplies.

## The Eight, and Where They Come From

Nine cells, one trace, eight.

$$
\mathfrak{su}(3)=\{K\in M_3(\mathbb C):K^{*}=-K,\ \operatorname{tr}K=0\},
\qquad
\dim_{\mathbb R}\mathfrak{su}(3)=9-1=8 .
$$

Six off-diagonal planes and two diagonal directions. The diagonal directions are the Cartan subalgebra, of dimension two, and two is the rank. There is no cell left over and nothing to set aside: the eight are exactly the traceless anti-Hermitian arrays on three lines.

**The adjoint has no pieces.** $\mathfrak{su}(3)$ is simple. Close any single generator under brackets with the whole algebra and the closure is all eight; there is no proper ideal, no invariant subspace, and no splitting to split along. A decomposition of the eight into smaller groups is therefore not a statement about $\mathfrak{su}(3)$.

## What the Group Acts On

**Six Weyl fields, three Dirac fermions, and no doubling beyond the conjugate.**

$$
\mathbf3\oplus\bar{\mathbf3},\qquad 3+3=6 .
$$

The antiparticles are the $\bar{\mathbf3}$, and that is the only sense in which this model has a second copy of anything: the conjugate module is a different module from the fundamental, so particles and antiparticles occupy different multiplets and both are needed.

**Why not the three alone.** The cubic index is $+1$ on the $\mathbf3$ and $-1$ on the $\bar{\mathbf3}$, so a single triplet is anomalous and there is nothing to cancel it with. The pair is forced by consistency and not chosen:

$$
1(+1)+1(-1)=0 .
$$

That is the group's whole constraint on the number of fermions: the count must be balanced between $\mathbf3$ and $\bar{\mathbf3}$. Six is the minimal legal content, and it is one Dirac triplet.

**No global obstruction.** $\pi_4(\mathrm{SU}(3))=0$, so the Witten parity that constrains $\mathrm{SU}(2)$ has nothing to attach to here. The perturbative cancellation above is the only condition.

**No second index.** There is no structure in $\mathfrak{su}(3)$ that could supply a two-valued label on the matter: the algebra has one fundamental module, its conjugate, and no further slot. What the model contains is six states. If a two-valued label were declared on top of them, it would be a declaration about the matter and not a property of the group, and it would double the count to twelve by hand.

## The Frame Degenerates at Every Point

Take the three diagonal arrays with one entry raised and the other two equal:

$$
M_1=\operatorname{diag}(2,-1,-1),\quad
M_2=\operatorname{diag}(-1,2,-1),\quad
M_3=\operatorname{diag}(-1,-1,2).
$$

They are traceless, they are permuted by $S_3$, and

$$
M_1+M_2+M_3=0 .
$$

So they are dependent, always. Their Gram matrix has $6$ on the diagonal and $-3$ off it, with eigenvalues $9,9,0$:

$$
\operatorname{tr}(M_jM_k)=
\begin{pmatrix}6&-3&-3\\-3&6&-3\\-3&-3&6\end{pmatrix},
\qquad \operatorname{rank}=2 .
$$

**A frame of rank three is impossible in $\mathrm{SU}(3)$.** The traceless diagonal space is two-dimensional, so three diagonal directions cannot be independent; the frame is degenerate at every point and there is no parameter that could make it otherwise. This is the sharp difference from the four-line case, where the traceless diagonal space is three-dimensional and a frame of three can be independent for every value of the one parameter except one. In $\mathrm{SU}(3)$ the exceptional value is the only value.

## One Covariant Derivative

$$
D_{\imath}=\partial_{\imath}-ig_3\sum_{a=1}^{8}A_{a,\imath}t_a ,
$$

one coupling multiplying eight fields. No second gauge term exists because no second factor exists, and no term multiplying a label exists because there is no label: the derivative acts on the $\mathbf3$ and on the $\bar{\mathbf3}$ and on nothing else.

## What a Line-Breaking Gives

Let the vacuum pick a line, so that the surviving group is the stabiliser of that line. With $D=\operatorname{diag}(2,-1,-1)$ the algebra splits by the adjoint action of $D$:

$$
\mathfrak{su}(3)=\underbrace{\bigl(\mathfrak{su}(2)\oplus\mathfrak u(1)\bigr)}_{\text{four massless}}\oplus\underbrace{\bigl(\mathbf2\oplus\bar{\mathbf2}\bigr)}_{\text{four heavy}} ,
\qquad 4+4=8 .
$$

The mass is $2v^{2}(\Delta d)^{2}$ on each direction, with $\Delta d$ the difference of the two diagonal entries the direction moves. For $D=\operatorname{diag}(2,-1,-1)$ the differences are $3$ between line one and either other line, and $0$ between the two equal lines:

| directions | count | $\Delta d$ | mass |
| --- | --- | --- | --- |
| the two that move line one, both orientations | $4$ | $3$ | $18v^{2}$ |
| the two that move nothing | $2$ | $0$ | $0$ |
| the Cartan | $2$ | $0$ | $0$ |

Four heavy and four massless. The massless set is exactly $\mathfrak{su}(2)\oplus\mathfrak u(1)$, the stabiliser of the chosen line — three of $\mathfrak{su}(2)$ and one of $\mathfrak u(1)$ — which is the algebra that survives when a line is frozen out. Nothing is left over and nothing has to be added.

### The scalars at the same scale

The nine real scalar components follow the same count, by Goldstone's theorem.

| | above the breaking | at and below it |
| --- | --- | --- |
| the nine components | $\mathbf8\oplus\mathbf1$: eight traceless and one trace | $4$ eaten $+\,5$ surviving |
| masses above | $\mu_\Xi$ (the octet), $\mu_\Xi+3\mu_s$ (the trace) | $5=4+1$ |

The five is $(n-1)^{2}+1$ at $n=3$: under the stabiliser $\mathrm U(2)$ the survivors are the four real directions of $\mathfrak u(2)$ — an $\mathfrak{su}(2)$ triplet and one abelian direction — plus one singlet. The four eaten are the $\mathbf2\oplus\bar{\mathbf2}$ of the split, and they are the four heavy vectors' Goldstones. Above the scale all nine are massive, and the eight octet states share one mass exactly, for the reason [the comparison](su-comparison.html) §8 gives: the invariant ring has two quadratic monomials, so the mass matrix has one eigenvalue per irreducible block and no freedom inside either.

## The Ledger, and the Uniform Row

The same construction at $n=2,3,4$ gives one table, and it is the shortest statement of what a pure $\mathrm{SU}(n)$ model is:

| | $\mathrm{SU}(2)$ | $\mathrm{SU}(3)$ | $\mathrm{SU}(4)$ |
| --- | --- | --- | --- |
| lines | $2$ | $3$ | $4$ |
| generators $n^{2}-1$ | $3$ | $8$ | $15$ |
| rank $n-1$ | $1$ | $2$ | $3$ |
| minimal legal content | $2\cdot\mathbf2=4$ | $\mathbf3\oplus\bar{\mathbf3}=6$ | $\mathbf4\oplus\bar{\mathbf4}=8$ |
| Weyl fields (states) | $4$ ($8$) | $6$ ($12$) | $8$ ($16$) |
| Dirac fermions | $2$ | $3$ | $4$ |
| massless directions after a line-breaking, $(n-1)^{2}$ | $1$ | $4$ | $9$ |
| heavy directions, $2(n-1)$ | $2$ | $4$ | $6$ |
| real scalars, one Hermitian $n\times n$ | $4$ | $9$ | $16$ |
| scalar masses above, $\mu_\Xi$ / $\mu_\Xi+n\mu_s$ | $\mu_\Xi$ / $\mu_\Xi+2\mu_s$ | $\mu_\Xi$ / $\mu_\Xi+3\mu_s$ | $\mu_\Xi$ / $\mu_\Xi+4\mu_s$ |
| scalars eaten / surviving, $2(n-1)$ / $(n-1)^{2}+1$ | $2$ / $2$ | $4$ / $5$ | $6$ / $10$ |
| on-shell degrees of freedom | $18$ | $37$ | $62$ |
| thermal weight $g_{*}$ | $17$ | $35.5$ | $60$ |
| $b_{0}$ | $\tfrac{17}{3}$ | $\tfrac{17}{2}$ | $\tfrac{34}{3}$ |

Three regularities hold in all three cases: the number of Dirac fermions is $n$, the rank is $n-1$, and a broken line leaves $(n-1)^{2}$ massless directions. The $\mathrm{SU}(3)$ column is the middle one, and six states with three Dirac fermions is its content.

## The Coefficient at Three Lines

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac16T_Sn_s ,
\qquad C_A=3,\quad T_R=\tfrac12,\quad N_f=3,\quad T_Sn_s=3+0=3 .
$$

| contribution | the number | its term |
| --- | --- | --- |
| the eight connections | $C_A=3$ | $+\tfrac{11}{3}\cdot3=+11$ |
| the six Weyl fields | $N_f=3$ Dirac | $-\tfrac43\cdot\tfrac12\cdot3=-2$ |
| the scalar, $\mathbf8\oplus\mathbf1$ | $T_Sn_s=3+0$ | $-\tfrac16\cdot3=-\tfrac12$ |
| total | | $\mathbf{\tfrac{17}{2}=8.5}$ |

**Below QCD's seven.** Six flavours of quark give $b_0=11-\tfrac23\cdot6=7$; this row has $N_f=3$ and an extra adjoint scalar, and lands at $8.5$. The two changes pull in opposite directions and the scalar wins.

**The pattern in $n$.** Every term is linear in $n$ — $C_A=n$, $T_Sn_s=n$, and the rule $N_f=n$ — so $b_0=17n/6$, and at $n=3$ that is $17/2$.

## What Is Derived and What Is Declared

| item | where it comes from | status |
| --- | --- | --- |
| $\mathrm{SU}(3)$ | the unitary group of a three-dimensional carrier | derived, given the carrier |
| the eight | $3\times3$ cells minus the trace | derived |
| the pairing $\mathbf3\oplus\bar{\mathbf3}$ | cancellation of the cubic anomaly | derived, given that fermions are in the fundamental |
| the count six | $3+3$ | derived, given the pairing |
| the identification of the three lines with observed states | — | declared |
| which line is the lepton | — | declared |
| one coupling | one factor | derived |

The single declaration is the identification of the lines. Everything else in the table follows from the group and from the requirement that the content be consistent.

## The Checks

| claim | check | result |
| --- | --- | --- |
| the dimension | $9$ cells minus the trace | $8$ |
| the rank | maximal torus of $\mathfrak{su}(3)$ | $2$ |
| the algebra is simple | Lie closure of each single generator | $8$ of $8$ |
| the cubic anomaly | $1(+1)+1(-1)$ | $0$ |
| the global anomaly | $\pi_4(\mathrm{SU}(3))$ | $0$, nothing to obstruct |
| the frame's Gram | $\operatorname{tr}(M_jM_k)$ | $6$ diagonal, $-3$ off |
| the frame's rank | eigenvalues of the Gram | $9,9,0$; rank $2$, degenerate |
| the adjoint branching | under the stabiliser of a line | $(\mathbf3_0\oplus\mathbf1_0)\oplus(\mathbf2\oplus\bar{\mathbf2})$ |
| the heavy count | $\Delta d=3$ directions | $4$ at $18v^{2}$ |
| the massless count | $\Delta d=0$ directions and the Cartan | $4$ |

## Distinctions That Are Easy to Lose

**A subalgebra is not a factor.** The surviving $\mathfrak{su}(2)\oplus\mathfrak u(1)$ is four dimensions *inside* the eight, isolated by the vacuum. It is not a group multiplying the fields; the vacuum did the isolating, and above the scale at which it acts there is no splitting of the eight at all.

**An octet is not a piece of anything larger.** Here the eight *is* the whole adjoint, and the point is the reverse of the four-line case: the eight is not a residue of a fifteen, it is the entire gauge sector. Nothing is being deleted.

**A conjugate is not a label.** The $\bar{\mathbf3}$ is a module, with its own indices and its own charges, and the antiparticles live in it. It is not a second copy of the $\mathbf3$ with a tag attached.

**A degenerate frame is not a broken one.** The three diagonals of $\mathrm{SU}(3)$ are dependent at every point. There is no frame that could be non-degenerate, so nothing is being lost when they are dependent.

## Summary

**One group.** $\mathrm{SU}(3)$, eight real dimensions, rank two, one coupling, three lines. No product, no second factor, no second index.

The eight are six planes and two diagonals: nine cells less the trace. The algebra is simple, so the adjoint has no invariant subspace and the eight cannot be assembled from smaller groups.

The matter is $\mathbf3\oplus\bar{\mathbf3}$ taken three times: six Weyl fields, twelve states, three Dirac fermions. The pair is forced because a single triplet is anomalous, and the antiparticles are the conjugate module. That is the group's entire constraint on the count, and six is the minimum.

The diagonal frame is three arrays summing to zero, of rank two at every point: a frame of rank three does not exist in $\mathrm{SU}(3)$, because the traceless diagonal space is two-dimensional.

Breaking by a line leaves four massless directions — $\mathfrak{su}(2)\oplus\mathfrak u(1)$ — and four at $18v^{2}$. The massless set is exactly the stabiliser, and nothing has to be added to complete it.

**The row in the ledger.** Of the three pure models, this is the one with three Dirac fermions, eight gauge fields, and a rank-two algebra. It contains no colour, no copy index, and no factor; the only declaration is which line is the lepton.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $G=\mathrm{SU}(3)$ | the group, acting on the three-dimensional complex carrier |
| $\mathbf3,\bar{\mathbf3}$ | the fundamental and its conjugate, six states together |
| $D$ | the vacuum direction, $\operatorname{diag}(2,-1,-1)$ |
| $M_j$ | the three diagonal arrays, permuted by $S_3$, summing to zero |
| $g_3$ | the one coupling |
| $\Delta d$ | the difference of diagonal entries a generator moves |

## Further Reading

- [The Primordial Model: Four Lines, Fifteen Generators, One Declaration](../../articles_physics/the-primordial-model-four-lines-fifteen-generators-one-declaration.html). The four-line case, whose ledger this note takes the $n=3$ row of.
- [The Symmetry Group SU(3) of the Strong Force](../../articles_physics/the-symmetry-group-su3-of-the-strong-force.html). The eight and their construction, from the other direction.
- [A Pure SU(2) Model: Two Lines, Three Generators](su2.html). The $n=2$ row, where the group does fix the count.
- [The Model Comparison](su-comparison.html). All seven rows, with the count tables and the $17n/6$ column.
- [A Pure SU(4) Model](su4.html). The next step, where the count is declared.
- [Internal Note: The Strong Interaction in the Biquaternion Corpus](../internal-note-on-the-strong-interaction-in-the-corpus.html). Why the corpus reaches $\mathrm{SU}(2)$ and not $\mathrm{SU}(3)$, and what that boundary costs.
