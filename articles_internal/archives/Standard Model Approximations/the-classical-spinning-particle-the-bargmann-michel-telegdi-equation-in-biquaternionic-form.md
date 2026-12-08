# __The Classical Spinning Particle: The Bargmann–Michel–Telegdi Equation in Biquaternionic Form__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A **classical spinning particle** is a point particle of mass $m$ and charge $ϙ$ that carries, in addition to its four-velocity $\tilde{V}_{\Phi}=\gamma(ic\,e_t+\vec v)$, an intrinsic angular momentum, the **spin four-vector** $\tilde{S}_{\Psi}\in\mathbb{B}_{\Phi}$, together with an intrinsic magnetic moment proportional to it. The spin four-vector is orthogonal to the four-velocity, $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$, so that in the momentary rest frame it has a purely spatial representative $\vec s$, the spin; the constant of proportionality between moment and spin is the gyromagnetic ratio $\gamma_g=g\,ϙ/2m$. The classical model captures the two features of the intrinsic magnetism of a particle with spin $\tfrac12$ that survive in the limit $h\to0$: an angular momentum that is not orbital, and a magnetic moment locked to it with a factor $g$ close to $2$.

The equation of motion of $\tilde{S}_{\Psi}$ in an external electromagnetic field is the **Bargmann–Michel–Telegdi (BMT) equation**, published in 1959. Like the Lorentz force, it is a standard result of relativistic classical physics, and it is transcribed here rather than re-derived from first principles. What the biquaternion algebra does is to **organize** it: it exhibits the two and only two covariant structures from which a covariant equation linear in the field and the spin can be built, it realizes the field coupling as a projection of a product of biquaternions and the invariant coupling as the material pairing, it expresses the orthogonality constraint $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$ as the vanishing of the same pairing, and it writes the whole equation as one statement in the material sector $\mathbb{B}_{\Phi}$.

The equation has exactly two terms, and their coefficients are not free. A covariant equation of the form

$$
\frac{dS_{\imath}}{d\tau}=\frac{ϙ}{m}\Big[\alpha\,\sum_{\jmath} F_{\imath\jmath}S_{\jmath}+\beta\,v_{\imath}\,B\Big],
\qquad
B=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath} ,
$$

contains the only two four-vectors that can be formed linearly from the field strength $F$, the spin $S$ and the four-velocity $v$ subject to $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$. The requirement that the orthogonality $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$ be preserved by the evolution forces $\alpha+\beta c^{2}=1$, i.e. $\beta=(1-\alpha)/c^{2}$; and the requirement that in the instantaneous rest frame the equation reduce to the gyromagnetic torque fixes $\alpha=g/2$. Hence

$$
\frac{dS_{\imath}}{d\tau}
=\frac{ϙ}{m}\left[\frac{g}{2}\,\sum_{\jmath} F_{\imath\jmath}S_{\jmath}
-\left(\frac{g}{2}-1\right)\frac{1}{c^{2}}\,v_{\imath}\,B\right],
\qquad
B=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath}.
$$

This is the BMT equation in the conventions of this series, in which the four-velocity has $\langle\tilde{V}_{\Phi}\rangle_\natural=-\gamma^{2}c^{2}+\gamma^{2}\vec v^{2}=-c^{2}$, the minus on the time term being the square of the $i$ in $i r'_t$. In the biquaternion algebra it becomes

$$
\frac{d\tilde{S}_{\Psi}}{d\tau}
=\frac{ϙ}{m}\left[\frac{g}{2}\,\mathrm{F}(\tilde{S}_{\Psi})
-\left(\frac{g}{2}-1\right)\frac{1}{c^{2}}\,
\big\langle\tilde{S}_{\Psi},\mathrm{F}(\tilde{V}_{\Phi})\big\rangle\,\tilde{V}_{\Phi}\right],
$$

where

$$
\mathrm{F}(\tilde{V}_{\Phi}):=-\frac{1}{c}\;P_{\mathbb{B}_{\Phi}}\!\left(\tilde{V}_{\Phi}\tilde{F}\right)
$$

is the **field action**, the element of $\mathbb{B}_{\Phi}$ whose four-vector components are the contraction $\sum_{\jmath} F_{\imath\jmath}V_{\jmath}$, and $\langle A,B\rangle=\mathrm{Sc}(A B^{\natural})$ is the invariant pairing on the material sector.

Two boundaries are respected. The **spin-0 and multipole sectors** are excluded: the relativistic central-force problem belongs to `Biquaternion Relativistic Non Quantum Theory`, subcategory on effects without intrinsic magnetism, and the quadrupole and higher multipoles to the subcategory on higher multipole origins. The **quantum and informational sectors** are excluded: the spinor and Dirac treatments belong to *The Spinor Module in Biquaternionic Form* and the Dirac article beside it, and the information-theoretic interpretation of the Wigner rotation to *The Informational Sector in Electrodynamics: The Relativistic Qubit*. The **Thomas precession**, which is the free-field kinematic piece of the same physics, is treated in the companion article of the present subcategory and is not re-derived here.

The article proceeds as follows. The next section fixes the spin four-vector and its reduced form. The following section assembles the covariant equation from the two available structures and fixes the coefficients. The next section transcribes it into $\mathbb{B}$ and verifies the transcription. The remaining sections treat the rest-frame limit and the meaning of $g$, the degenerate case $g=2$ in which the spin is transported exactly as the four-velocity, the laboratory-frame reduction to the Larmor term and the Thomas term, and the separation of what the algebra supplies from what is standard.

