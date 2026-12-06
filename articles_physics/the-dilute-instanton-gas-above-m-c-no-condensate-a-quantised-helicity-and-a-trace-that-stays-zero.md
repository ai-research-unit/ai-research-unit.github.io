# __The Dilute Instanton Gas Above $M_{\mathrm{VR}}$: No Condensate, a Quantised Helicity and a Trace That Stays Zero__

----> <a href="../articles_physics_simplified/the-dilute-instanton-gas-above-m-c-no-condensate-a-quantised-helicity-and-a-trace-that-stays-zero_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The self-dual equations](the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates.html) have a solution with sixteen moduli and sixteen zero modes. What does that sector offer a fluid, and what does it contribute to the stress?

**The answer.**

$$
\boxed{\;F=\tilde F\ \Longrightarrow\ \text{maximal helicity},\quad \int\mathrm{CS}\in8\pi^{2}\mathbb{Z},\quad T_{\imath\jmath}=0,\quad \varepsilon\sim e^{-2\pi/\alpha_{4}},\quad \text{no condensate}.\;}
$$

The corner offers a fluid exactly one variable and it is the helicity. Self-duality makes the vorticity equal to its own dual, which in fluid language is the state of maximal linkage; its integral is quantised, so an instanton is a unit of helicity and the gas is a gas of those units. Everything else a fluid needs — a velocity, a density, a stratification — is absent.

**The article's thesis.** The large-coupling corner's fluid content is **a quantised helicity and nothing else**, and the quantisation is the reason: a variable whose values are integers cannot support a continuous flow. So the corner's emptiness is not a failure of imagination; it is a consequence of the sector's topology.

What the gas's stress is, stated before it is derived. A self-dual configuration has vanishing stress identically, so the sector's classical trace is zero and its classical energy density is zero configuration by configuration. What a gas of them contributes is a volume-averaged energy that the corpus does not compute, and the article separates the two statements.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, fifteen connections, sixteen massless Weyl fields. **Euclidean signature for the sector**, and no statement is made about a Minkowski static configuration, because a self-dual one does not exist there.

**Position.** Third article of this series: [the action](the-large-coupling-action-above-m-c-the-euclidean-weight-sixteen-moduli-and-an-angle-that-rotates-away.html) writes the sector, [the equations](the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates.html) solve it, and this one asks what a fluid can be made of it.

The received letters, recorded once. The literature writes the scalar sector's φ; this article writes $\Xi$.

## The Vorticity That Equals Its Dual

Self-duality in the fluid's variables.

$$
F_{a,\imath\jmath}=\tilde F_{a,\imath\jmath}
\qquad\Longleftrightarrow\qquad
B_{a,\imath}=E_{a,\imath}\ \text{in the self-dual frame},
$$

so the vorticity and its electric partner are equal component by component. In a fluid, $B$ is the vorticity and $E$ is the strain rate; the equality is the statement that the vortex lines are stretched at exactly the rate that the flow's rotation supplies, which is the maximally helical configuration.

The helicity, and its quantum.

$$
h=\int\mathrm{CS}(A)=\int\operatorname{tr}\Bigl(A\wedge\mathrm{d}A-\tfrac{2i}{3}g_{4}A\wedge A\wedge A\Bigr),
\qquad
h\in8\pi^{2}\mathbb{Z}\ \text{modulo gauge},
$$

so the helicity's values are integers times $8\pi^{2}$ and not a continuum. The integral is not gauge-invariant as a number, but it shifts by an integer multiple of $8\pi^{2}$ under a large gauge transformation, so the *class* is a genuine invariant.

That is the article's sharpest statement about the fluid. A fluid variable whose values are integers has no gradient, no transport equation and no sound speed; it has a counting law and nothing else. So the large-coupling corner's fluid content is **a linkage number**, and the parent chart's helicity section — where $\theta_{4}$ is the coefficient of the flow's helicity — is the same object seen from the action's side.

The identification is worth making explicit. [The fluid article](su4-fluid-equations-from-the-primordial-action.html) says $\theta_{4}$ is the coefficient of the flow's helicity and that its integral is quantised; this article says what the quanta are: one instanton is one unit, and the topological charge is the helicity in units of $8\pi^{2}$.

