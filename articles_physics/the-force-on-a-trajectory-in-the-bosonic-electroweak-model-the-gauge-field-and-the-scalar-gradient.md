# __The Force on a Trajectory in the Bosonic Electroweak Model: The Gauge Field and the Scalar Gradient__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-bosonic-electroweak-model-the-gauge-field-and-the-scalar-gradient_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** In the guidance-equation picture, a bosonic trajectory follows the scalar doublet's conserved current. Its acceleration has two parts and only two: a gauge Lorentz force built from the electroweak field strengths, and the gradient of the scalar potential. There is no spin term because there is no spin-half field, and no colour term because there is no colour connection.

**The answer.**

$$
\boxed{\;
u_{\imath}=\frac{j_{\imath}}{\rho},\qquad
m\frac{du_{\imath}}{d\tau}
=q\,F_{\imath\jmath}u_{\jmath}+q_Z\,F_{Z,\imath\jmath}u_{\jmath}
-\partial_{\imath} V_{\mathrm{eff}},\qquad
V_{\mathrm{eff}}=V(H)+V_{\mathrm{grad}}(H)\;}
$$

where $j_{\imath}$ is the scalar doublet's current and $V_{\mathrm{grad}}$ contains the gradient and quantum-potential terms of the scalar modulus. The gauge force is the electroweak one; the scalar force is the gradient of the Mexican-hat potential.

## The Guidance Current

The conserved current of the complex doublet is

$$
j_{\imath}=i\Bigl[H^\dagger D_{\imath} H-(D_{\imath} H)^\dagger H\Bigr],
$$

real by construction, with $D_{\imath}=\partial_{\imath}+ig\tau_aW_{a,\imath}+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath}$. The density is $\rho=j_{0}$ and the trajectory four-velocity is

$$
u_{\imath}=\frac{j_{\imath}}{\rho},\qquad u_{\imath} u_{\imath}=1.
$$

Differentiating along the worldline and using the scalar equation

$$
D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0
$$

gives the force law below. The derivation is the scalar analogue of the parent guidance-equation derivation; the difference is that there is no Dirac current and therefore no spin transport equation.

## The Gauge Force

The gauge part is the Lorentz force in the electroweak background:

$$
f_{\mathrm{gauge},\imath}
=q\,F_{\imath\jmath}u_{\jmath}+q_Z\,F_{Z,\imath\jmath}u_{\jmath}
+q_W\bigl(W_{+,\imath\jmath}u_{\jmath}\bigr)\,\text{(charge-changing part)},
$$

with $q$ the electric charge of the trajectory, $q_Z$ its neutral-current charge, and $F_{\imath\jmath}$, $F_{Z,\imath\jmath}$ the broken-basis curvatures. In the symmetric basis the same force is written with the $\mathrm{SU}(2)_L$ and hypercharge curvatures and the generator of the representation.

For a neutral trajectory $q=0$ and the long-range electromagnetic force vanishes; the $Z$ force is short range and suppressed by $1/M_Z^2$ in the local limit. For a charged trajectory the photon force is the long-range one. The $W_{\pm}$ part changes the charge of the trajectory and is short range.

There is no Wong precession term because the trajectory carries no matrix-valued charge in the bosonic model: the only charge is the representation label of the scalar doublet, which is fixed. There is no spin force because there is no spin density.

## The Scalar Gradient

The scalar part is the gradient of the effective scalar potential. For a real background $H_0=(0,(v+h)/\sqrt2)^T$,

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4,
$$

so

$$
-\frac{\partial V}{\partial h}
=-m_h^2h-\frac{3m_h^2}{2v}h^2-\frac{m_h^2}{2v^2}h^3 .
$$

The linear term is the restoring force of the Higgs mode with range $1/m_h$; the quadratic and cubic terms are the self-interaction of the mode. At the vacuum $h=0$ the force vanishes; for a displacement along the flat direction of the symmetric phase the only force is the gauge one.

