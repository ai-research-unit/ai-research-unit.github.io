# __The Truncated Field Equations Above $M_{\mathrm{VR}}$: Two Second-Order Systems, One First-Order Pair and the Ghost the Tower Would Add__

----> <a href="../articles_physics_simplified/the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The truncated action](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html) is a ceiling on operator dimension. **What order are its equations, how much initial data does each need, and what would the excluded operators do if they were restored?**

**The answer, in one table.**

| sector | equation | order | initial data per component | restored tower would give |
|---|---|---|---|---|
| connections | $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}j_{a,\jmath}$ | $2$ | $2$ | **order $3$** from $\operatorname{tr}F^{3}/\Lambda^{2}$ |
| scalar | $D^{2}\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y}$ | $2$ | $2$ | **order $4$** from $\Xi D^{4}\Xi/\Lambda^{2}$ |
| fermions | $\bigl(iD\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0$ | $1$ | $1$ | order $1$ still, with a Pauli term |

**Two second-order systems and one first-order pair, and the count of initial data is the reason the truncation is a stability condition and not only a bookkeeping rule.** A second-order equation needs two data per component and no more; **a fourth-order equation needs four, one of which carries negative energy.** That is Ostrogradsky's theorem, and the truncation is what keeps the phase on the right side of it.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, fifteen connections, sixteen Weyl fields, sixteen real scalars. **The equations are the tree-level ones**; the truncation's error, $(E/\Lambda)$, is [the truncated action](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html)'s and is not re-derived.

**Position.** Second article of this category: [the action](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html) grades the rows, this one asks what order they propagate at, and [the fluid](the-truncated-fluid-above-m-c-the-second-order-flow-and-the-korteweg-stress-the-tower-would-add.html) asks the same question in flow variables.

## Two Second-Order Systems and One First-Order Pair

**The gauge equation, and why its order is two and not more.**

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}j_{a,\jmath},
\qquad
F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_{4}[A_{\imath},A_{\jmath}].
$$

**The curvature carries one derivative of the connection, and the covariant divergence carries one more, so the equation is second order in $A$ and first order in $F$.** The nonlinearity is in the commutators and it does not raise the order: **a quadratic first-order term is still first order.**

**The scalar's equation, and the same count.**

$$
D^{2}\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y},
\qquad
D^{2}\Xi=\partial^{2}\Xi+\text{(terms with at most one derivative of }\Xi\text{)}.
$$

**Again two derivatives and no more**, the commutator terms carrying one derivative of $\Xi$ or one of $A$. **The potential is order zero and the Yukawa source is order zero in derivatives**, so neither raises the count.

**The fermion's equation is first order, and that is the standard exception and not an inconsistency.**

$$
\bigl(iD\!\!\!/\,+\mathbb M(\Xi)\bigr)\xi=0,
\qquad
D\!\!\!/\,=\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}.
$$

**One derivative, one initial datum per real component.** A first-order equation's square is second order, **which is why the fermion's dispersion is the same $p^{2}=m^{2}$ as a scalar's** — the order changes and the mass shell does not.

**The count of initial data, and the constraint that reduces it.**

| sector | components | data per component | on shell |
|---|---|---|---|
| connections | $4\times15=60$ | $2$ | $2\times15=30$ |
| scalar | $16$ | $2$ | $16$ |
| fermions | $32$ | $1$ | $32$ |
| **total** | | | $78$ |

**The subtraction is the Gauss law's and it is two components per generator**, because each of the fifteen is first class and a first-class constraint removes a canonical pair from a four-component field: **$4\times15\to2\times15$, which is [the Lagrangian article](the-lagrangian-and-the-primordial-model.html)'s count of the connections' thirty.** The scalar and the fermion rows need no constraint, and the three on-shell rows add to the phase's seventy-eight. **A reader who subtracts the ghosts a second time gets zero for the vectors**: the ghosts restore unitarity in loops and are not asymptotic states, which is why the corpus counts them at zero.

**The objection.** *A first-order equation among second-order ones means the system is not of a single type, so "second-order theory" is a misnomer.* **The truncation is a statement about the Lagrangian's operator content and not about the equations' orders**: dimension four means every term has at most one derivative per field, and a term with one derivative on a fermion bilinear is dimension four while a term with two is not. **The orders differ because the fields' dimensions differ**, and the Lagrangian's grading is the uniform object.

## What the Tower Would Do, Operator by Operator

**Four operators, and only one of them raises the order.**

| operator | added to | the equation becomes | order | ghost? |
|---|---|---|---|---|
| $\bar\xi\sigma_{\imath\jmath}\xi F^{\imath\jmath}/\Lambda$ | fermion | first order with a magnetic-moment term | $1$ | **no** |
| $\bar\xi\xi\operatorname{tr}\Xi^{2}/\Lambda$ | scalar | cubic in $\xi$, still second order | $2$ | **no** |
| $(\bar\xi\xi)^{2}/\Lambda^{2}$ | scalar | quartic in $\xi$, still second order | $2$ | **no** |
| $\operatorname{tr}F_{\imath\jmath}F_{\jmath\kappa}F_{\kappa\imath}/\Lambda^{2}$ | gauge | $D(F^{2})$, three derivatives of $A$ | $3$ | **yes** |

