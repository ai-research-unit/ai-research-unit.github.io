# __Canonical Quantization of the Biquaternion Maxwell Field (simplified)__

----> <a href="../articles_physics/canonical-quantization-of-the-biquaternion-maxwell-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion Maxwell field quantizes as standard Gupta–Bleuler quantum electrodynamics — two transverse polarizations, no negative-norm physical states, positive-definite physical inner product — but the object the algebra naturalises, the invariant first-order $\tilde F$, is not the object that gets quantized; the potential is, and its two first-class constraints carry the whole difference from the Dirac case.

**Symbols:** $\tilde F=i\vec E-c\vec B$ the field strength; $\tilde A_\Phi=ia_t^{\prime}e_t+\vec A$ the potential; $\tilde J_\Phi=ic\rho e_t+\vec J$ the source; $\tilde\nabla_\Phi$ the biquaternionic gradient; $\pi_\imath=\partial\mathcal L/\partial(\partial A_\imath/\partial R_t)$ the conjugate momenta; $\tilde\pi_{\mathrm{id}}=\pi_0e_t+\vec\pi$; $S=\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde A_\Phi)$ the Lorenz field; $a_{\mathrm{fop},r}$ the mode operators with polarisations $r=0,\dots,3$; $\sigma_{\mathrm{met},r}$ the metric signs; $\tilde\Xi$ a physical state; $\approx$ means "weakly equal, on the constraint surface".

## The Load-Bearing Ideas

### 1. The natural variable is not the canonical one

The classical theory of the companion article is one first-order equation for one object, $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, and its real and imaginary parts separate the homogeneous from the inhomogeneous Maxwell equations: decomposing gives $\operatorname{div}\vec F=R_0$ and $\partial\vec F/\partial R_t+\operatorname{rot}\vec F=-\vec R$, whose real part is $\operatorname{div}\vec B=0$ and imaginary part Gauss's law $\operatorname{div}(\epsilon\vec E)=\rho$. $\tilde F$ is invariant and is what the equation is written for — but none of this gives a canonical structure, because quantization needs a Lagrangian, a field and a momentum paired by the Legendre transform, and the first-order equation supplies no such pair. This is the structural difference from the Dirac case, where the field in the biquaternion equation is the field that is quantized: here the route must pass through the potential.

### 2. The Legendre transform is singular, with two first-class constraints

The conjugate momenta are $\pi_\imath=\partial\mathcal L/\partial(\partial A_\imath/\partial R_t)=-F_{t\imath}$, so $\pi_0=0$ and $\vec\pi=-i\vec E$. $\pi_0=0$ is a primary constraint, since $\mathcal L$ contains no time derivative of $A_0$; the Hamiltonian is $\mathcal H=\frac12(\vec E^2+\vec B^2)-A_0\operatorname{div}\vec\pi$, with $A_0$ a Lagrange multiplier, and consistency of the primary constraint requires $\operatorname{div}\vec\pi\approx0$ — Gauss's law — as a secondary constraint. The two, $\pi_0\approx0$ and $\operatorname{div}\vec\pi\approx0$, are first class: their Poisson bracket vanishes and each generates a local transformation of the potential. Counting: the phase space of four components has $4\times2=8$ dimensions, and each first-class constraint removes two — the constraint and its redundant direction — leaving $8-2\times2=4$, that is two transverse polarizations. In biquaternion form the two constraints are the scalar parts of $\tilde\pi_{\mathrm{id}}$ and of its gradient, $\operatorname{Sc}(\tilde\pi_{\mathrm{id}})\approx0$ and $\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde\pi_{\mathrm{id}})\approx0$, since $\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde\pi_{\mathrm{id}})=\partial\pi_0/\partial R_t+\operatorname{div}\vec\pi$. The redundancy is the freedom to add $\tilde\nabla_\Phi\Gamma$ to $\tilde A_\Phi$, and it lives in the scalar direction of the material sector, with $S$ its field strength.

### 3. Nothing in the algebra selects a representative

The potential sits in the material sector and the momentum in the informational sector, which is a structural observation, suggestive but convention-dependent. The finding is separate and sharper: nothing in the algebra selects a representative of the redundancy. The invariant content of the theory is a functional of $\tilde F$ alone, and $\tilde F$ is invariant under every local transformation, so no invariant functional can prefer one gauge to another — the choice of $S=0$ is imported, not derived.

### 4. Gupta–Bleuler quantization, and why the negative norms decouple

