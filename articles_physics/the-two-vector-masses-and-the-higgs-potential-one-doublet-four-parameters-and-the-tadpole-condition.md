# __The Two Vector Masses and the Higgs Potential: One Doublet, Four Parameters and the Tadpole Condition__

---->

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$; the symbols $g$, $g_{\mathrm Y}$ and $e$ in the mass-ratio displays below are the rationalized amplitude couplings $\hat g=2\sqrt2\pi g_{\mathrm c}$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y,c}$, $\hat e=2\sqrt2\pi e_{\mathrm c}$, so $M_W=\tfrac12\hat g v$ and $M_Z=\tfrac12\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v$. At $M_Z$: $e_{\mathrm c}=\sqrt{\alpha_u}=0.03527$, $g_{\mathrm c}=0.07335$, $g_{\mathrm Y,c}=0.04022$; equivalently $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.

 <a href="../articles_physics_simplified/the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** One complex scalar doublet breaks $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ to $\mathrm{U}(1)_{\mathrm{em}}$ and gives masses to three vector fields while leaving the photon massless. The bosonic electroweak model has four parameters, and the tadpole condition removes the would-be linear term in the physical Higgs field.

**The answer.**

$$
\boxed{\;
V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2,\quad
v^2=\frac{\mu^2}{\lambda},\quad
m_h^2=2\lambda v^2,\quad
\lambda=\frac{m_h^2}{2v^2};\qquad
M_W=\frac{\hat g\,v}{2},\quad
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2},\quad
M_A=0\;}
$$

The four parameters are $(g,g_{\mathrm Y},v,m_h)$, or equivalently $(e,\theta_W,v,m_h)$. The vector masses are not independent parameters.

## The Potential and Its Minimum

With $H^\dagger H=\rho^2$, the potential is

$$
V(\rho)=-\mu^2\rho^2+\lambda\rho^4 .
$$

For $\mu^2>0$ and $\lambda>0$ the minimum is at $\rho^2=v^2/2$ (when the doublet is normalized so that the vacuum is $H_0=(0,v/\sqrt2)^T$), where

$$
\left.\frac{\partial V}{\partial\rho}\right|_{v/\sqrt2}=0
\quad\Longrightarrow\quad
v^2=\frac{\mu^2}{\lambda}.
$$

The value at the minimum is $V_0=-\mu^4/(4\lambda)=-\lambda v^4/4$, the cosmological term of the sector. Its sign is not a prediction of the model; the vacuum energy is a separate gravitational input in the parent.

## The Tadpole Condition

Expand around the vacuum in the unitary chart,

$$
H=\begin{pmatrix}0\\ \dfrac{v+h}{\sqrt2}\end{pmatrix}.
$$

Then

$$
H^\dagger H=\frac{(v+h)^2}{2},
\qquad
V(h)=-\frac{\mu^2(v+h)^2}{2}+\frac{\lambda(v+h)^4}{4}.
$$

The linear term is

$$
\left.\frac{\partial V}{\partial h}\right|_{h=0}
=-\mu^2v+\lambda v^3=v(-\mu^2+\lambda v^2)=0
\quad\Longleftrightarrow\quad v^2=\frac{\mu^2}{\lambda}.
$$

That is the tadpole condition: the same equation that locates the minimum removes the term linear in $h$. The quadratic term is

$$
\frac12\left.\frac{\partial^2V}{\partial h^2}\right|_{h=0}h^2
=\frac12(2\lambda v^2)h^2=\frac12m_h^2h^2,
\qquad
m_h^2=2\lambda v^2 .
$$

The cubic and quartic terms are fixed by the same two parameters:

$$
V(h)\supset \frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4
$$

with the sign convention of the broken Lagrangian.

## The Vector Mass Matrix

The scalar kinetic term evaluated on the vacuum gives

