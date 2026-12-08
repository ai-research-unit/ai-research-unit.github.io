# __The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case: Eleven PMEFT Rows at the Traceless Vacuum and Three Scalar Masses (simplified)__

----> <a href="../articles_physics/the-su4-action-of-the-relativistic-quantum-case-eleven-pmeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** This case uses the PMEFT Lagrangian unchanged — the same eleven rows, six scalar coefficients, six monomials and one $g_4$ — and what differs is not the Lagrangian but three things around it: the vacuum $\langle\Xi\rangle=\operatorname{diag}(v,v,v,-3v)$, the Yukawa tie $y'=\tfrac14y$, and the polar chart, so nothing at dimension four is dropped and no coefficient is set to zero.

The word for the relation is not *truncation* but *evaluation*: one expression, read at one point of field space and in one set of variables.

The case takes neither of the two limits the corpus's four readings vary: no $v\to0$ limit, since the covariant derivative keeps all four indices with $\varepsilon_{\imath\jmath}=(1,-1,-1,-1)$ and the flow's equation stays second order; and no classical limit, since the eight Weyl fields remain fields in the action and the condensate remains a sixteen-component matrix field rather than a point on its vacuum manifold. The band's name asserts the absence of the two limits, nothing more.

What the article does not do: it does not re-derive the expression and it does not derive the fluid equations — it fixes the Lagrangian, states what was chosen, and gives the one number the choice produces, the scalar mass content of the same six coefficients at the vacuum.

## The Load-Bearing Ideas

### 1. The expression, row by row

$$
\mathcal{L}=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}+\sum_{f=1}^{8}\bar\xi_f\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\Bigr)\xi_f+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi)+\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}}+\mathcal{L}_{\mathrm{Yuk}}
$$

with $D_{\imath}=\partial_{\imath}-ig_4\sum_a A_{a,\imath}t_a$ and $D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4[A_{\imath},\Xi]$. The change from PMEFT is one of bundling: seven printed terms here against eleven counted rows there, and the compression is the potential's, whose six monomials arrive as one $-V$.

| PMEFT row | what it is | in this case | equal? |
| --- | --- | --- | --- |
| $1$ | $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ | the same term | identical |
| $2$ | the sixteen's kinetic term | the same term | identical |
| $3$ | $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ | the same term | identical |
| $4$–$9$ | the six scalar monomials | $-\,V(\Xi)$ | identical |
| $10$, $11$ | $y\,\bar\xi\Xi_0\xi$ and $y'(\operatorname{tr}\Xi)\bar\xi\xi$ | $y'=\tfrac14y$ | the tie |
| gf | $-\tfrac{1}{2\zeta}(\partial_{\imath}A_{a,\imath})^2$ | the same term | identical |
| gh | $-\partial_{\imath}\bar c_aD_{\imath}c_a$ | the same term | identical |
| $\theta_4$ | no row; total derivative | a parameter | identical |

Six of the eight entries are identical, the seventh is a declared equality, and the eighth carries no row in either expression, so there is nothing that differs in the seven and nothing to compare in the eighth — a display that differed in a coefficient would show it here, and none does.

The sign of the potential is the one place a careless reader sees a difference and there is none: PMEFT prints rows $4$–$9$ with a minus as Lagrangian rows, while this article prints $V$ with a plus as a potential —

$$
-V=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_s\bigl(\operatorname{tr}\Xi\bigr)^{2}+\lambda_1\operatorname{tr}\Xi^{4}+\lambda_2\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}+\lambda_3\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}+\lambda_4\bigl(\operatorname{tr}\Xi\bigr)^{4}
$$

The six coefficients and the six monomials are PMEFT's, term for term; only the overall sign is absorbed — the chart wants $V$ as a function to differentiate, its Hessian being the mass matrix and its gradient the pressure, while the action wants it as a row to vary, and both are the same object.

