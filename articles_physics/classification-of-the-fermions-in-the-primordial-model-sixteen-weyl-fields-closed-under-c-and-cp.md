# __Classification of the Fermions in the Primordial Model: Eight Weyl Fields, Four Dirac Fermions, Closed Under $C$ and $CP$__

----> <a href="../articles_physics_simplified/classification-of-the-fermions-in-the-primordial-model-sixteen-weyl-fields-closed-under-c-and-cp_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The bosons fill the cells of the grid. Do the fermions fill them too, how many are there, and what happens to a fermion under charge conjugation?

**The answer.**

$$
\underbrace{\mathbf4}_{\text{quartet}}+\underbrace{\bar{\mathbf4}}_{\text{antiquartet}}=8\ \text{Weyl fields}=4\ \text{Dirac fermions},
\qquad
C:\ \mathbf4\longmapsto\bar{\mathbf4},
$$

eight fields, sixteen states, closed under $C$ and, since $P$ maps the list to itself, under $CP$. There is one index, the quartet index, and one local group; the eight are its fermion content.

Why the count adds two fours and does not multiply squares. A fermion is one vector in one representation, so the count is $4$ on one side and $\bar4$ on the other, and the pair is one Dirac field. The arithmetic is $4+4=8$ fields and $8/2=4$ particles.

**What this article is.** The fermion side of the classification and its conjugation: the count, the $B-L$ assignment read off the grid, the anomaly cancellation as a count, and the conjugation as a permutation of the field set.

What this article is not. It is not a flavour article and it says nothing about why there are three generations. Nor does it assign electric charge: $Q$ is not a generator of $\mathfrak{su}(4)$, and §*The Charge the Model Does Not Carry* says so explicitly.

## The Count Is a Sum of Two Fours, Not a Sum of Squares

The fermions are a pair of conjugate multiplets, and the pair is one Dirac field.

$$
\underbrace{4}_{\mathbf4}+\underbrace{4}_{\bar{\mathbf4}}=8\ \text{Weyl fields},
\qquad
8\ \text{fields}\ \longmapsto\ 4\ \text{Dirac fermions}.
$$

The sum of squares is the wrong operation and it is worth naming why. $4^{2}+4^{2}=32$ counts the components of a tensor product of the two spaces, which is the count of a boson's adjoint content. A fermion is not a bilinear of the frame; it is a vector in one representation, and the representation is fixed once the quartet index is fixed. The sum is the count of vectors; the sum of squares is the count of operators.

## The Fermions, on the Same Grid

Four per chirality, and they sit on the quartet's four labels. A $\xi_\alpha$ and a $\bar\xi_\alpha$ on the same label are a particle and its antiparticle — together, one Dirac fermion.

The quartet $\mathbf4$: the four labels.

| field | cell | $B-L$ | $Q$ in this model |
|---|---|---|---|
| lepton | $t$ | $-1$ | not a generator |
| quark $r$ | $r$ | $+\tfrac13$ | not a generator |
| quark $g$ | $g$ | $+\tfrac13$ | not a generator |
| quark $b$ | $b$ | $+\tfrac13$ | not a generator |

The antiquartet $\bar{\mathbf4}$: the same, with every $B-L$ reversed.

| field | cell | $B-L$ | $Q$ in this model |
|---|---|---|---|
| antilepton | $t$ | $+1$ | not a generator |
| antiquark $r$ | $r$ | $-\tfrac13$ | not a generator |
| antiquark $g$ | $g$ | $-\tfrac13$ | not a generator |
| antiquark $b$ | $b$ | $-\tfrac13$ | not a generator |

Three remarks about the pairing.

- The four labels are the whole index. There is no second label the group does not see, so nothing in the algebra can split a cell; the cell carries one $B-L$ and one field per chirality.
- A massive fermion needs both halves. $\mathbf4$ and $\bar{\mathbf4}$ are one Dirac field read twice; the lepton is the pair, not either row alone. So a count of fields is eight and a count of particles is four.
- Three generations multiply the table by three: twenty-four Weyl fields and twelve Dirac fermions. The number of generations is not fixed by the grid.

## The Charge the Model Does Not Carry

One statement, made once, because the model's tables cannot carry it.

The model fixes $B-L$ and it does not fix $Q$. $B-L$ is a generator of the algebra, so every entry of the quartet has a definite value of it. $Q$ is not a generator of $\mathrm{SU}(4)$: the algebra is simple, so the only matrices commuting with it are the multiples of the identity, and no combination of the fifteen is the electric charge of a fermion.

**Why the distinction is worth a section.** A table of $Q$ values in an $\mathrm{SU}(4)$-only article would be a table of charges that this model does not carry. The honest column is the one above, and its fourth entry reads "not a generator". The familiar charges come back only when a second factor is added; that is another article's subject, and it is not used in this article's tables.

## The Conjugate Grid

### The Operation

Charge conjugation reverses the quartet.

$$
C:\ \mathbf4\longmapsto\bar{\mathbf4},\qquad
C^{2}=\mathbb 1 .
$$

On the algebra it sends a generator to the corresponding generator of the conjugate group, which is the same fifteen read oppositely, and the boson articles already use it: the antiparticle of a boson is the same array with the opposite $i$. For the fermions the statement is shorter: $C$ acts on the representation label and it is a permutation of the eight fields, because for every $\mathbf4$ the list contains a $\bar{\mathbf4}$.

A chiral content would fail here, and the contrast is the point. Content of the form $\mathbf4\oplus\bar{\mathbf4}$ is vector-like: it is closed under $C$ and under $CP$, and the reason is a count, four against four.

### The Antiparticle $B-L$

Reversal of the quartet reverses the eigenvalue.

