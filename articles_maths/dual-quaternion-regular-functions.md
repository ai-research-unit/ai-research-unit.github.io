# __Dual-Quaternion Regular Functions__

## Introduction

Regular functions on the dual quaternion algebra are the solutions of the Fueter-type equations in the primary quaternion variable and their linearised equations in the dual variable. This article states the equations, the splitting into primary and dual parts, and the relation to infinitesimal rigid motions.

## The Fueter Operator on the Quaternions

**Definition.** For a function $f:\mathbb{H}\to\mathbb{H}$ with coordinates $x_0,x_1,x_2,x_3$, the **left Fueter operator** is
$$
\mathcal{F}=\partial_{x_0}+e_1\partial_{x_1}+e_2\partial_{x_2}+e_3\partial_{x_3},
$$
and $f$ is **left regular** if $\mathcal{F}f=0$; the right operator is defined with the derivatives on the right.

**Proposition.** The Fueter operator satisfies $\mathcal{F}\bar{\mathcal{F}}=\Delta$ up to sign, where $\Delta$ is the Laplacian; hence the real and imaginary parts of a regular function are harmonic.

*Proof.* The symbols of $\mathcal{F}$ and its quaternion conjugate multiply to the quadratic form $x_0^2+x_1^2+x_2^2+x_3^2$; the Cauchy-Riemann-Fueter system implies harmonicity componentwise.

## Regular Functions on the Dual Quaternions

**Definition.** Write a function $f:\mathbb{H}\times\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ as
$$
f(q_0,q_1)=f_0(q_0,q_1)+\varepsilon f_1(q_0,q_1).
$$
It is **regular** if
$$
\mathcal{F}_{q_0}f_0=0,\qquad \mathcal{F}_{q_0}f_1+\mathcal{F}_{q_1}f_0=0,
$$
where $\mathcal{F}_{q_0}$ is the Fueter operator in the primary coordinates and $\mathcal{F}_{q_1}$ is the Fueter operator in the dual coordinates.

**Proposition.** The regularity equations are the linearisation of the quaternion Fueter equation: if $\mathcal{F}f=0$ for a family $f(q_0+t q_1)$ and one differentiates at $t=0$, the derivative satisfies the displayed pair.

*Proof.* The operator $\mathcal{F}_{q_0}+\varepsilon\mathcal{F}_{q_1}$ acts on $f_0+\varepsilon f_1$; collecting the two coefficients gives the pair. Differentiation of $\mathcal{F}_{q_0}f(q_0+t q_1)=0$ in $t$ gives the second equation with $f_1=\partial_t f|_{t=0}$.

**Proposition.** For a function of the form
$$
f(q_0+\varepsilon q_1)=g(q_0)+\varepsilon\,\mathrm{d}g_{q_0}(q_1)
$$
with $g$ quaternion-regular, the primary part is regular and the dual part satisfies the linearised equation.

*Proof.* Substitution in the pair of equations; the term $\mathcal{F}_{q_0}\mathrm{d}g_{q_0}(q_1)$ is the derivative of $\mathcal{F}g=0$ in the direction $q_1$ and vanishes.

## Kinematics

**Proposition.** An infinitesimal rigid motion is a pair $(q_0,q_1)$ with $q_0\in S^3$ and $B(q_0,q_1)=0$; the tangent vector $q_1$ satisfies the linearised unit equation and evolves by a regular linear equation along a motion.

*Proof.* The unit conditions for $q_0+\varepsilon q_1$ are $\langle q_0\rangle=1$ and $B(q_0,q_1)=0$; differentiating along a one-parameter family gives the linearised condition for the tangent. The quaternion kinematic equation $\dot q_0=\tfrac12\omega q_0$ has the dual counterpart $\dot q_1=\tfrac12(\omega q_1+v q_0)$, a linear regular equation.

## Summary

The left Fueter operator on $\mathbb{H}$ defines quaternion-regular functions; a function on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is regular when its primary part is Fueter-regular and its dual part solves the linearised equation $\mathcal{F}_{q_0}f_1+\mathcal{F}_{q_1}f_0=0$. The linearised equation is the infinitesimal rigid-motion equation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{F}$ | Left Fueter operator |
| $f_0$, $f_1$ | Primary and dual parts of a function |
| $\mathcal{F}_{q_0}f_0=0$ | Primary regularity |
| $\mathcal{F}_{q_0}f_1+\mathcal{F}_{q_1}f_0=0$ | Linearised regularity |

## Further Reading

- Rudolf Fueter, *Die Funktionentheorie der Differentialgleichungen* (1935).
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
