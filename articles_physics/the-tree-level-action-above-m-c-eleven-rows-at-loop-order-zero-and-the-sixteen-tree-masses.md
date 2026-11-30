# __The Tree-Level Action Above $M_{\mathrm{VR}}$: Eleven Rows at Loop Order Zero, the Sixteen Tree Masses and the Ratio a Loop Would Spoil__

----> <a href="../articles_physics_simplified/the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The classical corner above $M_{\mathrm{VR}}$](tree-level-above-m-c-eleven-rows-at-loop-order-zero-and-the-error-alpha-four-over-pi.html) states that the corner deletes no row and carries the error $\alpha_4/\pi$. **Which action does that corner compute with, term by term, what does this action fix exactly, and what does it leave free?**

**The answer.**

$$
\boxed{\;11\ \text{rows at their tree values};\quad 16=15+1\ \text{masses};\quad g_{AAAA}=g_{AAA}^{2};\quad 14\ \text{free constants once } g_{4}\ \text{is matched}.\;}
$$

**Three kinds of statement, and the article separates them.** The **spectrum** is fixed: two numbers produce sixteen masses. The **ratios between vertices** are fixed: the quartic is the square of the triple, and that is the phase's analogue of $g=2$. **The values are not fixed**: one coupling is matched to data below $M_{\mathrm{VR}}$, and fourteen numbers are free.

**The scope.** Above $M_{\mathrm{VR}}$ only. The group is $\mathrm{SU}(4)$, the vacuum is $\Xi=0$, the content is fifteen connections, sixteen Weyl fields and one Hermitian $4\times4$ scalar, and the coefficients are the fifteen of [the complete Lagrangian density](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). **No condensate appears anywhere below**, and no mass is read off an expectation value.

**What this article is not.** It is not [the corner article](tree-level-above-m-c-eleven-rows-at-loop-order-zero-and-the-error-alpha-four-over-pi.html) again. That article says what the cut costs; **this one writes the object the cut acts on and reads its content out**: the rows at their tree values, the quadratic form and its sixteen eigenvalues, and the one relation between two vertices that the tree theory fixes and a loop moves.

**The received letters, recorded once.** The literature writes the canonical scalar φ; this article writes $\xi$.

## The Eleven Rows, at Their Tree Values

**"Tree level" is not a shorter expression.** It is the same expression, read as a classical functional: no loop has been evaluated, so every coefficient stands at the value the ledger gives it and nothing is shifted. **The action is therefore the whole action**, and the phrase "the theory at tree level" names an evaluation and not a truncation.

| row | content | fields | dimension | tree-level role |
|---|---|---|---|---|
| $1$ | $-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | $A$ | $4$ | propagator, $AAA$, $AAAA$ |
| $2$ | $\sum_{f}\bar\xi_{f}\bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\bigr)\xi_{f}$ | $\xi$ | $4$ | propagator, $\bar\xi A\xi$ |
| $3$ | $\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)$ | $\Xi$ | $4$ | propagator, $A\Xi\Xi$, $AA\Xi\Xi$ |
| $4$ | $-\mu_{\Xi}\operatorname{tr}\Xi^{2}$ | $\Xi$ | $2+2$ | mass, traceless block |
| $5$ | $-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}$ | $\Xi$ | $2+2$ | mass, trace direction |
| $6$–$9$ | $-\lambda_{1}\operatorname{tr}\Xi^{4}$, $-\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}$, $-\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$, $-\lambda_{4}(\operatorname{tr}\Xi)^{4}$ | $\Xi$ | $4$ | one four-point vertex |
| $10$ | $y_{\alpha\beta}\bar\xi_{\alpha}\Xi_{0}\xi_{\beta}+\text{h.c.}$ | $\xi,\Xi$ | $4$ | $\bar\xi\xi\Xi$, traceless |
| $11$ | $y'_{\alpha\beta}(\operatorname{tr}\Xi)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.}$ | $\xi,\Xi$ | $4$ | $\bar\xi\xi\Xi$, trace |

