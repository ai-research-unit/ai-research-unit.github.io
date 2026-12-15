# __Gibbs States and the Modular Hamiltonian__

## Introduction

For a faithful state on the matrix algebra $M_n(\mathbb C)$, represented by a positive definite matrix $\rho$ with $\operatorname{Tr}\rho=1$, the **modular Hamiltonian** $K=-\log\rho$ is the unique self-adjoint matrix with $\rho=e^{-K}$ and $\operatorname{Tr}(e^{-K})=1$. The **modular flow** is the automorphism group $a\mapsto e^{itK}ae^{-itK}$. If the state has the Gibbs form $\rho=\rho_\beta=e^{-\beta H}/Z(\beta)$, then $K=\beta H+\log Z(\beta)\mathbf 1$, so the modular Hamiltonian is the generator $H$ rescaled by the parameter $\beta$ plus a scalar; here Hamiltonian is only a name for a self-adjoint element. This article develops the finite-dimensional and type I identities; the general Tomita–Takesaki theory and the KMS condition are in *Thermality: The KMS Condition and the Modular Flow* and the Part II modular articles.

## Definition and finite-dimensional identities

**Definition.** Let $\mathcal A=M_n(\mathbb C)$ and let $\rho$ be a positive definite matrix with $\operatorname{Tr}\rho=1$. The **modular Hamiltonian** is

$$
K=-\log\rho,
$$

normalised by $\operatorname{Tr}(e^{-K})=1$. The **modular flow** is $\sigma_t(a)=e^{itK}ae^{-itK}$, $t\in\mathbb R$.

**Proposition (Gibbs form).** If $\rho=\rho_\beta=e^{-\beta H}/Z(\beta)$ with $H$ self-adjoint, then

$$
K=\beta H+\log Z(\beta)\mathbf 1,
\qquad
\sigma_t(a)=e^{it\beta H}ae^{-it\beta H}.
$$

*Proof.* Take logarithms of $\rho_\beta$: $-\log\rho_\beta=\beta H+\log Z(\beta)\mathbf 1$, and the scalar commutes with $a$.

**Proposition (trace and KMS boundary relation).** For every $a\in\mathcal A$ one has $\operatorname{Tr}(\rho a)=\operatorname{Tr}(e^{-K}a)$. The finite-dimensional KMS boundary relation is the cyclicity of the trace: with $\sigma_t(a)=e^{itK}ae^{-itK}$, the analytic continuation of $t\mapsto\operatorname{Tr}(\rho a\sigma_t(b))$ satisfies the boundary relation obtained by moving $e^{-K}$ around the trace. When $K=\beta H$ this is the Gibbs KMS relation at the parameter $\beta$.

**Proposition (relative entropy).** For two faithful states $\rho$ and $\sigma$ on $M_n(\mathbb C)$,

$$
D(\rho\|\sigma)=\operatorname{Tr}(\rho(\log\rho-\log\sigma))
=\operatorname{Tr}(\rho(K_\sigma-K_\rho)),
$$

the Umegaki relative entropy. It is nonnegative and vanishes if and only if $\rho=\sigma$; this is the finite-dimensional relative-entropy identity.

**Example (two-dimensional diagonal Hamiltonian).** On $M_2(\mathbb C)$ let $H=\operatorname{diag}(0,\omega)$ with $\omega>0$; the Gibbs state has eigenvalues $(1+e^{-\beta\omega})^{-1}$ and $e^{-\beta\omega}(1+e^{-\beta\omega})^{-1}$. The modular Hamiltonian is $\beta H+\log(1+e^{-\beta\omega})\mathbf 1$, and the modular flow rotates the off-diagonal matrix units with frequency $\beta\omega$.

## Type I and general remarks

For a type I factor $\mathcal A=B(\mathcal H)$ with a faithful normal state $\rho$, the modular operator is $\Delta_\rho=L_\rho R_\rho^{-1}$ (in the standard form) and the modular Hamiltonian is $K=-\log\rho$; the modular group is inner, $\sigma_t=\operatorname{Ad}e^{itK}$. For a general von Neumann algebra the modular Hamiltonian need not exist as an element of the algebra, and the modular group is defined by the modular operator $\Delta$; the finite-dimensional formulas are the type I specialisation. The identification of the modular flow with the KMS flow at the parameter $\beta$ is the content of *Thermality: The KMS Condition and the Modular Flow*.

## Summary

The modular Hamiltonian is $K=-\log\rho$ for the positive definite matrix $\rho$ representing a faithful finite-dimensional state; for a Gibbs state $\rho_\beta=e^{-\beta H}/Z$ it equals $\beta H+\log Z(\beta)\mathbf 1$ and generates the modular flow $\sigma_t=\operatorname{Ad}e^{itK}$. The finite-dimensional KMS relation is the cyclicity of the trace, the relative entropy is $\operatorname{Tr}(\rho(K_\sigma-K_\rho))$, and the type I modular group is inner.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\rho$ | Faithful state / positive definite matrix |
| $K$ | Modular Hamiltonian $-\log\rho$ |
| $\sigma_t$ | Modular flow |
| $Z(\beta)$ | Partition function |
| $D(\rho\|\sigma)$ | Umegaki relative entropy |
| $\Delta$, $J$ | Modular operator and conjugation |

## Further Reading

- Masamichi Takesaki, *Theory of Operator Algebras II* (Springer, 2003).
- Sergiu Stratila, *Modular Theory in Operator Algebras* (Abacus Press, 1981).
- Alain Connes, *Noncommutative Geometry* (Academic Press, 1994).
- Tomita–Takesaki theory in *The Modular Operator and Tomita-Takesaki Theory* and *The Modular Group and the KMS Condition*.
- [Biquaternion Gibbs States and the Modular Hamiltonian](biquaternion-gibbs-states-and-the-modular-hamiltonian.html). The lift of Gibbs states and the modular Hamiltonian to the Hermitian slice of the biquaternion algebra.
