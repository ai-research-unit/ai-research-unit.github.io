# __The Relativistic Particle in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-relativistic-particle-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The relativistic particle is the simplest physical object the biquaternion framework has to describe: a single point mass with no structure, moving on a worldline. Everything about it is kinematic. It has a position, a four-velocity, a four-momentum and a mass-shell relation; it has no spin, no internal coordinates, and no field of its own. This makes it the natural first object of the non-quantum theory, and it is the object against which every later construction is calibrated.

Two facts from the algebra organize the whole account, and they are worth stating at the outset.

**The interval is the biquaternion norm.** The material coordinate is the anti-Hermitian biquaternion $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z \in \mathbb{B}_{\Phi}$, and the Minkowski interval of a displacement is the biquaternion norm

$$
\langle d\tilde R_\Phi\rangle_{\natural} = d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural} = (i\,dr'_t)^2 +dr_x^2+dr_y^2+dr_z^2 = -d{r'_{t}}^2 +dr_x^2+dr_y^2+dr_z^2 .
$$

The algebra therefore does not carry a metric that has to be attached to spacetime from outside; its own biquaternion norm, restricted to the real four-dimensional subspace $\mathbb{B}_{\Phi}$, *is* the Minkowski form. This is the level-1 identity form $\mathrm{diag}(+1,+1,+1,+1)$ on $\mathbb{B}$, whose restriction to the real material slice is the level-2 Minkowski interval, tuple $(-1,+1,+1,+1)$; both levels are fixed by the companion article *Algebra and Element Conventions*, and no metric is introduced here beyond them.

**The three causal types are the three signs of the biquaternion norm.** A displacement is timelike, null or spacelike according to whether $\langle\cdot\rangle_{\natural}$ is negative, zero or positive. The particle of this article is the timelike case: its tangent stays strictly inside the null cone, and the biquaternion norm of its tangent is a fixed negative constant. The null case, and the cone that separates the two, is the subject of the companion article *The Light Cone as the Biquaternion Zero-Divisor Cone*.

The article is organized as follows. The next section fixes the worldline and the proper time from the biquaternion norm. The third introduces the four-velocity and the rapidity. The fourth gives the four-momentum and the mass shell. The fifth treats composition of velocities. The sixth derives the free action and its equation of motion. The seventh takes the non-relativistic limit. The closing sections separate what the algebra supplies from what is transcribed, collect the open questions, and record the summary, the notation and the external literature.

## The Worldline and the Biquaternion Norm

A relativistic particle is described by a curve in the material sector,

$$
\tilde R_\Phi(\digamma_{\mathrm{prm}}) : \digamma_{\mathrm{prm}} \longmapsto \tilde R_\Phi(\digamma_{\mathrm{prm}}) = i r'_{t}(\digamma_{\mathrm{prm}})\,e_t + (r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)(\digamma_{\mathrm{prm}}) \in \mathbb{B}_{\Phi} ,
$$

with $\digamma_{\mathrm{prm}}$ an arbitrary parameter. The physical content of the curve is not the arbitrary parametrization but the displacement one-form

$$
d\tilde R_\Phi = ic\,dr'_t\,e_t + d(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),
$$

whose biquaternion norm is

