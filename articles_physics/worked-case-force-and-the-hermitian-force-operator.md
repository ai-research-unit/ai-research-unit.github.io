# __Worked Case: The Force and the Hermitian Force Operator__

## Introduction

This is the ninth worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the four-force and its Hermitian reading:

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=i f'_t e_t+\vec f_\Phi\in\mathbb{B}_\Phi,
\qquad
i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-f'_t e_t+i\vec f_\Phi\in\mathbb{B}_\Psi .
$$

The worked instance is the inhomogeneous magnetic gradient of the Stern–Gerlach geometry. In that geometry the beam crosses the field region perpendicular to the gradient at constant speed, so the mechanical power vanishes and $f'_t=0$; the material element is the spatial force $F_z\vec e_z$, and its reading is the Hermitian force operator $\tilde F_3=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)\tilde S_{\Psi,3}$ of the Stern–Gerlach article.

The material side is the four-force: the proper-time derivative of the four-momentum, its orthogonality to the four-momentum, its spacelike causal type in the static geometry, and the transverse acceleration that produces the two deflections. The informational side is the Hermitian force operator: its spectrum, its spectral decomposition into the two spin idempotents, its expectation value, the Born weights of the two outcomes, and the reduction over the position that erases the transverse coherence. The case shows that the two deflections are the two eigenvalues of the operator and that the beam intensities are the Born weights of the state.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The reading of the material element $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ is $+i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$; the material counterpart of the Hermitian four-force is $-i$ times it. The four-force component form, its anti-Hermiticity and the orthogonality $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde P_\Phi^\natural+\tilde P_\Phi\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^\natural=0$ are those of *The Lorentz Force in Biquaternion Form*. The field coupling, the force operator, the spectral decomposition, the Born weights and the reduction over the position are those of *The Stern–Gerlach Experiment in Biquaternionic Form*. The state and the Born weight are those of *States, Observables and the Born Weight* and [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html); the spin observable and its scale $s$ are those of [Worked Case: The Spin Observable and the Rotation Generator](worked-case-spin-observable-and-rotation-generator.html).

## The Pair and Its Two Forms

**The material element.** The four-force is the proper-time derivative of the material four-momentum,

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=\frac{d\tilde P_\Phi}{d\tau}
=i\,\frac{\gamma P_{\mathrm{mech}}}{c}\,e_t+\gamma\vec f
=i f'_t e_t+\vec f_\Phi ,
\qquad
f'_t=\frac{\gamma P_{\mathrm{mech}}}{c},\quad \vec f_\Phi=\gamma\vec f ,
$$

where $\vec f$ is the three-force, $P_{\mathrm{mech}}=\vec f\cdot\vec v$ the mechanical power and $\gamma$ the Lorentz factor; in the Original Planck units displayed by the corpus $c=1$ and the coefficients are dimensionless ratios. The element lies in $\mathbb{B}_\Phi$: its scalar coefficient is purely imaginary and its vector coefficients are real, so

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{*}=-\tilde{\mathcal F}_{\Phi,\mathrm{frc}},
\qquad
\tfrac12\bigl(\tilde{\mathcal F}_{\Phi,\mathrm{frc}}+\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{*}\bigr)=0 .
$$

Its quaternionic norm is

$$
N\bigl(\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\bigr)=\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{\natural}
=-f_t'^2+\lvert\vec f_\Phi\rvert^2 ,
$$

which is the invariant $\langle\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\rangle_\natural$ of *The Lorentz Force in Biquaternion Form*.

**The reading.** Multiplication by $i$ carries the four-force to the Hermitian four-force

$$
i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-f'_t e_t+i\vec f_\Phi\in\mathbb{B}_\Psi .
$$

Its trace is $-2f'_t$, its determinant is

$$
\det\mathsf M_2\bigl(i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\bigr)=f_t'^2-\lvert\vec f_\Phi\rvert^2=-N\bigl(\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\bigr),
$$

and its eigenvalues are the readings $-f'_t\pm\lvert\vec f_\Phi\rvert$ of the correspondence list. With $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ its matrix image is

$$
\mathsf M_2\bigl(i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\bigr)
=-f'_t I_2+\vec f_\Phi\cdot\boldsymbol\sigma .
$$

