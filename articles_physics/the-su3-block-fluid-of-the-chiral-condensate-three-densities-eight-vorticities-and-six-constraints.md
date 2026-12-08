# __The $\mathrm{SU}(3)$ Block Fluid of the Chiral Condensate: Three Densities, Eight Vorticities and Six Constraints__

----> <a href="../articles_physics_simplified/the-su3-block-fluid-of-the-chiral-condensate-three-densities-eight-vorticities-and-six-constraints_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The strong sector's fluid slot](../physics.html) asks for the chiral condensate read as a density and the eight connections read as a flow. The chart exists one rung above, in the primordial model; what happens when it is restricted to the stabiliser of a line?

**The answer.**

$$
\boxed{\;4=\mathbf1\oplus\mathbf3,\qquad \rho_{1},\rho_{2},\rho_{3}\ \text{from}\ \Xi_{3},\qquad \Omega=U_{3}^{\dagger}DU_{3},\qquad \mathbb{F}_{a}\ (a=1,\dots,8),\qquad \text{six constraints from the frozen off-block.}\;}
$$

Two statements, and the second is the price. The $\mathrm{SU}(4)$ chart restricts to a genuine $\mathrm{SU}(3)$ chart: the $3\times3$ block of the Hermitian condensate carries three density labels, a $\mathrm{U}(3)$ frame and eight vorticities, and the equations are the block's own equation plus the eight Yang–Mills equations. The restriction is not a solution of the parent: freezing the six off-block components of the condensate costs six equations that become constraints, and the restricted chart is consistent only on the surface where the off-block source vanishes.

**The article's thesis.** The strong sector's fluid is the primordial fluid cut down to the block that the stabiliser acts on. The cut is exact as a chart and conditional as a dynamics, and this article states both halves instead of pretending to a derivation the corpus does not have.

**The scope.** Below $M_{\mathrm{VR}}$: group $\mathrm{SU}(3)$, the eight connections, the $3\times3$ block of the scalar matrix, the quark source reduced to three colours. The singlet line is kept as a spectator. No confinement statement is made and none is needed: this is a chart of the sector's action, not a claim about its spectrum.

**Position.** The strong sector's fluid slot, between [the sector's field equation](../physics.html) and [the sector's thermodynamics](the-strong-sector-thermodynamics-the-block-chart-the-trace-anomaly-and-the-free-energy-that-waits.html). It is the restriction of [the $\mathrm{SU}(4)$ fluid](su4-fluid-equations-from-the-primordial-action.html).

## The Block Decomposition

The stabiliser fixes a line, and the carrier splits in two.

$$
\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb{C}e_{t}),\qquad
\mathbf4=\mathbf1\oplus\mathbf3 .
$$

The scalar matrix splits with it. A Hermitian $4\times4$ matrix $\Xi$ written in the block basis of the line and its complement is

$$
\Xi=
\begin{pmatrix}
\sigma & \Xi_{\mathrm{ofb}}^{\dagger}\\
\Xi_{\mathrm{ofb}} & \Xi_{3}
\end{pmatrix},
$$

with $\sigma$ real, $\Xi_{\mathrm{ofb}}$ a complex three-vector and $\Xi_{3}$ Hermitian $3\times3$. The count is $1+6+9=16$, which is the parent's sixteen real components and not a truncation of them. The strong sector's condensate is the block $\Xi_{3}$; the singlet $\sigma$ and the off-block vector $\Xi_{\mathrm{ofb}}$ are the two pieces the stabiliser does not act on in the same way.

The received letters, recorded once. The literature writes this off-block triplet φ; this article writes $\Xi_{\mathrm{ofb}}$ for the triplet and $J_{\mathrm{ofb}}$ for its source. The letter Φ is otherwise the material sector alone, in $\mathbb{B}_{\Phi}$ and $\tilde\nabla_{\Phi}$.

The eight connections act on the three. The adjoint of $\mathrm{SU}(3)$ is eight-dimensional; the breaking that produces the group supplies $\mathfrak{u}(3)$ and not $\mathfrak{su}(3)$, so one abelian direction sits beside the eight, the $B-L$ direction of [the symmetry article](the-symmetry-group-su3-of-the-strong-force.html). That direction is the trace of the frame that diagonalises the block: a $\mathrm{U}(3)$ frame has nine parameters, six of them the physical off-diagonal velocities, and the three diagonal ones are the frame's gauge directions, whose sum is $B-L$. So the strong sector's vorticity has eight components and its frame has the ninth beside them.

