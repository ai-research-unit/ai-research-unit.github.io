# __The Eigenspinor: The Lorentz Rotor as a Function of Proper Time__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/the-eigenspinor-the-lorentz-rotor-as-a-function-of-proper-time_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The companion articles use the Lorentz rotor as a **fixed** transformation. *The Lorentz Transformation as a Biquaternionic Rotation* builds the boost biquaternion $\tilde U_{\Psi,\mathrm b}$ — the unit-norm biquaternion that implements the Lorentz transformation — once, from the four-velocity, and applies the same rotor conjugation to every four-vector of the problem. *The Spinor Module in Biquaternionic Form and Its Lorentz Action* treats the module on which rotors act one-sidedly. In both, the rotor is a constant of the motion, an object that labels a frame rather than one that evolves.

This article gives the rotor a **proper-time dependence**. For each event $\tau$ on the worldline of a particle there is a rotor $\tilde U(\tau)$ that carries the particle's rest frame to the laboratory, in the sense

$$
\tilde{P}_{\Phi}(\tau) = \tilde U(\tau)\,\bigl(im\,e_t\bigr)\,\tilde U(\tau)^{*},
$$

where $\tilde{P}_{\Phi} = m\tilde{V}_{\Phi}$ is the four-momentum. The rotor is called the particle's **eigenspinor**, after W. E. Baylis, and it is the natural dynamical variable of the worldline: the four-momentum is a quadratic function of it, so the three independent components of the velocity are carried by the eight parameters of the rotor, of which four are fixed by unit norm and one by the choice of rest frame. The eigenspinor obeys a single linear equation,

$$
\frac{d\tilde U}{d\tau} = \tfrac12\,\vec\Omega_{\mathrm{LT}}\,\tilde U,
$$

with $\vec\Omega_{\mathrm{LT}}$ the spacetime rotation rate, and the Lorentz force follows from it in one line. The identification $\vec\Omega_{\mathrm{LT}} = -(q/m)\tilde{F}^{*}$ then makes the equation the covariant equation of motion.

Three things are worth separating at the outset, and the article keeps them apart.

- **What is standard and what is a translation.** The eigenspinor is standard relativistic mechanics in a geometric-algebra dress; Baylis, Hestenes and their school use it, and this article transcribes rather than re-derives. What the transcription adds is the $i r'_t$ convention of this series and the dictionary to the companion articles.
- **What the algebra supplies.** The linearity of the evolution equation, the closure of the rotor under the flow, the one-sided spinor law, and the fact that the force is the anti-Hermitian projection of the rate times the momentum are algebraic identities, and they are checked below.
- **Where the earlier articles stop.** *The Lorentz Force in Biquaternion Form* records that the force is **not** a clean product of $\tilde{F}$ with $\tilde{V}_{\Phi}$, and names the obstruction. The eigenspinor does not remove that obstruction; it offers a different, *differential* route to the same force. The two routes agree, and the agreement is checked.

The article is organised as follows. The next section defines the eigenspinor and recovers the four-momentum and the four-velocity from it. The section after that derives the evolution equation and the conservation of the norm. The following section identifies the rotation rate with the field and recovers the Lorentz four-force. The next three sections record the eigenframe, the closed form in a uniform field, and the precession that the closed form contains. A short section separates what the framework supplies from what it only transcribes, and the article closes with open questions.

## The Eigenspinor of a Worldline

The four-momentum of a particle of rest mass $m$ is $\tilde{P}_{\Phi} = m\tilde{V}_{\Phi}$, with $\tilde{V}_{\Phi} = \gamma(i\,e_t + \vec v)$ the four-velocity. It lies in the material sector $\mathbb{B}_{\Phi}$ and its biquaternion norm is fixed,

$$
\tilde{P}_{\Phi} \in \mathbb{B}_{\Phi}, \qquad \langle\tilde{P}_{\Phi}\rangle_{\natural} = \langle\tilde{P}_{\Phi},\tilde{P}_{\Phi}\rangle_{\natural}  = \tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -m^{2}.
$$

