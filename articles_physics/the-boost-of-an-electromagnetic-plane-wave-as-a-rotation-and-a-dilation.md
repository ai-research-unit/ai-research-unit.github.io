# __The Boost of an Electromagnetic Plane Wave as a Rotation and a Dilation__

----> <a href="../articles_physics_simplified/the-boost-of-an-electromagnetic-plane-wave-as-a-rotation-and-a-dilation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A Lorentz boost acts on a plane wave in three apparently different ways: it shifts the frequency by the Doppler factor, it alters the propagation direction by aberration, and it rotates the polarisation. In the biquaternion algebra these are a single operation. The wave element and the field amplitude of a null wave are carried by a **spatial rotation composed with a dilation**, and the rotation and the dilation are the same for both.

The result is due to William E. Baylis (*Relativity in Introductory Physics*, Can. J. Phys. **82** (2004) 853–873, arXiv:physics/0406158), who derived it in the algebra of physical space and flagged it as the paper's new result on the boost of a wave. The present article states it in the conventions of this series and verifies it. Two objects enter: the **wave biquaternion** $\tilde P_{\Phi}$, which is an N-null element of the material sector and whose coefficient of $i$ is the frequency, and the **field-strength biquaternion** $\tilde{F}$ of *The Field-Strength Biquaternion and Its Invariants*, which is a null pure vector. Written for a wave of direction $\vec u_\Phi$ and angular frequency $\omega$,

$$
\tilde P_{\Phi} = \omega\left(i + \vec u_\Phi\right),
\qquad
\langle\tilde P_{\Phi}\rangle_{\natural} = 0 ,
$$

which is the four-wavevector $\tilde P_{\Phi} = i\omega\,e_t + 2\pi\vec\nu_\Phi$ of the plane-wave exercise written with $2\pi\vec\nu_\Phi = \omega\vec u_\Phi$. The claim is that for a boost with Lorentz rotor $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ (Hermitian, of unit norm, $\theta_{\mathrm{rap}}$ the rapidity and $\vec u_{\mathrm b}$ the boost direction) there is a **unit real quaternion** $\tilde{u}$ and a positive scalar $\exp(d)$ for which

$$
\tilde P_{\Phi,2} \;=\; \tilde U_{\Psi,\mathrm b}\,\tilde P_{\Phi}\,\tilde U_{\Psi,\mathrm b}^{*} \;=\; \exp(d)\,\tilde{u}\,\tilde P_{\Phi}\,\tilde{u}^{*},
\qquad
\tilde{F}_2 \;=\; \tilde U_{\Psi,\mathrm b}^{\natural}\,\tilde{F}\,\tilde U_{\Psi,\mathrm b} \;=\; \exp(d)\,\tilde{u}\,\tilde{F}\,\tilde{u}^{*}.
$$

Since $\tilde{u}$ is a real quaternion, $\tilde{u}^{*} = \tilde{u}^{-1}$ and the action $\tilde{u}\,\cdot\,\tilde{u}^{*}$ is a **rotation of physical space**; the scalar $\exp(d)$ is a dilation. A boost of a wave, then, is not a mixture of three effects but a similarity of Euclidean three-space, the same one acting on the wave element and on the field.

The conventions are those of the companion articles: the algebra, the invertibles, the sectors and the conjugations are those of *Algebra and Element Conventions* and *Frame and Metric Conventions*, and none is restated here. A **real vector** is $\vec v=v_1\vec e_x+v_2\vec e_y+v_3\vec e_z$ with the $v_{\imath}$ real; the arrow denotes a pure element, so a unit vector is written $\vec u_\Phi$ with $\vec u_\Phi\vec u_\Phi=-e_t$. The material sector $\mathbb{B}_{\Phi}$ carries the four-vectors and the Hermitian sector $\mathbb{B}_{\Psi}$ the boost rotors. The field is taken in vacuum, where the source-free Maxwell system is Lorentz covariant and the field strength transforms in the bivector representation $\tilde{F}\mapsto\tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b}$ (*Exercise: Duality Rotation and the Riemann–Silberstein Vector*, Problem 5); the field-strength normalization cancels from the statement, which is homogeneous in $\tilde{F}$. Throughout, $\vec v$ is reserved for particle and frame velocities.

## The Null Wave Element and the Pacwoman Property

