# __Worked Case: The Schrödinger Equation and the Central Switch__

## Introduction

This is the eleventh worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the Hermitian Hamiltonian and its material generator:

$$
\tilde H_{\Psi,\mathrm{ham}}=H_E\,e_t\in\mathbb{B}_\Psi,
\qquad
\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}=-iH_E\,e_t\in\mathbb{B}_\Phi,
\qquad
i\tilde Q_{\Phi,\mathrm{gen}}=\tilde H_{\Psi,\mathrm{ham}},
$$

where the energy Hamiltonian and the displayed operator of the scalar Schrödinger equation are

$$
H_E=-\frac{1}{8\pi^{2}m}\Delta_\Phi+V,
\qquad
\hat H=2\pi H_E=-\frac{1}{4\pi m}\Delta_\Phi+2\pi V,
\qquad
\Delta_\Phi=\sum_{k\in\{x,y,z\}}\partial^{2}_{r_k},
$$

with $m$ the mass and $V$ the real potential. The equality $\hat H=2\pi H_E$ is the corpus setting $\hbar=1/(2\pi)$: the parenthesis of *The Schrödinger Equation in Biquaternionic Form* is $2\pi$ times the energy, and the factor $2\pi$ is $\hbar^{-1}$.

The material side is the generator $\tilde Q_{\Phi,\mathrm{gen}}$: the field equation in the material writing, $\partial_{\theta}\Xi=\tilde Q_{\Phi,\mathrm{gen}}\Xi$ with $\theta=2\pi r'_t$, its $*$-unitary flow, the central scalar field, the continuity equation and current, and the plane-wave phase and dispersion. The informational side is the Hermitian Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$: the informational writing $i\partial_{\theta}\Xi=\tilde H_{\Psi,\mathrm{ham}}\Xi$ (or $i\partial_{r'_t}\Xi=\hat H\Xi$), its spectrum, the unitary channel, the expectation value, the Born weights of energy and position outcomes, and the probability current.

**The central $i$ is the switch.** Multiplication by $i$ carries the anti-Hermitian generator to the Hermitian Hamiltonian; the inverse switch $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}$ carries it back. The two writings of the same equation differ by exactly that central multiplication. This is the statement of *The Switch Between the Material Elements and Their Informational Reading*, §*The Generator Role*, and of the Hamiltonian row of *Correspondences between the Common Elements of the Material and the Informational Sectors*. The case is therefore the scalar Schrödinger equation read as the switch in its own right, not as the generic generator row.

**A scalar qualification.** The field $\Xi$ is central, one complex number at each point, and carries no sector label. The Bloch ball, the purity and the linear entropy of [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html) do not apply to this field: there is no spin, no vector part, no rotor. The density matrix that the element-valued writing used collapses to $e_t$, and the von Neumann equation becomes an identity. The genuine quantum use of the reading is therefore the Hamiltonian and its spectrum, the unitary flow, the Born weights of energy and position outcomes, the expectation value and the probability current — the clauses of the reading gate that this scalar case satisfies.

The conventions are those of *The Schrödinger Equation in Biquaternionic Form*, *The Schrödinger Equation in Biquaternionic Polar Variables* and *The Switch Between the Material Elements and Their Informational Reading*. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$, $\vec e_{\imath}^{2}=-e_t$ and $i$ central. The scalar field is written $\Xi=\Xi e_t\in\mathbb{B}_{C}$, with $\mathrm{Sc}(\Xi e_t)=\Xi$ and Hermitian conjugation the complex conjugation of its scalar coefficient. The time coordinate is $r'_t=t'$ in Original Planck units. The parameter $\theta=2\pi r'_t$ is the flow parameter of the one-parameter group of the switch article; with it the factor $2\pi$ is removed from the equation and the switch relation is displayed with no extra coefficient. The phase angle of a mode of energy $E$ is $\theta_{\mathrm{evo}}=E\theta=2\pi E r'_t$.

## The Pair and Its Two Forms

**The informational element.** The energy Hamiltonian $H_E$ is a real self-adjoint differential operator, so its scalar multiple is Hermitian and central:

$$
\tilde H_{\Psi,\mathrm{ham}}=H_E\,e_t,
\qquad
\tilde H_{\Psi,\mathrm{ham}}^{*}=\tilde H_{\Psi,\mathrm{ham}},
\qquad
\vec h_\Psi=0\quad\text{in}\quad \tilde H_{\Psi,\mathrm{ham}}=h_t e_t+i\vec h_\Psi .
$$

The scalar coefficient $h_t$ is the operator $H_E$. In the matrix image $\mathsf M_2(\tilde H_{\Psi,\mathrm{ham}})=H_E I_2$; the two matrix eigenvalues coincide at the operator $H_E$, and the spectrum that matters is the spectrum of $H_E$ itself. The operator is real, hence central, and commutes with every element of $\mathbb{B}$; in particular it commutes with $i$, with the spin operators and with the orbital operators.

**The material counterpart.** Multiplication by $-i$ gives the generator

$$
\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}
=-iH_E\,e_t
=i(-H_E)e_t
\in\mathbb{B}_\Phi .
$$

