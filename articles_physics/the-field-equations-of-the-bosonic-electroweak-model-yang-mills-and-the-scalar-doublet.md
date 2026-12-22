# __The Field Equations of the Bosonic Electroweak Model: Yang–Mills and the Scalar Doublet__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The field equations of the bosonic electroweak model are the Yang–Mills equations for the three $\mathrm{SU}(2)_L$ connections, the Maxwell equation for the hypercharge connection, and the gauged scalar equation for the doublet. There is no spin-half current in the gauge equations and no Dirac equation in the system.

**The answer.**

$$
\boxed{\;
D_{\imath} F_{a,\imath\jmath}=g\,j_{a,\jmath},\qquad
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}\,j_{Y,\jmath},\qquad
D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0\;}
$$

The currents are the doublet's own:

$$
j_{a,\jmath}=i\Bigl[H^\dagger\tau_{a}D_{\jmath} H-(D_{\jmath} H)^\dagger\tau_{a}H\Bigr],
\qquad
j_{Y,\jmath}=i\Bigl[H^\dagger Y_{\mathrm{hch}}D_{\jmath} H-(D_{\jmath} H)^\dagger Y_{\mathrm{hch}}H\Bigr].
$$

The covariant derivatives are $D_{\imath}=\partial_{\imath}+ig\tau_aW_{a,\imath}+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath}$ in the representation of $H$. The field equations are the Euler–Lagrange equations of [The Density and the Action](the-density-and-the-action-of-the-bosonic-electroweak-model-three-curvatures-the-scalar-kinetic-and-the-potential.html).

## The Yang–Mills Equations

The $\mathrm{SU}(2)_L$ curvature is $F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath}$. Its covariant divergence is

$$
D_{\imath} F_{a,\imath\jmath}
=\partial_{\imath} F_{a,\imath\jmath}+g\epsilon_{abc}W_{b,\imath} F_{c,\imath\jmath}
=g\,j_{a,\jmath}.
$$

The ordinary divergence does not vanish: it fails by the connection term. That is the non-abelian statement that the colour-like charge is covariantly and not ordinarily conserved. The equation is the Standard Model's Yang–Mills equation with the spin-half and colour currents removed; the only source is the scalar doublet.

The Bianchi identity,

$$
D_{\imath}\widetilde F_{a,\imath\jmath}=0,
\qquad
\widetilde F_{a,\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{a,\rho\sigma},
$$

is kinematic and follows from $F=dW+gW\wedge W$.

## The Hypercharge Equation

The abelian curvature $B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath}$ obeys

$$
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}\,j_{Y,\jmath},
$$

and its Bianchi identity is $\partial_{\imath}\widetilde B_{\imath\jmath}=0$. The ordinary divergence of the left side vanishes identically, so

$$
\partial_{\jmath} j_{Y,\jmath}=0.
$$

The hypercharge current is conserved in the ordinary sense because the abelian curvature has no commutator term. This is the current that becomes the electromagnetic current after the neutral rotation; the photon couples to the combination $Q=T_3+Y$.

**Current conservation.** The scalar current is covariantly conserved,

$$
D_{\jmath} j_{a,\jmath}=0
$$

in the background connection, as follows from the manifest gauge invariance of the action. The source is the doublet, not a spin-half current; no separate conserved number current exists in the model.

## The Scalar Equation

Varying $S$ with respect to $H^\dagger$ gives

$$
-D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0,
$$

or

$$
D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0 .
$$

This is the gauged Klein–Gordon equation with the electroweak covariant derivative and the Mexican-hat potential. Its real and imaginary components in the doublet chart give the modulus equation and the three Goldstone equations. In unitary gauge the three Goldstones are set to zero and the equation reduces to the Higgs equation.

The complex conjugate equation follows from the variation with respect to $H$. There is no Dirac equation and no spinor index anywhere in the system.

## The Gauss Law and Constraints

