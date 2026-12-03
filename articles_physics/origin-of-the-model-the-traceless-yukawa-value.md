# __Origin of the Model: The Traceless-Yukawa Value__

----> <a href="../articles_physics_simplified/origin-of-the-model-the-traceless-yukawa-value_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) writes eleven rows. Rows $10$ and $11$ are the two Yukawa structures, and each carries one coefficient. What is the model that remains when the trace-Yukawa coefficient $y'$ is set to zero and the traceless one is kept?

**The answer.**

$$
\boxed{\;\text{the same eleven rows with row }11\text{ deleted: }10\text{ rows},\ 7\text{ types},\ 8\text{ constants},\ 4\text{ blocks},\ \text{and a traceless mass matrix whose ratio is }-3.\;}
$$

**Two statements, and the article keeps them apart.** The first: the move is a **deletion of a row**, not a value inside a row. The coefficient $y'$ owns row $11$ whole, so setting it to zero removes exactly one row and touches no other. This is the opposite of the force-free case, where $g_{4}$ multiplies a piece inside rows $1$, $2$ and $3$ and owns none of them. The second: because the surviving row carries the projector $\Xi_{0}$ and not the matrix $\Xi$, the fermion mass matrix is traceless, and its ratio does not move with the trace. The first statement is a count. The second is a number.

**The scope.** Above $M_{\mathrm{VR}}$ only: the group is $\mathrm{SU}(4)$, the vacuum is $\Xi=0$, and no gauge direction carries a mass. The direction $D$ used below is a reference direction in the scalar's field space. It is not a vacuum expectation value, and no mass is computed in the phase.

**Position.** The first article of *Biquaternion Universe Particle Primordial Model Traceless-Yukawa*. It cites the parent's premise ([The Primordial Model at Universe Creation](the-primordial-model-at-universe-creation-su4-as-a-minimal-biquaternion-compatible-symmetry.html)) and the parent's expression ([The Complete Lagrangian Density](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html)), and it adds one thing: the reading of that expression at $y'=0$, with the counts that follow and the one number that follows them.

## The Display and the Row That Carries $y'$

The density above $M_{\mathrm{VR}}$ has eleven written rows in five blocks, plus a gauge-fixing row and its ghost pair outside the eleven. The constants sit where the blocks are:

| block | rows | constants | at $y'=0$ |
| --- | --- | --- | --- |
| gauge kinetic | $1$ | $g_{4}$ | unchanged |
| fermion kinetic | $2$ | $g_{4}$ | unchanged |
| scalar kinetic and potential | $3$–$9$ | $g_{4}$, $\mu_{\Xi}$, $\mu_{s}$, $\lambda_{1},\dots,\lambda_{4}$ | unchanged |
| Yukawa | $10$, $11$ | $y$, $y'$ | row $11$ deleted, $y$ kept |
| topological | no row | $\theta_{4}$ | unchanged |

The two Yukawa rows are the two singlets of $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$:

$$
\mathcal L_{10}=y\,\bar\xi\,\Xi_{0}\,\xi+\text{h.c.},
\qquad
\mathcal L_{11}=y'\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi+\text{h.c.}
$$

Row $10$ contracts the traceless part, which is the $\mathbf{15}$. Row $11$ contracts the trace, which is the singlet. One coefficient per singlet, and no index on either: the matter is one quartet and its conjugate, so there is nothing for an index to run over.

**Why this row and not a piece of it.** Every other constant of the parent is either a row's coefficient or a coefficient inside a row that no other constant shares. The coupling $g_{4}$ is the exception: it sits inside rows $1$, $2$ and $3$ and is no row's coefficient, which is why the force-free case could empty interiors without moving the row list. The Yukawa coefficients are the ordinary kind. $y$ is row $10$'s coefficient and $y'$ is row $11$'s. Setting $y'$ to zero therefore does not empty an interior. It removes the row.

## A Deletion, Not a Value

The case tree states the lemma this article uses: zeroing an owned coefficient deletes exactly the rows it owns. The lemma is the row surgery's, stated and audited in [The Case as a Named Deletion](the-case-as-a-named-deletion-the-row-numbered-display-and-the-six-step-audit.html); the primordial tree applies it to this display. Row $11$ is owned by $y'$ and by nothing else, so the deletion is one row and no remainder.

