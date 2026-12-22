# __The Free Fluid's Vector Chart: Vorticity, Stress and the Absent Source__

----> <a href="../articles_physics_simplified/the-free-fluids-vector-chart-vorticity-stress-and-the-absent-source_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Fluids article gives three charts. The vector chart is the richest of the three, because the
vector carries a vorticity and a stress that the scalar does not. What is the vector chart in detail, what is its
vorticity, what is its stress, and why is its source zero?

**The answer.**

$$
\boxed{\;
A_{\imath}=\varrho\,u_{\imath},\qquad
\omega_{\imath\jmath}=\partial_{\imath} u_{\jmath}-\partial_{\jmath} u_{\imath},\qquad
\omega_{\imath\jmath}=F_{\imath\jmath},\qquad
\partial_{\imath} T_{\imath\jmath}=0.\;}
$$

The vector chart writes the Proca field as a density times a velocity; the vorticity is the field strength; the stress
is the Proca stress; the source is zero because the charge is zero.

**Where the result sits.**
This is the second band of [the Fluids rung](the-free-fluids-three-charts-and-no-source.html). The rung's first
article states the three charts; this one expands the vector chart. The vector chart is the only one with a
nonzero vorticity, and the vorticity is the field strength.

**What the article does not do.** It does not add a source or a vortex line; the free vector has neither. It does not
derive the Proca equation; the Field Equation rung does. It states the chart, the vorticity, the stress and the
no-source theorem.

## The Proca Fluid

The Proca field is written as

$$
A_{\imath}=\varrho\,u_{\imath},
\qquad
u_{\imath} u_{\imath}=-1,
$$

where $\varrho$ is the density and $u_{\imath}$ is the velocity. The decomposition is exact for a timelike vector; for a
null vector the density is not defined, and the chart fails. The failure is the massless limit's, and it is the chart's
one singular point.

The Proca equation is

$$
\partial_{\imath} F_{\imath\jmath}+M^2A_{\jmath}=0 .
$$

Substituting the decomposition gives two equations: the continuity equation for $\varrho$ and the Euler equation for
$u_{\imath}$. The two are the chart's content.

The density is the modulus of the vector; the velocity is its direction. The mass is the parameter that makes the
direction timelike and the density nonzero.

## The Vorticity

The vorticity is the antisymmetric part of the velocity gradient:

$$
\omega_{\imath\jmath}=\partial_{\imath} u_{\jmath}-\partial_{\jmath} u_{\imath} .
$$

The Proca field strength is

$$
F_{\imath\jmath}=\partial_{\imath}(\varrho u_{\jmath})-\partial_{\jmath}(\varrho u_{\imath})
=\varrho\,\omega_{\imath\jmath}+u_{\jmath}\partial_{\imath}\varrho-u_{\imath}\partial_{\jmath}\varrho .
$$

The field strength is therefore the vorticity plus a density-gradient term. Where the density is constant, the two
agree:

$$
F_{\imath\jmath}=\varrho\,\omega_{\imath\jmath}.
$$

The vorticity is the field strength's direction. The free vector's flow is rotational where the field strength is
nonzero, and irrotational where it vanishes.

The Clebsch representation writes the velocity as

$$
u_{\imath}=\partial_{\imath}\alpha+\beta\,\partial_{\imath}\gamma,
$$

with the vorticity $\omega_{\imath\jmath}=2\,\partial_{[\imath}\beta\,\partial_{\jmath]}\gamma$. The representation is the
three-dimensional statement that a vector field is a gradient plus a crossed pair; the vorticity is the crossed pair's.

## The Stress

The Proca stress is

$$
T_{\imath\jmath}=-F_{\imath\alpha}F_{\jmath\alpha}
+M^2A_{\imath} A_{\jmath}-\delta_{\imath\jmath}\mathcal L_{\mathrm{Proca}} .
$$

The stress has three pieces: the field-strength piece, the mass piece and the metric piece. The field-strength piece is
the Maxwell stress; the mass piece is the Proca addition; the metric piece is the pressure.