**Definition.** The **eigenspinor** of the worldline is the rotor $\tilde U(\tau)$ that carries the rest four-momentum $im\,e_t$ to the lab four-momentum,

$$
\boxed{\;\tilde{P}_{\Phi}(\tau) = \tilde U(\tau)\,\bigl(im\,e_t\bigr)\,\tilde U(\tau)^{*}\;}
$$

The rest four-momentum $im\,e_t$ is central, so the definition reads $\tilde{P}_{\Phi} = im\,\tilde U\tilde U^{*}$; the whole of the velocity is carried by the product $\tilde U\tilde U^{*}$.

A word on signs, because this is where the translation from the source is easiest to get wrong. For a pure boost of rapidity $\theta_{\mathrm{rap}}$ along $\vec u_{\mathrm b}$ the eigenspinor is

$$
\tilde U = \cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t - i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b} .
$$

This is the **quaternion conjugate** of the boost biquaternion

$$
\tilde U_{\text{lab}\to\text{mov}} = \cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}
$$

of *The Lorentz Transformation as a Biquaternionic Rotation*, which carries the laboratory to the moving frame. The sign is fixed by the definition: the eigenspinor carries the **rest frame to the laboratory**, so it is the inverse of the lab-to-moving rotor, and $\tilde U^{\natural} = \tilde U^{-1}$ for a unit rotor.

**The four-momentum and the four-velocity.** For this boost the rotor is Hermitian, $\tilde U^{*} = \tilde U$, and of unit biquaternion norm, $\langle\tilde U\rangle_{\natural} = 1$, so $\tilde U\tilde U^{*} = \tilde U^2 = \cosh\theta_{\mathrm{rap}}(e_t - i\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$, with $v=\tanh\theta_{\mathrm{rap}}$ and $\gamma=\cosh\theta_{\mathrm{rap}}$. Hence

$$
\tilde{P}_{\Phi} = im\,\tilde U^2 = i m\cosh\theta_{\mathrm{rap}}\,(e_t - i\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}) = m\cosh\theta_{\mathrm{rap}}(i\,e_t + \tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}),
$$

which is $\tilde{P}_{\Phi} = m\tilde{V}_{\Phi}$ with $\vec v=\beta\,\vec u_{\mathrm{rap}}=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. The four-velocity, the Lorentz factor and the velocity are therefore read off the eigenspinor by

$$
\tilde{V}_{\Phi} = i\,\tilde U\tilde U^{*},
\qquad
\gamma = \mathrm{Sc}\bigl(\tilde U\tilde U^{*}\bigr),
$$

or, more usefully, component by component from $\tilde{P}_{\Phi} = m\tilde{V}_{\Phi}$ and the dictionary $\tilde{V}_{\Phi} = \gamma(i\,e_t + \vec v)$.

**Two fixing conditions.** The eigenspinor is not unique. It is defined up to the two-element kernel $\tilde U\to-\tilde U$ of the covering map $SL(2,\mathbb{C})\to SO_{+}(1,3)$, already recorded in the group-structure section of the companion article, and up to a residual rotation of the rest frame, $\tilde U\to\tilde U\tilde u$ with $\tilde u$ a unit rotor built from the spatial units alone, which leaves $\tilde U\tilde U^{*}$ unchanged. The first is removed by the branch convention $\mathrm{Sc}(\tilde U) > 0$; the second is physical and is the freedom to orient the spin axes of the rest frame. Neither affects the four-momentum.

**The eigenprojection reading.** The two eigenprojections of the momentum are $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t- i\vec u_p),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+ i\vec u_p)$. For the pure boost along $\vec u_p$ they are fixed by the eigenspinor, $\tilde U\tilde\Pi_{\mathrm{id},++}\tilde U^{-1}=\tilde\Pi_{\mathrm{id},++},\quad \tilde U\tilde\Pi_{\mathrm{id},--}\tilde U^{-1}=\tilde\Pi_{\mathrm{id},--}$, because the boost commutes with its own axis and with $e_t$; the eigenspinor moves the spin frame and not the momentum projectors. The residual rotor of the rest frame acts on them by conjugation and carries them among the minimal idempotents, which is the spin freedom of *Two fixing conditions* above. Read this way, the eigenspinor is the transport of the spin frame, and the eigenvalue decomposition of the momentum is the pair of projectors that the transport leaves invariant; [Four-Vectors and the Interval](four-vectors-and-the-interval.html) gives the spectral form of that pair.

