# __Rapidity as the Material Thermal Parameter__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

On the informational sector the thermal parameter is the period $\beta$ of a compact modular circle. On the material sector there is no circle; the corresponding parameter is the rapidity $\theta$ of a hyperbolic congruence orbit. This article explains the difference and states the exact relation: the two parameters belong to the same congruence group, but one is a period and the other is a length on a hyperbola. Nothing in the article constructs a state, a positive cone, a Gibbs weight or an entropy.

**Conventions.** $(A,\sigma)$ is a finite-dimensional complex algebra with involution, $A^{\pm}$ its sectors, $N$ the norm and $H$ the positive-definite Hermitian form. In the biquaternion instance $A=\mathbb B$, $A^{-}=\mathbb B_{\Phi}$, and the boost rotor is
$$
g_\theta=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,\qquad \vec u^{2}=-e_t,\quad N(g_\theta)=1 .
$$
The word "parameter" in the title means the scale of the congruence action; it is not a temperature and does not presuppose a thermal state.

## Additivity and Range

**Definition (rapidity of a hyperbolic congruence).** Let $H\in A^{+}$ be Hermitian with $H^{2}=\lambda^{2}1$, $\lambda>0$, and let $g_\theta=\exp(\theta H/2)$. The **rapidity** is $\theta\in\mathbb R$, the additive parameter of the one-parameter subgroup $g_\theta$.

**Proposition (additivity and composition).** For all $\theta_1,\theta_2\in\mathbb R$,
$$
g_{\theta_1}g_{\theta_2}=g_{\theta_1+\theta_2},\qquad
C_{g_{\theta_1}}\circ C_{g_{\theta_2}}=C_{g_{\theta_1+\theta_2}}.
$$
Thus the rapidity is additive under composition of congruences.

*Proof.* The exponential of a single element is a one-parameter group: $\exp(aH)\exp(bH)=\exp((a+b)H)$ because $H$ commutes with itself. The composition law of the congruence, $C_{g_1}\circ C_{g_2}=C_{g_1g_2}$, gives the second identity. $\square$

**The range.** The rapidity ranges over all of $\mathbb R$. For a hyperbolic rotor, the associated velocity parameter is
$$
\tanh\theta\in(-1,1),
$$
so the rapidity is the inverse hyperbolic tangent of the velocity parameter and is unbounded; the boundary $\pm1$ is approached only as $\theta\to\pm\infty$. In the biquaternion instance this is the velocity of the boost along $\vec u$, and the parameter is dimensionless.

**No period.** A period $T\neq0$ would require $g_{\theta+T}=g_\theta$ for all $\theta$, hence $g_T$ acts trivially on $A^{-}$. For a hyperbolic rotor this is false: in a representation where $H$ has eigenvalue $\lambda>0$, $g_T$ has eigenvalue $e^{\lambda T/2}\neq1$ (or $e^{-\lambda T/2}\neq1$), and the orbit is unbounded. The rapidity has no non-zero real period and its one-parameter subgroup has non-compact closure.

