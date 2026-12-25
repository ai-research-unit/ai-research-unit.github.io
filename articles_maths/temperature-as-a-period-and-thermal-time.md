# __Temperature as a Period and Thermal Time__

## Introduction

Let $H$ be a self-adjoint element with real spectrum and let $\beta>0$ be a real parameter. In the algebraic formulation of Gibbs states, $\beta$ is read as the width of the KMS analytic strip and the circumference of the thermal circle. The fixed-order function $\tau\mapsto\operatorname{tr}(\rho_\beta e^{\tau H}ae^{-\tau H}b)$ is not periodic in general: it obeys the twisted boundary relation $G_{a,b}(\tau+\beta)=G_{b,a}(-\tau)$. Periodic (or antiperiodic) correlation functions on the circle have Fourier frequencies $2\pi n/\beta$ (or $(2n+1)\pi/\beta$ after a half-integer shift). This article records that twisted periodicity, the KMS reflection relation, the Matsubara frequencies, and the identification of the rescaled modular flow as the flow carrying the KMS parameter $\beta$. The term **thermal time** denotes only this flow; no external time enters.

## The circle of period $\beta$

**Definition.** Let $\mathcal A=M_n(\mathbb C)$, let $H$ be self-adjoint, and let $\beta>0$. The **period circle** is $\mathbb R/\beta\mathbb Z$: the analytic parameter $\tau$ is taken modulo $\beta$. Correlation functions on it carry the appropriate periodic or twisted boundary condition. For $a,b\in\mathcal A$ and $\tau\in\mathbb C$ put $a(\tau)=e^{\tau H}ae^{-\tau H}$ and

$$
G_{a,b}(\tau)=\operatorname{tr}\bigl(\rho_\beta\,a(\tau)b\bigr),
\qquad
\rho_\beta=\frac{e^{-\beta H}}{Z(\beta)}.
$$

**Proposition (KMS reflection relation).** For the Gibbs state $\rho_\beta$ and the analytic operators $a(\tau)=e^{\tau H}ae^{-\tau H}$, the functions $G_{a,b}$ satisfy, for $0\le\tau\le\beta$,

$$
G_{a,b}(\tau)=G_{b,a}(\beta-\tau).
$$

*Proof.* Insert $\rho_\beta=e^{-\beta H}/Z$ and use cyclicity of the trace:

$$
\begin{aligned}
G_{b,a}(\beta-\tau)
&=\frac1Z\operatorname{tr}\bigl(e^{-\beta H}e^{(\beta-\tau)H}be^{-(\beta-\tau)H}a\bigr)\\
&=\frac1Z\operatorname{tr}\bigl(e^{-\tau H}be^{-(\beta-\tau)H}a\bigr)\\
&=\frac1Z\operatorname{tr}\bigl(ae^{-\tau H}be^{-\beta H}e^{\tau H}\bigr)\\
&=\frac1Z\operatorname{tr}\bigl(e^{-\beta H}e^{\tau H}ae^{-\tau H}b\bigr)
=G_{a,b}(\tau).
\end{aligned}
$$

For $a=b$ this gives $G_{a,a}(\tau)=G_{a,a}(\beta-\tau)$; in general the boundary values are exchanged by the trace, not merely shifted. The same computation gives the twisted shift $G_{a,b}(\tau+\beta)=G_{b,a}(-\tau)$; the fixed-order function is not periodic in general.

**Fourier expansion.** A smooth periodic function on the circle of circumference $\beta$ has Fourier frequencies $2\pi n/\beta$; these are conventionally called the **Matsubara frequencies**. A half-integer shift of the boundary condition gives frequencies $(2n+1)\pi/\beta$. The Fourier coefficients are values against $e^{-2\pi i n\tau/\beta}$; the expansion applies to the periodic correlation functions, while the fixed-order $G_{a,b}$ obeys the twisted shift above. It is a statement about functions on $\mathbb R/\beta\mathbb Z$ and uses no further structure.

## The modular flow and the parameter $\beta$

For a faithful normal state $\omega$ on a von Neumann algebra the modular group $\sigma_t=\operatorname{Ad}\Delta^{it}$ satisfies the KMS condition at $1$; the analytic continuation to complex parameter gives the boundary relation $\omega(a\sigma_{t+i}(b))=\omega(\sigma_t(b)a)$. Rescaling to $\tau_t=\sigma_{t/\beta}$ moves the KMS parameter to $\beta$ and gives strip width $\beta$. Thus the $\beta$-KMS flow is the modular flow with time rescaled by $1/\beta$.

**Definition (thermal time).** For a faithful normal state $\omega$ on a von Neumann algebra with modular group $\sigma_t=\operatorname{Ad}\Delta^{it}$, the **thermal time** at parameter $\beta$ is the rescaled group $\tau_t=\sigma_{t/\beta}$. In finite dimension, for a Gibbs state $\rho_\beta=e^{-\beta H}/Z$, it is $\tau_t=\operatorname{Ad}e^{itH}$. It is a purely operator-algebraic object attached to the pair $(\mathcal M,\omega)$ and $\beta$.

**Remark (scope).** The construction uses only the algebra, the positive matrix or state, the self-adjoint element $H$, the analytic strip and the modular operator $\Delta$. No metric, manifold or coordinate time is part of the data.

## Summary

The parameter $\beta$ is the width of the KMS strip and the circumference of the thermal circle $\mathbb R/\beta\mathbb Z$. Periodic (or antiperiodic) correlation functions have Fourier frequencies $2\pi n/\beta$ (or $(2n+1)\pi/\beta$), the Matsubara frequencies. The Gibbs two-point functions satisfy the KMS reflection relation $G_{a,b}(\tau)=G_{b,a}(\beta-\tau)$ and the twisted periodicity $G_{a,b}(\tau+\beta)=G_{b,a}(-\tau)$; fixed-order functions are not periodic in general. The modular flow satisfies KMS at $1$; rescaling time by $1/\beta$ gives KMS at $\beta$ and is the thermal time. The construction is entirely operator-algebraic and introduces no external time.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\beta$ | Inverse-temperature parameter; period of the circle |
| $\tau$ | Analytic continuation parameter |
| $2\pi n/\beta$ | Fourier/Matsubara frequency |
| $G(\tau)$ | Analytically continued two-point function |
| $\sigma_t$ | Modular/thermal flow |
| $\rho_\beta$ | Gibbs state |
| $Z(\beta)$ | Partition function |

## Further Reading

- Tomita–Takesaki theory in *The Modular Operator and Tomita-Takesaki Theory* and *The Modular Group and the KMS Condition*.
- Masamichi Takesaki, *Theory of Operator Algebras II* (Springer, 2003).
- Sergiu Stratila, *Modular Theory in Operator Algebras* (Abacus Press, 1981).
- Alain Connes, *Noncommutative Geometry* (Academic Press, 1994).
- [Biquaternion Thermality: Gibbs States, KMS and Thermal Time](biquaternion-gibbs-states-and-the-modular-hamiltonian.html). The lift to the finite-dimensional biquaternion modular flow, where the period parameter is the inverse temperature.