$$
\langle d\tilde R_\Phi\rangle_{\natural} = d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural} = -d{r'_{t}}^2 +dr_x^2+dr_y^2+dr_z^2 .
$$

Off the null set, $\langle d\tilde R_\Phi\rangle_{\natural}$ has the sign of $-d\tau^2$ for a real number $d\tau$, and the **proper time** is defined by

$$
\boxed{\; c^2\,d\tau^2 = -\,\langle d\tilde R_\Phi\rangle_{\natural} = c^2d{r'_{t}}^2 -(dr_x^2+dr_y^2+dr_z^2) \;}
\qquad\Longrightarrow\qquad
d\tau = dr'_t\sqrt{1 - \frac{\vec v^2}{c^2}},
\qquad \vec v = \frac{d(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)}{dr'_t} .
$$

The definition is real precisely when the worldline is timelike, $\langle d\tilde R_\Phi\rangle_{\natural} < 0$, and it is the condition that fixes which curves describe a particle of nonzero rest mass. The three cases are the three signs of the biquaternion norm:

$$
\text{timelike: } N<0,
\qquad
\text{null: } N=0,
\qquad
\text{spacelike: } N>0 .
$$

Two structural remarks. First, $d\tau$ is real and positive for a future-directed timelike curve, and it is a scalar under the rotor conjugation that implements the Lorentz group (the companion article *The Lorentz Transformation as a Biquaternionic Rotation*), because $\langle\cdot\rangle_{\natural}$ is preserved by that action; this is what makes it a usable parameter. Second, the definition is invariant under reparametrization, so a worldline carries a canonical affine parameter up to an additive constant, and it is by $d\tau$ that the four-velocity is normalized below.

The curve is **causal** if $\langle d\tilde R_\Phi\rangle_{\natural} \leq 0$ everywhere and **timelike** if the inequality is strict. A physical particle has a timelike worldline, and the statement that no signal exceeds $c$ is the statement that its tangent never leaves the interior of the null cone. Nothing in this article requires the curve to be straight; acceleration is admitted, and the four-force that produces it is treated in the companion articles *The Lorentz Force in Biquaternion Form* and *The Relativistic Particle in an External Field, in Biquaternionic Form*.

## The Four-Velocity and the Rapidity

The **four-velocity** is the tangent with respect to proper time,

$$
\boxed{\ \tilde{V}_{\Phi} = \frac{d\tilde R_\Phi}{d\tau}
= \frac{dr'_t}{d\tau}\left(ic\,e_t + \frac{d(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)}{dr'_t}\right)
= \gamma\left(ic\,e_t + \vec v\right)\ },
\qquad
\gamma = \frac{dr'_t}{d\tau} = \frac{1}{\sqrt{1-\vec v^2/c^2}} .
$$

It lies in $\mathbb{B}_{\Phi}$ because both terms do: $ic\,e_t$ is the imaginary scalar direction of the material sector and $\vec v$ is a real vector. Its biquaternion norm is the defining normalization of the parameter:

$$
\langle\tilde{V}_{\Phi}\rangle_{\natural} = \tilde{V}_{\Phi}\,\tilde{V}_{\Phi}^{\natural}
= \gamma^2\left[(ic)^2 + \vec v^2\right]
= \gamma^2\left(-c^2 + \vec v^2\right)
= -c^2\gamma^2\left(1 - \frac{\vec v^2}{c^2}\right) = -c^2 .
$$

The four-velocity is therefore a **unit timelike vector**: its tip runs over the future sheet of the hyperboloid $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -c^2$ inside $\mathbb{B}_{\Phi}$.

The relation between the four-velocity and the ordinary velocity is worth reading as a statement about the algebra rather than about motion. The two real data $\gamma$ and $\vec v$ combine into one element of $\mathbb{B}_{\Phi}$; the constraint $N = -c^2$ removes one real degree of freedom, leaving the three components of $\vec v$ as the independent data, exactly as it must. The time component is then not independent: it is fixed by the three-velocity through

$$
\mathrm{Sc}(\tilde{V}_{\Phi}) = ic\,\gamma = ic\,\frac{1}{\sqrt{1-\vec v^2/c^2}} .
$$

It is convenient to parametrize the hyperboloid by the **rapidity** $\theta_{\mathrm{rpd}}$, defined by

$$
v = c\tanh\theta_{\mathrm{rpd}},
\qquad
\gamma = \cosh\theta_{\mathrm{rpd}},
\qquad
\gamma v = c\sinh\theta_{\mathrm{rpd}},
$$

so that

$$
\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rpd}}\,(ic\,e_t) + \sinh\theta_{\mathrm{rpd}}\,(c\,\vec u)
= ic\cosh\theta_{\mathrm{rpd}}\,e_t + c\sinh\theta_{\mathrm{rpd}}\,\vec u,
$$

with $\vec u = \vec v/v$ the unit direction of motion. In this parametrization the normalization $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -c^2$ reads $c^2(-\cosh^2\theta_{\mathrm{rpd}} + \sinh^2\theta_{\mathrm{rpd}}) = -c^2$, which is an identity. The rapidity is the additive parametrization of the velocity: for motion along a fixed direction the composition of two velocities corresponds to the sum of their rapidities,

$$
\theta_{\mathrm{rpd},\mathrm{tot}} = \theta_{\mathrm{rpd},1} + \theta_{\mathrm{rpd},2},
\qquad
\frac{v_1 + v_2}{1 + v_1v_2/c^2} = c\tanh(\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2}),
$$

which is the standard velocity-addition law and is reproduced by the rotor composition of the next section. That the additive variable is a hyperbolic angle, and not the velocity itself, is the algebraic statement that the mass-shell hyperboloid is not a vector space.

## The Four-Momentum and the Mass Shell

The **four-momentum** of a particle of rest mass $m$ is the four-velocity scaled by the mass,

$$
\tilde{P}_{\Phi} = m\tilde{V}_{\Phi} = \gamma m\left(ic\,e_t + \vec v\right)
= i\,\frac{E}{c}\,e_t + \vec p,
\qquad
E = \gamma mc^2,
\qquad
\vec p = \gamma m\vec v,
$$

so that the energy is the imaginary scalar part multiplied by $-ic$ — equivalently, the physical energy is $E = -ic\,\mathrm{Sc}(\tilde{P}_{\Phi})$ — and the momentum is the real vector part. The four-momentum lies in $\mathbb{B}_{\Phi}$. Its biquaternion norm is the **mass-shell relation**:

$$
\boxed{\; \langle\tilde{P}_{\Phi}\rangle_{\natural} = \tilde{P}_{\Phi}\,\tilde{P}_{\Phi}^{\natural} = -\frac{E^2}{c^2} + \vec p^2 = -m^2c^2 \;}
\qquad\Longleftrightarrow\qquad
E^2 = \vec p^2c^2 + m^2c^4 .
$$

This is one of the few places in the framework where an equation of physics is *identical* to an algebraic statement about the biquaternion norm: the mass shell is the level set $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2c^2$, and the dispersion relation is its coordinate form. The rest mass is, up to the factor $-c^2$, the biquaternion norm of the four-momentum; the massless case is where the biquaternion norm vanishes, which is the zero-divisor cone.

The geometric content is worth drawing out. In the four real coordinates $(E/c, p_x, p_y, p_z)$ the relation $E^2 = \vec p^2c^2 + m^2c^4$ is a two-sheeted hyperboloid, and only the future sheet $E \geq mc^2$ is the particle's. The four-momentum is future-directed and timelike:

$$
\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2c^2 < 0
\qquad (m > 0),
$$

and the invariant $\langle\tilde{P}_{\Phi}\rangle_{\natural}$ is what the Lorentz group preserves, so the classification of a particle as massive is frame-independent. The relation between the two energy equations is worth recording: in the rest frame $\vec p = 0$ and $E = mc^2$, so the imaginary scalar part of the four-momentum at rest is $i mc$, which is the rest energy in the $i r'_t$ convention.

Two limits fix the picture. As $m\to 0$ with $\vec p$ held fixed the mass shell collapses onto the null cone $\langle\tilde{P}_{\Phi}\rangle_{\natural} = 0$, and the particle becomes the zero divisor of the companion article *The Light Cone as the Biquaternion Zero-Divisor Cone*. As $v\ll c$ the energy separates into the rest energy and the kinetic term,

$$
E = \gamma mc^2 = mc^2 + \tfrac12 m\vec v^2 + O(\vec v^4/c^2),
$$

which is the subject of the penultimate section.

## Composition of Velocities

A Lorentz transformation acts on the material sector by **rotor conjugation**,

$$
\tilde R_\Phi\ \longmapsto\ \tilde U_{\mathrm{lor}}\,\tilde R_\Phi\,\tilde U_{\mathrm{lor}}{}^{*},
\qquad
\tilde U_{\mathrm{lor}}\in\mathbb{B},
\qquad
\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural} = e_t,
$$

