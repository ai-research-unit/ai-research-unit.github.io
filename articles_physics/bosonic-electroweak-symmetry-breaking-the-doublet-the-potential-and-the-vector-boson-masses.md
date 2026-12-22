# __Bosonic Electroweak Symmetry Breaking: The Doublet, the Potential and the Vector-Boson Masses__

---->

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$; the symbols $g$, $g_{\mathrm Y}$ and $e$ in the mass-ratio displays below are the rationalized amplitude couplings $\hat g=2\sqrt2\pi g_{\mathrm c}$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y,c}$, $\hat e=2\sqrt2\pi e_{\mathrm c}$, so $M_W=\tfrac12\hat g v$ and $M_Z=\tfrac12\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v$. At $M_Z$: $e_{\mathrm c}=\sqrt{\alpha_u}=0.03527$, $g_{\mathrm c}=0.07335$, $g_{\mathrm Y,c}=0.04022$; equivalently $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.

 <a href="../articles_physics_simplified/bosonic-electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** In the bosonic electroweak model symmetry breaking is the statement that one complex doublet acquires a neutral vacuum expectation value, three vector fields become massive and one remains massless. No spin-half mass or Yukawa coupling is generated because there is no spin-half content.

**The answer.**

$$
\boxed{\;
H_0=\begin{pmatrix}0\\ v/\sqrt2\end{pmatrix},\qquad
M_W=\frac{\hat g\,v}{2},\quad
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2},\quad
M_A=0,\quad
\rho=1\;}
$$

The four parameters are $(g,g_{\mathrm Y},v,m_h)$; the masses of $W$ and $Z$ are derived. The Goldstones $\xi_\pm,\xi_0$ are eaten by $W_{\pm}$ and $Z$.

## The Potential and the Vacuum

The potential is $V=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $\mu^2,\lambda>0$. Writing $H^\dagger H=\rho^2$, the minimum is at $\rho^2=\mu^2/(2\lambda)$. In the unitary chart,

$$
H=\begin{pmatrix}0\\ \frac{v+h}{\sqrt2}\end{pmatrix},
\qquad v^2=\frac{\mu^2}{\lambda}.
$$

The four real components of $H$ split into the three Goldstones and the radial Higgs $h$; in the unitary gauge the Goldstones vanish. The tadpole condition $\partial V/\partial h|_{h=0}=0$ is the same equation $v^2=\mu^2/\lambda$, and the quadratic term gives $m_h^2=2\lambda v^2$.

## The Mass Matrix

The scalar kinetic term at the vacuum is

$$
(D_{\imath} H_0)^\dagger(D_{\imath} H_0)
=\frac{v^2}{8}\left[g^2\left((W_{1,\imath})^2+(W_{2,\imath})^2\right)+(gW_{3,\imath}-g_{\mathrm Y}B_{\imath})^2\right].
$$

In the charged basis $W_{\pm}=(W_{1}\mp iW_{2})/\sqrt2$:

$$
M_W^2=\frac{\hat g^2v^2}{4}.
$$

In the neutral basis the mass-squared matrix is

$$
\mathcal M_{\mathrm N}^2=\frac{v^2}{4}
\begin{pmatrix}g^2&-gg_{\mathrm Y}\\-gg_{\mathrm Y}&g_{\mathrm Y}^2\end{pmatrix},
$$

with eigenvalues $0$ and $(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$. The massless eigenstate is

$$
A_{\imath}=\sin\theta_W\,W_{3,\imath}+\cos\theta_W\,B_{\imath},
\qquad
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}},
$$

and the massive eigenstate is

$$
Z_{\imath}=\cos\theta_W\,W_{3,\imath}-\sin\theta_W\,B_{\imath},
\qquad
M_Z=\frac{\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v}{2}=\frac{M_W}{\cos\theta_W}.
$$

The photon is exactly massless because the vacuum is annihilated by $Q=T_3+Y$; the determinant of the neutral matrix vanishes identically.

## The Degree-of-Freedom Count

