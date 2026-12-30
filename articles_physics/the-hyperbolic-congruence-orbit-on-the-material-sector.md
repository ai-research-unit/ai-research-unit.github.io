# __The Hyperbolic Congruence Orbit on the Material Sector__

----> <a href="../articles_physics_simplified/the-hyperbolic-congruence-orbit-on-the-material-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

On the material slice a hyperbolic congruence acts on the time and longitudinal coordinates as a hyperbolic rotation and leaves the transverse coordinates fixed. The norm is invariant and the orbit is a hyperbola of constant norm. This is the material reading of the boost: a congruence orbit, not a state orbit, with a rapidity rather than a period.

## The Explicit Action

Write the material slice as
$$
x=iq'_te_t+\vec q,\qquad q'_t\in\mathbb R,\quad \vec q\in\mathbb R^3,
$$
and decompose $\vec q=q_\parallel\vec u+\vec q_\perp$ with $\vec q_\perp\cdot\vec u=0$. With the boost rotor
$$
g_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,
$$
direct multiplication gives
$$
\begin{aligned}
q'_t&\longmapsto q'_t\cosh\theta-q_\parallel\sinh\theta,\\
q_\parallel&\longmapsto q_\parallel\cosh\theta-q'_t\sinh\theta,\\
\vec q_\perp&\longmapsto\vec q_\perp.
\end{aligned}
$$
The norm is invariant:
$$
N(C_{g_\theta}(x))=N(x),\qquad N(x)=-q_t'^{2}+\lvert\vec q\rvert^{2}.
$$

## The Orbit and Its Invariant

For $N(x)=c$ the pair $(q'_t,q_\parallel)$ traces one branch of
$$
q_t'^{2}-q_\parallel^{2}=-c
\quad\text{or}\quad
q_\parallel^{2}-q_t'^{2}=c,
$$
with $\vec q_\perp$ constant.

- For $c<0$ (timelike) there are two branches, $q'_t>0$ and $q'_t<0$, not mixed by a proper orthochronous boost.
- For $c>0$ (spacelike) the orbit is one branch of a hyperbola in the $(q'_t,q_\parallel)$ plane.
- For $c=0$ (null) the two null rays $q'_t=\pm q_\parallel$ are approached as $\theta\to\pm\infty$ but not attained at finite rapidity.

A point is fixed exactly when $q'_t=q_\parallel=0$; this is the two-dimensional transverse plane $\operatorname{span}\{\vec e_\perp\}$. No non-zero timelike or longitudinal vector is fixed.

The full unit-norm congruence group preserves $N$ and acts on each level set as the proper orthochronous Lorentz group: transitively on the one-sheeted hyperboloid $N=s^{2}>0$, with two sheets on $N=-m^{2}<0$, and with the two null cones on $N=0$. The one-parameter boost orbit is only a one-dimensional hyperbola along a chosen direction.

## Comparison with the Bloch Ball

On the informational sector the same congruence acts on Hermitian elements. A state is
$$
\rho=\frac12(e_t+i\vec s),\qquad \lvert\vec s\rvert\le1.
$$
A boost rotor is Hermitian and satisfies $g_\theta g_\theta^{*}=g_\theta^{2}\neq e_t$, so the raw image does not preserve the trace. After normalization the action is the projective Lorentz action on the Bloch ball, the Klein model of hyperbolic three-space; the maximally mixed state goes to Bloch radius $\tanh\theta$ along the boost axis. On the material sector there is no positive cone and no trace normalization: the orbit is a hyperbola of constant $N$, and the parameter is a rapidity rather than a period.

## Boundary

The article constructs no state, no positive cone, no Gibbs state and no entropy. The orbit is a congruence orbit on the material sector; the word "boost" names the hyperbolic one-parameter subgroup, not a thermal state or a channel.

## Further Reading

- Mathematics source: [The Hyperbolic Congruence Orbit on the Material Sector](../articles_maths/the-hyperbolic-congruence-orbit-on-the-material-sector.html).
- [Rapidity as the Material Thermal Parameter](rapidity-as-the-material-thermal-parameter.html).
- [The Circle and the Hyperbola: Two Readings of the Congruence Parameter](the-circle-and-the-hyperbola-two-readings-of-the-congruence-parameter.html).