The one algebraic fact behind the result is a property of N-null elements that has come to be called the **pacwoman property**: a null element of the form $i+\vec u_\Phi$ "gobbles" factors of $\vec u_\Phi$.

**Lemma (pacwoman).** Let $\vec u_\Phi$ be a unit real vector. Then

$$
\vec u_\Phi\left(i + \vec u_\Phi\right) \;=\; \left(i + \vec u_\Phi\right)\vec u_\Phi \;=\; i\left(i + \vec u_\Phi\right).
$$

**Proof.** Expanding, $\vec u_\Phi(i + \vec u_\Phi) = i\vec u_\Phi + \vec u_\Phi\vec u_\Phi = i\vec u_\Phi - e_t$ using $\vec u_\Phi\vec u_\Phi = -e_t$ and the centrality of $i$; and $(i + \vec u_\Phi)\vec u_\Phi = i\vec u_\Phi + \vec u_\Phi\vec u_\Phi = i\vec u_\Phi - e_t$. On the other hand $i(i + \vec u_\Phi) = i^2 + i\vec u_\Phi = i\vec u_\Phi - e_t$. The three expressions agree.

The lemma says that right-multiplication by $\vec u_\Phi$ acts on the N-null element $i+\vec u_\Phi$ exactly as multiplication by the scalar $i$ does. The name records the same statement in the form $k(1+k) = 1+k$ of the source, where $k$ is the null paravector $1+\vec u_\Phi$ of the algebra of physical space; in the series basis the null paravector is the Hermitian element $e_t + i\vec u_\Phi$ and its gobbling factor is $i\vec u_\Phi$:

$$
\left(i\vec u_\Phi\right)\left(e_t + i\vec u_\Phi\right) \;=\; \left(e_t + i\vec u_\Phi\right)\left(i\vec u_\Phi\right) \;=\; e_t + i\vec u_\Phi.
$$

**The nullity of the wave element.** The lemma is why $\tilde P_{\Phi} = \omega(i+\vec u_\Phi)$ has vanishing norm. Indeed $\tilde P_{\Phi}^{\natural} = \omega(i-\vec u_\Phi)$ and

$$
\langle\tilde P_{\Phi}\rangle_{\natural} = \tilde P_{\Phi}\tilde P_{\Phi}^{\natural} = \omega^2\left(i+\vec u_\Phi\right)\left(i-\vec u_\Phi\right)
= \omega^2\left(i^2 - \vec u_\Phi\vec u_\Phi\right) = \omega^2\left(-1 + 1\right) = 0,
$$

because $\vec u_\Phi\vec u_\Phi = -e_t$. The N-null element is a zero divisor of $\mathbb{B}$ (*Introduction to the Four Strata of N-Regularity and Radiality*, §*The N-Null Case: the Origin Together with the Zero Divisors*, *The Light Cone as the Biquaternion Zero-Divisor Cone*), and this is the algebraic form of the statement that light has no rest frame.

## The Null Flag and the Flagpole

The N-null element $e_t+i\vec u_\Phi$ has a geometric interpretation, due to Penrose, that the pacwoman lemma makes precise. A **null flag** in Minkowski space is a lightlike direction together with a plane containing it: the direction is the **flagpole**, and the plane is the **flag**. For the wave element the flagpole is the lightlike paravector $e_t+i\vec u_\Phi$ itself, and the flag is the two-plane transverse to $\vec u_\Phi$; the electric field of a plane wave lies in the flag, and the magnetic field is the flag swept along the flagpole as the wave propagates. Transversality of the electromagnetic field is the statement that the amplitude has no component along the flagpole; the pacwoman identity $i\vec u_\Phi(e_t+i\vec u_\Phi) = e_t+i\vec u_\Phi$ is the statement that the flagpole absorbs its own direction without leaving the N-null cone.

The flagpole is also a **pure state**. The element

$$
\tilde Q_{\mathrm{id}} = \tfrac12\left(e_t + i\vec u_\Phi\right)
$$

