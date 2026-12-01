# __The Truncated Field Equations Above $M_{\mathrm{VR}}$: Two Second-Order Systems, One First-Order Pair and the Ghost the Tower Would Add (simplified)__

----> <a href="../articles_physics/the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The eleven rows give two second-order systems and one first-order pair, and the count of initial data is why the truncation is a stability condition and not only a bookkeeping rule: a fourth-order equation needs four data per component, one of which carries negative energy — Ostrogradsky's theorem — so the ceiling on dimension is what keeps the phase on the right side of it.

| sector | equation | order | initial data per component | restored tower would give |
|---|---|---|---|---|
| connections | $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_4j_{a,\jmath}$ | $2$ | $2$ | order $3$ from $\operatorname{tr}F^3/\Lambda^2$ |
| scalar | $D^2\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y}$ | $2$ | $2$ | order $4$ from $\Xi D^4\Xi/\Lambda^2$ |
| fermions | $\bigl(iD\!\!\!/\,+\mathbb{M}(\Xi)\bigr)\xi=0$ | $1$ | $1$ | order $1$ still, with a Pauli term |

## The Load-Bearing Ideas

### 1. Two second-order systems and one first-order pair

The gauge equation is second order in $A$ and first order in $F$,

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_4j_{a,\jmath},\qquad F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_4[A_{\imath},A_{\jmath}],
$$

with $A$ the connection, $F$ the curvature and $j$ the current: the curvature carries one derivative of the connection and the covariant divergence one more, and the nonlinearity is in the commutators, which does not raise the order — a quadratic first-order term is still first order.

The scalar's equation has the same count,

$$
D^2\Xi+\tfrac12\nabla_{\Xi}V=\mathcal{Y},\qquad D^2\Xi=\partial^2\Xi+\text{(terms with at most one derivative of }\Xi\text{)},
$$

with $\Xi$ the scalar and $\mathcal{Y}$ the Yukawa source: two derivatives and no more, the commutator terms carrying one derivative of $\Xi$ or one of $A$, while the potential and the Yukawa source are order zero in derivatives and so raise nothing.

The fermion's equation is first order, and that is the standard exception and not an inconsistency:

$$
\bigl(iD\!\!\!/\,+\mathbb{M}(\Xi)\bigr)\xi=0,\qquad D\!\!\!/\,=\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath},
$$

one derivative, one initial datum per real component — and a first-order equation's square is second order, which is why the fermion's dispersion is the same $p^2=m^2$ as a scalar's: the order changes and the mass shell does not. The objection that a first-order equation among second-order ones means the system is not of a single type is answered by the truncation being a statement about the Lagrangian's operator content and not about the equations' orders: dimension four means every term has at most one derivative per field, a term with one derivative on a fermion bilinear is dimension four while a term with two is not — so the orders differ because the fields' dimensions differ, and the Lagrangian's grading is the uniform object.

### 2. The count of initial data, and the constraint that reduces it

| sector | components | data per component | on shell |
|---|---|---|---|
| connections | $4\times15=60$ | $2$ | $2\times15=30$ |
| scalar | $16$ | $1$ | $16$ |
| fermions | $32$ | $1$ | $32$ |
| total | | | $110$ |

The subtraction is the Gauss law's and it is two components per generator, because each of the fifteen is first class and a first-class constraint removes a canonical pair from a four-component field: $4\times15\to2\times15$, the Lagrangian article's count of the connections' thirty. The scalar and fermion rows need no constraint, and the three on-shell rows add to the phase's one hundred and ten; a reader who subtracts the ghosts a second time gets zero for the vectors, since the ghosts restore unitarity in loops and are not asymptotic states, which is why the corpus counts them at zero.

### 3. What the tower would do, operator by operator

| operator | added to | the equation becomes | order | ghost? |
|---|---|---|---|---|
| $\bar\xi\sigma_{\imath\jmath}\xi F^{\imath\jmath}/\Lambda$ | fermion | first order with a magnetic-moment term | $1$ | no |
| $\bar\xi\xi\operatorname{tr}\Xi^2/\Lambda$ | scalar | cubic in $\xi$, still second order | $2$ | no |
| $(\bar\xi\xi)^2/\Lambda^2$ | scalar | quartic in $\xi$, still second order | $2$ | no |
| $\operatorname{tr}F_{\imath\jmath}F_{\jmath\kappa}F_{\kappa\imath}/\Lambda^2$ | gauge | $D(F^2)$, three derivatives of $A$ | $3$ | yes |

