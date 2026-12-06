# __The Dilute Instanton Gas Above $M_{\mathrm{VR}}$: No Condensate, a Quantised Helicity and a Trace That Stays Zero (simplified)__

----> <a href="../articles_physics/the-dilute-instanton-gas-above-m-c-no-condensate-a-quantised-helicity-and-a-trace-that-stays-zero.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The large-coupling corner offers a fluid exactly one variable — the helicity — because self-duality makes the vorticity equal its own dual, which is the state of maximal linkage; its integral is quantised, so an instanton is a unit of helicity; and everything else a fluid needs is absent, while the stress of a single instanton vanishes identically.

$$
F=\tilde{F}\ \Longrightarrow\ \text{maximal helicity},\quad \int\mathrm{CS}\in8\pi^2\mathbb{Z},\quad T_{\imath\jmath}=0,\quad \varepsilon\sim e^{-2\pi/\alpha_4},\quad \text{no condensate}
$$

## The Load-Bearing Ideas

### 1. The vorticity that equals its dual

$$
F_{a,\imath\jmath}=\tilde{F}_{a,\imath\jmath}\qquad\Longleftrightarrow\qquad B_{a,\imath}=E_{a,\imath}\ \text{in the self-dual frame},
$$

so the vorticity and its electric partner are equal component by component: in a fluid $B$ is the vorticity and $E$ the strain rate, and the equality says the vortex lines are stretched at exactly the rate the flow's rotation supplies — the maximally helical configuration.

$$
h=\int\mathrm{CS}(A)=\int\operatorname{tr}\Bigl(A\wedge\mathrm{d}A-\tfrac{2i}{3}g_4A\wedge A\wedge A\Bigr),\qquad h\in8\pi^2\mathbb{Z}\ \text{modulo gauge},
$$

so the helicity's values are integers times $8\pi^2$ and not a continuum; the integral is not gauge-invariant as a number, but it shifts by an integer multiple of $8\pi^2$ under a large gauge transformation, so the class is a genuine invariant.

That is the sharpest statement about the fluid: a variable whose values are integers has no gradient, no transport equation and no sound speed — it has a counting law and nothing else, so the corner's fluid content is a linkage number. The parent chart's helicity section, where $\theta_4$ is the coefficient of the flow's helicity, is the same object seen from the action's side: one instanton is one unit, and the topological charge is the helicity in units of $8\pi^2$. The objection that helicity is a property of a flow and this sector has no flow is answered by its having a flow's topology without the flow — the linkage of vortex lines survives the absence of a velocity because it is a statement about intersection number and not about motion.

### 2. A gas of units

$$
\frac{N}{V}\ \sim\ \Bigl(\frac{2\pi}{\alpha_4}\Bigr)^8e^{-2\pi/\alpha_4}\times\frac{1}{\rho^4},\qquad \text{dilute}\iff \Bigl(\frac{2\pi}{\alpha_4}\Bigr)^8e^{-2\pi/\alpha_4}\ll1,
$$

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

a superposition of well-separated instantons, with $\rho$ the instanton size: the density is the one-instanton weight times the volume, and the interactions are the overlaps. The diluteness is a statement about the weight and not about the density, and it is satisfied at both ends of the phase's window — $1.7\times10^{-31}$ at $M_X$ and $1.6\times10^{-181}$ at $M_P$ — the one quantitative statement the sector supports.

The interactions are the sixteen-fermion vertex and the long-range dipole forces between instantons of equal and opposite charge, both corrections to the free gas. And the gas is not a condensate: its density is not an order parameter and its weight is not an expectation value — a reader who calls it a "topological condensate" has taken a sum over sectors for a background.

### 3. No condensate, no velocity, no stratification

| object | in the parent chart | here | the reason |
|---|---|---|---|
| velocity | the condensate's frame derivative | absent | $\Xi=0$: there is no frame to flow |
| density | the eigenvalues $\rho_k$ | absent | no condensate, so no label |
| stratification | $g_4^2(\rho_k-\rho_l)^2$ | zero | all labels equal, as in the tree-level fluid |
| vorticity | the curvature, dynamical | present, and quantised | the sector's only surviving variable |
| pressure | $\partial V/\partial\rho_k$ | absent | no label to differentiate against |

