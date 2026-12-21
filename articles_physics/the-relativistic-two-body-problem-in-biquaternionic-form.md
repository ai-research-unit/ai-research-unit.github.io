# __The Relativistic Two-Body Problem in Biquaternionic Form__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/the-relativistic-two-body-problem-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion article *Relativistic Mechanics in Biquaternionic Form* established the biquaternion dictionary for a single relativistic particle. The four-position, four-velocity, four-momentum, four-force, and four-current are elements of the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ of the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$; the mass-shell relation is the biquaternion-norm condition $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -m^2$; and the Lorentz transformation acts on four-vectors by rotor conjugation $\tilde{Q} \mapsto \tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$, with $\tilde U_{\mathrm{lor}}$ the Lorentz rotor, a unit-norm biquaternion. The companion article *The Lorentz Transformation as a Biquaternionic Rotation* supplied the boost biquaternion and its relation to the four-velocity.

This article extends that dictionary to the simplest system of more than one body: **two relativistic bodies**. The two bodies carry four-momenta $\tilde{P}_{\Phi,1}, \tilde{P}_{\Phi,2} \in \mathbb{B}_{\Phi}$; their interaction is left unspecified, because the two-body problem at the level analysed here is a question of kinematics, and that is exactly the level at which it is a question about the algebra. Three features make the biquaternion formulation natural:

1. **The four-momenta add inside $\mathbb{B}_{\Phi}$.** Since $\mathbb{B}_{\Phi}$ is a real vector space, $\tilde{P}_{\Phi} = \tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2}$ is again an element of $\mathbb{B}_{\Phi}$; its scalar–vector split is the split into total energy and total momentum.

2. **The pair's invariant mass is a biquaternion norm.** The mass of a single body is fixed by $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2$; the mass of the pair by the same operation applied to the sum, $\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural} = -M^2$. No new primitive is needed.

3. **The centre-of-momentum frame is a rotor.** The frame in which the total three-momentum vanishes is reached by a single boost biquaternion built from $\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$, exactly as the rest frame of a single particle is reached from its four-velocity.

The article is the foundation for the later exercise on the relativistic kinematics of a two-body decay, so the kinematics are worked out explicitly: the centre-of-momentum energies and momentum, the relative rapidity, the invariant mass, the boost to an arbitrary frame, and the reduction to an effective one-body problem. A decay is the special case in which the total four-momentum is that of a single body at rest.

The conventions are those of the companion articles: the algebra $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with quaternion basis $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ and $\vec e_{\imath}^2 = -e_t$; the scalar imaginary $i$ with $i^2 = -1$; the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ (imaginary scalar part, real vector part) and the Hermitian subspace $\mathbb{B}_{\Psi}$; the real-quaternion subspace $\mathbb{B}_{H}$ and the complex subspace $\mathbb{B}_{C}$; the biquaternion norm $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$; and the rotor conjugation $\tilde{Q} \mapsto \tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ with $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural} = e_t$, which implements the Lorentz transformation. Throughout, lengths and times are measured in one unit, so the speed of light is one; $\vec v$ denotes particle velocities.

## The Two Four-Momenta in the Material Sector

The first body has rest mass $m_1$, velocity $\vec v_1$, and four-momentum

$$
\tilde{P}_{\Phi,1} = m_1\tilde{V}_{\Phi,1} = iE_1\,e_t + \vec p_1,
\qquad
E_1 = \gamma_1 m_1,
\qquad
\vec p_1 = \gamma_1 m_1 \vec v_1,
$$

with $\gamma_1 = (1 - \vec v_1^{2})^{-1/2}$. The second body is described identically with label $2$. Since the scalar part is imaginary and the vector part is real, both $\tilde{P}_{\Phi,1}$ and $\tilde{P}_{\Phi,2}$ lie in the anti-Hermitian subspace $\mathbb{B}_{\Phi}$, as required of every four-momentum.

Each four-momentum satisfies the **mass-shell relation**

$$
\langle\tilde{P}_{\Phi,a}\rangle_{\natural} = \tilde{P}_{\Phi,a}\tilde{P}_{\Phi,a}^{\natural} = -E_a^2 + \vec p_a^2 = -m_a^2,
\qquad a = 1, 2,
$$

which is the biquaternion form of $E_a^2 = \vec p_a^2 + m_a^2$. The **four-velocities** are

$$
\tilde{V}_{\Phi,a} = \gamma_a\left(i\,e_t + \vec v_a\right),
\qquad
\langle\tilde{V}_{\Phi,a}\rangle_{\natural} = -1,
$$

which are the elements of $\mathbb{B}_{\Phi}$ of negative norm.

### The Invariant Pairing on $\mathbb{B}_{\Phi}$

In order to combine the two four-momenta we need the symmetric bilinear form associated with the quadratic form $\langle\tilde Q,\tilde Q\rangle_{\natural}$. For $\tilde Q_2, \tilde{Q}_1 \in \mathbb{B}_{\Phi}$ define

$$
\langle \tilde Q_2, \tilde{Q}_1\rangle := \mathrm{Sc}\!\left(\tilde Q_2\tilde{Q}_1^{\natural}\right).
$$

For elements of $\mathbb{B}_{\Phi}$ this is **real**: writing $\tilde Q_2 = iq'_{2t}\,e_t + \vec q_2$ and $\tilde{Q}_1 = iq'_{1t}\,e_t + \vec q_1$ with real $q'_{1t}, q'_{2t}$ and real $\vec q_1, \vec q_2$, one has

