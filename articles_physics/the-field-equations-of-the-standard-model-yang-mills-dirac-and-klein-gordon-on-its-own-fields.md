# __The Field Equations of the Standard Model: Yang–Mills, Dirac and Klein–Gordon on Its Own Fields__

----> <a href="../articles_physics_simplified/the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Standard Model is usually stated as a Lagrangian density. What are its equations of motion, and which of them is new?

**The answer.** None is new. The Standard Model is the generic field equations applied to its own fields. The connection sector obeys the Yang–Mills equation with the fermion and scalar currents; the fermion sector obeys the Dirac equation with the Yukawa mass matrix; the Higgs doublet obeys the Klein–Gordon equation with the potential. The general derivations are [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html) and [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html); the sector instances are the strong and electroweak field equations below.

**What is new is the content, not the grammar.** The Standard Model supplies twelve connection fields, twelve fermion species and one scalar doublet, and it supplies the couplings and the vacuum that tie them together. The equations themselves are the ones the Generic Model already writes. An article that presented them as a new derivation would be claiming a result the algebra does not give.

**The count, stated once.** Twelve connection fields in three factors — eight gluons, three weak vectors and one hypercharge vector; twelve fermion species in twenty-four fields, with colour and value; one complex doublet, four real components. The equations are coupled: the fermion and scalar currents source the connections, the connections enter the covariant derivatives of the fermions and the scalar, and the Yukawa block couples the fermions to the scalar.

## The Connection Sector: Twelve Fields, One Equation

The connection sector is the twelve fields of $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. The four electroweak connections $W_{1},W_{2},W_{3},B$ are the ones that mix at the vacuum; the eight gluons $G_{a}$ are the ones that do not. Both obey the same equation,

$$
\boxed{\;\sum_{\imath}D_{\imath}F_{\imath\jmath}=J_{\jmath},
\qquad
D_{\imath}=\partial/\partial R_{\imath}+i\kappa A_{\imath},
\qquad
F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}+i\kappa[A_{\imath},A_{\jmath}]\;}
$$

with the coupling and the generator normalisation of the factor. The curvature and the adjoint covariant derivative are [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html)'s; the derivation of the equation from the curvature's square is [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html)'s. This article does not repeat either.

The current is the Noether current of the fermion and scalar fields. For the strong factor it is the quark current,

$$
J_{\jmath,a}=g_{s}\left(i\bar q\,\vec e_{\jmath}\,T_{a}\,q\,\vec e_{\mathrm{spt}(\jmath)}\right),
$$

and for the electroweak factor it is the sum of the chiral fermion currents and the scalar current,

$$
J_{\jmath,a}=g\left(i\bar{\tilde{Ξ}}\,\vec e_{\jmath}\,T_{a}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\jmath)}\right)
+g\,\Bigl(H^{\dagger}T_{a}D_{\jmath}H-(D_{\jmath}H)^{\dagger}T_{a}H\Bigr),
\qquad
J_{Y,\jmath}=g_{Y}\,\bar{\tilde{Ξ}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}Y\tilde{Ξ}
+g_{Y}\Bigl(H^{\dagger}YD_{\jmath}H-(D_{\jmath}H)^{\dagger}YH\Bigr).
$$

The scalar current is the part the pure gauge theory does not have. It is the reason the electroweak connection equation is not QCD with a different group: the Higgs carries the quantum numbers and the vacuum gives it a background, so the current has a term proportional to $v^{2}$ and the connection acquires a mass.

**The covariant conservation is not an extra equation.** Acting on the equation with $D_{\jmath}$ and using the Bianchi identity gives $D_{\jmath}J_{\jmath}=0$. The conservation is the compatibility of the equation with the curvature's identity, not a separate law imposed on the current.

## The Fermion Sector: Twelve Species, One Dirac Equation

The fermion sector is twelve species — six quarks and six leptons — in twenty-four fields once colour and value are counted. Each species obeys

$$
\boxed{\;(-\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}-M_{f})\tilde{Ξ}_{f}=0,\;}
$$

