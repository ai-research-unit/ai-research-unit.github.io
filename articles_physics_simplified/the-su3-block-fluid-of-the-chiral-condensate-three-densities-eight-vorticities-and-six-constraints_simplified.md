# __The $\mathrm{SU}(3)$ Block Fluid of the Chiral Condensate: Three Densities, Eight Vorticities and Six Constraints (simplified)__

----> <a href="../articles_physics/the-su3-block-fluid-of-the-chiral-condensate-three-densities-eight-vorticities-and-six-constraints.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The $\mathrm{SU}(4)$ chart restricts to a genuine $\mathrm{SU}(3)$ chart — the $3\times3$ block of the Hermitian condensate carrying three density labels, a $\mathrm{U}(3)$ frame and eight vorticities — but the restriction is exact as a chart and conditional as a dynamics, because keeping the off-block at zero costs six constraints on the source.

$$
4=\mathbf{1}\oplus\mathbf{3},\qquad \rho_1,\rho_2,\rho_3\ \text{from}\ \Xi_3,\qquad \Omega=U_3^{\dagger}DU_3,\qquad \mathbb{F}_a\ (a=1,\dots,8),\qquad \text{six constraints from the frozen off-block.}
$$

**Symbols:** $\Xi$ the Hermitian $4\times4$ scalar matrix, $\Xi_3$ its lower-right $3\times3$ block, $\rho_1,\rho_2,\rho_3$ that block's eigenvalues (the density labels), $U_3\in\mathrm{U}(3)$ the frame, $\Omega$ the frame velocity, $\mathbb{F}_a$ the eight field strengths (vorticities) with $a$ a colour index, and $D_{\imath}=\partial_{\imath}-ig_3A_{\imath}$ the covariant derivative with $g_3$ the strong coupling and $A_{\imath}=\sum_{a=1}^{8}A_{a,\imath}t_a$ the connection.

Scope: below $M_{\mathrm{VR}}$ (the scale below which the corpus's strong-sector description applies), with group $\mathrm{SU}(3)$, the eight connections, the $3\times3$ block and the quark source reduced to three colours, the singlet line kept as a spectator. No confinement statement is made and none is needed: this is a chart of the sector's action, not a claim about its spectrum.

## The Load-Bearing Ideas

### 1. The stabiliser of a line splits four into one plus three

The stabiliser of the line $\mathbb{C}e_t$ is $\mathrm{SU}(3)$, and the carrier splits as $\mathbf{4}=\mathbf{1}\oplus\mathbf{3}$; in the block basis of the line and its complement

$$
\Xi=\begin{pmatrix}\sigma & \Xi_{\mathrm{ofb}}^{\dagger}\\ \Xi_{\mathrm{ofb}} & \Xi_3\end{pmatrix},
$$

with $\sigma$ real (the singlet), $\Xi_{\mathrm{ofb}}$ a complex three-vector (the off-block triplet, written φ in the literature), and $\Xi_3$ Hermitian $3\times3$. The count is $1+6+9=16$, the parent's full component count — not a truncation.

The eight connections act on the three: the adjoint of $\mathrm{SU}(3)$ is eight-dimensional, and the breaking that produces the group supplies $\mathfrak{u}(3)$ rather than $\mathfrak{su}(3)$, so one abelian direction sits beside the eight — the $B-L$ direction, the trace of the frame.

### 2. The block's three labels, one frame, eight vorticities

Diagonalising the block,

$$
\Xi_3=U_3P_3U_3^{\dagger},\qquad P_3=\operatorname{diag}(\rho_1,\rho_2,\rho_3),
$$

with the labels ordered $\rho_1\ge\rho_2\ge\rho_3$; they are densities on the branch where all three are non-negative — the branch the chiral condensate occupies — and off it they are eigenvalue labels carrying no positivity. The frame velocity is the covariant logarithmic derivative $\Omega_{\imath}=U_3^{\dagger}D_{\imath} U_3$, and the vorticity is the curvature of the eight, $\mathbb{F}_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}-ig_3[A_{\imath},A_{\jmath}]$. The two objects of the primordial rung survive unchanged in kind; the ninth direction is the abelian part of $\Omega$'s trace.