$$
B-L\bigl(\bar{\mathbf4}\bigr)=-\bigl(B-L\bigr)(\mathbf4):\qquad
(-1,\,\tfrac13,\,\tfrac13,\,\tfrac13)\longmapsto(+1,\,-\tfrac13,\,-\tfrac13,\,-\tfrac13).
$$

The trace of the conjugate is minus the trace of the original, and both vanish: $(-1+\tfrac13+\tfrac13+\tfrac13)=0$ and its negative. So conjugation preserves the tracelessness of the algebra and reverses the charge of every state — which is what "antiparticle" means, stated as a statement about a diagonal.

### The Count

Eight fields, sixteen states, and no missing multiplet.

| what | count | why |
|---|---|---|
| Weyl fields per generation | $8$ | $4+\bar4$ |
| Dirac fermions per generation | $4$ | one per label |
| states per generation | $16$ | each Weyl field has two helicities |
| fields with $B-L=-1$ | $1$ | the lepton |
| fields with $B-L=+1$ | $1$ | its conjugate |
| fields with $B-L=+\tfrac13$ | $3$ | the three quarks |
| fields with $B-L=-\tfrac13$ | $3$ | their conjugates |
| the sum of $B-L$ over the eight | $(-1)+(+1)+3(\tfrac13)+3(-\tfrac13)$ | $0$ |

The last row is the anomaly check in one line, and it is a count. The $\mathrm{SU}(4)^{3}$ anomaly coefficient is $+1$ on $\mathbf4$ and $-1$ on $\bar{\mathbf4}$, so

$$
(+1)+(-1)=0 .
$$

Vector-like content cancels by counting and needs no repair term. That is the structural gain of the SU(4)-only frame: the cancellation is visible in the field list and does not rest on a coincidence between different multiplets.

### What Charge Conjugation Does Not Do

It does not add a field. The eight are closed, so $C$ permutes them; there is no second octet and no missing partner.

It does not reverse the triplet label. The quartet and the antiquartet both carry the three cell labels, with opposite $B-L$. The representation of $\bar u$ is $\bar{\mathbf3}$, and its *label* is still one of the three. A reader who expects $C$ to exchange $r$ with $\bar r$ has conflated the label with the representation.

It does not give the mass. $C$ is a symmetry of the content and not a mass term: a mass needs a scalar that converts $\mathbf4$ into $\bar{\mathbf4}$, which exists — the scalar $Ξ$ — and whose value is what the Yukawa sector reads. The Yukawa sector is [The Yukawa Sector](the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html), and it is downstream of this count.

## The Checks

| claim | check | result |
|---|---|---|
| the content | $4+\bar4$ | $8$ |
| Dirac fermions | $8/2$ | $4$ |
| states | $2\times8$ | $16$ |
| the sum of $B-L$ | $(-1)+(1)+3(\tfrac13)+3(-\tfrac13)$ | $0$ |
| the $\mathrm{SU}(4)^{3}$ anomaly | $(+1)+(-1)$ | $0$ |
| $C$ as a permutation | every $\mathbf4$ has a $\bar{\mathbf4}$ | $4$ of $4$ |
| $C^{2}$ | two reversals | $\mathbb 1$ |
| the conjugate trace | $-(-3+1+1+1)$ | $0$ |
| $CP$ | $C$ closed, $P$ a space operation | closed |
| the sum of squares, as a control | $4^{2}+4^{2}$ | $32$, wrong operation |
| $Q$ from the algebra alone | any combination of the fifteen | impossible: centre is trivial |

## Distinctions That Are Easy to Lose

A label is not a representation. The three cell labels are the same on both sides of the conjugate pair; the representation is $\mathbf3$ on one side and $\bar{\mathbf3}$ on the other.

$B-L$ is not $Q$. The model fixes the first, and the second is not in the algebra.

Closed under $C$ is not the same as closed under $CP$. This model has both, because the content is vector-like; a chiral content would have only the second.

## Summary

Eight Weyl fields per generation, as a quartet and an antiquartet, four Dirac fermions. The sum of $B-L$ vanishes and the $\mathrm{SU}(4)^{3}$ anomaly cancels by counting: $(+1)+(-1)=0$.

Charge conjugation is a permutation of the eight, not an enlargement of them, and $C^{2}=\mathbb 1$. The content is vector-like, so the model is closed under $C$ and under $CP$ — a chiral content would be closed under $CP$ only.

The model fixes $B-L$ and does not carry $Q$ at all. Printing a charge table here would be printing numbers this model does not contain.

Three generations multiply the table by three, and the grid does not fix the number.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbf4$, $\bar{\mathbf4}$ | the quartet and its conjugate |
| $\alpha\in\{t,r,g,b\}$ | the quartet index |
| $B-L$ | $\tfrac13\operatorname{diag}(-3,1,1,1)$ on $\mathbf4$, negated on $\bar{\mathbf4}$ |
| $C$ | charge conjugation, $\mathbf4\mapsto\bar{\mathbf4}$ |
| $Q$ | electric charge, not a generator of this model |

## Further Reading

- [Classification of the Bosons](classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy.html). The cell picture the fermion labels use.
- [The Primordial Model](the-primordial-model-four-lines-fifteen-generators-one-declaration.html). The declaration, the group, and the fermion content stated as a principle.
- [The Yukawa Sector](the-yukawa-sector-of-the-primordial-model-one-matrix-and-its-diagonalisation.html). The masses of these states.
- [Rank Five From Three](rank-five-from-three-the-weak-factors-as-a-condensate-index.html). Where $T_3$ comes from.
- [Charge Quantisation from the Fourth Line](charge-quantisation-from-the-fourth-line-one-trace-one-third.html). Why the lepton line is minus the trace over the triplet index.
