# __Worked Case: The Four-Current and Quantum Continuity__

## Introduction

This is the seventh worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the four-current and its Hermitian reading:

$$
\tilde J_\Phi=i c\rho\,e_t+\vec J_\Phi\in\mathbb{B}_\Phi,
\qquad
i\tilde J_\Phi=-c\rho\,e_t+i\vec J_\Phi\in\mathbb{B}_\Psi,
\qquad
-i\tilde J_\Phi=c\rho\,e_t-i\vec J_\Phi\in\mathbb{B}_\Psi
\quad\text{(positive representative)} .
$$

The material side is the conserved current of the Klein–Gordon polar variables: density times four-velocity, whose conservation is the transport equation and the imaginary part of the wave equation, and which is the source of the Maxwell field. The informational side is the Hermitian current: its scalar slot is the charge density, its spatial slots are the current density, its determinant distinguishes subluminal from null flow, and the sign of its scalar slot follows the energy sheet. The case shows that the continuity equation is one scalar-slot equation read in both sectors, and that the sign defect of the Klein–Gordon current is the sign of the energy sheet.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The reading of $\tilde J_\Phi$ is $+i\tilde J_\Phi$; its negative is the positive representative. The polar variables, the transport equation and the current are those of *The Klein–Gordon Equation in Biquaternionic Polar Variables*; the current algebra is that of *The Current Algebra of Electrodynamics: The Vector, the Axial and the Charge in the Polar Chart*; the Maxwell source is that of *Maxwell's Equations in the Biquaternionic Formulation*; the Dirac current and its Gordon split are those of *Dirac Matter, Graphene, Dirac Cones and Topological Insulators in Biquaternionic Form*.

## The Pair and Its Form

**The material four-current.** The current is

$$
\tilde J_\Phi=i c\rho_{\mathrm{chg}}\,e_t+\vec J_\Phi
=i c\rho_{\mathrm{chg}}\,e_t+\vec j,
\qquad
\rho_{\mathrm{chg}}\in\mathbb{R},
\qquad
\vec j\in\mathbb{R}^{3},
$$

with $c$ the speed of light (one in the Original Planck Units). It lies in $\mathbb{B}_\Phi$: the temporal coefficient is imaginary and the spatial coefficients are real. Its quaternionic norm is

$$
\langle\tilde J_\Phi\rangle_\natural
=-c^{2}\rho_{\mathrm{chg}}^{2}+\lvert\vec j\rvert^{2}.
$$

For a subluminal flow $\lvert\vec j\rvert<c\lvert\rho_{\mathrm{chg}}\rvert$ the norm is negative; for a null flow $\lvert\vec j\rvert=c\lvert\rho_{\mathrm{chg}}\rvert$ it vanishes; a spacelike current has positive norm. The norm's sign is the causal type of the current, and its zero set is the null cone of the current.

**The reading.** Multiplication by $i$ gives the Hermitian element

$$
i\tilde J_\Phi=-c\rho_{\mathrm{chg}}\,e_t+i\vec j\in\mathbb{B}_\Psi,
\qquad
(i\tilde J_\Phi)^{*}=i\tilde J_\Phi,
\qquad
N\bigl(i\tilde J_\Phi\bigr)=c^{2}\rho_{\mathrm{chg}}^{2}-\lvert\vec j\rvert^{2},
$$

and the positive representative is $-i\tilde J_\Phi=c\rho_{\mathrm{chg}}e_t-i\vec j$. The reading returns the current: $i(-i\tilde J_\Phi)=\tilde J_\Phi$. The matrix image is

$$
\mathsf M_2\bigl(i\tilde J_\Phi\bigr)=-c\rho_{\mathrm{chg}}I_2+\vec j\cdot\boldsymbol\sigma,
\qquad
\mathsf M_2\bigl(-i\tilde J_\Phi\bigr)=c\rho_{\mathrm{chg}}I_2-\vec j\cdot\boldsymbol\sigma .
$$

The eigenvalues of the reading are

