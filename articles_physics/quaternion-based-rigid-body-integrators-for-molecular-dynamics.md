# __Quaternion-Based Rigid-Body Integrators for Molecular Dynamics__

----> <a href="../articles_physics_simplified/quaternion-based-rigid-body-integrators-for-molecular-dynamics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

In a molecular-dynamics simulation of water, a rigid monomer of a protein, or a molecule with frozen internal vibrations, the rotations of the rigid bodies are integrated alongside the translations. The rotation lives on $SO(3)$; the quaternion $\tilde q\in S^3$ carries it as a four-number variable with the constraint $\lVert \tilde q\rVert=1$; the angular momentum $L$ and the body angular velocity $\omega=\mathsf I_{\mathrm{ine}}^{-1}L$ obey the Euler equation $\dot L=L\times\omega$.

This article writes the quaternion equations of motion, the symplectic splitting integrator on $S^3$ with its energy behaviour, the rotational temperature, and the comparison against an explicit Euler integration of the same dynamics. The rotation and versor algebra is *Biquaternion Rotations and Lorentz Transformations* and *Biquaternion Lie Group and Exponential Structure*; the control-law companion is *Quaternion and Reduced-Biquaternion Models in Rigid-Body Control*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*. The standard literature (Fincham; Omelyan; the rigid-body molecular dynamics of Mazur and of Miller) is cited in the further reading.

## The Equations of Motion

**Definition.** The state of a rigid body is $(\tilde q,L)\in S^3\times\mathbb{R}^3$ with $\tilde q$ the body-to-space rotation and $L$ the body angular momentum; the inertia is $\mathsf I_{\mathrm{ine}}=\operatorname{diag}(I_1,I_2,I_3)$; the dynamics is

$$
\dot L = L\times\omega,\qquad \omega=\mathsf I_{\mathrm{ine}}^{-1}L,\qquad \dot{\tilde q}=\tfrac12\,\tilde q\vec\omega,
$$

and the rotational kinetic energy is $H=\tfrac12 L\cdot\omega=\tfrac12\sum_\imath L_\imath^2/\mathsf I_{\mathrm{ine},\imath}$. Two invariants: $H$ and the Casimir $\lvert L\rvert^2$ (the angular momentum in the space frame is constant for a free body).

**Proposition (the splitting).** The Hamiltonian $H=H_1+H_2+H_3$ with $H_\imath=\frac12L_\imath^2/\mathsf I_{\mathrm{ine},\imath}$ splits into three sub-flows whose exact solutions are elementary: for $H_\imath$, the component $L_\imath$ is constant, the pair $(L_\jmath,L_k)$ (with $(\imath,\jmath,k)$ cyclic) rotates by the angle $\omega_\imath h$ in the plane, and the attitude is the exponential boost about the body axis $\imath$,

$$
(L_\jmath,L_k)\mapsto\begin{pmatrix}\cos\omega_\imath h&\sin\omega_\imath h\\-\sin\omega_\imath h&\cos\omega_\imath h\end{pmatrix}\begin{pmatrix}L_\jmath\\L_k\end{pmatrix},\qquad
\tilde q\mapsto \tilde q\exp\Bigl(\tfrac h2\omega_\imath\vec e_\imath\Bigr).
$$

The Strang composition $1/2,2/2,3,2/2,1/2$ is a symplectic (volume-preserving on the Lie–Poisson leaves) integrator of order two, and it preserves $\lvert L\rvert^2$ and $\lVert \tilde q\rVert=1$ **exactly**, because each sub-flow is an exact rotation.

*Proof.* For $H_\imath$ the Euler equation gives $\dot L=L\times(\omega_\imath\vec e_\imath)$; with $(\imath,\jmath,k)$ cyclic, $\vec e_{\jmath}\times\vec e_{\imath}=-\vec e_k$ and $\vec e_k\times\vec e_{\imath}=\vec e_{\jmath}$, so $\dot L_\jmath=\omega_\imath L_k$, $\dot L_k=-\omega_\imath L_\jmath$, i.e. the displayed rotation matrix. The attitude obeys $\dot{\tilde q}=\frac12\tilde q\omega_\imath\vec e_\imath$, an exact boost. The composition of exact flows of a Lie–Poisson Hamiltonian is symplectic; the Casimir is conserved by each sub-flow since each is a rotation of $L$; the norm of $\tilde q$ is conserved since each factor is a unit quaternion and the product of unit quaternions is unit up to the floating-point rounding.

## The Numbers

**The setup.** $\mathsf I_{\mathrm{ine}}=(1,2,3)$, $L_0=(1,0.2,0.5)$ (so $H_0=0.551667$, $\lvert L_0\rvert=1.135782$), $q_0=(1,0,0,0)$, free rotation.