**The objection.** *Helicity in a fluid is a property of a flow, and this sector has no flow.* It has a flow's topology without the flow, and that is exactly what a quantised invariant is: the linkage of vortex lines survives the absence of a velocity because it is a statement about the lines' intersection number and not about their motion.

## A Gas of Units

The ensemble, and its two parameters.

A dilute gas is a superposition of well-separated instantons, so its density is the one-instanton weight times the volume, and its interactions are the overlaps:

$$
\frac{N}{V}\ \sim\ \Bigl(\frac{2\pi}{\alpha_{4}}\Bigr)^{8}e^{-2\pi/\alpha_{4}}\times\frac{1}{\rho^{4}},
\qquad
\text{dilute}\iff \Bigl(\frac{2\pi}{\alpha_{4}}\Bigr)^{8}e^{-2\pi/\alpha_{4}}\ll1 .
$$

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The diluteness is a statement about the weight and not about the density, and it is satisfied at both ends of the phase's window — $1.7\times10^{-31}$ at $M_X$ and $1.6\times10^{-181}$ at $M_{P}$. So the gas is dilute, which is the one quantitative statement the sector supports.

The interactions are the sixteen-fermion vertex and the long-range dipole forces. The vertex is [the previous article](the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates.html)'s; the dipole force is the standard one between instantons of equal and opposite charge, and both are corrections to the free gas.

What the gas is not. It is not a condensate: its density is not an order parameter and its weight is not an expectation value. A reader who calls it a "topological condensate" has taken a sum over sectors for a background, and the corpus's vocabulary is careful here for that reason.

## No Condensate, No Velocity, No Stratification

The three fluid objects, and the reason each is absent.

| object | in the parent chart | here | the reason |
|---|---|---|---|
| velocity | the condensate's frame derivative | absent | $\Xi=0$: there is no frame to flow |
| density | the eigenvalues $\rho_{k}$ | absent | no condensate, so no label |
| stratification | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ | zero | all labels equal, as in the tree-level fluid |
| vorticity | the curvature, dynamical | present, and quantised | the sector's only surviving variable |
| pressure | $\partial V/\partial\rho_{k}$ | absent | no label to differentiate against |

Two rows deserve a sentence. The vorticity is present and it is *not* a dynamical variable here: a self-dual field has its vorticity fixed by its own duality, so there is no transport equation to write. And the stratification's zero is the same zero as [the tree-level fluid](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html)'s, **for the same reason** — the phase's vacuum has no condensate.

The comparison with the two other corners is the article's answer to "why is this corner empty". The adiabatic corner has a velocity and no vorticity; the tree-level fluid has a vorticity and no velocity; the large-coupling corner has neither, and only a quantised helicity. The three corners divide the fluid's objects between them, and this one gets the topological invariant.

**The objection.** *A gas of instantons does exert a pressure, so the claim that there is no pressure is wrong.* The gas exerts a pressure and the configuration does not, and the distinction is the previous paragraph's: $p=\partial V/\partial\rho_{k}$ needs a label, and the ensemble's pressure is a thermodynamic derivative and not a fluid one. The article's claim is about the fluid chart and not about thermodynamics.

## The Trace Stays Zero

The stress of one instanton, and it is zero.

$$
T_{\imath\jmath}=\sum_{a}\Bigl(F_{a,\imath\kappa}F_{a,\jmath\kappa}-\tfrac14\delta_{\imath\jmath}F_{a,\kappa\lambda}F_{a,\kappa\lambda}\Bigr)=0
\qquad\text{when } F=\pm\tilde F .
$$

The identity is a property of self-dual two-forms: contracting one with itself gives a multiple of the identity, so the traceless part vanishes and the trace with it. So the sector contributes nothing to the stress configuration by configuration, and this is the precise content of the corner's "a trace that stays zero".

The contrast with the mean field is the article's last structural point. There the trace was $4V-\sum\dot\Xi^{2}$, a scalar-sector quantity that vanishes at the vacuum and is nonzero for a configuration. Here the trace is zero for the configuration itself, because a self-dual field is conformal by construction. Two different zeros: one a state's and one a solution's.

