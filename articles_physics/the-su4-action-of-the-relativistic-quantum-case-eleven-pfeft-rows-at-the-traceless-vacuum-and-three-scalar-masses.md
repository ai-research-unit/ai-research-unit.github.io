# __The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case: Eleven PMEFT Rows at the Traceless Vacuum and Three Scalar Masses__

----> <a href="../articles_physics_simplified/the-su4-action-of-the-relativistic-quantum-case-eleven-pfeft-rows-at-the-traceless-vacuum-and-three-scalar-masses_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) writes the whole Lagrangian of the phase once: eleven rows, seven vertex types, fifteen constants, plus a fixing, its ghosts and a vacuum angle outside the count. The case read here — the primordial rung at full relativistic quantum status, with neither the non-relativistic nor the classical limit taken — needs one thing from that article: **which Lagrangian does it use, and what of the general expression survives into it?**

**The answer, in one sentence.** It uses the PMEFT expression **unchanged** — the same eleven rows, the same six scalar coefficients, the same six monomials, the same one $g_{4}$ — and what differs is not the Lagrangian but three things around it: **the vacuum** ($\langle\Xi\rangle=\operatorname{diag}(v,v,v,-3v)$ rather than $0$), **the Yukawa tie** ($y'=\tfrac14y$, which PMEFT itself declares and prices), and **the chart** (the polar decomposition of $\Xi$, which is an exact change of variables and not a restriction).

**So nothing at dimension four is dropped and no coefficient is set to zero.** The word for the relation is not *truncation* but *evaluation*: one expression, read at one point of field space and in one set of variables. The distinction is worth a section of its own (§*What Is Chosen and What Is Dropped*), because a reader who meets the fluid equations first will reasonably assume a model was cut down to produce them, and no model was.

**Why this case belongs under *Relativistic Quantum Theory*.** The eight matter rungs and the primordial rung are read four times in the corpus, once per choice of the two limits: relativistic or not, quantum or not. **This case takes neither limit.** **No $c\to\infty$**: the covariant derivative keeps all four indices with $\varepsilon_{\imath\jmath}=(1,-1,-1,-1)$, nothing is reduced to a Galilean or instantaneous form, and the flow's equation stays second order. **No classical limit**: the sixteen Weyl fields remain fields in the action rather than sources for one, and the condensate remains a sixteen-component matrix field rather than a point on its vacuum manifold, so the four labels are read off a matrix and not off a trajectory. **That is what the band's name asserts, and nothing more**: the two limits are named by their absence, not by a derivation.

**What this article does not do.** It does not re-derive the expression — [the assembly](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) does that — and it does not derive the fluid equations. **It fixes the Lagrangian, states what was chosen, and gives the one number that the choice produces**: the scalar mass content of the same six coefficients at the vacuum.

## The Expression, Row by Row

**The action, and it is the PMEFT display with one notational change.** With $\Xi$ the Hermitian $4\times4$ scalar, $\xi_{f}$ the sixteen Weyl fields and one covariant derivative,

$$
\mathcal{L}
=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}
+\sum_{f=1}^{16}\bar\xi_{f}\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\Bigr)\xi_{f}
+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi)
+\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}}+\mathcal{L}_{\mathrm{Yuk}} ,
$$

with $D_{\imath}=\partial_{\imath}-ig_{4}\sum_{a}A_{a,\imath}t_{a}$ and $D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}[A_{\imath},\Xi]$. **The change is one of bundling: seven printed terms here against eleven counted rows there**, and the compression is the potential's, whose six monomials arrive as one $-V$.

**The correspondence, and every row is accounted for.**

