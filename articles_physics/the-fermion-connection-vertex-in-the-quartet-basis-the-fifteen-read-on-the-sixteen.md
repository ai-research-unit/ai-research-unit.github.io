# __The Fermion–Connection Vertex in the Quartet Basis: The Fifteen Read on the Eight__

----> <a href="../articles_physics_simplified/the-fermion-connection-vertex-in-the-quartet-basis-the-fifteen-read-on-the-sixteen_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article prints the fermion side of the connection interaction: the fifteen arrays of $\mathfrak{su}(4)$ acting on the eight fields, entry by entry, with the quantum numbers of every entry. It is the companion of [The Feynman Rules](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html), which states the rule $\Gamma_{a,\imath}=g_{4}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}$ and hands the matrices to this article.

Three questions it answers, and one it does not.

- Where does each entry go? Every one of the $60$ nonzero fermion–connection entries is a coefficient joining one quartet line to one quartet line. There are $30$ on the quartet half and $30$ on the conjugate half, and the article names the four families, prints their matrices, and lists the pairs.
- What does each entry carry? $B-L$ is read off the entry and computed for every family. The fifteen carry $B-L$ and do not carry $T_{3}$, and the article says exactly where that split sits and why the missing half is a wall and not an oversight.
- What does the algebra forbid? No generator moves a fermion along the lepton line into another lepton line, and the six mixed planes are the only entries that change a line at all. Each of the three is a statement with a proof, not a remark.
- It does not derive the fermion Lagrangian. The matrices are the corpus's; the dynamics is the transcription. The dynamics is the spin note's ledger, and this article inherits it without softening it.

## Conventions, and the Order of the Eight

The eight fields, and the one index they carry.

$$
\xi_{\alpha},\qquad \bar\xi_{\alpha},\qquad \alpha\in\{t,r,g,b\}.
$$

There is one index and it is the quartet index, so every matrix below is $4\times4$ and is printed once. The eight are four fields in $\mathbf 4$ and four in $\bar{\mathbf4}$; a $\xi$ and a $\bar\xi$ on the same line are a particle and its antiparticle, not two members of a doublet.

**A generator acts oppositely on the two halves.** On the quartet it is $X$, on the conjugate it is $-X^{T}$, so

$$
X\ \text{on the eight} = \operatorname{diag}\bigl(X,\ -X^{T}\bigr),
\qquad
\operatorname{tr}X=0 .
$$

Each $4\times4$ array appears once on the quartet half and once, transposed and negated, on the conjugate half. A reader who wants the quartet content reads the top-left $4\times4$ block and stops.

**What the algebra carries, and what it does not.** One of the fifteen is the difference of the diagonals,

$$
B-L=\tfrac13 D=\operatorname{diag}\bigl(-1,\tfrac13,\tfrac13,\tfrac13\bigr),
$$

and every $B-L$ statement below is a statement about this one generator. Electric charge is **not** in the algebra: $Q$ would need a half that distinguishes the two members of a cell, and there is no such half among the fifteen. The four cells carry $B-L$ and nothing finer.

| cell | $B-L$ | the field |
| --- | --- | --- |
| $(t,t)$ | $-1$ | the lepton line |
| $(x,x)$ | $+\tfrac13$ | the first spatial line |
| $(y,y)$ | $+\tfrac13$ | the second spatial line |
| $(z,z)$ | $+\tfrac13$ | the third spatial line |

One sum, and it is zero. $B-L$ over one generation: $(-1)+3(\tfrac13)=0$. It holds because $D$ is traceless — the trace of the diagonal is $-3+1+1+1=0$ — and one generation is one full pass over the quartet.

## The Fifteen, in Four Families

The fifteen are four families and the classification is the whole of the matrix content.

