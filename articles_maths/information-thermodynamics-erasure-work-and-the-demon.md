# __Information Thermodynamics: Erasure, Work and the Demon__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with its canonical trace $\tau$, and let $H\in A^{+}$ be a self-adjoint element (the Hamiltonian). Fix $\beta>0$. This article defines the Gibbs state, the free energy and the erasure cost, proves the variational principle and the Landauer bound, and records the algebraic record ledger of the demon. It is the finite-dimensional counterpart of the general thermality articles [Thermality: The KMS Condition and the Modular Flow](thermality-the-kms-condition-and-the-modular-flow.html), [Gibbs States and the Modular Hamiltonian](gibbs-states-and-the-modular-hamiltonian.html) and [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html); the biquaternion instance is [Biquaternion Information Thermodynamics: Erasure, Work and the Demon](biquaternion-information-thermodynamics-erasure-work-and-the-demon.html).

## Gibbs States and Free Energy

**Definition.** The **Gibbs state** at inverse temperature $\beta$ is
$$
\rho_\beta=\frac{e^{-\beta H}}{Z},\qquad Z=\tau\bigl(e^{-\beta H}\bigr).
$$
Since $H\in A^{+}$ and $\tau$ is faithful, $Z>0$ and $\rho_\beta$ is a state. The **free energy** of a state $\rho$ is
$$
F(\rho)=\tau(\rho H)-\beta^{-1}S(\rho).
$$

**Proposition (partition function and entropy).** $\log\rho_\beta=-\beta H-\log Z\cdot1$ and
$$
S(\rho_\beta)=\beta\,\tau(\rho_\beta H)+\log Z.
$$

*Proof.* The first identity is the functional calculus for the self-adjoint element $H$; taking the trace against $\rho_\beta$ with the definition of $S$ gives the second. $\square$

**Theorem (variational principle).** For every state $\rho$,
$$
F(\rho)-F(\rho_\beta)=\beta^{-1}D(\rho\|\rho_\beta)\ge0,
$$
with equality if and only if $\rho=\rho_\beta$.

*Proof.* Using $\log\rho_\beta=-\beta H-\log Z\cdot1$,
$$
D(\rho\|\rho_\beta)=\tau(\rho\log\rho)+\beta\tau(\rho H)+\log Z
=\beta F(\rho)+\log Z.
$$
For $\rho=\rho_\beta$ the same computation gives $\beta F(\rho_\beta)=-\log Z$. Subtracting gives the identity, and nonnegativity of $D$ gives the inequality with equality iff $\rho=\rho_\beta$. $\square$

**Corollary (monotonicity under Gibbs-preserving channels).** If a channel $\mathcal E$ satisfies $\mathcal E(\rho_\beta)=\rho_\beta$, then
$$
F(\mathcal E\rho)\le F(\rho).
$$

*Proof.* $D(\mathcal E\rho\|\rho_\beta)=D(\mathcal E\rho\|\mathcal E\rho_\beta)\le D(\rho\|\rho_\beta)$ by the data-processing inequality; apply the variational principle. $\square$

## Erasure and the Landauer Bound

**Definition.** Let $p$ be a minimal projection of $A$ (a pure state). An **erasure** to $p$ is the reset channel
$$
\mathcal E_p(\rho)=\tau(\rho)\,p.
$$
It is a channel of Kraus rank one and maps every state to $p$.

**Theorem (Landauer bound).** Suppose $H$ is degenerate on the support of the state, in the sense $\tau(\rho H)=\tau(pH)$ (in particular, if $H=0$). Then for every state $\rho$,
$$
F(p)-F(\rho)=\beta^{-1}S(\rho)\ge0.
$$
Thus the free-energy cost of erasing $\rho$ to a pure state is at least $\beta^{-1}S(\rho)$; for a two-level block with $S(\rho)\le\ln2$, the cost per bit is at least $\beta^{-1}\ln2$.