**Rows $4$ and $5$ are the only ones whose operator is below four**, and the row is still dimension four because the coefficient carries the deficit. **That is a fact about the potential and not about the cut**: a mass term sits at the ceiling rather than under it, which is the point [the derivative cut](the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html) makes about ceilings.

**One row per kinetic structure and one row per invariant, and no row is a loop.** A loop is a correction to a coefficient and to a Green's function; it is not a monomial the census admitted. **So the tree action and the action are the same list of monomials**, and a reader who expects the tree action to be shorter has expected a truncation where there is an evaluation.

## What "Tree" Removes, and Why Nothing It Removes Is a Row

**Three corrections and one sum, and each is computed elsewhere and none is a term.**

| correction | its size | where it is computed |
|---|---|---|
| the running of $g_{4}$, coefficient $b_{0}=\tfrac{26}{3}$ | $\Delta(1/\alpha_{4})=1.379\ln(\mu/M_X)$, which is $43.6$ from $M_X$ to $M_{P}$ | [the coupling](the-primordial-coupling.html) |
| the one-loop potential | $(9\lambda_{1}^{2}-\tfrac12y^{4})/(16\pi^{2})$ on $\rho^{4}\ln\rho^{2}$ | [the one-loop potential](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html) |
| the trace anomaly | proportional to $F_{\imath\jmath}F_{\imath\jmath}$ | [the primordial vacuum](the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html) |
| the zero-point sum | the sum over $78$ degrees of freedom, bosons plus and fermions minus | open; the corpus does not compute it |

**All four are numbers and none is a monomial.** The running is the coefficient's dependence on a scale; the one-loop potential is the same monomial $\rho^{4}$ with a logarithm multiplying it; the anomaly is the same row $1$ with a quantum coefficient; the zero-point sum is a constant. **So the tree action is complete as a functional and incomplete as a value**, and that sentence is the whole difference between this article and the corner's.

**The sharpest way to say it is a comparison.** Below $M_{\mathrm{VR}}$ the tree theory and the classical theory are different: one keeps $g=2$ exactly and a frozen coupling, the other keeps the anomalous moment and the running. **Above $M_{\mathrm{VR}}$ they are one expression read at two orders**, and the difference is three computed numbers. **The reason is that the phase has one coupling**: there is no second coupling whose ratio could define a distinct classical theory.

## The Quadratic Part: Sixteen Masses From Two Numbers

**The potential, and the factor of four that is not a convention.**

$$
V=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}.
$$

**At $\Xi=0$ only rows $4$ and $5$ survive the expansion**, because a quartic monomial has no quadratic term. **Write $\Xi=\Xi_{0}+c\,\mathbb 1$ with $\Xi_{0}$ traceless.** Then $\operatorname{tr}\Xi^{2}=\operatorname{tr}\Xi_{0}^{2}+4c^{2}$ and $(\operatorname{tr}\Xi)^{2}=16c^{2}$, so

$$
V=\mu_{\Xi}\operatorname{tr}\Xi_{0}^{2}+4\bigl(\mu_{\Xi}+4\mu_{s}\bigr)c^{2}+\cdots,
\qquad\Longrightarrow\qquad
m^{2}_{\text{traceless}}=\mu_{\Xi},\quad m^{2}_{\text{trace}}=\mu_{\Xi}+4\mu_{s}.
$$

**The second equality needs the canonical normalisation and it is where a reader loses a factor of two.** Along the trace the kinetic term is $\operatorname{tr}(\partial\Xi)^{2}=4(\partial c)^{2}$, so the canonical field is the one with $\tfrac12(\partial\xi)^{2}=4(\partial c)^{2}$, i.e. $\xi=\sqrt8\,c$; substituting $c^{2}=\xi^{2}/8$ into $V$ gives $\tfrac12(\mu_{\Xi}+4\mu_{s})\xi^{2}$. **The $4$ in $\operatorname{tr}\Xi^{2}$ cancels between the potential and the kinetic term, and the $4$ that survives is the ratio $16/4$ that $(\operatorname{tr}\Xi)^{2}$ carries**, which is $\operatorname{tr}\mathbb 1$ computed once. **A reader who writes $\mu_{\Xi}+2\mu_{s}$ has normalised the trace field by $\mathbb 1/2$ and then read the potential as if it had been normalised by $\mathbb 1/4$**, counting the trace's factor once instead of twice.