where $D_{\imath}$ contains the gluon, the weak and the hypercharge connections in the representation of the field, and $M_{f}$ is the mass matrix produced by the Yukawa block. For a single species the matrix is the number $y_{f}v/\sqrt2$; for the quarks it is the matrix that the CKM rotation diagonalises, and for the leptons the matrix that the PMNS rotation diagonalises.

**The mass matrix is not an input separate from the Yukawa block.** It is the Yukawa matrix evaluated at the vacuum, $M_{f}=y_{f}v/\sqrt2$. The same object that gives the fermion its mass gives the $h\bar ff$ coupling, because the Yukawa term is linear in the scalar and the vacuum is the constant part. The article that writes the nine masses and the one the minimal model omits is [The Nine Dirac Masses and the Tenth the Minimal Model Omits](the-nine-dirac-masses-and-the-tenth-the-minimal-model-omits.html); the block that produces them is [The $h\bar ff$ Pieces](the-hff-pieces-nine-couplings-fixed-by-nine-masses.html).

**The chiral structure is in the covariant derivative, not in the mass term.** The left-handed fields are doublets of $\mathrm{SU}(2)_L$; the right-handed fields are singlets. The Dirac equation is the same equation for both; what differs is the representation that $D_{\imath}$ acts on. The mass term couples the two, and that coupling is the only place the two values meet.

## The Scalar Sector: One Doublet, One Klein–Gordon Equation

The scalar sector is one complex doublet $H$, four real components. It obeys

$$
\boxed{\;D_{\imath}D_{\imath}H+\frac{\partial V}{\partial H^{\dagger}}=0,
\qquad
V(H)=-\mu^{2}H^{\dagger}H+\lambda(H^{\dagger}H)^{2}.\;}
$$

The equation is the Klein–Gordon equation with the potential, written covariantly. In the unbroken phase the minimum is at the origin and the four components are degenerate. In the broken phase the minimum is at $H^{\dagger}H=v^{2}/2$, three components are eaten by the $W$ and $Z$, and the fourth is the physical Higgs. The mass is the curvature of the potential at the minimum,

$$
m_{h}^{2}=2\lambda v^{2},
$$

and the would-be Goldstone equations are the three flat directions. The article that works the breaking and the masses is [Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html); the mechanism in the algebra is [The Higgs Mechanism in Biquaternionic Form](the-higgs-mechanism-in-biquaternionic-form.html).

**The scalar equation is the only one with a background.** The fermion and connection equations are solved on a vacuum; the scalar equation determines the vacuum. That is why the scalar sector is where the Standard Model's scale enters, and why the tadpole condition — the vanishing of the linear term at the minimum — is a statement about the vacuum and not about a coupling.

## The Coupled System

The three equations are one system. The connection equation has the fermion and scalar currents on the right; the fermion equation has the connections in the covariant derivative and the scalar in the mass; the scalar equation has the connections in the covariant derivative and its own potential. No equation closes on its own.

**The counting.** Twelve connection fields, twelve fermion species, one doublet. The connections have $2$ physical polarisations each after the Gauss law, the fermions have $2$ spin states each, and the scalar has one physical state after the three Goldstones are eaten. The count is the one [The Unitary-Gauge Image](the-unitary-gauge-image-the-lineage-of-every-piece-and-where-the-three-goldstones-went.html) carries.

**The gauge fixing.** The connection equation is degenerate along the gauge orbit. A gauge-fixing term and the ghosts are required before the propagator exists; the $R_\xi$ conditions and the Goldstone equivalence theorem are [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html)'s. The field equations themselves are gauge invariant; the propagators are not.

**The conservation.** The fermion current is conserved by the Dirac equation; the scalar current is conserved by the scalar equation; the total current is conserved by the connection equation. The three statements are one statement about the invariance of the density.

## The Sector Instances