The switch reverses the quaternionic norm; reading the reading back returns the material element, $i(i\tilde{\mathcal F}_{\Phi,\mathrm{frc}})=-\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$, with the sign of the representative.

**The static magnetic gradient.** Let the field be $\vec B=B(r_z)\vec e_z$ with gradient $\partial B/\partial r_z$ along $\vec e_z$, and let the beam cross the field region along a direction perpendicular to the gradient at the constant speed $v$ used in the deflection formula. Then $\vec f\cdot\vec v=0$ and the mechanical power vanishes: $f'_t=0$. The four-force is purely spatial,

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=\vec f_\Phi ,
\qquad
N\bigl(\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\bigr)=\lvert\vec f_\Phi\rvert^2 .
$$

The force on an atom of spin $S_z$ is

$$
F_z=\gamma_{\mathrm{gyr}}\frac{\partial B}{\partial r_z}S_z ,
\qquad
S_z=\pm s,\quad s=\frac{1}{4\pi},
$$

with $\gamma_{\mathrm{gyr}}$ the gyromagnetic ratio. Put

$$
F_0\equiv\gamma_{\mathrm{gyr}}\frac{\partial B}{\partial r_z}\,s .
$$

At the spin-half scale the pair is

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=F_0\vec e_z\in\mathbb{B}_\Phi ,
\qquad
i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=F_0\,i\vec e_z=\tilde F_3\in\mathbb{B}_\Psi .
$$

The reading is exactly the force operator of the Stern–Gerlach article,

$$
\tilde F_3=\gamma_{\mathrm{gyr}}\frac{\partial B}{\partial r_z}\,\tilde S_{\Psi,3},
\qquad
\tilde S_{\Psi,3}=i s\vec e_z .
$$

**Two forms.** On the reading, $H(\tilde F_3)=F_0^2$, $N(\tilde F_3)=-F_0^2$ and $\det\mathsf M_2(\tilde F_3)=-F_0^2$. On the material element, $H(\tilde{\mathcal F}_{\Phi,\mathrm{frc}})=F_0^2$ and $N(\tilde{\mathcal F}_{\Phi,\mathrm{frc}})=F_0^2$. The switch reverses the quaternionic norm and leaves the Hermitian form unchanged. Because the bilinear form of a single material element is its quaternionic norm, $\langle\tilde{\mathcal F}_{\Phi,\mathrm{frc}},\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\rangle_\natural=F_0^2>0$: the static gradient force is spacelike — as any vector orthogonal to a timelike four-momentum must be.

## The Material Side: Four-Force, Orthogonality and the Deflection

**Anti-Hermiticity and causal type.** The four-force lies in the material sector under the star, and the whole content of the element is in its anti-Hermitian half. In the static transverse gradient its norm is $N=F_0^2>0$, so the four-force is spacelike: it changes the direction of the four-momentum and leaves its norm — the mass — fixed. This is the mass shell

$$
\langle\tilde P_\Phi\rangle_\natural=\tilde P_\Phi\tilde P_\Phi^\natural=-m^2 ,
$$

which the four-force preserves identically, as the orthogonality calculation below shows.

**Orthogonality to the four-momentum.** For $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=i f'_t e_t+\vec f_\Phi$ and $\tilde P_\Phi=iE e_t+\vec p_\Phi$,

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde P_\Phi^\natural+\tilde P_\Phi\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^\natural
=\bigl(-2Ef'_t+2\vec f_\Phi\cdot\vec p_\Phi\bigr)e_t ,
$$

the biquaternion form of the Minkowski orthogonality: the four-force is orthogonal to the four-momentum precisely when $Ef'_t=\vec f_\Phi\cdot\vec p_\Phi$. Differentiating the mass shell $\tilde P_\Phi\tilde P_\Phi^\natural=-m^2$ along the worldline gives the same condition. In the static transverse geometry $f'_t=0$, and the momentum is along the beam direction, perpendicular to $\vec e_z$: $\vec f_\Phi\cdot\vec p_\Phi=0$. The orthogonality holds term by term and the mass is conserved.

**The deflection.** The centre-of-mass acceleration is $a=F_z/m$, the time in the field region is $r'_t=L/v$, and the transverse displacement is

$$
\delta z=\frac12\,a\,{r'_t}^2=\frac{F_zL^2}{2mv^2} .
$$

With $F_z=\pm F_0$ the two displacements are

$$
\delta z_\pm=\pm\frac{F_0L^2}{2mv^2}
=\pm\frac{\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)L^2}{8\pi mv^2},
$$

and the separation of the two beams is

$$
\delta z_+-\delta z_-=\frac{F_0L^2}{mv^2}
=\frac{\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)L^2}{4\pi mv^2},
$$