$$
\eta_\pm=-c\rho_{\mathrm{chg}}\pm\lvert\vec j\rvert,
\qquad
\eta_+\eta_-=c^{2}\rho_{\mathrm{chg}}^{2}-\lvert\vec j\rvert^{2},
$$

and those of the positive representative are $c\rho_{\mathrm{chg}}\pm\lvert\vec j\rvert$, with the same determinant. For a future-timelike current on the positive-energy sheet, $c\rho_{\mathrm{chg}}>\lvert\vec j\rvert$, the positive representative is positive definite; the reading is negative definite. On the negative-energy sheet the sign of $\rho_{\mathrm{chg}}$ flips and the roles of the two representatives flip. The "positive representative" is therefore the future-pointing one on the positive-energy sheet; the sign of its scalar slot is the sign of the energy sheet.

## The Material Side: Density Times Four-Velocity

**The current in the polar variables.** On the central field $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ with action $S_{\tilde\Xi}=\theta_{\mathrm{pha}}/(2\pi)$ and proper density $\rho_{\mathrm{num}}=\varrho^{2}$, the four-momentum is the phase gradient,

$$
\tilde P_\Phi=\tilde\nabla_\Phi S_{\tilde\Xi}=iE\,e_t+\vec p_\Phi,
\qquad
E=-\frac{\partial S_{\tilde\Xi}}{\partial r'_t},
\qquad
\vec p_\Phi=\vec\nabla_\Phi S_{\tilde\Xi},
$$

and the conserved current is

$$
\tilde J_\Phi=\frac{\rho_{\mathrm{num}}}{m}\tilde P_\Phi
=\rho_{\mathrm{num}}\tilde V_\Phi
=i\,c\,\frac{\rho_{\mathrm{num}}E}{m}e_t+\frac{\rho_{\mathrm{num}}\vec p_\Phi}{m},
\qquad
\rho_{\mathrm{chg}}=\frac{\rho_{\mathrm{num}}E}{m},
\qquad
\vec j=\frac{\rho_{\mathrm{num}}\vec p_\Phi}{m}.
$$

The proper density $\rho_{\mathrm{num}}=\varrho^{2}>0$ is the modulus squared, the Born density of the polar chart; the charge density is $\rho_{\mathrm{num}}E/m$, so it has the sign of the energy $E$, and the spatial current is $\rho_{\mathrm{num}}\vec p_\Phi/m$. The current is density times four-velocity, with the positive coefficient $\rho_{\mathrm{num}}/m$; the sign of the charge is the sign of the energy and the amplitude carries neither.

**Conservation is the transport equation.** The divergence of the current is

$$
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi\bigr)
=c\,\frac{\partial\rho_{\mathrm{chg}}}{\partial r'_t}+\vec\nabla_\Phi\cdot\vec j
=\frac{1}{m}\left[\vec\nabla_\Phi\cdot\bigl(\rho_{\mathrm{num}}\vec\nabla_\Phi S_{\tilde\Xi}\bigr)
-\frac{\partial}{\partial r'_t}\left(\rho_{\mathrm{num}}\frac{\partial S_{\tilde\Xi}}{\partial r'_t}\right)\right].
$$

The bracket is exactly the transport equation of the polar chart,

$$
\vec\nabla_\Phi\cdot\bigl(\rho_{\mathrm{num}}\vec\nabla_\Phi S_{\tilde\Xi}\bigr)
-\frac{\partial}{\partial r'_t}\left(\rho_{\mathrm{num}}\frac{\partial S_{\tilde\Xi}}{\partial r'_t}\right)=0,
$$

which is the imaginary part of the Klein–Gordon equation. Conservation is therefore not a separate postulate: it is the scalar slot of the algebra's divergence, and it is identical to the transport equation.

**The Maxwell source.** The same current is the source of the Maxwell field: the first-order equation is $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, and in the Lorenz fixing condition the potential obeys $\Box_\Phi\tilde A_\Phi=-4\pi\mu\tilde J_\Phi$. The integrability condition for this equation is precisely $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=0$; a current that fails the transport equation produces a field with a scalar part. The current is the source and the continuity equation is the consistency condition of the source.