| projection | count | mass$^{2}$ | what fixes it |
|---|---|---|---|
| traceless $\Xi_{0}$ | $15$ | $\mu_{\Xi}$ | row $4$ |
| trace $\mathbb 1$ | $1$ | $\mu_{\Xi}+4\mu_{s}$ | rows $4$ and $5$ |

**The normalisation is canonical and that is why the Hessian is the mass.** With $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ the fifteen traceless directions are already canonical, and the sixteenth is named so that its kinetic term is $\tfrac12(\partial\chi_{16})^{2}$; **in that basis no factor of two enters between the Hessian and the mass**. **This is [the potential article](the-primordial-potential-one-symmetric-minimum-above-m-c.html)'s computation and it is quoted, not redone.**

**The degeneracy of the fifteen is a theorem of the quadratic form and not an accident of a basis.** At $\mu_{s}=0$ the quadratic part is invariant under all of $\mathrm{O}(16)$; the trace term breaks that to $\mathrm{U}(4)$. **So the phase's tree spectrum has two numbers and one unbroken pattern**: fifteen equal, one heavier by $4\mu_{s}$.

**No vector mass and no fermion mass appear, and the two absences are of different kinds.** A vector mass is forbidden by the local shift; a fermion mass is declined, since the invariant exists and its coefficient is zero. **The tree action therefore has one sector that cannot be massive, one that could be and is not, and one that is** — the three verdicts of [the mass content](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html).

## The Vertex Ratio the Group Fixes

**The curvature expands into a propagator, a triple and a quartic, and the quartic's strength is the triple's squared.**

$$
\tfrac14\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath,\jmath}F_{\imath,\jmath}
=\underbrace{\tfrac14\operatorname{tr}(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})^{2}}_{\text{propagator}}
+\underbrace{\tfrac12g_{4}\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})[A_{\imath},A_{\jmath}]}_{AAA}
+\underbrace{\tfrac14g_{4}^{2}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\operatorname{tr}[A_{\imath},A_{\jmath}][A_{\imath},A_{\jmath}]}_{AAAA}.
$$

**The quartic is the square of the commutator, so it exists exactly when the triple does and its strength is fixed once the triple's is.** A theory with no triple has no quartic; that is why the case with no force has neither, and why the abelian factor below $M_{\mathrm{VR}}$ has neither.

**In numbers: eighty nonzero brackets of a hundred and five pairs, and a hundred and twenty symmetric pairs.** $\mathrm{SU}(4)$ has $\binom{15}{2}=105$ pairs and eighty of them do not commute; the other twenty-five are the Cartan and its orthogonals. **The quartic's realisations are the symmetric pairs**, $15\cdot16/2=120$, because the antisymmetric part of the pair is absent from $\operatorname{tr}[A_{a},\Xi]^{\dagger}[A_{b},\Xi]$ and from the trace of a product of two commutators.

**This is the phase's analogue of $g=2$.** In the broken phase a tree relation between two quantities — the magnetic moment and the charge — holds exactly and a loop spoils it, and the spoiling is the anomalous moment. **Here a tree relation between the cubic and the quartic holds exactly and a loop spoils it through the running of the one coupling**, since the two vertices carry $g_{4}$ and $g_{4}^{2}$ and the same $\beta$ function moves both. **The corner keeps the unspoiled value; that is what tree level buys.**

**The scalar's four-point vertex carries four constants and not six.** Rows $6$–$9$ are four monomials with one external shape, so the amplitude is $\lambda_{1}\mathcal{O}_{1}+\dots+\lambda_{4}\mathcal{O}_{4}$ on four external legs; rows $4$ and $5$ are quadratic and $\partial^{4}(\mu_{\Xi}\operatorname{tr}\Xi^{2})=0$ identically. **So the sector's six parameters appear as two on the two-point function and four on the four-point one**, and no measurement separates $\lambda_{1}$ from $\lambda_{2}$ at this order.