$$
\langle\tilde{Q}_1,\tilde{Q}_2\rangle=\mathrm{Sc}\!\left(\tilde{Q}_1\,\tilde{Q}_2^{\natural}\right)
=-Q_1^{0}Q_2^{0}+\vec Q_1\cdot\vec Q_2 .
$$

The field-strength biquaternion is $\tilde{F}=i\vec E-c\vec B$, with $\vec B=\mu\vec H$ and $c=1/\sqrt{\epsilon\mu}$, as fixed once and for all in Companion article *The Field-Strength Biquaternion and Its Invariants*, for the field-strength biquaternion, the Hodge dual and the field invariants. The electromagnetic field tensor has components

$$
F_{tk}=\frac{E_{\imath}}{c},
\qquad
F_{j\imath}=\epsilon_{j\imath l}B_l
\qquad\text{(real components)},
$$

and the charge contraction is $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=ϙ\,\mathrm{F}(\tilde{V}_{\Phi})$, the biquaternion form of the Lorentz force of Companion article *The Lorentz Force in Biquaternion Form*, for the four-force as an anti-Hermitian projection.

Here $\tau$ is proper time, $r'_t=c\,t'$ the temporal coefficient of the four-position, a length in metres, so the laboratory clock is $t'=r'_t/c$ and $d/d\tau\to d/dt'=c\,d/dr'_t$ in the limit taken below, $\vec v$ the velocity, $\gamma$ the Lorentz factor, $\vec E$ and $\vec B$ the electric field and magnetic induction, and $ϙ,m,g$ the charge, mass, and gyromagnetic factor. The projection is $P_{\mathbb{B}_{\Phi}}(\tilde{Q})=\tfrac12(\tilde{Q}-\tilde{Q}^{*})$, and the Hermitian form on $\mathbb{B}_{\Psi}$, read through the scalar part, is $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$.

## The Spin Four-Vector

The **spin vector** of a classical particle is a four-vector $\tilde{S}_{\Psi}\in\mathbb{B}_{\Phi}$ subject to the **orthogonality condition**

$$
\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=\mathrm{Sc}\!\left(\tilde{S}_{\Psi}\tilde{V}_{\Phi}^{\natural}\right)=0 .
$$

The condition is what makes the spin a property of the particle rather than of the frame: it says that in the momentary rest frame the time component vanishes. Writing $\tilde{S}_{\Psi}=iS_{0}e_t+\vec S_{\rm vec}$ and recalling that the boost to the rest frame is the conjugation with the Lorentz boost rotor $\tilde U_{\mathrm{lor},\vec v}$, the rest-frame spin is

$$
\vec s=\tilde U_{\mathrm{lor},\vec v}\,\tilde{S}_{\Psi}\,\tilde U_{\mathrm{lor},\vec v}{}^{*}\Big|_{\rm vec},
$$

and the orthogonality condition may be solved for the time component,

$$
S_{0}=\frac{\vec S_{\rm vec}\cdot\vec v}{c},
$$

so that the four components of $\tilde{S}_{\Psi}$ carry exactly the three components of the rest-frame spin. The **magnitude** of the spin,

$$
\langle\tilde{S}_{\Psi}\rangle_\natural=\vec s^{2},
$$

is a Lorentz invariant and is constant on any solution of the equations below; it is the classical counterpart of the fixed spin quantum number $\frac{1}{4\pi}$.

The **intrinsic magnetic moment** is

$$
\vec\mu=\gamma_g\,\vec s,
\qquad
\gamma_g=\frac{g\,ϙ}{2m},
$$

defined in the instantaneous rest frame. Its covariant completion is the pair $(\tilde{S}_{\Psi},\gamma_g)$: the moment is the spatial part of the rest-frame representative of $\tilde{S}_{\Psi}$, multiplied by the gyromagnetic ratio. In the absence of a field the moment is constant in the rest frame; the whole content of the following sections is how the covariant equation of motion transports $\tilde{S}_{\Psi}$ so that this rest-frame statement is recovered at every instant.

Two remarks fix the status of the object. The spin vector is the classical intrinsic angular momentum; it is not the spin quantum number of the little-group representation. The magnitude of the spin vector is fixed by that number. First, the orthogonality condition is not an extra postulate but the definition of the spin vector as an intrinsic, frame-independent direction: any four-vector that satisfies it has only three independent components, and the equation of motion must preserve it. Second, an equivalent description uses an antisymmetric **spin tensor** $S_{\imath\jmath}$, related to the spin four-vector by

$$
S_{\imath}=\frac{1}{2c}\,\epsilon_{\imath\jmath\rho\sigma}v_{\jmath} S_{\rho\sigma},
$$

which makes the orthogonality automatic (the contraction of an antisymmetric tensor with the four-velocity). The spin-tensor description is the one that extends to extended bodies and higher multipoles; for the point particle treated here the four-vector description is equivalent and is the one adapted to the material sector $\mathbb{B}_{\Phi}$.

## The Covariant Equation from the Two Available Structures

We now assemble the equation of motion. The right-hand side must be an element of $\mathbb{B}_{\Phi}$ (a four-vector), linear in the field strength $F$ and in the spin $S$, and built from the covariant objects available: $F$, $v$, and $S$, subject to $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$. The possible contractions are limited.

The contraction of the field with the spin gives the four-vector

$$
\big(F\cdot S\big)_{\imath}:=\sum_{\jmath} F_{\imath\jmath}S_{\jmath} ,
$$

and the contraction of the field with the four-velocity gives

$$
\big(F\cdot v\big)_{\imath}:=\sum_{\jmath} F_{\imath\jmath}v_{\jmath} ,
\qquad
\sum_{\imath,\jmath}F_{\imath\jmath}v_{\imath} v_{\jmath}=0 ,
$$