| family | count | matrix | what an entry does | boson's $B-L$ |
| --- | --- | --- | --- | --- |
| spatial planes | $6$ | $A_{ab}$, $iS_{ab}$, $a,b\in\{x,y,z\}$ | $a\to b$ inside the triple | $0$ |
| $\mathfrak{su}(3)$ Cartan | $2$ | $d_{2}$, $d_{3}$ | phases inside the triple | $0$ |
| corner | $1$ | $iD$ | phases, $-3i$ on $t$ and $+i$ on each $a$; no entry moves a line | $0$ |
| mixed planes | $6$ | $A_{ta}$, $iS_{ta}$ | $t\leftrightarrow a$ | $\pm\tfrac43$ |

The last column is the charge the *boson* carries and not the charge of a field. An entry that joins $t$ to $a$ moves a state from $B-L=-1$ to $B-L=+\tfrac13$, so the boson that carries the entry must take $-\tfrac43$ with it: $-1=\tfrac13-\tfrac43$, and the vertex conserves $B-L$ exactly.

The families as $4\times4$ blocks. The spatial planes and the $\mathfrak{su}(3)$ Cartan are block-diagonal, with the $3\times3$ spatial block acting and the $t$ entry untouched:

$$
A_{xy}=\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&-1&0&0\\0&0&0&0\end{pmatrix},
\qquad
iS_{xy}=\begin{pmatrix}0&0&0&0\\0&0&i&0\\0&i&0&0\\0&0&0&0\end{pmatrix},
\qquad
d_{2}=\begin{pmatrix}0&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&0\end{pmatrix}.
$$

The corner and the mixed planes are the ones that touch the lepton line.

$$
iD=\begin{pmatrix}-3i&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix},
\qquad
A_{tx}=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
\qquad
iS_{tx}=\begin{pmatrix}0&i&0&0\\i&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}.
$$

The shape of one of them, printed once. $A_{tx}$ has its two entries in the $t$ row and the $x$ column and their negatives in the transpose positions,

$$
A_{tx}=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
$$

and that shape is the whole rule. The array moves $t\leftrightarrow x$ and annihilates every other pair; on the conjugate half the same array enters transposed and negated, so it moves $\bar t\leftrightarrow\bar x$ with the opposite sign.

## The Selection Rule, and the Count $24+6$

Dividing the fifteen by what each does to $e_{t}$ is the one classification that matters for physics.

| class | count | action on $e_{t}$ | consequence |
| --- | --- | --- | --- |
| spatial planes, and the two differences of frame directions that cancel the lepton entry | $8$ | $0$ | no coupling of a adjoint direction to a lepton |
| the corner direction $iD$, the sum of the three frame arrays | $1$ | $-3i\,e_{t}$ | the lepton's $B-L$, and no change of line |
| mixed planes $A_{ta}$, $iS_{ta}$ | $6$ | into the three lines | the leptoquarks, and the only change of line |

The count is exhaustive and each row is a computation. A spatial plane $A_{ab}$ has its two nonzero entries in rows and columns $a,b$, both inside the triple, so its $t$ column is zero. The corner is diagonal, so it cannot move a line, and its $t$ entry is $-3i$. The six mixed planes have their entries in the $t$ row and the $a$ column, so each sends $e_{t}$ to a multiple of $e_{a}$ and nothing else.

The count of entries, family by family.

$$
\underbrace{24}_{\text{twelve planes}\times2}
+\underbrace{6}_{\text{three frame directions}\times2}
=\underbrace{30}_{\text{one half}},
\qquad
30+30=\mathbf{60}.
$$

A printed list that takes $iD$ as a member gives $24+4+4=32$ instead, and its extra $4$ belongs to a sum: $iD$'s four entries sit on the same four diagonal cells that the three frame directions already occupy. The count of vertex positions is therefore a basis statement; the selection rule below is not.

The second $30$ is the conjugate half, where the vertex is $-t_{a}^{T}$ and every entry is reversed with a minus. The two halves have the same count and the opposite sign, which is the statement §*The Conjugate Half, and Where the Minus Actually Sits* makes precise.

What the first row forbids is lepton flavour. No generator has an entry joining the lepton line to itself except the diagonal weight on it, so no connection vertex can turn one lepton into another. That is [the lepton-flavour article](lepton-flavour-in-the-primordial-model.html)'s structural result, and here it is one row of a table.