**The move is exact.** A truncation deletes rows and owes an error bar, because it discards terms that the full theory would have supplied. This deletion discards nothing that the case claims: the case *is* the model without the trace structure. The remainder is zero, and the case owes no error bar.

**The objection, and the answer.** A reader may object that setting a coefficient to zero is a limit, and that a limit keeps a leading term. The answer is that a limit approaches a value along a trajectory and keeps a term proportional to the distance travelled. Here the term is absent identically. No observable is held fixed while $y'$ moves, because above $M_{\mathrm{VR}}$ no mass is built from a Yukawa coefficient: the fermions are massless at $\Xi=0$ for every value of $y$ and $y'$. There is no trajectory and no leading term. There is a point.

**The field list does not move.** Fifteen connections in the adjoint, eight Weyl fields in $\mathbf4\oplus\bar{\mathbf4}$, one Hermitian $4\times4$ scalar. A deletion of a row is not a deletion of a field: the scalar still has sixteen real components, and the projector $\Xi_{0}$ still uses all of them.

## The Four Counts

| count | parent, $y'\neq0$ | the case, $y'=0$ | why |
| --- | --- | --- | --- |
| written rows | $11$ | $10$ | row $11$ is deleted |
| interaction types | $7$ | $7$ | rows $10$ and $11$ share one type |
| constants of the phase | $10=1+2+4+3$ | $8=1+2+4+1$ | the two trace-Yukawa numbers leave |
| constant blocks | $4$ | $4$ | the Yukawa block keeps one coefficient |
| model ledger | $15=10+5$ | $9=8+1$ | see below |

**The types do not move, and that is not an accident.** Rows $10$ and $11$ have the same external fields: one fermion pair and one scalar. They are two rows and one vertex type, which is why eleven rows give seven types and not eleven. Deleting one of the two rows therefore leaves the type intact: the surviving row $10$ still carries the $\bar\xi\xi\Xi$ vertex. A count that expected the types to fall from seven to six would have mistaken a row for a type.

**The phase constants fall by two.** The parent's Yukawa block has two complex coefficients, $y$ and $y'$, which are four real numbers. The axial rotation of the Dirac pair removes one phase, leaving three: $\lvert y\rvert$, $\lvert y'\rvert$ and $\arg(y'/y)$. With $y'=0$ the surviving coefficient is one complex number, and the axial rotation removes its phase, leaving one modulus $\lvert y\rvert$. The block goes from three numbers to one, so the phase count goes from $10=1+2+4+3$ to $8=1+2+4+1$.

**The blocks do not move.** The four blocks are the gauge block, the scalar-mass block, the quartic block and the Yukawa block. The Yukawa block loses a row and a number, not its existence: row $10$ is still a Yukawa block with one coefficient.

**The model ledger falls by six, and it is a separate line.** The parent's fifteen is ten in the phase plus five that the doubling below $M_{\mathrm{VR}}$ writes. The five are the Yukawa pair's broken-phase excess: two extra singular values over the two phase moduli, plus the $4-1=3$ numbers of the relative unitary over the relative phase, $2+3=5$. Deleting row $11$ removes the deleted structure's two phase numbers and four of the five doubling numbers: the deleted matrix's second singular value and the three relative-unitary numbers. That is $2+4=6$, so $15-6=9=8+1$. The phase count is $8$. The ledger is $9$. The third count, the pair's broken-phase count $16-8=8$, is an entry count and is neither of the other two. The three are never printed as one subtraction.

**A warning about the phrase "constants".** The phase's count and the model's ledger count different objects. The first counts parameters of the action above $M_{\mathrm{VR}}$. The second counts the parameters the model has once the doubling is written. A sentence that says "the constants fall from ten to nine" and a sentence that says "the constants fall from fifteen to nine" are both wrong, and the article never writes either.

## The Number

The parent states its ratio on a reference direction in field space:

$$
\Xi=t\,\mathbb 1+vD,
\qquad
D=\operatorname{diag}(-3,1,1,1),
\qquad
\operatorname{tr}D=0 .
$$