The temporal components of the vector equations contain no $\partial_t^2$ of $W_{a,0}$ or $B_0$ before symmetry breaking: the four connections have no mass term in the symmetric phase. They are the Gauss constraints,

$$
D_i F_{a,i0}=g\,j_{a,0},\qquad
\partial_i B_{i0}=g_{\mathrm Y}\,j_{Y,0},
$$

which determine the temporal potentials from the charges up to gauge transformations. After symmetry breaking, one combination is the photon's Gauss law and the other three are the constraints of the massive vectors; the longitudinal modes are the eaten Goldstones.

## The Broken-Phase Equations

In the mass basis the equations become

$$
\partial_{\imath} F_{\imath\jmath}=e\,j_{\mathrm{em},\jmath},
$$

for the photon, and

$$
\partial_{\imath} Z_{\imath\jmath}+M_Z^2 Z_{\jmath}=j_{Z,\jmath},
\qquad
D_{\imath} W_{\pm,\imath\jmath}+M_W^2 W_{\pm,\jmath}=j_{W,\pm,\jmath},
$$

for the massive vectors, together with the Higgs equation

$$
(\Box+m_h^2)h+\cdots=0
$$

where the ellipsis contains the Higgs–vector and Higgs self-interactions. The photon equation has a conserved electromagnetic current; the massive vector equations are Proca equations with sources and their divergences enforce the constraints on the longitudinal components.

## Variation of the Action and the Scalar Currents

The action is

$$
S=\int d^4x\left[
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath}
+(D_{\imath} H)^\dagger D_{\imath} H
+\mu^2H^\dagger H-\lambda(H^\dagger H)^2
\right].
$$

Varying with respect to $W_{a,\jmath}$ gives

$$
D_{\imath} F_{a,\imath\jmath}=g\,j_{a,\jmath},
\qquad
j_{a,\jmath}=i\left[H^\dagger\tau_{a}D_{\jmath} H-(D_{\jmath} H)^\dagger\tau_{a}H\right],
$$

where the covariant derivative on the adjoint indices is $D_{\imath} X_{a}=\partial_{\imath} X_{a}+g\epsilon_{abc}W_{b,\imath} X_{c}$ and $\tau_{a}=\sigma_{a}/2$ acts on the doublet. Varying with respect to $B_{\jmath}$ gives

$$
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}\,j_{Y,\jmath},
\qquad
j_{Y,\jmath}=i\left[H^\dagger Y_{\mathrm{hch}}D_{\jmath} H-(D_{\jmath} H)^\dagger Y_{\mathrm{hch}}H\right],
$$

with $Y_{\mathrm{hch}}=\tfrac12$. Varying with respect to $H^\dagger$ gives the gauged scalar equation

$$
D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0.
$$

These equations are the Euler–Lagrange equations of the density; there is no spin-half current and no Dirac equation because there is no spin-half field. The current $j_{a,\jmath}$ is the $\mathrm{SU}(2)_L$ current carried by the doublet, and $j_{Y,\jmath}$ is its hypercharge current. The factor $\tau_{a}$ in $j_{a,\jmath}$ includes the generator normalisation; the corresponding $W_{a}$ coupling in $D_{\imath}$ is $g\tau_{a}$, so the factor of $g$ on the right-hand side of the Yang–Mills equation is the same coupling that appears in the covariant derivative.

The scalar equation can be written in components. With $H=(H_{+},H_{0})^T$, the upper and lower components obey coupled equations through the covariant derivative. In the unitary gauge $H=(0,(v+h)/\sqrt2)^T$, the three Goldstone equations are replaced by the conditions that the eaten modes vanish, and the remaining equation is the nonlinear Higgs equation

$$
\Box h+m_h^2h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0.
$$

The cubic and quartic terms come from the expansion of $V(H)$ around the vacuum; the mass term is $m_h^2=2\lambda v^2$. The equation is the same as in the pure Higgs sector, with the difference that here the Higgs also couples to $W_{\pm}$ and $Z$ through the covariant derivative.