| Phase | Vectors | Scalars | Total |
|---|---:|---:|---:|
| Symmetric | $4\times2=8$ | $4$ | $12$ |
| Broken | $3\times3+1\times2=11$ | $1$ | $12$ |

The three Goldstones are the longitudinal modes of $W_{\pm}$ and $Z$. The physical spectrum is $A$ (two polarisations), $W_{\pm}$ (three each), $Z$ (three) and $h$ (one).

## What the Breaking Does Not Generate

Because the model has no spin-half fields, there is no Yukawa coupling and no fermion mass $m_f=y_fv/\sqrt2$. The scale $v$ is not fixed by any spin-half mass; it is one of the four bosonic parameters. There is no mixing angle from a mass matrix of spin-half species. The only mixing matrix here is the $2\times2$ neutral rotation by $\theta_W$.

With one doublet and real parameters the broken bosonic Lagrangian is CP conserving. There is no second doublet, no pseudoscalar, and no CP-odd mixing.

## Custodial Relation and Tree-Level Checks

At tree level the single-doublet model has the custodial relation

$$
\rho\equiv\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1.
$$

The relation follows from the fact that the scalar kinetic term's neutral and charged mass terms come from the same $H^\dagger H$ normalization. It is a prediction of the single-doublet structure; the value is unaffected by any spin-half loop because those loops are absent in this category.

Numerically, using the Standard Model's bosonic inputs in the corpus's units:

| Quantity | Value |
|---|---:|
| $v$ | $8.0456\times10^{-18}$ |
| $m_h$ | $4.088\times10^{-18}$ |
| $g$ | $0.073346$ (amplitude $\hat g=0.65174$) |
| $g_{\mathrm Y}$ | $0.040224$ (amplitude $\hat g_{\mathrm Y}=0.35742$) |
| $M_W$ | $2.62182\times10^{-18}$ |
| $M_Z$ | $2.99020\times10^{-18}$ |
| $\sin^2\theta_W$ | $0.23121$ |
| $\lambda(v)$ | $0.129085$ |

## The Scalar Potential and the Geometry of the Vacuum

The potential is $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ with $\mu^2>0$ and $\lambda>0$. The vacuum manifold is the set of constant fields with

$$
H^\dagger H=\frac{\mu^2}{2\lambda}=\frac{v^2}{2},
$$

where $v^2=\mu^2/\lambda$. This is a three-sphere $S^3$ in the four-dimensional real field space of the doublet. Any point on the sphere is related to any other by a gauge transformation of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ up to the unbroken subgroup: the gauge orbit of the standard vacuum $H_0=(0,v/\sqrt2)^T$ is the entire sphere modulo the stabiliser generated by $Q=T_3+Y$. Since the doublet has four real components and the gauge group has four generators, three generators are broken and one linear combination $Q$ leaves $H_0$ invariant:

$$
QH_0=(T_3+Y)H_0=(-\tfrac12+\tfrac12)\frac{v}{\sqrt2}\begin{pmatrix}0\\1\end{pmatrix}=0.
$$

The unbroken group is $\mathrm{U}(1)_{\mathrm{em}}$, generated by $Q$. The broken generators form the coset $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y/\mathrm{U}(1)_{\mathrm{em}}$, which has three generators and hence three Goldstone bosons. In the unitary gauge these are set to zero; in a general gauge they appear as the fields $\xi_\pm,\xi_0$ and are absorbed into the longitudinal polarisations of $W_{\pm}$ and $Z$.

The potential is bounded below because $\lambda>0$; the minimum is a circle's worth of points in the doublet space, all gauge equivalent. The choice $H_0=(0,v/\sqrt2)^T$ fixes the gauge but does not break the unbroken $\mathrm{U}(1)_{\mathrm{em}}$. The cosmological constant term at the minimum is $V_0=-\lambda v^4/4$; it is a constant energy density and does not affect the masses or interactions in flat space. The radial fluctuation $h$ has mass-squared the curvature of the potential in the radial direction,

