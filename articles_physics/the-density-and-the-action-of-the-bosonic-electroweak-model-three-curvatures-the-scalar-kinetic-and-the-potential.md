# __The Density and the Action of the Bosonic Electroweak Model: Three Curvatures, the Scalar Kinetic and the Potential__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-density-and-the-action-of-the-bosonic-electroweak-model-three-curvatures-the-scalar-kinetic-and-the-potential_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The density of the bosonic electroweak model is the Standard Model's electroweak gauge-and-scalar density with the colour, spin-half and Yukawa blocks deleted. Its action is the spacetime integral; its symmetric form has two curvature invariants, one scalar kinetic term and the potential, while its broken form has three curvature terms and the Higgs expansion.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{BE}}
=-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath}
+(D_{\imath} H)^{\dagger}(D_{\imath} H)
+\mu^2H^{\dagger}H-\lambda(H^{\dagger}H)^2 ,
\qquad
S_{\mathrm{BE}}=\int d^4x\,\mathcal L_{\mathrm{BE}}\;}
$$

**The sign and normalization.** The metric and sign convention are the Standard Model's: the gauge kinetic terms are negative, the scalar kinetic term is positive, and the potential is $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$. The parameters are four: $g$, $g_{\mathrm Y}$, $\mu^2$ and $\lambda$, with $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$ after the tadpole condition.

## The Density Term by Term

| Term | Expression | What it contains |
|---|---|---|
| $\mathrm{SU}(2)_L$ curvature | $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | kinetic of $W_{1},W_{2},W_{3}$; triple and quartic self-interactions |
| $\mathrm{U}(1)_Y$ curvature | $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath}$ | kinetic of $B$; no self-interaction |
| scalar kinetic | $(D_{\imath} H)^\dagger(D_{\imath} H)$ | Higgs kinetic; gauge-scalar interactions; vector masses after breaking |
| scalar mass | $\mu^2H^\dagger H$ | the mass parameter $\mu^2$ |
| scalar quartic | $-\lambda(H^\dagger H)^2$ | the quartic $\lambda$ |

The gauge curvatures are

$$
F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath},
\qquad
B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath},
$$

and the covariant derivative is $D_{\imath} H=\partial_{\imath} H+ig\tau_aW_{a,\imath} H+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath} H$ with $Y_{\mathrm{hch}}=\tfrac12$.

## The Broken Form

Choosing the unitary gauge $H=(0,(v+h)/\sqrt2)^T$ and rotating the neutral pair by $\theta_W$ gives the broken density

$$
\mathcal L_{\mathrm{BE,br}}
=-\frac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath}
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}
+M_W^2W_{+,\imath} W_{-,\imath}+\frac12M_Z^2Z_{\imath} Z_{\imath}
+\frac12\partial_{\imath} h\,\partial_{\imath} h-\frac12m_h^2h^2
+\cdots
$$

where the ellipsis is the four Higgs–vector couplings and the two Higgs self-couplings. The vector masses are $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$. The photon remains massless. The two descriptions are the same action after the field redefinition and the gauge choice; the symmetric form is the one used for power counting and renormalisation.

## The Action and Its Variations

The action is $S_{\mathrm{BE}}=\int d^4x\,\mathcal L_{\mathrm{BE}}$. Its variation with respect to $W_{a,\imath}$, $B_{\imath}$ and $H^\dagger$ gives the equations of [The Field Equations](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html). Its variation with respect to the metric gives the stress–energy tensor

$$
T_{\imath\jmath}
=-2\frac{1}{\sqrt{-g}}\frac{\delta S_{\mathrm{BE}}}{\delta \delta_{\imath\jmath}},
$$

which has a gauge-field part and a scalar part and no spin-half contribution. Its trace is the bosonic trace anomaly at one loop; the classical trace vanishes only in the scale-invariant limit $\mu^2=0$.

## What the Density Does Not Contain

