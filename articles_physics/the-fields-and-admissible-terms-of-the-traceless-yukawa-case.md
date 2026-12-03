# __The Fields and Admissible Terms of the Traceless-Yukawa Case: Fifteen Connections, Eight Weyl Fields and One Yukawa Structure__

----> <a href="../articles_physics_simplified/the-fields-and-admissible-terms-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Deleting row $11$ deletes a term. Does it also narrow the field content, the census, or the list of terms the case admits?

**The answer.**

$$
\boxed{\;\text{no field changes and no rung of the census moves: fifteen connections, eight Weyl fields, one Hermitian scalar, ten written rows, one Yukawa structure.}\;}
$$

**Why the answer is not obvious.** A deletion removes a structure the group admits, and a reader may expect the admitted count to fall with it. It does not, because the census counts the structures the group writes, and the group is unchanged. The deletion acts on the written list, not on the admissible one. This article separates the two lists and states which entries of each the case keeps.

**Position.** The second article of *Biquaternion Universe Particle Primordial Model Traceless-Yukawa*. It cites [the content article](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html) and [the census](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html) for the roster and the ladder, and it adds the placement: which of the parent's rows survive at $y'=0$ and why no new term appears.

## The Roster

The fields are the parent's, unchanged in number, representation and label.

| carrier | representation | field | real components |
| --- | --- | --- | --- |
| spin $1$ | adjoint $\mathbf{15}$ | $A_{a,\imath}$ | $15\times4=60$ |
| spin $\tfrac12$ | $\mathbf4\oplus\bar{\mathbf4}$ | $\xi,\bar\xi$ | $8\times2=16$ |
| spin $0$ | singlet | $\Xi$ Hermitian $4\times4$ | $16$ |

Fifteen connections because $\mathrm{SU}(4)$ has fifteen generators. Eight Weyl fields because the defining multiplet and its conjugate are four complex components each, written as eight Weyl fields of two states. Sixteen scalar components because a Hermitian $4\times4$ matrix has sixteen cells.

**The grammar the category keeps.** The connection is one field with fifteen labels, not fifteen fields. The scalar is one matrix, not sixteen scalars. This matters at the next step: a multiplicity can replace an enumeration of rows only if the object counted is one field. The case does not change the grammar, and it does not need to.

**What a deletion cannot do to the roster.** A row is a term, not a carrier. Deleting a term removes a way of coupling the carriers; it removes no carrier. The scalar still has sixteen real components after row $11$ is gone, and the projector $\Xi_{0}$ still uses all sixteen: it subtracts the trace, which is one of them, from each of the four diagonal entries.

## The Census and the One List That Moves

The parent's ladder is:

$$
\underbrace{19}_{\text{admitted}}\to\underbrace{18}_{\text{total derivative out}}\to\underbrace{17}_{\text{second scalar kinetic out}}\to\underbrace{11}_{\text{six declared zeros out}} .
$$

The nineteen are one curvature, one total derivative, one fermion kinetic, one fermion mass, two scalar kinetic structures, eleven potential monomials and two Yukawa structures. The eleven written are the curvature square, the two kinetic rows, the two scalar quadratics, the four quartics and the two Yukawa rows.

**No rung is indexed by a Yukawa coefficient.** The ladder asks what the group admits and what the declared zeros remove. The Yukawa coefficients $y$ and $y'$ are not declared zeros: they are parameters, and the census writes both structures. The case's deletion is not a rung. It is a reading of the last rung at a value, and the reading gives ten rows where the parent writes eleven.

**The objection, stated in its strongest form.** If the eleven written rows are structures, and the case deletes one, why is the admitted count still nineteen? The answer is that the two lists answer different questions. The admitted count asks what the group can write. The written count asks what the parent's action keeps after its declared zeros. The case keeps ten of the eleven, and it does not retroactively un-admit the eleventh: the structure exists, the group admits it, a model could write it, and this case does not.

**What this buys.** The case can be compared with its siblings row by row without re-deriving the census. The trace-Yukawa case deletes row $10$ and keeps row $11$; the no-Yukawa case deletes both. Each is a choice inside one admitted list, and the admissions are the parent's.

## The Eleven Rows and the One Deleted

| block | rows | coefficient | at $y'=0$ |
| --- | --- | --- | --- |
| gauge kinetic | $1$ | $g_{4}$ | kept |
| fermion kinetic | $2$ | $g_{4}$ | kept |
| scalar kinetic | $3$ | $g_{4}$ | kept |
| scalar mass | $4$, $5$ | $\mu_{\Xi}$, $\mu_{s}$ | kept |
| quartic | $6$–$9$ | $\lambda_{1},\dots,\lambda_{4}$ | kept |
| Yukawa | $10$ | $y$ | kept |
| Yukawa | $11$ | $y'$ | **deleted** |