## Current Conservation and the Gauss Law

The non-abelian current is covariantly conserved on shell. Taking the covariant divergence of the Yang–Mills equation,

$$
D_{\jmath} D_{\imath} F_{a,\imath\jmath}=g D_{\jmath} j_{a,\jmath},
$$

and using the Bianchi identity and the antisymmetry of $F_{a,\imath\jmath}$ gives $D_{\jmath} j_{a,\jmath}=0$ for the matter current in the background connection. The hypercharge current is ordinarily conserved,

$$
\partial_{\jmath} j_{Y,\jmath}=0,
$$

because the abelian curvature has no commutator term. In the broken basis the electromagnetic current $j_{\mathrm{em},\jmath}$ is the linear combination of $j_{3,\jmath}$ and $j_{Y,\jmath}$ that couples to $A_{\imath}$; it is conserved because the photon is massless and the residual $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken. The $Z$ current is the orthogonal combination and is conserved only in the sense allowed by the massive divergence equation; the Proca divergence enforces the constraint $\partial\cdot Z=0$ in the free limit.

The temporal components of the equations are the Gauss constraints. In the symmetric phase, with $W_{a,0}$ and $B_0$ the temporal potentials,

$$
D_i F_{a,i0}=g\,j_{a,0},
\qquad
\partial_i B_{i0}=g_{\mathrm Y}\,j_{Y,0}.
$$

These equations contain no second time derivative of the temporal potentials; they constrain the charges and the longitudinal parts of the connections. In the broken phase one combination is the photon Gauss law and the orthogonal combination is the constraint associated with the massive $Z$. The longitudinal polarisations of $W_{\pm}$ and $Z$ are the eaten Goldstones; their equations are consequences of the scalar equation and the gauge constraints, not independent dynamical equations.

## The Broken-Phase Equations

In the mass basis, the photon field satisfies

$$
\partial_{\imath} F_{\imath\jmath}=e\,j_{\mathrm{em},\jmath},
\qquad
j_{\mathrm{em},\jmath}=j_{3,\jmath}+j_{Y,\jmath},
$$

because $Q=T_3+Y$ and $A_{\imath}=\sin\theta_W W_{3,\imath}+\cos\theta_W B_{\imath}$. The massive neutral field obeys

$$
\partial_{\imath} Z_{\imath\jmath}+M_Z^2Z_{\jmath}=j_{Z,\jmath},
$$

and the charged vectors obey

$$
D_{\imath} W_{\pm,\imath\jmath}+M_W^2W_{\pm,\jmath}=j_{\pm,\jmath},
$$

where $D_{\imath}$ is the covariant derivative with respect to the photon field in the broken basis and $j_{Z,\jmath}$, $j_{\pm,\jmath}$ are the corresponding combinations of the scalar currents. The divergence of the $Z$ equation gives

$$
M_Z^2\partial_{\jmath} Z_{\jmath}=\partial_{\jmath} j_{Z,\jmath},
$$

so the longitudinal component is not an independent propagating mode in the free theory; it is sourced by the scalar current and constrained by the divergence. The charged equations have the analogous constraint with the photon coupling. The Higgs equation is

$$
(\Box+m_h^2)h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3
+\frac{m_h^2}{v}W_{+,\imath} W_{-,\imath}
+\frac{m_h^2}{2v}Z_{\imath} Z_{\imath}+\cdots=0,
$$

where the displayed terms are the cubic and quartic self-couplings and the $hVV$ interactions; the exact coefficients follow from the broken Lagrangian. There is no spin-half equation, no Dirac current and no colour equation.

## Comparison with the Parent and with Pure Gauge Theory