## The Coupling as Input, and the Fourteen Numbers That Are Not

**One constant is matched and fourteen are free, and the count is $15=1+2+4+8$.**

| block | constants | fixed by |
|---|---|---|
| gauge | $g_{4}$ | matched at $M_X$: $\alpha_{4}(M_X)=0.058$, hence $g_{4}^{2}=4\pi\alpha_{4}(M_X)$ |
| scalar masses | $\mu_{\Xi}$, $\mu_{s}$ | free; two numbers, and the sign of each decides a phase |
| quartics | $\lambda_{1},\dots,\lambda_{4}$ | free; boundedness constrains them, nothing fixes them |
| Yukawa | $y$, $y'$ | free as matrices; the tie $y'=\tfrac14y$ is a choice, and it removes six numbers |

**The coupling is an input because a boundary condition is a value and a running is a computation.** $\alpha_{4}(M_X)=0.058$ is read from below $M_{\mathrm{VR}}$; $\alpha_{4}(M_{P})=0.0165$ is then computed, and the two-loop term moves it by about two per cent. **So the tree action has one measured number and fourteen free ones**, counting the Yukawa block untied; the tie below reduces the fourteen to eight, and all of them are free in the honest sense: no equation of the phase determines them.

**The tie is worth its own sentence, because it is the one place a coefficient is chosen for a reason.** Writing one matrix $y\,\bar\xi\Xi\xi$ sets $y'=\tfrac14y$, and the tie is a choice of ledger and not a group-theoretic fact: the product $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$ carries two singlets, hence two matrices and eight numbers. **A reader who wants an independent $y'$ is asking for a longer ledger, and the census prices it at a row and six parameters.**

## What the Tree Action Cannot Say

**Five refusals, and each is a value the action does not carry.**

**No running.** The coupling is a number. **A question about the phase at another scale is a question for the one-loop theory**, and the corpus's answer, $b_{0}=\tfrac{26}{3}$, is precisely the piece the corner removes.

**No anomaly, and therefore no vacuum source.** The classical trace of the stress vanishes at the vacuum, and the quantum source is the anomaly, which is a loop.

**No width and no decay.** The sixteen Weyl fields are massless and the cubic $\operatorname{tr}\Xi^{3}$ is set to zero by declaration, so there is no two-body channel and no three-scalar vertex. **The stability is structural and not dynamical.**

**No matching beyond the coupling.** One number is read from below $M_{\mathrm{VR}}$ and nothing else is: the other fourteen are inputs, and a tree-level statement about them would need a measurement that does not exist yet.

**No statement about the vacuum's energy.** The zero-point sum is a loop, so the tree vacuum energy is zero by omission and not by cancellation.

**The strongest objection.** *If fourteen constants are free and four corrections are omitted, the tree action is a template and not a theory.* **The objection is right about the values and wrong about the content**, and the reply is the two exact statements above: the spectrum and the vertex ratio. **A template with a fixed spectrum and a fixed ratio between two vertices is a theory with two predictions and fourteen parameters**, which is not the same thing as a theory with no predictions.

**The error bar, in one line.** The neglected correction is one power of $\alpha_{4}$, giving $\alpha_{4}/\pi=1.85\%$ at $M_X$ and $0.53\%$ at $M_{P}$, **and the corner improves as the energy rises because the phase is asymptotically free** — the one place where the above-$M_{\mathrm{VR}}$ reading inverts the below-$M_{\mathrm{VR}}$ one.

## Checks