**The two sheets.** The mass shell is a two-sheeted hyperboloid. The density $\rho_{\mathrm{num}}>0$ is positive on both sheets; the charge density $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}E/m$ changes sign with $E$, and with it the temporal slot of the current. An antiparticle is not a separate field in these variables: it is the same amplitude squared with the action running the other way. Multiplication by the central $i$ translates the action by a half turn and preserves the sheet; complex conjugation reflects the action and exchanges the sheets.

## The Informational Side: Hermitian Current and Continuity

**The scalar slot is the density.** For the reading $i\tilde J_\Phi=-c\rho_{\mathrm{chg}}e_t+i\vec j$, the Hermitian matrix is $\mathsf M_2(i\tilde J_\Phi)=-c\rho_{\mathrm{chg}}I_2+\vec j\cdot\boldsymbol\sigma$. Its scalar coefficient is $-c\rho_{\mathrm{chg}}$; the positive representative has scalar coefficient $+c\rho_{\mathrm{chg}}$ and charge density in the scalar slot. On the positive-energy sheet $c\rho_{\mathrm{chg}}>0$, and the density is positive; on the negative-energy sheet $c\rho_{\mathrm{chg}}<0$, and the same scalar slot is negative. The sign is the energy sheet, not a new field.

**The determinant is the causal type.** The determinant is

$$
\det\mathsf M_2\bigl(\pm i\tilde J_\Phi\bigr)
=c^{2}\rho_{\mathrm{chg}}^{2}-\lvert\vec j\rvert^{2}
=-N\bigl(\tilde J_\Phi\bigr).
$$

It is positive for a subluminal flow, zero for a null current, and negative for a spacelike current. The zero set is the zero-divisor cone: a null current is a zero divisor of the algebra, of rank one in the matrix image, and the rank-one factorisation is the chiral split of the null current. The determinant is the switch-reversed norm of the material current, so the causality of the current is the same statement in both sectors.

**Continuity in the reading.** The conservation law $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=0$ is