is idempotent, $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$, and Hermitian, $\tilde Q_{\mathrm{id}}^{*} = \tilde Q_{\mathrm{id}}$, so it is a Hermitian idempotent; and it is exactly the rank-one idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_\Phi) = \tfrac12(e_t+i\vec u_\Phi)$ of the idempotent convention of *Algebra and Element Conventions*. The square of the un-normalised flagpole is $2\tilde Q_{\mathrm{id}}$ rather than $\tilde Q_{\mathrm{id}}$, which is the sense in which the flagpole is twice a state: the natural normalisation of the null direction carries the factor two that the idempotent removes. The set of null elements is the light cone, and the light cone is the zero-divisor cone (*The Light Cone as the Biquaternion Zero-Divisor Cone*); the flagpole is therefore a null direction that is simultaneously an idempotent of the informational sector, and the two readings — a lightlike vector and a pure state — are the two faces of the same eight parameters.

## The Boost of the Null Wave Element

Let $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ be the boost rotor, so that $\tilde U_{\Psi,\mathrm b}$ is Hermitian ($\tilde U_{\Psi,\mathrm b}^{*} = \tilde U_{\Psi,\mathrm b}$), $\tilde U_{\Psi,\mathrm b}^{\natural} = \tilde U_{\Psi,\mathrm b}^{-1} = \cosh\frac{\theta_{\mathrm{rap}}}{2} - i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$, and $\langle\tilde U_{\Psi,\mathrm b}\rangle_{\natural} = e_t$ (*The Lorentz Transformation as a Biquaternionic Rotation*). The pacwoman lemma turns the product of the rotor with the null element into a product of a *dilation–rotation factor* with the same N-null element.

**Proposition (the factorisation).** For every unit real $\vec u_{\mathrm b}$ and $\vec u_\Phi$,

$$
\tilde U_{\Psi,\mathrm b}\left(i + \vec u_\Phi\right) \;=\; \left(\cosh\frac{\theta_{\mathrm{rap}}}{2} + \sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}\vec u_\Phi\right)\left(i + \vec u_\Phi\right).
$$

**Proof.** Expand the left side,

$$
\tilde U_{\Psi,\mathrm b}\left(i + \vec u_\Phi\right)
= \cosh\frac{\theta_{\mathrm{rap}}}{2}\left(i + \vec u_\Phi\right) + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}\left(i + \vec u_\Phi\right).
$$

In the second term the centrality of $i$ and the lemma in the form $i(i+\vec u_\Phi) = \vec u_\Phi(i+\vec u_\Phi)$ give

$$
i\,\vec u_{\mathrm b}\left(i + \vec u_\Phi\right)
= \vec u_{\mathrm b}\, i\left(i + \vec u_\Phi\right)
= \vec u_{\mathrm b}\,\vec u_\Phi\left(i + \vec u_\Phi\right),
$$

so that the two terms carry a common factor $i+\vec u_\Phi$:

$$
\tilde U_{\Psi,\mathrm b}\left(i + \vec u_\Phi\right)
= \left(\cosh\frac{\theta_{\mathrm{rap}}}{2} + \sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}\vec u_\Phi\right)\left(i + \vec u_\Phi\right).
$$

The point of the proposition is that the factor

$$
\tilde{D} \;=\; \cosh\frac{\theta_{\mathrm{rap}}}{2} + \sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}\vec u_\Phi
$$

contains the N-null element no longer: it is a real quaternion, that is an element of $\mathbb H_{\mathbb B}$, and it is the product of the dilation and the rotation. The product $\vec u_{\mathrm b}\vec u_\Phi$ of two unit real vectors is a unit real quaternion, and with the quaternion product rule $\vec q\vec\nu_\Phi = -\vec q\cdot\vec\nu_\Phi + \vec q\times\vec\nu_\Phi$ it separates into its scalar and vector parts,

$$
\vec u_{\mathrm b}\vec u_\Phi \;=\; -\cos\theta_{\mathrm{wav}}\,e_t + \vec u_{\mathrm b}\times\vec u_\Phi,
\qquad
\cos\theta_{\mathrm{wav}} = \vec u_{\mathrm b}\cdot\vec u_\Phi,
$$

so that $\tilde{D} = \left(\cosh\frac{\theta_{\mathrm{rap}}}{2} - \sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}}\right)e_t + \sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}\times\vec u_\Phi$ is a scalar plus a real vector, with

