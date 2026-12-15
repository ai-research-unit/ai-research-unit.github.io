# __Temperature as a Period and Thermal Time in Biquaternionic Form__

----> <a href="../articles_physics_simplified/temperature-as-a-period-and-thermal-time-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

In ordinary quantum mechanics the inverse temperature is a parameter. In the Euclidean formulation it is a period: time is imaginary and periodic with circumference $\beta$, and finite-temperature correlation functions are the periodic ones on a circle. The modular theory identifies the same circle as the flow of the modular Hamiltonian. This article states the identification on $\mathbb{B}_{\Psi}$: the thermal circle, the Matsubara frequencies, and thermal time as modular time. The field-level thermal circle and local thermal structure belong to the Generic Model's thermodynamic section and are cited.

**Statement.** At inverse temperature $\beta$ the Euclidean time coordinate $\tau$ is periodic, $\tau\sim\tau+\beta$. The Matsubara frequencies are $\omega_n=2\pi n/\beta$ for bosonic operators and $\omega_n=(2n+1)\pi/\beta$ for fermionic ones; the Matsubara sum is the Fourier decomposition of a periodic function on the circle. In the modular formulation the flow $\sigma_t(\tilde X)=\tilde\rho^{it}\tilde X\tilde\rho^{-it}$ has generator $\tilde K=-\log\tilde\rho$, and the thermal time parameter is modular time; the thermal circle is the imaginary-time period of the flow.

**Status.** Standard finite-temperature quantum theory and modular theory, transcribed. The thermal time hypothesis is a statement of interpretation, not a theorem of the algebra, and is marked as such.

## The Thermal Circle and Matsubara Frequencies

**The identification.** The Euclidean action of a system at inverse temperature $\beta$ is obtained by compactifying imaginary time on a circle of circumference $\beta$. A field propagator on the circle has Fourier modes labelled by $\omega_n$, the Matsubara frequencies; the boundary condition — periodic for bosons, antiperiodic for fermions — is the choice of periodicity. The two cases are the two periodicities of the thermal circle.

**The finite-dimensional example.** For a two-level system with Hamiltonian $\tilde H_{\Psi}=\tfrac{\omega}{2}i\vec e_z$ and Gibbs state $\tilde\rho_\beta$, the Euclidean two-point function of an operator $\tilde A$ is

$$
G_A(\tau)=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\,\tilde A(\tau)\tilde A(0)\bigr),
\qquad \tilde A(\tau)=e^{-\tau \tilde H_{\Psi}}\tilde A e^{\tau \tilde H_{\Psi}},
$$

and $G_A(\tau)=G_A(\tau+\beta)$. Its Fourier decomposition has the Matsubara frequencies above; the finite-dimensional check is the periodicity of the two-point function.

## Thermal Time and Modular Time

**The modular identification.** The modular Hamiltonian $\tilde K=-\log\tilde\rho_\beta$ generates the same one-parameter automorphism group as $\beta\tilde H_{\Psi}$ up to an additive scalar; in the state $\tilde\rho_\beta$ the modular flow is the thermal flow. Thermal time is therefore modular time, and the temperature is the normalisation between the two generators: $\beta$ is the inverse of the period of the imaginary modular flow in thermal units.

**The thermal time hypothesis.** The hypothesis of Connes and Rovelli states that for a generally covariant system the physical time is the modular flow of the state, not an external parameter. The algebra supplies the modular flow; whether it is physical time is a hypothesis, not a theorem of $\mathbb{B}$. The article states the hypothesis and does not adopt it as a premise.

**Nonequilibrium.** For a state that is not Gibbs, $\tilde\rho$ still has a modular Hamiltonian and a modular flow, but no temperature. The modular flow of a general state is the natural generalisation of the thermal flow; the KMS condition fails and the flow is not the flow of a Hamiltonian with a state-independent $\beta$.

## The Boundary with the Thermodynamic Section

The Generic Model's thermodynamic section owns the field-level thermal circle, the local thermal state of a fluid, the Matsubara formalism in the biquaternion field and the thermal-time hypothesis in the presence of a metric. This article owns the finite-dimensional statement on $\mathbb{B}_{\Psi}$: the circle, the frequencies, the finite-dimensional two-point check and the identification of thermal with modular time.

## Status Ledger

| Statement | Status |
|---|---|
| Euclidean periodicity with circumference $\beta$ | standard finite-temperature theory |
| Matsubara frequencies; boson/fermion boundary conditions | standard |
| Modular flow equals thermal flow up to normalisation | standard finite-dimensional modular theory |
| Thermal time hypothesis | interpretation; not an algebraic theorem |
| Two-level periodicity check | standard; numerical check |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\beta$ | inverse temperature, circumference of the thermal circle |
| $\tau$ | Euclidean time coordinate |
| $\omega_n$ | Matsubara frequencies |
| $\tilde H_{\Psi}$ | finite-dimensional Hamiltonian |
| $\tilde K=-\log\tilde\rho$ | modular Hamiltonian, thermal-time generator |

## Further Reading

- [Biquaternion Temperature as a Period and Thermal Time](../articles_maths/biquaternion-temperature-as-a-period-and-thermal-time.html), the proof primary.
- [Temperature as a Period and Thermal Time](../articles_maths/temperature-as-a-period-and-thermal-time.html), the Part III primary.
- [Thermality: KMS States and the Modular Flow in Biquaternionic Form](thermality-kms-states-and-the-modular-flow-in-biquaternionic-form.html), the KMS condition.
- [Gibbs States and the Modular Hamiltonian in Biquaternionic Form](gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form.html), the Gibbs state.