$$
c\,\frac{\partial\rho_{\mathrm{chg}}}{\partial r'_t}+\vec\nabla_\Phi\cdot\vec j=0,
$$

the continuity equation of the four-current. In the reading this is the statement that the scalar slot of the divergence vanishes: the density and the current density are the two slots of the Hermitian element, and the divergence is the scalar pairing. The scalar-slot equation is the same transport equation in both sectors; the material sector carries its derivation from the wave equation, and the informational sector carries its reading as the continuity of the charge density and the current density.

**The Dirac current and the Gordon split.** For the Dirac field the conserved current is built from the Dirac adjoint $\bar{\tilde\Xi}=\tilde\Xi^{*}i\vec e_x$ and the field; its Gordon split separates the current into a convection part (the density times the mechanical four-velocity) and a spin part (the curl of the magnetisation). The density slot of the reading is the temporal component; the spatial vector slots are the current density; the split acts on these two slots. The case does not recompute the split; it records that the two slots of the Hermitian reading are exactly the two objects the split separates.

**The quantum continuity equation.** In the polar chart the continuity equation is the transport equation; in the operator chart it is the imaginary part of the Klein–Gordon equation; in the reading it is the scalar slot of the divergence. These are one equation in three presentations. The current is the density times four-velocity, the transport equation is the conservation of that density, and the reading is the Hermitian element whose scalar slot is the charge density and whose spatial slots are the current density.

## A Numerical Instance

Take $m=1$, $\rho_{\mathrm{num}}=0.5$, and the positive-energy on-shell momentum $E=1.25$, $\vec p_\Phi=0.75\vec e_x$ (so $E^{2}-\lvert\vec p_\Phi\rvert^{2}=1.5625-0.5625=1=m^{2}$). Then

$$
\rho_{\mathrm{chg}}=\frac{\rho_{\mathrm{num}}E}{m}=0.625,
\qquad
\vec j=\frac{\rho_{\mathrm{num}}\vec p_\Phi}{m}=0.375\vec e_x,
\qquad
\tilde J_\Phi=i\,0.625\,e_t+0.375\,\vec e_x
$$

(units $c=1$). The reading is $i\tilde J_\Phi=-0.625e_t+0.375i\vec e_x$; its eigenvalues are $-0.625\pm0.375=(-0.25,-1.0)$, and its determinant is $0.625^{2}-0.375^{2}=0.25$. The positive representative is $-i\tilde J_\Phi=0.625e_t-0.375i\vec e_x$, with eigenvalues $0.25$ and $1.0$, positive definite. The flow is subluminal: $\lvert\vec j\rvert/\rho_{\mathrm{chg}}=0.6<1$.

On the negative-energy sheet, take the same $\vec p_\Phi=0.75\vec e_x$ and $E=-1.25$ (still on shell). Then $\rho_{\mathrm{chg}}=-0.625$, $\vec j=0.375\vec e_x$, and the reading is $i\tilde J_\Phi=+0.625e_t+0.375i\vec e_x$, with eigenvalues $0.25$ and $1.0$, positive definite. The scalar slot of the reading changed sign with the energy, and the sign of the charge follows the sign of the energy. The determinant is $0.25$ in both cases.

A null current: take $c\rho_{\mathrm{chg}}=0.5$ and $\vec j=0.5\vec e_x$. Then $\tilde J_\Phi=i0.5e_t+0.5\vec e_x$, the reading is $-0.5e_t+0.5i\vec e_x$, its eigenvalues are $0$ and $-1$, and its determinant is $0.25-0.25=0$: the current is null and the reading is a zero divisor of rank one.

## Checks

1. **Material current.** $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$, with $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}E/m>0$ on the positive-energy sheet and $\vec j=\rho_{\mathrm{num}}\vec p_\Phi/m$.
2. **Continuity in components.** $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=c\,\partial\rho_{\mathrm{chg}}/\partial r'_t+\vec\nabla_\Phi\cdot\vec j=0$; this is exactly the transport equation of the polar chart.
3. **Sign of charge.** $\rho_{\mathrm{chg}}$ carries the sign of $E$; the amplitude $\varrho>0$ carries no sign; the negative-energy sheet reverses the charge density and leaves $\rho_{\mathrm{num}}>0$.
4. **Reading and spectrum.** The reading $i\tilde J_\Phi$ has eigenvalues $-c\rho_{\mathrm{chg}}\pm\lvert\vec j\rvert$ and determinant $c^{2}\rho_{\mathrm{chg}}^{2}-\lvert\vec j\rvert^{2}$; the positive representative has $c\rho_{\mathrm{chg}}\pm\lvert\vec j\rvert$.
5. **Causal type.** The determinant is positive for subluminal flow, zero for a null current, negative for a spacelike current; the null current is a zero divisor of the algebra.
6. **Maxwell source.** $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ and $\Box_\Phi\tilde A_\Phi=-4\pi\mu\tilde J_\Phi$ in the Lorenz fixing condition; the integrability condition is the same scalar-slot conservation.
7. **Numerical.** Positive sheet: $\rho_{\mathrm{chg}}=0.625$, $\vec j=0.375\vec e_x$, reading eigenvalues $-0.25,-1.0$, determinant $0.25$. Negative sheet: reading eigenvalues $0.25,1.0$, determinant $0.25$. Null current: eigenvalues $0,-1$, determinant $0$.
8. **Reading returns.** $i(-i\tilde J_\Phi)=\tilde J_\Phi$; the switch reverses the norm and preserves the continuity equation.

## What the Case Does Not Say

The current is not a state. Its Hermitian reading is an observable-like current element; the scalar slot is a density, not a probability normalised to one on the state slice. The case does not identify the charge density with a density matrix and does not claim that the current's norm is a purity. The Born density of the polar chart is the proper density $\rho_{\mathrm{num}}=\varrho^{2}$; the charge density differs from it by the signed factor $E/m$.