| sector | classical trace | why |
|---|---|---|
| the vacuum, tree level | $0$ | $V=0$ and nothing moving |
| a scalar configuration | $4V-\sum\dot\Xi^{2}$ | the potential has a scale |
| one instanton | $0$ | self-duality makes the stress vanish |
| the gas | not computed | a volume average, and the corpus does not evaluate it |

The fourth row is the honest one. A gas of instantons does shift the vacuum energy, and the shift is a sum over the ensemble that the corpus does not compute — the same open item the zero-point sum is. So the article's claim is the third row and not the fourth, and a reader who transfers "the trace is zero" from the solution to the ensemble has transferred a statement between two objects.

What would make the trace nonzero. The anomaly, which is a loop, and the fermion masses, which are below $M_{\mathrm{VR}}$. **Neither is present here**, so the sector's classical trace is zero for two independent reasons and its quantum trace is the anomaly's.

## Checks

1. Self-duality makes $B=E$ in the self-dual frame, component by component.
2. $\int\mathrm{CS}$ shifts by $8\pi^{2}\mathbb{Z}$ under a large gauge transformation, so the helicity's class is quantised.
3. $T_{\imath\jmath}=F_{\imath\kappa}F_{\jmath\kappa}-\tfrac14\delta_{\imath\jmath}F^{2}=0$ for a self-dual $F$, identically.
4. The gas's diluteness parameter is $(2\pi/\alpha_{4})^{8}e^{-2\pi/\alpha_{4}}$, which is $1.7\times10^{-31}$ at $M_X$ and $1.6\times10^{-181}$ at $M_{P}$.
5. The absence of a velocity is the absence of a frame, which is $\Xi=0$.
6. The stratification vanishes for the same reason it vanishes in the tree-level fluid: all labels are equal.
7. Two independent reasons for a zero classical trace: self-duality and the absence of masses.
8. The ensemble's energy is a volume average and is not computed by the corpus.

## Summary

The large-coupling corner offers a fluid one variable, the helicity, and it offers it quantised. Self-duality makes the vorticity its own dual, the Chern–Simons integral takes values in $8\pi^{2}\mathbb{Z}$, and a variable with integer values supports a counting law and no flow.

So there is no condensate, no velocity, no density and no stratification, and the gas that remains is dilute — with a diluteness parameter that is $10^{-31}$ at $M_X$ — and interacting only through the sixteen-fermion vertex and the dipole force.

The trace stays zero because the stress of a self-dual configuration vanishes identically. That is a statement about the solution and not about the ensemble, and the ensemble's energy is the corpus's open sum.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde F$ | the dual of the curvature; equality is self-duality |
| $\mathrm{CS}(A)$ | the Chern–Simons three-form, whose integral is the helicity |
| $8\pi^{2}\mathbb{Z}$ | the helicity's quantum, one instanton per unit |
| diluteness | $(2\pi/\alpha_{4})^{8}e^{-2\pi/\alpha_{4}}\ll1$ |
| $T_{\imath\jmath}=0$ | the vanishing stress of a self-dual configuration |
| gas | a superposition of well-separated units, not a condensate |

## Further Reading

- [The Self-Dual Field Equations Above $M_{\mathrm{VR}}$](the-self-dual-field-equations-above-m-c-the-bpst-transcription-and-the-sixteen-collective-coordinates.html). The solution this gas is made of.
- [The Large-Coupling Action Above $M_{\mathrm{VR}}$](the-large-coupling-action-above-m-c-the-euclidean-weight-sixteen-moduli-and-an-angle-that-rotates-away.html). The weight and the prefactor.
- [The Large-Coupling Corner Above $M_{\mathrm{VR}}$](../articles_internal/archives/Approximations/the-large-coupling-corner-above-m-c-the-removable-angle-and-the-weight-between-ten-to-the-minus-forty-seven-and-ten-to-the-minus-two-hundred-and-two.html). The corner and its three absences.
- [The $\mathrm{SU}(4)$ Fluid Equations](su4-fluid-equations-from-the-primordial-action.html). Where $\theta_{4}$ is the helicity's coefficient.
- [The Tree-Level Fluid Above $M_{\mathrm{VR}}$](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html). The other corner's zero stratification.
- [The Primordial Vacuum](the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html). The trace's classical zero and its quantum source.