The rows outside the count: the fixing and the ghosts are carried, and that is a choice with content — PMEFT carries them because a phase with no vacuum has no physical field basis and cannot be written in unitary gauge, while the broken-phase expression omits them because a broken phase has one, and this case stands at a vacuum and keeps them anyway. And $\theta_4$ is a parameter here as it is there: every invariant it multiplies is a total derivative, so the fourth census condition removed it before the row count began; in the chart it is the flow's helicity and enters no equation of motion, with its integral quantised under standard boundary conditions and normalisation.

### 2. What is chosen, and what is dropped

Four choices, and the difference between a choice and a truncation is the whole of this section: a truncation deletes a term, while a choice fixes a value, a point of field space, or a set of variables — only the first can change a prediction, and none of these four is of the first kind.

| | PMEFT | this case | kind |
| --- | --- | --- | --- |
| vacuum | $\langle\Xi\rangle=0$ | $\langle\Xi\rangle=\operatorname{diag}(v,v,v,-3v)$ | a point of field space |
| Yukawa | two structures, $y$ and $y'$ | the tie $y'=\tfrac14y$ | a value |
| variables | $\Xi$ and $A_{\imath}$ | the polar chart | a reparametrisation |
| gauge | covariant | covariant | the same |

No row is deleted and no coefficient is set to zero; the three choices that are not the gauge are made inside the expression, and the expression is the same after each.

The two vacua, and the trace that does not matter. PMEFT is written at the symmetric minimum: $\mu_{\Xi}>0$ and $\mu_s>0$ put $\langle\Xi\rangle=0$, the group is exact and all fifteen directions are massless — that is the phase above $M_{\mathrm{VR}}$, and it is the phase in which the eleven rows are counted, because a row's coefficient is a parameter of the action and not of a vacuum. The broken branch is not simply the other sign of $\mu_{\Xi}$: with the trace held near the origin the declared vacuum $\operatorname{diag}(-3,1,1,1)$ is the minimum in the branch $\lambda_1<0$, while the even split is the minimum in the branch $\lambda_1>0$ — so the shape is one sign and the trace another, and the case read here is $\lambda_1<0$ with the eigenvalues ordered so that the vacuum is $P_0=\operatorname{diag}(v,v,v,-3v)$.

The exact minimum carries a small trace, and this is where the honest caveat belongs: for the declared shape $\operatorname{tr}\Xi_0^3=-24v^3\neq0$, so $\operatorname{tr}\Xi=0$ is stationary only if $\lambda_1=0$ — which the branch forbids — and the trace settles at $c=-2\lambda_1\langle\operatorname{tr}\Xi_0^3\rangle/B$, with $B$ the $c^2$ coefficient of the primordial potential's expansion. The shift is $c\,\mathbb{1}$: it adds the same number to all four eigenvalues, so every splitting $\rho_k-\rho_l$, every weight $(\rho_k-\rho_l)^2$, every degeneracy and therefore the whole eaten/heavy partition are exactly unchanged by it, and only the absolute labels move. That is why the chart may be written on the traceless slice: the slice is not the minimum, but every number the chart extracts is a difference of two eigenvalues, and the difference does not see $c$; what the slice does lose is the trace direction's own mass, which is the primordial potential's and not the chart's.

The tie: PMEFT writes rows $10$ and $11$ as two structures and one vertex type, and states that writing one matrix $y\,\bar\xi\Xi\xi$ sets $y'=\tfrac14y$. The tie is a choice of coefficient and not a group-theoretic fact, priced as eight numbers against two, and this case inherits it — not because it is forced but because nothing in the relativistic quantum reading depends on it: rows $10$ and $11$ fix fermion masses, and no fluid object of this case is a fermion mass, the labels being the condensate's and the source reaching the equation of motion only through the current $j_{a,\imath}$, which the Yukawa rows do not touch. So the tie is carried for consistency with PMEFT and is inert here.

The chart: the polar decomposition $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ is a reparametrisation of the sixteen real components, $P=\operatorname{diag}(\rho_1,\dots,\rho_4)$ and $U_{\mathrm{frm}}\in\mathrm{U}(4)$, with the fibration $16=4+12$: four eigenvalue labels and twelve frame parameters. Nothing is projected out and no parameter is fixed; the Jacobian is nonzero wherever the eigenvalues are distinct, and its vanishing at a crossing is the degeneracy the chart reports rather than a failure it introduces.