The case does not repair the indefinite Klein–Gordon charge. The sign of the charge density is the sign of the energy sheet; the current's conservation holds on both sheets; the amplitude is positive on both. An antiparticle is the same amplitude with the action running the other way, not a separate field in these variables.

The case does not recompute the Dirac Gordon split or the Noether current of the Maxwell field. It records the scalar-slot continuity and the causal-type determinant; the Gordon split and the traceless stress tensor are the subjects of their own articles.

## Summary

The material four-current $\tilde J_\Phi=ic\rho_{\mathrm{chg}}e_t+\vec j$ is the density times four-velocity, $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$, with $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}E/m$ and $\vec j=\rho_{\mathrm{num}}\vec p_\Phi/m$; its conservation $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=c\partial\rho_{\mathrm{chg}}/\partial r'_t+\vec\nabla_\Phi\cdot\vec j=0$ is the transport equation and the imaginary part of the Klein–Gordon equation, and the same current is the Maxwell source. Its reading $i\tilde J_\Phi=-c\rho_{\mathrm{chg}}e_t+i\vec j$ is Hermitian with eigenvalues $-c\rho_{\mathrm{chg}}\pm\lvert\vec j\rvert$ and determinant $c^{2}\rho_{\mathrm{chg}}^{2}-\lvert\vec j\rvert^{2}$; the positive representative $-i\tilde J_\Phi=c\rho_{\mathrm{chg}}e_t-i\vec j$ has the charge density in its scalar slot. The determinant is positive for subluminal flow, zero on the null cone, negative for spacelike flow; the sign of the charge density follows the energy sheet. The material sector carries the density times four-velocity, the transport equation and the Maxwell source; the informational sector carries the Hermitian current, its scalar-slot density, its determinant and the continuity equation as one scalar-slot identity.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde J_\Phi=ic\rho_{\mathrm{chg}}e_t+\vec j$ | material four-current |
| $\rho_{\mathrm{num}}=\varrho^{2}$ | proper density, positive; Born density of the polar chart |
| $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}E/m$ | charge density; sign of the energy sheet |
| $\vec j=\rho_{\mathrm{num}}\vec p_\Phi/m$ | current density |
| $i\tilde J_\Phi=-c\rho_{\mathrm{chg}}e_t+i\vec j$ | reading, Hermitian, eigenvalues $-c\rho_{\mathrm{chg}}\pm\lvert\vec j\rvert$ |
| $-i\tilde J_\Phi=c\rho_{\mathrm{chg}}e_t-i\vec j$ | positive representative, charge density in the scalar slot |
| $\det\mathsf M_2(\pm i\tilde J_\Phi)=c^{2}\rho_{\mathrm{chg}}^{2}-\lvert\vec j\rvert^{2}$ | causal-type determinant |
| $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=c\partial\rho_{\mathrm{chg}}/\partial r'_t+\vec\nabla_\Phi\cdot\vec j$ | continuity equation / transport equation |
| $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$ | Maxwell equation with the current source |
| $\Box_\Phi\tilde A_\Phi=-4\pi\mu\tilde J_\Phi$ | potential equation in the Lorenz fixing condition |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the reading and its sign; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the four-current and its reading in the two lists; [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html) gives the null cone and the state sector.

In *Biquaternion Universe Informational Quantum Physics*. *The Klein–Gordon Equation in Biquaternionic Polar Variables* derives the transport equation, the amplitude equation and the current $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$; *The Current Algebra of Electrodynamics: The Vector, the Axial and the Charge in the Polar Chart* treats the current algebra; *Maxwell's Equations in the Biquaternionic Formulation* supplies the source equation and the conservation condition; *Dirac Matter, Graphene, Dirac Cones and Topological Insulators in Biquaternionic Form* carries the Dirac current and its Gordon split; *The Noether Current and the Traceless Stress Tensor of Electrodynamics* is the Noether-current companion.