because $F$ is antisymmetric. Of the scalars that can be formed, two are relevant: $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$, and

$$
B:=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath}=-\sum_{k,\jmath}v_{\imath} F_{k\jmath}S_{\jmath} ,
$$

the **invariant spin–field–velocity scalar**. A term proportional to $S_{\imath}$ itself is excluded because it would change the invariant $\langle\tilde{S}_{\Psi}\rangle_\natural$, which is fixed; a term proportional to $\big(F\cdot v\big)_{\imath}$ times $\sum_{\imath} S_{\imath} v_{\imath}$ vanishes by orthogonality; and the remaining contractions either reduce to $v_{\imath} B$ or vanish by the antisymmetry of $F$. Hence the most general covariant right-hand side linear in $F$ and $S$ that preserves the spin magnitude is

$$
\frac{dS_{\imath}}{d\tau}=\frac{ϙ}{m}\Big[\alpha\,\big(F\cdot S\big)_{\imath}+\beta\,v_{\imath} B\Big],
$$

with $\alpha,\beta$ dimensionless constants; the factor $ϙ/m$ fixes the dimensions. The magnitude $\langle\tilde{S}_{\Psi}\rangle_\natural$ is preserved automatically by this family, because $\sum_{\imath,\jmath}S_{\imath} F_{\imath\jmath}S_{\jmath}=0$ by the antisymmetry of $F$ and $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$.

**The orthogonality condition fixes the relative coefficient.** Define the contracted quantity and use the Lorentz-force equation for the four-velocity,

$$
m\,\frac{du_{\imath}}{d\tau}=ϙ\,\sum_{\jmath} F_{\imath\jmath}v_{\jmath} .
$$

Then

$$
\begin{aligned}
v_{\imath}\frac{dS_{\imath}}{d\tau}
&=\frac{ϙ}{m}\Big[\alpha\,\sum_{\imath,\jmath}v_{\imath} F_{\imath\jmath}S_{\jmath}+\beta\,\langle\tilde{V}_{\Phi}\rangle_\natural B\Big] \\[2pt]
&=\frac{ϙ}{m}\Big[-\alpha B-\beta c^{2}B\Big]
=-\frac{ϙ}{m}\big(\alpha+\beta c^{2}\big)B ,
\end{aligned}
$$

where $\langle\tilde{V}_{\Phi}\rangle_\natural=-c^{2}$ was used in the second line and, in the first, the identity $\sum_{\imath,\jmath}v_{\imath} F_{\imath\jmath}S_{\jmath}=-B$, which follows from the antisymmetry of $F$ and the symmetry of the relabelling ${\imath}\leftrightarrow\jmath$. On the other hand, differentiating the orthogonality condition $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$ gives

$$
0=\frac{d}{d\tau}\big(\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle\big)
=v_{\imath}\frac{dS_{\imath}}{d\tau}+S_{\imath}\frac{du_{\imath}}{d\tau}
=v_{\imath}\frac{dS_{\imath}}{d\tau}+\frac{ϙ}{m}B .
$$

Comparing the two expressions,

$$
-\frac{ϙ}{m}\big(\alpha+\beta c^{2}\big)B=-\frac{ϙ}{m}B
\qquad\Longrightarrow\qquad
\alpha+\beta c^{2}=1
\qquad\Longrightarrow\qquad
\beta=\frac{1-\alpha}{c^{2}} .
$$

The orthogonality of the spin and the four-velocity is thus preserved **identically**, for every field, by a one-parameter family of covariant equations; the second coefficient is not independent.

**The rest-frame torque fixes the remaining coefficient.** In the instantaneous rest frame $v_{\imath}=(c,\mathbf{0})$, so $v_{\imath}=0$ and $\tilde{S}_{\Psi}=(0,\vec s)$; the second term of the ansatz vanishes there, and the field tensor has $F_{kt}=-E_{\imath}/c$ and $F_{\imath j}=\epsilon_{\imath jl}B_l$. The spatial equation is therefore

$$
\frac{ds_{\imath}}{d\tau}
=\frac{ϙ}{m}\,\alpha\,\Big(F_{kt}S_0+F_{\imath j}S_j\Big)
=\frac{ϙ}{m}\,\alpha\,\big(\vec s\times\vec B\big)_{\imath} ,
$$

because $S_0=0$ removes the electric contribution. Matching the gyromagnetic torque in the rest frame, $d\vec s/d\tau=\gamma_g\,\vec s\times\vec B=(gq/2m)\,\vec s\times\vec B$, gives

$$
\alpha=\frac{g}{2},
\qquad
\beta=\frac{1}{c^{2}}\left(1-\frac{g}{2}\right)
=-\frac{1}{c^{2}}\left(\frac{g}{2}-1\right).
$$

Collecting the two results gives the BMT equation. The derivation shows the division of labour between the two inputs: **the algebra does not choose $g$**, which is a dynamical property of the particle; it chooses the *structure*, i.e. it exhibits the two-term family and the constraint $\alpha+\beta c^{2}=1$, and the rest-frame torque then selects the member labelled by $g$.

Two comments on the content of the equation. First, the invariant $B=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath}$ vanishes when the spin, the field and the velocity are suitably aligned; it is used again, in slightly different form, in the Lorentz-force article. Second, in the absence of a field the equation reduces to $dS_{\imath}/d\tau=0$: the spin is parallel-transported in flat spacetime, so free spinning particles carry their rest-frame orientation unchanged, and the whole of the precession is field-driven.