The object table is the parent's, cut down — and it is the article's first result:

| object | in the $\mathrm{SU}(3)$ chart | count |
|---|---|---|
| density labels | eigenvalues of $\Xi_3$ | $3$ |
| flow | $\Omega_{\imath}=U_3^{\dagger}D_{\imath} U_3$ | $9$ real, $6$ physical off-diagonal |
| vorticity | $\mathbb{F}_{a,\imath\jmath}$ | $8$ connections |
| equation of state | $V_3(\sigma,\Xi_3)$ | $2$ invariant arguments at the symmetric point |

Only the density count changes: the fluid's three labels are the block's. The singlet $\sigma$ is not a fourth flowing density — it has a kinetic term and no vorticity, because no $\mathrm{SU}(3)$ generator moves it.

### 3. The action and the equations are the parent's, projected

The restricted action is

$$
S_3=\int\mathrm{d}^4r\,\Bigl\{\operatorname{tr}(D_{\imath}\Xi_3)^{\dagger}(D_{\imath}\Xi_3)-\tfrac14\sum_{a=1}^{8}F_{a,\imath\jmath}F_{a,\imath\jmath}-V_3(\sigma,\Xi_3)+\bar{\xi}_f(-i\mathbf{g}_{\imath} D_{\imath})\xi_f\Bigr\},
$$

with $\xi_f$ the quark field of flavour $f$: the kinetic term is the parent's with $\Xi_{\mathrm{ofb}}=0$ and $\sigma$ constant, since expanding $\operatorname{tr}(D\Xi)^{\dagger}(D\Xi)$ gives the block term plus $2(D\Xi_{\mathrm{ofb}})^{\dagger}(D\Xi_{\mathrm{ofb}})$ plus $(\partial\sigma)^2$, and setting the off-block to zero drops the middle one and freezes the last.

The block's equation is the parent's projected, $D_{\imath} D_{\imath}\Xi_3+\partial V_3/\partial\Xi_3=J_3$ with $J_3$ the triplet part of the quark current: its three diagonal pieces are the densities' wave equations (the label equations) and its six off-diagonal pieces are the frame's transport (the frame equations).

The eight Yang–Mills equations are the vorticity's, $\sum_{\imath}\varepsilon_{\imath} D_{\imath} F_{a,\imath\jmath}=g_3j_{a,\jmath}$ with $j_{a,\jmath}=\bar{\xi}\mathbf{g}_{\jmath} t_a\xi+2i\operatorname{tr}((D_{\jmath}\Xi_3)[t_a,\Xi_3])$. Covariant continuity follows and ordinary continuity fails by exactly one term, $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} j_{a,\imath}=-g_3\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath} A_{b,\imath}j_{c,\imath}$ — the same term as the vorticity's transport. No linear combination of the eight is ordinarily conserved, since such a combination would be a central element of $\mathfrak{su}(3)$, and $\mathfrak{su}(3)$ is simple: the strong fluid conserves its current covariantly and conserves no colour charge ordinarily.

In place of an incompressibility it has a Gauss law: the temporal component of the Yang–Mills equation carries no $\partial_t^2$ of $A_0$ because the eight have no mass term, so it fixes $A_0$ from the charges.

### 4. The price: six constraints

Setting $\Xi_{\mathrm{ofb}}=0$ is a choice, and a choice must be maintained. If the potential is a polynomial in the invariants, its derivative at zero vanishes — every invariant carrying $\Xi_{\mathrm{ofb}}$ carries it at least quadratically — so the six off-block equations reduce to $D^2\Xi_{\mathrm{ofb}}=J_{\mathrm{ofb}}$, and the block persists only if

$$
J_{\mathrm{ofb}}=0.
$$

These six equations are not fluid equations: they do not involve the densities or the flow, they constrain the source. A reader who omits them has assumed that the strong sector is closed under the parent's dynamics, which it is not: the strong fluid is the block's chart on the surface $J_{\mathrm{ofb}}=0$, and where the quark source populates the off-block direction the chart is not a solution but only a parametrisation. This is a Layer-B statement — the group and the block, conditional on the source.

### 5. Equation of state, condensate, and three exact configurations