$$
\tilde{D}\tilde{D}^{\natural} = \left(\cosh\frac{\theta_{\mathrm{rap}}}{2} - \sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}}\right)^2e_t + \left|\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}\times\vec u_\Phi\right|^2 e_t
= \left(\cosh\theta_{\mathrm{rap}} - \sinh\theta_{\mathrm{rap}}\cos\theta_{\mathrm{wav}}\right)e_t ,
$$

using $|\vec u_{\mathrm b}\times\vec u_\Phi|^2 = \sin^2\theta_{\mathrm{wav}}$. Every real quaternion of positive norm is a positive scalar times a unit real quaternion, and $\tilde{D} = \exp(d/2)\tilde{u}$ with

$$
\boxed{\; \exp(d) \;=\; \cosh\theta_{\mathrm{rap}} - \cos\theta_{\mathrm{wav}}\,\sinh\theta_{\mathrm{rap}} \;},
$$

the relativistic Doppler factor of a wave propagating at angle $\theta_{\mathrm{wav}}$ to the boost, and $\tilde{u}$ a unit real quaternion — a rotation rotor of physical space (*Biquaternion Rotations and Lorentz Transformations*).

## The Rotation and the Dilation, Explicitly

Writing $\vec u_b$ for the unit real vector along $\vec u_{\mathrm b}\times\vec u_\Phi$ (when the cross product does not vanish), the rotation rotor is a rotation about the axis perpendicular to the plane of $\vec u_{\mathrm b}$ and $\vec u_\Phi$,

$$
\tilde{u} \;=\; \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\,\vec u_b,
\qquad
\tan\frac{\theta}{2} \;=\; \frac{\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\sin\theta_{\mathrm{wav}}}{\cosh\frac{\theta_{\mathrm{rap}}}{2} - \sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}}},
$$

with $\sin\theta_{\mathrm{wav}} = |\vec u_{\mathrm b}\times\vec u_\Phi|$ and $\theta$ the rotation angle, taken with the sense of $\vec u_b$. The formulas are read off from $\tilde{D} = \exp(d/2)\tilde{u}$ by comparing the scalar parts and the magnitudes of the vector parts.

The rotation acts on the propagation direction by rotating it **in the plane of $\vec u_{\mathrm b}$ and $\vec u_\Phi$**, which is the algebraic form of aberration:

$$
\tilde{u}\,\vec u_\Phi\,\tilde{u}^{*} \;=\; \cos\theta\,\vec u_\Phi - \sin\theta\,\vec u_e,
\qquad
\vec u_e \;=\; \frac{\vec u_{\mathrm b} - \cos\theta_{\mathrm{wav}}\,\vec u_\Phi}{\sin\theta_{\mathrm{wav}}},
$$

where $\vec u_e$ is the unit vector in the plane of $\vec u_{\mathrm b}$ and $\vec u_\Phi$, perpendicular to $\vec u_\Phi$ and pointing from $\vec u_\Phi$ toward $\vec u_{\mathrm b}$ — the component of $\vec u_{\mathrm b}$ transverse to $\vec u_\Phi$, normalized; in particular $\vec u_{\mathrm b} = \cos\theta_{\mathrm{wav}}\,\vec u_\Phi + \sin\theta_{\mathrm{wav}}\,\vec u_e$. In the transverse case $\vec u_{\mathrm b}\cdot\vec u_\Phi = 0$ this reduces to the source's $\tilde{u}\vec u_\Phi\tilde{u}^{*} = \vec u_\Phi\cos\theta - \vec u_{\mathrm b}\sin\theta$, and it is the general form above, not the transverse special case, that the rotation of a non-transverse ray requires.

The sign is the one fixed by the series' boost rotor; it records that the parameter $\vec u_{\mathrm b}$ of $\tilde U_{\Psi,\mathrm b}$ points opposite to the velocity, so that $\vec u_\Phi$ moves *away* from $\vec u_{\mathrm b}$ and hence *toward* the velocity as $\theta$ grows. Because $\tilde{u}$ commutes with $i$, it acts on the N-null element $\tilde P_{\Phi}$ and on the field $\tilde{F}$ through the same two-sided operator, and since $\tilde{u}^{*} = \tilde{u}^{-1}$ the factor $\exp(d)$ is the sole change of scale. The frequency and the field amplitude therefore scale by the same number $\exp(d)$, so the intensity, quadratic in the field, scales by $\exp(2d)$ — the classical content of the statement that a boost stretches the wave train while rescaling it.

