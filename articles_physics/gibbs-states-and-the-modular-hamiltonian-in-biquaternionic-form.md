# __Gibbs States and the Modular Hamiltonian in Biquaternionic Form__

----> <a href="../articles_physics_simplified/gibbs-states-and-the-modular-hamiltonian-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The thermal state of a finite-dimensional quantum system is the Gibbs state $\tilde\rho_\beta = e^{-\beta \tilde H_{\Psi}}/Z$. At fixed $\beta$ it is the state of maximal entropy at fixed mean energy, equivalently the minimiser of the free-energy functional. Its negative logarithm is the modular Hamiltonian $K=-\log\tilde\rho_\beta$, which generates the modular flow. This article states the finite-dimensional objects in the biquaternion algebra; the field-level thermal state and partition function belong to the Generic Model's thermodynamic section and are cited, not repeated.

**Statement.** For a Hermitian $\tilde H_{\Psi}\in\mathbb{B}_{\Psi}$ and $\beta>0$,

$$
\tilde\rho_\beta = \frac{e^{-\beta\tilde H_{\Psi}}}{Z},\qquad
Z=2\,\mathrm{Sc}\!\left(e^{-\beta\tilde H_{\Psi}}\right),\qquad
F=-\beta^{-1}\log Z,
$$

with $\tilde\rho_\beta$ positive of weight one. The free-energy functional $F_{\mathrm{func}}(\tilde\rho)=2\,\mathrm{Sc}(\tilde\rho\tilde H_{\Psi})-\beta^{-1}S(\tilde\rho)$ is minimised by $\tilde\rho_\beta$ and only by it. The modular Hamiltonian is $\tilde K=-\log\tilde\rho_\beta=\beta\tilde H_{\Psi}+\log Z\,e_t$ and its flow is $\sigma_t(\tilde X)=\tilde\rho_\beta^{it}\tilde X\tilde\rho_\beta^{-it}$.

**Status.** Standard finite-dimensional statistical mechanics and quantum information. The framework reading is the identification of the trace with twice the scalar part and of the Hamiltonian with a Hermitian element of $\mathbb{B}_{\Psi}$.

## The Gibbs State

**Definition and normalisation.** The exponential is spectral: if $\tilde H_{\Psi}=\sum_a \epsilon_a \tilde\Pi_a$ with orthogonal spectral idempotents, then $\tilde\rho_\beta=Z^{-1}\sum_a e^{-\beta\epsilon_a}\tilde\Pi_a$. The weights $p_a=e^{-\beta\epsilon_a}/Z$ are positive and sum to one because $2\,\mathrm{Sc}(\tilde\Pi_a)$ sums to one over a resolution of $e_t$.

**The variational principle.** Differentiating $2\,\mathrm{Sc}(\tilde\rho(\log\tilde\rho-\log\tilde\rho_\beta))$ shows that

$$
F_{\mathrm{func}}(\tilde\rho)-F_{\mathrm{Gibbs}}=D(\tilde\rho\|\tilde\rho_\beta)\ge0,
$$

so the Gibbs state is the unique minimiser and the free-energy gap is the relative entropy from the Gibbs state. This is the finite-dimensional statement of the second-law inequality.

**The two-level example.** For $\tilde H_{\Psi}=\tfrac{\omega}{2}i\vec e_z$ (or its Hermitian representative) the eigenvalues are $\pm\omega/2$, $Z=2\cosh(\beta\omega/2)$, and the population ratio is $p_-/p_+=e^{-\beta\omega}$. At $\beta\to\infty$ the state tends to the lower idempotent; at $\beta\to0$ it tends to $\tfrac12 e_t$.

## The Modular Hamiltonian and the Modular Flow

**Definition.** The modular Hamiltonian is $\tilde K=-\log\tilde\rho_\beta$. It is Hermitian and defined up to an additive multiple of $e_t$; the choice above fixes $\tilde K=\beta\tilde H_{\Psi}+\log Z\,e_t$. The flow is the one-parameter automorphism group

$$
\sigma_t(\tilde X)=\tilde\rho_\beta^{it}\tilde X\tilde\rho_\beta^{-it}.
$$

The modular flow is inner in the finite-dimensional algebra: it is conjugation by the unitary $\tilde\rho_\beta^{it}$.

**Relation to the thermal flow.** Imaginary time is periodic with period $\beta$. The modular generator $\tilde K$ differs from $\beta\tilde H_{\Psi}$ only by an additive scalar, so $\tilde K$ and $\beta\tilde H_{\Psi}$ generate the same one-parameter group in modular time; the thermal flow and the modular flow are therefore the same flow up to normalisation.

**Bloch coordinates.** For a qubit, $\tilde\rho_\beta$ has a Bloch vector along the Hamiltonian axis; $\tilde K$ is diagonal in the same basis, and $\sigma_t$ rotates the off-diagonal idempotents by the phase $e^{it\log(p_+/p_-)}$. The angle per modular time is the log population ratio.

## Boundary with the Thermodynamic Section

The Generic Model's thermodynamic section owns the field-level Gibbs state, the partition function of a field, the free-energy functional at finite temperature and the KMS structure of the thermal state on the full algebra. This article owns the finite-dimensional quantum-information statement: the finite-dimensional Gibbs state, the variational principle, the modular Hamiltonian and the modular flow on $\mathbb{B}_{\Psi}$. The two are connected by the level of the carrier: the finite-dimensional article is what a band's state or a qubit register obeys; the field-level article is the closure of the fluid.

## Status Ledger

| Statement | Status |
|---|---|
| Gibbs state and partition function | standard finite-dimensional statistical mechanics |
| Variational principle; free-energy gap equals relative entropy | standard |
| Modular Hamiltonian $K=-\log\rho$; modular flow | standard finite-dimensional modular theory |
| Two-level population ratio | standard; the numerical check |
| Framework reading | identification of trace with twice the scalar part |
| Field-level thermodynamics | owned by the Generic Model, cited |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde H_{\Psi}$ | finite-dimensional Hamiltonian, Hermitian |
| $\beta$ | inverse temperature |
| $Z$ | partition function, $2\,\mathrm{Sc}(e^{-\beta\tilde H_{\Psi}})$ |
| $\tilde\rho_\beta$ | Gibbs state |
| $\tilde K=-\log\tilde\rho_\beta$ | modular Hamiltonian |
| $\sigma_t(X)=\tilde\rho_\beta^{it}X\tilde\rho_\beta^{-it}$ | modular flow |

## Further Reading

- [Biquaternion Gibbs States and the Modular Hamiltonian](../articles_maths/biquaternion-gibbs-states-and-the-modular-hamiltonian.html), the proof primary.
- [Gibbs States and the Modular Hamiltonian](../articles_maths/gibbs-states-and-the-modular-hamiltonian.html), the Part III primary.
- [Thermality: KMS States and the Modular Flow in Biquaternionic Form](thermality-kms-states-and-the-modular-flow-in-biquaternionic-form.html), the KMS property.
- [Coarse-Graining and the Biquaternion Entropy Functional](coarse-graining-and-the-biquaternion-entropy-functional.html), the field-level thermodynamic input.
