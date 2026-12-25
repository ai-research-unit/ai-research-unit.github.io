# __The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$__

----> <a href="../articles_physics_simplified/the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The assembly.** Above $M_{\mathrm{VR}}$ there is one force: the group is $\mathrm{SU}(4)$, and every term of the density is built from its one connection $A_{a,\imath}$, its curvature $F_{\imath\jmath}$, its one coupling $g_{4}$, and the representations the group admits. The complete density is assembled in §*The Assembly from the Primordial Force* below: the curvature gives the gauge kinetic block, the covariant derivative on the quartet gives the fermion kinetic block, the adjoint action on $\Xi$ gives the scalar block, the invariant contraction $\bar\xi\Xi\xi$ gives the Yukawa block, and the dual curvature square gives the topological block.

**The result.** The complete Lagrangian density is five physical blocks plus the two gauge rows:

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}
+\mathcal L_{\mathrm{gf}}
+\mathcal L_{\mathrm{gh}}.
$$

$\mathcal L_{1}$ is the spin-1 term: the gauge kinetic term and the gauge self-interactions inside its curvatures. $\mathcal L_{1/2}$ is the spin-1/2 term: the fermion kinetic term with the gauge interactions inside $D_{\imath}$. $\mathcal L_{0}$ is the spin-0 term: the scalar kinetic term and the potential $V(\Xi)$. $\mathcal L_{1/2\otimes0}$ is the spin-1/2–spin-0 interaction term: the two Yukawa contractions. $\mathcal L_{1,\mathrm{top}}$ is the spin-1 topological term: the dual curvature square. $\mathcal L_{\mathrm{gf}}$ and $\mathcal L_{\mathrm{gh}}$ are the gauge-fixing and ghost rows. They are not a sixth physical block; they are the price of a representative in a phase with no vacuum, and they are written after the five.

**The counts.** Eleven rows carry a nonzero coefficient, and they are the five blocks: row $1$ is $\mathcal L_{1}$; row $2$ is $\mathcal L_{1/2}$; rows $3$–$9$ are $\mathcal L_{0}$; rows $10$–$11$ are $\mathcal L_{1/2\otimes0}$; $\mathcal L_{1,\mathrm{top}}$ has no row. The eleven rows give seven interaction types and ten constants:

| constants in the eleven rows | count |
|---|---|
| $g_{4}$ | $1$ |
| $\mu_{\Xi}$, $\mu_{s}$ | $2$ |
| $\lambda_{1},\dots,\lambda_{4}$ | $4$ |
| the three physical Yukawa numbers in $y$, $y'$ | $3$ |
| total | $10$ |

The seven types are $AAA$, $AAAA$, $\bar\xi A\xi$, $A\Xi\Xi$, $AA\Xi\Xi$, $\Xi\Xi\Xi\Xi$ and $\bar\xi\xi\Xi$; §*The Interactions, Type by Type* reads each from its row. The gauge-fixing and ghost rows sit outside the eleven. $\zeta$ is the one gauge parameter in the fixing; $\theta_{4}$ is one angle with no row at all.

**The two ledgers.** Nineteen candidate structures enter the census, and the row ledger is also nineteen, but the two ledgers are not the same list:

| ledger | entries | count |
|---|---|---|
| candidates | eleven written $+$ six declared zero $+$ one removed by canonical normalisation $+$ one total derivative | $19$ |
| rows | eleven written $+$ six declared zero $+$ two gauge rows | $19$ |

The eleven written and the six zeros are common to both. The extra two on the candidate side are the second scalar kinetic term $(\partial_{\imath}\operatorname{tr}\Xi)^{2}$ and the total derivative $\theta_{4}$. The extra two on the row side are the gauge-fixing and ghost rows. The normalisation term and $\theta_{4}$ are not the same objects as the fixing and the ghosts; the counts are equal by arithmetic, not by identity. §*The Gauge Rows and the Vacuum Angle* keeps them apart.

**The question.** The writings below are not rival theories. They are the same density in different groupings. No one of them is more correct than another. The question is what each one makes visible: the five blocks make the spin content visible, and the row table makes the census's numbering visible.