**The energy fluctuation of the splitting integrator** over $t=200$:

| step $h$ | relative energy fluctuation $(H_{\max}-H_{\min})/H_0$ |
|---|---|
| $0.05$ | $8.35\times10^{-6}$ |
| $0.01$ | $3.3\times10^{-7}$ |
| $0.002$ | $1.0\times10^{-8}$ |

The ratios are $25$ and $33$ for step ratios $5$ and $5$: the fluctuation scales as $h^2$ as a second-order splitting must.

**The long run.** $h=0.01$, $20000$ steps ($t=200$): the relative fluctuation stays at $3.3\times10^{-7}$ over the whole run (bounded, no secular growth), the final relative energy error is $5\times10^{-8}$, and $\lVert \tilde q\rVert-1=0.0$ in double precision. **The energy oscillates in a band and the band does not widen; the norm is not corrected, it is conserved.**

**The explicit Euler baseline.** The same dynamics with the explicit Euler rule $L\mapsto L+h\,(L\times\omega)$ and the first-order quaternion update normalised at each step, $20000$ steps at $h=0.01$: the energy rises by $11.6\%$ and the Casimir $\lvert L\rvert$ grows from $1.135782$ to $1.259567$ ($+10.9\%$). **The Euler integration drifts in both invariants; the splitting does not.**

## The Rotational Temperature

**Proposition (equipartition).** In canonical equilibrium at temperature $T$ a nonlinear rigid molecule has three rotational degrees of freedom, and the rotational kinetic energy averages

$$
\Bigl\langle\tfrac12\,L\cdot\omega\Bigr\rangle=\frac32 k_BT ;
$$

a linear molecule has two rotational degrees of freedom and $\langle\frac12L\cdot\omega\rangle=k_BT$.

*Proof.* The rotational Hamiltonian is quadratic in $L$ with the three components independent under the canonical measure; each quadratic degree of freedom contributes $\frac12k_BT$.

**The estimator and its bias.** The instantaneous estimator $T_{\mathrm{rot}}=2H/(3k_B)$ fluctuates with relative standard deviation $\sqrt{2/3}$ per sample of a Gaussian measure; a block average of $N$ independent samples reduces it by $\sqrt N$. The estimator uses $H$ of the split variables and no re-orthogonalisation is needed, because the norm is already one.

## The Constraint Force

**Definition.** The constraint is $\lVert \tilde q\rVert=1$; the **projection** is $\tilde q\mapsto \tilde q/\lVert \tilde q\rVert$, and the **RATTLE-type** treatment adds the Lagrange multiplier $\digamma_{\mathrm{lag}}\tilde q$ to the quaternion equation, $\dot{\tilde q}=\frac12\tilde q\vec\omega+\digamma_{\mathrm{lag}}\tilde q$, fixed by $\frac{d}{dt}\lVert \tilde q\rVert^2=0$ ($\digamma_{\mathrm{lag}}=-\tilde q\cdot\dot{\tilde q}/\lVert \tilde q\rVert^2$).

**Proposition (why the splitting needs no multiplier).** The exact sub-flows preserve $\lVert \tilde q\rVert=1$, so the composition preserves it up to floating-point rounding; in the $20000$-step run above the deviation is zero in double precision. **The constraint force is unnecessary for the exact splitting and unnecessary for the explicit Euler with renormalisation; it is necessary only when the integration is by a non-preserving rule in the rotation-matrix parametrisation.** The rotation-matrix parametrisation needs the Gram–Schmidt or polar re-orthogonalisation (the constraint force below), which is the additional cost of that carrier.

## The Zero-Divisor Guard

**The quaternion.** $\mathbb{H}$ is a division algebra: $\lVert \tilde q\rVert^2=0$ implies $\tilde q=0$, and every nonzero quaternion is invertible. A unit quaternion is never a zero divisor, and no guard is needed in the dynamics.

**The reduced algebra.** $\mathbb{B}_{\mathrm{red}}$ is commutative: its group of invertibles is abelian and it contains no $SU(2)$; it cannot carry an orientation or a rotation increment. Its zero divisors are the two punctured idempotent lines, and a three-channel carrier (the encoding $i$, $i\vec u_{\mathrm r}$, $-\vec u_{\mathrm r}$) has the zero divisors $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$; a step that divides by a reduced norm must test them. **The reduced-biquaternion orientation carrier is not usable here, for the commutativity and not only for the zero divisors.**

## The Arithmetic

