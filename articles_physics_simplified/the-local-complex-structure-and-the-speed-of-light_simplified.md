# __The Local Complex Structure and the Speed of Light (simplified)__

----> <a href="../articles_physics/the-local-complex-structure-and-the-speed-of-light.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** No global complex structure compatible with the Minkowski metric is available on spacetime, but a pointwise one is — on the complexified tangent space, with a locally chosen temporal unit — and the speed of light $c=1/\sqrt{\epsilon\mu}$ (with $\epsilon$ the permittivity and $\mu$ the permeability of the medium) is the single conversion that carries that local structure into seconds and there produces the Minkowski metric.
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. Two senses of "complex structure", at three levels

A complex structure on a real vector space $V$ is a real-linear map $J:V\to V$ with $J^{2}=-I$ (the identity); its effect is to make $V$ a complex vector space by $(a+bi)v=av+b\,Jv$, and it forces $\dim_{\mathbb{R}}V$ to be even. On $\mathbb{R}^{4}$ it is the algebraic content of simultaneous rotations by $90^\circ$ in two independent planes.

The algebra carries one such map as part of itself: left multiplication by the scalar imaginary, $J_{\mathbb{B}}:\tilde Q\mapsto i\tilde Q$ with $J_{\mathbb{B}}^{2}=-e_t$. It is defined on all of $\mathbb{B}$ and is the same everywhere — global in the strongest sense, depending on no medium and no frame, and exactly the $i$ of the $i r'_t$ convention. The question is whether it, or any other complex structure, is a complex structure on spacetime. Three levels must be kept apart: (1) the algebra $\mathbb{B}$, where $J_{\mathbb{B}}$ is a complex structure globally and exactly; (2) spacetime, the material sector $\mathbb{B}_{\Phi}$, a four-dimensional real space of inertia $(3,1)$ (three positive directions, one negative), where the question is whether a structure exists compatible with that form; and (3) the complexified local tangent space, where multiplication by $i$ is again a complex structure, but on a larger space, not on the real tangent space.

### 2. The global structure is not available, on two independent grounds

The algebra's structure does not preserve spacetime. $\mathbb{B}_{\Phi}$ has the real basis $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$, and multiplication by $i$ exchanges the sectors, $i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}$. A general element $iq_t e_t+\vec q$ goes to $-q_t e_t+i\vec q$, with real scalar part and imaginary vector part, hence into $\mathbb{B}_{\Psi}$ and not $\mathbb{B}_{\Phi}$ unless it vanishes. So $J_{\mathbb{B}}$ is not an endomorphism of $\mathbb{B}_{\Phi}$: it cannot be a complex structure on spacetime, and geometrically it is the map that exchanges the material and informational sectors.

The Minkowski metric admits no compatible complex structure. This second obstruction is independent of the algebra. Suppose a real-linear $J$ on $\mathbb{B}_{\Phi}$ had $J^{2}=-I$ and were an isometry of the biquaternion norm, $\langle J\tilde Q,J\tilde Q_3\rangle_{\natural}=\langle\tilde Q,\tilde Q_3\rangle_{\natural}$. Taking $\tilde Q_3=J\tilde Q$ and using symmetry gives $-\langle\tilde Q,J\tilde Q\rangle_{\natural}=\langle\tilde Q,J\tilde Q\rangle_{\natural}$, hence $\langle\tilde Q,J\tilde Q\rangle_{\natural}=0$: a vector and its image are orthogonal. Taking $\tilde Q_3=\tilde Q$ gives $\langle J\tilde Q,J\tilde Q\rangle_{\natural}=\langle\tilde Q,\tilde Q\rangle_{\natural}$, so on the plane spanned by $\tilde Q$ and $J\tilde Q$ the form is definite, of inertia $(2,0)$ or $(0,2)$ and never $(1,1)$. The orthogonal complement of a $J$-invariant plane is itself $J$-invariant, so a four-dimensional space is an orthogonal sum of two such planes and its inertia is $(4,0)$, $(2,2)$ or $(0,4)$ — never $(3,1)$. Since the biquaternion norm of $\mathbb{B}_{\Phi}$ has inertia $(3,1)$, no compatible complex structure exists, neither globally nor at a single point.