*Proof.* $F(\rho)=\tau(\rho H)-\beta^{-1}S(\rho)$ and $F(p)=0$ when $S(p)=0$ and $\tau(pH)=0$; the general degenerate case gives $F(p)-F(\rho)=\beta^{-1}S(\rho)$ after the energies cancel. $\square$

**General form.** Without the degeneracy assumption,
$$
F(p)-F(\rho)=\beta^{-1}\Bigl(D(p\|\rho_\beta)-D(\rho\|\rho_\beta)\Bigr),
$$
by the variational principle applied to both states.

**Proposition (work under a unitary).** For a unitary $U$ of $A$, the channel $\rho\mapsto U\rho U^{*}$ preserves $S$, and the free-energy change is
$$
F(U\rho U^{*})-F(\rho)=\tau\bigl((U\rho U^{*}-\rho)H\bigr).
$$
The work extracted from a cyclic unitary is bounded by the free-energy decrease.

*Proof.* $S(U\rho U^{*})=S(\rho)$ and the definition of $F$. $\square$

## The Record Ledger of the Demon

**Setup.** A memory is a two-level block with minimal projections $e_0,e_1$. A measurement produces a record: the state of the memory becomes correlated with the system label, so the joint state is diagonal in the record basis with the outcome encoded by $e_0,e_1$. The **record ledger** records two numbers: the work extracted from the system and the entropy of the record that is eventually erased.

**Proposition (ledger bound).** In a cycle that returns the system to its initial state and erases the record,
$$
\beta W_{\text{extracted}}\le S(\text{record}_{\text{initial}})-S(\text{record}_{\text{final}})\le \ln2\cdot(\text{number of bits erased}).
$$

*Proof.* Apply the variational principle to the closed cycle: the change of free energy is nonnegative, so $W_{\text{extracted}}\le-\Delta F_{\text{system}}$. The record contributes $-\beta^{-1}\Delta S_{\text{record}}$ to the free energy; erasing one bit changes the record entropy by at most $\ln2$ and costs at least $\beta^{-1}\ln2$ by the Landauer bound. Summing gives the displayed inequality. $\square$

**Corollary (Szilard).** A one-bit measurement record can be converted back into at most $\beta^{-1}\ln2$ of work; the erasure of the record costs at least $\beta^{-1}\ln2$. The net gain of a cycle that erases its record is not positive.

## Summary

For a Hamiltonian $H\in A^{+}$ and inverse temperature $\beta$, the Gibbs state $\rho_\beta=e^{-\beta H}/Z$ minimizes the free energy $F(\rho)=\tau(\rho H)-\beta^{-1}S(\rho)$, with $F(\rho)-F(\rho_\beta)=\beta^{-1}D(\rho\|\rho_\beta)$. Erasing a state of entropy $S$ to a pure state costs at least $\beta^{-1}S$; per bit this is $\beta^{-1}\ln2$. A record can return at most its entropy in work and its erasure costs exactly the same, so a closed cycle with the record erased has non-positive gain.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H$ | Hamiltonian, an element of $A^{+}$ |
| $\beta$ | inverse temperature |
| $Z=\tau(e^{-\beta H})$ | partition function |
| $\rho_\beta$ | Gibbs state |
| $F(\rho)$ | free energy |
| $p$ | pure state (minimal projection) |

## Further Reading

- [Gibbs States and the Modular Hamiltonian](gibbs-states-and-the-modular-hamiltonian.html). The general Gibbs state and modular Hamiltonian.
- [Thermality: The KMS Condition and the Modular Flow](thermality-the-kms-condition-and-the-modular-flow.html). The KMS condition.
- [Temperature as a Period and Thermal Time](temperature-as-a-period-and-thermal-time.html). $\beta$ as a period.
- [Biquaternion Information Thermodynamics: Erasure, Work and the Demon](biquaternion-information-thermodynamics-erasure-work-and-the-demon.html). The instance.
