# __The Tree-Level Action Above $M_{\mathrm{VR}}$: Eleven Rows at Loop Order Zero, the Sixteen Tree Masses and the Ratio a Loop Would Spoil (simplified)__

----> <a href="../articles_physics/the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** "Tree level" above $M_{\mathrm{VR}}$ is not a shorter expression but the same expression read as a classical functional, and it fixes three things exactly — eleven rows at their tree values, sixteen masses from two numbers, and the ratio $g_{AAAA}=g_{AAA}^2$ — while one coupling is matched and fourteen constants stay free.

## The Load-Bearing Ideas

### 1. The eleven rows, at their tree values

| row | content | fields | dimension | tree-level role |
|---|---|---|---|---|
| $1$ | $-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | $A$ | $4$ | propagator, $AAA$, $AAAA$ |
| $2$ | $\sum_f\bar\xi_f\bigl(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\xi_f$ | $\xi$ | $4$ | propagator, $\bar\xi A\xi$ |
| $3$ | $\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)$ | $\Xi$ | $4$ | propagator, $A\Xi\Xi$, $AA\Xi\Xi$ |
| $4$ | $-\mu_{\Xi}\operatorname{tr}\Xi^2$ | $\Xi$ | $2+2$ | mass, traceless block |
| $5$ | $-\mu_s\bigl(\operatorname{tr}\Xi\bigr)^2$ | $\Xi$ | $2+2$ | mass, trace direction |
| $6$–$9$ | $-\lambda_1\operatorname{tr}\Xi^4$, $-\lambda_2(\operatorname{tr}\Xi^2)^2$, $-\lambda_3(\operatorname{tr}\Xi)^2\operatorname{tr}\Xi^2$, $-\lambda_4(\operatorname{tr}\Xi)^4$ | $\Xi$ | $4$ | one four-point vertex |
| $10$ | $y_{\alpha\beta}\bar\xi_\alpha\Xi_0\xi_\beta+\text{h.c.}$ | $\xi,\Xi$ | $4$ | $\bar\xi\xi\Xi$, traceless |
| $11$ | $y'_{\alpha\beta}(\operatorname{tr}\Xi)\bar\xi_\alpha\xi_\beta+\text{h.c.}$ | $\xi,\Xi$ | $4$ | $\bar\xi\xi\Xi$, trace |

Rows $4$ and $5$ are the only ones whose operator is below four, and the row is still dimension four because the coefficient carries the deficit — a fact about the potential and not about the cut: a mass term sits at the ceiling rather than under it. One row per kinetic structure and one row per invariant, and no row is a loop: a loop is a correction to a coefficient and to a Green's function, not a monomial the census admitted — so the tree action and the action are the same list of monomials, and a reader who expects the tree action to be shorter has expected a truncation where there is an evaluation.

### 2. What "tree" removes, and why nothing it removes is a row

| correction | its size | where it is computed |
|---|---|---|
| the running of $g_4$, coefficient $b_0=\tfrac{34}{3}$ | $\Delta(1/\alpha_4)=1.804\ln(\mu/M_X)$, which is $57.0$ from $M_X$ to $M_P$ | elsewhere in the corpus |
| the one-loop potential | $(9\lambda_1^2-\tfrac12y^4)/(16\pi^2)$ on $\rho^4\ln\rho^2$ | elsewhere |
| the trace anomaly | proportional to $F_{\imath\jmath}F_{\imath\jmath}$ | elsewhere |
| the zero-point sum | the sum over $62$ degrees of freedom, bosons plus and fermions minus | open; the corpus does not compute it |

All four are numbers and none is a monomial: the running is the coefficient's dependence on a scale, the one-loop potential is the same monomial $\rho^4$ with a logarithm multiplying it, the anomaly is the same row $1$ with a quantum coefficient, and the zero-point sum is a constant — so the tree action is complete as a functional and incomplete as a value. Below $M_{\mathrm{VR}}$ the tree theory and the classical theory are different, one keeping $g=2$ exactly and a frozen coupling and the other the anomalous moment and the running; above $M_{\mathrm{VR}}$ they are one expression read at two orders, and the difference is three computed numbers, because the phase has one coupling and no second coupling whose ratio could define a distinct classical theory.

### 3. Sixteen masses from two numbers

$$
V=\mu_{\Xi}\operatorname{tr}\Xi^2+\mu_s\bigl(\operatorname{tr}\Xi\bigr)^2+\lambda_1\operatorname{tr}\Xi^4+\lambda_2\bigl(\operatorname{tr}\Xi^2\bigr)^2+\lambda_3\bigl(\operatorname{tr}\Xi\bigr)^2\operatorname{tr}\Xi^2+\lambda_4\bigl(\operatorname{tr}\Xi\bigr)^4,
$$

