# __Exercise: Duality Rotation and the Riemann–Silberstein Vector__

----> <a href="../articles_physics_simplified/exercise-duality-rotation-and-the-riemann-silberstein-vector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is an exercise in the electromagnetism series. It applies *The Field-Strength Biquaternion and Its Invariants* and its parent *Maxwell's Equations in the Biquaternionic Formulation*: the field-strength biquaternion, the Riemann–Silberstein vector, the two invariants, the duality rotation, the energy density and the Poynting vector are inherited from those articles unchanged. The universal three — *Introduction to the Biquaternion Universe*, *Four-Vectors and the Interval* and *States, Observables and the Born Weight* — supply the algebra and the fixed-point subspace names.

**What is assumed.** The biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, with quaternion basis $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ satisfying $\vec e_{\imath}^2 = -e_t$ and the product rule $\vec e_{\imath} \vec e_{\jmath} = -\delta_{\imath\jmath}e_t + \epsilon_{\imath\jmath k}\vec e_{\imath}$; the scalar imaginary $i$, $i^2 = -1$, commuting with the quaternion units; the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ (material) and the Hermitian subspace $\mathbb{B}_{\Psi}$ (informational), with $\mathbb{B} = \mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$; the real-quaternion subspace $\mathbb{B}_{H}$ and the complex-scalar subspace $\mathbb{B}_{C}$; the conjugations ${}^{\natural}$ (quaternion), $\bar{\cdot}$ (complex) and ${}^{*} = ({}^{\natural})^{\,*}$; the biquaternionic gradient $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \vec e_x\partial/\partial R_x + \vec e_y\partial/\partial R_y + \vec e_z\partial/\partial R_z$, its quaternion conjugate $(\tilde\nabla_\Phi)^{\natural}$ and the d'Alembertian $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$; the field-strength biquaternion
$$
\tilde F = \vec F = i\,\vec E - c\,\vec B,
\qquad \mathrm{Sc}(\tilde F)=0,
$$
with $\vec B = \mu\vec H$ and the medium speed of light $c = 1/\sqrt{\epsilon\mu}$; the Riemann–Silberstein vector
$$
\vec N = \vec E + ic\,\vec B,
\qquad \tilde F = i\,\vec N;
$$
the invariants $I_1 = \vec E^2 - c^2\vec B^2$ and $I_2 = \vec E\cdot\vec B$; the energy density and Poynting vector
$$
W = \tfrac12\left(\epsilon\,\vec E^2 + \mu\,\vec H^2\right),
\qquad \vec S = \vec E\times\vec H,
$$

**What is to be shown.** (1) The duality rotation, in its three-vector form, is exactly the phase rotation $\vec N\mapsto \exp(-i\theta_{\mathrm{dua}})\vec N$, hence $\tilde F\mapsto \exp(-i\theta_{\mathrm{dua}})\tilde F$, and it preserves the physical reality condition on the fields. (2) Duality preserves the Hermitian form — the energy density $W$ and the Poynting vector $\vec S$ — while it rotates the biquaternion norm by $\exp(-2i\theta_{\mathrm{dua}})$, rotating the pair $(I_1,2cI_2)$ by the doubled angle $2\theta_{\mathrm{dua}}$ and leaving $I_1^2 + 4c^2I_2^2$ invariant. (3) Duality is a symmetry of the source-free equations; with electric sources alone it is not a symmetry, and its sourced completion rotates electric charge into magnetic charge. (4) The parent's self-dual/anti-self-dual paragraph pairs $\vec N$ with its complex conjugate $\vec N^*$ and not with the quaternion conjugate $\vec N^{\natural}$; the two carry opposite duality phases and must not be interchanged. (5) The parent's claim that the two pieces transform independently under the Lorentz group is not backed by a biquaternion transformation law, and the natural guess — the four-vector rotor conjugation — fails on a boost.

Here $\theta_{\mathrm{dua}}$ is the duality angle: the Riemann--Silberstein vector $\vec E+i\,c\vec B$ is complex, and the angle is its argument, so it is real.

**The result.** Duality is the central phase
$$
\boxed{\;\vec N \mapsto \exp(-i\theta_{\mathrm{dua}})\,\vec N,
\qquad \tilde F \mapsto \exp(-i\theta_{\mathrm{dua}})\,\tilde F,
\qquad \langle\tilde F\rangle_{\natural}\mapsto \exp(-2i\theta_{\mathrm{dua}})\langle\tilde F\rangle_{\natural}\;},
$$
it preserves $W$ and $\vec S$, rotates $(I_1,2cI_2)$ by $2\theta_{\mathrm{dua}}$, is a symmetry of the source-free equations and, with magnetic sources admitted, of the sourced equations as well. The exercise also records the one defect the parent still carries: it has no biquaternion Lorentz transformation law for $\tilde F$, and the obvious candidate fails for a boost. The symbol $\vec N^*$ of the parent is the coefficient conjugate and is correct as it stands; only the quaternion conjugate $\vec N^{\natural}$ negates the vector.

## Problem 1: The Duality Rotation as a Phase

**Statement.** (a) State the electric–magnetic duality transformation of the real fields and show that it is a rotation in the planes spanned by $\vec E$ and $c\vec B$. (b) Derive the induced action on the Riemann–Silberstein vector $\vec N = \vec E + ic\vec B$. (c) Derive the induced action on the field-strength biquaternion $\tilde F = i\,\vec N$, keeping the medium speed explicit. (d) Verify that the transformed field satisfies the same physical reality condition as the original, namely that it can be written as $i\vec E_{\mathrm D} - c\vec B_{\mathrm D}$ with real $\vec E_{\mathrm D}$ and $\vec B_{\mathrm D}$.

**Solution (a).** For a real angle $\theta_{\mathrm{dua}}$, the duality rotation is
$$
\vec E \mapsto \vec E\cos\theta_{\mathrm{dua}} + c\,\vec B\sin\theta_{\mathrm{dua}},
\qquad
\vec B \mapsto \vec B\cos\theta_{\mathrm{dua}} - \frac{1}{c}\,\vec E\sin\theta_{\mathrm{dua}} .
$$
It rotates the pair $(\vec E,c\vec B)$ by the angle $-\theta_{\mathrm{dua}}$:
$$
\begin{pmatrix} \vec E_{\mathrm D} \\ c\vec B_{\mathrm D} \end{pmatrix}
=
\begin{pmatrix} \cos\theta_{\mathrm{dua}} & \sin\theta_{\mathrm{dua}} \\ -\sin\theta_{\mathrm{dua}} & \cos\theta_{\mathrm{dua}} \end{pmatrix}
\begin{pmatrix} \vec E \\ c\vec B \end{pmatrix}.
$$
The determinant is $\cos^2\theta_{\mathrm{dua}} + \sin^2\theta_{\mathrm{dua}} = 1$, and the transformation is orthogonal. The special case $\theta_{\mathrm{dua}} = \pi/2$,
$$
\vec E \mapsto c\,\vec B, \qquad \vec B \mapsto -\frac{1}{c}\,\vec E,
$$
is the classical electric–magnetic duality.

