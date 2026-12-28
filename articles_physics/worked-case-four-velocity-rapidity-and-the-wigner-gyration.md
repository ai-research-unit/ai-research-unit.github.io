# __Worked Case: The Four-Velocity, Rapidity and the Wigner Gyration__

## Introduction

This is the fifth worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the four-velocity and its Hermitian reading:

$$
\tilde V_\Phi=i\gamma\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\in\mathbb{B}_\Phi,
\qquad
i\tilde V_\Phi=-\gamma\,e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\in\mathbb{B}_\Psi,
\qquad
-i\tilde V_\Phi=\gamma\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}=\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}.
$$

The material side is the normalised four-velocity: its norm is $-1$, collinear rapidities add, and a pair of boosts composes to a boost times a rotation whose material action is the gyration of the velocity ball. The informational side is the Hermitian reading and the action of the same group on a state: a boost moves a state off the normalised slice and is not a channel, while the gyration rotor is real and its congruence is a unitary channel on the Bloch ball, acting by the same matrix as on the velocity ball.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The reading of $\tilde V_\Phi$ is $+i\tilde V_\Phi=-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$, which has a negative temporal slot; its negative is the positive representative $\mathcal B_\Psi=-i\tilde V_\Phi=\gamma e_t-i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$, the inverse square of the boost rotor. The boost rotor, the gyration and the velocity addition are those of *Exercise: Boosting a Four-Velocity and Rapidity Composition*, *The Wigner Angle of Two Boosts: Closed Form, Axis and Composition* and *The Informational Reading of the Wigner Angle*; the state and the slice are those of *States, Observables and the Born Weight*.

## The Pair and Its Form

**The material four-velocity.** For a particle of speed $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$,

$$
\tilde V_\Phi=i\gamma\,e_t+\gamma\vec v
=i\gamma\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
\qquad
\gamma=\cosh\theta_{\mathrm{rap}}=\frac{1}{\sqrt{1-\lvert\vec v\rvert^{2}}},
\qquad
\sinh\theta_{\mathrm{rap}}=\gamma\lvert\vec v\rvert .
$$

It lies in $\mathbb{B}_\Phi$; its quaternionic norm is

$$
\langle\tilde V_\Phi\rangle_\natural
=-\gamma^{2}+\lvert\gamma\vec v\rvert^{2}
=-\gamma^{2}\bigl(1-\lvert\vec v\rvert^{2}\bigr)
=-1 .
$$

The four-momentum is $\tilde P_\Phi=m\tilde V_\Phi$, and the four-velocity is the boost of the rest four-velocity $\tilde V_{\Phi,0}=i e_t$ by the rotor of rapidity $\theta_{\mathrm{rap}}$.

**The boost rotor.** The pure boost of rapidity $\theta_{\mathrm{rap}}$ along the unit direction $\vec u_{\mathrm b}$ is the Hermitian unit element

$$
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b},
\qquad
\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b},
\qquad
\langle\tilde U_{\Psi,\mathrm b}\rangle_\natural=1,
$$

with $\tilde U_{\Psi,\mathrm b}^{-1}=\tilde U_{\Psi,\mathrm b}^{\natural}=\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t-i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$. Its square is

$$
\tilde U_{\Psi,\mathrm b}^{2}=\cosh\theta_{\mathrm{rap}}\,e_t+i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}.
$$

The inverse square is the positive representative of the four-velocity reading:

$$
\tilde U_{\Psi,\mathrm b}^{-2}
=\cosh\theta_{\mathrm{rap}}\,e_t-i\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm b}
=\gamma e_t-i\gamma\vec v
=-i\tilde V_\Phi=\mathcal B_\Psi .
$$

The reading $i\tilde V_\Phi=-i\tilde U_{\Psi,\mathrm b}^{-2}=-\mathcal B_\Psi$ is the negative representative; the corpus's positive representative is $\mathcal B_\Psi$.

**The matrix image and the spectrum.** With $\mathsf M_2(e_t)=I_2$ and $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,