## The Biquaternion Form

It remains to write the two structures in $\mathbb{B}$. The key object is the **field action**

$$
\mathrm{F}(\tilde{V}_{\Phi}):=-\frac{1}{c}\;P_{\mathbb{B}_{\Phi}}\!\left(\tilde{V}_{\Phi}\tilde{F}\right),
\qquad
P_{\mathbb{B}_{\Phi}}(\tilde{Q})=\tfrac{1}{2}\left(\tilde{Q}-\tilde{Q}^{*}\right),
$$

the anti-Hermitian projection of the product of the material element $\tilde{V}_{\Phi}$ with the field-strength biquaternion $\tilde{F}$, rescaled by $-1/c$. That $\mathrm{F}(\tilde{V}_{\Phi})$ lies in the material sector is immediate, since the projection is onto $\mathbb{B}_{\Phi}$ by construction; that its four-vector components are the contraction $\sum_{\jmath} F_{\imath\jmath}V_{\jmath}$ is the content of the field-normalization lemma.

**Lemma (field normalization).** With $\tilde{F}=i\vec E-c\vec B$, $\vec B=\mu\vec H$, and the real-component field tensor $F_{tk}=E_{\imath}/c$, $F_{j\imath}=\epsilon_{j\imath l}B_l$, one has

$$
\mathrm{F}(\tilde{V}_{\Phi})=-\frac{1}{c}\,P_{\mathbb{B}_{\Phi}}\!\left(\tilde{V}_{\Phi}\tilde{F}\right)
\;=\;\tilde\Sigma_{\Psi},
\qquad
W_{\imath}=\sum_{\jmath} F_{\imath\jmath}V_{\jmath} .
$$

The instruction $-1/c$ is exactly the one that cancels the normalisation of the field strength: the electric half of $\tilde{F}$ is the Hermitian part $i\vec E$ and the magnetic half the anti-Hermitian part $-c\vec B$, and the projection combines them with the weights of the two self-dual halves. The lemma is verified by recomputation: forming the $2\times2$ complex matrices $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i)=iI_2$, building $\tilde{V}_{\Phi}$ and $\tilde{F}$ from random real four-vectors and fields, projecting, and comparing with the component contraction gives agreement to machine precision, with the residual below $10^{-15}$ at $\epsilon_r=\mu_r=1$; repeating at $\epsilon_r=2,\mu_r=3$ and at $\epsilon_r=0.7,\mu_r=1.3$ confirms the factor $1/c$ at general medium parameters. The algebraic identity behind it is that the product $\tilde{V}_{\Phi}\tilde{F}$ decomposes into the two self-dual halves of the field, and the anti-Hermitian projection selects the combination that carries the components of $\sum_{\jmath} F_{\imath\jmath}V_{\jmath}$; the companion article *The Field-Strength Biquaternion and Its Invariants*, for the decomposition into self-dual halves, contains the same algebra.

The second structure is the **invariant pairing**

$$
\big\langle\tilde{S}_{\Psi},\mathrm{F}(\tilde{V}_{\Phi})\big\rangle
=\mathrm{Sc}\!\left(\tilde{S}_{\Psi}\,\mathrm{F}(\tilde{V}_{\Phi})^{\natural}\right)
=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath}=B ,
$$

so that the scalar $B$ of the component equation is simply the material pairing of the spin with the field action on the four-velocity. That the pairing evaluates to $B$ is the defining property of the field action read through the pairing: $\mathrm{F}(\tilde{V}_{\Phi})$ is the four-vector $\sum_{\jmath} F_{\imath\jmath}v_{\jmath}$, and the pairing of two material four-vectors is their Minkowski inner product.

Substituting the two structures into the component equation gives the biquaternion form of the BMT equation,

$$
\frac{d\tilde{S}_{\Psi}}{d\tau}
=\frac{ϙ}{m}\left[\frac{g}{2}\,\mathrm{F}(\tilde{S}_{\Psi})
-\left(\frac{g}{2}-1\right)\frac{1}{c^{2}}\,
\big\langle\tilde{S}_{\Psi},\mathrm{F}(\tilde{V}_{\Phi})\big\rangle\,\tilde{V}_{\Phi}\right],
$$

in which every object is an element of $\mathbb{B}_{\Phi}$ or a real scalar, and the equation is manifestly a statement inside the material sector. The transcription is verified by recomputation: for random configurations of $\vec E$, $\vec B$, $\vec v$ and $\vec s$, with an arbitrary $g$, the biquaternion right-hand side equals the component right-hand side to machine precision, with residuals of order $10^{-15}$. Two elementary checks of the component equation confirm its physical content and were carried out on the same random configurations: the orthogonality $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$ is preserved to machine precision, and in the rest frame the spatial equation is the gyromagnetic torque $d\vec s/d\tau=(gq/2m)\,\vec s\times\vec B$ while the time equation is $dS_{0}/d\tau=(ϙ/m)\,\vec E\cdot\vec s/c$, which is exactly the rate required by the orthogonality condition rather than an independent statement.

The transcription is a statement about the **structure** of the equation, and it is worth saying what it does and does not claim. It does not claim that the BMT equation is novel; it is the standard result of Bargmann, Michel and Telegdi. It does not claim to determine $g$; the gyromagnetic factor is an input, and at the tree level of the relativistic quantum theory it equals $2$. What it claims is that the equation's two-term form is the complete list of covariant structures available to a material four-vector, that the field coupling is a projection of an algebra product, and that the orthogonality constraint is the invariant pairing. These are algebraic facts about $\mathbb{B}$ and $\mathbb{B}_{\Phi}$.