The row numbers are the census's, so a later article that cites row $10$ finds it where the parent put it. The case does not renumber: deleting a row leaves a gap at $11$, and the gap is the deletion's signature.

**Why the gap is kept.** A renumbered list would hide the deletion and make the case look like a different display. The corpus's convention is that row numbers belong to the census, not to the case, and a case states which rows it keeps. The gap is also the cheapest check on the article: a reader who sees rows $1$ to $10$ with no $11$ knows exactly what happened.

## The Yukawa Block: Two Structures, One Kept

The product of the fermion's representation with its conjugate has two singlets:

$$
\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1 .
$$

The traceless part $\Xi_{0}$ is the $\mathbf{15}$ and the trace is the $\mathbf1$. Each singlet contracts with one fermion bilinear, so the parent writes two structures and two coefficients:

$$
\mathcal L_{Y}=y\,\bar\xi\,\Xi_{0}\,\xi+y'\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi+\text{h.c.}
$$

**The two coefficients are independent.** Nothing in the group relates them. A model that wrote only $y\,\bar\xi\Xi\xi$ would have set $y'=\tfrac14y$, because $\Xi=\Xi_{0}+\tfrac14(\operatorname{tr}\Xi)\mathbb 1$. That relation is a choice, and the corpus prices it as a tie: one row and two parameters. The case does not make that choice. It sets $y'$ to zero, which is a different choice: the trace contraction is absent, not tied.

**The numbers.** Two complex coefficients are four real numbers. The axial rotation of the Dirac pair multiplies both by the same phase and removes one, leaving $\lvert y\rvert$, $\lvert y'\rvert$ and $\arg(y'/y)$. With $y'=0$ one complex coefficient remains, and the same rotation removes its phase, leaving one modulus.

**What the surviving structure can do.** Row $10$ couples a fermion pair to the fifteen traceless components of $\Xi$. It cannot couple the pair to the trace, because the projector removes the trace identically. That is the whole content of the case at the level of terms: one coupling, fifteen scalar directions, and one direction that the coupling does not see.

**The normalization, stated once.** The census writes row $11$ as $y'(\operatorname{tr}\Xi)\bar\xi\xi$, with no factor. With this normalization the trace mass at $\Xi=t\mathbb 1+vD$ is $4y't$, because $\operatorname{tr}\Xi=4t$. The Yukawa block article writes the same structure as $y'\,\tfrac14(\operatorname{tr}\Xi)\bar\xi\xi$, which carries the trace mass $y't$; its coefficient is four times the census's. At $y'=0$ the two normalizations agree, and the case never has to choose between them.

## What the Deletion Cannot Do

**No one-generation case.** The quartet index is the gauge index. A single line of $\mathbf4$ is not an $\mathrm{SU}(4)$ representation, and a subset of $\mathbf4\oplus\bar{\mathbf4}$ breaks the pairing that cancels the cubic anomaly. A deletion of a Yukawa row cannot produce a subset of a representation, so there is no case with one generation and no case with electrons only.

**No change in the generation count.** Above $M_{\mathrm{VR}}$ the matter carries one index, the gauge index, and no generation index. The dimension of a generation space is fixed by nothing in the algebra, so no coefficient chooses how many copies exist. The case inherits the parent's single index.

**No new forbidden term.** A deletion removes a structure. It does not add one, and it does not change the warrant of any declared zero. The six zeros are the parent's and stay the parent's.

**No change in the pairing.** The eight Weyl fields are four in the $\mathbf4$ and four in the $\bar{\mathbf4}$, which pair into four Dirac fields. The pairing is what makes the content vector-like and cancels the anomaly. The case deletes a Yukawa row and leaves the pairing alone.

## The Six Declared Zeros and the Angle

The census's six zeros are the structures the group admits and the parent declines. None of them is touched by the case.

| zero | count | warrant |
| --- | --- | --- |
| linear term | $1$ | the vacuum sits at $\Xi=0$ |
| cubics | $3$ | evenness $\Xi\to-\Xi$ |
| fifth quartic | $1$ | the same evenness |
| bare fermion mass | $1$ | allowed, declined: the scalar is the only source |

**The seventh absence.** A vector mass $\sum_{a,\imath}A_{a,\imath}A_{a,\imath}$ was never a row. It fails the fourth condition of the census because it is not a local-gauge singlet, and it is not one of the six declared zeros because it was never admitted. The angle $\theta_{4}$ is a different kind of absence: it multiplies a total derivative and multiplies no row at all, so it is not a zero and not a row.