$$
(D_{\imath} H_0)^\dagger(D_{\imath} H_0)
=\frac{v^2}{8}\left[g^2\bigl((W_{1,\imath})^2+(W_{2,\imath})^2\bigr)+(gW_{3,\imath}-g_{\mathrm Y}B_{\imath})^2\right].
$$

In the charged basis $W_{\pm}=(W_{1}\mp iW_{2})/\sqrt2$ this gives

$$
M_W^2W_{+,\imath} W_{-,\imath},\qquad M_W=\frac{\hat g\,v}{2}.
$$

In the neutral basis the $(W_{3},B)$ mass matrix is

$$
\frac{v^2}{4}
\begin{pmatrix} g^2 & -gg_{\mathrm Y}\\ -gg_{\mathrm Y} & g_{\mathrm Y}^2\end{pmatrix},
$$

with eigenvalues $0$ and $(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$. The massless eigenvector is the photon $A_{\imath}$; the massive one is $Z_{\imath}$ with

$$
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2},
\qquad
\frac{M_Z}{M_W}=\frac{1}{\cos\theta_W},
\qquad
\rho\equiv\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1 .
$$

The angle is fixed by the couplings:

$$
\cos\theta_W=\frac{g}{\sqrt{g^2+g_{\mathrm Y}^2}},
\qquad
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}},
\qquad
e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W .
$$

## The Four Parameters

| Parameter set | Members | Derivation |
|---|---|---|
| Symmetric | $g$, $g_{\mathrm Y}$, $v$, $m_h$ | $g$, $g_{\mathrm Y}$ from curvature and covariant derivative; $v$ from the minimum; $m_h$ from the radial curvature |
| Broken | $e$, $\theta_W$, $v$, $m_h$ | $e=g\sin\theta_W$, $\tan\theta_W=g_{\mathrm Y}/g$ |
| Derived | $M_W$, $M_Z$, $\lambda$, all Higgs couplings | $M_W=\hat g\,v/2$, $M_Z=M_W/\cos\theta_W$, $\lambda=m_h^2/(2v^2)$ |

The number is four, not five: the vector masses do not add parameters because they are fixed by $g$, $g_{\mathrm Y}$ and $v$. The photon mass is zero because one eigenvalue of the neutral mass matrix is identically zero.

## Numerical Values

In the corpus's original Planck units, with the Standard Model's precision inputs carried to the bosonic sector:

| Quantity | Value |
|---|---:|
| $v$ | $8.0456\times10^{-18}$ |
| $m_h$ | $4.088\times10^{-18}$ |
| $g$ | $0.073346$ (amplitude $\hat g=0.65174$) |
| $g_{\mathrm Y}$ | $0.040224$ (amplitude $\hat g_{\mathrm Y}=0.35742$) |
| $e$ | $0.035269$ (amplitude $\hat e=0.31339$) |
| $\sin^2\theta_W$ | $0.23121$ |
| $\theta_W$ | $28.7408^\circ$ |
| $M_W$ (tree) | $2.62182\times10^{-18}$ |
| $M_Z$ (tree) | $2.99020\times10^{-18}$ |
| $\lambda(v)$ | $0.129085$ |
| $\rho$ | $1$ |

The numerical values are quoted as the Standard Model's bosonic inputs; no fermion loop or fermion mass enters them in this category. The mass ratio $M_W/M_Z=\cos\theta_W$ is the tree-level custodial relation of the single-doublet model.

## The Potential, the Minimum and the Scalar Mass

The bosonic electroweak potential is

$$
V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2,
\qquad \mu^2>0,\quad \lambda>0 .
$$

Let $\rho^2=H^\dagger H$. Then $V(\rho)=-\mu^2\rho^2+\lambda\rho^4$. The stationary points satisfy

$$
\frac{\partial V}{\partial \rho}=2\rho(-\mu^2+\lambda\rho^2)=0,
$$

so $\rho=0$ is a local maximum for $\mu^2>0$ and the minimum is at $\rho^2=\mu^2/\lambda$. The value of the potential at the minimum is

