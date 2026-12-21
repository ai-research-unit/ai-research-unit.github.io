# __Exercise: Spin Precession in a Magnetic Field (simplified)__

----> <a href="../articles_physics/exercise-spin-precession-in-a-magnetic-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A spin-$\frac12$ particle prepared spin-up along $x$ in a uniform field $B_0$ along $z$ has $\langle S_x\rangle(r'_t)=\frac{1}{4\pi}\cos(\omega_L r'_t)$ with Larmor frequency $\omega_L=\gamma B_0$, and the biquaternion solution gets the same number by rotor conjugation: the Hermitian Hamiltonian is $\tilde H_{\Psi,\mathrm{ham}}=-\frac{1}{4\pi}\omega_L i\vec e_z$, the evolution operator is the unit-norm biquaternion $\tilde U=\cos(\frac{\omega_L r'_t}{2})e_t-\sin(\frac{\omega_L r'_t}{2})\vec e_z$, and the state $\tilde\varpi_\Psi=\tilde U\tilde\Pi_{\mathrm{id},x}\tilde U^{*}$ has a Bloch vector rotating in the $xy$-plane.

**Symbols:** $\lvert+x\rangle=\frac{1}{\sqrt2}(1,1)$ the spin-up-$x$ ket; $\vec B=B_0\vec u_z$ the field; $\gamma$ the gyromagnetic ratio; $\vec\mu=\gamma\vec S$ the magnetic moment; $\omega_L=\gamma B_0$ the Larmor frequency; $r'_t$ the time; $S_z=\frac{1}{4\pi}\sigma_3$; $\theta_{\mathrm{pwt}}=\omega_L r'_t$ the precession angle; $\theta_{\mathrm{spp}}=\theta_{\mathrm{pwt}}/2$ the spinor half-angle; $\tilde\Pi_{\mathrm{id},x}=\frac12(e_t+i\vec e_x)$ the idempotent; $\tilde U$ the evolution biquaternion; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The standard solution

The state is $\lvert+x\rangle=\frac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}$; the Hamiltonian is $H=-\vec\mu\cdot\vec B=-\gamma B_0S_z=-\frac{f_{\mathrm{frq},L}}{2}\sigma_3$. The evolution operator is $T(r'_t)=\exp(-i\theta_{\mathrm{evo}}\sigma_3/2)=\exp(i\omega_L r'_t\sigma_3/2)=\operatorname{diag}(e^{i\theta_{\mathrm{spp}}},e^{-i\theta_{\mathrm{spp}}})$, so the evolved state is $\frac{1}{\sqrt2}(e^{i\theta_{\mathrm{spp}}},e^{-i\theta_{\mathrm{spp}}})$. The matrix element $\langle\sigma_1\rangle=\frac12(e^{-i\theta_{\mathrm{pwt}}}+e^{i\theta_{\mathrm{pwt}}})$ gives $\langle S_x\rangle(r'_t)=\frac{1}{4\pi}\cos(\omega_L r'_t)$. The angles are real and dimensionless because a real frequency times a real interval is a number; the half-angle $\theta_{\mathrm{spp}}$ is the angle the spinor carries.

### 2. The biquaternion solution: Hamiltonian, rotor, conjugation