$$
m_h^2=\left.\frac{\partial^2V}{\partial h^2}\right|_{h=0}=2\lambda v^2,
$$

while the three angular fluctuations are massless in the symmetric potential and become the longitudinal vector modes in the gauge theory.

## The Mass Matrix and the Rotation

The scalar kinetic term on the vacuum is

$$
(D_{\imath} H_0)^\dagger(D_{\imath} H_0)
=\frac{v^2}{8}\left[g^2\bigl((W_{1,\imath})^2+(W_{2,\imath})^2\bigr)+(gW_{3,\imath}-g_{\mathrm Y}B_{\imath})^2\right].
$$

The charged part gives

$$
M_W^2W_{+,\imath} W_{-,\imath},\qquad M_W=\frac{\hat g\,v}{2},
$$

with $W_{\pm}=(W_{1}\mp iW_{2})/\sqrt2$. The neutral mass matrix in the $(W_{3},B)$ basis is

$$
\mathcal M_{\mathrm N}^2=\frac{v^2}{4}
\begin{pmatrix}
g^2 & -gg_{\mathrm Y}\\
-gg_{\mathrm Y} & g_{\mathrm Y}^2
\end{pmatrix}.
$$

Its eigenvalues are $0$ and $(\hat g^2+\hat g_{\mathrm Y}^2)v^2/4$; its eigenvectors are

$$
A_{\imath}=\sin\theta_W W_{3,\imath}+\cos\theta_W B_{\imath},
\qquad
Z_{\imath}=\cos\theta_W W_{3,\imath}-\sin\theta_W B_{\imath},
$$

with

$$
\sin\theta_W=\frac{g_{\mathrm Y}}{\sqrt{g^2+g_{\mathrm Y}^2}},
\qquad
\cos\theta_W=\frac{g}{\sqrt{g^2+g_{\mathrm Y}^2}},
\qquad
\tan\theta_W=\frac{g_{\mathrm Y}}{g}.
$$

The masses are $M_A=0$ and $M_Z=(g^2+g_{\mathrm Y}^2)^{1/2}v/2$. The rotation is orthogonal, so it preserves the kinetic terms of the neutral fields; the $A$ and $Z$ fields have canonical kinetic terms $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ and $-\tfrac14Z_{\imath\jmath}Z_{\imath\jmath}$ in the broken basis. The electric coupling is

$$
e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W,
$$

and the mass ratio is $M_Z/M_W=1/\cos\theta_W$. The custodial parameter

$$
\rho=\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1
$$

at tree level. It is a prediction of the single-doublet structure, not a fitted parameter; in the parent Standard Model it receives loop corrections from the top quark and the Higgs, while in this category the only loop corrections are gauge and scalar and there is no top quark.

## What Symmetry Breaking Generates and What It Does Not

The breaking generates masses for the three broken generators' gauge bosons and leaves the photon massless. It generates the $hVV$ and $hhVV$ couplings through the expansion of $M_V^2(1+h/v)^2$; the couplings are fixed by the masses and $v$, with no new parameter. It generates the Higgs cubic and quartic self-couplings through the expansion of the potential; these are fixed by $m_h$ and $v$. It does not generate a fermion mass, because there is no spin-half field to couple to $H$; the relation $m_f=y_fv/\sqrt2$ belongs to the deleted Yukawa block and has no counterpart here. It does not generate a mixing angle among spin-half species, because there are none; the only rotation is the $2\times2$ neutral gauge rotation by $\theta_W$. It does not generate a CP-violating phase: with one doublet and real parameters the broken Lagrangian is CP conserving. There is no second doublet, no pseudoscalar, no axion and no flavour-changing neutral current.

The scale $v$ is therefore not tied to any fermion mass. In the parent it is fixed by the Fermi constant or by the $W$ mass; in this category it is one of the four independent parameters and can be inferred from $M_W$, $M_Z$ and $e$ through $v=2M_W/g$ or from the ratio $M_W/M_Z$. The numerical values quoted in the article are inherited from the Standard Model's bosonic inputs for illustration; they are not predictions of the bosonic model beyond the relations among the four parameters.