There is no colour field strength, no colour index and no gluon term. There is no spin-half kinetic term, no gauge current built from spin-half fields, no Yukawa coupling and no fermion mass. There is no $\theta_{\mathrm{QCD}}$ term and no mixing parameter. These objects are deleted, not set to zero numerically; the model has no such fields.

## The Symmetric Density and Its Gauge Invariance

The symmetric density is

$$
\mathcal L_{\mathrm{BE}}
=-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath}
+(D_{\imath} H)^\dagger(D_{\imath} H)
+\mu^2H^\dagger H-\lambda(H^\dagger H)^2,
$$

with

$$
F_{a,\imath\jmath}=\partial_{\imath} W_{a,\jmath}-\partial_{\jmath} W_{a,\imath}+g\epsilon_{abc}W_{b,\imath} W_{c,\jmath},
\qquad
B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath},
$$

$$
D_{\imath} H=\partial_{\imath} H+ig\tau_aW_{a,\imath} H+ig_{\mathrm Y}Y_{\mathrm{hch}}B_{\imath} H,
\qquad
Y_{\mathrm{hch}}=\tfrac12 .
$$

Each term is separately invariant under the local gauge transformation $H\to U H$, $W_{a,\imath}\tau_a\to U W_{a,\imath}\tau_aU^{-1}+\frac{i}{g}(\partial_{\imath} U)U^{-1}$, $B_{\imath}\to B_{\imath}-\frac{1}{g_{\mathrm Y}}\partial_{\imath}\beta$. The curvature squares are invariant because the curvatures transform homogeneously; the scalar kinetic term is invariant because $D_{\imath} H\to U D_{\imath} H$; the potential is invariant because $H^\dagger H$ is a singlet. The relative signs of the gauge couplings in $D_{\imath}$ are fixed by the generator normalisation and by the requirement that $Q=T_3+Y$ be the unbroken electric charge. The overall sign of the gauge kinetic terms is the standard field-theory convention with a mostly-plus or mostly-minus metric; physical masses and cross-sections do not depend on that convention, only the signs of intermediate expressions do.

The density contains no total derivative except the ones that can be added without changing the action. A theta term $\theta F_{a,\imath\jmath}\widetilde F_{a,\imath\jmath}$ is a total derivative in this bosonic theory and is excluded by the category's definition; a $B\widetilde B$ term is likewise excluded. The scalar potential has the sign $\mu^2$ for the mass term and $-\lambda$ for the quartic in the Lagrangian, so that $V(H)=-\mu^2H^\dagger H+\lambda(H^\dagger H)^2$ is bounded below for $\lambda>0$ and has a nontrivial minimum for $\mu^2>0$. The values $\mu^2>0$ and $\lambda>0$ are part of the broken-phase choice; the symmetric phase would correspond to $\mu^2<0$, where the minimum is at $H=0$.

## From the Symmetric to the Broken Form

Set $H=(0,(v+h)/\sqrt2)^T$ and define

$$
W_{\pm,\imath}=\frac{W_{1,\imath}\mp iW_{2,\imath}}{\sqrt2},
\qquad
\begin{pmatrix}Z_{\imath}\\ A_{\imath}\end{pmatrix}
=
\begin{pmatrix}\cos\theta_W & -\sin\theta_W\\ \sin\theta_W & \cos\theta_W\end{pmatrix}
\begin{pmatrix}W_{3,\imath}\\ B_{\imath}\end{pmatrix}.
$$

The four connections are unchanged as fields; the rotation is a change of basis. The gauge kinetic terms become

$$
-\frac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath}
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}
-\frac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath},
$$