The scalar modulus contributes a gradient term from the kinetic energy as well. In the polar decomposition $H=\rho_0\,e^{i\xi_{a}\tau_a/2}(0,1)^T/\sqrt2$, the modulus and the three Goldstone phases separate; the Goldstones are pure gauge and their gradients are absorbed by the longitudinal components of $W_{\pm}$ and $Z$. The physical scalar force is the gradient of the modulus potential above.

## What Is Absent

There is no spin–field force and no Stern–Gerlach term, because the model has no spin-half field and no spin density. There is no colour force, because the model has no colour connection and no colour index. There is no flavour-changing force, because there is no mixing matrix in the bosonic category. The only force terms are the gauge Lorentz force of the four connections and the scalar gradient of the Mexican-hat potential.

## The Scalar Current and the Guidance Equation

The bosonic electroweak model has one complex scalar doublet $H$. Its conserved current is

$$
j_{\imath}=i\left[H^\dagger D_{\imath} H-(D_{\imath} H)^\dagger H\right],
$$

with $D_{\imath} H=\partial_{\imath} H+ig\tau_aW_{a,\imath} H+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath} H$ and $Y_{\mathrm{hch}}=\tfrac12$. The current is real and gauge invariant; it is the Noether current of the global phase transformation $H\to e^{i\alpha}H$, which is part of the gauge group and is conserved on shell by the scalar equation. The temporal component is the density $\rho=j_{0}$, and the trajectory four-velocity is defined by

$$
u_{\imath}=\frac{j_{\imath}}{\rho},
\qquad
u_{\imath} u_{\imath}=1.
$$

The normalization $u_{\imath} u_{\imath}=1$ requires $j_{\imath} j_{\imath}=\rho^2$, which holds for a positive lumi-like density in the guidance-equation construction; in the scalar model the current is timelike for a positive-frequency solution and vanishes in the vacuum. The trajectory is the integral curve of $u_{\imath}$; it is not a particle worldline in the sense of a quantized spin-half field, but the guidance-equation kinematic variable associated with the scalar density.

Differentiating $u_{\imath}$ along the worldline and using the scalar equation

$$
D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0
$$

produces an acceleration with two contributions: the gauge Lorentz force from the connections and the gradient of the effective scalar potential. This is the derivation pattern of the parent guidance-equation article, with the Dirac current replaced by the scalar current and with no spin transport equation because there is no spin density. The scalar is a bosonic collective degree of freedom; its current has no spinor indices and no colour indices.

In the symmetric phase, before the doublet acquires a vacuum expectation value, the scalar field has four real components and the current is the current of a four-component real scalar multiplet. The gauge force acts in the fundamental representation of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$; the potential force is the gradient of $-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$. In the broken phase, after shifting $H$ to $(0,(v+h)/\sqrt2)^T$, the scalar current includes the Higgs current and the Goldstone currents; the Goldstone directions are pure gauge and their gradients are absorbed by the longitudinal components of $W_{\pm}$ and $Z$.

## The Gauge Force in the Symmetric and Broken Bases

In the symmetric basis the gauge force on the scalar trajectory is

$$
f_{\mathrm{gauge},\imath}
=g\,F_{a,\imath\jmath}J_{a,\jmath}
+g_{\mathrm Y}\,B_{\imath\jmath}J_Y{}_{\jmath},
$$

where $J_{a,\jmath}$ and $J_Y{}_{\jmath}$ are the representation currents of the doublet. In the broken mass basis, where the photon and $Z$ are defined by

$$
A_{\imath}=\sin\theta_W W_{3,\imath}+\cos\theta_W B_{\imath},
\qquad
Z_{\imath}=\cos\theta_W W_{3,\imath}-\sin\theta_W B_{\imath},
$$

the neutral force separates into an electromagnetic part with charge $q$ and coupling $e$, and a neutral-current part with coupling $g\cos\theta_W$ (or $g_Z=g/\cos\theta_W$ depending on the conventional normalization of the $Z$ current). The charged force involves $W_{\pm}$ and changes the charge of the scalar trajectory because the scalar doublet contains both charged and neutral components.

