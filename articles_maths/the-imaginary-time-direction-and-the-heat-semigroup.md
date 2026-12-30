# __The Imaginary-Time Direction and the Heat Semigroup__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The material sector carries an algebraic imaginary-time direction $i e_t$. Wick substitution makes the material wave operator elliptic and produces a heat semigroup on the coordinate space. This article separates the algebraic direction from the heat kernel and records why no Matsubara ladder appears.

## Wick rotation

Let $(q'_t,\vec q)$ be the material coordinates and let the d'Alembertian on the material slice have symbol $\Box\sim -q'_t{}^2+|\vec q|^2=N$. The substitution $q'_t\mapsto i c q'_t$ turns $N$ into the elliptic symbol $c^2q'_t{}^2+|\vec q|^2$. The resulting operator is the Laplacian of the material coordinate space; $e^{-s(-\Delta_\Phi)}$ is defined for $s>0$.

## The heat kernel

The heat kernel lives on the four-dimensional coordinate space $\mathbb R^4$ underlying $A^-$, not on the algebra as a manifold. It is a Gaussian in $(q'_t,\vec q)$ and its spectrum is continuous. There is no compact direction and therefore no discrete frequency grid: the would-be Matsubara frequencies $\omega_n=2\pi n/\beta$ have no circle to be quantised on.

## What the semigroup is and is not

$e^{-s\Delta_\Phi}$ is an analytic semigroup on functions of the material coordinates. It is a semigroup of the analysis on a material sector, not a state-updating semigroup: no positive cone is preserved as a state space, no entropy is produced, and no equilibrium is selected. The Wick direction is the direction of the semigroup; it is not a thermal circle.

## Propositions

**Proposition.** The Wick-rotated d'Alembertian on the material coordinate space is elliptic and generates a heat semigroup with continuous spectrum.

**Proposition.** There is no discrete Matsubara ladder because the material coordinate space has no compactified circle.

## Boundary

No state, no partition function, no Gibbs state and no entropy are defined.