which is the Stern–Gerlach article's $\pm\gamma_{\mathrm{gyr}}BL^2/(8\pi mzv^2)$ and $\gamma_{\mathrm{gyr}}BL^2/(4\pi mzv^2)$ for the linear gradient $\partial B/\partial r_z=B/z$.

**Lorentz action.** The four-force is a four-vector and transforms by rotor conjugation,

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\longmapsto\tilde U\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde U^{*},
\qquad
N\bigl(\tilde U\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde U^{*}\bigr)=N\bigl(\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\bigr),
$$

so its causal type and its norm are Lorentz invariant. The material sector therefore carries the force vector, its orthogonality to the momentum, its spacelike type, and the deflection it produces.

## The Informational Side: The Hermitian Force Operator

**Spectrum.** The reading is the Hermitian element

$$
\tilde F_3=F_0\,i\vec e_z,
\qquad
\tilde F_3^{*}=\tilde F_3,
\qquad
\tilde F_3^2=F_0^2 e_t .
$$

Its eigenvalues are $\pm F_0$, its trace is zero and its determinant is $-F_0^2$; the matrix image is

$$
\mathsf M_2\bigl(\tilde F_3\bigr)=F_0\sigma_z,
$$

with eigenvalues $\pm F_0$ and determinant $-F_0^2$. The spectrum is the two readings of the correspondence row at $f'_t=0$.

**Spectral decomposition.** The two outcomes are the two idempotents along the field axis,

$$
\tilde F_3=F_0\Bigl(\tilde\Pi_{\mathrm{id},+}(\vec e_z)-\tilde\Pi_{\mathrm{id},-}(\vec e_z)\Bigr),
\qquad
\tilde\Pi_{\mathrm{id},\pm}(\vec u)=\tfrac12\bigl(e_t\pm i\vec u\bigr),
$$

with $\tilde\Pi_{\mathrm{id},\pm}^2=\tilde\Pi_{\mathrm{id},\pm}$, $\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ and $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$. The number of terms is the number of beams, and the two eigenvalues are the two deflections. The decomposition is the spin decomposition of *The Stern–Gerlach Experiment in Biquaternionic Form* multiplied by the force scale $F_0$.

**Born weights.** For an incident state $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ the two intensities are

$$
p_\pm=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},\pm}(\vec e_z)\bigr)
=\tfrac12\bigl(1\pm(\vec s_\Psi)_z\bigr)
=\tfrac12\bigl(1\pm r_3\bigr),
\qquad
p_++p_-=1,
$$

and $p_\pm\ge0$ for every state with $\lvert\vec s_\Psi\rvert\le1$. They are the beam populations.

**Expectation value.** The expectation of the force operator is the spectrum-weighted difference of the weights,

$$
\langle\tilde F_3\rangle_\star
=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\tilde F_3\bigr)
=F_0(\vec s_\Psi)_z
=F_0 r_3
=F_0\bigl(p_+-p_-\bigr),
$$

so the expectation and the Born weights are two readings of one number.

**The beams and the loss of coherence.** The apparatus entangles the spin with the centre-of-mass coordinate, which lives in the material sector. Because the two spatial wavepackets are orthogonal, reducing over the position leaves

$$
\tilde{Ϛ}_{\Psi,\mathrm{spin}}=\tfrac12\bigl(e_t+i r_3\vec e_z\bigr)
=p_+\tilde\Pi_{\mathrm{id},+}(\vec e_z)+p_-\tilde\Pi_{\mathrm{id},-}(\vec e_z) .
$$