**Three of the four are excluded by renormalisability alone and would not destabilise anything.** The Pauli term changes the fermion's magnetic moment and therefore its helicity's precession; the two scalar-coupled fermion terms change the potential's shape. **None of the three raises the derivative count.**

**The fourth does, and it is the one the truncation is really about.** Varying $\operatorname{tr}F^{3}$ produces a term with a derivative acting on $F^{2}$, so the gauge equation becomes third order in $A$; **a third-order equation needs three data per component and its Hamiltonian is linear in one of the conjugate momenta**, which is Ostrogradsky's ghost. [The Ostrogradsky article](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html) proves the theorem; **this article's point is only that the ceiling is what keeps the phase away from it.**

**The scalar tower's first ghost is not on the corner's four-item list and is the archetype.** $\Xi\,D^{4}\Xi/\Lambda^{2}$ is dimension six, so the same ceiling excludes it, **and it is the textbook case**: a Lagrangian with second derivatives of the field, hence a fourth-order equation, hence two extra data and a negative-energy mode. **A reader who wants the mechanism should look there rather than at $\operatorname{tr}F^{3}$**, which is the gauge sector's version of the same disease.

**Why the corner's list has four items and the tower has more.** The list is *illustrative of the first two excluded dimensions*, and the count at each dimension is finite and larger; the corpus does not compute it. **So the four are examples chosen because a reader of the broken phase recognises them**, and no argument in this article depends on the list being complete.

## The Cut Is a Stability Condition

**The equivalence, stated as the article's claim.**

$$
\text{dimension four}\quad\Longleftrightarrow\quad\text{renormalisable}\quad\Longleftrightarrow\quad\text{equations of order at most two}.
$$

**The first equivalence is the standard one**: a coupling of negative mass dimension needs a scale, hence infinitely many counterterms, hence a truncation. **The second is the one this article supplies**: a Lagrangian term with more than two derivatives on a bosonic field produces an equation of order greater than two, and Ostrogradsky's theorem then gives an energy unbounded below. **So the same ceiling that makes the theory predictive makes it stable**, and the two facts are one fact about operator dimension.

**The fermions are outside the equivalence and the reason is their dimension.** A fermion bilinear with one derivative is dimension four, so the fermion's first-order equation sits *at* the ceiling and not below it; **the equivalence's second clause should be read as "at most two derivatives on a boson and at most one on a fermion"**, which is the same statement once the fields' dimensions are counted.

**What the equivalence does not say.** It does not say the theory is stable — a bounded potential is a separate condition, and the phase's is bounded only on a cone. **It says the truncation does not *introduce* an instability**, which is a different and weaker claim, and the one that is true.

**The objection.** *A theory can be renormalisable and unstable, so the equivalence proves nothing about the phase.* **It proves what it claims**: the ceiling removes the operators that would make the equations higher than second order. **Whether the remaining second-order system has a stable vacuum is [the potential article](the-primordial-potential-one-symmetric-minimum-above-m-c.html)'s question**, and the two conditions are independent and both needed.

## Checks

1. The gauge and scalar equations carry exactly two derivatives; the commutator terms carry one derivative of the field and one of the connection.
2. The fermion's equation carries one derivative, and its square gives the same $p^{2}=m^{2}$ as a scalar's.
3. $4\times15=60\to2\times15=30$: two components removed per Gauss law, and the fifteen laws are first class.
4. The Pauli term adds no derivative: $\sigma_{\imath\jmath}F^{\imath\jmath}$ is order zero in derivatives acting on $\xi$.
5. $\operatorname{tr}F^{3}$ is third order in $A$, hence three data per component, hence a ghost.
6. $\Xi D^{4}\Xi$ is fourth order, hence the textbook Ostrogradsky case, and is dimension six.
7. Each excluded operator's coefficient has negative dimension, so each requires the one scale $\Lambda$.
8. Four excluded operators, one ghost; the ghost count is one and not four.

## Summary

**The truncated theory's equations are two second-order systems and one first-order pair**, and the count of initial data is two per bosonic component and one per fermionic. **The fifteen Gauss laws are first class and remove two components per generator, leaving thirty of the sixty.**

**Of the four excluded operators only one raises the order**, $\operatorname{tr}F^{3}$, and it is the one that would introduce Ostrogradsky's ghost; the other three are excluded by renormalisability alone.

**So the ceiling is a stability condition as well as a bookkeeping rule**, and the equivalence *dimension four, renormalisable, order at most two* is the article's claim — with the fermions' first order sitting at the ceiling rather than below it.

## Summary of Notation

| symbol | meaning |
|---|---|
| order | the highest derivative of the field in its equation |
| initial data per component | two for a second-order equation, one for a first-order |
| first-class constraint | a Gauss law, removing one canonical pair each |
| Ostrogradsky ghost | the negative-energy mode a higher-derivative Lagrangian carries |
| tower | the operators above dimension four, with coefficients $1/\Lambda^{n}$ |

## Further Reading

- [The Truncated Action Above $M_{\mathrm{VR}}$](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html). The ceiling these equations sit under.
- [The Derivative Cut Above $M_{\mathrm{VR}}$](the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html). The corner and its error bar.
- [Ostrogradsky, or Why No Rung Goes Past Two Derivatives](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html). The theorem behind the third-order verdict.
- [The Tree-Level Field Equations Above $M_{\mathrm{VR}}$](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html). The same equations without the truncation's reading.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). Boundedness, which the truncation does not supply.
