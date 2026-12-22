# __Biquaternion Temperature as a Period and Thermal Time__

## Introduction

For a biquaternion Gibbs state the inverse-temperature parameter $\beta$ is the width of the analytic strip of the KMS condition, and the modular flow is the group whose KMS parameter is $\beta$. This article reads $\beta$ as a period: the Euclidean thermal-circle language, the Matsubara frequencies $2\pi n/\beta$, and the rescaling between the modular parameter and rescaled time for a Gibbs Hamiltonian. The analytic periodicity is the twisted periodicity of the KMS strip, with the boundary exchange of operator order.

The conventions are those of *Biquaternion Thermality: KMS States and the Modular Flow* and *Temperature as a Period and Thermal Time*. The algebra is $\mathbb B^{\otimes n}\cong M_{2^n}(\mathbb C)$; $H$ is a self-adjoint Hamiltonian; $\tilde\rho_\beta=e^{-\beta H}/Z$.

## The Thermal Circle

**Definition.** Let $\beta>0$. The **thermal circle** is the real line of Euclidean time parameter with period $\beta$, with the operator-valued strip condition below. For $a,b\in\mathbb B$ and complex $\tau$, put
$$
a(\tau)=e^{\tau H}a e^{-\tau H},
\qquad
G_{a,b}(\tau)=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta a(\tau)b\bigr).
$$
The function is entire in $\tau$ because the algebra is finite-dimensional.

**Proposition (twisted periodicity).** For all $a,b\in\mathbb B$ and all $\tau$,
$$
G_{a,b}(\tau+\beta)
 =2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\,b\,a(\tau)\bigr).
$$
In particular, the KMS boundary relation is
$$
G_{a,b}(it+\beta)=2\,\mathrm{Sc}\bigl(\tilde\rho_\beta\,b\,\sigma_t(a)\bigr),
\qquad \sigma_t(a)=e^{itH}ae^{-itH}.
$$

*Proof.* Substitute $\tilde\rho_\beta=e^{-\beta H}/Z$ and use cyclicity:
$$
\begin{aligned}
G_{a,b}(\tau+\beta)
 &=\frac1Z2\,\mathrm{Sc}\bigl(e^{-\beta H}e^{(\tau+\beta)H}ae^{-(\tau+\beta)H}b\bigr)\\
 &=\frac1Z2\,\mathrm{Sc}\bigl(e^{\tau H}ae^{-\tau H}e^{-\beta H}b\bigr)
 =2\,\mathrm{Sc}\bigl(\tilde\rho_\beta b a(\tau)\bigr),
\end{aligned}
$$
where the last equality uses once more the cyclic move of $e^{-\beta H}$. The boundary form is read at $\tau=it+\beta$ and with the real-time flow $\sigma_t$, since $a(it)=e^{itH}ae^{-itH}=\sigma_t(a)$; it is the twisted shift with the insertions exchanged.

**Reading.** The shift $\tau\mapsto\tau+\beta$ does not leave the fixed-order function unchanged; it moves $b$ to the opposite side of $a(\tau)$. That is the precise sense in which the correlation function lives on a circle of circumference $\beta$: the circle has a twisted boundary condition, with bosonic operators periodic and fermionic operators antiperiodic under the standard spin-statistics convention. The algebraic KMS relation is the boundary exchange.

## Matsubara Frequencies

A function on the circle of circumference $\beta$ with the suitable (periodic or antiperiodic) boundary condition has Fourier frequencies
$$
\omega_n^{(\mathrm B)}=\frac{2\pi n}{\beta},
\qquad
\omega_n^{(\mathrm F)}=\frac{(2n+1)\pi}{\beta},
\qquad n\in\mathbb Z.
$$
These are the **Matsubara frequencies**. In the biquaternion algebra the frequencies are not introduced as an approximation: the spectral expansion of the finite-dimensional correlator is a finite sum of exponentials in $\tau$, and the thermal circle packages the KMS shift.

**Example.** For the two-level Hamiltonian $H=\omega\widetilde\Pi_{\mathrm{id},--}$ of the preceding article, the off-diagonal Euclidean correlator has a single frequency $\omega$:
$$
G_{L^*,L}(\tau)
 =2\,\mathrm{Sc}\bigl(\tilde\rho_\beta e^{\tau H}L^*e^{-\tau H}L\bigr)
 =e^{\tau\omega}p_1,
$$
where $L\in\widetilde\Pi_{\mathrm{id},++}\mathbb B\widetilde\Pi_{\mathrm{id},--}$ is a corner matrix unit and $p_1=1/(1+e^{\beta\omega})$. The shift gives
$$
G_{L^*,L}(\tau+\beta)=e^{\tau\omega}e^{\beta\omega}p_1
 =e^{\tau\omega}p_0
 =2\,\mathrm{Sc}\bigl(\tilde\rho_\beta L (L^*)(\tau)\bigr),
$$
in agreement with the twisted periodicity. The exponential $e^{\tau\omega}$ is the contribution of the single Matsubara mode with energy difference $\omega$; the period appears only through the KMS relation, not as a periodicity of this fixed-order exponential alone.

## Thermal Time and Modular Time

