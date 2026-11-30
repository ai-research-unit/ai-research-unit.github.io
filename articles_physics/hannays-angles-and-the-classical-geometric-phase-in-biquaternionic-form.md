# __Hannay's Angles and the Classical Geometric Phase in Biquaternionic Form__

----> <a href="../articles_physics_simplified/hannays-angles-and-the-classical-geometric-phase-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A classical system whose parameters are cycled slowly acquires, besides the phase it would have from its own dynamics, an extra angle that depends only on the cycle. This is **Hannay's angle**, found by Hannay in 1985 as the classical counterpart of Berry's adiabatic phase. The setting is a Hamiltonian written in action-angle variables, $H(\theta,I;R)$, in which $R$ is a set of parameters that vary slowly and return to their starting values. The action $I$ is an adiabatic invariant; the angle $\theta$ advances with the instantaneous frequency and, after a closed cycle of $R$, carries an additional shift that is a functional of the cycle alone. Hannay's angle is the **classical geometric phase**.

This article develops the subject in the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$. The algebra enters through the simplest nontrivial adiabatic classical system, the classical spin on its coadjoint orbit. Its state is a real pure quaternion $\tilde S_{\Psi}$ with $\langle\tilde S_{\Psi}\rangle_{\natural}=\vec S^2$, its dynamics is the rotor flow of the companion articles, and the adiabatic transport of the spin direction defines a rotor whose **holonomy** is the Hannay angle. The rotor description makes the geometry of the effect explicit:

1. The spin direction is the image of a fixed axis under a rotor, $\vec u_x=\tilde u\vec e_z\tilde u^{*}$.
2. Adiabatic following chooses a rotor field over the sphere of directions; the Hannay angle is minus the accumulated twist of that rotor about the direction, equivalently the holonomy of the transport.
3. For a cycle of direction that subtends a solid angle $\theta_{\mathrm{sol}}$, the twist accumulates to $-\theta_{\mathrm{sol}}$ and the Hannay angle is $\theta_{\mathrm{sol}}$; the spinor holonomy is half of it, by the double cover.

The article is classical. The relation to the quantum Berry phase is used as the standard statement $-\partial\gamma/\partial I$ relating the two phases, and the Berry phase itself is not developed; the companion article on the Berry phase owns the quantum side. No state space, no measurement, and no commutator appear.

The conventions are those of the read list. The algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, $\vec e_{\imath} \vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\varepsilon_{\imath\jmath k}\vec e_{\imath}$; $i$ is central, $i^2=-1$; $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ are the anti-Hermitian and Hermitian sectors; $\mathbb{B}_{H}$ is the real-quaternion subspace. The rotor is $\tilde u\in\mathbb{B}_{H}$ with $\langle\tilde u\rangle_{\natural}=e_t$, acting by $\tilde{Q}\mapsto\tilde u\tilde{Q}\tilde u^{*}$; the body-frame angular velocity is $\vec\omega_b=+2\tilde u^{\natural}d\tilde u/dr'_t$, the logarithmic derivative that makes the body axes turn by $d\vec e_{\imath}/dr'_t=\vec\omega\times\vec e_{\imath}$ in the corpus rotation convention. The coadjoint orbit of the spin is the level set $\langle\tilde S_{\Psi}\rangle_{\natural}=S^2$ of the biquaternion norm, with the Poisson bracket $\{S_{\imath},S_{\jmath}\}=\varepsilon_{\imath\jmath k}S_{\imath}$.

The companion articles are:
- Companion article *Rigid-Body Dynamics and the Biquaternion Rotor*, for the rotor, the angular velocity, and the Euler-angle parametrisation.
- Companion article *Similitudes Between Biquaternion Rotors and Hamiltonian Flow*, for the rotor flow and the coadjoint orbit.
- Companion article *The Berry Phase and Geometric Phases in Biquaternionic Form*, for the quantum counterpart and the connection on the state space.
- Companion article *The Symplectic Form and the Biquaternion Norm Cone*, for the orbit as a level set of the biquaternion norm and the Souriau form.