$$
V_{\min}=-\frac{\mu^4}{\lambda}+\frac{\mu^4}{\lambda}\cdot\frac14
=-\frac{\mu^4}{4\lambda}
=-\frac{\lambda v^4}{4},
$$

where $v^2=\mu^2/\lambda$. The constant vacuum energy is not a prediction of the electroweak model alone; in the parent it is a gravitational input. The combination $H^\dagger H=v^2/2$ is the standard normalisation when the vacuum is written as $H_0=(0,v/\sqrt2)^T$.

Expanding around the vacuum in the unitary chart,

$$
H=\frac{1}{\sqrt2}\begin{pmatrix}0\\ v+h\end{pmatrix},
\qquad
H^\dagger H=\frac{(v+h)^2}{2},
$$

gives

$$
V(h)=-\frac{\mu^2(v+h)^2}{2}+\frac{\lambda(v+h)^4}{4}.
$$

The linear term is

$$
\left.\frac{\partial V}{\partial h}\right|_{h=0}
=-\mu^2v+\lambda v^3
=v(-\mu^2+\lambda v^2)=0,
$$

which is the tadpole condition: the same equation that locates the minimum removes the term linear in $h$. The quadratic term is

$$
\frac12\left.\frac{\partial^2V}{\partial h^2}\right|_{h=0}h^2
=\frac12(2\lambda v^2)h^2=\frac12m_h^2h^2,
\qquad m_h^2=2\lambda v^2 .
$$

The cubic and quartic terms are

$$
V(h)\supset \frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4 .
$$

Thus the two potential parameters $(\mu^2,\lambda)$ are equivalent to $(v,m_h)$ for $\lambda>0$; the map is

$$
v^2=\frac{\mu^2}{\lambda},\qquad
m_h^2=2\lambda v^2,\qquad
\lambda=\frac{m_h^2}{2v^2},\qquad
\mu^2=\frac{m_h^2}{2}.
$$

There is no additional scalar cubic or quartic parameter. The cubic and quartic couplings are fixed by $m_h$ and $v$, and the constant term is fixed by the minimum condition. The radial mass $m_h$ is the only physical scalar mass in the model.

## The Vector Mass Matrix and Its Eigenvalues

The scalar kinetic term evaluated on the vacuum is

$$
(D_{\imath} H_0)^\dagger(D_{\imath} H_0)
=\frac{v^2}{8}\left[g^2\bigl((W_{1,\imath})^2+(W_{2,\imath})^2\bigr)+(gW_{3,\imath}-g_{\mathrm Y}B_{\imath})^2\right].
$$

In the charged basis $W_{\pm,\imath}=(W_{1,\imath}\mp iW_{2,\imath})/\sqrt2$,

$$
\frac{\hat g^2v^2}{8}\bigl((W_{1,\imath})^2+(W_{2,\imath})^2\bigr)
=\frac{\hat g^2v^2}{4}W_{+,\imath} W_{-,\imath}
=M_W^2W_{+,\imath} W_{-,\imath},
\qquad M_W=\frac{\hat g\,v}{2}.
$$

In the neutral basis $(W_{3},B)$ the mass matrix is

$$
\mathcal M_{\mathrm N}^2
=\frac{v^2}{4}
\begin{pmatrix}
g^2 & -g g_{\mathrm Y}\\
-g g_{\mathrm Y} & g_{\mathrm Y}^2
\end{pmatrix},
$$

whose trace is $(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$ and whose determinant is zero. Its eigenvalues are $0$ and $(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$. The massless eigenvector is the photon:

$$
A_{\imath}=\sin\theta_W W_{3,\imath}+\cos\theta_W B_{\imath},
\qquad
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}},
$$

and the massive eigenvector is

$$
Z_{\imath}=\cos\theta_W W_{3,\imath}-\sin\theta_W B_{\imath},
\qquad
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2}.
$$