**The domain.** The Primordial Model exists above $M_{\mathrm{VR}}$, the energy of the vacuum restructuring. The group is $\mathrm{SU}(4)$, the fifteen directions are massless, and there is no vacuum. Below $M_{\mathrm{VR}}$ the group is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, and [the Standard Model's complete density](the-complete-lagrangian-density-of-the-standard-model.html) is the corresponding expression.

"Complete" means complete at dimension four, for the content of §*The Assembly from the Primordial Force*, with the six scalar coefficients as declared in [the boundary](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html) and no bare fermion mass. The tower above dimension four, and the general potential with its cubics restored, lie outside this article; both are named at the end.

**What this article is for.** The pieces are built one at a time in the articles of this category. This article puts them in one expression and reads the interactions off it. The count that produces the eleven is [the census](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html)'s argument and is not repeated here. The warrants of the six zeros are [the boundary](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html)'s and are not repeated either. What is new here is the assembly, the five-block decomposition and the vertex list.

**The scope sentence.** The eleven are dimension four or below, one canonical kinetic term per field, with hermitian conjugates counted once, coefficients invisible and nothing that is a total derivative. The gauge rows of the expression are outside that scope and are written anyway: a fixing, its ghosts and a vacuum angle are what a complete expression carries, and they are not what the eleven count.

## The Assembly from the Primordial Force

**One force, one connection, one coupling.** Above $M_{\mathrm{VR}}$ the group is $\mathrm{SU}(4)$, and every term of the density is built from its one connection $A_{a,\imath}$, its curvature $F_{\imath\jmath}$, its one coupling $g_{4}$, and the representations the group admits.

| carrier | representation | field | block |
|---|---|---|---|
| vector | adjoint, $\mathbf{15}$ | $A_{a,\imath}$, $a=1,\dots,15$ | $\mathcal L_{1}$ |
| spinor | $\mathbf4\oplus\bar{\mathbf4}$ | eight Weyl fields $\xi_{f}$, $f=1,\dots,8$ | $\mathcal L_{1/2}$ |
| scalar | $\mathbf{15}\oplus\mathbf1$ | Hermitian $4\times4$ matrix $\Xi$, sixteen real components | $\mathcal L_{0}$ |
| interaction | $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$ | the two Yukawa contractions | $\mathcal L_{1/2\otimes0}$ |
| topological | the dual curvature square | $F\wedge F$ | $\mathcal L_{1,\mathrm{top}}$ |

**Each block is one way the connection acts.** The curvature gives the gauge kinetic block. The covariant derivative on the quartet gives the fermion kinetic block. The adjoint action on $\Xi$ gives the scalar kinetic and potential block. The invariant contraction $\bar\xi\Xi\xi$ gives the Yukawa block. The dual curvature square gives the topological block. The gauge-fixing and ghost terms are not a sixth physical block: they are the price of a representative in a phase with no vacuum, and they are written after the five.

The covariant derivatives are two, and both carry the one coupling.

$$
D_{\imath}\xi_{f}=\partial_{\imath}\xi_{f}-ig_{4}\sum_{a}A_{a,\imath}\,t_{a}\xi_{f},
\qquad
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}\sum_{a}A_{a,\imath}\bigl[t_{a},\Xi\bigr].
$$

The commutator on the scalar and the matrix on the fermion are the two ways one connection can act. The scalar carries one line index up and one down, so the adjoint action is the only invariant derivative. The fermion carries the quartet index and not the copy index, hence $t_{a}\otimes\mathbb 1_{2}$: the copy index is a commutant and no generator sees it.

The content is vector-like, and that is what makes the expression gauge-consistent. It is $\mathbf4\oplus\bar{\mathbf4}$, so the cubic anomaly $\mathrm{tr}\,[t_{a}\{t_{b},t_{c}\}]$ cancels between the $\mathbf4$ and the $\bar{\mathbf4}$. The cancellation is a property of the content and not of a coefficient, and it is the reason no row below is adjusted to secure it. [The anomalies article](anomalies-and-anomaly-cancellation.html) states the condition and its solution.

Numbered as the census numbers them — the row table is in §*The Five-Block Decomposition* below — rows $4$–$9$ are one potential: two quadratics and four quartics. They are the invariant monomials of a Hermitian $4\times4$ matrix — the eleven monomials of the potential, the six zeros and the partition count $1,2,3,5$ are [the scalar article](five-quartics-and-three-cubics-above-m-c-what-a-four-by-four-matrix-admits.html)'s.

Rows $10$ and $11$ are the tie the corpus writes. Writing one matrix $y\,\bar\xi\Xi\xi$ sets $y'=\tfrac14y$. The tie is a choice of coefficient and not a group-theoretic fact, and [the Yukawa article](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html) prices it: eight real entries against two structures, three physical numbers after the axial rotation.

## The Five-Block Decomposition

**The density is five blocks plus the two gauge rows.** With $V(\Xi)$ the potential of rows $4$–$9$ (the row table is below) and $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ the traceless part,

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}
+\mathcal L_{\mathrm{gf}}
+\mathcal L_{\mathrm{gh}},
$$