$$
\langle \tilde Q_2,\tilde{Q}_1\rangle = (iq'_{2t})(iq'_{1t}) + \vec q_2\cdot\vec q_1 = -q'_{2t}q'_{1t} + \vec q_2\cdot\vec q_1.
$$

The pairing is symmetric, bilinear, and non-degenerate, and it reproduces the biquaternion norm on the diagonal:

$$
\langle \tilde Q_2, \tilde Q_2\rangle = \langle\tilde Q_2\rangle_{\natural}.
$$

Its inertia is $(3,1)$ in the basis $\{ie_t, \vec e_x, \vec e_y, \vec e_z\}$: the temporal direction contributes $-1$ and the three spatial directions contribute $+1$. This is the same sign pattern as the biquaternion norm of $\mathbb{B}_{\Phi}$.

For the four-momenta the pairing reads

$$
\langle \tilde{P}_{\Phi,1}, \tilde{P}_{\Phi,2}\rangle = -E_1E_2 + \vec p_1\cdot\vec p_2,
$$

which is the Minkowski inner product of the two four-momenta in the $i r'_t$ convention, with real time components $E_a$. In particular, for the four-velocities,

$$
\langle \tilde{V}_{\Phi,1}, \tilde{V}_{\Phi,2}\rangle = -\gamma_1\gamma_2\left(1 - \vec v_1\cdot\vec v_2\right).
$$

The pairing is invariant under rotor conjugation. Indeed $\langle\tilde Q,\tilde Q\rangle_{\natural}$ is invariant, and $\langle\cdot,\cdot\rangle$ is the polarization of $\langle\cdot,\cdot\rangle_{\natural}$; since rotor conjugation is linear on $\mathbb{B}_{\Phi}$, the invariance of the quadratic form implies the invariance of its polarization.

## The Total Four-Momentum and Its Norm

The **total four-momentum** of the pair is the sum

$$
\tilde{P}_{\Phi} = \tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2} = i(E_1+E_2)\,e_t + (\vec p_1+\vec p_2).
$$

Because $\mathbb{B}_{\Phi}$ is a real vector space, $\tilde{P}_{\Phi} \in \mathbb{B}_{\Phi}$: the total energy is $E_1+E_2$, the total momentum $\vec p_1+\vec p_2$. In the biquaternion formulation this is the statement that $\mathbb{B}_{\Phi}$ is closed under addition.

The biquaternion norm is multiplicative on $\mathbb{B}$ but **not additive**. For any $\tilde Q_2, \tilde{Q}_1 \in \mathbb{B}$,

$$
\langle\tilde Q_2+\tilde{Q}_1\rangle_{\natural} = (\tilde Q_2+\tilde{Q}_1)(\tilde Q_2^{\natural}+\tilde{Q}_1^{\natural})
= \langle\tilde Q_2\rangle_{\natural} + \langle\tilde{Q}_1\rangle_{\natural} + \tilde Q_2\tilde{Q}_1^{\natural} + \tilde{Q}_1\tilde Q_2^{\natural}.
$$

Since $\tilde{Q}_1\tilde Q_2^{\natural} = \overline{\tilde Q_2\tilde{Q}_1^{\natural}}$ and a biquaternion plus its quaternion conjugate is twice its scalar part, the last two terms combine into $2\,\mathrm{Sc}(\tilde Q_2\tilde{Q}_1^{\natural})$. For elements of $\mathbb{B}_{\Phi}$ this gives the **polarization identity**

$$
\langle\tilde Q_2+\tilde{Q}_1\rangle_{\natural} = \langle\tilde Q_2\rangle_{\natural} + \langle\tilde{Q}_1\rangle_{\natural} + 2\langle \tilde Q_2, \tilde{Q}_1\rangle.
$$

The mixed term is the whole content of the two-body problem: it is the invariant that knows about the relative motion.

### Where the Invariant Mass Is Defined

The **invariant mass** $M$ of the pair is defined, exactly as for a single body, by the biquaternion norm of the total four-momentum:

$$
\langle\tilde{P}_{\Phi}\rangle_{\natural} = \tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -M^2, \qquad M \ge 0.
$$

Using the polarization identity and the mass-shell relation $\langle\tilde{P}_{\Phi,a}\rangle_{\natural} = -m_a^2$, this is

$$
-M^2 = -m_1^2 - m_2^2 + 2\langle \tilde{P}_{\Phi,1}, \tilde{P}_{\Phi,2}\rangle,
$$

or, equivalently,

$$
M^2 = m_1^2 + m_2^2 - 2\langle \tilde{P}_{\Phi,1}, \tilde{P}_{\Phi,2}\rangle.
$$

In components, expanding the total four-momentum directly,

$$
M^2 = (E_1+E_2)^2 - (\vec p_1+\vec p_2)^2,
$$

which is the standard invariant mass of a two-body system. The name "invariant" is the statement that $\langle\tilde{P}_{\Phi}\rangle_{\natural}$ is unchanged by rotor conjugation; $M$ is also called the **centre-of-momentum energy** of the pair.

Two structural facts follow. First, the total four-momentum of two future-directed timelike four-momenta is again future-directed timelike; the future cone is convex. Second, the invariant mass of the pair is bounded below by the sum of the rest masses,

$$
M \ge m_1 + m_2,
$$

with equality if and only if $\vec v_1 = \vec v_2$. Both follow below from $\cosh\theta_{\mathrm{rap},\mathrm{rel}}\ge1$.

## Conservation in the Biquaternion Formulation

For a system of two bodies that interact only with each other, the total four-momentum is conserved. In the biquaternion formulation the conservation law is a single equation for an element of $\mathbb{B}_{\Phi}$:

$$
\tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2} = \text{constant}
\qquad\Longleftrightarrow\qquad
\frac{d}{dr'_t}\left(\tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2}\right) = 0,
$$

where $r'_t$ is the time coordinate of a fixed inertial frame. Introducing the coordinate-time four-forces $\tilde{\mathcal F}_{\mathrm{frc},a} = d\tilde{P}_{\Phi,a}/dr'_t$, this reads

$$
\tilde{\mathcal F}_{\mathrm{frc},1} + \tilde{\mathcal F}_{\mathrm{frc},2} = 0.
$$

Because the decomposition into scalar (time) and vector (space) parts is by real-linear projections, the single biquaternion equation is equivalent to the separate conservation of total energy and total three-momentum in the chosen frame:

$$
\frac{d}{dr'_t}(E_1+E_2) = 0,
\qquad
\frac{d}{dr'_t}(\vec p_1+\vec p_2) = 0.
$$

Two comments are in order. First, the conservation law is **Lorentz covariant**: if $\tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2}$ is constant in one inertial frame, then applying the same rotor conjugation to both sides, $\tilde U_{\mathrm{lor}}\tilde{P}_{\Phi,1}\tilde U_{\mathrm{lor}}{}^{*} + \tilde U_{\mathrm{lor}}\tilde{P}_{\Phi,2}\tilde U_{\mathrm{lor}}{}^{*} = \tilde U_{\mathrm{lor}}(\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2})\tilde U_{\mathrm{lor}}{}^{*}$, shows that it is constant in every inertial frame. The statement of conservation is a statement about an element of $\mathbb{B}_{\Phi}$, and the element transforms as a whole. Second, the four-forces above are differentiated with respect to a **common** coordinate time. Differentiating instead with respect to each body's proper time introduces the factors $\gamma_a$, since $d\tau_a = dr'_t/\gamma_a$; the common coordinate time is the natural choice for a two-body conservation law.

When the two bodies are not isolated but are subject to external four-forces, the individual four-momenta change and the sum is no longer conserved. The external-field case is the subject of the companion article on the relativistic particle in an external field; here the sum is conserved and is the natural constant of the motion.

## The Centre-of-Momentum Frame

The **centre-of-momentum (COM) frame** is an inertial frame in which the total three-momentum vanishes:

$$
\vec p_1^* + \vec p_2^* = 0.
$$

Asterisks on scalars denote quantities in this frame. Four-momenta carry the frame label instead, $\tilde P_{\Phi,\mathrm{CM}}$, because the star is reserved for the Hermitian conjugation, under which a real four-momentum changes sign, $\tilde P_{\Phi}^{*}=-\tilde P_{\Phi}$. In the biquaternion formulation the condition is that the vector part of the total four-momentum vanishes, so that $\tilde{P}_{\Phi}$ is a pure imaginary scalar:

$$
\tilde{P}_{\Phi,\mathrm{CM}} = \tilde U_{\mathrm{CM}}\,\tilde{P}_{\Phi}\,\tilde U_{\mathrm{CM}}^{*} = iM\,e_t.
$$

The sign is fixed by the physical branch $E^* = M > 0$, possible because a future-timelike four-vector can always be rotated to the time axis by a boost. Writing $\tilde{P}_{\Phi}/M$ for the unit four-velocity of the pair, the companion article's relation gives

$$
\boxed{\;
\tilde U_{\mathrm{CM}} = \sqrt{-\frac{i}{M}\,\tilde{P}_{\Phi}^{\natural}},
\qquad
\tilde U_{\mathrm{CM}}\tilde U^{\natural}_{\mathrm{CM}} = e_t\;}.
$$

Its rapidity $\theta_{\mathrm{rap}}$ satisfies $\cosh\theta_{\mathrm{rap}} = E_{\mathrm{tot}}/(M)$ and $\sinh\theta_{\mathrm{rap}}\,\vec u = \vec P_{\mathrm{tot}}/M$, so its velocity is $\vec V_{\mathrm{CM}} = \vec P_{\mathrm{tot}}/E_{\mathrm{tot}}$; the branch with $\mathrm{Sc}(\tilde U_{\mathrm{CM}}) > 0$ is the physical one. The frame is unique up to spatial rotations, which leave $\tilde{P}_{\Phi,\mathrm{CM}} = iM\,e_t$ unchanged.

### Constituent Energies and Momentum

In the COM frame the two four-momenta are

$$
\tilde{P}_{\Phi,1,\mathrm{CM}} = iE_1^*\,e_t + \vec p_\Phi^*,
\qquad
\tilde{P}_{\Phi,2,\mathrm{CM}} = iE_2^*\,e_t - \vec p_\Phi^*,
$$

with $\vec p^* = \vec p_1^* = -\vec p_2^*$. Summing and comparing with $\tilde{P}_{\Phi,\mathrm{CM}} = iM\,e_t$ gives

$$
E_1^* + E_2^* = M.
$$

The mass-shell relations give

$$
E_1^{*2} = m_1^2 + p^{*2},
\qquad
E_2^{*2} = m_2^2 + p^{*2},
$$

where $p^{*2} = \vec p^*\cdot\vec p^*$. Subtracting the two shell relations eliminates $p^*$ and yields $E_1^{*2} - E_2^{*2} = (m_1^2-m_2^2) = (E_1^*-E_2^*)(E_1^*+E_2^*)$, so that $E_1^*-E_2^* = (m_1^2-m_2^2)/M$. Combining this with $E_1^*+E_2^* = M$ gives the explicit energies

$$
E_1^* = \frac{\left(M^2 + m_1^2 - m_2^2\right)}{2M},
\qquad
E_2^* = \frac{\left(M^2 + m_2^2 - m_1^2\right)}{2M}.
$$

Substituting $E_1^*$ into the mass shell then gives the COM momentum magnitude

$$
p^* = \frac{1}{2M}\sqrt{\left[M^2 - (m_1+m_2)^2\right]\left[M^2 - (m_1-m_2)^2\right]}.
$$

The radicand is non-negative when $M \ge m_1+m_2$: a pair with relative motion has at least the rest energy of its constituents. At $M = m_1+m_2$ the momentum vanishes and the two bodies are at relative rest. The speeds are $v_a^* = p^*/E_a^*$, so $\tanh(\theta_{\mathrm{rap}})^{*}_a = p^*/E_a^*$ for the individual COM rapidities.

## The Relative Four-Velocity and the Relative Rapidity

The COM frame exhibits the two bodies moving in opposite directions, but the invariant that governs the pair is the relative motion. The **relative four-velocity** is the four-velocity of body 2 as seen in the rest frame of body 1. It is obtained by rotor conjugation with the boost biquaternion $\tilde U_1 = \sqrt{-i(\tilde{V}_{\Phi,1})^{\natural}}$ that carries body 1 to rest:

$$
\tilde{V}_{\Phi,2|1} = \tilde U_1\,\tilde{V}_{\Phi,2}\,\tilde U_1^{*}
= i\,\gamma_{\mathrm{rel}}\,e_t + \gamma_{\mathrm{rel}}\,\vec v_{\mathrm{rel}},
$$

where $\vec v_{\mathrm{rel}}$ is the velocity of body 2 in the rest frame of body 1 and

$$
\gamma_{\mathrm{rel}} = \frac{1}{\sqrt{1 - v_{\mathrm{rel}}^{2}}}
$$

is the corresponding Lorentz factor. The four-vector lies in $\mathbb{B}_{\Phi}$ with $\langle\tilde{V}_{\Phi,2|1}\rangle_{\natural} = -1$, hence is timelike.

Because the pairing is invariant under rotor conjugation, the relative Lorentz factor can be read off directly from the two four-velocities without performing the boost:

$$
\gamma_{\mathrm{rel}} = -\langle \tilde{V}_{\Phi,1}, \tilde{V}_{\Phi,2}\rangle
= \gamma_1\gamma_2\left(1 - \vec v_1\cdot\vec v_2\right).
$$

This quantity is $\ge 1$, since it is a Lorentz factor, and it equals $1$ exactly when $\vec v_1 = \vec v_2$. Introducing the **relative rapidity** $\theta_{\mathrm{rap},\mathrm{rel}}$ by $\cosh\theta_{\mathrm{rap},\mathrm{rel}} = \gamma_{\mathrm{rel}}$, the relative speed is $v_{\mathrm{rel}} = \tanh\theta_{\mathrm{rap},\mathrm{rel}}$. In terms of the two velocities in an arbitrary frame,

$$
v_{\mathrm{rel}} = \frac{\sqrt{\left|\vec v_1-\vec v_2\right|^2 - 1\left|\vec v_1\times\vec v_2\right|^2}}{1 - \vec v_1\cdot\vec v_2},
$$

which reduces to the Galilean $|\vec v_2-\vec v_1|$ when both speeds are small. The rapidities compose additively along the common axis of relative motion:

$$
\theta_{\mathrm{rap},\mathrm{rel}} = (\theta_{\mathrm{rap}})^{*}_1 + (\theta_{\mathrm{rap}})^{*}_2,
\qquad
\tanh(\theta_{\mathrm{rap}})^{*}_a = \frac{p^*}{E_a^*},
$$

with the two bodies moving in opposite directions in the COM frame. This is the relativistic velocity-composition law: the relative rapidity is the sum of the two COM rapidities.

## The Invariant Mass of the Pair

Combining the mass-shell relations with the polarization identity gives the invariant mass of the pair in terms of the individual masses and the relative motion:

$$
\boxed{\;
M^2 = m_1^2 + m_2^2 + 2m_1m_2\cosh\theta_{\mathrm{rap},\mathrm{rel}}\;}.
$$

This is the central relation of the two-body kinematics. It exhibits the three contributions to the pair's rest energy: the two rest energies and the relative kinetic energy, the latter encoded in $\cosh\theta_{\mathrm{rap},\mathrm{rel}}$. Since $\cosh\theta_{\mathrm{rap},\mathrm{rel}} \ge 1$, it immediately gives the subadditivity bound

$$
M^2 \ge \left(m_1^2 + m_2^2 + 2m_1m_2\right) = (m_1+m_2)^2,
$$

hence $M \ge m_1+m_2$, with equality if and only if the relative rapidity vanishes, that is, if and only if the two bodies are at relative rest. The pair's mass is thus the invariant that measures the energy locked in the relative motion.

Two special cases are worth recording. First, if the two bodies are at relative rest, $\theta_{\mathrm{rap},\mathrm{rel}} = 0$ and $M = m_1+m_2$: the masses add. Second, if body 2 is at rest in the chosen frame (a fixed-target configuration, with $\vec v_2 = 0$ and $\vec v_1 = \vec v$), then $\gamma_{\mathrm{rel}} = \gamma_1$ and

$$
M^2 = m_1^2 + m_2^2 + 2m_2E_1,
$$

where $E_1 = \gamma_1 m_1$ is the energy of the incident body. This is the standard fixed-target invariant mass, expressed through the pairing as $\langle \tilde{P}_{\Phi,1}, \tilde{P}_{\Phi,2}\rangle = -E_1m_2$. Both follow from the same biquaternion-norm identity.

## Two-Body Kinematics: The Decay Configuration

The two-body decay is the special case of the preceding kinematics in which the total four-momentum is that of a single body at rest. Let a body of mass $M$ decay into two bodies of masses $m_1$ and $m_2$:

$$
A \;\longrightarrow\; 1 + 2,
\qquad
\tilde{P}_{\Phi,A} = \tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2}.
$$