with $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the Lorentz rotor, a unit-norm biquaternion. Since the action is linear and preserves $\langle\cdot\rangle_{\natural}$, it maps a four-velocity to a four-velocity, and it maps the mass shell to itself; it is the framework's implementation of a change of inertial frame. For a **pure boost** the rotor is Hermitian and lives in $\mathbb{B}_{\Psi}$,

$$
\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\vec u) = \cosh\frac{\theta_{\mathrm{rpd}}}{2} + i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\,\vec u,
\qquad
\tilde U_{\Psi,\mathrm b}^{*} = \tilde U_{\Psi,\mathrm b} ,
$$

with $\theta_{\mathrm{rpd}}$ the rapidity and $\vec u$ the boost direction. The convention for which rotor carries which frame is fixed by the companion article *The Lorentz Transformation as a Biquaternionic Rotation*, whose rotor for a particle of four-velocity $\tilde{V}_{\Phi}$ is $\tilde U_{\Psi,\mathrm b} = \sqrt{-\tfrac{i}{c}\tilde{V}_{\Phi}^{\natural}}$, with the boost direction aligned with the particle velocity. With that rotor, the transformation $\tilde R_\Phi\mapsto\tilde U_{\Psi,\mathrm b}\tilde R_\Phi\tilde U_{\Psi,\mathrm b}^{*}$ carries the four-velocity $\gamma(ic\,e_t+\vec v)$ of a particle moving with velocity $\vec v = c\tanh\theta_{\mathrm{rpd}}\,\vec u$ to the rest four-velocity $ic\,e_t$.

