# __Thermality: The KMS Condition and the Modular Flow__

## Introduction

Thermality is the name for the analytic condition on a state of a $C^*$-algebra that generalises the finite-dimensional Gibbs formula. Let $\mathcal A$ be a $C^*$-algebra with a state $\omega$ and a strongly continuous one-parameter group $\sigma_t$ of automorphisms. The **KMS condition** at a real parameter $\beta$ asks that $t\mapsto\omega(a\sigma_t(b))$ extend holomorphically to a strip of width $\beta$, with the two boundary orderings exchanged. The condition is purely algebraic and analytic; $\beta$, $H$ and the algebra are formal data, with no further interpretation assumed. In finite dimensions every faithful state has the exponential form $\rho_\beta=\exp(-\beta H)/Z(\beta)$ for a self-adjoint $H$ and a real $\beta>0$, and the modular theory of Tomita–Takesaki supplies a canonical group attached to a faithful normal state. The operator-algebraic KMS and Tomita–Takesaki theory is in the Part II articles *The Modular Operator and Tomita-Takesaki Theory* and *The Modular Group and the KMS Condition* and is cited, not restated.

## Gibbs states and the KMS condition

**Definition.** Let $\mathcal A=M_n(\mathbb C)$ and let $H$ be a self-adjoint Hamiltonian (that is, a self-adjoint element with real spectrum). For the inverse-temperature parameter $\beta>0$ define

$$
\rho_\beta=\frac{e^{-\beta H}}{Z(\beta)},\qquad Z(\beta)=\operatorname{tr}(e^{-\beta H}).
$$

The **Gibbs state** at $\beta$ is the positive linear functional $\omega_\beta(a)=\operatorname{tr}(\rho_\beta a)$. The **partition function** is $Z(\beta)$ and the **free energy** is the normalising function $F(\beta)=-\beta^{-1}\log Z(\beta)$.

**Definition (KMS condition).** A state $\omega$ on a $C^*$-algebra $\mathcal A$ satisfies the **KMS condition** at $\beta\in\mathbb R$ for a one-parameter group $\sigma_t$ of automorphisms if for all $a,b\in\mathcal A$ the function

$$
F_{a,b}(t)=\omega(a\sigma_t(b))
$$

has an analytic continuation to the strip $0<\operatorname{Im}z<\beta$ that is continuous and bounded on the closure and satisfies the boundary condition

$$
F_{a,b}(t+i\beta)=\omega(\sigma_{t}(b)a).
$$

In the finite-dimensional case $\omega=\operatorname{tr}(\rho_\beta\,\cdot)$ and $\sigma_t(a)=e^{itH}ae^{-itH}$ satisfy the KMS condition at $\beta$, as one checks by inserting the trace and using cyclicity.

**Theorem (KMS as thermality).** For $M_n(\mathbb C)$ with self-adjoint $H$, the unique state satisfying the KMS condition at $\beta$ for the group $\sigma_t(a)=e^{itH}ae^{-itH}$ is the Gibbs state $\rho_\beta$. For a general von Neumann algebra with a faithful normal state, the modular group $\sigma_t=\operatorname{Ad}\Delta^{it}$ satisfies the KMS condition at $\beta=1$ for the state itself. Rescaling it to $\tau_t=\sigma_{t/\beta}$ gives the KMS condition at $\beta$; the strip width in $t$ is then $\beta$.

*Proof (sketch).* The finite-dimensional statement is the cyclicity of the trace. In general, the modular operator $\Delta$ and the modular conjugation $J$ satisfy $\Delta^{it}a\Delta^{-it}=\sigma_t(a)$, and the KMS condition at $1$ is the boundary-value relation of the modular theory. Rescaling $\sigma_t\mapsto\sigma_{t/\beta}$ multiplies the analyticity strip width by $\beta$.

**Proposition (modular Hamiltonian).** If $\rho_\beta$ is faithful, the **modular Hamiltonian** is $K=-\log\rho_\beta$, and the modular flow is $\sigma_t(a)=e^{itK}ae^{-itK}$. On a finite-dimensional space $K=\beta H+\log Z(\beta)\mathbf 1$.