$$
\mathsf M_2\bigl(i\tilde V_\Phi\bigr)=-\gamma I_2+\sinh\theta_{\mathrm{rap}}\,(\vec u_{\mathrm{rap}}\cdot\boldsymbol\sigma),
\qquad
\mathsf M_2\bigl(\mathcal B_\Psi\bigr)=\gamma I_2-\sinh\theta_{\mathrm{rap}}\,(\vec u_{\mathrm{rap}}\cdot\boldsymbol\sigma).
$$

The eigenvalues of the reading are

$$
\eta_\pm=-\gamma\pm\sinh\theta_{\mathrm{rap}}=-e^{\mp\theta_{\mathrm{rap}}},
\qquad
\eta_+\eta_-=1,
$$

and those of the positive representative are $e^{\pm\theta_{\mathrm{rap}}}$, with determinant one. At rest $\theta_{\mathrm{rap}}=0$, both eigenvalues of the reading are $-1$ and both of the positive representative are $+1$. On the null limit $\lvert\vec v\rvert\to1$ the rapidity diverges and the two eigenvalues separate exponentially; the determinant remains one.

## The Material Side: Rapidity Addition and the Velocity Ball

**Collinear rapidities add.** For two boosts along one axis, the boost rotors multiply and the rapidity adds:

$$
\tilde U_{\Psi,\mathrm b}(\theta_1)\tilde U_{\Psi,\mathrm b}(\theta_2)
=\tilde U_{\Psi,\mathrm b}(\theta_1+\theta_2),
\qquad
v_1\oplus v_2=\frac{v_1+v_2}{1+v_1v_2}.
$$

The rapidity is the coordinate in which the addition is ordinary, and the four-velocity's norm $-1$ is preserved by every step. The velocity ball is the Klein ball; the boosts are its isometries; the collinear composition is exact addition of rapidities.

**Two non-collinear boosts.** The product of two pure boosts is not a pure boost:

$$
\tilde U_{\vec u}\tilde U_{\vec v}=\tilde U_{\vec u\oplus\vec v}\,\tilde U_{\mathrm{gyr}},
\qquad
\tilde U_{\mathrm{gyr}}=\cos\frac{\theta_{\mathrm{wgn}}}{2}e_t+\sin\frac{\theta_{\mathrm{wgn}}}{2}\vec u_{\mathrm r},
$$

with $\tilde U_{\vec u\oplus\vec v}$ the boost rotor of the composed velocity and $\tilde U_{\mathrm{gyr}}$ a real unit quaternion. The compact factor $\tilde U_{\mathrm{gyr}}$ is the Wigner gyration. Its axis is normal to the plane of the two velocities, $\pm\vec u\times\vec v$, and its angle obeys the closed form

$$
\tan\frac{\theta_{\mathrm{wgn}}}{2}
=\frac{\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\sin\theta_{\mathrm{btw}}}
{\cosh\frac{\theta_{\mathrm{rap},1}}{2}\cosh\frac{\theta_{\mathrm{rap},2}}{2}+\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\cos\theta_{\mathrm{btw}}}.
$$

On the real elements the gyration acts by the congruence

$$
\operatorname{gyr}[\vec u,\vec v]\,\vec h=\mathrm{Ve}\bigl(\tilde U_{\mathrm{gyr}}\vec h\tilde U_{\mathrm{gyr}}^{*}\bigr),
$$

and because $\tilde U_{\mathrm{gyr}}$ is real, $\tilde U_{\mathrm{gyr}}^{*}=\tilde U_{\mathrm{gyr}}^{-1}$: the congruence and the adjoint coincide on the compact part.

**The worked pair.** For $\vec u=0.6\vec e_x$ and $\vec v=0.6\vec e_y$, the rapidity has $\tanh\theta_{\mathrm{rap}}=0.6=3/5$, so $\tanh(\theta_{\mathrm{rap}}/2)=1/3$, $\tan(\theta_{\mathrm{wgn}}/2)=1/9$, and

$$
\theta_{\mathrm{wgn}}=2\arctan\frac{1}{9}=12.680383^\circ,
\qquad
\operatorname{gyr}[\vec u,\vec v]=\frac{1}{41}
\begin{pmatrix}40&9&0\\-9&40&0\\0&0&41\end{pmatrix}.
$$