with

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath} &&\text{(row 1)},\\
\mathcal L_{1/2}&=\sum_{f=1}^{8}\bar\xi_{f}\bigl({\textstyle\sum_{\imath}}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}\bigr)\xi_{f} &&\text{(row 2)},\\
\mathcal L_{0}&=\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi) &&\text{(rows 3 to 9)},\\
\mathcal L_{1/2\otimes0}&=\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_{0}\,\xi_{\beta}+y'_{\alpha\beta}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.} &&\text{(rows 10, 11)},\\
\mathcal L_{1,\mathrm{top}}&=\theta_{4}\,\frac{g_{4}^{2}}{16\pi^{2}}\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda} &&\text{(no row)},\\
\mathcal L_{\mathrm{gf}}&=-\frac{1}{2\zeta}\sum_{a}\bigl(\partial_{\imath}A_{a,\imath}\bigr)^{2},\\
\mathcal L_{\mathrm{gh}}&=-\sum_{a}\partial_{\imath}\bar c_{a}D_{\imath}c_{a},
\end{aligned}
$$

and

$$
V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}.
$$

The five blocks are the same five as the Standard Model's. The difference is the group, the content, and the two gauge rows that an unbroken phase must carry. The broken phase writes the same five blocks in unitary gauge and omits the fixing and the ghosts; above $M_{\mathrm{VR}}$ there is no vacuum to supply that gauge, so they are written.

The row numbers are the census's, so every later article that cites a row still finds it.

| block | rows | constants |
|---|---|---|
| $\mathcal L_{1}$ | $1$ | $g_{4}$ |
| $\mathcal L_{1/2}$ | $2$ | $g_{4}$ |
| $\mathcal L_{0}$ | $3$–$9$ | $g_{4}$, $\mu_{\Xi}$, $\mu_{s}$, $\lambda_{1},\dots,\lambda_{4}$ |
| $\mathcal L_{1/2\otimes0}$ | $10$, $11$ | $y$, $y'$ |
| $\mathcal L_{1,\mathrm{top}}$ | no row | $\theta_{4}$ |
| $\mathcal L_{\mathrm{gf}}$, $\mathcal L_{\mathrm{gh}}$ | outside the eleven | $\zeta$ |

## The Interactions, Type by Type

Seven types, and each one is read off a written row.

| type | block | row | constant | realisations |
|---|---|---|---|---|
| $AAA$ | $\mathcal L_{1}$ | $1$ | $g_{4}$ | $80$ nonzero brackets of $105$ pairs |
| $AAAA$ | $\mathcal L_{1}$ | $1$ | $g_{4}^{2}$ | $120$ symmetric pairs |
| $\bar\xi A\xi$ | $\mathcal L_{1/2}$ | $2$ | $g_{4}$ | one frame basis operator, $15$ generators, two blocks |
| $A\Xi\Xi$ | $\mathcal L_{0}$ | $3$ | $g_{4}$ | $15$ |
| $AA\Xi\Xi$ | $\mathcal L_{0}$ | $3$ | $g_{4}^{2}$ | $120$ symmetric pairs |
| $\Xi\Xi\Xi\Xi$ | $\mathcal L_{0}$ | $6$–$9$ | $6$ | four monomials |
| $\bar\xi\xi\Xi$ | $\mathcal L_{1/2\otimes0}$ | $10$, $11$ | $3$ | two structures |

The fifth column counts arrays and not couplings. $80$ is not eighty couplings and $120$ is not a hundred and twenty. The coupling is one number in each row, and the arrays are the components the group forces it into.

Row $1$ carries both gauge vertices, and the ratio of their strengths is fixed. Expanding the curvature,

$$
\tfrac14\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath,\jmath} F_{\imath,\jmath}
=\underbrace{\tfrac14\operatorname{tr}(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})^{2}}_{\text{propagator}}
+\underbrace{\tfrac12g_{4}\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\bigl(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}\bigr)[A_{\imath},A_{\jmath}]}_{AAA}
+\underbrace{\tfrac14g_{4}^{2}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\operatorname{tr}[A_{\imath},A_{\jmath}][A_{\imath},A_{\jmath}]}_{AAAA}.
$$

The triple vertex is one Lorentz structure and the count of nonzero structure constants. $\mathrm{SU}(4)$ has $\binom{15}{2}=105$ pairs and **eighty of them do not commute**; the other twenty-five do. The quartic is the square of the commutator, so it exists because the triple does and its strength is fixed once the triple's is. A theory with no triple vertex has no quartic one, which is why the abelian factor below $M_{\mathrm{VR}}$ has neither.