| PMEFT row | what it is | in this case | equal? |
| --- | --- | --- | --- |
| $1$ | $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ | the same term | identical |
| $2$ | the sixteen's kinetic term | the same term | identical |
| $3$ | $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ | the same term | identical |
| $4$–$9$ | the six scalar monomials | $-\,V(\Xi)$ | identical |
| $10$, $11$ | $y\,\bar\xi\Xi_{0}\xi$ and $y'(\operatorname{tr}\Xi)\bar\xi\xi$ | $y'=\tfrac14y$ | the tie |
| gf | $-\tfrac{1}{2\zeta}(\partial_{\imath}A_{a,\imath})^{2}$ | the same term | identical |
| gh | $-\partial_{\imath}\bar c_{a}D_{\imath}c_{a}$ | the same term | identical |
| $\theta_{4}$ | no row; total derivative | a parameter | identical |

**Six of the eight entries are identical, the seventh is a declared equality, and the eighth carries no row in either expression.** So there is nothing that differs in the seven, and nothing to compare in the eighth. **A display that differed in a coefficient would show it here**, and none does.

### The sign of the potential

**The one place a careless reader sees a difference and there is none.** PMEFT prints rows $4$–$9$ with a minus, as Lagrangian rows; this article and the fluid one print $V$ with a plus, as a potential:

$$
-V=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}
+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}.
$$

**The six coefficients and the six monomials are PMEFT's, term for term; only the overall sign is absorbed.** The reason to absorb it is that the chart wants $V$ as a function to differentiate — its Hessian is the mass matrix and its gradient is the pressure — whereas the action wants it as a row to vary. **Both are the same object.**

### The rows outside the count

**The fixing and the ghosts are carried, and that is a choice with a content.** PMEFT carries them because a phase with no vacuum has no physical field basis and therefore cannot be written in unitary gauge; [the broken-phase expression](the-complete-lagrangian-density-of-the-standard-model-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html) omits them because a broken phase has one. **This case stands at a vacuum and keeps them anyway**, and §*The Two Complete Expressions and the One That Is Missing* says why that is legitimate and what it costs.

**$\theta_{4}$ is a parameter here as it is there.** Every invariant it multiplies is a total derivative, so the fourth census condition removed it before the row count began. In the chart it is the flow's helicity and it enters no equation of motion; the fluid article's §*The Helicity Term* states the qualification that its integral is quantised under standard boundary conditions and normalisation.

## What Is Chosen, and What Is Dropped

**Four choices, and the difference between a choice and a truncation is the whole of this section.** A truncation deletes a term; a choice fixes a value, a point of field space, or a set of variables. **Only the first can change a prediction, and none of these four is of the first kind.**

| | PMEFT | this case | kind |
| --- | --- | --- | --- |
| vacuum | $\langle\Xi\rangle=0$ | $\langle\Xi\rangle=\operatorname{diag}(v,v,v,-3v)$ | a point of field space |
| Yukawa | two structures, $y$ and $y'$ | the tie $y'=\tfrac14y$ | a value |
| variables | $\Xi$ and $A_{\imath}$ | the polar chart | a reparametrisation |
| gauge | covariant | covariant | the same |

**No row is deleted and no coefficient is set to zero.** The three choices that are not the gauge are made inside the expression, and the expression is the same expression after each.

### The two vacua, and the trace that does not matter

**PMEFT is written at the symmetric minimum.** $\mu_{\Xi}>0$ and $\mu_{s}>0$ put $\langle\Xi\rangle=0$, the group is exact and all fifteen directions are massless. **That is the phase above $M_{\mathrm{VR}}$, and it is the phase in which the eleven rows are counted**, because a row's coefficient is a parameter of the action and not of a vacuum.

**The broken branch is not simply the other sign of $\mu_{\Xi}$.** [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html) shows that with the trace held near the origin the declared vacuum $\operatorname{diag}(-3,1,1,1)$ is the minimum in the branch $\lambda_{1}<0$, while the even split is the minimum in the branch $\lambda_{1}>0$. **So the shape is one sign and the trace is another**, and the case read here is the branch the corpus declares: $\lambda_{1}<0$, and the eigenvalues ordered so that the vacuum is $P_{0}=\operatorname{diag}(v,v,v,-3v)$.