**Definition.** Let $\tilde\rho$ be a faithful biquaternion state with modular Hamiltonian $K=-\log\tilde\rho$. The **modular time** parameter $s\in\mathbb R$ is the parameter of
$$
\sigma_s^{\tilde\rho}(a)=e^{isK}ae^{-isK}.
$$
The modular flow satisfies the KMS condition at parameter $1$. For a Gibbs state at inverse temperature $\beta$, the modular Hamiltonian is
$$
K_\beta=\beta H+\ln Z(\beta)\,e_t,
$$
with $\ln Z$ central, so
$$
\sigma_s^{\tilde\rho_\beta}(a)=e^{is\beta H}ae^{-is\beta H}.
$$

**Definition.** The **thermal time** of the Gibbs state is the rescaled flow
$$
t=\beta s,
\qquad
\alpha_t(a)=e^{itH}ae^{-itH}.
$$
Thus thermal time is the modular flow of the Gibbs state, with the dimensionless modular parameter rescaled by $\beta$.

**Proposition (analytic width).** The flow $\alpha_t$ satisfies the KMS condition at $\beta$: its analytic continuation has strip width $\beta$ in the imaginary time direction. The modular flow $\sigma_s^{\tilde\rho}$ has strip width $1$ in $s$; the rescaling $t=\beta s$ multiplies the width by $\beta$.

*Proof.* The rescaling of the strip is immediate from $\operatorname{Im}t=\beta\operatorname{Im}s$. The KMS property of $\sigma_s^{\tilde\rho}$ at parameter $1$ was proved in *Biquaternion Thermality*; applying $s=t/\beta$ transports it to parameter $\beta$.

**The maximally mixed case.** If $\tilde\rho=e_t/2$, then $K=-\log(e_t/2)=(\ln2)e_t$, which is central. The modular flow is trivial:
$$
\sigma_s^{e_t/2}(a)=e^{is(\ln2)e_t}ae^{-is(\ln2)e_t}=a.
$$
This is the infinite-temperature limit $\beta\to0$: the Hamiltonian contribution vanishes in the modular flow and only the normalization constant remains.

**The zero-temperature limit.** As $\beta\to\infty$, the Gibbs state approaches the ground projection and the modular flow becomes the Hamiltonian flow on the ground sector; the KMS strip becomes infinitely wide, which is the formal signal that the ground state is a pure rather than a faithful thermal state.

## Worked Checks

1. **Rescaling identity.** For the Gibbs state with modular Hamiltonian $K=\beta H+\ln Z\,e_t$,
   $$
   e^{isK}=e^{is\beta H}e^{is\ln Z}=e^{i\beta s H},
   $$
   since the scalar $e^{is\ln Z}$ is central and cancels in the conjugation $e^{isK}ae^{-isK}$. Hence $\sigma_s^{\tilde\rho_\beta}=\alpha_{\beta s}$, so thermal time and modular time differ by the factor $\beta$.
2. **Two-level gap.** For $H=\omega\widetilde\Pi_{\mathrm{id},--}$ and $x=e^{-\beta\omega}$,
   $$
   G_{L^*,L}(0)=p_1=\frac{x}{1+x},
   \qquad
   G_{L^*,L}(\beta)=2\,\mathrm{Sc}(\tilde\rho_\beta L L^*)=p_0=\frac{1}{1+x}.
   $$
   The ratio is $p_0/p_1=e^{\beta\omega}$, the Boltzmann factor of the gap.
3. **Matsubara grid.** For $\beta\omega=\ln3$, the fundamental Matsubara spacing is $2\pi/\beta=2\pi\omega/\ln3$. The thermal correlation $e^{\tau\omega}$ is not itself periodic, but its KMS-shifted value is the opposite-order trace with the Boltzmann ratio; this is the correct finite-dimensional form of the periodic Euclidean correlator.

## Summary

| object | definition | property |
| --- | --- | --- |
| inverse temperature | $\beta>0$ | width of KMS strip; circumference of thermal circle |
| Euclidean correlator | $G_{a,b}(\tau)=2\,\mathrm{Sc}(\tilde\rho_\beta a(\tau)b)$ | entire in $\tau$ |
| twisted periodicity | $G_{a,b}(\tau+\beta)=2\,\mathrm{Sc}(\tilde\rho_\beta b a(\tau))$ | boundary exchange of order |
| Matsubara frequencies | $2\pi n/\beta$ (bosonic), $(2n+1)\pi/\beta$ (fermionic) | Fourier modes on the thermal circle |
| modular time | $\sigma_s^{\tilde\rho}(a)=e^{isK}ae^{-isK}$ | KMS at parameter $1$ |
| thermal time | $t=\beta s$, $\alpha_t(a)=e^{itH}ae^{-itH}$ | KMS at parameter $\beta$ |
| maximally mixed state | $K=(\ln2)e_t$ | trivial modular flow |

## Further Reading

- [Biquaternion Thermality: KMS States and the Modular Flow](biquaternion-thermality-kms-states-and-the-modular-flow.html). The KMS condition and modular flow.
- [Biquaternion Gibbs States and the Modular Hamiltonian](biquaternion-gibbs-states-and-the-modular-hamiltonian.html). Gibbs states and the variational principle.
- [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html). The general Part III treatment.
- [The Tomita Operator and the J-Modular Pair for the Biquaternion Algebra](the-tomita-operator-and-the-j-modular-pair-for-the-biquaternion-algebra.html). The operator-algebraic modular pair.
- [Information Thermodynamics: Erasure, Work and the Demon](information-thermodynamics-erasure-work-and-the-demon.html). The finite-dimensional thermodynamics upstream.
