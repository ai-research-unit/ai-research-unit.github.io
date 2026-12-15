# __Gibbs States and the Modular Hamiltonian__

## Introduction

For a faithful state $\rho$ on a finite-dimensional algebra the modular Hamiltonian $K=-\log\rho$ is the logarithm of the density matrix, and the modular flow is the automorphism group $a\mapsto e^{itK}ae^{-itK}$. In thermal equilibrium $K=\beta H+\log Z(\beta)\mathbf 1$, so the modular Hamiltonian is the Hamiltonian rescaled by inverse temperature plus a constant. This article develops the finite-dimensional and type I identities; the general Tomita–Takesaki theory and the KMS condition are in *Thermality: The KMS Condition and the Modular Flow* and the Part II modular articles.

## Definition and finite-dimensional identities

**Definition.** Let $\mathcal A=M_n(\mathbb C)$ and let $\rho$ be a positive definite density matrix. The **modular Hamiltonian** is

$$
K=-\log\rho,
$$

normalised by $\operatorname{Tr}(e^{-K})=1$. The **modular flow** is $\sigma_t(a)=e^{itK}ae^{-itK}$, $t\in\mathbb R$.

**Proposition (Gibbs form).** If $\rho=\rho_\beta=e^{-\beta H}/Z(\beta)$ then

$$
K=\beta H+\log Z(\beta)\mathbf 1,
\qquad
\sigma_t(a)=e^{it\beta H}ae^{-it\beta H}.
$$

*Proof.* Take logarithms of $\rho_\beta$: $-\log\rho_\beta=\beta H+\log Z(\beta)\mathbf 1$, and the constant commutes with $a$.

**Proposition (trace and KMS boundary relation).** For every $a\in\mathcal A$ one has $\operatorname{Tr}(\rho a)=\operatorname{Tr}(e^{-K}a)$. The finite-dimensional KMS boundary relation is the cyclicity of the trace: with $\sigma_t(a)=e^{itK}ae^{-itK}$, the analytic continuation of $t\mapsto\operatorname{Tr}(\rho a\sigma_t(b))$ satisfies the boundary relation obtained by moving $e^{-K}$ around the trace. When $K=\beta H$ this is the Gibbs KMS condition at inverse temperature $\beta$.

**Proposition (relative entropy).** For two faithful states $\rho$ and $\sigma$ on $M_n(\mathbb C)$,

$$
D(\rho\|\sigma)=\operatorname{Tr}(\rho(\log\rho-\log\sigma))
=\operatorname{Tr}(\rho(K_\sigma-K_\rho)),
$$

the Umegaki relative entropy. It is nonnegative and vanishes iff $\rho=\sigma$; this is the finite-dimensional form of the variational principle of thermodynamics.

**Example (qubit).** For a two-level system with $H=\operatorname{diag}(0,\omega)$ the Gibbs state has eigenvalues $(1+e^{-\beta\omega})^{-1}$ and $e^{-\beta\omega}(1+e^{-\beta\omega})^{-1}$; the modular Hamiltonian is $\beta H+\log(1+e^{-\beta\omega})\mathbf 1$, and the modular flow rotates the off-diagonal matrix units with frequency $\beta\omega$.

## Type I and general remarks

For a type I factor $\mathcal A=B(\mathcal H)$ with a faithful normal state $\rho$, the modular operator is $\Delta_\rho=L_\rho R_\rho^{-1}$ (in the standard form) and the modular Hamiltonian is $K=-\log\rho$; the modular group is inner, $\sigma_t=\operatorname{Ad}e^{itK}$. For a general von Neumann algebra the modular Hamiltonian need not exist as an element of the algebra, and the modular group is defined by the modular operator $\Delta$; the finite-dimensional formulas are the type I specialisation. The identification of the modular flow with the thermal flow at inverse temperature $\beta$ is the content of *Thermality: The KMS Condition and the Modular Flow*.

## Summary

The modular Hamiltonian is $K=-\log\rho$; for a Gibbs state $\rho_\beta=e^{-\beta H}/Z$ it equals $\beta H+\log Z(\beta)\mathbf 1$ and generates the modular flow $\sigma_t=\operatorname{Ad}e^{itK}$. The finite-dimensional KMS condition is the cyclicity of the trace, the relative entropy is $\operatorname{Tr}(\rho(K_\sigma-K_\rho))$, and the type I modular group is inner.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\rho$ | Faithful state/density matrix |
| $K$ | Modular Hamiltonian $-\log\rho$ |
| $\sigma_t$ | Modular flow |
| $Z(\beta)$ | Partition function |
| $D(\rho\|\sigma)$ | Umegaki relative entropy |
| $\Delta$, $J$ | Modular operator and conjugation |

## Further Reading

- Ola Bratteli and Derek W. Robinson, *Operator Algebras and Quantum Statistical Mechanics* I–II (Springer, 2nd ed. 1987).
- Rudolf Haag, *Local Quantum Physics* (Springer, 2nd ed. 1996).
- Edward Witten, "Notes on some entanglement properties of quantum field theory", *Reviews of Modern Physics* 90 (2018), 045003, for the modular Hamiltonian in the type III setting.