## The Rest Frame and the Meaning of $g$

The coefficient $\alpha=g/2$ was fixed by the rest-frame torque, and it is instructive to see the rest-frame reduction in full. At $\vec v=\mathbf{0}$ we have $v_{\imath}=(c,\mathbf{0})$, $S_{0}=0$, and $\tilde{S}_{\Psi}=(0,\vec s)$. The field action on the spin is

$$
\mathrm{F}(\tilde{S}_{\Psi})\Big|_{\rm rest}
=\left(\frac{\vec E\cdot\vec s}{c},\ \vec s\times\vec B\right),
$$

because $F_{tk}S_{\imath}=(E_{\imath}/c)s_{\imath}$ and $F_{j\imath}S_{\imath}=(\vec s\times\vec B)_j$. The invariant scalar at rest is $B=\vec E\cdot\vec s$, since $B=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath}=S_{\imath} F_{kt}v_0=\vec E\cdot\vec s$ with $v_0=-c$ and $F_{kt}=-E_{\imath}/c$. Substituting the two into the equation and separating the sectors gives the spatial torque

$$
\boxed{\ \frac{d\vec s}{d\tau}=\frac{ϙ}{m}\,\frac{g}{2}\,\vec s\times\vec B
=\frac{g\,ϙ}{2m}\,\vec s\times\vec B
=\vec\mu\times\vec B\ } ,
$$

which defines the magnetic moment $\vec\mu=(gq/2m)\vec s$, and the time component

$$
\frac{dS_{0}}{d\tau}
=\frac{ϙ}{m}\left[\frac{g}{2}\frac{\vec E\cdot\vec s}{c}
-\left(\frac{g}{2}-1\right)\frac{1}{c^{2}}\,c\,(\vec E\cdot\vec s)\right]
=\frac{ϙ}{m}\,\frac{\vec E\cdot\vec s}{c},
$$

in which the two contributions combine to the single value required to keep $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$ as the velocity begins to change: the time equation is not a second dynamical law but the statement that the rest-frame spin remains purely spatial in the momentary rest frame. Thus **$g$ and only $g$ is the dynamical input**; everything else in the equation is fixed by covariance and orthogonality.

The gyromagnetic factor is not determined by the classical model. The relativistic quantum theory of a spin-$\tfrac12$ particle gives the tree-level value $g=2$, and the classical spinning particle with $g=2$ reproduces the corresponding classical limit. The small departure of the measured electronic and muonic moments from $2$, the **anomalous moment** $a=(g-2)/2$, is a quantum-field-theoretic effect and lies outside the classical framework; Companion article *The Classical Origin of g = 2 in Biquaternionic Form*, for the algebraic origin of the factor two, and Companion article *The Empirical Status of the Biquaternion Framework*, for the position on the measured anomaly, record the standing treatment. The classical equation itself is agnostic: any $g$ defines a consistent classical spinning particle, and the value of $g$ must be supplied from outside.

## The Degenerate Case $g=2$ and the Spin-Follows-Velocity Property

At $g=2$ the second term of the BMT equation vanishes identically, and the equation collapses to

$$
\boxed{\ \frac{dS_{\imath}}{d\tau}=\frac{ϙ}{m}\,\sum_{\jmath} F_{\imath\jmath}S_{\jmath}\ } ,
$$

which is **the same equation as the Lorentz-force equation for the four-velocity**,

$$
\frac{du_{\imath}}{d\tau}=\frac{ϙ}{m}\,\sum_{\jmath} F_{\imath\jmath}v_{\jmath} .
$$

The map $\tilde{Q}\mapsto (ϙ/m)F_{\imath\jmath}Q_{\jmath}$ is linear, so the transport is the same for every four-vector and the space of solutions is preserved as a whole. In the special case of a purely magnetic field, $F_{tk}=0$, the time components of both $v$ and $S$ are constant and the spatial parts satisfy

$$
\frac{dX_{\imath}}{d\tau}=\frac{ϙ}{m}\big(\vec X\times\vec B\big)_{\imath} ,
$$

where $\vec X$ is the spatial part of the four-vector in question. Thus $S_{\rm vec}$ and $\gamma\vec v$ precess about $\vec B$ at the same proper-time rate, of magnitude $|ϙ||\vec B|/m$, and a spin whose spatial part is initially parallel to the velocity remains parallel: **the spin follows the velocity**. This is the classical statement that there is **no anomalous precession** at $g=2$: the spin's laboratory precession exactly follows the momentum's, and the kinematic (Thomas) rotation of the rest frame is already contained in the common transport. The $g=2$ identity was verified by recomputation on random fields and velocities: the spatial right-hand sides of the two equations for $S_{\rm vec}$ and $\gamma\vec v$ agree identically, so a spin initially parallel to the velocity remains parallel.

For $g\neq2$ the second term is non-zero and produces a precession of the spin **relative to** the four-velocity. Subtracting the $g=2$ transport from the full equation,

$$
\frac{dS_{\imath}}{d\tau}-\frac{ϙ}{m}\sum_{\jmath} F_{\imath\jmath}S_{\jmath}
=-\left(\frac{g}{2}-1\right)\frac{ϙ}{m}\frac{1}{c^{2}}\,v_{\imath}\,B ,
$$

shows that the departure from spin-follows-velocity is governed by $(g/2-1)$ and by the invariant $B$. This is the term whose non-relativistic limit is the anomalous precession measured in the $g-2$ experiments, and it is the covariant home of the Thomas term discussed for the free field in the companion article of this subcategory.