## The parameter as a period

For fixed $\beta>0$ and $a,b\in M_n(\mathbb C)$, put $a(\tau)=e^{\tau H}ae^{-\tau H}$ and define the analytically continued two-point function

$$
G_{a,b}(\tau)=\operatorname{tr}\bigl(\rho_\beta\,a(\tau)b\bigr).
$$

The parameter $\beta$ is the circumference of the thermal circle $\mathbb R/\beta\mathbb Z$, but the fixed-order function has a twisted boundary condition. Cyclicity of the trace gives
$$
G_{a,b}(\tau+\beta)=G_{b,a}(-\tau),
$$
equivalently
$$
G_{a,b}(\tau)=G_{b,a}(\beta-\tau)\qquad(0\le\tau\le\beta).
$$
The fixed-order $G_{a,b}$ is therefore not periodic unless the insertions commute with $H$. Periodic (or antiperiodic) correlation functions on the circle have Fourier frequencies $2\pi n/\beta$ (or $(2n+1)\pi/\beta$ after a half-integer shift), the **Matsubara frequencies**.

**Definition (thermal-time convention).** For a faithful normal state $\omega$ on a von Neumann algebra, the **thermal-time flow** is the modular group $\sigma_t=\operatorname{Ad}\Delta^{it}$ after rescaling so that the KMS parameter is $\beta$. This is a definition of the one-parameter group attached to the state; it invokes no external time. Explicitly, the thermal-time group is $\tau_t=\sigma_{t/\beta}=\operatorname{Ad}\Delta^{it/\beta}$.

**Theorem (twisted periodicity).** For a Gibbs state at inverse-temperature parameter $\beta$ the analytically continued two-point functions satisfy the twisted periodicity $G_{a,b}(\tau+\beta)=G_{b,a}(-\tau)$, equivalently $G_{a,b}(\tau)=G_{b,a}(\beta-\tau)$ on $0\le\tau\le\beta$; the fixed-order function is periodic only when the insertions commute with $H$. The KMS boundary condition $F_{a,b}(t+i\beta)=\omega(\sigma_t(b)a)$ is the same exchange of order.

## Summary

The Gibbs state $\rho_\beta=e^{-\beta H}/Z$ is the normalised exponential of a self-adjoint element at the parameter $\beta$, with partition function $Z$ and free energy $F$. The KMS condition is the analytic boundary condition $F(t+i\beta)=\omega(\sigma_t(b)a)$ that characterises thermality. The modular operator and modular conjugation of Tomita–Takesaki produce the modular flow, which satisfies KMS at $1$ and, after rescaling by $1/\beta$, the KMS condition at $\beta$; thus the thermal-time flow is the rescaled modular flow and $\beta$ is the strip width in the analytic continuation. The fixed-order correlation functions obey twisted, not ordinary, periodicity. The operator-algebraic theory is in Part II; this article records the algebraic and analytic synthesis.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\beta$ | Inverse-temperature parameter |
| $H$ | Hamiltonian (self-adjoint element) |
| $\rho_\beta$ | Gibbs state |
| $Z(\beta)$ | Partition function |
| $F(\beta)$ | Free energy (normalising function) |
| $\omega$ | State on the algebra |
| $\sigma_t$ | Modular/KMS automorphism group |
| $\Delta$, $J$ | Modular operator and modular conjugation |
| KMS | Kubo–Martin–Schwinger condition |

## Further Reading

- Tomita–Takesaki theory in *The Modular Operator and Tomita-Takesaki Theory* and *The Modular Group and the KMS Condition*.
- Sergiu Stratila, *Modular Theory in Operator Algebras* (Abacus Press, 1981).
- Masamichi Takesaki, *Theory of Operator Algebras II* (Springer, 2003).
- Alain Connes, *Noncommutative Geometry* (Academic Press, 1994), for the modular and KMS formalism.
- [Biquaternion Thermality: Gibbs States, KMS and Thermal Time](biquaternion-gibbs-states-and-the-modular-hamiltonian.html). The finite-dimensional lift on the biquaternion algebra and its tensor powers, with natural logarithms.