Expanding the free potential in plane waves with amplitudes $A_{\mathrm{mode},m}$ satisfying $A_{\mathrm{mode},m}^2=\frac{c}{2\omega_{\mathrm{mode},m}}$ and $\omega_{\mathrm{mode},m}=c|2\pi\vec\nu_\Phi|$, the mode algebra is $[a_{\mathrm{fop},r}(\vec\nu_\Phi),a_{\mathrm{fop},s}^\dagger(\vec\nu_2)]=\sigma_{\mathrm{met},r}\delta_{rs}\delta^{(3)}(\vec\nu_\Phi-\vec\nu_2)$, all other commutators vanishing. The signs are not optional: $\sigma_{\mathrm{met},0}=-1$, so the timelike one-particle state has negative norm. The negative norms are removed by imposing the Lorenz condition on the positive-frequency part, $\operatorname{Sc}((\tilde\nabla_\Phi)^\natural A)^{(+)}|\tilde\Xi\rangle=0$, which for momentum along $\vec e_z$ reduces to $(a_{\mathrm{fop},0}(2\pi\vec\nu_\Phi)-a_{\mathrm{fop},3}(2\pi\vec\nu_\Phi))|\tilde\Xi\rangle=0$. That condition does not kill the timelike and longitudinal excitations individually; it leaves the combination $a_{\mathrm{fop},0}^\dagger-a_{\mathrm{fop},3}^\dagger$, which is annihilated by the condition, $\big(a_0-a_3\big)\big(a_0^\dagger-a_3^\dagger\big)|0\rangle=(\sigma_{\mathrm{met},0}+\sigma_{\mathrm{met},3})|0\rangle=0$, and has zero norm, $\|\big(a_0^\dagger-a_3^\dagger\big)|0\rangle\|^2=-1+1=0$. Lying in the physical subspace and being null, it is orthogonal to every state there and decouples from all physical amplitudes; on the quotient by the zero-norm states the physical subspace is positive-definite, with $\sum_{k=1}^2\epsilon_{\mathrm{fop},i}\epsilon_{\mathrm{fop},j}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$, which annihilates every component along $\vec u_\Phi$ and makes the physical field transverse.

### 5. The comparison with the scalar and Dirac cases

| case | constraint | bracket | natural variable quantized? |
| --- | --- | --- | --- |
| real scalar | none, Legendre transform regular | commutator | — |
| Dirac | second class, $\pi-i\tilde\Xi^\dagger\approx0$ | anticommutator (fermionic) | yes |
| Maxwell | first class, $\pi_0\approx0$ and $\operatorname{div}\vec\pi\approx0$ | commutator (bosonic) | no |

The scalar field needs no constraint and no fixing condition, and its dispersion is $\omega_{\mathrm{mode},m}=c\sqrt{4\pi^2\nu_\Phi^2+4\pi^2\nu_m^2}$. The Dirac field's momentum is algebraically tied to the field, so the bracket must be changed and positivity forces the change to anticommutators, and a $\mathbb Z/2$ grading had to be imposed that the algebra does not supply. Maxwell's constraints leave the bracket a commutator and require no new algebraic structure at all — the indefinite inner product is already there — but the natural variable is not the quantized one. The verdict is not a ranking: both are transcriptions of standard canonical quantization, and their obstructions are of opposite kinds — Dirac blocked by a structure the algebra lacks, Maxwell by the algebra offering no principle to fix a gauge.

## Five-Sentence Summary

1. The biquaternion Maxwell equation is written for the invariant first-order $\tilde F$, which is natural but not canonical, so quantization must pass through the potential.
2. The Legendre transform is singular: $\pi_0\approx0$ and Gauss's law $\operatorname{div}\vec\pi\approx0$ are first-class constraints, which remove four of the eight phase-space dimensions and leave two transverse polarizations.
3. In biquaternion form the constraints are the scalar parts of $\tilde\pi_{\mathrm{id}}$ and of its gradient, and the redundancy is the freedom to add $\tilde\nabla_\Phi\Gamma$ — with nothing in the algebra selecting a representative.
4. Gupta–Bleuler quantization keeps all four polarisations with $\sigma_{\mathrm{met},0}=-1$, and the subsidiary condition $(a_0-a_3)|\tilde\Xi\rangle=0$ leaves a zero-norm combination that decouples, giving a positive-definite physical inner product.
5. Unlike the Dirac case, no new algebraic structure is needed, but the price: the difference is that the object the equation naturalises is not the object that gets quantized.

## One-Sentence Version

Canonical quantization of the biquaternion Maxwell field reproduces standard Gupta–Bleuler electrodynamics with two transverse polarizations, and its one obstruction is the opposite of the Dirac field's: the invariant first-order field $\tilde F$ must be replaced by the potential, whose first-class constraints the algebra alone cannot fix to a representative.

## What This Simplification Omits

- The open questions on the fixing principle, the intrinsic Lagrangian and pairings, a native Fock space, the photon, the sector straddle, vacuum energy and empirical content; and the summary, notation table and further reading.

Kept: the claim; the symbol list; the first-order equation with its real/imaginary separation; the Legendre transform, both constraints, the Hamiltonian, the $8-4=4$ count and the biquaternion forms; the sector observation and the finding about representatives; the mode expansion data, the commutator with $\sigma_{\mathrm{met},0}=-1$, the subsidiary condition, the zero-norm combination and the polarisation sum; the scalar and Dirac comparisons with the dispersion; and the verdict.
