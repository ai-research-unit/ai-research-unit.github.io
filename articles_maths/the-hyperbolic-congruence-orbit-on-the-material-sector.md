# __The Hyperbolic Congruence Orbit on the Material Sector__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

A boost acts by congruence on the material sector. This article computes the orbit and the invariant: the hyperbola $\{N=\text{const}\}$ on which the boost moves an element. The comparison object is the Bloch ball of the informational sector, where the same congruence moves a state.

## The boost congruence

Take a real unit vector $\vec u$ and let $g_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u$. Since $N(g_\theta)=1$, $g_\theta\in G_N$ and $C_{g_\theta}(x)=g_\theta xg_\theta^*$ preserves $A^-$. For $x=iq'_t e_t+\vec q$, write $q_\parallel=\vec q\cdot\vec u$ and $q_\perp$ perpendicular. The boost rescales
$$
q'_t\mapsto q'_t\cosh\theta+q_\parallel\sinh\theta,\qquad
q_\parallel\mapsto q_\parallel\cosh\theta+q'_t\sinh\theta,
$$
with $q_\perp$ unchanged. Therefore $(q'_t,q_\parallel)$ moves on the hyperbola $-q'_t{}^2+q_\parallel^2=\text{const}$ while $N(x)=-q'_t{}^2+|\vec q|^2$ stays fixed.

## Orbits and level sets

- $N(x)<0$ (timelike): the orbit is a hyperbola in the $(q'_t,q_\parallel)$-plane.
- $N(x)>0$ (spacelike): the orbit is a hyperbola in the complementary nappe of the level set.
- $N(x)=0$ (null): the orbit approaches the null cone and has no compact cycle.
- There is no periodic boost orbit; the only fixed line is $q'_t=q_\parallel=0$.

## Comparison with the informational sector

In the Hermitian sector the same congruence acts on states; the positive cone and trace normalisation make the orbit a segment of the Bloch ball and the temperature parameter a period. On the material sector there is no positive cone and no trace normalisation of a state; the parameter is the rapidity of the hyperbolic orbit. The geometry is shared: one group, one invariant $N$, two orbits.

## Boundary

The orbit is not a thermal state. No Gibbs state, entropy or partition function is defined here.