In the rest frame of $A$ the parent four-momentum is $\tilde{P}_{\Phi,A} = iM\,e_t$, so the rest frame of the parent **is** the COM frame of the two daughters, and the results above apply unchanged. The conservation law is the biquaternion equation $\tilde{P}_{\Phi,A} = \tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$; its scalar and vector parts are energy and three-momentum conservation, and its biquaternion norm is $\langle\tilde{P}_{\Phi,A}\rangle_{\natural} = -M^2 = \langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural}$.

The daughter quantities in the parent rest frame are therefore

$$
E_1^* = \frac{\left(M^2 + m_1^2 - m_2^2\right)}{2M},
\qquad
E_2^* = \frac{\left(M^2 + m_2^2 - m_1^2\right)}{2M},
$$

$$
\vec p_1^* = -\vec p_2^* = \vec p^*,
\qquad
p^* = \frac{1}{2M}\sqrt{\left[M^2 - (m_1+m_2)^2\right]\left[M^2 - (m_1-m_2)^2\right]},
$$

with speeds $v_a^* = p^*/E_a^*$. The decay is kinematically allowed if and only if $M \ge m_1+m_2$; at $M = m_1+m_2$ the daughters emerge at rest (threshold), and for $M > m_1+m_2$ they emerge back to back with equal and opposite momenta. The **released energy** is