The coordinates $t$ and $v$ are not a vacuum expectation value. Above $M_{\mathrm{VR}}$ the vacuum is $\Xi=0$, and nothing here takes it. On this direction the traceless part is

$$
\Xi_{0}=\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1
=\bigl(t\mathbb 1+vD\bigr)-t\,\mathbb 1=vD,
$$

because $\operatorname{tr}\Xi=4t$ and $\operatorname{tr}\mathbb 1=4$. The field-dependent mass matrix of row $10$ is therefore

$$
\mathbb M(\Xi)=y\,\Xi_{0}=y\,vD,
\qquad
\operatorname{eig}\mathbb M=\bigl(-3yv,\;+yv,\;+yv,\;+yv\bigr).
$$

**Two numbers, one matrix.** The signed eigenvalues give the signed ratio $(-3yv)/(+yv)=-3$. The physical masses are the absolute values, $3\lvert y\rvert v$ and $\lvert y\rvert v$, whose ratio is $3$. The sign of the lepton entry is a phase of the Dirac pair and is removable by a chiral rotation, so the physical statement is the magnitude: the lepton line is three times the quark lines, with the opposite sign of mass eigenvalue.

**Why the ratio does not move.** It is independent of $t$ because $\Xi_{0}$ is a projector onto the traceless part: the trace coordinate cancels identically. It is independent of $y$ because $y$ multiplies all four lines: a common factor cancels in a ratio. It does not need a value for $y$ to be stated, and it does not need a value for $t$.

**Why the matrix is traceless.** $\operatorname{tr}\mathbb M=y\operatorname{tr}\Xi_{0}=0$. The four eigenvalues sum to zero, which is the matrix statement of the same fact: one line carries $-3yv$ and three carry $+yv$.

**The strongest objection.** A reader may say that a ratio of field-dependent eigenvalues is not a prediction. That is correct, and the article does not claim otherwise. The prediction is conditional on the direction: *if* the scalar sits on $D$, the ratio is $-3$. The potential's job is to say whether it sits there, and [the trace-direction article](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html) shows that it does not: the vacuum lies off the traceless line. The number is the operator's statement on the line, and its falsification is a separate statement about where the minimum sits.

## The Fork

Row $10$ is printed with the projector. The corpus's Yukawa block article computes masses from the matrix. The two operators are related exactly:

$$
y\,\bar\xi\,\Xi_{0}\,\xi
=y\,\bar\xi\,\Xi\,\xi-\frac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi .
$$

The identity follows from $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ and is not an approximation. It says that the printed row $10$ is the matrix operator minus a quarter of its trace. The two readings of the $y'=0$ case are then:

- **Row $10$ as printed.** $\mathbb M=y\Xi_{0}=yvD$: signed ratio $-3$, magnitude $3$, at every trace.
- **The matrix operator.** $m_{\ell}=y(t-3v)$ and $m_{q}=y(t+v)$, so the signed ratio is $\kappa=(t-3v)/(t+v)=(\tau-3)/(\tau+1)$ with $\tau=t/v$, and it moves with the trace.

The fork is inside that article as much as between the two: its display writes $\Xi_{0}$, and its mass formulas use $\Xi$. The two coincide at $\tau=0$, where $\Xi_{0}=\Xi=vD$. They differ at every other trace. They cannot both be right for the same $y'=0$ case, and the corpus contains both: the census prints $\Xi_{0}$, and the Yukawa block article's mass formulas use $\Xi$.

**The measurement that decides.** The corpus quotes $m_{e}/m_{d}=0.109$. The printed projector gives magnitude $3$, a factor $27$ away. The matrix operator gives $\lvert\kappa\rvert$, which equals $3$ at $\tau=0$ and at $\tau=-3$ and can be tuned elsewhere. So the measurement excludes the printed projector's exact ratio of $3$ by a factor $27$, and it does not rescue the matrix operator either, because the potential's vacuum sits at $\tau<0$ with $\lvert\kappa\rvert\ge2.1$. The fork and the falsification are two statements. This article states both and patches neither.