## The Broken Lagrangian and the Scalar Potential

In the unitary gauge the scalar field is $H=(0,(v+h)/\sqrt2)^T$. The potential becomes

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4,
$$

with the linear term removed by the tadpole condition $\mu^2=\lambda v^2$. The kinetic term becomes

$$
\frac12\partial_{\imath} h\,\partial_{\imath} h
+M_W^2W_{+,\imath} W_{-,\imath}
+\frac12M_Z^2Z_{\imath} Z_{\imath}
+\frac{m_h^2}{2v}h\,W_{+,\imath} W_{-,\imath}
+\cdots,
$$

where the displayed coefficients are the leading Higgs–vector couplings; the full set includes $hW_{+}W_{-}$, $hZZ$, $h^2W_{+}W_{-}$ and $h^2ZZ$. The photon has no $h\gamma\gamma$ coupling at tree level because it has no mass term and the $h$ couples only to the mass terms. The gauge self-interactions are inside the curvature terms and are not affected by the breaking except through the change to the mass basis.

The scalar mass $m_h$ is the curvature of the potential at the vacuum; the vector masses are the eigenvalues of the gauge mass matrix. The relation $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ follows from the same covariant derivative that gives the gauge interactions. There is no independent vector mass parameter, and there is no independent Higgs cubic or quartic coupling. The breaking is therefore a complete prediction of the four parameters $g,g_{\mathrm Y},v,m_h$.

## Checks on the Breaking Pattern

First, the vacuum is neutral: $QH_0=0$. Second, the potential minimum satisfies $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$. Third, the vector masses are $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$ and $M_A=0$. Fourth, $M_Z/M_W=1/\cos\theta_W$ and $\rho=1$ at tree level. Fifth, the degree-of-freedom count is $12$ before and $12$ after breaking. Sixth, no Yukawa coupling, fermion mass or mixing angle is generated. Seventh, the broken bosonic Lagrangian is CP conserving with one doublet and real parameters. Eighth, the photon remains massless and has no tree-level $h\gamma\gamma$ coupling. These checks confirm that the breaking pattern is exactly the bosonic electroweak one, with the spin-half and colour blocks absent.

## Standing

The parent derivation is [Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The potential and tadpole are [The Two Vector Masses and the Higgs Potential](the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition.html). The broken content is [The Broken-Phase Content](the-broken-phase-content-of-the-bosonic-electroweak-model-four-vectors-three-goldstones-and-one-higgs.html).

## Checks

1. The vacuum is neutral: $QH_0=0$.
2. $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$.
3. $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $M_A=0$.
4. $M_Z/M_W=1/\cos\theta_W$ and $\rho=1$.
5. Degree-of-freedom count $12$ before and after.
6. No Yukawa coupling, fermion mass or mixing angle is generated.
7. The broken bosonic Lagrangian is CP conserving with one doublet.

## Summary

Symmetry breaking in the bosonic electroweak model is the neutral vacuum expectation value of the single doublet. It gives $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, leaves the photon massless and preserves the tree-level relation $\rho=1$.

The three Goldstones are eaten by the massive vectors and the radial mode is the physical Higgs. No spin-half mass, Yukawa coupling or mixing angle appears; the model's four parameters remain the complete input.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H_0$ | Neutral vacuum doublet |
| $v$ | Vacuum value |
| $\mu^2,\lambda$ | Potential parameters |
| $\theta_W$ | Weinberg angle |
| $M_W,M_Z,M_A$ | Vector masses |
| $\rho$ | Custodial ratio |

## Further Reading

- [Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The parent derivation.
- [The Two Vector Masses and the Higgs Potential](the-two-vector-masses-and-the-higgs-potential-one-doublet-four-parameters-and-the-tadpole-condition.html). The tadpole and parameters.
- [The Higgs Mechanism in Biquaternionic Form](the-higgs-mechanism-in-biquaternionic-form.html). The mechanism.