The angle satisfies $\tan\theta_W=g_{\mathrm Y}/g$, and the electric coupling is

$$
e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W.
$$

The mass ratio is

$$
\frac{M_Z}{M_W}=\frac{1}{\cos\theta_W},
\qquad
\rho\equiv\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1 .
$$

The photon masslessness is exact because the determinant of the neutral mass matrix vanishes identically; the zero eigenvalue is protected by the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ generated by $Q=T_3+Y$.

## The Four-Parameter Ledger and Its Transformations

The parameters can be given in two equivalent sets:

| Set | Members | How they enter |
|---|---|---|
| Symmetric | $g$, $g_{\mathrm Y}$, $v$, $m_h$ | $g,g_{\mathrm Y}$ in the curvature and covariant derivative; $v$ in the vacuum and vector masses; $m_h$ in the scalar potential |
| Broken | $e$, $\theta_W$, $v$, $m_h$ | $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$, $\tan\theta_W=g_{\mathrm Y}/g$ |

A third representation uses $(g,g_{\mathrm Y},\mu^2,\lambda)$ with $\mu^2=\lambda v^2$ and $m_h^2=2\lambda v^2$. All three sets have four members; the transformations between them are algebraic and invertible for $\lambda>0$. The vector masses $M_W,M_Z$ are not independent: they are fixed by $g,g_{\mathrm Y},v$. The scalar self-couplings are not independent: they are fixed by $m_h$ and $v$. The gauge self-interactions are fixed by $g$ and $g_{\mathrm Y}$. There is no fermion mass, no Yukawa coupling, no CKM or PMNS matrix and no theta angle; those would add parameters to the parent but have no carriers in this category.

The same counting applies in the broken basis. The three parameters $e,\theta_W,v$ determine $M_W$ and $M_Z$ through

$$
M_W=\frac{e v}{2\sin\theta_W},
\qquad
M_Z=\frac{e v}{2\sin\theta_W\cos\theta_W},
$$

and the fourth parameter $m_h$ determines the quartic through

$$
\lambda=\frac{m_h^2}{2v^2}.
$$

A measurement of $M_W$, $M_Z$ and $e$ determines $v$ and $\sin^2\theta_W$; a measurement of $m_h$ then determines $\lambda$. The model has one more prediction than measurements needed to fix these four parameters: all Higgs–vector couplings and all gauge self-interactions are determined once the four are known. In particular the $hWW$ and $hZZ$ couplings are proportional to $M_W^2$ and $M_Z^2$, and the $hhWW$ and $hhZZ$ couplings are proportional to $M_W^2$ and $M_Z^2$ divided by $v^2$.

## Numerical Values and Checks

Using the Standard Model's bosonic inputs in the corpus's original Planck units:

| Quantity | Value |
|---|---:|
| $v$ | $8.0456\times10^{-18}$ |
| $m_h$ | $4.088\times10^{-18}$ |
| $g$ | $0.073346$ (amplitude $\hat g=0.65174$) |
| $g_{\mathrm Y}$ | $0.040224$ (amplitude $\hat g_{\mathrm Y}=0.35742$) |
| $e$ | $0.035269$ (amplitude $\hat e=0.31339$) |
| $\sin^2\theta_W$ | $0.23121$ |
| $\theta_W$ | $28.7408^\circ$ |
| $M_W$ | $2.62182\times10^{-18}$ |
| $M_Z$ | $2.99020\times10^{-18}$ |
| $\lambda$ | $0.129$ |