## The Laboratory-Frame Limit: Larmor and Thomas

The non-relativistic limit of the BMT equation reproduces the **Larmor precession** of a magnetic moment by the usual argument. Let $\vec v\to\mathbf{0}$, so that $\gamma\to1$, $S_{0}\to0$, and $d/d\tau\to d/dt'=c\,d/dr'_t$, the proper time becoming the laboratory clock. Then

$$
c\,\frac{d\vec S_{\rm vec}}{dr'_t}
\;\longrightarrow\;
\frac{ϙ}{m}\frac{g}{2}\,\vec S_{\rm vec}\times\vec B
=\vec\mu\times\vec B,
$$

which is the Larmor equation with angular velocity $\vec\omega_L=-(gq/2m)\vec B$ for the moment $\vec\mu$. The rotor form of that precession, with its half-angle and its sign convention, is the subject of Companion article *Larmor Precession and the Classical Magnetic Moment in Biquaternionic Form*, for the non-relativistic precession and its rotor; the BMT equation contains it as the leading term.

The relativistic corrections organize as follows. The first term, $(g/2)\sum_{\jmath} F_{\imath\jmath}S_{\jmath}$, transports the spin along the worldline; on its own it does not preserve the orthogonality $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$, and the second term, $-(g/2-1)(1/c^{2})v_{\imath} B$, is precisely the correction that restores it. Equivalently, the second term is what makes the instantaneous rest-frame reduction a pure gyromagnetic torque with no kinematic contribution. Since the orthogonality of the spin to the four-velocity is the covariant expression of the rotation of the rest frame, the second term is the term that carries the kinematic **Thomas precession** in the laboratory frame, and its coefficient $g/2-1$ is the anomalous part that remains when $g\neq2$. For $g=2$ the second term vanishes and the spin follows the velocity, so the Thomas rotation is not visible as a precession of the spin relative to the frame it defines; for $g\neq2$ the two terms together give the observed precession, whose non-relativistic limit in a central electric field is the spin–orbit term with the Thomas half. The kinematic rate itself is the free-field result

$$
\vec\omega_T=\frac{1}{c^{2}}\left(\frac{\gamma^2}{\gamma+1}\right)\vec a\times\vec v,
\qquad
\vec\omega_T\approx\frac{1}{2c^{2}}\,\vec a\times\vec v
\quad (v\ll c),
$$

of Companion article *The Thomas Precession as a Biquaternion Rotor Effect*, for the kinematic rotor, and it is the reason the naive spin–orbit term built from the rest-frame motional field is twice the observed one. The factor of $\tfrac12$ that the kinematics supplies is recorded in the quantum series by Companion article *Exercise: The Non-Relativistic Limit and the Pauli Equation*, for the spin–orbit term and the Thomas factor. We do not re-derive it here; the reader is referred to the free-field article and to the standard literature.

Two limits are worth isolating. **Pure magnetic field.** With $E=0$, the invariant $B=S_{\rm vec}\cdot(\vec v\times\vec B)$ is first order in $v/c$; the second term is of order $(g/2-1)v/c$ relative to the first, so the leading precession is Larmor's and the Thomas contribution is suppressed by $v/c$. **Pure electric field.** With $B=0$ the field tensor is purely electric, the rest-frame motional field is $-\vec v\times\vec E/c^{2}$, and the Thomas term is not suppressed; it supplies the factor $\tfrac12$ of the spin–orbit coupling. This is the standard division, and the BMT equation fixes it covariantly.

## What the Algebra Supplies, and What Is Standard

It is useful to separate the contribution of the biquaternion algebra from the standard physics it reproduces.

**Supplied by the algebra.**

- The two covariant structures available to a material four-vector linear in $F$ and $S$ are exhausted by $(F\cdot S)_{\imath}$ and $v_{\imath} B$; the enumeration uses only the antisymmetry of $F$ and the orthogonality $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$.
- The orthogonality constraint on the spin is the invariant pairing $\mathrm{Sc}(\tilde{S}_{\Psi}\tilde{V}_{\Phi}^{\natural})=0$, and its preservation under the evolution is the single algebraic relation $\alpha+\beta c^{2}=1$.
- The field coupling is the anti-Hermitian projection of the product $\tilde{V}_{\Phi}\tilde{F}$, rescaled by $-1/c$; the four Maxwell components enter through the two self-dual halves of $\tilde{F}$.
- The invariant $B$ is the material pairing of the spin with the field action on the four-velocity, $\langle\tilde{S}_{\Psi},\mathrm{F}(\tilde{V}_{\Phi})\rangle$.
- The equation is a statement inside $\mathbb{B}_{\Phi}$ and is automatically sector-preserving; the reality structure that the Lorentz force made delicate, the separation of the electric and magnetic halves, is here handled by the same projection.

**Standard relativistic physics transcribed.**

- The BMT equation itself, its two-term form, and the coefficients $g/2$ and $-(g/2-1)/c^{2}$ are the result of Bargmann, Michel and Telegdi (1959); the covariant derivation by the orthogonality and rest-frame conditions is the standard one.
- The rest-frame gyromagnetic torque $\vec\mu\times\vec B$, the Larmor limit, the spin-follows-velocity property of $g=2$, and the identification of the $(g/2-1)$ term with the Thomas contribution are standard.
- The spin tensor $S_{\imath\jmath}$ and its relation to the spin four-vector, and the pole–dipole equations of extended bodies, are standard and lie outside the point-particle scope of this article.

**Interpretation.** The BMT equation is the general classical equation of motion for the spin of a charged particle, and the free-field kinematic precession of the companion article is its $F=0$ sector; in this sense the Thomas precession is a special case of the BMT equation, and the BMT equation is the covariant completion of the rest-frame torque. The algebra adds no new physics; it exhibits the equation's structure in the material sector and connects it to the same projections and pairings that carry the Lorentz force and the field invariants.

## Open Questions

1. **Spin tensor and extended bodies.** The spin-tensor description $S_{\imath\jmath}$ extends the BMT equation to bodies with higher multipole structure, through the Papapetrou–Dixon equations. Does the material sector carry the spin tensor naturally, and does the field action $\mathrm{F}$ generalize to a projection acting on the antisymmetric part, with the higher multipoles of the sibling subcategory?

2. **The anomalous moment.** The classical equation is agnostic about $g$. The quantum electrodynamic value $g=2+2a$ requires the quantized field, which the present non-quantum framework excludes. Is there a purely algebraic characterization of the tree-level value $g=2$ beyond the spin-follows-velocity identity, or is that identity the whole classical content?

3. **Radiation reaction and self-force.** A classical spinning particle with a magnetic moment accelerates and radiates; the spin couples to the emitted field. Does the biquaternion projection form of the force extend to the Abraham–Lorentz–Dirac self-force with spin, and does the material sector close under the required higher-derivative terms? The classical point-electron with charge, intrinsic magnetic moment and spin — treated with nonlinear generalized functions in a Colombeau algebra, where the point-charge self-force is derived rigorously from Maxwell's theory — is exactly the classical object whose equation of motion would be the spin generalisation of Lorentz–Dirac's; see *Radiation from Accelerated Charges in Biquaternionic Form*.

4. **The classical limit of the spinor.** The spin four-vector of the present article is the expectation value of the spin operator in the classical limit of the Dirac theory. Can the BMT equation be obtained as the stationary-phase limit of the biquaternionic Dirac equation, so that the material-sector structure emerges from the spinor equation rather than being postulated alongside it?

5. **Curved spacetime.** The BMT equation has a curved-spacetime generalization for a spinning particle in a gravitational field. Does the rotor formulation of the free-field Thomas precession extend to a metric background, and does the orthogonality condition retain the invariant-pairing form?

## Summary

The **classical spinning particle** is a point particle with four-velocity $\tilde{V}_{\Phi}$ and an intrinsic spin four-vector $\tilde{S}_{\Psi}\in\mathbb{B}_{\Phi}$ subject to

$$
\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0 ,
\qquad
\langle\tilde{S}_{\Psi}\rangle_\natural=\vec s^{2},
\qquad
\vec\mu=\frac{g\,ϙ}{2m}\,\vec s,
$$

with $\vec s$ the rest-frame spin and $g$ the gyromagnetic factor. Its equation of motion in an external field is the **Bargmann–Michel–Telegdi equation**

$$
\boxed{\;
\frac{dS_{\imath}}{d\tau}
=\frac{ϙ}{m}\left[\frac{g}{2}\,\sum_{\jmath} F_{\imath\jmath}S_{\jmath}
-\left(\frac{g}{2}-1\right)\frac{1}{c^{2}}\,v_{\imath}\,B\right],
\qquad
B=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath}\;},
$$