Row $2$ carries one gamma structure, and hence one vertex shape. At dimension four the fermion bilinear can carry $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and nothing else; the Pauli term is dimension five and belongs to the tower the census cuts off. So the vertex is $\bar\xi_{f}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}\xi_{f}$ with $f$ summed and the copy index absent.

Row $3$ produces two mixed vertices, and their realisations carry one generator index and two.

$$
\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)
=\underbrace{\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}(\partial_{\imath}\Xi)^{\dagger}(\partial_{\imath}\Xi)}_{\text{propagator}}
+\underbrace{2g_{4}\operatorname{Re}\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl(\partial_{\imath}\Xi\bigr)^{\dagger}\bigl[-iA_{\imath},\Xi\bigr]}_{A\Xi\Xi:\ 15}
+\underbrace{g_{4}^{2}\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl[A_{\imath},\Xi\bigr]^{\dagger}\bigl[A_{\imath},\Xi\bigr]}_{AA\Xi\Xi:\ 120}.
$$

A hundred and twenty and not two hundred and twenty-five, because $\operatorname{tr}[A_{a},\Xi]^{\dagger}[A_{b},\Xi]$ is symmetric in the pair and the antisymmetric part is absent. The count of ordered pairs would be $15^{2}$; the count here is the symmetric pairs, $15\cdot16/2$.

Rows $6$–$9$ are one shape with four monomials, and the four-point scalar vertex carries the sum. No vertex separates $\lambda_{1}$ from $\lambda_{2}$: the amplitude is $\lambda_{1}\mathcal{O}_{1}+\dots+\lambda_{4}\mathcal{O}_{4}$ on the four external legs. Four constants stand behind that vertex and not six, because rows $4$ and $5$ are quadratic and a quadratic monomial has no fourth derivative: $\partial^{4}(\mu_{\Xi}\operatorname{tr}\Xi^{2})=0$ identically. **The sector carries six in all** — two masses on the two-point vertices and four quartics on the four-point one — and the six are what the census counts as one block.

Rows $10$ and $11$ are two structures and one vertex type. The traceless contraction and the trace contraction have the same external fields, so they are one shape in the Feynman rules and two rows in the ledger. That is why eleven rows give seven types and not eleven.

## The Gauge Rows and the Vacuum Angle

The two ledgers were stated in the Introduction. The candidate side has the eleven written, the six zeros, the normalisation removal and the total derivative; the row side has the eleven written, the six zeros, the two gauge rows. The two extra entries on the candidate side are not the same objects as the two gauge rows, and the equality is arithmetic, not identity.

The fixing and the ghosts carry one parameter between them, and it is not physical. $\zeta$ cancels from every observable, and the ghost's interactions belong to $\zeta$'s row and not to the eleven.

The broken phase's complete Lagrangian omits both, and is right to. [That expression](the-complete-lagrangian-density-of-the-standard-model.html) is written in unitary gauge, which exists there because the Goldstones are eaten and the physical field basis is available. A phase with no vacuum has no such basis, so an unbroken Lagrangian carries the fixing and its ghosts or it cannot be used; and this is where the two complete expressions differ.

**$\theta_{4}$ carries no row.** The structure it multiplies is a total derivative, so the fourth condition removed it before the row count began, and the angle survives as a parameter of the theory with no piece in the expression. [The census](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html) states the removal; this article states the consequence for the ledger.

The ledger therefore has three kinds of entry: ten constants in the eleven rows, one gauge parameter $\zeta$ in the fixing, and one angle $\theta_{4}$ with no row. The ghost shares $\zeta$'s row.

## The Closure

The ladder's four rungs are four kinds of absence, and the article has now named each.

The third term is $(\partial_{\imath}\operatorname{tr}\Xi)^{2}$, which the four conditions admit and canonical normalisation removes. **The fourth is $\theta_{4}$**, which the fourth condition removes. Neither is a zero coefficient, and that is why the ladder has four rungs and not two. The six zeros between them are [the boundary](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html)'s warrant, and they are a decline, a forced zero, one symmetry and one separate declaration rather than six decisions.

The audit closes in both directions. Every constant that multiplies a row reaches a vertex, and every vertex traces to a row.