What the second row forbids is a representative origin for $Q$. The corner gives the same phase $-3i$ to both copies in the lepton cell and the same phase $+i$ to both copies in a spatial cell. A matrix that is proportional to the identity on the quartet cannot separate one line from another, and the statement is exact: the diagonal entries are fixed by the trace alone.

What the third row allows is the whole of the model's new physics. Six entries join the lepton line to a spatial line, each carries $B-L=\mp\tfrac43$, and each conserves $B-L$ at the vertex because the boson carries it away. Six generators, three lines and the two plane types, and that is the leptoquark sector.

## The Charges of Every Entry

The charge an entry transfers is the difference of the diagonals it joins. An entry at row $\imath$, column $\jmath$ sends a fermion on line $\jmath$ to line $\imath$, so the fermion's $B-L$ changes by $\tfrac13(D_{\imath}-D_{\jmath})$ and the boson carries the opposite. Three families, five rows, and two of them are nonzero.

| family | entry | $\Delta(B-L)$ of the fermion | boson's $B-L$ |
| --- | --- | --- | --- |
| spatial plane | $(\imath,\jmath)$ both spatial | $0$ | $0$ |
| $\mathfrak{su}(3)$ Cartan | diagonal | $0$ | $0$ |
| corner | diagonal | $0$ | $0$ |
| mixed plane | $(t,a)$: spatial $\to$ lepton | $\tfrac13(-3-1)=-\tfrac43$ | $+\tfrac43$ |
| mixed plane | $(a,t)$: lepton $\to$ spatial | $\tfrac13(1+3)=+\tfrac43$ | $-\tfrac43$ |

One charge, one column. There is no second column to print, because $Q$ is not in the algebra: the transfer is fixed by the diagonal of $D$ alone, and nothing in the model adds a half to it.

The six mixed planes in the naming of particles.

| entry | line changed | the vertex | boson's $B-L$ |
| --- | --- | --- | --- |
| $A_{tr}$, $iS_{tr}$ | $t\leftrightarrow r$ | lepton $\leftrightarrow$ first spatial line | $\mp\tfrac43$ |
| $A_{tg}$, $iS_{tg}$ | $t\leftrightarrow g$ | lepton $\leftrightarrow$ second spatial line | $\mp\tfrac43$ |
| $A_{tb}$, $iS_{tb}$ | $t\leftrightarrow b$ | lepton $\leftrightarrow$ third spatial line | $\mp\tfrac43$ |

Each of the six is one entry in the quartet and one in the conjugate, so the leptoquark couples to the lepton line and to a spatial line with equal strength. The pairing is fixed and not chosen: a lepton goes to a spatial line and back, never to another lepton line, because no generator has two entries in the lepton row.

## The Conjugate Half, and Where the Minus Actually Sits

The conjugate fields carry the transposed matrix with a minus, and the minus is not a convention.

$$
\Gamma_{a,\imath}\bigl(\bar\xi\bigr)=g_{4}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}^{T},
$$

because $C^{-1}t_{a}C=-t_{a}^{T}$ for the generators of a real form. A vertex read off the quartet half and copied to the conjugate half with the same sign is wrong on every entry, and the error is invisible in a square.

What the minus does to the charges. The transfer is computed the same way with the row and column exchanged, so every entry of the conjugate half carries the opposite $B-L$: $+\tfrac43$ where the quartet half had $-\tfrac43$. That is the statement that the sextet's six fields come in conjugate pairs, three at $+\tfrac43$ and three at $-\tfrac43$.

The equality of the two halves' counts is a check on the transpose. Transposing a matrix moves nonzero entries and does not create or destroy them, so $32=32$ is automatic — and the per-family count is a check that no family is diagonal-heavy: the corner has four entries and transposes to four.

## What the Algebra Forbids

Three prohibitions, and each is one line of matrix arithmetic.

