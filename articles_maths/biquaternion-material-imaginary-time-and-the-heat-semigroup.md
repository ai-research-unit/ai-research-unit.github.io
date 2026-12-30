# __Biquaternion Material Imaginary Time and the Heat Semigroup__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The material slice $\mathbb B_{\Phi}$ carries the indefinite norm $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$. Wick rotation in the coordinate $q'_t$ turns it into a positive-definite Euclidean form and turns the material d'Alembertian into the Euclidean Laplacian on $\mathbb R^4$. The resulting heat semigroup has continuous spectrum; there is no imaginary-time circle and no Matsubara ladder. No state, positive cone or Gibbs weight is involved.

**Conventions.** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with central $i$, $i^{2}=-1$, and material slice
$$
\mathbb B_{\Phi}=\{iq'_te_t+\vec q\},\qquad N(iq'_te_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2}.
$$
The central element $j=ie_t$ satisfies $j^{2}=-e_t$, $j^{*}=-j$, and exchanges the sectors. The coordinates $(q'_t,\vec q)$ are coordinates of the algebra; the reading of $q'_t$ as a time coordinate is a coordinate convention.

## The Imaginary Direction and Wick Rotation

**Central imaginary element.** In $\mathbb B$ the element $j=ie_t$ is central and satisfies $j^{2}=-e_t$, $j^{*}=-j$. Multiplication by $j$ gives $J(x)=jx$ with $J(\mathbb B_{\Psi})=\mathbb B_{\Phi}$, $J(\mathbb B_{\Phi})=\mathbb B_{\Psi}$, and $J^{2}=-1$ as an operator. The scalar $i$ alone also exchanges the sectors: $i\mathbb B_{\Psi}=\mathbb B_{\Phi}$ and $i\mathbb B_{\Phi}=\mathbb B_{\Psi}$.

**Wick rotation.** The material quadratic form is $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$. The complex change of coordinates
$$
q'_t=ic\tau,\qquad c>0,\quad \tau\in\mathbb R,
$$
gives
$$
N=c^{2}\tau^{2}+\lvert\vec q\rvert^{2},
$$
positive definite. The rotated point is not in the real material slice; the rotation is a change of variables in the coordinate expression of the algebra. It does not create a positive cone on $\mathbb B_{\Phi}$.

**The wave operator.** The material d'Alembertian is
$$
\square_{\Phi}=-\partial_{q_t'}^{2}+\Delta_{\vec q}.
$$
Under $q'_t=ic\tau$, $\partial_{q_t'}^{2}=-c^{-2}\partial_\tau^{2}$, hence
$$
\square_{\Phi}\longmapsto c^{-2}\partial_\tau^{2}+\Delta_{\vec q}.
$$
With $c=1$ this is the Euclidean Laplacian
$$
\Delta_{\mathrm E}=\partial_\tau^{2}+\partial_{x_1}^{2}+\partial_{x_2}^{2}+\partial_{x_3}^{2}
$$
on $\mathbb R^4$, negative definite; the positive elliptic operator is $L=-\Delta_{\mathrm E}$.

## The Heat Semigroup

Define, for $s>0$,
$$
P_s=e^{s\Delta_{\mathrm E}}=e^{-sL}
$$
on functions or tempered distributions on $\mathbb R^4$. In the Fourier variable $k=(k_0,\vec k)$, $\Delta_{\mathrm E}$ acts by multiplication by $-\lvert k\rvert^{2}$, so
$$
\widehat{P_s f}(k)=e^{-s\lvert k\rvert^{2}}\widehat f(k).
$$
The semigroup property $P_sP_t=P_{s+t}$ is immediate from the multiplier. The kernel is the Gaussian
$$
K_s(x,y)=(4\pi s)^{-2}\exp\!\left(-\frac{\lvert x-y\rvert^{2}}{4s}\right),
\qquad x,y\in\mathbb R^4,
$$
with $P_sf(x)=\int K_s(x,y)f(y)\,dy$.

**Continuous spectrum.** The spectrum of $\Delta_{\mathrm E}$ is $(-\infty,0]$ and that of $P_s$ is $[0,1]$, both continuous; there are no discrete eigenvalues and no frequency lattice. The heat kernel is smooth for $s>0$, tends to the delta distribution as $s\downarrow0$, and decays to zero pointwise as $s\to\infty$ because the space is non-compact.

**What the semigroup is not.** $P_s$ acts on functions of the auxiliary coordinate space, not on the material algebra as states. It is not a family of channels on $\mathbb B_{\Phi}$, it does not preserve a positive cone (there is none), and it has no entropy functional or equilibrium state. The pointwise decay is spreading of a Gaussian, not relaxation to a Gibbs state.

## No Imaginary-Time Circle and No Matsubara Ladder

A thermal circle of circumference $\beta$ identifies $\tau\sim\tau+\beta$; Fourier analysis on the circle gives the discrete Matsubara frequencies $\omega_n=2\pi n/\beta$. In the biquaternion material coordinate space $\mathbb R^4$ the imaginary-time coordinate $\tau$ runs over $\mathbb R$; there is no identification and no period. The Fourier variable $k_0$ is continuous. Moreover:

- there is no positive cone on $\mathbb B_{\Phi}$ and no state, so there is no $\beta$ to compactify;
- the hyperbolic boost flow has rapidity $\theta\in\mathbb R$ with no period;
- the internal rotations in $\mathbb B_{\Phi}\cong\mathfrak u(2)$ are periodic in their real angle, but that angle is not an imaginary-time coordinate and carries no KMS condition.

Thus the material imaginary time is a line with a continuous heat semigroup, not a circle with a discrete ladder.

## Internal Compactness Is Not a Thermal Circle

The internal Lie algebra $\mathbb B_{\Phi}\cong\mathfrak u(2)$ is compact and every internal one-parameter subgroup has compact closure. A single-frequency internal rotation $e^{t\vec u}$ has period $2\pi$ in its real angle. That period is a rotation angle of the internal group, not an inverse temperature; no state, no KMS condition and no Gibbs weight is attached to it. The boost generator lies in $\mathbb B_{\Psi,\mathrm{tr}}$ and acts on $\mathbb B_{\Phi}$ by congruence from outside; its flow is non-compact.

## Boundary

No state, positive cone, Gibbs state, partition function or entropy is defined on $\mathbb B_{\Phi}$. The heat semigroup is an analytic semigroup on an auxiliary coordinate space; the Wick rotation is a complex change of coordinates. Neither produces a state or a thermal circle.

## Summary

The central element $j=ie_t$ (and the scalar $i$) exchanges the biquaternion sectors. Wick rotation $q'_t=ic\tau$ turns $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ into the positive-definite Euclidean form $c^{2}\tau^{2}+\lvert\vec q\rvert^{2}$ and the material d'Alembertian into the Euclidean Laplacian on $\mathbb R^4$ (up to a positive factor). The heat semigroup $P_s=e^{s\Delta_{\mathrm E}}$ has Gaussian kernel $(4\pi s)^{-2}e^{-\lvert x-y\rvert^{2}/(4s)}$ and continuous spectrum on $\mathbb R^4$; it is not a state-updating semigroup. There is no imaginary-time circle and no Matsubara ladder; the internal compact rotations are periodic in real time but carry no state and no KMS condition.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $j=ie_t$ | central imaginary element, $j^{2}=-e_t$, $j^{*}=-j$ |
| $q'_t,\vec q$ | material coordinates, $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ |
| $q'_t=ic\tau$ | Wick rotation to Euclidean coordinate $\tau$ |
| $\Delta_{\mathrm E}$ | Euclidean Laplacian on $\mathbb R^4$ |
| $P_s=e^{s\Delta_{\mathrm E}}$ | heat semigroup, $s>0$ |
| $K_s$ | Gaussian kernel $(4\pi s)^{-2}e^{-\lvert x-y\rvert^{2}/(4s)}$ |
| $\omega_n=2\pi n/\beta$ | Matsubara frequencies, absent on the material plane |

## Further Reading

- [The Imaginary-Time Direction and the Heat Semigroup](the-imaginary-time-direction-and-the-heat-semigroup.html). The general version.
- [Biquaternion Material Exponential Weights and the Laplace Half-Plane](biquaternion-material-exponential-weights-and-the-laplace-half-plane.html). The half-plane side.
- [Biquaternion Material Rapidity and the Thermal Parameter](biquaternion-material-rapidity-and-the-thermal-parameter.html). The non-periodic parameter.
- [The Biquaternion Material Internal Lie Algebra $\mathfrak u(2)$ and Its Periodic Flows](biquaternion-material-internal-lie-algebra-u2-and-its-periodic-flows.html). Compact internal rotations.
- [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html). The thermal circle and Matsubara ladder of the informational sector.