The difference between the state and this reduced state is the coherence

$$
\tilde{Ϛ}_\Psi-\tilde{Ϛ}_{\Psi,\mathrm{spin}}
=\tfrac12 i\bigl(r_1\vec e_x+r_2\vec e_y\bigr),
$$

which the apparatus erases: the transverse Bloch components do not survive the measurement of the force. If one outcome is read and retained, the projective rule prepares the corresponding idempotent $\tilde\Pi_{\mathrm{id},\pm}(\vec e_z)$.

**The mean deflection.** The mean transverse displacement of the beam is

$$
\overline{\delta z}=p_+\delta z_++p_-\delta z_-
=\bigl(p_+-p_-\bigr)\frac{F_0L^2}{2mv^2}
=\frac{\langle\tilde F_3\rangle_\star L^2}{2mv^2} .
$$

The same number appears as an expectation in $\mathbb{B}_\Psi$ and as a centre-of-mass displacement in $\mathbb{B}_\Phi$: the material sector carries the deflection, the informational sector carries the expectation, and the spectrum-weighted sum equates them.

## Two Explicit States

**A mixed state.** Take $\vec s_\Psi=0.3\vec e_x+0.4\vec e_z$, so $r=0.5$ and $r_3=0.4$:

$$
\tilde{Ϛ}_\Psi=\tfrac12 e_t+0.15\,i\vec e_x+0.2\,i\vec e_z .
$$

| quantity | value | check |
|---|---|---|
| $p_\pm$ | $0.7,\ 0.3$ | $\tfrac12(1\pm0.4)$ |
| $p_++p_-$ | $1$ | normalisation |
| $\langle\tilde F_3\rangle_\star$ | $0.4\,F_0$ | $F_0(p_+-p_-)$ |
| deflections | $\pm F_0L^2/(2mv^2)$ | the two eigenvalues |
| mean deflection | $0.4\,F_0L^2/(2mv^2)$ | $\langle\tilde F_3\rangle_\star L^2/(2mv^2)$ |
| reduced state | $\tfrac12(e_t+0.4 i\vec e_z)$ | transverse components erased |
| erased coherence | $0.15\,i\vec e_x$ | $\tfrac12 i(r_1\vec e_x+r_2\vec e_y)$ |
| $\mathsf M_2(\tilde F_3)$ | $\mathrm{diag}(F_0,-F_0)$ | $F_0\sigma_z$ |

**A pure transverse state.** Take $\vec s_\Psi=\vec e_x$, so $r=1$ and $r_3=0$:

$$
\tilde{Ϛ}_\Psi=\tfrac12\bigl(e_t+i\vec e_x\bigr)=\tilde\Pi_{\mathrm{id},+}(\vec e_x),
\qquad
p_+=p_-=\tfrac12,
\qquad
\langle\tilde F_3\rangle_\star=0 .
$$

The two beams are equally populated and the mean deflection vanishes. The reduced spin state is $\tfrac12 e_t$, and the erased coherence is $\tfrac12 i\vec e_x$: a pure state along a direction transverse to the field is turned into the maximally mixed spin state by the measurement of the force.

**A state along the field.** Take $\vec s_\Psi=\vec e_z$: $p_+=1$, $p_-=0$, $\langle\tilde F_3\rangle_\star=F_0$, and the reduced state is the idempotent $\tilde\Pi_{\mathrm{id},+}(\vec e_z)$. The beam is entirely in the upper spot and the deflection is $\delta z_+$ with no remainder.

## Checks

