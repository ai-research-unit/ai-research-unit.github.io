# __Biquaternion: The Circle and the Hyperbola in the Two Sectors__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

In the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the two sectors display the two geometries of the congruence parameter: a compact **circle** on the informational sector and a non-compact **hyperbola** on the material sector. Several distinct circles and hyperbolas occur in the algebra, and they must not be conflated: the thermal circle of a Gibbs state, the compact stabilizer circle of a density matrix, the periodic circle of an internal elliptic flow, and the hyperbolic boost orbit on the material slice. This article separates them and states the exact biquaternion formulas.

**Conventions.** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, with basis $e_t=1,e_x,e_y,e_z$, central $i$ satisfying $i^{2}=-1$ and $i^{*}=-i$, and quaternion units $e_x^{2}=e_y^{2}=e_z^{2}=e_t$, $e_xe_y=e_z$ cyclic. The involution is $(\lambda\otimes q)^{*}=\overline\lambda\otimes\bar q$. The sectors are
$$
\mathbb B_{\Psi}=\{q_t e_t+i\vec q\},\qquad
\mathbb B_{\Phi}=\{iq'_t e_t+\vec q\},\qquad
\mathbb B_{\Psi}\oplus\mathbb B_{\Phi}=\mathbb B .
$$
The material norm is $N(iq'_te_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2}$, of signature $(3,1)$. The central exchange is $j=ie_t$ with $j^{2}=-e_t$ and $j^{*}=-j$. The normalized trace is denoted $\tau$ (with $\tau(e_t)=1$).

## The Informational Sector: States and the Bloch Ball

Every Hermitian element of $\mathbb B_{\Psi}$ can be written
$$
\rho=\frac12\bigl(e_t+s\bigr),\qquad s=i\vec s\in\mathbb B_{\Psi},\quad \vec s\in\mathbb R^{3},
$$
with $\tau(\rho)=1$. The element is a positive density matrix exactly when
$$
\lvert\vec s\rvert\le1.
$$
The boundary $\lvert\vec s\rvert=1$ is the pure-state sphere; the interior is the mixed ball. This is the Bloch ball of the finite-dimensional two-level description, expressed in biquaternion coordinates. The eigenvalues of $\rho$ are $\frac12(1\pm\lvert\vec s\rvert)$, non-negative exactly in the ball.

A Gibbs state at inverse-temperature parameter $\beta$ is
$$
\rho_\beta=\frac{e^{-\beta H}}{Z(\beta)},\qquad Z(\beta)=\operatorname{tr}(e^{-\beta H}),
$$
with $H\in\mathbb B_{\Psi}$ Hermitian; its Bloch vector points along the axis of $H$ with magnitude $\tanh(\beta\lvert\vec h_\Psi\rvert)$ and saturates the boundary as $\beta\to\infty$ (zero temperature) and shrinks to the centre as $\beta\to0$ (infinite temperature).

## The Material Sector: The Hyperbolic Orbit

The material slice carries the indefinite norm
$$
N(iq'_te_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2}.
$$
A boost in the direction $\vec u\in\mathbb R^{3}$, $\lvert\vec u\rvert=1$, is the Hermitian rotor
$$
g_\theta=\exp(\theta i\vec u/2)
=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,\qquad g_\theta^{*}=g_\theta,\quad N(g_\theta)=1.
$$
The congruence $C_{g_\theta}(x)=g_\theta x g_\theta$ preserves $\mathbb B_{\Phi}$ and has the orbit (proved in [The Hyperbolic Congruence Orbit on the Material Sector](the-hyperbolic-congruence-orbit-on-the-material-sector.html)):
$$
q'_t\mapsto q'_t\cosh\theta-q_\parallel\sinh\theta,\qquad
q_\parallel\mapsto q_\parallel\cosh\theta-q'_t\sinh\theta,
\qquad
\vec q_\perp\mapsto\vec q_\perp .
$$
The combinations $q'_t\pm q_\parallel$ scale as $e^{\pm\theta}$; the orbit is a hyperbola of constant $N$, with the null cone $q'_t=\pm q_\parallel$ as the boundary at $\theta\to\pm\infty$. The parameter $\theta\in\mathbb R$ is the **rapidity**; it is unbounded and has no non-zero period.

## Three Distinct Circles and One Hyperbola

### 1. The stabilizer circle of a density matrix

Let $\vec u$ be an axis and let $R_t=e^{t\vec u}=\cos t e_t+\sin t\,\vec u\in\mathbb B_{\Phi}$ be a rotation. Conjugation by $R_t$ on $\mathbb B_{\Psi}$,
$$
\rho\longmapsto R_t\rho R_t^{*}=R_t\rho R_t^{-1},
$$
leaves $i$ central and rotates the Bloch vector $\vec s$ around $\vec u$:
$$
\vec s\longmapsto R_{\vec u}(t)\vec s .
$$
For a state whose Bloch vector lies on the axis $\vec u$, $R_t\rho R_t^{-1}=\rho$ for all $t$: this is the **stabilizer circle** $\mathrm{SO}(2)$ of the state. Its period is $2\pi$ in the rotation angle. It is a compact symmetry of the state; it is not a thermal circle and carries no temperature and no KMS condition.

### 2. The periodic internal elliptic flow

The internal Lie algebra $\mathbb B_{\Phi}\cong\mathfrak u(2)$ is compact, so a single-frequency internal one-parameter subgroup has compact closure. Its parameter is an angle; its period is determined by the frequency. This is the elliptic class of the congruence. It is a circle of the internal group, not a circle in imaginary time and not a thermal circle.

### 3. The thermal circle of a Gibbs state

For a Gibbs state the KMS condition identifies the imaginary modular parameter with period $\beta$: the analytically continued two-point function is defined on a strip $0<\operatorname{Im}z<\beta$ and satisfies $F_{a,b}(t+i\beta)=\omega(\sigma_t(b)a)$. Fourier analysis on the circle $\mathbb R/\beta\mathbb Z$ gives the Matsubara ladder $\omega_n=2\pi n/\beta$. This circle exists only because a positive state and a modular flow exist; it is not an internal rotation of $\mathbb B_{\Phi}$ and not the stabilizer circle.

### 4. The hyperbolic boost orbit

The boost rotor $g_\theta$ gives the hyperbola on $\mathbb B_{\Phi}$ described above. The same rotor acts on the Bloch ball by the projective congruence
$$
\rho\longmapsto \frac{g_\theta\rho g_\theta}{\operatorname{tr}(g_\theta\rho g_\theta)},
$$
since $g_\theta$ is not unitary and the trace is renormalized. On the axis of the boost this is the Möbius addition of rapidities. If the state has Bloch vector $s_\parallel=\tanh\Theta$ along the axis and $\Theta=\beta\lvert\vec h_\Psi\rvert$, then
$$
s_\parallel\longmapsto \frac{s_\parallel-\tanh\theta}{1-s_\parallel\tanh\theta}
=\tanh(\Theta-\theta),
$$
so the boost **displaces** the dimensionless thermal parameter, $\Theta\mapsto\Theta-\theta$, and hence
$$
\beta\longmapsto\beta-\frac{\theta}{\lvert\vec h_\Psi\rvert}.
$$
This is the exact informational reading of the boost parameter. On the material side the same $\theta$ is the rapidity of the hyperbolic orbit; the two readings are one congruence parameter, not two different groups.

## What the Central Exchange Does

The central element $j=ie_t$ defines $J(x)=jx$, an anti-homomorphism with $J^{2}=-e_t$ as an operator on the algebra ($J^{2}=-\mathrm{id}$), $J(\mathbb B_{\Psi})=\mathbb B_{\Phi}$, $J(\mathbb B_{\Phi})=\mathbb B_{\Psi}$. On generators,
$$
J(\vec u)=i\vec u\quad(\text{rotation}\mapsto\text{boost}),\qquad
J(i\vec u)=-\vec u\quad(\text{boost}\mapsto\text{rotation}).
$$
It exchanges the generator classes but not the flows: $J(e^{t\vec u})=i\cos t\,e_t+i\sin t\,\vec u$ while $e^{tJ(\vec u)}=\cosh t+i\sinh t\,\vec u$. It also does not preserve the positive cone; $J(\rho)$ is not a positive element of $\mathbb B_{\Phi}$ (indeed there is no positive cone there). This is why the circle and the hyperbola are two readings of one group, not two sectors exchanged by $J$.

## Why the Circle Is Not the Hyperbola

The circle and the hyperbola differ in the sign of the invariant quadratic form:
$$
\text{circle: } N(\vec u)=+1 \text{ on the compact rotation directions},\qquad
\text{hyperbola: } N(i q'_t e_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2}.
$$
The elliptic generator has $\Delta=-\det X=-\lambda^{2}<0$ (eigenvalues $\pm i\lambda$), the hyperbolic boost generator has $\Delta=+\lambda^{2}>0$ (eigenvalues $\pm\lambda$). The elliptic flow has bounded orbits and a period; the hyperbolic flow has unbounded orbits and no period. The positive cone exists only on $\mathbb B_{\Psi}$, where the boost acts on states projectively and shifts $\beta$; the material slice has no cone, and there the boost acts on the hyperbola with rapidity.

## Boundary

No state, positive cone, Gibbs state, entropy, partition function or KMS condition is defined on $\mathbb B_{\Phi}$. The thermal circle and the stabilizer circle belong to $\mathbb B_{\Psi}$; the internal elliptic circle belongs to the compact group; the hyperbola belongs to $\mathbb B_{\Phi}$. No transfer of a state between them is asserted.

## Summary

In $\mathbb B$ the informational sector $\mathbb B_{\Psi}$ carries the Bloch ball of density matrices, the stabilizer circle of a state, and the thermal circle of the KMS condition at period $\beta$. The material sector $\mathbb B_{\Phi}$ carries the indefinite norm of signature $(3,1)$ and the hyperbolic boost orbit with rapidity $\theta\in\mathbb R$, approaching the null cone at $\theta\to\pm\infty$. The boost rotor acts on both: as a projective Möbius transformation on the Bloch ball, displacing the Gibbs inverse temperature by $\beta\mapsto\beta-\theta/\lvert\vec h_\Psi\rvert$, and as a hyperbolic rotation on $\mathbb B_{\Phi}$. The central exchange $J$ is an anti-homomorphism that exchanges rotation and boost generators but not flows and does not preserve positivity.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb B_{\Psi},\mathbb B_{\Phi}$ | informational and material sectors |
| $\rho=\frac12(e_t+s)$ | density matrix, positive for $\lvert\vec s\rvert\le1$ |
| $g_\theta=\exp(\theta i\vec u/2)$ | boost rotor, Hermitian, $N(g_\theta)=1$ |
| $q'_t,\vec q_\parallel,\vec q_\perp$ | material coordinates parallel to $\vec u$ |
| $\vec s\mapsto R_{\vec u}(t)\vec s$ | stabilizer rotation circle of the Bloch vector |
| $\beta,\theta$ | thermal period and rapidity |
| $J(x)=jx$ | central exchange anti-homomorphism, $j=ie_t$ |

## Further Reading

- [The Circle and the Hyperbola: Two Readings of the Congruence Parameter](the-circle-and-the-hyperbola-two-readings-of-the-congruence-parameter.html). The general version of this bridge.
- [Biquaternion: What the Material Congruence Flow Transfers and Refuses](biquaternion-what-the-material-congruence-flow-transfers-and-refuses.html). The biquaternion transfer/refusal lists.
- [Biquaternion: Rapidity on the Material Sector](biquaternion-material-rapidity-and-the-thermal-parameter.html). The material rapidity in biquaternion coordinates.
- [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html). The thermal circle of the informational theory.
- [Biquaternion Material: The Signature Obstruction to a Thermal Circle](biquaternion-material-signature-obstruction-to-a-thermal-circle.html). The signature obstruction.
- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The exchange $J$.
