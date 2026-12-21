# __Exercise: Spin Precession in a Magnetic Field__

----> <a href="../articles_physics_simplified/exercise-spin-precession-in-a-magnetic-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article is one of a series of worked exercises that illustrate quantum physics in two parallel presentations: the standard Hilbert-space formulation, and the biquaternion formulation developed in the companion articles. The goal is not to derive new physics, but to give the reader a concrete, computationally explicit demonstration of the correspondence between the two formalisms.

Each exercise in the series is solved twice: first in the standard way, then in the biquaternion way. The results agree, as they must: the two formulations are the same mathematics in different notation. To keep the two solutions strictly parallel, each is presented in the same steps, and the final result is stated in the same form.

The first exercise treated the Born rule and the measurement of spin along an arbitrary direction. This second exercise treats dynamics: the time evolution of a spin state under a time-independent Hamiltonian.


## The Exercise

A spin-$\tfrac{1}{2}$ particle is prepared in the spin-up state along the $x$-axis, and is then placed in a uniform magnetic field

$$
\vec B = B_0\,\vec u_z
$$

pointing along the $z$-axis. The magnetic moment of the particle is $\vec\mu = \gamma\vec S$, where $\gamma$ is the gyromagnetic ratio and $\vec S$ is the spin operator. What is the expectation value of the spin along the $x$-axis as a function of time?

This is the classic Larmor precession exercise. It exercises the Hamiltonian, the evolution operator, and the time-dependent expectation value, in a setting where the answer is a simple harmonic function of time.

## Solution in the Standard Formulation

### Step 1: The state

The spin-up amplitude along the $x$-axis is the eigenvalue-$+1$ eigenvector of the Pauli matrix $\sigma_1$; the pure state is its rank-one idempotent $\tilde\Pi_{\mathrm{id},+x}=v_{+x}v_{+x}^{\dagger}/(v_{+x}^{\dagger}v_{+x})$:

$$
v_{+x} = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}.
$$

### Step 2: The Hamiltonian

The Hamiltonian of a magnetic moment $\vec\mu = \gamma\vec S$ in a magnetic field $\vec B = B_0\vec u_z$ is

$$
H = -\vec\mu\cdot\vec B = -\gamma B_0 S_z = -\frac{f_{\mathrm{frq},L}}{2}\sigma_3,
$$

where

$$
\omega_L = \gamma B_0
$$

is the Larmor frequency and $S_z =\frac{1}{4\pi}\sigma_3$.

### Step 3: The evolution

The evolution operator is

$$
T(r'_t) = \exp(-i\theta_{\mathrm{evo}}\sigma_3/2) = \exp(\,i\omega_L r'_t\sigma_3/2) = \begin{pmatrix} \exp(i\theta_{\mathrm{spp}}) & 0 \\ 0 & \exp(-i\theta_{\mathrm{spp}}) \end{pmatrix},
\qquad \theta_{\mathrm{pwt}}:=\omega_L r'_t,\quad \theta_{\mathrm{spp}}:=\frac{\theta_{\mathrm{pwt}}}{2},\quad \theta_{\mathrm{evo}}:=-\theta_{\mathrm{pwt}} .
$$

The evolved state is

$$
v_{\tilde{Ξ}}(r'_t) = T(r'_t)\,v_{+x} = \frac{1}{\sqrt{2}}\begin{pmatrix} \exp(i\theta_{\mathrm{spp}}) \\ \exp(-i\theta_{\mathrm{spp}}) \end{pmatrix}.

$$

The angle is $\theta_{\mathrm{pwt}}=\omega_L r'_t$: a real frequency times a real interval, so the angle is real and dimensionless. The half-angle $\theta_{\mathrm{spp}}=\theta_{\mathrm{pwt}}/2$ is the angle the spinor carries. It is real for the same reason, and the divisor is the fixed number two.

### Step 4: The expectation value