**The exact minimum carries a small trace, and this is where the honest caveat belongs.** For the declared shape $\operatorname{tr}\Xi_{0}^{3}=-24v^{3}\neq0$, so $\operatorname{tr}\Xi=0$ is stationary only if $\lambda_{1}=0$ — which the branch forbids — and the trace settles at $c=-2\lambda_{1}\langle\operatorname{tr}\Xi_{0}^{3}\rangle/B$, with $B$ the $c^{2}$ coefficient of the primordial potential's expansion. **The shift is $c\,\mathbb 1$: it adds the same number to all four eigenvalues.** Every splitting $\rho_{k}-\rho_{l}$, every weight $(\rho_{k}-\rho_{l})^{2}$, every degeneracy and therefore the whole eaten/heavy partition are **exactly unchanged** by it, and only the absolute labels move.

**That is why the chart may be written on the traceless slice.** The fluid article evaluates at $P_{0}=\operatorname{diag}(v,v,v,-3v)$, which is the traceless slice of a minimum that carries $c\neq0$; the slice is not the minimum, but every number the chart extracts from the eigenvalues is a difference of two of them, and the difference does not see $c$. **What the slice does lose is the trace direction's own mass**, which is the primordial potential's and not the chart's.

### The tie

**PMEFT writes rows $10$ and $11$ as two structures and one vertex type**, and states that writing one matrix $y\,\bar\xi\Xi\xi$ sets $y'=\tfrac14y$. **The tie is a choice of coefficient and not a group-theoretic fact** — [the Yukawa block](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html) prices it as eight numbers against two — and this case inherits it. The reason is not that the tie is forced but that **nothing in the relativistic quantum reading depends on it**: rows $10$ and $11$ fix fermion masses, and no fluid object of this case is a fermion mass. The labels are the condensate's, and the source reaches the equation of motion only through the current $j_{a,\jmath}$, which the Yukawa rows do not touch. **So the tie is carried for consistency with PMEFT and is inert here.**

### The chart

**The polar decomposition $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ is a reparametrisation of the sixteen real components**, $P=\operatorname{diag}(\rho_{1},\dots,\rho_{4})$ and $U_{\mathrm{frm}}\in\mathrm{U}(4)$, and the fibration is $16=4+12$: four eigenvalue labels and twelve frame parameters. **Nothing is projected out and no parameter is fixed**; the Jacobian of the change is nonzero wherever the eigenvalues are distinct, and its vanishing at a crossing is the degeneracy the chart reports rather than a failure it introduces.

**The reparametrisation is where the fluid content comes from**, and it is worth naming what each object of the chart is in the expression: the labels are the diagonal of $P$ and carry row $3$'s gradient terms; the frame's covariant logarithmic derivative $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ is the same row $3$ written in the frame's variables; the equation of state is $V$ of the labels, rows $4$–$9$; and the vorticity is the curvature of rows $1$. **Four fluid objects, four rows or groups of rows, and no new term anywhere.**

## What Neither Expression Contains

**A comparison of two expressions has to say what both omit, or the reader will read the omissions as this case's.**

**No term above dimension four.** No $F^{3}$, no Pauli term, no four-fermion term. **The cut belongs to the census rule and applies to PMEFT and to this case alike**; [the boundary](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html) prices the first three.

**No bare fermion mass.** It is invariant and admissible, and PMEFT declares it zero, so the condensate is the one source of fermion mass in either expression.

**No vector mass.** It is forbidden and not declined: a mass term for a connection in the adjoint of a simple group is not invariant. **The fifteen stay massless in the expression and become nine and six only at the vacuum** — which is this case's content and not a row's.

**No cubic and no fifth quartic.** $\operatorname{tr}\Xi^{3}$ and $\operatorname{tr}\Xi^{3}\operatorname{tr}\Xi$ are invariant and allowed, and both are outside the six-term truncation that PMEFT declares. **That truncation is PMEFT's and is inherited unchanged**; this case adds no monomial and removes none, and the Hessian below is the Hessian of the same six terms.