**The one-sided transformation law.** Under a change of Lorentz frame implemented by the fixed Lorentz rotor $\tilde U_{\mathrm{lor}}$, a four-vector transforms as $\tilde P_{\Phi,2} = \tilde U_{\mathrm{lor}}\tilde{P}_{\Phi}\tilde U_{\mathrm{lor}}{}^{*}$ and, by the definition, the eigenspinor transforms as

$$
\tilde U_2 = \tilde U_{\mathrm{lor}}\,\tilde U,
$$

a **one-sided** multiplication. This is the spinor law, not the two-sided four-vector law, and it is the statement that the eigenspinor belongs to the left module on which the rotors act, exactly as *The Spinor Module in Biquaternionic Form and Its Lorentz Action* describes. The two laws are consistent: $\tilde P_{\Phi,2} = (\tilde U_{\mathrm{lor}}\tilde U)(im\,e_t)(\tilde U_{\mathrm{lor}}\tilde U)^{*}$. The distinction between this active reading of the rotor, the passive reading, and the reading in which a rotor relates two physical frames is set out in *The Lorentz Transformation as a Biquaternionic Rotation*, where the relative rotor between two worldlines is written as the ratio of their eigenspinors.

## The Evolution Equation and the Norm

Suppose the eigenspinor evolves linearly,

$$
\frac{d\tilde U}{d\tau} = \tfrac12\,\vec\Omega_{\mathrm{LT}}\,\tilde U,
$$

with $\vec\Omega_{\mathrm{LT}}$ a fixed pure element of the algebra, the **rotation rate** of the worldline. Differentiating the four-momentum then gives, since $im\,e_t$ is central,

$$
\frac{d\tilde{P}_{\Phi}}{d\tau}
= im\left(d\tilde U/d\tau\tilde U^{*} + \tilde U\left(d\tilde U/d\tau\right)^{*}\right)
= \tfrac12\left(\vec\Omega_{\mathrm{LT}}\tilde{P}_{\Phi} + \tilde{P}_{\Phi}\vec\Omega_{\mathrm{LT}}^{*}\right).
$$

The right-hand side is exactly the material-sector projection of $\vec\Omega_{\mathrm{LT}}\tilde{P}_{\Phi}$:

$$
\tfrac12\left(\vec\Omega_{\mathrm{LT}}\tilde{P}_{\Phi} + \tilde{P}_{\Phi}\vec\Omega_{\mathrm{LT}}^{*}\right)
= P_{\mathbb{B}_{\Phi}}\!\left(\vec\Omega_{\mathrm{LT}}\tilde{P}_{\Phi}\right),
\qquad
P_{\mathbb{B}_{\Phi}}(\tilde{Q}) = \tfrac12\left(\tilde{Q} - \tilde{Q}^{*}\right),
$$

where the identification uses $\tilde{P}_{\Phi}^{*} = -\tilde{P}_{\Phi}$. Thus the evolution equation for the eigenspinor implies the covariant equation of motion

$$
\boxed{\;\frac{d\tilde{P}_{\Phi}}{d\tau} = P_{\mathbb{B}_{\Phi}}\!\left(\vec\Omega_{\mathrm{LT}}\,\tilde{P}_{\Phi}\right)\;}
$$

**Which rates are allowed.** A rate with a scalar part destroys the norm of the eigenspinor and with it the mass shell. To see this, let a general trial rate be $\tilde Q = \tilde Q_0 + \vec V$ with $\tilde Q_0$ central and $\vec V$ a pure vector; the derivative of $\langle\tilde U\rangle_{\natural} = \tilde U\tilde U^{\natural}$ is

$$
\frac{d}{d\tau}\langle\tilde U\rangle_{\natural} = \tfrac12\left(\tilde Q + \tilde Q^{\natural}\right) = \tilde Q_0 + \tfrac12\left(\vec V + \vec V^{\natural}\right)
= \tilde Q_0,
$$