Composition of two boosts is composition of their rotors. For two **collinear** boosts the rotors commute and their rapidities add: if the first has rapidity $\theta_{\mathrm{rpd},1}$ and the second $\theta_{\mathrm{rpd},2}$ along the same direction, the product is the boost of rapidity $\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2}$, and the composed velocity is

$$
v_{\mathrm{tot}} = c\tanh(\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2}) = \frac{v_1+v_2}{1+v_1v_2/c^2},
$$

which is the standard addition law. The verification is elementary in the quaternion algebra: the boost rotor of rapidity $\theta_{\mathrm{rpd}}$ along $\vec u$ acts on the rest four-velocity as

$$
\tilde U_{\Psi,\mathrm b}\,\bigl(ic\,e_t\bigr)\,\tilde U_{\Psi,\mathrm b}^{*}
= ic\,e_t\,\tilde U_{\Psi,\mathrm b}^2
= ic\left(\cosh\theta_{\mathrm{rpd}}\,e_t + i\sinh\theta_{\mathrm{rpd}}\,\vec u\right)
= ic\cosh\theta_{\mathrm{rpd}}\,e_t - c\sinh\theta_{\mathrm{rpd}}\,\vec u
= \gamma\left(ic\,e_t - \vec v\right),
$$

using that $ic\,e_t$ is central, that $\tilde U_{\Psi,\mathrm b}^{*} = \tilde U_{\Psi,\mathrm b}$ for a pure boost, and that $\tilde U_{\Psi,\mathrm b}^2 = \cosh\theta_{\mathrm{rpd}} + i\sinh\theta_{\mathrm{rpd}}\,\vec u$. The quaternion-conjugate rotor $\tilde U_{\Psi,\mathrm b}^{\natural} = \cosh\frac{\theta_{\mathrm{rpd}}}{2} - i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u$, which is the boost of rapidity $-\theta_{\mathrm{rpd}}$, carries the rest four-velocity to $\gamma(ic\,e_t+\vec v)$ instead. Composing two such rotors and reading off the resulting rapidity gives the addition law above. The rapidity is additive because it is half the logarithm of the ratio of the light-cone coordinates, and that additivity is exactly what the hyperbolic parametrization was built to display.