The three densities are the eigenvalues of the block, and the labels are signed as at the parent rung. They are densities on the branch where all three are non-negative, which is the branch the chiral condensate occupies; off it they are eigenvalue labels and carry no positivity. Write

$$
\Xi_{3}=U_{3}\,P_{3}\,U_{3}^{\dagger},\qquad
P_{3}=\operatorname{diag}(\rho_{1},\rho_{2},\rho_{3}),\qquad
U_{3}\in\mathrm{U}(3),
$$

with the labels ordered $\rho_{1}\ge\rho_{2}\ge\rho_{3}$. The frame velocity is the covariant logarithmic derivative

$$
\Omega_{\imath}=U_{3}^{\dagger}D_{\imath}U_{3},\qquad
D_{\imath}=\partial_{\imath}-ig_{3}A_{\imath},\qquad
A_{\imath}=\sum_{a=1}^{8}A_{a,\imath}t_{a}.
$$

The vorticity is the curvature of the eight, $\mathbb{F}_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_{3}[A_{\imath},A_{\jmath}]$, and the ninth direction is the abelian part of $\Omega$'s trace. The two objects of the primordial rung survive the restriction unchanged in kind: the velocity is the block's frame, the vorticity is the connection.

## The Restricted Action

Four terms, and the restriction is a substitution.

$$
S_{3}=\int\mathrm{d}^{4}r\;\Bigl\{\operatorname{tr}(D_{\imath}\Xi_{3})^{\dagger}(D_{\imath}\Xi_{3})
-\tfrac14\sum_{a=1}^{8}F_{a,\imath\jmath}F_{a,\imath\jmath}
-V_{3}(\sigma,\Xi_{3})
+\bar\xi_{f}(\sum_{\imath}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath})\xi_{f}\Bigr\}.
$$

The kinetic term is the parent's with $\Xi_{\mathrm{ofb}}=0$ and $\sigma$ constant. Expanding the parent's $\operatorname{tr}(D\Xi)^{\dagger}(D\Xi)$ gives $\operatorname{tr}(D\Xi_{3})^{\dagger}(D\Xi_{3})+2(D\Xi_{\mathrm{ofb}})^{\dagger}(D\Xi_{\mathrm{ofb}})+(\partial\sigma)^{2}$; setting the off-block to zero drops the second term and leaves the first. The potential is the parent's $V(\Xi)$ restricted to the block, and it is a function of the three invariants $\operatorname{tr}\Xi_{3}^{n}$ and of $\sigma$.

The fluid's object table is the parent's, cut down.

| object | in the $\mathrm{SU}(3)$ chart | count |
|---|---|---|
| density labels | eigenvalues of $\Xi_{3}$ | $3$ |
| flow | $\Omega_{\imath}=U_{3}^{\dagger}D_{\imath}U_{3}$ | $9$ real, $6$ physical off-diagonal |
| vorticity | $\mathbb{F}_{a,\imath\jmath}$ | $8$ connections |
| equation of state | $V_{3}(\sigma,\Xi_{3})$ | $2$ invariant arguments at the symmetric point |

The table is the article's first result. The parent's four objects are present, and the only one whose count changes is the density: the fluid's three labels are the block's. The singlet $\sigma$ is not a fourth flowing density: it has a kinetic term and no vorticity, because no $\mathrm{SU}(3)$ generator moves it, and it is held at a constant value here. A varying $\sigma$ would add a scalar rung beside the block, not a fourth component of the same flow.

## The Equations

The block's equation is the parent's, projected.

$$
D_{\imath}D_{\imath}\Xi_{3}+\frac{\partial V_{3}}{\partial\Xi_{3}}=J_{3},
$$

with $J_{3}$ the triplet part of the quark current. Split into diagonal and off-diagonal pieces: the three diagonal equations are the densities' wave equations, and the six off-diagonal equations are the frame's transport. The parent calls the first the label equations and the second the frame equations, and the restriction preserves the split.

The eight Yang–Mills equations are the vorticity's.

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{3}\,j_{a,\jmath},
\qquad
j_{a,\jmath}=i\bar\xi\,\vec e_{\jmath}\,t_{a}\,\xi\,\vec e_{\mathrm{spt}(\jmath)}+2i\operatorname{tr}\bigl((D_{\jmath}\Xi_{3})[t_{a},\Xi_{3}]\bigr).
$$