because a pure vector is anti-fixed by quaternion conjugation, $\vec V^{\natural} = -\vec V$. Norm preservation is therefore exactly the condition that **the rotation rate have no scalar part**, and the physical rate is the pure element

$$
\vec\Omega_{\mathrm{LT}} \in \mathbb{B}_{V}, \qquad \vec\Omega_{\mathrm{LT}}^{\natural} = -\vec\Omega_{\mathrm{LT}} ,
$$

which is the condition under which $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2$ is preserved along the flow. It is the biquaternion form of the Minkowski orthogonality $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde{P}_{\Phi}^{\natural} + \tilde{P}_{\Phi}\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{\natural} = 0$ recorded in the Lorentz-force article.

## The Field as the Rotation Rate

The transcription to the Lorentz force is now a single identification. Recall that the field-strength biquaternion of the series is the pure vector

$$
\tilde{F} = i\vec E - \vec B,
$$

so that $\vec E$ is the imaginary vector part and $\vec B = \mu\vec H$ the real vector part up to the factor of the speed. The rotation rate of a charge $q$ in this field is

$$
\boxed{\;\vec\Omega_{\mathrm{LT}} = -\frac{q}{m}\left(i\vec E + \vec B\right) = -\frac{q}{m}\,\tilde{F}^{*}\;}
$$

with $\tilde{F}^{*} = i\vec E + \vec B$, so that $\tilde{F}^{*} = i\vec E + \vec B$ is the combination the rotation rate carries. The rate is a pure vector, so it preserves the norm, and the minus sign is the one fixed by using the rest-to-lab eigenspinor; with the lab-to-moving rotor the sign is reversed. Substituting into the equation of motion gives

$$
\frac{d\tilde{P}_{\Phi}}{d\tau} = -\frac{q}{m}\,P_{\mathbb{B}_{\Phi}}\!\left(\tilde{F}^{*}\tilde{P}_{\Phi}\right)
= -q\,P_{\mathbb{B}_{\Phi}}\!\left(\left(i\vec E + \vec B\right)\tilde{V}_{\Phi}\right),
$$

and this is the Lorentz four-force

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}} = i\,\gamma q\left(\vec E\cdot\vec v\right)e_t + \gamma q\left(\vec E + \vec v\times\vec B\right)
$$

of the component-form section of *The Lorentz Force in Biquaternion Form*.

**Consistency with the product formula.** The companion articles write the force as

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}} = -qZ\,P_{\mathbb{B}_{\Phi}}\!\left(\tilde{V}_{\Phi}\tilde{F}\right),
$$

with the velocity on the **left** and $\tilde{F}$ itself rather than $\tilde{F}^{*}$. The eigenspinor route puts the field on the left and uses the conjugate. The two expressions are different-looking but equal; both reproduce the component $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$, and their difference is a genuine algebraic identity, not an approximation. What the eigenspinor supplies is not a new formula for the force but the **linear object** — the rotor — whose quadratic product is the four-momentum and whose rate is the field.

## The Eigenframe

The eigenspinor carries the rest frame of the particle, so its images of the rest-frame axes are the particle's own frame in the laboratory. With $\mathcal{E}_0 = ie_t$ and $\mathcal{E}_{\imath} = \vec e_{\imath}$ the basis of $\mathbb{B}_{\Phi}$,

$$
\tilde{E}_{\Phi,(\imath)}(\tau) = \tilde U(\tau)\,\mathcal{E}_{\imath}\,\tilde U(\tau)^{*} \in \mathbb{B}_{\Phi} ,
$$

and the four-vector $\tilde{E}_{\Phi,(0)} = i\tilde U\tilde U^{*}$ is the four-velocity direction, $\tilde{E}_{\Phi,(0)} = \tilde{V}_{\Phi}$. The three spatial images $\tilde{E}_{\Phi,(k)}$ are the boosted axes, orthonormal in the sense of the Minkowski form, and they rotate along the worldline with the same rate $\vec\Omega_{\mathrm{LT}}$. The eigenspinor is therefore a **tetrad** in which the time axis is the four-velocity: it is a frame field along the worldline, and the four-momentum is its time leg rescaled by $m$.