$$
Q = (M - m_1 - m_2) = \left(E_1^* - m_1\right) + \left(E_2^* - m_2\right),
$$

which is the total kinetic energy of the daughters in the parent rest frame, split in the ratio $(E_1^*-m_1)/(E_2^*-m_2) = m_2/m_1$ in the non-relativistic limit derived below.

If the parent is moving in the laboratory frame with velocity $\vec V$, the daughter four-momenta are obtained from their rest-frame values by the Hermitian pair $\tilde{P}_{\Phi,a} = \tilde U_{\Psi,\mathrm b}\tilde{P}_{\Phi,a,\mathrm{CM}}\tilde U_{\Psi,\mathrm b}^{*}$, where $\tilde U_{\Psi,\mathrm b}$ is the **inverse** of the rotor that carries the laboratory frame to the parent rest frame — the quaternion conjugate of $\tilde U_{\mathrm{CM}}$ of the preceding section. The middle factor is the four-momentum in the parent rest frame; it carries no star, since the star on the right factor is the conjugation that makes the two-sided operator:

$$
\tilde U_{\Psi,\mathrm b} = \tilde U^{\natural}_{\mathrm{CM}} = \cosh\frac{\theta_{\mathrm{rap}}}{2} - i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_V,
\qquad
\tanh\theta_{\mathrm{rap}} = V,
$$

the sign of the vector part being opposite to that of the lab-to-rest rotor. The direction resides in that sign alone, and cannot be reversed by transposing the conjugation: a pure boost rotor is Hermitian, $\tilde U_{\Psi,\mathrm b}^{*} = \tilde U_{\Psi,\mathrm b}$, so $\tilde U_{\Psi,\mathrm b}\tilde{P}_{\Phi,a,\mathrm{CM}}\tilde U_{\Psi,\mathrm b}^{*}$ and $\tilde U_{\Psi,\mathrm b}^{*}\tilde{P}_{\Phi,a,\mathrm{CM}}\tilde U_{\Psi,\mathrm b}$ are the same expression. Note also that the quaternion conjugate is *not* the Hermitian conjugate here, since $\tilde U^{\natural}_{\mathrm{CM}} \neq \tilde U_{\mathrm{CM}}^{*}$ for a pure boost.

In components this is the standard Lorentz transformation of a four-momentum,

$$
E_a = \gamma\left(E_a^* + \vec V\cdot\vec p_a^*\right),
\qquad
\vec p_a = \vec p_a^* + \frac{\gamma-1}{V^2}\left(\vec V\cdot\vec p_a^*\right)\vec V + \gamma\,E_a^*\vec V,
$$

with $\gamma = \cosh\theta_{\mathrm{rap}}$. Writing $\cos\theta_a^*$ for the angle between $\vec V$ and $\vec p_a^*$, the lab energy takes the compact form

$$
E_a = \gamma E_a^*\left(1 + Vv_a^*\cos\theta_a^*\right),
$$

so that for a given daughter the lab energy ranges from $\gamma E_a^*(1 - Vv_a^*)$ (emitted backward) to $\gamma E_a^*(1 + Vv_a^*)$ (emitted forward). These translate a decay computed in the parent rest frame into the laboratory frame.

## Reduction to the Effective One-Body Problem

The invariance of $M$ suggests a reduction of the two-body kinematics to a one-body problem. The reduction that is exact and convention-free is kinematic. In the COM frame the pair is described by the single relative momentum $\vec p^*$, and the individual momenta are fixed by $\vec p_1^* = -\vec p_2^* = \vec p^*$ together with the mass-shell constraints. The pair's invariant mass is then the energy of that single relative degree of freedom:

$$
\boxed{\;
M = E_1^* + E_2^*
= \sqrt{m_1^2 + p^{*2}} + \sqrt{m_2^2 + p^{*2}}\;}.
$$

This is an exact one-body dispersion relation for the relative motion, and it can be inverted for the relative momentum:

$$
p^{*2} = \frac{\left[M^2 - (m_1+m_2)^2\right]\left[M^2 - (m_1-m_2)^2\right]}{4M^2}.
$$

The single degree of freedom $\vec p^*$, with the dispersion relation above, is the kinematic content of "the two-body problem reduces to an effective one-body problem". The total (COM) motion is free, since $\tilde{P}_{\Phi}$ is conserved; only the relative motion carries dynamical information.

In the non-relativistic limit the dispersion relation becomes that of a particle of the **reduced mass**

$$
\mu = \frac{m_1m_2}{m_1+m_2},
$$

since expanding the two square roots gives

$$
M = (m_1+m_2) + \frac{p^{*2}}{2\mu} + O\!\left(p^{*4}\right).
$$

Thus the leading non-relativistic reduction is the familiar one: a fictitious body of mass $\mu$ carrying the relative momentum $\vec p^*$ and the relative kinetic energy. The exact dynamical reduction of two **interacting** relativistic bodies to a single one-body equation is more delicate: the interaction must be specified together with a synchronisation convention between the two worldlines, and different conventions give inequivalent effective equations. The kinematic reduction above is independent of such choices and is all that is required for the decay kinematics.

## The Non-Relativistic Limit

The non-relativistic limit provides an independent consistency check against the known Newtonian two-body results. Let $\vec v_1, \vec v_2$ be small.

**Invariant mass.** Expanding $\cosh\theta_{\mathrm{rap},\mathrm{rel}} = 1 + (\theta_{\mathrm{rap}})^{2}_{\mathrm{rel}}/2 + O((\theta_{\mathrm{rap}})^{4}_{\mathrm{rel}})$ with $\theta_{\mathrm{rap},\mathrm{rel}} \approx v_{\mathrm{rel}}$,

$$
M^2 = (m_1+m_2)^2 + m_1m_2\,(\theta_{\mathrm{rap}})^{2}_{\mathrm{rel}} + O\!\left(v_{\mathrm{rel}}^4\right),
$$

and taking the square root,

$$
M = (m_1+m_2) + \frac{1}{2}\mu v_{\mathrm{rel}}^2 + O\!\left(v_{\mathrm{rel}}^4\right).
$$

The invariant mass is the rest energy plus the relative kinetic energy computed with the reduced mass — exactly the Newtonian energy of the relative motion.

**COM frame.** The COM boost velocity is $\vec V_{\mathrm{CM}} = \vec P_{\mathrm{tot}}/E_{\mathrm{tot}}$. Expanding with $\vec p_a \approx m_a\vec v_a$ and $E_{\mathrm{tot}} \approx (m_1+m_2)$,

$$
\vec V_{\mathrm{CM}} \approx \frac{m_1\vec v_1 + m_2\vec v_2}{m_1+m_2},
$$

the Newtonian centre-of-mass velocity. In this frame the individual velocities are $\vec v_1^* \approx -m_2\vec v_{\mathrm{rel}}/(m_1+m_2)$ and $\vec v_2^* \approx m_1\vec v_{\mathrm{rel}}/(m_1+m_2)$, and the total kinetic energy $\tfrac12m_1v_1^{*2} + \tfrac12m_2v_2^{*2} = \tfrac12\mu v_{\mathrm{rel}}^2$ is the relative kinetic energy with the reduced mass.

**Momentum and energies.** The COM momentum is $p^* \approx \mu v_{\mathrm{rel}}$, and the individual kinetic energies are

$$
E_1^* - m_1 \approx \frac{m_2}{m_1+m_2}\cdot\frac{1}{2}\mu v_{\mathrm{rel}}^2,
\qquad
E_2^* - m_2 \approx \frac{m_1}{m_1+m_2}\cdot\frac{1}{2}\mu v_{\mathrm{rel}}^2,
$$

which sum to the total relative kinetic energy.

**Decay.** For a decay with $M = m_1+m_2+Q$ and $Q \ll (m_1+m_2)$, the non-relativistic partition of the released energy is

$$
E_1^* - m_1 \approx \frac{m_2}{m_1+m_2}\,Q,
\qquad
E_2^* - m_2 \approx \frac{m_1}{m_1+m_2}\,Q,
$$

the light daughter carrying the larger share. The conservation law $\tilde{P}_{\Phi,A} = \tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$ likewise reduces to the separate Galilean conservation of mass plus kinetic energy, and of three-momentum. Every Newtonian two-body result is recovered.

## The Breit Equation: The First Relativistic Two-Body Dynamics

Everything above is kinematic. The first systematic dynamics of two interacting relativistic spin-$\tfrac12$ particles is the **Breit equation** (Breit 1929), also called the **Dirac–Coulomb–Breit equation**. For $N$ particles it reads

