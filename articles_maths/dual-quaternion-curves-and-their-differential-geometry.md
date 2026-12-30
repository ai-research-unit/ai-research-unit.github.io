# __Dual-Quaternion Curves and Their Differential Geometry__

## Introduction

A curve in the unit dual quaternions represents a time-dependent rigid motion. This article describes the primary rotation curve, the dual translation data, the moving frame and the differential invariants of the motion.

## Curves in the Unit Dual Quaternions

**Definition.** A **dual-quaternion curve** is a smooth map $q:I\to\mathrm{UDQ}$, $q(t)=q_0(t)+\varepsilon q_1(t)$, on an interval $I$.

**Proposition.** The unit conditions are
$$
q_0(t)\bar q_0(t)=1,\qquad B(q_0(t),q_1(t))=0,
$$
and for unit $q_0$ the dual part has the form
$$
q_1(t)=\tfrac12 T(t)q_0(t),
$$
where $T(t)=2q_1(t)\bar q_0(t)$ is a pure imaginary quaternion, the translation vector of the motion.

*Proof.* The unit conditions are those of *Dual-Quaternion Norm and Invertibility*. For unit $q_0$, $T=2q_1\bar q_0$ satisfies $T=-\bar T$ because $B(q_0,q_1)=\operatorname{Sc}(\bar q_0q_1)=0$; conversely $2q_1\bar q_0=T$ gives $q_1=\tfrac12Tq_0$.

**Proposition.** The primary part $q_0:I\to S^3$ is a curve in the unit quaternions, the rotation curve; the pair $(q_0,T)$ determines the curve in $\mathrm{UDQ}$ uniquely.

*Proof.* $q_1=\tfrac12Tq_0$ recovers the dual part from $q_0$ and $T$.

## The Moving Frame and the Twist

**Definition.** The **spatial angular velocity** and the **body angular velocity** of the curve are the pure imaginary quaternions
$$
\Omega(t)=2\dot q_0(t)\bar q_0(t),\qquad \omega(t)=2\bar q_0(t)\dot q_0(t),
$$
related by $\omega=\bar q_0\Omega q_0$.

**Proposition.** The velocity of the motion has the twist
$$
\xi(t)=q(t)^{-1}\dot q(t)=\tfrac12\omega(t)+\tfrac12\varepsilon\dot T_{\mathrm{body}}(t),
$$
where $\dot T_{\mathrm{body}}$ is the body-frame translation velocity; in the spatial frame the twist is $\dot q q^{-1}$.

*Proof.* Differentiate $q=q_0+\varepsilon q_1$ with $q_1=\tfrac12Tq_0$ and use $q^{-1}=q^c=\bar q_0+\varepsilon\bar q_1$ for a unit; the primary part is $\bar q_0\dot q_0=\tfrac12\omega$; the dual part is the expression for the body translation velocity.

**Proposition.** The curve is a constant screw motion if and only if its body twist $\xi$ is constant; then $q(t)=\exp(t\xi)q(0)$.

*Proof.* A curve with constant left-invariant velocity is the exponential of the corresponding Lie-algebra element; conversely a one-parameter subgroup has constant body twist.

## Differential Invariants

**Definition.** The **angular speed**, the **linear speed**, the **pitch** and the **screw axis** of the motion at $t$ are
$$
|\omega(t)|,\qquad |\dot T(t)|,\qquad h(t)=\frac{\omega(t)\cdot\dot T(t)}{|\omega(t)|^2},
$$
and the line with direction $\omega$ through the point determined by $\omega\times\dot T$.

**Proposition.** The angular speed and the linear speed are first-order invariants of the curve in $\mathrm{UDQ}$; the pitch is invariant under the choice of spatial or body frame; the screw axis is the instantaneous axis of the twist.

*Proof.* Under a change of frame the twist transforms by the adjoint action of $SE(3)$, which preserves the rotation and the scalar product; the pitch is the ratio of the parallel translation component to the rotation speed.

**Proposition.** For a curve with $\omega\neq0$, the acceleration gives the curvature of the rotation curve on $S^3$ and the torsion of the translation curve; the pair of speeds and the pitch determines the first-order kinematics completely.

*Proof.* On $S^3$ the geodesic curvature of the rotation curve is the component of $\dot\omega$ orthogonal to $\omega$; the translation curve in $\mathbb{R}^3$ has the classical curvature and torsion from its derivatives.

## Summary

A curve in $\mathrm{UDQ}$ is a rotation curve $q_0:I\to S^3$ together with the translation $T=2q_1\bar q_0$. Its body twist is $\xi=q^{-1}\dot q$ with angular part $\omega=2\bar q_0\dot q_0$ and dual translation part; constant body twist is a constant screw motion. The angular speed, linear speed, pitch and screw axis are the differential invariants.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q(t)=q_0(t)+\varepsilon q_1(t)$ | Curve in $\mathrm{UDQ}$ |
| $T=2q_1\bar q_0$ | Translation vector |
| $\omega=2\bar q_0\dot q_0$ | Body angular velocity |
| $\xi=q^{-1}\dot q$ | Body twist |

## Further Reading

- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
- Ladislav Kavan, Steven Collins, Jiří Žára and Carol O'Sullivan, *Dual quaternions for rigid transformation blending* (2006).