1. $15=1+2+4+8$: one coupling, two masses, four quartics, eight Yukawa numbers.
2. $11$ rows, and rows $4$ and $5$ are the only ones of operator dimension two, each with a coefficient of dimension two.
3. $\operatorname{tr}\Xi^{2}=\operatorname{tr}\Xi_{0}^{2}+4c^{2}$ and $(\operatorname{tr}\Xi)^{2}=16c^{2}$ with $\Xi=\Xi_{0}+c\,\mathbb 1$; the canonical field is $\xi=\sqrt8\,c$, and the trace's mass is $\mu_{\Xi}+4\mu_{s}$ and not $\mu_{\Xi}+2\mu_{s}$.
4. The $4$ in $\operatorname{tr}\Xi^{2}$ cancels between the potential and the kinetic term; the $4$ that survives is the ratio $16/4$, which is $\operatorname{tr}\mathbb 1$.
5. $\binom{15}{2}=105$ pairs, $80$ nonzero, $25$ zero.
6. $15\cdot16/2=120$ symmetric pairs, which is the count of the quartic's realisations and of $AA\Xi\Xi$.
7. $\alpha_{4}/\pi=0.058/\pi=1.85\%$ and $0.0165/\pi=0.53\%$.
8. $1/0.058=17.24$ and $1/0.0165=60.61$, and the running between them is $43.6$, which is $1.379\ln(M_{P}/M_X)$ as [the coupling](the-primordial-coupling.html) states it.
9. The quadratic form at the origin has rank $16$ for $\mu_{\Xi}>0$, so all sixteen components are massive and none is eaten.
10. $6-2=4$: the potential's six constants appear as two two-point numbers and four four-point numbers.

## Summary

**The tree action is the whole action read as a classical functional**, and what it deletes is four corrections that are not rows: the running, the one-loop potential, the trace anomaly and the zero-point sum. **Everything else is unchanged**, which is why the corner toggles nothing in the display.

**It fixes two statements exactly.** The quadratic form gives sixteen masses from two numbers, fifteen at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_{s}$, with the four equal to $\operatorname{tr}\mathbb 1$ produced twice. **And the quartic is the square of the triple**, the phase's analogue of $g=2$: a relation between two vertices that the tree theory fixes and a loop spoils through the running of one coupling.

**It fixes no values.** One coupling is matched below $M_{\mathrm{VR}}$ and fourteen of the untied fifteen are free; the tie $y'=\tfrac14y$ is a choice of ledger that removes six of the eight Yukawa numbers and leaves eight free in all. **The error bar is $\alpha_{4}/\pi$**, $1.85\%$ at $M_X$ and $0.53\%$ at $M_{P}$, and it shrinks as the energy rises.

## Summary of Notation

| symbol | meaning |
|---|---|
| tree level above $M_{\mathrm{VR}}$ | the eleven rows read as a classical functional, with every loop correction set to zero |
| $g_{4}$ | the one coupling, matched at $M_X$ by $\alpha_{4}=0.058$ |
| $\mu_{\Xi}$, $\mu_{s}$ | the two masses: $\mu_{\Xi}$ on the fifteen traceless, $\mu_{\Xi}+4\mu_{s}$ on the trace |
| $\lambda_{1}$–$\lambda_{4}$ | the four quartics, one amplitude on the scalar's four-point vertex |
| $y$, $y'$ | the two Yukawa matrices, eight real numbers, tied by $y'=\tfrac14y$ |
| $g_{AAA}$, $g_{AAAA}$ | the cubic and quartic gauge vertices, related by $g_{AAAA}=g_{AAA}^{2}$ |
| $\alpha_{4}/\pi$ | the corner's error bar: $1.85\%$ at $M_X$, $0.53\%$ at $M_{P}$ |

## Further Reading

- [Tree Level Above $M_{\mathrm{VR}}$](tree-level-above-m-c-eleven-rows-at-loop-order-zero-and-the-error-alpha-four-over-pi.html). The corner this action is read in, and its error bar.
- [The Complete Lagrangian Density of the Primordial Model](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The eleven rows as written.
- [The Mass Content Above $M_{\mathrm{VR}}$](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). Why one sector cannot be massive, one is not, and one is.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The quadratic form's two blocks and the branch structure.
- [The Primordial Coupling](the-primordial-coupling.html). $b_{0}=\tfrac{26}{3}$ and the running the corner deletes.
- [Classical Relativity: The Corner with No Quanta](classical-relativity-the-corner-with-no-quanta.html). The same move below $M_{\mathrm{VR}}$.