**No scale.** $\mu_{\Xi}$ is a coefficient and not a vacuum expectation, $M_{\mathrm{VR}}$ enters neither expression, and $v$ is a property of the vacuum rather than of a coefficient.

## The Mass Content of the Same Six Coefficients

**One number follows from the choice of vacuum, and it is the only place this case departs from PMEFT's silence.** Above $M_{\mathrm{VR}}$ all sixteen scalar components are degenerate at $\mu_{\Xi}$ because the vacuum is the origin. At $P_{0}$ the six coefficients produce a spectrum, and the Hessian $\partial^{2}V/\partial\rho_{k}\partial\rho_{l}$ at $P_{0}$ is the matrix:

$$
h_{44}=2\bigl(54\lambda_{1}+60\lambda_{2}+12\lambda_{3}\bigr)v^{2}+2\mu_{s}+2\mu_{\Xi},
$$

$$
h_{4\Sigma}=2\sqrt{3}\,\bigl(\mu_{s}+12\lambda_{3}v^{2}-12\lambda_{2}v^{2}\bigr),
\qquad
h_{\Sigma\Sigma}=2\bigl(6\lambda_{1}+36\lambda_{2}+36\lambda_{3}\bigr)v^{2}+6\mu_{s}+2\mu_{\Xi},
$$

with $\Sigma=e_{1}+e_{2}+e_{3}$ and the two remaining directions — the redistributions of the equal three at fixed sum — degenerate at

$$
\mu^{2}=2\bigl(6\lambda_{1}+24\lambda_{2}\bigr)v^{2}+2\mu_{\Xi}.
$$

**Three distinct masses, one of them doubly degenerate, and one mixing angle: four numbers from six coefficients.** $\lambda_{4}$ does not reach the Hessian at a traceless $P_{0}$, its second derivative carrying $(\operatorname{tr}\Xi)^{2}$; and $\mu_{s}$ and $\lambda_{3}$ reach it only through the single combination $\mu_{s}+12\lambda_{3}v^{2}$. **Four numbers, then, and exactly what three masses and one angle can hold.**

**Two things this is not.** It is not the vector spectrum: the six heavy vectors' masses are $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ and come from row $3$'s weight, not from the Hessian. And it is not a prediction: the six coefficients are free, and the statement is which combinations of them the vacuum can see. **[The fluid article](su4-fluid-equations-from-the-primordial-action.html)'s Appendix B derives the block symbolically in this basis**, and the derivation is not repeated here.

## The Two Complete Expressions and the One That Is Missing

**The corpus writes *complete at dimension four* twice, and neither time for this phase.** [PMEFT's](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html) is the unbroken $\mathrm{SU}(4)$ expression, covariant gauge, eleven rows plus a fixing, ghosts and a vacuum angle. [The Standard Model's](the-complete-lagrangian-density-of-the-standard-model-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html) is the broken phase at the bottom of the ladder, unitary gauge, forty-seven rows with the two vector masses outside and no fixing or ghosts. **The phase between them — $\mathrm{SU}(4)$ broken at $M_{\mathrm{VR}}$, above the restructuring — has no complete-expression article**, and this case is read from the PMEFT expression instead.

**That is legitimate, and the reason is the one this article has been making.** An action does not depend on the vacuum: the eleven rows are the same functional at every configuration of the fields, and a vacuum is a point at which one evaluates it. **What a vacuum does change is which gauge is usable.** A broken phase admits unitary gauge, and [the corpus says so explicitly](the-complete-lagrangian-density-of-the-standard-model-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html) — the choice is available below $M_{\mathrm{VR}}$ and not above it, because only a broken phase has a field basis in which the Goldstones are eaten. **Choosing the covariant form anyway** is what a calculation of a dynamical flow wants, since the chart's velocity is a covariant object and a gauge-fixed frame would freeze it.