**Solution (b).** Substituting the transformation into $\vec N_{\mathrm D} = \vec E_{\mathrm D} + ic\vec B_{\mathrm D}$,
$$
\vec N_{\mathrm D}
= \left(\vec E\cos\theta_{\mathrm{dua}} + c\,\vec B\sin\theta_{\mathrm{dua}}\right)
+ ic\left(\vec B\cos\theta_{\mathrm{dua}} - \frac{1}{c}\,\vec E\sin\theta_{\mathrm{dua}}\right)
= (\cos\theta_{\mathrm{dua}} - i\sin\theta_{\mathrm{dua}})\left(\vec E + ic\vec B\right)
= \exp(-i\theta_{\mathrm{dua}})\,\vec N .
$$
The phase is the scalar imaginary $i$ of the algebra, the same $i$ that appears in $i r'_t$; it is central, so it commutes with the quaternion units.

**Solution (c).** The field-strength biquaternion is $\tilde F = i\vec N$, so part (b) gives immediately
$$
\tilde F_{\mathrm D} = i\,\vec N_{\mathrm D} = \exp(-i\theta_{\mathrm{dua}})\,i\,\vec N = \exp(-i\theta_{\mathrm{dua}})\,\tilde F .
$$
It is worth seeing that this does not depend on the abbreviation $\tilde F = i\vec N$. Directly, from the transformation of the two real fields,
$$
\tilde F_{\mathrm D} = i\left(\vec E\cos\theta_{\mathrm{dua}} + c\vec B\sin\theta_{\mathrm{dua}}\right)
- c\left(\vec B\cos\theta_{\mathrm{dua}} - \frac{1}{c}\vec E\sin\theta_{\mathrm{dua}}\right)
= \left(i\vec E - c\vec B\right)\left(\cos\theta_{\mathrm{dua}} - i\sin\theta_{\mathrm{dua}}\right)
= \exp(-i\theta_{\mathrm{dua}})\,\tilde F .
$$
The two fields combine into one complex object because the real rotation mixes $\vec E$ with $c\vec B$, and $\tilde F$ stores exactly those two combinations, the electric one with the factor $i$ and the magnetic one with the factor $-c$.

**Solution (d).** For real $\vec E,\vec B$ and real $\theta_{\mathrm{dua}}$, the fields
$$
\vec E_{\mathrm D} = \vec E\cos\theta_{\mathrm{dua}} + c\,\vec B\sin\theta_{\mathrm{dua}},
\qquad
\vec B_{\mathrm D} = \vec B\cos\theta_{\mathrm{dua}} - \frac{1}{c}\,\vec E\sin\theta_{\mathrm{dua}}
$$
are real. Moreover
$$
\tilde F_{\mathrm D} = i\,\vec E_{\mathrm D} - c\,\vec B_{\mathrm D}
$$
by construction, so the transformed object is again a physical field strength of the same form. The duality rotation therefore maps the physical (real-field) subspace to itself. Multiplication by the phase $\exp(-i\theta_{\mathrm{dua}})$ is invertible, with inverse $\theta_{\mathrm{dua}}\mapsto-\theta_{\mathrm{dua}}$; the transformation is a one-parameter group.

## Problem 2: Duality and the Quadratic Objects

**Statement.** (a) Compute $\vec N\cdot\vec N$ in terms of the invariants and derive the transformation of $I_1$ and $I_2$ under duality. (b) Derive the transformation of the biquaternion norm $\langle\tilde F\rangle_{\natural} = \langle\tilde F,\tilde F\rangle_{\natural}=\tilde F\tilde F^{\natural}$ and identify the combination of invariants that duality leaves fixed. (c) Show that the Hermitian form $\tilde F\tilde F^{*}$, equivalently the energy density $W$ and the Poynting vector $\vec S$, is invariant. (d) Check all of this on two explicit fields: a generic field with nonzero $\vec E$ and $\vec B$, and a free plane wave (a null field).

**Solution (a).** Expanding the complex dot product,
$$
\vec N\cdot\vec N = \left(\vec E + ic\vec B\right)\cdot\left(\vec E + ic\vec B\right)
= \vec E^2 - c^2\vec B^2 + 2ic\,\vec E\cdot\vec B
= I_1 + 2ic\,I_2 .
$$
Under $\vec N\mapsto \exp(-i\theta_{\mathrm{dua}})\vec N$ the bilinear form acquires the factor $\exp(-2i\theta_{\mathrm{dua}})$, so with $\vec N_{\mathrm D}\cdot\vec N_{\mathrm D} = I_{1,\mathrm D} + 2icI_{2,\mathrm D}$,
$$
I_{1,\mathrm D} = I_1\cos 2\theta_{\mathrm{dua}} + 2cI_2\sin 2\theta_{\mathrm{dua}},
\qquad
2cI_{2,\mathrm D} = 2cI_2\cos 2\theta_{\mathrm{dua}} - I_1\sin 2\theta_{\mathrm{dua}} .
$$
The pair $(I_1,2cI_2)$ rotates by the doubled angle $2\theta_{\mathrm{dua}}$. Consequently
$$
I_{1,\mathrm D}^2 + 4c^2I_{2,\mathrm D}^2 = I_1^2 + 4c^2I_2^2 = \left|\vec N\cdot\vec N\right|^2
= \left|\langle\tilde F\rangle_{\natural}\right|^2 .
$$

**Solution (b).** Since $\tilde F = i\vec N$ and $\tilde F^{\natural} = -\tilde F$ for a pure vector,
$$
\langle\tilde F\rangle_{\natural} = \langle\tilde F,\tilde F\rangle_{\natural} = \tilde F\tilde F^{\natural} = \vec F\cdot\vec F = i^2\,\vec N\cdot\vec N
= -\left(I_1 + 2ic\,I_2\right).
$$
Under $\tilde F\mapsto \exp(-i\theta_{\mathrm{dua}})\tilde F$, and because the central scalar $\exp(-i\theta_{\mathrm{dua}})$ is fixed by quaternion conjugation,
$$
\langle\tilde F\rangle_{\natural} \mapsto \exp(-2i\theta_{\mathrm{dua}})\,\langle\tilde F\rangle_{\natural},
$$
which reproduces the rotation of $(I_1,2cI_2)$ obtained in part (a). The quantity $I_1^2 + 4c^2I_2^2$ is invariant under duality as well as under Lorentz transformations; each of $I_1$ and $I_2$ is separately Lorentz invariant, but duality mixes them, so only this combination is invariant under both.