It has the general generator form $\tilde Q_{\Phi,\mathrm{gen}}=i\omega'_t e_t+\vec\omega_\Phi$ with $\omega'_t=-H_E$ and $\vec\omega_\Phi=0$: the scalar slot carries the operator and the three vector slots are empty. It is anti-Hermitian,

$$
\tilde Q_{\Phi,\mathrm{gen}}^{*}=-\tilde Q_{\Phi,\mathrm{gen}},
\qquad
\tfrac12\bigl(\tilde Q_{\Phi,\mathrm{gen}}+\tilde Q_{\Phi,\mathrm{gen}}^{*}\bigr)=0,
$$

and the informational reading returns the Hamiltonian:

$$
i\tilde Q_{\Phi,\mathrm{gen}}
=i(-iH_E e_t)
=H_E e_t
=\tilde H_{\Psi,\mathrm{ham}},
\qquad
-i\tilde H_{\Psi,\mathrm{ham}}
=\tilde Q_{\Phi,\mathrm{gen}} .
$$

In the matrix image $\mathsf M_2(\tilde Q_{\Phi,\mathrm{gen}})=-iH_E I_2$, anti-Hermitian.

**The two writings of one equation.** With $\theta=2\pi r'_t$ the two writings are

$$
\partial_{\theta}\Xi=\tilde Q_{\Phi,\mathrm{gen}}\Xi
\quad\text{(material)},
\qquad
i\partial_{\theta}\Xi=\tilde H_{\Psi,\mathrm{ham}}\Xi
\quad\text{(informational)} .
$$

The material writing has the anti-Hermitian generator and the informational writing has the Hermitian observable; the central $i$ between them is the switch $J(\tilde Q)=i\tilde Q$ of the correspondence. In the time coordinate $r'_t$, using $\partial_{r'_t}=2\pi\partial_{\theta}$ and $\hat H=2\pi\tilde H_{\Psi,\mathrm{ham}}$,