The long-range piece is the photon force. Since $M_A=0$, the electromagnetic interaction has an infinite-range $1/r$ potential between separated charged scalar configurations. The $Z$ and $W$ forces are short range, with Yukawa suppression $e^{-M_Z r}/r$ and $e^{-M_W r}/r$; at distances larger than $1/M_W$ they are negligible. The scalar current couples to the $W$ and $Z$ with strengths fixed by the gauge couplings and the representation; there is no independent magnetic moment or anomalous coupling because the scalar has spin zero and no spin density. There is no Stern–Gerlach term, no spin–field coupling, no Wong precession term and no colour Lorentz force. The Wong precession term in the parent appears for a colored particle carrying a matrix-valued charge that precesses in the gauge field; here there is no colour representation and no matrix-valued charge beyond the fixed representation of the doublet.

The electric charge of the scalar doublet components is $Q=T_3+Y$: $H_{+}$ has charge $+1$, $H_{0}$ has charge $0$, and their conjugates have the opposite charges. A trajectory built from the upper component couples to the photon with unit charge; a trajectory built from the lower component is neutral in the broken vacuum. The scalar current in the broken phase is a combination of these components; its electromagnetic coupling is determined by the component composition. The $W_{\pm}$ coupling connects the two components and is therefore charge-changing, as in the parent electroweak theory.

## The Scalar Gradient and the Effective Potential

The scalar force from the potential is minus the gradient of the effective potential with respect to the scalar field. In the broken phase with $H=(0,(v+h)/\sqrt2)^T$,

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4,
$$

so

$$
-\frac{\partial V}{\partial h}
=-m_h^2h-\frac{3m_h^2}{2v}h^2-\frac{m_h^2}{2v^2}h^3.
$$

The linear term is the restoring force of the radial Higgs mode with mass $m_h$; the quadratic and cubic terms are the nonlinear self-interactions. The force vanishes at $h=0$, the vacuum. For a homogeneous scalar condensate the gradient vanishes and the trajectory is force-free in the scalar sector except for the time-dependent damping in a cosmological background; for an inhomogeneous configuration the gradient pushes the field toward the vacuum.

In the symmetric phase the potential is $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$. The gradient is

$$
-\partial_{\imath} V=-2\left(-\mu^2+2\lambda H^\dagger H\right)H^\dagger\cdots
$$

in the appropriate real-component notation; the origin is unstable for $\mu^2>0$ and the force pushes the field outward toward the vacuum manifold $H^\dagger H=v^2/2$. On the vacuum manifold the potential gradient vanishes; the only force is the gauge force. The Goldstone directions along the vacuum manifold are flat in the potential; in the gauge theory they are eaten by the massive vectors, and their would-be gradient forces become the longitudinal vector interactions.

There is also a gradient term from the scalar kinetic energy in the polar decomposition. Write

$$
H=\frac{\rho}{\sqrt2}U(\xi)\begin{pmatrix}0\\1\end{pmatrix},
$$

where $U(\xi)=\exp(i\xi_{a}\tau_a)$ is a gauge rotation and $\rho$ is the modulus. The kinetic term becomes

$$
(D_{\imath} H)^\dagger D_{\imath} H
=\frac12(\partial_{\imath}\rho)^2
+\frac{\rho^2}{8}\operatorname{tr}\left[(D_{\imath} U)U^{-1}\right]^2.
$$

The angular part is the Goldstone kinetic term; in unitary gauge $U=1$ and it vanishes, while the gauge fields acquire masses proportional to $\rho^2$. The physical scalar force is the gradient of the modulus potential; the angular gradients are gauge artefacts absorbed into the longitudinal vector modes. This is the bosonic analogue of the phase-force separation in the parent, without any spin or colour contribution.

## Comparison with the Parent and with the Pure Higgs Case