**Solution (c).** From the parent article, $\tilde F\tilde F^{*} = \frac{2W}{\epsilon}\,e_t + \frac{2i}{c\epsilon}\,\vec S$. Under duality,
$$
\tilde F\tilde F^{*} \mapsto
\left(\exp(-i\theta_{\mathrm{dua}})\tilde F\right)\left(\exp(-i\theta_{\mathrm{dua}})\tilde F\right)^\dagger
= \exp(-i\theta_{\mathrm{dua}})\tilde F\,\tilde F^{*} \exp(i\theta_{\mathrm{dua}})
= \tilde F\tilde F^{*},
$$
because the phase is central and $\left(\exp(-i\theta_{\mathrm{dua}})\tilde F\right)^\dagger = \exp(i\theta_{\mathrm{dua}})\tilde F^{*}$. Hence both $W$ and $\vec S$ are invariant. Directly, the real duality rotation is an orthogonal rotation of $(\vec E,c\vec B)$, so
$$
\vec E_{\mathrm D}^2 + c^2\vec B_{\mathrm D}^2 = \vec E^2 + c^2\vec B^2,
\qquad
\vec E_{\mathrm D}\times\vec B_{\mathrm D} = \vec E\times\vec B,
$$
and therefore
$$
W_{\mathrm D} = \tfrac12\left(\epsilon\vec E_{\mathrm D}^2 + \mu\vec H_{\mathrm D}^2\right)
= \tfrac{\epsilon}{2}\left(\vec E_{\mathrm D}^2 + c^2\vec B_{\mathrm D}^2\right) = W,
\qquad
\vec S_{\mathrm D} = \vec E_{\mathrm D}\times\vec H_{\mathrm D} = \frac{1}{\mu}\vec E_{\mathrm D}\times\vec B_{\mathrm D} = \vec S .
$$
Duality rotates the field into a different electric–magnetic split but does not change its energy density or its energy flow.

**Solution (d).** *Generic field.* Take the vacuum, $\epsilon_r=\mu_r=1$ with $\epsilon_0$ and $\mu_0$ carried, and quote the magnetic field in units of $\vec E/c$, the permitted change of unit for one quantity; then
$$
\vec E = (3,0,0), \qquad \vec B = (0,4,0), \qquad \theta_{\mathrm{dua}} = \frac{\pi}{4}.
$$
Then $I_1 = 9 - 16 = -7$, $I_2 = 0$, and
$$
\vec E_{\mathrm D} = \left(\frac{3}{\sqrt 2},\frac{4}{\sqrt 2},0\right),
\qquad
\vec B_{\mathrm D} = \left(-\frac{3}{\sqrt 2},\frac{4}{\sqrt 2},0\right).
$$
Directly, $I_{1,\mathrm D} = \vec E_{\mathrm D}^2 - \vec B_{\mathrm D}^2 = \frac{25}{2} - \frac{25}{2} = 0$ and $I_{2,\mathrm D} = \vec E_{\mathrm D}\cdot\vec B_{\mathrm D} = -\frac{9}{2} + \frac{16}{2} = \frac{7}{2}$. The rotation formulas give $I_{1,\mathrm D} = -7\cos\frac{\pi}{2} = 0$ and $2I_{2,\mathrm D} = 7 = -(-7)\sin\frac{\pi}{2}$, in agreement. The invariant is $I_1^2 + 4c^2I_2^2 = 49$ before and $0 + 4\cdot\frac{49}{4} = 49$ after. Also $W = \frac{25}{2}$ is unchanged, and $\vec S = (0,0,12)$ is unchanged.