The reparametrisation is where the fluid content comes from, and each fluid object is a row or group of rows: the labels are the diagonal of $P$ and carry row $3$'s gradient terms; the frame's covariant logarithmic derivative $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ is the same row $3$ in the frame's variables; the equation of state is $V$ of the labels, rows $4$–$9$; and the vorticity is the curvature of row $1$ — four fluid objects, four rows, and no new term anywhere.

### 3. What neither expression contains

No term above dimension four: no $F^3$, no Pauli term, no four-fermion term — the cut belongs to the census rule and applies to PMEFT and to this case alike. No bare fermion mass: it is invariant and admissible, and PMEFT declares it zero, so the condensate is the one source of fermion mass in either expression. No vector mass: it is forbidden and not declined, since a mass term for a connection in the adjoint of a simple group is not invariant — the fifteen stay massless in the expression and become nine and six only at the vacuum, which is this case's content and not a row's. No cubic and no fifth quartic: $\operatorname{tr}\Xi^3$ and $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$ are invariant and allowed, and both are outside the six-term truncation PMEFT declares — inherited unchanged, with no monomial added or removed and the Hessian below being the Hessian of the same six terms. No scale: $\mu_{\Xi}$ is a coefficient and not a vacuum expectation, $M_{\mathrm{VR}}$ enters neither expression, and $v$ is a property of the vacuum rather than of a coefficient.

### 4. The mass content of the same six coefficients

One number follows from the choice of vacuum, and it is the only place this case departs from PMEFT's silence: above $M_{\mathrm{VR}}$ all sixteen scalar components are degenerate at $\mu_{\Xi}$ because the vacuum is the origin, and at $P_0$ the six coefficients produce a spectrum. The Hessian $\partial^2V/\partial\rho_k\partial\rho_l$ at $P_0$ is

$$
h_{44}=2\bigl(54\lambda_1+60\lambda_2+12\lambda_3\bigr)v^2+2\mu_s+2\mu_{\Xi}
$$
$$
h_{4\Sigma}=2\sqrt3\,\bigl(\mu_s+12\lambda_3v^2-12\lambda_2v^2\bigr),\qquad h_{\Sigma\Sigma}=2\bigl(6\lambda_1+36\lambda_2+36\lambda_3\bigr)v^2+6\mu_s+2\mu_{\Xi}
$$

with $\Sigma=e_1+e_2+e_3$ and the two remaining directions — the redistributions of the equal three at fixed sum — degenerate at

$$
\mu^2=2\bigl(6\lambda_1+24\lambda_2\bigr)v^2+2\mu_{\Xi}.
$$

Three distinct masses, one of them doubly degenerate, and one mixing angle: four numbers from six coefficients. $\lambda_4$ does not reach the Hessian at a traceless $P_0$, its second derivative carrying $(\operatorname{tr}\Xi)^2$; and $\mu_s$ and $\lambda_3$ reach it only through the single combination $\mu_s+12\lambda_3v^2$ — four numbers, exactly what three masses and one angle can hold.

Two things this is not: it is not the vector spectrum, since the six heavy vectors' masses are $g_4^2(\rho_k-\rho_l)^2$, with $v$ the condensate magnitude $v_C$, and come from row $3$'s weight, not from the Hessian; and it is not a prediction, since the six coefficients are free and the statement is which combinations of them the vacuum can see.

### 5. The two complete expressions and the one that is missing

The corpus writes *complete at dimension four* twice, and neither time for this phase: PMEFT's is the unbroken $\mathrm{SU}(4)$ expression, covariant gauge, eleven rows plus a fixing, ghosts and a vacuum angle; the Standard Model's is the broken phase at the bottom of the ladder, unitary gauge, forty-seven rows with the two vector masses outside and no fixing or ghosts — and the phase between them, $\mathrm{SU}(4)$ broken at $M_{\mathrm{VR}}$, has no complete-expression article, so this case is read from the PMEFT expression instead.