For **non-collinear** boosts the rotors do not commute, and their product is not a pure boost: it is a boost together with a rotation. The rotation is the Thomas–Wigner rotation, and it is the group-theoretic statement that the boosts do not form a subgroup. It is not needed for the free particle's kinematics, and it is treated in its own right in the companion article *The Two-Sheeted Cover and the Topology of the Group*; here it is enough to record that the free four-velocity composes by rotor multiplication, and that the composition is associative while the velocity addition it induces is not.

## The Free Action

The action of a free relativistic particle is the invariant length of its worldline, measured in units of $mc$:

$$
\boxed{\ S[\tilde R_\Phi] = -mc\int\sqrt{-\,d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural}}
= -mc\int\sqrt{-\langle d\tilde R_\Phi\rangle_{\natural}}
= -mc^2\int\frac{dr'_t}{\gamma}\ }\ .
$$

The sign is fixed by the requirement that a free particle move forward in time with positive energy, and the square root is real on a causal worldline by the definition of the proper time. In terms of the coordinate velocity the Lagrangian is

$$
\mathrm{Lag}(\vec v) = -mc^2\sqrt{1-\vec v^2/c^2} = -\frac{mc^2}{\gamma} .
$$

The canonical momentum conjugate to $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ is the vector part of the four-momentum,

$$
\frac{\partial \mathrm{Lag}}{\partial\vec v}
= -mc^2\cdot\frac{-\vec v/c^2}{\sqrt{1-\vec v^2/c^2}}
= \gamma m\vec v = \vec p,
$$

so the free Lagrangian's canonical momentum is the physical momentum. Its Legendre transform is the free energy $E = \vec p\cdot\vec v - \mathrm{Lag} = \gamma mc^2$, and the equation of motion is the vanishing of the Euler–Lagrange derivative,

$$
\frac{d}{dr'_t}\frac{\partial \mathrm{Lag}}{\partial\vec v} - \left(\frac{\partial \mathrm{Lag}}{\partial r_x}\vec e_x+\frac{\partial \mathrm{Lag}}{\partial r_y}\vec e_y+\frac{\partial \mathrm{Lag}}{\partial r_z}\vec e_z\right) = \frac{d\vec p}{dr'_t} = 0 ,
$$

so the free four-momentum $\tilde{P}_{\Phi} = m\tilde{V}_{\Phi}$ is constant. The same statement in the four-dimensional language is that the free worldline is the straight timelike line,

$$
\frac{d\tilde{P}_{\Phi}}{d\tau} = m\frac{d^2\tilde R_\Phi}{d\tau^2} = 0 ,
$$

the geodesic of flat $\mathbb{B}_{\Phi}$. In the algebra the action is exactly the length functional of the biquaternion norm, and the four-momentum is exactly its Noether charge under translations; the companion article *Noether's Theorem in Biquaternionic Form* derives the charge from the translation invariance of this action.

The action has the two properties that make it the starting point of the theory. It is a Lorentz scalar, because $\langle d\tilde R_\Phi\rangle_{\natural}$ is preserved by rotor conjugation and $d\tau$ is the invariant parameter; and it is reparametrization invariant, so it depends on the worldline and not on the choice of $\digamma_{\mathrm{prm}}$. A particle with charge, or in an external field, adds the minimal-coupling term to this action, which is the content of *The Relativistic Particle in an External Field, in Biquaternionic Form*.

## The Non-Relativistic Limit

Expanding the four-velocity and the energy in powers of $\vec v^2/c^2$ recovers the non-relativistic description as the leading term of the algebra. The spatial part of the four-velocity is

$$
\tilde{V}_{\Phi} = \gamma\left(ic\,e_t + \vec v\right)
= ic\,e_t + \vec v + O(\vec v^3/c^2),
$$

so the imaginary scalar component becomes the constant $ic$ and the vector component becomes the ordinary velocity. The four-momentum becomes

$$
\tilde{P}_{\Phi} = i\,\frac{E}{c}\,e_t + \vec p
= i\,mc\,e_t + m\vec v + O(\vec v^3/c^2),
$$

with the mass shell reducing to

$$
E = mc^2 + \frac{\vec p^2}{2m} + O(p^4/m^3c^2),
\qquad
\vec p = m\vec v + O(v^3/c^2).
$$

The rest energy $mc^2$ is the constant imaginary scalar part; it is a constant of the motion in the non-relativistic limit and is dropped, leaving the kinetic energy $p^2/2m$. The biquaternion norm of the four-momentum is exactly $-m^2c^2$ in the relativistic theory, and the non-relativistic expansion preserves it through a cancellation between the two terms. Expanding each separately,

$$
-\frac{E^2}{c^2} = -m^2c^2 - m^2\vec v^2 + O(v^4/c^2),
\qquad
\vec p^2 = m^2\vec v^2 + O(v^4/c^2),
$$

so that

$$
\langle\tilde{P}_{\Phi}\rangle_{\natural} = -\frac{E^2}{c^2} + \vec p^2 = -m^2c^2 + O(v^4/c^2).
$$

The leading corrections cancel because the mass shell is an exact relation: the kinetic energy $\tfrac12 m\vec v^2$ in $E$ and the momentum $\vec p = m\vec v$ are the two halves of the same invariant. The biquaternion norm does not vanish in the non-relativistic limit — the particle stays well inside the cone, at an invariant distance $m^2c^2$ from the apex — and the non-relativistic theory is in this sense the interior approximation of the relativistic one. It is the same comparison the companion article *The Light Cone as the Biquaternion Zero-Divisor Cone* draws from the momentum-space side.

## What the Algebra Supplies and What It Transcribes

**Supplied by the algebra.** The identification of the interval with the biquaternion norm, and therefore the identity of the causal trichotomy with the sign of $\langle\cdot\rangle_{\natural}$; the placement of the worldline, the four-velocity and the four-momentum in the material sector $\mathbb{B}_{\Phi}$; the normalization $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -c^2$ as an algebraic unit condition rather than a separate postulate; and the packaging of the velocity and the frame transformation in a single rotor. The mass shell $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2c^2$ is a level set of the algebra's own form.

**Transcribed from standard physics.** The proper-time definition, the Lorentz factor, the velocity-addition law, the Lagrangian $\mathrm{Lag} = -mc^2/\gamma$, the canonical momentum, the dispersion relation and the non-relativistic expansion are standard relativistic mechanics, and the biquaternion formulation reproduces them rather than replacing them. The parameter $c$ and the mass $m$ are inputs; the algebra supplies the home of each object but not its value.

**Interpretation.** The interpretation of $\mathbb{B}_{\Phi}$ as the material sector, and of a timelike worldline in it as a physical particle, is the framework's structural hypothesis, stated in the foundational articles *Introduction to the Biquaternion Universe* and *Four-Vectors and the Interval*. The kinematic statements above are exact and standard; the hypothesis is what gives them their sector interpretation.

## Open Questions

1. **The action's normalization in a medium.** The medium speed $c = 1/\sqrt{\epsilon\mu}$ enters the proper time and the action as the local scale. Is the free-particle action in a medium strictly the length functional of the local biquaternion norm, or does a dispersive medium require the particle's mass to be renormalized to the local $c$? The framework treats $c$ as local but does not fix the dynamical origin of the medium.

2. **Accelerated worldlines and the cone.** A uniformly accelerated worldline has a horizon — the Rindler horizon — which is a null surface. Does the zero-divisor cone of the next article acquire a distinguished role for accelerated observers, and can the horizon be written as a level set of a Killing biquaternion norm in $\mathbb{B}_{\Phi}$?

3. **The many-particle problem.** The four-velocity and four-momentum here are those of a single particle. The proper-time normalization does not sum across particles with different Lorentz factors; the multi-particle conservation statement requires the coordinate-time form of the companion article *Exercise: Four-Momentum Conservation in a Collision*, and a clean biquaternion many-body kinematics is not developed here.

4. **Rest mass as a norm.** The identity $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2c^2$ makes the rest mass the biquaternion norm of the momentum. Does the framework constrain the possible mass spectrum in any way, or is $m$ an arbitrary parameter of the same kind as in the standard theory?

5. **Coupling to the informational sector.** The particle is described entirely in $\mathbb{B}_{\Phi}$. Whether there is a kinematical coupling between a worldline and the informational sector $\mathbb{B}_{\Psi}$ — beyond the Lorentz action of the rotor — is not addressed here; it is the central open question of the foundational article *Introduction to the Biquaternion Universe*, and it is outside the scope of a classical kinematic account.

The conventions of the construction are those of the following companion articles:

- Companion article *Introduction to the Biquaternion Universe*, for the notation, the biquaternion norm and the sector structure.
- Companion article *Algebra and Element Conventions*, for the algebra and basis, the four conjugations, the real subspaces and the metric (its three levels are ruled on in *The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra*).
- Companion article *The Lorentz Transformation as a Biquaternionic Rotation*, for the boost rotor and the transformation of the four-vector.
- Companion article *The Lorentz Force in Biquaternion Form*, for the equation of motion in an external field.
- Companion article *The Relativistic Particle in an External Field, in Biquaternionic Form*, for the coupled particle–field system.
- Companion article *Noether's Theorem in Biquaternionic Form*, for the conserved currents of the particle and the field.
- Companion article *Exercise: Four-Momentum Conservation in a Collision*, for the conservation kinematics used above.

## Summary

The relativistic particle is a timelike worldline in the material sector $\mathbb{B}_{\Phi}$,

$$
\tilde R_\Phi(\tau) = i r'_{t}\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,
\qquad
d\tau^2 = -\frac{1}{c^2}\langle d\tilde R_\Phi\rangle_{\natural} = d{r'_{t}}^2 - \frac{dr_x^2+dr_y^2+dr_z^2}{c^2},
$$

along which the four-velocity

$$
\tilde{V}_{\Phi} = \frac{d\tilde R_\Phi}{d\tau} = \gamma\left(ic\,e_t + \vec v\right),
\qquad
\gamma = \frac{1}{\sqrt{1-\vec v^2/c^2}},
$$

satisfies the unit-norm condition $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -c^2$. The four-momentum

$$
\tilde{P}_{\Phi} = m\tilde{V}_{\Phi} = i\,\frac{E}{c}\,e_t + \vec p,
\qquad
E = \gamma mc^2,
\quad
\vec p = \gamma m\vec v,
$$

satisfies the mass-shell relation $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2c^2$, equivalently $E^2 = \vec p^2c^2 + m^2c^4$. The rapidity $\theta_{\mathrm{rpd}}$, with $v = c\tanh\theta_{\mathrm{rpd}}$ and $\gamma = \cosh\theta_{\mathrm{rpd}}$, makes the four-velocity $\tilde{V}_{\Phi} = ic\cosh\theta_{\mathrm{rpd}}\,e_t + c\sinh\theta_{\mathrm{rpd}}\,\vec u$ and makes collinear velocity addition the sum of rapidities. The free action is the invariant length

$$
S[\tilde R_\Phi] = -mc\int\sqrt{-\,d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural}}
= -mc^2\int\frac{dr'_t}{\gamma},
\qquad
\mathrm{Lag}(\vec v) = -\frac{mc^2}{\gamma},
$$

whose canonical momentum is $\vec p = \gamma m\vec v$ and whose equation of motion is $\tilde{P}_{\Phi} = \mathrm{const}$. The non-relativistic limit gives $\tilde{V}_{\Phi} = ic\,e_t + \vec v$, $E = mc^2 + \vec p^2/2m$ and $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2c^2 + O(v^4/c^2)$.

The interval is the biquaternion norm, the mass shell is its level set, the causal trichotomy is its sign, and the frame transformation is a rotor conjugation; the rest is standard relativistic mechanics transcribed into the algebra.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra; quaternion basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$, central |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{H}, \mathbb{B}_{C}$ | Real-quaternion subspace; complex scalar line (centre) |
| ${}^{\natural},\ \bar{\cdot},\ {}^{*}=({}^{\natural})^{\,*},\ {}^\flat=-{}^{*}$ | Quaternion, complex, Hermitian, anti-Hermitian conjugations |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\imath} Q_{\imath}^2$ | Biquaternion norm (level 1: identity on $\mathbb{C}$) |
| $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Four-position, in $\mathbb{B}_{\Phi}$ |
| $d\tau^2 = -\langle d\tilde R_\Phi\rangle_{\natural}/c^2$ | Proper time |
| $\tilde{V}_{\Phi} = \gamma(ic\,e_t + \vec v)$, $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -c^2$ | Four-velocity, unit timelike |
| $\gamma = 1/\sqrt{1-\vec v^2/c^2}$ | Lorentz factor |
| $\theta_{\mathrm{rpd}}$, $v = c\tanh\theta_{\mathrm{rpd}}$, $\gamma=\cosh\theta_{\mathrm{rpd}}$ | Rapidity |
| $\tilde{P}_{\Phi} = m\tilde{V}_{\Phi} = iE/c\,e_t + \vec p$ | Four-momentum |
| $E = \gamma mc^2$, $\vec p = \gamma m\vec v$ | Energy and momentum |
| $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2c^2$ | Mass-shell relation |
| $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rpd}}}{2} + i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u$, $\tilde U_{\Psi,\mathrm b}\tilde U_{\Psi,\mathrm b}^{\natural}=e_t$ | Boost rotor, in $\mathbb{B}_{\Psi}$ |
| $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}$ | Rotor conjugation on $\mathbb{B}_{\Phi}$ |
| $S = -mc\int\sqrt{-d\tilde R_\Phi\,d\tilde{R}_\Phi^{\natural}}$, $\mathrm{Lag} = -mc^2/\gamma$ | Free action and Lagrangian |
| $c = 1/\sqrt{\epsilon\mu}$, $c_0$ | Speed of light in the medium; in vacuum |

## Further Reading

- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the relativistic particle's action, proper time, four-momentum and mass shell.
- Wolfgang Rindler, *Relativity: Special, General, and Cosmological* (Oxford, 2006), for the worldline formulation, rapidity and velocity addition.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the relativistic kinematics of a particle and the relativistic Lagrangian.
- Hermann Minkowski, "Space and Time" (1908), reprinted in *The Principle of Relativity* (Dover), for the four-dimensional formulation of particle kinematics.
- Ludwik Silberstein, *The Theory of Relativity* (Macmillan, 1914), for the quaternion and complex-vector treatment of relativistic kinematics.
- E. T. Whittaker, *A History of the Theories of Aether and Electricity*, Vol. 2 (Nelson, 1953), for the historical development of relativistic particle dynamics.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor formulation of Lorentz transformations and the proper-time parametrization of worldlines.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the even-subalgebra treatment of relativistic kinematics.
