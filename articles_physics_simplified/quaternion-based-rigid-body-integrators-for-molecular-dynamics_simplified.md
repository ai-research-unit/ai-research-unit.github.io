# __Quaternion-Based Rigid-Body Integrators for Molecular Dynamics (simplified)__

----> <a href="../articles_physics/quaternion-based-rigid-body-integrators-for-molecular-dynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free rigid body $\dot L=L\times\omega$, $\dot \tilde q=\frac12\tilde q\vec\omega$ splits into three exact sub-flows (a plane rotation of $L$ and an exponential boost of $\tilde q$); the Strang composition is second order, preserves $\lvert L\rvert^2$ and $\lVert \tilde q\rVert=1$ exactly and keeps the energy in a bounded band while explicit Euler drifts; the quaternion needs no constraint force, and the reduced algebra cannot carry an orientation because it is commutative.

**Symbols:** $\tilde q\in S^3$ the attitude quaternion; $L$ the body angular momentum, $\omega=J^{-1}L$; $J=\operatorname{diag}(J_1,J_2,J_3)$ the inertia; $H=\frac12L\cdot\omega$ the rotational energy; $H_i=\frac12L_i^2/J_i$ the three parts; $h$ the step; $k_B$, $T$ the Boltzmann constant and temperature.

## The Load-Bearing Ideas

### 1. The splitting

For $H_i$: $L_i$ constant, $(L_j,L_k)$ (cyclic) rotated by $\omega_i h$, and $\tilde q\mapsto \tilde q\exp(\frac h2(0,\omega_i e_i))$. The Strang composition $1/2,2/2,3,2/2,1/2$ is symplectic and preserves $\lvert L\rvert^2$ and $\lVert \tilde q\rVert=1$ exactly.

### 2. The numbers

$J=(1,2,3)$, $L_0=(1,0.2,0.5)$ ($H_0=0.551667$, $\lvert L_0\rvert=1.135782$), $\tilde q_0=(1,0,0,0)$:

| $h$ | relative energy fluctuation |
|---|---|
| $0.05$ | $8.35\times10^{-6}$ |
| $0.01$ | $3.3\times10^{-7}$ |
| $0.002$ | $1.0\times10^{-8}$ |

Scales as $h^2$ (ratios $25$ and $33$). Over $20000$ steps at $h=0.01$ ($t=200$): fluctuation stays $3.3\times10^{-7}$, final relative error $5\times10^{-8}$, $\lVert \tilde q\rVert-1=0.0$. Explicit Euler, same window: energy $+11.6\%$, $\lvert L\rvert$ from $1.135782$ to $1.259567$ ($+10.9\%$).

### 3. The rotational temperature

Nonlinear molecule: $\langle\frac12L\cdot\omega\rangle=\frac32k_BT$ (three degrees of freedom); linear: $k_BT$. The instantaneous estimator $2H/(3k_B)$ has relative fluctuation $\sqrt{2/3}$ per sample, reduced by $\sqrt N$ by block averaging.

### 4. The constraint force

The constraint is $\lVert \tilde q\rVert=1$; the projection is $\tilde q\mapsto \tilde q/\lVert \tilde q\rVert$ and the RATTLE-type multiplier is $\digamma_{\mathrm{lag}}\tilde q$ with $\digamma_{\mathrm{lag}}=-\tilde q\cdot\dot \tilde q/\lVert \tilde q\rVert^2$. The exact sub-flows already preserve the norm (zero deviation in the long run), so the multiplier is unnecessary for the splitting; it is the rotation-matrix carrier that needs the Gram–Schmidt or polar re-orthogonalisation.

### 5. The guard and the arithmetic

In $\mathbb{H}$ every nonzero element is invertible: no guard. $\mathbb{B}_{\mathrm{red}}$ is commutative, its invertibles abelian, no $SU(2)$: it cannot carry the orientation; the three-channel encoding's zero divisors are $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$. Per step: five sub-flows, each a plane rotation (4 multiplications) and a quaternion product ($16$ multiplications), about $80$ real multiplications plus the trigonometric evaluation; the matrix carrier is $27+20+18$ multiplications and needs the re-orthogonalisation.

## What the Article Does Not Claim

It does not claim the quaternion allows a larger step: the accuracy is the splitting's $h^2$ and the step is set by the dynamics. It does not claim the double cover is removed: $\tilde q$ and $-\tilde q$ are the same rotation. It does not claim a better temperature estimator. It does not claim a new algorithm: the rigid-body splitting is standard.

## Five-Sentence Summary

1. The rigid body splits into three exact sub-flows, one plane rotation of $L$ and one exponential boost of $\tilde q$ each, composed by Strang as $1/2,2/2,3,2/2,1/2$.
2. The energy fluctuation is $8.35\times10^{-6}$, $3.3\times10^{-7}$, $1.0\times10^{-8}$ at $h=0.05,0.01,0.002$, scaling as $h^2$.
3. Over $20000$ steps at $h=0.01$ the fluctuation stays at $3.3\times10^{-7}$ with final error $5\times10^{-8}$ and $\lVert \tilde q\rVert-1=0.0$, while explicit Euler gives $+11.6\%$ energy and $+10.9\%$ in $\lvert L\rvert$.
4. The rotational temperature is $\langle H\rangle=\frac32k_BT$ (nonlinear) and the norm constraint needs no multiplier.
5. The reduced algebra cannot carry an orientation (commutative), and one step is about $80$ real multiplications plus the trigonometric evaluation.

## One-Sentence Version

The quaternion splitting integrator is second order ($h^2$ energy fluctuation $3.3\times10^{-7}$ at $h=0.01$), drift-free over $20000$ steps with $\lVert \tilde q\rVert=1$ exactly, needs no constraint force, and the reduced algebra is too commutative to carry the orientation.

## What This Simplification Omits

- The proofs of the splitting's exact sub-flows, of the Casimir conservation and of equipartition; the notation table; the further reading; the discussion of the sheet jump and of the Euler drift mechanism.

Kept: the claim; the symbols; the splitting; the step table; the long-run and Euler numbers; the temperature; the constraint force; the guard.