In the parent Standard Model the Yang–Mills equations have an additional colour current from quarks and gluons, the hypercharge equation has a spin-half hypercharge current, and the scalar equation is accompanied by Dirac equations for the twelve spin-half species with Yukawa sources. In this category those currents and equations are absent; the only source of the gauge fields is the scalar doublet. This simplifies the system considerably: the non-abelian equation is sourced by a single complex doublet rather than by many species, and there is no fermion current to carry baryon or lepton number.

In pure Yang–Mills theory there is no source at all, and the equations are $D_{\imath} F_{a,\imath\jmath}=0$ with the standard topologically nontrivial solutions. Here the scalar source is present and breaks the gauge symmetry spontaneously; in the broken phase the $W$ and $Z$ acquire masses and the source becomes the Higgs and Goldstone currents. The equations are still gauge invariant and retain the non-abelian structure; the difference from pure Yang–Mills is the presence of the scalar condensate and the consequent mass terms.

## Checks on the Field Equations

First, the number of independent gauge equations is four: three $\mathrm{SU}(2)_L$ components and one hypercharge component. Second, the scalar equation is one complex doublet equation, equivalently four real equations. Third, the currents are the scalar currents; there is no spin-half current and no colour current. Fourth, the abelian hypercharge current is ordinarily conserved and the non-abelian current is covariantly conserved. Fifth, the Gauss law fixes the temporal components in the symmetric phase; after breaking the photon equation is Maxwell and the massive equations are Proca with sources. Sixth, the scalar equation in the broken gauge reduces to the nonlinear Higgs equation with the correct mass, cubic and quartic coefficients. These checks verify that the field equations are the correct Euler–Lagrange equations of the complete density and contain no fermionic or colour degrees of freedom.

## Standing

The parent equations are [The Field Equations of the Standard Model: Yang–Mills, Dirac and Klein–Gordon on Its Own Fields](the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html). The electroweak equations are [The Lagrangian and the Electroweak Theory](the-lagrangian-and-the-electroweak-theory.html). This article removes the Dirac equation and the spin-half source terms and keeps the gauge-scalar system intact.

## Checks

1. Three non-abelian Yang–Mills equations with scalar current $j_{a,\jmath}$.
2. One abelian hypercharge equation with scalar current $j_{Y,\jmath}$.
3. One gauged scalar equation for the doublet.
4. Currents are covariantly conserved; the abelian current is ordinarily conserved.
5. No spin-half current, no Dirac equation, no colour current.
6. Gauss law constrains $W_{a,0},B_0$ in the symmetric phase.
7. After breaking, the photon equation is Maxwell with conserved $j_{\mathrm{em}}$ and the massive equations are Proca with sources.

## Summary

The field equations are the Yang–Mills equations for $W_{a,\imath}$, the abelian equation for $B_{\imath}$, and the gauged Klein–Gordon equation for the doublet. The only source currents are the scalar doublet's; there is no spin-half current and no Dirac equation.

The abelian current is ordinarily conserved, the non-abelian current only covariantly, and the Gauss law fixes the temporal components. In the broken basis the system becomes Maxwell for the photon, Proca equations for $W_{\pm}$ and $Z$, and the Higgs equation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $F_{a,\imath\jmath}$, $B_{\imath\jmath}$ | Gauge curvatures |
| $D_{\imath}$ | Gauge-covariant derivative |
| $j_{a,\jmath}$, $j_{Y,\jmath}$ | Scalar currents for $\mathrm{SU}(2)_L$ and hypercharge |
| $H$ | Complex scalar doublet |
| $M_W$, $M_Z$, $m_h$ | Masses in the broken phase |

## Further Reading

- [The Field Equations of the Standard Model](the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html). The parent system.
- [The Density and the Action of the Bosonic Electroweak Model](the-density-and-the-action-of-the-bosonic-electroweak-model-three-curvatures-the-scalar-kinetic-and-the-potential.html). The action varied here.
- [The Solutions of the Bosonic Electroweak Model](the-solutions-of-the-bosonic-electroweak-model-the-w-and-z-bosons-the-doublet-and-the-three-goldstones.html). The solutions of this system.