**The transverse case.** When the wave propagates perpendicular to the boost, $\vec u_{\mathrm b}\cdot\vec u_\Phi = 0$, so $\cos\theta_{\mathrm{wav}} = 0$ and the formulas simplify to the ones the source exhibits:

$$
\exp(d) = \cosh\theta_{\mathrm{rap}} = \gamma,
\qquad
\tan\frac{\theta}{2} = \tanh\frac{\theta_{\mathrm{rap}}}{2},
\qquad
\exp(d/2) = \frac{\cosh\frac{\theta_{\mathrm{rap}}}{2}}{\cos\frac{\theta}{2}} .
$$

The first is the **transverse Doppler** factor: a wave crossing the boost perpendicular to it is blueshifted by $\gamma$, with no first-order term. The second says the aberration drag of a transversely crossing ray by a boost of rapidity $\theta_{\mathrm{rap}}$ is the angle whose half-tangent is $\tanh\frac{\theta_{\mathrm{rap}}}{2}$, that is $\cos\theta = \operatorname{sech}\theta_{\mathrm{rap}}$, so the ray is dragged forward and its angle to the boost tends to $\pi/2$ as $\theta_{\mathrm{rap}}\to\infty$. In this case $\vec u_b = \vec u_{\mathrm b}\times\vec u_\Phi$ is exactly the unit rotation axis and $\tilde{u} = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\vec u_{\mathrm b}\vec u_\Phi$.

**Parallel propagation.** When $\vec u_{\mathrm b}\times\vec u_\Phi = 0$, the axis is undefined, $\theta = 0$ and the boost is a pure dilation: $\exp(d) = \cosh\theta_{\mathrm{rap}} \mp \sinh\theta_{\mathrm{rap}} = \exp(\mp\theta_{\mathrm{rap}})$ for $\vec u_\Phi = \pm\vec u_{\mathrm b}$. There is no rotation, and the wave element and field are simply rescaled.

## The Field Transforms the Same Way

The field strength of a source-free plane wave is a null pure vector, and it is tied to the wave element by the annihilation condition $\tilde P_{\Phi}\tilde{F} = 0$ of the plane-wave exercise. Under the boost it transforms in the bivector representation, $\tilde{F}\mapsto\tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b}$, not in the four-vector representation (*Exercise: Duality Rotation and the Riemann–Silberstein Vector*, Problem 5, where the four-vector candidate is shown to fail on a boost). The theorem of the section above applies to it with the same rotation and the same dilation.

**Proposition.** With $\tilde{u}$ and $\exp(d)$ as above, the null field strength of the same wave satisfies

$$
\tilde U_{\Psi,\mathrm b}^{\natural}\,\tilde{F}\,\tilde U_{\Psi,\mathrm b} \;=\; \exp(d)\,\tilde{u}\,\tilde{F}\,\tilde{u}^{*} .
$$

The verification is direct: writing the wave amplitude as $\tilde{F}_0 = i\,\vec E_0 - \vec B_0$ with $\vec E_0\perp\vec u_\Phi$ and $\vec H_0 = Z_0^{-1}\vec u_\Phi\times\vec E_0$, the identity holds for both polarisations of the wave and hence, the map being linear in $\tilde{F}$, for every null field of that wave. The same computation gives the field of the boosted wave in the frame in which the wave element is the one computed above.

Two consequences deserve recording. First, the electric and magnetic fields are rotated and rescaled by the same $\tilde{u}$ and $\exp(d)$, so the polarisation direction, the propagation direction and the polarisation ellipse are carried by a single Euclidean similarity; this is why the boost of a plane wave can be drawn as a rotation of the wave's triad rather than as a mixing of field components. Second, because the field stays null, the boosted wave is still a radiation field and no Lorentz frame can make either field vanish — the null type of the invariant classification is preserved, as the field-strength article requires.

## Physical Reading

The identity turns the kinematics of a boosted wave into three interpretations of one formula:

- **Frequency.** The coefficient of $i$ in $\tilde P_{\Phi,2}$ is $\exp(d)\omega = \left(\cosh\theta_{\mathrm{rap}} - \cos\theta_{\mathrm{wav}}\sinh\theta_{\mathrm{rap}}\right)\omega$. This is the relativistic Doppler factor of *Exercise: The Relativistic Doppler Effect*, recovered here as the scalar factor of the dilation.
- **Direction.** The rotation $\tilde{u}$ carries $\vec u_\Phi$ to $\cos\theta\,\vec u_\Phi - \sin\theta\,\vec u_e$ with $\vec u_e = (\vec u_{\mathrm b}-\cos\theta_{\mathrm{wav}}\,\vec u_\Phi)/\sin\theta_{\mathrm{wav}}$ the transverse direction of $\vec u_{\mathrm b}$, so that $\vec u_\Phi$ is dragged toward the velocity by the angle $\theta$; in the transverse case this is the elementary form $\vec u_\Phi\cos\theta - \vec u_{\mathrm b}\sin\theta$. This is aberration, recovered as the angle of the rotation.
- **Amplitude and polarisation.** The field is rotated by $\tilde{u}$ and scaled by $\exp(d)$, so the Poynting vector and the energy density inherit the same similarity.

What the identity does **not** say is equally worth stating. The rotation $\tilde{u}$ is a rotation of physical space, not a Lorentz transformation of spacetime; the Lorentz character of the boost has been entirely absorbed into the dilation $\exp(d)$ and the rotation $\tilde{u}$, and this is possible only because the wave is null. For a massive particle the same boost cannot be so reduced: the boost of a timelike four-velocity mixes the temporal and spatial components irreducibly, and there is no dilation and rotation of three-space that reproduces it. The reduction is thus a property of light, not of the Lorentz group.

A second caution is the medium. The identity is an identity of the vacuum algebra, where the source-free system is Lorentz covariant and the field strength transforms in the bivector representation. In a material medium the Lorentz action on the field needs the constitutive relations, and the plane-wave exercise records that the medium setting does not by itself establish the Lorentz covariance of the invariants; the wave element $\tilde P_{\Phi}$ and the boost rotor are unaffected, since they are kinematic, but the field statement is a vacuum statement unless the medium is at rest in a frame in which the constitutive laws are prescribed.


## Checks