In the parent electroweak model the trajectory current is the sum of the scalar current and the spin-half currents; the spin-half part carries spin density, a magnetic moment and a Dirac equation. In this category the spin-half currents are deleted, so the only current is the scalar current and the only force is the gauge Lorentz force plus the scalar gradient. The absence of the spin term is not an approximation; there is no spin-half field to supply it. The absence of the colour force is similarly structural: there is no colour connection and no colour index.

In the pure Higgs sector (no gauge fields) the gauge force is absent and only the scalar gradient remains. In the charged Proca case the scalar doublet and Higgs are absent, so the scalar current and scalar gradient are absent and the force on a charge is the Maxwell-Proca Lorentz force. The bosonic electroweak model combines both: the four connections supply the gauge force and the doublet supplies the scalar current and the scalar gradient. This is why the force law has exactly two terms, one gauge and one scalar, with no third term from spin or colour.

## Checks on the Force Law

First, the guidance current is $j_{\imath}=i[H^\dagger D_{\imath} H-(D_{\imath} H)^\dagger H]$ and $u_{\imath}=j_{\imath}/\rho$. Second, the gauge force in the broken basis has a long-range photon term for charge, a short-range $Z$ term and a short-range charge-changing $W_{\pm}$ term, all with couplings fixed by $g,g_{\mathrm Y},\theta_W$. Third, the scalar force is the gradient of the broken potential with linear restoring term $m_h^2h$ and nonlinear terms fixed by $m_h,v$. Fourth, there is no spin force, no Stern–Gerlach term, no Wong precession, no colour force and no flavour-changing force. Fifth, at $h=0$ the scalar force vanishes and the vacuum is force-free in the scalar sector. Sixth, on the vacuum manifold the potential gradient vanishes and only the gauge force remains; the angular Goldstone gradients are gauge artefacts. These checks confirm that the trajectory force has exactly the two bosonic contributions and no hidden spin-half or colour term.

## Standing

The parent trajectory article is [The Force on a Trajectory in the Electroweak Model: The Charged and Neutral Currents](the-force-on-a-trajectory-in-the-electroweak-model-the-charged-and-neutral-currents.html). The scalar current is derived in [The Field Equations of the Bosonic Electroweak Model](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html). The potential is [The Two Vector Masses and the Higgs Potential](the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition.html).

## Checks

1. Guidance equation $u_{\imath}=j_{\imath}/\rho$ from the scalar current $j_{\imath}=i[H^\dagger D_{\imath} H-(D_{\imath} H)^\dagger H]$.
2. Gauge force: photon term for charge, $Z$ term for neutral current, $W_{\pm}$ term for charge changing; short-range suppression $1/M_{W,Z}^2$.
3. Scalar force: gradient of $V(h)$ with linear restoring term $m_h^2h$.
4. No spin force, no Wong precession, no colour force, no flavour-changing force.
5. At $h=0$ the scalar force vanishes and the vacuum is force-free in the scalar sector.

## Summary

A bosonic trajectory follows the scalar doublet current and feels the electroweak Lorentz force plus the gradient of the scalar potential. The photon force is long range for charged trajectories; the $Z$ and $W$ forces are short range and suppressed by the vector masses.

The scalar gradient is the restoring force of the Higgs mode with range $1/m_h$, and it vanishes at the vacuum. There is no spin force, no Wong precession, no colour force and no flavour-changing force in the bosonic electroweak model.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $j_{\imath}$ | Scalar doublet current |
| $\rho=j_{0}$ | Density |
| $u_{\imath}$ | Trajectory four-velocity |
| $F_{\imath\jmath},F_{Z,\imath\jmath}$ | Broken-basis curvatures |
| $V(h)$ | Broken scalar potential |

## Further Reading

- [The Force on a Trajectory in the Electroweak Model](the-force-on-a-trajectory-in-the-electroweak-model-the-charged-and-neutral-currents.html). The parent trajectory article.
- [The Field Equations of the Bosonic Electroweak Model](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html). The current and its conservation.
- [The Two Vector Masses and the Higgs Potential](the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition.html). The scalar potential.
