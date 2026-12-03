# __The Effective Action of the Primordial Model: 1PI, the One-Loop Potential and the Derivative Expansion__

----> <a href="../articles_physics_simplified/the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The phase has a density, an action and a connected functional. What is its effective action, and what does that object add to the eleven rows?

**The answer.**

$$
\boxed{\;\Gamma[\Xi_{\mathrm{cl}}]=S[\Xi_{\mathrm{cl}}]+\frac{h}{2\pi}\,\Gamma_{1}[\Xi_{\mathrm{cl}}]+\cdots,
\qquad
\Gamma_{1}=\tfrac12\operatorname{STr}\ln K[\Xi_{\mathrm{cl}}],
\qquad
\Gamma=S^{(4)}+S^{(6)}+S^{(8)}+\cdots\;}
$$

and the two series are the same object in two parameters: the loop series in $\frac{h}{2\pi}$, the derivative series in the number of derivatives. Dimension four is the first term of the second, which is why the eleven rows are not the whole of $\Gamma$ and are exactly its leading order.

**Three statements the article defends.** The 1PI set at this rung is a set of fifteen-index objects whose normalisation is fixed once and is the machinery's, and the factor of four that appears in every trace is the one place the corpus can get the number wrong. The one-loop potential is $0.0570\lambda_{1}^{2}$ and is a ceiling, not the model's number. And the derivative expansion is what makes the model and its effective theory one chain: the tower above dimension four is not a rival of the eleven rows, it is the rest of $\Gamma$.

**The scope.** Above $M_{\mathrm{VR}}$, at $\Xi=0$ and at backgrounds proportional to the identity, one loop in $\frac{h}{2\pi}$ and the first terms of the derivative expansion.

**Position.** The third article of the pack, after [the connected functional](the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html). The general object is [The Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html)'s, the subtraction is [The Regulator and the Subtraction](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html)'s, and the background that makes the gauge sector silent is [the background-field article](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html)'s.

## The 1PI Set, and the Normalisation Stated Once

**What the set is.** $\Gamma$'s derivatives at a fixed background are the one-particle-irreducible correlators: $\Gamma^{(2)}$ is the inverse propagator, $\Gamma^{(3)}$ the one-particle-irreducible three-point function, and so on. At this rung the fields are the fifteen connections, the eight Weyl fields and the sixteen scalars, so a member of the set carries the indices of the fields it differentiates — one algebra index per connection, one spinor and one quartet index per fermion, two matrix indices per scalar.

**The normalisation, which is where the factor of four lives.** The trace in $\Gamma_{1}=\tfrac12\operatorname{STr}\ln K$ is the algebra's cyclic trace at the column, and the machinery fixes it once: $\operatorname{tr}(t_{a}t_{b})=2\delta_{ab}$ in the canonical normalisation, with the printed basis carrying one off-diagonal Gram entry $\langle d_{2},d_{3}\rangle=-1$ and needing one rotation before it is canonical. Every scalar trace then carries a factor $\operatorname{tr}\mathbb 1=4$, and the factor propagates into the Hessian, into the coefficient and into every comparison with a doublet.

**The trap, named.** A reader who computes the scalar block in the defining representation and forgets that the scalar is a $4\times4$ matrix will find a coefficient four times too small, and the error will look like a factor of four in the trace rather than what it is: the difference between a matrix field and a multiplet of four fields. The corpus's own way of saying it is that the eleven rows are seven scalar structures, and the potential alone is eleven of the nineteen candidates — a matrix of that size carries two quadratics, three cubics and five quartics where a doublet carries two monomials in all.

**What the set is not.** It is not the set of connected correlators, which is $W$'s; the difference is the amputated external legs and the exclusion of the diagrams that fall apart at one line. And it is not a gauge-invariant object at a general background — the invariance statement is [the background-field article](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html)'s, and it holds for the background field and not for the fluctuating one.

## $\Gamma^{(3)}$: Where the Factor of Four Is Not

**The question the normalisation meets second.** The scalar block of $\Gamma^{(2)}$ carries a factor $\operatorname{tr}\mathbb 1=4$, and a reader who has learned that as a rule of thumb asks what becomes of it at a vertex. Nothing does: the four is the trace of the identity, and an identity's trace arises only where an index line closes.

**The rule, stated generally.** In $\Gamma_{1}=\tfrac12\operatorname{STr}\ln K$ the trace runs over the carrier's indices, and for the scalar that is a trace over a $4\times4$ matrix's row and column. Every *closed* scalar index loop contributes $\operatorname{tr}\mathbb 1=4$; an open index line contributes nothing. The quadratic block closes one loop per leg-pair, a tree vertex closes none, a one-loop diagram closes one per scalar loop. **The factor of four counts closed index loops, not legs** — which is why it belongs to the loop count and not to the multiplicity of a vertex.

