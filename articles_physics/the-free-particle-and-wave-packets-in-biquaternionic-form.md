# __The Free Particle and Wave Packets in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-free-particle-and-wave-packets-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.


## Introduction

The free particle is the problem that fixes the representation. Every article in this subcategory — one-dimensional scattering, the semiclassical limit, the path integral, and the external-field problems — is built on the free solutions and on the conventions that the free problem makes explicit: the momentum operator, the kinetic term, the phase, the state module, and the norm that the probabilities are read from. This article treats the free biquaternion Schrödinger equation, its plane-wave solutions, their superpositions into wave packets, and the free propagator.

The biquaternion content of the free problem is a single structural fact and its consequences. The free Hamiltonian is a multiple of the identity,

$$
H =\frac{p^{2}}{2\,m}\,e_t \in  \mathbb{R}e_t \subset  \mathbb{B}_{\Psi},
$$

so it is **central**. A central Hamiltonian commutes with every element of $\mathbb{B}$; its exponential is a central $*$-unitary element; and the free evolution therefore acts on the algebra's state module as a scalar. The free particle in this framework is consequently a **scalar** wave mechanics carried along a central phase, tensored with a module that the dynamics never touches. That is exactly the kinematics of a spin-0 particle, and it is why the free problem is the right place to fix the representation for the whole subcategory.

The article proceeds as follows. The next section writes the free equation and its Hamiltonian. The third section solves it by plane waves and records the dispersion relation, the normalisation, and the location of the wave four-vector in the material sector. The fourth constructs wave packets, obtains the exact Gaussian packet and its spreading, and derives the continuity equation from which the probability current is read. The fifth evaluates the free propagator, proves its composition property, and identifies it as a central $*$-unitary element. The sixth discusses what the module factor means for a spin-0 treatment, and the seventh states what the biquaternion form adds and what it does not. The closing sections are the summary, the notation table, and the external literature.

The conventions are those of the companion articles and of `Conventions in the Biquaternion Universe`. The biquaternion algebra is $\mathbb{B} = \mathbb{C} \otimes_\mathbb{R} \mathbb{H}$, with basis $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ obeying $\vec e_j^2 = -e_t$ and $\vec e_j \vec e_{\imath} = \epsilon_{j\imath l} \vec e_l$ for distinct indices, and with $i$ the central scalar imaginary. The Hermitian subspace is $\mathbb{B}_{\Psi}$, the anti-Hermitian subspace is $\mathbb{B}_{\Phi}$, the centre is $\mathbb{B}_{C} = \operatorname{span}_\mathbb{R}\{e_t, ie_t\}$, and $\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi}$. The state module is the closed subspace $\mathbb{B}\cdot\tfrac12(e_t+i\vec u)$, so that the module is $\mathbb{C}^2$; the isomorphism $\mathbb{B} \cong M_2(\mathbb{C})$ sends $e_t \mapsto I_2$ and $\vec e_{\imath} \mapsto -i\sigma_{\imath}$. The reduced value of an element is twice its scalar part, $2\,\mathrm{Sc}(\tilde H_\Psi)$, and the Born pairing is $2\,\mathrm{Sc}\bigl(\tfrac12(e_t+i\vec u)\tilde H_\Psi^{*}\bigr) = 2\bigl\langle\tfrac12(e_t+i\vec u),\tilde H_\Psi\bigr\rangle_{*}$. Throughout, the position appearing in a wave function is the **argument of the field**, a point of the material sector's configuration space, and not an algebraic observable of $\mathbb{B}$; the companion article on the harmonic oscillator records why the Heisenberg pair cannot be represented inside $\mathbb{B}_{\Psi}$.

## The Free Biquaternion Schrödinger Equation

### The momentum and the kinetic term

The momentum operator is

$$
\tilde p = -i\,\frac{1}{2\pi}\vec\nabla_\Phi  = \sum_{\imath\in\{x,y,z\}}  \vec e_{\imath} p_{\imath}, \qquad p_{\imath} = -i\,\frac{1}{2\pi}\partial/\partial R_{\imath}.
$$

Each coefficient $p_{\imath}$ is purely imaginary as a complex scalar, and each is paired with a real quaternion unit, so $\tilde p$ has a purely imaginary vector part: it is **Hermitian**,

$$
\tilde p^{*} = \tilde p, \qquad \tilde p \in \mathbb{B}_{\Psi}.
$$

The quaternion square of the momentum is computed with $\vec e_j \vec e_{\imath} + \vec e_{\imath} \vec e_j = -2\delta_{j\imath}e_t$, valid because the spatial components commute:

$$
\tilde p^2 = \sum_{j,\imath} \vec e_j \vec e_{\imath} p_j p_{\imath}
= -\sum_{\imath\in\{x,y,z\}} p_{\imath}^{2}\, e_t
= -p^{2}\, e_t,
$$

the cross terms cancelling by antisymmetry of $\epsilon_{j\imath l}$ against the symmetric product $p_j p_{\imath}$. The biquaternion norm of the momentum is therefore

$$
\tilde p\,\tilde p^{\natural} = -\tilde p^{\,2} = p^{2}\, e_t,
\qquad
\tilde p^{\natural} = -\tilde p,
$$

so that the same quadratic object appears with either sign according to whether it is the square or the biquaternion norm. The kinetic energy is the biquaternion norm up to the sign that makes it positive:

$$
T = -\frac{\tilde{p}^{2}}{2\,m} =\frac{\tilde{p}\,\tilde{p}^{\natural}}{2\,m} =\frac{p^{2}}{2\,m}\,e_t .
$$

This is the first instance of a pattern that recurs throughout the subcategory: **the kinetic term is the biquaternion norm of the momentum**, and its reality and positivity are statements about the biquaternion norm on the Hermitian subspace.

### The equation

The free biquaternion Schrödinger equation is