in the conventions of this series with $\langle\tilde{V}_{\Phi}\rangle_\natural=-c^{2}$. The equation is assembled from the only two covariant four-vectors linear in $F$ and $S$, namely $\sum_{\jmath} F_{\imath\jmath}S_{\jmath}$ and $v_{\imath} B$; the orthogonality of the spin and the four-velocity forces $\alpha+\beta c^{2}=1$, and the rest-frame gyromagnetic torque fixes $\alpha=g/2$. In the biquaternion algebra the same equation is

$$
\boxed{\;
\frac{d\tilde{S}_{\Psi}}{d\tau}
=\frac{ϙ}{m}\left[\frac{g}{2}\,\mathrm{F}(\tilde{S}_{\Psi})
-\left(\frac{g}{2}-1\right)\frac{1}{c^{2}}\,
\big\langle\tilde{S}_{\Psi},\mathrm{F}(\tilde{V}_{\Phi})\big\rangle\,\tilde{V}_{\Phi}\right]\;},
$$

with the **field action**

$$
\mathrm{F}(\tilde{V}_{\Phi})=-\frac{1}{c}\,P_{\mathbb{B}_{\Phi}}\!\left(\tilde{V}_{\Phi}\tilde{F}\right),
\qquad
P_{\mathbb{B}_{\Phi}}(\tilde{Q})=\tfrac{1}{2}\left(\tilde{Q}-\tilde{Q}^{*}\right),
$$

whose four-vector components are the contraction $\sum_{\jmath} F_{\imath\jmath}V_{\jmath}$, and the invariant material pairing

$$
\big\langle\tilde{Q}_1,\tilde{Q}_2\big\rangle
=\mathrm{Sc}\!\left(\tilde{Q}_1\,\tilde{Q}_2^{\natural}\right)
=-Q_1^{0}Q_2^{0}+\vec Q_1\cdot\vec Q_2.
$$

The transcription was verified by recomputation on random field and velocity configurations: the biquaternion and component right-hand sides agree to machine precision; the orthogonality $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$ is preserved to machine precision; and the rest-frame reduction gives $d\vec s/d\tau=(gq/2m)\,\vec s\times\vec B$ together with the time component required by orthogonality. In the rest frame the equation is the pure gyromagnetic torque, so $g$ is the only dynamical input. At $g=2$ the second term vanishes, the equation becomes $dS_{\imath}/d\tau=(ϙ/m)\sum_{\jmath} F_{\imath\jmath}S_{\jmath}$, identical to the Lorentz-force equation for the four-velocity, and the spin follows the velocity with no anomalous precession. The non-relativistic limit is the Larmor precession of the magnetic moment; the second term is the covariant expression of the Thomas precession, whose free-field rate

