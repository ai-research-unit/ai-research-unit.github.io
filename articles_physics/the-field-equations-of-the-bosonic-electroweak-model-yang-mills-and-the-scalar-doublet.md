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
D_\mu F_{a,\mu\nu}=g\,j_{a,\nu},\qquad
\partial_\mu B_{\mu\nu}=g_{\mathrm Y}\,j_{Y,\nu},\qquad
D_\mu D_{\mu} H+\mu^2H-2\lambda(H^\dagger H)H=0\;}
$$

The currents are the doublet's own:

$$
j_{a,\nu}=i\Bigl[H^\dagger\tau_{a}D_{\nu} H-(D_{\nu} H)^\dagger\tau_{a}H\Bigr],
\qquad
j_{Y,\nu}=i\Bigl[H^\dagger Y_{\mathrm{hch}}D_{\nu} H-(D_{\nu} H)^\dagger Y_{\mathrm{hch}}H\Bigr].
$$

The covariant derivatives are $D_\mu=\partial_\mu+ig\tau_aW_{a,\mu}+ig_{\mathrm Y}Y_{\mathrm{hch}}B_\mu$ in the representation of $H$. The field equations are the Euler–Lagrange equations of [The Density and the Action](the-density-and-the-action-of-the-bosonic-electroweak-model-three-curvatures-the-scalar-kinetic-and-the-potential.html).

## The Yang–Mills Equations

The $\mathrm{SU}(2)_L$ curvature is $F_{a,\mu\nu}=\partial_\mu W_{a,\nu}-\partial_\nu W_{a,\mu}+g\epsilon_{abc}W_{b,\mu} W_{c,\nu}$. Its covariant divergence is

$$
D_\mu F_{a,\mu\nu}
=\partial_\mu F_{a,\mu\nu}+g\epsilon_{abc}W_{b,\mu} F_{c,\mu\nu}
=g\,j_{a,\nu}.
$$

The ordinary divergence does not vanish: it fails by the connection term. That is the non-abelian statement that the colour-like charge is covariantly and not ordinarily conserved. The equation is the Standard Model's Yang–Mills equation with the spin-half and colour currents removed; the only source is the scalar doublet.

The Bianchi identity,

$$
D_\mu\widetilde F_{a,\mu\nu}=0,
\qquad
\widetilde F_{a,\mu\nu}=\tfrac12\epsilon_{\mu\nu\rho\sigma}F_{a,\rho\sigma},
$$

is kinematic and follows from $F=dW+gW\wedge W$.

## The Hypercharge Equation

The abelian curvature $B_{\mu\nu}=\partial_\mu B_\nu-\partial_\nu B_\mu$ obeys

$$
\partial_\mu B_{\mu\nu}=g_{\mathrm Y}\,j_{Y,\nu},
$$

and its Bianchi identity is $\partial_\mu\widetilde B_{\mu\nu}=0$. The ordinary divergence of the left side vanishes identically, so

$$
\partial_\nu j_{Y,\nu}=0.
$$

The hypercharge current is conserved in the ordinary sense because the abelian curvature has no commutator term. This is the current that becomes the electromagnetic current after the neutral rotation; the photon couples to the combination $Q=T_3+Y$.

**Current conservation.** The scalar current is covariantly conserved,

$$
D_\nu j_{a,\nu}=0
$$

in the background connection, as follows from the manifest gauge invariance of the action. The source is the doublet, not a spin-half current; no separate conserved number current exists in the model.

## The Scalar Equation

Varying $S$ with respect to $H^\dagger$ gives

$$
-D_\mu D_{\mu} H+\mu^2H-2\lambda(H^\dagger H)H=0,
$$

or

$$
D_\mu D_{\mu} H+\mu^2H-2\lambda(H^\dagger H)H=0 .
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
\partial_\mu F_{\mu\nu}=e\,j_{\mathrm{em},\nu},
$$

for the photon, and

$$
\partial_\mu Z_{\mu\nu}+M_Z^2 Z_{\nu}=j_{Z,\nu},
\qquad
D_\mu W_{\pm,\mu\nu}+M_W^2 W_{\pm,\nu}=j_{W,\pm,\nu},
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
-\frac14F_{a,\mu\nu}F_{a,\mu\nu}
-\frac14B_{\mu\nu}B_{\mu\nu}
+(D_\mu H)^\dagger D_{\mu} H
+\mu^2H^\dagger H-\lambda(H^\dagger H)^2
\right].
$$

Varying with respect to $W_{a,\nu}$ gives

$$
D_\mu F_{a,\mu\nu}=g\,j_{a,\nu},
\qquad
j_{a,\nu}=i\left[H^\dagger\tau_{a}D_{\nu} H-(D_{\nu} H)^\dagger\tau_{a}H\right],
$$

