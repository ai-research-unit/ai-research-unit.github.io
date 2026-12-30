# __The Imaginary-Time Direction and the Heat Semigroup__

----> <a href="../articles_physics_simplified/the-imaginary-time-direction-and-the-heat-semigroup_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

On the material sector the imaginary-time direction does not close into a circle. It produces an elliptic operator and a heat semigroup with continuous spectrum; there is no period, no discrete Matsubara ladder and no state. This article writes the construction in general algebraic terms and in the explicit biquaternion coordinate chart.

## The Imaginary-Time Direction

In a complex algebra with involution the scalar $i$ is central and satisfies $\sigma(ix)=\overline{i}\sigma(x)=-i\sigma(x)$; hence $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$. In the biquaternion algebra the element $j=ie_t$ plays the same role:
$$
j^{2}=-e_t,\qquad j^{*}=-j,\qquad J(x)=jx,\qquad J(A^{+})=A^{-},\quad J(A^{-})=A^{+},\quad J^{2}=-1.
$$
The map $J$ is an anti-homomorphism, $J(xy)=-J(x)J(y)$, because $j$ is central. It is the algebraic imaginary direction; it is not a state and has no thermal meaning by itself.

On the material slice
$$
\mathbb B_{\Phi}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\},
\qquad N=-q_t'^{2}+\lvert\vec q\rvert^{2},
$$
the element $ie_t$ is the direction of the coordinate $q'_t$. The material differential operator attached to $N$ is the Lorentzian d'Alembertian; the Wick rotation is the map $q'_t\mapsto i q'_t$ on the coordinate space, not on a state.

## The Heat Semigroup

On the auxiliary imaginary-time coordinate space define
$$
P_s=e^{s\Delta_{\mathrm E}},\qquad s>0,
$$
where $\Delta_{\mathrm E}$ is the Euclidean Laplacian. For $s,t>0$,
$$
P_sP_t=P_{s+t},
$$
and on $\mathbb R^4$ the kernel is the heat kernel
$$
K_s(u)=\frac{1}{(4\pi s)^{2}}e^{-\lvert u\rvert^{2}/(4s)}.
$$
The Fourier transform diagonalizes $P_s$ with multiplier $e^{-s\lvert k\rvert^{2}}$. The spectrum of $\Delta_{\mathrm E}$ is the continuous interval $(-\infty,0]$, with no discrete eigenvalues and no frequency lattice. The heat kernel is smooth for $s>0$, tends to the delta distribution as $s\downarrow0$, and decays to zero pointwise as $s\to\infty$ because the space is non-compact.

## What the Semigroup Is Not

The semigroup $P_s$ acts on functions of the auxiliary coordinate space. It is not a family of states, not a family of channels on $A^{-}$, and it does not preserve a positive cone (there is none on $A^{-}$). It has no entropy functional and no equilibrium state: the decay $P_s\to0$ pointwise is the spreading of a Gaussian on a non-compact plane, not relaxation to a Gibbs state.

## Why There Is No Matsubara Ladder

A Matsubara ladder requires a compact imaginary-time circle of circumference $\beta$ and a discrete Fourier spectrum $\omega_n=2\pi n/\beta$. On the material sector the imaginary direction is a non-compact line; the Wick-rotated operator has continuous spectrum. Internal elliptic rotations are compact in real time, but they carry no state and no KMS condition and do not produce an imaginary-time identification.

## Boundary

No state, positive cone, Gibbs state or entropy is constructed. The heat semigroup is a semigroup of operators on an auxiliary coordinate space; it is not a thermodynamic evolution and does not produce a thermal circle.

## Further Reading

- Mathematics source: [The Imaginary-Time Direction and the Heat Semigroup](../articles_maths/the-imaginary-time-direction-and-the-heat-semigroup.html).
- [The Absence of a Thermal Circle: Signature and Positive Cone](the-absence-of-a-thermal-circle-signature-and-positive-cone.html).
- [The Circle and the Hyperbola: Two Readings of the Congruence Parameter](the-circle-and-the-hyperbola-two-readings-of-the-congruence-parameter.html).