In the fluid variables the stress is

$$
T_{\imath\jmath}=(\epsilon+p)u_{\imath} u_{\jmath}-p\,\delta_{\imath\jmath}
+\text{the shear},
$$

with the energy density

$$
\epsilon=\tfrac12\left(E^2+B^2+M^2\varrho^2\right),
$$

the pressure

$$
p=\tfrac16\left(E^2+B^2-M^2\varrho^2\right),
$$

and the shear the traceless part. The decomposition is the standard one; the mass term contributes to both the energy
and the pressure.

The stress is conserved:

$$
\partial_{\imath} T_{\imath\jmath}=0,
$$

because the density does not depend on the coordinates explicitly. The conservation is line by line, as in the Density
rung.

## The Euler Equation

The Euler equation is the spacelike part of the stress conservation:

$$
u_{\imath}\partial_{\imath} u_{\jmath}=0,
$$

for a constant density. The acceleration is zero: the flow is the free flow.

The vorticity equation is

$$
u_{\imath}\partial_{\imath}\omega_{\jmath\rho}
=\omega_{\imath\jmath}\partial_{\imath} u_\rho-\omega_{\imath\rho}\partial_{\imath} u_{\jmath} .
$$

The equation is the free one; the interacting version has a source term proportional to the field strength and the
charge. The free layer's source is zero.

## No Source

The source is zero. In the display the vector fluid's Euler equation has a source term

$$
f_{\jmath}=qF_{\jmath\imath}u_{\imath},
$$

the Lorentz force. In the free layer the charge $q$ is zero, so the force is zero.

The no-source statement is the vector chart's version of the no-vertex theorem. The fluid is free because the field is
free; the field is free because the vertex is deleted. The three statements are the same statement.

## The Limits

**The massless limit.** The Proca chart becomes the Maxwell chart, and the density $\varrho$ is not defined on the null
vector. The chart fails at the null field, and the failure is the massless limit's singular point.

**The massive limit.** The Proca chart is the massive one. The density is the modulus, and the velocity is timelike.

**The non-relativistic limit.** The chart becomes the magnetohydrodynamic chart, with the electric field small and the
magnetic field dominant.

The three limits are the case tree's lower branches. Each deletes one term, and each leaves the flow free.

## Five Checks

**The decomposition check.** $A_{\imath}=\varrho u_{\imath}$ with $u^2=-1$. The check is the modulus and the direction.

**The vorticity check.** $\omega_{\imath\jmath}=F_{\imath\jmath}/\varrho$ for constant density. The check is the field strength.

**The stress check.** The Proca stress is conserved. The check is the divergence.

**The Euler check.** The acceleration is zero. The check is the free flow.

**The source check.** The Lorentz force is zero. The check is the charge.

## The Vector Chart's Ledger

| column | the vector chart |
|---|---|
| decomposition | $A_{\imath}=\varrho u_{\imath}$ |
| vorticity | $F_{\imath\jmath}/\varrho$ |
| stress | the Proca stress |
| Euler equation | free |
| source | zero |
| singular point | the null field |

## Summary

The vector chart writes the Proca field as a density times a velocity; the vorticity is the field strength; the stress
is the Proca stress, decomposed into energy, pressure and shear; the Euler equation is the free one; and the source is
zero because the charge is zero. The chart fails at the null field, and the failure is the massless limit's.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\varrho$ | the vector density |
| $u_{\imath}$ | the velocity |
| $\omega_{\imath\jmath}$ | the vorticity |
| $F_{\imath\jmath}$ | the field strength |
| $T_{\imath\jmath}$ | the stress |
| $\epsilon,p$ | the energy density and pressure |

## Further Reading

- Alexandre Proca, “Sur la théorie ondulatoire des électrons positifs et négatifs,” *Journal de Physique et le Radium* 7 (1936), for the massive vector equation.
- André Lichnerowicz, *Relativistic Hydrodynamics and Magnetohydrodynamics* (Benjamin, 1967), for the relativistic fluid chart and the vorticity.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), for the polar reading of the vector field.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer vector chart.
