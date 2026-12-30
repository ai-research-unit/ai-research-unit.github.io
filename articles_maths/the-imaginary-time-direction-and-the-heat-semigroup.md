# __The Imaginary-Time Direction and the Heat Semigroup__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

On the material sector the imaginary-time direction does not close into a circle. It produces an elliptic operator and a heat semigroup with continuous spectrum; there is no period, no discrete Matsubara ladder and no state. This article writes the construction in general algebraic terms and in the explicit biquaternion coordinate chart. The heat semigroup is a semigroup of operators on an auxiliary coordinate space; it is not a state-updating map, a channel or a thermodynamic evolution.

**Conventions.** $(A,\sigma)$ is a finite-dimensional complex algebra with involution and $A^{\pm}$ its sectors. In the biquaternion instance $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ and the material slice is
$$
\mathbb B_{\Phi}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\},
\qquad
N=-q_t'^{2}+\lvert\vec q\rvert^{2}.
$$
The coordinates $(q'_t,\vec q)$ are coordinates of the algebra, not assumed to be physical spacetime; the reading of $q'_t$ as a time coordinate is a coordinate convention. The central element $j=ie_t$ satisfies $j^{2}=-e_t$ and $j^{*}=-j$; it exchanges the sectors and is the algebraic imaginary direction.

## The Imaginary-Time Direction

**The central imaginary element.** In a complex algebra with involution, the scalar $i$ is central and satisfies $\sigma(ix)=\overline i\,\sigma(x)=-i\sigma(x)$; hence $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$. In the biquaternion algebra the element $j=ie_t$ plays the same role: $j^{2}=-e_t$, $j^{*}=-j$, and
$$
J(x)=jx,\qquad J(A^{+})=A^{-},\quad J(A^{-})=A^{+},\qquad J^{2}=-1.
$$
The map $J$ is an anti-homomorphism of the algebra, $J(xy)=-J(x)J(y)$, because $j$ is central with $j^{2}=-e_t$. It is the algebraic imaginary direction; it is not a state and has no thermal meaning by itself.

**The real coordinate and its Wick rotation.** On the material slice the element $ie_t$ is the direction of the coordinate $q'_t$. The quadratic form is
$$
N=-q_t'^{2}+\lvert\vec q\rvert^{2}.
$$
The Wick rotation is the complex change of coordinates
$$
q'_t=i\,c\,\tau,\qquad c>0,\quad \tau\in\mathbb R,
$$
which turns the form into
$$
N=c^{2}\tau^{2}+\lvert\vec q\rvert^{2},
$$
positive definite for $c>0$. Equivalently, in the real slice one treats the imaginary unit as a formal device and obtains a Euclidean quadratic form. The rotation is a change of variables in the coordinate expression of the algebra; it does not create a positive cone on $A^{-}$, and the Wick-rotated coordinates do not lie in the original real material slice.

**The wave operator.** The material differential operator attached to $N$ is the Lorentzian d'Alembertian
$$
\square_{\Phi}=-\partial_{q_t'}^{2}+\Delta_{\vec q},
$$
where $\Delta_{\vec q}$ is the Laplacian in the three spatial coordinates. Under $q'_t=ic\tau$, $\partial_{q_t'}^{2}=-c^{-2}\partial_\tau^{2}$, so
$$
\square_{\Phi}\longmapsto c^{-2}\partial_\tau^{2}+\Delta_{\vec q},
$$
an elliptic operator up to the positive constant. With $c=1$ the Wick-rotated operator is the Euclidean Laplacian
$$
\Delta_{\mathrm E}=\partial_\tau^{2}+\Delta_{\vec q}
=\partial_\tau^{2}+\partial_{x_1}^{2}+\partial_{x_2}^{2}+\partial_{x_3}^{2}
$$
on $\mathbb R^4$ (with sign convention chosen so that $\Delta_{\mathrm E}$ is negative definite; the positive elliptic operator is $L=-\Delta_{\mathrm E}$).

## The Heat Semigroup

**Definition.** The heat semigroup on the imaginary-time coordinate space is
$$
P_s=e^{s\Delta_{\mathrm E}}=e^{-sL},\qquad s>0,
$$
acting on functions (or tempered distributions) on $\mathbb R^4$.

**Proposition (semigroup and kernel).** For $s,t>0$, $P_sP_t=P_{s+t}$. On $\mathbb R^4$ the kernel is
$$
K_s(x,y)=(4\pi s)^{-2}\exp\!\left(-\frac{\lvert x-y\rvert^{2}}{4s}\right),
\qquad x,y\in\mathbb R^4,
$$
and $P_s f(x)=\int_{\mathbb R^4}K_s(x,y)f(y)\,dy$ for suitable $f$.

*Proof.* In the Fourier variable $k=(k_0,\vec k)$, $\Delta_{\mathrm E}$ acts as multiplication by $-\lvert k\rvert^{2}$, so $P_s$ acts as multiplication by $e^{-s\lvert k\rvert^{2}}$ and $P_sP_t$ as multiplication by $e^{-(s+t)\lvert k\rvert^{2}}$. The inverse Fourier transform of $e^{-s\lvert k\rvert^{2}}$ is the Gaussian displayed; the factor $(4\pi s)^{-d/2}$ with $d=4$ is the standard normalisation. $\square$

**The spectrum is continuous.** The Fourier transform diagonalises $P_s$ with multiplier $e^{-s\lvert k\rvert^{2}}$ for $k\in\mathbb R^4$. The spectrum of $\Delta_{\mathrm E}$ (and hence of $P_s$) is the continuous interval $(-\infty,0]$ (or $[0,\infty)$ for $L$), with no discrete eigenvalues and no frequency lattice. The heat kernel is smooth for $s>0$, tends to the delta distribution as $s\downarrow0$, and decays to zero pointwise as $s\to\infty$ because the space is non-compact.

**What the semigroup is not.** The semigroup $P_s$ acts on functions of the auxiliary coordinate space. It is not a family of states, not a family of channels on $A^{-}$, and it does not preserve a positive cone (there is none on $A^{-}$). It has no entropy functional and no equilibrium state: the decay $P_s\to0$ pointwise is the spreading of a Gaussian on a non-compact plane, not relaxation to a Gibbs state.

## Why There Is No Matsubara Ladder

A thermal circle of circumference $\beta$ identifies the imaginary-time coordinate $\tau\sim\tau+\beta$. Fourier analysis on the circle then quantises the frequency:
$$
\omega_n=\frac{2\pi n}{\beta},\qquad n\in\mathbb Z,
$$
which is the Matsubara ladder of the informational theory. The ladder is a consequence of compactness of the imaginary-time direction together with a state (a Gibbs weight) that supplies the period $\beta$.

On the material side neither ingredient is present:

1. **No compactification.** The imaginary-time coordinate $\tau$ obtained by Wick rotation runs over $\mathbb R$; the material plane is non-compact and there is no identification $\tau\sim\tau+\beta$. The Fourier variable is continuous, not a lattice.
2. **No period.** The hyperbolic flow has rapidity parameter $\theta\in\mathbb R$ with no period; the boost orbit is non-compact. An elliptic internal rotation is periodic in its real flow angle, but that angle is not an imaginary-time coordinate and carries no state or KMS condition.
3. **No state.** The trace in the informational partition function $Z(\beta)=\operatorname{tr}(e^{-\beta H})$ requires a Hilbert space and a positive density matrix; the material sector has neither a positive cone nor a state, so there is no $\beta$ to compactify.

The contrast is exact: the informational imaginary time is a circle because a KMS state makes it periodic; the material imaginary time is a line because no state makes it periodic. The heat semigroup on the line has continuous spectrum; the heat trace on the circle has the discrete Matsubara sum.

## The Internal Compactness Is Not a Thermal Circle

The internal Lie algebra $\mathbb B_{\Phi}\cong\mathfrak u(2)$ is compact, and every internal one-parameter subgroup has compact closure; a single-frequency internal rotation is periodic in real time. This periodicity must not be confused with a thermal circle:

- the internal flow is generated by $X\in A^{-}_{\mathrm{tr}}$ (a rotation), while the boost is generated by $H\in A^{+}_{\mathrm{tr}}$ and is non-compact;
- the internal period is an angle in the compact group, not a circumference $\beta$ in imaginary time;
- no state, no KMS condition and no Gibbs weight is attached to the internal rotation.

The compactness of the internal Lie algebra and the non-compactness of the hyperbolic orbit are compatible: they are the two halves of the congruence group.

## Boundary

No state, positive cone, Gibbs state, partition function or entropy is defined on the material sector. The heat semigroup is an analytic semigroup on a coordinate space; it produces no equilibrium and no thermal circle. The Wick rotation is a complex change of coordinates, not a construction of a state.

## Summary

On the material slice the imaginary direction is the central element $j=ie_t$ (or the scalar $i$) with $j^{2}=-e_t$. Wick rotation $q'_t=ic\tau$ turns the indefinite form $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ into a positive-definite Euclidean form and the Lorentzian d'Alembertian into the Euclidean Laplacian on $\mathbb R^4$. The heat semigroup $P_s=e^{s\Delta_{\mathrm E}}$ has Gaussian kernel $(4\pi s)^{-2}e^{-\lvert x-y\rvert^{2}/(4s)}$ and continuous spectrum; it is not a state-updating semigroup. There is no imaginary-time circle, no period $\beta$ and no discrete Matsubara ladder; the internal compact rotations are periodic in real time but carry no state and no KMS condition.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $j=ie_t$ | central imaginary element, $j^{2}=-e_t$, $j^{*}=-j$ |
| $q'_t,\vec q$ | material coordinates, $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ |
| $q'_t=ic\tau$ | Wick rotation to the Euclidean coordinate $\tau$ |
| $\Delta_{\mathrm E}$ | Euclidean Laplacian on $\mathbb R^4$ |
| $P_s=e^{s\Delta_{\mathrm E}}$ | heat semigroup, $s>0$ |
| $K_s$ | Gaussian heat kernel $(4\pi s)^{-2}e^{-\lvert x-y\rvert^{2}/(4s)}$ |
| $\omega_n=2\pi n/\beta$ | Matsubara frequencies, absent on the material plane |

## Further Reading

- [Exponential Weights and the Laplace Half-Plane](exponential-weights-and-the-laplace-half-plane.html). The half-plane replaced by the heat semigroup on the material side.
- [Rapidity as the Material Thermal Parameter](rapidity-as-the-material-thermal-parameter.html). The non-periodic parameter of the hyperbolic flow.
- [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html). The thermal circle and the Matsubara ladder of the informational sector.
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html). The obstruction chain.
- [Reduced Biquaternion Material Imaginary Time on the Declared Axis](reduced-biquaternion-material-imaginary-time-on-the-declared-axis.html). The two-dimensional reduced version of this construction.
- [The Internal Lie Algebra of the Material Sector Is Compact](the-internal-lie-algebra-of-the-material-sector-is-compact.html). Compact internal rotations are not a thermal circle.