1. **The pacwoman.** $\vec u_\Phi(i+\vec u_\Phi)=i\vec u_\Phi+\vec u_\Phi^2=i\vec u_\Phi-e_t=i(i+\vec u_\Phi)$, the three forms equal.
2. **The nullity.** $\langle\tilde P_{\Phi}\rangle_{\natural}=\omega^2(i^2-\vec u_\Phi^2)=\omega^2(-1+1)=0$.
3. **The flagpole's square.** $(e_t+i\vec u_\Phi)^2=e_t+2i\vec u_\Phi+\vec u_\Phi^2=2(e_t+i\vec u_\Phi)=2\tilde Q_{\mathrm{id}}$, and $\tilde Q_{\mathrm{id}}^2=\tfrac14(e_t+2i\vec u_\Phi+\vec u_\Phi^2)=\tilde Q_{\mathrm{id}}$.
4. **The norm of the factor.** $\tilde D\tilde D^{\natural}=(\cosh\tfrac{\theta_{\mathrm{rap}}}{2}-\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}})^2+\sinh^2\tfrac{\theta_{\mathrm{rap}}}{2}\sin^2\theta_{\mathrm{wav}}=\cosh\theta_{\mathrm{rap}}-\sinh\theta_{\mathrm{rap}}\cos\theta_{\mathrm{wav}}$, the cross terms cancelling.
5. **The dilation.** With $\tilde D=\exp(d/2)\tilde u$ that norm is $\exp(d)=\cosh\theta_{\mathrm{rap}}-\sinh\theta_{\mathrm{rap}}\cos\theta_{\mathrm{wav}}$; transversely $\cos\theta_{\mathrm{wav}}=0$ gives $\exp(d)=\cosh\theta_{\mathrm{rap}}=\gamma$.
6. **The parallel case.** $\cos\theta_{\mathrm{wav}}=\pm1$ gives $\exp(d)=\cosh\theta_{\mathrm{rap}}\mp\sinh\theta_{\mathrm{rap}}=e^{\mp\theta_{\mathrm{rap}}}$: no rotation, pure dilation.
7. **The aberration.** $\tan\frac{\theta}{2}=\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\sin\theta_{\mathrm{wav}}/(\cosh\tfrac{\theta_{\mathrm{rap}}}{2}-\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}})$, which at $\cos\theta_{\mathrm{wav}}=0$ is $\tanh\frac{\theta_{\mathrm{rap}}}{2}$.
8. **The angle's cosine.** $\tan\frac{\theta}{2}=\tanh\frac{\theta_{\mathrm{rap}}}{2}$ gives $\cos\theta=(1-\tanh^2\tfrac{\theta_{\mathrm{rap}}}{2})/(1+\tanh^2\tfrac{\theta_{\mathrm{rap}}}{2})=\operatorname{sech}\theta_{\mathrm{rap}}$, with $\sin\theta=\tanh\theta_{\mathrm{rap}}$.
9. **The half-dilation.** Transversely $e^{d/2}\cos\frac{\theta}{2}=\cosh\frac{\theta_{\mathrm{rap}}}{2}$, so $\exp(d/2)=\cosh\frac{\theta_{\mathrm{rap}}}{2}/\cos\frac{\theta}{2}$ and $\exp(d)=\cosh\theta_{\mathrm{rap}}$.
10. **The product rule.** $\vec u_{\mathrm b}\vec u_\Phi=-\cos\theta_{\mathrm{wav}}e_t+\vec u_{\mathrm b}\times\vec u_\Phi$, and $|\vec u_{\mathrm b}\times\vec u_\Phi|^2=\sin^2\theta_{\mathrm{wav}}$ is what carries the magnitude into (4).
11. **The transverse direction.** $\vec u_e=(\vec u_{\mathrm b}-\cos\theta_{\mathrm{wav}}\vec u_\Phi)/\sin\theta_{\mathrm{wav}}$ has norm $(1-2\cos^2\theta_{\mathrm{wav}}+\cos^2\theta_{\mathrm{wav}})^{1/2}/\sin\theta_{\mathrm{wav}}=1$ and $\vec u_e\cdot\vec u_\Phi=0$.
12. **The rotated direction.** $\tilde u\,\vec u_\Phi\,\tilde u^{*}=\cos\theta\,\vec u_\Phi-\sin\theta\,\vec u_e$ preserves the norm, $\cos^2\theta+\sin^2\theta=1$.
13. **The intensity.** $\tilde F_2=\exp(d)\,\tilde u\tilde F\tilde u^{*}$ is quadratic in the field and $\tilde u$ is unitary, so the intensity scales by $\exp(2d)$ and $\langle\tilde F_2\rangle_{\natural}=\exp(2d)\langle\tilde F\rangle_{\natural}=0$.
14. **The boost rotor.** $\langle\tilde U_{\Psi,\mathrm b}\rangle_{\natural}=\cosh^2\frac{\theta_{\mathrm{rap}}}{2}-\sinh^2\frac{\theta_{\mathrm{rap}}}{2}=e_t$, so $\tilde U^{\natural}=\tilde U^{-1}$ and the star is not an inversion.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the propagation direction of the wave, which is null, and the projection read is the helicity weight. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the null wave vector is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the frequency, so the axis names one ray and its opposite is the other projector. The identity of the two rays with the two projectors is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

A boost of an electromagnetic plane wave is a rotation of physical space composed with a dilation, and the rotation and the dilation are the same for the wave element and for the field. The whole result rests on the **pacwoman property** of the N-null element, $\vec u_\Phi(i+\vec u_\Phi) = i(i+\vec u_\Phi) = (i+\vec u_\Phi)\vec u_\Phi$, which factors the boost rotor against the N-null element,

$$
\tilde U_{\Psi,\mathrm b}\left(i+\vec u_\Phi\right) = \left(\cosh\frac{\theta_{\mathrm{rap}}}{2} + \sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\vec u_\Phi\right)\left(i+\vec u_\Phi\right),
$$

leaving a real quaternion $\tilde{D} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + \sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\vec u_\Phi$, a scalar plus a real vector, which is $\exp(d/2)\tilde{u}$ with

$$
\exp(d) = \cosh\theta_{\mathrm{rap}} - \cos\theta_{\mathrm{wav}}\,\sinh\theta_{\mathrm{rap}},
\qquad
\tilde{u} = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\vec u_b,
\qquad
\tan\frac{\theta}{2} = \frac{\sinh\frac{\theta_{\mathrm{rap}}}{2}\sin\theta_{\mathrm{wav}}}{\cosh\frac{\theta_{\mathrm{rap}}}{2} - \sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}}},
$$