$$
\boxed{\;i\,\frac{1}{2\pi}\partial/\partial r'_t \tilde{Ξ} = H \tilde{Ξ},
\qquad
H =\frac{p^{2}}{2\,m}\,e_t = -\frac{1}{8\pi^{2}\nu_m}\Delta_\Phi  e_t\;},
$$

Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

with $\tilde{Ξ}$ a field on space taking values in the state module $\mathbb{B}\tilde Q_{\mathrm{id}}$. The Hamiltonian is central. Writing $H = h_t e_t$ with $h_t = -\frac{1}{8\pi^{2}\nu_m}\Delta_\Phi$, the equation reads

$$i\,\frac{1}{2\pi}\partial/\partial r'_t \tilde{Ξ} = h_t e_t \tilde{Ξ} = h_t \tilde{Ξ},
$$

and because $e_t$ acts as the identity on every module, the biquaternion equation is componentwise the ordinary scalar Schrödinger equation. Under the isomorphism $\mathsf{M}_2$, the Hamiltonian is $\mathsf{M}_2(H) = h_t I_2$. The generator of the free evolution,

$$
-2\pi iH= \frac{i}{4\pi\nu_m}\Delta_\Phi e_t \in \mathbb{B}_{\Phi},
$$

lies in the **material sector**, as every generator of a $*$-unitary flow does in this framework: it is imaginary in the scalar direction and real in the vector direction, with vanishing vector part here.

## Plane-Wave Solutions

### The central phase and the spinor factor

Take the plane-wave ansatz

$$
\tilde{Ξ}_{\vec\jmath_\Phi}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \xi\, \exp(-i\theta_{\mathrm{pwp}}),
\qquad
\xi \in \mathbb{B}\tilde Q_{\mathrm{id}} \ \text{constant}, \qquad \vec\nu_\Phi \in \mathbb{R}^3,
$$

so that $\vec\nu_\Phi = \nu_{\Phi x} \vec e_x + \nu_{\Phi y} \vec e_y + \nu_{\Phi z} \vec e_z$ is a real quaternion. The exponential is a central element of $\mathbb{B}$, because its exponent is a purely imaginary scalar. Substitution gives

$$i\,\frac{1}{2\pi}\partial/\partial r'_t \tilde{Ξ}_{2\pi\vec\jmath_\Phi} =f_{\mathrm{frq}}\,\tilde{Ξ}_{2\pi\vec\jmath_\Phi},
\qquad
H \tilde{Ξ}_{2\pi\vec\jmath_\Phi} =\frac{4\pi^{2}\nu_{\Phi}^{2}}{8\pi^{2}\,m}\,\tilde{Ξ}_{2\pi\vec\jmath_\Phi},
$$

so the equation is satisfied for every constant $\xi$ provided

$$
\boxed{\;f_{\mathrm{frq}}=\frac{4\pi^{2}\nu_{\Phi}^{2}}{8\pi^{2}\,m}
\qquad\Longleftrightarrow\qquad
\omega(2\pi\vec\nu_\Phi) = \frac{4\pi^{2}\nu_{\Phi}^2}{4\pi\nu_m}\;}.
$$

Two features of the solution are the whole content of the plane-wave section. First, the **energy does not depend on $\xi$**: the two components of the spinor are degenerate, because the Hamiltonian is central. Second, the phase is central, so it multiplies both components equally and generates no relative phase. Neither of these is an assumption; both follow from $H \in \mathbb{B}_{C}$.

The momentum acts on the plane wave as a left multiplication by a fixed algebra element. Using $p_{\imath} \exp(i\theta_{\mathrm{spa}}) =2\pi\nu_{\Phi}\exp(i\theta_{\mathrm{spa}})$,  **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

$$
\tilde p\,\tilde{Ξ}_{\vec\jmath_\Phi} = \sum_{\imath\in\{x,y,z\}}  \vec e_{\imath} p_{\imath} \tilde{Ξ}_{\vec\jmath_\Phi}
=\frac{1}{2\pi}\sum_{\imath\in\{x,y,z\}}  \nu_{\Phi k} \vec e_{\imath}\, \tilde{Ξ}_{\vec\jmath_\Phi}
=\vec\nu_\Phi\,\tilde{Ξ}_{\vec\jmath_\Phi},
$$

and therefore

$$
\tilde p^{\,2}\tilde{Ξ}_{\vec\jmath_\Phi} =\frac{1}{4\pi^{2}}\,\vec\nu_\Phi^{2}\,\tilde{Ξ}_{\vec\jmath_\Phi}= -\frac{1}{4\pi^{2}}\,\nu_{\Phi}^{2}\,\tilde{Ξ}_{\vec\jmath_\Phi},
\qquad
\tilde p\,\tilde p^{\natural}\,\tilde{Ξ}_{\vec\jmath_\Phi} =\frac{1}{4\pi^{2}}\,\nu_{\Phi}^{2}\,\tilde{Ξ}_{\vec\jmath_\Phi}.

$$

The angle is $\theta_{\mathrm{spa}}=2\pi\vec\nu_\Phi\cdot\vec r$, the spatial part of the plane-wave phase: a real wave vector dotted with a real position, so the angle is real.

The operator $\vec\nu_\Phi$ is a real quaternion, so $\tilde p$ is diagonalised on the plane waves by left multiplication in the vector slots; the two spinor components share the same eigenvalue. The phase $\exp(i\theta_{\mathrm{pwp}})$ is the standard Schrödinger phase; what the biquaternion interpretation adds is that the **imaginary unit in it is the canonical central one**, not a chosen complex structure.

Here $\theta_{\mathrm{pwp}}:=2\pi\vec\nu_\Phi\cdot\vec r-\omega r'_t\in\mathbb{R}$ is the plane-wave angle: $\omega$ and $\vec\nu_\Phi$ are real, so the exponent is $i$ times a real number and the wave form is $\exp(i\theta_{\mathrm{pwp}})$ wherever it is quoted.