**The counting rule.** The six zeros take the seventeen canonical structures to eleven written. The case takes the eleven to ten. The two subtractions are of different kinds: the first removes structures the parent declines for symmetry reasons, the second removes a structure the case declines for a coefficient reason. They are never added into one number, and the case does not say "six plus one".

## The Admissible Terms at $y'=0$

The ten rows the case keeps, with their coefficients:

| row | term | coefficient |
| --- | --- | --- |
| $1$ | $-\tfrac14\sum F_{a,\imath\jmath}F_{a,\imath\jmath}$ | $1$ |
| $2$ | $\sum_{f}\bar\xi_{f}\bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\bigr)\xi_{f}$ | $1$ |
| $3$ | $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ | $1$ |
| $4$ | $\mu_{\Xi}\operatorname{tr}\Xi^{2}$ | $\mu_{\Xi}$ |
| $5$ | $\mu_{s}(\operatorname{tr}\Xi)^{2}$ | $\mu_{s}$ |
| $6$ | $\lambda_{1}\operatorname{tr}\Xi^{4}$ | $\lambda_{1}$ |
| $7$ | $\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}$ | $\lambda_{2}$ |
| $8$ | $\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ | $\lambda_{3}$ |
| $9$ | $\lambda_{4}(\operatorname{tr}\Xi)^{4}$ | $\lambda_{4}$ |
| $10$ | $y\,\bar\xi\Xi_{0}\xi+\text{h.c.}$ | $y$ |

The gauge-fixing row and the ghost pair stand outside the ten, as they stand outside the parent's eleven. They carry $\zeta$ and no physical coefficient.

**One structure, one coefficient, one modulus.** The Yukawa block of the case is a single complex coefficient. After the axial rotation it carries one real number. The block is still a block, and the phase count still has a Yukawa entry: $8=1+2+4+1$.

## Checks

1. The roster is unchanged: fifteen connections, eight Weyl fields, sixteen scalar components.
2. The census ladder is unchanged: $19\to18\to17\to11$; no rung is indexed by $y$ or $y'$.
3. The case writes ten rows; row $11$ is deleted and its number is not reused.
4. Rows $1$ to $9$ and row $10$ are kept with their parent coefficients.
5. The Yukawa block goes from two structures to one; the complex coefficient count goes from two to one, and the real count from three to one.
6. $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$; row $10$ is the $\mathbf{15}$ contraction and row $11$ the $\mathbf1$ contraction.
7. The six declared zeros are unchanged, and the vector mass is still excluded by the fourth condition rather than by the value.
8. $\theta_{4}$ still multiplies no row.
9. The quartet index is the gauge index, so no one-generation or electron-only case exists.
10. The eight Weyl fields still pair into four Dirac fields, so the anomaly cancellation is untouched.

## Summary

The traceless-Yukawa case changes no field and no rung of the census. It keeps fifteen connections, eight Weyl fields and one Hermitian scalar, and it writes ten of the parent's eleven rows, with a gap at row $11$. The Yukawa block goes from two singlet contractions to one: the $\mathbf{15}$ contraction survives and the $\mathbf1$ contraction is deleted, leaving one complex coefficient and one modulus. The census ladder, the six declared zeros, the excluded vector mass and the angle $\theta_{4}$ are all the parent's. A deletion of a row is not a deletion of a field, and it is not a narrower admission.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A_{a,\imath}$ | the fifteen connections in the adjoint |
| $\xi,\bar\xi$ | the eight Weyl fields in $\mathbf4\oplus\bar{\mathbf4}$ |
| $\Xi$, $\Xi_{0}$ | the Hermitian scalar and its traceless part |
| $\mathbf{15}$, $\mathbf1$ | the adjoint and the singlet in $\bar{\mathbf4}\otimes\mathbf4$ |
| $y$, $y'$ | the coefficients of rows $10$ and $11$; the case sets $y'=0$ |
| $\mu_{\Xi},\mu_{s}$ | the two scalar mass parameters |
| $\lambda_{1},\dots,\lambda_{4}$ | the four quartic couplings |
| $\zeta$ | the gauge-fixing parameter, outside the ten |
| $\theta_{4}$ | the vacuum angle, multiplying no row |

## Further Reading

- [The Content Above $M_{\mathrm{VR}}$](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The roster as the parent states it.
- [The Census Above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html). The ladder and the six zeros.
- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The eleven rows.
- [The Yukawa Block Above $M_{\mathrm{VR}}$](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html). The two structures and the tie.
- [The Density and the Action of the Traceless-Yukawa Case](the-density-and-the-action-of-the-traceless-yukawa-case.html). The ten rows written as one action.
- [Biquaternion Universe Particle Primordial Model Traceless-Yukawa](../physics.html). The category.