where $W_{\pm,\imath\jmath}=\partial_{\imath} W_{\pm,\jmath}-\partial_{\jmath} W_{\pm,\imath}\pm ig\sin\theta_W(W_{3,\imath} W_{\pm,\jmath}-W_{3,\jmath} W_{\pm,\imath})\pm ig\sin\theta_W\cdots$ in the broken basis; more compactly, the curvatures are the original $F_{a}$ and $B$ expressed in the rotated components, with the photon curvature $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$, the $Z$ curvature $Z_{\imath\jmath}=\partial_{\imath} Z_{\jmath}-\partial_{\jmath} Z_{\imath}-ig\cos\theta_W(W_{+,\imath} W_{-,\jmath}-W_{+,\jmath} W_{-,\imath})$, and the charged curvature containing the photon and $Z$ couplings. The scalar kinetic term produces the mass terms and the Higgs–vector interaction terms; the potential with the tadpole condition becomes

$$
V(h)=\frac12m_h^2h^2+\frac{m_h^2}{2v}h^3+\frac{m_h^2}{8v^2}h^4 .
$$

The broken form is therefore the same action in a different field coordinate, with the Goldstone fields set to zero by the unitary gauge choice. The gauge-fixing term and ghost action are not displayed in the classical broken density; they are added in the quantum theory and are described in the article on the promotion of the model. The broken density is not a different theory: it is the gauge-fixed classical image of the symmetric density.

## The Action, Equations of Motion and Stress Tensor

The action is $S_{\mathrm{BE}}=\int d^4x\,\mathcal L_{\mathrm{BE}}$. Varying with respect to the connections gives the Yang–Mills equations with the scalar current as source; varying with respect to $H^\dagger$ gives the gauged Klein–Gordon equation. These equations are written out in [The Field Equations of the Bosonic Electroweak Model](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html). The variation with respect to the metric gives the symmetric stress–energy tensor

$$
T_{\imath\jmath}=T^{(V)}_{\imath\jmath}+T^{(S)}_{\imath\jmath},
$$

where the gauge part is

$$
T^{(V)}_{\imath\jmath}
=\frac14 \delta_{\imath\jmath}F_{a,\rho\sigma}F_{a,\rho\sigma}
-F_{a,\imath\rho}F_{a,\jmath,\rho}
+\frac14 \delta_{\imath\jmath}B_{\rho\sigma}B_{\rho\sigma}
-B_{\imath\rho}B_{\jmath,\rho}
$$

(up to the sign convention for the metric), and the scalar part is

$$
T^{(S)}_{\imath\jmath}
=(D_{\imath} H)^\dagger(D_{\jmath} H)+(D_{\jmath} H)^\dagger(D_{\imath} H)
-\delta_{\imath\jmath}\left[(D_\rho H)^\dagger(D_{\rho} H)+V(H)\right].
$$

There is no spin-half contribution to $T_{\imath\jmath}$ because there is no spin-half field. The trace of the classical stress tensor is proportional to the mass term $\mu^2 H^\dagger H$ and vanishes in the scale-invariant limit $\mu^2=0$ and $V=0$; at one loop the trace has the bosonic trace anomaly from the gauge and scalar beta functions. The action is real and Hermitian; the potential is bounded below for $\lambda>0$; the kinetic terms have the correct signs for ghosts to be absent in the physical sector.

## What the Density Does Not Contain and Why

There is no colour field strength, no colour index and no gluon term because there is no $\mathrm{SU}(3)_c$ factor. There is no spin-half kinetic term, no gauge current built from spin-half fields, no Yukawa coupling and no fermion mass because there is no spin-half representation. There is no $\theta_{\mathrm{QCD}}$ term and no mixing parameter because the colour angle and the spin-half mass matrices are absent. The density does not contain a bare vector mass term $M^2W_{a}W_{a}$ because such a term is not gauge invariant; the vector masses arise only from the scalar kinetic term after the vacuum is chosen. It does not contain a scalar cubic term in the symmetric variables because $H^\dagger H$ has dimension two and the only gauge-invariant scalar invariant is even in $H$; the cubic appears only after shifting $H$ to the broken vacuum and is fixed by $\lambda$ and $v$.