$$i\frac{\partial\theta_{\mathrm{rap}}}{\partial  r'_t} = \left(\sum_i  H_{\mathrm D}(i) + \sum_{\imath>j}\frac{q_iq_j}{r_{ij}} + \sum_{\imath>j} B_{ij}\right)\theta_{\mathrm{rap}} ,
$$

where $H_{\mathrm D}(i)$ is the one-particle Dirac Hamiltonian of particle $i$, the Coulomb term is instantaneous, and the **Breit operator**

$$
B_{ij} = -\frac{1}{2r_{ij}}\left[\boldsymbol\alpha(i)\cdot\boldsymbol\alpha(j) + \frac{\left(\boldsymbol\alpha(i)\cdot\vec r_{ij}\right)\left(\boldsymbol\alpha(j)\cdot\vec r_{ij}\right)}{r_{ij}^2}\right]
$$

adds the magnetic and retardation corrections of order $1$. The wave function $\theta_{\mathrm{rap}}$ is a $4^N$-component spinor, the tensor product of $N$ Dirac spinors.

The one-particle Dirac Hamiltonians together with the instantaneous Coulomb term form the **Dirac–Coulomb** operator; adding $B$ gives the **Dirac–Coulomb–Breit** Hamiltonian $H_{\mathrm{DCB}}$. In the non-relativistic reduction it becomes the **Breit–Pauli** Hamiltonian, a sum of terms with distinct physical meanings: the non-relativistic kinetic term and potential $H_0$; the relativistic kinetic correction $H_1=-\frac{1}{8}\sum_ip_i^4/m_i^3$; the orbit–orbit magnetic-dipole term $H_2$; the spin–orbit term $H_3$; the Darwin term $H_4$; the spin–spin term $H_5$, with a contact part proportional to $\delta(\vec r_{ij})$ (the Fermi contact interaction) and a dipole–dipole part; and the external-field coupling $H_6$. These are the terms by which the Breit Hamiltonian reproduces fine structure, the Darwin term and the spin–spin splitting of positronium.

Three properties matter for the framework.

- **It is the dynamical counterpart of the kinematics above.** The Breit equation is exactly the "relativistic dynamical reduction" left open in the previous section: it comes from an *instantaneous* (equal-time) synchronisation of the two worldlines, the Darwin-Lagrangian picture, and for that reason it is not fully Lorentz invariant. The kinematic reduction of this article is independent of any synchronisation; the Breit equation is the standard choice of one.
- **Its interaction is a pair coupling between material-sector objects.** The Coulomb term is the static limit of the electromagnetic coupling, and the Breit operator is the magnetic and retardation part of the same coupling; both enter through the four-potential coupling of each particle's material-sector four-momentum, the construction of the companion article *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism*.
- **Its correction terms involve spin, which is the framework's Hermitian sector.** The Breit–Pauli terms $H_3$ and $H_5$ are cross terms between spin and orbital magnetic moments; expressing such cross terms between $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ is a task the framework has not yet performed, and the previous section's open question about the role of the Hermitian sector is its natural home.

The Breit equation is an approximation in both senses at once: quantum-mechanically it is first order in perturbation theory and excludes pair creation, and relativistically it is not fully Lorentz invariant. It is superseded in principle by the covariant **Bethe–Salpeter equation**, which resums the interaction. In the language of this article the Breit equation sits between the free kinematics above and a future covariant interacting two-body dynamics.

## Open Questions

1. **Many-body systems.** The total four-momentum of $n$ bodies is again in $\mathbb{B}_{\Phi}$, and the biquaternion-norm construction defines an $n$-body invariant mass. Whether the COM reduction extends usefully beyond $n=2$ is not developed here.

2. **Massless constituents and null totals.** If the total four-momentum is null — massless constituents, or collinear momenta — no COM frame exists in the sense used here and $\tilde U_{\mathrm{CM}}$ is undefined; such degenerate pairs (for instance two collinear photons) need separate treatment.

3. **The relativistic dynamical reduction.** The reduction of two interacting relativistic bodies to a single one-body equation depends on the synchronisation convention and quasipotential, and different choices are inequivalent. The Breit equation of the preceding section is the standard choice, with instantaneous synchronisation; this article deliberately does not select a convention, and the framework-level version of the Breit coupling is not worked out.

4. **The role of the informational sector.** The account above uses only $\mathbb{B}_{\Phi}$ and the rotor conjugation. What role the Hermitian sector $\mathbb{B}_{\Psi}$ plays for a two-body system — for instance through constituent spin — is open.

5. **Bound states.** A bound pair has a discrete spectrum of invariant masses below the threshold $m_1+m_2$, unreachable by the free-particle kinematics above; its relation to the biquaternion hydrogen-atom articles is open.

6. **Interactions and the medium.** In a medium the local speed of light varies, and with it the pair's invariant mass. The consequences of the local complex structure for two-body kinematics are not worked out.

## Summary

The relativistic two-body problem in the biquaternion framework is expressed entirely through the three operations of the algebra restricted to the material sector $\mathbb{B}_{\Phi}$: addition, the biquaternion norm, and the rotor conjugation. The two four-momenta $\tilde{P}_{\Phi,1}, \tilde{P}_{\Phi,2}$ are elements of $\mathbb{B}_{\Phi}$; their sum $\tilde{P}_{\Phi} = \tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$ is again in $\mathbb{B}_{\Phi}$, with norm $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -M^2$, which defines the invariant mass $M$ of the pair. Conservation of four-momentum is the single equation $\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2} = \text{constant}$, whose scalar and vector parts are energy and momentum conservation.