The strong and electroweak field equations are the same equation read on different factors and different currents. The strong instances are [The Nonlinear Sigma Model in Biquaternionic Form](the-nonlinear-sigma-model-in-biquaternionic-form.html), [The Skyrme Model and the Topological Baryon in Biquaternionic Form](the-skyrme-model-and-the-topological-baryon-in-biquaternionic-form.html) and [The Axion and the Peccei–Quinn Mechanism in Biquaternionic Form](the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form.html); the electroweak instances are [The $W$, $Z$ and $W_R$ Bosons in Biquaternionic Form](the-w-and-z-bosons-in-biquaternionic-form.html), [The Stueckelberg Mechanism in Biquaternionic Form](the-stueckelberg-mechanism-in-biquaternionic-form.html), [The Majorana Equation in Biquaternionic Form](the-majorana-equation-in-biquaternionic-form.html) and [The Higgs Mechanism in Biquaternionic Form](the-higgs-mechanism-in-biquaternionic-form.html).

**What the instances add.** The strong articles add the confinement regime and the topological solutions. The electroweak articles add the mass generation, the mixing and the Goldstone equivalence. Neither adds a new field equation; both add the content that the equation is read on.

## What the Article Does Not Do

It does not derive the Yang–Mills equation, the Dirac equation or the Klein–Gordon equation. The derivations are the Generic Model's, and the links above are the derivation. It does not solve the equations: no propagator, no cross section, no bound state, no non-perturbative solution. It does not quantise: the path integral, the regulator and the one-loop coefficient are later rungs. It does not include gravity: the frame is not a connection of the Standard Model, and the gravitational equation is the Gravity and Cosmology category's.

**What it does do.** It states the three equations in one place, fixes the count, and names the current that each connection equation carries. That is the content the removed menu overview carried, and the content a reader needs before the strong and electroweak instances.

## The Checks

- **The connection count.** $8+3+1=12$ fields; the four electroweak connections are the ones that mix, the eight gluons are the ones that do not.
- **The fermion count.** Six quarks and six leptons, twelve species; twenty-four fields with colour and chirality.
- **The scalar count.** One complex doublet, four real components; three eaten, one physical.
- **The current count.** One fermion current and one scalar current per factor; the total is conserved by the connection equation.
- **The mass count.** Nine fermion masses and one Higgs mass; the vector masses are images of $g,g_{Y},v$, not independent parameters.

## Summary

The Standard Model's field equations are the generic equations applied to its own fields. The twelve connections obey the Yang–Mills equation with the fermion and scalar currents; the twelve fermions obey the Dirac equation with the Yukawa mass matrix; the Higgs doublet obeys the Klein–Gordon equation with the potential. The equations are coupled, gauge invariant and degenerate along the gauge orbit; the currents are the Noether currents of the density; the conservation is the compatibility of the connection equation with the Bianchi identity. The strong and electroweak articles are the instances, not new equations. The count is twelve connections, twelve fermions and one doublet, and the couplings, masses and vacuum are the Standard Model's content.

## Summary of Notation

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| symbol | meaning |
|---|---|
| $A_{\imath}$ | a connection field; $G_{a}$, $W_{a}$, $B$ for the three factors |
| $F_{\imath\jmath}$ | the curvature, $[D_{\imath},D_{\jmath}]$ |
| $D_{\imath}$ | the covariant derivative, $\partial_{\imath}+i\kappa A_{\imath}$ |
| $J_{\jmath}$ | the total current, fermion plus scalar |
| $\tilde{Ξ}_{f}$ | a fermion field of species $f$ |
| $M_{f}$ | the Yukawa mass matrix at the vacuum, $y_{f}v/\sqrt2$ |
| $H$ | the Higgs doublet |
| $V(H)$ | the scalar potential, $-\mu^{2}H^{\dagger}H+\lambda(H^{\dagger}H)^{2}$ |
| $v$ | the vacuum value, $8.05\times10^{-18}$ |
| $m_{h}$ | the Higgs mass, $\sqrt{2\lambda v^{2}}$ |

## Further Reading

- [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html). The derivation of the connection equation and its current.
- [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html). The currents that the equations carry.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The density whose variation gives these equations.
- [The Strong Force: The Field Equation](the-nonlinear-sigma-model-in-biquaternionic-form.html). The strong instance.
- [The Electroweak Force: The Field Equation](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The electroweak instance.
- [The Unitary-Gauge Image](the-unitary-gauge-image-the-lineage-of-every-piece-and-where-the-three-goldstones-went.html). The physical fields after the Goldstones are eaten.