These numbers illustrate the relations; they are not additional parameters. The vector mass ratio $M_Z/M_W=1/\cos\theta_W$ and the custodial parameter $\rho=1$ hold at tree level for the single-doublet potential. The tadpole condition removes the linear term and fixes $v^2=\mu^2/\lambda$; the scalar mass fixes $m_h^2=2\lambda v^2$; the gauge couplings fix $e$ and $\theta_W$. No spin-half loop or fermion mass enters these tree-level relations. At one loop the relations receive computable gauge and scalar corrections, but there is still no fermion or colour loop in this category. The broken-phase potential is bounded below for $\lambda>0$, and the vacuum is stable against the scalar radial direction for $m_h^2>0$. These are the consistency conditions that make the four-parameter electroweak vacuum well defined.

## Additional Structural Notes

## Tadpole, Vacuum and Tree-Level Relations

The tadpole condition is the statement that the coefficient of the linear term in the shifted Higgs field vanishes at the vacuum. With $H=(0,(v+h)/\sqrt2)^T$ and $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$, the linear term in $h$ is $-\mu^2v+\lambda v^3=v(\lambda v^2-\mu^2)$; setting it to zero gives $\mu^2=\lambda v^2$ and fixes the vacuum expectation value in terms of the two potential parameters. The quadratic term is $\frac12(3\lambda v^2-\mu^2)h^2=\frac12(2\lambda v^2)h^2=\frac12m_h^2h^2$, so $m_h^2=2\lambda v^2$ and the independent parameters can be taken as $v$ and $m_h$ instead of $\mu$ and $\lambda$; the quartic is $\lambda=m_h^2/(2v^2)$. The mass matrix of the gauge bosons in the neutral and charged sectors is obtained from $(D_{\imath} H)^\dagger D_{\imath} H$ evaluated at the vacuum: the charged $W_{\pm}$ have mass $M_W=\hat g\,v/2$, the neutral $Z$ has mass $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and the photon is massless. The tree-level relation $M_W=M_Z\cos\theta_W$ with $\cos\theta_W=g/\sqrt{g^2+g_{\mathrm Y}^2}$ follows from the same matrix; the four parameters $g,g_{\mathrm Y},v,m_h$ determine all tree-level masses and couplings. The tadpole condition is maintained by the shift, so no linear term remains in the physical Higgs potential and the stability of the vacuum follows from $m_h^2>0$ and $\lambda>0$.

## Standing

The parent derivation is [Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The charge assignment is [The Symmetry Group SU(2)\_L × U(1)\_Y of the Bosonic Electroweak Model](the-symmetry-group-su-2-l-x-u-1-y-of-the-bosonic-electroweak-model-gauge-fields-and-one-scalar-doublet.html).

## Checks

1. $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ has its minimum at $v^2=\mu^2/\lambda$.
2. The tadpole condition is $v(-\mu^2+\lambda v^2)=0$.
3. $m_h^2=2\lambda v^2$ and $\lambda=m_h^2/(2v^2)$.
4. $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $M_A=0$.
5. $M_Z/M_W=1/\cos\theta_W$ and $\rho=1$.
6. Four parameters: $(g,g_{\mathrm Y},v,m_h)$ or $(e,\theta_W,v,m_h)$.
7. No spin-half loop or fermion mass enters the bosonic potential.

## Summary

The potential $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ has its minimum at $v^2=\mu^2/\lambda$; the tadpole condition removes the linear term in $h$ and gives $m_h^2=2\lambda v^2$. The same vacuum gives $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ with a massless photon and $\rho=1$.

The bosonic electroweak model has four parameters, $(g,g_{\mathrm Y},v,m_h)$ or $(e,\theta_W,v,m_h)$. The vector masses and all Higgs couplings follow from them.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mu^2$, $\lambda$ | Potential parameters |
| $v$ | Vacuum value |
| $m_h$ | Physical scalar mass |
| $M_W$, $M_Z$ | Vector masses |
| $\theta_W$ | Weinberg angle |
| $\rho=M_W^2/(M_Z^2\cos^2\theta_W)$ | Custodial mass ratio |

## Further Reading

- [Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The parent derivation.
- [Bosonic Electroweak Symmetry Breaking](bosonic-electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The category's re-derivation.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The broken density.