**The three cubics, and which of them carry a trace.** The census's cubic structures, written with their index content:

| structure | what it is | its index content |
|---|---|---|
| $\operatorname{tr}\Xi^{3}$ | the scalar's cubic | three insertions, one trace of fields |
| $\bar\xi\,\Xi\,\xi$ | the Yukawa | the matrix insertion, no trace of fields |
| $A_{\imath}\operatorname{tr}(\Xi D_{\imath}\Xi)$ | the derivative cubic | two scalars and one connection, one trace |

A trace of *fields* is not the trace of the *identity* and carries no $4$; that is the distinction the quadratic order hides, because there the trace of fields and the trace of the identity coincide. The middle row is where the census's tie lives — $y'=\tfrac14y$, with the tie's cost of a row and two parameters — and the tie is a statement about the cubic, which is why three points and not two is the order at which it can be checked at all.

**What the section is for.** It separates two fours that look alike: the trace of the identity, which is a loop factor, and the $\tfrac14$ of the traceless–trace split, which is a normalisation of the field. A computation that confuses them mis-sets either the one-loop coefficient or the Yukawa's mass, and the census's tie is the place the second is fixed.

## The One-Loop Potential, Quoted and Read

**The number.** At $\lambda_{2}=0$ the scalar determinant produces

$$
V_{1}\supset\frac{9}{16\pi^{2}}\,\lambda_{1}^{2}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}}
\qquad\text{against the doublet's}\qquad
\frac{3\lambda^{2}}{16\pi^{2}}\,\rho^{4}\ln\frac{\rho^{2}}{\mu^{2}},
$$

so the matrix's coefficient is $0.0570\,\lambda_{1}^{2}$ and is **three** times a doublet's at equal coupling. It is quoted from [its own article](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html) and not recomputed, because the article computes it by diagonalising the Hessian exactly at the identity background and that diagonalisation is not improved by repetition.

**It is a ceiling.** The fermion determinant subtracts, with coefficient $-\frac{y^{4}}{64\pi^{2}}$, so the total is $\bigl(9\lambda_{1}^{2}-\tfrac14y^{4}\bigr)/16\pi^{2}$ and turns negative for $y^{4}>36\lambda_{1}^{2}$, that is $y>2.449\sqrt{\lambda_{1}}$. The scalar-only number is therefore the largest the coefficient can be, and the sign of the correction is a statement about the Yukawa and not about the quartic.

**What the coefficient is and is not.** It is the coefficient of $\rho^{4}\ln\rho^{2}$, the one part of a one-loop potential that survives a change of scheme; the constant and the $-\tfrac32$ are absorbed into $\mu$. It is not a minimum, not a mass and not a statement about the restructuring: the region where the logarithm overtakes the quartic is $\rho\gtrsim9\mu$ at $\lambda_{1}=1$, and a potential read there is a potential read outside its expansion.

**Why the gauge sector is silent.** The connection and ghost determinants are field-independent at $\Xi_{0}\propto\mathbb 1$, because the identity commutes with every generator and no vector mass depends on $\rho$. That is why a one-loop potential exists for this phase with a single background, and it is also why the result does not extend to a background that breaks the symmetry — where the gauge sector contributes and the article that would compute it does not exist.

## The Mean-Field Series as a Truncation of $\Gamma$

**The relation, stated as an inclusion and not as a rivalry.** The mean-field treatment of the sixteen scalars keeps the terms of $\Gamma$ that dominate at large $N$ — the classical potential and the one-loop determinant of a single collective direction — and drops the rest. Read against $\Gamma$, the mean-field result is a truncation in $1/N$ at fixed loop order, and its status is the status of any truncation: exact where the truncation parameter is small, an approximation elsewhere, and never a second theory.

**The three things the comparison settles.**

- **The $0.0570$ is not a mean-field artefact.** The matrix coefficient is computed from the full Hessian, and the mean-field series reproduces it in the large-$N$ corner; a number that two routes agree on is a number and not a scheme.
- **The large-$N$ corner and the one-loop corner are different cuts.** One cuts in the number of components, the other in $\frac{h}{2\pi}$; a result can be exact in one and leading in the other, and the corpus's mean-field article says which cut it makes.
- **Where the two disagree is where the truncation lives.** The disagreement is in the multi-directional quartics that the mean-field treatment replaces by a single invariant, which is the content of the eleven-row structure and not a detail of the approximation.

## The Derivative Expansion Is the Tower

**The identity.** $\Gamma$ is a functional of a field that varies in space and time, so it has an expansion in the number of derivatives: $\Gamma=\int\bigl(\mathcal{L}^{(4)}+\mathcal{L}^{(6)}+\mathcal{L}^{(8)}+\cdots\bigr)$. The first term is a local density of dimension four, and the eleven rows are exactly its admissible terms. The rest is what $\Gamma$ adds beyond the density.

**Two consequences, and the second is the category's.**

- **The tower is not an alternative to the census.** A dimension-six operator is not a row the census missed; it is a term of $\Gamma$ that the density's truncation drops. The census's rule — dimension four or below — is the statement that the classical density is the leading term of the derivative expansion, and the tower is the correction.
- **The loop series and the derivative series are independent.** A term of dimension six can be produced at one loop or at tree level from a heavy field, and the two expansions do not order each other. That is why a reader cannot infer the loop order of a term from its dimension, and why the corpus keeps the two counts apart: eleven rows, seven vertex types, and separately the loop order.

**What this makes the PMEFT layer.** The layer's own tower above dimension four and the effective action of this article are the same object read at two accuracies. The sentence is worth the section: *the eleven rows are $\Gamma$'s leading term, and the tower is $\Gamma$.* Nothing else in the corpus states it, and without it the model and its effective theory are two lists.

## The Trace Anomaly, Read on This Phase

**The number.** With $b_{0}=\frac{34}{3}$ and $g_{4}^{2}(M_{X})=0.730$,

$$
\frac{b_{0}g_{4}^{2}}{8\pi^{2}}=\frac{11.3333\times0.730}{78.957}=0.1048,
$$

the coefficient of the gauge density in the trace of the stress, and the coefficient of $F^{2}$ is $-0.0262$. The anomaly is the same $b_{0}$ that fixes the running, read as a trace, and no new coefficient enters: the object multiplying $F^{2}$ is half the derivative of $\ln g$.

**What it says about $\Gamma$.** A one-loop effective action that is scale invariant at the classical level cannot be: the trace of the stress is the variation of $\Gamma$ under a scale change, and it is nonzero at one loop with this coefficient. The statement is exact in its existence and one-loop in its value, and it is the one place in this phase where a number is fixed by a theorem rather than by a computation.

## The Counterterm in Eleven Rows

**Why this section is here and not in an article of its own.** The subtraction at this rung adds no structure: the counterterm is an element of the same eleven-row span, with coefficients that diverge. The closure argument of *Fields, Representations and Admissible Terms* — that the term list ends because dimension and locality end it — is therefore the argument that renormalisation is possible at all: a divergence can only be absorbed by a term the list already admits. One section states it; a second article would restate the same closure with a different index.

**The three statements.**

- **No twelfth structure.** Every divergent coefficient multiplies a row that is already in the eleven, or a term of the tower that is already counted at its dimension. A counterterm outside the span would be a structure the density does not have, and the census's rule would have to be wrong for it to appear.
- **$b_{0}$ is scheme-independent and the fifteen constants are not.** $\frac{34}{3}$ is fixed by the group and the content — $\frac{11}{3}\times4$ from the fifteen connections less the fermion and scalar contributions — and is the same number in every scheme. The fifteen constants of the density are not: their values at a scale depend on the subtraction point, and a comparison of two schemes moves them while leaving $b_{0}$ alone.
- **The matching scale is $M_{\mathrm{VR}}$.** Above it the running is this phase's with $b_{0}=\frac{34}{3}$ and $g_{4}$; below it the running is the broken phase's and the constants belong to another list. A number carried across the matching without a matching condition is a number carried across a boundary that has one.

**What the section refuses.** It refuses to present the subtraction as an addition. Renormalisation at this rung changes the values of coefficients in a fixed list and adds no row, no vertex and no field; the finite part is a choice of subtraction point, and the choice is [The Regulator and the Subtraction](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html)'s subject stated in general and applied here.

## The Tower at This Rung: What the Derivative Expansion Contains

**The classes, read off this content's fields.** A dimension-six operator is built from the same fields as the rows and differs only in the number of derivatives and fields. For this content the classes are few and each has a structural name:

| class | example | what it corrects |
|---|---|---|
| scalar multiplicity | $(\operatorname{tr}\Xi^{2})^{3}$, $(\operatorname{tr}\Xi^{2})(\operatorname{tr}\Xi^{4})$ | the potential's shape at large field |
| connection field strength | $\operatorname{tr}(F_{\imath\jmath}F_{\jmath\Bbbk}F_{\Bbbk\imath})$, $\operatorname{tr}(D F)^{2}$ | the gauge sector's short-distance behaviour |
| fermion bilinears | $(\bar\xi\xi)^{2}$, $(\bar\xi\gamma\xi)(\bar\xi\gamma\xi)$ | the four-fermion interactions the tree level lacks |
| mixed | $\bar\xi F\Xi\xi$, $\bar\xi\Xi^{2}\xi$ | the couplings the density's rows do not carry |

**Why the list is shorter than a Standard-Model reader expects.** The primordial content has one scalar in sixteen real components and one fermion multiplet, so the number of independent invariants at each dimension is set by the symmetry's invariants and not by a flavour structure. There is no generation index, no Yukawa matrix, and therefore no flavour-changing class. The tower here is short because the content is small, and that is a statement about the model and not about the expansion.

**The truncation rule, and why it is a rule and not a preference.** The tower is truncated where its terms' coefficients are smaller than the loop correction to the terms kept. At this rung that comparison is the one the classical corner's error bar makes: $\alpha_{4}/\pi=1.85\%$ at $M_{X}$, so a dimension-six coefficient of order $g_{4}^{2}M_{X}^{2}/\Lambda^{2}$ is comparable to the one-loop correction precisely when $\Lambda\sim M_{X}$. The matching scale is the tower's cutoff, and the statement is that the two expansions meet at the same energy and not at two.

**What the tower does to the effective action's derivative series.** $\Gamma$'s derivative series is the tower, truncated or not, and its first term is the density. A computation at leading order in $1/\Lambda$ is a computation with $\mathcal{L}^{(4)}$; a computation at next order adds the table above with coefficients that are matching data. Nothing in the loop series changes: the two sums are independent, and a dimension-six operator can be inserted at tree level or at one loop.

**The check that the class list is a list.** Each row of the table is a Lorentz scalar, invariant under the unbroken $\mathrm{SU}(4)$, of dimension six, and not a total derivative. A candidate that fails any of the four is not in the class, and the census's rule applied at dimension six is what makes the table finite — the same argument that made it eleven at dimension four.

## Checks

1. **The two series are one object.** $\Gamma=S^{(4)}+S^{(6)}+\cdots$ and $\Gamma=S+\frac{h}{2\pi}\Gamma_{1}+\cdots$; the first term of each is the classical density, and neither series orders the other. $\checkmark$
2. **The factor of four.** $\operatorname{tr}\mathbb 1=4$ in the scalar block; the matrix coefficient $0.0570\lambda_{1}^{2}$ is three times a doublet's $3\lambda^{2}/16\pi^{2}$ at equal coupling, and the three is not the four. $\checkmark$
3. **The ceiling.** $\mathcal{C}_{\mathrm{scalar}}=9\lambda_{1}^{2}/16\pi^{2}$; with the fermion, $\bigl(9\lambda_{1}^{2}-\tfrac14y^{4}\bigr)/16\pi^{2}$; sign flips at $y=2.449\sqrt{\lambda_{1}}$. $\checkmark$
4. **The anomaly's arithmetic.** $34/3\times0.730/78.957=0.1048$, and $0.1048/4=0.0262$ for the coefficient of $F^{2}$. $\checkmark$
5. **No twelfth row.** Every divergent coefficient is attached to one of the eleven, or to a tower term at its own dimension; the count of structures is the same before and after the subtraction. $\checkmark$

## Summary

The effective action of the primordial phase is the classical density plus a loop series and a derivative series. Its 1PI set is normalised by the machinery's trace, with $\operatorname{tr}\mathbb 1=4$ the factor that a careless reader loses. The one-loop potential is $0.0570\lambda_{1}^{2}$ and is a ceiling; the fermion determinant subtracts and can flip the sign. The mean-field series is a large-$N$ truncation of the same object, not a rival. The derivative expansion makes the tower the rest of $\Gamma$, which is the sentence that joins the model and its effective theory. The trace anomaly is $0.1048$ in the gauge density. And the counterterm adds no row: the eleven-row span closes under the divergences, $b_{0}=\frac{34}{3}$ is scheme-independent while the fifteen constants are not, and the matching scale is $M_{\mathrm{VR}}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Gamma_{1}$ | $\tfrac12\operatorname{STr}\ln K$, the one-loop term |
| $K$ | the Hessian of the density at the background |
| $S^{(4)},S^{(6)},\dots$ | the derivative expansion's terms |
| $\mathcal{C}$ | the coefficient of $\rho^{4}\ln\rho^{2}$ |
| $b_{0}=\frac{34}{3}$ | the one-loop coefficient of this phase's running |

## Further Reading

- [The Connected Functional of the Primordial Model](the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html), for the Gaussian and the classical limit.
- [The One-Loop Effective Potential of the Scalar Matrix at Sixteen Real Components](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html), for the $0.0570\lambda_{1}^{2}$ and its derivation.
- [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html), for the trace, the determinants and the ceiling.
- [The Effective Action](the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), for the Legendre transform and the 1PI set in general.
- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html), for what the subtraction is and what it costs.
- [The Trace Anomaly](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html), for the $0.1048$ and its normalisation.
