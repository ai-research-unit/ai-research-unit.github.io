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
A_\mu=\varrho\,u_\mu,\qquad
\omega_{\mu\nu}=\partial_\mu u_\nu-\partial_\nu u_\mu,\qquad
\omega_{\mu\nu}=F_{\mu\nu},\qquad
\partial_\mu T_{\mu\nu}=0.\;}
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
A_\mu=\varrho\,u_\mu,
\qquad
u_\mu u_\mu=-1,
$$

where $\varrho$ is the density and $u_\mu$ is the velocity. The decomposition is exact for a timelike vector; for a
null vector the density is not defined, and the chart fails. The failure is the massless limit's, and it is the chart's
one singular point.

The Proca equation is

$$
\partial_\mu F_{\mu\nu}+M^2A_\nu=0 .
$$

Substituting the decomposition gives two equations: the continuity equation for $\varrho$ and the Euler equation for
$u_\mu$. The two are the chart's content.

The density is the modulus of the vector; the velocity is its direction. The mass is the parameter that makes the
direction timelike and the density nonzero.

## The Vorticity

The vorticity is the antisymmetric part of the velocity gradient:

$$
\omega_{\mu\nu}=\partial_\mu u_\nu-\partial_\nu u_\mu .
$$

The Proca field strength is

$$
F_{\mu\nu}=\partial_\mu(\varrho u_\nu)-\partial_\nu(\varrho u_\mu)
=\varrho\,\omega_{\mu\nu}+u_\nu\partial_\mu\varrho-u_\mu\partial_\nu\varrho .
$$

The field strength is therefore the vorticity plus a density-gradient term. Where the density is constant, the two
agree:

$$
F_{\mu\nu}=\varrho\,\omega_{\mu\nu}.
$$

The vorticity is the field strength's direction. The free vector's flow is rotational where the field strength is
nonzero, and irrotational where it vanishes.

The Clebsch representation writes the velocity as

$$
u_\mu=\partial_\mu\alpha+\beta\,\partial_\mu\gamma,
$$

with the vorticity $\omega_{\mu\nu}=2\,\partial_{[\mu}\beta\,\partial_{\nu]}\gamma$. The representation is the
three-dimensional statement that a vector field is a gradient plus a crossed pair; the vorticity is the crossed pair's.

## The Stress

The Proca stress is

$$
T_{\mu\nu}=-F_{\mu\alpha}F_{\nu\alpha}
+M^2A_\mu A_\nu-\eta_{\mu\nu}\mathcal L_{\mathrm{Proca}} .
$$

The stress has three pieces: the field-strength piece, the mass piece and the metric piece. The field-strength piece is
the Maxwell stress; the mass piece is the Proca addition; the metric piece is the pressure.

In the fluid variables the stress is

$$
T_{\mu\nu}=(\epsilon+p)u_\mu u_\nu-p\,\eta_{\mu\nu}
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
\partial_\mu T_{\mu\nu}=0,
$$

because the density does not depend on the coordinates explicitly. The conservation is line by line, as in the Density
rung.

## The Euler Equation

The Euler equation is the spacelike part of the stress conservation:

$$
u_\mu\partial_\mu u_\nu=0,
$$

for a constant density. The acceleration is zero: the flow is the free flow.

The vorticity equation is

$$
u_\mu\partial_\mu\omega_{\nu\rho}
=\omega_{\mu\nu}\partial_\mu u_\rho-\omega_{\mu\rho}\partial_\mu u_\nu .
$$

The equation is the free one; the interacting version has a source term proportional to the field strength and the
charge. The free layer's source is zero.

## No Source

The source is zero. In the display the vector fluid's Euler equation has a source term

$$
f_\nu=qF_{\nu\mu}u_\mu,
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

**The decomposition check.** $A_\mu=\varrho u_\mu$ with $u^2=-1$. The check is the modulus and the direction.

**The vorticity check.** $\omega_{\mu\nu}=F_{\mu\nu}/\varrho$ for constant density. The check is the field strength.

**The stress check.** The Proca stress is conserved. The check is the divergence.

**The Euler check.** The acceleration is zero. The check is the free flow.

**The source check.** The Lorentz force is zero. The check is the charge.

## The Vector Chart's Ledger

| column | the vector chart |
|---|---|
| decomposition | $A_\mu=\varrho u_\mu$ |
| vorticity | $F_{\mu\nu}/\varrho$ |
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
| $u_\mu$ | the velocity |
| $\omega_{\mu\nu}$ | the vorticity |
| $F_{\mu\nu}$ | the field strength |
| $T_{\mu\nu}$ | the stress |
| $\epsilon,p$ | the energy density and pressure |

## Further Reading

- Alexandre Proca, “Sur la théorie ondulatoire des électrons positifs et négatifs,” *Journal de Physique et le Radium* 7 (1936), for the massive vector equation.
- André Lichnerowicz, *Relativistic Hydrodynamics and Magnetohydrodynamics* (Benjamin, 1967), for the relativistic fluid chart and the vorticity.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), for the polar reading of the vector field.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer vector chart.