The covariant continuity is a consequence, and the ordinary one fails.

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0
\quad\Longrightarrow\quad
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}j_{a,\imath}
=-g_{3}\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}j_{c,\imath}.
$$

The failure is one term and it is the same term as the vorticity's transport. No linear combination of the eight is ordinarily conserved: such a combination would be a central element of $\mathfrak{su}(3)$, and $\mathfrak{su}(3)$ is simple. So the strong fluid conserves its current covariantly and conserves no colour charge ordinarily, exactly as the primordial fluid conserves none of the fifteen.

The Gauss law is the constraint in place of an incompressibility. The temporal component of the Yang–Mills equation carries no $\partial_{t}^{2}$ of $A_{0}$ because the eight have no mass term; it fixes $A_{0}$ from the charges. The fluid has no pressure-driven incompressibility; it has a Gauss law, and that is the same structural statement the parent makes for the fifteen.

## The Six Constraints, and the Price of the Restriction

Setting $\Xi_{\mathrm{ofb}}=0$ is a choice, and a choice must be maintained. The off-block components of the parent's scalar equation at $\Xi_{\mathrm{ofb}}=0$ read

$$
D_{\imath}D_{\imath}\Xi_{\mathrm{ofb}}+\frac{\partial V}{\partial\Xi_{\mathrm{ofb}}^{\dagger}}\Big|_{\Xi_{\mathrm{ofb}}=0}=J_{\mathrm{ofb}}.
$$

If the potential is a polynomial in the invariants, its derivative at zero vanishes, because every invariant that carries $\Xi_{\mathrm{ofb}}$ carries it at least quadratically; the six equations then reduce to $D^{2}\Xi_{\mathrm{ofb}}=J_{\mathrm{ofb}}$. For $\Xi_{\mathrm{ofb}}=0$ to persist, the off-block source must vanish:

$$
J_{\mathrm{ofb}}=0.
$$

This is the restriction's price, and it is six equations. They are not fluid equations: they do not involve the three densities or the flow, and they constrain the source instead. What that costs the continuity slot is worth naming: the three densities are not independently conserved, because the six conditions replace the rates a continuity equation would have given, and the block's conservation statement is the restricted one and not the parent's. A reader who omits them has assumed that the strong sector is closed under the parent's dynamics, which it is not.

The boundary is sharp and it is honest. The strong fluid is the $3\times3$ block's chart on the surface $J_{\mathrm{ofb}}=0$. Where the quark source populates the off-block direction, the chart is not a solution and the restriction is only a parametrisation. The corpus's own tier language calls this a Layer-B statement: the group has an address, and the algebra is not entered.

## The Equation of State

The potential is a function of the block's invariants, and it is not barotropic in general.

$$
V_{3}=V_{3}\bigl(\operatorname{tr}\Xi_{3},\operatorname{tr}\Xi_{3}^{2},\operatorname{tr}\Xi_{3}^{3},\sigma\bigr).
$$

At the symmetric point $\rho_{1}=\rho_{2}=\rho_{3}=\rho$, the three invariants collapse to one and the potential becomes a function of $\rho$ and $\sigma$ alone. There the pressure is a function of the two variables, and the fluid is barotropic in the pair $(\rho,\sigma)$ but not in $\rho$ alone.

The chiral condensate is the block's trace. At the symmetric point,

$$
\langle\bar qq\rangle\ \longleftrightarrow\ \operatorname{tr}\Xi_{3}=3\rho,
$$

so the condensate's modulus is one number and the two traceless directions are the label differences. The identification is the chart's reading and not a derivation of the condensate's value; the value is the sector's dynamics and the corpus does not compute it.