$$
\underbrace{1}_{g_{4}}
+\underbrace{2}_{\imath_{\Xi},\imath_{s}}
+\underbrace{4}_{\lambda_{1},\dots,\lambda_{4}}
+\underbrace{3}_{y,y'}
=10 .
$$

A count of appearances would count the same constant several times, because one constant can reach several types. The union over the rows gives ten, and ten is the number of constants the eleven rows carry.

**Two controls.** $\theta_{4}$ reaches no vertex, which is correct and not a failure: its structure is a total derivative and carries no interaction. The ghost reaches a vertex that belongs to $\zeta$'s row and not to the eleven, **which is also correct**: a gauge choice produces its own interactions.

What the closure cannot check. It cannot check a value, a sign, or whether a structure nobody wrote exists. **It checks presence, row and power**, and it says so.

## What Is Not in It

No term above dimension four. No $F^{3}$, no Pauli term, no four-fermion term. The cut is the census rule's and the tower above it is infinite; [the boundary](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html) prices the first three.

**No bare fermion mass.** It is invariant and admissible, and it is declared zero; the condensate is the one source of fermion mass the ledger holds. That declaration is the model's most consequential and its most contestable, and the boundary states the trade.

**No vector mass.** It is forbidden and not declined: a mass term for a connection in the adjoint of a simple group is not invariant. The fifteen stay massless until a vacuum picks a direction, which is the restructuring's work and not this phase's.

**No scale.** $\mu_{\Xi}$ is a coefficient and not a vacuum expectation. **$M_{\mathrm{VR}}$ enters the expression nowhere**; it is the scale at which the Lagrangian above stops being the right description.

## Summary

Eleven rows, seven interaction types, ten constants, and two gauge rows the group does not act on. One coupling reaches five of the seven types because the covariant derivative sits in all three kinetic terms; the quartics and the Yukawa numbers are the reverse, four and three constants behind one shape each, with the two masses on the two-point vertices and not on the four-point one.

The closure is nineteen candidates against nineteen rows, with the two ledgers kept apart as in §*The Gauge Rows and the Vacuum Angle*: eleven written plus six zeros plus one normalisation and the total derivative among the candidates, and eleven written plus six zeros plus the two gauge rows among the rows. **The audit closes in both directions.** The controls are $\theta_{4}$, which reaches no vertex because its structure is a total derivative, and the ghost, which reaches a vertex that belongs to the gauge-fixing row.

The expression is complete at dimension four and silent above it. What it does not contain — the electroweak sector, the strong sector, flavour mixing beyond the two Yukawa structures, and every scale — is what the phase would have to acquire, and the article that lists those absences is the category's last.

## Summary of Notation

| symbol | meaning |
|---|---|
| $F_{a,\imath\jmath}$ | the curvature of generator $a$; $F_{\imath\jmath}=\sum_{a}F_{a,\imath\jmath}t_{a}$ |
| $t_{a}$ | the fifteen generators, $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ |
| $g_{4}$ | the one coupling, in rows $1$, $2$, $3$ |
| $\Xi$, $\Xi_{0}$ | the Hermitian $4\times4$ scalar and its traceless part |
| $\xi_{f}$ | the eight Weyl fields, $f=1,\dots,8$ |
| $y$, $y'$ | the traceless and trace Yukawa matrices |
| $\zeta$ | the gauge parameter of $\mathcal{L}_{\mathrm{gf}}$ |
| $\theta_{4}$ | the vacuum angle, a parameter with no row |
| type | a distinct interaction shape |
| realisation | a distinct array carrying one type |

## Further Reading

- [The Census Above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html). The ladder that produces the eleven, and the row numbering used here.
- [The Audit Above $M_{\mathrm{VR}}$](the-audit-above-m-c-every-constant-against-every-piece.html). The same closure read by rows, with the failure modes.
- [The Gauge Self-Couplings Above $M_{\mathrm{VR}}$](the-gauge-self-couplings-above-m-c-aaa-aaaa-and-the-eighty-brackets.html). Row $1$ expanded, and the eighty brackets.
- [The Covariant Derivative Pieces Above $M_{\mathrm{VR}}$](the-covariant-derivative-pieces-above-m-c-fifteen-a-xi-xi-and-one-hundred-and-twenty-aa-xi-xi.html). Row $3$ expanded, and the $120$.
- [The Fermion–Connection Pieces Above $M_{\mathrm{VR}}$](the-fermion-connection-pieces-above-m-c-one-lorentz-structure-two-blocks-and-one-untouched-index.html). Row $2$, the two blocks and the inert copy index.
- [The Free Parts Above $M_{\mathrm{VR}}$](the-free-parts-above-m-c-three-kinetic-terms-one-derivative-and-one-coupling.html). Rows $1$, $2$ and $3$ as propagators, and the three coefficients that are not parameters.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html). Rows $4$ and $5$, the $\sqrt2$ of the trace mode, and the two masses that are absent.
- [The Boundary of the List Above $M_{\mathrm{VR}}$](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html). What the list leaves out, and which omission is a theorem.