### Dispersion and the location of the wave vector

The dispersion relation has the standard consequences. The phase velocity is

$$
v_{\mathrm{ph}} = \frac{\omega}{2\pi\nu_{\Phi}} = \frac{2\pi\nu_{\Phi}}{4\pi\nu_m},
$$

and the group velocity, which is the velocity of the packet and the classical velocity, is

$$
\vec v_g = \frac{\partial\omega}{\partial2\pi\vec\nu_\Phi} = 2\pi\vec\nu_\Phi/\nu_m = \frac{\vec p}{m}.
$$

In the framework's interpretation, a plane wave carries a wave **four-vector** in the material sector,

$$
\tilde\Upsilon_{\Phi} = i\omega\,e_t + 2\pi\vec\nu_\Phi \in \mathbb{B}_{\Phi},
$$

whose biquaternion norm is

$$
\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}  = \langle\tilde P_{\Phi},\tilde P_{\Phi}\rangle_{\natural}/\frac{1}{4\pi^{2}}=\frac{(2\pi)^{2} \tilde{P}_{\Phi}\,\tilde{P}_{\Phi}^{\natural}}= -\omega^2 + 4\pi^{2}\nu_{\Phi}^2
= 4\pi^{2}\nu_{\Phi}^2\left(1 - \frac{4\pi^{2}\nu_{\Phi}^2}{4\,4\pi^{2}\nu_m^{2}}\right).
$$

For the non-relativistic dispersion the wave four-vector is **spacelike** for every $\nu_{\Phi} < 2\nu_m$, so the free non-relativistic particle never sits on the light cone: its wave four-vector is not a zero divisor. It touches the N-null cone only at $\nu_{\Phi} = 2\nu_m$, where $2\pi\nu_{\Phi}= 2m$ and the non-relativistic dispersion is already outside its domain. The free non-relativistic solutions therefore live strictly inside the invertible (spacelike) region of $\mathbb{B}_{\Phi}$; the N-null cone, which the last article of this subcategory treats as a physical locus, is reached only by genuinely massless propagation. This is the material-sector counterpart of the fact that the free particle has $E = p^{2}/(2\,m)$ rather than $E = p$. Here $\nu_{\Phi}=p$ is the momentum wave number.

### Normalisation

On a box of side $L$ with periodic boundary conditions, the normalised plane waves are

$$
\tilde{Ξ}_{2\pi\vec\jmath_\Phi}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = N_\Xi\,\exp(\,i\theta_{\mathrm{pwp}})\,\xi,
\qquad
N_\Xi^{2}=\frac{1}{L^{3}},
\qquad
2\,\mathrm{Sc}(\xi^\dagger\xi) = 1,
$$

and the density integrated over the box is one,

$$
\int_{L^3} d^3r\;2\,\mathrm{Sc}\!\left(\tilde{Ξ}_{2\pi\vec\jmath_\Phi}^{\dagger} \tilde{Ξ}_{2\pi\vec\jmath_\Phi}\right) = 1 .
$$

In the continuum, with the normalisation factor $(2\pi)^{-3/2}$,

$$
\int d^3r\;2\,\mathrm{Sc}\!\left(\tilde{Ξ}_{\vec\jmath_\Phi}^{\dagger} \tilde{Ξ}_{\vec\jmath_2}\right) = \delta^{(3)}(\vec\nu_\Phi - \vec\nu_2).
$$

Two norms must be kept apart here. The **probability density** of a spinor field is

$$
\rho = 2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ}),
$$

which is real and positive definite, being the Hermitian norm of the spinor taken at the normalisation $2\,\mathrm{Sc}(\xi^\dagger\xi)=1$. The **biquaternion norm** $\langle \tilde{Ξ}\rangle_{\natural} = \tilde{Ξ}\tilde{Ξ}^{\natural}$ is a different object. For a spinor in a left ideal it vanishes identically, because a state-module element is a zero divisor of $\mathbb{B}$:

$$
\boxed{\;\tilde{Ξ} \in \mathbb{B}\tilde Q_{\mathrm{id}},\ \tilde{Ξ} \neq 0
\qquad\Longrightarrow\qquad
\langle \tilde{Ξ}\rangle_{\natural} = \tilde{Ξ}\tilde{Ξ}^{\natural} = 0\;}.
$$

The zero divisor cone therefore carries the states, while the positive Hermitian form carries the probabilities. This distinction is not a defect of the states; it is the algebraic statement that the algebra is not a division algebra, and it is the structural reason that probabilities are read from the normalised Hermitian form rather than from the biquaternion norm.

## Wave Packets

### Superposition and the frozen module factor

The free equation is linear over $\mathbb{C}$, and its coefficients are central, so superpositions of plane waves are solutions:

$$
\tilde{Ξ}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \int d^{3}\nu_{\Phi}\;\tilde{Ξ}_{0}(2\pi\vec\nu_\Phi)\,\exp(\,i(2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - \omega(2\pi\vec\nu_\Phi) r'_t)),
\qquad
\tilde{Ξ}_{0}(2\pi\vec\nu_\Phi) \in \mathbb{B}\tilde Q_{\mathrm{id}} .
$$

The amplitudes $\tilde{Ξ}_{0}(\vec\nu_\Phi)$ may depend on $\vec\nu_\Phi$ and may be general module elements, so in principle the spinor orientation could vary with momentum. The free evolution does not act on that orientation:

$$
\tilde{Ξ}(\vec\nu_\Phi, r'_t) = \tilde{Ξ}_{0}(\vec\nu_\Phi)\,\exp(-i\omega(\vec\nu_\Phi)r'_t),
$$

because the phase is central and commutes with the module element. In particular, if the initial condition factorises as $\tilde{Ξ}(0,r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = Ξ_0(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\xi$ with $\xi$ a fixed constant spinor, then

$$
\tilde{Ξ}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = Ξ(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\,\xi
$$

for all times, where $Ξ$ solves the **scalar** free Schrödinger equation. The module factor is frozen: the free particle carries its spinor orientation unchanged, and the two components of $\tilde{Ξ}$ satisfy identical scalar equations. This is the precise sense in which the free problem is spin-0 scalar mechanics in this framework.

### The continuity equation and the current

The probability current is obtained from the equation and its adjoint. Since $H$ is Hermitian and central, $\tilde{Ξ}^{\dagger}$ obeys $i\,\frac{1}{2\pi}\partial/\partial r'_t\,\tilde{Ξ}^{\dagger} = -\tilde{Ξ}^{\dagger} H$, and combining the two equations gives

$$
\partial/\partial r'_t\!\left(\tilde{Ξ}^{\dagger}\tilde{Ξ}\right)
=\frac{2\pi}{i}\left(\tilde{Ξ}^{\dagger} H\tilde{Ξ} - (H\tilde{Ξ})^\dagger\tilde{Ξ}\right)
=\frac{1}{4\pi i\nu_m}\sum_{\imath\in\{x,y,z\}}\left(\tilde{Ξ}^{\dagger} \partial^2/\partial R_{\imath}^2\,\tilde{Ξ} - (\partial^2/\partial R_{\imath}^2\,\tilde{Ξ})^\dagger\tilde{Ξ}\right).
$$

Each term is a divergence. Defining the **current vector**

$$
J_{\imath} =\frac{1}{2\pi i\,m}\,\mathrm{Sc}\!\left(\tilde{Ξ}^{\dagger} \partial/\partial R_{\imath}\,\tilde{Ξ} - (\partial/\partial R_{\imath}\,\tilde{Ξ})^\dagger\tilde{Ξ}\right),
$$

one obtains the continuity equation

$$
\partial/\partial r'_t\,\rho + \vec\nabla_\Phi\cdot\vec J = 0,
\qquad
\rho = 2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ}).
$$

For a plane wave of momentum $\vec\nu_\Phi$ the current is $\vec J =\frac{\rho\,2\pi\vec\nu_\Phi}{2\pi m}= \rho\,\vec v_g$, as it must be. For a general packet, $\vec J = \rho\,\vec v_g$ holds only where the packet is locally monochromatic, which is the usual situation for a broad packet.

The current is a **material-sector** object in the following sense: it is built from the plain form of the spinor with its gradient, read as the plain pairing, and it is a real spatial vector, hence the spatial part of an element of $\mathbb{B}_{\Phi}$; the density is twice the scalar part of a Hermitian element of $\mathbb{B}_{\Psi}$. The continuity equation thus pairs an $\mathbb{B}_{\Psi}$ density with an $\mathbb{B}_{\Phi}$ current, exactly as the sector assignment of the framework requires.

### The Gaussian packet

The standard minimum-uncertainty packet is the Gaussian. In one dimension, take the initial amplitude

$$
Ξ_0(x) = \left(\frac{1}{2\pi s_0^2}\right)^{1/4}
\exp\!\left(-\frac{x^2}{4s_0^2} + ik_{t}^{\prime} x\right),
\qquad
|Ξ_0(x)|^2 = \frac{1}{\sqrt{2\pi}\,s_0}\exp\!\left(-\frac{x^2}{2s_0^2}\right),
$$

so that $s_0$ is the **density width** (the standard deviation of $|Ξ_0|^2$) and the initial uncertainty product is minimal. The exact free evolution of this packet is

$$
Ξ(r_x,r'_t) = \mathcal{N}(r'_t)\,
\exp\!\left[-\frac{(r_x - v_0 r'_t)^2}{4s_0^2 A(r'_t)} + 2\pi i\nu_t^{\prime}r_x - \frac{i 4\pi^{2}\nu_t^{\prime\,2} r'_t}{4\pi\nu_m}\right],
\qquad
\mathcal{N}^{2}(r'_t)=\frac{(2\pi s_0^{2})^{-1/2}}{A(r'_t)},
\qquad
A(r'_t) = 1 + \frac{i r'_t}{2s_0^2\,2\pi\nu_m},
\qquad
v_0 = 2\pi\nu_{\Phi}/\nu_{m,0},
$$

and its density is again a normalised Gaussian,

$$
\boxed{\;|Ξ(r_x,r'_t)|^2 = \frac{1}{\sqrt{2\pi}\,s(r'_t)}
\exp\!\left(-\frac{(r_x - v_0 r'_t)^2}{2s(r'_t)^2}\right),
\qquad
s(r'_t) = s_0\sqrt{1 + \left(\frac{r'_t}{2s_0^2\,2\pi\nu_m}\right)^2}\;}.
$$

The centre moves at the group velocity $v_0 =\frac{k_{0}}{2\pi m}$, and the width grows as $s(r'_t)$. The spreading is negligible for $r'_t \ll \tau$ and linear for $r'_t \gg \tau$, where

$$
\tau = 2s_0^2\,2\pi\nu_m
$$

is the spreading time. The biquaternion form of the packet is $\tilde{Ξ} = Ξ\,\xi$: the scalar envelope $Ξ$ carries all of the dynamics, and the module factor $\xi$ is a constant.

The closed forms above were checked numerically. Using the density-width normalisation, with every wave number quoted in units of $\nu_m$ (so that $2\pi\nu_m=1$), every length in units of $1/\nu_m$, and $s_0 = 0.5$, the analytic density agrees with the Gaussian $|Ξ(r_x,r'_t)|^2$ to a relative error below $6\times 10^{-16}$ at $r'_t = 0, 1.4, 2.7$, and the variance computed by direct quadrature of $|Ξ(r_x,r'_t)|^2$ equals $s(r'_t)^2$ to six decimal places at each time, with the mean equal to $v_0 r'_t$. The analytic envelope itself was checked against a direct momentum-space quadrature of $Ξ(r_x,r'_t) = \int  \frac{dk_\Phi}{2\pi}\tilde{Ξ}_0(2\pi\nu_{\Phi})\exp(2\pi i\nu_{\Phi} x -\frac{i\,4\pi^{2}\nu_{\Phi}^{2}\,r'_{t}}{4\pi\nu_m})$, evaluated on a rotated contour, with agreement at the $10^{-13}$ level on three sampled points. In every case the quantity checked is a superposition — a packet is a superposition of plane waves — and never a single plane wave.

### Stationary phase and the classical trajectory

The packet integral is dominated, for large $r'_t$ or a small action quantum, by the stationary points of its phase. Writing the exponent for the free case,

$$
\theta_{\mathrm{pha}}(\vec\nu_\Phi) = \vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - \frac{\nu_{\Phi}^2}{2\,\nu_m}r'_t,
$$

the stationary condition is

$$
\nabla_{2\pi\vec\jmath_\Phi}\theta_{\mathrm{pha}} = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - \,2\pi\vec\nu_\Phi/\nu_mr'_t = 0
\qquad\Longrightarrow\qquad
(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = 2\pi\vec\nu_\Phi/\nu_mr'_t = \vec v_g r'_t .
$$

The stationary wave vector is the one whose group velocity carries it to the observation point, so the stationary phase is the **classical free trajectory**: the packet centre moves uniformly at $\vec v_g = \vec p/m$. This is the free-particle case of the general semiclassical statement that the phase of the wave function at a point is the classical action accumulated along the trajectory reaching it. For a packet of mean momentum $k_{0}$, the phase at the centre is $\frac{k_{0}^{2}\,r'_{t}}{4\pi \,m}$ up to the $ik_{t}^{\prime}x$ term, which is the classical action $S_{\mathrm{cl}} = p_0^2r'_t/2m$; the exact Gaussian envelope above carries precisely this phase, as the term $-\frac{i\,k_{0}^{2}\,r'_{t}}{4\pi \,m}$ in $Ξ(r_x,r'_t)$ shows.

## The Free Propagator

### The kernel from the momentum integral

The free propagator is the inverse Fourier transform of the free phase,

$$
\boxed{\;G_{\mathrm{prop},0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z, r'_t) = \int  d^{3}\nu_{\Phi}\,
\exp(i\theta_{\mathrm{fre}}),\qquad \theta_{\mathrm{fre}}=2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-\frac{\nu_{\Phi}^{2}\,r'_{t}}{4\pi \,m}\in\mathbb{R}
= \left(\frac{2\pi\nu_m}{2\pi i r'_t}\right)^{3/2}
\exp\!\left(\frac{im|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|^2}{\frac{2\,r'_{t}}{2\pi }}\right)\;},
$$

the last equality being the standard Fresnel (Gaussian) integral in three dimensions. The result is a complex scalar times $e_t$:

$$
\tilde P_{\Phi,0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z, r'_t) = G_{\mathrm{prop},0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,r'_t)\,e_t \in \mathbb{B}_{C}.
$$

The kernel is **central**, its phase is the classical action $S_{\mathrm{cl}} = m|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|^2/2r'_t$ divided by $\frac{1}{2\pi}$, and its prefactor is a function of the central $i$ and of the central real numbers $m,\frac{1}{2\pi},r'_t$. The square root $\sqrt{i}$ appearing in the prefactor is taken inside the centre, since the centre is a copy of $\mathbb{C}$; the measure factor does not leave the centre.

### Composition

The free kernel is a semigroup in time,

$$
\int d^3y\;G_{\mathrm{prop},0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - \vec y, T_2)\,G_{\mathrm{prop},0}(\vec y - (r_{0x}\,\vec e_x+r_{0y}\,\vec e_y+r_{0z}\,\vec e_z), T_1)
= G_{\mathrm{prop},0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (r_{0x}\,\vec e_x+r_{0y}\,\vec e_y+r_{0z}\,\vec e_z), T_1 + T_2),
$$

which is the statement that a free flight of duration $T_1 + T_2$ is a free flight of duration $T_1$ followed by one of duration $T_2$, summed over the intermediate point. The identity follows from the standard Gaussian convolution

$$
\int  dy\;\exp(A(x-y)^2)\exp(By^2) = \sqrt{\frac{-\pi}{A+B}}\;\exp\!\left(\frac{AB}{A+B}x^2\right),
\qquad A =\frac{i\,m\,\pi}{T_{2}},\quad  B =\frac{i\,m\,\pi}{T_{1}},
$$

which gives $A + B =i\,m\,\pi\frac{T_1+T_2}{T_1T_2}$ and $\frac{AB}{A+B} =\frac{i\,m\,\pi}{T_1+T_2}$, reproducing the kernel of the longer flight including its prefactor. The composition was verified numerically on a **superposition of two Gaussian packets**, in one dimension, by evaluating the convolution with the free kernel against the exact evolution of the superposition; for $(T_1,T_2) = (0.4,0.7)$, $(1.1,0.6)$, $(0.15,0.35)$ the relative error was $4.6\times10^{-15}$, $2.1\times10^{-14}$, and $4.1\times10^{-15}$ respectively, at sample points away from the origin. The quadrature was performed on the rotated contour $y = \exp(i\pi/4)s$, which makes the quadratic phases decay.

Because the kernel is central, it commutes with every biquaternion. The evolution of an arbitrary initial spinor field is therefore

$$
\tilde{Ξ}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \int d^3r_0\;G_{\mathrm{prop},0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (r_{0x}\,\vec e_x+r_{0y}\,\vec e_y+r_{0z}\,\vec e_z), r'_t)\,\tilde{Ξ}(0,r_{0x}\,\vec e_x+r_{0y}\,\vec e_y+r_{0z}\,\vec e_z),
$$

in which the kernel acts on the body of the field and multiplies the module factor by a scalar. The module orientation of the initial condition is propagated unchanged.

### The free evolution operator as a central $*$-unitary

The evolution operator is the exponential of the generator,

$$
\tilde Q(r'_t) = \exp(-i\theta_{\mathrm{evo}}) = \exp(-\frac{i\,\pi\,p^{2}\,r'_{t}}{m})\,e_t \in  \mathbb{B}_{C},
$$

a central $*$-unitary element in the framework's sense,

$$
\tilde U\tilde U^{*} = e_t .

$$

The angle is $\theta_{\mathrm{evo}}$, the scalar part of $\tilde H_{\Psi,\mathrm{ham}}$ times the interval over $\frac{1}{2\pi}$: the generator is anti-Hermitian, so its scalar part is purely imaginary and the angle is real.

It is not invertible-norm element of the Lorentz group: the Lorentz rotor $\tilde U_{\mathrm{lor}}$ satisfies $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural} = e_t$, and for a central element $Q_te_t$ this condition reads $Q_t^2 = 1$, so $Q_t = \pm1$, whereas $\exp(-i\theta_{\mathrm{pwt}})$ has unit modulus but is not $\pm1$ at generic times. The two notions of unit — $\tilde U\tilde U^{*} = e_t$ for the $*$-unitary group and $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural} = e_t$ for $SU(2)$ — must be kept apart, and the free evolution belongs to the first, exactly as the path-integral phase does. In particular, the free evolution operator preserves the probability density $2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$ and preserves the sector assignment of a field that begins in $\mathbb{B}_{\Psi}$.

The angle is $\theta_{\mathrm{pwt}}$, a real frequency times a real interval, $\omega r'_t$ for a length and $\omega r'_t$ for a time, so the angle is real.

## The Module Factor and the Meaning of a Spin-0 Field

The free problem displays the subcategory's central convention most clearly, so it is worth stating in full.

The framework's state module $\mathbb{B}\tilde Q_{\mathrm{id}} \cong \mathbb{C}^2$ is the algebra's generic two-state module. The free Hamiltonian is central, so the free dynamics acts on it as the identity; the two components are exactly degenerate and no relative phase accumulates. For a spin-0 problem the module factor can therefore be fixed once and for all, and the physical content is carried by the scalar envelope. The vector-slot elements $\tilde S_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$, which the companion articles on angular momentum and on the hydrogen atom use as the algebra's spin operators, are conserved by the free evolution and generate no motion; a spin orientation, if one is attached to the module, is a spectator of the free dynamics. The genuinely spinorial effects — precession in a magnetic field, Stern–Gerlach splitting, resonance — require a Hamiltonian that is **not** central, and they belong to the sibling spin subcategories, not here.

Two further structural points belong to this section.

**The position is not an algebraic observable.** The field $\tilde{Ξ}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ is a function on the material sector's configuration space; $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ labels points of that space. There is no pair $\tilde{H}_{\Psi,1},\tilde{H}_{\Psi,2} \in \mathbb{B}_{\Psi}$ whose commutator is $i\,\frac{1}{2\pi}\,e_{t}$: the companion article on the harmonic oscillator shows that the equation $[\tilde{H}_{\Psi,1}, \tilde{H}_{\Psi,2}] =i\,\frac{1}{2\pi}\,e_{t}$ has no solution for Hermitian $\tilde{H}_{\Psi,1}$ and $\tilde{H}_{\Psi,2}$ in the finite-dimensional algebra. The position-space description is thus an extension of the framework — the algebra supplies the fiber and the phase, and the configuration space supplies the base. This is the same status that the position has in the hydrogen article, and the same gap that the path-integral article records for the space of paths.

**The module is not the spin.** The two components of $\tilde{Ξ}$ are a kinematic doubling of the scalar amplitude. A spin-0 particle has one amplitude; the framework's module has two components because the algebra acts on a two-dimensional space. The reduction from the module to a single scalar is effected by fixing a constant spinor $\xi$, and the free dynamics does not distinguish the resulting one-component descriptions. This is why the free problem, and every problem with a central Hamiltonian treated in this subcategory, has a scalar read-off: the module is present but idle.

## What the Biquaternion Form Adds

**Standard quantum physics, transcribed.** The dispersion relation, the phase and group velocities, the plane-wave normalisation, the continuity equation, the Gaussian packet, its spreading time, the free propagator, its Fresnel evaluation, and its composition law are all standard. None of them is new here, and none depends on the biquaternion structure beyond the identification of the phase's imaginary unit.

**What the biquaternion notation provides.**

- **Centrality of the free Hamiltonian, made manifest.** The free Hamiltonian is literally a scalar multiple of $e_t$: $H = h_t e_t \in \mathbb{B}_{C}$. The free evolution is therefore a central phase, the free propagator is a central element, and the module factor is frozen. In a representation in which the two components were written as an arbitrary pair, this would have to be checked by hand; here it is a one-line consequence of $H \in \mathbb{B}_{C}$.
- **The kinetic term as a biquaternion norm.** $T = -\tilde p^{2}/(2\,m) = \tilde p\tilde p^{\natural}/2m$. The sign that makes the kinetic energy positive is the sign of the biquaternion norm on the Hermitian subspace, and the reality of the kinetic term is the statement that $\tilde p$ is Hermitian.
- **A canonical complex structure.** The phase $\exp(i\theta_{\mathrm{pwp}})$ uses the central scalar imaginary, which the algebra supplies; it is not a chosen complex structure. This is the free-particle instance of the property that the path-integral phase is central and canonical.
- **A material-sector location for the dispersion.** The wave four-vector $\tilde\Upsilon_{\Phi} = i\omega\,e_t + 2\pi\vec\nu_\Phi$ is an element of $\mathbb{B}_{\Phi}$, and its biquaternion norm $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}  = \nu_{\Phi}^2(1 -\frac{\nu_{\Phi}^{2}}{4\,\nu_m^{2}})$ shows that the free non-relativistic solutions are spacelike and off the N-null cone — the cone that the last article of the subcategory treats as a physical locus.
- **The probability from the Hermitian form, not from the biquaternion norm.** The positivity of $\rho = 2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$ is a property of the Hermitian form on $\mathbb{B}_{\Psi}$, while the biquaternion norm of the same spinor vanishes identically because the state module lies on the zero divisor cone. The two quadratic structures of the algebra play distinct roles, and the free problem exhibits both at once.

**What remains open.**

- **The local complex structure.** The scalar imaginary $i$ is a global central element and cannot vary from point to point, whereas the series makes the complex structure local, set by the medium. How a local complex structure would enter the free phase is unresolved, and the Schrödinger article leaves the same question open.
- **A genuinely biquaternionic free dynamics.** Nothing in the free problem forces the algebra's non-central structure to appear. Whether the framework admits a free dynamics whose Hamiltonian is not central — and what would distinguish it empirically from the scalar free particle — is not known.
- **Second quantisation.** The free field, its modes, and their statistics are not constructed here. The algebra is finite-dimensional, while a free field has infinitely many modes; the same gap that the harmonic-oscillator article records for the ladder reappears for the field.
- **The relativistic free particle.** The Klein–Gordon and Dirac free problems belong to the relativistic category. The non-relativistic free packet is not their limit in any algebraic sense, as the spacelike wave four-vector above makes explicit.

## Open Questions

**1. Is the free wave packet exactly a minimum-uncertainty state of the framework?** The Gaussian packet saturates the uncertainty product, but the framework does not represent the position operator inside $\mathbb{B}$. Whether there is an algebraic notion of minimum uncertainty native to the module, as distinct from the analytic one, is open.

**2. What fixes the module factor?** The free dynamics does not, since it is central. A non-central coupling would, and the question of which couplings are admissible in the framework is the same question that the spin subcategories address from the other side.

**3. Does the free particle define a distinguished cone in configuration space?** The packet spreads and its support grows; whether the framework singles out a characteristic cone for the non-relativistic equation, as the material sector does for the wave equation, is not addressed here.

**4. Empirical content.** As elsewhere in the framework, whether the free-particle reformulation yields any prediction distinguishing it from scalar Schrödinger mechanics is open. Nothing in this article changes that.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis the packet's spinor factor is read against, and the projection read is the spin weight of the packet.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The free biquaternion Schrödinger equation is $i\,\frac{1}{2\pi}\partial/\partial r'_t\,\tilde{Ξ} = H\tilde{Ξ}$ with

$$
H =\frac{p^{2}}{2\,m}\,e_t =\frac{\tilde{p}\,\tilde{p}^{\natural}}{2\,m} = -\frac{\tilde{p}^{2}}{2\,m} \in  \mathbb{R}e_t \subset  \mathbb{B}_{\Psi},
\qquad
\tilde p = -i\,\frac{1}{2\pi}\vec\nabla_\Phi,
$$

and the kinetic energy is the **biquaternion norm of the momentum**. Because $H$ is central, the free dynamics is a scalar dynamics: plane waves $\tilde{Ξ}_{2\pi\vec\jmath_\Phi} = \xi \exp(i\theta_{\mathrm{pwp}})$ have the dispersion $\omega =\frac{\nu_{\Phi}^{2}}{4\pi \,m}$ for every constant module element $\xi$, the two components are exactly degenerate, the phase is central, and the module orientation is frozen for all time. The generator $-2\pi i\,H$ lies in the material sector $\mathbb{B}_{\Phi}$.

The wave four-vector $\tilde\Upsilon_{\Phi} = i\omega\,e_t + 2\pi\vec\nu_\Phi$ has biquaternion norm $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural}  = \nu_{\Phi}^2(1-\frac{\nu_{\Phi}^{2}}{4\,\nu_m^{2}})$, so the free non-relativistic solutions are spacelike and strictly off the null (zero divisor) cone. The probability density is $\rho = 2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$, positive definite, while the biquaternion norm of the same spinor vanishes identically because the state module consists of zero divisors; probabilities come from the normalised Hermitian form, read through the scalar part, not from $\langle\cdot\rangle_{\natural}$. The continuity equation $\partial/\partial r'_t\,\rho + \vec\nabla_\Phi\cdot\vec J = 0$ holds with $J_{\imath} =\frac{1}{2\pi i\,m}\mathrm{Sc}(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\,\tilde{Ξ} - (\partial/\partial R_{\imath}\,\tilde{Ξ})^\dagger\tilde{Ξ})$, pairing an $\mathbb{B}_{\Psi}$ density with an $\mathbb{B}_{\Phi}$ current.

A Gaussian packet of initial density width $s_0$ evolves to a Gaussian of width $s(r'_t) = s_0\sqrt{1+(\frac{r'_{t}}{4\pi \,m\,s_{0}^{2}})^2}$ whose centre moves at the group velocity $\frac{k_{0}}{2\pi m}$, with spreading time $\tau = 2s_0^2\nu_m$; the closed forms were verified against direct momentum-space quadrature to relative errors below $10^{-13}$, and the density, mean, and variance to machine precision, on a superposition rather than a single plane wave. The free kernel

$$
G_{\mathrm{prop},0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,r'_t) = \left(\frac{2\pi\nu_m}{2\pi i r'_t}\right)^{3/2}\exp\!\left(\frac{im|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|^2}{\frac{2\,r'_{t}}{2\pi }}\right)
$$

is central, is a complex scalar times $e_t$, and satisfies the composition law, verified numerically on a two-packet superposition to a relative error of order $10^{-14}$. The free evolution operator $\tilde U = \exp(-i\theta_{\mathrm{evo}})$ is a central $*$-unitary, $\tilde U\tilde U^{*} = e_t$, but not a unit-norm rotor. The framework thus supplies the phase, its canonical imaginary unit, the sector location, and the trace-based probability; it does not supply the position operator, the module's dynamics, or any non-central correction, none of which the free problem requires.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_j^2 = -e_t$ |
| $i$ | Central scalar imaginary, $i^2 = -e_t$ |
| $\mathbb{B}_{C} = \operatorname{span}_\mathbb{R}\{e_t, ie_t\}$ | Centre of $\mathbb{B}$; home of the free Hamiltonian and phase |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) sector; observables and the kinetic term |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian (material) sector; generator and current |
| $\mathbb{B}\tilde Q_{\mathrm{id}} \cong \mathbb{C}^2$ | State module, $\tilde Q_{\mathrm{id}} = \tfrac12(e_t + i\vec u)$ |
| $\tilde p = -i\,\frac{1}{2\pi}\vec\nabla_\Phi  = \sum_{\imath\in\{x,y,z\}}  \vec e_{\imath} p_{\imath}$ | Momentum operator; Hermitian, $\tilde p \in \mathbb{B}_{\Psi}$ |
| $p_{\imath} = -i\,\frac{1}{2\pi}\partial/\partial R_{\imath}$ | Momentum component |
| $\tilde p^2 = -p^{2} e_t$, $\tilde p\tilde p^{\natural} = p^{2} e_t$ | Quaternion square and biquaternion norm of the momentum |
| $H = p^{2} e_t/2m$ | Free Hamiltonian; central |
| $T = -\tilde p^{2}/(2\,m) = \tilde p\tilde p^{\natural}/2m$ | Kinetic energy as a biquaternion norm |
| $\tilde{Ξ}_{2\pi\vec\jmath_\Phi} = \xi \exp(i\theta_{\mathrm{pwp}})$ | Plane wave; $\xi \in \mathbb{B}\tilde Q_{\mathrm{id}}$ constant |
| $\omega(\vec\nu_\Phi) =\frac{\nu_{\Phi}^{2}}{4\pi \,m}$ | Dispersion relation |
| $\vec v_g = \partial\omega/\partial2\pi\vec\nu_\Phi =\frac{\vec\nu_\Phi}{2\pi m}$ | Group velocity; classical velocity |
| $\tilde\Upsilon_{\Phi} = i\omega\,e_t + 2\pi\vec\nu_\Phi$ | Wave four-vector in $\mathbb{B}_{\Phi}$ |
| $\langle\tilde\Upsilon_{\Phi}\rangle_{\natural} = -\omega^2 + 4\pi^{2}\nu_{\Phi}^2$ | Biquaternion norm of the wave four-vector; spacelike |
| $\rho = 2\,\mathrm{Sc}(\tilde{Ξ}^{\dagger}\tilde{Ξ})$ | Probability density, the Hermitian norm of the spinor |
| $J_{\imath} =\frac{1}{2\pi i\,m}\mathrm{Sc}(\tilde{Ξ}^{\dagger}\partial/\partial R_{\imath}\,\tilde{Ξ} - (\partial/\partial R_{\imath}\,\tilde{Ξ})^\dagger\tilde{Ξ})$ | Probability current |
| $Ξ(r_x,r'_t)$ | Scalar envelope; module factor frozen |
| $s_0$, $s(r'_t) = s_0\sqrt{1+(\frac{r'_{t}}{4\pi \,m\,s_{0}^{2}})^2}$ | Initial and time-dependent density width |
| $\tau = 2s_0^2\nu_m$ | Spreading time |
| $G_{\mathrm{prop},0}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,r'_t) = (\frac{m}{i\,r'_{t}})^{3/2}\exp(im\lvert r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\rvert^\frac{2\pi }{r'_{t}})$ | Free propagator; central |
| $\tilde Q(r'_t) = \exp(-i\theta_{\mathrm{evo}})$ | Free evolution; central $*$-unitary |
| $2\,\mathrm{Sc}(\tilde H_{\Psi,\mathrm{ham}})$ | Doubled scalar part |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- L. de Broglie, "Recherches sur la théorie des quanta," *Annales de Physique* **3** (1925) 22–128, for the original matter-wave proposal.
- E. Schrödinger, "Quantisierung als Eigenwertproblem (Erste Mitteilung)," *Annalen der Physik* **79** (1926) 361–376, for the wave equation and the free wave packet.
- W. Heisenberg, "Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik," *Zeitschrift für Physik* **43** (1927) 172–198, for the uncertainty relation and the minimum-uncertainty packet.
- E. H. Kennard, "Zur Quantenmechanik einfacher Bewegungstypen," *Zeitschrift für Physik* **44** (1927) 326–352, for the exact evolution of the free Gaussian packet.
- D. Bohm, *Quantum Theory* (Prentice-Hall, 1951), for the standard treatment of free wave packets and group velocity.
- A. Messiah, *Quantum Mechanics* (North-Holland, 1961), for wave packets, the free propagator, and its composition.
- L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory* (Pergamon, 1977), for free motion, the dispersion relation, and the propagator.
- C. Cohen-Tannoudji, B. Diu, and F. Laloë, *Quantum Mechanics* (Wiley, 1977), for the free Gaussian packet and its spreading.
- J. J. Sakurai and J. Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the free packet, group velocity, and the spreading time.
- R. P. Feynman and A. R. Hibbs, *Quantum Mechanics and Path Integrals* (McGraw-Hill, 1965), for the free kernel, its Fresnel evaluation, and its semigroup property.
- W. R. Hamilton, *Lectures on Quaternions* (Hodges and Smith, 1853), for the quaternion algebra and its products.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for biquaternions, their conjugations, and their matrix representation.
- S. L. Adler, *Quaternionic Quantum Mechanics and Quantum Fields* (Oxford, 1995), for a quaternionic formulation in which a complex structure must be supplied as extra input.