The pressure is not the trace anomaly. [The sector's thermodynamics](the-strong-sector-thermodynamics-the-block-chart-the-trace-anomaly-and-the-free-energy-that-waits.html) supplies the anomaly identity $\varepsilon-3p=(\beta/2g)\langle F^{2}\rangle$, which is one combination. The equation of state above is the piece the thermal closure was missing, and it is available here because the block's potential is available.

## Their Solutions

Three exact configurations, and no generic solution.

*The homogeneous condensate.* $\Xi_{3}=\rho\,\mathbb{1}_{3}$, $\Xi_{\mathrm{ofb}}=0$, $A=0$, $\sigma$ constant. The block's equation reduces to $\partial V_{3}/\partial\rho=0$, which is the minimum condition. The fluid is at rest, the vorticity vanishes, and the pressure is $-V_{3}$. This is the sector's vacuum and it is the only configuration in which all three densities are equal.

*The symmetric-point wave.* $\Xi_{3}=\rho(x)\,\mathbb{1}_{3}$ with $\rho$ a function of one coordinate. The block's equation becomes the Klein–Gordon equation for $\rho$ with the potential $V_{3}(\rho,\sigma)$; the three labels move together and the fluid has one degree of freedom. The solution is the strong sector's condensate wave, and it is a solution of the restricted chart, not of the parent.

*The pure-gauge configuration.* $\Xi_{3}=\rho\,\mathbb{1}_{3}$ and $A_{\imath}=i g_{3}^{-1}U_{3}\partial_{\imath}U_{3}^{\dagger}$ with $U_{3}(x)$ unitary. The condensate is central, so $D_{\imath}\Xi_{3}=0$; the curvature vanishes, the current vanishes, and continuity is exact. The flow is a gauge artefact and the fluid is at rest, which is the strong sector's version of the parent's pure-gauge configuration.

No generic solution is known. The eight Yang–Mills equations are not integrable in closed form, and the block's equation couples the three labels to them. The article's claim is the chart and the three exact configurations, not a solution of the sector.

## Checks

1. $4=\mathbf1\oplus\mathbf3$ and $1+6+9=16$: the block decomposition exhausts the parent's components.
2. The eight connections are the adjoint of the stabiliser; the ninth direction is the $\mathrm{U}(3)$ trace, identified with $B-L$.
3. The ordinary continuity fails by $-g_{3}f_{abc}A_{b}j_{c}$, the same term as the vorticity's transport.
4. No linear combination of the eight is ordinarily conserved, because $\mathfrak{su}(3)$ is simple.
5. The restriction is consistent only on $J_{\mathrm{ofb}}=0$; the six off-block equations are constraints and not fluid equations.
6. At the symmetric point the three densities collapse to one and $\operatorname{tr}\Xi_{3}=3\rho$ is the chiral condensate.

## Open Questions

**The six constraints' dynamics.** The chart is restricted to $J_{\mathrm{ofb}}=0$. Whether the off-block components can be integrated out, and what stress they leave behind, is not computed.

**The condensate's value.** $\operatorname{tr}\Xi_{3}=3\rho$ is the chart's reading of the condensate. The dynamics that fixes $\rho$, and the finite-temperature potential the thermal slot waits on, are not computed.

## Summary

The strong sector's fluid is the primordial fluid restricted to the $3\times3$ block of the condensate: three densities, a $\mathrm{U}(3)$ frame, eight vorticities and the block's potential. The equations are the block's equation and the eight Yang–Mills equations; continuity is covariant and no colour charge is ordinarily conserved; the Gauss law replaces an incompressibility.

The restriction costs six constraints. The off-block components of the parent's condensate must have a vanishing source, and where they do not, the chart is a parametrisation and not a solution. That is the exact sense in which the strong sector has a fluid chart and not yet a hydrodynamics.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Xi_{3}$ | the $3\times3$ block of the Hermitian condensate |
| $\sigma,\Xi_{\mathrm{ofb}}$ | the singlet and the off-block triplet |
| $\rho_{1},\rho_{2},\rho_{3}$ | the block's eigenvalue labels |
| $U_{3},\Omega_{\imath}$ | the $\mathrm{U}(3)$ frame and its covariant logarithmic derivative |
| $A_{a,\imath},\mathbb{F}_{a,\imath\jmath}$ | the eight connections and their curvature |
| $V_{3}$ | the restricted potential |
| $J_{3},J_{\mathrm{ofb}}$ | the triplet and off-block sources |
| $g_{3}$ | the strong coupling |

## Further Reading

- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action](su4-fluid-equations-from-the-primordial-action.html). The chart this article restricts.
- [The Symmetry Group SU(3) of the Strong Force](the-symmetry-group-su3-of-the-strong-force.html). The stabiliser, the eight and the wall.
- [The QCD Piece: Eight Generators, Three Colours, One Coupling](the-qcd-piece-eight-generators-three-colours-one-coupling.html). The eight in the action.
- [The Strong Sector's Thermodynamics](the-strong-sector-thermodynamics-the-block-chart-the-trace-anomaly-and-the-free-energy-that-waits.html). The thermal slot, and the identity that waits on this chart.