The state is the idempotent $\tilde\Pi_{\mathrm{id},x}=\frac12(e_t+i\vec e_x)$, the Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}=-\gamma B_0\tilde S_{\Psi,z}=-\frac{1}{4\pi}\omega_L i\vec e_z$, a Hermitian element of $\mathbb B_\Psi$. The evolution operator is $\tilde U(r'_t)=\exp(-2\pi\,i\,Hr'_t)=\exp(-\frac{\omega_L r'_t}{2}\vec e_z)=\cos(\frac{\omega_L r'_t}{2})e_t-\sin(\frac{\omega_L r'_t}{2})\vec e_z$, using $\exp(\theta\vec e_z)=\cos\theta\,e_t+\sin\theta\,\vec e_z$ from $\vec e_z^{2}=-e_t$. The evolved state is $\tilde\varpi_\Psi(r'_t)=\tilde U\tilde\Pi_{\mathrm{id},x}\tilde U^{*}$, and since $\tilde U$ is a real quaternion with $\tilde U^{*}=\tilde U^{\natural}=\cos(\frac{\omega_L r'_t}{2})e_t+\sin(\frac{\omega_L r'_t}{2})\vec e_z$, this is $\frac12(e_t+i\cos(\omega_L r'_t)\vec e_x-i\sin(\omega_L r'_t)\vec e_y)$.

### 3. The expectation value is the same Hermitian form

$\langle\tilde S_{\Psi,x}\rangle(r'_t)=\langle\tilde\varpi_\Psi,\tilde S_{\Psi,x}\rangle_*/\langle\tilde\varpi_\Psi,e_t\rangle_*=2\operatorname{Sc}(\tilde\varpi_\Psi\tilde S_{\Psi,x})$; the product is $\frac{1}{8\pi}(i\vec e_x+\cos(\omega_L r'_t)e_t-\sin(\omega_L r'_t)\vec e_z)$, with scalar part $\frac{1}{8\pi}\cos(\omega_L r'_t)$, giving the boxed $\frac{1}{4\pi}\cos(\omega_L r'_t)$. The same Hermitian form that gives the Born probabilities gives the expectation values: measurement and evolution are two instances of one pairing.

### 4. The limits and the rotating Bloch vector

The limits agree in both formulations:

| $\omega_L r'_t$ | $\langle S_x\rangle$ | Reading |
| --- | --- | --- |
| $0$ | $\frac{1}{4\pi}$ | spin-up along $x$ |
| $\pi/2$ | $0$ | quarter period |
| $\pi$ | $-\frac{1}{4\pi}$ | precessed to spin-down along $x$ |
| $2\pi$ | $\frac{1}{4\pi}$ | returned to initial orientation |

The evolved state has the form $\frac12(e_t+i\vec s_\Psi(r'_t))$ with $\vec s_\Psi(r'_t)=\cos(\omega_L r'_t)\vec e_x-\sin(\omega_L r'_t)\vec e_y$: a unit vector rotating in the $xy$-plane about the field direction at angular frequency $\omega_L$ — this is the algebraic content of Larmor precession, and the evolution is automatically $*$-unitary. Not claimed: the two formulations are the same mathematics in different notation, $\mathbb B\cong M_2(\mathbb C)$, and this is a worked exercise with no new physics; the Hamiltonian here lies in the real quaternion subspace only because it is proportional to a single $i\vec e_z$.

## Five-Sentence Summary

1. A spin prepared along $x$ in a field along $z$ precesses with Larmor frequency $\omega_L=\gamma B_0$.
2. The standard solution gives $\langle S_x\rangle(r'_t)=\frac{1}{4\pi}\cos(\omega_L r'_t)$ through Pauli matrices and the evolution operator.
3. The biquaternion solution uses a Hermitian Hamiltonian, a unit-norm rotor $\tilde U$, and conjugation of the state idempotent.
4. The evolved Bloch vector is $\cos(\omega_L r'_t)\vec e_x-\sin(\omega_L r'_t)\vec e_y$, rotating in the $xy$-plane.
5. The expectation value follows from the same normalised Hermitian form as the Born rule, and the limits $1$, $0$, $-1$, $1$ at $0$, $\pi/2$, $\pi$, $2\pi$ agree with the standard result.

## One-Sentence Version

Larmor precession is rotor conjugation of a state idempotent, and it reproduces $\frac{1}{4\pi}\cos(\omega_L r'_t)$ exactly as the ket formulation does.

## What This Simplification Omits

- The introduction's series framing; the five-point commentary in full; the comparison table with the measurement exercise; the notation table and further reading.

Kept: the claim; the symbol list; both four-step solutions; the expectation-value computation; the limits table; and the rotating Bloch vector with the no-new-physics caveat.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the magnetic field, and the projection read is the precession angle.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