The potential depends on the block's invariants, $V_3=V_3(\operatorname{tr}\Xi_3,\operatorname{tr}\Xi_3^2,\operatorname{tr}\Xi_3^3,\sigma)$, so it is not barotropic in general; at the symmetric point $\rho_1=\rho_2=\rho_3=\rho$ the three invariants collapse to one and the fluid is barotropic in the pair $(\rho,\sigma)$ but not in $\rho$ alone. There the condensate is the block's trace, $\langle\bar{q}q\rangle\leftrightarrow\operatorname{tr}\Xi_3=3\rho$: its modulus is one number and the two traceless directions are the label differences — a chart reading, not a derivation of the value. And the pressure is not the trace anomaly: the anomaly identity $\varepsilon-3p=(\beta/2g)\langle F^2\rangle$ is one combination, while this equation of state is the piece the thermal slot waits on.

Three exact configurations and no generic solution: the homogeneous condensate $\Xi_3=\rho\mathbb{1}_3$, $\Xi_{\mathrm{ofb}}=0$, $A=0$, $\sigma$ constant, where the block's equation reduces to $\partial V_3/\partial\rho=0$ and the pressure is $-V_3$; the symmetric-point wave $\Xi_3=\rho(x)\mathbb{1}_3$, where the block's equation becomes a Klein–Gordon equation for $\rho$ with the three labels moving together; and the pure-gauge configuration $A_{\imath}=ig_3^{-1}U_3\partial_{\imath} U_3^{\dagger}$, where the central condensate gives $D_{\imath}\Xi_3=0$, the curvature and current vanish, and the flow is a gauge artefact.

No generic solution is known: the eight Yang–Mills equations are not integrable in closed form and the block's equation couples the three labels to them — the article's claim is the chart and the three configurations, not a solution of the sector.

## Five-Sentence Summary

1. The stabiliser of a line is $\mathrm{SU}(3)$ and the carrier splits as $\mathbf{1}\oplus\mathbf{3}$, with $1+6+9=16$ components, so the block decomposition loses nothing.
2. The block's three eigenvalues are the fluid's densities, $\Omega_{\imath}=U_3^{\dagger}D_{\imath} U_3$ is its flow and the eight connections are its vorticities, with the singlet $\sigma$ a spectator rather than a fourth density.
3. The equations are the projected block equation — three label equations and six frame equations — plus the eight Yang–Mills equations, and continuity holds only covariantly because $\mathfrak{su}(3)$ is simple.
4. Keeping the off-block at zero costs six constraints, $J_{\mathrm{ofb}}=0$, which constrain the quark source and not the fluid, so the chart is a solution only on that surface.
5. At the symmetric point the condensate reads $\operatorname{tr}\Xi_3=3\rho$ and three exact configurations are known — homogeneous, symmetric-point wave, pure gauge — but no generic solution, which is the exact sense in which the strong sector has a fluid chart and not yet a hydrodynamics.

## One-Sentence Version

The strong sector's fluid is the primordial $\mathrm{SU}(4)$ fluid restricted to the $3\times3$ block of the condensate — three densities, one $\mathrm{U}(3)$ frame, eight vorticities — exact as a chart and conditional as a dynamics because the frozen off-block imposes six source constraints $J_{\mathrm{ofb}}=0$.

## What This Simplification Omits

- The position-in-the-series paragraph, the received-letters remark on notation in full, the checks list, the open questions, the summary section, the notation table and the further reading.

Kept: the claim and the boxed schema with its symbols; the scope and the no-confinement qualifier; the $1+6+9=16$ count, the $\mathfrak{u}(3)$-versus-$\mathfrak{su}(3)$ remark and the $B-L$ direction; the diagonalisation with the ordering and the positivity branch; the velocity and curvature; the object table in full; the action with the three-term expansion; the projected block equation with the label/frame split; the Yang–Mills equations and current; the failure of ordinary continuity with its term and the simplicity argument; the Gauss law; the six constraints with the vanishing-derivative reason and the Layer-B statement; the potential's invariants, the symmetric-point collapse, $\operatorname{tr}\Xi_3=3\rho$ as a chart reading, and the trace-anomaly distinction; and the three exact configurations with the absence of a generic solution.