**The boundary at the null cone.** In the biquaternion material slice, a boost acts on the coordinates $(q'_t,q_\parallel)$ by the hyperbolic rotation
$$
q'_t\mapsto q'_t\cosh\theta-q_\parallel\sinh\theta,\qquad
q_\parallel\mapsto q_\parallel\cosh\theta-q'_t\sinh\theta.
$$
For a timelike point $N=-m^{2}<0$, the combinations $q'_t\pm q_\parallel$ behave as $e^{\pm\theta}$; as $\theta\to\pm\infty$ the orbit approaches one of the null rays $q'_t=\pm q_\parallel$. The null cone is the boundary of the hyperbolic orbit, not a finite point of it. This is why the rapidity is a length on a hyperbola rather than a period of a circle.

## Rapidity against a Period

The two parameters are different kinds of objects.

| property | period $\beta$ | rapidity $\theta$ |
|---|---|---|
| group | compact modular circle $\mathbb R/\beta\mathbb Z$ | hyperbolic one-parameter subgroup $\mathbb R$ |
| range | $\beta>0$ (inverse temperature) | $\theta\in\mathbb R$ |
| composition | addition modulo $\beta$ | ordinary addition |
| closure | compact circle | non-compact hyperbola |
| sign | positive | both signs |
| spectral consequence | discrete Matsubara ladder $\omega_n=2\pi n/\beta$ | continuous spectrum |
| associated object | KMS state on $A^{+}$ | congruence orbit on $A^{-}$ |

A period is a circumference: two values of the parameter differing by $\beta$ define the same modular point, and the analytic continuation in imaginary time closes after $\beta$. A rapidity is a coordinate on a hyperbola: two values differing by any non-zero amount define different points, and the analytic continuation in the complexified parameter does not close on a circle.

## Displacement of the Informational Inverse Temperature

The same group acts on the informational sector, and there the rapidity has a precise effect on a Gibbs state: it displaces the inverse temperature rather than creating a period on the material side.

Consider the biquaternion informational sector and a Gibbs state with Bloch vector $\vec s_\Psi$ along the axis $\vec u$, with magnitude
$$
s_\parallel=\tanh\bigl(\beta\lvert\vec h_\Psi\rvert\bigr),
$$
where $\vec h_\Psi$ is the modular Hamiltonian direction (the axis of the state) and $\beta$ the inverse temperature. Define the dimensionless thermal parameter
$$
\Theta=\operatorname{artanh}(s_\parallel)=\beta\lvert\vec h_\Psi\rvert.
$$
A boost of rapidity $\theta$ along the same axis acts on the Bloch ball by the Möbius action of $\mathrm{SO}^{+}(1,3)$; on the axis it is the addition of rapidities, so
$$
\Theta\longmapsto\Theta-\theta
$$
with the sign convention of the boost rotor. Dividing by $\lvert\vec h_\Psi\rvert$ gives the displacement
$$
\boxed{\beta\longmapsto\beta-\frac{\theta}{\lvert\vec h_\Psi\rvert}}.
$$
The formula is the exact sense in which the congruence parameter "is thermal" on the informational side: it shifts the inverse temperature. On the material side the same parameter is the rapidity of the hyperbolic orbit. It is one parameter of one group, read in two ways; it is not a temperature on both sides.

**Boundary of the displacement formula.** The formula is an identity for the projective action of a boost on a Gibbs state, not a statement about the material sector. If $\beta-\theta/\lvert\vec h_\Psi\rvert$ changes sign, the reading of the state changes to the opposite axis (the Gibbs weight is inverted under the boost); this is a frame effect, not a negative temperature in the material theory. The derivation uses the positive cone and trace normalization of $A^{+}$; neither exists on $A^{-}$.

## Relation to the Weight and the Heat Semigroup

The rapidity is the real variable of the one-sided exponential weight $\theta\mapsto\tau(e^{-\theta X})$ for a hyperbolic generator $X$; its Laplace transform converges on a half-plane $\operatorname{Re}\beta>\lambda$, not on a strip. Wick rotation in the material coordinate space gives a heat semigroup with continuous spectrum; there is no circle on which to quantize Matsubara frequencies. These statements are developed in [Exponential Weights and the Laplace Half-Plane](exponential-weights-and-the-laplace-half-plane.html) and [The Imaginary-Time Direction and the Heat Semigroup](the-imaginary-time-direction-and-the-heat-semigroup.html).

## Boundary

Rapidity is a material thermal parameter only as a term of art: it is the scale of the hyperbolic congruence action. No state, positive cone, Gibbs state, entropy, partition function or KMS condition is associated with it. The displacement formula concerns the informational sector, where a positive cone exists; it is included to show the relation between the two readings of the one congruence parameter.

## Summary

The hyperbolic congruence $g_\theta=\exp(\theta H/2)$ has an additive parameter $\theta\in\mathbb R$ called rapidity. It is unbounded, has no non-zero real period, and its orbit is a hyperbola that approaches the null cone as $\theta\to\pm\infty$. A period $\beta$ is a circumference of a compact modular circle; a rapidity is a coordinate on a non-compact hyperbola. On the informational sector a boost of rapidity $\theta$ displaces a Gibbs inverse temperature by $\beta\mapsto\beta-\theta/\lvert\vec h_\Psi\rvert$; on the material sector the same parameter is the rapidity of the congruence orbit. The one group has two readings; the material reading carries no state.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $g_\theta$ | hyperbolic congruence rotor, $\exp(\theta H/2)$ |
| $\theta$ | rapidity, additive and unbounded |
| $\beta$ | inverse temperature, period of the modular circle on $A^{+}$ |
| $H\in A^{+}$, $H^{2}=\lambda^{2}1$ | Hermitian hyperbolic generator |
| $\vec h_\Psi$ | axis of the modular Hamiltonian in the biquaternion informational sector |
| $\Theta=\beta\lvert\vec h_\Psi\rvert$ | dimensionless thermal rapidity on the informational side |

## Further Reading

- [The Hyperbolic Congruence Orbit on the Material Sector](the-hyperbolic-congruence-orbit-on-the-material-sector.html). The orbit whose coordinate is rapidity.
- [The Congruence Group and Its Four Parameter Classes](the-congruence-group-and-its-four-parameter-classes.html). Hyperbolic as one of the four classes.
- [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html). The period side of the comparison.
- [Exponential Weights and the Laplace Half-Plane](exponential-weights-and-the-laplace-half-plane.html). The exponential weight in the rapidity variable.
- [The Imaginary-Time Direction and the Heat Semigroup](the-imaginary-time-direction-and-the-heat-semigroup.html). The material continuous spectrum.
- [The Circle and the Hyperbola: Two Readings of the Congruence Parameter](the-circle-and-the-hyperbola-two-readings-of-the-congruence-parameter.html). The bridge between the two readings.