where the covariant derivative on the adjoint indices is $D_\mu X_{a}=\partial_\mu X_{a}+g\epsilon_{abc}W_{b,\mu} X_{c}$ and $\tau_{a}=\sigma_{a}/2$ acts on the doublet. Varying with respect to $B_\nu$ gives

$$
\partial_\mu B_{\mu\nu}=g_{\mathrm Y}\,j_{Y,\nu},
\qquad
j_{Y,\nu}=i\left[H^\dagger Y_{\mathrm{hch}}D_{\nu} H-(D_{\nu} H)^\dagger Y_{\mathrm{hch}}H\right],
$$

with $Y_{\mathrm{hch}}=\tfrac12$. Varying with respect to $H^\dagger$ gives the gauged scalar equation

$$
D_\mu D_{\mu} H+\mu^2H-2\lambda(H^\dagger H)H=0.
$$

These equations are the Euler–Lagrange equations of the density; there is no spin-half current and no Dirac equation because there is no spin-half field. The current $j_{a,\nu}$ is the $\mathrm{SU}(2)_L$ current carried by the doublet, and $j_{Y,\nu}$ is its hypercharge current. The factor $\tau_{a}$ in $j_{a,\nu}$ includes the generator normalisation; the corresponding $W_{a}$ coupling in $D_\mu$ is $g\tau_{a}$, so the factor of $g$ on the right-hand side of the Yang–Mills equation is the same coupling that appears in the covariant derivative.

The scalar equation can be written in components. With $H=(H_{+},H_{0})^T$, the upper and lower components obey coupled equations through the covariant derivative. In the unitary gauge $H=(0,(v+h)/\sqrt2)^T$, the three Goldstone equations are replaced by the conditions that the eaten modes vanish, and the remaining equation is the nonlinear Higgs equation

$$
\Box h+m_h^2h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3=0.
$$

The cubic and quartic terms come from the expansion of $V(H)$ around the vacuum; the mass term is $m_h^2=2\lambda v^2$. The equation is the same as in the pure Higgs sector, with the difference that here the Higgs also couples to $W_{\pm}$ and $Z$ through the covariant derivative.

## Current Conservation and the Gauss Law

The non-abelian current is covariantly conserved on shell. Taking the covariant divergence of the Yang–Mills equation,

$$
D_\nu D_\mu F_{a,\mu\nu}=g D_\nu j_{a,\nu},
$$

and using the Bianchi identity and the antisymmetry of $F_{a,\mu\nu}$ gives $D_\nu j_{a,\nu}=0$ for the matter current in the background connection. The hypercharge current is ordinarily conserved,

$$
\partial_\nu j_{Y,\nu}=0,
$$

because the abelian curvature has no commutator term. In the broken basis the electromagnetic current $j_{\mathrm{em},\nu}$ is the linear combination of $j_{3,\nu}$ and $j_{Y,\nu}$ that couples to $A_\mu$; it is conserved because the photon is massless and the residual $\mathrm{U}(1)_{\mathrm{em}}$ is unbroken. The $Z$ current is the orthogonal combination and is conserved only in the sense allowed by the massive divergence equation; the Proca divergence enforces the constraint $\partial\cdot Z=0$ in the free limit.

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
\partial_\mu F_{\mu\nu}=e\,j_{\mathrm{em},\nu},
\qquad
j_{\mathrm{em},\nu}=j_{3,\nu}+j_{Y,\nu},
$$

because $Q=T_3+Y$ and $A_\mu=\sin\theta_W W_{3,\mu}+\cos\theta_W B_\mu$. The massive neutral field obeys

$$
\partial_\mu Z_{\mu\nu}+M_Z^2Z_{\nu}=j_{Z,\nu},
$$

and the charged vectors obey

$$
D_\mu W_{\pm,\mu\nu}+M_W^2W_{\pm,\nu}=j_{\pm,\nu},
$$

where $D_\mu$ is the covariant derivative with respect to the photon field in the broken basis and $j_{Z,\nu}$, $j_{\pm,\nu}$ are the corresponding combinations of the scalar currents. The divergence of the $Z$ equation gives

$$
M_Z^2\partial_\nu Z_{\nu}=\partial_\nu j_{Z,\nu},
$$

so the longitudinal component is not an independent propagating mode in the free theory; it is sourced by the scalar current and constrained by the divergence. The charged equations have the analogous constraint with the photon coupling. The Higgs equation is