and at $\Xi=0$ only rows $4$ and $5$ survive the expansion, because a quartic monomial has no quadratic term. With $\Xi=\Xi_0+c\,\mathbb{1}$ and $\Xi_0$ traceless, $\operatorname{tr}\Xi^2=\operatorname{tr}\Xi_0^2+4c^2$ and $(\operatorname{tr}\Xi)^2=16c^2$, so $V=\mu_{\Xi}\operatorname{tr}\Xi_0^2+4(\mu_{\Xi}+4\mu_s)c^2+\cdots$ and the masses are $\mu_{\Xi}$ (traceless) and $\mu_{\Xi}+4\mu_s$ (trace).

| projection | count | mass$^2$ | what fixes it |
|---|---|---|---|
| traceless $\Xi_0$ | $15$ | $\mu_{\Xi}$ | row $4$ |
| trace $\mathbb{1}$ | $1$ | $\mu_{\Xi}+4\mu_s$ | rows $4$ and $5$ |

The second mass needs the canonical normalisation and is where a reader loses a factor of two: along the trace the kinetic term is $\operatorname{tr}(\partial\Xi)^2=4(\partial c)^2$, so the canonical field is $\xi=\sqrt8\,c$, and substituting $c^2=\xi^2/8$ gives $\tfrac12(\mu_{\Xi}+4\mu_s)\xi^2$ — the $4$ in $\operatorname{tr}\Xi^2$ cancels between the potential and the kinetic term, and the $4$ that survives is the ratio $16/4$ that $(\operatorname{tr}\Xi)^2$ carries, which is $\operatorname{tr}\mathbb{1}$ computed once. A reader who writes $\mu_{\Xi}+2\mu_s$ has normalised the trace field by $\mathbb{1}/2$ and then read the potential as if it were normalised by $\mathbb{1}/4$, counting the trace's factor once instead of twice.

The degeneracy of the fifteen is a theorem of the quadratic form and not an accident of a basis: at $\mu_s=0$ the quadratic part is invariant under all of $\mathrm{O}(16)$, and the trace term breaks that to $\mathrm{U}(4)$ — so the tree spectrum has two numbers and one unbroken pattern, fifteen equal and one heavier by $4\mu_s$. No vector mass and no fermion mass appear, and the two absences are of different kinds: a vector mass is forbidden by the local shift, a fermion mass declined since the invariant exists and its coefficient is zero — so one sector cannot be massive, one could be and is not, and one is.

### 4. The vertex ratio the group fixes

$$
\tfrac14\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath,\jmath}F_{\imath,\jmath}=\underbrace{\tfrac14\operatorname{tr}(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})^2}_{\text{propagator}}+\underbrace{\tfrac12g_4\operatorname{tr}\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath})[A_{\imath},A_{\jmath}]}_{AAA}+\underbrace{\tfrac14g_4^2\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}\operatorname{tr}[A_{\imath},A_{\jmath}][A_{\imath},A_{\jmath}]}_{AAAA}
$$

The quartic is the square of the commutator, so it exists exactly when the triple does and its strength is fixed once the triple's is — a theory with no triple has no quartic, which is why the case with no force has neither. In numbers: $\mathrm{SU}(4)$ has $\binom{15}{2}=105$ pairs and eighty of them do not commute, the other twenty-five being the Cartan and its orthogonals; and the quartic's realisations are the symmetric pairs, $15\cdot16/2=120$, because the antisymmetric part of the pair is absent from the traces involved.

This is the phase's analogue of $g=2$: in the broken phase a tree relation between the magnetic moment and the charge holds exactly and a loop spoils it, the spoiling being the anomalous moment; here a tree relation between the cubic and the quartic holds exactly and a loop spoils it through the running of the one coupling, since the two vertices carry $g_4$ and $g_4^2$ and the same $\beta$ function moves both. And the scalar's four-point vertex carries four constants and not six: rows $6$–$9$ are four monomials with one external shape, while rows $4$ and $5$ are quadratic and $\partial^4(\mu_{\Xi}\operatorname{tr}\Xi^2)=0$ identically — so the sector's six parameters appear as two on the two-point function and four on the four-point one, and no measurement separates $\lambda_1$ from $\lambda_2$ at this order.

### 5. One matched constant and fourteen free ones

| block | constants | fixed by |
|---|---|---|
| gauge | $g_4$ | matched at $M_X$: $\alpha_4(M_X)=0.058$, hence $g_4^2=4\pi\alpha_4(M_X)$ |
| scalar masses | $\mu_{\Xi}$, $\mu_s$ | free; two numbers, and the sign of each decides a phase |
| quartics | $\lambda_1,\dots,\lambda_4$ | free; boundedness constrains them, nothing fixes them |
| Yukawa | $y$, $y'$ | free as matrices; the tie $y'=\tfrac14y$ is a choice, and it removes six numbers |

