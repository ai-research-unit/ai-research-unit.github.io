# __Dual-Quaternion Interpolation and Motion Blending__

## Introduction

Interpolation of rigid motions uses the logarithm and exponential of unit dual quaternions. This article states the geodesic interpolation (screw linear interpolation), the normalised linear blend and its failure away from small angles, and the sign alignment of the double cover.

## Geodesic Interpolation

**Definition.** For unit dual quaternions $q,r$, the **screw linear interpolation** is
$$
q_t=\exp\bigl((1-t)\log q+t\log r\bigr)
$$
for $t\in[0,1]$, with the logarithm taken in a common domain and the sign of $r$ chosen so that the geodesic is the shorter.

*Proof.* The exponential and logarithm are inverse near the identity; the path is the one-parameter subgroup of the Lie algebra interpolating the two logarithms, and its image in $SE(3)$ is the screw motion interpolating the two motions.

**Proposition.** For $q=1$ and $r=\exp(\hat\theta u)$ the formula gives $\exp(t\hat\theta u)$, the screw motion with the fraction $t$ of angle and translation; it is independent of the choice of logarithm branch up to the sign of the double cover.

*Proof.* The logarithm of $\exp(\hat\theta u)$ is $\hat\theta u$, and the exponential of $t\hat\theta u$ is the fractional screw motion.

## Normalised Linear Blending

**Definition.** The **normalised linear blend** is
$$
q_t=\frac{(1-t)q+tr}{\|(1-t)q+tr\|},
$$
where the norm is the dual-number norm with positive real part.

**Proposition (the failure).** The normalised linear blend does not reproduce a uniform rotation or a constant screw motion except for small angles; its primary part is the normalised quaternion linear blend and its dual part is penalised by the denominator. The geodesic interpolation agrees with it to first order at $t=0$ and $t=1$.

*Proof.* The primary part is the standard spherical linear interpolation's linear approximation; the denominator's variation contributes a non-constant speed. The first-order agreement follows from the derivatives at the endpoints.

## Sign Alignment

**Proposition.** Since $q$ and $-q$ represent the same motion, the blend requires choosing the sign of $r$ so that $B(q_0,r_0)\ge0$; with the opposite sign the linear blend passes near zero and the normalisation is unstable.

*Proof.* If $B(q_0,r_0)<0$, the primary parts are obtuse, so the segment passes near the origin and the norm is small; replacing $r$ by $-r$ changes the sign of the inner product.

## Summary

Screw linear interpolation is $q_t=\exp((1-t)\log q+t\log r)$ with sign-aligned $\log r$; the normalised linear blend $(1-t)q+tr$ normalised is not a constant-speed motion and fails away from small angles. The double cover requires the sign choice $B(q_0,r_0)\ge0$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q_t$ | Interpolated unit dual quaternion |
| $\log$, $\exp$ | Dual-quaternion logarithm and exponential |
| $B(q_0,r_0)$ | Quaternion inner product |

## Further Reading

- Ladislav Kavan, Steven Collins, Jiří Žára and Carol O'Sullivan, *Dual quaternions for rigid transformation blending* (2006).
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