The global $i r'_t$ is a coordinate device. The substitution $x_0=i r'_t$ changes coordinates and converts the interval into a sum of four squares, $(i\,dr'_t)^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$, the same in every tangent copy and in every medium. What is not generally available is the *unit* of the temporal coordinate: the corpus writes $r'_t=c\,t'$ with $c$ the local speed of light, so one Planck length of $r'_t$ is the distance light travels in $1/c$ Planck times at that point. Flat spacetime with a fixed inertial frame supplies a single conversion, which is why the convention works in the vacuum of special relativity; it fails for a curved metric, sits awkwardly with spinors, and fails when the speed is a field rather than a constant.

### 3. The local structure that is available

At each point, with the real basis $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$, choose the temporal direction of the local frame and map it to the imaginary scalar generator:

$$
r'_t\longmapsto i r'_t e_t,
$$

the map carrying no factor, because $r'_t$ is a length as $r_x$ is. The unit is what the point supplies: $r'_t=c\,t'$ with $c$ the local speed of light, so one Planck length of the imaginary axis is the light-travel length of the medium at that point — and in a dispersive medium $c(\omega)$ sets it per frequency $\omega$. Three features are the content of its locality. The phase does not vary: the map is the same in every tangent copy and in every medium, an identification of the imaginary axis rather than a rotation of it. It is pointwise, not holomorphic: it does not make spacetime a complex manifold, since by the previous section no such structure exists; in flat spacetime with constant conversion the pointwise identifications fit together and the structure becomes global, in general they do not. And the scale sits in the unit, not in the map: nothing dimensional is supplied by $i$, the statement "the temporal direction is imaginary" is already a statement about lengths, and $c$ enters only in the comparison against a clock, $t'=r'_t/c$.

At each point the local structure induces the quadratic form of the material sector. With $d\tilde R_{\Phi}=i\,dr'_t e_t+d(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)$,

$$
\langle d\tilde R_{\Phi}\rangle_{\natural}=-d{r'_{t}}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2},
$$

the unit form on the four coefficients, whose minus is $i^{2}$ and needs no scale. The scale appears at the next step, when the temporal slot is read as a time: with $dr'_t=c\,dt'$ the same form is $-c^{2}dt'^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$, the time-coordinate metric, with $g_{tt}=-c^{2}$ and the local $c$ as its one varying entry.

### 4. The signs are algebraic; the magnitude is the conversion

| | What it is | Where it sits |
|---|---|---|
| The sign pattern | $(i)^{2}$, the same in every tangent copy and in every medium | in the algebra, no scale needed |
| The magnitude $-c^{2}$ | the conversion $dr'_t=c\,dt'$ | in the unit of the temporal coordinate |
| The metric in the length coordinate | $\delta_{\imath\jmath}=(1,1,1,1)$ on the four coefficients | unit form, no factor |
| The metric read as a time | $-c^{2}dt'^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$ | the algebra plus the local conversion |

So $c$ is the conversion factor between the temporal length the algebra carries and the time a clock reads. For constant $c$, writing $dr'_t=c\,dt'$ gives $c^{2}$ times the Minkowski metric in the coordinates $(t',\vec r/c)$: the null structure is Minkowski's and the coordinate speed of light is $c$. For varying $c$ the unit form does not change and the variation sits in the conversion: in the time coordinate the null directions are those with $\lvert d\vec r/dt'\rvert=c$, while in the length coordinate they are the fixed $\lvert d\vec r/dr'_t\rvert=1$. The time-coordinate metric is a field of local forms; the form in the length coordinate is one form. Neither is postulated alongside the complex structure: the first is the algebra, the second the algebra plus the local conversion.

Two cautions: this is not a claim that a medium produces the Gordon-type effective metric of a moving dielectric — the structure here is isotropic and written in the local rest frame of the material, and the constitutive relations of a moving or anisotropic medium carry more data; and the field of local forms is obtained pointwise, with no claim that the pointwise forms are the components of one smooth metric in a preferred global frame, and no claim that a global Lorentz invariance survives the variation of $c$.

### 5. Two independent routes fix the same $c$

- The null cone of the biquaternion norm. The form vanishes exactly when $\lvert d\vec r\rvert=\lvert dr'_t\rvert$, the $45^\circ$ cone of the length coordinate; these null directions are the zero divisors of the algebra at the point, the local light cone. Read as a time, $\lvert d\vec r/dt'\rvert=c$: the aperture of the light cone is exactly $c$. The requirement is that the zero-divisor cone be the cone of propagating signals, and the conversion that meets it is the one whose Planck length of $r'_t$ is a Planck length of light travel.
- The characteristics of the wave operator. The biquaternionic gradient and its quaternion conjugate multiply to the d'Alembertian $\Box_{\Phi}=\tilde\nabla_{\Phi}(\tilde\nabla_{\Phi})^{\natural}=\Delta_{\Phi}-\partial^{2}/\partial {r'_{t}}^{2}$, since $\partial/\partial R_t=-i\partial/\partial r'_t$; its characteristics in the length coordinate are the same cone. Maxwell's equations in a linear medium reduce to the same operator, and plane waves read as a time satisfy $4\pi^{2}\nu_{\Phi}^{2}=\omega^{2}\epsilon\mu$ (with $\nu_{\Phi}$ the momentum wave number of the medium), so the characteristic speed read as a time is $c_{em}=1/\sqrt{\epsilon\mu}$; the conversion that makes it so is $dr'_t=c_{em}dt'$, that is $c=c_{em}$.

Route 1 is geometric, reading the unit off a quadratic form; route 2 is dynamical, reading it off a differential operator and the constitutive relations. Neither determines the numerical value of $c$ — that is empirical, as in the metric formalism — but together they show that one number serves as the temporal unit and as the characteristic speed of the medium's electrodynamics. In the metric formalism one writes $-c^{2}dt'^{2}$ and, separately, $\vec D=\epsilon\vec E$ and $\vec B=\mu\vec H$, and the appearance of the same $c$ in both places is a consistency to be checked; here it is a single conversion with a single role.

## Limits of the Local Reading

1. No empirical content is added. The algebraicity of the signs and the identity $c=1/\sqrt{\epsilon\mu}$ are both known; the local structure repackages them and does not distinguish the framework from standard electromagnetism in a medium.
2. The conversion must be real. In a transparent frequency window $c(\omega)$ is real and $t'=r'_t/c$ is a real rescaling of the time axis. Near an absorption line $\epsilon$ and $\mu$ become complex, so $c$ becomes complex and the conversion becomes a complex rotation rather than a rescaling; the unit can no longer be read as a duration, and the cone of the algebra no longer has a real aperture when read as a time. This is a boundary of the structure as written, not repaired here.
3. Only pointwise Lorentz invariance survives when $c$ varies. For constant $c$ the form is invariant under the full Lorentz group, globally. For varying $c$ the form itself is unchanged — it is the algebra's — so the coordinate invariance is still exact, but a constant Lorentz transformation moves the field point and the medium is a fixed function of the coordinates: the transformed configuration is a different medium, not the same one seen from another frame. What remains a symmetry is the pointwise invariance at each point.
4. Curved spacetime is a further step. The structure is a tangent-space statement at a point; its extension to a curved manifold requires a tetrad or spin connection and is treated separately.

## Object and Reading

The object is the complex structure and the place it acts; the reading is what is called local in it. The article's negative claim and its positive claim are separate: globally the algebra's structure is fixed and no physics follows from it (it exchanges the sectors and cannot be an endomorphism of spacetime); locally the structure is the medium's, $c$ is the conversion of the temporal unit, and a change of the local structure moves the time-coordinate interval and the composition while the probability form and the zero-divisor cone stay.

## Five-Sentence Summary

1. The minus of the Minkowski interval is $i^{2}$ in this framework, and the article asks what kind of structure the $i$ is a structure on.
2. No global complex structure works: the algebra's $J_{\mathbb{B}}$ exchanges the two sectors and so is not an endomorphism of spacetime, and independently a complex structure compatible with the metric would force an inertia of $(4,0)$, $(2,2)$ or $(0,4)$, never the $(3,1)$ of the material sector.
3. What is available is pointwise: the temporal direction is identified with the imaginary scalar generator with no factor, and the unit is local, $r'_t=c\,t'$ with $c=1/\sqrt{\epsilon\mu}$.
4. The sign pattern is algebraic and needs no scale, while the magnitude $-c^{2}$ appears only when the temporal slot is read as a time; the null-cone route and the wave-operator route independently fix the same $c$, without deriving its numerical value.
5. The local reading adds no empirical content, requires a real conversion, preserves only pointwise Lorentz invariance when $c$ varies, and leaves curved spacetime to a separate step.

## One-Sentence Version

The $i$ that produces the Lorentzian minus is a complex structure on the algebra and on the complexified local tangent space but not on spacetime, and the speed of light is the single local conversion — fixed independently by the null cone and by the wave operator, though never numerically derived — that turns that local structure into the Minkowski metric read as a time.

## What This Simplification Omits

- The full proofs of the two global obstructions, including the invariance of the orthogonal complement and the plane-by-plane inertia argument.
- The detailed treatment of the dispersive case beyond the statement of its boundary.
- The physical readings (the conformal factor, the emergent metric, the bundle of algebras) and their boundaries.
- The Summary of Notation and the Further Reading.

Every number and tolerance that bears on the argument is kept: the inertia $(3,1)$, the admissible inertias $(4,0)$, $(2,2)$, $(0,4)$ and the two-planes $(2,0)$, $(0,2)$, the $45^\circ$ cone, $c=1/\sqrt{\epsilon\mu}$, $g_{tt}=-c^{2}$, and $4\pi^{2}\nu_{\Phi}^{2}=\omega^{2}\epsilon\mu$.