The expectation value of $S_x =\frac{1}{4\pi}\sigma_1$ in the pure state $\tilde\Pi_{\tilde{Ξ}}(r'_t)$ is

$$
\langle S_x\rangle(r'_t) = \frac{v_{\tilde{Ξ}}(r'_t)^{\dagger}S_x v_{\tilde{Ξ}}(r'_t)}{v_{\tilde{Ξ}}(r'_t)^{\dagger}v_{\tilde{Ξ}}(r'_t)}.
$$

Computing the matrix element,

$$
\frac{v_{\tilde{Ξ}}(r'_t)^{\dagger}\sigma_1 v_{\tilde{Ξ}}(r'_t)}{v_{\tilde{Ξ}}(r'_t)^{\dagger}v_{\tilde{Ξ}}(r'_t)} = \frac{1}{2}\left(\exp(-i\theta_{\mathrm{spp}}) \cdot \exp(-i\theta_{\mathrm{spp}}) + \exp(i\theta_{\mathrm{spp}}) \cdot \exp(i\theta_{\mathrm{spp}})\right) = \frac{1}{2}\left(\exp(-i\theta_{\mathrm{pwt}}) + \exp(i\theta_{\mathrm{pwt}})\right) = \cos(\omega_L r'_t).
$$

Therefore

$$
\langle  S_x\rangle(r'_t) =\frac{1}{4\pi}\cos(\omega_L r'_t).
$$

## Solution in the Biquaternion Formulation

### Step 1: The State (Biquaternion)

In the biquaternion framework, a pure spin state is an **idempotent** of the Hermitian subspace $\mathbb{B}_{\Psi}$, of the form

$$
\tilde Q_{\mathrm{id}}(\vec u_m) = \tfrac{1}{2}\left(e_t + i\vec u_m\right),
$$

where $\vec u_m$ is a unit pure real quaternion. The spin-up state along $x$ corresponds to $\vec u_m = \vec e_x$, giving

$$
\tilde\Pi_{\mathrm{id},x} = \tfrac{1}{2}\left(e_t + i \vec e_x\right).
$$

### Step 2: The Hamiltonian (Biquaternion)

The spin observable along $z$ is $\tilde{S}_{\Psi,z} =\frac{1}{4\pi}\,i \vec e_z$. The Hamiltonian is therefore the Hermitian element of $\mathbb{B}_{\Psi}$

$$
\tilde H_{\Psi,\mathrm{ham}} = -\gamma B_0 \tilde{S}_{\Psi,z} = -\frac{f_{\mathrm{frq},L}}{2}\,i \vec e_z,
$$

with $\omega_L = \gamma B_0$.

### Step 3: The Evolution (Biquaternion)

The evolution operator is the unit-norm biquaternion

$$
\tilde{U}(r'_t) = \exp\!\left(-2\pi\,i\,Hr'_{t}\right) = \exp\!\left(-\frac{\omega_L r'_t}{2}\,\vec e_z\right) = \cos\!\left(\frac{\omega_L r'_t}{2}\right)e_t - \sin\!\left(\frac{\omega_L r'_t}{2}\right)\vec e_z,
$$

where we have used the identity $\exp(\theta\,\vec e_z) = \cos\theta\,e_t + \sin\theta\,\vec e_z$, which follows from $\vec e_z^2 = -e_t$, and set $\theta = -\omega_L r'_t/2$.

The evolved state is

$$
\tilde{Ϛ}_{\Psi}(r'_t) = \tilde{U}(r'_t)\,\tilde\Pi_{\mathrm{id},x}\,\tilde{U}(r'_t)^{*}.
$$

Computing the product, using $\tilde{U}(r'_t)^{*} = \tilde{U}^{\natural}(r'_t) = \cos(\omega_L r'_t/2)\,e_t + \sin(\omega_L r'_t/2)\,\vec e_z$ (since $\tilde{U}$ is a real quaternion), gives

$$
\tilde{Ϛ}_{\Psi}(r'_t) = \tfrac{1}{2}\left(e_t + i\cos(\omega_L r'_t)\,\vec e_x - i\sin(\omega_L r'_t)\,\vec e_y\right).
$$

### Step 4: The Expectation Value (Biquaternion)

The expectation value of the spin along $x$ is given by the normalised Hermitian form

$$
\langle\tilde{S}_{\Psi,x}\rangle(r'_t) = \frac{\langle\tilde{Ϛ}_{\Psi}(r'_t),\tilde{S}_{\Psi,x}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi}(r'_t),e_t\rangle_{*}}
= \frac{\mathrm{Sc}\bigl(\tilde{Ϛ}_{\Psi}(r'_t)\,\tilde{S}_{\Psi,x}^{*}\bigr)}{\mathrm{Sc}\bigl(\tilde{Ϛ}_{\Psi}(r'_t)\bigr)}
= 2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}(r'_t)\,\tilde{S}_{\Psi,x}\right),
$$


$$
\tilde{Ϛ}_{\Psi}(r'_t)\,\tilde{S}_{\Psi,x} =\frac{1}{8\pi}\left(i \vec e_x + \cos(\omega_L r'_t)\,e_t - \sin(\omega_L r'_t)\,\vec e_z\right),
$$

the scalar part is $\frac{1}{8\pi}\cos(\omega_L r'_t)$. Applying the Hermitian form, with the trace reading last,

$$
\boxed{\;\langle\tilde{S}_{\Psi,x}\rangle(r'_t) =\frac{1}{4\pi}\cos(\omega_L r'_t)\;}.
$$

## Limiting Cases

Both formulations give the same result, and both give the same limits:

- $r'_t = 0$ (initial time): $\langle  S_x\rangle  =\frac{1}{4\pi}$, as expected since the state is spin-up along $x$.
- $\omega_L r'_t = \pi/2$ (quarter period): $\langle S_x\rangle = 0$.
- $\omega_L r'_t = \pi$ (half period): $\langle  S_x\rangle  = -\frac{1}{4\pi}$, the state has precessed to spin-down along $x$.
- $\omega_L r'_t = 2\pi$ (full period): $\langle  S_x\rangle  =\frac{1}{4\pi}$, the state has returned to its initial orientation.

The spin precesses in the $xy$-plane with angular frequency $\omega_L$, as expected for Larmor precession.

## What the Biquaternion Solution Illustrates

1. The Hamiltonian is a Hermitian element of $\mathbb{B}_{\Psi}$. The observable $\tilde{S}_{\Psi,z} =\frac{1}{4\pi}i \vec e_z$ is an element of $\mathbb{B}_{\Psi}$, and the Hamiltonian $\tilde H_{\Psi,\mathrm{ham}} = -\gamma B_0 \tilde{S}_{\Psi,z}$ inherits this property. The Hamiltonian is a Hermitian element of the same subspace as the observables and the states.

2. The evolution operator is a unit-norm biquaternion. The exponential $\tilde{U}(r'_t) = \exp(-i\theta_{\mathrm{evo}}\sigma_3/2)$ is a unit-norm element of $\mathbb{B}$, lying in the real quaternion subspace $\mathbb{H}_\mathbb{B}$ for this particular Hamiltonian (because $\tilde H_{\Psi,\mathrm{ham}}$ is proportional to $i \vec e_z$, and the exponential of $\vec e_z$ is a real quaternion). The evolution is a rotor in the sense of geometric algebra.

The angle is $\theta_{\mathrm{evo}}=-\omega_L r'_t$. It is real because a real frequency and a real interval form it, and it is dimensionless because a frequency times a length is a number. The minus sign records the sign of the Hamiltonian, $-\frac{f_{\mathrm{frq},L}}{2}i\vec e_z$; the generator $\sigma_3/2$ is dimensionless, so it adds no dimension to the exponent.

3. The state evolves by rotor conjugation. The evolved state is $\tilde{Ϛ}_{\Psi}(r'_t) = \tilde Q(r'_t)\tilde{Ϛ}_{\Psi}(0)\tilde Q(r'_t)^{*}$. This is the standard form of the von Neumann evolution, expressed as a rotor conjugation on the algebra. The evolution is automatically $*$-unitary: $\tilde Q\tilde Q^{*} = e_t$ is preserved by the exponential form.

4. The precession is a rotation of the Bloch vector. The evolved state has the form $\tilde{Ϛ}_{\Psi}(r'_t) = \frac{1}{2}(e_t + i\vec s_{\Psi}(r'_t))$ with

$$
\boxed{\;\vec s_{\Psi}(r'_t) = \cos(\omega_L r'_t)\,\vec e_x - \sin(\omega_L r'_t)\,\vec e_y\;}.
$$

This is a unit vector rotating in the $xy$-plane with angular frequency $\omega_L$. The Bloch vector precesses about the $z$-axis, which is the direction of the magnetic field. The precession is the algebraic content of Larmor precession.

5. The expectation value is the normalised Hermitian form, read through the trace last. As in Exercise: Measuring Spin Along an Arbitrary Direction, the expectation value is

$$
\langle\tilde{S}_{\Psi,x}\rangle(r'_t) = \frac{\langle\tilde{Ϛ}_{\Psi}(r'_t),\tilde{S}_{\Psi,x}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi}(r'_t),e_t\rangle_{*}} = 2\,\mathrm{Sc}\!\left(\tilde{Ϛ}_{\Psi}(r'_t)\,\tilde{S}_{\Psi,x}\right),
$$

whose scalar-part reading is $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}(r'_t)\tilde{S}_{\Psi,x})$, the same Hermitian form that gives the Born probabilities. Both the Born rule and the expectation values of observables are instances of the same Hermitian form on $\mathbb{B}_{\Psi}$.

**6. The result agrees with the standard formulation.** This is not surprising, because the two formulations are the same mathematics in different notation: $\mathbb{B} \cong M_2(\mathbb{C})$, and the biquaternion evolution $\tilde{U}(r'_t) = \exp(-i\theta_{\mathrm{evo}}\sigma_3/2)$ corresponds exactly to the standard matrix evolution $T(r'_t) = \exp(-i\theta_{\mathrm{evo}}\sigma_3/2)$ under the isomorphism. But seeing the same result emerge from the algebra is a useful sanity check on the framework, and it illustrates the structural claim of the companion articles: **the dynamics of a qubit is contained in the Hermitian subspace $\mathbb{B}_{\Psi}$, with the evolution given by rotor conjugation by a unit-norm biquaternion.**

## Comparison with Exercise: Measuring Spin Along an Arbitrary Direction

| | Measuring Spin Along an Arbitrary Direction | Spin Precession in a Magnetic Field |
|---|---|---|
| Physical process | Measurement | Time evolution |
| Structural object | Idempotent (state) + idempotent (projector) | Idempotent (state) + $*$-unitary (evolution) |
| Rule used | Trace reading at normalisation (Born rule) | Pairing formula (expectation value) |
| Result | $\cos^2(\theta/2)$ | $(\frac{1}{4\pi})\cos(\omega_L r'_t)$ |

These two exercises illustrate the two fundamental operations of the quantum formalism: measurement (Exercise: Measuring Spin Along an Arbitrary Direction) and evolution (Exercise: Spin Precession in a Magnetic Field). In both cases, the biquaternion framework expresses the operation as an algebraic manipulation of the elements of $\mathbb{B}_{\Psi}$ and $\mathbb{H}_\mathbb{B}$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the magnetic field, and the projection read is the precession angle.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

We have solved a second exercise in quantum physics — the Larmor precession of a spin in a magnetic field — in two parallel presentations.

In the standard formulation, the solution proceeds through ket vectors, Pauli matrices, the Hamiltonian, the evolution operator, and the expectation value, giving $\langle  S_x\rangle(r'_t) =\frac{1}{4\pi}\cos(\omega_L r'_t)$.

In the biquaternion formulation, the solution proceeds through the idempotent $\tilde\Pi_{\mathrm{id},x}$, the Hermitian Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}$, the unit-norm evolution biquaternion $\tilde{U}(r'_t)$, the evolved state $\tilde{Ϛ}_{\Psi}(r'_t)$, and the pairing formula, giving the same result.

The two formulations agree, as they must. The biquaternion formulation makes explicit the algebraic structure of the evolution: the Hamiltonian is a Hermitian element of $\mathbb{B}_{\Psi}$, the evolution operator is a unit-norm biquaternion, the evolved state is the rotor conjugate of the initial state, and the expectation value is the normalised Hermitian form, read through the trace.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (states, observables, Hamiltonians) |
| $\mathbb{H}_\mathbb{B}$ | Quaternion subspace (home of the real rotation rotors) |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\boldsymbol{\sigma} = (\sigma_1, \sigma_2, \sigma_3)$ | Pauli matrices |
| $\gamma$ | Gyromagnetic ratio |
| $\omega_L = \gamma B_0$ | Larmor frequency |
| $\tilde\Pi_{\mathrm{id},x} = \tfrac{1}{2}(e_t + i\vec e_x)$ | Spin-up state along $x$ |
| $\tilde{S}_{\Psi,x} =\frac{1}{4\pi} i\vec e_x$ | Spin observable along $x$ |
| $\tilde H_{\Psi,\mathrm{ham}} = -\frac{f_{\mathrm{frq},L}}{2} i\vec e_z$ | Hamiltonian |
| $\tilde{U}(r'_t) = \exp(-i\theta_{\mathrm{evo}}\sigma_3/2)$ | Evolution biquaternion |
| $\theta_{\mathrm{pwt}}:=\omega_L r'_t$ | The precession angle |
| $\theta_{\mathrm{spp}}:=\theta_{\mathrm{pwt}}/2$ | The spinor half-angle |
| $\theta_{\mathrm{evo}}:=-\theta_{\mathrm{pwt}}$ | The evolution angle, negative of the precession angle |
| $\tilde{Ϛ}_{\Psi}(r'_t) = \tilde{U}(r'_t)\tilde{Ϛ}_{\Psi}(0)\tilde{U}(r'_t)^{*}$ | Evolved state |
| $\langle\tilde{S}_{\Psi,x}\rangle(r'_t) = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}(r'_t)\tilde{S}_{\Psi,x})$ | Expectation value |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the standard formulation of spin dynamics.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the standard textbook treatment of Larmor precession.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the Bloch sphere and the evolution of qubits.
- The companion articles of this series: [Quantum Physics in Biquaternionic Form](states-observables-and-the-born-weight.html), [Spin-1/2 Quantum Physics in Biquaternionic Form](spin-1-2-quantum-physics-in-biquaternionic-form.html), and Exercise: Measuring Spin Along an Arbitrary Direction.