## The Adiabatic Theorem and Action-Angle Variables

Let a system have action-angle variables $(\theta,I)=(\theta_1,\dots,\theta_n;I_1,\dots,I_n)$, with $\theta$ periodic and $I$ the canonical conjugate, and let its Hamiltonian depend on a set of parameters $R$,

$$
H=H_0(\theta,I;R).
$$

The **frequency** of the $k$-th angle is

$$
\omega_{\imath}(I,R)=\frac{\partial H_0}{\partial I_{\imath}},
$$

and Hamilton's equations are

$$
c\,dI_{\imath}/dr'_t=-\frac{\partial H_0}{\partial\theta_{\imath}},\qquad \,d\theta_{\imath}/dr'_t=\frac{1}{c}\,\omega_{\imath}(I,R).
$$

Now let the parameters vary slowly and periodically: $R=R(\epsilon r'_t)$ with $\epsilon\ll1$ and $R(T)=R(0)$ after a period $T$. For a time-independent $H_0$, $I$ is exactly conserved; for slowly varying parameters, the **adiabatic theorem for classical systems** states that $I$ is conserved to all orders in $\epsilon$, and the angle evolves as

$$
\theta_{\imath}(r'_t)=\theta_{\imath}(0)+\int_0^{r'_{t}}\frac{\omega_{\imath}\!\left(I,R(\epsilon\tau)\right)}{c}\,d\tau+\delta\theta_{\imath} .
$$

The first two terms are dynamical: they are the phase accumulated at the instantaneous frequency. The third term is the **Hannay angle**. It is independent of the speed of the cycle to leading order, depends only on the geometric cycle of $R$, and is the classical geometric phase. Its general expression, derived by Hannay and confirmed in the examples, is

$$
\boxed{\;\delta\theta_{\imath}=-\frac{\partial}{\partial I_{\imath}}\oint\sum_{\imath}\mathcal A_{\imath}(R)\,dR_{\imath}\;}
$$

where $\mathcal A_{\imath}$ is the **Berry connection** of the quantum system obtained by quantising the same classical problem, and $\gamma=\oint\sum_{\imath}\mathcal A_{\imath} dR_{\imath}$ is the Berry phase. Hannay's angle is thus the derivative of the Berry phase with respect to the action. This is the precise sense in which the classical geometric phase is the classical counterpart of the quantum one: the classical angle is the action-derivative of the quantum phase.

The wording is worth making precise. The configuration space is that of the parameters $R$; the Berry connection is a one-form on it, and its integral around the cycle is the phase. The derivative with respect to the action produces the classical angle. For a system with several angles, the derivative is with respect to the corresponding action, and the Hannay angle of each angle is the corresponding component of the gradient.

## The Derivation in Outline

The derivation of Hannay's formula is standard, and the following sketch records its structure; the original papers supply the details.

Write the slow parameter motion explicitly, $R=R(\epsilon r'_t)$, and expand the angle and action in powers of $\epsilon$:

$$
\theta=\theta^{(0)}+\epsilon\,\theta^{(1)}+\cdots,\qquad
I=I^{(0)}+\epsilon\,I^{(1)}+\cdots .
$$

At order $\epsilon^0$, $\left(d\theta/dr'_t\right)^{(0)}=\frac{1}{c}\omega(I^{(0)},R)$ and $I^{(0)}$ is constant: the adiabatic invariant. The correction $I^{(1)}$ is determined by integrating $-\partial H_0/\partial\theta$ along the fast motion, averaged over the fast angle. Substituting $R(\epsilon r'_t)$ and expanding $\omega(I,R)$ about $I^{(0)}$, so that $\omega=\omega(I^{(0)},R)+\epsilon\,(\partial\omega/\partial I)\,I^{(1)}+\cdots$, the first-order angle obeys

$$
\frac{d\theta^{(1)}}{dr'_t}=\frac{1}{c}\frac{\partial\omega}{\partial I}\,I^{(1)}+\cdots,
$$

with the sum over the components of $I$, and its average over the cycle produces the Hannay angle. The result is the one stated: the integral around the cycle of the connection, differentiated with respect to the action. Two features of the derivation are worth emphasising. First, the angle is a geometric object because the leading contribution is a closed line integral in parameter space; a change of the speed of the cycle changes the dynamical part $\int\omega\,dr'_t$ but not the closed integral. Second, the same connection appears in the quantum problem, which is why the classical angle is the action-derivative of the quantum phase; the derivation can be carried out either from the classical adiabatic perturbation theory or from the stationary-phase evaluation of the quantum propagator, and the two agree.

For the special case in which the parameter space is a sphere of directions and the Hamiltonian is linear in the spin, the derivation can be made completely explicit, and the next sections do so in the rotor language.

## The Biquaternion Setting: Orbit and Rotor

### The Coadjoint Orbit

The classical spin vector is a point of the coadjoint orbit of the rotation group. In the algebra it is a real pure quaternion

$$
\tilde S_{\Psi}\in\mathbb{B}_{H}\cap\mathbb{B}_{\Phi},\qquad \langle\tilde S_{\Psi}\rangle_{\natural}=\vec S^2=S^2 ,
$$

and the orbit is the level set $\langle\tilde S_{\Psi}\rangle_{\natural}=S^2$, a sphere of radius $S$. The symplectic form is the Souriau form of the companion article, and the Poisson bracket is $\{S_{\imath},S_{\jmath}\}=\varepsilon_{\imath\jmath k}S_{\imath}$. A Hamiltonian linear in the spin,

$$
H=\vec\omega\cdot\vec S=\tfrac12\,\mathrm{Sc}\!\left(\vec\omega^{\natural}\,\tilde S_{\Psi}+\tilde S_{\Psi}^{\natural}\,\vec\omega\right),
$$

generates the flow

$$
d\tilde S_{\Psi}/dr'_t=\frac{1}{c}\,\vec\omega\times\vec S ,
$$

the rigid rotation of the spin about the axis $\vec\omega$ at frequency $|\vec\omega|$. This is the rotor flow: for $H=2\vec G\cdot\vec S$ with $\vec G$ the generator, the flow is $\tilde S_{\Psi}\mapsto \exp(\tfrac{r'_t}{c}\vec G)\tilde S_{\Psi} \exp(-\tfrac{r'_t}{c}\vec G)$, and the angular velocity of the spin is $2\vec G$, an angular frequency because $\vec G$ is one.

### The Slow Parameter and the Rotor

Let the field direction vary slowly: $\vec\omega(r'_t)=\omega_0\vec u_x(\epsilon r'_t)$ with $|\vec\omega|=\omega_0$ constant and $\epsilon\ll1$. The spin follows the direction adiabatically, and the direction defines a rotor field

$$
\vec u_x=\tilde u\,\vec e_z\,\tilde u^{*},\qquad \tilde u\in\mathbb{B}_{H},\quad \langle\tilde u\rangle_{\natural}=e_t ,
$$

defined up to the rotations about $\vec e_z$ (the one-parameter subgroup generated by $\vec e_z$). This freedom is exactly the freedom of a frame about the direction, and the Hannay angle is the statement of how it is fixed by the adiabatic transport.

The **adiabatic (geodesic) rotor** is the rotor that carries $\vec e_z$ to $\vec u_x$ by the shortest rotation, the one of least angle; the remaining freedom of rotating about $\vec u_x$ is fixed by that requirement, and the residual turn about the direction relative to parallel transport is what the Hannay angle measures. For a direction of polar angle $\theta_0$ and azimuth $\theta_{\mathrm{azm}}$,

$$
\tilde u_g=\cos\frac{\theta_0}{2}+\sin\frac{\theta_0}{2}\,\vec u_y,
\qquad
\vec u_y=\frac{\vec e_z\times\vec u_x}{\sin\theta_0}=-\sin\theta_{\mathrm{azm}}\,\vec e_x+\cos\theta_{\mathrm{azm}}\,\vec e_y ,
$$

which satisfies $\tilde u_g\vec e_z\tilde u^{*}_g=\vec u_x$ directly.

## The Rotor Holonomy and the Solid Angle

### The Twist of the Geodesic Frame

The body-frame angular velocity of the geodesic rotor is $\vec\omega_b=+2\tilde u^{\natural}_gd\tilde u_{g}/dr'_t$. Along a cycle of constant polar angle $\theta_0$ with azimuth $\theta_{\mathrm{azm}}(r'_t)$ increasing, a direct computation gives

$$
\vec\omega_b=-d\theta_{\mathrm{azm}}/dr'_t\left(\sin\theta_0\cos\theta_{\mathrm{azm}}\,\vec e_x+\sin\theta_0\sin\theta_{\mathrm{azm}}\,\vec e_y+(1-\cos\theta_0)\,\vec e_z\right),
$$

in the body frame; the only component that matters for the phase is the one about the direction $\vec u_x$, which is the coefficient of the body axis $\vec e_z$ that the rotor carries to $\vec u_x$. That component is

$$
\omega_b^{\parallel}=-(1-\cos\theta_0)\,d\theta_{\mathrm{azm}}/dr'_t .
$$

It is the rate at which the geodesic frame turns about the direction relative to the frame that is carried parallel; integrating around the cycle,

$$
\boxed{\;\delta\theta_{\mathrm{Hannay}}=-\oint\omega_b^{\parallel}\,dr'_t
=\oint(1-\cos\theta_0)\,d\theta_{\mathrm{azm}}
=2\pi(1-\cos\theta_0)=\theta_{\mathrm{sol}}\;},
$$

the **solid angle** subtended by the cycle of directions. This is Hannay's angle for the classical spin vector: it equals the solid angle of the loop on the sphere of directions.

### Parallel Transport and the Holonomy

The interpretation is the holonomy of a connection. The transport of a frame along a curve on the sphere is **parallel** when the frame does not rotate about the direction of the curve's motion beyond the motion itself; the geodesic rotor above is the frame of minimal rotation, and the frame carried by parallel transport is rotated relative to it by the accumulated twist, so that the geodesic frame turns about the direction at the rate $\omega_b^\parallel$ relative to the transported frame. The accumulated angle is the **holonomy** of the rotor bundle over the sphere, and it is the integral of the connection one-form

$$
\mathcal A=(1-\cos\theta)\,d\theta_{\mathrm{azm}}
$$

around the loop. The curvature of this connection is $d\mathcal A=\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$, the area form of the unit sphere, so the holonomy equals the enclosed area, the solid angle — by Stokes' theorem. This is the classical geometric phase written as a holonomy, and it is independent of the speed of the cycle and of the details of the path, depending only on the enclosed area.

### The Body-Frame Reading of the Connection

The connection one-form is visible in the rotor itself. The clock here is the material length $r'_t=c\,t$, so $\vec\omega_b$ is a **twist per unit material length**, an inverse length, while the precession rate $\vec\omega$ that multiplies an action is an angular frequency; the two differ by $c$, and the Hannay integral $\oint\vec\omega_b^{\parallel}\,dr'_t$ is dimensionless for that reason. For a rotor field $\tilde u(r'_t)$ with body-frame twist $\vec\omega_b=+2\tilde u^{\natural}d\tilde u/dr'_t$, the algebra-valued one-form

$$
\tilde u^{\natural}\,d\tilde u=+\tfrac12\,\vec\omega_b\,dr'_t
$$

is the pullback of the connection, and the Hannay angle is the integral of its component along the generator that stabilises the direction. Writing $\vec\omega_b=\omega_b^{\parallel}\vec u_x+\vec\omega_b^{\perp}$ with $\vec\omega_b^{\perp}$ the part orthogonal to $\vec u_x$, the angle is $-\int\omega_b^{\parallel}dr'_t$; the orthogonal part is the precession that changes the direction and carries no phase. This is exactly the rigid-body statement of the preceding article: the twist of a transported frame about its own axis is the component of the body angular velocity along that axis, and the Hannay angle is minus the accumulated twist, because the transported frame is the one that is carried and the geodesic frame is the one that is referred to the direction. The parallel-transport prescription — set the twist to zero and measure the holonomy — is the same prescription that makes the transport of a rigid body or a swinging plane geometrically meaningful.

### The Sign and the Orientation

The sign of the Hannay angle is fixed by two independent conventions, and both must be stated. The first is the orientation of the loop: reversing the sense of the cycle reverses the sign of the enclosed area and of the angle. The second is the reference for the "dynamical" advance: the angle variable's natural advance over a closed cycle of parameters includes a full turn $2\pi$, so an angle that is computed as a remainder can differ from the solid angle by $2\pi$. This is why the uniformly precessing spin gives the remainder $-2\pi\cos\theta_0$ in the rotating frame and the solid angle $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ once the frame's own $2\pi$ is restored. The physically meaningful statement is that the angle is the holonomy, defined modulo $2\pi$, and that its representative modulo $2\pi$ is the solid angle modulo $2\pi$.

### Any Loop: Stokes and the Constant Curvature

The connection $\mathcal A=(1-\cos\theta)d\theta_{\mathrm{azm}}$ has curvature

$$
\boxed{\;\mathcal F=d\mathcal A=\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}\;},
$$

the area form of the unit sphere. By Stokes' theorem the holonomy of any loop is the integral of $\mathcal F$ over the enclosed region,

$$
\delta\theta_{\mathrm{Hannay}}=\int\!\!\int_{\text{enclosed}}\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}
=\Omega_{\text{enclosed}} ,
$$

so the Hannay angle is the enclosed solid angle for **every** loop, not only for a small circle. The reason the shape does not matter is that the curvature is constant: a connection whose curvature is a constant multiple of the area form has a holonomy that depends only on the enclosed area. The flux of $\mathcal F$ over the whole sphere is $4\pi$, so the connection is the vector potential of a unit-strength point degeneracy at the centre of the sphere; the spinor holonomy is half of it, a degeneracy of half-unit strength, which is the double cover again. This is the classical face of the same degeneracy picture that the companion article *The Berry Phase and Geometric Phases in Biquaternionic Form* develops on the state space.

The constancy of the curvature also shows why the angle is robust: no matter how the parameter field is realised — a spin in a precessing field, a polarised wave transported around a loop of directions, a rigid body carried around a path of orientations — the accumulated angle is the enclosed solid angle, because the geometry of the sphere of directions is fixed. What the particular system supplies is the identification of the loop, not the value of its holonomy.

### The Foucault Pendulum

The best-known mechanical instance is the Foucault pendulum. Let $\theta_{\mathrm{lat}}$ be the latitude and $\theta_{\mathrm{foc}}=\frac{\pi}{2}-\theta_{\mathrm{lat}}$ the colatitude; the local vertical $\vec u$ makes the angle $\theta_{\mathrm{foc}}$ with the Earth's axis, so once per sidereal day it traces the circle of polar angle $\theta_{\mathrm{foc}}$ on the sphere of directions, and that circle is the loop of the transport. The swing direction is horizontal and is fixed in inertial space to the accuracy of the adiabatic approximation, and its transport is parallel in the sense that matters for the angle: a parallel-transported tangent vector has no component of its spatial angular velocity along the local vertical. The two prescriptions agree in the turn about $\vec u$, which is what the angle measures, and differ only in the transverse component, of the order of the slowness. The ground frame, by contrast, turns about $\vec u$ at the rate

$$
\Omega_{\mathrm E}\cos\theta_{\mathrm{foc}}=\Omega_{\mathrm E}\sin\theta_{\mathrm{lat}} ,
$$

so the swing plane turns relative to the ground at that rate, and the precession is $2\pi\sin\theta_{\mathrm{lat}}$ per sidereal day: it vanishes at the equator and is a full turn at the pole.

The same number is the holonomy of the loop. The parallel transport of a tangent vector around a circle of polar angle $\theta_{\mathrm{foc}}$ on the unit sphere turns it by the enclosed solid angle

$$
\Omega_{\mathrm{F}}=2\pi(1-\cos\theta_{\mathrm{foc}})=2\pi(1-\sin\theta_{\mathrm{lat}})
\pmod{2\pi},
$$

and the signed turn read in the co-rotating frame is $-2\pi\cos\theta_{\mathrm{foc}}=-2\pi\sin\theta_{\mathrm{lat}}$. The two differ by a full turn and describe the same rotation of the swing plane: at $\theta_{\mathrm{lat}}=45^\circ$ they are $106^\circ$ and $-254^\circ$, which differ by exactly $360^\circ$. The pendulum therefore supplies the standard textbook value $2\pi\sin\theta_{\mathrm{lat}}$ of the precession and the solid-angle form $\Omega_{\mathrm{F}}$ of the holonomy at once, the two being equal as rotations; the sign and the mod-$2\pi$ freedom are the ones already fixed in "The Sign and the Orientation" above.

## The Spin Example and the Double Cover

### Uniform Precession

The same solid-angle result can be obtained from the exact solution for a uniformly precessing field, which makes the adiabatic limit transparent. Take

$$
\vec u_x(r'_t)=\left(\sin\theta_0\cos\epsilon r'_t,\ \sin\theta_0\sin\epsilon r'_t,\ \cos\theta_0\right),
\qquad
\vec\omega=\omega_0\vec u_x(r'_t).
$$

In the frame rotating about $\vec e_z$ at the material twist $\epsilon$, that is at the angular frequency $c\,\epsilon$, the field is static and the effective angular velocity is

$$
\vec\omega_{\mathrm{eff}}=\omega_0\vec u_x(0)-\epsilon\,\vec e_z ,
\qquad
|\vec\omega_{\mathrm{eff}}|=\sqrt{\omega_0^2-2\omega_0\epsilon\cos\theta_0+\epsilon^2}
=\omega_0-\epsilon\cos\theta_0+O(\epsilon^2).
$$

Over one period $T=2\pi/\epsilon$ the spin precesses about the effective direction by the angle

$$
\Theta=|\vec\omega_{\mathrm{eff}}|\,T=\frac{2\pi\omega_0}{\epsilon}-2\pi\cos\theta_0+O(\epsilon).
$$

The first term is the dynamical precession; the second is the geometric remainder. Adding the $2\pi$ by which the frame itself returns (the angle variable's natural advance over the closed parameter cycle) gives the Hannay angle

$$
\delta\theta_{\mathrm{Hannay}}=-2\pi\cos\theta_0+2\pi=2\pi(1-\cos\theta_0)=\theta_{\mathrm{sol}} ,
$$

in agreement with the twist computation. The two computations use different methods — the exact rotating-frame solution and the holonomy of the rotor — and give the same answer.

### The Double Cover

The factor of $2$ between the vector angle and the spinor phase is the double cover of $SU(2)$. The spin-$\tfrac12$ state is a spinor in the algebra, and its adiabatic phase around the same cycle is half the classical angle,

$$
\boxed{\;\gamma_{\text{spinor}}=-\frac{\theta_{\mathrm{sol}}}{2}\;},
$$

with the sign fixed by the orientation convention; the classical vector angle is $\theta_{\mathrm{sol}}$. The two are related by the standard correspondence: the spin-$S$ coherent state has Berry phase $-S\theta_{\mathrm{sol}}$, and Hannay's angle is the derivative with respect to the action,

$$
\delta\theta_{\mathrm{Hannay}}=-\frac{\partial}{\partial S}\left(-S\theta_{\mathrm{sol}}\right)=\theta_{\mathrm{sol}} .
$$

For $S=\tfrac12$ the Berry phase is $-\theta_{\mathrm{sol}}/2$, matching the companion article on the Berry phase, and the classical Hannay angle is the derivative that removes the $\tfrac12$: the classical spin knows the full solid angle, and the spinor knows half of it. This is the same factor of $2$ that appears in the rotor article as the sign $\tilde u\to-\tilde u$ at a $2\pi$ rotation.

## Adiabatic Invariants and the Biquaternion Norm

The adiabatic invariant of the spin is the biquaternion norm. The magnitude $S$ is

$$
S=\sqrt{\langle\tilde S_{\Psi}\rangle_{\natural}}=\sqrt{\vec S^2},
$$

and it is conserved not only in the adiabatic limit but exactly, because it is the Casimir of the bracket $\{S_{\imath},S_{\jmath}\}=\varepsilon_{\imath\jmath k}S_{\imath}$ and is therefore a constant of motion for every Hamiltonian on the orbit. For a general action-angle system the adiabatic invariant $I_{\imath}$ is the action $\oint p_{\imath}\,dq_{\imath}$; for the spin on its orbit, the distinguished invariant is the biquaternion norm, and it is the action with respect to which the Hannay angle is differentiated. The statement "the Hannay angle is the derivative of the phase with respect to the action" therefore reads, in the algebra, "differentiate with respect to the square root of the biquaternion norm".

For the adiabatic transport of a general rotor — a rigid body carried around a loop of orientations — the same structure holds: the transport is parallel with respect to a connection on the group, the holonomy is an element of $SU(2)$ (a rotor), and its rotation angle is the classical geometric phase. The Foucault pendulum is the standard mechanical instance; the falling-cat and bicycle-wheel problems are the standard instances of a rotor holonomy, in which a body is reoriented by internal motion with no net angular momentum. Their mechanical details are standard and are not developed here, and the algebraic content is the one developed here.

## The Classical Character of the Phase

Hannay's angle is a property of a classical trajectory. It is measured by observing the orientation of the motion after a cycle — the plane of a pendulum's swing, the phase of a spin precessing in a slowly turned field — and it requires no measurement postulate and no state space. The connection and curvature used to compute it are the same objects that appear in the quantum theory, but that is a statement about the mathematical form of the two theories, not about their physical content: the classical angle is the integral of a one-form on the parameter space, and it is classical because the trajectory is.

The one place where the quantum counterpart enters the discussion is the formula $\delta\theta=-\partial\gamma/\partial I$, which relates the classical angle to the Berry phase of the quantised system. The formula is used as a standard result that organises the two phases; the quantum side is developed in the companion article on the Berry phase and is not repeated here.

## Summary

Hannay's angle is the classical geometric phase of an adiabatically cycled system, and in the biquaternion algebra it is the holonomy of the rotor that carries a fixed axis to the slowly varying direction.

- Action-angle variables $(\theta,I)$ with slowly cycled parameters $R$ have an adiabatic invariant $I$ and an angle $\theta$ that acquires, after a closed cycle, the Hannay angle $\delta\theta_{\imath}=-\partial/\partial I_{\imath}\,\oint\sum_{\imath}\mathcal A_{\imath} dR_{\imath}$, the action-derivative of the Berry phase.
- The classical spin vector is a point of the coadjoint orbit $\langle\tilde S_{\Psi}\rangle_{\natural}=S^2$, with $H=\vec\omega\cdot\vec S$ generating the rotor flow $d\vec S/dr'_t=\frac{1}{c}\,\vec\omega\times\vec S$.
- The direction $\vec u_x=\tilde u\vec e_z\tilde u^{*}$ defines a rotor field; the geodesic (shortest) rotor is $\tilde u_g=\cos\frac{\theta_0}{2}+\sin\frac{\theta_0}{2}\vec u_y$ with $\vec u_y$ in the plane perpendicular to $\vec e_z$, and its body-frame twist about the direction is $\omega_b^{\parallel}=-(1-\cos\theta_0)d\theta_{\mathrm{azm}}/dr'_t$, so that the Hannay angle is $-\oint\omega_b^{\parallel}dr'_t=\theta_{\mathrm{sol}}$.
- Integrating the twist around a cycle of solid angle $\theta_{\mathrm{sol}}$ gives Hannay's angle $\delta\theta_{\mathrm{Hannay}}=\theta_{\mathrm{sol}}$, the holonomy of the connection $\mathcal A=(1-\cos\theta)d\theta_{\mathrm{azm}}$ with curvature $\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$.
- The exact rotating-frame solution of the uniformly precessing field gives the same $\theta_{\mathrm{sol}}$.
- The spinor phase is half the classical angle, $\gamma=-\theta_{\mathrm{sol}}/2$ for spin-$\tfrac12$, the factor $2$ being the double cover $\tilde u\to-\tilde u$; the general relation is $\gamma=-S\theta_{\mathrm{sol}}$ and $\delta\theta=-\partial/\partial S\,\gamma=\theta_{\mathrm{sol}}$.
- The adiabatic invariant is the biquaternion norm, $S=\sqrt{\langle\tilde S_{\Psi}\rangle_{\natural}}$; the Hannay angle is the derivative of the phase with respect to it.

The phase is classical: it is the holonomy of a transport on the space of directions, computed from the classical trajectory, and it needs no quantum postulate.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $(\theta_{\imath},I_{\imath})$ | Action-angle variables |
| $R$ | Slowly cycled parameters |
| $\omega_{\imath}=\partial H_0/\partial I_{\imath}$ | Instantaneous frequencies |
| $\delta\theta_{\imath}=-\partial/\partial I_{\imath}\,\oint\sum_{\imath}\mathcal A_{\imath} dR_{\imath}$ | Hannay's angle |
| $\mathcal A_{\imath}$ | Berry connection of the quantised problem |
| $\gamma=\oint\sum_{\imath}\mathcal A_{\imath} dR_{\imath}$ | Berry phase (quantum counterpart) |
| $\tilde S_{\Psi}\in\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}$, $\langle\tilde S_{\Psi}\rangle_{\natural}=S^2$ | Classical spin on its coadjoint orbit |
| $\vec u_x=\tilde u\vec e_z\tilde u^{*}$ | Slowly varying direction |
| $\tilde u_g$ | Geodesic (untwisted) rotor field |
| $\vec\omega_b=+2\tilde u^{\natural}d\tilde u/dr'_t$ | Body-frame angular velocity (twist) |
| $\omega_b^{\parallel}=-(1-\cos\theta_0)d\theta_{\mathrm{azm}}/dr'_t$ | Twist about the direction |
| $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ | Solid angle of the cycle; Hannay angle |
| $\mathcal A=(1-\cos\theta)d\theta_{\mathrm{azm}}$ | Connection on the sphere of directions |

## Further Reading

- J. H. Hannay, "Angle variable holonomy in adiabatic excursion of an integrable Hamiltonian," *Journal of Physics A* **18** (1985) 221–230, for the classical geometric phase and the derivation of the angle.
- M. V. Berry, "Quantal phase factors accompanying adiabatic changes," *Proceedings of the Royal Society A* **392** (1984) 45–57, for the quantum phase and its connection.
- M. V. Berry, "Classical adiabatic angles and quantal adiabatic phase," *Journal of Physics A* **18** (1985) 15–27, for the relation between the classical and quantum phases.
- A. Shapere and F. Wilczek (eds.), *Geometric Phases in Physics* (World Scientific, 1989), for the collected development of Berry, Hannay, and related phases.
- V. I. Arnold, *Mathematical Methods of Classical Mechanics* (Springer, 1989), for action-angle variables and the adiabatic theorem for classical systems.
- V. I. Arnold, V. V. Kozlov, and A. I. Neishtadt, *Mathematical Aspects of Classical and Celestial Mechanics* (Springer, 2006), for adiabatic invariance and averaging.
- M. V. Berry, "The adiabatic limit and the semiclassical limit," *Journal of Physics A* **17** (1984) 1225–1233, for the geometric-phase treatment of the Foucault pendulum and of polarized light.
- J. E. Marsden and T. S. Ratiu, *Introduction to Mechanics and Symmetry* (Springer, 1999), for holonomy and geometric phases in Hamiltonian systems.