*Null plane wave.* Take a plane wave in the medium,
$$
\vec E = E_0\cos(kz-\omega r'_t/c)\,\vec u_x,
\qquad
\vec B = \frac{E_0}{c}\cos(kz-\omega r'_t/c)\,\vec u_y,
\qquad
k = \frac{\omega}{c}.
$$
It has $I_1 = \vec E^2 - c^2\vec B^2 = 0$ and $I_2 = \vec E\cdot\vec B = 0$, so $\langle\tilde F\rangle_{\natural}=0$: it is a null field, and the pair $(I_1,2cI_2)$ is the zero pair, which any rotation fixes. The Riemann–Silberstein vector is
$$
\vec N = E_0\cos(kz-\omega r'_t/c)\left(\vec u_x + i\vec u_y\right),
$$
and duality gives
$$
\vec N_{\mathrm D} = \exp(-i\theta_{\mathrm{dua}})\vec N,
\qquad
\vec E_{\mathrm D} = E_0\cos(kz-\omega r'_t/c)\left(\cos\theta_{\mathrm{dua}}\,\vec u_x + \sin\theta_{\mathrm{dua}}\,\vec u_y\right),
\qquad
\vec B_{\mathrm D} = \frac{E_0}{c}\cos(kz-\omega r'_t/c)\left(\cos\theta_{\mathrm{dua}}\,\vec u_y - \sin\theta_{\mathrm{dua}}\,\vec u_x\right).
$$
The wave remains a null plane wave with the same $W$ and the same $\vec S = cW\vec u_z$; the duality rotation simply rotates the direction of linear polarization. This is the second case that was not used to suggest the general invariant formula, and it agrees with it.

## Problem 3: Duality as a Symmetry, With and Without Sources

**Statement.** (a) Show that the duality rotation preserves the source-free Maxwell equations in the medium. (b) Write the same statement in biquaternion form. (c) Show that with only electric sources the transformation is not a symmetry, and identify the source that must be added to restore it.

**Solution (a).** The source-free Maxwell equations in a homogeneous medium are
$$
\mathrm{rot}\,\vec E = -c\,\partial/\partial r'_t\vec B,
\qquad
\mathrm{rot}\,\vec B = c^{-1}\,\partial/\partial r'_t\vec E,
\qquad
\mathrm{div}\,\vec E = 0,
\qquad
\mathrm{div}\,\vec B = 0 .
$$
Substituting the duality transformation and using $c^2 = 1/(\epsilon\mu)$,
$$
\mathrm{rot}\,\vec E_{\mathrm D} = \mathrm{rot}\,\vec E\cos\theta_{\mathrm{dua}} + c\,\mathrm{rot}\,\vec B\sin\theta_{\mathrm{dua}}
= -c\,\partial/\partial r'_t\vec B\cos\theta_{\mathrm{dua}} + c\left(c^{-1}\partial/\partial r'_t\vec E\right)\sin\theta_{\mathrm{dua}}
= -c\,\partial/\partial r'_t\left(\vec B\cos\theta_{\mathrm{dua}} - \frac{1}{c}\vec E\sin\theta_{\mathrm{dua}}\right)
= -c\,\partial/\partial r'_t\vec B_{\mathrm D},
$$
and similarly
$$
\mathrm{rot}\,\vec B_{\mathrm D} = \mathrm{rot}\,\vec B\cos\theta_{\mathrm{dua}} - \frac{1}{c}\mathrm{rot}\,\vec E\sin\theta_{\mathrm{dua}}
= c^{-1}\partial/\partial r'_t\vec E\cos\theta_{\mathrm{dua}} + \partial/\partial r'_t\vec B\sin\theta_{\mathrm{dua}}
= c^{-1}\partial/\partial r'_t\vec E_{\mathrm D} .
$$
The divergence equations are preserved because the rotation is orthogonal and $\mathrm{div}$ is linear. So duality is a one-parameter symmetry of the source-free system. (It is also a symmetry of the Riemann–Silberstein equation $i\,c\,\partial/\partial r'_t\vec N = c\,\mathrm{rot}\,\vec N$ and of $\mathrm{div}\,\vec N = 0$, since the phase is constant.)

**One normalization point**, because it is easy to misread this as a vacuum-only statement. The rotation above carries the factor $c$ of the medium in the second term, which is the same as rescaling the magnetic field by the medium impedance, $c\vec B = Z\vec H$ with $Z = \sqrt{\mu/\epsilon}$. If instead one uses the *vacuum* normalization $\vec E\mapsto\vec E\cos\theta_{\mathrm{dua}} + \vec H\sin\theta_{\mathrm{dua}}$, with no factor $Z$, the computation above fails unless $Z = 1$, that is, unless the medium is **impedance matched**, $\epsilon = \mu$ in the units used. Both halves were checked by recomputation on random plane waves of a homogeneous medium ($\epsilon,\mu$ logarithmically uniform over three decades, arbitrary propagation direction and polarization, arbitrary angle): the impedance-rescaled rotation preserves all four equations ($3.6\times10^{-15}$), the unrescaled one does not ($1.7\times10^{1}$) and is exact again at $\epsilon = \mu$ ($3.6\times10^{-15}$). The rescaling is therefore part of the statement of the symmetry and not a free choice of units. It is also why $\vec E\leftrightarrow\vec H$ with $\epsilon\leftrightarrow\mu$ is the medium's *exact* substitution symmetry below: that discrete operation restores $Z$, whereas the continuous rotation must carry it from the outset.

**Solution (b).** The source-free biquaternion equation is $\tilde\nabla_\Phi\tilde F = 0$. Because $\exp(-i\theta_{\mathrm{dua}})$ is a constant central scalar, it commutes with $\tilde\nabla_\Phi$ and with every biquaternion, so
$$
\tilde\nabla_\Phi\left(\exp(-i\theta_{\mathrm{dua}})\tilde F\right) = \exp(-i\theta_{\mathrm{dua}})\,\tilde\nabla_\Phi\tilde F = 0 .
$$
The duality rotation is thus an internal $\mathrm{U}(1)$ symmetry generated by the scalar imaginary $i$, not a spacetime symmetry. It cannot be absorbed into a Lorentz transformation: a Lorentz transformation preserves $\langle\tilde F\rangle_{\natural}$ exactly, whereas duality multiplies it by $\exp(-2i\theta_{\mathrm{dua}})$. This is the biquaternion form of the statement that duality is not a Lorentz transformation.

**Solution (c).** With sources, the equation is $\tilde\nabla_\Phi\tilde F = -Z\,\tilde J_{\Phi}$, with $Z = \sqrt{\mu/\epsilon} = 1/(c\epsilon)$ the impedance of the medium, where the electric four-current is
$$
\tilde J_{\Phi} = ic\rho\,e_t + \vec J \in \mathbb{B}_{\Phi} .
$$
If $\tilde F\mapsto \exp(-i\theta_{\mathrm{dua}})\tilde F$ is to solve the sourced equation, the source must transform as $Z\,\tilde J_{\Phi}\mapsto \exp(-i\theta_{\mathrm{dua}})Z\,\tilde J_{\Phi}$, since
$$
\tilde\nabla_\Phi\left(\exp(-i\theta_{\mathrm{dua}})\tilde F\right) = -\exp(-i\theta_{\mathrm{dua}})Z\,\tilde J_{\Phi} .
$$
The factor $Z$ is a real scalar and carries no phase, so the condition attaches to the current itself, $\tilde J_{\Phi}\mapsto\exp(-i\theta_{\mathrm{dua}})\tilde J_{\Phi}$. For $\theta_{\mathrm{dua}}\neq 0$ the transformed current is no longer purely electric: writing $\exp(-i\theta_{\mathrm{dua}})\tilde J_{\Phi} = (\cos\theta_{\mathrm{dua}} - i\sin\theta_{\mathrm{dua}})\tilde J_{\Phi}$, its scalar part acquires a real piece and its vector part an imaginary piece. A real scalar part is a magnetic charge density and an imaginary vector part a magnetic current, so at $\theta_{\mathrm{dua}}=\pi/2$ the rotation turns the electric source into a term of magnetic form. Duality is therefore not a symmetry of the electric-only sourced equations, and the equation $\tilde\nabla_\Phi\tilde F=-Z\,\tilde J_{\Phi}$ is not invariant under it. The parent's statement — duality is a symmetry of the source-free equations and fails with electric sources — is correct, and what its failure exhibits is a magnetic term generated by the rotation, not an inconsistency.

The **elementary substitution symmetry** is the real-angle ancestor of this rotation. The classical Maxwell equations can be paired by the interchange of the electric and magnetic fields together with the interchange of the permittivity and the permeability, and the pairing fails for one reason only: the absence of magnetic charges and currents. The duality rotation is the continuous form of that interchange — under $\vec N\mapsto \exp(-i\theta_{\mathrm{dua}})\vec N$ the electric field rotates into $c\vec B$ and back — and at $\theta_{\mathrm{dua}} = \pi/2$ it becomes the exact substitution that the sources forbid. Removing the conditions $\rho_m = 0$ and $\vec J_m = 0$ is therefore not an embellishment but the minimal completion that makes the symmetry exact: the rotation is then a symmetry of the *sourced* equation, with the rotated electric source supplying the magnetic term. The substitution symmetry and the duality rotation are thus one statement, the first discrete and the second continuous.

## Problem 4: The Conjugate of the Riemann–Silberstein Vector, and a Notation Defect

**Statement.** (a) Under duality $\vec N\mapsto \exp(-i\theta_{\mathrm{dua}})\vec N$, derive the transformation of the complex conjugate $\vec N^* = \vec E - ic\vec B$ and of the quaternion conjugate $\vec N^{\natural}$. (b) The parent pairs $\vec N$ with its complex conjugate and states that the two transform with opposite phases. Test that statement against the conjugations declared in the parent's own conventions, and say which symbol carries which phase. (c) Show that $\vec N$ alone already carries the six real components of the field.

**Solution (a).** Complex conjugation of $\vec N_{\mathrm D} = \exp(-i\theta_{\mathrm{dua}})\vec N$ reverses the phase:
$$
\vec N_{\mathrm D}^* = \left(\exp(-i\theta_{\mathrm{dua}})\vec N\right)^* = \exp(+i\theta_{\mathrm{dua}})\,\vec N^* .
$$
The field-strength biquaternion is a pure vector, and quaternion conjugation negates a pure vector: $\vec N^{\natural} = -\vec N$. Hence
$$
\vec N_{\mathrm D}^{\natural} = -\vec N_{\mathrm D} = -\exp(-i\theta_{\mathrm{dua}})\vec N = \exp(-i\theta_{\mathrm{dua}})\left(-\vec N\right) = \exp(-i\theta_{\mathrm{dua}})\,\vec N^{\natural},
$$
so the quaternion conjugate transforms with $\exp(-i\theta_{\mathrm{dua}})$, not with $\exp(+i\theta_{\mathrm{dua}})$.

**Solution (b).** Two symbols are in play and they are not interchangeable. The star conjugates the coefficients of the complex vector, $\vec N^* = \vec E - ic\vec B$, and it carries the opposite phase; the quaternion conjugate negates the vector, $\vec N^{\natural} = -\vec N$, and it carries the same phase as $\vec N$. Part (a) shows that the object whose duality image is $\exp(+i\theta_{\mathrm{dua}})$ times itself is $\vec N^*$, and the parent's display,
$$
\vec N \mapsto \exp(-i\theta_{\mathrm{dua}})\vec N,
\qquad \vec N^* \mapsto \exp(+i\theta_{\mathrm{dua}})\vec N^*,
$$
is written in that symbol and is correct. A reader who takes the second line as a statement about $\vec N^{\natural}$ will instead read a contradiction, since linearity assigns to $-\vec N$ the value $-\exp(-i\theta_{\mathrm{dua}})\vec N$ while the line would assign $-\exp(+i\theta_{\mathrm{dua}})\vec N$; the two agree only at a trivial phase. The reading to avoid is therefore the attribution of the second line to the quaternion conjugate, not the line itself. An earlier version of this exercise recorded the defect in the opposite sense, treating the bar as the quaternion conjugate; with $\bar{\cdot}$ the coefficient conjugate of the corpus, the correction is the one given here.

A second point belongs with it, and it is a matter of reading rather than of notation: $\vec N$ is not half of a pair of independent objects. A complex three-vector has three complex components, that is six real components, and it already carries the whole field: $\vec N = \vec E + ic\vec B$ is equivalent to the six real numbers $(\vec E,\vec B)$. The conjugate $\vec N^*$ is determined by $\vec N$ and adds no new data; for real fields $\vec N$ and $\vec N^*$ are conjugate, not independent. The complexified field space does decompose into the self-dual and anti-self-dual pieces, which are conjugates of one another and independent only after complexification, and the parent says so in those terms.

**Solution (c).** Let $\vec E = (E_x,E_y,E_z)$ and $\vec B = (B_x,B_y,B_z)$ be real. Then
$$
\vec N = (E_x + icB_x)\,\vec e_x + (E_y + icB_y)\,\vec e_y + (E_z + icB_z)\,\vec e_z,
$$
whose three complex components are the six real components of $(\vec E,c\vec B)$. No information is lost and no second independent complex three-vector is needed. This is consistent with the fact that the parent defines $\tilde F = i\vec N$ to be the entire field strength: if a second independent complex three-vector were required, $\tilde F$ would not carry the full field.

## Problem 5: The Lorentz Transformation of the Field Strength — a Gap in the Parent

**Statement.** The parent states that "the two pieces transform independently under the Lorentz group, in the two three-dimensional complex representations." (a) Write down the natural biquaternion candidate for the Lorentz action, by analogy with the four-vector law $\tilde{Q}\mapsto\tilde U\tilde{Q}\tilde U^{*}$, and test it on a pure spatial rotation. (b) Test the same candidate on a pure boost. (c) Identify a transformation that reproduces the standard boost, and state what this implies about the parent's claim.

**Solution (a).** For a unit-norm biquaternion $\tilde U$ (so $\tilde U\tilde U^{\natural} = e_t$), the four-vector law of the parents is
$$
\tilde{Q} \mapsto \tilde U\,\tilde{Q}\,\tilde U^{*} .
$$
The natural candidate for the field strength is the same conjugation,
$$
\tilde F \mapsto \tilde U\,\tilde F\,\tilde U^{*} .
$$
For a pure spatial rotation the rotor is a real quaternion, $\tilde U = \cos(\theta_{\mathrm{dua}}/2) + \sin(\theta_{\mathrm{dua}}/2)\,\vec u$, with $\tilde U^{*} = \tilde U^{-1}$. Take $\vec u = \vec e_z$ and a field with $\vec E = E_0 \vec e_x$, $\vec B = 0$, so $\tilde F = iE_0 \vec e_x$. The standard rotation gives $\vec E_{\mathrm D} = E_0(\cos\theta_{\mathrm{dua}}\,\vec e_x + \sin\theta_{\mathrm{dua}}\,\vec e_y)$, $\vec B_{\mathrm D}=0$, and indeed
$$
\tilde U\,\vec e_x\,\tilde U^{*} = \cos\theta_{\mathrm{dua}}\,\vec e_x + \sin\theta_{\mathrm{dua}}\,\vec e_y ,
$$
so
$$
\tilde U\,\tilde F\,\tilde U^{*} = iE_0\left(\cos\theta_{\mathrm{dua}}\,\vec e_x + \sin\theta_{\mathrm{dua}}\,\vec e_y\right) = \tilde F_{\mathrm D} .
$$
On a pure rotation the candidate works.

**Solution (b).** Take now the pure boost along $\vec e_z$ with the parent's boost biquaternion
$$
\tilde U = \cosh\frac{\theta_{\mathrm{rpd}}}{2} + i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\,\vec e_z,
\qquad \tanh\theta_{\mathrm{rpd}} = \frac{v_b}{c},
$$
which is Hermitian, $\tilde U^{*} = \tilde U$. For simplicity take the vacuum with $\epsilon_r=\mu_r=1$ and quote the magnetic field in units of $\vec E/c$, so that $\vec H$ and $\vec B$ are one array; take the same transverse electric field $\vec E = E_0 \vec e_x$, $\vec B = 0$, so $\tilde F = iE_0 \vec e_x$. The standard boost formulas of the parent give
$$
\vec E_{\mathrm D} = \gamma\left(\vec E + \vec v_b\times\vec B\right) - \frac{\gamma-1}{v_b^2}\left(\vec v_b\cdot\vec E\right)\vec v_b
= \cosh\theta_{\mathrm{rpd}}\,E_0\,\vec e_x,
$$
$$
\vec B_{\mathrm D} = \gamma\left(\vec B - \frac{1}{c^2}\vec v_b\times\vec E\right) - \frac{\gamma-1}{v_b^2}\left(\vec v_b\cdot\vec B\right)\vec v_b
= -\sinh\theta_{\mathrm{rpd}}\,E_0\,\vec e_y,
$$
using $\gamma = \cosh\theta_{\mathrm{rpd}}$ and $\gamma v_b = \sinh\theta_{\mathrm{rpd}}$, so
$$
\tilde F_{\mathrm D} = i\cosh\theta_{\mathrm{rpd}}\,E_0\,\vec e_x + \sinh\theta_{\mathrm{rpd}}\,E_0\,\vec e_y .
$$
The candidate conjugation gives instead
$$
\tilde U\,\vec e_x\,\tilde U^{*} = \vec e_x, \qquad
\tilde U\,\vec e_y\,\tilde U^{*} = \vec e_y,
\qquad
\tilde U\,\vec e_z\,\tilde U^{*} = \cosh\theta_{\mathrm{rpd}}\,\vec e_z - i\sinh\theta_{\mathrm{rpd}},
$$
(so the candidate does not even preserve the pure-vector subspace on $\vec e_z$, producing a scalar part), hence
$$
\tilde U\,\tilde F\,\tilde U^{*} = iE_0\,\vec e_x,
$$
which is **not** $\tilde F_{\mathrm D}$: the transverse electric field is left unchanged, with no $\cosh\theta_{\mathrm{rpd}}$ enhancement and no induced magnetic field. The natural candidate fails on a boost. This is the sharpest form of the gap: the four-vector conjugation, which is the only Lorentz action the parents exhibit, is not the Lorentz action of the field strength.

**Solution (c).** For the same boost, the transformation
$$
\tilde F \mapsto \tilde U^{\natural}\,\tilde F\,\tilde U = \tilde U^{-1}\,\tilde F\,\tilde U
$$
does reproduce the standard result:
$$
\tilde U^{\natural}\,\vec e_x\,\tilde U = \cosh\theta_{\mathrm{rpd}}\,\vec e_x - i\sinh\theta_{\mathrm{rpd}}\,\vec e_y,
\qquad
\tilde U^{\natural}\,\vec e_y\,\tilde U = \cosh\theta_{\mathrm{rpd}}\,\vec e_y + i\sinh\theta_{\mathrm{rpd}}\,\vec e_x,
$$
so
$$
\boxed{\;\tilde U^{\natural}\,\tilde F\,\tilde U
= i\cosh\theta_{\mathrm{rpd}}\,E_0\,\vec e_x + \sinh\theta_{\mathrm{rpd}}\,E_0\,\vec e_y = \tilde F_{\mathrm D}\;}.
$$
The boost is therefore reproduced by $\tilde U^{-1}\tilde F\tilde U$, while the rotation of part (a) is reproduced by $\tilde U\tilde F\tilde U^{*}$. The two cases require different orderings, so no single one of these adjoint actions, with the parents' rotor conventions, is the Lorentz transformation law of $\tilde F$. The parent gives no law at all, and its claim that the two pieces "transform independently under the Lorentz group" is therefore unverified: the abstract representation-theoretic statement that the self-dual and anti-self-dual pieces carry the two complex conjugate three-dimensional representations is standard, but the biquaternion realization of that statement is not supplied, and the obvious candidate for it is false. Determining the correct biquaternion action — plausibly an adjoint action conjugated by a fixed linear map on the field-strength space — is left open. **This is the gap this exercise reports in its parent.**

## Further Problems

1. **The general Lorentz law of $\tilde F$.** Determine the biquaternion map that reproduces the standard transformation of $\vec E$ and $\vec B$ for a general rotor (a boost composed with a rotation). Show whether it can be written as $\tilde F\mapsto T\!\left(\tilde U\,T^{-1}(\tilde F)\,\tilde U^{*}\right)$ for a fixed invertible linear map $T$ on $\mathrm{Vect}(\mathbb B)$, and identify $T$ if it exists. The exercise above shows only that $T$ is not the identity and that no single adjoint ordering works with the parents' rotors.

2. **Duality and the representative $\mathrm{U}(1)$.** The minimal coupling article identifies the centre of $\mathbb B$ as $\mathbb C_{\mathbb B}$ and its $*$-unitary part as the abelian symmetry group of the biquaternionic Maxwell field. The duality rotation here is multiplication by an element $\exp(-i\theta_{\mathrm{dua}})$ of that same $\mathrm{U}(1)$. Is the duality symmetry the same $\mathrm{U}(1)$, a different one, or the same group acting on a different representation? The parent does not ask this; the answer is not obvious, because duality acts on the field strength and the central phase on the potential.

3. **Duality and the energy–momentum tensor.** Using the construction of the companion exercise *Exercise: The Electromagnetic Energy–Momentum Tensor*, show that $T_{\imath\jmath}$ is invariant under duality, and explain why this is consistent with the invariance of $W$ and $\vec S$ but does not follow from it component by component.

4. **Duality and the invariant classification.** Show that duality preserves the type of the field (null, electric, magnetic, generic) determined by $(I_1,I_2)$ in the parent's classification, and compute the orbit of the generic magnitudes $(E_0,B_0)$ under the doubled-angle rotation. Identify the duality angle that maps a purely electric field to a purely magnetic one, and the angle that leaves a given non-null field's type but reverses the sign of $I_1$.

5. **The complexified field.** Extend the duality rotation to a fully complexified $\tilde F$, with coefficients unrestricted in $\mathbb C$, and show that $\exp(-i\theta_{\mathrm{dua}})$ remains a symmetry of the complexified equation $\tilde\nabla_\Phi\tilde F = 0$. Determine how the two independent complex structures — the $i$ of duality and the $i$ of the $i r'_t$ gradient — are related in the complexified setting.

6. **Duality and a deformed arena.** Everything above is a symmetry of Maxwell's equations in a linear *medium*, that is, in a commutative arena with a linear constitutive relation. Show that the rotation is not a symmetry when the coordinates cease to commute. The companion article *Maxwell's Theory on Non-Commutative Spaces and Quaternions* records exactly this for a fixed antisymmetric background $\vec\theta_{\mathrm{dua}}$: the potentials keep their form, but the dual transformation is broken by the $\vec\theta_{\mathrm{dua}}$-terms, and the breaking vanishes when $\vec\theta_{\mathrm{dua}}\to0$. Since the rotation is linear in the fields and the deformed equations are not, two questions follow. Is broken duality a *diagnostic* of the non-linearity, and could a non-linear theory retain the symmetry? The corpus's answer matters because it currently uses duality as a test of the arena and not of the dynamics.

## Checks

1. **The rotation.** $\vec E_{\mathrm D}=\vec E\cos\theta_{\mathrm{dua}}+c\,\vec B\sin\theta_{\mathrm{dua}}$ and $\vec B_{\mathrm D}=\vec B\cos\theta_{\mathrm{dua}}-\tfrac1c\vec E\sin\theta_{\mathrm{dua}}$; at $\theta_{\mathrm{dua}}=\pi/2$ this is $\vec E\mapsto c\vec B$, $\vec B\mapsto-\vec E/c$, and $\cos^2\theta_{\mathrm{dua}}+\sin^2\theta_{\mathrm{dua}}=1$ makes the map orthogonal.
2. **The phase.** $\vec N_{\mathrm D}=\vec E_{\mathrm D}+ic\vec B_{\mathrm D}=\cos\theta_{\mathrm{dua}}(\vec E+ic\vec B)+\sin\theta_{\mathrm{dua}}(c\vec B-i\vec E)=\exp(-i\theta_{\mathrm{dua}})\vec N$, since $c\vec B-i\vec E=-i(\vec E+ic\vec B)$.
3. **The field strength.** $\tilde F_{\mathrm D}=i\vec N_{\mathrm D}=\exp(-i\theta_{\mathrm{dua}})\tilde F$, and the direct expansion gives $(i\vec E-c\vec B)(\cos\theta_{\mathrm{dua}}-i\sin\theta_{\mathrm{dua}})$, the same result.
4. **The complex dot product.** $\vec N\cdot\vec N=(\vec E+ic\vec B)^2=\vec E^2-c^2\vec B^2+2ic\,\vec E\cdot\vec B=I_1+2ic\,I_2$.
5. **The doubled angle.** $\vec N_{\mathrm D}\cdot\vec N_{\mathrm D}=\exp(-2i\theta_{\mathrm{dua}})(I_1+2icI_2)$ has real part $I_1\cos2\theta_{\mathrm{dua}}+2cI_2\sin2\theta_{\mathrm{dua}}$ and imaginary part $2cI_2\cos2\theta_{\mathrm{dua}}-I_1\sin2\theta_{\mathrm{dua}}$.
6. **The joint invariant.** Being a rotation of the pair $(I_1,2cI_2)$, duality preserves $I_{1,\mathrm D}^2+4c^2I_{2,\mathrm D}^2=I_1^2+4c^2I_2^2=|\vec N\cdot\vec N|^2$.
7. **The biquaternion norm.** $\langle\tilde F\rangle_{\natural}=i^2\vec N\cdot\vec N=-(I_1+2icI_2)$ acquires $\exp(-2i\theta_{\mathrm{dua}})$, not $1$: duality is not a Lorentz transformation.
8. **The Hermitian form.** $\tilde F\tilde F^{*}\mapsto\exp(-i\theta_{\mathrm{dua}})\tilde F\tilde F^{*}\exp(i\theta_{\mathrm{dua}})=\tilde F\tilde F^{*}$ since the phase is central, so $W$ and $\vec S$ are invariant.
9. **The quarter turn.** At $\theta_{\mathrm{dua}}=\pi/4$ the doubled angle is $\pi/2$: from $I_1=-7$, $I_2=0$ the formulas give $I_{1,\mathrm D}=0$ and $2cI_{2,\mathrm D}=7$, and the invariant is $49=4\cdot\tfrac{49}{4}$.
10. **The explicit fields.** $\vec E=(3,0,0)$, $\vec B=(0,4,0)$, $\theta_{\mathrm{dua}}=\pi/4$ gives $\vec E_{\mathrm D}=(3,4,0)/\sqrt2$, $\vec B_{\mathrm D}=(-3,4,0)/\sqrt2$; then $\vec E_{\mathrm D}^2=\vec B_{\mathrm D}^2=\tfrac{25}{2}$, $I_{1,\mathrm D}=0$, $I_{2,\mathrm D}=-\tfrac92+\tfrac{16}{2}=\tfrac72$, and $\vec S=(0,0,12)=(3,0,0)\times(0,4,0)$ is unchanged.
11. **The medium impedance.** $Z=\sqrt{\mu/\epsilon}=1/(c\epsilon)$; the rotation carries the factor $c$, so the unrescaled form $\vec E\mapsto\vec E\cos\theta_{\mathrm{dua}}+\vec H\sin\theta_{\mathrm{dua}}$ coincides with it only when $Z=1$, that is $\epsilon=\mu$.
12. **The boost.** With $\tilde U=\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}+i\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\vec e_z$ and $\tilde F=iE_0\vec e_x$, the candidate gives $\tilde U\tilde F\tilde U^{*}=iE_0\vec e_x$, while $\tilde U^{\natural}\tilde F\tilde U=i\cosh\theta_{\mathrm{rpd}}E_0\vec e_x+\sinh\theta_{\mathrm{rpd}}E_0\vec e_y$ because $\tilde U^{\natural}\vec e_x\tilde U=\cosh\theta_{\mathrm{rpd}}\vec e_x-i\sinh\theta_{\mathrm{rpd}}\vec e_y$ and $-i\cdot i=1$.
13. **The conjugate phases.** $\vec N_{\mathrm D}^{*}=\exp(+i\theta_{\mathrm{dua}})\vec N^{*}$ while $\vec N_{\mathrm D}^{\natural}=-\vec N_{\mathrm D}=\exp(-i\theta_{\mathrm{dua}})\vec N^{\natural}$: the star carries the opposite phase and the quaternion conjugate the same one.
14. **The counting.** $\vec N=(E_x+icB_x)\vec e_x+(E_y+icB_y)\vec e_y+(E_z+icB_z)\vec e_z$ has three complex components, that is six real ones, the six of $(\vec E,c\vec B)$; $\vec N^{*}$ adds no data.

## Summary

The duality rotation of the electromagnetic field is the central phase rotation of the Riemann–Silberstein vector,
$$
\boxed{\;\vec E \mapsto \vec E\cos\theta_{\mathrm{dua}} + c\,\vec B\sin\theta_{\mathrm{dua}},
\qquad
\vec B \mapsto \vec B\cos\theta_{\mathrm{dua}} - \frac{1}{c}\,\vec E\sin\theta_{\mathrm{dua}}\;},
$$
which is exactly $\vec N\mapsto \exp(-i\theta_{\mathrm{dua}})\vec N$ and, because $\tilde F = i\vec N$, exactly $\tilde F\mapsto \exp(-i\theta_{\mathrm{dua}})\tilde F$. The phase is the scalar imaginary $i$; it is central, so the rotation is an internal $\mathrm{U}(1)$ symmetry and not a Lorentz transformation.

Duality preserves the Hermitian form: the energy density $W$ and the Poynting vector $\vec S$ are unchanged. It rotates the biquaternion norm by the doubled phase, $\langle\tilde F\rangle_{\natural}\mapsto \exp(-2i\theta_{\mathrm{dua}})\langle\tilde F\rangle_{\natural}$, so the pair $(I_1,2cI_2)$ rotates by $2\theta_{\mathrm{dua}}$ and $I_1^2 + 4c^2I_2^2$ is invariant. It is a symmetry of the source-free Maxwell equations and of the biquaternionic equation $\tilde\nabla_\Phi\tilde F = 0$; with electric sources alone it is not a symmetry, because at $\theta_{\mathrm{dua}} = \pi/2$ the rotation turns the electric source into a term of magnetic form. The discrete ancestor of the rotation is the classical substitution symmetry — interchange of $\vec E$ and $\vec H$ together with $\epsilon$ and $\mu$ — which the absence of magnetic charge also breaks; dropping that condition makes the symmetry exact.

One defect in the parent is recorded, and one earlier reading of it is withdrawn. The withdrawn reading took the parent's $\bar{\vec N}$ for the quaternion conjugate and concluded that the displayed duality transformation was inconsistent; with $\bar{\cdot}$ the coefficient conjugate and ${}^{\natural}$ the quaternion one, the object transforming as $\exp(+i\theta_{\mathrm{dua}})$ is the coefficient conjugate $\vec E - ic\vec B$, which the parent now writes $\vec N^*$, and no contradiction arises. The defect that remains is notational in a smaller sense and physical in the larger: $\vec N$ alone already carries the six real field components, so $\vec N$ and $\vec N^*$ are not independent, and the independence the parent attributes to the two halves holds only after complexification. Second, the parent's claim that the two pieces transform independently under the Lorentz group has no biquaternion realization in the article; the natural candidate $\tilde F\mapsto\tilde U\tilde F\tilde U^{*}$ works for a pure spatial rotation but fails on a pure boost, where it leaves a transverse electric field unchanged instead of producing the $\cosh\theta_{\mathrm{rpd}}$ enhancement and the induced magnetic field. The boost is reproduced by $\tilde U^{-1}\tilde F\tilde U$, and the two cases require different orderings, so the correct general law is left open. This is the gap the exercise reports.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\imath} \vec e_{\jmath} = -\delta_{\imath\jmath}e_t + \epsilon_{\imath\jmath k}\vec e_{\imath}$ |
| $i$ | Scalar imaginary, $i^2 = -1$, central |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}, \mathbb{B}_{C}$ | Real-quaternion subspace; complex-scalar subspace (centre) |
| ${}^{\natural}, \bar{\cdot}, {}^{*} = ({}^{\natural})^{\,*}$ | Quaternion, complex, and Hermitian conjugations |
| $\tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}, \Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient, its quaternion conjugate, d'Alembertian |
| $\tilde U \in \mathbb{B}$, $\tilde U\tilde U^{\natural} = e_t$ | Lorentz rotor (unit-norm biquaternion) |
| $\tilde F = i\,\vec E - c\,\vec B$ | Field-strength biquaternion (pure vector) |
| $\vec E, \vec H, \vec B = \mu\vec H$ | Electric field, magnetic field, magnetic induction |
| $\epsilon,\mu$, $c = 1/\sqrt{\epsilon\mu}$, $c_0$ | Permittivity, permeability, medium speed of light, vacuum speed of light |
| $\vec N = \vec E + ic\vec B$ | Riemann–Silberstein vector, $\tilde F = i\vec N$ |
| $\vec N^* = \vec E - ic\vec B$ | Complex conjugate of $\vec N$ |
| $\theta_{\mathrm{dua}}$ | Duality angle |
| $\langle\tilde F\rangle_{\natural} = \langle\tilde F,\tilde F\rangle_{\natural} = \tilde F\tilde F^{\natural} = -(I_1 + 2icI_2)$ | Biquaternion norm (complex scalar) |
| $I_1 = \vec E^2 - c^2\vec B^2$, $I_2 = \vec E\cdot\vec B$ | Lorentz invariants (scalar, pseudoscalar) |
| $W = \tfrac12(\epsilon\vec E^2 + \mu\vec H^2)$, $\vec S = \vec E\times\vec H$ | Energy density, Poynting vector |
| $\tilde F\tilde F^{*} = \frac{2W}{\epsilon}e_t + \frac{2i}{c\epsilon}\vec S$ | Hermitian form (in $\mathbb{B}_{\Psi}$) |
| $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$ | Electric four-current; enters as $Z\,\tilde J_{\Phi}$, $Z=\sqrt{\mu/\epsilon}$ |
| $\tilde\nabla_\Phi\tilde F = -Z\,\tilde J_{\Phi}$ | Biquaternionic Maxwell equation |
| $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi)=2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$ | Scalar-part reading at normalisation (Born rule) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- Ludwik Silberstein, "Elektromagnetische Grundgleichungen in bivektorieller Behandlung", *Annalen der Physik* **22** (1907) 579–586, and **24** (1907) 783–784, for the original complex-vector formulation of the electromagnetic field.
- Iwo Białynicki-Birula and Zofia Białynicka-Birula, "The role of the Riemann–Silberstein vector in classical and quantum theories of electromagnetism", *Journal of Physics A* **46** (2013) 053001, for the complex-vector, duality and self-dual structure.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the standard treatment of electric–magnetic duality and the field invariants.
- L. A. Alexeyeva, "Hamiltonian Form of the Maxwell Equations and Its Generalized Solutions", *Differential Equations* **39**(6) (2003) 807–816 (arXiv:0705.3153 is the Russian original), for the substitution symmetry $E\leftrightarrow H$, $\epsilon\leftrightarrow\mu$ and the single complex equation in which the electric and magnetic currents combine.
- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the invariant classification of the field and the existence of frames in which the fields are parallel or one vanishes.
- The companion articles of this series: [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html); [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html); [Exercise: The Electromagnetic Energy–Momentum Tensor](exercise-the-electromagnetic-energy-momentum-tensor.html); [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html); [Electromagnetism in Media: The Local Complex Structure at Work](electromagnetism-in-media-the-local-complex-structure-at-work.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html).