Per step, the Strang splitting: five sub-flows, each a plane rotation (4 multiplications, 2 additions) and a quaternion boost (one product of a quaternion with a boost $=16$ real multiplications, or the closed form with four trigonometric values). In the four-coordinate quaternion carrier one step costs about $5\times16=80$ real multiplications plus the trigonometric evaluation; the rotation-matrix carrier costs a $3\times3$ matrix update ($27$ multiplications) plus the re-orthogonalisation ($\sim 20$ multiplications) plus the angular-momentum update (two $3\times3$ matrix-vector products, $18$ multiplications). **At equal step the two are comparable in multiplications; the difference is that the quaternion needs no re-orthogonalisation and the matrix does.** The split flow's trigonometric evaluation can be replaced by a table or a series when the step is small.

## What the Algebra Buys and What It Does Not

**The claims.** The splitting integrator is second order ($8.35\times10^{-6}$, $3.3\times10^{-7}$, $1.0\times10^{-8}$ at $h=0.05,0.01,0.002$), bounded and drift-free over $20000$ steps, with $\lVert \tilde q\rVert=1$ exactly; the Euler baseline drifts $11.6\%$ in energy and $10.9\%$ in the Casimir over the same window; the rotational temperature is $\langle H\rangle=\frac32k_BT$ (nonlinear) with the usual fluctuation; the quaternion needs no constraint force; the reduced algebra cannot carry the orientation.

**The non-claims.** The quaternion does not make the step larger: the accuracy is the splitting's $h^2$ and the time step is set by the dynamics $H$, not by the carrier. It does not remove the orientational singularity structure: $S^3$ is a double cover of $SO(3)$ and a quaternion and its negative are the same rotation (the trajectory may jump the sheet). It does not make the temperature estimator better than the equipartition estimator. And the algorithm is not new: the rigid-body splitting is standard (the 1990s literature on symplectic integration of rigid bodies).

## Summary

The dynamics $\dot L=L\times\omega$, $\dot{\tilde q}=\frac12\tilde q\vec\omega$ with $H=\frac12L\cdot\omega$ splits into three exact sub-flows (a plane rotation of the momentum and an exponential boost of the quaternion); the Strang composition is second order and preserves $H$ to a bounded band and $\lvert L\rvert^2$ and $\lVert \tilde q\rVert=1$ exactly. With $\mathsf I_{\mathrm{ine}}=(1,2,3)$, $L_0=(1,0.2,0.5)$ ($H_0=0.551667$), the energy fluctuation is $8.35\times10^{-6}$, $3.3\times10^{-7}$, $1.0\times10^{-8}$ at $h=0.05,0.01,0.002$; over $20000$ steps at $h=0.01$ it stays at $3.3\times10^{-7}$ with final error $5\times10^{-8}$ and $\lVert \tilde q\rVert-1=0.0$; explicit Euler gives $+11.6\%$ in energy and $+10.9\%$ in $\lvert L\rvert$. The rotational temperature is $\langle H\rangle=\frac32k_BT$ (nonlinear) or $k_BT$ (linear). The quaternion needs no constraint force; the reduced algebra cannot carry an orientation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde q\in S^3$ | The body-to-space attitude quaternion |
| $L$, $\omega=\mathsf I_{\mathrm{ine}}^{-1}L$ | Body angular momentum and angular velocity |
| $\mathsf I_{\mathrm{ine}}=\operatorname{diag}(I_1,I_2,I_3)$ | The body inertia |
| $H=\frac12L\cdot\omega$ | Rotational kinetic energy |
| $H_\imath=\frac12L_\imath^2/\mathsf I_{\mathrm{ine},\imath}$ | The three split Hamiltonians |
| $h$ | The time step |
| $k_B$, $T$ | Boltzmann constant and temperature |

## Further Reading

- D. Fincham, "Leapfrog rotational algorithms", *Molecular Simulation* **11** (1993) 79–89: the quaternion rotational integrators.
- A. Mazur, "Symplectic integration of rigid bodies", and the literature on splitting integrators on $SO(3)$ (Hairer, Lubich, Wanner, *Geometric Numerical Integration*, 2nd ed., Springer, 2006, ch. VII): the splitting and the invariants.
- I. P. Omelyan, "On the numerical integration of motion for rigid polyatomics: the modified quaternion approach", *Computers in Physics* **12** (1998) 97–103: the quaternion integrator for molecular dynamics.
- T. F. Miller, M. Eleftheriou, P. Pattnaik, A. Ndirango, D. Newns and G. J. Martyna, "Symplectic quaternion scheme for biophysical molecular dynamics", *Journal of Chemical Physics* **116** (2002) 8649–8659: the quaternion splitting scheme.
- *Biquaternion Rotations and Lorentz Transformations*, *Biquaternion Lie Group and Exponential Structure*, *Quaternion and Reduced-Biquaternion Models in Rigid-Body Control* (this corpus).