Two rows deserve a sentence: the vorticity is present and is not a dynamical variable here, since a self-dual field has its vorticity fixed by its own duality, so there is no transport equation to write; and the stratification's zero is the same zero as the tree-level fluid's, for the same reason — the phase's vacuum has no condensate.

The comparison with the other corners answers "why is this corner empty": the adiabatic corner has a velocity and no vorticity, the tree-level fluid has a vorticity and no velocity, and the large-coupling corner has neither, only a quantised helicity — the three corners divide the fluid's objects between them, and this one gets the topological invariant. The objection that a gas of instantons does exert a pressure is answered by the distinction between the gas and the configuration: $p=\partial V/\partial\rho_k$ needs a label, and the ensemble's pressure is a thermodynamic derivative and not a fluid one.

### 4. The trace stays zero

$$
T_{\imath\jmath}=\sum_a\Bigl(F_{a,\imath\kappa}F_{a,\jmath\kappa}-\tfrac14\delta_{\imath\jmath}F_{a,\kappa\lambda}F_{a,\kappa\lambda}\Bigr)=0\qquad\text{when }F=\pm\tilde{F},
$$

a property of self-dual two-forms: contracting one with itself gives a multiple of the identity, so the traceless part vanishes and the trace with it — the sector contributes nothing to the stress configuration by configuration, which is the precise content of "a trace that stays zero".

The contrast with the mean field is the last structural point: there the trace was $4V-\sum\dot\Xi^2$, a scalar-sector quantity that vanishes at the vacuum and is nonzero for a configuration, whereas here the trace is zero for the configuration itself, because a self-dual field is conformal by construction — two different zeros, one a state's and one a solution's.

| sector | classical trace | why |
|---|---|---|
| the vacuum, tree level | $0$ | $V=0$ and nothing moving |
| a scalar configuration | $4V-\sum\dot\Xi^2$ | the potential has a scale |
| one instanton | $0$ | self-duality makes the stress vanish |
| the gas | not computed | a volume average, and the corpus does not evaluate it |

The fourth row is the honest one: a gas of instantons does shift the vacuum energy, and the shift is a sum over the ensemble the corpus does not compute — the same open item the zero-point sum is — so the claim is the third row and not the fourth, and a reader who transfers "the trace is zero" from the solution to the ensemble has transferred a statement between two objects. What would make the trace nonzero is the anomaly, which is a loop, and the fermion masses, which are below $M_{\mathrm{VR}}$; neither is present, so the classical trace is zero for two independent reasons and the quantum trace is the anomaly's.

## Five-Sentence Summary

1. Self-duality equates the vorticity with its electric partner, the maximally stretched configuration, so the sector's vorticity is fixed rather than dynamical.
2. The helicity integral is quantised in units of $8\pi^2$, a class invariant under large gauge transformations, so the sector offers a counting law and no continuous flow.
3. The gas of such units is dilute by $1.7\times10^{-31}$ at $M_X$ and $1.6\times10^{-181}$ at $M_P$, with sixteen-fermion and dipole interactions as corrections.
4. Velocity, density, stratification and pressure are all absent, the sector keeping only the quantised helicity.
5. The stress of a single instanton vanishes identically because self-dual two-forms are conformal, while the gas's volume-averaged shift is not computed.

## One-Sentence Version

A gas of instantons gives a fluid a quantised helicity and nothing else, diluteness by $10^{-31}$ to $10^{-145}$, and a stress that vanishes solution by solution.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph; the received-letter remark.

Kept: the boxed five statements; the $B=E$ equivalence with vorticity and strain rate; the Chern–Simons helicity with its gauge-shift argument; the integer-variable consequence; the $\theta_4$-as-helicity-coefficient identification; the no-flow objection; the density display and diluteness criterion with both weights; the vertex-and-dipole interactions; the not-a-condensate warning; the five-row absent-objects table; the vorticity-not-dynamical and shared-stratification remarks; the three-corner division; the gas-pressure objection; the stress display; the state's-zero versus solution's-zero contrast; the four-row trace table; the uncomputed ensemble average; and the anomaly-and-mass reasons.