$$
(\Box+m_h^2)h+\frac{3m_h^2}{2v}h^2+\frac{m_h^2}{2v^2}h^3
+\frac{m_h^2}{v}W_{+,\mu} W_{-,\mu}
+\frac{m_h^2}{2v}Z_\mu Z_{\mu}+\cdots=0,
$$

where the displayed terms are the cubic and quartic self-couplings and the $hVV$ interactions; the exact coefficients follow from the broken Lagrangian. There is no spin-half equation, no Dirac current and no colour equation.

## Comparison with the Parent and with Pure Gauge Theory

In the parent Standard Model the Yang–Mills equations have an additional colour current from quarks and gluons, the hypercharge equation has a spin-half hypercharge current, and the scalar equation is accompanied by Dirac equations for the twelve spin-half species with Yukawa sources. In this category those currents and equations are absent; the only source of the gauge fields is the scalar doublet. This simplifies the system considerably: the non-abelian equation is sourced by a single complex doublet rather than by many species, and there is no fermion current to carry baryon or lepton number.

In pure Yang–Mills theory there is no source at all, and the equations are $D_\mu F_{a,\mu\nu}=0$ with the standard topologically nontrivial solutions. Here the scalar source is present and breaks the gauge symmetry spontaneously; in the broken phase the $W$ and $Z$ acquire masses and the source becomes the Higgs and Goldstone currents. The equations are still gauge invariant and retain the non-abelian structure; the difference from pure Yang–Mills is the presence of the scalar condensate and the consequent mass terms.

## Checks on the Field Equations

First, the number of independent gauge equations is four: three $\mathrm{SU}(2)_L$ components and one hypercharge component. Second, the scalar equation is one complex doublet equation, equivalently four real equations. Third, the currents are the scalar currents; there is no spin-half current and no colour current. Fourth, the abelian hypercharge current is ordinarily conserved and the non-abelian current is covariantly conserved. Fifth, the Gauss law fixes the temporal components in the symmetric phase; after breaking the photon equation is Maxwell and the massive equations are Proca with sources. Sixth, the scalar equation in the broken gauge reduces to the nonlinear Higgs equation with the correct mass, cubic and quartic coefficients. These checks verify that the field equations are the correct Euler–Lagrange equations of the complete density and contain no fermionic or colour degrees of freedom.

## Standing

The parent equations are [The Field Equations of the Standard Model: Yang–Mills, Dirac and Klein–Gordon on Its Own Fields](the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html). The electroweak equations are [The Lagrangian and the Electroweak Theory](the-lagrangian-and-the-electroweak-theory.html). This article removes the Dirac equation and the spin-half source terms and keeps the gauge-scalar system intact.

## Checks

1. Three non-abelian Yang–Mills equations with scalar current $j_{a,\nu}$.
2. One abelian hypercharge equation with scalar current $j_{Y,\nu}$.
3. One gauged scalar equation for the doublet.
4. Currents are covariantly conserved; the abelian current is ordinarily conserved.
5. No spin-half current, no Dirac equation, no colour current.
6. Gauss law constrains $W_{a,0},B_0$ in the symmetric phase.
7. After breaking, the photon equation is Maxwell with conserved $j_{\mathrm{em}}$ and the massive equations are Proca with sources.

## Summary

The field equations are the Yang–Mills equations for $W_{a,\mu}$, the abelian equation for $B_\mu$, and the gauged Klein–Gordon equation for the doublet. The only source currents are the scalar doublet's; there is no spin-half current and no Dirac equation.

The abelian current is ordinarily conserved, the non-abelian current only covariantly, and the Gauss law fixes the temporal components. In the broken basis the system becomes Maxwell for the photon, Proca equations for $W_{\pm}$ and $Z$, and the Higgs equation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $F_{a,\mu\nu}$, $B_{\mu\nu}$ | Gauge curvatures |
| $D_\mu$ | Gauge-covariant derivative |
| $j_{a,\nu}$, $j_{Y,\nu}$ | Scalar currents for $\mathrm{SU}(2)_L$ and hypercharge |
| $H$ | Complex scalar doublet |
| $M_W$, $M_Z$, $m_h$ | Masses in the broken phase |

## Further Reading

- [The Field Equations of the Standard Model](the-field-equations-of-the-standard-model-yang-mills-dirac-and-klein-gordon-on-its-own-fields.html). The parent system.
- [The Density and the Action of the Bosonic Electroweak Model](the-density-and-the-action-of-the-bosonic-electroweak-model-three-curvatures-the-scalar-kinetic-and-the-potential.html). The action varied here.
- [The Solutions of the Bosonic Electroweak Model](the-solutions-of-the-bosonic-electroweak-model-the-w-and-z-bosons-the-doublet-and-the-three-goldstones.html). The solutions of this system.