Three of the four are excluded by renormalisability alone and would not destabilise anything: the Pauli term changes the fermion's magnetic moment and therefore its helicity's precession, and the two scalar-coupled fermion terms change the potential's shape — none of the three raises the derivative count.

The fourth does, and it is the one the truncation is really about: varying $\operatorname{tr}F^3$ produces a term with a derivative acting on $F^2$, so the gauge equation becomes third order in $A$, and a third-order equation needs three data per component with a Hamiltonian linear in one of the conjugate momenta, which is Ostrogradsky's ghost. And the scalar tower's first ghost is not on the corner's four-item list and is the archetype: $\Xi D^4\Xi/\Lambda^2$ is dimension six, so the same ceiling excludes it, and it is the textbook case — a Lagrangian with second derivatives of the field, hence a fourth-order equation, hence two extra data and a negative-energy mode; a reader who wants the mechanism should look there rather than at $\operatorname{tr}F^3$, which is the gauge sector's version of the same disease. The list itself is illustrative of the first two excluded dimensions and the count at each dimension is finite and larger, so the four are examples chosen because a reader of the broken phase recognises them and no argument here depends on the list being complete.

### 4. The cut is a stability condition

$$
\text{dimension four}\quad\Longleftrightarrow\quad\text{renormalisable}\quad\Longleftrightarrow\quad\text{equations of order at most two}
$$

The first equivalence is the standard one: a coupling of negative mass dimension needs a scale, hence infinitely many counterterms, hence a truncation. The second is the one this article supplies: a Lagrangian term with more than two derivatives on a bosonic field produces an equation of order greater than two, and Ostrogradsky's theorem then gives an energy unbounded below — so the same ceiling that makes the theory predictive makes it stable, and the two facts are one fact about operator dimension.

The fermions are outside the equivalence, for their dimension: a fermion bilinear with one derivative is dimension four, so the fermion's first-order equation sits at the ceiling and not below it, and the second clause reads "at most two derivatives on a boson and at most one on a fermion". What the equivalence does not say is that the theory is stable: a bounded potential is a separate condition, and the phase's is bounded only on a cone — it says the truncation does not introduce an instability, which is a weaker claim and the one that is true; whether the remaining second-order system has a stable vacuum is the potential article's question, and the two conditions are independent and both needed.

## Five-Sentence Summary

1. The gauge and scalar equations are second order and the fermion's is first order, the difference coming from the fields' dimensions rather than from any inconsistency.
2. On shell the connections contribute $2\times15=30$ data after the Gauss law removes two components per first-class generator, the scalars $16$ and the fermions $16$, totalling $110$.
3. Of the four restored operators only $\operatorname{tr}F^3/\Lambda^2$ raises the order, to third, and it brings Ostrogradsky's ghost.
4. The scalar tower's $\Xi D^4\Xi/\Lambda^2$ is the archetype: dimension six, fourth order, two extra data and a negative-energy mode.
5. Dimension four, renormalisability and equations of order at most two are one condition, and it says the truncation introduces no instability, not that the vacuum is stable.

## One-Sentence Version

The truncation yields two second-order systems and one first-order pair with one hundred and ten on-shell data, and its ceiling is exactly the condition that no restored operator turns an equation third or fourth order and thereby installs an Ostrogradsky ghost.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the three-row master table; the gauge and scalar order arguments; the fermion's square and mass shell; the single-type objection and its answer; the $4\times15=60\to30$ Gauss-law subtraction with the ghost remark; the four-operator tower table; the three harmless exclusions; the $\operatorname{tr}F^3$ derivation and the third-order ghost; the $\Xi D^4\Xi$ archetype; the illustrative-list disclaimer; the three-way equivalence; the fermion clause; the bounded-on-a-cone qualification; and the independence of stability from the ceiling.