The matrix is the rational rotation of the $9$–$40$–$41$ triangle, with $\cos\theta_{\mathrm{wgn}}=40/41$ and $\sin\theta_{\mathrm{wgn}}=9/41$. The composed velocity is $\vec u\oplus\vec v=(0.6,0.48,0)$, of modulus $0.768375$, and the gyration is the instruction for reassociating a triple:

$$
\vec u\oplus(\vec v\oplus\vec w)=(\vec u\oplus\vec v)\oplus\operatorname{gyr}[\vec u,\vec v]\,\vec w,
$$

verified to machine precision. The closed path of boosts rotates the velocity ball by $\operatorname{gyr}[\vec u,\vec v]$; the curvature of velocity space is this rotation.

## The Informational Side: Boost Is Not a Channel, Gyration Is

**A boost moves the slice.** On a state $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ the congruence by the boost rotor gives

$$
2\,\mathrm{Sc}\bigl(\mathrm{Cg}_{\tilde U_{\Psi,\mathrm b}}\tilde{Ϛ}_\Psi\bigr)
=\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}},
\qquad
s_\parallel=\vec u_{\mathrm b}\cdot\vec s_\Psi .
$$

This equals one only at $\theta_{\mathrm{rap}}=0$. A generic boost takes the image off the normalised slice; its linear form is not trace-preserving and the image is not a state. The failure is not a defect of the boost: a frame change is a congruence by a Hermitian rotor, not a channel, and an experimenter does not perform it. The projective repair (renormalise the image) is a Möbius flow, not affine, and not a channel.

**The gyration preserves the slice.** The gyration rotor is a real unit quaternion: $\tilde U_{\mathrm{gyr}}^{*}=\tilde U_{\mathrm{gyr}}^{\natural}=\tilde U_{\mathrm{gyr}}^{-1}$. Hence the congruence by it is also the adjoint,

$$
\mathrm{Cg}_{\tilde U_{\mathrm{gyr}}}\tilde{Ϛ}_\Psi
=\tilde U_{\mathrm{gyr}}\tilde{Ϛ}_\Psi\tilde U_{\mathrm{gyr}}^{*}
=\tilde U_{\mathrm{gyr}}\tilde{Ϛ}_\Psi\tilde U_{\mathrm{gyr}}^{-1},
$$

and the doubled scalar part is preserved identically:

$$
2\,\mathrm{Sc}\bigl(\mathrm{Cg}_{\tilde U_{\mathrm{gyr}}}\tilde{Ϛ}_\Psi\bigr)
=2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1 .
$$

The induced map on the Bloch ball is affine, invertible, and isometric for the Bures distance; it is a unitary channel with no environment and no entropy production. The same matrix acts on the Bloch ball and on the velocity ball:

$$
\vec s_\Psi\longmapsto\operatorname{gyr}[\vec u,\vec v]\,\vec s_\Psi,
\qquad
\vec h\longmapsto\operatorname{gyr}[\vec u,\vec v]\,\vec h .
$$

The little group of the relativistic qubit is exactly this rotation. For the worked pair, a state with Bloch vector $\vec s_\Psi=(1,0,0)$ is carried to

$$
\operatorname{gyr}[0.6\vec e_x,0.6\vec e_y]\,\vec e_x
=\left(\frac{40}{41},-\frac{9}{41},0\right),
$$

of radius one; the doubled scalar part remains one and the Bures distance to any other state is unchanged. In contrast, a boost of rapidity $0.4$ along $\vec e_x$ sends a central state ($s_\parallel=0$) to $2\,\mathrm{Sc}=\cosh0.4=1.081072372$, off the slice, and a boost of rapidity $-0.3$ sends it to $\cosh0.3=1.045338514$; both leave the normalised state space.

**The product of two boosts.** The Cartan split reads: a frame change composed of two boosts contains exactly one factor that is a channel, the gyration, and one factor, the boost, that is not. The product of a non-channel and a channel is not a channel; the split is the Cartan decomposition, not a sequence of operations performed on the state.

## Why the Two Sectors Share One Matrix