This is the interpretation that separates the eigenspinor from the ordinary Lorentz rotor. A fixed rotor gives one tetrad; the eigenspinor gives a tetrad at every event, tied to the orientation of the particle's rest frame, and the equation of motion is the statement that the tetrad turns at the rate $\vec\Omega_{\mathrm{LT}}$.

## The Closed Form in a Uniform Field

When the field is constant the rate $\vec\Omega_{\mathrm{LT}}$ is constant, and the evolution equation integrates immediately:

$$
\tilde U(\tau) = \exp\!\left(\tfrac12\vec\Omega_{\mathrm{LT}}\,\tau\right)\tilde U(0),
\qquad
\tilde{P}_{\Phi}(\tau) = \tilde U(\tau)\bigl(im\,e_t\bigr)\tilde U(\tau)^{*} .
$$

Both factors are rotors: $\vec\Omega_{\mathrm{LT}}$ is a pure vector, so $\exp(\tfrac12\vec\Omega_{\mathrm{LT}}\tau)$ is a unit rotor, and the flow stays on the norm shell. In a purely electric or purely magnetic field the exponential is a boost or a rotation; in a general uniform field it is a boost composed with a rotation, and the worldline is the corresponding screw. The companion articles on the purely electric and purely magnetic cases of *The Relativistic Particle in an External Field* are the two degenerate limits of this one closed form.

## The Precession

**What precesses is the frame the eigenspinor carries, and the rate is the rate of the rotor.** The tetrad $\tilde E_{\Phi,(\imath)}=\tilde U\mathcal{E}_{\imath}\tilde U^{*}$ turns with $\tilde U$, so the angular velocity of the particle's own axes in the laboratory is read off $\vec\Omega_{\mathrm{LT}}$: the vector part of the rate is the instantaneous rotation, and its modulus is the rate at which the frame turns per unit proper time.

**In a purely magnetic field that rate has a name.** With $\vec E=0$ the rate is $\vec\Omega_{\mathrm{LT}}=-(q/m)\vec B$, real and pure, so the exponential $\exp(\tfrac12\vec\Omega_{\mathrm{LT}}\tau)$ is a real unit quaternion: a spatial rotation of angle $\lvert\vec\Omega_{\mathrm{LT}}\rvert\tau$ about $\vec B$. The frame precesses about the field at the angular frequency

$$
\omega_{\mathrm{cyc}}=\frac{q B}{m},
$$

which is the cyclotron frequency, and the velocity turns with it. For an electron the sign is negative, and the frame and the velocity turn the same way.

**In a general uniform field the rotation part of the rotor is the precession of the frame, and it is not the precession of the velocity.** The velocity turns about the field; the frame turns by the composition of that turn with the Thomas–Wigner rotation of the boost that carries the rest frame onto the worldline. The two differ by exactly the gyration of *The Wigner Angle of Two Boosts: Closed Form, Axis and Composition*, accumulated per unit proper time, and the difference is the Thomas precession computed in *Exercise: The Thomas Precession*. This is why a spinning particle in a storage ring precesses faster than its momentum turns: the eigenspinor's frame carries the extra rotation, and the eigenspinor is the object that holds it.

**The precession is therefore not a separate effect bolted onto the rotor.** It is the imaginary part of the rotor's logarithm, and the closed form above already contains it: $\log\tilde U=\tfrac12\vec\Omega_{\mathrm{LT}}\tau+\log\tilde U(0)$, whose pure-vector part is the rotation and whose scalar part is the rapidity. A worldline in a uniform field is a screw, and the precession is the pitch of the screw.

## What the Framework Supplies and What It Only Transcribes

**Supplied by the algebra.** The linear evolution equation, the closure of the flow under a scalar-part-free rate, the one-sided spinor law, the identity $d\tilde{P}_{\Phi}/d\tau = P_{\mathbb{B}_{\Phi}}(\vec\Omega_{\mathrm{LT}}\tilde{P}_{\Phi})$, the norm conservation, and the closed form in a uniform field are all algebraic, and each was checked above.