The count is $10=1+2+4+3$, and the doubling adds five to make the model's fifteen, and the coupling is an input because a boundary condition is a value and a running is a computation: $\alpha_4(M_X)=0.058$ is read from below $M_{\mathrm{VR}}$, $\alpha_4(M_P)=0.0135$ is then computed, and the two-loop term moves it by about two per cent. The tie is the one place a coefficient is chosen for a reason: writing one matrix $y\,\bar\xi\Xi\xi$ sets $y'=\tfrac14y$, and that is a choice of ledger and not a group-theoretic fact, since $\bar{\mathbf{4}}\otimes\mathbf{4}=\mathbf{15}\oplus\mathbf{1}$ carries two singlets, hence two structures and three numbers — a reader who wants an independent $y'$ is asking for a longer ledger, priced at a row and two parameters.

### 6. What the tree action cannot say

No running: the coupling is a number, so a question about another scale is a question for the one-loop theory, whose answer $b_0=\tfrac{34}{3}$ is precisely the piece the corner removes. No anomaly, and therefore no vacuum source: the classical trace vanishes at the vacuum and the quantum source is the anomaly, which is a loop. No width and no decay: the eight Weyl fields are massless and $\operatorname{tr}\Xi^3$ is set to zero by declaration, so there is no two-body channel and no three-scalar vertex — the stability is structural and not dynamical. No matching beyond the coupling: one number is read from below $M_{\mathrm{VR}}$ and nothing else is, the other fourteen being inputs. And no statement about the vacuum's energy: the zero-point sum is a loop, so the tree vacuum energy is zero by omission and not by cancellation.

The strongest objection — that with fourteen free constants and four omitted corrections the tree action is a template and not a theory — is right about the values and wrong about the content: a template with a fixed spectrum and a fixed ratio between two vertices is a theory with two predictions and fourteen parameters, which is not the same thing as a theory with no predictions. And the error bar is one power of $\alpha_4$: $\alpha_4/\pi=1.85\%$ at $M_X$ and $0.43\%$ at $M_P$, with the corner improving as the energy rises because the phase is asymptotically free — the one place where the above-$M_{\mathrm{VR}}$ reading inverts the below-$M_{\mathrm{VR}}$ one.

## Five-Sentence Summary

1. Tree level above $M_{\mathrm{VR}}$ names an evaluation and not a truncation: the same eleven monomial rows, with rows $4$ and $5$ the only ones of operator dimension two and each carrying a dimension-two coefficient.
2. What it omits is four numbers — the running $57.0$ in $1/\alpha_4$ from $M_X$ to $M_P$, the one-loop potential coefficient $(9\lambda_1^2-\tfrac12y^4)/16\pi^2$, the trace anomaly and the open zero-point sum — none of which is a monomial.
3. The quadratic part gives sixteen masses from two numbers, fifteen at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_s$, the four being $\operatorname{tr}\mathbb{1}$ computed once and not a convention.
4. The curvature's quartic is the triple squared, eighty of one hundred and five pairs not commuting and one hundred and twenty symmetric realisations, the phase's analogue of $g=2$ which a loop spoils through the one $\beta$ function.
5. One coupling is matched at $0.058$ and fourteen constants are free, with five refusals — no running, anomaly, width, further matching or vacuum energy — and an error of $1.85\%$ at $M_X$ falling to $0.43\%$ at $M_P$.

## One-Sentence Version

The tree action above $M_{\mathrm{VR}}$ is the whole action read classically, fixing the spectrum to fifteen equal masses plus one heavier by $4\mu_s$ and the quartic to the triple squared, while omitting four computed numbers and leaving fourteen constants free.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the cross-references to the sibling articles are replaced by "elsewhere".

Kept: the eleven-row table; the dimension-two remark; the evaluation-versus-truncation argument; the four corrections table with $34/3$, $57.0$, the one-loop coefficient and the $62$ degrees of freedom; the completeness-as-functional sentence; the below-VR/above-VR contrast; the potential display; both mass values; the canonical-field derivation with $\xi=\sqrt8c$ and the $16/4$ reading; the $\mathrm{O}(16)$-to-$\mathrm{U}(4)$ breaking; the three mass verdicts; the curvature expansion; the $105$/$80$/$120$ counts; the $g=2$ analogy; the four-not-six constants; the constant-count table with the tie; $0.058$ and $0.0135$; the five refusals; the template objection; and both error percentages.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