The congruence and the adjoint coincide precisely when $\tilde U^{*}=\tilde U^{-1}$. For the gyration rotor, real of unit norm, this holds; for the boost rotor, Hermitian, $\tilde U^{*}=\tilde U$ and $\tilde U^{-1}=\tilde U^{\natural}\ne\tilde U$, so it fails. The compact part of the Lorentz group is the locus where the two actions of the group are one action; on that locus the rotation of the velocity ball is also the rotation of the Bloch ball. This is the content of *The Two Actions of One Group: Adjoint and Congruence*, and it is the reason the material and informational readings of the gyration share the matrix rather than merely the angle.

The angle itself is relational: it depends on the pair of velocities, not on one velocity or one state, and it is frame-dependent. A single boost is invisible to every metric of the state space; a pair of boosts is visible precisely through the gyration. The material sector measures the angle by the rotation of the velocity ball after a closed path; the informational sector measures it by the rotation of the Bloch ball, which needs two states or one state before and after.

## A Numerical Instance

Take $\vec u=0.6\vec e_x$, $\vec v=0.6\vec e_y$, state $\vec s_\Psi=0.6\vec e_x+0.8\vec e_z$. Then

$$
\operatorname{gyr}[\vec u,\vec v]\vec s_\Psi
=\left(\frac{40}{41}\cdot0.6,\ -\frac{9}{41}\cdot0.6,\ 0.8\right)
\approx(0.585366,-0.131707,0.8),
$$

with squared radius one; the radius is one before and after, the doubled scalar part is one, and the Bures distance to any other state is preserved. For the boost check, rapidity $0.4$ along $\vec e_x$ with $\vec s_\Psi$ parallel gives $2\,\mathrm{Sc}=\cosh0.4+0.6\sinh0.4=1.081072+0.6\cdot0.410752=1.327523$, off the slice; with $\vec s_\Psi$ central ($s_\parallel=0$) the value is $\cosh0.4=1.081072$.

## Checks

1. **Norm.** $\langle\tilde V_\Phi\rangle_\natural=-\gamma^{2}+\gamma^{2}\lvert\vec v\rvert^{2}=-1$; $\langle\tilde V_\Phi\rangle_\natural=-1$ is preserved by every Lorentz rotor.
2. **Rapidities.** For collinear boosts $\theta_{\mathrm{tot}}=\theta_1+\theta_2$ and $v_{\mathrm{tot}}=(v_1+v_2)/(1+v_1v_2)$.
3. **Spectra.** The reading $i\tilde V_\Phi$ has eigenvalues $-e^{\mp\theta_{\mathrm{rap}}}$; the positive representative $\mathcal B_\Psi$ has $e^{\pm\theta_{\mathrm{rap}}}$; both have determinant one. At rest the spectra are $\mp1$ doubly degenerate.
4. **Reading.** The reading of $\tilde V_\Phi$ is $+i\tilde V_\Phi=-\mathcal B_\Psi$; the material counterpart of $\mathcal B_\Psi$ is $-i\mathcal B_\Psi=-\tilde V_\Phi$, and $i\mathcal B_\Psi=\tilde V_\Phi$. The positive representative differs from the reading by a sign; that sign is the orientation of the switch.
5. **Boost and slice.** $2\,\mathrm{Sc}(\mathrm{Cg}_{\tilde U_{\mathrm b}}\tilde{Ϛ}_\Psi)=\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}}$, equal to one only at $\theta_{\mathrm{rap}}=0$.
6. **Gyration is a channel.** For real unit $\tilde U_{\mathrm{gyr}}$, $2\,\mathrm{Sc}(\mathrm{Cg}_{\tilde U_{\mathrm{gyr}}}\tilde{Ϛ}_\Psi)=1$ identically; the map is affine, invertible, and preserves the Bures distance.
7. **Shared matrix.** $\operatorname{gyr}[0.6\vec e_x,0.6\vec e_y]=\frac{1}{41}\begin{pmatrix}40&9&0\\-9&40&0\\0&0&41\end{pmatrix}$ acts on both the velocity ball and the Bloch ball; the angle is $2\arctan(1/9)$.
8. **Numerical.** $\cosh0.4=1.081072372$; the boost moves a central state off the slice to that value. The gyration maps $(0.6,0,0.8)$ to approximately $(0.585366,-0.131707,0.8)$, of radius one.

## What the Case Does Not Say