1. **Anti-Hermiticity and sector membership.** $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{*}=-\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$; the Hermitian part vanishes; $i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\in\mathbb{B}_\Psi$.
2. **Reading returns.** $i(i\tilde{\mathcal F}_{\Phi,\mathrm{frc}})=-\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$; $N(i\tilde{\mathcal F}_{\Phi,\mathrm{frc}})=-N(\tilde{\mathcal F}_{\Phi,\mathrm{frc}})$; the determinant of the reading is $f_t'^2-\lvert\vec f_\Phi\rvert^2=-N$.
3. **Norm and causal type.** $N(\tilde{\mathcal F}_{\Phi,\mathrm{frc}})=-f_t'^2+\lvert\vec f_\Phi\rvert^2=F_0^2>0$ in the static gradient; spacelike; $\langle\tilde{\mathcal F}_{\Phi,\mathrm{frc}},\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\rangle_\natural=F_0^2$.
4. **Orthogonality.** $\tilde{\mathcal F}\tilde P^\natural+\tilde P\tilde{\mathcal F}^\natural=(-2Ef'_t+2\vec f_\Phi\cdot\vec p_\Phi)e_t$; with $f'_t=0$ and $\vec f_\Phi\cdot\vec p_\Phi=0$ it vanishes and the mass shell is fixed.
5. **Spectrum.** $\tilde F_3^2=F_0^2e_t$; eigenvalues $\pm F_0$; trace zero; determinant $-F_0^2$; matrix image $F_0\sigma_z$; $\tilde F_3=F_0(\tilde\Pi_{\mathrm{id},+}(\vec e_z)-\tilde\Pi_{\mathrm{id},-}(\vec e_z))$.
6. **Born weights and expectation.** $p_\pm=\tfrac12(1\pm r_3)$, $p_++p_-=1$, $p_\pm\ge0$ for $r\le1$; $\langle\tilde F_3\rangle_\star=F_0(p_+-p_-)=F_0r_3$.
7. **Deflection and mean.** $\delta z_\pm=\pm F_0L^2/(2mv^2)$; separation $F_0L^2/(mv^2)$; $\overline{\delta z}=p_+\delta z_++p_-\delta z_-=\langle\tilde F_3\rangle_\star L^2/(2mv^2)$; with $F_0=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)/(4\pi)$ this is the Stern–Gerlach expression.
8. **Coherence.** $\tilde{Ϛ}_{\Psi,\mathrm{spin}}=\tfrac12(e_t+ir_3\vec e_z)$; the erased term is $\tfrac12 i(r_1\vec e_x+r_2\vec e_y)$; the state difference is exactly that term.
9. **Numerical instance.** For $\vec s_\Psi=0.3\vec e_x+0.4\vec e_z$: $r=0.5$, $r_3=0.4$, $p_+=0.7$, $p_-=0.3$, $\langle\tilde F_3\rangle_\star=0.4F_0$, mean deflection $0.4F_0L^2/(2mv^2)$, erased coherence $0.15i\vec e_x$.

## What the Case Does Not Say

The case uses the static transverse geometry: the force is perpendicular to the beam velocity and the beam speed is held constant over the field region, as in the deflection formula of the Stern–Gerlach article. In the full covariant four-force law the time component is the power $f'_t=\gamma P_{\mathrm{mech}}/c$ and the orthogonality to the four-momentum reads $Ef'_t=\vec f_\Phi\cdot\vec p_\Phi$; the case does not replace that law by the static limit. Nor is the Stern–Gerlach force the Lorentz force on a charge: it is the magnetic-gradient force on a neutral magnetic dipole, and the dictionary row $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde P_\Phi/d\tau$ is the general four-force of which the static gradient is a worked instance.

The force is not a state and its eigenvalues are not probabilities. The operator $\tilde F_3$ is a Hermitian element of $\mathbb{B}_\Psi$; the Born weights and the expectation come from the state $\tilde{Ϛ}_\Psi$, and the matrix image $F_0\sigma_z$ is an observable matrix and not a density matrix.

The numbers $F_0=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)/(4\pi)$ and the apparatus data $m$, $v$, $L$ are supplied to the algebra from outside: the algebra fixes the form of the operator, the two eigenvalues and the spectral decomposition, and does not fix the quantum of action $s=1/(4\pi)$ or the gradient. No common-element row is introduced or changed; the four-force and its reading are the dictionary row.

## Summary