$$
\partial_{r'_t}\Xi
=2\pi\tilde Q_{\Phi,\mathrm{gen}}\Xi
=-2\pi iH_E\Xi
=\frac{i}{4\pi m}\Delta_\Phi\Xi-2\pi iV\Xi,
$$

$$
i\partial_{r'_t}\Xi
=2\pi\tilde H_{\Psi,\mathrm{ham}}\Xi
=\hat H\Xi
=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi .
$$

The factor $2\pi$ is $\hbar^{-1}$ and sits with the time derivative; the switch is the central $i$. Dividing the display by $i$ gives the material writing with the multiplier $-i\hat H=-2\pi iH_E=2\pi\tilde Q_{\Phi,\mathrm{gen}}$, which is anti-Hermitian. The factor $2\pi$ is a change of unit and not a second switch.

**The field.** The scalar field is the central element

$$
\Xi=\Xi\,e_t,\qquad \Xi\in\mathbb{C},\qquad \Xi^{*}=\bar{\Xi}\,e_t,
\qquad \mathrm{Sc}(\Xi e_t)=\Xi .
$$

It carries no tilde, no vector part and no sector label. The centre is $\mathbb{B}_C=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$; it has no zero divisors, so the polar word $\Xi=\varrho e^{i\theta_{\mathrm{pha}}}$ is defined at every point where $\Xi\neq0$, and the excluded set is the nodal set and not the zero-divisor cone. The density is the modulus squared,

$$
\rho=\mathrm{Sc}\bigl(\Xi^{*}\Xi\bigr)=|\Xi|^{2}=\varrho^{2}\ge0 .
$$

**The two forms.** The Hermitian and quaternionic norms of the operator are

$$
H\bigl(\tilde H_{\Psi,\mathrm{ham}}\bigr)=H_E^{2},
\qquad
N\bigl(\tilde H_{\Psi,\mathrm{ham}}\bigr)=H_E^{2},
$$

and on the material generator, since the switch reverses the quaternionic norm,

$$
H\bigl(\tilde Q_{\Phi,\mathrm{gen}}\bigr)=H_E^{2},
\qquad
N\bigl(\tilde Q_{\Phi,\mathrm{gen}}\bigr)=-H_E^{2}.
$$

The Hermitian form is the same on the two sides; the quaternionic norm changes sign under the switch, as it does for every material-informational pair. As an element of the operator algebra the generator is central, so the switch produces no zero-divisor cone; the zero-divisor cone of the element-valued case does not appear in the scalar sector.

**Why the field is central.** A Hermitian operator with a vector part maps the centre out of itself: for $\tilde H_\Psi=E e_t+i\vec w$ and $\Xi=\Xi_t e_t$,

$$
\bigl(E e_t+i\vec w\bigr)\Xi=E\Xi_t e_t+i\Xi_t\vec w ,
$$

whose vector part $i\Xi_t\vec w$ is nonzero whenever $\Xi_t\neq0$ and $\vec w\neq0$. A scalar field has no eigenvector in the centre of such an operator and no scalar dynamics. The Hamiltonian of a spin-zero system is therefore real, and the Schrödinger equation is the central case of the operator calculus.

## The Material Side: Generator, Flow, Continuity and Phase

**Anti-Hermiticity and the flow.** The generator $\tilde Q_{\Phi,\mathrm{gen}}=-iH_E e_t$ is anti-Hermitian and central. Its one-parameter group is

$$
\tilde U(\theta)
=\exp\bigl(\theta\tilde Q_{\Phi,\mathrm{gen}}\bigr)
=\exp\bigl(-i\theta H_E\bigr)
=\exp\bigl(-2\pi iH_E r'_t\bigr),
$$

and it is $*$-unitary:

$$
\tilde U^{*}\tilde U
=\exp\bigl(+i\theta H_E\bigr)\exp\bigl(-i\theta H_E\bigr)
=e_t .
$$

The element $\tilde U$ is a central phase, not a rotor: it has no vector part, and its action on the scalar field is multiplication by a unit complex number. The flow solves the material equation $\partial_{\theta}\Xi=\tilde Q_{\Phi,\mathrm{gen}}\Xi$; in $r'_t$ it solves $\partial_{r'_t}\Xi=2\pi\tilde Q_{\Phi,\mathrm{gen}}\Xi=-2\pi iH_E\Xi$. The norm $\int|\Xi|^{2}\,d^{3}r$ is preserved, and the flow is reversible.

**The continuity equation.** From the equation and its conjugate,

$$
\partial_{r'_t}\rho
=\frac{i}{4\pi m}\bigl(\Xi^{*}\Delta_\Phi\Xi-\Xi\Delta_\Phi\Xi^{*}\bigr)
=-\vec\nabla_\Phi\cdot\vec j ,
$$

with the current

$$
\vec j
=\frac{1}{4\pi m\,i}\bigl(\Xi^{*}\vec\nabla_\Phi\Xi-\Xi\vec\nabla_\Phi\Xi^{*}\bigr)
=\frac{\hbar}{2m i}\bigl(\Xi^{*}\vec\nabla_\Phi\Xi-\Xi\vec\nabla_\Phi\Xi^{*}\bigr).
$$

Here $\vec\nabla_\Phi$ is the spatial gradient of *Operator and Calculus Conventions*. The continuity equation is a real material calculation: the density is the modulus squared and the current is the ordinary scalar current. It is not the relativistic four-current of [Worked Case: The Four-Current and Quantum Continuity](worked-case-four-current-and-quantum-continuity.html); it is the non-relativistic current of the first-order scalar equation, and the two are not identified.

**Phase and phase gradient.** Write $\Xi=\varrho e^{i\theta_{\mathrm{pha}}}$ with $\varrho>0$ off the nodal set and put $S=\theta_{\mathrm{pha}}/(2\pi)$. The current is

$$
\vec j=\varrho^{2}\frac{\vec\nabla_\Phi S}{m}
=\rho\frac{\vec\nabla_\Phi S}{m},
\qquad
\vec v=\frac{\vec\nabla_\Phi S}{m}.
$$

The velocity is the phase gradient over the mass; it is irrotational away from nodes, $\vec\nabla_\Phi\times\vec v=0$, because a gradient has no curl. The phase is the action over $2\pi$, and the momentum is its gradient, $\vec p=\vec\nabla_\Phi S$.

**The polar pair.** The real and imaginary parts of the equation are the exact Madelung pair,

$$
\partial_{r'_t}S+\frac{|\vec\nabla_\Phi S|^{2}}{2m}+V+\digamma_{\mathrm{qnt}}=0,
\qquad
\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\left(\rho\frac{\vec\nabla_\Phi S}{m}\right)=0,
$$

with the quantum potential

$$
\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Delta_\Phi\varrho}{\varrho}.
$$

The first line is the Hamilton–Jacobi equation with the quantum potential; the second is the continuity equation. Both are exact off the nodal set and neither is an approximation. The pair is a material-sector calculation: it reads the density and the phase, and it contains no state on the Bloch ball and no spin.

**Plane waves.** Put

$$
\Xi=\Xi_0\,e^{i(\vec k\cdot\vec r-\omega r'_t)},
\qquad
\vec k\in\mathbb{R}^{3}.
$$

The equation gives the dispersion

$$
\omega=\frac{k^{2}}{4\pi m}+2\pi V
=2\pi\left(\frac{k^{2}}{8\pi^{2}m}+V\right)
=2\pi E,
\qquad
E=\frac{k^{2}}{8\pi^{2}m}+V=\frac{\vec p^{\,2}}{2m}+V,
$$

with the de Broglie momentum $\vec p=\vec k/(2\pi)$. The generator $\tilde Q_{\Phi,\mathrm{gen}}=-iH_E$ has the eigenvalue $-iE$ with respect to $\theta$ and the time derivative gives $-i\omega=-2\pi iE$; the reading $\tilde H_{\Psi,\mathrm{ham}}=H_E$ has the eigenvalue $E$. The current is

$$
\vec j=\rho\frac{\vec p}{m}=\rho\vec v,
\qquad
\vec v=\frac{\vec p}{m}=\frac{\vec k}{2\pi m},
$$

and the density is constant. The dispersion is a definition of the frequency and not a constraint on the field: the equation is first order in time and has no mass shell.

## The Informational Side: The Hermitian Hamiltonian and the Quantum Objects

**Spectrum.** The reading $\tilde H_{\Psi,\mathrm{ham}}=H_E e_t$ is Hermitian. On a plane wave of wave number $\vec k$ its eigenvalue is $E=k^{2}/(8\pi^{2}m)+V$; in the displayed operator $\hat H=2\pi H_E$ the eigenvalue is $2\pi E=\omega$. In a periodic box the modes are discrete and the spectrum is the set of $E_n$; for a bound system the spectrum is the set of bound-state energies, with the hydrogen example of *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case* having $E_n$ of the Coulomb problem. The Hamiltonian is central, so the spectrum is one scalar tower repeated twice in the $2\times2$ matrix image, not two split branches.

**The unitary channel.** The flow of the reading is the same unitary,

$$
\Xi\longmapsto \tilde U(\theta)\Xi
=e^{-i\theta H_E}\Xi
=e^{-2\pi iH_E r'_t}\Xi,
$$

and it preserves the inner product. In an orthonormal energy eigenbasis $\{\psi_n\}$ the transition amplitude is

$$
\langle\psi_m|\tilde U(\theta)|\psi_n\rangle
=e^{-iE_n\theta}\delta_{mn}
=e^{-2\pi iE_n r'_t}\delta_{mn},
$$

so the energy eigenstates are stationary and only the relative phases of a superposition run. The channel is reversible and its generator is the material $\tilde Q_{\Phi,\mathrm{gen}}$; the Hermitian Hamiltonian is the same generator read through the switch.

**The scalar state and the collapse of the density matrix.** The field is a scalar in the centre. Off the nodal set, its bilinear density matrix collapses to the identity,

$$
\frac{\Xi\Xi^{*}}{\mathrm{Sc}(\Xi\Xi^{*})}
=\frac{|\Xi|^{2}e_t}{|\Xi|^{2}}
=e_t,
\qquad
\partial_{r'_t}e_t=0 .
$$

The von Neumann equation of the element-valued writing is therefore an identity, and the purity and linear entropy of W1 are not defined on this carrier. The scalar field is one amplitude with no spin or vector part; the density matrix has nothing to carry. This is not a defect: it is the statement that the spin-zero case has no Bloch ball.

**Born weights of position and energy.** The position Born weight is the density

$$
p(A)=\int_{A}\rho(\vec r,r'_t)\,d^{3}r
=\int_{A}|\Xi(\vec r,r'_t)|^{2}\,d^{3}r ,
$$

with $\rho\ge0$ and total weight one on a normalized field. For a superposition of orthonormal energy eigenstates,

$$
\Xi=\sum_n c_n\psi_n,
\qquad
\sum_n|c_n|^{2}=1,
$$

the outcome $E_n$ has Born weight $p_n=|c_n|^{2}$, and the expectation is

$$
\langle H_E\rangle
=\sum_n |c_n|^{2}E_n
=\frac{\int\Xi^{*}H_E\Xi\,d^{3}r}{\int\Xi^{*}\Xi\,d^{3}r},
\qquad
\langle\hat H\rangle
=2\pi\langle H_E\rangle .
$$

For a continuous momentum mode the weights are the momentum density $|\tilde\Xi(\vec k)|^{2}$ in the corresponding normalized measure. The Born weights are genuine quantum probabilities; they are not the material current and they are not the scalar field's amplitude itself.

**The probability current.** The current is also a quantum object: the continuity equation $\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec j=0$ is the local conservation of the position Born weight. On a plane wave it is $\vec j=\rho\vec p/m$, the probability flux of the momentum $\vec p=\vec k/(2\pi)$. The current is real and positive along $\vec p$; its sign reverses with the momentum.

**The central switch.** The informational equation is $i\partial_{\theta}\Xi=\tilde H_{\Psi,\mathrm{ham}}\Xi$; multiplying the material equation by $i$ gives it, and the factor is the switch $J(\tilde Q)=i\tilde Q$. In the display $i\partial_{r'_t}\Xi=\hat H\Xi$, the $i$ is the same switch and the $2\pi$ in $\hat H=2\pi\tilde H_{\Psi,\mathrm{ham}}$ is $\hbar^{-1}$. The two statements are one: the material generator is the anti-Hermitian half, the Hermitian Hamiltonian is its reading, and the central $i$ is the factor between them.

## Two Explicit Cases

**A single plane wave (the $3$-$4$-$5$ instance).** Take $m=1$, $V=0$ and

$$
\vec k=2\pi\bigl(3\vec e_x+4\vec e_y\bigr)
\qquad
\bigl(|\vec k|=2\pi\cdot5\bigr).
$$

Then

$$
\vec p=\frac{\vec k}{2\pi}=3\vec e_x+4\vec e_y,
\qquad
\vec p^{\,2}=25,
\qquad
E=\frac{\vec p^{\,2}}{2m}=\frac{25}{2},
\qquad
\omega=2\pi E=25\pi .
$$

The field $\Xi=\Xi_0 e^{i(\vec k\cdot\vec r-\omega r'_t)}$ has constant density $\rho=|\Xi_0|^{2}$ and current

$$
\vec j=\rho\frac{\vec p}{m}
=\rho\bigl(3\vec e_x+4\vec e_y\bigr),
$$

with $\vec v=(3,4,0)$. The material generator has the eigenvalue $-iE=-i\,25/2$ with respect to $\theta$ and the time derivative has $-i\omega=-i25\pi$; the reading has the eigenvalue $E=25/2$; the displayed operator $\hat H$ has the eigenvalue $25\pi$. The continuity equation is satisfied with $\partial_{r'_t}\rho=0$ and $\vec\nabla_\Phi\cdot\vec j=0$, and the norm is conserved.

**A two-mode superposition.** Work on the unit periodic box $x\in[0,1)$ with $m=1$, $V=0$ and the orthonormal modes

$$
\psi_n(x)=e^{i2\pi n x}\qquad(n=1,2),
$$

so that $\vec p_n=n\vec e_x$ and $E_n=n^{2}/2$. Thus $E_1=1/2$, $E_2=2$, $\omega_1=\pi$, $\omega_2=4\pi$, and the displayed eigenvalues are $\hat H_1=\pi$, $\hat H_2=4\pi$. Take

$$
\Xi=\sqrt{0.7}\,e^{i(2\pi x-\pi r'_t)}
+\sqrt{0.3}\,e^{i(4\pi x-4\pi r'_t)} .
$$

The density is

$$
\rho=|\Xi|^{2}
=1+2\sqrt{0.7\cdot0.3}\,\cos\bigl(2\pi x-3\pi r'_t\bigr)
=1+0.9165\ldots\,\cos\bigl(2\pi x-3\pi r'_t\bigr),
$$

so the norm over the box is one for every time. The energy Born weights are $p_1=0.7$ and $p_2=0.3$; the energy expectation is

$$
\langle H_E\rangle
=0.7\left(\frac12\right)+0.3(2)
=0.95,
\qquad
\langle\hat H\rangle
=2\pi(0.95)=1.9\pi .
$$

The box-averaged current is

$$
\overline{\vec j}
=0.7\frac{\vec p_1}{m}+0.3\frac{\vec p_2}{m}
=0.7(1)+0.3(2)
=1.3
$$

along $\vec e_x$. The relative phase runs at $\Delta\omega=\omega_2-\omega_1=3\pi$; the continuity equation holds locally, and the position Born weight oscillates with the interference term while the total weight stays one. The two-mode state has coherence between energy modes; that coherence is carried by the relative phase and is visible in the density and current, not by a Bloch vector, which the scalar field does not have.

## Checks

1. **Sector membership and anti-Hermiticity.** $\tilde H_{\Psi,\mathrm{ham}}^{*}=\tilde H_{\Psi,\mathrm{ham}}$; $\tilde Q_{\Phi,\mathrm{gen}}^{*}=-\tilde Q_{\Phi,\mathrm{gen}}$; $\tilde H_{\Psi,\mathrm{ham}}$ is central, $\vec h_\Psi=0$; $\tilde Q_{\Phi,\mathrm{gen}}=i\omega'_t e_t+\vec\omega_\Phi$ with $\omega'_t=-H_E$ and $\vec\omega_\Phi=0$.
2. **Reading returns.** $i\tilde Q_{\Phi,\mathrm{gen}}=\tilde H_{\Psi,\mathrm{ham}}$; $-i\tilde H_{\Psi,\mathrm{ham}}=\tilde Q_{\Phi,\mathrm{gen}}$; $i^{2}=-1$. The switch is the central quarter turn, not a new element.
3. **Two writings.** With $\theta=2\pi r'_t$, $\partial_{\theta}\Xi=\tilde Q_{\Phi,\mathrm{gen}}\Xi$ and $i\partial_{\theta}\Xi=\tilde H_{\Psi,\mathrm{ham}}\Xi$; in $r'_t$, $\partial_{r'_t}\Xi=2\pi\tilde Q_{\Phi,\mathrm{gen}}\Xi=-2\pi iH_E\Xi$ and $i\partial_{r'_t}\Xi=\hat H\Xi=2\pi\tilde H_{\Psi,\mathrm{ham}}\Xi$. The $2\pi$ is $\hbar^{-1}$ and the $i$ is the switch.
4. **Unitarity and norm.** $\tilde U(\theta)=\exp(\theta\tilde Q_{\Phi,\mathrm{gen}})=\exp(-i\theta H_E)$; $\tilde U^{*}\tilde U=e_t$; the norm $\int|\Xi|^{2}d^{3}r$ is conserved; the flow is reversible and central.
5. **Continuity.** $\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec j=0$ with $\rho=|\Xi|^{2}$ and $\vec j=(\Xi^{*}\vec\nabla_\Phi\Xi-\Xi\vec\nabla_\Phi\Xi^{*})/(4\pi mi)$; the current is real; $\vec j=\rho\vec\nabla_\Phi S/m$, $\vec v=\vec\nabla_\Phi S/m$.
6. **Dispersion.** For a plane wave, $\omega=k^{2}/(4\pi m)+2\pi V=2\pi E$, $E=k^{2}/(8\pi^{2}m)+V=\vec p^{\,2}/(2m)+V$ with $\vec p=\vec k/(2\pi)$; the material generator eigenvalue is $-iE$ (in $\theta$) or $-i\omega$ (in $r'_t$); the reading eigenvalue is $E$ (or $\hat H$ eigenvalue $2\pi E$).
7. **Spectrum and matrix image.** $\mathsf M_2(\tilde H_{\Psi,\mathrm{ham}})=H_E I_2$, $\mathsf M_2(\tilde Q_{\Phi,\mathrm{gen}})=-iH_E I_2$; the scalar sector has no split branches; the Hamiltonian spectrum is the spectrum of $H_E$.
8. **Born weights and expectation.** For $\Xi=\sum_n c_n\psi_n$, $\sum|c_n|^{2}=1$, $p_n=|c_n|^{2}$, $\langle H_E\rangle=\sum p_n E_n$; for the two-mode instance $p_1=0.7$, $p_2=0.3$, $\langle H_E\rangle=0.95$, $\langle\hat H\rangle=1.9\pi$. Position weight $\int_A|\Xi|^{2}d^{3}r$ is non-negative and sums to one.
9. **Density matrix collapse.** $\Xi\Xi^{*}/\mathrm{Sc}(\Xi\Xi^{*})=e_t$; $\partial_{r'_t}e_t=0$; there is no Bloch vector, no purity and no linear entropy on the scalar carrier. The case is a scalar degeneration, not a two-component state.
10. **Numerical current and norm.** For the single plane wave with $\vec p=(3,4,0)$ and $\rho=1$, $\vec j=(3,4,0)$ and $E=25/2$; for the two-mode superposition the box norm is one at all sampled times, the average current is $1.3$, and the continuity residual is below $10^{-8}$ in a grid check.
11. **Central $i$.** The $i$ in $i\partial_t\Xi=\hat H\Xi$ is the switch: $i\tilde Q_{\Phi,\mathrm{gen}}=\tilde H_{\Psi,\mathrm{ham}}$. The $2\pi$ in $\hat H=2\pi\tilde H_{\Psi,\mathrm{ham}}$ is $\hbar^{-1}$, not part of the switch.

## What the Case Does Not Say

The case does not derive quantum mechanics from the biquaternion algebra. The equation is the ordinary scalar Schrödinger equation; the algebra's contribution is the placement of the real operator in the Hermitian sector, the anti-Hermitian generator in the material sector, and the identification of the central $i$ with the switch. The potential $V$, the mass $m$ and the potential's parameters are supplied from outside; the algebra does not fix them.

The field is central and carries no sector label. The Bloch-ball state, the purity, the linear entropy and the Bloch vector of the two-component articles are absent; the density matrix collapses to $e_t$ and the von Neumann equation is an identity. A non-central Hermitian operator has no scalar eigenvector in the centre; the case therefore does not treat spin-dependent potentials or a two-component Dirac or Pauli field.

The equation is first order in time and has no mass shell. The dispersion $\omega=2\pi E$ defines the frequency; it does not constrain the field. The case does not claim that this equation is the exact non-relativistic limit of the biquaternionic Dirac equation, nor does it replace the relativistic scalar equation; those questions belong to the companion articles.

The current is the non-relativistic scalar current, not the four-current of W7. The case does not identify the density $\rho$ with the temporal slot of a conserved four-vector, and it does not derive a Lorentz-covariant probability current. No new common-element row is introduced; the Hamiltonian row and the generator row are those of the correspondence list.

## Why the Switch Is Displayed Here and Not in the Relativistic Equations

**The displayed switch needs a first-order time evolution with one Hermitian generator.** The equation

$$
i\,\partial_{\theta}\Xi=\tilde H_{\Psi,\mathrm{ham}}\Xi,
\qquad
\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}},
\qquad
\partial_{\theta}\Xi=\tilde Q_{\Phi,\mathrm{gen}}\Xi
$$

has the central $i$ as a literal factor between the anti-Hermitian generator and the Hermitian Hamiltonian. The Schrödinger equation is written in exactly this form from the first line: it is first order in time, so the time derivative is the flow parameter, and its generator is a single Hermitian operator. The spatial and coding content sits in the potential and the Laplacian; the time evolution is one Hermitian operator acting on one scalar. This is why the switch is displayed rather than hidden.

**Klein–Gordon.** The free equation is

$$
\left(\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0,
\qquad
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial {r'_t}^{2}.
$$

The operator $\Box_\Phi$ is central and real, and no central $i$ appears in front of the time derivative: the equation is second order in time and has both positive- and negative-frequency branches. It is not a single first-order flow, so there is no single Hermitian Hamiltonian opposite an anti-Hermitian generator. The $i$ that does appear sits in the time leg of the covariant gradient — in the material grading $\tilde\nabla_\Phi=-i e_t\,\partial_{r'_t}+\sum_k\vec e_k\,\partial_{r_k}$, while the free-field articles write the same time leg as $\partial_{R_t}$ with $R_t=i r'_t$ — and in the mode phase. Applying the sector split to this equation gives two $i$-related copies of the same second-order equation, not a particle–antiparticle pair and not a displayed switch; *The Free Klein–Gordon Equation in Biquaternionic Form* states that the doubling the equation requires is not $\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$.

**Dirac.** The free biquaternion Dirac equation is the chiral pair

$$
\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\,\tilde\Xi_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\,\tilde\Xi_{R}.
$$

It is first order, but it is not one equation for one scalar with one Hermitian generator: it relates two components, the mass is a real central coefficient, and the central $i$ is again carried by the time leg of $\tilde\nabla_\Phi$ and by the plane-wave phase. To write it as $i\partial_{r'_t}\psi=H_{\mathrm D}\psi$ one must split space from time, select a frame or a representation, and put the result into a matrix or operator array. That Hamiltonian form is legitimate, but the $i$ in it is not displayed as the factor of a single scalar equation; the covariant pair has already absorbed the $i$ into the gradient, and the mass relates components rather than carrying the reading switch. The field is a two-component object, not a central scalar.

**Proca.** The free equation is

$$
\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\,\tilde A_{\Phi},
\qquad
\tilde F=\mathrm{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_{\Phi}\right),
$$

with $\tilde A_{\Phi}\in\mathbb{B}_\Phi$ and $\tilde F$ a pure vector. The potential already lies in the material sector, the equation is homogeneous with real coefficients, and the mass term multiplies the potential itself. The Hermitian reading $i\tilde A_{\Phi}$ is not the dynamical variable of this equation, and there is no displayed $i\partial_{r'_t}=\hat H$ form. Again the central $i$ is in the time leg of the covariant gradient; the switch appears only when the potential is read into the Hermitian sector, not as a factor of the field equation.

**The common reason.** The relativistic equations are Lorentz-covariant field equations: the central $i$ belongs to the time leg of $\tilde\nabla_\Phi$ and to the plane-wave phase, and the equations are second order in time (Klein–Gordon, Proca) or a two-component first-order pair (Dirac). None of them is a single first-order time evolution on a central scalar with a single Hermitian Hamiltonian. The Schrödinger equation is not Lorentz-covariant in that way: it singles out time, makes the time derivative first order, and therefore leaves the central $i$ standing in front of the derivative as the switch between the anti-Hermitian generator and the Hermitian observable. The switch is present in the relativistic equations as well, but it is carried by the covariant gradient and by the mass coupling. The switch is still there, but it is structural rather than displayed. The apparent difference is a difference of form and not a difference of algebra.

**The two occurrences of $i$.** The $i$ in the time leg of $\tilde\nabla_\Phi$ and the $i$ of the switch are the same central scalar, but they do different jobs in the equation: the first encodes the Minkowski time leg, with the time derivative multiplied by $-i e_t$ and the spatial derivative legs by $\vec e_k$, and the second is the factor between an anti-Hermitian generator and a Hermitian Hamiltonian. In the Schrödinger equation the time derivative has been separated from the spatial gradient, so the switch is exposed; in the covariant equations the two are packaged together in $\tilde\nabla_\Phi$. The companion articles are *The Free Klein–Gordon Equation in Biquaternionic Form*, *The Free Dirac Equation in Biquaternionic Form* and *The Free Proca Equation in Biquaternionic Form*.

## Summary

The pair is the Hermitian energy Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=H_E e_t$ and its material generator $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}=-iH_E e_t$, with $H_E=-\frac{1}{8\pi^{2}m}\Delta_\Phi+V$ and the displayed operator $\hat H=2\pi H_E=-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$. The material writing is $\partial_{\theta}\Xi=\tilde Q_{\Phi,\mathrm{gen}}\Xi$ (equivalently $\partial_{r'_t}\Xi=-2\pi iH_E\Xi$); its flow $\tilde U=\exp(\theta\tilde Q_{\Phi,\mathrm{gen}})=\exp(-2\pi iH_E r'_t)$ is $*$-unitary, preserves the norm and satisfies the continuity equation $\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec j=0$ with $\rho=|\Xi|^{2}$ and $\vec j=\rho\vec\nabla_\Phi S/m$. The informational writing is $i\partial_{\theta}\Xi=\tilde H_{\Psi,\mathrm{ham}}\Xi$ (equivalently $i\partial_{r'_t}\Xi=\hat H\Xi$); the reading has the spectrum $E=k^{2}/(8\pi^{2}m)+V$ (or $2\pi E$ for $\hat H$), the unitary channel, the Born weights $p_n=|c_n|^{2}$ and the position density $p(A)=\int_A|\Xi|^{2}d^{3}r$, the expectation $\langle H_E\rangle=\sum p_nE_n$, and the current. The central $i$ in the equation is the switch, $i\tilde Q_{\Phi,\mathrm{gen}}=\tilde H_{\Psi,\mathrm{ham}}$; the factor $2\pi$ is $\hbar^{-1}$. The field is central and scalar; the Bloch ball, purity and linear entropy do not apply, and the density matrix collapses to $e_t$. The material sector carries the generator, the flow, the phase gradient and the current; the informational sector carries the Hamiltonian, its spectrum, the unitary channel, the Born weights and the expectation.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Xi=\Xi e_t\in\mathbb{B}_{C}$ | scalar field, one complex number at each point; no tilde, no vector part |
| $H_E=-\frac{1}{8\pi^{2}m}\Delta_\Phi+V$ | energy Hamiltonian; real, central; plane-wave eigenvalue $E$ |
| $\hat H=2\pi H_E=-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ | displayed scalar Schrödinger operator; plane-wave eigenvalue $2\pi E$ |
| $\tilde H_{\Psi,\mathrm{ham}}=H_E e_t\in\mathbb{B}_\Psi$ | informational Hamiltonian; Hermitian, central |
| $\tilde Q_{\Phi,\mathrm{gen}}=-i\tilde H_{\Psi,\mathrm{ham}}=-iH_E e_t\in\mathbb{B}_\Phi$ | material generator; anti-Hermitian, central |
| $\theta=2\pi r'_t$ | flow parameter; $\partial_{r'_t}=2\pi\partial_{\theta}$ |
| $\theta_{\mathrm{evo}}=E\theta=2\pi E r'_t$ | phase angle of a plane-wave mode of energy $E$ |
| $\tilde U(\theta)=\exp(\theta\tilde Q_{\Phi,\mathrm{gen}})=\exp(-2\pi iH_E r'_t)$ | $*$-unitary flow; central phase |
| $\Delta_\Phi=\sum_k\partial^{2}_{r_k}$ | spatial Laplacian |
| $\rho=|\Xi|^{2}=\mathrm{Sc}(\Xi^{*}\Xi)$ | scalar density; position Born weight |
| $\vec j=\frac{1}{4\pi m i}(\Xi^{*}\vec\nabla_\Phi\Xi-\Xi\vec\nabla_\Phi\Xi^{*})=\rho\frac{\vec\nabla_\Phi S}{m}$ | scalar probability current |
| $\Xi=\varrho e^{i\theta_{\mathrm{pha}}}$, $S=\theta_{\mathrm{pha}}/(2\pi)$ | polar word; amplitude and action |
| $\digamma_{\mathrm{qnt}}=-\frac{\Delta_\Phi\varrho}{8\pi^{2}m\varrho}$ | quantum potential of the Madelung pair |
| $\vec p=\vec k/(2\pi)$ | de Broglie momentum |
| $E=\frac{\vec p^{\,2}}{2m}+V=\frac{k^{2}}{8\pi^{2}m}+V$ | energy of a plane wave |
| $\omega=2\pi E$ | frequency; phase rate |
| $p_n=|c_n|^{2}$ | Born weight of the energy outcome $E_n$ in $\Xi=\sum c_n\psi_n$ |
| $\langle H_E\rangle=\sum|c_n|^{2}E_n$ | energy expectation |
| $\hat H=2\pi\tilde H_{\Psi,\mathrm{ham}}$ | the displayed operator is $2\pi$ times the Hamiltonian; $2\pi=\hbar^{-1}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) states the reading, the generator role and the central $i$ of the Schrödinger equation; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the Hamiltonian and the generator in the two lists.

In *Biquaternion Universe Informational Quantum Physics*. [The Schrödinger Equation in Biquaternionic Form](the-schrodinger-equation-in-biquaternionic-form.html) gives the scalar equation, the central field and the sector of the operator; [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html) gives the polar word, the Madelung pair, the current and the dispersion; [The Lagrangian and the Schrödinger Equation](the-lagrangian-and-the-schrodinger-equation.html) gives the action and the phase rotation; [Quantum Physics in Biquaternionic Form](quantum-physics-in-biquaternionic-form.html) gives the unitary flow and the Hamiltonian in the quantum sector; [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) fixes the state, the Born weight and the Hermitian pairing; [Norm and Pairing Conventions](norm-and-pairing-conventions.html) fixes $N$, $H$ and the matrix image; [The Fourier Transform and the Schrödinger Equation in Biquaternionic Form](the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-form.html) gives the momentum representation; [The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case](the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html) gives the bound-state spectrum; [The Schrödinger Equation in the Non-Quantum Limit](the-schrodinger-equation-in-the-non-quantum-limit.html) gives the Hamilton–Jacobi and transport limits; [Energy and Information: Four Conservation Laws from One Identity](energy-and-information-four-conservation-laws-from-one-identity.html) records the factor $i$ that makes a real scalar a frequency.

In the worked-case series. [Worked Case: The State, Purity and the Null Pure-State Four-Vector](worked-case-state-purity-and-the-null-pure-state-four-vector.html) gives the Bloch-ball state that the scalar field does not carry; [Worked Case: The Four-Current and Quantum Continuity](worked-case-four-current-and-quantum-continuity.html) gives the relativistic four-current that the scalar Schrödinger current is not; [Worked Case: The Wave Number and the Plane-Wave Momentum Eigenvalue](worked-case-wave-number-and-the-plane-wave-momentum-eigenvalue.html) gives the plane-wave momentum eigenvalue used in the dispersion.