The four-velocity is not a state and the boost congruence is not a quantum channel. The reading $i\tilde V_\Phi$ is a Hermitian element whose eigenvalues are the Doppler factors $-e^{\mp\theta_{\mathrm{rap}}}$; it is not a density matrix, and its determinant one is not the purity of a state.

The gyration is kinematic. The case does not derive Thomas precession, which requires an orbit and an acceleration; it supplies the finite holonomy that the rate differentiates. The case does not make a frame change into a channel: the boost factor is not a channel, the product is not a channel, and the Cartan split is not a sequence of operations.

The sign of the reading is the corpus's sign. $+i\tilde V_\Phi$ is the reading; its negative $-i\tilde V_\Phi=\mathcal B_\Psi$ is the positive representative used as the inverse square of the boost rotor. No new convention is introduced.

## Summary

The material four-velocity $\tilde V_\Phi=i\gamma e_t+\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ has norm $-1$; collinear rapidities add; two boosts compose to a boost times the gyration, and the velocity ball is rotated by $\operatorname{gyr}[\vec u,\vec v]$, the rational $9$–$40$–$41$ rotation for the pair $(0.6\vec e_x,0.6\vec e_y)$. The reading $i\tilde V_\Phi=-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ has eigenvalues $-e^{\mp\theta_{\mathrm{rap}}}$ and determinant one; the positive representative $\mathcal B_\Psi=-i\tilde V_\Phi=\gamma e_t-i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ is the inverse square of the boost rotor. On a state the boost congruence gives $2\,\mathrm{Sc}=\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}}$, equal to one only at zero rapidity, so a boost is not a channel. The gyration rotor is real, its congruence is its adjoint, it preserves the slice and the Bures distance, and it acts on the Bloch ball by the same matrix as on the velocity ball. The material sector carries the norm, the rapidity and the holonomy; the informational sector carries the slice, the channel and the Bures isometry; the gyration is the one shared element.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde V_\Phi=i\gamma e_t+\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ | material four-velocity, norm $-1$ |
| $i\tilde V_\Phi=-\gamma e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ | reading, Hermitian, eigenvalues $-e^{\mp\theta_{\mathrm{rap}}}$ |
| $\mathcal B_\Psi=-i\tilde V_\Phi=\gamma e_t-i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}}$ | positive representative, $\tilde U_{\Psi,\mathrm b}^{-2}$ |
| $\tilde U_{\Psi,\mathrm b}$ | Hermitian boost rotor, $\cosh\frac{\theta}{2}e_t+i\sinh\frac{\theta}{2}\vec u_{\mathrm b}$ |
| $\tilde U_{\mathrm{gyr}}$ | real unit gyration rotor, $\cos\frac{\theta_{\mathrm{wgn}}}{2}e_t+\sin\frac{\theta_{\mathrm{wgn}}}{2}\vec u_{\mathrm r}$ |
| $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | state, $\lvert\vec s_\Psi\rvert\le1$ |
| $2\,\mathrm{Sc}(\mathrm{Cg}_{\tilde U_{\mathrm b}}\tilde{Ϛ}_\Psi)=\cosh\theta_{\mathrm{rap}}+s_\parallel\sinh\theta_{\mathrm{rap}}$ | boost test of the slice |
| $\operatorname{gyr}[\vec u,\vec v]$ | gyration matrix of the pair |
| $\theta_{\mathrm{wgn}}$ | Wigner angle, $2\arctan(1/9)$ for the worked pair |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the reading and the positive representative; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the four-velocity and its reading in the two lists; [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html) gives the state and the asymmetry of a boost on the slice.

In *Biquaternion Universe Relativity*. *The Wigner Angle of Two Boosts: Closed Form, Axis and Composition* computes the angle, the axis, the gyration and the gyrogroup laws; *Exercise: Boosting a Four-Velocity and Rapidity Composition* carries the rapidity addition and the boost of a general four-velocity; *The Two Actions of One Group: Adjoint and Congruence* proves the coincidence that makes the gyration a channel; *The Informational Reading of the Wigner Angle* reads the gyration as a unitary channel and the boost as a non-channel; *Velocity Space as Hyperbolic Geometry in Biquaternionic Form* treats the velocity ball and the curvature of the boost connection.