**Transcribed.** The eigenspinor is not this series' invention. Baylis uses it throughout *Electrodynamics: A Modern Geometric Approach* and in the paravector lecture that is the source of this article; Hestenes uses the same object as the "rotor part" of the Dirac spinor in spacetime algebra. What the series adds is the $i r'_t$ convention, the dictionary to the companion articles, and the checks.

**Where the earlier articles stop, and what changes.** *The Lorentz Force in Biquaternion Form* shows that $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ is **not** $\mathrm{Re}(\tilde{F}\tilde{V}_{\Phi})$ or any single product of $\tilde{F}$ with $\tilde{V}_{\Phi}$, and locates the obstruction in the two duality halves of the field. The eigenspinor does not contradict that finding and does not remove the obstruction. It gives the force a clean *linear* source instead: the rate $\vec\Omega_{\mathrm{LT}}$ and the rotor $\tilde U$. Whether the series should present the eigenspinor as the primary formulation of the relativistic particle, with the product formula as a derived corollary, is a matter of taste and is left open below; the two statements are consistent.

## Open Questions

1. **Intrinsic spin.** The eigenspinor used here carries only the orbital frame. A particle with intrinsic spin needs a second rotor, or a spinor variable, coupled to the same rate; the Bargmann–Michel–Telegdi equation and the spin-four-vector of the companion articles are the classical limit of that coupling. What is the joint eigenspinor of the orbit and the spin, and does it factorise?

2. **The quantum eigenspinor.** In the geometric-algebra interpretation of the Dirac equation the Dirac spinor is a rotor times a density and an angle. Is the classical eigenspinor the classical limit of that object, and does the series' spinor module supply the density factor?

3. **Non-uniform fields.** The closed form holds for constant $\vec\Omega_{\mathrm{LT}}$. For a varying field the equation of motion is still linear in $\tilde U$, but the direction of the rate turns with the position, and the rotor is a path-ordered exponential. What is the series' natural language for the path ordering, and does the gradient $\tilde\nabla_\Phi$ of *The Biquaternion D'Alembertian* supply it?

4. **The representative of the rest frame.** The residual rotation $\tilde U\to\tilde U\tilde u$ is a redundancy in the classical problem and a physical degree of freedom once spin is included. Is there a series convention for fixing it, and does it correspond to the Thomas–Wigner rotation of the companion exercise?

5. **The rate as a potential.** The rate $\vec\Omega_{\mathrm{LT}}$ is an element of $\mathbb{B}_{V}$, the same subspace that carries the field strength. Is the eigenspinor flow a parallel transport in a connection whose curvature is the field, and does that interpretation connect to the curved-spacetime articles?

These questions are open.

## Summary

The **eigenspinor** $\tilde U(\tau)$ is the Lorentz rotor that carries the rest four-momentum to the lab four-momentum,

$$
\boxed{\;\tilde{P}_{\Phi} = \tilde U\,\bigl(im\,e_t\bigr)\,\tilde U^{*}\;}
$$

and it is the natural dynamical variable of a relativistic worldline. For a pure boost of rapidity $\theta_{\mathrm{rap}}$ along $\vec u_{\mathrm b}$ it is $\tilde U = \cosh\frac{\theta_{\mathrm{rap}}}{2}e_t - i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$, the quaternion conjugate of the lab-to-moving boost biquaternion of the companion article.

It obeys the linear equation

$$
\frac{d\tilde U}{d\tau} = \tfrac12\,\vec\Omega_{\mathrm{LT}}\,\tilde U,
$$

whose rate $\vec\Omega_{\mathrm{LT}}$ must be a pure vector, $\vec\Omega_{\mathrm{LT}}\in\mathbb{B}_{V}$, for the norm — and with it the mass shell — to be preserved. The implied equation of motion is

$$
\frac{d\tilde{P}_{\Phi}}{d\tau} = P_{\mathbb{B}_{\Phi}}\!\left(\vec\Omega_{\mathrm{LT}}\tilde{P}_{\Phi}\right)
= \tfrac12\left(\vec\Omega_{\mathrm{LT}}\tilde{P}_{\Phi} + \tilde{P}_{\Phi}\vec\Omega_{\mathrm{LT}}^{*}\right).
$$