where $\theta_{\mathrm{wav}}$ is the angle between $\vec u_{\mathrm b}$ and $\vec u_\Phi$ and $\vec u_b$ the unit vector along $\vec u_{\mathrm b}\times\vec u_\Phi$. Then

$$
\boxed{\;\tilde P_{\Phi,2} = \tilde U_{\Psi,\mathrm b}\tilde P_{\Phi}\tilde U_{\Psi,\mathrm b}^{*} = \exp(d)\tilde{u}\tilde P_{\Phi}\tilde{u}^{*},
\qquad
\tilde{F}_2 = \tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b} = \exp(d)\tilde{u}\tilde{F}\tilde{u}^{*}\;}.
$$

Transversely the dilation is $\gamma$ — the transverse Doppler factor — and $\tan\frac{\theta}{2} = \tanh\frac{\theta_{\mathrm{rap}}}{2}$; parallel to the boost there is no rotation and the dilation is $\exp(\mp\theta_{\mathrm{rap}})$. The reduction is possible only because the wave is null, and the field statement is a vacuum statement.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$, $e_t = 1, \vec e_{\imath}$ | Biquaternion algebra, quaternion basis with $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$, central |
| $\mathbb{B}_{H}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ | Real-quaternion, Hermitian and anti-Hermitian subspaces |
| $\vec\nu_\Phi = \nu_{\Phi}\vec u_\Phi = \omega\vec u_\Phi$ | Wavevector, $2\pi\nu_{\Phi} = \omega$, $\vec u_\Phi$ its unit direction |
| $\tilde P_{\Phi} = \omega(i+\vec u_\Phi)$ | Wave biquaternion (four-wavevector), null, $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$ |
| $\tilde{F}$ | Field-strength biquaternion, pure vector, null for a plane wave, $\tilde P_{\Phi}\tilde{F}=0$ |
| $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | Boost rotor, Hermitian, unit norm; $\theta_{\mathrm{rap}}$ rapidity, $\vec u_{\mathrm b}$ boost direction |
| $\tilde{u} = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\vec u_b$ | Spatial rotation rotor, unit real quaternion |
| $\vec u_b$ | Unit real vector along $\vec u_{\mathrm b}\times\vec u_\Phi$ |
| $\exp(d)$ | Dilation factor, $= \cosh\theta_{\mathrm{rap}} - \cos\theta_{\mathrm{wav}}\sinh\theta_{\mathrm{rap}}$ (Doppler factor) |
| $\theta_{\mathrm{wav}}$ | Angle between $\vec u_{\mathrm b}$ and $\vec u_\Phi$, $\cos\theta_{\mathrm{wav}} = \vec u_{\mathrm b}\cdot\vec u_\Phi$ |
| $\vec u_e = (\vec u_{\mathrm b}-\cos\theta_{\mathrm{wav}}\,\vec u_\Phi)/\sin\theta_{\mathrm{wav}}$ | Unit in-plane vector transverse to $\vec u_\Phi$, pointing toward $\vec u_{\mathrm b}$ |
| $\theta$ | Rotation angle, $\tan\frac{\theta}{2} = \frac{\sinh\frac{\theta_{\mathrm{rap}}}{2}\sin\theta_{\mathrm{wav}}}{\cosh\frac{\theta_{\mathrm{rap}}}{2}-\sinh\frac{\theta_{\mathrm{rap}}}{2}\cos\theta_{\mathrm{wav}}}$ |

## Further Reading

- William E. Baylis, "Relativity in Introductory Physics", *Canadian Journal of Physics* **82** (2004) 853–873 (arXiv:physics/0406158), for the algebra of physical space, the pacwoman property, and the boost of a plane wave as a rotation and a dilation.
- William E. Baylis, *Electrodynamics: A Modern Geometric Approach* (Birkhäuser, 1999), for the paravector formalism in which the result is stated.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the null-element factorisation and the rotor treatment of the Lorentz group.
- Iwo Białynicki-Birula and Zofia Białynicka-Birula, "The role of the Riemann–Silberstein vector in classical and quantum theories of electromagnetism", *Journal of Physics A* **46** (2013) 053001, for the complex-vector description of the free field.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the Doppler effect, aberration and the transformation of the field of a plane wave.