The material four-force $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=if'_t e_t+\vec f_\Phi$ is the proper-time derivative of the four-momentum; in the static magnetic gradient of the Stern–Gerlach geometry the beam is transverse, $f'_t=0$, and the element is the spatial force $F_0\vec e_z$ with $F_0=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)/(4\pi)$. Its norm is $F_0^2>0$: the force is spacelike and orthogonal to the four-momentum, so the mass is preserved; it deflects the beam by $\delta z_\pm=\pm F_0L^2/(2mv^2)$. Its reading $\tilde F_3=iF_0\vec e_z=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)\tilde S_{\Psi,3}$ is the Hermitian force operator with spectrum $\pm F_0$, spectral decomposition $F_0(\tilde\Pi_{\mathrm{id},+}(\vec e_z)-\tilde\Pi_{\mathrm{id},-}(\vec e_z))$, expectation $F_0r_3$, and Born weights $p_\pm=\tfrac12(1\pm r_3)$. The two beams are the two eigenvalues and the beam intensities are the Born weights; the measurement erases the transverse coherence; the mean deflection is the expectation. The material sector carries the force, its causal type and the deflection; the informational sector carries the operator, its spectrum and the weights; the number $F_0$ is shared.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=if'_t e_t+\vec f_\Phi$ | material four-force; proper-time derivative of $\tilde P_\Phi$; $f'_t=\gamma P_{\mathrm{mech}}/c$, $\vec f_\Phi=\gamma\vec f$ |
| $i\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=-f'_t e_t+i\vec f_\Phi$ | reading, the Hermitian four-force; eigenvalues $-f'_t\pm\lvert\vec f_\Phi\rvert$; determinant $f_t'^2-\lvert\vec f_\Phi\rvert^2$ |
| $N(\tilde{\mathcal F}_{\Phi,\mathrm{frc}})=-f_t'^2+\lvert\vec f_\Phi\rvert^2$ | quaternionic norm; $+F_0^2$ in the static gradient (spacelike) |
| $\gamma_{\mathrm{gyr}}$, $\partial B/\partial r_z$ | gyromagnetic ratio and field gradient |
| $F_z=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)S_z$ | Stern–Gerlach force; $S_z=\pm s$, $s=1/(4\pi)$ |
| $F_0=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)s$ | force scale; eigenvalue of $\tilde F_3$ |
| $\tilde F_3=iF_0\vec e_z=\gamma_{\mathrm{gyr}}(\partial B/\partial r_z)\tilde S_{\Psi,3}$ | Hermitian force operator; matrix image $F_0\sigma_z$ |
| $\tilde\Pi_{\mathrm{id},\pm}(\vec u)=\tfrac12(e_t\pm i\vec u)$ | spectral projectors along a unit axis |
| $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | state; $r_3=(\vec s_\Psi)_z$ |
| $p_\pm=\tfrac12(1\pm r_3)$ | Born weights of the two outcomes |
| $\langle\tilde F_3\rangle_\star=2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde F_3)=F_0r_3$ | expectation value; spectrum-weighted difference $F_0(p_+-p_-)$ |
| $\delta z_\pm=\pm F_0L^2/(2mv^2)$ | deflections of the two beams; separation $F_0L^2/(mv^2)$ |
| $\tilde{Ϛ}_{\Psi,\mathrm{spin}}=\tfrac12(e_t+ir_3\vec e_z)$ | reduced state after tracing position; transverse coherence erased |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the reading and its sign; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the four-force and the Hermitian four-force in the two lists; [Worked Case: The Spin Observable and the Rotation Generator](worked-case-spin-observable-and-rotation-generator.html) supplies the spin observable whose scale $s$ appears in $F_0$; [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html) gives the state and the Born weights.

In *Biquaternion Universe Informational Quantum Physics*. *The Stern–Gerlach Experiment in Biquaternionic Form* derives the magnetic coupling, the force operator, the spectral decomposition, the Born weights and the coherence loss used here; *States, Observables and the Born Weight* fixes the state, the Born weight and the Hermitian pairing; *Spin-1/2 Quantum Physics in Biquaternionic Form* carries the spin observable and its projectors; *Exercise: Spin Precession in a Magnetic Field* is the companion magnetic-coupling exercise; *Norm and Pairing Conventions* fixes $N$, $H$ and the matrix image.

In *Biquaternion Universe Relativity*. *The Lorentz Force in Biquaternion Form* derives the four-force component form, its anti-Hermiticity, its orthogonality to the four-momentum and its norm; *Four-Vectors and the Interval* fixes the four-vector notation and the causal classification.