With the field-strength biquaternion $\tilde{F} = i\vec E - \vec B$ and the identification $\vec\Omega_{\mathrm{LT}} = -(q/(m))\tilde{F}^{*}$ (Heaviside–Lorentz units), this is the Lorentz four-force of the companion article, and it agrees with the companion's product form $-qZ\,P_{\mathbb{B}_{\Phi}}(\tilde{V}_{\Phi}\tilde{F})$. Under a change of frame the eigenspinor transforms one-sidedly, $\tilde U\to\tilde U_{\mathrm{lor}}\tilde U$, the spinor law of *The Spinor Module*. In a uniform field the evolution integrates to $\tilde U = \exp(\tfrac12\vec\Omega_{\mathrm{LT}}\tau)\tilde U(0)$.

The eigenspinor does not remove the obstruction recorded in *The Lorentz Force in Biquaternion Form* to writing $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ as a single product of $\tilde{F}$ with $\tilde{V}_{\Phi}$. It offers a different route, in which the force has a **linear** source — the rotor and its rate — and the product formula is a derived corollary.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde U(\tau)$ | Eigenspinor: the rotor carrying the rest frame to the laboratory |
| $\tilde U_{\mathrm{lor}}$ | Fixed Lorentz rotor acting on the eigenspinor; $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$ |
| $\tilde{P}_{\Phi} = m\tilde{V}_{\Phi}$ | Four-momentum, in the material sector $\mathbb{B}_{\Phi}$ |
| $im\,e_t$ | Rest four-momentum (central) |
| $\vec\Omega_{\mathrm{LT}}$ | Spacetime rotation rate, the generator of the Lorentz transformation; a pure vector, $\vec\Omega_{\mathrm{LT}}^{\natural} = -\vec\Omega_{\mathrm{LT}}$ |
| $\tilde{F} = i\vec E - \vec B$ | Field-strength biquaternion |
| $\tilde{F}^{*}$ | Its conjugate, $i\vec E + \vec B$ |
| $P_{\mathbb{B}_{\Phi}}(\tilde{Q}) = \tfrac12(\tilde{Q}-\tilde{Q}^{*})$ | Projection onto the material sector |
| $\tilde{E}_{\Phi,(\imath)} = \tilde U\mathcal{E}_{\imath}\tilde U^{*}$ | Eigenframe (tetrad) along the worldline |
| $\tilde{V}_{\Phi} = \gamma(i\,e_t + \vec v)$ | Four-velocity |
| $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ | Lorentz four-force, $d\tilde{P}_{\Phi}/d\tau$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- W. E. Baylis, *Geometry of Paravector Space, with Applications to Relativistic Physics* (University of Windsor lecture, 2003), for the eigenspinor, the evolution equation $d\Lambda/d\tau = \frac12\Omega\Lambda$ (the source's $\Omega$ is this article's $\vec\Omega_{\mathrm{LT}}$), the identity $dp/d\tau = \langle\Omega p\rangle_<$, the closed form in a uniform field and the identification $\Omega = eF/m$. This article is the series' transcription of that source into the $i r'_t$ convention.
- W. E. Baylis, *Electrodynamics: A Modern Geometric Approach* (Birkhäuser, 1999), for the same formalism developed at book length, with the complex-quaternion algebra, the paravector space and the Hermitian subspaces.
- W. E. Baylis, "Relativity in introductory physics," *Canadian Journal of Physics* **82** (2004) 853, for the companion lecture.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the rotor-times-density interpretation of the Dirac spinor, of which the classical eigenspinor is the orbital part.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor formulation of Lorentz transformations and its use in classical relativistic dynamics.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the spinor module and the one-sided action of the rotors.
- William E. Baylis (ed.), *Clifford (Geometric) Algebras with Applications in Physics, Mathematics and Engineering* (Birkhäuser, 1996), for the broader context of the paravector and Pauli-algebra formulations.