**A second, smaller difference.** The census writes row $11$ as $y'(\operatorname{tr}\Xi)\bar\xi\xi$; the Yukawa block article writes $y'\,\tfrac14(\operatorname{tr}\Xi)\bar\xi\xi$. The two differ by a rescaling of the coefficient, $y'_{\mathrm{article}}=4y'_{\mathrm{census}}$. With the census normalization the masses are $m_{\ell}=-3yv+4y't$ and $m_{q}=+yv+4y't$, and the tie that reproduces $y\bar\xi\Xi\xi$ is $y'=\tfrac14y$. At $y'=0$ the factor is immaterial. This is why the fork is in row $10$ and not in $y'$.

## The Algebra That Does Not Move

The deletion is in the matter sector, and the gauge sector is untouched.

**The group.** $\mathrm{SU}(4)$, simple, fifteen generators, one coupling $g_{4}\neq0$. The curvature keeps its commutator, the covariant derivative keeps its connection, and the eighty non-commuting pairs of the fifteen generators are all present.

**The interaction types.** Five of the seven types carry a connection: $AAA$, $AAAA$, $\bar\xi A\xi$, $A\Xi\Xi$ and $AA\Xi\Xi$. All five survive, because none of them is fed by a Yukawa coefficient. The quartic survives for the same reason. The Yukawa type survives through row $10$.

**The auxiliary sector.** The gauge fixing with $\zeta$ and the ghost pair remain, because fifteen connections still need a gauge slice and the Faddeev–Popov determinant still depends on the connection. The angle $\theta_{4}$ multiplies a total derivative and no row.

**The anomaly.** The fermion content is unchanged: eight Weyl fields in $\mathbf4\oplus\bar{\mathbf4}$, which is vector-like and cancels the cubic anomaly. Deleting a Yukawa row changes no representation and no anomaly coefficient.

**What this rules out.** The case is not a de-gauging, not a free layer, and not the force-free case. A reader who expects the abelian degeneration of the coupling branch will not find it here. The only structure that changed is one singlet contraction of the scalar.

## What the Category Is Not

**Not the tie.** The tie is $y'=\tfrac14y$, the one-matrix writing $y\,\bar\xi\Xi\xi$. It keeps the trace through the coefficient relation, and at $\Xi=t\mathbb 1+vD$ it gives $m_{\ell}=y(t-3v)$ and $m_{q}=y(t+v)$. The case sets $y'=0$ and keeps the projector. The two agree at $\tau=0$ and nowhere else.

**Not the trace-Yukawa case.** That case is $y=0$: it keeps row $11$ and deletes row $10$. Its mass matrix is $y'(\operatorname{tr}\Xi)$ times the identity in the quartet index, so all four lines are degenerate and there is no ratio. The two cases are the two ways to keep one singlet.

**Not the no-Yukawa case.** That case sets $y=y'=0$, deletes both rows, and has no Yukawa block. This case keeps row $10$.

**Not the force-free case.** That case sets $g_{4}=0$, deletes no row, and empties the interiors of rows $1$, $2$ and $3$. This case keeps $g_{4}$ and deletes row $11$. The two compose: $g_{4}=0$ with $y'=0$ is the force-free traceless-Yukawa corner.

**Not a limit, and not a truncation.** A limit keeps a leading term; a truncation deletes terms and owes an error bar. This deletion is exact and owes none.

**Not a below-$M_{\mathrm{VR}}$ statement.** The phase does not take the vacuum. The factor $27$, the measured $m_{e}/m_{d}$ and the trace-direction correction are below-$M_{\mathrm{VR}}$ comparisons, cited as neighbours and not used to derive the phase's number.

## Position Among the Cases

The Yukawa branch of the case tree has three leaves, and this category is the middle one:

| case | rows | types | phase constants | blocks | what it deletes |
| --- | --- | --- | --- | --- | --- |
| the no-Yukawa case | $9$ | $6$ | $7$ | $3$ | rows $10$ and $11$ |
| the traceless-Yukawa case | $10$ | $7$ | $8$ | $4$ | row $11$ |
| the trace-Yukawa case | $10$ | $7$ | $8$ | $4$ | row $10$ |