**The price is stated, not hidden.** The fixing brings one parameter $\zeta$ that cancels from every observable, and the ghosts bring a sector that belongs to $\zeta$'s row and not to the eleven. **Both are declared fluid-empty**: the chart reads the connection's curvature and the condensate's flow, and neither is a ghost. **So the expression this case uses is the PMEFT display with $\zeta$ and the ghosts present and unused**, which is exactly what "complete at dimension four, in covariant gauge" means.

## Summary

**This case uses the PMEFT Lagrangian unchanged**: eleven rows, seven vertex types, fifteen constants, plus the fixing, the ghosts and the vacuum angle, with the six scalar monomials printed as $-V$. **Six of the eight ledger entries are identical, one is PMEFT's own declared tie $y'=\tfrac14y$, and one carries no row in either expression.** No coefficient is set to zero, no monomial is dropped, and no term above dimension four is either present or removed — those absences are PMEFT's and are inherited.

**What differs is a point of field space, a value and a set of variables.** The vacuum is the traceless slice of the branch $\lambda_{1}<0$, $\langle\Xi\rangle=\operatorname{diag}(v,v,v,-3v)$, whose exact minimum carries a trace shift $c\,\mathbb 1$ that moves no splitting; the Yukawa is tied; and the variables are the polar chart, an exact reparametrisation with $16=4+12$.

**One number comes out of the choice**: the Hessian of the same six coefficients at that vacuum gives three distinct scalar masses, one doubly degenerate, and one mixing angle — four numbers, because $\lambda_{4}$ is invisible at a traceless vacuum and $\mu_{s}$ and $\lambda_{3}$ enter only as $\mu_{s}+12\lambda_{3}v^{2}$. **The vector masses are not among them**: those are $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ and belong to row $3$'s weight.

**The gauge is covariant although the phase is broken**, because the chart's velocity is a covariant object; the price is $\zeta$ and the ghosts, one parameter and one sector, both declared fluid-empty.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal{L}$ | the PMEFT expression, used unchanged; eleven rows plus fixing, ghosts and $\theta_{4}$ |
| $\Xi$ | the Hermitian $4\times4$ scalar, sixteen real components |
| $P=\operatorname{diag}(\rho_{k})$ | the eigenvalue matrix; the $\rho_{k}$ are signed eigenvalue labels, densities only on a $P\ge0$ branch |
| $U_{\mathrm{frm}}$ | the frame of the polar decomposition; twelve physical parameters |
| $v$ | the vacuum scale: $P_{0}=\operatorname{diag}(v,v,v,-3v)$ |
| $c$ | the trace shift of the exact minimum, $c\,\mathbb 1$; invisible to every splitting |
| $\zeta$ | the gauge parameter of the fixing; cancels from observables, fluid-empty |
| $\theta_{4}$ | the vacuum angle; total derivative, no row, no equation of motion |
| $\mu^{2}$ | the doubly degenerate Hessian eigenvalue at $P_{0}$, $2(6\lambda_{1}+24\lambda_{2})v^{2}+2\mu_{\Xi}$ |
| $h_{44}$, $h_{4\Sigma}$, $h_{\Sigma\Sigma}$ | the $2\times2$ Hessian block on the distinguished label and $\Sigma=e_{1}+e_{2}+e_{3}$ |

## Further Reading

- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The eleven rows, the seven types and the fifteen constants that this case uses unchanged.
- [The Census Above $M_{\mathrm{VR}}$](the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html). The ladder that produces the eleven, and the row numbering used above.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The two signs — the shape's and the trace's — and the trace shift $c$ that the traceless slice omits.
- [The Boundary of the List Above $M_{\mathrm{VR}}$](the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html). The cubics, the fifth quartic and $\theta_{4}$: what both expressions leave out.
- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action](su4-fluid-equations-from-the-primordial-action.html). The chart this Lagrangian is read in, the fifteen vorticities, and the symbolic Hessian of Appendix B.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model-forty-seven-terms-fifty-three-vertices-twenty-blocks-and-nineteen-parameters.html). The other complete expression, in unitary gauge, and why that gauge is available only below $M_{\mathrm{VR}}$.