1. No generator is a charge. Every array is traceless, and the only matrices commuting with the whole algebra are the multiples of the identity, so no generator can act as a quantum number: a charge needs a direction the algebra does not contain. The consequence is that no connection vertex converts one line into itself with a weight, and there is no vector boson in the model carrying a $B-L$ of its own beyond the one diagonal already counted.
2. No generator has two entries on the lepton line. The corner has one, the six mixed planes have one each in the $t$ row, and the spatial block has none. So a lepton can be turned into a quark or given a phase, and not into another lepton.
3. No generator carries electric charge beyond $B-L$. A $T_{3}$-like direction would have to commute with the algebra to be a symmetry, and the centre of $\mathfrak{su}(4)$ is trivial, so no such direction exists: the algebra is simple and offers one diagonal charge, $B-L$. That is the wall, and it is a statement about the centre.

## What the Article Does Not Do

No weak matrices, because there are none. Matrices $\tau_{i}$ of any kind would sit beside the fifteen and make vertices of a different Lagrangian. They are not generators of this model, and a table that lists them as connection vertices is a table of another theory.

No derivation of the fermion action and no loop. The matrices are exact; the statement that a fermion propagates with them is imported. No anomalous magnetic moment, no running coupling, no vertex correction: all three need the loop expansion the corpus does not attempt here.

## The Checks

| check | statement | result |
| --- | --- | --- |
| entries per half | $24+6$ | $30$ |
| entries in all | $30+30$ | $60$ |
| quartet entries of the fifteen | $12\cdot2+3\cdot2$ | $30$ |
| nonzero brackets | of the $105$ pairs | $80$ |
| mixed planes | three lines, two plane types | $6$ |
| corner entries | four diagonal cells, a sum of three arrays | $4$ |
| $B-L$ transfer, mixed plane | $-1=\tfrac13-\tfrac43$ | $-1$ |
| $B-L$ per generation | $(-1)+3(\tfrac13)$ | $0$ |
| electric charge | not a generator | absent |
| centre of the algebra | $\mathfrak{su}(4)$ is simple | trivial |
| trace of $D$ | $-3+1+1+1$ | $0$ |
| transposed count | nonzero entries of $t_{a}^{T}$ | $30$ |

## Summary

The fifteen act on the eight as $X$ on the quartet and $-X^{T}$ on the conjugate, and the shadow they cast has $60$ nonzero entries. Three families and a sum, one selection rule: the spatial block does not see the lepton, the corner gives it a phase, and the six mixed planes move it to a spatial line and carry $\mp\tfrac43$ away with them.

The algebra is where the model stops. It is simple, so its centre is trivial, and no direction commuting with it can supply a second charge: the model has $B-L$ and no electric charge, which is the chiral wall stated as a matrix fact.

The conjugate half is the same table with the sign flipped on every entry, and the sextet's three-plus-three is that sign, read at the level of charges.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\xi_{\alpha}$, $\bar\xi_{\alpha}$ | the eight Weyl fields, quartet index $\alpha$ |
| $\alpha$ | the quartet index, $\alpha\in\{t,r,g,b\}$ |
| $X$ on the quartet, $-X^{T}$ on the conjugate | an array's action on the eight |
| $D=\operatorname{diag}(-3,1,1,1)$ | the diagonal, and $B-L=\tfrac13D$ |
| $Q$ | electric charge; not a generator of this model |
| $t_{a}$ | the normalised generator, $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ |
| $\mp\tfrac43$ | the $B-L$ a mixed plane's boson carries |

## Further Reading

- [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The rule this article expands, and the normalisation that precedes it.
- [The Classification of the Fermions](classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html). The sixteen, the $B-L$ column, and the two copies.
- [Charge Quantisation from the Fourth Line](charge-quantisation-from-the-fourth-line-one-trace-one-third.html). Why the corner is $-3$ and the three are $+1$.
- [Lepton Flavour in the Primordial Model](lepton-flavour-in-the-primordial-model.html). The same prohibition, from the flavour side.
- [The Commutation Table of the Fifteen Generators](the-commutation-table-of-the-fifteen-generators-225-entries-105-independent-80-nonzero-and-five-rules.html). The $80$ nonzero brackets this article quotes.