That is legitimate, because an action does not depend on the vacuum: the eleven rows are the same functional at every configuration of the fields, and a vacuum is a point at which one evaluates it. What a vacuum does change is which gauge is usable: a broken phase admits unitary gauge, the choice being available below $M_{\mathrm{VR}}$ and not above it because only a broken phase has a field basis in which the Goldstones are eaten; choosing the covariant form anyway is what a calculation of a dynamical flow wants, since the chart's velocity is a covariant object and a gauge-fixed frame would freeze it. The price is stated, not hidden: the fixing brings one parameter $\zeta$ that cancels from every observable, and the ghosts bring a sector that belongs to $\zeta$'s row and not to the eleven — both declared fluid-empty, since the chart reads the connection's curvature and the condensate's flow and neither is a ghost. So the expression is the PMEFT display with $\zeta$ and the ghosts present and unused, which is exactly what "complete at dimension four, in covariant gauge" means.

## Five-Sentence Summary

1. The action is the PMEFT display unchanged — eleven rows as seven printed terms, six scalar monomials as $-V$ — with six of eight ledger entries identical, one declared tie and one absent row.
2. What differs is a point of field space, a value and a set of variables: the vacuum $\operatorname{diag}(v,v,v,-3v)$, the tie $y'=\tfrac14y$, and the polar chart $16=4+12$.
3. The exact minimum carries a trace shift $c\,\mathbb{1}$ with $c=-2\lambda_1\langle\operatorname{tr}\Xi_0^3\rangle/B$, which moves no splitting, so the traceless slice is a legitimate chart losing only the trace direction's mass.
4. Six coefficients give the Hessian at $P_0$: $h_{44}$, $h_{4\Sigma}$, $h_{\Sigma\Sigma}$ and a doubly degenerate $\mu^2$, that is three masses and one angle.
5. Neither expression contains terms above dimension four, a bare fermion mass, a vector mass, the cubic or fifth quartic, or a scale — and the middle phase has no complete-expression article, which is why PMEFT supplies it.

## One-Sentence Version

The relativistic quantum case evaluates the PMEFT Lagrangian unchanged at the traceless vacuum of the $\lambda_1<0$ branch, with the Yukawa tie and the polar chart, and reads off three scalar masses and one mixing angle from the same six coefficients.

## What This Simplification Omits

- The checks, the summary, the notation table and further reading; the continuation of the $-V$ display beyond its first four terms; the derivation of the Hessian block, which the fluid article's Appendix B carries symbolically.

Kept: the claim sentence with the no-truncation warning; the no-limits paragraph with $\varepsilon_{\imath\jmath}=(1,-1,-1,-1)$; the not-established scope; the full Lagrangian display with both covariant derivatives and the seven-versus-eleven bundling remark; the eight-entry correspondence table; the six-identical/one-tie/one-absent count; the sign-of-the-potential explanation with the $-V$ display; the fixing-and-ghosts choice with its two reasons; the $\theta_4$ paragraph with helicity and quantisation; the four-choice table with the choice-versus-truncation distinction; the symmetric-minimum paragraph; the two branches with $\lambda_1<0$ and $P_0$; the $\operatorname{tr}\Xi_0^3=-24v^3$ caveat with $c=-2\lambda_1\langle\operatorname{tr}\Xi_0^3\rangle/B$ and the unchanged-splittings argument; the tie paragraph with eight-against-two and the inert verdict; the polar chart with $16=4+12$ and the Jacobian remark; the four fluid objects; the five absences with $F^3$, Pauli, four-fermion, $\operatorname{tr}\Xi^3$, $\operatorname{tr}\Xi^3\operatorname{tr}\Xi$; the full Hessian displays with all coefficients and the $\mu^2$ degeneracy; the four-numbers count with the $\lambda_4$ and $\mu_s+12\lambda_3v^2$ remarks; the two "not"s with $g_4^2(\rho_k-\rho_l)^2$; and the two-complete-expressions section with unitary gauge and the $\zeta$ price.