The order is the order of the two singlets. The traceless case keeps the $\mathbf{15}$ contraction; the trace case keeps the $\mathbf{1}$ contraction; the no-Yukawa case keeps neither. The tie is not a leaf. It is a coefficient relation inside the parent, and it is the object of the Yukawa block article's mass formulas.

The composition with the coupling branch gives one more corner: $g_{4}=0$ and $y'=0$, ten rows, two interaction types, seven phase constants. It is the force-free traceless-Yukawa corner, and it is the only corner of this category that loses the gauge sector.

## Checks

1. $y'$ is the coefficient of row $11$ and of no other row, so the deletion removes one row and nothing else.
2. The row count is $11\to10$; row $10$ is kept.
3. The interaction types stay at $7$, because rows $10$ and $11$ share the $\bar\xi\xi\Xi$ type.
4. The phase constants are $10=1+2+4+3\to8=1+2+4+1$; the Yukawa block goes from three numbers to one.
5. The model ledger is $15=10+5\to9=8+1$; the six removed are $2$ phase numbers and $4$ doubling numbers, $2+4=6$.
6. The block count stays at $4$, and the Yukawa block keeps one coefficient.
7. $\Xi_{0}=vD$ for $\Xi=t\mathbb 1+vD$, because $\operatorname{tr}\Xi=4t$ and $\operatorname{tr}\mathbb 1=4$.
8. The eigenvalues of $\mathbb M=yvD$ are $-3yv$ and $+yv$ three times; they sum to zero; the signed ratio is $-3$ and the magnitude ratio is $3$.
9. The ratio is independent of $t$ and of $y$, and no mass is computed in the phase.
10. The eighty brackets, the five gauge interaction types, the ghosts and the anomaly are unchanged.

## Summary

The traceless-Yukawa case is the primordial display read at $y'=0$. The coefficient owns row $11$ whole, so the move is a deletion of one row and not a value inside a row: ten rows, seven types, eight phase constants, four blocks, and a model ledger of $9=8+1$ stated on its own line. The gauge sector is untouched, so the case is neither force-free nor free. The surviving Yukawa row carries the projector $\Xi_{0}$, so the fermion mass matrix is traceless and its ratio is $-3$ signed and $3$ in magnitude at every trace and every nonzero $y$. The same projector is the fork: the printed row and the matrix operator $y\bar\xi\Xi\xi$ differ by a quarter of the trace, coincide at $\tau=0$, and cannot both be right. A measurement of $m_{\ell}/m_{q}$ decides, and the corpus's $0.109$ excludes the printed ratio of $3$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $M_{\mathrm{VR}}$ | the vacuum-restructuring scale; everything here is above it |
| $y$, $y'$ | the coefficients of rows $10$ and $11$; the case sets $y'=0$ |
| $\Xi$, $\Xi_{0}$ | the Hermitian $4\times4$ scalar and its traceless part |
| $\mathbb 1$ | the $4\times4$ unit matrix, $\operatorname{tr}\mathbb 1=4$ |
| $D$ | the reference direction $\operatorname{diag}(-3,1,1,1)$, traceless |
| $t$, $v$ | coordinates on the plane $\Xi=t\mathbb 1+vD$, not a vacuum value |
| $\tau$ | $t/v$, the trace coordinate |
| $\kappa$ | $(t-3v)/(t+v)$, the signed mass ratio of the matrix operator |
| $\mathbb M(\Xi)$ | the field-dependent fermion mass matrix, $y\Xi_{0}$ |

## Further Reading

- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The expression this article reads at $y'=0$.
- [The Fields and Admissible Terms of the Traceless-Yukawa Case](the-fields-and-admissible-terms-of-the-traceless-yukawa-case.html). The roster and the ten rows.
- [The Density and the Action of the Traceless-Yukawa Case](the-density-and-the-action-of-the-traceless-yukawa-case.html). The action written once.
- [The Yukawa Block Above $M_{\mathrm{VR}}$](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html). The two structures and the three numbers.
- [The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html). Where the potential's minimum sits, and why the ratio is falsified.
- [Biquaternion Universe Particle Primordial Model Traceless-Yukawa](../physics.html). The category.