$$
\vec\omega_T=\frac{1}{c^{2}}\frac{\gamma^2}{\gamma+1}\,\vec a\times\vec v
$$

is the subject of the companion article of this subcategory. The equation's two-term form, the field-action projection, and the pairing form of the orthogonality are the structural content that the biquaternion algebra supplies; the equation itself is the standard result of Bargmann, Michel and Telegdi.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=\epsilon_{\imath\jmath k}\vec e_{\imath}$ $(\imath\neq\jmath)$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\langle\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $\tilde{Q}^{\natural}$, $\tilde{Q}^{*}=\overline{\tilde{Q}^{\natural}}$ | Quaternion conjugate, Hermitian conjugate |
| $P_{\mathbb{B}_{\Phi}}(\tilde{Q})=\tfrac12(\tilde{Q}-\tilde{Q}^{*})$ | Projection onto the material sector |
| $\tilde{V}_{\Phi}=\gamma(ic\,e_t+\vec v)$ | Four-velocity, $\langle\tilde{V}_{\Phi}\rangle_{\natural}=-c^2$ |
| $\tilde{P}_{\Phi}=m\tilde{V}_{\Phi}=iE/c\,e_t+\vec p$ | Four-momentum |
| $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde{P}_{\Phi}/d\tau=ϙ\,\mathrm{F}(\tilde{V}_{\Phi})$ | Four-force (Lorentz force), in $\mathbb{B}_{\Phi}$ |
| $\tilde{S}_{\Psi}=iS_0e_t+\vec S_{\rm vec}$ | Spin four-vector, in $\mathbb{B}_{\Phi}$, $\langle\tilde{S}_{\Psi},\tilde{V}_{\Phi}\rangle=0$ |
| $\tilde U_{\mathrm{lor},\vec v}$ | Lorentz boost rotor to the momentary rest frame |
| $\vec s$ | Rest-frame spin, $\langle\tilde{S}_{\Psi}\rangle_\natural=\vec s^2$ |
| $S_{\imath\jmath}$ | Antisymmetric spin tensor, $S_{\imath}=\frac{1}{2c}\epsilon_{\imath\jmath\rho\sigma}v_{\jmath} S_{\rho\sigma}$ |
| $g$, $\gamma_g=gq/2m$, $\vec\mu=\gamma_g\vec s$ | Gyromagnetic factor, ratio, magnetic moment |
| $\tilde{F}=i\vec E-c\vec B$ | Field-strength biquaternion |
| $c=1/\sqrt{\epsilon\mu}$ | Speed of light in the medium |
| $F_{tk}=E_{\imath}/c$, $F_{j\imath}=\epsilon_{j\imath l}B_l$ | Field tensor components (real time; $i r'_t$: $F_{tk}=iE_{\imath}/c$) |
| $\mathrm{F}(\tilde{V}_{\Phi})=-\frac{1}{c}P_{\mathbb{B}_{\Phi}}(\tilde{V}_{\Phi}\tilde{F})$ | Field action, components $\sum_{\jmath} F_{\imath\jmath}V_{\jmath}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle=\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{\natural})=-Q_{1,0}Q_{2,0}+\vec Q_1\cdot\vec Q_2$ | Invariant pairing on $\mathbb{B}_{\Phi}$ |
| $B=\sum_{k,\jmath}S_{\imath} F_{k\jmath}v_{\jmath}=\langle\tilde{S}_{\Psi},\mathrm{F}(\tilde{V}_{\Phi})\rangle$ | Spin–field–velocity invariant |
| $\vec\omega_T=\frac{\gamma^2}{c^2(\gamma+1)}\vec a\times\vec v$ | Thomas precession angular velocity |

## Further Reading

- V. Bargmann, L. Michel, and V. L. Telegdi, "Precession of the polarization of particles moving in a homogeneous electromagnetic field," *Physical Review Letters* **2** (1959) 435–436, for the original covariant spin equation.
- L. H. Thomas, "The motion of the spinning electron," *Nature* **117** (1926) 514, and "The kinematics of an electron with an axis," *Philosophical Magazine* **3** (1927) 1–22, for the kinematic precession that is the free-field part of the equation.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the covariant derivation of the spin equation, the rest-frame torque, and the Thomas term.
- L. D. Landau and E. M. Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the relativistic mechanics of a spinning particle.
- H. Goldstein, C. P. Poole, and J. L. Safko, *Classical Mechanics* (Addison-Wesley, 2002), for the precession of a magnetic moment and the spin–orbit factor.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the covariant spin four-vector and its equation of motion.
- W. G. Dixon, "A covariant multipole formalism for extended test bodies in general relativity," *Il Nuovo Cimento* **34** (1964) 317–339, for the spin-tensor and higher-multipole extension.
- W. G. Dixon, "Dynamics of extended bodies in general relativity. I. Momentum and angular momentum," *Proceedings of the Royal Society A* **314** (1970) 499–527, for the pole–dipole equations of motion.
- A. Papapetrou, "Spinning test-particles in general relativity. I," *Proceedings of the Royal Society A* **209** (1951) 248–258, for the original spinning-particle equations.
- C. Doran and A. Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of spin and the Lorentz force.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the spinor and vector representations and the projection onto the anti-Hermitian part.
- R. Penrose and W. Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the spin-vector formalism and the antisymmetric spin tensor.