The absence of a theta term deserves a comment because the bosonic gauge theory still has nontrivial topology. The term $F_{a,\imath\jmath}\widetilde F_{a,\imath\jmath}$ is a total derivative, so it does not affect the local equations of motion; in the parent Standard Model its coefficient is an angle that can be rotated away by a chiral transformation of the fermions, and its physical effects require fermions or a boundary. Here there are no fermions, so the theta angle is removed with the vacuum-angle block and no observable depends on it. The sphaleron and winding-number sectors remain, but they are properties of the gauge-field configuration space, not of a theta term in the density.

## Normalisations and Checks

The gauge kinetic terms have the canonical normalisation $-\tfrac14F^2$ for each real connection. The scalar kinetic term is $(D_{\imath} H)^\dagger D_{\imath} H$ with the doublet normalised so that the vacuum is $H_0=(0,v/\sqrt2)^T$ and $H^\dagger H=v^2/2$; this gives the standard vector masses $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$. If the doublet were normalised differently, $v$ would be rescaled and the numerical values of the couplings would change accordingly; the physical masses and dimensionless ratios would not. The four parameters are $g,g_{\mathrm Y},\mu^2,\lambda$, or equivalently $g,g_{\mathrm Y},v,m_h$ after $v^2=\mu^2/\lambda$ and $m_h^2=2\lambda v^2$.

The checks on the density are: each term is a Lorentz scalar; each term is invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$; every operator has dimension at most four; the potential is bounded below for $\lambda>0$; the kinetic terms have the correct signs; the two gauge couplings and the two scalar potential parameters are the only free coefficients; and the broken form has three curvature terms, two vector masses, the correct Higgs couplings and no tree-level $h\gamma\gamma$ term. These checks fix the action completely within the stated field content.

## Standing

The parent density is [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html); the symmetric electroweak density is [The Lagrangian and the Electroweak Theory](the-lagrangian-and-the-electroweak-theory.html). The broken-phase list is [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html).

## Checks

1. Two gauge curvature terms in the symmetric basis; three in the broken basis for the same four connections.
2. One scalar kinetic term and two potential terms.
3. Four parameters: $g$, $g_{\mathrm Y}$, $\mu^2$, $\lambda$, equivalently $g$, $g_{\mathrm Y}$, $v$, $m_h$.
4. After breaking, $M_W=\hat g\,v/2$, $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$, $M_A=0$.
5. No colour, spin-half, Yukawa, theta or mixing term.
6. The action is gauge invariant before the gauge choice and the unitary form is its gauge-fixed image.

## Summary

The bosonic electroweak density consists of two gauge curvature invariants, one scalar kinetic term and the scalar potential. In the broken basis the two invariants become three curvature terms — charged $W$, $Z$ and photon — and the scalar kinetic term produces the vector masses and the Higgs–vector couplings.

The action is the integral of this density, with four parameters. It contains no colour, spin-half, Yukawa, theta or mixing term, and its stress–energy tensor is the sum of the gauge and scalar contributions.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $F_{a,\imath\jmath}$ | $\mathrm{SU}(2)_L$ curvature |
| $B_{\imath\jmath}$ | Hypercharge curvature |
| $H$ | Complex scalar doublet |
| $\mu^2$, $\lambda$ | Potential parameters |
| $v^2=\mu^2/\lambda$ | Vacuum value squared |
| $m_h^2=2\lambda v^2$ | Physical scalar mass squared |

## Further Reading

- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html). The parent density.
- [The Lagrangian and the Electroweak Theory](the-lagrangian-and-the-electroweak-theory.html). The parent electroweak density.
- [The Complete Lagrangian Density of the Bosonic Electroweak Model](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The broken-phase assembly.
- [The Field Equations of the Bosonic Electroweak Model](the-field-equations-of-the-bosonic-electroweak-model-yang-mills-and-the-scalar-doublet.html). The variation of this action.