The centre-of-momentum frame is reached by the boost biquaternion $\tilde U_{\mathrm{CM}} = \sqrt{-i\tilde{P}_{\Phi}^{\natural}/(M)}$, which rotates the total four-momentum to $iM\,e_t$; in that frame the pair has back-to-back momenta and energies $E_1^*$ and $E_2^*$ fixed by the masses. The relative motion is characterised by the relative rapidity $\theta_{\mathrm{rap},\mathrm{rel}}$, defined by $\cosh\theta_{\mathrm{rap},\mathrm{rel}} = -\langle\tilde{V}_{\Phi,1},\tilde{V}_{\Phi,2}\rangle$; the invariant mass satisfies $M^2 = m_1^2+m_2^2+2m_1m_2\cosh\theta_{\mathrm{rap},\mathrm{rel}}$. The kinematic reduction to an effective one-body problem is the exact dispersion relation $M = \sqrt{m_1^2+p^{*2}}+\sqrt{m_2^2+p^{*2}}$, whose non-relativistic limit is the reduced-mass kinetic energy.

A two-body decay is the special case in which the total four-momentum is $\tilde{P}_{\Phi,A} = iM\,e_t$; the general results then give the daughter energies, the common momentum magnitude $p^*$, the threshold condition $M \ge m_1+m_2$, and the boost to the laboratory frame. The non-relativistic limit reproduces the Newtonian centre-of-mass motion, the reduced mass, and the partition of the released energy, confirming that the framework reduces correctly to the established theory.

The dynamics of two *interacting* spin-$\tfrac12$ particles begins with the Breit equation, whose Dirac–Coulomb–Breit Hamiltonian adds to the two one-particle Dirac Hamiltonians and the instantaneous Coulomb term a magnetic and retardation operator $B_{ij}$ of order $1$. Its non-relativistic reduction is the Breit–Pauli Hamiltonian of relativistic kinetic, orbit–orbit, spin–orbit, Darwin and spin–spin terms, and its instantaneous synchronisation of the two worldlines is the standard choice of the convention this article leaves open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material sector): imaginary scalar, real vector |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational sector) |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $\langle\tilde Q_2,\tilde{Q}_1\rangle = \mathrm{Sc}(\tilde Q_2\tilde{Q}_1^{\natural})$ | Invariant pairing on $\mathbb{B}_{\Phi}$ |
| $\tilde{P}_{\Phi,a} = m_a\tilde{V}_{\Phi,a} = iE_a\,e_t+\vec p_a$ | Four-momentum of body $a$ |
| $\tilde{P}_{\Phi} = \tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$ | Total four-momentum |
| $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -M^2$ | Invariant mass of the pair |
| $\tilde{V}_{\Phi,2\vert1}$ | Relative four-velocity (body 2 in the rest frame of body 1) |
| $\gamma_{\mathrm{rel}} = \cosh\theta_{\mathrm{rap},\mathrm{rel}} = -\langle\tilde{V}_{\Phi,1},\tilde{V}_{\Phi,2}\rangle$ | Relative Lorentz factor |
| $\theta_{\mathrm{rap},\mathrm{rel}}$ | Relative rapidity, $v_{\mathrm{rel}} = \tanh\theta_{\mathrm{rap},\mathrm{rel}}$ |
| $\tilde U_{\mathrm{CM}} = \sqrt{-i\tilde{P}_{\Phi}^{\natural}/(M)}$ | Boost biquaternion to the centre-of-momentum frame |
| $E_a^*,$ $\vec p_a^*$ | Energy and momentum in the centre-of-momentum frame |
| $p^*$ | Common momentum magnitude, $\vec p_1^* = -\vec p_2^* = \vec p^*$ |
| $\mu = m_1m_2/(m_1+m_2)$ | Non-relativistic reduced mass |
| $Q = (M-m_1-m_2)$ | Released energy of a two-body decay |
| $H_{\mathrm D}(i)$ | One-particle Dirac Hamiltonian of particle $i$ |
| $B_{ij}$ | Breit operator: magnetic and retardation corrections, order $1$ |
| $H_{\mathrm{DCB}}$ | Dirac–Coulomb–Breit Hamiltonian |
| $H_0,\dots,H_6$ | Breit–Pauli terms: kinetic, relativistic, orbit–orbit, spin–orbit, Darwin, spin–spin, external |

## Further Reading

- Albert Einstein, "Zur Elektrodynamik bewegter Körper," *Annalen der Physik* **17** (1905) 891–921, for the original special relativity.
- Hermann Minkowski, "Space and Time" (1908), reprinted in *The Principle of Relativity* (Dover), for the four-dimensional formulation.
- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the standard relativistic two-body kinematics and the invariant mass.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the fixed-target invariant mass and the Lorentz transformation of four-momenta.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric algebra treatment of relativistic rotors and multiparticle kinematics.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original spacetime-algebra formulation of relativistic mechanics.
- P. A. M. Dirac, "Forms of relativistic dynamics," *Reviews of Modern Physics* **21** (1949) 392–399, for the problem of defining a relativistic dynamics of several interacting bodies.
- G. Breit, "The effect of retardation on the interaction of two electrons," *Physical Review* **34** (1929) 553–573, and "Dirac's equation and the spin-spin interactions of two electrons," *Physical Review* **39** (1932) 616–624, for the Breit equation and the Breit operator.
- H. A. Bethe and E. E. Salpeter, *Quantum Mechanics of One- and Two-Electron Atoms* (Plenum, 1977), for the Breit–Pauli Hamiltonian and its term-by-term decomposition.
- E. E. Salpeter and H. A. Bethe, "A relativistic equation for bound-state problems," *Physical Review* **84** (1951) 1232–1242, for the covariant two-body equation that supersedes the Breit equation.
- J. Mourad and H. Sazdjian, "How to obtain a covariant Breit-type equation from relativistic constraint theory," *Journal of Physics G* **21** (1995) 267–279, for the synchronisation-convention interpretation of the Breit equation.
